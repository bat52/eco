"""Sentence-length and rhythm measurements."""

from __future__ import annotations

import statistics

from ..config import EcoConfig
from ..models.document import Document
from ..text.segment import split_sentences, tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, metric

_HISTOGRAM_BINS = ((0, 5, "0-5"), (6, 10, "6-10"), (11, 15, "11-15"), (16, 20, "16-20"),
                   (21, 25, "21-25"), (26, 30, "26-30"), (31, 40, "31-40"), (41, None, "41+"))


def percentile(values: list[float], p: float) -> float:
    if not values:
        raise ValueError("percentile requires at least one value")
    ordered = sorted(values)
    if len(ordered) == 1:
        return float(ordered[0])
    rank = (len(ordered) - 1) * (p / 100.0)
    lower = int(rank)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = rank - lower
    return float(ordered[lower] + (ordered[upper] - ordered[lower]) * fraction)


def sentence_histogram(lengths: list[int]) -> dict[str, int]:
    histogram = {label: 0 for _, _, label in _HISTOGRAM_BINS}
    for length in lengths:
        for low, high, label in _HISTOGRAM_BINS:
            if length >= low and (high is None or length <= high):
                histogram[label] += 1
                break
    return histogram


class SentenceAnalyzer(BaseAnalyzer):
    name = "sentence"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        for unit in units:
            lengths: list[int] = []
            for paragraph in unit.paragraphs:
                for span in split_sentences(paragraph.text):
                    lengths.append(len(tokenize(span.text)))
            count = len(lengths)
            output.metrics.append(metric("sentence.count", unit, count, count, warnings=[]))
            if not lengths:
                empty_warning = ["no sentences detected; sentence statistics are undefined"]
                for metric_id in (
                    "sentence.length.mean",
                    "sentence.length.median",
                    "sentence.length.stdev",
                ):
                    output.metrics.append(metric(metric_id, unit, None, 0, warnings=empty_warning))
                output.metrics.append(metric("sentence.length.percentiles", unit, {}, 0, warnings=empty_warning))
                output.metrics.append(metric("sentence.length.histogram", unit, {}, 0, warnings=empty_warning))
                output.metrics.append(metric("sentence.length.cv", unit, None, 0, warnings=empty_warning))
                continue

            mean = statistics.fmean(lengths)
            median = statistics.median(lengths)
            stdev = statistics.pstdev(lengths)
            cv = (stdev / mean) if mean > 0 else None
            short_warning = ["fewer than 2 sentences; variability is unstable"] if count < 2 else []
            output.metrics.append(metric("sentence.length.mean", unit, round(mean, 4), count))
            output.metrics.append(metric("sentence.length.median", unit, round(float(median), 4), count))
            output.metrics.append(metric("sentence.length.stdev", unit, round(stdev, 4), count, warnings=short_warning))
            output.metrics.append(
                metric(
                    "sentence.length.percentiles",
                    unit,
                    {name: round(percentile(lengths, p), 4) for name, p in (("p10", 10), ("p25", 25), ("p75", 75), ("p90", 90))},
                    count,
                    warnings=short_warning,
                )
            )
            output.metrics.append(metric("sentence.length.histogram", unit, sentence_histogram(lengths), count))
            output.metrics.append(metric("sentence.length.cv", unit, None if cv is None else round(cv, 4), count, warnings=short_warning))
        return output
