"""Language-appropriate readability measures with explicit caveats."""

from __future__ import annotations

import math
import re

from ..config import EcoConfig
from ..models.document import Document
from ..text.language import is_english
from ..text.segment import split_sentences, tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, metric

_LETTER_RE = re.compile(r"[A-Za-z]+")


def count_syllables(word: str) -> int:
    """Heuristic English syllable counter; documented as approximate."""
    letters = "".join(ch for ch in word.lower() if "a" <= ch <= "z")
    if not letters:
        return 0
    if len(letters) <= 3:
        return 1
    vowels = set("aeiouy")
    count = 0
    previous_vowel = False
    for char in letters:
        is_vowel = char in vowels
        if is_vowel and not previous_vowel:
            count += 1
        previous_vowel = is_vowel
    if letters.endswith("e") and not letters.endswith(("le", "ee")) and count > 1:
        count -= 1
    if count == 0:
        count = 1
    return count


class ReadabilityAnalyzer(BaseAnalyzer):
    name = "readability"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        if not is_english(document.language):
            output.warnings.append(
                f"readability metrics skipped: language {document.language!r} is not supported in ECO v0.1"
            )
            return output

        for unit in units:
            words: list[str] = []
            for paragraph in unit.paragraphs:
                for token in tokenize(paragraph.text):
                    if _LETTER_RE.search(token.text):
                        words.append(token.text)
            word_count = len(words)
            sentence_count = len(split_sentences(unit.text))
            warnings: list[str] = []
            if word_count == 0:
                warnings.append("no words; readability measures are undefined")
                for formula in config.readability.formulas:
                    output.metrics.append(metric(f"readability.{formula}", unit, None, 0, warnings=warnings))
                continue
            if word_count < config.readability.min_words:
                warnings.append(
                    f"short sample: {word_count} words is below configured min_words={config.readability.min_words}"
                )
            if sentence_count == 0:
                warning = ["no sentences; readability measures are undefined"]
                for formula in config.readability.formulas:
                    output.metrics.append(metric(f"readability.{formula}", unit, None, 0, warnings=warning))
                continue

            syllable_counts = [count_syllables(word) for word in words]
            syllables = sum(syllable_counts)
            letters = sum(1 for char in unit.text if char.isalpha())
            words_per_sentence = word_count / sentence_count
            syllables_per_word = syllables / word_count
            polysyllables = sum(1 for count in syllable_counts if count >= 3)

            values: dict[str, float] = {
                "flesch_reading_ease": 206.835 - 1.015 * words_per_sentence - 84.6 * syllables_per_word,
                "flesch_kincaid_grade": 0.39 * words_per_sentence + 11.8 * syllables_per_word - 15.59,
                "coleman_liau_index": 0.0588 * (letters / word_count * 100.0)
                - 0.296 * (sentence_count / word_count * 100.0)
                - 15.8,
                "automated_readability_index": 4.71 * (letters / word_count)
                + 0.5 * words_per_sentence
                - 21.43,
                "smog_index": 1.0430 * math.sqrt(polysyllables * (30.0 / sentence_count)) + 3.1291,
            }
            for formula in config.readability.formulas:
                formula_warnings = list(warnings)
                if formula == "smog_index" and sentence_count < 30:
                    formula_warnings.append(
                        f"SMOG is unreliable with fewer than 30 sentences (found {sentence_count})"
                    )
                output.metrics.append(
                    metric(
                        f"readability.{formula}",
                        unit,
                        round(values[formula], 4),
                        word_count if formula != "smog_index" else sentence_count,
                        warnings=formula_warnings,
                    )
                )
        return output
