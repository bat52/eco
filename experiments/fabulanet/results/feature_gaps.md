# Feature gaps and candidate future analyzers

This file compares the documented FabulaNet feature set with ECO v0.1 deterministic
metrics using `feature_crosswalk.csv`. Unresolved FabulaNet columns are listed but
not treated as understood measurements.

## Genuinely comparable minimal set

No feature should be treated as numerically interchangeable without checking the implementation.
The most defensible direct-formula comparisons at document scope are:

- Flesch Reading Ease (`READABILITY_FLESCH_EASE` ↔ `readability.flesch_reading_ease`)
- Flesch-Kincaid Grade (`READABILITY_FLESCH_GRADE` ↔ `readability.flesch_kincaid_grade`)
- Automated Readability Index (`READABILITY_ARI` ↔ `readability.automated_readability_index`)
- SMOG (`READABILITY_SMOG` ↔ `readability.smog_index`)

Recommended minimal pilot comparison set (subject to verified matched works and implementation checks):
the four readability formulas above, plus descriptively related lexical length/MSTTR pairs
(not interchangeable), with paragraph/dialogue/repetition kept as ECO-only constructs.

Directly comparable ECO constructs: readability.automated_readability_index, readability.flesch_kincaid_grade, readability.flesch_reading_ease, readability.smog_index.
Conceptually related but non-equivalent ECO constructs: lexical.mattr, lexical.token_count, sentence.length.mean, syntax.passive_sentence_ratio.

## ECO constructs largely absent from FabulaNet

- Paragraph structure: paragraph count, words/sentences per paragraph, dialogue-tagged paragraph ratio, dialogue character ratio.
- Repetition/concision: repeated content-word types, repeated n-gram types, local content-token repetition ratio, top repeated items with evidence.
- Full sentence-length distribution: median, standard deviation, coefficient of variation, percentiles and histogram (FabulaNet reports characters/sentence average only).
- Length-controlled lexical metrics: ECO MATTR/MTLD/hapax are related to FabulaNet MSTTR-100/TTR, but procedures differ; hapax ratio and MTLD have no documented FabulaNet equivalent.
- Surface syntax diagnostics: clause-marker rate, subordinate-marker rate, adverb heuristic, sentence-opener diversity, question/exclamation ratios, commas per sentence (FabulaNet uses spaCy POS tag counts/ratios instead).
- Coleman-Liau Index and ECO-only readability metadata/warnings.

## FabulaNet constructs absent from ECO v0.1

- Sentiment arcs and summary features: VADER/Syuzhet mean/std/begin/end sentiment, Hurst exponent, approximate entropy, 20-segment arc means.
- Emotion arcs: anger/disgust/fear/anticipation/surprise/sadness/joy slope/skew/kurtosis/overall summaries (exact formulas partially unresolved in the published description).
- Semantic/affective lexicon summaries: concreteness and valence/arousal/dominance means and standard deviations (unresolved in `corpus_description.md`).
- Compression complexity: bzip2 compressibility of text and sentiment arcs.
- Entropy and lexical diversity variants: word/bigram entropy (with duplicate-like uppercase/lowercase columns), verb/noun TTR over first 60k tokens.
- Parser-based syntax: spaCy POS tag counts, nominal subjects, auxiliaries, relative clauses, negation, verb/noun and nominal/verb ratios.
- Language-model perplexity: self-trained model, GPT-2, GPT-2 XL.
- Additional readability: Dale-Chall revised.
- Metadata/outcome fields not present in ECO reports: library holdings, awards, canon lists, translations, author PageRank, bestseller lists, rating distributions, publication/publisher metadata.

## Candidate future analyzers (prioritized cautiously)

These are candidates for a later architectural decision, not automatic additions to ECO:

1. **Sentiment/affect progression** (sentence-level valence and beginning/ending summaries): useful for testing target-specific reception associations, but lexicon-dependent and language-specific; would need evidence spans and language declaration.
2. **Emotion arc and semantic category profiles** (NRC/VAD or Roget/WordNet): high dimensionality and external-resource licensing/model dependence; only pursue after matched samples justify incremental value.
3. **Parser-backed syntax** behind a provider-neutral adapter: would replace heuristic syntax proxies, but violates stdlib-only runtime unless explicitly optional.
4. **Perplexity / language-model features**: not appropriate for deterministic stdlib ECO v0.1 and vulnerable to training-data leakage; keep as external experiment only.
5. **Narrative/semantic quality features**: absent from FabulaNet's published feature table too; requires evidence-first interpretive designs and human labels rather than a new lexical aggregate.

## Explicitly unresolved FabulaNet fields

Columns marked `definition_status=unresolved` in `feature_crosswalk.csv` must not be used downstream until the dataset authors' documentation/paper resolves them. This includes undocumented metadata codes and feature names such as `GOODREADS_PRODUCT`, `FREQ_OF`, `FREQ_THAT`, duplicated entropy pairs, and exact emotion-arc/concreteness formulas.

Missing or unresolved values are never imputed as zero. Non-equivalent features remain separate.
