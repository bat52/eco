"""Paragraph and dialogue structure measurements."""

from __future__ import annotations

import statistics

from ..config import EcoConfig
from ..models.document import Document
from ..text.segment import dialogue_character_ratio, is_dialogue_paragraph, split_sentences, tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, metric


class ParagraphAnalyzer(BaseAnalyzer):
    name = "paragraph"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        for unit in units:
            paragraphs = [p for p in unit.paragraphs if p.text.strip()]
            paragraph_count = len(paragraphs)
            output.metrics.append(metric("paragraph.count", unit, paragraph_count, paragraph_count))
            if not paragraphs:
                warning = ["no paragraphs detected; paragraph statistics are undefined"]
                output.metrics.append(metric("paragraph.sentence_count.mean", unit, None, 0, warnings=warning))
                output.metrics.append(metric("paragraph.word_count.mean", unit, None, 0, warnings=warning))
                output.metrics.append(metric("paragraph.dialogue_tagged_ratio", unit, None, 0, warnings=warning))
                output.metrics.append(metric("dialogue.character_ratio", unit, None, 0, warnings=warning))
                continue

            sentence_counts = [len(split_sentences(p.text)) for p in paragraphs]
            word_counts = [len(tokenize(p.text)) for p in paragraphs]
            dialogue_count = sum(1 for p in paragraphs if is_dialogue_paragraph(p.text))
            output.metrics.append(
                metric(
                    "paragraph.sentence_count.mean",
                    unit,
                    round(statistics.fmean(sentence_counts), 4),
                    paragraph_count,
                )
            )
            output.metrics.append(
                metric(
                    "paragraph.word_count.mean",
                    unit,
                    round(statistics.fmean(word_counts), 4),
                    paragraph_count,
                )
            )
            output.metrics.append(
                metric(
                    "paragraph.dialogue_tagged_ratio",
                    unit,
                    round(dialogue_count / paragraph_count, 4),
                    paragraph_count,
                )
            )
            output.metrics.append(
                metric(
                    "dialogue.character_ratio",
                    unit,
                    round(dialogue_character_ratio(unit.text), 4),
                    paragraph_count,
                )
            )
        return output
