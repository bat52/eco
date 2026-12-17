# Dataset provenance, permitted use, and benchmark targets

ECO treats provenance as part of the data model. No corpus material is committed
to this repository by default; inputs are referenced by path and SHA-256 hash in
analysis manifests. Verify the current upstream terms and your local jurisdiction
before acquiring, redistributing, or publishing any dataset.

## Dataset assessment

| Dataset | Intended role | Provenance / access | License and redistribution notes | Suitability decision |
|---|---|---|---|---|
| Project Gutenberg corpus (`pgcorpus/gutenberg`) | Reference text distributions, ingestion tests, and a source of public-domain prose | Git submodule at `corpora/gutenberg` from `https://github.com/pgcorpus/gutenberg.git`; upstream tooling and metadata | Upstream repository code/metadata has its own license; individual e-texts carry Project Gutenberg terms/trademark rules and vary by jurisdiction. Do not commit bulk corpus data or redistribute outside applicable terms. Check upstream README and each text's header. | Suitable as a text/reference corpus. It does **not** supply literary-quality labels. |
| *A Matter of Perspective* | Candidate human literary-quality judgement benchmark | External dataset; access conditions, annotation protocol, and license must be verified before acquisition | Not bundled. Do not redistribute until license and access terms are confirmed. | Candidate only; assess protocol, genre coverage, annotator reliability, and leakage before adopting. |
| CLEAR readability corpus | Candidate human readability judgements | External corpus; inspect current distribution and license terms | Not bundled. Readability labels are not literary-quality labels. Check redistribution terms. | Candidate for readability calibration only, not overall prose quality. |
| Goodreads Book Graph | Reader reception / popularity signals | External dataset/API snapshots subject to Goodreads/upstream terms | Not bundled. Ratings and review counts reflect reception, recommenders, and readership, not direct literary quality. Check API/dataset usage and redistribution restrictions. | Reception data only; never use raw ratings as ground-truth prose-quality labels. |
| FabulaNet Literary Quality Dataset / Chicago Corpus | External research comparison dataset for Phase 5B (reception, recognition, canonisation proxies and published linguistic measures) | CLARIN-DK-UCPH Centre Repository handle `20.500.12115/56`; workbook `CHICAGO_MEASURES_FEB24.xlsx`; companion documentation at `centre-for-humanities-computing/chicago_corpus` | CLARIN dataset record states CC BY-NC-ND 4.0. Treat as non-redistributable by default: do not commit the workbook, underlying novel texts, or bulk derived tables. Scripts download from the official source or accept a user-supplied file; raw cache stays gitignored. Targets are reception/recognition proxies, not human literary-merit labels. | Separate Phase 5B experiment only (`experiments/fabulanet/`); not committed to the repository and not a production ECO corpus. |
| Local manuscript inputs | User-owned prose for deterministic analysis and revision experiments | Supplied by the user at runtime; hashes recorded in manifests | User must own or have permission to process the text. Do not publish reports containing long excerpts without permission. | Primary v0.1 input. |

## Benchmark target taxonomy

ECO keeps three benchmark targets separate in schema and reporting:

1. **Text properties** — deterministic, reproducible measurements of the text
   itself (sentence length distributions, lexical diversity, repetition, heuristic
   syntax, readability proxies).
2. **Human judgements** — independent reader/expert ratings or pairwise
   preferences collected under an explicit annotation guide, with disagreement
   reported.
3. **Reader reception** — popularity, ratings, reviews, sales, or download
   counts. These are contextual reception signals, never direct quality labels.

For book-level quality estimation (Phase 5A), the label schema makes this
separation explicit as three distinct targets: `literary_merit` (independent
human rubric assessments), `reader_reception` (ratings/review signals), and
`critical_recognition` (curated criticism, scholarship, and awards). See
[book-quality-estimation.md](book-quality-estimation.md) for the schema,
protocol requirements, and baseline evaluation. The example file
`data/annotations/book_labels.example.json` contains only catalogue metadata and
intentionally null labels.

## Corpus manifest format

`eco.models.corpus` defines the JSON corpus manifest schema used to record
text provenance without committing corpus files. Each entry records `id`,
`work`, `author` (optional but explicit), `edition` (optional), `language`,
`source`, `source_type`, `source_sha256`, `license`, `provenance`,
`access_conditions`, `redistribution_allowed`, `notes`, and free-form `metadata`.
`load_corpus_manifest`/`write_corpus_manifest` validate required provenance
fields, and `CorpusManifest.audit()` reports duplicate source hashes and
same-work/edition groups that need human review before ingestion or splitting.

```json
{
  "schema_version": "0.1",
  "entries": [
    {
      "id": "pg-1342",
      "work": "Pride and Prejudice",
      "author": "Jane Austen",
      "edition": "Project Gutenberg eBook #1342",
      "language": "en",
      "source": "corpora/gutenberg/.../1342.txt",
      "source_type": "file",
      "source_sha256": "<64 hex chars>",
      "license": "Project Gutenberg terms; verify local jurisdiction",
      "provenance": "Project Gutenberg eBook #1342",
      "access_conditions": "Check upstream terms before redistribution",
      "redistribution_allowed": null,
      "notes": ""
    }
  ]
}
```

## On-demand Gutenberg lookup cache

`eco -title ... -author ...` first searches local paths (`data/raw` and
`corpora/gutenberg` by default). If nothing matches and the user did not pass
`-offline` or an explicit `-search` path, it may consult the Project Gutenberg
catalog (`pg_catalog.csv`, cached under gitignored `data/cache/`), download the
matching public-domain e-text into gitignored `data/raw/`, or extract a matching
section heading from a collection into a separate excerpt file. Extracted and
downloaded inputs carry source URL, edition/source eBook ID, license, and notes
in their header; their exact bytes and SHA-256 hash are recorded in the analysis
manifest like any other local input. This cache is for local analysis only and
must not be committed or redistributed, and `-offline` disables the network
fallback entirely.

## Phase 0 corpus governance checklist

- [ ] Record dataset version, retrieval date, source URL/hash, and license.
- [ ] Confirm access conditions and redistribution restrictions before committing data.
- [ ] Record annotation protocol, annotator identity/type, and compensation/consent where applicable.
- [ ] Keep author/work groups disjoint across train/validation/test splits.
- [ ] Treat popularity signals as reception data only.
- [ ] Store provenance notes for every imported text and every processed derivative.
- [ ] Do not commit raw or processed corpus bulk data unless explicitly permitted.

## Submodule initialization check

After cloning, run:

```bash
git submodule update --init --recursive
eco corpus inspect ./corpora/gutenberg
```

`eco corpus inspect` does not modify the corpus; it reports initialized status,
text counts, detected Gutenberg metadata, languages, and top authors. An
uninitialized or missing checkout exits with a non-zero status and prints the
submodule initialization command.
