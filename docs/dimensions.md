# ECO evaluation dimensions and constructs

This document records the Phase 0 research specification. Every deterministic
metric in ECO maps to one of the measurement constructs below; interpretive
dimensions remain explicitly separate from deterministic measurements.

## Measurement constructs implemented in v0.1

| Construct | What it measures | Example metrics | Known limitations |
|---|---|---|---|
| `text_length_and_rhythm` | Sentence length, spread, and distribution shape | `sentence.length.mean`, `sentence.length.percentiles`, `sentence.length.histogram` | Rule-based sentence segmentation is convention- and language-dependent. Long or short sentences are not inherently good. |
| `paragraph_structure` | Paragraphing, pacing density, and dialogue/narration formatting | `paragraph.word_count.mean`, `paragraph.dialogue_tagged_ratio`, `dialogue.character_ratio` | Strongly affected by edition, genre, typography, and quote conventions. |
| `lexical_variety` | Vocabulary size and diversity, with length-sensitive caveats | `lexical.type_token_ratio`, `lexical.mattr`, `lexical.mtld`, `lexical.hapax_ratio` | Tokenization, morphology, text length, and window/threshold choices affect values. |
| `repetition` | Recurring content words, n-grams, and local echoes | `repetition.top_ngrams`, `repetition.local_content_token_ratio` | Repetition may be rhetorical, thematic, or a character voice; it is not automatically an error. Stopword coverage is language-specific. |
| `readability` | Approximate reading difficulty for English prose | `readability.flesch_reading_ease`, `readability.flesch_kincaid_grade` | Formulas are language-specific and use a heuristic syllable counter. Readability is not literary quality. |
| `syntactic_variety` | Coarse syntax and punctuation diagnostics | `syntax.clause_marker_rate`, `syntax.passive_sentence_ratio`, `syntax.sentence_opener_diversity` | v0.1 has no morphosyntactic parser; these are conservative English heuristics and must be treated as review prompts. |

## Interpretive dimensions (reserved for the ECO Critic, not deterministic scores)

The following dimensions are defined here so future rubrics do not drift, but
v0.1 does **not** assign automated scores to them.

| Dimension | Operational definition | Observable evidence | Limitations / confounders | Target type |
|---|---|---|---|---|
| Clarity | Ease with which an attentive reader can follow referents, claims, and scene logic. | Ambiguous pronouns, missing antecedents, unexplained terms, convoluted syntax. | Genre expectations, reader background, deliberate ambiguity. | Human/interpretive judgement |
| Readability | Reading effort associated with length, vocabulary, and sentence structure. | Deterministic readability proxies plus supported human reading ratings. | Language and formula validity, sample length, genre. | Text property + human judgement |
| Rhythm | Perceived pacing and variation of sentence/paragraph cadence. | Sentence-length distribution, paragraph pacing, punctuation; human pairwise cadence judgements. | Descriptive variation is not quality; free verse/dialogue conventions vary. | Text property + interpretive judgement |
| Lexical variety | Range and aptness of word choice. | Type/token measures, MATTR, MTLD, hapax rate; human judgements of diction. | Length confounds deterministic measures; unusual words can be pretentious or apt. | Text property + interpretive judgement |
| Syntactic variety | Range and effectiveness of sentence constructions. | Heuristic clauses/POS proxies where supported; human judgements. | Parser coverage, language, genre; complexity is not inherently good. | Text property + interpretive judgement |
| Repetition | Recurrence of words, phrases, or structures and whether it serves a purpose. | Repeated n-grams/content words/local echoes with evidence; human context review. | Refrains, motifs, dialogue tics, and deliberate anaphora are legitimate. | Text property + interpretive judgement |
| Narrative continuity | Coherence of time, place, action, and causal links across a text. | Entity/temporal tracking candidates with spans; human continuity review. | Requires context beyond short passages; ambiguous ellipses may be intentional. | Narrative analysis + human judgement |
| Character consistency | Stability and credible development of character attributes, knowledge, and voice. | Attributed mentions, attributes, relationships with confidence/evidence; human review. | Unreliable narrators, disguise, and intentional contradiction. | Narrative analysis + human judgement |
| Originality | Degree to which a passage offers fresh imagery, structure, or insight relative to conventions or reference texts. | Pairwise human preferences, critic rationales/evidence, similarity diagnostics. | Novelty is not quality; genre constraints matter; similarity tools can mislead. | Interpretive judgement |
| Emotional effect | Intended or observed affective response in a reader. | Reader ratings, structured critic rationales with evidence, calibration studies. | Highly reader-dependent; cannot be reduced to lexical sentiment. | Human/interpretive judgement |
| Thematic depth | Degree to which themes are developed through concrete detail and implication rather than assertion. | Human rubric judgements with quoted evidence; critic rationales. | Requires context and cultural knowledge; over-explanation can masquerade as depth. | Interpretive judgement |

## Separation rules

1. Deterministic measurements never receive a composite literary-quality score.
2. Interpretive scores require rubric version, rationale, evidence spans,
   evaluator identity/model metadata, confidence, and an abstention option.
3. Reader ratings and popularity signals (for example Goodreads) are reception
   data, not direct labels of literary quality.
4. Any metric or evaluator retained in a release must be validated against
   independent human judgements with grouped splits and reported baselines.
