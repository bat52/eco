# FabulaNet research experiment (ECO Phase 5B)

This focused external-research experiment contextualizes ECO's deterministic feature
set against the published **FabulaNet Literary Quality Dataset** (the Chicago Corpus
distribution), identifies comparable measurements, and tests whether different
indicators of literary recognition are associated with different linguistic
characteristics.

**Boundary:** FabulaNet is a research reference/comparison dataset, not ground truth.
Its outcomes are reader reception, institutional/critical-recognition, and
canonisation proxies — not independent human literary-merit judgements. No single
composite "FabulaNet quality label" is created, and no claim is made that ECO
predicts literary merit.

## Citation, source, version, and license

- **Dataset:** FabulaNet Literary Quality Dataset (Chicago Corpus; workbook
  `CHICAGO_MEASURES_FEB24.xlsx`, 9,089 rows × 153 columns).
- **Archival record:** CLARIN-DK-UCPH Centre Repository, handle
  [`20.500.12115/56`](http://hdl.handle.net/20.500.12115/56).
- **Landing page:** <https://repository.clarin.dk/items/3297b2ff-39e1-4709-9011-1e7c7febe172>
- **Downloaded file URL:**
  <https://repository.clarin.dk/server/api/core/bitstreams/4be01919-3517-40f5-a557-add048f340fc/content>
- **Project page:** <https://centre-for-humanities-computing.github.io/fabula-net/>
- **Companion code/documentation:**
  <https://github.com/centre-for-humanities-computing/chicago_corpus>
- **Paper:** Bizzoni, Y., Feldkamp, P., Thomsen, M., & Nielbo, K. L. (2024).
  *A Matter of Perspective: Building a Multi-Perspective Annotated Dataset for the
  Study of Literary Quality.* LREC-COLING 2024.
  <https://aclanthology.org/2024.lrec-main.71/>
- **Citation:**

  > Bizzoni, Y., Feldkamp, P., Nielbo, K., Lassen, I.-M., & Thomsen, M. (2024).
  > FabulaNet Literary Quality Dataset. CLARIN-DK-UCPH Centre Repository.
  > http://hdl.handle.net/20.500.12115/56

- **Version/checksums:** workbook `CHICAGO_MEASURES_FEB24.xlsx`,
  14,207,142 bytes,
  SHA-256 `73c0b960dc83198838606b03032e9f8dc097027144f8a673543e18af4dabee15`,
  MD5 `dbae19635d051bac7f269da1f42138dd`.
- **License:** Creative Commons Attribution-NonCommercial-NoDerivatives 4.0
  International (CC BY-NC-ND 4.0), <http://creativecommons.org/licenses/by-nc-nd/4.0/>.
  The repository distributes aggregate measures/metadata, not the underlying novels
  (many of which remain in copyright).

### Redistribution constraint

Treat the dataset as **non-redistributable by default**. Do not commit its source
files, bulk derived tables, or novel text to ECO unless the license and any separate
terms explicitly permit that use. This experiment:

- downloads from the official CLARIN source or accepts a user-supplied local file;
- caches the workbook under gitignored `data/cache/fabulanet/`;
- commits scripts, documentation, and small research summaries/tables only;
- never downloads or redistributes the underlying FabulaNet novels.

The separate `centre-for-humanities-computing/chicago_corpus` GitHub repository
lists an MIT license for its code/documentation; dataset bitstream terms on CLARIN
are CC BY-NC-ND 4.0. Verify current upstream terms before any new use.

## Setup and reproducibility

Requirements: Python 3.11+ standard library only. Run from the repository root.

```bash
# 1. Download the official workbook to gitignored cache and verify its SHA-256.
PYTHONPATH=src python3 experiments/fabulanet/scripts/fabulanet_tool.py download

# Or supply your own local copy:
#   --dataset /path/to/CHICAGO_MEASURES_FEB24.xlsx

# 2. Regenerate all Phase 5B deliverables (immutable by default; use --force to replace).
PYTHONPATH=src python3 experiments/fabulanet/scripts/fabulanet_tool.py all \
  --dataset data/cache/fabulanet/CHICAGO_MEASURES_FEB24.xlsx \
  --reports reports \
  --manual-matches experiments/fabulanet/matches/verified_matches.csv \
  --output experiments/fabulanet/results --force

# Inventory only:
PYTHONPATH=src python3 experiments/fabulanet/scripts/fabulanet_tool.py inventory \
  --dataset data/cache/fabulanet/CHICAGO_MEASURES_FEB24.xlsx \
  --output experiments/fabulanet/results --force
```

The tool accepts `.xlsx` (parsed with stdlib `zipfile`/XML), `.json`, and `.csv`
dataset files. Outputs are deterministic except for timestamps in ECO report
manifests; seeds and resampling parameters are recorded in `manifest.yaml`.

## Workflow and outputs (Stages B1–B7)

| Stage | Outputs | Purpose |
|---|---|---|
| B1 acquire/inventory | `dataset_inventory.json`, `dataset_inventory.md`, `manifest.yaml` | source, version, checksums, license, schema, missingness, duplicates |
| B2 targets/sampling | `target_dictionary.json`, `target_statistics.csv/json`, `sampling_bias.md` | separate target families, definitions, provenance, missingness, selection bias |
| B3 crosswalk | `feature_crosswalk.csv`, `feature_gaps.md` | one row per FabulaNet/ECO feature; definitions, units, mapping status, gaps |
| B4 matching | `matched_works.csv`, `match_report.md/json`, `eligible_matched_works.json` | normalized title/author candidates, manual verification, edition flags |
| B5 descriptive comparison | `feature_comparison.csv`, `target_associations.csv`, `feature_redundancy.csv`, `figures/*.svg`, `comparison_findings.md` | paired values, effect sizes/CIs/missingness, within-family redundancy, plots |
| B6 incremental prediction | **Not run** (decision gate failed) | only justified by adequate verified matched works and target coverage |
| B7 conclusions/roadmap | `findings.md`, `decision_record.md`, Phase 5A priority update in `docs/book-quality-estimation.md` | distinguish targets, state uncertainty/limitations, update priorities |

## Current result summary

The committed `reports/` corpus has **one** manually verified work-level match
(The Velveteen Rabbit, ECO Gutenberg #11757 ↔ FabulaNet `BOOK_ID` 4647) out of
26 title/author candidate records (46 report documents including a Wattpad study
with no authors). Edition/text identity is **not** verified because word counts
differ. Consequently:

- descriptive single-work feature comparisons are available (readability formulas,
  token count, MATTR/MSTTR, etc.) with explicit non-equivalence caveats;
- target associations are **not estimable** (n=1; 0 estimable of 513 target×feature
  rows) and no confidence intervals or p-values are invented;
- Stage B6 incremental-prediction modeling is **stopped** by the decision gate
  (`min_eligible_matched_works_for_incremental_modeling: 20`);
- no production metric or composite literary-quality score is added.

See `results/findings.md`, `results/decision_record.md`, and
`results/comparison_findings.md` for the full findings and evidence links.

## Manual match verification protocol

Every proposed match in the small initial corpus must be manually inspected before
it can participate in primary analyses. Record decisions in
`matches/verified_matches.csv`:

```csv
eco_record_id,match_status,fabula_book_id,edition_identity_verified,edition_comparability_notes,evidence
book-e99c5f0838d6,verified,4647,false,"Work-level match; edition not proven.","Exact normalized title and author; publication context consistent."
```

- Automatic exact/fuzzy candidates without a manual decision remain `probable` or
  `ambiguous` and are excluded from primary analyses.
- `match_status` must be one of `verified`, `probable`, `ambiguous`, or `unmatched`.
- Work identity and edition/text identity are separate fields.
- Never silently accept fuzzy matches; never impute unmatched feature values as zero.

## Explicit non-goals for this sprint

- Training a literary-quality/reception predictor on an insufficient sample.
- Combining Goodreads ratings, library holdings, awards, and canon lists into one score.
- Downloading or redistributing the underlying novels or FabulaNet workbook.
- Changing ECO's production deterministic metrics or adding generic LLM-derived score.
