# Book-level quality estimation (Phase 5A)

This is an experimental measurement-validity track built on top of Phase 5. It
investigates whether ECO's deterministic measurements carry useful signal about
book-level literary quality. It does **not** define a universal literary-quality
score, and no report should present one.

> **Boundary:** measure what can be measured, evaluate what must be interpreted,
> and never confuse the two.

## Separate targets

The dataset schema keeps three target families in separate columns. One is never
used as a substitute for another:

| Target key | Meaning | Required provenance |
|---|---|---|
| `literary_merit` | Independent human assessment under a documented rubric, ideally multiple qualified readers per work. | rubric/version, annotators or evaluator IDs, collection date, provenance, confidence, and disagreement/agreement records |
| `reader_reception` | Reader ratings and review-derived signals (e.g. Goodreads where access/terms permit). Noisy, audience-dependent reception. | source, collection date, sample size (e.g. rating count), confidence, provenance |
| `critical_recognition` | Curated critical assessment, scholarly reception, and literary awards. | source/evidence citation, collection date, sample size where applicable, confidence, provenance |

The book-level example schema in `data/annotations/book_labels.example.json`
has intentionally null labels: public metadata is included, but no independent
labels have been collected yet. `data/annotations/pilot.example.json` remains a
synthetic smoke-test set, not validation data.

### Human annotation protocol for book-level merit

The passage-level protocol in [annotation-guide.md](annotation-guide.md) applies
to local passages. For whole-book `literary_merit` labels:

1. Select works across genres, periods, languages/translations, and lengths; do
   not select only canonical or popular books.
2. Give each reader the same rubric/version with dimension anchors (clarity,
   voice, originality, stylistic control, characterization, thematic depth, and
   overall effectiveness within aims), plus explicit abstention.
3. At least two readers annotate each work independently and blind to ECO
   metrics and to each other's scores.
4. Record per-annotator scores, rationales/evidence, collection date, and
   confidence. Keep mean and disagreement (e.g. range or agreement) rather than
   silently averaging away disagreement.
5. Keep reader reception and awards/reputation separate from rubric scores; they
   answer different questions.

### Independent label sources

Labels are not bundled with the repository. Document any acquired source with
its access terms, collection date, and license before use. Suitable independent
sources include:

- **Literary merit:** independent human annotations collected under the protocol
  above, or an external human-judged benchmark such as *A Matter of Perspective*
  after verifying its license, protocol, and leakage risks.
- **Reader reception:** Goodreads or equivalent rating exports/API snapshots,
  recorded with rating count, collection date, edition matching, and terms;
  reception is never promoted to `literary_merit`.
- **Critical recognition:** documented award records, scholarly/critical
  bibliographies, or curated critical assessments with explicit citations.

## Dataset schema and report importer

`eco dataset build` scans `report.json` files under `reports/` (or a supplied
directory/file) and produces a derived, reproducible feature table while leaving
raw reports immutable.

It extracts per work/edition document:

- Work ID, edition/source ID, title, author, language, publication year/period,
  genre, edition/translator, source/license/provenance, and word/token count.
- Report path and SHA-256, ECO/schema versions, input and configuration hashes
  (plus an analysis-configuration hash excluding project/title metadata),
  analysis timestamp, enabled analyzers, excluded metrics, metric versions,
  report/metric warnings, and document ID.
- Flattened numeric document-level features, selected section-level summaries
  (mean/min/max/stddev across sections when a report has multiple sections),
  and descriptive feature summaries (n, missing, mean, min, max, stddev) in the
  manifest.
- Separate labels for each target, including source, collection date, sample
  size, confidence, provenance, usability, and optional annotator records.
- Exclusion and comparability flags: malformed JSON, partial manifests/documents,
  missing metrics, duplicate input hashes, unsupported schema versions,
  language/metric/analyzer mismatches, translation flags, and other label flags.

Malformed, missing, duplicate, partial, or incomparable reports are retained in
the JSON/CSV with `excluded`/`exclusion_reasons` and listed in `manifest.json`;
they are not silently combined into the common profile. Existing reports can be
re-imported into a consistent table, with every exclusion and compatibility
warning documented.

### Labels/metadata file format

```json
{
  "schema_version": "0.1",
  "works": [
    {
      "work_id": "bartleby",
      "edition_id": "gutenberg-11231",
      "report_path": "reports/bartleby/report.json",
      "title": "Bartleby, the Scrivener: A Story of Wall-Street",
      "author": "Herman Melville",
      "language": "en",
      "publication_year": 1853,
      "period": "19c",
      "genre": "short story",
      "edition": "Project Gutenberg eBook #11231",
      "translator": null,
      "source": "Project Gutenberg eBook #11231",
      "license": "Public-domain text via Project Gutenberg; verify terms.",
      "provenance": "Project Gutenberg metadata",
      "flags": {"translation": false},
      "labels": {
        "literary_merit": {
          "value": 4.0,
          "source": "two independent human annotators",
          "collection_date": "2026-01-15",
          "sample_size": 2,
          "confidence": 0.8,
          "provenance": "annotation records under rubric book-merit-v0.1",
          "usable": true,
          "annotations": [
            {"annotator_id": "r1", "score": 4, "rationale": "...", "evidence": []},
            {"annotator_id": "r2", "score": 4, "rationale": "...", "evidence": []}
          ],
          "agreement": {"method": "range", "value": 0}
        },
        "reader_reception": {
          "value": 4.05,
          "source": "Goodreads rating snapshot",
          "collection_date": "2026-01-15",
          "sample_size": 12345,
          "confidence": null,
          "provenance": "stored snapshot; terms verified"
        },
        "critical_recognition": {
          "value": null,
          "source": null,
          "collection_date": null,
          "sample_size": null,
          "confidence": null,
          "provenance": null
        }
      }
    }
  ]
}
```

Only `literary_merit`, `reader_reception`, and `critical_recognition` are valid
label keys. A usable non-null label requires a numeric value, `source`,
`collection_date`, and `provenance`; confidence must be in `[0, 1]` or null.
Records can also set `exclude_from_modeling: true` with an
`exclusion_reason`. `report_path` is resolved relative to the labels file
first, then the current working directory. Reports are matched by
`report_path`/`document_id` or by normalized title and author; unmatched labels
are retained as flagged records.

## Feature groups

Predictors are organized into interpretable families:

| Feature family | Prefixes | Interpretation caution |
|---|---|---|
| Stylistic control and rhythm | `sentence.*` | No universally optimal sentence length or variance |
| Paragraph structure | `paragraph.*`, `dialogue.*` | Strongly affected by genre, dialogue, formatting, edition |
| Lexical profile | `lexical.*` | Vocabulary richness is not precision or quality; length-sensitive |
| Concision and redundancy | `repetition.*` | Repetition may be rhetorical, thematic, or character-specific |
| Readability | `readability.*` | Readability is not literary merit; formulas are language-dependent |
| Syntax | `syntax.*` | Heuristic v0.1 syntax proxies have limited validity |
| Section distributions | `section.<metric>.*` | Distributional summaries across detected sections |
| Metadata | constructed from year/period/genre/language/translation | Catalogue metadata only; no ECO text measurements |

Raw features stay available in `feature_table.json`. Standardization and missing
value imputation happen only inside each training split.

## Baseline evaluation and leakage control

`eco dataset evaluate` fits simple, interpretable baselines separately for each
target, with no neural network and no hand-weighted composite:

1. **Naive mean** — training-set mean target.
2. **Metadata-only ridge** — catalogue metadata predictors only.
3. **Metadata + one ECO feature family** — ablation of each family beyond
   metadata.
4. **ECO features only** — all deterministic features without metadata.
5. **Metadata + all ECO features**.

Evaluation uses deterministic grouped splits by author *and* work; the primary
generalization test is on held-out authors. Leakage checks are reported. Metrics
are Spearman rank correlation, pairwise ranking accuracy, MAE, mean residual,
and deterministic bootstrap confidence intervals, reported on validation and
held-out test splits. Subgroup/error analysis covers genre, period, language,
translation status, length bucket, and author; largest held-out errors are
listed. Small samples, feature counts exceeding training records, missing labels,
and split leakage produce explicit warnings.

The dataset-size targets in `plan.md` remain planning guidance: 10–20 works are
for sanity checks only, 50–100 for exploratory correlations, 200–500 for first
serious baselines, and 1,000+ for stable subgroup analysis if labels are
adequate. Unlabelled Gutenberg texts do not replace independent labels.

## Commands

```bash
# Build a feature table from existing reports (uses the example metadata join)
PYTHONPATH=src python3 -m eco dataset build reports \
  --labels data/annotations/book_labels.example.json \
  --output data/processed/book-dataset

# Evaluate separate targets on author-held-out works
PYTHONPATH=src python3 -m eco dataset evaluate data/processed/book-dataset \
  --target literary_merit \
  --output /tmp/eco-quality-eval

# All three targets separately (default)
PYTHONPATH=src python3 -m eco dataset evaluate data/processed/book-dataset \
  --output /tmp/eco-quality-eval
```

Outputs are immutable by default (`--force` to overwrite). The dataset directory
contains `feature_table.json`, `feature_table.csv`, `manifest.json`, and
`summary.md`. Evaluation output contains `evaluation_report.json`, `summary.md`,
`model_comparison.csv`, `subgroup_metrics.csv`, and `predictions.csv`.

## Phase 5B — FabulaNet research status and updated priorities

The Phase 5B FabulaNet research experiment lives in
[`experiments/fabulanet/`](../experiments/fabulanet/README.md). It inventories the
CLARIN-DK FabulaNet Literary Quality Dataset (`20.500.12115/56`, workbook
`CHICAGO_MEASURES_FEB24.xlsx`, CC BY-NC-ND 4.0), documents separate target
families, crosswalks FabulaNet features against ECO v0.1 constructs, and matches
the committed `reports/` corpus against FabulaNet titles/authors.

Current pilot finding: only **1** of 26 title/author report records is a manually
verified work-level match (The Velveteen Rabbit), and its edition/text identity is
unverified. Target associations are therefore not estimable (n=1), and Stage B6
incremental prediction was stopped by the documented decision gate. Evidence:

- [`results/findings.md`](../experiments/fabulanet/results/findings.md)
- [`results/decision_record.md`](../experiments/fabulanet/results/decision_record.md)
- [`results/comparison_findings.md`](../experiments/fabulanet/results/comparison_findings.md)
- [`results/feature_crosswalk.csv`](../experiments/fabulanet/results/feature_crosswalk.csv)
- [`results/feature_gaps.md`](../experiments/fabulanet/results/feature_gaps.md)

Updated Phase 5A priorities based on this evidence:

1. **Expand verified matched coverage first.** Before exploratory modeling, aim
   for at least 50–100 works that intersect FabulaNet/Chicago with confirmed
   source/edition identity and provenance hashes. Most committed reports are
   pre-1924 short stories/plays/poems or Wattpad texts, while FabulaNet covers
   1880–2000 US-published novels selected by library holdings.
2. **Collect independent human `literary_merit` annotations** under the existing
   rubric protocol. FabulaNet's Goodreads ratings, library holdings, awards, and
   canon lists are separate reception/recognition/canonisation proxies and must
   not be treated as human literary-merit labels.
3. **Test ECO-unique feature families only after matching.** Paragraph/dialogue
   and repetition diagnostics appear absent from FabulaNet's published feature
   table; test their incremental value with author-held-out splits against
   metadata-only and FabulaNet baselines. The directly comparable formula set is
   currently limited to document-level readability formulas (Flesch, ARI, SMOG),
   with lexical MATTR/MSTTR and word count treated as conceptually related only.
4. **Keep target families separate** in every analysis: reader reception,
   institutional/critical recognition, and canonisation (see
   [`results/target_dictionary.json`](../experiments/fabulanet/results/target_dictionary.json)
   and [`results/sampling_bias.md`](../experiments/fabulanet/results/sampling_bias.md)).
5. **Do not add FabulaNet features automatically.** Sentiment/emotion arcs,
   semantic/VAD summaries, perplexity, and parser-based syntax are candidate
   future analyzers only after licensing, language-support, evidence-span, and
   incremental-value review (see
   [`results/feature_gaps.md`](../experiments/fabulanet/results/feature_gaps.md)).

No production ECO metric or composite literary-quality score was added by Phase 5B.

## Acceptance checks

- Raw reports are untouched; provenance and hashes are preserved in the feature
  table manifest.
- The three targets remain distinct in schema, outputs, and evaluation.
- Metadata-only and naive baselines are always compared with ECO feature models.
- Author-held-out splits and leakage checks are reported.
- Performance, uncertainty, subgroup limitations, and failure cases are reported.
- Adversarial/contrastive passages (intentional repetition, purposeful ambiguity,
  simple-but-effective prose, difficult-but-accomplished prose, verbose-but-weak
  prose) remain diagnostic checks, not automatically labelled failures.
- No general-purpose numerical literary-quality score is presented until
  held-out evidence supports that claim.
