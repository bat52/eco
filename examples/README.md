# Example sample and baseline report

`sample/` is a tiny synthetic ECO project created with `eco init` and an example
Markdown manuscript. `baseline/` is the report bundle produced by:

```bash
eco analyze examples/sample --config examples/sample/eco.toml --output examples/baseline
```

The sample is intentionally small and was inspected to verify normalization,
chapter/paragraph/sentence segmentation, dialogue detection, and report output.
Short-text warnings (for example MATTR fallback and readability `min_words`) are
expected and deliberately retained in the report. The report is a baseline
demonstration, not a benchmark validation dataset.
