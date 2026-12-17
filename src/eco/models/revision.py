"""Revision record and regression-gate schemas."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class RegressionFlag:
    metric_id: str
    scope: str
    scope_id: str
    baseline_value: Any
    candidate_value: Any
    delta: Any
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "metric_id": self.metric_id,
            "scope": self.scope,
            "scope_id": self.scope_id,
            "baseline_value": self.baseline_value,
            "candidate_value": self.candidate_value,
            "delta": self.delta,
            "reason": self.reason,
        }


@dataclass
class GateDecision:
    """A gate flags changes for human review; it never silently edits a manuscript."""

    decision: str  # "pass" or "review"
    flags: list[RegressionFlag] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def requires_review(self) -> bool:
        return bool(self.flags)

    def to_dict(self) -> dict[str, Any]:
        return {
            "decision": self.decision,
            "requires_review": self.requires_review,
            "flags": [f.to_dict() for f in self.flags],
            "notes": list(self.notes),
        }


@dataclass
class RevisionRecord:
    revision_id: str
    source_hash: str
    candidate_hash: str
    objective: str
    source_text: str
    candidate_text: str
    diff: str
    writer: dict[str, Any] = field(default_factory=dict)
    evaluation_results: list[dict[str, Any]] = field(default_factory=list)
    gate_decision: GateDecision | None = None
    human_approval: dict[str, Any] = field(default_factory=lambda: {"status": "pending"})

    def to_dict(self) -> dict[str, Any]:
        return {
            "revision_id": self.revision_id,
            "source_hash": self.source_hash,
            "candidate_hash": self.candidate_hash,
            "objective": self.objective,
            "source_text": self.source_text,
            "candidate_text": self.candidate_text,
            "diff": self.diff,
            "writer": self.writer,
            "evaluation_results": self.evaluation_results,
            "gate_decision": self.gate_decision.to_dict() if self.gate_decision else None,
            "human_approval": self.human_approval,
        }
