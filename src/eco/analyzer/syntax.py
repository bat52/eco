"""Conservative syntax diagnostics without a morphosyntactic parser."""

from __future__ import annotations

import re

from ..config import EcoConfig
from ..models.document import Document
from ..text.language import is_english
from ..text.segment import split_sentences, tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, iter_paragraph_sentences, metric, sentence_evidence

_SUBORDINATE_MARKERS = {
    "although", "though", "because", "since", "unless", "until", "while", "whereas",
    "if", "when", "whenever", "where", "wherever", "before", "after", "as", "that",
    "which", "who", "whom", "whose",
}
_COORDINATE_MARKERS = {"and", "but", "or", "nor", "for", "yet", "so"}
_CLAUSE_MARKERS = _SUBORDINATE_MARKERS | _COORDINATE_MARKERS
_ADVERB_EXCEPTIONS = {
    "only", "early", "family", "friendly", "lonely", "likely", "ugly", "silly",
    "reply", "supply", "apply", "rely", "ally", "bully", "holy", "italy", "july",
}
_PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being|get|got|gets|gotten)\b"
    r"(?:\s+[a-z]+ly)?\s+[a-z]+(?:ed|en)\b",
    re.IGNORECASE,
)


class SyntaxAnalyzer(BaseAnalyzer):
    name = "syntax"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        if not is_english(document.language):
            output.warnings.append(
                f"syntax metrics skipped: keyword and suffix heuristics are English-only (language {document.language!r})"
            )
            return output

        for unit in units:
            tokens = [tok.key for paragraph in unit.paragraphs for tok in tokenize(paragraph.text)]
            token_count = len(tokens)
            sentences = list(iter_paragraph_sentences(unit))
            sentence_count = len(sentences)
            heuristic_warning = ["heuristic syntax diagnostic, not parser-accurate; treat as a review prompt"]

            def rate_per_100(count: int) -> float | None:
                return round(count / token_count * 100.0, 4) if token_count else None

            clause_count = sum(1 for token in tokens if token in _CLAUSE_MARKERS)
            subordinate_count = sum(1 for token in tokens if token in _SUBORDINATE_MARKERS)
            output.metrics.append(
                metric("syntax.clause_marker_rate", unit, rate_per_100(clause_count), token_count, warnings=heuristic_warning)
            )
            output.metrics.append(
                metric(
                    "syntax.subordinate_marker_rate",
                    unit,
                    rate_per_100(subordinate_count),
                    token_count,
                    warnings=heuristic_warning,
                )
            )

            if sentence_count == 0:
                empty_warning = heuristic_warning + ["no sentences; ratio is undefined"]
                for metric_id in (
                    "syntax.passive_sentence_ratio",
                    "syntax.sentence_opener_diversity",
                    "syntax.question_sentence_ratio",
                    "syntax.exclamation_sentence_ratio",
                    "syntax.comma_per_sentence",
                ):
                    output.metrics.append(metric(metric_id, unit, None, 0, warnings=empty_warning))
            else:
                passive_count = 0
                passive_evidence = []
                opener_keys: list[str] = []
                question_count = 0
                exclamation_count = 0
                for paragraph, span in sentences:
                    if _PASSIVE_RE.search(span.text):
                        passive_count += 1
                        if len(passive_evidence) < 5:
                            passive_evidence.append(sentence_evidence(paragraph, span))
                    sentence_tokens = tokenize(span.text)
                    if sentence_tokens:
                        opener_keys.append(sentence_tokens[0].key)
                    if "?" in span.text:
                        question_count += 1
                    if "!" in span.text:
                        exclamation_count += 1
                output.metrics.append(
                    metric(
                        "syntax.passive_sentence_ratio",
                        unit,
                        round(passive_count / sentence_count, 4),
                        sentence_count,
                        warnings=heuristic_warning,
                        evidence=passive_evidence,
                    )
                )
                output.metrics.append(
                    metric(
                        "syntax.sentence_opener_diversity",
                        unit,
                        round(len(set(opener_keys)) / sentence_count, 4),
                        sentence_count,
                        warnings=heuristic_warning,
                    )
                )
                output.metrics.append(
                    metric(
                        "syntax.question_sentence_ratio",
                        unit,
                        round(question_count / sentence_count, 4),
                        sentence_count,
                        warnings=heuristic_warning,
                    )
                )
                output.metrics.append(
                    metric(
                        "syntax.exclamation_sentence_ratio",
                        unit,
                        round(exclamation_count / sentence_count, 4),
                        sentence_count,
                        warnings=heuristic_warning,
                    )
                )
                output.metrics.append(
                    metric(
                        "syntax.comma_per_sentence",
                        unit,
                        round(unit.text.count(",") / sentence_count, 4),
                        sentence_count,
                        warnings=heuristic_warning,
                    )
                )

            adverbs = [
                token
                for token in tokens
                if len(token) > 4 and token.endswith("ly") and token not in _ADVERB_EXCEPTIONS
            ]
            output.metrics.append(
                metric(
                    "syntax.adverb_rate",
                    unit,
                    rate_per_100(len(adverbs)),
                    token_count,
                    warnings=heuristic_warning,
                )
            )
        return output
