"""Correlation, pairwise ranking, calibration, and error metrics."""

from __future__ import annotations

import math
from typing import Iterable, Sequence


def _ranks(values: Sequence[float]) -> list[float]:
    indexed = sorted(enumerate(values), key=lambda item: item[1])
    ranks = [0.0] * len(values)
    position = 0
    while position < len(indexed):
        end = position + 1
        while end < len(indexed) and indexed[end][1] == indexed[position][1]:
            end += 1
        average_rank = (position + 1 + end) / 2.0
        for offset in range(position, end):
            ranks[indexed[offset][0]] = average_rank
        position = end
    return ranks


def pearson_correlation(x: Sequence[float], y: Sequence[float]) -> float | None:
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    if len(x) < 2:
        return None
    mean_x = sum(x) / len(x)
    mean_y = sum(y) / len(y)
    covariance = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y))
    variance_x = sum((a - mean_x) ** 2 for a in x)
    variance_y = sum((b - mean_y) ** 2 for b in y)
    if variance_x == 0 or variance_y == 0:
        return None
    return covariance / math.sqrt(variance_x * variance_y)


def spearman_rank_correlation(x: Sequence[float], y: Sequence[float]) -> float | None:
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    if len(x) < 2:
        return None
    return pearson_correlation(_ranks(x), _ranks(y))


def pairwise_ranking_accuracy(
    pairs: Iterable[tuple[float, float, str]],
    *,
    higher_is_better: bool = True,
) -> dict[str, float | int | None]:
    """Compute pairwise accuracy.

    Each pair is (score_a, score_b, preferred) where preferred is "a", "b", or
    "tie". Returns n, correct count, and accuracy (None for empty input).
    """
    total = 0
    correct = 0
    for score_a, score_b, preferred in pairs:
        if preferred not in {"a", "b", "tie"}:
            raise ValueError(f"invalid preferred label: {preferred!r}")
        if score_a == score_b:
            predicted = "tie"
        elif (score_a > score_b) == higher_is_better:
            predicted = "a"
        else:
            predicted = "b"
        total += 1
        if predicted == preferred:
            correct += 1
    return {"n": total, "correct": correct, "accuracy": (correct / total) if total else None}


def binned_calibration(
    confidences: Sequence[float],
    correct: Sequence[bool],
    *,
    n_bins: int = 10,
) -> list[dict[str, float | int]]:
    if len(confidences) != len(correct):
        raise ValueError("confidences and correct must have the same length")
    if n_bins <= 0:
        raise ValueError("n_bins must be positive")
    bins: list[list[tuple[float, bool]]] = [[] for _ in range(n_bins)]
    for confidence, outcome in zip(confidences, correct):
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("confidences must be in [0, 1]")
        index = min(int(confidence * n_bins), n_bins - 1)
        bins[index].append((float(confidence), bool(outcome)))
    result: list[dict[str, float | int]] = []
    for index, entries in enumerate(bins):
        if not entries:
            continue
        mean_confidence = sum(item[0] for item in entries) / len(entries)
        accuracy = sum(1 for item in entries if item[1]) / len(entries)
        result.append(
            {
                "bin_lower": index / n_bins,
                "bin_upper": (index + 1) / n_bins,
                "count": len(entries),
                "mean_confidence": mean_confidence,
                "accuracy": accuracy,
                "gap": abs(mean_confidence - accuracy),
            }
        )
    return result


def expected_calibration_error(
    confidences: Sequence[float],
    correct: Sequence[bool],
    *,
    n_bins: int = 10,
) -> float | None:
    if not confidences:
        return None
    bins = binned_calibration(confidences, correct, n_bins=n_bins)
    total = sum(int(item["count"]) for item in bins)
    return sum(int(item["count"]) * float(item["gap"]) for item in bins) / total if total else None


def mean_absolute_error(predictions: Sequence[float], labels: Sequence[float]) -> float | None:
    if len(predictions) != len(labels):
        raise ValueError("predictions and labels must have the same length")
    if not predictions:
        return None
    return sum(abs(a - b) for a, b in zip(predictions, labels)) / len(predictions)
