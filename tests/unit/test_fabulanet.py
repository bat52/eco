import csv
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from eco.benchmark.dataset import import_reports

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "experiments" / "fabulanet" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import fabula_io  # noqa: E402
import fabula_specs  # noqa: E402
import fabulanet_tool  # noqa: E402


def write_minimal_xlsx(path: Path, headers: list[str], rows: list[list[object]]) -> None:
    """Create a tiny single-sheet XLSX (inline strings + numbers) for parser tests."""
    def col_letter(index: int) -> str:
        result = ""
        index += 1
        while index:
            index, remainder = divmod(index - 1, 26)
            result = chr(65 + remainder) + result
        return result

    def cell_xml(ref: str, value: object) -> str:
        if value is None or value == "":
            return ""
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return f'<c r="{ref}"><v>{value}</v></c>'
        text = str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return f'<c r="{ref}" t="inlineStr"><is><t>{text}</t></is></c>'

    row_xml = []
    for row_index, values in enumerate([headers] + rows, start=1):
        cells = "".join(cell_xml(f"{col_letter(i)}{row_index}", value) for i, value in enumerate(values))
        row_xml.append(f'<row r="{row_index}">{cells}</row>')
    ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    sheet = (
        f'<?xml version="1.0" encoding="UTF-8"?>'
        f'<worksheet xmlns="{ns}"><sheetData>{"".join(row_xml)}</sheetData></worksheet>'
    )
    workbook = (
        f'<?xml version="1.0" encoding="UTF-8"?>'
        f'<workbook xmlns="{ns}" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>'
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" '
        'Target="worksheets/sheet1.xml"/></Relationships>'
    )
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("xl/workbook.xml", workbook)
        archive.writestr("xl/_rels/workbook.xml.rels", rels)
        archive.writestr("xl/worksheets/sheet1.xml", sheet)


def synthetic_fabula_rows(count: int = 6) -> list[dict]:
    rows = []
    titles = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta", "Eta", "Theta"]
    authors = ["Author One", "Author Two", "Author Three", "Author Four", "Author Five", "Author Six", "Author Seven", "Author Eight"]
    for index in range(count):
        rows.append({
            "BOOK_ID": str(1000 + index),
            "FILENAME": f"{1000 + index}.txt",
            "TITLE": titles[index].lower(),
            "AUTH_FIRST": authors[index].split()[0],
            "AUTH_LAST": authors[index].split()[1],
            "PUBL_DATE": 1950 + index,
            "WORDCOUNT": 10000 + index * 100,
            "AVG_RATING": 3.0 + 0.1 * index,
            "RATING_COUNT": 100 + index * 10,
            "LIBRARIES": 50 + index * 5,
            "PULITZER": 1 if index == 0 else 0,
            "CANON_ALL": 1 if index in {0, 1} else 0,
            "NONCANON": 0 if index in {0, 1} else 1,
            "PENGUIN_CL": None,
            "READABILITY_FLESCH_EASE": 70.0 + index,
            "READABILITY_FLESCH_GRADE": 6.0 + index * 0.2,
            "READABILITY_SMOG": 7.0 + index * 0.1,
            "READABILITY_ARI": 6.5 + index * 0.1,
            "MSTTR-100": 0.65 + index * 0.01,
            "SENTENCE_LENGTH": 80.0 + index,
            "PASSIVE_ACTIVE_RATIO": 0.02 + index * 0.001,
        })
    return rows


def minimal_report(title="Alpha", author="Author One", input_hash="a" * 64):
    return {
        "schema_version": "0.1",
        "manifest": {
            "eco_version": "0.1.0",
            "schema_version": "0.1",
            "input_hash": input_hash,
            "config_hash": "b" * 64,
            "timestamp": "2026-01-01T00:00:00Z",
            "language": "en",
            "enabled_analyzers": ["readability", "lexical"],
            "excluded_metrics": [],
        },
        "documents": [
            {
                "document": {
                    "id": "doc-1",
                    "title": title,
                    "author": author,
                    "language": "en",
                    "source": f"{title}.txt",
                    "token_count": 1234,
                    "metadata": {"publication_year": 1950},
                },
                "metrics": [
                    {"metric_id": "readability.flesch_reading_ease", "value": 70.0, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "readability.flesch_kincaid_grade", "value": 6.0, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "readability.automated_readability_index", "value": 6.5, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "readability.smog_index", "value": 7.0, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "lexical.token_count", "value": 1234, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "lexical.mattr", "value": 0.7, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "sentence.length.mean", "value": 15.0, "scope": "document", "version": "0.1", "warnings": []},
                    {"metric_id": "syntax.passive_sentence_ratio", "value": 0.05, "scope": "document", "version": "0.1", "warnings": []},
                ],
                "sections": [],
            }
        ],
        "warnings": [],
    }


class FabulaNetTests(unittest.TestCase):
    def test_xlsx_reader_and_load_dataset_json_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            xlsx = Path(tmp) / "tiny.xlsx"
            write_minimal_xlsx(xlsx, ["BOOK_ID", "TITLE", "WORDCOUNT"], [[4647, "The Velveteen Rabbit", 4682]])
            rows = fabula_io.load_dataset(xlsx)
            self.assertEqual(rows, [{"BOOK_ID": 4647, "TITLE": "The Velveteen Rabbit", "WORDCOUNT": 4682}])

            csv_path = Path(tmp) / "tiny.csv"
            csv_path.write_text("BOOK_ID,TITLE,WORDCOUNT\n1,Alpha,10\n", encoding="utf-8")
            self.assertEqual(fabula_io.load_dataset(csv_path)[0]["TITLE"], "Alpha")

            json_path = Path(tmp) / "tiny.json"
            json_path.write_text(json.dumps([{"BOOK_ID": 1, "TITLE": "Alpha"}]), encoding="utf-8")
            self.assertEqual(fabula_io.load_dataset(json_path)[0]["BOOK_ID"], 1)

    def test_download_verifies_checksum_without_overwriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            existing = Path(tmp) / "dataset.xlsx"
            existing.write_bytes(b"not the real file")
            with self.assertRaises(ValueError):
                fabula_io.download_dataset(existing, expected_sha256="0" * 64)
            digest = fabula_io.sha256_file(existing)[0]
            result = fabula_io.download_dataset(existing, expected_sha256=digest)
            self.assertEqual(result["status"], "already_present")

    def test_inventory_targets_and_crosswalk_document_fields(self):
        rows = synthetic_fabula_rows()
        with tempfile.TemporaryDirectory() as tmp:
            dataset_path = Path(tmp) / "data.csv"
            headers = list(rows[0].keys())
            with dataset_path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            inventory = fabulanet_tool.build_inventory(rows, dataset_path)
            self.assertEqual(inventory["history"]["rows"], len(rows))
            self.assertEqual(inventory["history"]["columns"], len(headers))
            target_cov = inventory["target_coverage"]
            self.assertEqual(target_cov["AVG_RATING"]["non_missing"], len(rows))
            self.assertEqual(target_cov["PENGUIN_CL"]["missing"], len(rows))
            self.assertIn("BOOK_ID", inventory["identifier_fields"])

            stats, dictionary = fabulanet_tool.compute_target_statistics(rows)
            by_var = {item["variable"]: item for item in stats}
            self.assertEqual(by_var["PULITZER"]["positive_count"], 1)
            self.assertEqual(by_var["AVG_RATING"]["n_missing"], 0)
            self.assertNotIn("composite", str([t["variable"] for t in dictionary["targets"]]).lower())
            families = {target["target_family"] for target in dictionary["targets"]}
            self.assertTrue(families <= set(fabula_io.TARGET_FAMILIES))
            unresolved = [t for t in dictionary["targets"] if t["definition_status"] == "unresolved"]
            self.assertTrue(any(t["variable"] == "PENGUIN_CL" for t in unresolved))

            crosswalk = fabula_specs.build_crosswalk_rows(headers)
            fabula_rows = [row for row in crosswalk if row["system"] == "fabulanet"]
            eco_rows = [row for row in crosswalk if row["system"] == "eco"]
            self.assertEqual({row["feature_name"] for row in fabula_rows}, set(headers))
            self.assertTrue(any(row["feature_name"] == "readability.flesch_reading_ease" for row in eco_rows))
            for row in crosswalk:
                self.assertIn(row["mapping_status"], fabula_io.MAPPING_STATUSES)
            direct = [row for row in fabula_rows if row["mapping_status"] == "directly_comparable"]
            self.assertTrue(any(row["feature_name"] == "READABILITY_FLESCH_EASE" for row in direct))

    def test_matching_requires_manual_verification_and_flags_ambiguous(self):
        fabula_rows = [
            {"BOOK_ID": 1, "TITLE": "alpha", "AUTH_FIRST": "Author", "AUTH_LAST": "One"},
            {"BOOK_ID": 2, "TITLE": "alpha", "AUTH_FIRST": "Author", "AUTH_LAST": "One"},
            {"BOOK_ID": 3, "TITLE": "beta", "AUTH_FIRST": "Author", "AUTH_LAST": "Two"},
        ]
        records = [
            {"record_id": "r-alpha", "title": "Alpha", "author": "Author One", "language": "en", "report_path": "a/report.json", "work_id": "w1", "edition_id": "e1", "excluded": False, "exclusion_reasons": []},
            {"record_id": "r-beta", "title": "Beta", "author": "Author Two", "language": "en", "report_path": "b/report.json", "work_id": "w2", "edition_id": "e2", "excluded": False, "exclusion_reasons": []},
            {"record_id": "r-noauthor", "title": "Gamma", "author": None, "language": "en", "report_path": "c/report.json", "work_id": "w3", "edition_id": "e3", "excluded": False, "exclusion_reasons": []},
        ]
        rows, report = fabula_io.match_reports(records, fabula_rows)
        by_id = {row["eco_record_id"]: row for row in rows}
        self.assertEqual(by_id["r-alpha"]["match_status"], "ambiguous")
        self.assertFalse(by_id["r-alpha"]["eligible_for_descriptive_comparison"])
        self.assertEqual(by_id["r-beta"]["match_status"], "probable")
        self.assertFalse(by_id["r-beta"]["manual_verified"])
        self.assertIn("missing_author", by_id["r-noauthor"]["exclusion_reasons"])
        self.assertEqual(report["status_counts_all"].get("verified", 0), 0)

        manual = {
            "r-alpha": {
                "eco_record_id": "r-alpha",
                "match_status": "verified",
                "fabula_book_id": "1",
                "edition_identity_verified": "false",
                "edition_comparability_notes": "work only",
                "evidence": "manual review",
            }
        }
        rows2, report2 = fabula_io.match_reports(
            records, fabula_rows, manual_decisions=manual, manual_source="manual.csv"
        )
        by_id2 = {row["eco_record_id"]: row for row in rows2}
        self.assertEqual(by_id2["r-alpha"]["match_status"], "verified")
        self.assertTrue(by_id2["r-alpha"]["work_identity_verified"])
        self.assertFalse(by_id2["r-alpha"]["edition_identity_verified"])
        self.assertTrue(by_id2["r-alpha"]["eligible_for_descriptive_comparison"])
        self.assertEqual(report2["status_counts_all"]["verified"], 1)

    def test_associations_and_multiple_testing_correction(self):
        rows = synthetic_fabula_rows(count=6)
        dataset = []
        report_records = []
        matched_rows = []
        for index, row in enumerate(rows):
            dataset.append(row)
            record = {
                "record_id": f"r-{index}",
                "work_id": f"w-{index}",
                "edition_id": f"e-{index}",
                "title": row["TITLE"],
                "author": f"{row['AUTH_FIRST']} {row['AUTH_LAST']}",
                "features": {
                    "readability.flesch_reading_ease": 70.0 + index,
                    "readability.flesch_kincaid_grade": 6.0 + index * 0.2,
                    "readability.automated_readability_index": 6.5 + index * 0.1,
                    "readability.smog_index": 7.0 + index * 0.1,
                },
            }
            report_records.append(record)
            matched_rows.append({
                "eco_record_id": f"r-{index}",
                "fabula_book_id": row["BOOK_ID"],
                "match_status": "verified",
                "eco_title": row["TITLE"],
                "eco_author": record["author"],
                "fabula_author": record["author"],
                "eligible_for_descriptive_comparison": True,
            })
        associations, summary = fabulanet_tool.compute_target_associations(
            matched_rows,
            report_records,
            dataset,
            permutations=5,
            bootstrap_resamples=5,
            seed=7,
        )
        self.assertGreater(summary["estimable_rows"], 0)
        avg_rows = [row for row in associations if row["target"] == "AVG_RATING"]
        self.assertTrue(any(row["association_method"] != "not_estimable" for row in avg_rows))
        estimable = [row for row in associations if row["effect_size"] is not None]
        self.assertTrue(any(row["raw_p_value"] is not None for row in estimable))
        self.assertTrue(any(row["adjusted_q_value"] is not None for row in estimable))
        for row in estimable:
            self.assertGreaterEqual(row["adjusted_q_value"], 0.0)
            self.assertLessEqual(row["adjusted_q_value"], 1.0)
        # Missing labels are pairwise-excluded, not imputed.
        missing_rows = [row for row in associations if row["n_missing_target"] > 0]
        self.assertTrue(missing_rows)

    def test_benjamini_hochberg(self):
        adjusted = fabulanet_tool.benjamini_hochberg([0.01, 0.04, None, 0.03])
        self.assertIsNone(adjusted[2])
        self.assertLessEqual(adjusted[0], adjusted[1])
        self.assertLessEqual(adjusted[3], adjusted[1])

    def test_end_to_end_run_all_and_immutability(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reports_root = root / "reports"
            report_dir = reports_root / "alpha"
            report_dir.mkdir(parents=True)
            (report_dir / "report.json").write_text(json.dumps(minimal_report()), encoding="utf-8")
            dataset_path = root / "data.csv"
            row = synthetic_fabula_rows(count=1)[0]
            headers = list(row.keys())
            with dataset_path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=headers)
                writer.writeheader()
                writer.writerow(row)
            records, _, _, _ = import_reports(reports_root)
            record_id = records[0]["record_id"]
            manual_path = root / "manual.csv"
            manual_path.write_text(
                "eco_record_id,match_status,fabula_book_id,edition_identity_verified,edition_comparability_notes,evidence\n"
                f"{record_id},verified,1000,false,\"work only\",\"exact title and author\"\n",
                encoding="utf-8",
            )
            output = root / "out"
            result = fabulanet_tool.run_all(
                dataset_path=dataset_path,
                reports_path=reports_root,
                output_dir=output,
                manual_matches_path=manual_path,
                overwrite=False,
                permutations=5,
                bootstrap_resamples=5,
                seed=7,
            )
            self.assertEqual(result["verified_matches"], 1)
            self.assertEqual(result["eligible_descriptive"], 1)
            self.assertEqual(result["estimable_associations"], 0)
            for filename in (
                "dataset_inventory.json", "dataset_inventory.md", "target_dictionary.json",
                "target_statistics.csv", "sampling_bias.md", "feature_crosswalk.csv",
                "feature_gaps.md", "matched_works.csv", "match_report.md",
                "eligible_matched_works.json", "feature_comparison.csv",
                "target_associations.csv", "feature_redundancy.csv", "comparison_findings.md",
                "findings.md", "decision_record.md",
            ):
                self.assertTrue((output / filename).exists(), filename)
            self.assertTrue((output / "figures" / "target_missingness.svg").exists())
            with self.assertRaises(FileExistsError):
                fabulanet_tool.run_all(
                    dataset_path=dataset_path,
                    reports_path=reports_root,
                    output_dir=output,
                    manual_matches_path=manual_path,
                    overwrite=False,
                    permutations=1,
                    bootstrap_resamples=1,
                )


if __name__ == "__main__":
    unittest.main()
