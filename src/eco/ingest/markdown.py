"""Markdown ingestion preserving heading and paragraph boundaries."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from ..models.document import Document
from ..text.normalize import normalize_inline, normalize_text
from .plaintext import IngestError, build_sections, make_document_id, read_text

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE_RE = re.compile(r"^\s*(```+|~~~+)")


def _parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    lines = text.split("\n")
    closing = None
    for index in range(1, len(lines)):
        if lines[index].strip() in {"---", "..."}:
            closing = index
            break
    if closing is None:
        return {}, text
    metadata: dict[str, str] = {}
    for line in lines[1:closing]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        metadata[key.strip().lower()] = value
    body = "\n".join(lines[closing + 1 :])
    return metadata, body


def _markdown_sections(text: str) -> list[tuple[str, str]]:
    sections: list[tuple[str, list[str]]] = []
    current_heading = ""
    current_paragraphs: list[str] = []
    buffer: list[str] = []
    inside_fence = False

    def flush_buffer() -> None:
        if buffer:
            paragraph = normalize_inline(" ".join(buffer))
            if paragraph:
                current_paragraphs.append(paragraph)
            buffer.clear()

    def close_section() -> None:
        flush_buffer()
        nonlocal current_heading, current_paragraphs
        if current_heading or current_paragraphs:
            sections.append((current_heading, current_paragraphs))
        current_heading = ""
        current_paragraphs = []

    for line in text.splitlines():
        stripped = line.strip()
        if _FENCE_RE.match(line):
            inside_fence = not inside_fence
            continue
        if not inside_fence:
            match = _HEADING_RE.match(stripped)
            if match:
                close_section()
                current_heading = match.group(2).strip()
                continue
        if not stripped:
            flush_buffer()
        else:
            buffer.append(stripped)
    close_section()
    return [(heading, "\n\n".join(paragraphs)) for heading, paragraphs in sections]


def import_markdown(
    path: str | Path,
    language: str,
    *,
    split_chapters: bool = True,
    metadata: dict[str, Any] | None = None,
    source: str | None = None,
    document_id: str | None = None,
) -> Document:
    file_path = Path(path)
    if not file_path.exists() or not file_path.is_file():
        raise IngestError(f"input file not found: {file_path}")
    raw_text, encoding = read_text(file_path)
    front_matter, body = _parse_front_matter(normalize_text(raw_text))
    meta = dict(front_matter)
    if metadata:
        meta.update({k: v for k, v in metadata.items() if v is not None})
    meta.setdefault("encoding", encoding)
    meta.setdefault("source_format", "markdown")
    source_label = source if source is not None else str(file_path)
    headings = _markdown_sections(body) if split_chapters else [("", body)]
    sections = build_sections(body, headings=headings)
    title = str(meta.get("title") or (headings[0][0] if headings and headings[0][0] else file_path.stem))
    return Document(
        id=document_id or make_document_id(source_label),
        title=title,
        author=meta.get("author"),
        language=language,
        source=source_label,
        edition=meta.get("edition"),
        license=meta.get("license"),
        provenance=meta.get("provenance"),
        sections=sections,
        metadata=meta,
    )
