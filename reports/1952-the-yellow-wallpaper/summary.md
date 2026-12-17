# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `790e2f4d168a550cf934c8f4c3841f7cdbf770809ad83b72a2f370f0bf757862`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:21:24Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The Yellow Wallpaper

- Document ID: `doc-5154473bd161`
- Author: Charlotte Perkins Gilman
- Source: `1952.txt`
- Sections: 1
- Paragraphs: 269
- Tokens: 6147

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 390 | sentences | 390 |  |
| `sentence.length.mean` | 15.7615 | tokens/sentence | 390 |  |
| `sentence.length.median` | 14 | tokens/sentence | 390 |  |
| `sentence.length.stdev` | 9.4126 | tokens | 390 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 8.0, "p75": 21.75, "p90": 29.0} | tokens | 390 |  |
| `sentence.length.histogram` | {"0-5": 34, "11-15": 94, "16-20": 54, "21-25": 43, "26-30": 31, "31-40": 27, "41+": 6, "6-10": 101} | sentences | 390 |  |
| `sentence.length.cv` | 0.5972 | ratio | 390 |  |
| `paragraph.count` | 269 | paragraphs | 269 |  |
| `paragraph.sentence_count.mean` | 1.4498 | sentences/paragraph | 269 |  |
| `paragraph.word_count.mean` | 22.8513 | tokens/paragraph | 269 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0558 | ratio | 269 |  |
| `dialogue.character_ratio` | 0.0641 | ratio | 269 |  |
| `lexical.token_count` | 6147 | tokens | 6147 |  |
| `lexical.type_count` | 1228 | types | 1228 |  |
| `lexical.type_token_ratio` | 0.1998 | ratio | 6147 |  |
| `lexical.mattr` | 0.7935 | ratio | 6147 |  |
| `lexical.mtld` | 76.8041 | tokens/factor | 6147 |  |
| `lexical.hapax_ratio` | 0.1136 | ratio | 6147 |  |
| `repetition.repeated_content_word_types` | 418 | types | 2638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 43, "word": "john"}, {"count": 32, "word": "one"}, {"count": 30, "word": "said"}, {"count": 24, "word": "get"}, {"count": 24, "word": "see"}, {"count": 23, "word": "paper"}, {"count": 23, "word": "room"}, {"count": 22, "word": "pattern"}, {"count": 21, "word": "like"}, {"count": 21, "word": "now"}, {"count": 20, "word": "little"}, {"count": 19, "word": "just"}, {"count": 16, "word": "good"}, {"count": 16, "word": "much"}, {"count": 16, "word": "think"}, {"count": 15, "word": "go"}, {"count": 15, "word": "know"}, {"count": 14, "word": "really"}, {"count": 14, "word": "thing"}, {"count": 14, "word": "well"}] | word-count list | 2638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 622 | ngram types | 6147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "of course"}, {"count": 12, "n": 2, "ngram": "the room"}, {"count": 10, "n": 2, "ngram": "a little"}, {"count": 10, "n": 2, "ngram": "he said"}, {"count": 10, "n": 2, "ngram": "the paper"}, {"count": 9, "n": 2, "ngram": "john is"}, {"count": 9, "n": 2, "ngram": "want to"}, {"count": 8, "n": 3, "ngram": "i don't want"}, {"count": 8, "n": 2, "ngram": "don't want"}, {"count": 8, "n": 2, "ngram": "i know"}] | ngram-count list | 6147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0656 | ratio | 2638 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.4594 | score | 6147 |  |
| `readability.flesch_kincaid_grade` | 5.9726 | grade | 6147 |  |
| `readability.coleman_liau_index` | 5.3791 | grade | 6147 |  |
| `readability.automated_readability_index` | 4.9529 | grade | 6147 |  |
| `readability.smog_index` | 8.6089 | grade | 388 |  |
| `syntax.clause_marker_rate` | 12.2173 | markers/100 tokens | 6147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0833 | markers/100 tokens | 6147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0615 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1744 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0333 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2231 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0462 | commas/sentence | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1388 | tokens/100 tokens | 6147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 390 | sentences | 390 |  |
| `sentence.length.mean` | 15.7615 | tokens/sentence | 390 |  |
| `sentence.length.median` | 14 | tokens/sentence | 390 |  |
| `sentence.length.stdev` | 9.4126 | tokens | 390 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 8.0, "p75": 21.75, "p90": 29.0} | tokens | 390 |  |
| `sentence.length.histogram` | {"0-5": 34, "11-15": 94, "16-20": 54, "21-25": 43, "26-30": 31, "31-40": 27, "41+": 6, "6-10": 101} | sentences | 390 |  |
| `sentence.length.cv` | 0.5972 | ratio | 390 |  |
| `paragraph.count` | 269 | paragraphs | 269 |  |
| `paragraph.sentence_count.mean` | 1.4498 | sentences/paragraph | 269 |  |
| `paragraph.word_count.mean` | 22.8513 | tokens/paragraph | 269 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0558 | ratio | 269 |  |
| `dialogue.character_ratio` | 0.0641 | ratio | 269 |  |
| `lexical.token_count` | 6147 | tokens | 6147 |  |
| `lexical.type_count` | 1228 | types | 1228 |  |
| `lexical.type_token_ratio` | 0.1998 | ratio | 6147 |  |
| `lexical.mattr` | 0.7935 | ratio | 6147 |  |
| `lexical.mtld` | 76.8041 | tokens/factor | 6147 |  |
| `lexical.hapax_ratio` | 0.1136 | ratio | 6147 |  |
| `repetition.repeated_content_word_types` | 418 | types | 2638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 43, "word": "john"}, {"count": 32, "word": "one"}, {"count": 30, "word": "said"}, {"count": 24, "word": "get"}, {"count": 24, "word": "see"}, {"count": 23, "word": "paper"}, {"count": 23, "word": "room"}, {"count": 22, "word": "pattern"}, {"count": 21, "word": "like"}, {"count": 21, "word": "now"}, {"count": 20, "word": "little"}, {"count": 19, "word": "just"}, {"count": 16, "word": "good"}, {"count": 16, "word": "much"}, {"count": 16, "word": "think"}, {"count": 15, "word": "go"}, {"count": 15, "word": "know"}, {"count": 14, "word": "really"}, {"count": 14, "word": "thing"}, {"count": 14, "word": "well"}] | word-count list | 2638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 622 | ngram types | 6147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "of course"}, {"count": 12, "n": 2, "ngram": "the room"}, {"count": 10, "n": 2, "ngram": "a little"}, {"count": 10, "n": 2, "ngram": "he said"}, {"count": 10, "n": 2, "ngram": "the paper"}, {"count": 9, "n": 2, "ngram": "john is"}, {"count": 9, "n": 2, "ngram": "want to"}, {"count": 8, "n": 3, "ngram": "i don't want"}, {"count": 8, "n": 2, "ngram": "don't want"}, {"count": 8, "n": 2, "ngram": "i know"}] | ngram-count list | 6147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0656 | ratio | 2638 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.4594 | score | 6147 |  |
| `readability.flesch_kincaid_grade` | 5.9726 | grade | 6147 |  |
| `readability.coleman_liau_index` | 5.3791 | grade | 6147 |  |
| `readability.automated_readability_index` | 4.9529 | grade | 6147 |  |
| `readability.smog_index` | 8.6089 | grade | 388 |  |
| `syntax.clause_marker_rate` | 12.2173 | markers/100 tokens | 6147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0833 | markers/100 tokens | 6147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0615 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1744 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0333 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2231 | ratio | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0462 | commas/sentence | 390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1388 | tokens/100 tokens | 6147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
