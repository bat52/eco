"""Annotation schemas for human and model evaluators."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

VALID_EVALUATOR_TYPES = {"human", "llm", "rule"}


@dataclass
class EvidenceSpan:
    quote: str
    paragraph_id: str | None = None
    start: int | None = None
    end: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "quote": self.quote,
            "paragraph_id": self.paragraph_id,
            "start": self.start,
            "end": self.end,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "EvidenceSpan":
        return cls(
            quote=str(data.get("quote", "")),
            paragraph_id=data.get("paragraph_id"),
            start=data.get("start"),
            end=data.get("end"),
        )


@dataclass
class DimensionScore:
    dimension: str
    score: float | None
    rationale: str
    evidence: list[EvidenceSpan] = field(default_factory=list)
    confidence: float | None = None
    abstain: bool = False

    def __post_init__(self) -> None:
        if not self.abstain:
            if self.score is None:
                raise ValueError("missing score must be marked as abstain")
            if not self.rationale.strip():
                raise ValueError("scored dimensions require a rationale")

    def to_dict(self) -> dict[str, Any]:
        return {
            "dimension": self.dimension,
            "score": self.score,
            "rationale": self.rationale,
            "evidence": [e.to_dict() for e in self.evidence],
            "confidence": self.confidence,
            "abstain": self.abstain,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "DimensionScore":
        return cls(
            dimension=str(data["dimension"]),
            score=data.get("score"),
            rationale=str(data.get("rationale", "")),
            evidence=[EvidenceSpan.from_dict(e) for e in data.get("evidence", [])],
            confidence=data.get("confidence"),
            abstain=bool(data.get("abstain", False)),
        )


@dataclass
class Annotation:
    annotation_id: str
    target_id: str
    rubric_id: str
    rubric_version: str
    evaluator_id: str
    evaluator_type: str
    dimension_scores: list[DimensionScore] = field(default_factory=list)
    rationale: str = ""
    model_id: str | None = None
    model_version: str | None = None
    prompt_hash: str | None = None
    created_at: str | None = None
    abstention_reason: str | None = None
    settings: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.evaluator_type not in VALID_EVALUATOR_TYPES:
            raise ValueError(f"invalid evaluator_type: {self.evaluator_type!r}")
        for score in self.dimension_scores:
            if not score.abstain and score.score is not None and not score.rationale.strip():
                raise ValueError("scored dimensions require a rationale")
            if not score.abstain and score.score is None:
                raise ValueError("missing score must be marked as abstain")

    def to_dict(self) -> dict[str, Any]:
        return {
            "annotation_id": self.annotation_id,
            "target_id": self.target_id,
            "rubric_id": self.rubric_id,
            "rubric_version": self.rubric_version,
            "evaluator_id": self.evaluator_id,
            "evaluator_type": self.evaluator_type,
            "dimension_scores": [d.to_dict() for d in self.dimension_scores],
            "rationale": self.rationale,
            "model_id": self.model_id,
            "model_version": self.model_version,
            "prompt_hash": self.prompt_hash,
            "created_at": self.created_at,
            "abstention_reason": self.abstention_reason,
            "settings": self.settings,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Annotation":
        return cls(
            annotation_id=str(data["annotation_id"]),
            target_id=str(data["target_id"]),
            rubric_id=str(data["rubric_id"]),
            rubric_version=str(data["rubric_version"]),
            evaluator_id=str(data["evaluator_id"]),
            evaluator_type=str(data["evaluator_type"]),
            dimension_scores=[DimensionScore.from_dict(d) for d in data.get("dimension_scores", [])],
            rationale=str(data.get("rationale", "")),
            model_id=data.get("model_id"),
            model_version=data.get("model_version"),
            prompt_hash=data.get("prompt_hash"),
            created_at=data.get("created_at"),
            abstention_reason=data.get("abstention_reason"),
            settings=dict(data.get("settings", {})),
        )
