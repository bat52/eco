import tempfile
import unittest
from pathlib import Path

from eco.analyzer import analyze_document
from eco.compare import compare_reports, evaluate_gate, render_comparison_summary
from eco.config import default_config
from eco.models.analysis import AnalysisReport, InputRecord
from eco.models.document import Document, Paragraph, Section
from eco.storage import (
    build_analysis_report,
    load_report,
    read_json,
    write_report_bundle,
)


def make_doc(text, doc_id="doc-test", source="story.md"):
    paragraphs = tuple(Paragraph(f"p{i:04d}", i, t) for i, t in enumerate(text.split("\n\n"), start=1))
    section = Section("s001", "Chapter", 1, paragraphs)
    return Document(
        id=doc_id,
        title="Story",
        author="Writer",
        language="en",
        source=source,
        edition=None,
        license="own work",
        provenance="unit test",
        sections=(section,),
    )


def input_record(digest="abc", path="story.md"):
    return InputRecord(path=path, sha256=digest, bytes=10, document_id="doc-test")


class StorageAndCompareTests(unittest.TestCase):
    def test_report_bundle_roundtrip_and_immutability(self):
        config = default_config("en")
        doc = make_doc("First sentence. Second sentence.\n\nThird paragraph here.")
        report = build_analysis_report([doc], config, [input_record()], timestamp="2020-01-01T00:00:00Z")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "report"
            write_report_bundle(report, out)
            self.assertTrue((out / "report.json").exists())
            self.assertTrue((out / "summary.md").exists())
            self.assertTrue((out / "metrics.csv").exists())
            loaded = load_report(out)
            self.assertEqual(loaded.to_dict(), report.to_dict())
            self.assertIn("sentence.length.histogram", (out / "summary.md").read_text(encoding="utf-8"))
            self.assertIn("composite literary-quality score", (out / "summary.md").read_text(encoding="utf-8"))
            raw = read_json(out / "report.json")
            self.assertEqual(raw["manifest"]["config_hash"], config.config_hash())
            self.assertEqual(len(raw["manifest"]["input_hash"]), 64)
            with self.assertRaises(FileExistsError):
                write_report_bundle(report, out)
            write_report_bundle(report, out, overwrite=True)

    def test_manifest_hashes_record_inputs_and_config(self):
        config = default_config("en")
        doc = make_doc("Text.")
        report = build_analysis_report([doc], config, [input_record("a" * 64)])
        self.assertEqual(len(report.manifest.inputs), 1)
        self.assertEqual(report.manifest.inputs[0].sha256, "a" * 64)
        self.assertEqual(report.manifest.config_hash, config.config_hash())
        self.assertEqual(len(report.manifest.input_hash), 64)
        self.assertEqual(report.manifest.timestamp[-1], "Z")

    def test_compare_reports_detects_changes_and_alignment(self):
        config = default_config("en")
        base_doc = make_doc("Short. Very short. Tiny sentence about a road that goes on and on and on.", source="story.md")
        rev_doc = make_doc("Short. Very short. Tiny sentence about a road that goes on and on and on and on and on and on.", source="story.md")
        baseline = build_analysis_report([base_doc], config, [input_record("a")])
        revision = build_analysis_report([rev_doc], config, [input_record("b")])
        result = compare_reports(baseline, revision)
        changed = {item.metric_id: item for item in result.comparisons if item.direction != "unchanged"}
        self.assertIn("sentence.length.mean", changed)
        self.assertGreater(changed["sentence.length.mean"].delta, 0)
        self.assertEqual(changed["sentence.length.mean"].direction, "increase")
        self.assertGreater(result.counts["changed"], 0)
        summary = render_comparison_summary(result)
        self.assertIn("Changed measurements", summary)
        # Same text produces no changed measurements.
        same = compare_reports(baseline, build_analysis_report([base_doc], config, [input_record("a")]))
        self.assertEqual(same.counts["changed"], 0)

    def test_regression_gate_flags_and_respects_direction(self):
        config = default_config("en")
        base_doc = make_doc("Short. Very short. Tiny sentence about a road that goes on and on and on.", source="story.md")
        rev_doc = make_doc("Short. Very short. Tiny sentence about a road that goes on and on and on and on and on and on.", source="story.md")
        result = compare_reports(
            build_analysis_report([base_doc], config, [input_record("a")]),
            build_analysis_report([rev_doc], config, [input_record("b")]),
        )
        gate = evaluate_gate(
            result.comparisons,
            ["sentence.length.mean"],
            relative_tolerance=0.01,
            absolute_tolerance=0.0,
        )
        self.assertTrue(gate.requires_review)
        self.assertEqual(gate.decision, "review")
        self.assertTrue(any(flag.metric_id == "sentence.length.mean" for flag in gate.flags))
        self.assertIn("Regression gate", render_comparison_summary(result, gate))

        # Improvement on a higher-is-better metric is not flagged.
        improvement_gate = evaluate_gate(
            result.comparisons,
            ["sentence.length.mean"],
            relative_tolerance=0.01,
            directions={"sentence.length.mean": "higher"},
        )
        self.assertFalse(improvement_gate.requires_review)

        # Tiny changes within tolerance pass.
        tolerant_gate = evaluate_gate(
            result.comparisons,
            ["sentence.length.mean"],
            relative_tolerance=10.0,
            absolute_tolerance=0.0,
        )
        self.assertEqual(tolerant_gate.decision, "pass")
        no_protected = evaluate_gate(result.comparisons, [])
        self.assertEqual(no_protected.decision, "pass")

    def test_compare_handles_added_and_removed_documents(self):
        config = default_config("en")
        doc_a = make_doc("Text A.", doc_id="doc-a", source="a.md")
        doc_b = make_doc("Text B.", doc_id="doc-b", source="b.md")
        baseline = build_analysis_report([doc_a], config, [input_record("a", "a.md")])
        revision = build_analysis_report([doc_a, doc_b], config, [input_record("a", "a.md"), input_record("b", "b.md")])
        result = compare_reports(baseline, revision)
        self.assertTrue(any(item.direction == "added" for item in result.comparisons))
        removed = compare_reports(revision, baseline)
        self.assertTrue(any(item.direction == "removed" for item in removed.comparisons))


if __name__ == "__main__":
    unittest.main()
