import tempfile
import unittest
from pathlib import Path

from eco.config import ConfigError, config_from_dict, default_config, load_config, render_toml
from eco.ingest import IngestError, ingest_file, ingest_path, iter_input_files, parse_gutenberg_text
from eco.ingest.gutenberg import inspect_corpus
from eco.models.document import Document


class ConfigTests(unittest.TestCase):
    def test_language_is_required_and_hash_is_stable(self):
        with self.assertRaises(ConfigError):
            config_from_dict({"project": {"name": "x"}})
        config = default_config("en", "demo")
        self.assertEqual(config.config_hash(), default_config("en", "demo").config_hash())
        self.assertNotEqual(config.config_hash(), default_config("fr", "demo").config_hash())

    def test_unknown_keys_and_invalid_values_rejected(self):
        with self.assertRaises(ConfigError):
            config_from_dict({"project": {"language": "en"}, "unknown": {}})
        with self.assertRaises(ConfigError):
            config_from_dict({"project": {"language": "en"}, "analysis": {"enabled_analyzers": ["bogus"]}})
        with self.assertRaises(ConfigError):
            config_from_dict({"project": {"language": "en"}, "readability": {"formulas": ["bogus"]}})

    def test_render_toml_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "eco.toml"
            path.write_text(render_toml("en", "demo", "Demo"), encoding="utf-8")
            config = load_config(path)
            self.assertEqual(config.project.name, "demo")
            self.assertEqual(config.project.title, "Demo")
            self.assertEqual(config.language, "en")

    def test_missing_config_error(self):
        with self.assertRaises(ConfigError):
            load_config("/nonexistent/eco.toml")


class IngestTests(unittest.TestCase):
    def test_plaintext_ingestion_is_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "story.txt"
            path.write_text("CHAPTER I\n\nOne paragraph.\n\nSecond paragraph.\n", encoding="utf-8")
            first = ingest_file(path, "en", source="story.txt", document_id="doc-test")
            second = ingest_file(path, "en", source="story.txt", document_id="doc-test")
            self.assertEqual(first.to_dict(), second.to_dict())
            self.assertEqual(first.language, "en")
            self.assertEqual(len(first.sections), 1)
            self.assertEqual([p.text for p in first.paragraphs], ["One paragraph.", "Second paragraph."])

    def test_empty_plaintext_produces_valid_document(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.txt"
            path.write_text("", encoding="utf-8")
            document = ingest_file(path, "en")
            self.assertEqual(len(document.sections), 1)
            self.assertEqual(document.sections[0].paragraphs, ())

    def test_markdown_front_matter_and_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "chapter.md"
            path.write_text(
                "---\ntitle: Test Tale\nauthor: A. Writer\nlicense: own work\n---\n"
                "# Chapter 1\n\nFirst paragraph.\nWrapped line.\n\nSecond paragraph.\n\n"
                "## Scene 2\n\nThird paragraph.\n",
                encoding="utf-8",
            )
            document = ingest_file(path, "en")
            self.assertEqual(document.title, "Test Tale")
            self.assertEqual(document.author, "A. Writer")
            self.assertEqual(document.license, "own work")
            self.assertEqual([s.heading for s in document.sections], ["Chapter 1", "Scene 2"])
            self.assertEqual(document.sections[0].paragraphs[0].text, "First paragraph. Wrapped line.")
            self.assertEqual([p.id for p in document.paragraphs], ["p0001", "p0002", "p0003"])

    def test_gutenberg_parsing_strips_header_footer_and_extracts_metadata(self):
        raw = (
            "Title: The Test Book\nAuthor: Ada Example\nLanguage: English\n"
            "*** START OF THE PROJECT GUTENBERG EBOOK THE TEST BOOK ***\n\n"
            "CHAPTER I\n\nThe actual text begins here.\n\n"
            "*** END OF THE PROJECT GUTENBERG EBOOK THE TEST BOOK ***\n"
        )
        body, metadata = parse_gutenberg_text(raw)
        self.assertNotIn("START OF THE PROJECT GUTENBERG", body)
        self.assertNotIn("END OF THE PROJECT GUTENBERG", body)
        self.assertIn("actual text begins", body)
        self.assertEqual(metadata["title"], "The Test Book")
        self.assertEqual(metadata["author"], "Ada Example")
        self.assertEqual(metadata["gutenberg_language"], "English")

    def test_gutenberg_ingest_and_corpus_inspect(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".git").mkdir()
            path = root / "1.txt"
            path.write_text(
                "Title: Sample\nAuthor: Writer\nLanguage: English\n"
                "*** START OF THE PROJECT GUTENBERG EBOOK SAMPLE ***\n\nBody text.\n\n"
                "*** END OF THE PROJECT GUTENBERG EBOOK SAMPLE ***\n",
                encoding="utf-8",
            )
            document = ingest_file(path, "en")
            self.assertEqual(document.title, "Sample")
            self.assertIn("Body text.", document.text)
            info = inspect_corpus(root)
            self.assertEqual(info["status"], "initialized")
            self.assertEqual(info["txt_files"], 1)
            self.assertEqual(info["files_with_metadata"], 1)
            self.assertEqual(info["languages"], {"English": 1})

    def test_corpus_inspect_uninitialized(self):
        with tempfile.TemporaryDirectory() as tmp:
            info = inspect_corpus(Path(tmp) / "missing")
            self.assertEqual(info["status"], "uninitialized")
            self.assertIn("git submodule update", info["message"])
            empty = Path(tmp) / "empty"
            empty.mkdir()
            self.assertEqual(inspect_corpus(empty)["status"], "uninitialized")

    def test_iter_input_files_prefers_manuscript_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "manuscript").mkdir()
            (root / "manuscript" / "a.md").write_text("# A\n\nText.", encoding="utf-8")
            (root / "README.md").write_text("ignored", encoding="utf-8")
            files = iter_input_files(root)
            self.assertEqual([f.name for f in files], ["a.md"])
            documents, _ = ingest_path(root, "en")
            self.assertEqual(len(documents), 1)
            self.assertEqual(documents[0].source, "a.md")
            single, _ = ingest_path(root / "manuscript" / "a.md", "en")
            self.assertEqual(single[0].source, "a.md")
            self.assertEqual(single[0].id, documents[0].id)

    def test_invalid_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "file.pdf"
            path.write_text("x", encoding="utf-8")
            with self.assertRaises(IngestError):
                iter_input_files(path)
            with self.assertRaises(IngestError):
                ingest_file(Path(tmp) / "missing.txt", "en")
            empty_dir = Path(tmp) / "empty"
            empty_dir.mkdir()
            with self.assertRaises(IngestError):
                ingest_path(empty_dir, "en")


if __name__ == "__main__":
    unittest.main()
