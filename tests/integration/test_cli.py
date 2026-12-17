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


if __name__ == "__main__":
    unittest.main()
