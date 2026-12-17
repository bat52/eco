import json
import tempfile
import unittest
from pathlib import Path

from eco.benchmark import (
    binned_calibration,
    check_no_leakage,
    expected_calibration_error,
    make_splits,
    pairwise_ranking_accuracy,
    run_benchmark,
    spearman_rank_correlation,
)
from eco.util.simple_yaml import YAMLParseError, loads


class SimpleYamlTests(unittest.TestCase):
    def test_nested_maps_lists_and_inline_lists(self):
        parsed = loads(
            "# comment\n"
            "name: demo\n"
            "enabled: true\n"
            "count: 3\n"
            "ratio: 0.5\n"
            "title: \"Hello # world\"\n"
            "splits:\n"
            "  seed: 42\n"
            "  ratios: [0.6, 0.2, 0.2]\n"
            "metrics:\n"
            "  - sentence.length.mean\n"
            "  - 'lexical.mattr'\n"
            "directions:\n"
            "  repetition: lower\n"
        )
        self.assertEqual(parsed["name"], "demo")
        self.assertIs(parsed["enabled"], True)
        self.assertEqual(parsed["count"], 3)
        self.assertEqual(parsed["ratio"], 0.5)
        self.assertEqual(parsed["title"], "Hello # world")
        self.assertEqual(parsed["splits"]["ratios"], [0.6, 0.2, 0.2])
        self.assertEqual(parsed["metrics"], ["sentence.length.mean", "lexical.mattr"])
        self.assertEqual(parsed["directions"]["repetition"], "lower")

    def test_invalid_yaml_raises(self):
        with self.assertRaises(YAMLParseError):
            loads("\tname: bad\n")
        with self.assertRaises(YAMLParseError):
            loads("name demo\n")


class SplitTests(unittest.TestCase):
    def test_grouped_splits_do_not_leak_authors_or_works(self):
        records = []
        for author_index in range(12):
            for work_index in range(2):
                records.append({
                    "id": f"a{author_index}w{work_index}",
                    "author": f"Author {author_index}",
                    "work": f"Work {author_index}-{work_index}",
                })
        splits = make_splits(records, ratios=(0.5, 0.25, 0.25), seed=7)
        self.assertEqual(sum(len(v) for v in splits.values()), len(records))
        self.assertEqual(check_no_leakage(splits), [])
        all_authors = [set(r["author"] for r in v) for v in splits.values()]
        for i in range(len(all_authors)):
            for j in range(i + 1, len(all_authors)):
                self.assertFalse(all_authors[i] & all_authors[j])
        again = make_splits(records, ratios=(0.5, 0.25, 0.25), seed=7)
        self.assertEqual(splits, again)

    def test_same_work_different_authors_stay_together(self):
        records = [
            {"id": "1", "author": "A", "work": "Shared"},
            {"id": "2", "author": "B", "work": "Shared"},
            {"id": "3", "work": "Solo"},
            {"id": "4", "work": "Other"},
        ]
        splits = make_splits(records, ratios=(0.5, 0.25, 0.25), seed=1)
        locations = {}
        for split_name, split_records in splits.items():
            for record in split_records:
                locations[record["id"]] = split_name
        self.assertEqual(locations["1"], locations["2"])

    def test_invalid_ratios(self):
        with self.assertRaises(ValueError):
            make_splits([{"id": "1"}], ratios=(0, 0, 0))


class MetricTests(unittest.TestCase):
    def test_spearman_and_ties(self):
        self.assertAlmostEqual(spearman_rank_correlation([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        self.assertAlmostEqual(spearman_rank_correlation([1, 2, 3, 4], [40, 30, 20, 10]), -1.0)
        self.assertIsNone(spearman_rank_correlation([1, 1, 1], [1, 2, 3]))
        self.assertIsNone(spearman_rank_correlation([1], [2]))
        self.assertIsNotNone(spearman_rank_correlation([1, 2, 2, 3], [1, 2, 3, 4]))

    def test_pairwise_accuracy_directions_and_ties(self):
        pairs = [(3, 2, "a"), (1, 2, "b"), (2, 2, "tie")]
        result = pairwise_ranking_accuracy(pairs)
        self.assertEqual(result["correct"], 3)
        self.assertEqual(result["accuracy"], 1.0)
        lower = pairwise_ranking_accuracy([(1, 2, "a"), (2, 1, "b")], higher_is_better=False)
        self.assertEqual(lower["accuracy"], 1.0)
        self.assertIsNone(pairwise_ranking_accuracy([])["accuracy"])
        with self.assertRaises(ValueError):
            pairwise_ranking_accuracy([(1, 2, "c")])

    def test_calibration(self):
        confidences = [0.1, 0.2, 0.8, 0.9]
        correct = [False, False, True, True]
        bins = binned_calibration(confidences, correct, n_bins=2)
        self.assertEqual(len(bins), 2)
        self.assertAlmostEqual(expected_calibration_error(confidences, correct, n_bins=2), 0.15)
        self.assertIsNone(expected_calibration_error([], []))


class BenchmarkRunTests(unittest.TestCase):
    def test_run_benchmark_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            passages = []
            passages.append({
                "id": "p1", "author": "A", "work": "W1", "genre": "g", "period": "19c", "variant": "original",
                "text": "The road was dark and quiet. Mara walked slowly along the stone wall.",
                "ratings": {"clarity": 4},
            })
            passages.append({
                "id": "p2", "author": "A", "work": "W1", "genre": "g", "period": "19c", "variant": "clarified",
                "text": "The road was dark and quiet. Mara walked slowly beside the stone wall.",
                "ratings": {"clarity": 5},
            })
            passages.append({
                "id": "p3", "author": "B", "work": "W2", "genre": "h", "period": "20c", "variant": "repetitive",
                "text": "The road was dark and the road was dark. The road was dark again and again.",
                "ratings": {"clarity": 2},
            })
            passages.append({
                "id": "p4", "author": "C", "work": "W3", "genre": "h", "period": "20c", "variant": "original",
                "text": "Rain fell quickly. Every window shone gold. Somewhere a bell sounded twice.",
                "ratings": {"clarity": 4},
            })
            annotations = {
                "schema_version": "0.1",
                "passages": passages,
                "preferences": [
                    {"id": "pref1", "a": "p2", "b": "p1", "preferred": "a", "dimension": "clarity"},
                    {"id": "pref2", "a": "p4", "b": "p3", "preferred": "a", "dimension": "clarity"},
                ],
            }
            annotation_path = root / "annotations.json"
            annotation_path.write_text(json.dumps(annotations), encoding="utf-8")
            manifest_path = root / "experiment.yaml"
            manifest_path.write_text(
                "name: test-benchmark\n"
                "language: en\n"
                "annotations: annotations.json\n"
                "splits:\n"
                "  seed: 3\n"
                "  ratios: [0.5, 0.25, 0.25]\n"
                "metrics:\n"
                "  - sentence.length.mean\n"
                "  - lexical.type_token_ratio\n"
                "  - repetition.repeated_ngram_types\n"
                "targets:\n"
                "  - clarity\n"
                "metric_directions:\n"
                "  repetition.repeated_ngram_types: lower\n"
                "subgroups: [genre, length]\n",
                encoding="utf-8",
            )
            out = root / "out"
            result = run_benchmark(manifest_path, out)
            self.assertEqual(result["passage_count"], 4)
            self.assertEqual(result["leakage_problems"], [])
            self.assertIn("clarity", result["correlations"]["overall"])
            self.assertIn("sentence.length.mean", result["correlations"]["overall"]["clarity"])
            self.assertEqual(result["pairwise"]["repetition.repeated_ngram_types"]["n"], 2)
            self.assertTrue((out / "benchmark_report.json").exists())
            self.assertTrue((out / "summary.md").exists())
            self.assertTrue((out / "correlations.csv").exists())
            with self.assertRaises(FileExistsError):
                run_benchmark(manifest_path, out)
            run_benchmark(manifest_path, out, overwrite=True)

    def test_benchmark_detects_leakage_and_unknown_preferences(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            annotations = {
                "passages": [
                    {"id": "p1", "author": "A", "text": "Text one.", "ratings": {"clarity": 3}},
                    {"id": "p2", "author": "A", "text": "Text two.", "ratings": {"clarity": 4}},
                ],
                "preferences": [{"a": "p1", "b": "missing", "preferred": "a"}],
            }
            (root / "a.json").write_text(json.dumps(annotations), encoding="utf-8")
            manifest = root / "m.yaml"
            manifest.write_text("name: bad\nlanguage: en\nannotations: a.json\nmetrics: [sentence.count]\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                run_benchmark(manifest, root / "out")


if __name__ == "__main__":
    unittest.main()
