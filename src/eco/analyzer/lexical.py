"""Lexical diversity measurements, including length-sensitive alternatives."""

from __future__ import annotations

from collections import Counter

from ..config import EcoConfig
from ..models.document import Document
from ..text.segment import tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, metric


def moving_average_ttr(tokens: list[str], window: int) -> tuple[float | None, list[str]]:
    if not tokens:
        return None, ["no tokens; MATTR is undefined"]
    warnings: list[str] = []
    if len(tokens) < window:
        warnings.append(f"text has fewer than {window} tokens; MATTR falls back to full-text TTR")
        return round(len(set(tokens)) / len(tokens), 4), warnings
    counts: Counter[str] = Counter()
    distinct = 0
    total = 0.0
    for index, token in enumerate(tokens):
        if counts[token] == 0:
            distinct += 1
        counts[token] += 1
        if index >= window:
            old = tokens[index - window]
            counts[old] -= 1
            if counts[old] == 0:
                distinct -= 1
        if index >= window - 1:
            total += distinct / window
    windows = len(tokens) - window + 1
    return round(total / windows, 4), warnings


def _mtld_pass(tokens: list[str], threshold: float) -> float:
    if not tokens:
        return 0.0
    factors = 0.0
    seen: set[str] = set()
    segment_length = 0
    for token in tokens:
        segment_length += 1
        seen.add(token)
        ttr = len(seen) / segment_length
        if ttr <= threshold:
            factors += 1.0
            seen.clear()
            segment_length = 0
    if segment_length > 0:
        ttr = len(seen) / segment_length
        factors += (1.0 - ttr) / (1.0 - threshold)
    if factors <= 0:
        return float(len(tokens))
    return len(tokens) / factors


def measure_mtld(tokens: list[str], threshold: float = 0.72) -> float | None:
    if not tokens:
        return None
    forward = _mtld_pass(tokens, threshold)
    backward = _mtld_pass(list(reversed(tokens)), threshold)
    return round((forward + backward) / 2.0, 4)


class LexicalAnalyzer(BaseAnalyzer):
    name = "lexical"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        for unit in units:
            tokens = [tok.key for p in unit.paragraphs for tok in tokenize(p.text)]
            token_count = len(tokens)
            counts = Counter(tokens)
            type_count = len(counts)
            output.metrics.append(metric("lexical.token_count", unit, token_count, token_count))
            output.metrics.append(metric("lexical.type_count", unit, type_count, type_count))
            if not tokens:
                warning = ["no tokens; lexical diversity is undefined"]
                output.metrics.append(metric("lexical.type_token_ratio", unit, None, 0, warnings=warning))
                output.metrics.append(metric("lexical.mattr", unit, None, 0, warnings=warning))
                output.metrics.append(metric("lexical.mtld", unit, None, 0, warnings=warning))
                output.metrics.append(metric("lexical.hapax_ratio", unit, None, 0, warnings=warning))
                continue

            ttr_warning = ["TTR is length-sensitive; compare texts of similar length"] if token_count < 100 else []
            output.metrics.append(
                metric(
                    "lexical.type_token_ratio",
                    unit,
                    round(type_count / token_count, 4),
                    token_count,
                    warnings=ttr_warning,
                )
            )
            mattr_value, mattr_warnings = moving_average_ttr(tokens, config.lexical.mattr_window)
            output.metrics.append(metric("lexical.mattr", unit, mattr_value, token_count, warnings=mattr_warnings))

            mtld_warnings = ["MTLD is unstable on short texts"] if token_count < 50 else []
            output.metrics.append(
                metric(
                    "lexical.mtld",
                    unit,
                    measure_mtld(tokens, config.lexical.mtld_threshold),
                    token_count,
                    warnings=mtld_warnings,
                )
            )
            hapax = sum(1 for count in counts.values() if count == 1)
            output.metrics.append(
                metric(
                    "lexical.hapax_ratio",
                    unit,
                    round(hapax / token_count, 4),
                    token_count,
                    warnings=ttr_warning,
                )
            )
        return output
