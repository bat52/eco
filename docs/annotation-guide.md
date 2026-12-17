# Human annotation protocol and rubric guide (pilot)

This guide defines the pilot human benchmark workflow. It is intentionally small
enough to pilot before building any LLM critic.

## Annotation tasks

1. **Dimension ratings** (independently, per passage): rate each rubric dimension
   on a 1–5 scale with optional abstention (`null` / `abstain: true`). Write a
   short rationale citing textual evidence for every score.
2. **Pairwise preferences** (independent of metric outputs): given two passages
   (controlled variants or matched excerpts), choose `a`, `b`, or `tie` for a
   named dimension.
3. **Context notes**: mark uncertainty and purposeful ambiguity; do not average
   disagreement away without inspection.

## Pilot rubric dimensions and anchors

| Dimension | 1 (weak/absent) | 3 (competent) | 5 (strong/distinctive) |
|---|---|---|---|
| Clarity | Referents or logic repeatedly obscure meaning | Mostly clear with isolated ambiguities | Clear and precise without flattening nuance |
| Voice | Generic or inconsistent narrative presence | Recognizable but uneven voice | Distinctive, controlled voice serving the passage |
| Originality | Clichéd phrasing/scene without fresh angle | Some fresh detail within familiar conventions | Sustained fresh imagery, structure, or insight |
| Emotional impact | Little affective engagement | Some emotional movement | Strong, earned affective effect |
| Tension | Stakes/uncertainty absent or inert | Moderate tension with uneven pacing | Compelling tension sustained through detail |
| Character credibility | Actions/voice implausible or contradictory | Plausible with minor gaps | Convincing motives, knowledge, and voice |
| Thematic depth | Themes asserted or absent | Themes present with some concrete support | Themes embodied in detail and implication |
| Overall effectiveness | Does not achieve its apparent aim | Competent but uneven | Effective and memorable within its aims |

For deterministic readability/clarity diagnostics, annotators should not see
metric values before producing independent ratings. Record abstention when the
passage lacks sufficient context.

## Protocol

- Select a pilot of a few hundred passages across authors, periods, genres, and
  controlled edits (clearer, more concise, less repetitive, rhythmically varied,
  over-explained, degraded). Synthetic smoke-test examples are not a substitute
  for human-annotated data.
- At least two readers rate independently; retain per-annotator records.
- Use pairwise preference for direct comparison tasks; randomize order and blind
  variant identity where possible.
- Group splits by author and work before development/held-out evaluation. Verify
  with `eco.benchmark.splits.check_no_leakage`.
- Report inter-rater agreement, evaluator-human rank correlation (Spearman),
  pairwise ranking accuracy, calibration (when an evaluator emits confidence),
  and error analysis by genre, period, length, and author group.
- Test adversarial cases: intentional repetition/refrain, deliberate ambiguity,
  monotone short sentences, artificially inflated vocabulary, and degraded text.
- Do not retain a metric solely because it correlates with popularity/reception.

## Annotation record fields

Benchmark annotation JSON used by `eco benchmark run`:

```json
{
  "schema_version": "0.1",
  "passages": [
    {
      "id": "p001",
      "text": "Passage text...",
      "author": "Author A",
      "work": "Work X",
      "genre": "gothic",
      "period": "19c",
      "variant": "original",
      "ratings": {"clarity": 4, "voice": 3}
    }
  ],
  "preferences": [
    {"id": "pref001", "a": "p001", "b": "p002", "preferred": "a", "dimension": "clarity"}
  ]
}
```

Keep raw annotation files under access control as needed; do not redistribute
corpus texts without checking their terms.
