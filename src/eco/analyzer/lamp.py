"""LAMP-inspired editorial screening diagnostics.

The implementation is deliberately conservative and dependency-free. It produces
candidate flags with evidence; it does not decide that a passage is defective.
"""

from __future__ import annotations

import re
from collections import Counter

from ..config import EcoConfig
from ..models.document import Document
from ..text.segment import split_sentences, tokenize
from .base import AnalyzerOutput, BaseAnalyzer, TextUnit, metric, sentence_evidence, token_evidence

_CLICHES = (
    "at the end of the day", "needless to say", "in this day and age",
    "when all is said and done", "only time will tell", "a blessing in disguise",
    "avoid like the plague", "every cloud has a silver lining", "last but not least",
    "think outside the box", "the calm before the storm", "the tip of the iceberg",
    "beyond the shadow of a doubt", "all things considered", "it goes without saying",
)
_VAGUE = {"thing", "things", "something", "stuff", "nice", "interesting", "good", "bad",
          "very", "really", "quite", "somehow", "somewhat", "various", "many", "several"}
_AWKWARD = (
    "despite of", "the reason is because", "could of", "would of", "should of",
    "discuss about", "in the other hand", "more better", "most unique",
)
_INTENSIFIERS = {"very", "really", "extremely", "incredibly", "absolutely", "utterly", "quite"}
_COMMON_ADJECTIVES = {"beautiful", "dark", "bright", "cold", "warm", "strange", "terrible",
                      "wonderful", "small", "large", "old", "new", "great", "little", "huge"}
_PAST_CUES = {"was", "were", "had", "did", "went", "said", "thought", "looked", "seemed",
              "walked", "turned", "asked", "replied", "felt", "knew", "saw", "made"}
_PRESENT_CUES = {"is", "are", "has", "does", "goes", "says", "thinks", "looks", "seems",
                 "walks", "turns", "asks", "replies", "feels", "knows", "sees", "makes"}


def _phrase_matches(text: str, phrases: tuple[str, ...]) -> bool:
    lowered = text.casefold()
    return any(re.search(r"(?<!\\w)" + re.escape(p) + r"(?!\\w)", lowered) for p in phrases)


def _content_set(text: str) -> set[str]:
    stop = {"the", "a", "an", "and", "or", "but", "if", "of", "to", "in", "on", "at",
            "for", "from", "with", "by", "as", "is", "are", "was", "were", "be", "been",
            "it", "this", "that", "he", "she", "they", "we", "you", "i"}
    return {t.key for t in tokenize(text) if t.key not in stop and len(t.key) > 2}


def _modifier_cluster(tokens: list[str]) -> bool:
    # A lightweight screening heuristic, intentionally not presented as POS tagging.
    modifier_like = 0
    intensifiers = 0
    for word in tokens:
        if word in _INTENSIFIERS:
            intensifiers += 1
        if word.endswith(("ly", "ous", "ful", "ive", "less", "able", "ible", "al")) or word in _COMMON_ADJECTIVES:
            modifier_like += 1
        else:
            modifier_like = 0
        if modifier_like >= 3 or (intensifiers >= 2 and modifier_like >= 1):
            return True
    return False


class LampAnalyzer(BaseAnalyzer):
    name = "lamp"

    def analyze(self, document: Document, config: EcoConfig, units: list[TextUnit]) -> AnalyzerOutput:
        output = AnalyzerOutput()
        if document.language.casefold().split("-")[0] != "en":
            output.warnings.append("LAMP screening currently supports English only; lamp metrics skipped")
            return output

        for unit in units:
            candidates: dict[str, list] = {
                "lamp.cliche_candidates": [],
                "lamp.redundancy_candidates": [],
                "lamp.purple_prose_candidates": [],
                "lamp.sentence_structure_candidates": [],
                "lamp.vagueness_candidates": [],
                "lamp.awkward_phrasing_candidates": [],
                "lamp.tense_shift_candidates": [],
            }
            total_sentences = 0
            total_paragraphs = 0
            for paragraph in unit.paragraphs:
                spans = split_sentences(paragraph.text)
                total_sentences += len(spans)
                total_paragraphs += 1
                previous_content: set[str] | None = None
                previous_span = None
                for span in spans:
                    text = span.text
                    words = tokenize(text)
                    keys = [t.key for t in words]
                    lower = text.casefold()
                    if _phrase_matches(text, _CLICHES):
                        candidates["lamp.cliche_candidates"].append(sentence_evidence(paragraph, span))
                    if _phrase_matches(text, _AWKWARD):
                        candidates["lamp.awkward_phrasing_candidates"].append(sentence_evidence(paragraph, span))
                    if any(re.search(r"(?<!\\w)" + re.escape(w) + r"(?!\\w)", lower) for w in _VAGUE):
                        candidates["lamp.vagueness_candidates"].append(sentence_evidence(paragraph, span))
                    if _modifier_cluster(keys):
                        candidates["lamp.purple_prose_candidates"].append(sentence_evidence(paragraph, span))
                    if len(words) > 40:
                        candidates["lamp.sentence_structure_candidates"].append(sentence_evidence(paragraph, span))
                    current_content = _content_set(text)
                    if previous_content and len(current_content) >= 5:
                        union = previous_content | current_content
                        overlap = len(previous_content & current_content) / len(union) if union else 0.0
                        if overlap >= 0.72:
                            candidates["lamp.redundancy_candidates"].append(
                                sentence_evidence(paragraph, previous_span) if previous_span else sentence_evidence(paragraph, span)
                            )
                    previous_content, previous_span = current_content, span

                paragraph_tokens = [t.key for t in tokenize(paragraph.text)]
                past = sum(t in _PAST_CUES for t in paragraph_tokens)
                present = sum(t in _PRESENT_CUES for t in paragraph_tokens)
                if past >= 1 and present >= 1 and past + present >= 3:
                    # Evidence is attached to the paragraph, with the paragraph text as excerpt.
                    candidates["lamp.tense_shift_candidates"].append(
                        token_evidence(paragraph, 0, len(paragraph.text))
                    )

            sample_sizes = {
                "lamp.cliche_candidates": total_sentences,
                "lamp.redundancy_candidates": total_sentences,
                "lamp.purple_prose_candidates": total_sentences,
                "lamp.sentence_structure_candidates": total_sentences,
                "lamp.vagueness_candidates": total_sentences,
                "lamp.awkward_phrasing_candidates": total_sentences,
                "lamp.tense_shift_candidates": total_paragraphs,
            }
            for metric_id, evidence in candidates.items():
                output.metrics.append(
                    metric(
                        metric_id,
                        unit,
                        {"count": len(evidence), "examples": [item.excerpt for item in evidence[:5]]},
                        sample_sizes[metric_id],
                        warnings=["heuristic candidate flags only; inspect context before editing"],
                        evidence=evidence[:10],
                    )
                )
        return output
