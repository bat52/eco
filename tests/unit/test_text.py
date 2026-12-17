import unittest

from eco.text.normalize import normalize_inline, normalize_text, split_paragraphs
from eco.text.segment import (
    dialogue_character_ratio,
    is_dialogue_paragraph,
    is_heading_line,
    split_plaintext_sections,
    split_sentences,
    tokenize,
)


class NormalizeTests(unittest.TestCase):
    def test_normalize_is_deterministic_and_preserves_paragraphs(self):
        raw = "\ufeff  Hello\u00a0world  \r\n\r\n\r\nSecond\tline  \r\ncontinues.  "
        first = normalize_text(raw)
        second = normalize_text(raw)
        self.assertEqual(first, second)
        self.assertEqual(first, "Hello world\n\nSecond line\ncontinues.")
        self.assertEqual(split_paragraphs(raw), ["Hello world", "Second line continues."])

    def test_nfc_normalization(self):
        decomposed = "cafe\u0301"
        self.assertEqual(normalize_text(decomposed), normalize_inline("caf\u00e9"))

    def test_empty_text(self):
        self.assertEqual(normalize_text(""), "")
        self.assertEqual(split_paragraphs("   \n\n "), [])


class SegmentationTests(unittest.TestCase):
    def test_sentence_split_handles_abbreviations_and_dialogue(self):
        text = '"Did you hear that?" Mara asked. Mr. Smith waited... then left. "Hello." She smiled.'
        sentences = [span.text for span in split_sentences(text)]
        self.assertEqual(
            sentences,
            ['"Did you hear that?"', "Mara asked.", "Mr. Smith waited... then left.", '"Hello."', "She smiled."],
        )
        self.assertTrue(text.startswith(sentences[0]))
        spans = split_sentences(text)
        self.assertEqual(text[spans[0].start : spans[0].end], spans[0].text)

    def test_sentence_split_decimal_and_lowercase_ellipsis(self):
        text = "The value was 3.14 exactly. I... don't know."
        self.assertEqual([s.text for s in split_sentences(text)], ["The value was 3.14 exactly.", "I... don't know."])

    def test_sentence_split_empty_and_short(self):
        self.assertEqual(split_sentences(""), [])
        self.assertEqual(split_sentences("   "), [])
        self.assertEqual([s.text for s in split_sentences("Wait")], ["Wait"])

    def test_tokenize_contractions_and_hyphens(self):
        tokens = tokenize("Don't stop—well-known writer, 42.")
        self.assertEqual([t.key for t in tokens], ["don't", "stop", "well-known", "writer", "42"])

    def test_dialogue_detection(self):
        self.assertTrue(is_dialogue_paragraph('"Hello," she said.'))
        self.assertTrue(is_dialogue_paragraph("\u2014Run!"))
        self.assertFalse(is_dialogue_paragraph("Mara said, \"Hello.\""))
        self.assertAlmostEqual(dialogue_character_ratio('He said "hello there" quietly.'), 12 / 26, places=3)

    def test_plaintext_chapter_splitting(self):
        text = (
            "CHAPTER I\n\nFirst paragraph here.\nStill first.\n\n"
            "CHAPTER II\n\nSecond paragraph.\n"
        )
        sections = split_plaintext_sections(text)
        self.assertEqual([heading for heading, _ in sections], ["CHAPTER I", "CHAPTER II"])
        self.assertIn("First paragraph here. Still first.", sections[0][1])
        self.assertIn("Second paragraph.", sections[1][1])

    def test_plaintext_roman_numeral_headings(self):
        text = "I\n\nFirst movement.\n\nII\n\nSecond movement.\n\nIII\n\nThird movement.\n"
        sections = split_plaintext_sections(text)
        self.assertEqual([heading for heading, _ in sections], ["I", "II", "III"])
        self.assertEqual([body for _, body in sections], ["First movement.", "Second movement.", "Third movement."])

    def test_chapter_headings_with_period_and_toc_lines(self):
        text = (
            "CONTENTS.\n\nCHAPTER I. 9\n\nCHAPTER II. 13\n\n"
            "CHAPTER I.\n\nFirst chapter text.\n\n"
            "CHAPTER II.\n\nSecond chapter text.\n"
        )
        sections = split_plaintext_sections(text)
        self.assertEqual([heading for heading, _ in sections], ["", "CHAPTER I.", "CHAPTER II."])
        self.assertIn("CONTENTS.", sections[0][1])
        self.assertIn("First chapter text.", sections[1][1])
        self.assertIn("Second chapter text.", sections[2][1])
        self.assertFalse(is_heading_line('"OSCAR."'))
        self.assertTrue(is_heading_line("CHAPTER I."))


if __name__ == "__main__":
    unittest.main()
