# ECO — Literary Evaluation & Optimization

ECO is a research prototype for evaluating prose and guiding evidence-based literary revision.

Its central premise is simple: **measure what can be measured, evaluate what must be interpreted, and never confuse the two.** ECO is not intended to reduce literary quality to a single score. It aims to combine transparent linguistic measurements, structured narrative analysis, model-assisted criticism, and human judgement.

## Project status

**Stage:** project design and initial scaffolding.

The repository currently defines the intended architecture, research questions, corpus strategy, and implementation plan. The analysis and revision tools described below are planned components, not yet implemented.

## Objectives

- Measure linguistic properties that can be operationalized: readability, lexical diversity, sentence-length distributions, syntactic patterns, repetition, and related features.
- Investigate narrative properties: continuity, causal and temporal coherence, character consistency, topic progression, and redundancy.
- Use LLMs as structured critics for qualities that resist simple measurement, such as voice, originality, emotional effect, tension, and thematic depth.
- Test whether proposed metrics correlate with independent human assessments.
- Evaluate revisions against an unchanged baseline, accepting improvements only when they do not introduce unacceptable regressions.

ECO treats popularity, readability, and literary quality as distinct concepts. For example, reader ratings can describe reception, but should not automatically be treated as ground truth for prose quality.

## Conceptual components

| Component | Responsibility |
|---|---|
| **ECO Analyzer** | Deterministic linguistic and stylistic feature extraction |
| **ECO Critic** | Structured LLM-based evaluation with evidence and explanations |
| **ECO Corpus** | Texts, metadata, annotations, and benchmark splits |
| **ECO Lab** | Controlled experiments, metric calibration, and revision benchmarks |
| **ECO Loop** | Iterative revision with independent evaluation and regression gates |

## Intended architecture

1. **Input and normalization** — ingest manuscript files, preserve chapter/section boundaries, normalize text without destroying meaningful formatting.
2. **Feature extraction** — calculate reproducible linguistic measurements and retain their underlying evidence.
3. **Narrative analysis** — extract entities, events, temporal references, topics, and continuity signals.
4. **Editorial evaluation** — ask one or more independent evaluators to assess defined dimensions using explicit rubrics and textual evidence.
5. **Revision proposal** — let a writing agent propose targeted changes rather than silently rewriting whole chapters.
6. **Acceptance gate** — compare the candidate revision with the baseline, check for regressions, and require human approval where appropriate.
7. **Experiment tracking** — store inputs, configurations, model versions, scores, rationales, and decisions so results can be reproduced.

The writing agent and evaluator should be separated. The evaluator should not simply reward the changes proposed by the writing agent.

## Planned repository layout

```text
eco/
├── README.md
├── plan.md
├── .gitmodules
├── corpora/
│   └── gutenberg/       # External Project Gutenberg corpus submodule
├── data/
│   ├── raw/             # Acquired data; normally not committed
│   ├── processed/       # Derived data; normally not committed
│   └── annotations/    # Human/model annotations; access-controlled as needed
├── docs/                # Research notes, rubrics, and methodology
├── experiments/         # Benchmark definitions and experiment configs
├── src/
│   └── eco/
│       ├── analyzer/
│       ├── critic/
│       ├── corpus/
│       ├── lab/
│       └── loop/
├── tests/
└── pyproject.toml
```

This is the target structure. Directories and modules will be added as implementation begins.

## Gutenberg corpus

ECO references the existing [pgcorpus/gutenberg](https://github.com/pgcorpus/gutenberg) project as a Git submodule. This avoids maintaining a second copy of the corpus and keeps its provenance visible.

Initialize it after cloning:

```bash
git clone --recurse-submodules https://github.com/bat52/eco.git
# Or, if already cloned:
git submodule update --init --recursive
```

The upstream project provides tooling and resources for working with a standardized Project Gutenberg corpus. Consult its README, metadata, and licensing/provenance information before acquiring or redistributing any texts. ECO should not commit a bulk copy of the corpus.

## Benchmark strategy

The benchmark should distinguish at least three different targets:

1. **Linguistic properties** — measurable characteristics of the text.
2. **Expert or reader judgements** — assessments of literary or reading qualities.
3. **Reception and popularity** — ratings, reviews, and readership signals.

Potential sources to investigate:

- **Project Gutenberg Corpus** — a large, structured source of public-domain texts for quantitative language analysis. See the [upstream repository](https://github.com/pgcorpus/gutenberg) and the paper [A standardized Project Gutenberg corpus for statistical analysis of natural language and quantitative linguistics](https://arxiv.org/abs/1812.08092).
- **A Matter of Perspective** — a dataset described as containing literary novels and quality judgements; investigate its annotation protocol, access conditions, and suitability before adopting it.
- **CLEAR readability corpus** — a possible source for human readability assessments.
- **Goodreads Book Graph** — potentially useful for reader reception and book-level ratings, subject to its access and usage restrictions. Goodreads ratings must not be presented as direct labels for prose quality.

A robust evaluation should split data by author and work, not randomly by passage alone, to reduce leakage. Where possible, match editions and record the provenance of every text and annotation.

## Evaluation principles

- Do not collapse all dimensions into one opaque quality score.
- Report metric definitions, units, uncertainty, and known failure modes.
- Use human pairwise judgements where absolute ratings are unreliable.
- Measure agreement with human assessments using rank correlation and pairwise accuracy.
- Test across genres, periods, and author groups.
- Include adversarial examples: repetitive prose that is intentional, short-sentence monotony, artificially inflated lexical diversity, deliberate ambiguity, and stylistic variation.
- Preserve the original text and make every proposed revision reviewable and reversible.

## Initial tooling candidates

The first implementation can be a Python CLI. Candidate libraries include:

- [spaCy](https://spacy.io/) for linguistic processing and entity analysis.
- [textstat](https://github.com/textstat/textstat) for readability measures.
- [lexicalrichness](https://github.com/LSYS/lexicalrichness) for lexical diversity measures.
- [LanguageTool](https://languagetool.org/) for grammar and style diagnostics.
- [scikit-learn](https://scikit-learn.org/) for statistical analysis and baseline models.

These are candidates, not fixed dependencies. Each metric should be justified by the research question it supports.

## Contributing and research discipline

ECO is experimental. Claims about evaluation quality should be supported by benchmark results, not by the apparent sophistication of a metric or an LLM explanation.

Before adding a metric or evaluator:
1. State what construct it is intended to measure.
2. Define its observable evidence and limitations.
3. Specify how it will be validated.
4. Test for failure cases and unintended incentives.

See [plan.md](plan.md) for the implementation roadmap.

## License

No project license has been selected yet. Until one is added, do not assume that the repository grants permission to reuse its contents. Corpus materials remain subject to their own provenance and licensing terms.
