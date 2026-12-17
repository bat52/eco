# FabulaNet descriptive comparison findings

Scope: FabulaNet/Chicago published aggregate measurements and the committed ECO `reports/` corpus.
This is a descriptive feasibility analysis, not a quality predictor and not a causal analysis.

## Inventory and documentation status

- Downloaded dataset rows: 9,089; columns: 153.
- Undocumented/unresolved FabulaNet columns in the crosswalk: 50.
- FabulaNet is distributed under CC BY-NC-ND 4.0; raw files are not committed.

## Target definitions (separate families)

| Family | Examples | Interpretation limit |
|---|---|---|
| reader_reception | Goodreads `AVG_RATING`/`RATING_COUNT`, Audible, bestsellers | Audience/market reception; noisy and platform-dependent; not literary merit |
| critical_recognition | `LIBRARIES`, `PULITZER`, `NBA`, `NOBEL`, awards, translations, author PageRank | Institutional/selective signals; author- and title-level mixed; not intrinsic merit |
| canonisation | `CANON_ALL`, `NORTON`, `OPENSYLLABUS`, Penguin Classics | Selective canon proxies; author-based indicators propagate to titles |

No single composite quality label is created. Missing labels are not negative labels.

## Verified matched sample

- ECO report documents scanned: 46
- Candidate pool with title/author: 26
- Verified matches: 1
- Match rate in candidate pool: 0.038462
- Eligible for descriptive comparison: 1
- Eligible for inferential modeling: 0

The single verified work-level match is a short children's book present in both systems.
The edition/text identity is explicitly recorded as unverified, so feature differences cannot be
attributed solely to implementation differences.

## Feature crosswalk and redundancy

- Crosswalk rows: 189 across FabulaNet and ECO systems.
- Directly comparable paired rows on matched works: 4.
- Conceptually related paired rows: 4.
- Feature-feature redundancy pairs with |Spearman rho| >= 0.8 in the full FabulaNet table: 24 of 105 within-family pairs.

Strongest within-family redundancies (full dataset):

| Family | Feature A | Feature B | n | rho |
|---|---|---|---:|---:|
| stylistic_lexical | `BIGRAM_ENTROPY` | `bigram_entropy` | 9089 | 0.998488 |
| stylistic_lexical | `WORDCOUNT` | `WORD_ENTROPY` | 8919 | -0.993371 |
| perplexity | `gpt2_ppl` | `gpt2-xl_ppl` | 9089 | 0.983854 |
| syntax | `VERB_NOUN_RATIO` | `NOMINAL_VERB_RATIO` | 9089 | -0.971132 |
| syntax | `SPACY_VERB` | `SPACY_PRON` | 9089 | 0.962861 |
| syntax | `SPACY_ADJ` | `SPACY_NOUN` | 9089 | 0.952068 |
| readability | `READABILITY_FLESCH_GRADE` | `READABILITY_FLESCH_EASE` | 8919 | -0.949204 |
| syntax | `SPACY_VERB` | `SPACY_NOUN` | 9089 | 0.932901 |
| readability | `READABILITY_FLESCH_GRADE` | `READABILITY_ARI` | 8919 | 0.931467 |
| perplexity | `self_model_ppl` | `gpt2_ppl` | 9089 | 0.930414 |

## Robust patterns, weak/exploratory patterns, and null results

### Robust patterns

- No target-association pattern is robust in this pilot: the verified matched sample has only one work.
- A robust structural finding is coverage mismatch: most committed ECO reports are pre-1924 short/poetry/play texts or Wattpad records, while FabulaNet/Chicago is an 1880–2000 US-novel corpus selected by library holdings.
- Several FabulaNet columns are undocumented/duplicated or have missing cells for award families; they must stay unresolved or missing rather than being silently zero-filled.

### Weak / exploratory patterns

- Descriptive single-work comparison `readability.flesch_reading_ease` vs `READABILITY_FLESCH_EASE`: ECO=78.1709, FabulaNet=87.35, difference=-9.1791 (Same published formula and document scope; tokenization/syllable implementation may differ.)
- Descriptive single-work comparison `readability.flesch_kincaid_grade` vs `READABILITY_FLESCH_GRADE`: ECO=6.855, FabulaNet=5.5, difference=1.355 (Same published formula and document scope; syllable counter may differ.)
- Descriptive single-work comparison `readability.automated_readability_index` vs `READABILITY_ARI`: ECO=6.846, FabulaNet=7.8, difference=-0.954 (Same published formula and document scope; tokenization/character counting may differ.)
- Descriptive single-work comparison `readability.smog_index` vs `READABILITY_SMOG`: ECO=8.4642, FabulaNet=7.0, difference=1.4642 (Same published formula and document scope; syllable heuristics may differ.)
- Within-family feature redundancy in the published FabulaNet feature table is high for several pairs (24 pairs at |rho| >= 0.8), so feature-family ablations should handle collinearity.

### Null / not-estimable results

- Target-association rows: 691; estimable: 0.
- All univariate target associations are not estimable because n=1 verified matched work is far below the minimum.
- No confounder adjustment, subgroup analysis, or incremental prediction was attempted.
- Absence of evidence here is not evidence of no relationship; it reflects insufficient matching and sample size.

## Uncertainty, confounding, and limitations

- Target associations cannot be estimated or given confidence intervals with n=1; no p-values are invented.
- The verified match is work-level only; text/edition identity is not proven, and word counts differ between sources.
- FabulaNet target families are reception/recognition/canonisation proxies, not independent human literary-merit judgements.
- The dataset was selected through library holdings (plus period/language constraints), creating selection bias.
- Author-level indicators (Nobel, Norton, PageRank) are attached to all works by an author and are not title-level judgements.
- Multiple testing correction is implemented as Benjamini–Hochberg across target×feature tests, but no tests were estimable here.
- Author-grouped permutation/bootstrap routines are implemented for future matched samples; they cannot be meaningfully run at n=1.

## Decision gate

Stop before Stage B6 (incremental prediction). The verified matched sample, target coverage, and edition verification do not justify predictive modeling. See `decision_record.md` for the explicit decision and `findings.md` for the research summary.
