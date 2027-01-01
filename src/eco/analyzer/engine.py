"""Analyzer orchestration and report assembly."""

from __future__ import annotations

import fnmatch
from typing import Any

from ..config import ALL_ANALYZERS, EcoConfig
from ..models.analysis import (
    DocumentAnalysis,
    MetricResult,
    ParagraphAnalysis,
    SectionAnalysis,
)
from ..models.document import Document
from ..text.segment import tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit
from .lexical import LexicalAnalyzer\nfrom .lamp import LampAnalyzer
from .readability import ReadabilityAnalyzer
from .repetition import RepetitionAnalyzer
from .sentence import SentenceAnalyzer
from .structure import ParagraphAnalyzer
from .syntax import SyntaxAnalyzer

ANALYZER_CLASSES: dict[str, type[BaseAnalyzer]] = {
    "sentence": SentenceAnalyzer,
    "paragraph": ParagraphAnalyzer,
    "lexical": LexicalAnalyzer,
    "repetition": RepetitionAnalyzer,
    "readability": ReadabilityAnalyzer,
    "syntax": SyntaxAnalyzer,\n    "lamp": LampAnalyzer,
}


def _document_summary(document: Document) -> dict[str, Any]:
    paragraphs = document.paragraphs
    return {
        "id": document.id,
        "title": document.title,
        "author": document.author,
        "language": document.language,
        "source": document.source,
        "edition": document.edition,
        "license": document.license,
        "provenance": document.provenance,
        "section_count": len(document.sections),
        "paragraph_count": len(paragraphs),
        "token_count": sum(len(tokenize(p.text)) for p in paragraphs),
        "metadata": document.metadata,
    }


def build_units(document: Document, config: EcoConfig) -> list[TextUnit]:
    units = [TextUnit(scope="document", scope_id=document.id, paragraphs=document.paragraphs, text=document.text)]
    if config.report.include_section_results:
        for section in document.sections:
            units.append(
                TextUnit(
                    scope="section",
                    scope_id=section.id,
                    paragraphs=section.paragraphs,
                    text=section.text,
                )
            )
    if config.report.include_paragraph_results:
        for section in document.sections:
            for paragraph in section.paragraphs:
                units.append(
                    TextUnit(
                        scope="paragraph",
                        scope_id=paragraph.id,
                        paragraphs=(paragraph,),
                        text=paragraph.text,
                    )
                )
    return units


def _metric_excluded(metric_id: str, patterns: tuple[str, ...]) -> bool:
    return any(fnmatch.fnmatch(metric_id, pattern) for pattern in patterns)


def analyze_document(document: Document, config: EcoConfig) -> tuple[DocumentAnalysis, list[str]]:
    units = build_units(document, config)
    all_metrics: list[MetricResult] = []
    warnings: list[str] = []
    for analyzer_name in config.analysis.enabled_analyzers:
        analyzer = ANALYZER_CLASSES[analyzer_name]()
        output: AnalyzerOutput = analyzer.analyze(document, config, units)
        warnings.extend(output.warnings)
        for result in output.metrics:
            if not _metric_excluded(result.metric_id, config.analysis.excluded_metrics):
                all_metrics.append(result)

    by_scope: dict[tuple[str, str], list[MetricResult]] = {}
    for result in all_metrics:
        by_scope.setdefault((result.scope, result.scope_id), []).append(result)

    section_analyses: list[SectionAnalysis] = []
    for section in document.sections:
        paragraph_analyses: list[ParagraphAnalysis] = []
        if config.report.include_paragraph_results:
            for paragraph in section.paragraphs:
                paragraph_analyses.append(
                    ParagraphAnalysis(
                        id=paragraph.id,
                        order=paragraph.order,
                        metrics=by_scope.get(("paragraph", paragraph.id), []),
                    )
                )
        section_analyses.append(
            SectionAnalysis(
                id=section.id,
                heading=section.heading,
                order=section.order,
                paragraph_count=len(section.paragraphs),
                metrics=by_scope.get(("section", section.id), []),
                paragraphs=paragraph_analyses,
            )
        )

    analysis = DocumentAnalysis(
        document=_document_summary(document),
        metrics=by_scope.get(("document", document.id), []),
        sections=section_analyses,
    )
    return analysis, warnings
