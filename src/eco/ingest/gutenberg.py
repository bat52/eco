"""Project Gutenberg plain-text importer with provenance extraction."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from ..models.document import Document
from ..text.normalize import normalize_text
from .plaintext import IngestError, read_text

_START_RE = re.compile(r"\*{3}\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*{3,}", re.IGNORECASE | re.DOTALL)
_END_RE = re.compile(r"\*{3}\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*{3,}", re.IGNORECASE | re.DOTALL)
_EBOOK_ID_RE = re.compile(r"EBOOK\s*#\s*(\d+)", re.IGNORECASE)
_HEADER_FIELDS = {
    "title": "title",
    "author": "author",
    "language": "gutenberg_language",
    "release date": "release_date",
    "release_date": "release_date",
    "credits": "credits",
    "edition": "edition",
    "posting date": "posting_date",
    "license": "license",
    "source url": "source_url",
    "notes": "notes",
}


def parse_gutenberg_text(raw_text: str) -> tuple[str, dict[str, Any]]:
    normalized = normalize_text(raw_text)
    start_match = _START_RE.search(normalized)
    end_match = _END_RE.search(normalized)

    if start_match:
        header = normalized[: start_match.start()]
        body_start = start_match.end()
    else:
        lines = normalized.splitlines()
        header = "\n".join(lines[:80])
        body_start = 0
    body_end = end_match.start() if end_match and end_match.start() > body_start else len(normalized)
    body = normalized[body_start:body_end].strip()

    metadata: dict[str, Any] = {}
    for line in header.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        mapped = _HEADER_FIELDS.get(key.strip().lower())
        if mapped and value.strip():
            metadata[mapped] = value.strip()

    id_match = _EBOOK_ID_RE.search(normalized)
    if id_match:
        metadata["gutenberg_id"] = id_match.group(1)
    if "gutenberg_id" in metadata:
        metadata["provenance"] = f"Project Gutenberg eBook #{metadata['gutenberg_id']}"
    metadata.setdefault("source_format", "gutenberg")
    return body, metadata


def import_gutenberg(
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
    body, parsed_meta = parse_gutenberg_text(raw_text)
    merged = dict(parsed_meta)
    if metadata:
        merged.update({k: v for k, v in metadata.items() if v is not None})
    merged.setdefault("encoding", encoding)
    merged.setdefault(
        "license",
        "Public-domain text via Project Gutenberg; verify local jurisdiction and terms before redistribution.",
    )
    from ..text.segment import split_plaintext_sections
    from .plaintext import build_sections, make_document_id

    normalized_body = normalize_text(body)
    headings = split_plaintext_sections(normalized_body) if split_chapters else [("", normalized_body)]
    sections = build_sections(normalized_body, headings=headings)
    source_label = source if source is not None else str(file_path)
    return Document(
        id=document_id or make_document_id(source_label),
        title=str(merged.get("title") or file_path.stem),
        author=merged.get("author"),
        language=language,
        source=source_label,
        edition=merged.get("edition"),
        license=merged.get("license"),
        provenance=merged.get("provenance"),
        sections=sections,
        metadata=merged,
    )


def looks_like_gutenberg(path: Path) -> bool:
    try:
        raw, _ = read_text(path)
    except (OSError, IngestError):
        return False
    return bool(_START_RE.search(raw))


GUTENBERG_INIT_MESSAGE = (
    "Project Gutenberg corpus submodule is not initialized. "
    "Run: git submodule update --init --recursive"
)


def inspect_corpus(path: str | Path) -> dict[str, Any]:
    """Inspect a local Gutenberg checkout without modifying or redistributing it."""
    from collections import Counter

    root = Path(path)
    info: dict[str, Any] = {
        "path": str(root),
        "status": "uninitialized",
        "exists": root.exists(),
        "txt_files": 0,
        "files_with_metadata": 0,
        "languages": {},
        "top_authors": [],
        "message": "",
    }
    if not root.exists() or not root.is_dir():
        info["message"] = GUTENBERG_INIT_MESSAGE
        return info
    entries = list(root.iterdir())
    if not entries:
        info["message"] = GUTENBERG_INIT_MESSAGE
        return info

    txt_files = sorted(root.rglob("*.txt"))
    info["txt_files"] = len(txt_files)
    info["status"] = "initialized"
    languages: Counter[str] = Counter()
    authors: Counter[str] = Counter()
    metadata_count = 0
    for file_path in txt_files:
        try:
            with file_path.open("rb") as handle:
                sample = handle.read(8192)
        except OSError:
            continue
        try:
            text = sample.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = sample.decode("cp1252", errors="ignore")
        _, metadata = parse_gutenberg_text(text)
        if metadata.get("title") or metadata.get("author") or metadata.get("gutenberg_language"):
            metadata_count += 1
        if metadata.get("gutenberg_language"):
            languages[metadata["gutenberg_language"]] += 1
        if metadata.get("author"):
            authors[metadata["author"]] += 1
    info["files_with_metadata"] = metadata_count
    info["languages"] = dict(languages.most_common())
    info["top_authors"] = [
        {"author": author, "count": count} for author, count in authors.most_common(10)
    ]
    if not txt_files:
        info["message"] = "No .txt files found; verify that the submodule checkout completed."
    return info
