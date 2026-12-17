import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path

from eco.cli import main
from eco.storage import read_json

REPO_ROOT = Path(__file__).resolve().parents[2]


def run_cli(args):
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = main(args)
    return code, stdout.getvalue(), stderr.getvalue()


class CLIIntegrationTests(unittest.TestCase):
    def test_init_analyze_compare_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "book"
            code, out, err = run_cli(["init", str(project), "--name", "book", "--title", "Book"])
            self.assertEqual(code, 0, err)
            self.assertTrue((project / "eco.toml").exists())
            self.assertTrue((project / "manuscript" / "chapter-01.md").exists())

            baseline = project / "reports" / "baseline"
            code, out, err = run_cli([
                "analyze", str(project), "--config", str(project / "eco.toml"), "--output", str(baseline)
            ])
            self.assertEqual(code, 0, err)
            report = read_json(baseline / "report.json")
            self.assertEqual(len(report["documents"]), 1)
            self.assertEqual(report["manifest"]["language"], "en")
            self.assertTrue((baseline / "summary.md").exists())
            self.assertTrue((baseline / "metrics.csv").exists())

            # Refuses to overwrite unless forced.
            code, _, err = run_cli([
                "analyze", str(project), "--config", str(project / "eco.toml"), "--output", str(baseline)
            ])
            self.assertNotEqual(code, 0)
            self.assertIn("overwrite", err)
            code, _, err = run_cli([
                "analyze", str(project), "--config", str(project / "eco.toml"),
                "--output", str(baseline), "--force", "--include-paragraphs"
            ])
            self.assertEqual(code, 0, err)
            self.assertTrue((baseline / "report.json").exists())

            # Modify manuscript and produce a second report.
            chapter = project / "manuscript" / "chapter-01.md"
            chapter.write_text(
                "# Chapter 1\n\n"
                "The room was quiet and still. Outside, rain tapped the window, steady, patient, and unhurried. "
                "Mara listened for a long moment before she spoke again to the empty hallway.\n\n"
                "\"Did you hear that?\" Mara asked.\n\n"
                "Jonah listened. Nothing answered except the rain.\n",
                encoding="utf-8",
            )
            revision = project / "reports" / "revision"
            code, _, err = run_cli([
                "analyze", str(project), "--config", str(project / "eco.toml"), "--output", str(revision)
            ])
            self.assertEqual(code, 0, err)

            compare_out = project / "reports" / "compare"
            code, out, err = run_cli([
                "compare", str(baseline), str(revision),
                "--output", str(compare_out),
                "--protected", "sentence.length.mean",
                "--relative-tolerance", "0.01",
            ])
            self.assertEqual(code, 0, err)
            self.assertIn("ECO report comparison", out)
            comparison = read_json(compare_out / "comparison.json")
            self.assertIn("comparison", comparison)
            self.assertIn("gate", comparison)
            self.assertTrue((compare_out / "summary.md").exists())

            code, _, _ = run_cli(["compare", str(baseline), str(revision), "--output", str(compare_out)])
            self.assertNotEqual(code, 0)

    def test_default_output_uses_working_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "book"
            code, _, err = run_cli(["init", str(project), "--name", "book"])
            self.assertEqual(code, 0, err)
            previous = Path.cwd()
            try:
                os.chdir(tmp)
                code, out, err = run_cli([
                    "analyze", str(project / "manuscript"), "--config", str(project / "eco.toml")
                ])
                self.assertEqual(code, 0, err)
                self.assertTrue((Path(tmp) / "reports" / "baseline" / "report.json").exists())
                self.assertIn("reports/baseline", out)

                code, out, err = run_cli([
                    "benchmark", "run", str(REPO_ROOT / "experiments" / "baseline.yaml")
                ])
                self.assertEqual(code, 0, err)
                self.assertTrue((Path(tmp) / "reports" / "benchmark-baseline" / "benchmark_report.json").exists())
            finally:
                os.chdir(previous)

    def test_lookup_by_title_and_author(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / "data" / "raw"
            raw.mkdir(parents=True)
            (raw / "eveline.txt").write_text(
                "Title: Eveline\nAuthor: James Joyce\nLanguage: English\n"
                "*** START OF THE PROJECT GUTENBERG EBOOK EVELINE ***\n\n"
                "She sat at the window watching the evening invade the avenue.\n\n"
                "*** END OF THE PROJECT GUTENBERG EBOOK EVELINE ***\n",
                encoding="utf-8",
            )
            previous = Path.cwd()
            try:
                os.chdir(tmp)
                code, out, err = run_cli([
                    "-title", "Evelyne", "-author", "James Joyce"
                ])
                self.assertEqual(code, 0, err)
                self.assertIn("Resolved text:", out)
                report_dir = Path(tmp) / "reports" / "eveline"
                self.assertTrue((report_dir / "report.json").exists())
                report = read_json(report_dir / "report.json")
                self.assertEqual(report["documents"][0]["document"]["title"], "Eveline")
                self.assertEqual(report["documents"][0]["document"]["author"], "James Joyce")
                self.assertEqual(report["manifest"]["language"], "en")

                # Existing reports are immutable unless --force is supplied.
                code, _, err = run_cli(["-title", "Eveline", "-author", "James Joyce"])
                self.assertNotEqual(code, 0)
                self.assertIn("overwrite", err)
                code, _, err = run_cli([
                    "-title", "Eveline", "-author", "James Joyce", "-force"
                ])
                self.assertEqual(code, 0, err)
            finally:
                os.chdir(previous)

    def test_lookup_requires_language_without_source_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            story = Path(tmp) / "plain.txt"
            story.write_text("A short plain text story. Another sentence follows.\n", encoding="utf-8")
            previous = Path.cwd()
            try:
                os.chdir(tmp)
                code, _, err = run_cli([
                    "-title", "plain", "-author", "A Writer",
                    "-search", str(story), "-output", str(Path(tmp) / "out")
                ])
                self.assertNotEqual(code, 0)
                self.assertIn("language must be declared explicitly", err)

                code, out, err = run_cli([
                    "-title", "plain", "-author", "A Writer", "-language", "en",
                    "-search", str(story), "-output", str(Path(tmp) / "out")
                ])
                self.assertEqual(code, 0, err)
                report = read_json(Path(tmp) / "out" / "report.json")
                self.assertEqual(report["documents"][0]["document"]["author"], "A Writer")
            finally:
                os.chdir(previous)

    def test_lookup_offline_reports_no_local_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            previous = Path.cwd()
            try:
                os.chdir(tmp)
                code, _, err = run_cli([
                    "-title", "Missing Story", "-author", "Nobody", "-offline"
                ])
                self.assertNotEqual(code, 0)
                self.assertIn("no supported text files", err)
            finally:
                os.chdir(previous)

    def test_corpus_inspect_and_metrics(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "corpora" / "gutenberg"
            code, out, err = run_cli(["corpus", "inspect", str(missing)])
            self.assertEqual(code, 2)
            self.assertIn("git submodule update", out)

            root = Path(tmp) / "gutenberg"
            root.mkdir()
            (root / ".git").mkdir()
            (root / "sample.txt").write_text(
                "Title: T\nAuthor: A\nLanguage: English\n"
                "*** START OF THE PROJECT GUTENBERG EBOOK T ***\n\nHello.\n\n"
                "*** END OF THE PROJECT GUTENBERG EBOOK T ***\n",
                encoding="utf-8",
            )
            code, out, err = run_cli(["corpus", "inspect", str(root), "--json"])
            self.assertEqual(code, 0, err)
            self.assertIn('"status": "initialized"', out)
            code, out, _ = run_cli(["metrics"])
            self.assertEqual(code, 0)
            self.assertIn("sentence.length.mean", out)

    def test_benchmark_run_and_invalid_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "bench"
            code, out, err = run_cli([
                "benchmark", "run", str(REPO_ROOT / "experiments" / "baseline.yaml"), "--output", str(out_dir)
            ])
            self.assertEqual(code, 0, err)
            self.assertTrue((out_dir / "benchmark_report.json").exists())
            code, _, _ = run_cli(["benchmark", "run", str(REPO_ROOT / "experiments" / "baseline.yaml"), "--output", str(out_dir)])
            self.assertNotEqual(code, 0)

            code, _, err = run_cli(["analyze", str(Path(tmp) / "missing"), "--output", str(Path(tmp) / "r")])
            self.assertNotEqual(code, 0)
            self.assertIn("error:", err)

            code, _, err = run_cli(["init", str(Path(tmp) / "x")])
            self.assertEqual(code, 0, err)
            code, _, err = run_cli(["init", str(Path(tmp) / "x")])
            self.assertNotEqual(code, 0)
            self.assertIn("already exists", err)

    def test_dataset_build_and_evaluate(self):
        with tempfile.TemporaryDirectory() as tmp:
            dataset_dir = Path(tmp) / "dataset"
            code, out, err = run_cli([
                "dataset", "build", str(REPO_ROOT / "reports"),
                "--labels", str(REPO_ROOT / "data" / "annotations" / "book_labels.example.json"),
                "--output", str(dataset_dir),
            ])
            self.assertEqual(code, 0, err)
            self.assertIn("reports scanned: 9", out)
            self.assertTrue((dataset_dir / "feature_table.json").exists())
            self.assertTrue((dataset_dir / "feature_table.csv").exists())
            code, _, err = run_cli([
                "dataset", "build", str(REPO_ROOT / "reports"),
                "--labels", str(REPO_ROOT / "data" / "annotations" / "book_labels.example.json"),
                "--output", str(dataset_dir),
            ])
            self.assertNotEqual(code, 0)
            self.assertIn("overwrite", err)

            eval_dir = Path(tmp) / "eval"
            code, out, err = run_cli([
                "dataset", "evaluate", str(dataset_dir),
                "--target", "literary_merit",
                "--output", str(eval_dir),
            ])
            self.assertEqual(code, 0, err)
            self.assertTrue((eval_dir / "evaluation_report.json").exists())
            self.assertTrue((eval_dir / "summary.md").exists())
            self.assertTrue((eval_dir / "model_comparison.csv").exists())
            code, _, err = run_cli(["dataset", "evaluate", str(dataset_dir), "--target", "bogus"])
            self.assertNotEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
