# ECO implementation plan

This document turns the ECO research concept into a staged implementation roadmap. The order is deliberate: establish data provenance and evaluation criteria before building an automated revision loop.

## Guiding constraints

- No universal prose-quality score.
- Keep deterministic measurements separate from interpretive judgements.
- Keep the writing agent separate from the evaluator.
- Preserve source texts and revision history.
- Validate metrics against independent human judgements.
- Treat Goodreads ratings and other popularity signals as reception data, not direct literary-quality labels.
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
- Human annotation protocol and annotation guide.
- A curated set of passages with independent ratings and pairwise preferences.
- Controlled variants: clearer, more concise, less repetitive, rhythmically varied, over-explained, and deliberately degraded.
- Evaluation scripts for Spearman rank correlation, pairwise ranking accuracy, calibration, and subgroup analysis.
- Error analysis by genre, period, length, and author group.

**Acceptance criteria**
- Results are reported against a baseline.
- Data splits prevent author/work leakage.
- The evaluator is tested against adversarial examples, including intentional repetition and purposeful ambiguity.
- No metric is retained solely because it correlates with popularity.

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
