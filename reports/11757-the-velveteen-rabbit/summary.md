# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `08f6fcc7ad1e02f5b4191e94b3eabff6a52f427975448987e91d82ecb24b04bd`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:20:56Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The Velveteen Rabbit

- Document ID: `doc-30a593ffefc5`
- Author: Margery Williams Bianco
- Source: `11757.txt`
- Sections: 1
- Paragraphs: 96
- Tokens: 3966

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 233 | sentences | 233 |  |
| `sentence.length.mean` | 17.0215 | tokens/sentence | 233 |  |
| `sentence.length.median` | 14 | tokens/sentence | 233 |  |
| `sentence.length.stdev` | 12.3939 | tokens | 233 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 25.0, "p90": 33.0} | tokens | 233 |  |
| `sentence.length.histogram` | {"0-5": 39, "11-15": 25, "16-20": 27, "21-25": 24, "26-30": 29, "31-40": 16, "41+": 13, "6-10": 60} | sentences | 233 |  |
| `sentence.length.cv` | 0.7281 | ratio | 233 |  |
| `paragraph.count` | 96 | paragraphs | 96 |  |
| `paragraph.sentence_count.mean` | 2.4271 | sentences/paragraph | 96 |  |
| `paragraph.word_count.mean` | 41.3125 | tokens/paragraph | 96 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 96 |  |
| `dialogue.character_ratio` | 0.1373 | ratio | 96 |  |
| `lexical.token_count` | 3966 | tokens | 3966 |  |
| `lexical.type_count` | 892 | types | 892 |  |
| `lexical.type_token_ratio` | 0.2249 | ratio | 3966 |  |
| `lexical.mattr` | 0.7782 | ratio | 3966 |  |
| `lexical.mtld` | 70.5723 | tokens/factor | 3966 |  |
| `lexical.hapax_ratio` | 0.1228 | ratio | 3966 |  |
| `repetition.repeated_content_word_types` | 306 | types | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 63, "word": "rabbit"}, {"count": 38, "word": "little"}, {"count": 37, "word": "boy"}, {"count": 34, "word": "real"}, {"count": 28, "word": "said"}, {"count": 24, "word": "like"}, {"count": 21, "word": "long"}, {"count": 18, "word": "one"}, {"count": 16, "word": "time"}, {"count": 14, "word": "velveteen"}, {"count": 13, "word": "horse"}, {"count": 13, "word": "made"}, {"count": 13, "word": "quite"}, {"count": 13, "word": "skin"}, {"count": 12, "word": "fairy"}, {"count": 11, "word": "came"}, {"count": 11, "word": "close"}, {"count": 11, "word": "old"}, {"count": 11, "word": "rabbits"}, {"count": 10, "word": "bunny"}] | word-count list | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 427 | ngram types | 3966 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 36, "n": 2, "ngram": "the boy"}, {"count": 27, "n": 2, "ngram": "the little"}, {"count": 26, "n": 2, "ngram": "little rabbit"}, {"count": 23, "n": 3, "ngram": "the little rabbit"}, {"count": 18, "n": 2, "ngram": "the rabbit"}, {"count": 13, "n": 3, "ngram": "the skin horse"}, {"count": 13, "n": 2, "ngram": "skin horse"}, {"count": 13, "n": 2, "ngram": "the skin"}, {"count": 10, "n": 2, "ngram": "said the"}, {"count": 9, "n": 2, "ngram": "hind legs"}] | ngram-count list | 3966 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0781 | ratio | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.1709 | score | 3966 |  |
| `readability.flesch_kincaid_grade` | 6.855 | grade | 3966 |  |
| `readability.coleman_liau_index` | 6.5614 | grade | 3966 |  |
| `readability.automated_readability_index` | 6.846 | grade | 3966 |  |
| `readability.smog_index` | 8.4642 | grade | 219 |  |
| `syntax.clause_marker_rate` | 11.5229 | markers/100 tokens | 3966 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6561 | markers/100 tokens | 3966 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0515 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.309 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0644 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1888 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0815 | commas/sentence | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6808 | tokens/100 tokens | 3966 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 233 | sentences | 233 |  |
| `sentence.length.mean` | 17.0215 | tokens/sentence | 233 |  |
| `sentence.length.median` | 14 | tokens/sentence | 233 |  |
| `sentence.length.stdev` | 12.3939 | tokens | 233 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 25.0, "p90": 33.0} | tokens | 233 |  |
| `sentence.length.histogram` | {"0-5": 39, "11-15": 25, "16-20": 27, "21-25": 24, "26-30": 29, "31-40": 16, "41+": 13, "6-10": 60} | sentences | 233 |  |
| `sentence.length.cv` | 0.7281 | ratio | 233 |  |
| `paragraph.count` | 96 | paragraphs | 96 |  |
| `paragraph.sentence_count.mean` | 2.4271 | sentences/paragraph | 96 |  |
| `paragraph.word_count.mean` | 41.3125 | tokens/paragraph | 96 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 96 |  |
| `dialogue.character_ratio` | 0.1373 | ratio | 96 |  |
| `lexical.token_count` | 3966 | tokens | 3966 |  |
| `lexical.type_count` | 892 | types | 892 |  |
| `lexical.type_token_ratio` | 0.2249 | ratio | 3966 |  |
| `lexical.mattr` | 0.7782 | ratio | 3966 |  |
| `lexical.mtld` | 70.5723 | tokens/factor | 3966 |  |
| `lexical.hapax_ratio` | 0.1228 | ratio | 3966 |  |
| `repetition.repeated_content_word_types` | 306 | types | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 63, "word": "rabbit"}, {"count": 38, "word": "little"}, {"count": 37, "word": "boy"}, {"count": 34, "word": "real"}, {"count": 28, "word": "said"}, {"count": 24, "word": "like"}, {"count": 21, "word": "long"}, {"count": 18, "word": "one"}, {"count": 16, "word": "time"}, {"count": 14, "word": "velveteen"}, {"count": 13, "word": "horse"}, {"count": 13, "word": "made"}, {"count": 13, "word": "quite"}, {"count": 13, "word": "skin"}, {"count": 12, "word": "fairy"}, {"count": 11, "word": "came"}, {"count": 11, "word": "close"}, {"count": 11, "word": "old"}, {"count": 11, "word": "rabbits"}, {"count": 10, "word": "bunny"}] | word-count list | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 427 | ngram types | 3966 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 36, "n": 2, "ngram": "the boy"}, {"count": 27, "n": 2, "ngram": "the little"}, {"count": 26, "n": 2, "ngram": "little rabbit"}, {"count": 23, "n": 3, "ngram": "the little rabbit"}, {"count": 18, "n": 2, "ngram": "the rabbit"}, {"count": 13, "n": 3, "ngram": "the skin horse"}, {"count": 13, "n": 2, "ngram": "skin horse"}, {"count": 13, "n": 2, "ngram": "the skin"}, {"count": 10, "n": 2, "ngram": "said the"}, {"count": 9, "n": 2, "ngram": "hind legs"}] | ngram-count list | 3966 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0781 | ratio | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.1709 | score | 3966 |  |
| `readability.flesch_kincaid_grade` | 6.855 | grade | 3966 |  |
| `readability.coleman_liau_index` | 6.5614 | grade | 3966 |  |
| `readability.automated_readability_index` | 6.846 | grade | 3966 |  |
| `readability.smog_index` | 8.4642 | grade | 219 |  |
| `syntax.clause_marker_rate` | 11.5229 | markers/100 tokens | 3966 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6561 | markers/100 tokens | 3966 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0515 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.309 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0644 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1888 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0815 | commas/sentence | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6808 | tokens/100 tokens | 3966 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
