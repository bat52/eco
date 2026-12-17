"""Corpus and manuscript ingestion entry points."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from ..models.document import Document
from .gutenberg import import_gutenberg, inspect_corpus, looks_like_gutenberg, parse_gutenberg_text
from .markdown import import_markdown
from .plaintext import IngestError, import_plaintext, make_document_id

SUPPORTED_SUFFIXES = {".md", ".markdown", ".txt"}
_IGNORED_DIR_NAMES = {".git", ".hg", ".svn", "reports", "node_modules", "__pycache__", ".venv", "venv", "corpora"}


def iter_input_files(path: str | Path) -> list[Path]:
    root = Path(path)
    if not root.exists():
        raise IngestError(f"input path not found: {root}")
    if root.is_file():
        if root.suffix.lower() not in SUPPORTED_SUFFIXES:
            raise IngestError(f"unsupported input format: {root.suffix or '(none)'}")
        return [root]
    if not root.is_dir():
        raise IngestError(f"input path is neither file nor directory: {root}")

    search_root = root / "manuscript" if (root / "manuscript").is_dir() else root
    files: list[Path] = []
    for candidate in sorted(search_root.rglob("*")):
        if not candidate.is_file() or candidate.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        relative_parts = candidate.relative_to(search_root).parts
        if any(part.startswith(".") or part in _IGNORED_DIR_NAMES for part in relative_parts[:-1]):
            continue
        files.append(candidate)
    if not files:
        raise IngestError(f"no supported input files (.md, .markdown, .txt) found under {search_root}")
    return files


def ingest_file(
    path: str | Path,
    language: str,
    *,
    split_chapters: bool = True,
    source: str | None = None,
    document_id: str | None = None,
    metadata: dict[str, Any] | None = None,
) -> Document:
    file_path = Path(path)
    suffix = file_path.suffix.lower()
    if suffix in {".md", ".markdown"}:
        return import_markdown(
            file_path,
            language,
            split_chapters=split_chapters,
            metadata=metadata,
            source=source,
            document_id=document_id,
        )
    if suffix == ".txt":
        if looks_like_gutenberg(file_path):
            return import_gutenberg(
                file_path,
                language,
                split_chapters=split_chapters,
                metadata=metadata,
                source=source,
                document_id=document_id,
            )
        return import_plaintext(
            file_path,
            language,
            split_chapters=split_chapters,
            metadata=metadata,
            source=source,
            document_id=document_id,
        )
    raise IngestError(f"unsupported input format: {suffix or '(none)'}")


def ingest_path(
    path: str | Path,
    language: str,
    *,
    split_chapters: bool = True,
) -> tuple[list[Document], list[Path]]:
    files = iter_input_files(path)
    root = Path(path)
    if root.is_dir():
        search_root = root / "manuscript" if (root / "manuscript").is_dir() else root
    else:
        search_root = root.parent
    documents: list[Document] = []
    for file_path in files:
        try:
            source_label = file_path.relative_to(search_root).as_posix()
        except ValueError:
            source_label = file_path.name
        documents.append(
            ingest_file(
                file_path,
                language,
                split_chapters=split_chapters,
                source=source_label,
                document_id=make_document_id(source_label),
            )
        )
    return documents, files


__all__ = [
    "IngestError",
    "SUPPORTED_SUFFIXES",
    "import_gutenberg",
    "import_markdown",
    "import_plaintext",
    "ingest_file",
    "inspect_corpus",
    "ingest_path",
    "iter_input_files",
    "looks_like_gutenberg",
    "make_document_id",
    "parse_gutenberg_text",
]
