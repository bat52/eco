# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `4e03746b6be852bab7aa4efac6813138814692711986db2cf0deeb105e2ad137`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:22:08Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The Gift of the Magi

- Document ID: `doc-55f8cb80eba7`
- Author: O. Henry
- Source: `7256.txt`
- Sections: 1
- Paragraphs: 47
- Tokens: 2081

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 155 | sentences | 155 |  |
| `sentence.length.mean` | 13.4258 | tokens/sentence | 155 |  |
| `sentence.length.median` | 11 | tokens/sentence | 155 |  |
| `sentence.length.stdev` | 8.4127 | tokens | 155 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.0, "p75": 18.0, "p90": 25.6} | tokens | 155 |  |
| `sentence.length.histogram` | {"0-5": 28, "11-15": 35, "16-20": 20, "21-25": 15, "26-30": 10, "31-40": 5, "41+": 1, "6-10": 41} | sentences | 155 |  |
| `sentence.length.cv` | 0.6266 | ratio | 155 |  |
| `paragraph.count` | 47 | paragraphs | 47 |  |
| `paragraph.sentence_count.mean` | 3.2979 | sentences/paragraph | 47 |  |
| `paragraph.word_count.mean` | 44.2766 | tokens/paragraph | 47 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2766 | ratio | 47 |  |
| `dialogue.character_ratio` | 0.1707 | ratio | 47 |  |
| `lexical.token_count` | 2081 | tokens | 2081 |  |
| `lexical.type_count` | 762 | types | 762 |  |
| `lexical.type_token_ratio` | 0.3662 | ratio | 2081 |  |
| `lexical.mattr` | 0.8154 | ratio | 2081 |  |
| `lexical.mtld` | 89.8485 | tokens/factor | 2081 |  |
| `lexical.hapax_ratio` | 0.248 | ratio | 2081 |  |
| `repetition.repeated_content_word_types` | 159 | types | 1019 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "jim"}, {"count": 18, "word": "della"}, {"count": 14, "word": "hair"}, {"count": 10, "word": "said"}, {"count": 8, "word": "just"}, {"count": 8, "word": "like"}, {"count": 8, "word": "look"}, {"count": 7, "word": "christmas"}, {"count": 7, "word": "now"}, {"count": 7, "word": "watch"}, {"count": 6, "word": "flat"}, {"count": 6, "word": "gifts"}, {"count": 6, "word": "looked"}, {"count": 6, "word": "made"}, {"count": 6, "word": "one"}, {"count": 6, "word": "present"}, {"count": 6, "word": "two"}, {"count": 6, "word": "went"}, {"count": 5, "word": "beautiful"}, {"count": 5, "word": "buy"}] | word-count list | 1019 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 107 | ngram types | 2081 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "my hair"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "james dillingham"}, {"count": 4, "n": 2, "ngram": "like a"}, {"count": 4, "n": 2, "ngram": "look at"}, {"count": 4, "n": 2, "ngram": "the door"}, {"count": 4, "n": 2, "ngram": "the magi"}, {"count": 3, "n": 3, "ngram": "and eighty-seven cents"}, {"count": 3, "n": 3, "ngram": "dollar and eighty-seven"}, {"count": 3, "n": 3, "ngram": "james dillingham young"}] | ngram-count list | 2081 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0618 | ratio | 1019 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.8178 | score | 2071 |  |
| `readability.flesch_kincaid_grade` | 5.768 | grade | 2071 |  |
| `readability.coleman_liau_index` | 6.6519 | grade | 2071 |  |
| `readability.automated_readability_index` | 5.074 | grade | 2071 |  |
| `readability.smog_index` | 9.0256 | grade | 153 |  |
| `syntax.clause_marker_rate` | 9.1302 | markers/100 tokens | 2081 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9313 | markers/100 tokens | 2081 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0581 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5419 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0645 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0387 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6645 | commas/sentence | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5858 | tokens/100 tokens | 2081 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 155 | sentences | 155 |  |
| `sentence.length.mean` | 13.4258 | tokens/sentence | 155 |  |
| `sentence.length.median` | 11 | tokens/sentence | 155 |  |
| `sentence.length.stdev` | 8.4127 | tokens | 155 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.0, "p75": 18.0, "p90": 25.6} | tokens | 155 |  |
| `sentence.length.histogram` | {"0-5": 28, "11-15": 35, "16-20": 20, "21-25": 15, "26-30": 10, "31-40": 5, "41+": 1, "6-10": 41} | sentences | 155 |  |
| `sentence.length.cv` | 0.6266 | ratio | 155 |  |
| `paragraph.count` | 47 | paragraphs | 47 |  |
| `paragraph.sentence_count.mean` | 3.2979 | sentences/paragraph | 47 |  |
| `paragraph.word_count.mean` | 44.2766 | tokens/paragraph | 47 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2766 | ratio | 47 |  |
| `dialogue.character_ratio` | 0.1707 | ratio | 47 |  |
| `lexical.token_count` | 2081 | tokens | 2081 |  |
| `lexical.type_count` | 762 | types | 762 |  |
| `lexical.type_token_ratio` | 0.3662 | ratio | 2081 |  |
| `lexical.mattr` | 0.8154 | ratio | 2081 |  |
| `lexical.mtld` | 89.8485 | tokens/factor | 2081 |  |
| `lexical.hapax_ratio` | 0.248 | ratio | 2081 |  |
| `repetition.repeated_content_word_types` | 159 | types | 1019 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "jim"}, {"count": 18, "word": "della"}, {"count": 14, "word": "hair"}, {"count": 10, "word": "said"}, {"count": 8, "word": "just"}, {"count": 8, "word": "like"}, {"count": 8, "word": "look"}, {"count": 7, "word": "christmas"}, {"count": 7, "word": "now"}, {"count": 7, "word": "watch"}, {"count": 6, "word": "flat"}, {"count": 6, "word": "gifts"}, {"count": 6, "word": "looked"}, {"count": 6, "word": "made"}, {"count": 6, "word": "one"}, {"count": 6, "word": "present"}, {"count": 6, "word": "two"}, {"count": 6, "word": "went"}, {"count": 5, "word": "beautiful"}, {"count": 5, "word": "buy"}] | word-count list | 1019 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 107 | ngram types | 2081 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "my hair"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "james dillingham"}, {"count": 4, "n": 2, "ngram": "like a"}, {"count": 4, "n": 2, "ngram": "look at"}, {"count": 4, "n": 2, "ngram": "the door"}, {"count": 4, "n": 2, "ngram": "the magi"}, {"count": 3, "n": 3, "ngram": "and eighty-seven cents"}, {"count": 3, "n": 3, "ngram": "dollar and eighty-seven"}, {"count": 3, "n": 3, "ngram": "james dillingham young"}] | ngram-count list | 2081 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0618 | ratio | 1019 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.8178 | score | 2071 |  |
| `readability.flesch_kincaid_grade` | 5.768 | grade | 2071 |  |
| `readability.coleman_liau_index` | 6.6519 | grade | 2071 |  |
| `readability.automated_readability_index` | 5.074 | grade | 2071 |  |
| `readability.smog_index` | 9.0256 | grade | 153 |  |
| `syntax.clause_marker_rate` | 9.1302 | markers/100 tokens | 2081 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9313 | markers/100 tokens | 2081 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0581 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5419 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0645 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0387 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6645 | commas/sentence | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5858 | tokens/100 tokens | 2081 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
