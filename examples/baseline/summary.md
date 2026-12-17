# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `759073d05e6dc330f4be2556817533dd13d6ec2f17c529bab5dc28bf01c8bb75`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T20:09:44Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Chapter 1

- Document ID: `doc-acdde0eb5e52`
- Author: unknown
- Source: `chapter-01.md`
- Sections: 1
- Paragraphs: 3
- Tokens: 25

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 4.1667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 4 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 2.0344 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 2.5, "p75": 4.75, "p90": 6.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 6 |  |
| `sentence.length.cv` | 0.4883 | ratio | 6 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 8.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 3 |  |
| `dialogue.character_ratio` | 0.1278 | ratio | 3 |  |
| `lexical.token_count` | 25 | tokens | 25 |  |
| `lexical.type_count` | 22 | types | 22 |  |
| `lexical.type_token_ratio` | 0.88 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.88 | ratio | 25 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 58.3333 | tokens/factor | 25 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "rain"}] | word-count list | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 25 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.0588 | ratio | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 67.2458 | score | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 4.915 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.0256 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.8265 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.smog_index` | 7.1686 | grade | 6 | short sample: 25 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 8 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: Chapter 1

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 4.1667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 4 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 2.0344 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 2.5, "p75": 4.75, "p90": 6.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 6 |  |
| `sentence.length.cv` | 0.4883 | ratio | 6 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 8.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 3 |  |
| `dialogue.character_ratio` | 0.1278 | ratio | 3 |  |
| `lexical.token_count` | 25 | tokens | 25 |  |
| `lexical.type_count` | 22 | types | 22 |  |
| `lexical.type_token_ratio` | 0.88 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.88 | ratio | 25 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 58.3333 | tokens/factor | 25 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "rain"}] | word-count list | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 25 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.0588 | ratio | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 67.2458 | score | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 4.915 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.0256 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.8265 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.smog_index` | 7.1686 | grade | 6 | short sample: 25 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 8 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
