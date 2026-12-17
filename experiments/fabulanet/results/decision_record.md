# Decision record — Phase 5B first sprint

- Dataset: FabulaNet Literary Quality Dataset / Chicago Corpus, CHICAGO_MEASURES_FEB24.xlsx (CLARIN-DK `20.500.12115/56`)
- Dataset SHA-256: `73c0b960dc83198838606b03032e9f8dc097027144f8a673543e18af4dabee15`
- Download/verification date (UTC): `2026-12-17`
- ECO report documents scanned: 46
- Candidate pool: 26
- Verified matches: 1
- Eligible descriptive matched works: 1
- Eligible inferential matched works: 0
- Estimable target associations: 0 / 691
- Decision gate threshold for B6 (documented planning rule): at least 20 eligible verified matched works with edition/source comparability and adequate target coverage.

## Decisions

| Option | Decision | Rationale |
|---|---|---|
| Continue to predictive modeling (B6) | **NO** | eligible verified matched works=1 < minimum 20; target coverage and edition verification insufficient. |
| Collect better human literary-merit labels | **YES** | FabulaNet supplies reception/recognition proxies only; ECO still lacks independent human literary-merit labels. |
| Add a candidate analyzer now | **NO** | Crosswalk gaps do not justify adding production analyzers before a matched sample can test incremental value. |
| Stop due to insufficient comparability/data | **YES** | Only one manually verified work-level match; edition identity unverified; target associations not estimable. |

## Consequences

- Do not train a quality/reception predictor on one matched work.
- Do not add FabulaNet features to ECO production analyzers merely because they exist.
- Keep the experiment separate, versioned, and reproducible from the official dataset source without committing the corpus.
- Next work in Phase 5A should expand verified matched works or collect independent human labels before any predictive claim.

## Phase 5A priority updates (links to evidence)

1. **Expand verified matched coverage first** (target: 50–100 works minimum before exploratory models): select public-domain works that overlap FabulaNet/Chicago, verify source/edition identity, and preserve hashes; see `matched_works.csv`, `match_report.md`, and `comparison_findings.md`.
2. **Collect independent human literary-merit annotations** under the existing rubric protocol before treating any target as literary quality; FabulaNet's ratings/awards/canon lists are separate proxies (see `target_dictionary.json`, `sampling_bias.md`).
3. **Test ECO-unique feature families for incremental value only after matching**: paragraph/dialogue/repetition are ECO-only candidates (see `feature_crosswalk.csv`, `feature_gaps.md`), with author-held-out splits and metadata/FabulaNet baselines.
4. **Keep target-specific analyses separate** for reader reception, institutional/critical recognition, and canonisation; never blend into one label (see `target_statistics.csv`, `findings.md`).
5. **Do not add sentiment/semantic/perplexity analyzers automatically**: assess licensing, language support, evidence spans, and incremental value first; see `feature_gaps.md` for prioritized candidates and unresolved definitions.

## Re-run command

```bash
PYTHONPATH=src python3 experiments/fabulanet/scripts/fabulanet_tool.py all \
  --dataset data/cache/fabulanet/CHICAGO_MEASURES_FEB24.xlsx \
  --reports reports \
  --manual-matches experiments/fabulanet/matches/verified_matches.csv \
  --output experiments/fabulanet/results --force
```
