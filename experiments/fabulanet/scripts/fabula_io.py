#!/usr/bin/env python3
"""I/O and numerical helpers for the FabulaNet Phase 5B experiment.

Standard-library-only. The official FabulaNet workbook is kept in gitignored
cache/storage and is never committed to the repository.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from eco.storage.json import read_json  # noqa: E402
from eco.storage.manifest import sha256_file  # noqa: E402

EXPERIMENT_DIR = REPO_ROOT / "experiments" / "fabulanet"
DEFAULT_MANIFEST = EXPERIMENT_DIR / "manifest.yaml"
DEFAULT_RESULTS = EXPERIMENT_DIR / "results"
DEFAULT_MANUAL_MATCHES = EXPERIMENT_DIR / "matches" / "verified_matches.csv"
DEFAULT_DATASET_CACHE = REPO_ROOT / "data" / "cache" / "fabulanet" / "CHICAGO_MEASURES_FEB24.xlsx"

DATASET_VERSION = "FabulaNet Literary Quality Dataset / Chicago Corpus, CHICAGO_MEASURES_FEB24.xlsx"
DATASET_HANDLE = "20.500.12115/56"
DATASET_URL = "https://repository.clarin.dk/server/api/core/bitstreams/4be01919-3517-40f5-a557-add048f340fc/content"
DATASET_LANDING_URL = "https://repository.clarin.dk/items/3297b2ff-39e1-4709-9011-1e7c7febe172"
DATASET_SHA256 = "73c0b960dc83198838606b03032e9f8dc097027144f8a673543e18af4dabee15"
DATASET_MD5 = "dbae19635d051bac7f269da1f42138dd"
DATASET_LICENSE = "CC BY-NC-ND 4.0 (non-redistributable by default; see manifest and README)"
DATASET_CITATION = (
    "Bizzoni, Y., Feldkamp, P., Nielbo, K., Lassen, I.-M., & Thomsen, M. (2024). "
    "FabulaNet Literary Quality Dataset. CLARIN-DK-UCPH Centre Repository. "
    "http://hdl.handle.net/20.500.12115/56"
)

MAPPING_STATUSES = (
    "directly_comparable",
    "conceptually_related_not_equivalent",
    "not_comparable",
)
TARGET_FAMILIES = (
    "reader_reception",
    "critical_recognition",
    "canonisation",
)
MIN_ELIGIBLE_MATCHED_WORKS = 20


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def to_float(value: Any) -> float | None:
    if is_number(value):
        return float(value)
    if isinstance(value, str):
        text = value.strip()
        if not text or text.lower() in {"na", "nan", "none", "null"}:
            return None
        try:
            number = float(text)
        except ValueError:
            return None
        if math.isnan(number) or math.isinf(number):
            return None
        return number
    return None


def round_value(value: Any, digits: int = 6) -> Any:
    if isinstance(value, float):
        if math.isnan(value) or math.isinf(value):
            return None
        return round(value, digits)
    return value


def mean(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def stddev(values: list[float]) -> float | None:
    if not values:
        return None
    avg = sum(values) / len(values)
    return (sum((value - avg) ** 2 for value in values) / len(values)) ** 0.5


def median(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2.0


def quantile(values: list[float], fraction: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    position = fraction * (len(ordered) - 1)
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    if lower == upper:
        return ordered[lower]
    weight = position - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def normalize_text(value: Any) -> str:
    if not isinstance(value, str):
        value = "" if value is None else str(value)
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = value.casefold()
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return " ".join(value.split())


def strip_article(text: str) -> str:
    return re.sub(r"^(the|a|an) ", "", text)


def json_safe(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, (list, dict)):
        return value
    return str(value)


def csv_value(value: Any) -> Any:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return value


# ---------------------------------------------------------------------------
# Dataset loading (stdlib-only XLSX subset + JSON/CSV)


def _xlsx_cell_value(cell: ET.Element, ns: dict[str, str], shared: list[str]) -> Any:
    cell_type = cell.attrib.get("t")
    if cell_type == "inlineStr":
        inline = cell.find("m:is", ns)
        if inline is None:
            return None
        return "".join(text.text or "" for text in inline.iter(f"{{{ns['m']}}}t"))
    if cell_type == "s":
        value = cell.find("m:v", ns)
        if value is None or value.text is None:
            return None
        try:
            return shared[int(value.text)]
        except (ValueError, IndexError):
            return value.text
    value = cell.find("m:v", ns)
    if value is None or value.text is None:
        return None
    if cell_type in {"str", "inlineStr"}:
        return value.text
    if cell_type == "b":
        return value.text == "1"
    try:
        number = float(value.text)
    except ValueError:
        return value.text
    if number.is_integer():
        return int(number)
    return number


def _column_index(ref: str) -> int:
    letters = "".join(char for char in ref if char.isalpha())
    result = 0
    for char in letters:
        result = result * 26 + (ord(char.upper()) - 64)
    return result - 1


def read_xlsx_rows(path: str | Path) -> list[dict[str, Any]]:
    """Read the first worksheet of an XLSX file without third-party packages."""
    file_path = Path(path)
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(file_path) as archive:
        names = set(archive.namelist())
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            shared_root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            for item in shared_root.findall("m:si", ns):
                shared.append("".join(text.text or "" for text in item.iter(f"{{{ns['m']}}}t")))
        sheet_name = None
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        sheets = workbook.findall(".//m:sheets/m:sheet", ns)
        if not sheets:
            raise ValueError(f"XLSX workbook has no sheets: {file_path}")
        rel_id = sheets[0].attrib.get(
            "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        )
        if "xl/_rels/workbook.xml.rels" in names:
            rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
            for rel in rels:
                if rel.attrib.get("Id") == rel_id:
                    target = rel.attrib.get("Target", "")
                    sheet_name = target.lstrip("/") if target.startswith("/") else f"xl/{target}"
                    break
        if sheet_name is None or sheet_name not in names:
            candidates = sorted(
                name for name in names
                if name.startswith("xl/worksheets/") and name.endswith(".xml")
            )
            if not candidates:
                raise ValueError(f"no worksheet XML found in: {file_path}")
            sheet_name = candidates[0]
        root = ET.fromstring(archive.read(sheet_name))
    rows = root.findall(".//m:sheetData/m:row", ns)
    if not rows:
        return []
    headers: list[str] = []
    records: list[dict[str, Any]] = []
    for row_index, row in enumerate(rows):
        values: dict[int, Any] = {}
        for cell in row.findall("m:c", ns):
            values[_column_index(cell.attrib.get("r", ""))] = _xlsx_cell_value(cell, ns, shared)
        if row_index == 0:
            max_index = max(values) if values else -1
            headers = [
                str(values.get(index) if values.get(index) is not None else "")
                for index in range(max_index + 1)
            ]
            continue
        records.append({header: values.get(index) for index, header in enumerate(headers)})
    return records


def load_dataset(path: str | Path) -> list[dict[str, Any]]:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"FabulaNet dataset file not found: {file_path}")
    suffix = file_path.suffix.lower()
    if suffix == ".xlsx":
        rows = read_xlsx_rows(file_path)
    elif suffix == ".json":
        data = read_json(file_path)
        if isinstance(data, list):
            rows = data
        elif isinstance(data, dict):
            candidate = data.get("records", data.get("data", data.get("rows")))
            if not isinstance(candidate, list):
                raise ValueError("JSON dataset must be a list of records or contain records/data/rows list")
            rows = candidate
        else:
            raise ValueError("unsupported JSON dataset structure")
    elif suffix == ".csv":
        with file_path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
    else:
        raise ValueError(
            f"unsupported dataset format: {file_path.suffix} (expected .xlsx, .json, or .csv)"
        )
    if not rows or not isinstance(rows[0], dict):
        raise ValueError(f"dataset is empty or malformed: {file_path}")
    return rows


def download_dataset(
    output: str | Path = DEFAULT_DATASET_CACHE,
    *,
    url: str = DATASET_URL,
    expected_sha256: str | None = DATASET_SHA256,
    overwrite: bool = False,
) -> dict[str, Any]:
    target = Path(output)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and not overwrite:
        digest, size = sha256_file(target)
        if expected_sha256 and digest != expected_sha256:
            raise ValueError(
                f"existing dataset checksum mismatch: {digest} != {expected_sha256}; use --force to redownload"
            )
        return {
            "status": "already_present",
            "path": str(target),
            "sha256": digest,
            "bytes": size,
            "source_url": url,
            "license": DATASET_LICENSE,
        }
    request = urllib.request.Request(url, headers={"User-Agent": "eco-fabulanet-research/0.1"})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = response.read()
    digest = hashlib.sha256(data).hexdigest()
    if expected_sha256 and digest != expected_sha256:
        raise ValueError(f"downloaded dataset checksum mismatch: {digest} != {expected_sha256}")
    target.write_bytes(data)
    return {
        "status": "downloaded",
        "path": str(target),
        "sha256": digest,
        "bytes": len(data),
        "source_url": url,
        "license": DATASET_LICENSE,
    }


# ---------------------------------------------------------------------------
# Matching ECO reports to FabulaNet records


MATCH_FIELDS = [
    "eco_record_id", "eco_work_id", "eco_edition_id", "eco_title", "eco_author",
    "eco_language", "eco_publication_year", "eco_word_count", "eco_report_path",
    "fabula_book_id", "fabula_title", "fabula_author", "fabula_publication_year",
    "fabula_word_count", "match_status", "match_method", "match_confidence",
    "match_evidence", "work_identity_verified", "edition_identity_verified",
    "edition_comparability_notes", "ambiguous", "eligible_for_descriptive_comparison",
    "eligible_for_inferential_modeling", "manual_verified", "verification_source",
    "exclusion_reasons",
]


def load_manual_matches(path: str | Path | None) -> dict[str, dict[str, Any]]:
    if path is None:
        return {}
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"manual match file not found: {file_path}")
    decisions: dict[str, dict[str, Any]] = {}
    with file_path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            record_id = (row.get("eco_record_id") or "").strip()
            if not record_id:
                continue
            decisions[record_id] = row
    return decisions


def _candidate_search(
    record: dict[str, Any],
    fabula_rows: list[dict[str, Any]],
    limit: int = 5,
) -> list[dict[str, Any]]:
    title = normalize_text(record.get("title"))
    author = normalize_text(record.get("author"))
    author_last = author.split()[-1] if author.split() else ""
    if not title:
        return []
    exact: list[dict[str, Any]] = []
    fuzzy: list[dict[str, Any]] = []
    title_tokens = set(title.split())
    for row in fabula_rows:
        fab_title = normalize_text(row.get("TITLE"))
        if not fab_title:
            continue
        fab_author = normalize_text(
            f"{row.get('AUTH_FIRST') or ''} {row.get('AUTH_LAST') or ''}"
        )
        fab_last = normalize_text(row.get("AUTH_LAST"))
        author_overlap = bool(
            author_last and fab_last
            and (author_last == fab_last or author_last in fab_last or fab_last in author_last)
        )
        if fab_title == title or strip_article(fab_title) == strip_article(title):
            exact.append({
                "row": row,
                "method": "exact_normalized_title" + ("+author_last" if author_overlap else ""),
                "confidence": 1.0 if author_overlap else 0.75,
                "evidence": f"normalized title match; author overlap={author_overlap}",
                "fuzzy": False,
            })
            continue
        # Conservative fuzzy candidate generation for audit, never auto-verified.
        fab_tokens = set(fab_title.split())
        jaccard = len(title_tokens & fab_tokens) / max(1, len(title_tokens | fab_tokens))
        if author_overlap and jaccard >= 0.6:
            fuzzy.append({
                "row": row,
                "method": "fuzzy_title_token_jaccard+author_last",
                "confidence": round(0.4 + 0.4 * jaccard, 3),
                "evidence": f"Jaccard={jaccard:.3f}; author overlap=True",
                "fuzzy": True,
            })
    candidates = exact + sorted(
        fuzzy,
        key=lambda item: (-item["confidence"], str(item["row"].get("BOOK_ID"))),
    )
    seen: set[str] = set()
    unique: list[dict[str, Any]] = []
    for item in candidates:
        key = str(item["row"].get("BOOK_ID"))
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
        if len(unique) >= limit:
            break
    return unique


def match_reports(
    records: list[dict[str, Any]],
    fabula_rows: list[dict[str, Any]],
    *,
    manual_decisions: dict[str, dict[str, Any]] | None = None,
    manual_source: str | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    manual_decisions = manual_decisions or {}
    rows_out: list[dict[str, Any]] = []
    audit: list[dict[str, Any]] = []
    for record in sorted(
        records,
        key=lambda item: (item.get("report_path") or "", item.get("record_id") or ""),
    ):
        record_id = record.get("record_id")
        exclusion_reasons: list[str] = []
        if record.get("excluded"):
            exclusion_reasons.extend(record.get("exclusion_reasons") or ["excluded_report"])
        if not record.get("title"):
            exclusion_reasons.append("missing_title")
        if not record.get("author"):
            exclusion_reasons.append("missing_author")
        if record.get("language") not in {None, "en"}:
            exclusion_reasons.append("non_english_language")
        candidates = _candidate_search(record, fabula_rows) if record.get("title") else []
        decision = manual_decisions.get(record_id)
        chosen: dict[str, Any] | None = None
        status = "unmatched"
        method = "no_candidate"
        confidence = 0.0
        evidence = ""
        ambiguous = False
        manual_verified = False
        verification_source = manual_source or ""

        if decision is not None:
            manual_status = (decision.get("match_status") or "").strip().lower()
            manual_book_id = (decision.get("fabula_book_id") or "").strip()
            if manual_status in {"verified", "exact_verified", "probable", "ambiguous", "unmatched"}:
                if manual_status == "unmatched":
                    status = "unmatched"
                    method = "manual_unmatched"
                    evidence = decision.get("evidence") or "Manually reviewed; no valid match."
                    verification_source = manual_source or ""
                    manual_verified = True
                    if not exclusion_reasons:
                        exclusion_reasons.append("manual_unmatched")
                else:
                    matching_candidates = [
                        item for item in candidates
                        if str(item["row"].get("BOOK_ID")) == manual_book_id
                    ]
                    if matching_candidates:
                        chosen = matching_candidates[0]
                        if manual_status in {"verified", "exact_verified"}:
                            status = "verified"
                            manual_verified = True
                            method = chosen["method"] + "+manual_verification"
                            confidence = 1.0
                            evidence = decision.get("evidence") or chosen["evidence"]
                            verification_source = manual_source or ""
                        elif manual_status == "ambiguous":
                            status = "ambiguous"
                            ambiguous = True
                            method = "manual_ambiguous"
                            confidence = 0.0
                            evidence = decision.get("evidence") or "Manual review marked ambiguous."
                            verification_source = manual_source or ""
                        else:
                            status = "probable"
                            method = "manual_probable"
                            confidence = chosen["confidence"]
                            evidence = decision.get("evidence") or chosen["evidence"]
                            verification_source = manual_source or ""
                    else:
                        status = "ambiguous"
                        ambiguous = True
                        method = "manual_decision_not_in_candidates"
                        evidence = (
                            f"Manual decision listed BOOK_ID {manual_book_id!r}, but candidate generation did not "
                            "find that record; retained for audit and excluded from primary analyses."
                        )
                        verification_source = manual_source or ""
                        exclusion_reasons.append("manual_decision_candidate_mismatch")
            else:
                status = "ambiguous"
                ambiguous = True
                method = "invalid_manual_status"
                evidence = f"Unrecognized manual match_status: {manual_status!r}"
                exclusion_reasons.append("invalid_manual_match_decision")
        else:
            if candidates:
                top = candidates[0]
                if len(candidates) > 1 and not top["fuzzy"] and candidates[1]["confidence"] >= top["confidence"]:
                    status = "ambiguous"
                    ambiguous = True
                    method = "multiple_exact_candidates"
                    confidence = 0.0
                    evidence = "; ".join(
                        f"BOOK_ID={item['row'].get('BOOK_ID')} ({item['method']}, {item['evidence']})"
                        for item in candidates[:3]
                    )
                    exclusion_reasons.append("ambiguous_without_manual_verification")
                elif top["fuzzy"]:
                    status = "probable"
                    method = top["method"]
                    confidence = top["confidence"]
                    evidence = (
                        f"BOOK_ID={top['row'].get('BOOK_ID')} ({top['evidence']}); "
                        "fuzzy candidate not manually verified"
                    )
                    exclusion_reasons.append("unverified_fuzzy_candidate")
                else:
                    status = "probable"
                    method = top["method"] + "_unverified"
                    confidence = top["confidence"]
                    evidence = (
                        f"BOOK_ID={top['row'].get('BOOK_ID')} ({top['evidence']}); "
                        "exact candidate requires manual verification"
                    )
                    exclusion_reasons.append("unverified_candidate")
                chosen = top
            else:
                status = "unmatched"
                method = "no_candidate"
                evidence = "No title/author candidate found in FabulaNet."
                exclusion_reasons.append("no_fabula_candidate")

        if chosen is not None and status == "verified":
            fab_row = chosen["row"]
            work_verified = True
            edition_verified = (decision or {}).get("edition_identity_verified", "").strip().lower() in {
                "true", "1", "yes"
            }
            edition_notes = (decision or {}).get("edition_comparability_notes") or (
                "Work identity verified; edition/text identity not independently proven."
            )
            eligible_descriptive = not exclusion_reasons
            eligible_inferential = (
                eligible_descriptive and edition_verified
                and sum(
                    1 for decision_row in manual_decisions.values()
                    if (decision_row.get("match_status") or "").strip().lower()
                    in {"verified", "exact_verified"}
                ) >= MIN_ELIGIBLE_MATCHED_WORKS
            )
        elif chosen is not None:
            fab_row = chosen["row"]
            work_verified = False
            edition_verified = False
            edition_notes = "Match not verified; excluded from primary analyses."
            eligible_descriptive = False
            eligible_inferential = False
        else:
            fab_row = {}
            work_verified = False
            edition_verified = False
            edition_notes = ""
            eligible_descriptive = False
            eligible_inferential = False

        row_out = {
            "eco_record_id": record_id,
            "eco_work_id": record.get("work_id"),
            "eco_edition_id": record.get("edition_id"),
            "eco_title": record.get("title"),
            "eco_author": record.get("author"),
            "eco_language": record.get("language"),
            "eco_publication_year": record.get("publication_year"),
            "eco_word_count": record.get("word_count"),
            "eco_report_path": record.get("report_path"),
            "fabula_book_id": fab_row.get("BOOK_ID") if fab_row else None,
            "fabula_title": fab_row.get("TITLE") if fab_row else None,
            "fabula_author": (
                " ".join(
                    part for part in (fab_row.get("AUTH_FIRST"), fab_row.get("AUTH_LAST")) if part
                )
                if fab_row else None
            ),
            "fabula_publication_year": fab_row.get("PUBL_DATE") if fab_row else None,
            "fabula_word_count": fab_row.get("WORDCOUNT") if fab_row else None,
            "match_status": status,
            "match_method": method,
            "match_confidence": round(confidence, 3),
            "match_evidence": evidence,
            "work_identity_verified": work_verified,
            "edition_identity_verified": edition_verified,
            "edition_comparability_notes": edition_notes,
            "ambiguous": ambiguous,
            "eligible_for_descriptive_comparison": eligible_descriptive,
            "eligible_for_inferential_modeling": eligible_inferential,
            "manual_verified": manual_verified,
            "verification_source": verification_source,
            "exclusion_reasons": ";".join(sorted(set(exclusion_reasons))),
        }
        rows_out.append(row_out)
        if candidates:
            for candidate in candidates:
                audit.append({
                    "eco_record_id": record_id,
                    "eco_title": record.get("title"),
                    "eco_author": record.get("author"),
                    "candidate_book_id": candidate["row"].get("BOOK_ID"),
                    "candidate_title": candidate["row"].get("TITLE"),
                    "candidate_author": " ".join(
                        part for part in (
                            candidate["row"].get("AUTH_FIRST"),
                            candidate["row"].get("AUTH_LAST"),
                        )
                        if part
                    ),
                    "candidate_method": candidate["method"],
                    "candidate_confidence": candidate["confidence"],
                    "candidate_evidence": candidate["evidence"],
                    "final_status": status,
                    "manual_verified": manual_verified,
                })

    total = len(rows_out)
    candidate_pool = [
        row for row in rows_out
        if "missing_author" not in row["exclusion_reasons"]
        and "missing_title" not in row["exclusion_reasons"]
    ]
    counts = Counter(row["match_status"] for row in rows_out)
    candidate_counts = Counter(row["match_status"] for row in candidate_pool)
    verified_rows = [row for row in rows_out if row["match_status"] == "verified"]
    eligible_rows = [row for row in rows_out if row["eligible_for_descriptive_comparison"]]
    exclusion_counts: Counter[str] = Counter()
    for row in rows_out:
        for reason in [item for item in row["exclusion_reasons"].split(";") if item]:
            exclusion_counts[reason] += 1
    report = {
        "schema_version": "0.1",
        "total_report_records": total,
        "candidate_pool_records": len(candidate_pool),
        "candidate_pool_rule": (
            "Report document is non-excluded in the ECO report importer and has title and author metadata; "
            "language must be declared."
        ),
        "status_counts_all": dict(sorted(counts.items())),
        "status_counts_candidate_pool": dict(sorted(candidate_counts.items())),
        "match_rate_all": round(len(verified_rows) / total, 6) if total else None,
        "match_rate_candidate_pool": (
            round(len(verified_rows) / len(candidate_pool), 6) if candidate_pool else None
        ),
        "verified_matches": [
            {
                "eco_record_id": row["eco_record_id"],
                "eco_title": row["eco_title"],
                "eco_author": row["eco_author"],
                "fabula_book_id": row["fabula_book_id"],
                "fabula_title": row["fabula_title"],
                "fabula_author": row["fabula_author"],
                "evidence": row["match_evidence"],
                "edition_identity_verified": row["edition_identity_verified"],
                "edition_comparability_notes": row["edition_comparability_notes"],
            }
            for row in verified_rows
        ],
        "eligible_descriptive_count": len(eligible_rows),
        "eligible_inferential_count": sum(
            1 for row in rows_out if row["eligible_for_inferential_modeling"]
        ),
        "exclusion_reasons": dict(sorted(exclusion_counts.items())),
        "audit_candidates": audit,
        "manual_verification_file": manual_source,
        "notes": [
            "Fuzzy or exact candidates are never silently accepted; automatic candidates stay probable/ambiguous until a manual decision verifies them.",
            "Missing FabulaNet matches are retained as unmatched; no metrics are imputed as zero.",
            "Work identity and edition/text identity are recorded separately. Title-level matching does not prove the same edition or translation.",
        ],
    }
    return rows_out, report
