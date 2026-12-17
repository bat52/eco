# AGENTS.md — Working on ECO with an LLM

This file gives coding agents and LLM assistants the context needed to **use** and **develop** ECO without breaking its research contract. Read this first, then `README.md` for user-facing behavior and `plan.md` for the staged roadmap.

## What ECO is

ECO (Literary Evaluation & Optimization) is a local-first Python research prototype for deterministic prose analysis, benchmark tooling, and evidence-first literary evaluation. The guiding rule:

> **Measure what can be measured, evaluate what must be interpreted, and never confuse the two.**

Umberto Eco is the intellectual inspiration, not a source of computable literary theory.

## Non-negotiable constraints

1. **No composite "literary quality" score.** Never collapse metrics into a single opaque score or present deterministic metrics as validated quality judgements.
2. **Separate evidence layers.** Keep text properties (deterministic metrics), human judgements (annotations/pairwise preferences), and reception/popularity (e.g. Goodreads) distinct in schemas, reports, and claims.
3. **Determinism and reproducibility.** Same input + config must produce identical normalized content and metric values (modulo timestamps/manifests). Record input hashes, config hashes, analyzer versions, warnings, and evidence references.
4. **Immutability.** `eco analyze`, `eco benchmark run`, and `eco compare --output` must never overwrite existing outputs unless `--force` is given. Reports are immutable directories; revisions get new report directories.
5. **Explicit configuration.** Language must be declared; never silently choose a language or readability formula. Unknown config keys, analyzers, or formulas are errors.
6. **Writer/evaluator separation.** The critic must not share hidden state with a writing agent; gates flag changes for human review rather than auto-editing manuscripts.
7. **Stdlib-only runtime for v0.1.** Python 3.11+, no third-party runtime dependencies. A dependency-free YAML subset parser lives in `src/eco/util/`. Do not introduce spaCy/NLTK/LLM SDKs without an explicit architectural decision; external tools belong behind provider-neutral adapters.
8. **No corpus redistribution.** `corpora/gutenberg` is a git submodule; never commit bulk texts. Check provenance/licensing terms before adding data.
9. **Unsupported-language honesty.** Readability formulas are English-only proxies; unsupported languages emit warnings and skip metrics.
10. **Evidence-first interpretation.** Any future narrative/critic finding must cite spans, mark uncertainty, and allow abstention.

## Repository map

```text
src/eco/
├── cli.py              # init / analyze / compare / corpus / benchmark / metrics
├── config.py           # typed eco.toml parsing, defaults, hashing, strict validation
├── models/             # document, analysis, annotation, revision, corpus schemas
├── ingest/             # markdown, plaintext, Gutenberg importers
├── text/               # normalization, segmentation, language support
├── analyzer/           # deterministic metric families + registry
├── narrative/          # later-phase placeholder (Phase 3)
├── critic/             # later-phase placeholder (Phase 4)
├── benchmark/          # grouped splits, correlations, calibration, runner
├── compare/            # report alignment, deltas, protected-metric gates
├── storage/            # deterministic JSON/CSV, report bundles, manifests
└── util/               # dependency-free YAML subset parser
docs/                   # dimensions, data_provenance, metrics, annotation-guide
tests/                  # unit/, integration/, fixtures/
examples/               # sample manuscript + baseline report
experiments/            # benchmark manifests (baseline.yaml)
data/                   # annotations (synthetic example), raw/processed (gitignored)
```

## Commands

Run from the repository root.

```bash
# Tests (no install required)
PYTHONPATH=src python3 -m unittest discover -s tests -v

# Or install editable
python3 -m pip install -e .

# CLI via module
PYTHONPATH=src python3 -m eco --help
PYTHONPATH=src python3 -m eco metrics
PYTHONPATH=src python3 -m eco analyze examples/sample --config examples/sample/eco.toml --output /tmp/eco-report
PYTHONPATH=src python3 -m eco compare <baseline-dir> <revision-dir> --protected sentence.length.mean --relative-tolerance 0.05
PYTHONPATH=src python3 -m eco benchmark run experiments/baseline.yaml --output /tmp/eco-bench
PYTHONPATH=src python3 -m eco corpus inspect ./corpora/gutenberg

# Submodule (if missing)
git submodule update --init --recursive
```

Exit codes matter: non-zero on invalid input/failure; `eco compare --fail-on-review` exits `3` when a protected metric needs human review. Preserve these behaviors when editing the CLI.

## How to use ECO in an LLM workflow

- Prefer deterministic CLI runs first; do not send whole books to an LLM. `eco analyze` costs zero LLM tokens.
- Use `eco metrics --json` or `docs/metrics.md` to check metric IDs, scopes, units, and caveats before citing numbers.
- Treat `summary.md` as generated from `report.json`; never hand-edit it as a source of truth.
- When proposing revisions, keep source and candidate hashes, diffs, objectives, and gate decisions in revision/annotation records. The loop may conclude "no revision justified."
- Read `docs/dimensions.md` and `docs/annotation-guide.md` before producing critic output or annotations.
- `data/annotations/pilot.example.json` is synthetic smoke-test data, not human validation labels.
- Do not claim validation, quality scores, or narrative inconsistency without independent human labels and cited evidence.

## Development workflow

1. Inspect only the relevant modules and tests; keep context small.
2. State the construct/definition being changed or added; map every metric to a documented construct.
3. Implement with clear boundaries: orchestration in `cli.py`, config in `config.py`, metric logic in `analyzer/`, persistence in `storage/`. Core data models must stay provider/tool independent.
4. Add or update tests alongside the change:
   - empty text, very short text, dialogue-heavy text, intentionally repetitive prose;
   - unknown config keys/formulas, missing language;
   - no-overwrite behavior and exit codes;
   - hash/determinism stability.
5. Run the full unittest suite before finishing.
6. Update `docs/` (and README if user-facing behavior changes) when definitions, caveats, or outputs change.
7. Report exact files changed and commands run.

## Adding a deterministic metric

- Register a stable metric ID + version, scope, unit, sample size, warnings, and evidence references.
- Document its definition/procedure, interpretation limits, confounders, and language constraints in `docs/metrics.md` (and dimensions mapping in `docs/dimensions.md`).
- Handle small-sample warnings explicitly; do not emit misleading numbers for tiny documents.
- Keep length-sensitive measures labeled as such (e.g. TTR vs MATTR/MTLD).
- Export through existing JSON/CSV/summary paths without special-casing formats.
- Do not add a cross-metric weighted "quality" aggregate.

## Benchmark, annotations, and gates

- Splits must be deterministic and grouped by author/work; keep leakage checks intact.
- Use rank correlation, pairwise accuracy, calibration, and subgroup analysis; report against baselines.
- Annotations require rubric/schema version, evaluator identity/type, model/prompt version (where applicable), dimension scores, evidence spans, rationale, confidence/abstention.
- Revision records require source/candidate hashes, diff, objective, writer metadata, evaluator results, gate decision, and human approval.
- Goodreads/popularity is reception data only, never a literary-quality label.
- Gates flag protected-metric regressions for human review; they do not silently reject or accept edits on a single number alone.

## Current stage and next steps

v0.1 baseline is implemented: ingestion, deterministic analyzers, immutable reports/CSV/summary, report compare + regression flags, pilot benchmark runner, and schemas for annotations/revisions. Narrative analysis (Phase 3), structured LLM Critic (Phase 4), and controlled revision loop (Phase 6) are intentionally deferred.

Follow the critical path in `plan.md` §9: foundation → useful baseline → measurement validity (human pilot + benchmark early) → structured critic → narrative prototypes → controlled revision → hardening. Do not start with an LLM-generated overall score or autonomous rewriting.
