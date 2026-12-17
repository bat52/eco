"""Shared analyzer interfaces and helpers."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..config import EcoConfig
from ..models.analysis import EvidenceRef, MetricResult
from ..models.document import Document, Paragraph
from ..text.segment import SentenceSpan, split_sentences
from .registry import get_definition


@dataclass(frozen=True)
class TextUnit:
    scope: str
    scope_id: str
    paragraphs: tuple[Paragraph, ...]
    text: str


@dataclass
class AnalyzerOutput:
    metrics: list[MetricResult] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


class BaseAnalyzer:
    name = "base"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        raise NotImplementedError


def metric(
    metric_id: str,
    unit: TextUnit,
    value: Any,
    sample_size: int,
    *,
    warnings: list[str] | None = None,
    evidence: list[EvidenceRef] | None = None,
) -> MetricResult:
    definition = get_definition(metric_id)
    return MetricResult(
        metric_id=definition.id,
        version=definition.version,
        construct=definition.construct,
        scope=unit.scope,
        scope_id=unit.scope_id,
        value=value,
        unit=definition.unit,
        sample_size=sample_size,
        warnings=list(warnings or []),
        evidence=list(evidence or []),
    )


def iter_paragraph_sentences(unit: TextUnit):
    for paragraph in unit.paragraphs:
        for span in split_sentences(paragraph.text):
            yield paragraph, span


def sentence_evidence(paragraph: Paragraph, span: SentenceSpan, max_chars: int = 180) -> EvidenceRef:
    excerpt = span.text if len(span.text) <= max_chars else span.text[: max_chars - 1] + "…"
    return EvidenceRef(
        scope="paragraph",
        scope_id=paragraph.id,
        paragraph_id=paragraph.id,
        start=span.start,
        end=span.end,
        excerpt=excerpt,
    )


def token_evidence(paragraph: Paragraph, start: int, end: int, max_chars: int = 180) -> EvidenceRef:
    excerpt_start = max(0, start - 40)
    excerpt_end = min(len(paragraph.text), end + 40)
    excerpt = paragraph.text[excerpt_start:excerpt_end]
    if len(excerpt) > max_chars:
        excerpt = excerpt[: max_chars - 1] + "…"
    return EvidenceRef(
        scope="paragraph",
        scope_id=paragraph.id,
        paragraph_id=paragraph.id,
        start=start,
        end=end,
        excerpt=excerpt,
    )
