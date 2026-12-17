"""Repetition diagnostics: content words, n-grams, and local recurrence."""

from __future__ import annotations

from collections import Counter

from ..config import EcoConfig
from ..models.document import Document
from ..text.language import stopwords_for
from ..text.segment import tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, metric, token_evidence


def _is_content_token(key: str, stopwords: set[str]) -> bool:
    return any(ch.isalpha() for ch in key) and key not in stopwords


class RepetitionAnalyzer(BaseAnalyzer):
    name = "repetition"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        stopwords = stopwords_for(document.language)

        for unit in units:
            paragraph_by_id = {p.id: p for p in unit.paragraphs}
            labeled_tokens: list[tuple[str, str, int, int]] = []
            for paragraph in unit.paragraphs:
                for token in tokenize(paragraph.text):
                    labeled_tokens.append((token.key, paragraph.id, token.start, token.end))
            content_tokens = [item for item in labeled_tokens if _is_content_token(item[0], stopwords)]
            content_counts = Counter(item[0] for item in content_tokens)
            warnings = ["repetition may be rhetorical or thematic; review evidence before editing"]
            if len(content_tokens) < 20:
                warnings.append("very short text; repetition diagnostics are unstable")

            repeated_types = sorted(
                ((word, count) for word, count in content_counts.items() if count >= 2),
                key=lambda pair: (-pair[1], pair[0]),
            )
            output.metrics.append(
                metric(
                    "repetition.repeated_content_word_types",
                    unit,
                    len(repeated_types),
                    len(content_tokens),
                    warnings=warnings,
                )
            )
            top_words = repeated_types[: config.lexical.top_content_words]
            word_values: list[dict[str, object]] = []
            word_evidence = []
            first_positions: dict[str, tuple[str, int, int]] = {}
            for key, paragraph_id, start, end in labeled_tokens:
                first_positions.setdefault(key, (paragraph_id, start, end))
            for word, count in top_words:
                word_values.append({"word": word, "count": count})
                if len(word_evidence) < config.repetition.max_examples:
                    paragraph_id, start, end = first_positions[word]
                    word_evidence.append(token_evidence(paragraph_by_id[paragraph_id], start, end))
            output.metrics.append(
                metric(
                    "repetition.top_content_words",
                    unit,
                    word_values,
                    len(content_tokens),
                    warnings=warnings,
                    evidence=word_evidence,
                )
            )

            ngram_counts: Counter[tuple[str, ...]] = Counter()
            ngram_first: dict[tuple[str, ...], tuple[str, int, int]] = {}
            for paragraph in unit.paragraphs:
                tokens = tokenize(paragraph.text)
                keys = [tok.key for tok in tokens]
                for n in range(config.repetition.ngram_min, config.repetition.ngram_max + 1):
                    for index in range(0, max(0, len(keys) - n + 1)):
                        ngram = tuple(keys[index : index + n])
                        if not any(_is_content_token(token, stopwords) for token in ngram):
                            continue
                        ngram_counts[ngram] += 1
                        ngram_first.setdefault(
                            ngram,
                            (paragraph.id, tokens[index].start, tokens[index + n - 1].end),
                        )
            qualifying = [
                (ngram, count)
                for ngram, count in ngram_counts.items()
                if count >= config.repetition.ngram_min_count
            ]
            qualifying.sort(key=lambda item: (-item[1], -len(item[0]), item[0]))
            output.metrics.append(
                metric(
                    "repetition.repeated_ngram_types",
                    unit,
                    len(qualifying),
                    len(labeled_tokens),
                    warnings=warnings,
                )
            )
            top_ngrams = qualifying[: config.repetition.max_examples]
            ngram_values = []
            ngram_evidence = []
            for ngram, count in top_ngrams:
                ngram_values.append({"ngram": " ".join(ngram), "count": count, "n": len(ngram)})
                paragraph_id, start, end = ngram_first[ngram]
                ngram_evidence.append(token_evidence(paragraph_by_id[paragraph_id], start, end))
            output.metrics.append(
                metric(
                    "repetition.top_ngrams",
                    unit,
                    ngram_values,
                    len(labeled_tokens),
                    warnings=warnings,
                    evidence=ngram_evidence,
                )
            )

            last_position: dict[str, int] = {}
            local_repeats = 0
            for position, (key, _, _, _) in enumerate(labeled_tokens):
                if not _is_content_token(key, stopwords):
                    continue
                previous = last_position.get(key)
                if previous is not None and position - previous <= config.repetition.window_tokens:
                    local_repeats += 1
                last_position[key] = position
            local_ratio = (
                round(local_repeats / len(content_tokens), 4) if content_tokens else None
            )
            output.metrics.append(
                metric(
                    "repetition.local_content_token_ratio",
                    unit,
                    local_ratio,
                    len(content_tokens),
                    warnings=warnings,
                )
            )
        return output
