# FabulaNet research findings (Phase 5B)

## Bottom line

FabulaNet/Chicago is useful as a documented comparison reference for reception, institutional recognition,
and canonisation, and it supplies a concrete feature crosswalk. However, the current committed ECO
report corpus has only one manually verified work-level match (and that edition/text identity is
unverified), so no statistically meaningful comparison or incremental-prediction claim is justified yet.

**Decision:** STOP before Stage B6: insufficient verified/comparable matched works; collect a larger verified matched corpus and/or independent human literary-merit labels before predictive modeling.

## What we established

- Dataset source: CLARIN-DK handle `20.500.12115/56`, file `CHICAGO_MEASURES_FEB24.xlsx`, 9,089 rows × 153 columns, CC BY-NC-ND 4.0.
- Target dictionary separates reader reception, institutional/critical recognition, and canonisation; missing values are never negative labels.
- Feature crosswalk has one row per feature/field from both systems; 46 ECO report documents were matched against title/author records.
- Verified matches: 1; eligible descriptive comparisons: 1; eligible inferential comparisons: 0.
- Target-association tests estimable: 0 of 691.

## Answering the research questions (current evidence)

1. **Coverage:** FabulaNet overlaps partly with ECO sentence, lexical, readability, and syntax families, but most overlaps are conceptually related rather than directly comparable. At document scope, the Flesch/ARI/SMOG readability formulas are the defensible direct-formula pairings; MATTR/MSTTR, word count, sentence length, and passive ratios differ in unit/procedure.
2. **Incremental value:** Not estimable. ECO's paragraph/dialogue and repetition families appear absent from the published FabulaNet feature table and are plausible unique constructs, but incremental value requires a larger verified matched sample and held-out evaluation.
3. **Target dependence:** Not estimable from the matched sample. The target dictionary and full-dataset target statistics show distinct distributions and missingness across rating, award, library, and canon outcomes, so they must remain separate in future tests.
4. **Confounding:** Not estimable in the matched pilot. Corpus-level evidence documents strong selection by library holdings, period/geography, author clustering, genre missingness, and author-level canon/award propagation.
5. **Gaps:** ECO lacks FabulaNet's sentiment/emotion arcs, lexical affect/concreteness summaries, entropy/compression features, parser-based syntax, Dale-Chall, and perplexity. FabulaNet lacks ECO's paragraph/dialogue/repetition diagnostics and detailed sentence-length distributions. Semantic/narrative-progression quality remains absent from both deterministic feature sets and requires evidence-first human labels.

## What would change the decision

- Expand the verified report corpus with public-domain works that actually intersect FabulaNet, confirming edition/source identity before pairing features.
- Or collect independent human `literary_merit` labels for a work set that also has ECO reports and documented provenance.
- Re-run the association pipeline only when at least several dozen verified works remain and targets have adequate non-missing coverage; then inspect author-grouped uncertainty, confounders, and ablation baselines.

## Evidence files

- `dataset_inventory.json` / `dataset_inventory.md`
- `target_dictionary.json`, `target_statistics.csv`, `sampling_bias.md`
- `feature_crosswalk.csv`, `feature_gaps.md`
- `matched_works.csv`, `match_report.md`, `eligible_matched_works.json`
- `feature_comparison.csv`, `target_associations.csv`, `feature_redundancy.csv`, `figures/*.svg`, `comparison_findings.md`
- `decision_record.md`

No claim that ECO predicts literary merit is made. No production metric or composite quality score was added.
