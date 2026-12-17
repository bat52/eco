"""Resolve local text files by title and author metadata."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Iterable

from .ingest.gutenberg import parse_gutenberg_text

SUPPORTED_SUFFIXES = {".md", ".markdown", ".txt"}
_IGNORED_DIR_NAMES = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "reports",
}
_FUZZY_TITLE_THRESHOLD = 0.85
_PREFIX_BYTES = 32768

_LANGUAGE_NAMES = {
    "english": "en",
    "french": "fr",
    "français": "fr",
    "francais": "fr",
    "german": "de",
    "deutsch": "de",
    "spanish": "es",
    "español": "es",
    "espanol": "es",
    "italian": "it",
    "italiano": "it",
    "portuguese": "pt",
    "português": "pt",
    "portugues": "pt",
    "dutch": "nl",
    "nederlands": "nl",
    "russian": "ru",
    "latin": "la",
    "greek": "el",
}


class TextResolutionError(ValueError):
    """Raised when a local text cannot be resolved unambiguously."""


@dataclass(frozen=True)
class TextCandidate:
    path: Path
    title: str
    author: str | None
    language: str | None
    metadata: dict[str, Any] = field(default_factory=dict)


def _read_prefix(path: Path, limit: int = _PREFIX_BYTES) -> str:
    with path.open("rb") as handle:
        raw = handle.read(limit)
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="ignore")


def _strip_front_matter(text: str) -> tuple[dict[str, str], str]:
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
    return metadata, "\n".join(lines[closing + 1 :])


def _first_markdown_heading(text: str) -> str | None:
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line.strip())
        if match:
            return match.group(1).strip()
    return None


def _metadata_from_file(path: Path) -> tuple[dict[str, Any], str]:
    text = _read_prefix(path)
    suffix = path.suffix.lower()
    if suffix in {".md", ".markdown"}:
        metadata, body = _strip_front_matter(text)
        return metadata, body
    _, metadata = parse_gutenberg_text(text)
    # parse_gutenberg_text labels every input as gutenberg; keep only real metadata.
    if not any(key in metadata for key in ("title", "author", "gutenberg_language", "gutenberg_id")):
        metadata = {}
    return metadata, text


def read_candidate_metadata(path: str | Path) -> TextCandidate:
    file_path = Path(path)
    metadata, body = _metadata_from_file(file_path)
    title = metadata.get("title")
    if not title:
        title = _first_markdown_heading(body) if file_path.suffix.lower() in {".md", ".markdown"} else None
    if not title:
        title = file_path.stem
    author = metadata.get("author")
    language = metadata.get("language") or metadata.get("gutenberg_language")
    return TextCandidate(
        path=file_path,
        title=str(title),
        author=str(author) if author else None,
        language=str(language) if language else None,
        metadata=dict(metadata),
    )


def _normalize_key(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value)
    stripped = "".join(character for character in decomposed if not unicodedata.combining(character))
    cleaned = re.sub(r"[\W_]+", " ", stripped.casefold(), flags=re.UNICODE)
    return " ".join(cleaned.split())


def _sorted_tokens(value: str) -> tuple[str, ...]:
    return tuple(sorted(value.split()))


def _title_variants(value: str) -> set[str]:
    """Normalized title forms, including the main title before a subtitle."""
    normalized = _normalize_key(value)
    if not normalized:
        return set()
    variants = {normalized}
    primary = _normalize_key(re.split(r"[:;]", value, maxsplit=1)[0])
    if primary:
        variants.add(primary)
    return variants


def _author_tokens(value: str) -> tuple[str, ...]:
    tokens = [token for token in _normalize_key(value).split() if not token.isdigit()]
    return tuple(sorted(tokens))


def slugify(value: str) -> str:
    slug = "-".join(_normalize_key(value).split())
    return slug[:80].strip("-") or "untitled"


def language_code_hint(value: str | None) -> str | None:
    """Map a source metadata language label to a short language code."""
    if not value:
        return None
    key = value.strip().casefold()
    if not key:
        return None
    if key in _LANGUAGE_NAMES:
        return _LANGUAGE_NAMES[key]
    first = re.split(r"[,;/|()\[\]-]", key, maxsplit=1)[0].strip()
    if first in _LANGUAGE_NAMES:
        return _LANGUAGE_NAMES[first]
    if re.fullmatch(r"[a-z]{2,3}(?:-[a-z0-9]+)?", key):
        return key
    return None


def _iter_files(root: Path) -> list[Path]:
    if root.is_file():
        if root.suffix.lower() not in SUPPORTED_SUFFIXES:
            raise TextResolutionError(f"unsupported search input format: {root}")
        return [root]
    files: list[Path] = []
    for candidate in sorted(root.rglob("*")):
        if not candidate.is_file() or candidate.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        relative_parts = candidate.relative_to(root).parts[:-1]
        if any(part.startswith(".") or part in _IGNORED_DIR_NAMES for part in relative_parts):
            continue
        files.append(candidate)
    return files


def collect_candidates(
    roots: Iterable[str | Path],
    *,
    strict_roots: bool = False,
) -> list[TextCandidate]:
    candidates: list[TextCandidate] = []
    seen: set[Path] = set()
    for raw_root in roots:
        root = Path(raw_root)
        if not root.exists():
            if strict_roots:
                raise TextResolutionError(f"search path not found: {root}")
            continue
        for file_path in _iter_files(root):
            resolved = file_path.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            candidates.append(read_candidate_metadata(file_path))
    return candidates


def _title_exact_match(candidate: TextCandidate, query: str) -> bool:
    query_variants = _title_variants(query)
    if not query_variants:
        return False
    candidate_variants = _title_variants(candidate.title) | _title_variants(candidate.path.stem)
    for variant in candidate_variants:
        for query_variant in query_variants:
            if variant == query_variant or _sorted_tokens(variant) == _sorted_tokens(query_variant):
                return True
    return False


def _author_matches(candidate: TextCandidate, query: str | None) -> bool:
    if not query:
        return True
    if not candidate.author:
        # Files without author metadata may still be selected by title; the user's
        # author query is recorded as metadata during ingestion.
        return True
    query_tokens = set(_author_tokens(query))
    candidate_tokens = set(_author_tokens(candidate.author))
    if not query_tokens or not candidate_tokens:
        return _normalize_key(query) == _normalize_key(candidate.author)
    return query_tokens <= candidate_tokens or candidate_tokens <= query_tokens


def _title_similarity(candidate: TextCandidate, query: str) -> float:
    query_variants = _title_variants(query)
    if not query_variants:
        return 0.0
    candidate_variants = _title_variants(candidate.title) | _title_variants(candidate.path.stem)
    best = 0.0
    for variant in candidate_variants:
        variant_sorted = " ".join(sorted(variant.split()))
        for query_variant in query_variants:
            query_sorted = " ".join(sorted(query_variant.split()))
            best = max(best, SequenceMatcher(None, variant, query_variant).ratio())
            best = max(best, SequenceMatcher(None, variant_sorted, query_sorted).ratio())
    return best


def _format_matches(matches: list[TextCandidate], limit: int = 10) -> str:
    lines = []
    for candidate in matches[:limit]:
        author = candidate.author or "unknown author"
        lines.append(f"  - {candidate.title!r} by {author}: {candidate.path}")
    if len(matches) > limit:
        lines.append(f"  ... and {len(matches) - limit} more")
    return "\n".join(lines)


def resolve_text(
    title: str | None,
    author: str | None,
    roots: Iterable[str | Path],
    *,
    strict_roots: bool = False,
) -> TextCandidate:
    """Find a unique local text matching the supplied title/author query."""
    if not (title and title.strip()) and not (author and author.strip()):
        raise TextResolutionError("provide at least one of --title or --author")
    root_paths = [Path(root) for root in roots]
    searched = ", ".join(str(root) for root in root_paths) if root_paths else "(no search paths)"
    candidates = collect_candidates(root_paths, strict_roots=strict_roots)
    if not candidates:
        raise TextResolutionError(
            f"no supported text files (.txt, .md, .markdown) found under: {searched}"
        )

    matches = [
        candidate
        for candidate in candidates
        if (not title or _title_exact_match(candidate, title)) and _author_matches(candidate, author)
    ]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        raise TextResolutionError(
            "multiple local texts matched the query; narrow --search or use `eco analyze <path>`:\n"
            + _format_matches(matches)
        )

    if title:
        fuzzy: list[tuple[float, TextCandidate]] = []
        for candidate in candidates:
            if not _author_matches(candidate, author):
                continue
            score = _title_similarity(candidate, title)
            if score >= _FUZZY_TITLE_THRESHOLD:
                fuzzy.append((score, candidate))
        if fuzzy:
            fuzzy.sort(key=lambda item: (-item[0], str(item[1].path)))
            if len(fuzzy) == 1:
                return fuzzy[0][1]
            listed = _format_matches([candidate for _, candidate in fuzzy])
            raise TextResolutionError(
                "multiple local texts approximately matched the title; "
                "narrow --search or use `eco analyze <path>`:\n" + listed
            )

    query_parts = []
    if title:
        query_parts.append(f"title={title!r}")
    if author:
        query_parts.append(f"author={author!r}")
    raise TextResolutionError(
        f"no local text matched {' '.join(query_parts)} under: {searched}"
    )


__all__ = [
    "SUPPORTED_SUFFIXES",
    "TextCandidate",
    "TextResolutionError",
    "collect_candidates",
    "language_code_hint",
    "read_candidate_metadata",
    "resolve_text",
    "slugify",
]
