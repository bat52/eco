# Metric registry and limitations

The machine-readable source of truth is `eco.analyzer.registry` (inspect it with
`eco metrics` or `eco metrics --json`). Every `MetricResult` carries its metric
ID/version, construct, scope, unit, sample size, warnings, and evidence refs.
Definitions below summarize the implementation and its known biases.

## No composite score

ECO v0.1 deliberately does not compute an overall quality score. Reports show
distributions and neutral descriptors; interpretive dimensions are reserved for
the human/LLM rubric workflow.

## Sentence and rhythm metrics

- `sentence.count`, `sentence.length.mean`, `sentence.length.median`,
  `sentence.length.stdev`, `sentence.length.percentiles`,
  `sentence.length.histogram`, `sentence.length.cv`.
- Construct: `text_length_and_rhythm`.
- Procedure: rule-based sentence splitting, Unicode word tokenization, linear
  percentile interpolation, fixed histogram bins.
- Limitations: abbreviations, ellipses, unpunctuated fragments, quote/tag
  conventions, and language-specific punctuation can change segmentation.
  Variation is descriptive, not intrinsically good.

## Paragraph and dialogue structure

- `paragraph.count`, `paragraph.sentence_count.mean`,
  `paragraph.word_count.mean`, `paragraph.dialogue_tagged_ratio`,
  `dialogue.character_ratio`.
- Construct: `paragraph_structure`.
- Limitations: Markdown headings and hard wraps, edition typography, single-quote
  dialogue, and dash dialogue affect counts. These are formatting-sensitive.

## Lexical profile

- `lexical.token_count`, `lexical.type_count`, `lexical.type_token_ratio`,
  `lexical.mattr`, `lexical.mtld`, `lexical.hapax_ratio`.
- Construct: `lexical_variety`.
- Length sensitivity: TTR and hapax ratio are marked length-sensitive; MATTR and
  MTLD are length-controlled alternatives with window/threshold caveats.
- Limitations: tokenization of contractions/hyphenation, morphology (inflections
  counted separately), spelling normalization, and very short texts.

## Repetition

- `repetition.repeated_content_word_types`, `repetition.top_content_words`,
  `repetition.repeated_ngram_types`, `repetition.top_ngrams`,
  `repetition.local_content_token_ratio`.
- Construct: `repetition`.
- Evidence: repeated words/n-grams include first-occurrence paragraph offsets and
  excerpts.
- Limitations: repetition may be rhetorical, thematic, or intentional voice.
  Stopword coverage is English-specific; other languages treat all alphabetic
  tokens as content words in v0.1. N-grams are extracted within paragraphs.

## Readability

- `readability.flesch_reading_ease`, `readability.flesch_kincaid_grade`,
  `readability.coleman_liau_index`, `readability.automated_readability_index`,
  `readability.smog_index`.
- Construct: `readability`.
- Support: English only in v0.1; other declared languages emit a warning and no
  readability metrics.
- Limitations: heuristic syllable counter; formulas are not literary-quality
  measures; short samples and SMOG's 30-sentence convention produce warnings.
  ECO never silently chooses a language or formula; both come from config.

## Syntax diagnostics

- `syntax.clause_marker_rate`, `syntax.subordinate_marker_rate`,
  `syntax.passive_sentence_ratio`, `syntax.adverb_rate`,
  `syntax.sentence_opener_diversity`, `syntax.question_sentence_ratio`,
  `syntax.exclamation_sentence_ratio`, `syntax.comma_per_sentence`.
- Construct: `syntactic_variety`.
- Status: heuristic English diagnostics. POS tagging and dependency parsing are
  not enabled in v0.1; passive and adverb patterns are screening prompts with
  known false positives/negatives. Non-English inputs warn and skip them.


## LAMP-inspired editorial screening

ECO includes a dependency-free first implementation of seven editorial screening
families under the `lamp` analyzer:

- `lamp.cliche_candidates`: matches a small, versioned English phrase lexicon.
- `lamp.redundancy_candidates`: flags adjacent sentences with high content-word
  overlap (a narrow lexical proxy, not semantic paraphrase detection).
- `lamp.purple_prose_candidates`: flags dense modifier/intensifier patterns
  using deliberately crude word-form heuristics.
- `lamp.sentence_structure_candidates`: flags sentences longer than 40 tokens.
- `lamp.vagueness_candidates`: matches a small list of generic or vague terms.
- `lamp.awkward_phrasing_candidates`: matches a short list of non-idiomatic
  English constructions.
- `lamp.tense_shift_candidates`: flags paragraphs containing cues from both a
  small past-tense and present-tense verb list.

Each result contains a candidate count, sample size, example excerpts, and
evidence references. The analyzer is enabled by default for English and skips
unsupported languages with a warning. Disable it with
`analysis.enabled_analyzers` or exclude individual metrics with
`analysis.excluded_metrics = ["lamp.*"]`.

**Research boundary:** this is LAMP-inspired, not a reproduction of the LAMP
research system or its annotation dataset. The categories are operationalized
with transparent local heuristics so the results are reproducible and usable
without a model or GPU. They are screening prompts, not editorial verdicts:
intentional repetition, ornate style, fragments, colloquial dialogue, and
purposeful tense shifts can all be valid. The current implementation does not
perform POS/dependency parsing, semantic redundancy detection, or contextual
grammar correction. Thresholds and lexicons require calibration against human
editor annotations before any quality claims are made.

## Configuration and reproducibility

`eco.toml` declares language, segmentation options, enabled analyzers, excluded
metrics, lexical windows/thresholds, repetition settings, readability formulas,
report scopes, and comparison tolerances. Unknown keys, missing language, and
unknown metric/analyzer names are errors. Manifests record input hashes, config
hash, ECO version, tool resources, dependency versions, and timestamp.
