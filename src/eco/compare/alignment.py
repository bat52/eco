"""Alignment and comparison of two ECO analysis reports."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..models.analysis import AnalysisReport, DocumentAnalysis, MetricResult


@dataclass
class MetricComparison:
    document_id: str
    document_title: str
    scope: str
    scope_id: str
    metric_id: str
    construct: str
    unit: str
    baseline_value: Any
    revision_value: Any
    delta: float | None
    relative_delta: float | None
    direction: str
    baseline_warnings: list[str] = field(default_factory=list)
    revision_warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "document_id": self.document_id,
            "document_title": self.document_title,
            "scope": self.scope,
            "scope_id": self.scope_id,
            "metric_id": self.metric_id,
            "construct": self.construct,
            "unit": self.unit,
            "baseline_value": self.baseline_value,
            "revision_value": self.revision_value,
            "delta": self.delta,
            "relative_delta": self.relative_delta,
            "direction": self.direction,
            "baseline_warnings": self.baseline_warnings,
            "revision_warnings": self.revision_warnings,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "MetricComparison":
        return cls(
            document_id=str(data.get("document_id", "")),
            document_title=str(data.get("document_title", "")),
            scope=str(data.get("scope", "")),
            scope_id=str(data.get("scope_id", "")),
            metric_id=str(data.get("metric_id", "")),
            construct=str(data.get("construct", "")),
            unit=str(data.get("unit", "")),
            baseline_value=data.get("baseline_value"),
            revision_value=data.get("revision_value"),
            delta=data.get("delta"),
            relative_delta=data.get("relative_delta"),
            direction=str(data.get("direction", "")),
            baseline_warnings=list(data.get("baseline_warnings", [])),
            revision_warnings=list(data.get("revision_warnings", [])),
        )


@dataclass
class CompareResult:
    baseline_input_hash: str
    revision_input_hash: str
    baseline_config_hash: str
    revision_config_hash: str
    comparisons: list[MetricComparison] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def counts(self) -> dict[str, int]:
        counts = {"added": 0, "removed": 0, "changed": 0, "unchanged": 0}
        for item in self.comparisons:
            if item.direction in {"increase", "decrease", "changed"}:
                counts["changed"] += 1
            elif item.direction in counts:
                counts[item.direction] += 1
        return counts

    def to_dict(self) -> dict[str, Any]:
        return {
            "baseline_input_hash": self.baseline_input_hash,
            "revision_input_hash": self.revision_input_hash,
            "baseline_config_hash": self.baseline_config_hash,
            "revision_config_hash": self.revision_config_hash,
            "counts": self.counts,
            "notes": list(self.notes),
            "comparisons": [item.to_dict() for item in self.comparisons],
        }


def _index_documents(report: AnalysisReport) -> list[DocumentAnalysis]:
    return report.documents


def _match_documents(
    baseline: list[DocumentAnalysis], revision: list[DocumentAnalysis]
) -> list[tuple[DocumentAnalysis | None, DocumentAnalysis | None]]:
    pairs: list[tuple[DocumentAnalysis | None, DocumentAnalysis | None]] = []
    used_revision: set[int] = set()
    remaining_baseline: list[DocumentAnalysis] = []
    for doc in baseline:
        doc_id = doc.document.get("id")
        source = doc.document.get("source")
        match_index = None
        for index, candidate in enumerate(revision):
            if index in used_revision:
                continue
            if doc_id and candidate.document.get("id") == doc_id:
                match_index = index
                break
        if match_index is None and source is not None:
            for index, candidate in enumerate(revision):
                if index in used_revision:
                    continue
                if candidate.document.get("source") == source:
                    match_index = index
                    break
        if match_index is None:
            remaining_baseline.append(doc)
        else:
            used_revision.add(match_index)
            pairs.append((doc, revision[match_index]))

    unmatched_revision = [doc for i, doc in enumerate(revision) if i not in used_revision]
    if len(remaining_baseline) == len(unmatched_revision):
        for base_doc, rev_doc in zip(remaining_baseline, unmatched_revision):
            pairs.append((base_doc, rev_doc))
    else:
        for base_doc in remaining_baseline:
            pairs.append((base_doc, None))
        for rev_doc in unmatched_revision:
            pairs.append((None, rev_doc))
    return pairs


def _collect_metrics(document: DocumentAnalysis) -> dict[tuple[str, str, str], MetricResult]:
    collected: dict[tuple[str, str, str], MetricResult] = {}

    def add(scope: str, scope_id: str, metrics: list[MetricResult]) -> None:
        for item in metrics:
            collected[(scope, scope_id, item.metric_id)] = item

    add("document", document.document.get("id", ""), document.metrics)
    for section in document.sections:
        add("section", section.id, section.metrics)
        for paragraph in section.paragraphs:
            add("paragraph", paragraph.id, paragraph.metrics)
    return collected


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _compare_metric(
    document_id: str,
    document_title: str,
    scope: str,
    scope_id: str,
    metric_id: str,
    baseline: MetricResult | None,
    revision: MetricResult | None,
) -> MetricComparison:
    template = revision or baseline
    assert template is not None
    base_value = baseline.value if baseline else None
    rev_value = revision.value if revision else None
    delta: float | None = None
    relative: float | None = None
    if baseline is None:
        direction = "added"
    elif revision is None:
        direction = "removed"
    elif _is_number(base_value) and _is_number(rev_value):
        delta = round(float(rev_value) - float(base_value), 6)
        if abs(delta) < 1e-12:
            delta = 0.0
            direction = "unchanged"
        else:
            direction = "increase" if delta > 0 else "decrease"
            relative = round(delta / abs(float(base_value)), 6) if float(base_value) != 0 else None
    elif base_value == rev_value:
        direction = "unchanged"
    else:
        direction = "changed"
    return MetricComparison(
        document_id=document_id,
        document_title=document_title,
        scope=scope,
        scope_id=scope_id,
        metric_id=metric_id,
        construct=template.construct,
        unit=template.unit,
        baseline_value=base_value,
        revision_value=rev_value,
        delta=delta,
        relative_delta=relative,
        direction=direction,
        baseline_warnings=list(baseline.warnings) if baseline else [],
        revision_warnings=list(revision.warnings) if revision else [],
    )


def compare_reports(baseline: AnalysisReport, revision: AnalysisReport) -> CompareResult:
    comparisons: list[MetricComparison] = []
    for base_doc, rev_doc in _match_documents(_index_documents(baseline), _index_documents(revision)):
        template = rev_doc or base_doc
        assert template is not None
        doc_id = str(template.document.get("id", ""))
        title = str(template.document.get("title", ""))
        base_metrics = _collect_metrics(base_doc) if base_doc else {}
        rev_metrics = _collect_metrics(rev_doc) if rev_doc else {}
        all_keys = sorted(set(base_metrics) | set(rev_metrics))
        for scope, scope_id, metric_id in all_keys:
            comparisons.append(
                _compare_metric(
                    doc_id,
                    title,
                    scope,
                    scope_id,
                    metric_id,
                    base_metrics.get((scope, scope_id, metric_id)),
                    rev_metrics.get((scope, scope_id, metric_id)),
                )
            )
    notes = [
        "Comparisons describe deterministic measurements; direction is not a quality judgement.",
        "Complex values (histograms, percentiles, lists) are reported as changed/unchanged without numeric deltas.",
    ]
    if baseline.manifest.config_hash != revision.manifest.config_hash:
        notes.append("Configuration hashes differ; changes may reflect configuration as well as text.")
    if baseline.manifest.language != revision.manifest.language:
        notes.append("Languages differ between reports.")
    return CompareResult(
        baseline_input_hash=baseline.manifest.input_hash,
        revision_input_hash=revision.manifest.input_hash,
        baseline_config_hash=baseline.manifest.config_hash,
        revision_config_hash=revision.manifest.config_hash,
        comparisons=comparisons,
        notes=notes,
    )


def format_value(value: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:.4f}".rstrip("0").rstrip(".")
    if isinstance(value, (dict, list)):
        import json

        text = json.dumps(value, ensure_ascii=False, sort_keys=True)
        return text if len(text) <= 80 else text[:77] + "..."
    return str(value)


def render_comparison_summary(result: CompareResult, gate: Any | None = None) -> str:
    counts = result.counts
    lines = [
        "# ECO report comparison",
        "",
        f"- Baseline input hash: `{result.baseline_input_hash}`",
        f"- Revision input hash: `{result.revision_input_hash}`",
        f"- Configuration hashes: `{result.baseline_config_hash}` -> `{result.revision_config_hash}`",
        f"- Counts: {counts['changed']} changed, {counts['added']} added, {counts['removed']} removed, {counts['unchanged']} unchanged",
        "",
    ]
    if result.notes:
        lines.extend(f"- {note}" for note in result.notes)
        lines.append("")
    changed = [item for item in result.comparisons if item.direction != "unchanged"]
    if not changed:
        lines.extend(["No measurement changes detected.", ""])
    else:
        lines.extend(
            [
                "## Changed measurements",
                "",
                "| Document | Scope | Metric | Baseline | Revision | Delta | Direction | Construct |",
                "|---|---|---|---:|---:|---:|---|---|",
            ]
        )
        for item in changed:
            delta = "n/a" if item.delta is None else f"{item.delta:+.4f}"
            lines.append(
                f"| {item.document_title or item.document_id} | {item.scope}:{item.scope_id} | "
                f"`{item.metric_id}` | {format_value(item.baseline_value)} | "
                f"{format_value(item.revision_value)} | {delta} | {item.direction} | {item.construct} |"
            )
        lines.append("")
    if gate is not None:
        lines.extend(["## Regression gate", "", f"- Decision: `{gate.decision}`", ""])
        if gate.flags:
            lines.extend(["Flagged protected measurements for human review:", ""])
            for flag in gate.flags:
                lines.append(
                    f"- `{flag.metric_id}` at {flag.scope}:{flag.scope_id}: {format_value(flag.baseline_value)} -> "
                    f"{format_value(flag.candidate_value)} ({flag.reason})"
                )
            lines.append("")
        elif gate.notes:
            lines.extend(f"- {note}" for note in gate.notes)
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"
