# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `def83698216e97ee1b0bdcfcfb7f264bd85218c105082f4eb167f121d6e90a69`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:20:58Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Battle-Pieces and Aspects of the War

- Document ID: `doc-462aa4e28c57`
- Author: Herman Melville
- Source: `12384.txt`
- Sections: 5
- Paragraphs: 668
- Tokens: 30822

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1450 | sentences | 1450 |  |
| `sentence.length.mean` | 21.2566 | tokens/sentence | 1450 |  |
| `sentence.length.median` | 19 | tokens/sentence | 1450 |  |
| `sentence.length.stdev` | 15.4231 | tokens | 1450 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 10.0, "p75": 29.0, "p90": 43.0} | tokens | 1450 |  |
| `sentence.length.histogram` | {"0-5": 197, "11-15": 230, "16-20": 173, "21-25": 177, "26-30": 146, "31-40": 167, "41+": 167, "6-10": 193} | sentences | 1450 |  |
| `sentence.length.cv` | 0.7256 | ratio | 1450 |  |
| `paragraph.count` | 668 | paragraphs | 668 |  |
| `paragraph.sentence_count.mean` | 2.1707 | sentences/paragraph | 668 |  |
| `paragraph.word_count.mean` | 46.1407 | tokens/paragraph | 668 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0689 | ratio | 668 |  |
| `dialogue.character_ratio` | 0.0932 | ratio | 668 |  |
| `lexical.token_count` | 30822 | tokens | 30822 |  |
| `lexical.type_count` | 6691 | types | 6691 |  |
| `lexical.type_token_ratio` | 0.2171 | ratio | 30822 |  |
| `lexical.mattr` | 0.8325 | ratio | 30822 |  |
| `lexical.mtld` | 133.6192 | tokens/factor | 30822 |  |
| `lexical.hapax_ratio` | 0.1302 | ratio | 30822 |  |
| `repetition.repeated_content_word_types` | 2515 | types | 17151 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 99, "word": "one"}, {"count": 93, "word": "like"}, {"count": 86, "word": "yet"}, {"count": 84, "word": "shall"}, {"count": 80, "word": "men"}, {"count": 80, "word": "now"}, {"count": 68, "word": "man"}, {"count": 68, "word": "war"}, {"count": 67, "word": "mosby"}, {"count": 62, "word": "may"}, {"count": 49, "word": "though"}, {"count": 46, "word": "heart"}, {"count": 45, "word": "every"}, {"count": 44, "word": "fight"}, {"count": 44, "word": "south"}, {"count": 44, "word": "well"}, {"count": 43, "word": "never"}, {"count": 42, "word": "come"}, {"count": 42, "word": "mosby's"}, {"count": 42, "word": "us"}] | word-count list | 17151 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2490 | ngram types | 30822 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 26, "n": 2, "ngram": "the south"}, {"count": 25, "n": 2, "ngram": "the war"}, {"count": 20, "n": 2, "ngram": "the north"}, {"count": 17, "n": 2, "ngram": "upon the"}, {"count": 16, "n": 2, "ngram": "like the"}, {"count": 16, "n": 2, "ngram": "the people"}, {"count": 15, "n": 2, "ngram": "and yet"}, {"count": 15, "n": 2, "ngram": "like a"}, {"count": 15, "n": 2, "ngram": "the sea"}, {"count": 14, "n": 2, "ngram": "of war"}] | ngram-count list | 30822 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0333 | ratio | 17151 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.2964 | score | 30714 |  |
| `readability.flesch_kincaid_grade` | 9.8502 | grade | 30714 |  |
| `readability.coleman_liau_index` | 9.3202 | grade | 30714 |  |
| `readability.automated_readability_index` | 11.1944 | grade | 30714 |  |
| `readability.smog_index` | 11.3011 | grade | 1339 |  |
| `syntax.clause_marker_rate` | 9.623 | markers/100 tokens | 30822 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3223 | markers/100 tokens | 30822 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1103 | ratio | 1450 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3172 | ratio | 1450 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1 | ratio | 1450 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1455 | ratio | 1450 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6669 | commas/sentence | 1450 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8079 | tokens/100 tokens | 30822 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 46 | sentences | 46 |  |
| `sentence.length.mean` | 19.1087 | tokens/sentence | 46 |  |
| `sentence.length.median` | 18 | tokens/sentence | 46 |  |
| `sentence.length.stdev` | 11.8326 | tokens | 46 |  |
| `sentence.length.percentiles` | {"p10": 3.5, "p25": 12.0, "p75": 26.75, "p90": 34.0} | tokens | 46 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 9, "16-20": 11, "21-25": 2, "26-30": 7, "31-40": 4, "41+": 3, "6-10": 4} | sentences | 46 |  |
| `sentence.length.cv` | 0.6192 | ratio | 46 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 1.5333 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 29.3 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 30 |  |
| `dialogue.character_ratio` | 0 | ratio | 30 |  |
| `lexical.token_count` | 879 | tokens | 879 |  |
| `lexical.type_count` | 493 | types | 493 |  |
| `lexical.type_token_ratio` | 0.5609 | ratio | 879 |  |
| `lexical.mattr` | 0.8154 | ratio | 879 |  |
| `lexical.mtld` | 123.5544 | tokens/factor | 879 |  |
| `lexical.hapax_ratio` | 0.4471 | ratio | 879 |  |
| `repetition.repeated_content_word_types` | 55 | types | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "age"}, {"count": 5, "word": "old"}, {"count": 5, "word": "shall"}, {"count": 4, "word": "ho"}, {"count": 4, "word": "war"}, {"count": 3, "word": "brown"}, {"count": 3, "word": "come"}, {"count": 3, "word": "death"}, {"count": 3, "word": "fall"}, {"count": 3, "word": "man's"}, {"count": 3, "word": "now"}, {"count": 3, "word": "one"}, {"count": 3, "word": "return"}, {"count": 3, "word": "strong"}, {"count": 3, "word": "upon"}, {"count": 3, "word": "way"}, {"count": 3, "word": "world"}, {"count": 2, "word": "ages"}, {"count": 2, "word": "ah"}, {"count": 2, "word": "aspects"}] | word-count list | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 19 | ngram types | 879 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the war"}, {"count": 3, "n": 2, "ngram": "ho ho"}, {"count": 2, "n": 3, "ngram": "ho ho ho"}, {"count": 2, "n": 3, "ngram": "in this volume"}, {"count": 2, "n": 3, "ngram": "the iron dome"}, {"count": 2, "n": 2, "ngram": "after age"}, {"count": 2, "n": 2, "ngram": "age is"}, {"count": 2, "n": 2, "ngram": "brown and"}, {"count": 2, "n": 2, "ngram": "but god"}, {"count": 2, "n": 2, "ngram": "iron dome"}] | ngram-count list | 879 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0423 | ratio | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.9177 | score | 873 |  |
| `readability.flesch_kincaid_grade` | 11.54 | grade | 873 |  |
| `readability.coleman_liau_index` | 9.2685 | grade | 873 |  |
| `readability.automated_readability_index` | 13.1601 | grade | 873 |  |
| `readability.smog_index` | 11.6385 | grade | 32 |  |
| `syntax.clause_marker_rate` | 7.3948 | markers/100 tokens | 879 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.3891 | markers/100 tokens | 879 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2174 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7174 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0435 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2174 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5435 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7964 | tokens/100 tokens | 879 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: I

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 30.75 | tokens/sentence | 4 |  |
| `sentence.length.median` | 26 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 15.2541 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 18.3, "p25": 23.25, "p75": 33.5, "p90": 47.0} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 2, "31-40": 0, "41+": 1, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.4961 | ratio | 4 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 4 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 123 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 123 | tokens | 123 |  |
| `lexical.type_count` | 75 | types | 75 |  |
| `lexical.type_token_ratio` | 0.6098 | ratio | 123 |  |
| `lexical.mattr` | 0.6457 | ratio | 123 |  |
| `lexical.mtld` | 28.0807 | tokens/factor | 123 |  |
| `lexical.hapax_ratio` | 0.5447 | ratio | 123 |  |
| `repetition.repeated_content_word_types` | 1 | types | 59 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "brother"}] | word-count list | 59 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 123 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "to brother"}] | ngram-count list | 123 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0169 | ratio | 59 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.6969 | score | 123 |  |
| `readability.flesch_kincaid_grade` | 12.7114 | grade | 123 |  |
| `readability.coleman_liau_index` | 8.4306 | grade | 123 |  |
| `readability.automated_readability_index` | 14.1252 | grade | 123 |  |
| `readability.smog_index` | 13.0239 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 12.1951 | markers/100 tokens | 123 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.439 | markers/100 tokens | 123 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.813 | tokens/100 tokens | 123 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 411 | sentences | 411 |  |
| `sentence.length.mean` | 19.8832 | tokens/sentence | 411 |  |
| `sentence.length.median` | 16 | tokens/sentence | 411 |  |
| `sentence.length.stdev` | 15.1946 | tokens | 411 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 28.0, "p90": 41.0} | tokens | 411 |  |
| `sentence.length.histogram` | {"0-5": 70, "11-15": 70, "16-20": 49, "21-25": 38, "26-30": 39, "31-40": 42, "41+": 44, "6-10": 59} | sentences | 411 |  |
| `sentence.length.cv` | 0.7642 | ratio | 411 |  |
| `paragraph.count` | 190 | paragraphs | 190 |  |
| `paragraph.sentence_count.mean` | 2.1632 | sentences/paragraph | 190 |  |
| `paragraph.word_count.mean` | 43.0105 | tokens/paragraph | 190 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0316 | ratio | 190 |  |
| `dialogue.character_ratio` | 0.049 | ratio | 190 |  |
| `lexical.token_count` | 8172 | tokens | 8172 |  |
| `lexical.type_count` | 2690 | types | 2690 |  |
| `lexical.type_token_ratio` | 0.3292 | ratio | 8172 |  |
| `lexical.mattr` | 0.8403 | ratio | 8172 |  |
| `lexical.mtld` | 148.6272 | tokens/factor | 8172 |  |
| `lexical.hapax_ratio` | 0.2227 | ratio | 8172 |  |
| `repetition.repeated_content_word_types` | 764 | types | 4787 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 31, "word": "like"}, {"count": 30, "word": "yet"}, {"count": 28, "word": "shall"}, {"count": 24, "word": "men"}, {"count": 24, "word": "one"}, {"count": 22, "word": "fight"}, {"count": 22, "word": "war"}, {"count": 21, "word": "donelson"}, {"count": 19, "word": "night"}, {"count": 19, "word": "now"}, {"count": 17, "word": "day"}, {"count": 16, "word": "right"}, {"count": 15, "word": "man"}, {"count": 15, "word": "old"}, {"count": 15, "word": "still"}, {"count": 14, "word": "cumberland"}, {"count": 14, "word": "fleet"}, {"count": 14, "word": "lyon"}, {"count": 14, "word": "well"}, {"count": 13, "word": "left"}] | word-count list | 4787 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 401 | ngram types | 8172 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "along the"}, {"count": 9, "n": 2, "ngram": "the rebel"}, {"count": 8, "n": 2, "ngram": "the first"}, {"count": 7, "n": 2, "ngram": "stone fleet"}, {"count": 7, "n": 2, "ngram": "the fort"}, {"count": 6, "n": 2, "ngram": "like a"}, {"count": 6, "n": 2, "ngram": "the fight"}, {"count": 6, "n": 2, "ngram": "the storm"}, {"count": 5, "n": 2, "ngram": "his star"}, {"count": 5, "n": 2, "ngram": "next day"}] | ngram-count list | 8172 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0343 | ratio | 4787 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.9318 | score | 8140 |  |
| `readability.flesch_kincaid_grade` | 8.7441 | grade | 8140 |  |
| `readability.coleman_liau_index` | 9.2065 | grade | 8140 |  |
| `readability.automated_readability_index` | 10.2691 | grade | 8140 |  |
| `readability.smog_index` | 10.4042 | grade | 386 |  |
| `syntax.clause_marker_rate` | 9.5081 | markers/100 tokens | 8172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8145 | markers/100 tokens | 8172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.09 | ratio | 411 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4355 | ratio | 411 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0511 | ratio | 411 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.146 | ratio | 411 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6886 | commas/sentence | 411 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5996 | tokens/100 tokens | 8172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: I

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 39 | sentences | 39 |  |
| `sentence.length.mean` | 19.7436 | tokens/sentence | 39 |  |
| `sentence.length.median` | 20 | tokens/sentence | 39 |  |
| `sentence.length.stdev` | 11.2608 | tokens | 39 |  |
| `sentence.length.percentiles` | {"p10": 6.8, "p25": 11.0, "p75": 25.5, "p90": 33.2} | tokens | 39 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 9, "16-20": 4, "21-25": 8, "26-30": 4, "31-40": 3, "41+": 3, "6-10": 6} | sentences | 39 |  |
| `sentence.length.cv` | 0.5704 | ratio | 39 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 1.95 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 38.5 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.05 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.1455 | ratio | 20 |  |
| `lexical.token_count` | 770 | tokens | 770 |  |
| `lexical.type_count` | 445 | types | 445 |  |
| `lexical.type_token_ratio` | 0.5779 | ratio | 770 |  |
| `lexical.mattr` | 0.822 | ratio | 770 |  |
| `lexical.mtld` | 159.9816 | tokens/factor | 770 |  |
| `lexical.hapax_ratio` | 0.4662 | ratio | 770 |  |
| `repetition.repeated_content_word_types` | 43 | types | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "like"}, {"count": 4, "word": "camps"}, {"count": 3, "word": "ere"}, {"count": 3, "word": "let"}, {"count": 3, "word": "long"}, {"count": 3, "word": "man"}, {"count": 3, "word": "plain"}, {"count": 3, "word": "see"}, {"count": 3, "word": "tell"}, {"count": 2, "word": "ah"}, {"count": 2, "word": "blood"}, {"count": 2, "word": "brave"}, {"count": 2, "word": "bubbling"}, {"count": 2, "word": "deep"}, {"count": 2, "word": "dim"}, {"count": 2, "word": "dream"}, {"count": 2, "word": "dust"}, {"count": 2, "word": "earth-works"}, {"count": 2, "word": "fight"}, {"count": 2, "word": "finger"}] | word-count list | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 9 | ngram types | 770 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "like the"}, {"count": 2, "n": 3, "ngram": "the reddish soil"}, {"count": 2, "n": 2, "ngram": "in patience"}, {"count": 2, "n": 2, "ngram": "like a"}, {"count": 2, "n": 2, "ngram": "reddish soil"}, {"count": 2, "n": 2, "ngram": "see the"}, {"count": 2, "n": 2, "ngram": "take heed"}, {"count": 2, "n": 2, "ngram": "the plain"}, {"count": 2, "n": 2, "ngram": "the reddish"}] | ngram-count list | 770 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0343 | ratio | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.3604 | score | 770 |  |
| `readability.flesch_kincaid_grade` | 15.1021 | grade | 770 |  |
| `readability.coleman_liau_index` | 9.5552 | grade | 770 |  |
| `readability.automated_readability_index` | 18.7459 | grade | 770 |  |
| `readability.smog_index` | 11.0036 | grade | 20 | SMOG is unreliable with fewer than 30 sentences (found 20) |
| `syntax.clause_marker_rate` | 8.5714 | markers/100 tokens | 770 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7273 | markers/100 tokens | 770 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0256 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7949 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2308 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1538 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3077 | commas/sentence | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5195 | tokens/100 tokens | 770 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 950 | sentences | 950 |  |
| `sentence.length.mean` | 21.9768 | tokens/sentence | 950 |  |
| `sentence.length.median` | 20 | tokens/sentence | 950 |  |
| `sentence.length.stdev` | 15.7539 | tokens | 950 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 10.0, "p75": 30.0, "p90": 43.0} | tokens | 950 |  |
| `sentence.length.histogram` | {"0-5": 119, "11-15": 141, "16-20": 109, "21-25": 129, "26-30": 94, "31-40": 118, "41+": 116, "6-10": 124} | sentences | 950 |  |
| `sentence.length.cv` | 0.7168 | ratio | 950 |  |
| `paragraph.count` | 427 | paragraphs | 427 |  |
| `paragraph.sentence_count.mean` | 2.2248 | sentences/paragraph | 427 |  |
| `paragraph.word_count.mean` | 48.8946 | tokens/paragraph | 427 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0913 | ratio | 427 |  |
| `dialogue.character_ratio` | 0.1131 | ratio | 427 |  |
| `lexical.token_count` | 20878 | tokens | 20878 |  |
| `lexical.type_count` | 5199 | types | 5199 |  |
| `lexical.type_token_ratio` | 0.249 | ratio | 20878 |  |
| `lexical.mattr` | 0.8319 | ratio | 20878 |  |
| `lexical.mtld` | 131.8341 | tokens/factor | 20878 |  |
| `lexical.hapax_ratio` | 0.1571 | ratio | 20878 |  |
| `repetition.repeated_content_word_types` | 1774 | types | 11371 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 69, "word": "one"}, {"count": 67, "word": "mosby"}, {"count": 58, "word": "now"}, {"count": 56, "word": "yet"}, {"count": 54, "word": "men"}, {"count": 51, "word": "like"}, {"count": 50, "word": "man"}, {"count": 50, "word": "may"}, {"count": 49, "word": "shall"}, {"count": 42, "word": "mosby's"}, {"count": 40, "word": "war"}, {"count": 36, "word": "south"}, {"count": 36, "word": "though"}, {"count": 34, "word": "never"}, {"count": 33, "word": "every"}, {"count": 31, "word": "us"}, {"count": 30, "word": "heart"}, {"count": 29, "word": "come"}, {"count": 29, "word": "go"}, {"count": 29, "word": "well"}] | word-count list | 11371 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1530 | ngram types | 20878 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 24, "n": 2, "ngram": "the south"}, {"count": 16, "n": 2, "ngram": "the north"}, {"count": 16, "n": 2, "ngram": "the war"}, {"count": 14, "n": 2, "ngram": "the sea"}, {"count": 12, "n": 2, "ngram": "and yet"}, {"count": 12, "n": 2, "ngram": "the people"}, {"count": 11, "n": 2, "ngram": "mosby's men"}, {"count": 11, "n": 2, "ngram": "upon the"}, {"count": 10, "n": 2, "ngram": "men who"}, {"count": 10, "n": 2, "ngram": "of war"}] | ngram-count list | 20878 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0325 | ratio | 11371 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.7546 | score | 20808 |  |
| `readability.flesch_kincaid_grade` | 10.1233 | grade | 20808 |  |
| `readability.coleman_liau_index` | 9.3619 | grade | 20808 |  |
| `readability.automated_readability_index` | 11.3342 | grade | 20808 |  |
| `readability.smog_index` | 11.6397 | grade | 898 |  |
| `syntax.clause_marker_rate` | 9.7854 | markers/100 tokens | 20878 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5875 | markers/100 tokens | 20878 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1179 | ratio | 950 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3526 | ratio | 950 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1189 | ratio | 950 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1421 | ratio | 950 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6789 | commas/sentence | 950 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9005 | tokens/100 tokens | 20878 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
