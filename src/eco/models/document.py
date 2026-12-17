"""Core document data structures, independent of any NLP or LLM provider."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Paragraph:
    id: str
    order: int
    text: str

    def to_dict(self) -> dict[str, Any]:
        return {"id": self.id, "order": self.order, "text": self.text}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Paragraph":
        return cls(id=str(data["id"]), order=int(data["order"]), text=str(data["text"]))


@dataclass(frozen=True)
class Section:
    id: str
    heading: str
    order: int
    paragraphs: tuple[Paragraph, ...] = ()

    @property
    def text(self) -> str:
        return "\n\n".join(p.text for p in self.paragraphs if p.text)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "heading": self.heading,
            "order": self.order,
            "paragraphs": [p.to_dict() for p in self.paragraphs],
        }


@dataclass(frozen=True)
class Document:
    id: str
    title: str
    author: str | None
    language: str
    source: str
    edition: str | None
    license: str | None
    provenance: str | None
    sections: tuple[Section, ...]
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def paragraphs(self) -> tuple[Paragraph, ...]:
        return tuple(p for s in self.sections for p in s.paragraphs)

    @property
    def text(self) -> str:
        return "\n\n".join(s.text for s in self.sections if s.text)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "language": self.language,
            "source": self.source,
            "edition": self.edition,
            "license": self.license,
            "provenance": self.provenance,
            "sections": [s.to_dict() for s in self.sections],
            "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Document":
        sections = tuple(
            Section(
                id=str(s["id"]),
                heading=str(s.get("heading", "")),
                order=int(s["order"]),
                paragraphs=tuple(Paragraph.from_dict(p) for p in s.get("paragraphs", [])),
            )
            for s in data.get("sections", [])
        )
        return cls(
            id=str(data["id"]),
            title=str(data.get("title", "")),
            author=data.get("author"),
            language=str(data["language"]),
            source=str(data.get("source", "")),
            edition=data.get("edition"),
            license=data.get("license"),
            provenance=data.get("provenance"),
            sections=sections,
            metadata=dict(data.get("metadata", {})),
        )
