"""Report importer and book-level feature/label dataset builder (Phase 5A).

This module turns the immutable ECO analysis reports under ``reports/`` into a
reproducible feature table joined to separate book metadata and label columns.
Literary merit, reader reception, and critical recognition are kept as distinct
targets and are never collapsed into one score.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

from .. import SCHEMA_VERSION, __version__
from ..storage.json import read_json, write_csv, write_json, write_text
from ..storage.manifest import sha256_file, utc_now_iso

TARGETS = ("literary_merit", "reader_reception", "critical_recognition")
LABEL_FIELDS = (
    "value",
    "source",
    "collection_date",
    "sample_size",
    "confidence",
    "provenance",
    "usable",
)
BASE_CSV_FIELDS = [
    "record_id",
    "work_id",
    "edition_id",
    "title",
    "author",
    "language",
    "publication_year",
    "period",
    "genre",
    "edition",
    "translator",
    "source",
    "license",
    "provenance",
    "word_count",
    "report_path",
    "report_sha256",
    "eco_version",
    "schema_version",
    "input_hash",
    "config_hash",
    "analysis_config_hash",
    "analysis_timestamp",
    "enabled_analyzers",
    "excluded_metrics",
    "document_id",
    "excluded",
    "exclusion_reasons",
    "comparability_flags",
    "flags",
    "warnings",
]


class DatasetError(ValueError):
    pass


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _normalize_text(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    return " ".join(value.casefold().split())


def _short_hash(payload: str) -> str:
    import hashlib

    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def _analysis_config_hash(manifest: dict[str, Any]) -> str | None:
    config = manifest.get("config")
    if not isinstance(config, dict):
        return None
    relevant = {key: value for key, value in config.items() if key not in {"project", "compare"}}
    if not relevant:
        return None
    import hashlib

    payload = json.dumps(relevant, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _display_path(path: Path, base: Path) -> str:
    try:
        return path.resolve().relative_to(base.resolve()).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def _flatten_numeric(metric_id: str, value: Any, out: dict[str, float | int]) -> None:
    if _is_number(value):
        out[metric_id] = value
    elif isinstance(value, dict):
        for key in sorted(value, key=str):
            child_key = f"{metric_id}.{key}"
            _flatten_numeric(child_key, value[key], out)
    # Lists (top words, top n-grams, evidence) and strings are retained in the
    # raw reports but are not flattened into numeric predictors.


def _section_summaries(sections: Any) -> dict[str, float | int]:
    if not isinstance(sections, list) or len(sections) < 2:
        return {}
    values_by_metric: dict[str, list[float | int]] = {}
    for section in sections:
        if not isinstance(section, dict):
            continue
        for metric in section.get("metrics", []) if isinstance(section.get("metrics"), list) else []:
            if not isinstance(metric, dict):
                continue
            metric_id = metric.get("metric_id")
            value = metric.get("value")
            if isinstance(metric_id, str) and _is_number(value):
                values_by_metric.setdefault(metric_id, []).append(value)
    summaries: dict[str, float | int] = {}
    for metric_id in sorted(values_by_metric):
        values = values_by_metric[metric_id]
        if len(values) < 2:
            continue
        mean = sum(values) / len(values)
        variance = sum((item - mean) ** 2 for item in values) / len(values)
        summaries[f"section.{metric_id}.mean"] = round(mean, 6)
        summaries[f"section.{metric_id}.min"] = min(values)
        summaries[f"section.{metric_id}.max"] = max(values)
        summaries[f"section.{metric_id}.stddev"] = round(variance ** 0.5, 6)
    return summaries


def _extract_document_record(
    report_data: dict[str, Any],
    document_data: dict[str, Any],
    *,
    report_path: str,
    report_sha256: str,
    document_index: int,
) -> dict[str, Any]:
    manifest = report_data.get("manifest") if isinstance(report_data.get("manifest"), dict) else {}
    document = document_data.get("document") if isinstance(document_data.get("document"), dict) else {}
    metrics = document_data.get("metrics") if isinstance(document_data.get("metrics"), list) else []

    exclusion_reasons: list[str] = []
    comparability_flags: list[str] = []
    warnings: list[str] = []

    schema_version = report_data.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        exclusion_reasons.append("partial_report:missing_schema_version")
        schema_version = None
    elif schema_version != SCHEMA_VERSION:
        exclusion_reasons.append(f"incompatible_schema_version:{schema_version}")

    required_manifest = ("eco_version", "input_hash", "config_hash", "language")
    missing_manifest = [
        key for key in required_manifest
        if not isinstance(manifest.get(key), str) or not manifest.get(key, "").strip()
    ]
    if not isinstance(report_data.get("manifest"), dict):
        missing_manifest = list(required_manifest)
    if missing_manifest:
        exclusion_reasons.append("partial_manifest:missing_" + ",".join(sorted(set(missing_manifest))))

    doc_id = document.get("id")
    if not isinstance(doc_id, str) or not doc_id.strip():
        doc_id = f"document-{document_index + 1}"
        comparability_flags.append("missing_document_id")
    title = document.get("title")
    author = document.get("author")
    if not isinstance(title, str) or not title.strip():
        comparability_flags.append("missing_title")
    if not isinstance(author, str) or not author.strip():
        comparability_flags.append("missing_author")
    language = manifest.get("language") or document.get("language")
    if not isinstance(language, str) or not language.strip():
        exclusion_reasons.append("partial_report:missing_language")
        language = None
    elif document.get("language") and document.get("language") != manifest.get("language"):
        comparability_flags.append("document_manifest_language_mismatch")

    if not metrics:
        exclusion_reasons.append("partial_report:no_document_metrics")

    features: dict[str, float | int] = {}
    metric_ids: list[str] = []
    metric_versions: dict[str, str] = {}
    metric_warnings: list[str] = []
    seen_metric_ids: set[str] = set()
    duplicate_metric_ids: list[str] = []
    for metric in metrics:
        if not isinstance(metric, dict):
            exclusion_reasons.append("malformed_report:metric_not_object")
            continue
        metric_id = metric.get("metric_id")
        if not isinstance(metric_id, str) or not metric_id:
            exclusion_reasons.append("malformed_report:metric_missing_id")
            continue
        if metric.get("scope", "document") != "document":
            continue
        if metric_id in seen_metric_ids:
            duplicate_metric_ids.append(metric_id)
            continue
        seen_metric_ids.add(metric_id)
        metric_ids.append(metric_id)
        metric_versions[metric_id] = str(metric.get("version", "unknown"))
        value = metric.get("value")
        if value is None and metric.get("warnings"):
            comparability_flags.append("metric_missing_value")
        _flatten_numeric(metric_id, value, features)
        for item in metric.get("warnings", []) if isinstance(metric.get("warnings"), list) else []:
            message = f"{metric_id}: {item}"
            if message not in metric_warnings:
                metric_warnings.append(message)
    if duplicate_metric_ids:
        comparability_flags.append("duplicate_metric_ids")
        warnings.append("duplicate document metric ids: " + ", ".join(sorted(set(duplicate_metric_ids))))

    for item in report_data.get("warnings", []) if isinstance(report_data.get("warnings"), list) else []:
        message = str(item)
        if message not in warnings:
            warnings.append(message)
    if warnings:
        comparability_flags.append("report_has_warnings")
    if metric_warnings:
        comparability_flags.append("metric_has_warnings")

    features.update(_section_summaries(document_data.get("sections")))

    doc_metadata = document.get("metadata") if isinstance(document.get("metadata"), dict) else {}
    token_count = document.get("token_count")
    if not _is_number(token_count):
        token_count = metrics_token_count(features)
        comparability_flags.append("missing_token_count")

    publication_year = doc_metadata.get("publication_year")
    if not _is_number(publication_year):
        publication_year = None
    period = doc_metadata.get("period")
    genre = doc_metadata.get("genre")
    translator = doc_metadata.get("translator")
    edition = document.get("edition")
    if edition is None:
        edition = doc_metadata.get("edition")
    source = document.get("source") or doc_metadata.get("source_format")
    license_text = document.get("license") or doc_metadata.get("license")
    provenance = document.get("provenance") or doc_metadata.get("provenance")

    record_id = "book-" + _short_hash(f"{report_path}#{doc_id}")
    work_key = f"{_normalize_text(author)}|{_normalize_text(title)}"
    if _normalize_text(author) or _normalize_text(title):
        work_id = "work-" + _short_hash(work_key)
    else:
        work_id = "work-" + _short_hash(record_id)
    edition_id = "edition-" + _short_hash(
        f"{source or report_path}|{manifest.get('input_hash') or report_sha256}|{doc_id}"
    )

    return {
        "record_id": record_id,
        "work_id": work_id,
        "edition_id": edition_id,
        "title": title if isinstance(title, str) and title.strip() else None,
        "author": author if isinstance(author, str) and author.strip() else None,
        "language": language,
        "publication_year": publication_year,
        "period": period if isinstance(period, str) and period.strip() else None,
        "genre": genre if isinstance(genre, str) and genre.strip() else None,
        "edition": edition if isinstance(edition, str) and edition.strip() else None,
        "translator": translator if isinstance(translator, str) and translator.strip() else None,
        "source": source if isinstance(source, str) and source.strip() else None,
        "license": license_text if isinstance(license_text, str) and license_text.strip() else None,
        "provenance": provenance if isinstance(provenance, str) and provenance.strip() else None,
        "word_count": int(token_count) if _is_number(token_count) else None,
        "report_path": report_path,
        "report_sha256": report_sha256,
        "eco_version": manifest.get("eco_version"),
        "schema_version": schema_version,
        "input_hash": manifest.get("input_hash"),
        "config_hash": manifest.get("config_hash"),
        "analysis_config_hash": _analysis_config_hash(manifest),
        "analysis_timestamp": manifest.get("timestamp"),
        "enabled_analyzers": list(manifest.get("enabled_analyzers", []))
        if isinstance(manifest.get("enabled_analyzers"), list)
        else [],
        "excluded_metrics": list(manifest.get("excluded_metrics", []))
        if isinstance(manifest.get("excluded_metrics"), list)
        else [],
        "document_id": doc_id,
        "report_warnings": list(report_data.get("warnings", []))
        if isinstance(report_data.get("warnings"), list)
        else [],
        "metric_warnings": metric_warnings,
        "metric_versions": metric_versions,
        "metric_ids": sorted(metric_ids),
        "features": features,
        "labels": {target: None for target in TARGETS},
        "flags": {},
        "comparability_flags": sorted(set(comparability_flags)),
        "excluded": bool(exclusion_reasons),
        "exclusion_reasons": sorted(set(exclusion_reasons)),
        "warnings": warnings,
        "_document_metadata": doc_metadata,
        "_report_abs": report_path,
    }


def metrics_token_count(features: dict[str, Any]) -> int | float | None:
    value = features.get("lexical.token_count")
    if _is_number(value):
        return value
    return None


def _report_failure_record(path: Path, base: Path, digest: str, reason: str) -> dict[str, Any]:
    report_path = _display_path(path, base)
    record_id = "book-" + _short_hash(f"{report_path}#error")
    return {
        "record_id": record_id,
        "work_id": "work-" + _short_hash(record_id),
        "edition_id": "edition-" + _short_hash(f"{report_path}|{digest}"),
        "title": None,
        "author": None,
        "language": None,
        "publication_year": None,
        "period": None,
        "genre": None,
        "edition": None,
        "translator": None,
        "source": None,
        "license": None,
        "provenance": None,
        "word_count": None,
        "report_path": report_path,
        "report_sha256": digest,
        "eco_version": None,
        "schema_version": None,
        "input_hash": None,
        "config_hash": None,
        "analysis_config_hash": None,
        "analysis_timestamp": None,
        "enabled_analyzers": [],
        "excluded_metrics": [],
        "document_id": None,
        "report_warnings": [],
        "metric_warnings": [],
        "metric_versions": {},
        "metric_ids": [],
        "features": {},
        "labels": {target: None for target in TARGETS},
        "flags": {},
        "comparability_flags": [],
        "excluded": True,
        "exclusion_reasons": [reason],
        "warnings": [],
        "_document_metadata": {},
        "_report_abs": report_path,
    }


def _discover_report_files(reports_path: Path) -> list[Path]:
    if reports_path.is_file():
        if reports_path.name != "report.json":
            raise DatasetError(f"expected a report.json file or directory, got: {reports_path}")
        return [reports_path]
    if not reports_path.exists():
        raise DatasetError(f"reports path not found: {reports_path}")
    if not reports_path.is_dir():
        raise DatasetError(f"reports path is not a directory: {reports_path}")
    files = sorted(reports_path.rglob("report.json"))
    return files


def import_reports(reports_path: str | Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str], Path]:
    path = Path(reports_path)
    files = _discover_report_files(path)
    if not files:
        raise DatasetError(f"no report.json files found under: {path}")
    base = path.resolve().parent if path.is_dir() else path.resolve().parent.parent
    records: list[dict[str, Any]] = []
    source_entries: list[dict[str, Any]] = []
    warnings: list[str] = []
    for file_path in files:
        digest, size = sha256_file(file_path)
        report_path = _display_path(file_path, base)
        entry: dict[str, Any] = {"path": report_path, "sha256": digest, "bytes": size, "records": 0}
        try:
            data = read_json(file_path)
        except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
            reason = f"malformed_report_json:{type(exc).__name__}"
            record = _report_failure_record(file_path, base, digest, reason)
            records.append(record)
            entry["records"] = 1
            entry["error"] = reason
            source_entries.append(entry)
            warnings.append(f"{report_path}: {reason}")
            continue
        if not isinstance(data, dict):
            reason = "malformed_report:root_not_object"
            record = _report_failure_record(file_path, base, digest, reason)
            records.append(record)
            entry["records"] = 1
            entry["error"] = reason
            source_entries.append(entry)
            warnings.append(f"{report_path}: {reason}")
            continue
        documents = data.get("documents")
        if not isinstance(documents, list) or not documents:
            reason = "partial_report:missing_documents"
            record = _report_failure_record(file_path, base, digest, reason)
            records.append(record)
            entry["records"] = 1
            entry["error"] = reason
            source_entries.append(entry)
            warnings.append(f"{report_path}: {reason}")
            continue
        for index, document_data in enumerate(documents):
            if not isinstance(document_data, dict):
                record = _report_failure_record(file_path, base, digest, f"malformed_report:document_{index}_not_object")
                records.append(record)
                entry["records"] += 1
                warnings.append(f"{report_path}: malformed document at index {index}")
                continue
            record = _extract_document_record(
                data,
                document_data,
                report_path=report_path,
                report_sha256=digest,
                document_index=index,
            )
            record["_report_abs"] = str(file_path.resolve())
            records.append(record)
            entry["records"] += 1
        source_entries.append(entry)
    return records, source_entries, warnings, path


def _validate_label_entry(
    entry: Any,
    *,
    target: str,
    work_id: str,
) -> dict[str, Any]:
    if entry is None:
        return {
            "value": None,
            "source": None,
            "collection_date": None,
            "sample_size": None,
            "confidence": None,
            "provenance": None,
            "usable": False,
        }
    if not isinstance(entry, dict):
        raise DatasetError(f"work {work_id!r} label {target!r} must be an object or null")
    unknown = sorted(set(entry) - set(LABEL_FIELDS) - {"annotations", "agreement"})
    if unknown:
        raise DatasetError(f"work {work_id!r} label {target!r} has unknown field(s): {', '.join(unknown)}")
    value = entry.get("value")
    if value is not None and not _is_number(value):
        raise DatasetError(f"work {work_id!r} label {target!r} value must be numeric or null")
    confidence = entry.get("confidence")
    if confidence is not None:
        if not _is_number(confidence) or not 0.0 <= float(confidence) <= 1.0:
            raise DatasetError(f"work {work_id!r} label {target!r} confidence must be in [0, 1] or null")
    sample_size = entry.get("sample_size")
    if sample_size is not None:
        if not isinstance(sample_size, int) or isinstance(sample_size, bool) or sample_size < 0:
            raise DatasetError(f"work {work_id!r} label {target!r} sample_size must be a non-negative integer or null")
    usable = entry.get("usable", True)
    if not isinstance(usable, bool):
        raise DatasetError(f"work {work_id!r} label {target!r} usable must be boolean")
    result = {field: entry.get(field) for field in LABEL_FIELDS}
    result["usable"] = usable if value is not None else False
    for field_name in ("source", "collection_date", "provenance"):
        field_value = result[field_name]
        if field_value is not None and (not isinstance(field_value, str) or not field_value.strip()):
            raise DatasetError(f"work {work_id!r} label {target!r} {field_name} must be a non-empty string or null")
        if value is not None and usable and not isinstance(field_value, str):
            raise DatasetError(
                f"work {work_id!r} label {target!r} requires {field_name} when a usable label value is present"
            )
    if "annotations" in entry:
        annotations = entry["annotations"]
        if not isinstance(annotations, list):
            raise DatasetError(f"work {work_id!r} label {target!r} annotations must be a list")
        result["annotations"] = annotations
    if "agreement" in entry:
        if not isinstance(entry["agreement"], dict):
            raise DatasetError(f"work {work_id!r} label {target!r} agreement must be an object")
        result["agreement"] = entry["agreement"]
    return result


def load_book_labels(path: str | Path) -> tuple[list[dict[str, Any]], str]:
    file_path = Path(path)
    if not file_path.exists():
        raise DatasetError(f"labels/metadata file not found: {file_path}")
    try:
        data = read_json(file_path)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise DatasetError(f"cannot read labels/metadata file {file_path}: {exc}") from exc
    if not isinstance(data, dict):
        raise DatasetError("labels/metadata file root must be an object")
    works = data.get("works", data.get("records"))
    if not isinstance(works, list):
        raise DatasetError("labels/metadata file requires a 'works' list")
    seen_work_editions: set[tuple[str, str | None]] = set()
    normalized: list[dict[str, Any]] = []
    for index, work in enumerate(works):
        if not isinstance(work, dict):
            raise DatasetError(f"work entry at index {index} must be an object")
        work_id = work.get("work_id")
        if not isinstance(work_id, str) or not work_id.strip():
            raise DatasetError(f"work entry at index {index} requires a non-empty string work_id")
        edition_id = work.get("edition_id")
        if edition_id is not None and (not isinstance(edition_id, str) or not edition_id.strip()):
            raise DatasetError(f"work {work_id!r} edition_id must be a non-empty string or null")
        key = (work_id.strip(), edition_id.strip() if isinstance(edition_id, str) else None)
        if key in seen_work_editions:
            raise DatasetError(f"duplicate labels entry for work_id={key[0]!r}, edition_id={key[1]!r}")
        seen_work_editions.add(key)
        publication_year = work.get("publication_year")
        if publication_year is not None and not _is_number(publication_year):
            raise DatasetError(f"work {work_id!r} publication_year must be numeric or null")
        word_count = work.get("word_count")
        if word_count is not None and (not isinstance(word_count, int) or isinstance(word_count, bool) or word_count < 0):
            raise DatasetError(f"work {work_id!r} word_count must be a non-negative integer or null")
        flags = work.get("flags", {})
        if not isinstance(flags, dict) or not all(isinstance(k, str) and isinstance(v, bool) for k, v in flags.items()):
            raise DatasetError(f"work {work_id!r} flags must be an object of booleans")
        labels = work.get("labels", {})
        if labels is None:
            labels = {}
        if not isinstance(labels, dict):
            raise DatasetError(f"work {work_id!r} labels must be an object")
        unknown_targets = sorted(set(labels) - set(TARGETS))
        if unknown_targets:
            raise DatasetError(
                f"work {work_id!r} labels has unknown target(s): {', '.join(unknown_targets)}; "
                f"allowed targets are {', '.join(TARGETS)}"
            )
        validated_labels = {
            target: _validate_label_entry(labels.get(target), target=target, work_id=work_id)
            for target in TARGETS
        }
        excluded = work.get("exclude_from_modeling", False)
        if not isinstance(excluded, bool):
            raise DatasetError(f"work {work_id!r} exclude_from_modeling must be boolean")
        normalized.append(
            {
                "work_id": work_id.strip(),
                "edition_id": edition_id.strip() if isinstance(edition_id, str) else None,
                "report_path": work.get("report_path"),
                "document_id": work.get("document_id"),
                "title": work.get("title"),
                "author": work.get("author"),
                "language": work.get("language"),
                "publication_year": publication_year,
                "period": work.get("period"),
                "genre": work.get("genre"),
                "edition": work.get("edition"),
                "translator": work.get("translator"),
                "source": work.get("source"),
                "license": work.get("license"),
                "provenance": work.get("provenance"),
                "word_count": word_count,
                "flags": dict(flags),
                "labels": validated_labels,
                "exclude_from_modeling": excluded,
                "exclusion_reason": work.get("exclusion_reason"),
            }
        )
    return normalized, sha256_file(file_path)[0]


def _resolve_label_report_path(raw: Any, labels_path: Path) -> tuple[Path | None, str | None]:
    if raw is None:
        return None, None
    if not isinstance(raw, str) or not raw.strip():
        raise DatasetError(f"labels report_path must be a non-empty string or null, got: {raw!r}")
    candidate = Path(raw)
    choices = [candidate] if candidate.is_absolute() else [labels_path.resolve().parent / candidate, Path.cwd() / candidate]
    for choice in choices:
        if choice.exists():
            return choice.resolve(), candidate.as_posix()
    return None, candidate.as_posix()


def _match_label_entries(
    records: list[dict[str, Any]],
    label_entries: list[dict[str, Any]],
    labels_path: Path,
) -> tuple[dict[int, dict[str, Any]], list[dict[str, Any]], list[str]]:
    warnings: list[str] = []
    matches: dict[int, dict[str, Any]] = {}
    unmatched: list[dict[str, Any]] = []
    used_records: set[int] = set()
    for entry in label_entries:
        explicit_path, explicit_raw = _resolve_label_report_path(entry.get("report_path"), labels_path)
        candidate_indices: list[int] = []
        if explicit_path is not None:
            candidate_indices = [
                index for index, record in enumerate(records)
                if Path(record.get("_report_abs", "")).resolve() == explicit_path
                and (entry.get("document_id") is None or record.get("document_id") == entry.get("document_id"))
            ]
            if not candidate_indices:
                warnings.append(
                    f"labels work {entry['work_id']!r} references missing report_path {explicit_raw!r}"
                )
        elif explicit_raw is not None:
            warnings.append(
                f"labels work {entry['work_id']!r} report_path not found: {explicit_raw!r}; trying metadata match"
            )
        if not candidate_indices:
            title = _normalize_text(entry.get("title"))
            author = _normalize_text(entry.get("author"))
            if title or author:
                candidate_indices = [
                    index for index, record in enumerate(records)
                    if (not title or _normalize_text(record.get("title")) == title)
                    and (not author or _normalize_text(record.get("author")) == author)
                ]
        available = [index for index in candidate_indices if index not in used_records]
        if len(available) == 1:
            index = available[0]
            matches[index] = entry
            used_records.add(index)
        elif len(available) > 1:
            edition_id = entry.get("edition_id")
            narrowed = [
                index for index in available
                if edition_id is not None and records[index].get("edition_id") == edition_id
            ]
            if len(narrowed) == 1:
                matches[narrowed[0]] = entry
                used_records.add(narrowed[0])
            else:
                warnings.append(
                    f"labels work {entry['work_id']!r} matched multiple reports ambiguously; not joined"
                )
                unmatched.append(entry)
        else:
            warnings.append(f"labels work {entry['work_id']!r} has no matching ECO report")
            unmatched.append(entry)
    return matches, unmatched, warnings


def _merge_metadata(record: dict[str, Any], entry: dict[str, Any]) -> None:
    record["_derived_work_id"] = record["work_id"]
    record["_derived_edition_id"] = record["edition_id"]
    record["work_id"] = entry["work_id"]
    if entry.get("edition_id"):
        record["edition_id"] = entry["edition_id"]
    for field_name in (
        "title",
        "author",
        "language",
        "publication_year",
        "period",
        "genre",
        "edition",
        "translator",
        "source",
        "license",
        "provenance",
        "word_count",
    ):
        value = entry.get(field_name)
        if value is not None and value != "":
            if field_name in {"title", "author", "language"} and record.get(field_name):
                if _normalize_text(record.get(field_name)) != _normalize_text(value):
                    flag = f"metadata_mismatch_{field_name}"
                    if flag not in record["comparability_flags"]:
                        record["comparability_flags"].append(flag)
                        record["comparability_flags"].sort()
            record[field_name] = value
    record["labels"] = entry["labels"]
    record["flags"] = dict(entry.get("flags", {}))
    for flag, active in sorted(entry.get("flags", {}).items()):
        if active and flag not in record["comparability_flags"]:
            record["comparability_flags"].append(flag)
    record["comparability_flags"] = sorted(set(record["comparability_flags"]))
    if entry.get("exclude_from_modeling"):
        record["excluded"] = True
        reason = entry.get("exclusion_reason") or "excluded_by_labels_metadata"
        record["exclusion_reasons"] = sorted(set(record["exclusion_reasons"] + [str(reason)]))
    for target, label in entry["labels"].items():
        if label.get("value") is not None and target == "literary_merit":
            source = str(label.get("source", "")).casefold()
            if "goodreads" in source or "reader rating" in source:
                message = (
                    "literary_merit label cites a reader-rating source; keep reader reception "
                    "separate from literary merit"
                )
                if message not in record["warnings"]:
                    record["warnings"].append(message)


def _add_label_only_records(
    records: list[dict[str, Any]],
    unmatched: list[dict[str, Any]],
) -> None:
    for entry in unmatched:
        record_id = "book-label-" + _short_hash(
            f"{entry['work_id']}|{entry.get('edition_id') or ''}"
        )
        record = {
            "record_id": record_id,
            "work_id": entry["work_id"],
            "edition_id": entry.get("edition_id") or "edition-" + _short_hash(record_id),
            "title": entry.get("title"),
            "author": entry.get("author"),
            "language": entry.get("language"),
            "publication_year": entry.get("publication_year"),
            "period": entry.get("period"),
            "genre": entry.get("genre"),
            "edition": entry.get("edition"),
            "translator": entry.get("translator"),
            "source": entry.get("source"),
            "license": entry.get("license"),
            "provenance": entry.get("provenance"),
            "word_count": entry.get("word_count"),
            "report_path": None,
            "report_sha256": None,
            "eco_version": None,
            "schema_version": None,
            "input_hash": None,
            "config_hash": None,
            "analysis_config_hash": None,
            "analysis_timestamp": None,
            "enabled_analyzers": [],
            "excluded_metrics": [],
            "document_id": None,
            "report_warnings": [],
            "metric_warnings": [],
            "metric_versions": {},
            "metric_ids": [],
            "features": {},
            "labels": entry["labels"],
            "flags": dict(entry.get("flags", {})),
            "comparability_flags": sorted(
                {flag for flag, active in entry.get("flags", {}).items() if active}
                | {"missing_report_for_labels"}
            ),
            "excluded": True,
            "exclusion_reasons": ["missing_report_for_labels"],
            "warnings": [],
        }
        records.append(record)


def _detect_duplicates(records: list[dict[str, Any]]) -> list[str]:
    warnings: list[str] = []
    seen: dict[tuple[str, str], str] = {}
    for record in sorted(records, key=lambda item: (item.get("report_path") or "", item["record_id"])):
        if record.get("excluded") and not record.get("input_hash"):
            continue
        key = (str(record.get("input_hash") or ""), str(record.get("document_id") or ""))
        if not key[0]:
            continue
        if key in seen:
            reason = f"duplicate_input_hash:{key[0][:12]}"
            if reason not in record["exclusion_reasons"]:
                record["exclusion_reasons"].append(reason)
                record["exclusion_reasons"].sort()
            record["excluded"] = True
            message = (
                f"duplicate report input hash {key[0][:12]} for {record['record_id']} "
                f"and {seen[key]}"
            )
            if message not in warnings:
                warnings.append(message)
        else:
            seen[key] = record["record_id"]
    return warnings


def _profile_key(record: dict[str, Any]) -> tuple[Any, ...]:
    return (
        record.get("schema_version"),
        record.get("language"),
        record.get("analysis_config_hash"),
        tuple(record.get("metric_ids", [])),
        tuple(sorted((record.get("metric_versions") or {}).items())),
        tuple(record.get("enabled_analyzers", [])),
        tuple(record.get("excluded_metrics", [])),
    )


def _apply_profile_compatibility(records: list[dict[str, Any]]) -> tuple[dict[str, Any] | None, list[str]]:
    warnings: list[str] = []
    candidates = [
        record for record in records
        if not record.get("excluded") and record.get("metric_ids")
    ]
    if not candidates:
        return None, warnings
    counts = Counter(_profile_key(record) for record in candidates)
    dominant_key = sorted(counts.items(), key=lambda item: (-item[1], repr(item[0])))[0][0]
    dominant = {
        "schema_version": dominant_key[0],
        "language": dominant_key[1],
        "analysis_config_hash": dominant_key[2],
        "metric_ids": list(dominant_key[3]),
        "metric_versions": dict(dominant_key[4]),
        "enabled_analyzers": list(dominant_key[5]),
        "excluded_metrics": list(dominant_key[6]),
        "record_count": counts[dominant_key],
    }
    for record in records:
        if record.get("excluded") or not record.get("metric_ids"):
            continue
        key = _profile_key(record)
        if key == dominant_key:
            continue
        flags: list[str] = []
        if record.get("language") != dominant_key[1]:
            flags.append("language_mismatch")
        if record.get("analysis_config_hash") != dominant_key[2]:
            flags.append("analysis_config_mismatch")
        if tuple(record.get("metric_ids", [])) != dominant_key[3]:
            record_metrics = set(record.get("metric_ids", []))
            dominant_metrics = set(dominant_key[3])
            if record_metrics < dominant_metrics:
                flags.append("partial_report:missing_metrics")
            else:
                flags.append("metric_set_mismatch")
        if tuple(sorted((record.get("metric_versions") or {}).items())) != dominant_key[4]:
            flags.append("metric_version_mismatch")
        if tuple(record.get("enabled_analyzers", [])) != dominant_key[5]:
            flags.append("analyzer_set_mismatch")
        if tuple(record.get("excluded_metrics", [])) != dominant_key[6]:
            flags.append("excluded_metric_set_mismatch")
        if not flags:
            flags.append("incomparable_profile")
        for flag in flags:
            if flag not in record["comparability_flags"]:
                record["comparability_flags"].append(flag)
        record["comparability_flags"] = sorted(set(record["comparability_flags"]))
        record["excluded"] = True
        record["exclusion_reasons"] = sorted(set(record["exclusion_reasons"] + flags))
        warnings.append(
            f"{record.get('report_path')}: excluded from combined profile ({', '.join(flags)})"
        )
    return dominant, warnings


def _label_csv_columns() -> list[str]:
    columns: list[str] = []
    for target in TARGETS:
        for field in ("value", "source", "collection_date", "sample_size", "confidence", "provenance", "usable"):
            columns.append(f"label_{target}_{field}")
    return columns


def _csv_value(value: Any) -> Any:
    if value is None:
        return ""
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    if isinstance(value, bool):
        return "true" if value else "false"
    return value


def _feature_csv_rows(records: list[dict[str, Any]], feature_columns: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for record in sorted(records, key=lambda item: (item["work_id"], item["record_id"])):
        row: dict[str, Any] = {}
        for field in BASE_CSV_FIELDS:
            row[field] = _csv_value(record.get(field))
        for target in TARGETS:
            label = (record.get("labels") or {}).get(target) or {}
            for field in ("value", "source", "collection_date", "sample_size", "confidence", "provenance", "usable"):
                row[f"label_{target}_{field}"] = _csv_value(label.get(field))
        for feature in feature_columns:
            row[feature] = record.get("features", {}).get(feature, "")
        rows.append(row)
    return rows


def _feature_group(feature_name: str) -> str:
    name = feature_name
    if name.startswith("section."):
        name = name[len("section."):]
    if name.startswith("sentence."):
        return "stylistic_control_and_rhythm"
    if name.startswith(("paragraph.", "dialogue.")):
        return "paragraph_structure"
    if name.startswith("lexical."):
        return "lexical_profile"
    if name.startswith("repetition."):
        return "concision_and_redundancy"
    if name.startswith("readability."):
        return "readability"
    if name.startswith("syntax."):
        return "syntax"
    return "other"


def _feature_groups(feature_columns: list[str]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for feature in feature_columns:
        groups.setdefault(_feature_group(feature), []).append(feature)
    return {key: sorted(values) for key, values in sorted(groups.items())}


def _descriptive_feature_summary(
    records: list[dict[str, Any]],
    feature_columns: list[str],
) -> dict[str, dict[str, Any]]:
    included = [record for record in records if not record.get("excluded")]
    summary: dict[str, dict[str, Any]] = {}
    for feature in feature_columns:
        values = [
            float(record["features"][feature])
            for record in included
            if _is_number((record.get("features") or {}).get(feature))
        ]
        if not values:
            summary[feature] = {"n": 0, "missing": len(included), "mean": None, "min": None, "max": None, "stddev": None}
            continue
        mean = sum(values) / len(values)
        variance = sum((value - mean) ** 2 for value in values) / len(values)
        summary[feature] = {
            "n": len(values),
            "missing": len(included) - len(values),
            "mean": round(mean, 6),
            "min": min(values),
            "max": max(values),
            "stddev": round(variance ** 0.5, 6),
        }
    return summary


def render_dataset_summary(manifest: dict[str, Any], records: list[dict[str, Any]]) -> str:
    lines = [
        "# ECO book-level feature dataset",
        "",
        f"- Generated (UTC): `{manifest['generated_at']}`",
        f"- ECO version: `{manifest['eco_version']}`",
        f"- Schema version: `{manifest['schema_version']}`",
        f"- Reports: {manifest['counts']['reports_scanned']} scanned, {manifest['counts']['records']} records",
        f"- Included records: {manifest['counts']['included_records']}",
        f"- Excluded records: {manifest['counts']['excluded_records']}",
    ]
    if manifest.get("labels"):
        lines.append(f"- Labels/metadata: `{manifest['labels']['path']}` (`{manifest['labels']['sha256']}`)")
    else:
        lines.append("- Labels/metadata: not supplied")
    lines.extend(
        [
            "",
            "Literary merit, reader reception, and critical recognition are separate targets. "
            "No composite literary-quality score is produced.",
            "",
        ]
    )
    if manifest.get("dominant_profile"):
        profile = manifest["dominant_profile"]
        lines.extend(
            [
                "## Dominant report profile",
                "",
                f"- Schema: `{profile['schema_version']}`",
                f"- Language: `{profile['language']}`",
                f"- Metric IDs: {len(profile['metric_ids'])}",
                f"- Enabled analyzers: {', '.join(profile['enabled_analyzers']) or '(none)'}",
                f"- Records matching profile: {profile['record_count']}",
                "",
            ]
        )
    if manifest.get("warnings"):
        lines.extend(["## Warnings", ""])
        lines.extend(f"- {warning}" for warning in manifest["warnings"])
        lines.append("")
    excluded = [record for record in records if record.get("excluded")]
    if excluded:
        lines.extend(["## Excluded records", ""])
        lines.extend(["| Record | Report | Reasons |", "|---|---|---|"])
        for record in sorted(excluded, key=lambda item: item["record_id"]):
            reasons = "; ".join(record.get("exclusion_reasons", []))
            lines.append(
                f"| `{record['record_id']}` | {record.get('report_path') or '(none)'} | {reasons} |"
            )
        lines.append("")
    lines.extend(["## Label coverage", "", "| Target | Labeled records | Usable records |", "|---|---:|---:|"])
    for target in TARGETS:
        labeled = sum(
            1 for record in records
            if ((record.get("labels") or {}).get(target) or {}).get("value") is not None
        )
        usable = sum(
            1 for record in records
            if ((record.get("labels") or {}).get(target) or {}).get("value") is not None
            and ((record.get("labels") or {}).get(target) or {}).get("usable")
            and not record.get("excluded")
        )
        lines.append(f"| {target} | {labeled} | {usable} |")
    lines.extend(
        [
            "",
            "## Outputs",
            "",
            "- `feature_table.json` — full joined records with nested provenance and labels.",
            "- `feature_table.csv` — flat tabular feature/label table.",
            "- `manifest.json` — source report hashes, compatibility profile, exclusions, and warnings.",
            "- `summary.md` — this summary.",
            "",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"


def build_book_dataset(
    reports_path: str | Path,
    output_dir: str | Path,
    *,
    labels_path: str | Path | None = None,
    overwrite: bool = False,
) -> dict[str, Any]:
    output = Path(output_dir)
    if output.exists() and not overwrite:
        raise FileExistsError(
            f"refusing to overwrite existing dataset directory: {output} (use --force)"
        )
    raw_records, source_entries, warnings, reports_root = import_reports(reports_path)

    labels_info: dict[str, Any] | None = None
    unmatched_entries: list[dict[str, Any]] = []
    if labels_path is not None:
        labels_file = Path(labels_path)
        label_entries, labels_digest = load_book_labels(labels_file)
        matches, unmatched_entries, label_warnings = _match_label_entries(
            raw_records, label_entries, labels_file
        )
        warnings.extend(label_warnings)
        for index, entry in matches.items():
            _merge_metadata(raw_records[index], entry)
        for index, record in enumerate(raw_records):
            if index not in matches and not record.get("excluded"):
                flag = "missing_label_metadata"
                if flag not in record["comparability_flags"]:
                    record["comparability_flags"].append(flag)
                    record["comparability_flags"].sort()
        _add_label_only_records(raw_records, unmatched_entries)
        labels_info = {
            "path": str(labels_file),
            "sha256": labels_digest,
            "entries": len(label_entries),
            "matched": len(matches),
            "unmatched": len(unmatched_entries),
        }
    else:
        for record in raw_records:
            if not record.get("excluded"):
                flag = "missing_label_metadata"
                if flag not in record["comparability_flags"]:
                    record["comparability_flags"].append(flag)
                    record["comparability_flags"].sort()

    warnings.extend(_detect_duplicates(raw_records))
    dominant, profile_warnings = _apply_profile_compatibility(raw_records)
    warnings.extend(profile_warnings)

    for record in raw_records:
        if record.get("flags"):
            for flag, active in sorted(record["flags"].items()):
                if active and flag not in record["comparability_flags"]:
                    record["comparability_flags"].append(flag)
            record["comparability_flags"] = sorted(set(record["comparability_flags"]))
        if record.get("excluded"):
            continue
        if not record.get("title") and "missing_title" not in record["comparability_flags"]:
            record["comparability_flags"].append("missing_title")
        if not record.get("author") and "missing_author" not in record["comparability_flags"]:
            record["comparability_flags"].append("missing_author")
        if record.get("comparability_flags"):
            record["comparability_flags"] = sorted(set(record["comparability_flags"]))

    for record in raw_records:
        record.pop("_document_metadata", None)
        record.pop("_report_abs", None)
        record.pop("_derived_work_id", None)
        record.pop("_derived_edition_id", None)

    records = sorted(raw_records, key=lambda item: (item["work_id"], item["record_id"]))
    feature_column_set: set[str] = set()
    for record in records:
        for feature, value in record.get("features", {}).items():
            if _is_number(value):
                feature_column_set.add(feature)
    feature_columns = sorted(feature_column_set)
    feature_groups = _feature_groups(feature_columns)
    included = [record for record in records if not record.get("excluded")]
    excluded = [record for record in records if record.get("excluded")]
    manifest: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "eco_version": __version__,
        "generated_at": utc_now_iso(),
        "reports_root": str(reports_root),
        "reports": source_entries,
        "labels": labels_info,
        "dominant_profile": dominant,
        "feature_columns": feature_columns,
        "feature_groups": feature_groups,
        "feature_summary": _descriptive_feature_summary(records, feature_columns),
        "label_targets": list(TARGETS),
        "counts": {
            "reports_scanned": len(source_entries),
            "records": len(records),
            "included_records": len(included),
            "excluded_records": len(excluded),
            "features": len(feature_columns),
        },
        "exclusions": [
            {
                "record_id": record["record_id"],
                "report_path": record.get("report_path"),
                "reasons": record.get("exclusion_reasons", []),
            }
            for record in excluded
        ],
        "warnings": sorted(set(warnings)),
        "notes": [
            "One record represents one analyzed work/edition document.",
            "Reports with malformed, partial, duplicate, or incomparable profiles are retained and flagged, not silently combined.",
            "Literary merit, reader reception, and critical recognition are separate label targets.",
            "Raw analysis reports remain immutable; this dataset is derived and reproducible.",
        ],
    }
    table = {
        "schema_version": SCHEMA_VERSION,
        "eco_version": __version__,
        "label_targets": list(TARGETS),
        "feature_columns": feature_columns,
        "feature_groups": feature_groups,
        "records": records,
    }
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "feature_table.json", table, overwrite=overwrite)
    write_json(output / "manifest.json", manifest, overwrite=overwrite)
    fieldnames = BASE_CSV_FIELDS + _label_csv_columns() + feature_columns
    write_csv(
        output / "feature_table.csv",
        _feature_csv_rows(records, feature_columns),
        fieldnames,
        overwrite=overwrite,
    )
    write_text(output / "summary.md", render_dataset_summary(manifest, records), overwrite=overwrite)
    return {"manifest": manifest, "table": table, "output_dir": str(output)}


def load_book_dataset(dataset_path: str | Path) -> tuple[dict[str, Any], dict[str, Any], str, Path]:
    path = Path(dataset_path)
    if path.is_dir():
        table_path = path / "feature_table.json"
        manifest_path = path / "manifest.json"
    elif path.name == "feature_table.json":
        table_path = path
        manifest_path = path.parent / "manifest.json"
    else:
        table_path = path
        manifest_path = path.parent / "manifest.json"
    if not table_path.exists():
        raise DatasetError(f"feature table not found: {table_path}")
    try:
        table = read_json(table_path)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise DatasetError(f"cannot read feature table {table_path}: {exc}") from exc
    if not isinstance(table, dict) or not isinstance(table.get("records"), list):
        raise DatasetError("feature table must be an object with a records list")
    manifest: dict[str, Any] = {}
    if manifest_path.exists():
        try:
            loaded = read_json(manifest_path)
            if isinstance(loaded, dict):
                manifest = loaded
        except (OSError, json.JSONDecodeError, UnicodeDecodeError):
            manifest = {}
    table_digest = sha256_file(table_path)[0]
    return table, manifest, table_digest, table_path
