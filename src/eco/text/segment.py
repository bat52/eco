"""Rule-based segmentation for sentences, tokens, dialogue, and headings."""

from __future__ import annotations

import re
from dataclasses import dataclass

from .normalize import normalize_inline, split_paragraphs

_WORD_RE = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)
_TERMINATORS = set(".!?…")
_CLOSERS = set("\"'\u201d\u2019)]}")
_ABBREVIATIONS = {
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs", "etc", "e.g", "i.e",
    "vol", "ch", "chap", "pp", "p", "no", "fig", "rev", "gen", "col", "lt", "capt",
    "sgt", "hon", "pres", "gov", "jan", "feb", "mar", "apr", "jun", "jul", "aug",
    "sep", "sept", "oct", "nov", "dec", "mr.", "mrs.", "dr.",
}
_DIALOGUE_STARTS = ('"', "'", "\u201c", "\u2018", "\u2014", "\u2013")
_QUOTED_RE = re.compile(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d|\u2018[^\u2019\n]*\u2019')
_CHAPTER_RE = re.compile(
    r"^(chapter|part|book|section)\s+([0-9]+|[ivxlcdm]+|[a-z]+)"
    r"(?:\s*[:.\-]\s*[^.!?]*)?\.?$",
    re.IGNORECASE,
)
_TOC_CHAPTER_RE = re.compile(
    r"^(chapter|part|book|section)\s+(?:\d+|[ivxlcdm]+|[a-z]+)(?:\.\s+|\s+)"
    r"\d+\s*\.?$",
    re.IGNORECASE,
)
_ROMAN_RE = re.compile(r"^(?:[IVXLCDM]{2,}|I)\.?$")
_ALLCAPS_RE = re.compile(r"^[^a-z]{3,60}$")


@dataclass(frozen=True)
class Token:
    text: str
    start: int
    end: int

    @property
    def key(self) -> str:
        return self.text.lower().replace("\u2019", "'")


@dataclass(frozen=True)
class SentenceSpan:
    text: str
    start: int
    end: int
    index: int


def tokenize(text: str) -> list[Token]:
    return [Token(m.group(0), m.start(), m.end()) for m in _WORD_RE.finditer(text)]


def _word_before(text: str, dot_index: int) -> str:
    i = dot_index - 1
    while i >= 0 and (text[i].isalnum() or text[i] in "'’.-"):
        i -= 1
    return text[i + 1 : dot_index].strip("'-").lower()


def _is_abbreviation(text: str, dot_index: int) -> bool:
    word = _word_before(text, dot_index)
    if not word:
        return False
    if word in _ABBREVIATIONS:
        return True
    if len(word) == 1 and word.isalpha():
        return True
    # Initialism such as U.S.A. contains internal dots; treat as abbreviation.
    if len(word.replace(".", "")) <= 4 and "." in word:
        return True
    return False


def _is_decimal_dot(text: str, index: int) -> bool:
    return (
        text[index] == "."
        and index > 0
        and index + 1 < len(text)
        and text[index - 1].isdigit()
        and text[index + 1].isdigit()
    )


def split_sentences(text: str) -> list[SentenceSpan]:
    """Split text into sentences with offsets. Conservative around abbreviations."""
    if not text or not text.strip():
        return []
    boundaries: list[tuple[int, int]] = []
    start = 0
    i = 0
    n = len(text)
    while i < n:
        char = text[i]
        if char not in _TERMINATORS:
            i += 1
            continue
        if char == "." and _is_decimal_dot(text, i):
            i += 1
            continue
        if char == "." and _is_abbreviation(text, i):
            i += 1
            continue

        run_start = i
        while i < n and text[i] in _TERMINATORS:
            i += 1
        while i < n and text[i] in _CLOSERS:
            i += 1
        run_end = i

        # Must be followed by whitespace or end of text.
        if run_end < n and not text[run_end].isspace():
            continue
        next_index = run_end
        while next_index < n and text[next_index].isspace():
            next_index += 1
        if next_index >= n:
            boundaries.append((start, run_end))
            start = n
            break
        next_char = text[next_index]
        if next_char.islower():
            # e.g. "I... don't" or a lowercase dialogue tag after a quote.
            continue
        # Sentence starts with uppercase, digit, opening quote, or dash.
        if not (next_char.isupper() or next_char.isdigit() or next_char in "\"'\u201c\u2018\u2014-"):
            continue
        boundaries.append((start, run_end))
        start = next_index
        i = next_index

    if start < n:
        tail = text[start:n]
        if tail.strip():
            boundaries.append((start, n))

    sentences: list[SentenceSpan] = []
    for raw_start, raw_end in boundaries:
        segment = text[raw_start:raw_end]
        stripped = segment.strip()
        if not stripped:
            continue
        leading = len(segment) - len(segment.lstrip())
        trailing = len(segment) - len(segment.rstrip())
        s = raw_start + leading
        e = raw_end - trailing
        sentences.append(SentenceSpan(text=text[s:e], start=s, end=e, index=len(sentences)))
    return sentences


def is_dialogue_paragraph(paragraph: str) -> bool:
    stripped = paragraph.lstrip()
    return stripped.startswith(_DIALOGUE_STARTS) or stripped.startswith("- ")


def dialogue_character_ratio(text: str) -> float:
    non_ws = len(re.sub(r"\s+", "", text))
    if non_ws == 0:
        return 0.0
    inside = sum(len(re.sub(r"\s+", "", m.group(0))) for m in _QUOTED_RE.finditer(text))
    return inside / non_ws


def is_heading_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or len(stripped) > 80:
        return False
    if _TOC_CHAPTER_RE.match(stripped):
        return False
    if _CHAPTER_RE.match(stripped):
        return True
    if stripped.endswith((".", "!", "?", ",")):
        return False
    if _ROMAN_RE.match(stripped):
        return True
    if any(quote in stripped for quote in "\"\u201c\u201d\u2018\u2019"):
        return False
    if _ALLCAPS_RE.match(stripped) and any(c.isalpha() for c in stripped):
        return True
    return False


def split_plaintext_sections(text: str) -> list[tuple[str, str]]:
    """Split plain text into (heading, body) sections using conservative heading rules."""
    lines = text.splitlines()
    sections: list[tuple[str, list[str]]] = []
    heading: str | None = None
    paragraphs: list[str] = []
    buffer: list[str] = []

    def flush_buffer() -> None:
        if buffer:
            paragraph = normalize_inline(" ".join(buffer))
            if paragraph:
                paragraphs.append(paragraph)
            buffer.clear()

    def flush_section() -> None:
        flush_buffer()
        nonlocal paragraphs, heading
        if heading is not None or paragraphs:
            sections.append((heading or "", paragraphs))
        paragraphs = []
        heading = None

    for index, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            flush_buffer()
            continue
        prev_blank = index == 0 or lines[index - 1].strip() == ""
        next_blank = index + 1 >= len(lines) or lines[index + 1].strip() == ""
        if not buffer and prev_blank and next_blank and is_heading_line(stripped):
            flush_section()
            heading = stripped
        else:
            buffer.append(stripped)
    flush_section()

    result: list[tuple[str, str]] = []
    for section_heading, section_paragraphs in sections:
        body = "\n\n".join(section_paragraphs)
        if section_heading or body:
            result.append((section_heading, body))
    return result


__all__ = [
    "SentenceSpan",
    "Token",
    "dialogue_character_ratio",
    "is_dialogue_paragraph",
    "is_heading_line",
    "split_paragraphs",
    "split_plaintext_sections",
    "split_sentences",
    "tokenize",
]
