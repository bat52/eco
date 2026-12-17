# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `4781c29963b7a3a2a604d128e5662dec6e8313ed399c9e611c9f63398bde1fde`
- Configuration hash: `f830c1515f7f3195c79cfe63bd0f83987f777756f05b29b73291d0fc01df96e5`
- Timestamp (UTC): `2026-12-17T20:18:36Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Metamorphosis

- Document ID: `doc-3da3ca087448`
- Author: Franz Kafka
- Source: `metamorphosis.txt`
- Sections: 3
- Paragraphs: 97
- Tokens: 22008

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 771 | sentences | 771 |  |
| `sentence.length.mean` | 28.5447 | tokens/sentence | 771 |  |
| `sentence.length.median` | 25 | tokens/sentence | 771 |  |
| `sentence.length.stdev` | 19.848 | tokens | 771 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 15.0, "p75": 37.0, "p90": 52.0} | tokens | 771 |  |
| `sentence.length.histogram` | {"0-5": 36, "11-15": 78, "16-20": 95, "21-25": 102, "26-30": 82, "31-40": 127, "41+": 162, "6-10": 89} | sentences | 771 |  |
| `sentence.length.cv` | 0.6953 | ratio | 771 |  |
| `paragraph.count` | 97 | paragraphs | 97 |  |
| `paragraph.sentence_count.mean` | 7.9485 | sentences/paragraph | 97 |  |
| `paragraph.word_count.mean` | 226.8866 | tokens/paragraph | 97 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2165 | ratio | 97 |  |
| `dialogue.character_ratio` | 0.113 | ratio | 97 |  |
| `lexical.token_count` | 22008 | tokens | 22008 |  |
| `lexical.type_count` | 2618 | types | 2618 |  |
| `lexical.type_token_ratio` | 0.119 | ratio | 22008 |  |
| `lexical.mattr` | 0.8094 | ratio | 22008 |  |
| `lexical.mtld` | 87.0519 | tokens/factor | 22008 |  |
| `lexical.hapax_ratio` | 0.0597 | ratio | 22008 |  |
| `repetition.repeated_content_word_types` | 1158 | types | 9829 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 199, "word": "gregor"}, {"count": 131, "word": "room"}, {"count": 99, "word": "gregor's"}, {"count": 96, "word": "father"}, {"count": 96, "word": "sister"}, {"count": 89, "word": "now"}, {"count": 87, "word": "door"}, {"count": 82, "word": "back"}, {"count": 82, "word": "mother"}, {"count": 80, "word": "even"}, {"count": 62, "word": "way"}, {"count": 59, "word": "time"}, {"count": 57, "word": "one"}, {"count": 51, "word": "just"}, {"count": 51, "word": "said"}, {"count": 49, "word": "little"}, {"count": 44, "word": "first"}, {"count": 44, "word": "get"}, {"count": 44, "word": "still"}, {"count": 40, "word": "go"}] | word-count list | 9829 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2861 | ngram types | 22008 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 75, "n": 2, "ngram": "the door"}, {"count": 68, "n": 2, "ngram": "his sister"}, {"count": 60, "n": 2, "ngram": "his father"}, {"count": 38, "n": 2, "ngram": "his mother"}, {"count": 37, "n": 2, "ngram": "the chief"}, {"count": 37, "n": 2, "ngram": "the room"}, {"count": 34, "n": 3, "ngram": "the chief clerk"}, {"count": 34, "n": 2, "ngram": "chief clerk"}, {"count": 31, "n": 2, "ngram": "his head"}, {"count": 31, "n": 2, "ngram": "his room"}] | ngram-count list | 22008 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0587 | ratio | 9829 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.9061 | score | 22008 |  |
| `readability.flesch_kincaid_grade` | 11.716 | grade | 22008 |  |
| `readability.coleman_liau_index` | 8.0991 | grade | 22008 |  |
| `readability.automated_readability_index` | 12.8166 | grade | 22008 |  |
| `readability.smog_index` | 11.4125 | grade | 771 |  |
| `syntax.clause_marker_rate` | 9.9782 | markers/100 tokens | 22008 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.871 | markers/100 tokens | 22008 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1556 | ratio | 771 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2023 | ratio | 771 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0713 | ratio | 771 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0532 | ratio | 771 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.677 | commas/sentence | 771 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9856 | tokens/100 tokens | 22008 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: I

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 292 | sentences | 292 |  |
| `sentence.length.mean` | 24.3562 | tokens/sentence | 292 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 292 |  |
| `sentence.length.stdev` | 17.2532 | tokens | 292 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 11.75, "p75": 31.25, "p90": 46.0} | tokens | 292 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 32, "16-20": 41, "21-25": 37, "26-30": 31, "31-40": 42, "41+": 42, "6-10": 45} | sentences | 292 |  |
| `sentence.length.cv` | 0.7084 | ratio | 292 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 9.7333 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 237.0667 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2667 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.2393 | ratio | 30 |  |
| `lexical.token_count` | 7112 | tokens | 7112 |  |
| `lexical.type_count` | 1363 | types | 1363 |  |
| `lexical.type_token_ratio` | 0.1916 | ratio | 7112 |  |
| `lexical.mattr` | 0.8084 | ratio | 7112 |  |
| `lexical.mtld` | 87.5913 | tokens/factor | 7112 |  |
| `lexical.hapax_ratio` | 0.1008 | ratio | 7112 |  |
| `repetition.repeated_content_word_types` | 521 | types | 3181 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 71, "word": "gregor"}, {"count": 36, "word": "chief"}, {"count": 33, "word": "clerk"}, {"count": 30, "word": "back"}, {"count": 30, "word": "door"}, {"count": 29, "word": "now"}, {"count": 25, "word": "get"}, {"count": 25, "word": "room"}, {"count": 24, "word": "father"}, {"count": 22, "word": "bed"}, {"count": 22, "word": "way"}, {"count": 21, "word": "said"}, {"count": 21, "word": "well"}, {"count": 19, "word": "little"}, {"count": 19, "word": "one"}, {"count": 19, "word": "still"}, {"count": 19, "word": "time"}, {"count": 17, "word": "just"}, {"count": 16, "word": "head"}, {"count": 16, "word": "open"}] | word-count list | 3181 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 722 | ngram types | 7112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 36, "n": 2, "ngram": "the chief"}, {"count": 33, "n": 3, "ngram": "the chief clerk"}, {"count": 33, "n": 2, "ngram": "chief clerk"}, {"count": 22, "n": 2, "ngram": "the door"}, {"count": 19, "n": 2, "ngram": "his father"}, {"count": 16, "n": 2, "ngram": "to get"}, {"count": 12, "n": 2, "ngram": "his head"}, {"count": 11, "n": 2, "ngram": "his body"}, {"count": 10, "n": 2, "ngram": "a little"}, {"count": 9, "n": 3, "ngram": "of his body"}] | ngram-count list | 7112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.066 | ratio | 3181 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.6442 | score | 7112 |  |
| `readability.flesch_kincaid_grade` | 9.8751 | grade | 7112 |  |
| `readability.coleman_liau_index` | 7.6242 | grade | 7112 |  |
| `readability.automated_readability_index` | 10.4848 | grade | 7112 |  |
| `readability.smog_index` | 10.537 | grade | 292 |  |
| `syntax.clause_marker_rate` | 9.4488 | markers/100 tokens | 7112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6963 | markers/100 tokens | 7112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1233 | ratio | 292 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3322 | ratio | 292 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0993 | ratio | 292 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0856 | ratio | 292 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4178 | commas/sentence | 292 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1513 | tokens/100 tokens | 7112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 218 | sentences | 218 |  |
| `sentence.length.mean` | 34.3578 | tokens/sentence | 218 |  |
| `sentence.length.median` | 31 | tokens/sentence | 218 |  |
| `sentence.length.stdev` | 21.4254 | tokens | 218 |  |
| `sentence.length.percentiles` | {"p10": 13.1, "p25": 20.0, "p75": 44.0, "p90": 58.3} | tokens | 218 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 9, "16-20": 29, "21-25": 28, "26-30": 24, "31-40": 40, "41+": 70, "6-10": 15} | sentences | 218 |  |
| `sentence.length.cv` | 0.6236 | ratio | 218 |  |
| `paragraph.count` | 29 | paragraphs | 29 |  |
| `paragraph.sentence_count.mean` | 7.5172 | sentences/paragraph | 29 |  |
| `paragraph.word_count.mean` | 258.2759 | tokens/paragraph | 29 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 29 |  |
| `dialogue.character_ratio` | 0.0253 | ratio | 29 |  |
| `lexical.token_count` | 7490 | tokens | 7490 |  |
| `lexical.type_count` | 1386 | types | 1386 |  |
| `lexical.type_token_ratio` | 0.185 | ratio | 7490 |  |
| `lexical.mattr` | 0.811 | ratio | 7490 |  |
| `lexical.mtld` | 86.4598 | tokens/factor | 7490 |  |
| `lexical.hapax_ratio` | 0.1008 | ratio | 7490 |  |
| `repetition.repeated_content_word_types` | 526 | types | 3309 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 79, "word": "gregor"}, {"count": 50, "word": "room"}, {"count": 45, "word": "even"}, {"count": 43, "word": "sister"}, {"count": 35, "word": "now"}, {"count": 34, "word": "father"}, {"count": 33, "word": "mother"}, {"count": 32, "word": "door"}, {"count": 31, "word": "gregor's"}, {"count": 25, "word": "time"}, {"count": 24, "word": "back"}, {"count": 21, "word": "see"}, {"count": 19, "word": "one"}, {"count": 19, "word": "way"}, {"count": 18, "word": "first"}, {"count": 17, "word": "much"}, {"count": 16, "word": "day"}, {"count": 16, "word": "little"}, {"count": 15, "word": "away"}, {"count": 15, "word": "couch"}] | word-count list | 3309 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 771 | ngram types | 7490 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 35, "n": 2, "ngram": "his sister"}, {"count": 30, "n": 2, "ngram": "the door"}, {"count": 29, "n": 2, "ngram": "his father"}, {"count": 19, "n": 2, "ngram": "the room"}, {"count": 16, "n": 2, "ngram": "his mother"}, {"count": 14, "n": 2, "ngram": "the couch"}, {"count": 13, "n": 2, "ngram": "able to"}, {"count": 13, "n": 2, "ngram": "to see"}, {"count": 10, "n": 2, "ngram": "a little"}, {"count": 10, "n": 2, "ngram": "gregor had"}] | ngram-count list | 7490 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0541 | ratio | 3309 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.6566 | score | 7490 |  |
| `readability.flesch_kincaid_grade` | 14.0318 | grade | 7490 |  |
| `readability.coleman_liau_index` | 8.2621 | grade | 7490 |  |
| `readability.automated_readability_index` | 15.7133 | grade | 7490 |  |
| `readability.smog_index` | 12.1783 | grade | 218 |  |
| `syntax.clause_marker_rate` | 10.1602 | markers/100 tokens | 7490 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.1001 | markers/100 tokens | 7490 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1743 | ratio | 218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3349 | ratio | 218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.055 | ratio | 218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0229 | ratio | 218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0459 | commas/sentence | 218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0828 | tokens/100 tokens | 7490 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: III

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 261 | sentences | 261 |  |
| `sentence.length.mean` | 28.3755 | tokens/sentence | 261 |  |
| `sentence.length.median` | 25 | tokens/sentence | 261 |  |
| `sentence.length.stdev` | 19.9848 | tokens | 261 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 14.0, "p75": 36.0, "p90": 53.0} | tokens | 261 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 37, "16-20": 25, "21-25": 37, "26-30": 27, "31-40": 45, "41+": 50, "6-10": 29} | sentences | 261 |  |
| `sentence.length.cv` | 0.7043 | ratio | 261 |  |
| `paragraph.count` | 38 | paragraphs | 38 |  |
| `paragraph.sentence_count.mean` | 6.8684 | sentences/paragraph | 38 |  |
| `paragraph.word_count.mean` | 194.8947 | tokens/paragraph | 38 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3421 | ratio | 38 |  |
| `dialogue.character_ratio` | 0.0814 | ratio | 38 |  |
| `lexical.token_count` | 7406 | tokens | 7406 |  |
| `lexical.type_count` | 1453 | types | 1453 |  |
| `lexical.type_token_ratio` | 0.1962 | ratio | 7406 |  |
| `lexical.mattr` | 0.8087 | ratio | 7406 |  |
| `lexical.mtld` | 86.2043 | tokens/factor | 7406 |  |
| `lexical.hapax_ratio` | 0.1123 | ratio | 7406 |  |
| `repetition.repeated_content_word_types` | 507 | types | 3339 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 56, "word": "room"}, {"count": 54, "word": "gregor's"}, {"count": 49, "word": "gregor"}, {"count": 42, "word": "sister"}, {"count": 38, "word": "father"}, {"count": 36, "word": "mother"}, {"count": 28, "word": "back"}, {"count": 28, "word": "samsa"}, {"count": 25, "word": "door"}, {"count": 25, "word": "now"}, {"count": 24, "word": "three"}, {"count": 23, "word": "gentlemen"}, {"count": 22, "word": "just"}, {"count": 21, "word": "way"}, {"count": 20, "word": "even"}, {"count": 20, "word": "mr"}, {"count": 19, "word": "one"}, {"count": 19, "word": "said"}, {"count": 18, "word": "family"}, {"count": 15, "word": "look"}] | word-count list | 3339 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 722 | ngram types | 7406 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 24, "n": 2, "ngram": "his sister"}, {"count": 23, "n": 2, "ngram": "the door"}, {"count": 18, "n": 2, "ngram": "mr samsa"}, {"count": 17, "n": 2, "ngram": "gregor's father"}, {"count": 17, "n": 2, "ngram": "the three"}, {"count": 15, "n": 2, "ngram": "his mother"}, {"count": 15, "n": 2, "ngram": "three gentlemen"}, {"count": 14, "n": 3, "ngram": "the three gentlemen"}, {"count": 14, "n": 2, "ngram": "his room"}, {"count": 12, "n": 2, "ngram": "his father"}] | ngram-count list | 7406 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.056 | ratio | 3339 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.0035 | score | 7406 |  |
| `readability.flesch_kincaid_grade` | 11.7998 | grade | 7406 |  |
| `readability.coleman_liau_index` | 8.3902 | grade | 7406 |  |
| `readability.automated_readability_index` | 12.9702 | grade | 7406 |  |
| `readability.smog_index` | 11.6672 | grade | 261 |  |
| `syntax.clause_marker_rate` | 10.3025 | markers/100 tokens | 7406 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8069 | markers/100 tokens | 7406 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1762 | ratio | 261 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3027 | ratio | 261 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0536 | ratio | 261 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0421 | ratio | 261 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.659 | commas/sentence | 261 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7283 | tokens/100 tokens | 7406 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
