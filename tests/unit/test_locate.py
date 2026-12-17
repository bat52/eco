import tempfile
import unittest
from pathlib import Path

from eco.locate import (
    TextResolutionError,
    collect_candidates,
    language_code_hint,
    read_candidate_metadata,
    resolve_text,
    slugify,
)


def write_gutenberg(path: Path, title: str, author: str, language: str = "English") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"The Project Gutenberg eBook of {title}\n\n"
        f"Title: {title}\n\nAuthor: {author}\n\nLanguage: {language}\n\n"
        f"*** START OF THE PROJECT GUTENBERG EBOOK {title.upper()} ***\n\n"
        "Some body text.\n\n"
        f"*** END OF THE PROJECT GUTENBERG EBOOK {title.upper()} ***\n",
        encoding="utf-8",
    )


class LocateTests(unittest.TestCase):
    def test_reads_gutenberg_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "1342.txt"
            write_gutenberg(path, "Pride and Prejudice", "Austen, Jane, 1775-1817")
            candidate = read_candidate_metadata(path)
            self.assertEqual(candidate.title, "Pride and Prejudice")
            self.assertEqual(candidate.author, "Austen, Jane, 1775-1817")
            self.assertEqual(candidate.language, "English")
            self.assertEqual(language_code_hint(candidate.language), "en")

    def test_author_name_order_and_lifespan_digits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_gutenberg(root / "1342.txt", "Pride and Prejudice", "Austen, Jane, 1775-1817")
            candidate = resolve_text("Pride and Prejudice", "Jane Austen", [root])
            self.assertEqual(candidate.title, "Pride and Prejudice")
            self.assertEqual(candidate.path.name, "1342.txt")

    def test_fuzzy_title_match_for_typo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_gutenberg(root / "eveline.txt", "Eveline", "James Joyce")
            candidate = resolve_text("Evelyne", "James Joyce", [root])
            self.assertEqual(candidate.title, "Eveline")

    def test_title_with_subtitle_matches_main_title(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_gutenberg(
                root / "11231.txt",
                "Bartleby, the Scrivener: A Story of Wall-Street",
                "Melville, Herman, 1819-1891",
            )
            candidate = resolve_text("Bartleby, the scrivener", "Herman Melville", [root])
            self.assertEqual(
                candidate.title,
                "Bartleby, the Scrivener: A Story of Wall-Street",
            )
            self.assertEqual(candidate.path.name, "11231.txt")

    def test_filename_fallback_and_unknown_author_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            story = root / "the-lantern.txt"
            story.write_text("A quiet room. Rain tapped the window.\n", encoding="utf-8")
            candidate = resolve_text("The Lantern", "Some Writer", [root])
            self.assertEqual(candidate.path, story)
            self.assertIsNone(candidate.author)

    def test_ambiguous_and_missing_matches_raise(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_gutenberg(root / "a" / "1.txt", "Same Title", "Author One")
            write_gutenberg(root / "b" / "2.txt", "Same Title", "Author One")
            with self.assertRaises(TextResolutionError) as ctx:
                resolve_text("Same Title", "Author One", [root])
            self.assertIn("multiple local texts matched", str(ctx.exception))
            with self.assertRaises(TextResolutionError):
                resolve_text("Nothing Here", "Nobody", [root])
            with self.assertRaises(TextResolutionError):
                resolve_text(None, None, [root])

    def test_missing_explicit_root_fails_but_default_style_root_skips(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(TextResolutionError):
                collect_candidates([root / "missing"], strict_roots=True)
            self.assertEqual(collect_candidates([root / "missing"], strict_roots=False), [])

    def test_language_hint_and_slug(self):
        self.assertEqual(language_code_hint("English"), "en")
        self.assertEqual(language_code_hint("fr"), "fr")
        self.assertEqual(language_code_hint("Klingon"), None)
        self.assertEqual(language_code_hint(None), None)
        self.assertEqual(slugify("Irene Iddesleigh"), "irene-iddesleigh")
        self.assertEqual(slugify("Café: A Story!"), "cafe-a-story")


if __name__ == "__main__":
    unittest.main()
