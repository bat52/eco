import csv
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from eco.fetch import FetchError, load_catalog, resolve_gutenberg_text

CATALOG_FIELDS = ["Text#", "Type", "Issued", "Title", "Language", "Authors", "Subjects", "LoCC", "Bookshelves"]


def write_catalog(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=CATALOG_FIELDS)
    writer.writeheader()
    for row in rows:
        writer.writerow({field: row.get(field, "") for field in CATALOG_FIELDS})
    path.write_text(buffer.getvalue(), encoding="utf-8")


def gutenberg_text(title: str, author: str, body: str, language: str = "English") -> bytes:
    return (
        f"The Project Gutenberg eBook of {title}\n\n"
        f"Title: {title}\nAuthor: {author}\nLanguage: {language}\n"
        f"*** START OF THE PROJECT GUTENBERG EBOOK {title.upper()} ***\n\n"
        f"{body}\n\n*** END OF THE PROJECT GUTENBERG EBOOK {title.upper()} ***\n"
    ).encode("utf-8")


class FetchTests(unittest.TestCase):
    def test_extracts_story_section_from_collection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache = root / "cache"
            out = root / "raw"
            write_catalog(
                cache / "pg_catalog.csv",
                [
                    {
                        "Text#": "2814",
                        "Type": "Text",
                        "Issued": "2001-09-01",
                        "Title": "Dubliners",
                        "Language": "en",
                        "Authors": "Joyce, James, 1882-1941",
                    }
                ],
            )
            story_body = (
                "EVELINE\n\n"
                + "She sat at the window watching the evening invade the avenue. " * 4
                + "\n\nAFTER THE RACE\n\n"
                + "The cars came scudding in towards Dublin. " * 4
            )
            ebook = gutenberg_text("Dubliners", "James Joyce", story_body)
            with mock.patch("eco.fetch._http_get", return_value=ebook):
                candidate = resolve_gutenberg_text(
                    "Evelyne",
                    "James Joyce",
                    language="en",
                    cache_dir=cache,
                    output_dir=out,
                )
            self.assertEqual(candidate.title, "Eveline")
            self.assertEqual(candidate.author, "James Joyce")
            self.assertEqual(candidate.path.parent, out)
            self.assertEqual(candidate.metadata.get("source_url"), "https://www.gutenberg.org/ebooks/2814")
            contents = candidate.path.read_text(encoding="utf-8")
            self.assertIn("She sat at the window", contents)
            self.assertNotIn("The cars came scudding", contents)

    def test_exact_catalog_title_downloads_work(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache = root / "cache"
            out = root / "raw"
            write_catalog(
                cache / "pg_catalog.csv",
                [
                    {
                        "Text#": "99",
                        "Type": "Text",
                        "Issued": "2020-01-01",
                        "Title": "The Test Book",
                        "Language": "en",
                        "Authors": "Example, Ada, 1900-1990",
                    }
                ],
            )
            ebook = gutenberg_text("The Test Book", "Ada Example", "One short sentence. Another one.")
            with mock.patch("eco.fetch._http_get", return_value=ebook):
                candidate = resolve_gutenberg_text(
                    "The Test Book",
                    "Ada Example",
                    cache_dir=cache,
                    output_dir=out,
                )
            self.assertEqual(candidate.title, "The Test Book")
            self.assertEqual(candidate.author, "Ada Example")
            self.assertTrue(candidate.path.exists())

    def test_catalog_match_ignores_subtitle(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache = root / "cache"
            out = root / "raw"
            write_catalog(
                cache / "pg_catalog.csv",
                [
                    {
                        "Text#": "11231",
                        "Type": "Text",
                        "Issued": "2004-02-01",
                        "Title": "Bartleby, the Scrivener: A Story of Wall-Street",
                        "Language": "en",
                        "Authors": "Melville, Herman, 1819-1891",
                    }
                ],
            )
            ebook = gutenberg_text(
                "Bartleby, the Scrivener: A Story of Wall-Street",
                "Herman Melville",
                "I am a rather elderly man. " * 4,
            )
            with mock.patch("eco.fetch._http_get", return_value=ebook):
                candidate = resolve_gutenberg_text(
                    "Bartleby, the scrivener",
                    "Herman Melville",
                    language="en",
                    cache_dir=cache,
                    output_dir=out,
                )
            self.assertEqual(
                candidate.title,
                "Bartleby, the Scrivener: A Story of Wall-Street",
            )
            self.assertTrue(candidate.path.exists())

    def test_no_match_raises_and_catalog_is_cached(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache = root / "cache"
            write_catalog(
                cache / "pg_catalog.csv",
                [
                    {
                        "Text#": "1",
                        "Type": "Text",
                        "Title": "Other Book",
                        "Language": "en",
                        "Authors": "Someone Else",
                    }
                ],
            )
            with self.assertRaises(FetchError):
                resolve_gutenberg_text(
                    "Missing",
                    "Nobody",
                    cache_dir=cache,
                    output_dir=root / "raw",
                )
            entries = load_catalog(cache)
            self.assertEqual([entry.id for entry in entries], ["1"])
            with mock.patch("eco.fetch._http_get") as http:
                load_catalog(cache)
                http.assert_not_called()


if __name__ == "__main__":
    unittest.main()
