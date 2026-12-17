# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `47be4da61a5a89e52a3fc1fcb5ec5c4be9eff22d9ea97455d3324b4f83811b91`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:22:16Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Redburn. His First Voyage

- Document ID: `doc-560fab647d73`
- Author: Herman Melville
- Source: `8118.txt`
- Sections: 1
- Paragraphs: 1789
- Tokens: 118973

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3989 | sentences | 3989 |  |
| `sentence.length.mean` | 29.8253 | tokens/sentence | 3989 |  |
| `sentence.length.median` | 27 | tokens/sentence | 3989 |  |
| `sentence.length.stdev` | 20.7478 | tokens | 3989 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 15.0, "p75": 39.0, "p90": 54.0} | tokens | 3989 |  |
| `sentence.length.histogram` | {"0-5": 267, "11-15": 396, "16-20": 443, "21-25": 446, "26-30": 466, "31-40": 711, "41+": 914, "6-10": 346} | sentences | 3989 |  |
| `sentence.length.cv` | 0.6956 | ratio | 3989 |  |
| `paragraph.count` | 1789 | paragraphs | 1789 |  |
| `paragraph.sentence_count.mean` | 2.2297 | sentences/paragraph | 1789 |  |
| `paragraph.word_count.mean` | 66.5025 | tokens/paragraph | 1789 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1699 | ratio | 1789 |  |
| `dialogue.character_ratio` | 0.0696 | ratio | 1789 |  |
| `lexical.token_count` | 118973 | tokens | 118973 |  |
| `lexical.type_count` | 12157 | types | 12157 |  |
| `lexical.type_token_ratio` | 0.1022 | ratio | 118973 |  |
| `lexical.mattr` | 0.812 | ratio | 118973 |  |
| `lexical.mtld` | 97.3162 | tokens/factor | 118973 |  |
| `lexical.hapax_ratio` | 0.0507 | ratio | 118973 |  |
| `repetition.repeated_content_word_types` | 5975 | types | 56547 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 442, "word": "one"}, {"count": 381, "word": "like"}, {"count": 322, "word": "upon"}, {"count": 304, "word": "old"}, {"count": 283, "word": "now"}, {"count": 248, "word": "little"}, {"count": 235, "word": "said"}, {"count": 211, "word": "though"}, {"count": 209, "word": "thought"}, {"count": 199, "word": "must"}, {"count": 194, "word": "harry"}, {"count": 194, "word": "man"}, {"count": 194, "word": "much"}, {"count": 193, "word": "sailors"}, {"count": 191, "word": "every"}, {"count": 191, "word": "never"}, {"count": 190, "word": "sea"}, {"count": 188, "word": "time"}, {"count": 181, "word": "ship"}, {"count": 178, "word": "last"}] | word-count list | 56547 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 16848 | ngram types | 118973 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 139, "n": 2, "ngram": "like a"}, {"count": 125, "n": 2, "ngram": "at last"}, {"count": 121, "n": 2, "ngram": "one of"}, {"count": 107, "n": 2, "ngram": "the captain"}, {"count": 104, "n": 2, "ngram": "a little"}, {"count": 103, "n": 2, "ngram": "the sailors"}, {"count": 98, "n": 2, "ngram": "i thought"}, {"count": 98, "n": 2, "ngram": "the ship"}, {"count": 84, "n": 2, "ngram": "upon the"}, {"count": 84, "n": 2, "ngram": "used to"}] | ngram-count list | 118973 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0419 | ratio | 56547 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.0501 | score | 118938 |  |
| `readability.flesch_kincaid_grade` | 13.2977 | grade | 118938 |  |
| `readability.coleman_liau_index` | 8.729 | grade | 118938 |  |
| `readability.automated_readability_index` | 14.5128 | grade | 118938 |  |
| `readability.smog_index` | 13.0677 | grade | 3829 |  |
| `syntax.clause_marker_rate` | 10.8235 | markers/100 tokens | 118973 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.19 | markers/100 tokens | 118973 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1554 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1193 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0755 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0722 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8513 | commas/sentence | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9876 | tokens/100 tokens | 118973 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3989 | sentences | 3989 |  |
| `sentence.length.mean` | 29.8253 | tokens/sentence | 3989 |  |
| `sentence.length.median` | 27 | tokens/sentence | 3989 |  |
| `sentence.length.stdev` | 20.7478 | tokens | 3989 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 15.0, "p75": 39.0, "p90": 54.0} | tokens | 3989 |  |
| `sentence.length.histogram` | {"0-5": 267, "11-15": 396, "16-20": 443, "21-25": 446, "26-30": 466, "31-40": 711, "41+": 914, "6-10": 346} | sentences | 3989 |  |
| `sentence.length.cv` | 0.6956 | ratio | 3989 |  |
| `paragraph.count` | 1789 | paragraphs | 1789 |  |
| `paragraph.sentence_count.mean` | 2.2297 | sentences/paragraph | 1789 |  |
| `paragraph.word_count.mean` | 66.5025 | tokens/paragraph | 1789 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1699 | ratio | 1789 |  |
| `dialogue.character_ratio` | 0.0696 | ratio | 1789 |  |
| `lexical.token_count` | 118973 | tokens | 118973 |  |
| `lexical.type_count` | 12157 | types | 12157 |  |
| `lexical.type_token_ratio` | 0.1022 | ratio | 118973 |  |
| `lexical.mattr` | 0.812 | ratio | 118973 |  |
| `lexical.mtld` | 97.3162 | tokens/factor | 118973 |  |
| `lexical.hapax_ratio` | 0.0507 | ratio | 118973 |  |
| `repetition.repeated_content_word_types` | 5975 | types | 56547 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 442, "word": "one"}, {"count": 381, "word": "like"}, {"count": 322, "word": "upon"}, {"count": 304, "word": "old"}, {"count": 283, "word": "now"}, {"count": 248, "word": "little"}, {"count": 235, "word": "said"}, {"count": 211, "word": "though"}, {"count": 209, "word": "thought"}, {"count": 199, "word": "must"}, {"count": 194, "word": "harry"}, {"count": 194, "word": "man"}, {"count": 194, "word": "much"}, {"count": 193, "word": "sailors"}, {"count": 191, "word": "every"}, {"count": 191, "word": "never"}, {"count": 190, "word": "sea"}, {"count": 188, "word": "time"}, {"count": 181, "word": "ship"}, {"count": 178, "word": "last"}] | word-count list | 56547 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 16848 | ngram types | 118973 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 139, "n": 2, "ngram": "like a"}, {"count": 125, "n": 2, "ngram": "at last"}, {"count": 121, "n": 2, "ngram": "one of"}, {"count": 107, "n": 2, "ngram": "the captain"}, {"count": 104, "n": 2, "ngram": "a little"}, {"count": 103, "n": 2, "ngram": "the sailors"}, {"count": 98, "n": 2, "ngram": "i thought"}, {"count": 98, "n": 2, "ngram": "the ship"}, {"count": 84, "n": 2, "ngram": "upon the"}, {"count": 84, "n": 2, "ngram": "used to"}] | ngram-count list | 118973 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0419 | ratio | 56547 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.0501 | score | 118938 |  |
| `readability.flesch_kincaid_grade` | 13.2977 | grade | 118938 |  |
| `readability.coleman_liau_index` | 8.729 | grade | 118938 |  |
| `readability.automated_readability_index` | 14.5128 | grade | 118938 |  |
| `readability.smog_index` | 13.0677 | grade | 3829 |  |
| `syntax.clause_marker_rate` | 10.8235 | markers/100 tokens | 118973 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.19 | markers/100 tokens | 118973 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1554 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1193 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0755 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0722 | ratio | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8513 | commas/sentence | 3989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9876 | tokens/100 tokens | 118973 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
