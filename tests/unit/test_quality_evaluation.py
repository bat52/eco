import json
import tempfile
import unittest
from pathlib import Path

from eco.benchmark import (
    TARGETS,
    QualityEvaluationError,
    evaluate_book_quality,
    regression_pairwise_accuracy,
)
from eco.storage import read_json


def make_record(index, *, author=None, merit=None, reception=None, recognition=None):
    author_name = author or f"Author {index // 2}"
    sentence_mean = 20.0 - index
    mattr = 0.70 + (index % 5) * 0.01
    return {
        "record_id": f"r{index:02d}",
        "work_id": f"w{index:02d}",
        "edition_id": f"e{index:02d}",
        "title": f"Work {index:02d}",
        "author": author_name,
        "language": "en",
        "publication_year": 1900 + (index % 4) * 10,
        "period": f"period-{index % 3}",
        "genre": f"genre-{index % 2}",
        "translator": None,
        "word_count": 5000 + index * 1500,
        "report_path": f"reports/w{index:02d}/report.json",
        "report_sha256": "0" * 64,
        "eco_version": "0.1.0",
        "schema_version": "0.1",
        "input_hash": f"{index:064d}",
        "config_hash": "c" * 64,
        "analysis_timestamp": "2026-01-01T00:00:00Z",
        "enabled_analyzers": ["sentence", "lexical"],
        "excluded_metrics": [],
        "document_id": f"d{index:02d}",
        "report_warnings": [],
        "metric_warnings": [],
        "metric_versions": {"sentence.length.mean": "0.1", "lexical.mattr": "0.1"},
        "metric_ids": ["sentence.length.mean", "lexical.mattr"],
        "features": {
            "sentence.length.mean": sentence_mean,
            "lexical.mattr": mattr,
        },
        "labels": {
            "literary_merit": {
                "value": merit if merit is not None else float(index % 10),
                "source": "human rubric",
                "collection_date": "2026-01-01",
                "sample_size": 2,
                "confidence": 0.8,
                "provenance": "annotation records",
                "usable": True,
            },
            "reader_reception": {
                "value": reception if reception is not None else float(10 - (index % 7)),
                "source": "Goodreads snapshot",
                "collection_date": "2026-01-02",
                "sample_size": 100,
                "confidence": None,
                "provenance": "stored snapshot",
                "usable": True,
            },
            "critical_recognition": {
                "value": recognition if recognition is not None else 1.0,
                "source": "award records",
                "collection_date": "2026-01-03",
                "sample_size": 1,
                "confidence": 0.9,
                "provenance": "award citations",
                "usable": True,
            },
        },
        "flags": {},
        "comparability_flags": [],
        "excluded": False,
        "exclusion_reasons": [],
        "warnings": [],
    }


def write_dataset(directory: Path, records):
    directory.mkdir(parents=True, exist_ok=True)
    table = {
        "schema_version": "0.1",
        "label_targets": list(TARGETS),
        "feature_columns": ["sentence.length.mean", "lexical.mattr"],
        "feature_groups": {
            "stylistic_control_and_rhythm": ["sentence.length.mean"],
            "lexical_profile": ["lexical.mattr"],
        },
        "records": records,
    }
    (directory / "feature_table.json").write_text(json.dumps(table), encoding="utf-8")
    (directory / "manifest.json").write_text(
        json.dumps({"feature_groups": table["feature_groups"], "warnings": []}),
        encoding="utf-8",
    )
    return directory


class QualityEvaluationTests(unittest.TestCase):
    def test_pairwise_accuracy_handles_ties_and_constant_predictions(self):
        self.assertEqual(regression_pairwise_accuracy([1, 2, 3], [1, 2, 3]), 1.0)
        self.assertEqual(regression_pairwise_accuracy([3, 2, 1], [1, 2, 3]), 0.0)
        self.assertEqual(regression_pairwise_accuracy([1, 1, 2], [0, 0, 1]), 1.0)
        self.assertIsNone(regression_pairwise_accuracy([1, 1, 1], [1, 2, 3]))

    def test_end_to_end_baselines_are_author_held_out_and_target_specific(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = []
            for index in range(30):
                # Strong signal for literary merit, deliberately unrelated reception target.
                records.append(
                    make_record(
                        index,
                        merit=float(index) * 2.0 + (index % 2) * 0.1,
                        reception=float((index * 7) % 11),
                        recognition=1.0,
                    )
                )
            dataset = write_dataset(root / "dataset", records)
            output = root / "evaluation"
            result = evaluate_book_quality(
                dataset,
                output,
                targets=["literary_merit", "reader_reception", "critical_recognition"],
                seed=7,
                bootstrap_resamples=20,
            )
            self.assertEqual(set(result["targets"]), set(TARGETS))
            self.assertNotIn("overall_quality", result["targets"])

            merit = result["targets"]["literary_merit"]
            split = merit["split"]
            self.assertEqual(split["leakage_problems"], [])
            self.assertTrue(split["sizes"]["test"] > 0)
            author_sets = [set(split["authors"][name]) for name in ("train", "validation", "test")]
            for first in range(3):
                for second in range(first + 1, 3):
                    self.assertFalse(author_sets[first] & author_sets[second])
            self.assertEqual(merit["primary_model"], "metadata_plus_eco")
            self.assertIn("naive_mean", merit["models"])
            self.assertIn("metadata_only", merit["models"])
            self.assertIn("metadata_plus_stylistic_control_and_rhythm", merit["models"])
            self.assertIn("metadata_plus_lexical_profile", merit["models"])
            self.assertIn("eco_features_only", merit["models"])
            self.assertIn("metadata_plus_eco", merit["models"])
            metadata_columns = merit["models"]["metadata_only"]["test"]["feature_columns"]
            self.assertTrue(metadata_columns)
            self.assertTrue(all(column.startswith("meta.") for column in metadata_columns))
            eco_columns = merit["models"]["eco_features_only"]["test"]["feature_columns"]
            self.assertTrue(eco_columns)
            self.assertFalse(any(column.startswith("meta.") for column in eco_columns))
            eco_test = merit["models"]["metadata_plus_eco"]["test"]
            self.assertGreater(eco_test["spearman_rho"], 0.8)
            self.assertIsNotNone(eco_test["mae"])
            self.assertEqual(len(eco_test["spearman_rho_ci"]), 2)
            self.assertIn("comparison_to_metadata_only", merit)
            self.assertIn("metadata_plus_eco", merit["comparison_to_metadata_only"])

            # Constant recognition labels yield no rank correlation, not an exception.
            recognition_test = result["targets"]["critical_recognition"]["models"]["naive_mean"]["test"]
            self.assertIsNone(recognition_test["spearman_rho"])
            self.assertIsNotNone(recognition_test["mae"])

            # Subgroups and failure cases are reported for the primary model.
            self.assertIn("genre", merit["subgroup_analysis"])
            self.assertIn("length", merit["subgroup_analysis"])
            self.assertIn("author", merit["subgroup_analysis"])
            self.assertTrue(merit["failure_cases"])

            report = read_json(output / "evaluation_report.json")
            self.assertTrue(report["target_taxonomy"]["literary_merit"].startswith("Independent"))
            self.assertTrue((output / "summary.md").exists())
            self.assertTrue((output / "model_comparison.csv").exists())
            self.assertTrue((output / "subgroup_metrics.csv").exists())
            predictions = (output / "predictions.csv").read_text(encoding="utf-8")
            self.assertIn("literary_merit", predictions)
            self.assertIn("metadata_plus_eco", predictions)

            with self.assertRaises(FileExistsError):
                evaluate_book_quality(dataset, output)
            evaluate_book_quality(dataset, output, overwrite=True, targets=["reader_reception"])

    def test_single_target_and_invalid_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dataset = write_dataset(root / "dataset", [make_record(index) for index in range(8)])
            result = evaluate_book_quality(dataset, root / "out", targets=["reader_reception"])
            self.assertEqual(list(result["targets"]), ["reader_reception"])
            with self.assertRaises(QualityEvaluationError):
                evaluate_book_quality(dataset, root / "out2", targets=["overall_quality"])
            with self.assertRaises(QualityEvaluationError):
                evaluate_book_quality(dataset, root / "out3", ratios="0.5,0.5")
            with self.assertRaises(FileExistsError):
                evaluate_book_quality(dataset, root / "out")

    def test_no_labels_and_excluded_records_are_handled_without_scoring(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = [make_record(index) for index in range(6)]
            for record in records:
                record["labels"] = {target: None for target in TARGETS}
            dataset = write_dataset(root / "dataset", records)
            result = evaluate_book_quality(dataset, root / "out", bootstrap_resamples=0)
            for target in TARGETS:
                block = result["targets"][target]
                self.assertEqual(block["models"], {})
                self.assertIsNone(block["primary_model"])
                self.assertTrue(block["warnings"])

            records = [make_record(index) for index in range(6)]
            records[0]["excluded"] = True
            records[0]["exclusion_reasons"] = ["duplicate_input_hash:test"]
            dataset = write_dataset(root / "dataset-excluded", records)
            result = evaluate_book_quality(dataset, root / "out-excluded", targets=["literary_merit"])
            self.assertEqual(result["targets"]["literary_merit"]["label_summary"]["usable_labeled_records"], 5)

    def test_does_not_feed_reception_labels_into_literary_merit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = [make_record(index) for index in range(12)]
            for record in records:
                record["labels"]["literary_merit"] = None
            dataset = write_dataset(root / "dataset", records)
            result = evaluate_book_quality(dataset, root / "out", targets=["literary_merit"])
            block = result["targets"]["literary_merit"]
            self.assertEqual(block["label_summary"]["usable_labeled_records"], 0)
            self.assertEqual(block["models"], {})
            self.assertIsInstance(block["warnings"], list)
            self.assertIn("no usable numeric labels", block["warnings"][0])


if __name__ == "__main__":
    unittest.main()
