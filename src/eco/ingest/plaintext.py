"""Plain-text ingestion with optional conservative chapter detection."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from ..models.document import Document, Paragraph, Section
from ..text.normalize import normalize_text, split_paragraphs
from ..text.segment import split_plaintext_sections


class IngestError(ValueError):
    pass


def read_text(path: Path) -> tuple[str, str]:
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8-sig"), "utf-8"
    except UnicodeDecodeError:
        try:
            return raw.decode("cp1252"), "cp1252"
        except UnicodeDecodeError as exc:
            raise IngestError(f"cannot decode {path} as UTF-8 or cp1252") from exc


def make_document_id(source: str) -> str:
    return "doc-" + hashlib.sha256(source.encode("utf-8")).hexdigest()[:12]


def build_sections(
    normalized_text: str,
    split_chapters: bool = True,
    headings: list[tuple[str, str]] | None = None,
) -> tuple[Section, ...]:
    if headings is None:
        if split_chapters:
            headings = split_plaintext_sections(normalized_text)
        else:
            headings = [("", normalized_text)]
    if not headings:
        headings = [("", normalized_text)]

    sections: list[Section] = []
    paragraph_counter = 0
    for section_index, (heading, body) in enumerate(headings):
        paragraphs: list[Paragraph] = []
        for text in split_paragraphs(body):
            paragraph_counter += 1
            paragraphs.append(Paragraph(id=f"p{paragraph_counter:04d}", order=paragraph_counter, text=text))
        sections.append(
            Section(
                id=f"s{section_index + 1:03d}",
                heading=heading,
                order=section_index + 1,
                paragraphs=tuple(paragraphs),
            )
        )
    return tuple(sections)


def import_plaintext(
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
    normalized = normalize_text(raw_text)
    meta = dict(metadata or {})
    meta.setdefault("encoding", encoding)
    meta.setdefault("source_format", "plaintext")
    source_label = source if source is not None else str(file_path)
    title = str(meta.get("title") or file_path.stem)
    sections = build_sections(normalized, split_chapters=split_chapters)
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
