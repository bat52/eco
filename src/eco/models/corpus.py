"""Corpus manifest schema, provenance validation, deduplication, and edition checks."""

from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .. import SCHEMA_VERSION


class CorpusManifestError(ValueError):
    pass


@dataclass
class CorpusEntry:
    id: str
    work: str
    author: str | None
    edition: str | None
    language: str
    source: str
    license: str
    provenance: str
    source_type: str = "file"
    source_sha256: str | None = None
    access_conditions: str | None = None
    redistribution_allowed: bool | None = None
    notes: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def validate(self) -> None:
        for field_name in ("id", "work", "language", "source", "license", "provenance"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise CorpusManifestError(f"corpus entry {self.id!r} requires non-empty {field_name}")
        if self.author is not None and not isinstance(self.author, str):
            raise CorpusManifestError(f"corpus entry {self.id!r}: author must be a string or null")
        if self.edition is not None and not isinstance(self.edition, str):
            raise CorpusManifestError(f"corpus entry {self.id!r}: edition must be a string or null")
        if self.source_sha256 is not None and (
            len(self.source_sha256) != 64
            or any(ch not in "0123456789abcdef" for ch in self.source_sha256.lower())
        ):
            raise CorpusManifestError(f"corpus entry {self.id!r}: source_sha256 must be 64 hex characters")
        if self.redistribution_allowed is not None and not isinstance(self.redistribution_allowed, bool):
            raise CorpusManifestError(f"corpus entry {self.id!r}: redistribution_allowed must be boolean or null")

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "work": self.work,
            "author": self.author,
            "edition": self.edition,
            "language": self.language,
            "source": self.source,
            "source_type": self.source_type,
            "source_sha256": self.source_sha256,
            "license": self.license,
            "provenance": self.provenance,
            "access_conditions": self.access_conditions,
            "redistribution_allowed": self.redistribution_allowed,
            "notes": self.notes,
            "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "CorpusEntry":
        if not isinstance(data, dict):
            raise CorpusManifestError("corpus entry must be an object")
        missing = [
            key
            for key in ("id", "work", "language", "source", "license", "provenance")
            if key not in data
        ]
        if missing:
            raise CorpusManifestError(f"corpus entry missing required field(s): {', '.join(missing)}")
        entry = cls(
            id=str(data["id"]),
            work=str(data["work"]),
            author=data.get("author"),
            edition=data.get("edition"),
            language=str(data["language"]),
            source=str(data["source"]),
            source_type=str(data.get("source_type", "file")),
            source_sha256=data.get("source_sha256"),
            license=str(data["license"]),
            provenance=str(data["provenance"]),
            access_conditions=data.get("access_conditions"),
            redistribution_allowed=data.get("redistribution_allowed"),
            notes=data.get("notes"),
            metadata=dict(data.get("metadata", {})),
        )
        entry.validate()
        return entry


@dataclass
class CorpusManifest:
    schema_version: str = SCHEMA_VERSION
    entries: list[CorpusEntry] = field(default_factory=list)

    def validate(self) -> None:
        ids = set()
        for entry in self.entries:
            entry.validate()
            if entry.id in ids:
                raise CorpusManifestError(f"duplicate corpus entry id: {entry.id}")
            ids.add(entry.id)

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "entries": [entry.to_dict() for entry in self.entries],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "CorpusManifest":
        if not isinstance(data, dict):
            raise CorpusManifestError("corpus manifest root must be an object")
        entries_data = data.get("entries")
        if not isinstance(entries_data, list):
            raise CorpusManifestError("corpus manifest requires an entries list")
        manifest = cls(
            schema_version=str(data.get("schema_version", SCHEMA_VERSION)),
            entries=[CorpusEntry.from_dict(item) for item in entries_data],
        )
        manifest.validate()
        return manifest

    def audit(self) -> dict[str, Any]:
        """Return duplicate-source and edition-matching findings for human review."""
        by_hash: dict[str, list[str]] = defaultdict(list)
        by_work: dict[tuple[str, str], list[CorpusEntry]] = defaultdict(list)
        for entry in self.entries:
            if entry.source_sha256:
                by_hash[entry.source_sha256].append(entry.id)
            key = (
                " ".join((entry.author or "").casefold().split()),
                " ".join(entry.work.casefold().split()),
            )
            by_work[key].append(entry)
        duplicates = [
            {"source_sha256": digest, "entry_ids": ids}
            for digest, ids in sorted(by_hash.items())
            if len(ids) > 1
        ]
        edition_groups = []
        for (author, work), entries in sorted(by_work.items()):
            if len(entries) > 1:
                edition_groups.append(
                    {
                        "author": author or None,
                        "work": work,
                        "entry_ids": sorted(entry.id for entry in entries),
                        "editions": sorted({entry.edition or "(unspecified)" for entry in entries}),
                        "needs_review": len(entries) > 1,
                    }
                )
        return {
            "duplicate_sources": duplicates,
            "same_work_groups": edition_groups,
            "ok": not duplicates and not any(group["needs_review"] for group in edition_groups),
        }


def load_corpus_manifest(path: str | Path) -> CorpusManifest:
    file_path = Path(path)
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise CorpusManifestError(f"corpus manifest not found: {file_path}") from exc
    except json.JSONDecodeError as exc:
        raise CorpusManifestError(f"invalid JSON in corpus manifest {file_path}: {exc}") from exc
    return CorpusManifest.from_dict(data)


def write_corpus_manifest(manifest: CorpusManifest, path: str | Path, *, overwrite: bool = False) -> Path:
    manifest.validate()
    target = Path(path)
    if target.exists() and not overwrite:
        raise FileExistsError(f"refusing to overwrite existing corpus manifest: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(manifest.to_dict(), ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    return target
