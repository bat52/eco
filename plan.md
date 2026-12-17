# ECO implementation plan

This document turns the ECO research concept into a staged implementation roadmap. The order is deliberate: establish data provenance and evaluation criteria before building an automated revision loop.

## Guiding constraints

- No universal prose-quality score.
- Keep deterministic measurements separate from interpretive judgements.
- Keep the writing agent separate from the evaluator.
- Preserve source texts and revision history.
- Validate metrics against independent human judgements.
- Treat Goodreads ratings and other popularity signals as reader-reception data, not direct literary-quality labels.
- Treat the existing `reports/` directory as the initial empirical ECO results corpus; do not assume that analysis metrics themselves are quality labels.
- Do not redistribute corpus data without checking the relevant terms.

## Phase 0 — Research design and data governance

**Deliverables**
- Define the dimensions ECO intends to evaluate: clarity, readability, rhythm, lexical variety, syntactic variety, repetition, narrative continuity, character consistency, originality, emotional effect, and thematic depth.
- Write operational definitions and limitations for each dimension.
- Record dataset provenance, access conditions, licenses, and redistribution restrictions.
- Initialize the Project Gutenberg corpus submodule.
- Assess the suitability of *A Matter of Perspective*, CLEAR, and Goodreads Book Graph for distinct benchmark purposes.

**Acceptance criteria**
- Every proposed metric maps to a stated construct.
- Every dataset has documented provenance and permitted-use notes.
- Benchmark targets distinguish text properties, human judgements, and reader reception.

## Phase 1 — Corpus acquisition and preparation

**Deliverables**
- Build corpus importers for supported source formats.
- Normalize text while retaining work, chapter, paragraph, and sentence boundaries.
- Store metadata such as author, title, publication period, genre (where available), source, and edition.
- Create reproducible train/validation/test splits grouped by author and work.
- Add deduplication and edition-matching checks.

**Acceptance criteria**
- The same source and configuration produce the same normalized output.
- Every processed text can be traced to its source.
- No author or work leaks across evaluation splits where that would invalidate the experiment.

## Phase 2 — Deterministic linguistic analyzer

**Deliverables**
- Sentence and token statistics.
- Sentence-length distributions and variability.
- Readability measures, with language and genre caveats.
- Lexical diversity measures, including length-sensitive alternatives.
- Repetition and n-gram analysis.
- Syntactic complexity and part-of-speech distributions.
- Passive-voice and adverb diagnostics where the language tooling supports them.
- Export results as JSON/CSV and a human-readable report.

**Acceptance criteria**
- Metrics are reproducible and documented.
- Unit tests cover edge cases and short texts.
- Reports show distributions and evidence, not just a single score.
- Known biases and language limitations are documented.

## Phase 3 — Narrative and stylistic analysis

**Deliverables**
- Entity and character mention extraction.
- Character attribute and relationship tracking (with confidence and evidence).
- Temporal reference and event extraction.
- Topic continuity and paragraph-level progression.
- Candidate measures for causal coherence, redundancy, dialogue/narration balance, and stylistic variation.
- Chapter-level summaries of detected discontinuities for human review.

**Acceptance criteria**
- Every flagged issue links to supporting passages.
- Uncertain inferences are explicitly marked as uncertain.
- Automated narrative analysis is treated as diagnostic, not authoritative.

## Phase 4 — ECO Critic: structured interpretive evaluation

**Deliverables**
- Rubrics for clarity, voice, originality, emotional impact, tension, character credibility, thematic depth, and overall effectiveness.
- Structured evaluator output with scores, rationale, and quoted evidence.
- Multiple independent evaluations for calibration.
- Model/version/prompt tracking.
- Pairwise comparison mode for two passages or revisions.

**Acceptance criteria**
- Evaluators follow a stable rubric.
- Rationales cite specific textual evidence.
- Inter-rater agreement and evaluator-human agreement are measured.
- The system can abstain when evidence is insufficient.

## Phase 5 — Benchmark and metric calibration

**Deliverables**
- Inventory and ingest the existing ECO analysis reports under `reports/` as the initial book-level feature dataset.
- Build a report importer that extracts document-level and, where useful, section-level metrics while retaining report path, ECO/schema versions, input/configuration hashes, language, title, author, token count, and warnings.
- Validate report compatibility and flag missing, malformed, duplicate, partial, or incomparable reports rather than silently combining them.
- Human annotation protocol and annotation guide.
- A curated set of passages and whole books with independent ratings and pairwise preferences.
- Controlled variants: clearer, more concise, less repetitive, rhythmically varied, over-explained, and deliberately degraded.
- Evaluation scripts for Spearman rank correlation, pairwise ranking accuracy, calibration, and subgroup analysis.
- A book-level metadata/labels table that keeps literary merit, reader reception, and critical recognition as separate targets.
- A feature table joining ECO measurements to book metadata and independently sourced labels; retain provenance and confidence for every label.
- Error analysis by genre, period, length, and author group.

**Acceptance criteria**
- Results are reported against a baseline.
- Data splits prevent author/work leakage.
- The evaluator is tested against adversarial examples, including intentional repetition and purposeful ambiguity.
- No metric is retained solely because it correlates with popularity.
- Existing `reports/` results can be reproduced into a consistent feature table, with all exclusions and compatibility warnings documented.
- Human literary-quality labels are not inferred from Goodreads ratings, bestseller status, or Gutenberg availability.

## Phase 6 — ECO Loop: controlled revision

**Deliverables**
- A writing agent that proposes localized revisions against explicit editorial objectives.
- A revision record containing the original passage, candidate passage, rationale, and diff.
- Independent re-evaluation of candidate revisions.
- Regression gates for dimensions that should not deteriorate.
- Human approval before a revision is accepted into the manuscript.
- Git-based history and rollback.

**Acceptance criteria**
- The evaluator does not share hidden state that lets it automatically endorse the writer agent.
- Every accepted change is traceable and reversible.
- A revision is rejected if its targeted gain comes with an unacceptable regression.
- The loop can conclude that no revision is justified.

## Phase 7 — Robustness, documentation, and release

**Deliverables**
- Reproducible benchmark runs and experiment manifests.
- Documentation of limitations and known failure modes.
- Comparison against simple baselines and human judgements.
- Ablation studies to determine which metrics contribute useful signal.
- A release-quality CLI and API only after the underlying methods are validated.

**Acceptance criteria**
- A new user can reproduce the published benchmark results.
- Claims are limited to what the experiments support.
- Performance is reported across relevant genres and author groups, not only on aggregate.

## Suggested initial milestones

| Milestone | Outcome |
|---|---|
| M0 — Research specification | Dimensions, datasets, provenance, and benchmark protocol defined |
| M1 — Corpus baseline | Gutenberg submodule and reproducible text ingestion |
| M2 — Analyzer v0 | Linguistic feature extraction and reports |
| M3 — Human benchmark | Annotation protocol and initial labelled passage set |
| M4 — Critic v0 | Structured LLM evaluation calibrated against human judgements |
| M5 — Revision experiment | Controlled revision variants and regression evaluation |
| M6 — Closed loop prototype | Human-supervised iterative revision |

## First implementation sprint

1. Add the target Python package structure and project configuration.
2. Implement a corpus manifest format that records source, work, author, edition, language, and license/provenance notes.
3. Add a Gutenberg submodule initialization check and a small-text ingestion path.
4. Implement sentence/token segmentation and basic descriptive statistics.
5. Produce a baseline JSON report for a small, manually inspected sample.
6. Add tests for empty text, very short text, dialogue-heavy text, and intentionally repetitive prose.

Do not begin with an LLM-generated overall score. First establish a reproducible baseline and a small human-judged evaluation set.


---

# Detailed implementation proposal

This section proposes a concrete first architecture and implementation sequence. It is intentionally conservative: the first useful release should be a reproducible local analysis tool, not an autonomous literary judge.

## 1. Scope of the first release

The first release (ECO v0.1) should do four things well:

1. Ingest a manuscript or a small corpus of plain-text/Markdown documents.
2. Produce reproducible, explainable linguistic measurements at document, chapter, and paragraph level.
3. Save machine-readable results with enough metadata to reproduce an analysis.
4. Compare two versions of a passage and show which measurements changed.

Defer full-book LLM criticism, narrative graph inference, and autonomous revision until the analyzer and evaluation protocol are stable.

### Proposed command-line interface

The exact syntax can evolve, but the first commands should follow this shape:

```bash
eco init ./my-manuscript
eco analyze ./my-manuscript --config eco.toml --output reports/baseline
eco compare reports/baseline reports/revision
eco corpus inspect ./corpora/gutenberg
eco benchmark run experiments/baseline.yaml
```

The CLI should return non-zero exit codes for invalid input or failed processing, and should never overwrite a report unless explicitly requested.

## 2. Proposed software architecture

Use a Python package with clear boundaries between orchestration, metrics, persistence, and model-backed evaluation.

```text
src/eco/
├── cli.py                 # CLI entry point and command dispatch
├── config.py              # Typed configuration and defaults
├── models/
│   ├── document.py        # Document/chapter/paragraph data structures
│   ├── analysis.py        # Metric result and analysis manifest
│   ├── annotation.py      # Human/LLM annotation schemas
│   └── revision.py        # Revision pair, diff, and decision records
├── ingest/
│   ├── markdown.py
│   ├── plaintext.py
│   └── gutenberg.py
├── text/
│   ├── normalize.py
│   ├── segment.py
│   └── language.py
├── analyzer/
│   ├── base.py
│   ├── sentence.py
│   ├── lexical.py
│   ├── repetition.py
│   ├── readability.py
│   └── syntax.py
├── narrative/             # Later phase
├── critic/                # Later phase; provider-independent interface
├── benchmark/
│   ├── splits.py
│   ├── metrics.py
│   └── reports.py
├── compare/
│   ├── alignment.py
│   └── regression.py
└── storage/
    ├── json.py
    └── manifest.py
tests/
├── unit/
├── integration/
└── fixtures/
```

Keep the core data structures independent of spaCy, LanguageTool, and any LLM provider. External libraries should sit behind adapters so they can be replaced without changing the report format.

### Core data model

- **Document**: stable ID, title, author (if known), language, source, edition, and ordered sections.
- **Section**: stable ID, heading, order, and paragraphs.
- **Paragraph**: stable ID, order, and source text.
- **AnalysisManifest**: ECO version, input hash, configuration hash, timestamp, language resources, dependency versions, and enabled analyzers.
- **MetricResult**: metric ID/version, scope, value(s), unit, sample size, warnings, and evidence references.
- **Annotation**: rubric/version, evaluator identity/type, model and prompt versions where applicable, dimension scores, evidence spans, rationale, and confidence/abstention.
- **RevisionRecord**: source and candidate hashes, diff, objective, writer metadata, evaluator results, gate decision, and human approval.

Use JSON as the canonical interchange format initially. CSV can be generated for tabular metric summaries; do not make CSV the primary store because it loses nested metadata and provenance.

## 3. Metric design and implementation order

Every metric must have a stable identifier, definition, scope, formula or procedure, expected interpretation, known confounders, and tests.

### Analyzer v0: implement first

| Metric family | Initial measurements | Important caveat |
|---|---|---|
| Length and rhythm | sentence count, mean/median/stddev, percentiles, sentence-length histogram | Averages hide distribution shape; do not label a sentence length as intrinsically good |
| Paragraph structure | paragraph lengths, sentence counts, dialogue-tagged paragraph ratio | Formatting and genre strongly affect these |
| Lexical profile | token count, type-token ratio, moving-average TTR or MTLD, hapax ratio | Length-sensitive measures must be identified as such |
| Repetition | repeated n-grams, repeated content words, local repetition windows | Repetition may be rhetorical or thematic, not necessarily an error |
| Readability | language-appropriate readability measures where valid | Many formulas are language-specific and are not literary-quality measures |
| Syntax | POS distributions, clause/dependency features, syntactic length proxies | Parser accuracy and language coverage constrain validity |

Do not create a composite “quality” score in v0.1. Present each measurement with a short neutral explanation and, where possible, a comparison to the same author's baseline or a declared reference corpus.

### Narrative analysis: later, evidence-first

Start with entity mentions and coreference candidates, not an automatically asserted character knowledge graph. Store every inferred relationship with source spans and confidence. Add event and temporal extraction only after a manual audit set exists. A detected inconsistency should be a review candidate, not an automatic error.

## 4. Configuration and report formats

A project-level `eco.toml` should declare language, segmentation options, enabled metrics, exclusions, and reference profiles. Avoid silently selecting a language or readability formula.

A report should contain:

- Input and configuration hashes.
- Tool and model versions.
- Document-level and section-level results.
- Warnings for insufficient sample size or unsupported language.
- Evidence locations (section/paragraph/sentence IDs, with character offsets where stable).
- A human-readable summary generated from the stored results, not a separate untraceable analysis.

Reports should be immutable by default. A new run creates a new report directory; comparison links the two manifests.

## 5. Benchmark and annotation protocol

Build the benchmark before optimizing the evaluator.

1. Select a manageable pilot set of passages across different authors, periods, and genres.
2. Define a short annotation guide with dimension-specific anchors and examples.
3. Ask at least two human readers to rate selected dimensions independently; use pairwise preference for direct comparisons.
4. Record annotator disagreement rather than averaging it away without inspection.
5. Create controlled edits with known intent (clarification, compression, reduced repetition, altered rhythm, over-explanation, and degradation).
6. Keep author/work groups separated between development and held-out evaluation.
7. Compare automated measures and LLM judgements with human labels using rank correlation, pairwise accuracy, calibration, and subgroup/error analysis.

For the first pilot, a few hundred passages are more useful than millions of unlabelled books. The Gutenberg corpus is primarily a source of text and reference distributions; it does not supply literary-quality ground truth.

## 6. LLM evaluator design

Add an evaluator only after the benchmark rubric is stable.

- Define a provider-neutral interface such as `evaluate_passage(input, rubric, context) -> Annotation`.
- Require structured output validated against a versioned schema.
- Require evidence spans for every substantive criticism or score.
- Permit abstention and explicit uncertainty.
- Record model identifier, prompt hash, temperature/settings, token usage, and timestamp.
- Use blind pairwise comparison for revision candidates where possible.
- Keep the writer and critic prompts, state, and model calls separate.
- Run a small fixed calibration suite whenever prompts or models change.

Avoid asking an LLM to infer all chapter-level context from a complete novel in one prompt. Use staged context: local passage, chapter summary, relevant character/entity facts, and selected preceding/following passages. Each supplied context item should retain provenance.

## 7. Revision loop and regression gates

The revision loop should be a proposal system, not an unattended manuscript editor.

1. User selects a passage and states an editorial objective.
2. Writer agent proposes one or more localized candidates and explains intended changes.
3. ECO computes deterministic metrics for source and candidates.
4. Independent critic evaluates source and candidates against the same rubric.
5. Regression checks identify protected dimensions that deteriorated.
6. User reviews a side-by-side diff and evidence.
7. Only explicit approval writes the accepted revision; rejected candidates remain available as experiment records.

A gate should not reject a revision solely because a numeric metric moved in an unexpected direction. It should flag the change for review. Thresholds should be calibrated on the controlled revision benchmark.

## 8. Token-based effort estimate

The estimates below refer to **LLM tokens consumed by coding/research agents while implementing ECO** (combined prompt/input and generated/output tokens). They are not human-hours, monetary prices, or the runtime token cost of analyzing an entire corpus.

They assume:
- One developer using a coding agent, with a human making architecture and acceptance decisions.
- Python CLI, local-first execution, JSON reports, and a modest initial benchmark.
- Existing libraries are used where appropriate rather than reimplementing NLP infrastructure.
- Iterative agent sessions include repository context, tests, debugging, and documentation.
- The estimates exclude the tokens needed to analyze every Gutenberg book with an LLM.

| Work package | Estimated implementation tokens |
|---|---:|
| Phase 0 — research specification and data governance | 80k–180k |
| Phase 1 — corpus ingestion and normalization | 180k–350k |
| Phase 2 — deterministic analyzer v0 | 250k–500k |
| Phase 3 — narrative/style prototype | 350k–700k |
| Phase 4 — structured LLM critic | 250k–500k |
| Phase 5 — annotation and benchmark tooling | 250k–550k |
| Phase 6 — controlled revision loop | 250k–500k |
| Phase 7 — robustness, packaging, and release | 150k–300k |
| **Total** | **1.76M–3.58M tokens** |

These are planning ranges, not measured commitments. The lower end assumes straightforward integration and limited rework; the upper end allows for debugging, schema changes, prompt calibration, and benchmark iteration. Narrative analysis and evaluation calibration are the least predictable packages.

### Token budget by type

As a rough planning split, expect:
- **Input/context tokens:** 65–80% of the total, including repository files, tool outputs, test logs, and repeated context.
- **Generated tokens:** 20–35%, including code, tests, documentation, and analysis.

Actual ratios depend heavily on the coding agent's context management and whether it re-reads large files on every iteration. Keep tasks small, ask agents to inspect only relevant modules, and summarize stable decisions in repository documentation to reduce repeated context.

### Separate runtime evaluation budget

LLM inference for the benchmark is a different cost from implementation. Estimate it from the actual passage lengths and rubric:

`runtime tokens ≈ number of evaluations × (average input tokens + average output tokens)`

For example, evaluating 500 passages once with an average of 1,500 input tokens and 400 output tokens consumes approximately 950k tokens. Two independent evaluators roughly double that amount; pairwise comparisons and chapter-context windows add more. Run a small pilot first and measure actual usage before scaling.

Deterministic analyzer runs should not consume LLM tokens. Do not send the full Gutenberg corpus to an LLM by default.

### How to track the estimate

For each implementation task, record:
- task ID and phase;
- model/provider and model version;
- input and output tokens;
- number of agent iterations;
- files changed and tests run;
- whether the task passed acceptance criteria.

After the first two milestones, replace these broad estimates with observed median and 90th-percentile token usage per task type. Report cumulative usage separately for implementation, benchmark inference, and manuscript analysis.

## 9. Recommended execution sequence

The original phases are not strictly sequential. The practical critical path is:

1. **Foundation:** Phase 0 plus the package skeleton, data model, configuration, and test harness.
2. **Useful baseline:** Phase 1 ingestion plus Phase 2 analyzer v0. Deliver a working CLI before any LLM integration.
3. **Measurement validity:** Build the human pilot and benchmark harness from Phase 5 early; do not wait until all analyzers are implemented.
4. **Interpretive layer:** Add Phase 4 critic against the fixed rubric and pilot benchmark.
5. **Narrative research:** Prototype Phase 3 only for a few carefully annotated cases; expand only if it demonstrates useful agreement with human review.
6. **Revision experiments:** Phase 6 controlled loop, initially on short passages and explicit objectives.
7. **Hardening:** Phase 7 reproducibility, docs, packaging, and held-out evaluation.

### Definition of done for ECO v0.1

- A user can install the package and analyze a Markdown/plain-text manuscript from the CLI.
- The run emits a reproducible JSON report and a readable summary.
- At least the initial length/rhythm, lexical, repetition, and basic readability metrics have tests and documented limitations.
- The report records input/configuration hashes and tool versions.
- A comparison command highlights changes between two reports.
- No composite literary-quality score or autonomous rewrite is presented as validated.


## Phase 5A — Book-level quality estimation

This is an experimental track built on top of Phase 5. Its purpose is to investigate whether ECO's measurements contain useful signal about literary quality. It must not turn the current deterministic analyzer into an unsupported universal judge.

### Targets: keep distinct

Maintain separate target variables rather than collapsing all forms of reception into one score:

1. **Literary merit** — independent human assessments using a documented rubric, ideally including qualified/experienced readers and multiple annotators.
2. **Reader reception** — reader ratings and review-derived signals, including Goodreads where data access and terms permit. Record rating count, collection date, and source; treat these as noisy, audience-dependent reception measures.
3. **Critical recognition** — curated critical assessments, scholarly reception, and literary awards. Record the evidence and its provenance; recognition is not identical to intrinsic quality.

Do not use one target as a substitute for another. Keep ratings, awards, reputation, and human rubric scores as separate columns.

### Dataset schema

Create one record per work/edition, with a stable work ID and edition/source ID. At minimum retain:

- Work ID, title, author, language, publication year/period, genre (if known), edition/translator, source, license/provenance, and word/token count.
- ECO report path, ECO version, schema version, analyzer/configuration hash, input hash, analysis date, and warnings.
- Document-level feature values and selected distributional/section-level summaries.
- Separate label fields for literary merit, reader reception, and critical recognition, each with source, collection date, sample size, confidence, and annotation/evidence provenance.
- Exclusion and comparability flags, including translation, genre, text length, incomplete report, and parsing/segmentation concerns.

The report files already committed under `reports/` are the initial analysis corpus. Build an importer over that directory rather than manually copying metrics into a spreadsheet. Keep raw reports immutable and generate a derived manifest/CSV/Parquet feature table. Do not assume every report has identical schema, enabled analyzers, language, or analysis scope.

### Feature groups and interpretation

Organize candidate predictors into interpretable groups:

| Dimension | Candidate ECO features | Caution |
|---|---|---|
| Stylistic control and rhythm | Sentence-length distributions, percentiles, variability, punctuation | No universally optimal sentence length or variance |
| Paragraph structure | Paragraph length/count distributions, dialogue ratios | Strongly affected by genre, dialogue, formatting, and edition |
| Lexical profile | MATTR, MTLD, hapax ratio, vocabulary distributions | Vocabulary richness is not precision or quality; control for text length |
| Concision and redundancy | Repeated content words, n-grams, local repetition | Repetition can be rhetorical, thematic, or character-specific |
| Readability | Language-appropriate readability measures | Readability is not literary merit; formulas are language-dependent |
| Syntax | POS/dependency distributions, clause and syntactic-complexity proxies | Parser coverage and accuracy constrain validity |
| Semantic quality (future) | Precision, coherence, metaphor/cliché quality, semantic redundancy | Requires evidence-based interpretive assessment |
| Narrative quality (future) | Continuity, progression, characterization, consistency | Requires context and human-audited labels |

Keep raw features available. Standardize or transform features only within the training pipeline, and document transformations. Avoid hard-coded assumptions that high lexical diversity, low readability, long sentences, or low repetition are inherently good.

### Baseline modeling sequence

Start with descriptive analysis and simple, interpretable baselines:

1. Inspect feature distributions, missingness, outliers, report-version compatibility, and pairwise correlations.
2. Compare feature distributions across the deliberately contrasting benchmark works; use these as diagnostic examples, not sufficient training data.
3. Establish naive baselines (mean/median target, and simple metadata-only baselines).
4. Fit regularized linear/ordinal models to establish interpretable feature relationships.
5. Only then compare tree-based models such as Random Forest or gradient boosting for nonlinear effects.
6. Use feature ablations to test whether each analyzer family adds signal beyond metadata and simpler features.
7. Keep model outputs dimension-specific where possible. If an aggregate score is explored, publish its definition, uncertainty, and limitations.

Do not begin with a neural network or manually chosen weighted sum. The initial objective is to learn whether any stable predictive relationship exists and identify confounds, not to maximize a headline score.

### Evaluation and leakage control

- Split by **author and work**, not by randomly splitting chapters or passages from the same book. Hold out authors for the primary generalization test.
- Where dataset size permits, add temporal and genre-based holdouts.
- Report Spearman rank correlation for ranking, pairwise preference accuracy, mean absolute error or ordinal agreement where appropriate, calibration/uncertainty, and confidence intervals.
- Compare against metadata-only and simple feature baselines.
- Perform subgroup/error analysis by genre, period, language, translation status, length, and author group.
- Keep a final held-out test set untouched during feature selection and model tuning.
- Evaluate against human literary-merit labels separately from reader ratings and critical-recognition proxies.
- Document label disagreement. Do not erase annotator disagreement by averaging without analysis.
- Test adversarial/contrastive cases: intentional repetition, purposeful ambiguity, simple but effective prose, difficult but accomplished prose, and verbose but weak prose.

### Dataset growth and readiness gates

Use the following as planning targets, not statistical guarantees:

| Corpus size | Intended use |
|---:|---|
| 10–20 works | Manual inspection, feature sanity checks, and hypothesis generation |
| 50–100 works | Exploratory correlations and identification of confounds |
| 200–500 works | First serious baseline models and author-held-out validation |
| 1,000+ works | More robust subgroup and generalization analysis, provided labels are adequate |

A large number of unlabelled Gutenberg texts does not replace a smaller, carefully annotated dataset. Prioritize label quality and coverage over raw book count.

### Acceptance criteria

- The reports importer produces a reproducible feature table from `reports/` and preserves report provenance.
- Literary merit, reader reception, and critical recognition remain distinct targets.
- At least one human annotation protocol and one independent label source are documented.
- Baselines are compared with metadata-only predictors and evaluated on author-held-out works.
- Performance, uncertainty, subgroup limitations, and failure cases are reported.
- ECO does not present a general-purpose numerical literary-quality score until held-out evidence supports that claim.

