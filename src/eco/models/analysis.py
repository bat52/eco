"""Analysis result and manifest schemas."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class EvidenceRef:
    """A pointer to textual evidence. Character offsets are relative to the scope text."""

    scope: str
    scope_id: str
    paragraph_id: str | None = None
    start: int | None = None
    end: int | None = None
    excerpt: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "scope": self.scope,
            "scope_id": self.scope_id,
            "paragraph_id": self.paragraph_id,
            "start": self.start,
            "end": self.end,
            "excerpt": self.excerpt,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "EvidenceRef":
        return cls(
            scope=str(data.get("scope", "")),
            scope_id=str(data.get("scope_id", "")),
            paragraph_id=data.get("paragraph_id"),
            start=data.get("start"),
            end=data.get("end"),
            excerpt=data.get("excerpt"),
        )


@dataclass
class MetricResult:
    metric_id: str
    version: str
    construct: str
    scope: str
    scope_id: str
    value: Any
    unit: str
    sample_size: int
    warnings: list[str] = field(default_factory=list)
    evidence: list[EvidenceRef] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "metric_id": self.metric_id,
            "version": self.version,
            "construct": self.construct,
            "scope": self.scope,
            "scope_id": self.scope_id,
            "value": self.value,
            "unit": self.unit,
            "sample_size": self.sample_size,
            "warnings": list(self.warnings),
            "evidence": [e.to_dict() for e in self.evidence],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "MetricResult":
        return cls(
            metric_id=str(data["metric_id"]),
            version=str(data.get("version", "0.1")),
            construct=str(data.get("construct", "")),
            scope=str(data.get("scope", "document")),
            scope_id=str(data.get("scope_id", "")),
            value=data.get("value"),
            unit=str(data.get("unit", "")),
            sample_size=int(data.get("sample_size", 0)),
            warnings=list(data.get("warnings", [])),
            evidence=[EvidenceRef.from_dict(e) for e in data.get("evidence", [])],
        )


@dataclass
class InputRecord:
    path: str
    sha256: str
    bytes: int
    document_id: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "path": self.path,
            "sha256": self.sha256,
            "bytes": self.bytes,
            "document_id": self.document_id,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "InputRecord":
        return cls(
            path=str(data["path"]),
            sha256=str(data["sha256"]),
            bytes=int(data.get("bytes", 0)),
            document_id=data.get("document_id"),
        )


@dataclass
class AnalysisManifest:
    eco_version: str
    schema_version: str
    input_hash: str
    config_hash: str
    timestamp: str
    language: str
    inputs: list[InputRecord] = field(default_factory=list)
    enabled_analyzers: list[str] = field(default_factory=list)
    excluded_metrics: list[str] = field(default_factory=list)
    config: dict[str, Any] = field(default_factory=dict)
    resources: dict[str, Any] = field(default_factory=dict)
    dependency_versions: dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "eco_version": self.eco_version,
            "schema_version": self.schema_version,
            "input_hash": self.input_hash,
            "config_hash": self.config_hash,
            "timestamp": self.timestamp,
            "language": self.language,
            "inputs": [i.to_dict() for i in self.inputs],
            "enabled_analyzers": list(self.enabled_analyzers),
            "excluded_metrics": list(self.excluded_metrics),
            "config": self.config,
            "resources": self.resources,
            "dependency_versions": self.dependency_versions,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AnalysisManifest":
        return cls(
            eco_version=str(data.get("eco_version", "")),
            schema_version=str(data.get("schema_version", "")),
            input_hash=str(data.get("input_hash", "")),
            config_hash=str(data.get("config_hash", "")),
            timestamp=str(data.get("timestamp", "")),
            language=str(data.get("language", "")),
            inputs=[InputRecord.from_dict(i) for i in data.get("inputs", [])],
            enabled_analyzers=list(data.get("enabled_analyzers", [])),
            excluded_metrics=list(data.get("excluded_metrics", [])),
            config=dict(data.get("config", {})),
            resources=dict(data.get("resources", {})),
            dependency_versions=dict(data.get("dependency_versions", {})),
        )


@dataclass
class ParagraphAnalysis:
    id: str
    order: int
    metrics: list[MetricResult] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "order": self.order,
            "metrics": [m.to_dict() for m in self.metrics],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ParagraphAnalysis":
        return cls(
            id=str(data["id"]),
            order=int(data.get("order", 0)),
            metrics=[MetricResult.from_dict(m) for m in data.get("metrics", [])],
        )


@dataclass
class SectionAnalysis:
    id: str
    heading: str
    order: int
    paragraph_count: int = 0
    metrics: list[MetricResult] = field(default_factory=list)
    paragraphs: list[ParagraphAnalysis] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "heading": self.heading,
            "order": self.order,
            "paragraph_count": self.paragraph_count,
            "metrics": [m.to_dict() for m in self.metrics],
            "paragraphs": [p.to_dict() for p in self.paragraphs],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SectionAnalysis":
        return cls(
            id=str(data["id"]),
            heading=str(data.get("heading", "")),
            order=int(data.get("order", 0)),
            paragraph_count=int(data.get("paragraph_count", 0)),
            metrics=[MetricResult.from_dict(m) for m in data.get("metrics", [])],
            paragraphs=[ParagraphAnalysis.from_dict(p) for p in data.get("paragraphs", [])],
        )


@dataclass
class DocumentAnalysis:
    document: dict[str, Any]
    metrics: list[MetricResult] = field(default_factory=list)
    sections: list[SectionAnalysis] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "document": self.document,
            "metrics": [m.to_dict() for m in self.metrics],
            "sections": [s.to_dict() for s in self.sections],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "DocumentAnalysis":
        return cls(
            document=dict(data.get("document", {})),
            metrics=[MetricResult.from_dict(m) for m in data.get("metrics", [])],
            sections=[SectionAnalysis.from_dict(s) for s in data.get("sections", [])],
        )


@dataclass
class AnalysisReport:
    schema_version: str
    manifest: AnalysisManifest
    documents: list[DocumentAnalysis] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "manifest": self.manifest.to_dict(),
            "documents": [d.to_dict() for d in self.documents],
            "warnings": list(self.warnings),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AnalysisReport":
        return cls(
            schema_version=str(data.get("schema_version", "0.1")),
            manifest=AnalysisManifest.from_dict(data.get("manifest", {})),
            documents=[DocumentAnalysis.from_dict(d) for d in data.get("documents", [])],
            warnings=list(data.get("warnings", [])),
        )
