#!/usr/bin/env python3
"""Reproducible FabulaNet research workflow for ECO Phase 5B.

The tool is standard-library-only. It downloads or accepts a local FabulaNet
dataset file, inventories it, documents targets, builds an ECO/FabulaNet feature
crosswalk, matches the committed ECO reports corpus, and runs only the descriptive
comparisons that the verified matched sample can support.

FabulaNet is a research reference/comparison dataset, not ground truth. Target
families are never collapsed into one literary-quality label, missing labels are
never treated as negatives, and no causal or universal-quality claim is made.
"""

from __future__ import annotations

import argparse
import html
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from fabula_io import (  # noqa: E402
    DEFAULT_DATASET_CACHE,
    DEFAULT_MANUAL_MATCHES,
    DEFAULT_RESULTS,
    EXPERIMENT_DIR,
    MATCH_FIELDS,
    MIN_ELIGIBLE_MATCHED_WORKS,
    REPO_ROOT,
    TARGET_FAMILIES,
    download_dataset,
    is_number,
    json_safe,
    load_dataset,
    load_manual_matches,
    match_reports,
    mean,
    median,
    normalize_text,
    quantile,
    round_value,
    sha256_file,
    stddev,
    to_float,
)
from fabula_specs import (  # noqa: E402
    CROSSWALK_FIELDS,
    TARGET_SPECS,
    build_crosswalk_rows,
    target_spec_map,
)
from eco.benchmark.dataset import import_reports  # noqa: E402
from eco.benchmark.metrics import spearman_rank_correlation  # noqa: E402
from eco.storage.json import write_csv, write_json, write_text  # noqa: E402


# ---------------------------------------------------------------------------
# Inventory and target statistics


def _column_type(values: list[Any]) -> str:
    non_missing = [value for value in values if value is not None and value != ""]
    if not non_missing:
        return "empty"
    if all(is_number(value) for value in non_missing):
        return "numeric"
    if all(isinstance(value, bool) for value in non_missing):
        return "boolean"
    if all(isinstance(value, (list, dict)) for value in non_missing):
        return "list_or_dict"
    text_values = [str(value) for value in non_missing]
    if all(text.strip().startswith("{") and text.strip().endswith("}") for text in text_values):
        return "dict_string"
    if all(text.strip().startswith("[") and text.strip().endswith("]") for text in text_values):
        return "list_string"
    numeric_like = sum(1 for value in non_missing if to_float(value) is not None)
    if numeric_like == len(non_missing):
        return "numeric_string"
    if len(set(text_values)) <= max(20, len(text_values) // 20):
        return "categorical"
    return "text"


def build_inventory(
    rows: list[dict[str, Any]],
    dataset_path: str | Path,
    *,
    source_info: dict[str, Any] | None = None,
) -> dict[str, Any]:
    path = Path(dataset_path)
    digest, size = sha256_file(path)
    columns = list(rows[0].keys()) if rows else []
    row_count = len(rows)
    columns_info: list[dict[str, Any]] = []
    for index, column in enumerate(columns):
        values = [row.get(column) for row in rows]
        non_missing = [value for value in values if value is not None and value != ""]
        missing = row_count - len(non_missing)
        inferred = _column_type(values)
        entry: dict[str, Any] = {
            "position": index + 1,
            "name": column,
            "inferred_type": inferred,
            "non_missing": len(non_missing),
            "missing": missing,
            "missing_pct": round(100.0 * missing / row_count, 3) if row_count else None,
            "unique_non_missing": (
                len({json.dumps(json_safe(value), sort_keys=True) for value in non_missing})
                if non_missing and all(not isinstance(value, (list, dict)) for value in non_missing)
                else None
            ),
        }
        numeric_values = [v for v in (to_float(value) for value in non_missing) if v is not None]
        if numeric_values and len(numeric_values) == len(non_missing):
            entry["numeric_summary"] = {
                "min": round_value(min(numeric_values)),
                "max": round_value(max(numeric_values)),
                "mean": round_value(mean(numeric_values)),
                "median": round_value(median(numeric_values)),
                "stddev": round_value(stddev(numeric_values)),
            }
        columns_info.append(entry)

    def duplicate_summary(field: str) -> dict[str, Any]:
        if field not in columns:
            return {"available": False}
        values = [row.get(field) for row in rows if row.get(field) not in (None, "")]
        counts = Counter(str(value) for value in values)
        duplicates = [
            {"value": key, "count": count}
            for key, count in sorted(counts.items()) if count > 1
        ]
        return {
            "available": True,
            "non_missing": len(values),
            "unique": len(counts),
            "duplicate_key_count": len(duplicates),
            "duplicate_record_excess": sum(item["count"] - 1 for item in duplicates),
            "examples": duplicates[:10],
        }

    title_author = Counter()
    if "TITLE" in columns and "AUTH_LAST" in columns:
        for row in rows:
            key = (
                normalize_text(row.get("TITLE")),
                normalize_text(row.get("AUTH_FIRST")),
                normalize_text(row.get("AUTH_LAST")),
            )
            title_author[key] += 1
    title_author_dups = [
        {"title": key[0], "author": " ".join(part for part in key[1:] if part), "count": count}
        for key, count in sorted(title_author.items()) if count > 1
    ]
    target_specs = target_spec_map()
    target_coverage = {
        variable: {
            "present": variable in columns,
            "non_missing": sum(1 for row in rows if row.get(variable) not in (None, "")),
            "missing": sum(1 for row in rows if row.get(variable) in (None, "")),
            "target_family": spec["target_family"],
            "definition_status": spec["definition_status"],
        }
        for variable, spec in target_specs.items() if variable in columns
    }
    identifier_fields = [name for name in ("BOOK_ID", "FILENAME", "AUTH_ID", "GR_BOOK_ID") if name in columns]
    history = {
        "rows": row_count,
        "columns": len(columns),
        "missing_cells": sum(item["missing"] for item in columns_info),
        "total_cells": row_count * len(columns),
        "columns_with_missing": sum(1 for item in columns_info if item["missing"] > 0),
        "fully_missing_columns": [item["name"] for item in columns_info if item["non_missing"] == 0],
        "constants_or_low_variation": [
            item["name"] for item in columns_info
            if item["unique_non_missing"] is not None and item["unique_non_missing"] <= 1
        ],
    }
    from fabula_io import (
        DATASET_CITATION,
        DATASET_HANDLE,
        DATASET_LANDING_URL,
        DATASET_LICENSE,
        DATASET_MD5,
        DATASET_URL,
        DATASET_VERSION,
    )
    return {
        "schema_version": "0.1",
        "generated_by": "experiments/fabulanet/scripts/fabulanet_tool.py",
        "dataset": {
            "version": DATASET_VERSION,
            "handle": DATASET_HANDLE,
            "source_url": DATASET_URL,
            "landing_url": DATASET_LANDING_URL,
            "license": DATASET_LICENSE,
            "citation": DATASET_CITATION,
            "local_path": str(path),
            "sha256": digest,
            "md5_expected": DATASET_MD5,
            "bytes": size,
            **(source_info or {}),
        },
        "history": history,
        "columns": columns_info,
        "identifier_fields": identifier_fields,
        "duplicates": {
            "BOOK_ID": duplicate_summary("BOOK_ID"),
            "FILENAME": duplicate_summary("FILENAME"),
            "GR_BOOK_ID": duplicate_summary("GR_BOOK_ID"),
            "TITLE_AUTHOR": {
                "available": "TITLE" in columns,
                "unique": len(title_author),
                "duplicate_key_count": len(title_author_dups),
                "duplicate_record_excess": sum(item["count"] - 1 for item in title_author_dups),
                "examples": title_author_dups[:10],
            },
        },
        "target_coverage": target_coverage,
        "notes": [
            "Dataset row-level values are not committed to the repository; this inventory contains schema and completeness metadata only.",
            "Some columns present in the workbook are undocumented in corpus_description.md and are marked unresolved in the crosswalk.",
            "Blank target cells are preserved as missing values, never converted to zero/negative labels.",
            "The workbook has 9,089 data rows; project narrative text mentions 'more than 9000'/'9088' novels. The exact downloaded file is the source of truth.",
        ],
    }


def render_inventory_markdown(inventory: dict[str, Any]) -> str:
    ds = inventory["dataset"]
    history = inventory["history"]
    lines = [
        "# FabulaNet dataset inventory",
        "",
        f"- Dataset: {ds['version']}",
        f"- Handle: [{ds['handle']}]({ds['landing_url']})",
        f"- Downloaded file: `{Path(ds['local_path']).name}` ({ds['bytes']:,} bytes)",
        f"- SHA-256: `{ds['sha256']}`",
        f"- License: {ds['license']}",
        f"- Rows: {history['rows']:,}; columns: {history['columns']}",
        f"- Missing cells: {history['missing_cells']:,} / {history['total_cells']:,}",
        f"- Columns with missing values: {history['columns_with_missing']}",
        "",
        "## Identifiers and duplicates",
        "",
    ]
    for key, value in inventory["duplicates"].items():
        if not value.get("available"):
            lines.append(f"- **{key}**: not available")
            continue
        lines.append(
            f"- **{key}**: {value['unique']:,} unique keys; "
            f"{value['duplicate_key_count']} duplicate keys / {value['duplicate_record_excess']} excess records"
        )
        for example in value.get("examples", [])[:3]:
            lines.append(f"  - `{example}`")
    lines.extend([
        "",
        "## Target coverage",
        "",
        "| Variable | Target family | Non-missing | Missing | Definition |",
        "|---|---|---:|---:|---|",
    ])
    for variable, info in inventory["target_coverage"].items():
        lines.append(
            f"| `{variable}` | {info['target_family']} | {info['non_missing']:,} | "
            f"{info['missing']:,} | {info['definition_status']} |"
        )
    lines.extend([
        "",
        "## Columns",
        "",
        "| # | Column | Type | Missing | Missing % | Unique | Notes |",
        "|---:|---|---|---:|---:|---:|---|",
    ])
    for col in inventory["columns"]:
        note = ""
        if col["missing"] == history["rows"]:
            note = "fully missing"
        elif col["unique_non_missing"] is not None and col["unique_non_missing"] <= 1:
            note = "constant/<=1 unique non-missing"
        lines.append(
            f"| {col['position']} | `{col['name']}` | {col['inferred_type']} | {col['missing']:,} | "
            f"{col['missing_pct']}% | {col['unique_non_missing'] if col['unique_non_missing'] is not None else ''} | {note} |"
        )
    lines.extend(["", "## Notes", ""])
    lines.extend(f"- {note}" for note in inventory["notes"])
    lines.append("")
    return "\n".join(lines)


def compute_target_statistics(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    stats: list[dict[str, Any]] = []
    for spec in TARGET_SPECS:
        variable = spec["variable"]
        if not rows or variable not in rows[0]:
            continue
        raw_values = [row.get(variable) for row in rows]
        non_missing_raw = [value for value in raw_values if value is not None and value != ""]
        missing = len(rows) - len(non_missing_raw)
        entry: dict[str, Any] = {
            "variable": variable,
            "target_family": spec["target_family"],
            "construct": spec["construct"],
            "definition_status": spec["definition_status"],
            "variable_type": spec["variable_type"],
            "support_field": spec["support_field"] or "",
            "author_or_title_level": spec["author_or_title_level"],
            "primary_analysis_candidate": spec["primary_analysis_candidate"],
            "n_total": len(rows),
            "n_non_missing": len(non_missing_raw),
            "n_missing": missing,
            "missing_pct": round(100.0 * missing / len(rows), 3) if rows else None,
            "positive_count": "",
            "positive_rate": "",
            "mean": "",
            "median": "",
            "stddev": "",
            "min": "",
            "max": "",
            "p25": "",
            "p75": "",
            "support_mean": "",
            "support_median": "",
            "support_min": "",
            "support_max": "",
            "support_missing": "",
            "caveats": spec["caveats"],
        }
        if spec["variable_type"] == "binary":
            positives = sum(1 for value in non_missing_raw if to_float(value) == 1.0)
            entry["positive_count"] = positives
            entry["positive_rate"] = round(positives / len(non_missing_raw), 6) if non_missing_raw else ""
        numeric = [v for v in (to_float(value) for value in non_missing_raw) if v is not None]
        if numeric:
            entry["mean"] = round_value(mean(numeric))
            entry["median"] = round_value(median(numeric))
            entry["stddev"] = round_value(stddev(numeric))
            entry["min"] = round_value(min(numeric))
            entry["max"] = round_value(max(numeric))
            entry["p25"] = round_value(quantile(numeric, 0.25))
            entry["p75"] = round_value(quantile(numeric, 0.75))
        support_field = spec.get("support_field")
        if support_field and support_field in rows[0]:
            support_values = [
                v for v in (to_float(row.get(support_field)) for row in rows) if v is not None
            ]
            entry["support_missing"] = len(rows) - len(support_values)
            if support_values:
                entry["support_mean"] = round_value(mean(support_values))
                entry["support_median"] = round_value(median(support_values))
                entry["support_min"] = round_value(min(support_values))
                entry["support_max"] = round_value(max(support_values))
        stats.append(entry)
    dictionary = {
        "schema_version": "0.1",
        "note": (
            "Targets are kept separate by family. No single composite FabulaNet quality label is created. "
            "Missing labels are missing, not negative labels; per-target analyses use pairwise complete cases."
        ),
        "target_families": {
            "reader_reception": "Crowd ratings, rating counts, bestseller/market reception, crowd-curated lists. Noisy audience-dependent reception, not literary merit.",
            "critical_recognition": "Library holdings, juried/industry awards, translations, and author-level recognition signals. Institutional/critical attention, not intrinsic quality or literary merit.",
            "canonisation": "Presence on anthologies, syllabi, and publisher canon lists. Selective institutional canon signals with author/title-level mixing.",
        },
        "targets": [
            {
                **spec,
                "provenance": "FabulaNet/Chicago Corpus corpus_description.md and CLARIN dataset record",
                "missing_data_rule": "Retain as missing; never encode missing as 0/negative; pairwise complete cases per target.",
            }
            for spec in TARGET_SPECS
        ],
    }
    return stats, dictionary


TARGET_STATISTICS_FIELDS = [
    "variable", "target_family", "construct", "definition_status", "variable_type",
    "support_field", "author_or_title_level", "primary_analysis_candidate",
    "n_total", "n_non_missing", "n_missing", "missing_pct", "positive_count",
    "positive_rate", "mean", "median", "stddev", "min", "max", "p25", "p75",
    "support_mean", "support_median", "support_min", "support_max", "support_missing", "caveats",
]


def render_sampling_bias_note(rows: list[dict[str, Any]]) -> str:
    decades = Counter(str(row.get("DECADE")) for row in rows if row.get("DECADE") not in (None, ""))
    years = [v for v in (to_float(row.get("PUBL_DATE")) for row in rows) if v is not None]
    authors = set()
    for row in rows:
        key = normalize_text(row.get("AUTH_LAST")) + "|" + normalize_text(row.get("AUTH_FIRST"))
        if key != "|":
            authors.add(key)
    genre_missing = sum(1 for row in rows if row.get("GENRE") in (None, ""))
    lines = [
        "# Sampling and selection-bias note",
        "",
        "The FabulaNet Literary Quality Dataset distributes measurements and reception/recognition proxies",
        "derived from the Chicago Corpus; it does **not** distribute the underlying novel texts. The corpus",
        "was assembled from US-published novels (1880-2000) selected using WorldCat library holdings,",
        "favouring titles with more holdings. That selection mechanism is not neutral: library holdings",
        "reflect availability, age, language, cataloguing, and collection policy as well as reputation.",
        "",
        f"In the downloaded workbook ({len(rows):,} rows):",
        "",
        f"- Publication years span {int(min(years)) if years else 'unknown'}–{int(max(years)) if years else 'unknown'}.",
        f"- Distinct author name keys: {len(authors):,} (many authors contribute multiple titles; analyses should group by author).",
        "- Decade counts: " + ", ".join(f"{decade}={count}" for decade, count in sorted(decades.items())),
        f"- `GENRE` is blank for {genre_missing:,} rows; genre metadata is incomplete and coded, so it cannot be treated as a complete confounder.",
        "",
        "## Bias and interpretation risks",
        "",
        "1. **Library-holdings selection:** books with few holdings are less likely to enter the corpus; high-holding books may reflect popularity, institutional access, or age rather than literary merit.",
        "2. **Geographic/linguistic scope:** the corpus targets 19th/20th-century US-published English-language novels; conclusions do not automatically transfer to other languages, periods, or forms (short stories, plays, poetry).",
        "3. **Survivorship and award coverage:** awards and canonical lists are selective institutional signals and their coverage varies by period and genre. Missing award cells are not negatives.",
        "4. **Edition/paratext variation:** word counts and linguistic features depend on the source edition and preprocessing; title-level matching does not prove the same edition as an ECO report.",
        "5. **Target non-independence:** ratings, bestseller lists, library holdings, awards, and canon lists are correlated but measure different things. They must not be collapsed into one 'quality' label.",
        "6. **Author-level clustering:** many titles share authors; any resampling or uncertainty estimate must respect author groups instead of treating all rows as independent.",
        "7. **No human literary-merit labels:** the dataset contains reception/recognition proxies, not independent human rubric assessments of literary merit.",
        "",
        "The dataset is released under CC BY-NC-ND 4.0. Raw files and bulk derived tables are not committed",
        "to ECO; scripts download or accept a local user-supplied copy and keep outputs reproducible.",
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Report rendering for matching/descriptive comparison


def render_match_report(report: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    lines = [
        "# FabulaNet ↔ ECO report-corpus match report",
        "",
        f"- Total ECO report documents scanned: {report['total_report_records']}",
        f"- Candidate-pool documents (non-excluded with title/author): {report['candidate_pool_records']}",
        f"- Manual verification file: `{report.get('manual_verification_file') or '(none)'}`",
        f"- Verified matches: {report['status_counts_all'].get('verified', 0)}",
        f"- Match rate (candidate pool): {report['match_rate_candidate_pool']}",
        f"- Eligible for descriptive comparison: {report['eligible_descriptive_count']}",
        f"- Eligible for inferential modeling: {report['eligible_inferential_count']}",
        "",
        "Fuzzy/exact candidates are never silently accepted. Missing matches are not imputed.",
        "Work identity and edition/text identity are reported separately.",
        "",
        "## Status counts (candidate pool)",
        "",
        "| Status | Count |",
        "|---|---:|",
    ]
    for status, count in report["status_counts_candidate_pool"].items():
        lines.append(f"| `{status}` | {count} |")
    lines.extend(["", "## Verified matches", ""])
    if report["verified_matches"]:
        lines.extend([
            "| ECO record | ECO title | FabulaNet BOOK_ID | FabulaNet title | Edition identity | Notes |",
            "|---|---|---|---|---|---|",
        ])
        for item in report["verified_matches"]:
            lines.append(
                f"| `{item['eco_record_id']}` | {item['eco_title']} | `{item['fabula_book_id']}` | "
                f"{item['fabula_title']} | {item['edition_identity_verified']} | {item['edition_comparability_notes']} |"
            )
    else:
        lines.append("No verified matches.")
    lines.extend(["", "## Exclusion / status reasons", "", "| Reason/status | Count |", "|---|---:|"])
    for reason, count in report["exclusion_reasons"].items():
        lines.append(f"| `{reason}` | {count} |")
    lines.extend(["", "## Audit of proposed candidates", ""])
    if report["audit_candidates"]:
        lines.extend([
            "| ECO record | ECO title | Candidate BOOK_ID | Candidate title | Method | Confidence | Final status |",
            "|---|---|---|---|---|---:|---|",
        ])
        for item in report["audit_candidates"]:
            lines.append(
                f"| `{item['eco_record_id']}` | {item['eco_title']} | `{item['candidate_book_id']}` | "
                f"{item['candidate_title']} | {item['candidate_method']} | "
                f"{item['candidate_confidence']} | {item['final_status']} |"
            )
    else:
        lines.append("No candidate matches were proposed.")
    lines.extend([
        "",
        "## Why the match rate is low",
        "",
        "The committed ECO reports are mostly pre-1924 public-domain texts, short stories, plays, poems, "
        "and a small synthetic-like Wattpad reception study. FabulaNet/Chicago covers 1880-2000 US-published "
        "novels selected via WorldCat holdings. Only title/author records present in both can match, and "
        "title-level matches still require manual edition verification.",
        "",
    ])
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Descriptive feature comparison and target associations


FEATURE_PAIR_SPECS: list[dict[str, Any]] = [
    {
        "eco_feature": "readability.flesch_reading_ease", "fabula_feature": "READABILITY_FLESCH_EASE",
        "mapping_status": "directly_comparable", "eco_unit": "score", "fabula_unit": "score",
        "notes": "Same published formula and document scope; tokenization/syllable implementation may differ.",
    },
    {
        "eco_feature": "readability.flesch_kincaid_grade", "fabula_feature": "READABILITY_FLESCH_GRADE",
        "mapping_status": "directly_comparable", "eco_unit": "grade", "fabula_unit": "grade",
        "notes": "Same published formula and document scope; syllable counter may differ.",
    },
    {
        "eco_feature": "readability.automated_readability_index", "fabula_feature": "READABILITY_ARI",
        "mapping_status": "directly_comparable", "eco_unit": "grade", "fabula_unit": "grade",
        "notes": "Same published formula and document scope; tokenization/character counting may differ.",
    },
    {
        "eco_feature": "readability.smog_index", "fabula_feature": "READABILITY_SMOG",
        "mapping_status": "directly_comparable", "eco_unit": "grade", "fabula_unit": "grade",
        "notes": "Same published formula and document scope; syllable heuristics may differ.",
    },
    {
        "eco_feature": "lexical.token_count", "fabula_feature": "WORDCOUNT",
        "mapping_status": "conceptually_related_not_equivalent", "eco_unit": "tokens", "fabula_unit": "words",
        "notes": "Different tokenization and possible edition/paratext differences; compare descriptively only.",
    },
    {
        "eco_feature": "lexical.mattr", "fabula_feature": "MSTTR-100",
        "mapping_status": "conceptually_related_not_equivalent", "eco_unit": "ratio", "fabula_unit": "ratio",
        "notes": "MATTR/MSTTR are related but use different window (ECO config default vs 100) and tokenization.",
    },
    {
        "eco_feature": "sentence.length.mean", "fabula_feature": "SENTENCE_LENGTH",
        "mapping_status": "conceptually_related_not_equivalent", "eco_unit": "tokens/sentence",
        "fabula_unit": "characters/sentence",
        "notes": "Different units and sentence segmentation; do not treat as numeric agreement.",
        "numeric_comparison_valid": False,
    },
    {
        "eco_feature": "syntax.passive_sentence_ratio", "fabula_feature": "PASSIVE_ACTIVE_RATIO",
        "mapping_status": "conceptually_related_not_equivalent", "eco_unit": "ratio", "fabula_unit": "ratio",
        "notes": "ECO heuristic passive-sentence ratio vs spaCy passive/active verb-tag ratio; not equivalent.",
        "numeric_comparison_valid": False,
    },
]

FEATURE_COMPARISON_FIELDS = [
    "eco_record_id", "eco_work_id", "eco_edition_id", "eco_title", "eco_author",
    "fabula_book_id", "fabula_title", "fabula_author", "match_status",
    "eco_feature", "fabula_feature", "mapping_status", "eco_value", "fabula_value",
    "eco_unit", "fabula_unit", "absolute_difference", "relative_difference",
    "numeric_comparison_valid", "caveats",
]

TARGET_ASSOCIATION_FIELDS = [
    "target", "target_family", "variable_type", "feature_system", "feature",
    "n_paired", "n_missing_target", "association_method", "effect_size",
    "ci_lower", "ci_upper", "raw_p_value", "adjusted_q_value", "permutations",
    "resamples", "adjustment", "warning",
]


def build_feature_comparison(
    matched_rows: list[dict[str, Any]],
    report_records: list[dict[str, Any]],
    fabula_rows: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    records_by_id = {record["record_id"]: record for record in report_records}
    fabula_by_id = {str(row.get("BOOK_ID")): row for row in fabula_rows}
    output_rows: list[dict[str, Any]] = []
    eligible = [row for row in matched_rows if row.get("eligible_for_descriptive_comparison")]
    for match in eligible:
        record = records_by_id.get(match["eco_record_id"])
        fab_row = fabula_by_id.get(str(match.get("fabula_book_id")))
        if not record or not fab_row:
            continue
        features = record.get("features") if isinstance(record.get("features"), dict) else {}
        for pair in FEATURE_PAIR_SPECS:
            eco_value = to_float(features.get(pair["eco_feature"]))
            fab_value = to_float(fab_row.get(pair["fabula_feature"]))
            numeric_valid = (
                pair.get("numeric_comparison_valid", True)
                and eco_value is not None and fab_value is not None
            )
            absolute = relative = None
            if numeric_valid and eco_value is not None and fab_value is not None:
                absolute = eco_value - fab_value
                if abs(fab_value) > 1e-12:
                    relative = absolute / fab_value
            output_rows.append({
                "eco_record_id": match["eco_record_id"],
                "eco_work_id": match.get("eco_work_id"),
                "eco_edition_id": match.get("eco_edition_id"),
                "eco_title": match.get("eco_title"),
                "eco_author": match.get("eco_author"),
                "fabula_book_id": match.get("fabula_book_id"),
                "fabula_title": match.get("fabula_title"),
                "fabula_author": match.get("fabula_author"),
                "match_status": match.get("match_status"),
                "eco_feature": pair["eco_feature"],
                "fabula_feature": pair["fabula_feature"],
                "mapping_status": pair["mapping_status"],
                "eco_value": round_value(eco_value),
                "fabula_value": round_value(fab_value),
                "eco_unit": pair["eco_unit"],
                "fabula_unit": pair["fabula_unit"],
                "absolute_difference": round_value(absolute),
                "relative_difference": round_value(relative),
                "numeric_comparison_valid": numeric_valid,
                "caveats": pair["notes"],
            })
    summary = {
        "eligible_matched_works": len(eligible),
        "paired_rows": len(output_rows),
        "directly_comparable_pairs": sum(
            1 for row in output_rows if row["mapping_status"] == "directly_comparable"
        ),
        "conceptually_related_pairs": sum(
            1 for row in output_rows
            if row["mapping_status"] == "conceptually_related_not_equivalent"
        ),
        "notes": [
            "Feature values are paired per verified matched work; unavailable values remain blank and are never imputed as zero.",
            "Directly comparable formulas still depend on implementation details (tokenization, syllable counting), so differences quantify implementation plus sample variation, not ground-truth error.",
            "Conceptually related features with different units/procedures are shown for audit but are not claimed numerically interchangeable.",
        ],
    }
    return output_rows, summary


def _grouped_permutation_p(
    xs: list[float],
    ys: list[float],
    groups: list[str],
    *,
    permutations: int,
    seed: int,
) -> float | None:
    n = len(xs)
    if n < 3 or permutations <= 0:
        return None
    observed = spearman_rank_correlation(xs, ys)
    if observed is None:
        return None
    indices_by_group: dict[str, list[int]] = defaultdict(list)
    for index, group in enumerate(groups):
        indices_by_group[group].append(index)
    rng = random.Random(seed)
    extreme = 0
    valid = 0
    group_keys = sorted(indices_by_group)
    for _ in range(permutations):
        permuted_y = list(ys)
        group_values = [[ys[i] for i in indices_by_group[key]] for key in group_keys]
        order = list(range(len(group_keys)))
        rng.shuffle(order)
        for key_index, source_index in enumerate(order):
            target_indices = indices_by_group[group_keys[key_index]]
            source_values = group_values[source_index]
            for target_index, value in zip(target_indices, source_values):
                permuted_y[target_index] = value
        rho = spearman_rank_correlation(xs, permuted_y)
        if rho is None:
            continue
        valid += 1
        if abs(rho) >= abs(observed) - 1e-12:
            extreme += 1
    return (extreme + 1) / (valid + 1) if valid else None


def _grouped_bootstrap_ci(
    xs: list[float],
    ys: list[float],
    groups: list[str],
    *,
    resamples: int,
    seed: int,
) -> tuple[float | None, float | None]:
    if len(xs) < 3 or resamples <= 0:
        return None, None
    indices_by_group: dict[str, list[int]] = defaultdict(list)
    for index, group in enumerate(groups):
        indices_by_group[group].append(index)
    group_keys = sorted(indices_by_group)
    if len(group_keys) < 2:
        return None, None
    rng = random.Random(seed)
    values: list[float] = []
    for _ in range(resamples):
        sampled_groups = [group_keys[rng.randrange(len(group_keys))] for _ in group_keys]
        sample_x: list[float] = []
        sample_y: list[float] = []
        for group in sampled_groups:
            for index in indices_by_group[group]:
                sample_x.append(xs[index])
                sample_y.append(ys[index])
        rho = spearman_rank_correlation(sample_x, sample_y)
        if rho is not None:
            values.append(rho)
    if not values:
        return None, None
    return quantile(values, 0.025), quantile(values, 0.975)


def benjamini_hochberg(p_values: list[float | None]) -> list[float | None]:
    indexed = [(index, p) for index, p in enumerate(p_values) if p is not None]
    if not indexed:
        return [None] * len(p_values)
    indexed.sort(key=lambda item: item[1])
    total = len(indexed)
    adjusted: list[float | None] = [None] * len(p_values)
    running = 1.0
    for rank in range(total - 1, -1, -1):
        index, p_value = indexed[rank]
        running = min(running, p_value * total / (rank + 1))
        adjusted[index] = min(1.0, running)
    return adjusted


def compute_target_associations(
    matched_rows: list[dict[str, Any]],
    report_records: list[dict[str, Any]],
    fabula_rows: list[dict[str, Any]],
    *,
    permutations: int = 100,
    bootstrap_resamples: int = 100,
    seed: int = 42,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    records_by_id = {record["record_id"]: record for record in report_records}
    fabula_by_id = {str(row.get("BOOK_ID")): row for row in fabula_rows}
    eligible = [row for row in matched_rows if row.get("eligible_for_descriptive_comparison")]
    target_specs = target_spec_map()
    association_rows: list[dict[str, Any]] = []

    paired_works: list[dict[str, Any]] = []
    for match in eligible:
        record = records_by_id.get(match["eco_record_id"])
        fab_row = fabula_by_id.get(str(match.get("fabula_book_id")))
        if not record or not fab_row:
            continue
        features = record.get("features") if isinstance(record.get("features"), dict) else {}
        eco_values = {
            pair["eco_feature"]: to_float(features.get(pair["eco_feature"]))
            for pair in FEATURE_PAIR_SPECS
        }
        fab_values = {name: to_float(fab_row.get(name)) for name in fab_row}
        paired_works.append({
            "record": record,
            "fabula": fab_row,
            "eco": eco_values,
            "fabula_values": fab_values,
            "author": match.get("fabula_author") or match.get("eco_author") or record.get("author"),
        })

    p_values: list[float | None] = []
    for target_var, spec in target_specs.items():
        if spec["definition_status"] != "documented":
            association_rows.append({
                "target": target_var,
                "target_family": spec["target_family"],
                "variable_type": spec["variable_type"],
                "feature_system": "fabulanet+eco",
                "feature": "",
                "n_paired": 0,
                "n_missing_target": len(eligible),
                "association_method": "not_evaluated",
                "effect_size": None,
                "ci_lower": None,
                "ci_upper": None,
                "raw_p_value": None,
                "adjusted_q_value": None,
                "permutations": permutations,
                "resamples": bootstrap_resamples,
                "adjustment": "none",
                "warning": "target definition unresolved in corpus documentation; not evaluated",
            })
            p_values.append(None)
            continue
        for pair in FEATURE_PAIR_SPECS:
            for system, feature_name, value_key in (
                ("eco", pair["eco_feature"], "eco"),
                ("fabulanet", pair["fabula_feature"], "fabula_values"),
            ):
                xs: list[float] = []
                ys: list[float] = []
                grouped_authors: list[str] = []
                missing_target = 0
                for work in paired_works:
                    target_value = to_float(work["fabula"].get(target_var))
                    if target_value is None:
                        missing_target += 1
                        continue
                    feature_value = work[value_key].get(feature_name)
                    if feature_value is None:
                        continue
                    xs.append(feature_value)
                    ys.append(target_value)
                    grouped_authors.append(str(work["author"] or ""))
                n = len(xs)
                effect = None
                ci_lower = ci_upper = raw_p = None
                method = "spearman_rank_correlation"
                warning_parts: list[str] = []
                if n < 3:
                    warning_parts.append(
                        f"insufficient paired complete cases (n={n}; at least 3 required)"
                    )
                    method = "not_estimable"
                elif len(set(xs)) < 2 or len(set(ys)) < 2:
                    warning_parts.append("constant feature or all targets equal; association undefined")
                    method = "not_estimable"
                else:
                    effect = spearman_rank_correlation(xs, ys)
                    raw_p = _grouped_permutation_p(
                        xs, ys, grouped_authors, permutations=permutations, seed=seed
                    )
                    ci_lower, ci_upper = _grouped_bootstrap_ci(
                        xs, ys, grouped_authors, resamples=bootstrap_resamples, seed=seed
                    )
                    if len(set(grouped_authors)) < 2:
                        warning_parts.append(
                            "fewer than 2 author groups; bootstrap/permutation validity limited"
                        )
                if spec["variable_type"] == "binary":
                    warning_parts.append(
                        "binary outcome; rank correlation is a descriptive association, not a calibrated probability"
                    )
                if missing_target:
                    warning_parts.append(f"{missing_target} missing target value(s) excluded pairwise")
                association_rows.append({
                    "target": target_var,
                    "target_family": spec["target_family"],
                    "variable_type": spec["variable_type"],
                    "feature_system": system,
                    "feature": feature_name,
                    "n_paired": n,
                    "n_missing_target": missing_target,
                    "association_method": method,
                    "effect_size": round_value(effect),
                    "ci_lower": round_value(ci_lower),
                    "ci_upper": round_value(ci_upper),
                    "raw_p_value": round_value(raw_p),
                    "adjusted_q_value": None,
                    "permutations": permutations,
                    "resamples": bootstrap_resamples,
                    "adjustment": "none; exploratory univariate",
                    "warning": "; ".join(dict.fromkeys(warning_parts)),
                })
                p_values.append(raw_p)

    q_values = benjamini_hochberg(p_values)
    for row, q_value in zip(association_rows, q_values):
        row["adjusted_q_value"] = round_value(q_value)

    summary = {
        "eligible_matched_works": len(eligible),
        "paired_works_used": len(paired_works),
        "association_rows": len(association_rows),
        "estimable_rows": sum(
            1 for row in association_rows
            if row["association_method"] not in {"not_estimable", "not_evaluated"}
        ),
        "multiple_testing_correction": "Benjamini-Hochberg FDR q-values across all target×feature tests in this output.",
        "grouping": "Author-grouped permutation and bootstrap where estimable; works by the same author are not treated as independent evidence.",
        "confounder_adjustment": "Not run in the current pilot because the verified matched sample is too small.",
        "notes": [
            "No causal claim is made from observational associations.",
            "Null and not-estimable results are retained and reported.",
            "Missing labels are excluded pairwise per target and never treated as negative labels.",
        ],
    }
    return association_rows, summary


def compute_feature_redundancy(fabula_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups = {
        "stylistic_lexical": [
            "WORDCOUNT", "SENTENCE_LENGTH", "MSTTR-100", "AVG_WORDLENGTH", "BZIP_TXT",
            "BIGRAM_ENTROPY", "WORD_ENTROPY", "bigram_entropy", "word_entropy",
        ],
        "readability": [
            "READABILITY_FLESCH_GRADE", "READABILITY_FLESCH_EASE", "READABILITY_SMOG",
            "READABILITY_ARI", "READABILITY_DALE_CHALL_NEW",
        ],
        "syntax": [
            "SPACY_ADJ", "SPACY_VERB", "SPACY_NOUN", "SPACY_PRON", "SPACY_PASSIVE",
            "VERB_NOUN_RATIO", "ADV_VERB_RATIO", "NOMINAL_VERB_RATIO",
        ],
        "sentiment_arc": [
            "MEAN_SENT", "STD_SENT", "END_SENT", "BEGINNING_SENT", "HURST", "APPENT",
            "HURST_SYUZHET", "APPENT_SYUZHET",
        ],
        "perplexity": ["self_model_ppl", "gpt2_ppl", "gpt2-xl_ppl"],
    }
    rows_out: list[dict[str, Any]] = []
    for family, columns in groups.items():
        columns = [col for col in columns if fabula_rows and col in fabula_rows[0]]
        for first_index in range(len(columns)):
            for second_index in range(first_index + 1, len(columns)):
                a_name = columns[first_index]
                b_name = columns[second_index]
                xs: list[float] = []
                ys: list[float] = []
                for row in fabula_rows:
                    a = to_float(row.get(a_name))
                    b = to_float(row.get(b_name))
                    if a is None or b is None:
                        continue
                    xs.append(a)
                    ys.append(b)
                rho = spearman_rank_correlation(xs, ys) if len(xs) >= 3 else None
                if rho is None:
                    continue
                rows_out.append({
                    "feature_family": family,
                    "feature_a": a_name,
                    "feature_b": b_name,
                    "n": len(xs),
                    "spearman_rho": round_value(rho),
                    "abs_rho": round_value(abs(rho)),
                    "redundant_threshold_ge_0_8": abs(rho) >= 0.8,
                })
    rows_out.sort(
        key=lambda item: (
            -float(item["abs_rho"] or 0.0),
            item["feature_family"],
            item["feature_a"],
            item["feature_b"],
        )
    )
    return rows_out


# ---------------------------------------------------------------------------
# Simple deterministic SVG figures (stdlib-only)


def _svg_header(width: int, height: int, title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width/2}" y="24" text-anchor="middle" font-family="sans-serif" font-size="16">{html.escape(title)}</text>',
    ]


def write_missingness_svg(path: Path, rows: list[dict[str, Any]], overwrite: bool) -> None:
    width, height = 900, max(260, 40 + 22 * len(rows))
    parts = _svg_header(width, height, "FabulaNet target missingness (%)")
    max_bar = 500
    for index, row in enumerate(rows):
        y = 50 + index * 22
        pct = row.get("missing_pct") or 0.0
        parts.append(
            f'<text x="15" y="{y+12}" font-family="monospace" font-size="11">'
            f'{html.escape(str(row["variable"]))}</text>'
        )
        parts.append(f'<rect x="260" y="{y}" width="{max_bar}" height="14" fill="#eeeeee"/>')
        parts.append(
            f'<rect x="260" y="{y}" width="{max_bar * float(pct) / 100.0:.2f}" '
            'height="14" fill="#4c78a8"/>'
        )
        parts.append(
            f'<text x="{270 + max_bar}" y="{y+12}" font-family="sans-serif" font-size="11">'
            f'{float(pct):.2f}%</text>'
        )
    parts.append("</svg>")
    write_text(path, "\n".join(parts) + "\n", overwrite=overwrite)


def write_distributions_svg(path: Path, fabula_rows: list[dict[str, Any]], overwrite: bool) -> None:
    columns = [
        "READABILITY_FLESCH_EASE", "READABILITY_FLESCH_GRADE",
        "READABILITY_SMOG", "READABILITY_ARI",
    ]
    width, height = 900, 420
    parts = _svg_header(width, height, "FabulaNet readability feature distributions (all rows)")
    for panel, column in enumerate(columns):
        values = [v for v in (to_float(row.get(column)) for row in fabula_rows) if v is not None]
        x0 = 40 + (panel % 2) * 430
        y0 = 55 + (panel // 2) * 180
        parts.append(
            f'<text x="{x0}" y="{y0-8}" font-family="sans-serif" font-size="12">'
            f'{html.escape(column)} (n={len(values)})</text>'
        )
        if not values:
            parts.append(
                f'<text x="{x0}" y="{y0+30}" font-family="sans-serif" font-size="11">no values</text>'
            )
            continue
        low, high = min(values), max(values)
        bins = 20
        counts = [0] * bins
        span = high - low if high > low else 1.0
        for value in values:
            index = min(bins - 1, int((value - low) / span * bins))
            counts[index] += 1
        max_count = max(counts) or 1
        bar_width = 360 / bins
        for index, count in enumerate(counts):
            bar_height = 110 * count / max_count
            parts.append(
                f'<rect x="{x0 + index*bar_width:.2f}" y="{y0 + 120 - bar_height:.2f}" '
                f'width="{bar_width-1:.2f}" height="{bar_height:.2f}" fill="#72b7b2"/>'
            )
        parts.append(
            f'<text x="{x0}" y="{y0+136}" font-family="sans-serif" font-size="10">{low:.2f}</text>'
        )
        parts.append(
            f'<text x="{x0+330}" y="{y0+136}" font-family="sans-serif" font-size="10">{high:.2f}</text>'
        )
    parts.append("</svg>")
    write_text(path, "\n".join(parts) + "\n", overwrite=overwrite)


def write_relationships_svg(path: Path, comparison_rows: list[dict[str, Any]], overwrite: bool) -> None:
    direct = [
        row for row in comparison_rows
        if row["mapping_status"] == "directly_comparable"
        and row["eco_value"] is not None and row["fabula_value"] is not None
    ]
    width, height = 900, 360
    parts = _svg_header(width, height, "Matched-work ECO vs FabulaNet directly comparable features")
    if not direct:
        parts.append(
            '<text x="450" y="180" text-anchor="middle" font-family="sans-serif" font-size="14">'
            'No matched directly comparable feature values</text>'
        )
    else:
        colors = ["#4c78a8", "#f58518", "#e45756", "#54a24b"]
        for index, row in enumerate(direct[:12]):
            x = 120 + (index % 4) * 190
            y = 80 + (index // 4) * 80
            eco_value = float(row["eco_value"])
            fab_value = float(row["fabula_value"])
            parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{colors[index % len(colors)]}"/>')
            parts.append(
                f'<text x="{x+10}" y="{y+4}" font-family="sans-serif" font-size="10">'
                f'{html.escape(str(row["fabula_feature"]))}: ECO={eco_value:.2f}, Fab={fab_value:.2f}</text>'
            )
    parts.append("</svg>")
    write_text(path, "\n".join(parts) + "\n", overwrite=overwrite)


def write_associations_svg(path: Path, association_rows: list[dict[str, Any]], overwrite: bool) -> None:
    estimable = [row for row in association_rows if row.get("effect_size") is not None]
    width, height = 900, 260
    parts = _svg_header(width, height, "Target-feature association effects (estimable rows)")
    if not estimable:
        parts.append(
            '<text x="450" y="140" text-anchor="middle" font-family="sans-serif" font-size="14">'
            'No associations estimable: insufficient verified matched works</text>'
        )
    else:
        estimate = estimable[0]
        parts.append(
            f'<text x="40" y="70" font-family="sans-serif" font-size="12">'
            f'{html.escape(str(estimate["target"]))} × {html.escape(str(estimate["feature"]))}: '
            f'rho={estimate["effect_size"]}</text>'
        )
    parts.append("</svg>")
    write_text(path, "\n".join(parts) + "\n", overwrite=overwrite)


# ---------------------------------------------------------------------------
# Markdown reports and decision record


def render_feature_gaps(crosswalk_rows: list[dict[str, Any]]) -> str:
    direct = sorted({
        row["feature_name"] for row in crosswalk_rows
        if row["system"] == "eco" and row["mapping_status"] == "directly_comparable"
    })
    related = sorted({
        row["feature_name"] for row in crosswalk_rows
        if row["system"] == "eco" and row["mapping_status"] == "conceptually_related_not_equivalent"
    })
    lines = [
        "# Feature gaps and candidate future analyzers",
        "",
        "This file compares the documented FabulaNet feature set with ECO v0.1 deterministic",
        "metrics using `feature_crosswalk.csv`. Unresolved FabulaNet columns are listed but",
        "not treated as understood measurements.",
        "",
        "## Genuinely comparable minimal set",
        "",
        "No feature should be treated as numerically interchangeable without checking the implementation.",
        "The most defensible direct-formula comparisons at document scope are:",
        "",
        "- Flesch Reading Ease (`READABILITY_FLESCH_EASE` ↔ `readability.flesch_reading_ease`)",
        "- Flesch-Kincaid Grade (`READABILITY_FLESCH_GRADE` ↔ `readability.flesch_kincaid_grade`)",
        "- Automated Readability Index (`READABILITY_ARI` ↔ `readability.automated_readability_index`)",
        "- SMOG (`READABILITY_SMOG` ↔ `readability.smog_index`)",
        "",
        "Recommended minimal pilot comparison set (subject to verified matched works and implementation checks):",
        "the four readability formulas above, plus descriptively related lexical length/MSTTR pairs",
        "(not interchangeable), with paragraph/dialogue/repetition kept as ECO-only constructs.",
        "",
        "Directly comparable ECO constructs: " + (", ".join(direct) or "(none)") + ".",
        "Conceptually related but non-equivalent ECO constructs: " + (", ".join(related) or "(none)") + ".",
        "",
        "## ECO constructs largely absent from FabulaNet",
        "",
        "- Paragraph structure: paragraph count, words/sentences per paragraph, dialogue-tagged paragraph ratio, dialogue character ratio.",
        "- Repetition/concision: repeated content-word types, repeated n-gram types, local content-token repetition ratio, top repeated items with evidence.",
        "- Full sentence-length distribution: median, standard deviation, coefficient of variation, percentiles and histogram (FabulaNet reports characters/sentence average only).",
        "- Length-controlled lexical metrics: ECO MATTR/MTLD/hapax are related to FabulaNet MSTTR-100/TTR, but procedures differ; hapax ratio and MTLD have no documented FabulaNet equivalent.",
        "- Surface syntax diagnostics: clause-marker rate, subordinate-marker rate, adverb heuristic, sentence-opener diversity, question/exclamation ratios, commas per sentence (FabulaNet uses spaCy POS tag counts/ratios instead).",
        "- Coleman-Liau Index and ECO-only readability metadata/warnings.",
        "",
        "## FabulaNet constructs absent from ECO v0.1",
        "",
        "- Sentiment arcs and summary features: VADER/Syuzhet mean/std/begin/end sentiment, Hurst exponent, approximate entropy, 20-segment arc means.",
        "- Emotion arcs: anger/disgust/fear/anticipation/surprise/sadness/joy slope/skew/kurtosis/overall summaries (exact formulas partially unresolved in the published description).",
        "- Semantic/affective lexicon summaries: concreteness and valence/arousal/dominance means and standard deviations (unresolved in `corpus_description.md`).",
        "- Compression complexity: bzip2 compressibility of text and sentiment arcs.",
        "- Entropy and lexical diversity variants: word/bigram entropy (with duplicate-like uppercase/lowercase columns), verb/noun TTR over first 60k tokens.",
        "- Parser-based syntax: spaCy POS tag counts, nominal subjects, auxiliaries, relative clauses, negation, verb/noun and nominal/verb ratios.",
        "- Language-model perplexity: self-trained model, GPT-2, GPT-2 XL.",
        "- Additional readability: Dale-Chall revised.",
        "- Metadata/outcome fields not present in ECO reports: library holdings, awards, canon lists, translations, author PageRank, bestseller lists, rating distributions, publication/publisher metadata.",
        "",
        "## Candidate future analyzers (prioritized cautiously)",
        "",
        "These are candidates for a later architectural decision, not automatic additions to ECO:",
        "",
        "1. **Sentiment/affect progression** (sentence-level valence and beginning/ending summaries): useful for testing target-specific reception associations, but lexicon-dependent and language-specific; would need evidence spans and language declaration.",
        "2. **Emotion arc and semantic category profiles** (NRC/VAD or Roget/WordNet): high dimensionality and external-resource licensing/model dependence; only pursue after matched samples justify incremental value.",
        "3. **Parser-backed syntax** behind a provider-neutral adapter: would replace heuristic syntax proxies, but violates stdlib-only runtime unless explicitly optional.",
        "4. **Perplexity / language-model features**: not appropriate for deterministic stdlib ECO v0.1 and vulnerable to training-data leakage; keep as external experiment only.",
        "5. **Narrative/semantic quality features**: absent from FabulaNet's published feature table too; requires evidence-first interpretive designs and human labels rather than a new lexical aggregate.",
        "",
        "## Explicitly unresolved FabulaNet fields",
        "",
        "Columns marked `definition_status=unresolved` in `feature_crosswalk.csv` must not be used downstream until the dataset authors' documentation/paper resolves them. This includes undocumented metadata codes and feature names such as `GOODREADS_PRODUCT`, `FREQ_OF`, `FREQ_THAT`, duplicated entropy pairs, and exact emotion-arc/concreteness formulas.",
        "",
        "Missing or unresolved values are never imputed as zero. Non-equivalent features remain separate.",
        "",
    ]
    return "\n".join(lines)


def render_comparison_findings(
    inventory: dict[str, Any],
    target_stats: list[dict[str, Any]],
    crosswalk_rows: list[dict[str, Any]],
    match_report: dict[str, Any],
    comparison_rows: list[dict[str, Any]],
    comparison_summary: dict[str, Any],
    association_rows: list[dict[str, Any]],
    association_summary: dict[str, Any],
    redundancy_rows: list[dict[str, Any]],
) -> str:
    unresolved = sorted({
        row["feature_name"] for row in crosswalk_rows
        if row["system"] == "fabulanet" and row["definition_status"] == "unresolved"
    })
    direct = [row for row in comparison_rows if row["mapping_status"] == "directly_comparable"]
    high_redundancy = [row for row in redundancy_rows if row["redundant_threshold_ge_0_8"]][:15]
    lines = [
        "# FabulaNet descriptive comparison findings",
        "",
        "Scope: FabulaNet/Chicago published aggregate measurements and the committed ECO `reports/` corpus.",
        "This is a descriptive feasibility analysis, not a quality predictor and not a causal analysis.",
        "",
        "## Inventory and documentation status",
        "",
        f"- Downloaded dataset rows: {inventory['history']['rows']:,}; columns: {inventory['history']['columns']}.",
        f"- Undocumented/unresolved FabulaNet columns in the crosswalk: {len(unresolved)}.",
        "- FabulaNet is distributed under CC BY-NC-ND 4.0; raw files are not committed.",
        "",
        "## Target definitions (separate families)",
        "",
        "| Family | Examples | Interpretation limit |",
        "|---|---|---|",
        "| reader_reception | Goodreads `AVG_RATING`/`RATING_COUNT`, Audible, bestsellers | Audience/market reception; noisy and platform-dependent; not literary merit |",
        "| critical_recognition | `LIBRARIES`, `PULITZER`, `NBA`, `NOBEL`, awards, translations, author PageRank | Institutional/selective signals; author- and title-level mixed; not intrinsic merit |",
        "| canonisation | `CANON_ALL`, `NORTON`, `OPENSYLLABUS`, Penguin Classics | Selective canon proxies; author-based indicators propagate to titles |",
        "",
        "No single composite quality label is created. Missing labels are not negative labels.",
        "",
        "## Verified matched sample",
        "",
        f"- ECO report documents scanned: {match_report['total_report_records']}",
        f"- Candidate pool with title/author: {match_report['candidate_pool_records']}",
        f"- Verified matches: {match_report['status_counts_all'].get('verified', 0)}",
        f"- Match rate in candidate pool: {match_report['match_rate_candidate_pool']}",
        f"- Eligible for descriptive comparison: {match_report['eligible_descriptive_count']}",
        f"- Eligible for inferential modeling: {match_report['eligible_inferential_count']}",
        "",
        "The single verified work-level match is a short children's book present in both systems.",
        "The edition/text identity is explicitly recorded as unverified, so feature differences cannot be",
        "attributed solely to implementation differences.",
        "",
        "## Feature crosswalk and redundancy",
        "",
        f"- Crosswalk rows: {len(crosswalk_rows)} across FabulaNet and ECO systems.",
        f"- Directly comparable paired rows on matched works: {comparison_summary['directly_comparable_pairs']}.",
        f"- Conceptually related paired rows: {comparison_summary['conceptually_related_pairs']}.",
        f"- Feature-feature redundancy pairs with |Spearman rho| >= 0.8 in the full FabulaNet table: "
        f"{sum(1 for row in redundancy_rows if row['redundant_threshold_ge_0_8'])} of {len(redundancy_rows)} within-family pairs.",
        "",
    ]
    if high_redundancy:
        lines.extend([
            "Strongest within-family redundancies (full dataset):",
            "",
            "| Family | Feature A | Feature B | n | rho |",
            "|---|---|---|---:|---:|",
        ])
        for row in high_redundancy[:10]:
            lines.append(
                f"| {row['feature_family']} | `{row['feature_a']}` | `{row['feature_b']}` | "
                f"{row['n']} | {row['spearman_rho']} |"
            )
        lines.append("")
    lines.extend([
        "## Robust patterns, weak/exploratory patterns, and null results",
        "",
        "### Robust patterns",
        "",
        "- No target-association pattern is robust in this pilot: the verified matched sample has only one work.",
        "- A robust structural finding is coverage mismatch: most committed ECO reports are pre-1924 short/poetry/play texts or Wattpad records, while FabulaNet/Chicago is an 1880–2000 US-novel corpus selected by library holdings.",
        "- Several FabulaNet columns are undocumented/duplicated or have missing cells for award families; they must stay unresolved or missing rather than being silently zero-filled.",
        "",
        "### Weak / exploratory patterns",
        "",
    ])
    if direct:
        for row in direct:
            lines.append(
                f"- Descriptive single-work comparison `{row['eco_feature']}` vs `{row['fabula_feature']}`: "
                f"ECO={row['eco_value']}, FabulaNet={row['fabula_value']}, "
                f"difference={row['absolute_difference']} ({row['caveats']})"
            )
    else:
        lines.append("- No directly comparable feature pairs were available on eligible matched works.")
    lines.extend([
        f"- Within-family feature redundancy in the published FabulaNet feature table is high for several pairs "
        f"({sum(1 for row in redundancy_rows if row['redundant_threshold_ge_0_8'])} pairs at |rho| >= 0.8), "
        "so feature-family ablations should handle collinearity.",
        "",
        "### Null / not-estimable results",
        "",
        f"- Target-association rows: {association_summary['association_rows']}; "
        f"estimable: {association_summary['estimable_rows']}.",
        "- All univariate target associations are not estimable because n=1 verified matched work is far below the minimum.",
        "- No confounder adjustment, subgroup analysis, or incremental prediction was attempted.",
        "- Absence of evidence here is not evidence of no relationship; it reflects insufficient matching and sample size.",
        "",
        "## Uncertainty, confounding, and limitations",
        "",
        "- Target associations cannot be estimated or given confidence intervals with n=1; no p-values are invented.",
        "- The verified match is work-level only; text/edition identity is not proven, and word counts differ between sources.",
        "- FabulaNet target families are reception/recognition/canonisation proxies, not independent human literary-merit judgements.",
        "- The dataset was selected through library holdings (plus period/language constraints), creating selection bias.",
        "- Author-level indicators (Nobel, Norton, PageRank) are attached to all works by an author and are not title-level judgements.",
        "- Multiple testing correction is implemented as Benjamini–Hochberg across target×feature tests, but no tests were estimable here.",
        "- Author-grouped permutation/bootstrap routines are implemented for future matched samples; they cannot be meaningfully run at n=1.",
        "",
        "## Decision gate",
        "",
        "Stop before Stage B6 (incremental prediction). The verified matched sample, target coverage, and edition verification do not justify predictive modeling. See `decision_record.md` for the explicit decision and `findings.md` for the research summary.",
        "",
    ])
    return "\n".join(lines)


def render_findings(
    inventory: dict[str, Any],
    match_report: dict[str, Any],
    comparison_summary: dict[str, Any],
    association_summary: dict[str, Any],
    decision_status: str,
) -> str:
    lines = [
        "# FabulaNet research findings (Phase 5B)",
        "",
        "## Bottom line",
        "",
        "FabulaNet/Chicago is useful as a documented comparison reference for reception, institutional recognition,",
        "and canonisation, and it supplies a concrete feature crosswalk. However, the current committed ECO",
        "report corpus has only one manually verified work-level match (and that edition/text identity is",
        "unverified), so no statistically meaningful comparison or incremental-prediction claim is justified yet.",
        "",
        "**Decision:** " + decision_status,
        "",
        "## What we established",
        "",
        f"- Dataset source: CLARIN-DK handle `20.500.12115/56`, file `CHICAGO_MEASURES_FEB24.xlsx`, "
        f"{inventory['history']['rows']:,} rows × {inventory['history']['columns']} columns, CC BY-NC-ND 4.0.",
        "- Target dictionary separates reader reception, institutional/critical recognition, and canonisation; missing values are never negative labels.",
        f"- Feature crosswalk has one row per feature/field from both systems; {match_report['total_report_records']} ECO report documents were matched against title/author records.",
        f"- Verified matches: {match_report['status_counts_all'].get('verified', 0)}; "
        f"eligible descriptive comparisons: {match_report['eligible_descriptive_count']}; "
        f"eligible inferential comparisons: {match_report['eligible_inferential_count']}.",
        f"- Target-association tests estimable: {association_summary['estimable_rows']} of {association_summary['association_rows']}.",
        "",
        "## Answering the research questions (current evidence)",
        "",
        "1. **Coverage:** FabulaNet overlaps partly with ECO sentence, lexical, readability, and syntax families, but most overlaps are conceptually related rather than directly comparable. At document scope, the Flesch/ARI/SMOG readability formulas are the defensible direct-formula pairings; MATTR/MSTTR, word count, sentence length, and passive ratios differ in unit/procedure.",
        "2. **Incremental value:** Not estimable. ECO's paragraph/dialogue and repetition families appear absent from the published FabulaNet feature table and are plausible unique constructs, but incremental value requires a larger verified matched sample and held-out evaluation.",
        "3. **Target dependence:** Not estimable from the matched sample. The target dictionary and full-dataset target statistics show distinct distributions and missingness across rating, award, library, and canon outcomes, so they must remain separate in future tests.",
        "4. **Confounding:** Not estimable in the matched pilot. Corpus-level evidence documents strong selection by library holdings, period/geography, author clustering, genre missingness, and author-level canon/award propagation.",
        "5. **Gaps:** ECO lacks FabulaNet's sentiment/emotion arcs, lexical affect/concreteness summaries, entropy/compression features, parser-based syntax, Dale-Chall, and perplexity. FabulaNet lacks ECO's paragraph/dialogue/repetition diagnostics and detailed sentence-length distributions. Semantic/narrative-progression quality remains absent from both deterministic feature sets and requires evidence-first human labels.",
        "",
        "## What would change the decision",
        "",
        "- Expand the verified report corpus with public-domain works that actually intersect FabulaNet, confirming edition/source identity before pairing features.",
        "- Or collect independent human `literary_merit` labels for a work set that also has ECO reports and documented provenance.",
        "- Re-run the association pipeline only when at least several dozen verified works remain and targets have adequate non-missing coverage; then inspect author-grouped uncertainty, confounders, and ablation baselines.",
        "",
        "## Evidence files",
        "",
        "- `dataset_inventory.json` / `dataset_inventory.md`",
        "- `target_dictionary.json`, `target_statistics.csv`, `sampling_bias.md`",
        "- `feature_crosswalk.csv`, `feature_gaps.md`",
        "- `matched_works.csv`, `match_report.md`, `eligible_matched_works.json`",
        "- `feature_comparison.csv`, `target_associations.csv`, `feature_redundancy.csv`, `figures/*.svg`, `comparison_findings.md`",
        "- `decision_record.md`",
        "",
        "No claim that ECO predicts literary merit is made. No production metric or composite quality score was added.",
        "",
    ]
    return "\n".join(lines)


def render_decision_record(
    inventory: dict[str, Any],
    match_report: dict[str, Any],
    comparison_summary: dict[str, Any],
    association_summary: dict[str, Any],
) -> str:
    eligible = match_report["eligible_descriptive_count"]
    decisions = [
        (
            "Continue to predictive modeling (B6)", "NO",
            f"eligible verified matched works={eligible} < minimum {MIN_ELIGIBLE_MATCHED_WORKS}; "
            "target coverage and edition verification insufficient.",
        ),
        (
            "Collect better human literary-merit labels", "YES",
            "FabulaNet supplies reception/recognition proxies only; ECO still lacks independent human literary-merit labels.",
        ),
        (
            "Add a candidate analyzer now", "NO",
            "Crosswalk gaps do not justify adding production analyzers before a matched sample can test incremental value.",
        ),
        (
            "Stop due to insufficient comparability/data", "YES",
            "Only one manually verified work-level match; edition identity unverified; target associations not estimable.",
        ),
    ]
    lines = [
        "# Decision record — Phase 5B first sprint",
        "",
        f"- Dataset: {inventory['dataset']['version']} (CLARIN-DK `{inventory['dataset']['handle']}`)",
        f"- Dataset SHA-256: `{inventory['dataset']['sha256']}`",
        "- Download/verification date (UTC): `2026-12-17`",
        f"- ECO report documents scanned: {match_report['total_report_records']}",
        f"- Candidate pool: {match_report['candidate_pool_records']}",
        f"- Verified matches: {match_report['status_counts_all'].get('verified', 0)}",
        f"- Eligible descriptive matched works: {eligible}",
        f"- Eligible inferential matched works: {match_report['eligible_inferential_count']}",
        f"- Estimable target associations: {association_summary['estimable_rows']} / {association_summary['association_rows']}",
        f"- Decision gate threshold for B6 (documented planning rule): at least {MIN_ELIGIBLE_MATCHED_WORKS} eligible verified matched works with edition/source comparability and adequate target coverage.",
        "",
        "## Decisions",
        "",
        "| Option | Decision | Rationale |",
        "|---|---|---|",
    ]
    for option, decision, rationale in decisions:
        lines.append(f"| {option} | **{decision}** | {rationale} |")
    lines.extend([
        "",
        "## Consequences",
        "",
        "- Do not train a quality/reception predictor on one matched work.",
        "- Do not add FabulaNet features to ECO production analyzers merely because they exist.",
        "- Keep the experiment separate, versioned, and reproducible from the official dataset source without committing the corpus.",
        "- Next work in Phase 5A should expand verified matched works or collect independent human labels before any predictive claim.",
        "",
        "## Phase 5A priority updates (links to evidence)",
        "",
        "1. **Expand verified matched coverage first** (target: 50–100 works minimum before exploratory models): select public-domain works that overlap FabulaNet/Chicago, verify source/edition identity, and preserve hashes; see `matched_works.csv`, `match_report.md`, and `comparison_findings.md`.",
        "2. **Collect independent human literary-merit annotations** under the existing rubric protocol before treating any target as literary quality; FabulaNet's ratings/awards/canon lists are separate proxies (see `target_dictionary.json`, `sampling_bias.md`).",
        "3. **Test ECO-unique feature families for incremental value only after matching**: paragraph/dialogue/repetition are ECO-only candidates (see `feature_crosswalk.csv`, `feature_gaps.md`), with author-held-out splits and metadata/FabulaNet baselines.",
        "4. **Keep target-specific analyses separate** for reader reception, institutional/critical recognition, and canonisation; never blend into one label (see `target_statistics.csv`, `findings.md`).",
        "5. **Do not add sentiment/semantic/perplexity analyzers automatically**: assess licensing, language support, evidence spans, and incremental value first; see `feature_gaps.md` for prioritized candidates and unresolved definitions.",
        "",
        "## Re-run command",
        "",
        "```bash",
        "PYTHONPATH=src python3 experiments/fabulanet/scripts/fabulanet_tool.py all \\",
        "  --dataset data/cache/fabulanet/CHICAGO_MEASURES_FEB24.xlsx \\",
        "  --reports reports \\",
        "  --manual-matches experiments/fabulanet/matches/verified_matches.csv \\",
        "  --output experiments/fabulanet/results --force",
        "```",
        "",
    ])
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Orchestration and CLI


def _write_results(
    output_dir: str | Path,
    *,
    dataset_path: str | Path,
    reports_path: str | Path,
    manual_matches_path: str | Path | None,
    dataset_rows: list[dict[str, Any]],
    report_records: list[dict[str, Any]],
    overwrite: bool,
    permutations: int,
    bootstrap_resamples: int,
    seed: int,
) -> dict[str, Any]:
    output = Path(output_dir)
    if output.exists() and not overwrite:
        raise FileExistsError(f"refusing to overwrite existing results directory: {output} (use --force)")
    output.mkdir(parents=True, exist_ok=True)
    figures_dir = output / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    inventory = build_inventory(dataset_rows, dataset_path)
    write_json(output / "dataset_inventory.json", inventory, overwrite=overwrite)
    write_text(output / "dataset_inventory.md", render_inventory_markdown(inventory), overwrite=overwrite)

    target_stats, target_dictionary = compute_target_statistics(dataset_rows)
    write_json(output / "target_dictionary.json", target_dictionary, overwrite=overwrite)
    write_json(
        output / "target_statistics.json",
        {"schema_version": "0.1", "targets": target_stats},
        overwrite=overwrite,
    )
    write_csv(output / "target_statistics.csv", target_stats, TARGET_STATISTICS_FIELDS, overwrite=overwrite)
    write_text(output / "sampling_bias.md", render_sampling_bias_note(dataset_rows), overwrite=overwrite)

    columns = list(dataset_rows[0].keys()) if dataset_rows else []
    crosswalk_rows = build_crosswalk_rows(columns)
    write_csv(output / "feature_crosswalk.csv", crosswalk_rows, CROSSWALK_FIELDS, overwrite=overwrite)
    write_text(output / "feature_gaps.md", render_feature_gaps(crosswalk_rows), overwrite=overwrite)

    manual_decisions = load_manual_matches(manual_matches_path)
    manual_source = str(manual_matches_path) if manual_matches_path else None
    matched_rows, match_report = match_reports(
        report_records,
        dataset_rows,
        manual_decisions=manual_decisions,
        manual_source=manual_source,
    )
    write_csv(output / "matched_works.csv", matched_rows, MATCH_FIELDS, overwrite=overwrite)
    write_json(output / "match_report.json", match_report, overwrite=overwrite)
    write_text(output / "match_report.md", render_match_report(match_report, matched_rows), overwrite=overwrite)
    eligible_rows = [row for row in matched_rows if row.get("eligible_for_descriptive_comparison")]
    eligible_payload = {
        "schema_version": "0.1",
        "frozen": True,
        "dataset_sha256": inventory["dataset"]["sha256"],
        "manual_matches_file": manual_source,
        "min_eligible_matched_works_for_b6": MIN_ELIGIBLE_MATCHED_WORKS,
        "eligible_descriptive_work_count": len(eligible_rows),
        "eligible_inferential_work_count": sum(
            1 for row in matched_rows if row.get("eligible_for_inferential_modeling")
        ),
        "works": [
            {
                "eco_record_id": row["eco_record_id"],
                "eco_title": row["eco_title"],
                "eco_author": row["eco_author"],
                "fabula_book_id": row["fabula_book_id"],
                "fabula_title": row["fabula_title"],
                "fabula_author": row["fabula_author"],
                "match_status": row["match_status"],
                "work_identity_verified": row["work_identity_verified"],
                "edition_identity_verified": row["edition_identity_verified"],
                "eligible_for_descriptive_comparison": row["eligible_for_descriptive_comparison"],
                "eligible_for_inferential_modeling": row["eligible_for_inferential_modeling"],
            }
            for row in eligible_rows
        ],
        "notes": [
            "Frozen list for the current pilot; regenerate explicitly when new reports or manual verifications are added.",
            "Only manually verified matches are eligible. Edition/text identity is recorded separately from work identity.",
        ],
    }
    write_json(output / "eligible_matched_works.json", eligible_payload, overwrite=overwrite)

    comparison_rows, comparison_summary = build_feature_comparison(matched_rows, report_records, dataset_rows)
    write_csv(output / "feature_comparison.csv", comparison_rows, FEATURE_COMPARISON_FIELDS, overwrite=overwrite)
    association_rows, association_summary = compute_target_associations(
        matched_rows,
        report_records,
        dataset_rows,
        permutations=permutations,
        bootstrap_resamples=bootstrap_resamples,
        seed=seed,
    )
    write_csv(output / "target_associations.csv", association_rows, TARGET_ASSOCIATION_FIELDS, overwrite=overwrite)
    redundancy_rows = compute_feature_redundancy(dataset_rows)
    write_csv(
        output / "feature_redundancy.csv",
        redundancy_rows,
        ["feature_family", "feature_a", "feature_b", "n", "spearman_rho", "abs_rho", "redundant_threshold_ge_0_8"],
        overwrite=overwrite,
    )
    write_json(
        output / "comparison_summary.json",
        {
            "schema_version": "0.1",
            "feature_comparison": comparison_summary,
            "target_associations": association_summary,
        },
        overwrite=overwrite,
    )
    write_missingness_svg(figures_dir / "target_missingness.svg", target_stats, overwrite=overwrite)
    write_distributions_svg(figures_dir / "feature_distributions.svg", dataset_rows, overwrite=overwrite)
    write_relationships_svg(figures_dir / "feature_relationships.svg", comparison_rows, overwrite=overwrite)
    write_associations_svg(figures_dir / "target_associations.svg", association_rows, overwrite=overwrite)
    write_text(
        output / "comparison_findings.md",
        render_comparison_findings(
            inventory,
            target_stats,
            crosswalk_rows,
            match_report,
            comparison_rows,
            comparison_summary,
            association_rows,
            association_summary,
            redundancy_rows,
        ),
        overwrite=overwrite,
    )

    decision_status = (
        "STOP before Stage B6: insufficient verified/comparable matched works; collect a larger verified "
        "matched corpus and/or independent human literary-merit labels before predictive modeling."
        if match_report["eligible_descriptive_count"] < MIN_ELIGIBLE_MATCHED_WORKS
        else "Gate passed: descriptive comparison complete; predictive modeling requires separate design review."
    )
    write_text(
        output / "findings.md",
        render_findings(inventory, match_report, comparison_summary, association_summary, decision_status),
        overwrite=overwrite,
    )
    write_text(
        output / "decision_record.md",
        render_decision_record(inventory, match_report, comparison_summary, association_summary),
        overwrite=overwrite,
    )
    return {
        "output_dir": str(output),
        "rows": len(dataset_rows),
        "columns": len(columns),
        "verified_matches": match_report["status_counts_all"].get("verified", 0),
        "eligible_descriptive": match_report["eligible_descriptive_count"],
        "estimable_associations": association_summary["estimable_rows"],
        "decision": decision_status,
    }


def run_all(
    *,
    dataset_path: str | Path,
    reports_path: str | Path = REPO_ROOT / "reports",
    output_dir: str | Path = DEFAULT_RESULTS,
    manual_matches_path: str | Path | None = DEFAULT_MANUAL_MATCHES,
    overwrite: bool = False,
    permutations: int = 100,
    bootstrap_resamples: int = 100,
    seed: int = 42,
) -> dict[str, Any]:
    rows = load_dataset(dataset_path)
    report_records, _, _, _ = import_reports(reports_path)
    return _write_results(
        output_dir,
        dataset_path=dataset_path,
        reports_path=reports_path,
        manual_matches_path=manual_matches_path,
        dataset_rows=rows,
        report_records=report_records,
        overwrite=overwrite,
        permutations=permutations,
        bootstrap_resamples=bootstrap_resamples,
        seed=seed,
    )


def _cmd_download(args: argparse.Namespace) -> int:
    result = download_dataset(args.output, overwrite=args.force)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


def _cmd_inventory(args: argparse.Namespace) -> int:
    rows = load_dataset(args.dataset)
    inventory = build_inventory(rows, args.dataset)
    output = Path(args.output)
    if output.exists() and not args.force and (output / "dataset_inventory.json").exists():
        raise FileExistsError(f"refusing to overwrite existing results directory: {output} (use --force)")
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "dataset_inventory.json", inventory, overwrite=args.force)
    write_text(output / "dataset_inventory.md", render_inventory_markdown(inventory), overwrite=args.force)
    print(f"Wrote inventory for {inventory['history']['rows']} rows to {output}")
    return 0


def _cmd_all(args: argparse.Namespace) -> int:
    result = run_all(
        dataset_path=args.dataset,
        reports_path=args.reports,
        output_dir=args.output,
        manual_matches_path=args.manual_matches,
        overwrite=args.force,
        permutations=args.permutations,
        bootstrap_resamples=args.bootstrap_resamples,
        seed=args.seed,
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="ECO Phase 5B FabulaNet research tool")
    sub = parser.add_subparsers(dest="command", required=True)

    download = sub.add_parser(
        "download",
        help="download/verify the official FabulaNet workbook into gitignored cache",
    )
    download.add_argument("--output", default=str(DEFAULT_DATASET_CACHE))
    download.add_argument("--force", action="store_true")
    download.set_defaults(func=_cmd_download)

    inventory = sub.add_parser("inventory", help="inventory a local FabulaNet dataset file")
    inventory.add_argument("--dataset", required=True)
    inventory.add_argument("--output", default=str(DEFAULT_RESULTS))
    inventory.add_argument("--force", action="store_true")
    inventory.set_defaults(func=_cmd_inventory)

    all_parser = sub.add_parser("all", help="run Stage B1-B5/B7 descriptive workflow")
    all_parser.add_argument("--dataset", default=str(DEFAULT_DATASET_CACHE))
    all_parser.add_argument("--reports", default=str(REPO_ROOT / "reports"))
    all_parser.add_argument("--manual-matches", default=str(DEFAULT_MANUAL_MATCHES))
    all_parser.add_argument("--output", default=str(DEFAULT_RESULTS))
    all_parser.add_argument("--permutations", type=int, default=100)
    all_parser.add_argument("--bootstrap-resamples", type=int, default=100)
    all_parser.add_argument("--seed", type=int, default=42)
    all_parser.add_argument("--force", action="store_true")
    all_parser.set_defaults(func=_cmd_all)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (FileExistsError, FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
