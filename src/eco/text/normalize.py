"""Deterministic text normalization that preserves paragraph boundaries."""

from __future__ import annotations

import re
import unicodedata

_HORIZONTAL_WS = re.compile(r"[ \t\f\v]+")
_ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\ufeff"), None)
_SPACE_LIKE = {"\u00a0": " ", "\u2007": " ", "\u202f": " "}


def normalize_text(text: str) -> str:
    """Normalize newlines, Unicode, and horizontal whitespace without flattening paragraphs."""
    if not text:
        return ""
    text = text.translate(_ZERO_WIDTH)
    for old, new in _SPACE_LIKE.items():
        text = text.replace(old, new)
    text = text.replace("\u00ad", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = unicodedata.normalize("NFC", text)

    lines: list[str] = []
    previous_blank = False
    for raw_line in text.split("\n"):
        line = _HORIZONTAL_WS.sub(" ", raw_line).strip()
        if not line:
            if lines and not previous_blank:
                lines.append("")
            previous_blank = True
        else:
            lines.append(line)
            previous_blank = False
    while lines and lines[-1] == "":
        lines.pop()
    while lines and lines[0] == "":
        lines.pop(0)
    return "\n".join(lines)


def normalize_inline(text: str) -> str:
    """Normalize a single paragraph, joining wrapped lines with single spaces."""
    text = text.translate(_ZERO_WIDTH)
    for old, new in _SPACE_LIKE.items():
        text = text.replace(old, new)
    text = text.replace("\u00ad", "")
    text = unicodedata.normalize("NFC", text)
    return _HORIZONTAL_WS.sub(" ", text.replace("\n", " ")).strip()


def split_paragraphs(text: str) -> list[str]:
    """Split normalized text into paragraphs on blank lines."""
    normalized = normalize_text(text)
    if not normalized:
        return []
    paragraphs: list[str] = []
    for block in re.split(r"\n\s*\n+", normalized):
        paragraph = normalize_inline(block)
        if paragraph:
            paragraphs.append(paragraph)
    return paragraphs
