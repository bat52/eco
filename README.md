# ECO — Literary Evaluation & Optimization

ECO is a research prototype for evaluating prose and guiding evidence-based literary revision.

Its central premise is simple: **measure what can be measured, evaluate what must be interpreted, and never confuse the two.** ECO is not intended to reduce literary quality to a single score. It combines transparent deterministic linguistic measurements with the schemas and benchmark tooling needed for structured narrative analysis, model-assisted criticism, and human judgement.

## Inspiration

The project takes its name and intellectual inspiration from **[Umberto Eco](https://en.wikipedia.org/wiki/Umberto_Eco)**, the Italian novelist, literary critic, and semiotician. His work explored how texts create meaning through language, structure, interpretation, and the knowledge readers bring to them.

ECO is not an attempt to turn Eco's theories into metrics, nor to claim that literary quality can be computed. The name instead reflects the project's guiding tension: close, systematic attention to the features of a text, combined with respect for interpretation and the limits of formal analysis.

## Project status

**Stage:** ECO v0.1 baseline implemented.

The repository now provides a reproducible local analysis tool:

- Plain-text, Markdown, and Project Gutenberg ingestion with chapter/paragraph/sentence boundaries.
- A corpus manifest schema with provenance fields, duplicate-source checks, and edition-matching review.
- Deterministic sentence/rhythm, paragraph/dialogue, lexical, repetition, readability (English), heuristic syntax, and LAMP-inspired editorial screening measurements.
- Immutable JSON reports, CSV metric exports, and human-readable summaries with input/config hashes and tool metadata.
- A report comparison command with neutral deltas and protected-metric regression flags for human review.
- A pilot benchmark runner with deterministic grouped author/work splits, Spearman correlations, pairwise ranking accuracy, calibration helpers, subgroup analysis, and leakage checks.
- Phase 5A book-level tooling: a report importer that builds a provenance-preserving feature table from `reports/`, separate literary-merit/reader-reception/critical-recognition label schemas, and author-held-out baseline evaluation against metadata-only and naive baselines.
- Annotation and revision-record schemas reserved for the critic/revision phases; autonomous rewriting and composite literary-quality scoring are intentionally not implemented.

See [plan.md](plan.md) for the full staged research roadmap and [docs/](docs/) for construct definitions, dataset provenance, metric limitations, and the human annotation guide.

## Install and test

ECO v0.1 uses only the Python standard library (Python 3.11+).

```bash
python3 -m pip install -e .
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

If you do not install the package, replace `eco` in the examples below with
`PYTHONPATH=src python3 -m eco` or run the source-checkout wrapper `python3 eco.py`.

## Command-line usage

```bash
# Analyze a local text by title and author (searches data/raw and corpora/gutenberg)
python3 eco.py -title "Irene Iddesleigh" -author "Amanda McKittrick Ros"
# Installed equivalent, with optional overrides:
eco -title "Eveline" -author "James Joyce" -language en -output reports/eveline

# Scaffold a manuscript project (eco.toml, manuscript/, reports/, experiments/)
eco init ./my-manuscript --language en --name my-manuscript

# Analyze Markdown/plain-text files (writes to ./reports/baseline in the cwd by default;
# refuses to overwrite existing reports)
eco analyze ./my-manuscript --config ./my-manuscript/eco.toml
# Or choose an explicit output directory:
eco analyze ./my-manuscript --config ./my-manuscript/eco.toml --output ./my-manuscript/reports/baseline

# Include paragraph-level measurements when desired
eco analyze ./my-manuscript --config ./my-manuscript/eco.toml \
  --output ./my-manuscript/reports/baseline --include-paragraphs

# Compare two immutable reports and optionally flag protected-metric changes
eco compare ./my-manuscript/reports/baseline ./my-manuscript/reports/revision \
  --protected sentence.length.mean --relative-tolerance 0.05

# Inspect the optional Project Gutenberg corpus submodule
eco corpus inspect ./corpora/gutenberg

# Run an experiment manifest (default: ./reports/benchmark-baseline in the cwd)
eco benchmark run experiments/baseline.yaml
# Or choose an explicit output directory:
eco benchmark run experiments/baseline.yaml --output ./reports/benchmark-baseline

# Build a book-level feature table from immutable reports (label join optional)
eco dataset build reports \
  --labels data/annotations/book_labels.example.json \
  --output data/processed/book-dataset

# Evaluate dimension-specific baselines on author-held-out works
eco dataset evaluate data/processed/book-dataset \
  --target literary_merit --output /tmp/eco-quality-eval

# Inspect the metric registry and construct mapping
eco metrics
eco metrics --json
```

All commands return non-zero exit codes for invalid input or failed processing. `eco analyze`, `eco benchmark run`, and `eco compare --output` never overwrite existing output unless `--force` is explicitly supplied. `eco compare --fail-on-review` exits 3 when a protected-metric flag requires human review.

### Analyze a local text by title and author

`-title` and `-author` are a shortcut for finding a local Gutenberg/plain-text
file and running the normal deterministic analysis with default configuration:

```bash
python3 eco.py -title "Eveline" -author "James Joyce"
# Optional: choose search roots, config, output directory, or language
python3 eco.py -title "Eveline" -author "James Joyce" \
  -search ./data/raw -language en -output reports/eveline
```

Search defaults to `data/raw` and `corpora/gutenberg` relative to the current
working directory; pass `-search` (repeatable) to replace them. Matching uses
Gutenberg/front-matter title and author metadata, then filename fallbacks, and
allows a unique close title match for typos or a main title without its subtitle
(e.g. *Bartleby, the scrivener* for *Bartleby, the Scrivener: A Story of
Wall-Street*). Ambiguous matches are an error, not a silent choice. Language comes from the configuration, `-language`, or explicit
source metadata (`Language: English` → `en`); otherwise ECO fails rather than
silently choosing a language. Reports default to `reports/<title-slug>` and
follow the same no-overwrite rule as `eco analyze` (`-force` to overwrite).

When nothing local matches and `-search` was not set, ECO falls back to the
Project Gutenberg catalog and downloads the matching text into the gitignored
`data/raw/` cache. Works that are collections are searched for a matching
section heading, so a story such as *Eveline* can be resolved from *Dubliners*
(Project Gutenberg eBook #2814) and saved as a provenance-recorded excerpt.
Downloaded/excerpted inputs include source URL, edition, license, and extraction
notes in their Gutenberg-style header. Pass `-offline` to disable this fallback;
explicit `-search` paths are always local-only.

### Report outputs

By default `eco analyze` writes a report directory to `reports/baseline` relative
to the current working directory; `eco benchmark run` defaults to
`reports/benchmark-<manifest-name>`. Use `--output` to choose another directory.

`eco analyze` writes a report directory containing:

- `report.json` — canonical machine-readable report: manifest, document/section/paragraph results, metric definitions/IDs, warnings, evidence references.
- `summary.md` — human-readable summary generated from the stored report, including distributions and caveats.
- `metrics.csv` — flat tabular export of scalar and JSON-compressed metric values.

A report manifest records ECO/schema versions, input SHA-256 hashes, combined input hash, effective configuration and config hash, language, enabled analyzers, resources, dependency versions, and UTC timestamp.

### Configuration

`eco init` creates a documented `eco.toml`. Language must be declared explicitly; ECO does not silently choose a language or readability formula. Unknown keys, unknown analyzers/formulas, and missing language are errors.

```toml
[project]
name = "my-manuscript"
language = "en"

[analysis]
enabled_analyzers = ["sentence", "paragraph", "lexical", "repetition", "readability", "syntax", "lamp"]
excluded_metrics = []

[lexical]
mattr_window = 50
mtld_threshold = 0.72
top_content_words = 20

[repetition]
ngram_min = 2
ngram_max = 3
ngram_min_count = 2
window_tokens = 30
max_examples = 10

[readability]
formulas = ["flesch_reading_ease", "flesch_kincaid_grade", "coleman_liau_index", "automated_readability_index", "smog_index"]
min_words = 30

[report]
include_section_results = true
include_paragraph_results = false

[compare]
protected_metrics = []
relative_tolerance = 0.05
absolute_tolerance = 0.0
```

## Conceptual components

| Component | Responsibility | v0.1 status |
|---|---|---|
| **ECO Analyzer** | Deterministic linguistic and stylistic feature extraction | Implemented baseline |
| **ECO Corpus** | Texts, metadata, manifests, annotations, grouped splits | Ingestion, manifest schema, splits implemented |
| **ECO Lab** | Benchmark manifests, correlation/pairwise tooling, subgroup analysis, book-level feature table and baselines | Implemented pilot tooling |
| **ECO Critic** | Structured evidence-first LLM/human evaluation | Schemas defined; model integration deferred |
| **ECO Loop** | Controlled revision proposals, independent evaluation, regression gates, human approval | Revision/gate records defined; autonomous loop deferred |

## Deliberate boundaries in v0.1

- No composite “literary quality” score.
- Readability formulas are English-only proxies with heuristic syllables; unsupported languages emit warnings and skip them.
- Syntax measurements are conservative English keyword/suffix diagnostics, not parser-accurate POS or dependency analyses.
- Narrative/character consistency analysis is deferred to Phase 3; no automatic inconsistency assertions are made.
- LLM criticism and revision proposals are deferred until the deterministic baseline and human benchmark protocol are stable.
- Goodreads ratings and other popularity signals are reception data, not literary-quality labels.
- Deterministic measurements are never treated as validated literary-quality judgements; validation requires independent human labels.

## Repository layout

```text
eco/
├── README.md
├── plan.md
├── pyproject.toml
├── docs/
│   ├── dimensions.md          # Phase 0 constructs/operational definitions/limitations
│   ├── data_provenance.md     # dataset suitability, licenses, benchmark targets
│   ├── metrics.md             # metric registry summary and known biases
│   ├── annotation-guide.md    # human pilot protocol and rubric anchors
│   └── book-quality-estimation.md # Phase 5A importer, labels, baselines, leakage control
├── experiments/
│   └── baseline.yaml          # smoke-test benchmark manifest
├── data/
│   ├── annotations/           # example/synthetic annotations (not validation data)
│   ├── raw/                   # acquired data; normally not committed
│   └── processed/             # derived data; normally not committed
├── examples/                  # small sample manuscript and baseline report
├── src/eco/
│   ├── cli.py                 # init/analyze/compare/corpus/benchmark/dataset/metrics
│   ├── config.py              # typed eco.toml configuration and hashing
│   ├── models/                # document, analysis, annotation, revision, corpus
│   ├── ingest/                # markdown, plaintext, Gutenberg importers
│   ├── text/                  # normalization, segmentation, language support
│   ├── analyzer/              # deterministic metric families + registry
│   ├── narrative/             # later phase placeholder
│   ├── critic/                # later phase placeholder
│   ├── benchmark/             # grouped splits, metrics, benchmark runner, book-level dataset/evaluation
│   ├── compare/               # report alignment and regression gates
│   ├── storage/               # deterministic JSON/CSV, manifests, report bundles
│   └── util/                  # dependency-free YAML subset parser
└── tests/
    ├── unit/
    ├── integration/
    └── fixtures/
```

## Gutenberg corpus

ECO references the existing [pgcorpus/gutenberg](https://github.com/pgcorpus/gutenberg) project as a Git submodule at `corpora/gutenberg`. This avoids maintaining a second copy of the corpus and keeps provenance visible. Do not commit a bulk copy of the corpus.

Initialize it after cloning and check it with ECO:

```bash
git clone --recurse-submodules https://github.com/bat52/eco.git
# Or, if already cloned:
git submodule update --init --recursive
eco corpus inspect ./corpora/gutenberg
```

`eco corpus inspect` reports initialized status, text counts, detected metadata, languages, and top authors without modifying the checkout. Consult the upstream README, metadata, and licensing/provenance terms before acquiring or redistributing any texts.

## Benchmark strategy

ECO keeps three targets separate in schema and reporting:

1. **Text properties** — deterministic measurements of the text.
2. **Human judgements** — independent reader/expert ratings and pairwise preferences under an explicit guide.
3. **Reception and popularity** — ratings, reviews, or readership signals. Goodreads Book Graph is assessed as reception data only and is not bundled.

The benchmark runner uses deterministic splits grouped so authors and works do not leak across splits, checks for leakage, computes Spearman rank correlations with human ratings, pairwise preference accuracy with configurable metric directions, subgroup analysis by genre/period/variant/length/etc., and provides calibration/error helpers for evaluator validation. The example annotation set in `data/annotations/pilot.example.json` is synthetic smoke-test data, not human validation.

## Evaluation principles

- Do not collapse all dimensions into one opaque quality score.
- Report metric definitions, units, uncertainty, and known failure modes.
- Use human pairwise judgements where absolute ratings are unreliable.
- Measure agreement with human assessments using rank correlation and pairwise accuracy.
- Test across genres, periods, and author groups.
- Include adversarial examples: intentional repetition, short-sentence monotony, artificially inflated lexical diversity, deliberate ambiguity, and stylistic variation.
- Preserve original texts and revision history; gates flag changes for human review rather than silently editing manuscripts.

## License

No project license has been selected yet. Until one is added, do not assume that the repository grants permission to reuse its contents. Corpus materials remain subject to their own provenance and licensing terms.
