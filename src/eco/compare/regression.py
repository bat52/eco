"""Regression gates that flag protected measurements instead of auto-approving edits."""

from __future__ import annotations

import fnmatch
from typing import Mapping

from ..models.revision import GateDecision, RegressionFlag
from .alignment import MetricComparison


def evaluate_gate(
    comparisons: list[MetricComparison],
    protected_metrics: tuple[str, ...] | list[str],
    *,
    relative_tolerance: float = 0.05,
    absolute_tolerance: float = 0.0,
    directions: Mapping[str, str] | None = None,
) -> GateDecision:
    """Flag protected metric changes for review.

    directions maps metric id/pattern to "higher" (higher is better) or "lower"
    (lower is better). Without a direction, any change beyond tolerance is
    flagged as needing human review.
    """
    patterns = list(protected_metrics)
    if not patterns:
        return GateDecision(decision="pass", notes=["no protected metrics configured"], flags=[])

    direction_map = dict(directions or {})
    flags: list[RegressionFlag] = []
    notes: list[str] = []
    for item in comparisons:
        if not any(fnmatch.fnmatch(item.metric_id, pattern) for pattern in patterns):
            continue
        if item.direction == "unchanged":
            continue
        if item.direction in {"added", "removed", "changed"}:
            reason = f"protected metric is {item.direction}"
            flags.append(
                RegressionFlag(
                    metric_id=item.metric_id,
                    scope=item.scope,
                    scope_id=item.scope_id,
                    baseline_value=item.baseline_value,
                    candidate_value=item.revision_value,
                    delta=item.delta,
                    reason=reason,
                )
            )
            continue
        if item.delta is None:
            continue
        abs_delta = abs(item.delta)
        if abs_delta <= absolute_tolerance:
            continue
        if item.relative_delta is not None and abs(item.relative_delta) <= relative_tolerance:
            continue
        reason = "change exceeds configured tolerance"
        for pattern, direction in direction_map.items():
            if fnmatch.fnmatch(item.metric_id, pattern):
                if direction == "higher" and item.delta < 0:
                    reason = "deteriorated on a higher-is-better protected metric"
                elif direction == "lower" and item.delta > 0:
                    reason = "deteriorated on a lower-is-better protected metric"
                elif direction in {"higher", "lower"}:
                    # Improvement on a strongly directional metric is not flagged.
                    reason = ""
                break
        if reason:
            flags.append(
                RegressionFlag(
                    metric_id=item.metric_id,
                    scope=item.scope,
                    scope_id=item.scope_id,
                    baseline_value=item.baseline_value,
                    candidate_value=item.revision_value,
                    delta=item.delta,
                    reason=reason,
                )
            )
    if flags:
        notes.append("Flagged changes require human review; numeric movement alone is not an automatic rejection.")
        return GateDecision(decision="review", flags=flags, notes=notes)
    return GateDecision(decision="pass", flags=[], notes=["no protected metric changes require review"])
