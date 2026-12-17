"""Optional Project Gutenberg fallback when no local text matches a query."""

from __future__ import annotations

import csv
import io
import urllib.error
import urllib.request
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import Iterable

from .ingest.gutenberg import parse_gutenberg_text
from .locate import (
    TextCandidate,
    _author_tokens,
    _normalize_key,
    _sorted_tokens,
    _title_variants,
    read_candidate_metadata,
    slugify,
)
from .text.segment import split_plaintext_sections

CATALOG_URL = "https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv"
EBOOK_URL = "https://www.gutenberg.org/ebooks/{id}.txt.utf-8"
USER_AGENT = "ECO/0.1 (local literary analysis prototype)"
MAX_WORKS_TO_SCAN = 12


class FetchError(ValueError):
    """Raised when remote Project Gutenberg lookup or download fails."""


@dataclass(frozen=True)
class CatalogEntry:
    id: str
    title: str
    authors: str
    language: str
    issued: str


def _http_get(url: str, *, timeout: float) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read()
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
        raise FetchError(f"could not download {url}: {exc}") from exc


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(data)
    temporary.replace(path)


def _decode_text(data: bytes) -> str:
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")


def load_catalog(
    cache_dir: str | Path,
    *,
    timeout: float = 30.0,
    url: str = CATALOG_URL,
) -> list[CatalogEntry]:
    cache_path = Path(cache_dir) / "pg_catalog.csv"
    if not cache_path.exists() or cache_path.stat().st_size == 0:
        data = _http_get(url, timeout=timeout)
        _atomic_write_bytes(cache_path, data)
    text = _decode_text(cache_path.read_bytes())
    rows = csv.DictReader(io.StringIO(text))
    entries: list[CatalogEntry] = []
    for row in rows:
        if (row.get("Type") or "").strip().lower() != "text":
            continue
        text_id = (row.get("Text#") or "").strip()
        title = (row.get("Title") or "").strip()
        if not text_id or not title:
            continue
        entries.append(
            CatalogEntry(
                id=text_id,
                title=title,
                authors=(row.get("Authors") or "").strip(),
                language=(row.get("Language") or "").strip(),
                issued=(row.get("Issued") or "").strip(),
            )
        )
    return entries


def _author_matches(authors: str, query: str | None) -> bool:
    if not query:
        return True
    query_tokens = set(_author_tokens(query))
    if not query_tokens:
        return _normalize_key(query) in _normalize_key(authors)
    for part in authors.split(";"):
        cleaned = part.split("[", 1)[0]
        tokens = set(_author_tokens(cleaned))
        if tokens and (query_tokens <= tokens or tokens <= query_tokens):
            return True
    return False


def _language_matches(entry_language: str, query: str | None) -> bool:
    if not query:
        return True
    wanted = query.strip().lower().split("-", 1)[0]
    return entry_language.strip().lower().split("-", 1)[0] == wanted


def _title_score(candidate_title: str, query_title: str) -> float:
    left_variants = _title_variants(candidate_title)
    right_variants = _title_variants(query_title)
    if not left_variants or not right_variants:
        return 0.0
    best = 0.0
    for left in left_variants:
        for right in right_variants:
            if left == right or _sorted_tokens(left) == _sorted_tokens(right):
                return 1.0
            direct = SequenceMatcher(None, left, right).ratio()
            sorted_score = SequenceMatcher(
                None,
                " ".join(sorted(left.split())),
                " ".join(sorted(right.split())),
            ).ratio()
            best = max(best, direct, sorted_score)
    return best


def _download_ebook(entry: CatalogEntry, cache_dir: Path, *, timeout: float) -> Path:
    cache_path = cache_dir / "gutenberg" / f"{entry.id}.txt"
    if cache_path.exists() and cache_path.stat().st_size > 0:
        return cache_path
    data = _http_get(EBOOK_URL.format(id=entry.id), timeout=timeout)
    if len(data) < 100 or b"Project Gutenberg" not in data[:8192]:
        raise FetchError(f"downloaded file for eBook #{entry.id} does not look like a Gutenberg text")
    _atomic_write_bytes(cache_path, data)
    return cache_path


def _materialize_work(
    entry: CatalogEntry,
    cache_dir: Path,
    output_dir: Path,
    *,
    timeout: float,
) -> TextCandidate:
    downloaded = _download_ebook(entry, cache_dir, timeout=timeout)
    data = downloaded.read_bytes()
    final_path = output_dir / f"gutenberg-{entry.id}-{slugify(entry.title)}.txt"
    if not final_path.exists() or final_path.stat().st_size == 0:
        _atomic_write_bytes(final_path, data)
    return read_candidate_metadata(final_path)


def _extract_section(
    entry: CatalogEntry,
    query_title: str,
    cache_dir: Path,
    output_dir: Path,
    *,
    timeout: float,
    min_body_chars: int = 40,
) -> TextCandidate | None:
    downloaded = _download_ebook(entry, cache_dir, timeout=timeout)
    raw = _decode_text(downloaded.read_bytes())
    body, metadata = parse_gutenberg_text(raw)
    sections = split_plaintext_sections(body)

    best: tuple[float, int, str, str] | None = None
    for heading, section_body in sections:
        if not heading or not section_body.strip():
            continue
        score = _title_score(heading, query_title)
        if score < 0.85:
            continue
        if len(section_body.strip()) < min_body_chars:
            continue
        candidate = (score, len(section_body), heading, section_body)
        if best is None or candidate[:2] > best[:2]:
            best = candidate

    if best is None:
        return None
    _, _, heading, section_body = best
    display_title = heading.strip().title() if heading.strip().isupper() else heading.strip()
    source_url = f"https://www.gutenberg.org/ebooks/{entry.id}"
    language = metadata.get("gutenberg_language") or entry.language or "en"
    author = metadata.get("author") or entry.authors
    header = "\n".join(
        [
            f"Title: {display_title}",
            f"Author: {author}",
            f"Language: {language}",
            f"Edition: Extracted from Project Gutenberg eBook #{entry.id} ({entry.title})",
            f"Source URL: {source_url}",
            "License: Public-domain text via Project Gutenberg; verify local jurisdiction and terms before redistribution.",
            f"Notes: Section {heading!r} extracted from Project Gutenberg eBook #{entry.id}.",
            f"*** START OF THE PROJECT GUTENBERG EBOOK {display_title.upper()} ***",
            "",
            heading,
            "",
            section_body.strip(),
            "",
            f"*** END OF THE PROJECT GUTENBERG EBOOK {display_title.upper()} ***",
            "",
        ]
    )
    final_path = output_dir / f"gutenberg-{entry.id}-{slugify(display_title)}.txt"
    if not final_path.exists() or final_path.stat().st_size == 0:
        _atomic_write_bytes(final_path, header.encode("utf-8"))
    return read_candidate_metadata(final_path)


def _format_entries(entries: Iterable[CatalogEntry], limit: int = 10) -> str:
    lines = []
    shown = 0
    for entry in entries:
        if shown >= limit:
            break
        lines.append(f"  - eBook #{entry.id}: {entry.title!r} by {entry.authors or 'unknown'}")
        shown += 1
    return "\n".join(lines)


def resolve_gutenberg_text(
    title: str | None,
    author: str | None,
    *,
    language: str | None = None,
    cache_dir: str | Path = Path("data") / "cache",
    output_dir: str | Path = Path("data") / "raw",
    timeout: float = 30.0,
) -> TextCandidate:
    """Find a unique Project Gutenberg text (or story section) and cache it locally."""
    if not (title and title.strip()) and not (author and author.strip()):
        raise FetchError("provide at least one of --title or --author for remote lookup")
    cache_path = Path(cache_dir)
    output_path = Path(output_dir)
    entries = load_catalog(cache_path, timeout=timeout)
    author_entries = [
        entry
        for entry in entries
        if _author_matches(entry.authors, author) and _language_matches(entry.language, language)
    ]

    if title:
        exact = [entry for entry in author_entries if _title_score(entry.title, title) == 1.0]
        if len(exact) == 1:
            return _materialize_work(exact[0], cache_path, output_path, timeout=timeout)
        if len(exact) > 1:
            raise FetchError(
                "multiple Project Gutenberg works matched the title:\n" + _format_entries(exact)
            )
        fuzzy = [
            entry
            for entry in author_entries
            if _title_score(entry.title, title) >= 0.85
        ]
        if len(fuzzy) == 1:
            return _materialize_work(fuzzy[0], cache_path, output_path, timeout=timeout)
        if len(fuzzy) > 1:
            raise FetchError(
                "multiple Project Gutenberg works approximately matched the title:\n"
                + _format_entries(fuzzy)
            )

    if title and author:
        scan_pool = author_entries[:MAX_WORKS_TO_SCAN]
        for entry in scan_pool:
            # Skip index/catalogue works; they contain titles but not story text.
            if entry.title.casefold().startswith("index of"):
                continue
            try:
                extracted = _extract_section(
                    entry,
                    title,
                    cache_path,
                    output_path,
                    timeout=timeout,
                )
            except FetchError:
                continue
            if extracted is not None:
                return extracted

    parts = []
    if title:
        parts.append(f"title={title!r}")
    if author:
        parts.append(f"author={author!r}")
    raise FetchError(
        f"no Project Gutenberg text or section matched {' '.join(parts)}"
    )


__all__ = [
    "CATALOG_URL",
    "CatalogEntry",
    "EBOOK_URL",
    "FetchError",
    "load_catalog",
    "resolve_gutenberg_text",
]
