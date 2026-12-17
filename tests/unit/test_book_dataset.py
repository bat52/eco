import json
import tempfile
import unittest
from pathlib import Path

from eco.benchmark import (
    DatasetError,
    TARGETS,
    build_book_dataset,
    import_reports,
    load_book_dataset,
    load_book_labels,
)
from eco.storage.manifest import sha256_file

REPO_ROOT = Path(__file__).resolve().parents[2]


def make_report(
    *,
    title="Work",
    author="Author",
    language="en",
    input_hash="a" * 64,
    schema_version="0.1",
    metrics=None,
    warnings=None,
    doc_id="doc-1",
    sections=None,
):
    if metrics is None:
        metrics = [
            {
                "metric_id": "sentence.length.mean",
                "value": 12.5,
                "scope": "document",
                "version": "0.1",
                "warnings": [],
            },
            {
                "metric_id": "lexical.mattr",
                "value": 0.78,
                "scope": "document",
                "version": "0.1",
                "warnings": [],
            },
            {
                "metric_id": "sentence.length.percentiles",
                "value": {"p10": 5.0, "p90": 25.0},
                "scope": "document",
                "version": "0.1",
                "warnings": [],
            },
            {
                "metric_id": "repetition.top_content_words",
                "value": [{"word": "the", "count": 3}],
                "scope": "document",
                "version": "0.1",
                "warnings": [],
            },
        ]
    return {
        "schema_version": schema_version,
        "manifest": {
            "eco_version": "0.1.0",
            "schema_version": schema_version,
            "input_hash": input_hash,
            "config_hash": "b" * 64,
            "timestamp": "2026-01-01T00:00:00Z",
            "language": language,
            "enabled_analyzers": ["sentence", "lexical", "repetition"],
            "excluded_metrics": [],
        },
        "documents": [
            {
                "document": {
                    "id": doc_id,
                    "title": title,
                    "author": author,
                    "language": language,
                    "source": f"{title}.txt",
                    "edition": None,
                    "license": "test license",
                    "provenance": "test provenance",
                    "token_count": 1234,
                    "metadata": {"publication_year": 1900, "genre": "test"},
                },
                "metrics": metrics,
                "sections": sections or [],
            }
        ],
        "warnings": warnings or [],
    }


def write_report(directory: Path, payload, name="report.json") -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / name
    if isinstance(payload, str):
        path.write_text(payload, encoding="utf-8")
    else:
        path.write_text(json.dumps(payload), encoding="utf-8")
    return path


class BookDatasetTests(unittest.TestCase):
    def test_import_flags_malformed_partial_duplicate_and_incomparable_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reports"
            write_report(root / "a", make_report(title="A", author="Author A", input_hash="1" * 64))
            write_report(root / "b", make_report(title="B", author="Author B", input_hash="2" * 64))
            write_report(root / "c", make_report(title="C", author="Author C", input_hash="3" * 64))
            write_report(root / "broken", "{ not json")
            write_report(
                root / "partial",
                make_report(title="Partial", author="Author P", input_hash="4" * 64, metrics=[]),
            )
            write_report(
                root / "duplicate",
                make_report(title="A copy", author="Author A", input_hash="1" * 64, doc_id="doc-1"),
            )
            write_report(
                root / "french",
                make_report(title="Livre", author="Auteur", language="fr", input_hash="5" * 64),
            )
            non_report = root / "notes.txt"
            non_report.write_text("not a report", encoding="utf-8")

            records, sources, warnings, _ = import_reports(root)
            self.assertEqual(len(records), 7)
            self.assertEqual(len(sources), 7)

            output = Path(tmp) / "dataset"
            result = build_book_dataset(root, output)
            manifest = result["manifest"]
            table = result["table"]
            by_title = {record.get("title"): record for record in table["records"]}

            self.assertTrue(by_title["A"]["excluded"] is False)
            self.assertTrue(any("malformed_report" in reason for record in table["records"]
                                for reason in record["exclusion_reasons"]))
            self.assertIn("partial_report:no_document_metrics", by_title["Partial"]["exclusion_reasons"])
            self.assertTrue(by_title["A copy"]["excluded"])
            self.assertTrue(any("duplicate_input_hash" in reason for reason in by_title["A copy"]["exclusion_reasons"]))
            self.assertTrue(by_title["Livre"]["excluded"])
            self.assertIn("language_mismatch", by_title["Livre"]["exclusion_reasons"])
            self.assertEqual(manifest["counts"]["reports_scanned"], 7)
            self.assertEqual(manifest["counts"]["records"], 7)
            self.assertEqual(manifest["counts"]["included_records"], 3)
            self.assertEqual(manifest["counts"]["excluded_records"], 4)
            self.assertGreaterEqual(manifest["counts"]["features"], 4)
            self.assertTrue(manifest["warnings"])
            self.assertTrue((output / "feature_table.json").exists())
            self.assertTrue((output / "feature_table.csv").exists())
            self.assertTrue((output / "summary.md").exists())

            sources_by_path = {item["path"]: item for item in manifest["reports"]}
            a_report = root / "a" / "report.json"
            a_entry = next(item for path, item in sources_by_path.items() if path.endswith("a/report.json"))
            self.assertEqual(a_entry["sha256"], sha256_file(a_report)[0])

            with self.assertRaises(FileExistsError):
                build_book_dataset(root, output)
            build_book_dataset(root, output, overwrite=True)

    def test_feature_flattening_and_section_summaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reports"
            sections = [
                {
                    "id": "s1",
                    "heading": "One",
                    "order": 1,
                    "metrics": [{"metric_id": "sentence.length.mean", "value": 10.0}],
                    "paragraphs": [],
                },
                {
                    "id": "s2",
                    "heading": "Two",
                    "order": 2,
                    "metrics": [{"metric_id": "sentence.length.mean", "value": 20.0}],
                    "paragraphs": [],
                },
            ]
            write_report(
                root / "a",
                make_report(title="A", author="Author A", input_hash="9" * 64, sections=sections),
            )
            result = build_book_dataset(root, Path(tmp) / "out")
            record = result["table"]["records"][0]
            features = record["features"]
            self.assertEqual(features["sentence.length.mean"], 12.5)
            self.assertEqual(features["sentence.length.percentiles.p10"], 5.0)
            self.assertNotIn("repetition.top_content_words", features)
            self.assertEqual(features["section.sentence.length.mean.mean"], 15.0)
            self.assertEqual(features["section.sentence.length.mean.min"], 10.0)
            self.assertEqual(features["section.sentence.length.mean.max"], 20.0)

    def test_labels_keep_targets_separate_and_preserve_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "reports"
            report_a = write_report(root / "a", make_report(title="A", author="Author A", input_hash="1" * 64))
            write_report(root / "b", make_report(title="B", author="Author B", input_hash="2" * 64))
            labels = {
                "schema_version": "0.1",
                "works": [
                    {
                        "work_id": "work-a",
                        "edition_id": "edition-a",
                        "report_path": str(report_a),
                        "title": "A",
                        "author": "Author A",
                        "language": "en",
                        "publication_year": 1901,
                        "period": "early 20c",
                        "genre": "novel",
                        "flags": {"translation": False},
                        "labels": {
                            "literary_merit": {
                                "value": 4.0,
                                "source": "two human annotators",
                                "collection_date": "2026-01-01",
                                "sample_size": 2,
                                "confidence": 0.9,
                                "provenance": "rubric v0.1 records",
                            },
                            "reader_reception": {
                                "value": 3.8,
                                "source": "Goodreads snapshot",
                                "collection_date": "2026-01-02",
                                "sample_size": 500,
                                "confidence": None,
                                "provenance": "stored snapshot",
                            },
                            "critical_recognition": {
                                "value": 1.0,
                                "source": "award records",
                                "collection_date": "2026-01-03",
                                "sample_size": 1,
                                "confidence": 0.95,
                                "provenance": "award citation",
                            },
                        },
                    },
                    {
                        "work_id": "work-b",
                        "title": "B",
                        "author": "Author B",
                        "labels": {"literary_merit": None},
                    },
                    {
                        "work_id": "work-missing",
                        "title": "Missing Work",
                        "author": "Nobody",
                        "labels": {"literary_merit": None},
                    },
                ],
            }
            labels_path = Path(tmp) / "labels.json"
            labels_path.write_text(json.dumps(labels), encoding="utf-8")
            result = build_book_dataset(root, Path(tmp) / "out", labels_path=labels_path)
            records = {record["work_id"]: record for record in result["table"]["records"]}
            self.assertEqual(records["work-a"]["labels"]["literary_merit"]["value"], 4.0)
            self.assertEqual(records["work-a"]["labels"]["reader_reception"]["value"], 3.8)
            self.assertEqual(records["work-a"]["labels"]["critical_recognition"]["value"], 1.0)
            self.assertEqual(records["work-a"]["labels"]["literary_merit"]["source"], "two human annotators")
            self.assertEqual(records["work-a"]["genre"], "novel")
            self.assertEqual(records["work-a"]["report_path"], "reports/a/report.json")
            self.assertEqual(result["manifest"]["labels"]["matched"], 2)
            self.assertEqual(result["manifest"]["labels"]["unmatched"], 1)
            self.assertTrue(records["work-missing"]["excluded"])
            self.assertIn("missing_report_for_labels", records["work-missing"]["exclusion_reasons"])
            self.assertIn("missing_report_for_labels", records["work-missing"]["comparability_flags"])
            table, manifest, digest, table_path = load_book_dataset(Path(tmp) / "out")
            self.assertEqual(len(table["records"]), 3)
            self.assertEqual(len(digest), 64)
            self.assertEqual(table_path.name, "feature_table.json")

            csv_text = (Path(tmp) / "out" / "feature_table.csv").read_text(encoding="utf-8")
            self.assertIn("label_literary_merit_source", csv_text)
            self.assertIn("label_reader_reception_value", csv_text)
            self.assertIn("two human annotators", csv_text)

    def test_label_validation_rejects_unknown_target_and_missing_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad_target = Path(tmp) / "bad_target.json"
            bad_target.write_text(
                json.dumps({"works": [{"work_id": "w", "labels": {"overall_quality": {"value": 4}}}]}),
                encoding="utf-8",
            )
            with self.assertRaises(DatasetError):
                load_book_labels(bad_target)
            bad_provenance = Path(tmp) / "bad_provenance.json"
            bad_provenance.write_text(
                json.dumps(
                    {
                        "works": [
                            {
                                "work_id": "w",
                                "labels": {
                                    "literary_merit": {
                                        "value": 4,
                                        "source": "human",
                                        "collection_date": "2026-01-01",
                                        "provenance": None,
                                    }
                                },
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaises(DatasetError):
                load_book_labels(bad_provenance)
            unknown_field = Path(tmp) / "unknown_field.json"
            unknown_field.write_text(
                json.dumps(
                    {
                        "works": [
                            {
                                "work_id": "w",
                                "labels": {"literary_merit": {"value": 4, "rating": 5}},
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaises(DatasetError):
                load_book_labels(unknown_field)

    def test_existing_reports_build_into_consistent_table(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = build_book_dataset(
                REPO_ROOT / "reports",
                Path(tmp) / "out",
                labels_path=REPO_ROOT / "data" / "annotations" / "book_labels.example.json",
            )
            manifest = result["manifest"]
            self.assertEqual(manifest["counts"]["reports_scanned"], 9)
            self.assertEqual(manifest["counts"]["records"], 9)
            self.assertEqual(manifest["counts"]["included_records"], 9)
            self.assertEqual(manifest["counts"]["excluded_records"], 0)
            self.assertEqual(manifest["labels"]["matched"], 9)
            self.assertEqual(manifest["labels"]["unmatched"], 0)
            self.assertEqual(set(manifest["label_targets"]), set(TARGETS))
            self.assertIn("sentence.length.mean", manifest["feature_columns"])
            for record in result["table"]["records"]:
                self.assertEqual(record["report_sha256"], sha256_file(REPO_ROOT / record["report_path"])[0])
                self.assertIsNotNone(record["input_hash"])
                self.assertIsNotNone(record["config_hash"])
                self.assertIn("literary_merit", record["labels"])
                self.assertIn("reader_reception", record["labels"])
                self.assertIn("critical_recognition", record["labels"])
            labels_by_work = {record["work_id"]: record for record in result["table"]["records"]}
            self.assertTrue(labels_by_work["metamorphosis"]["flags"]["translation"])
            self.assertIn("translation", labels_by_work["metamorphosis"]["comparability_flags"])

    def test_report_path_missing_returns_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(DatasetError):
                import_reports(Path(tmp) / "missing")
            empty = Path(tmp) / "empty"
            empty.mkdir()
            with self.assertRaises(DatasetError):
                import_reports(empty)


if __name__ == "__main__":
    unittest.main()
