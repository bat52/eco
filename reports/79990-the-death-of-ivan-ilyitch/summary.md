# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `a2e3b3a023432f8bdc24167ca6104d30a4e574f0e5cde296d10196abe169ece2`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:35:08Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The Death of Ivan Ilyitch

- Document ID: `doc-47c21794a855`
- Author: graf Leo Tolstoy
- Source: `gutenberg-79990-the-death-of-ivan-ilyitch.txt`
- Sections: 11
- Paragraphs: 356
- Tokens: 23685

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1233 | sentences | 1233 |  |
| `sentence.length.mean` | 19.2092 | tokens/sentence | 1233 |  |
| `sentence.length.median` | 15 | tokens/sentence | 1233 |  |
| `sentence.length.stdev` | 16.1911 | tokens | 1233 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 26.0, "p90": 41.0} | tokens | 1233 |  |
| `sentence.length.histogram` | {"0-5": 209, "11-15": 194, "16-20": 158, "21-25": 113, "26-30": 75, "31-40": 113, "41+": 125, "6-10": 246} | sentences | 1233 |  |
| `sentence.length.cv` | 0.8429 | ratio | 1233 |  |
| `paragraph.count` | 356 | paragraphs | 356 |  |
| `paragraph.sentence_count.mean` | 3.4635 | sentences/paragraph | 356 |  |
| `paragraph.word_count.mean` | 66.5309 | tokens/paragraph | 356 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3792 | ratio | 356 |  |
| `dialogue.character_ratio` | 0.0738 | ratio | 356 |  |
| `lexical.token_count` | 23685 | tokens | 23685 |  |
| `lexical.type_count` | 3296 | types | 3296 |  |
| `lexical.type_token_ratio` | 0.1392 | ratio | 23685 |  |
| `lexical.mattr` | 0.7781 | ratio | 23685 |  |
| `lexical.mtld` | 67.5167 | tokens/factor | 23685 |  |
| `lexical.hapax_ratio` | 0.0719 | ratio | 23685 |  |
| `repetition.repeated_content_word_types` | 1456 | types | 10727 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 218, "word": "ivan"}, {"count": 185, "word": "ilyitch"}, {"count": 101, "word": "one"}, {"count": 93, "word": "said"}, {"count": 83, "word": "life"}, {"count": 77, "word": "pyotr"}, {"count": 66, "word": "ivanovitch"}, {"count": 61, "word": "went"}, {"count": 54, "word": "began"}, {"count": 53, "word": "doctor"}, {"count": 51, "word": "wife"}, {"count": 49, "word": "came"}, {"count": 48, "word": "felt"}, {"count": 48, "word": "now"}, {"count": 46, "word": "death"}, {"count": 44, "word": "always"}, {"count": 43, "word": "praskovya"}, {"count": 42, "word": "away"}, {"count": 42, "word": "gerasim"}, {"count": 42, "word": "official"}] | word-count list | 10727 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2981 | ngram types | 23685 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 185, "n": 2, "ngram": "ivan ilyitch"}, {"count": 60, "n": 2, "ngram": "pyotr ivanovitch"}, {"count": 40, "n": 2, "ngram": "his wife"}, {"count": 40, "n": 2, "ngram": "praskovya fyodorovna"}, {"count": 38, "n": 2, "ngram": "he said"}, {"count": 37, "n": 2, "ngram": "the doctor"}, {"count": 31, "n": 2, "ngram": "ivan ilyitch's"}, {"count": 27, "n": 2, "ngram": "began to"}, {"count": 27, "n": 2, "ngram": "he felt"}, {"count": 21, "n": 3, "ngram": "ivan ilyitch was"}] | ngram-count list | 23685 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0946 | ratio | 10727 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.3553 | score | 23680 |  |
| `readability.flesch_kincaid_grade` | 8.9695 | grade | 23680 |  |
| `readability.coleman_liau_index` | 8.4693 | grade | 23680 |  |
| `readability.automated_readability_index` | 8.9436 | grade | 23680 |  |
| `readability.smog_index` | 11.4207 | grade | 1219 |  |
| `syntax.clause_marker_rate` | 10.7536 | markers/100 tokens | 23685 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1165 | markers/100 tokens | 23685 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0973 | ratio | 1233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1638 | ratio | 1233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0908 | ratio | 1233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0397 | ratio | 1233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6431 | commas/sentence | 1233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.292 | tokens/100 tokens | 23685 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE DEATH OF IVAN ILYITCH

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 0 | sentences | 0 |  |
| `sentence.length.mean` | n/a | tokens/sentence | 0 | no sentences detected; sentence statistics are undefined |
| `sentence.length.median` | n/a | tokens/sentence | 0 | no sentences detected; sentence statistics are undefined |
| `sentence.length.stdev` | n/a | tokens | 0 | no sentences detected; sentence statistics are undefined |
| `sentence.length.percentiles` | {} | tokens | 0 | no sentences detected; sentence statistics are undefined |
| `sentence.length.histogram` | {} | sentences | 0 | no sentences detected; sentence statistics are undefined |
| `sentence.length.cv` | n/a | ratio | 0 | no sentences detected; sentence statistics are undefined |
| `paragraph.count` | 0 | paragraphs | 0 |  |
| `paragraph.sentence_count.mean` | n/a | sentences/paragraph | 0 | no paragraphs detected; paragraph statistics are undefined |
| `paragraph.word_count.mean` | n/a | tokens/paragraph | 0 | no paragraphs detected; paragraph statistics are undefined |
| `paragraph.dialogue_tagged_ratio` | n/a | ratio | 0 | no paragraphs detected; paragraph statistics are undefined |
| `dialogue.character_ratio` | n/a | ratio | 0 | no paragraphs detected; paragraph statistics are undefined |
| `lexical.token_count` | 0 | tokens | 0 |  |
| `lexical.type_count` | 0 | types | 0 |  |
| `lexical.type_token_ratio` | n/a | ratio | 0 | no tokens; lexical diversity is undefined |
| `lexical.mattr` | n/a | ratio | 0 | no tokens; lexical diversity is undefined |
| `lexical.mtld` | n/a | tokens/factor | 0 | no tokens; lexical diversity is undefined |
| `lexical.hapax_ratio` | n/a | ratio | 0 | no tokens; lexical diversity is undefined |
| `repetition.repeated_content_word_types` | 0 | types | 0 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 0 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 0 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 0 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | n/a | ratio | 0 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | n/a | score | 0 | no words; readability measures are undefined |
| `readability.flesch_kincaid_grade` | n/a | grade | 0 | no words; readability measures are undefined |
| `readability.coleman_liau_index` | n/a | grade | 0 | no words; readability measures are undefined |
| `readability.automated_readability_index` | n/a | grade | 0 | no words; readability measures are undefined |
| `readability.smog_index` | n/a | grade | 0 | no words; readability measures are undefined |
| `syntax.clause_marker_rate` | n/a | markers/100 tokens | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | n/a | markers/100 tokens | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | n/a | ratio | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt; no sentences; ratio is undefined |
| `syntax.sentence_opener_diversity` | n/a | ratio | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt; no sentences; ratio is undefined |
| `syntax.question_sentence_ratio` | n/a | ratio | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt; no sentences; ratio is undefined |
| `syntax.exclamation_sentence_ratio` | n/a | ratio | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt; no sentences; ratio is undefined |
| `syntax.comma_per_sentence` | n/a | commas/sentence | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt; no sentences; ratio is undefined |
| `syntax.adverb_rate` | n/a | tokens/100 tokens | 0 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: I

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 161 | sentences | 161 |  |
| `sentence.length.mean` | 21 | tokens/sentence | 161 |  |
| `sentence.length.median` | 17 | tokens/sentence | 161 |  |
| `sentence.length.stdev` | 15.3502 | tokens | 161 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 27.0, "p90": 42.0} | tokens | 161 |  |
| `sentence.length.histogram` | {"0-5": 20, "11-15": 28, "16-20": 25, "21-25": 20, "26-30": 7, "31-40": 19, "41+": 18, "6-10": 24} | sentences | 161 |  |
| `sentence.length.cv` | 0.731 | ratio | 161 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 3.0962 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 65.0192 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5577 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.1171 | ratio | 52 |  |
| `lexical.token_count` | 3381 | tokens | 3381 |  |
| `lexical.type_count` | 981 | types | 981 |  |
| `lexical.type_token_ratio` | 0.2902 | ratio | 3381 |  |
| `lexical.mattr` | 0.8038 | ratio | 3381 |  |
| `lexical.mtld` | 80.0979 | tokens/factor | 3381 |  |
| `lexical.hapax_ratio` | 0.1849 | ratio | 3381 |  |
| `repetition.repeated_content_word_types` | 259 | types | 1644 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 61, "word": "pyotr"}, {"count": 58, "word": "ivanovitch"}, {"count": 27, "word": "ivan"}, {"count": 21, "word": "said"}, {"count": 17, "word": "dead"}, {"count": 17, "word": "ilyitch"}, {"count": 13, "word": "began"}, {"count": 13, "word": "room"}, {"count": 12, "word": "one"}, {"count": 11, "word": "death"}, {"count": 11, "word": "thought"}, {"count": 9, "word": "felt"}, {"count": 9, "word": "ilyitch's"}, {"count": 9, "word": "way"}, {"count": 8, "word": "shvarts"}, {"count": 8, "word": "something"}, {"count": 8, "word": "table"}, {"count": 8, "word": "went"}, {"count": 7, "word": "always"}, {"count": 7, "word": "fyodorovna"}] | word-count list | 1644 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 238 | ngram types | 3381 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 57, "n": 2, "ngram": "pyotr ivanovitch"}, {"count": 17, "n": 2, "ngram": "ivan ilyitch"}, {"count": 11, "n": 2, "ngram": "the dead"}, {"count": 9, "n": 2, "ngram": "ivan ilyitch's"}, {"count": 7, "n": 2, "ngram": "of ivan"}, {"count": 7, "n": 2, "ngram": "praskovya fyodorovna"}, {"count": 7, "n": 2, "ngram": "the table"}, {"count": 6, "n": 2, "ngram": "as though"}, {"count": 6, "n": 2, "ngram": "he felt"}, {"count": 6, "n": 2, "ngram": "he said"}] | ngram-count list | 3381 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0839 | ratio | 1644 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.9506 | score | 3381 |  |
| `readability.flesch_kincaid_grade` | 10.147 | grade | 3381 |  |
| `readability.coleman_liau_index` | 9.4914 | grade | 3381 |  |
| `readability.automated_readability_index` | 10.5166 | grade | 3381 |  |
| `readability.smog_index` | 12.4397 | grade | 160 |  |
| `syntax.clause_marker_rate` | 9.4351 | markers/100 tokens | 3381 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7563 | markers/100 tokens | 3381 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0994 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.441 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0497 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0559 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8075 | commas/sentence | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6563 | tokens/100 tokens | 3381 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 113 | sentences | 113 |  |
| `sentence.length.mean` | 28.9381 | tokens/sentence | 113 |  |
| `sentence.length.median` | 23 | tokens/sentence | 113 |  |
| `sentence.length.stdev` | 20.3227 | tokens | 113 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 15.0, "p75": 36.0, "p90": 51.0} | tokens | 113 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 13, "16-20": 20, "21-25": 11, "26-30": 10, "31-40": 20, "41+": 23, "6-10": 11} | sentences | 113 |  |
| `sentence.length.cv` | 0.7023 | ratio | 113 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 4.52 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 130.8 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.0117 | ratio | 25 |  |
| `lexical.token_count` | 3270 | tokens | 3270 |  |
| `lexical.type_count` | 956 | types | 956 |  |
| `lexical.type_token_ratio` | 0.2924 | ratio | 3270 |  |
| `lexical.mattr` | 0.787 | ratio | 3270 |  |
| `lexical.mtld` | 73.3124 | tokens/factor | 3270 |  |
| `lexical.hapax_ratio` | 0.1829 | ratio | 3270 |  |
| `repetition.repeated_content_word_types` | 270 | types | 1565 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 48, "word": "ivan"}, {"count": 44, "word": "ilyitch"}, {"count": 27, "word": "life"}, {"count": 23, "word": "new"}, {"count": 18, "word": "official"}, {"count": 14, "word": "one"}, {"count": 13, "word": "wife"}, {"count": 11, "word": "school"}, {"count": 10, "word": "position"}, {"count": 9, "word": "made"}, {"count": 9, "word": "time"}, {"count": 9, "word": "work"}, {"count": 8, "word": "fyodorovna"}, {"count": 8, "word": "good"}, {"count": 8, "word": "home"}, {"count": 8, "word": "married"}, {"count": 8, "word": "post"}, {"count": 8, "word": "praskovya"}, {"count": 7, "word": "every"}, {"count": 7, "word": "line"}] | word-count list | 1565 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 266 | ngram types | 3270 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 44, "n": 2, "ngram": "ivan ilyitch"}, {"count": 10, "n": 3, "ngram": "ivan ilyitch was"}, {"count": 10, "n": 2, "ngram": "ilyitch was"}, {"count": 8, "n": 2, "ngram": "his wife"}, {"count": 8, "n": 2, "ngram": "praskovya fyodorovna"}, {"count": 7, "n": 2, "ngram": "the new"}, {"count": 6, "n": 3, "ngram": "ivan ilyitch had"}, {"count": 6, "n": 2, "ngram": "his official"}, {"count": 6, "n": 2, "ngram": "ilyitch had"}, {"count": 5, "n": 2, "ngram": "examining magistrate"}] | ngram-count list | 3270 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.076 | ratio | 1565 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.8675 | score | 3269 |  |
| `readability.flesch_kincaid_grade` | 13.7696 | grade | 3269 |  |
| `readability.coleman_liau_index` | 10.1827 | grade | 3269 |  |
| `readability.automated_readability_index` | 14.6669 | grade | 3269 |  |
| `readability.smog_index` | 14.7923 | grade | 113 |  |
| `syntax.clause_marker_rate` | 10.4893 | markers/100 tokens | 3270 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3425 | markers/100 tokens | 3270 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2478 | ratio | 113 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3097 | ratio | 113 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0088 | ratio | 113 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 113 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.354 | commas/sentence | 113 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2538 | tokens/100 tokens | 3270 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: III

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 109 | sentences | 109 |  |
| `sentence.length.mean` | 28.0642 | tokens/sentence | 109 |  |
| `sentence.length.median` | 24 | tokens/sentence | 109 |  |
| `sentence.length.stdev` | 17.3429 | tokens | 109 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 14.0, "p75": 40.0, "p90": 52.4} | tokens | 109 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 12, "16-20": 19, "21-25": 9, "26-30": 11, "31-40": 14, "41+": 27, "6-10": 15} | sentences | 109 |  |
| `sentence.length.cv` | 0.618 | ratio | 109 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 4.5417 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 127.4583 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0417 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0083 | ratio | 24 |  |
| `lexical.token_count` | 3059 | tokens | 3059 |  |
| `lexical.type_count` | 933 | types | 933 |  |
| `lexical.type_token_ratio` | 0.305 | ratio | 3059 |  |
| `lexical.mattr` | 0.7869 | ratio | 3059 |  |
| `lexical.mtld` | 73.8964 | tokens/factor | 3059 |  |
| `lexical.hapax_ratio` | 0.1991 | ratio | 3059 |  |
| `repetition.repeated_content_word_types` | 239 | types | 1436 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 36, "word": "ivan"}, {"count": 27, "word": "ilyitch"}, {"count": 18, "word": "one"}, {"count": 16, "word": "everything"}, {"count": 15, "word": "official"}, {"count": 13, "word": "wife"}, {"count": 12, "word": "like"}, {"count": 12, "word": "people"}, {"count": 11, "word": "life"}, {"count": 10, "word": "little"}, {"count": 10, "word": "went"}, {"count": 8, "word": "five"}, {"count": 8, "word": "ilyitch's"}, {"count": 8, "word": "new"}, {"count": 7, "word": "department"}, {"count": 7, "word": "praskovya"}, {"count": 7, "word": "something"}, {"count": 7, "word": "well"}, {"count": 6, "word": "appointment"}, {"count": 6, "word": "every"}] | word-count list | 1436 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 207 | ngram types | 3059 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 27, "n": 2, "ngram": "ivan ilyitch"}, {"count": 10, "n": 2, "ngram": "his wife"}, {"count": 8, "n": 2, "ngram": "ivan ilyitch's"}, {"count": 6, "n": 2, "ngram": "a little"}, {"count": 6, "n": 2, "ngram": "praskovya fyodorovna"}, {"count": 5, "n": 3, "ngram": "with his wife"}, {"count": 5, "n": 2, "ngram": "every one"}, {"count": 5, "n": 2, "ngram": "everything was"}, {"count": 5, "n": 2, "ngram": "something to"}, {"count": 5, "n": 2, "ngram": "the official"}] | ngram-count list | 3059 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.085 | ratio | 1436 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.8952 | score | 3058 |  |
| `readability.flesch_kincaid_grade` | 13.3341 | grade | 3058 |  |
| `readability.coleman_liau_index` | 10.1069 | grade | 3058 |  |
| `readability.automated_readability_index` | 14.3167 | grade | 3058 |  |
| `readability.smog_index` | 14.3948 | grade | 108 |  |
| `syntax.clause_marker_rate` | 10.7551 | markers/100 tokens | 3059 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.119 | markers/100 tokens | 3059 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2018 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.367 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4404 | commas/sentence | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2422 | tokens/100 tokens | 3059 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IV

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 276 | sentences | 276 |  |
| `sentence.length.mean` | 16.6957 | tokens/sentence | 276 |  |
| `sentence.length.median` | 13 | tokens/sentence | 276 |  |
| `sentence.length.stdev` | 14.2725 | tokens | 276 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 22.0, "p90": 34.5} | tokens | 276 |  |
| `sentence.length.histogram` | {"0-5": 57, "11-15": 45, "16-20": 31, "21-25": 31, "26-30": 16, "31-40": 16, "41+": 20, "6-10": 60} | sentences | 276 |  |
| `sentence.length.cv` | 0.8549 | ratio | 276 |  |
| `paragraph.count` | 60 | paragraphs | 60 |  |
| `paragraph.sentence_count.mean` | 4.6 | sentences/paragraph | 60 |  |
| `paragraph.word_count.mean` | 76.8 | tokens/paragraph | 60 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4333 | ratio | 60 |  |
| `dialogue.character_ratio` | 0.0851 | ratio | 60 |  |
| `lexical.token_count` | 4608 | tokens | 4608 |  |
| `lexical.type_count` | 1138 | types | 1138 |  |
| `lexical.type_token_ratio` | 0.247 | ratio | 4608 |  |
| `lexical.mattr` | 0.7745 | ratio | 4608 |  |
| `lexical.mtld` | 67.486 | tokens/factor | 4608 |  |
| `lexical.hapax_ratio` | 0.1469 | ratio | 4608 |  |
| `repetition.repeated_content_word_types` | 351 | types | 2067 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 39, "word": "ivan"}, {"count": 34, "word": "ilyitch"}, {"count": 27, "word": "said"}, {"count": 24, "word": "doctor"}, {"count": 21, "word": "one"}, {"count": 17, "word": "went"}, {"count": 11, "word": "now"}, {"count": 11, "word": "wife"}, {"count": 10, "word": "appendix"}, {"count": 10, "word": "began"}, {"count": 10, "word": "illness"}, {"count": 10, "word": "just"}, {"count": 10, "word": "praskovya"}, {"count": 10, "word": "put"}, {"count": 10, "word": "will"}, {"count": 9, "word": "doctor's"}, {"count": 9, "word": "everything"}, {"count": 9, "word": "felt"}, {"count": 9, "word": "fyodorovna"}, {"count": 9, "word": "go"}] | word-count list | 2067 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 409 | ngram types | 4608 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 34, "n": 2, "ngram": "ivan ilyitch"}, {"count": 14, "n": 2, "ngram": "the doctor"}, {"count": 11, "n": 2, "ngram": "he said"}, {"count": 9, "n": 2, "ngram": "his wife"}, {"count": 9, "n": 2, "ngram": "praskovya fyodorovna"}, {"count": 8, "n": 2, "ngram": "the doctor's"}, {"count": 7, "n": 2, "ngram": "went to"}, {"count": 6, "n": 2, "ngram": "began to"}, {"count": 6, "n": 2, "ngram": "he went"}, {"count": 6, "n": 2, "ngram": "intestinal appendix"}] | ngram-count list | 4608 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0939 | ratio | 2067 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.2699 | score | 4608 |  |
| `readability.flesch_kincaid_grade` | 7.8998 | grade | 4608 |  |
| `readability.coleman_liau_index` | 8.0807 | grade | 4608 |  |
| `readability.automated_readability_index` | 7.4921 | grade | 4608 |  |
| `readability.smog_index` | 10.7781 | grade | 275 |  |
| `syntax.clause_marker_rate` | 10.6771 | markers/100 tokens | 4608 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6892 | markers/100 tokens | 4608 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0616 | ratio | 276 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2899 | ratio | 276 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0906 | ratio | 276 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0435 | ratio | 276 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4022 | commas/sentence | 276 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4757 | tokens/100 tokens | 4608 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: VI

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 60 | sentences | 60 |  |
| `sentence.length.mean` | 20.8 | tokens/sentence | 60 |  |
| `sentence.length.median` | 14.5 | tokens/sentence | 60 |  |
| `sentence.length.stdev` | 17.5763 | tokens | 60 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.75, "p75": 27.0, "p90": 43.2} | tokens | 60 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 11, "16-20": 3, "21-25": 10, "26-30": 4, "31-40": 4, "41+": 8, "6-10": 11} | sentences | 60 |  |
| `sentence.length.cv` | 0.845 | ratio | 60 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 4.6154 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 96 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1538 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0496 | ratio | 13 |  |
| `lexical.token_count` | 1248 | tokens | 1248 |  |
| `lexical.type_count` | 428 | types | 428 |  |
| `lexical.type_token_ratio` | 0.3429 | ratio | 1248 |  |
| `lexical.mattr` | 0.7307 | ratio | 1248 |  |
| `lexical.mtld` | 49.1965 | tokens/factor | 1248 |  |
| `lexical.hapax_ratio` | 0.2228 | ratio | 1248 |  |
| `repetition.repeated_content_word_types` | 85 | types | 480 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "caius"}, {"count": 6, "word": "ivan"}, {"count": 5, "word": "idea"}, {"count": 5, "word": "ilyitch"}, {"count": 5, "word": "nothing"}, {"count": 5, "word": "old"}, {"count": 5, "word": "one"}, {"count": 5, "word": "thought"}, {"count": 4, "word": "man"}, {"count": 4, "word": "still"}, {"count": 4, "word": "work"}, {"count": 3, "word": "away"}, {"count": 3, "word": "back"}, {"count": 3, "word": "came"}, {"count": 3, "word": "days"}, {"count": 3, "word": "death"}, {"count": 3, "word": "die"}, {"count": 3, "word": "face"}, {"count": 3, "word": "hide"}, {"count": 3, "word": "life"}] | word-count list | 480 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1248 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "ivan ilyitch"}, {"count": 3, "n": 3, "ngram": "look at it"}, {"count": 3, "n": 3, "ngram": "to look at"}, {"count": 3, "n": 2, "ngram": "look at"}, {"count": 3, "n": 2, "ngram": "this idea"}, {"count": 3, "n": 2, "ngram": "to die"}, {"count": 3, "n": 2, "ngram": "to look"}, {"count": 3, "n": 2, "ngram": "tried to"}, {"count": 2, "n": 3, "ngram": "a glimpse of"}, {"count": 2, "n": 3, "ngram": "an abstract man"}] | ngram-count list | 1248 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0958 | ratio | 480 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.7701 | score | 1248 |  |
| `readability.flesch_kincaid_grade` | 7.8582 | grade | 1248 |  |
| `readability.coleman_liau_index` | 6.4948 | grade | 1248 |  |
| `readability.automated_readability_index` | 7.9685 | grade | 1248 |  |
| `readability.smog_index` | 9.4304 | grade | 60 |  |
| `syntax.clause_marker_rate` | 12.0192 | markers/100 tokens | 1248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3269 | markers/100 tokens | 1248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0667 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4333 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.15 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.75 | commas/sentence | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4423 | tokens/100 tokens | 1248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: VII

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 92 | sentences | 92 |  |
| `sentence.length.mean` | 18.663 | tokens/sentence | 92 |  |
| `sentence.length.median` | 14 | tokens/sentence | 92 |  |
| `sentence.length.stdev` | 16.0517 | tokens | 92 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.75, "p75": 22.5, "p90": 39.0} | tokens | 92 |  |
| `sentence.length.histogram` | {"0-5": 16, "11-15": 16, "16-20": 17, "21-25": 3, "26-30": 5, "31-40": 8, "41+": 9, "6-10": 18} | sentences | 92 |  |
| `sentence.length.cv` | 0.8601 | ratio | 92 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 2.6286 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 49.0571 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4857 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.0655 | ratio | 35 |  |
| `lexical.token_count` | 1717 | tokens | 1717 |  |
| `lexical.type_count` | 571 | types | 571 |  |
| `lexical.type_token_ratio` | 0.3326 | ratio | 1717 |  |
| `lexical.mattr` | 0.7843 | ratio | 1717 |  |
| `lexical.mtld` | 68.199 | tokens/factor | 1717 |  |
| `lexical.hapax_ratio` | 0.2137 | ratio | 1717 |  |
| `repetition.repeated_content_word_types` | 125 | types | 787 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 28, "word": "gerasim"}, {"count": 27, "word": "ivan"}, {"count": 23, "word": "ilyitch"}, {"count": 13, "word": "legs"}, {"count": 8, "word": "felt"}, {"count": 8, "word": "one"}, {"count": 7, "word": "just"}, {"count": 7, "word": "said"}, {"count": 6, "word": "came"}, {"count": 6, "word": "lying"}, {"count": 6, "word": "trouble"}, {"count": 5, "word": "lifted"}, {"count": 5, "word": "made"}, {"count": 5, "word": "sick"}, {"count": 4, "word": "away"}, {"count": 4, "word": "clean"}, {"count": 4, "word": "dying"}, {"count": 4, "word": "feel"}, {"count": 4, "word": "hold"}, {"count": 4, "word": "ilyitch's"}] | word-count list | 787 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 136 | ngram types | 1717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 23, "n": 2, "ngram": "ivan ilyitch"}, {"count": 7, "n": 2, "ngram": "his legs"}, {"count": 5, "n": 3, "ngram": "to ivan ilyitch"}, {"count": 5, "n": 2, "ngram": "to ivan"}, {"count": 4, "n": 3, "ngram": "ivan ilyitch was"}, {"count": 4, "n": 2, "ngram": "ilyitch was"}, {"count": 4, "n": 2, "ngram": "ivan ilyitch's"}, {"count": 4, "n": 2, "ngram": "my legs"}, {"count": 3, "n": 3, "ngram": "it seemed to"}, {"count": 3, "n": 3, "ngram": "ivan ilyitch that"}] | ngram-count list | 1717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.122 | ratio | 787 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.6885 | score | 1717 |  |
| `readability.flesch_kincaid_grade` | 8.1756 | grade | 1717 |  |
| `readability.coleman_liau_index` | 7.8428 | grade | 1717 |  |
| `readability.automated_readability_index` | 8.1104 | grade | 1717 |  |
| `readability.smog_index` | 10.3257 | grade | 92 |  |
| `syntax.clause_marker_rate` | 11.0658 | markers/100 tokens | 1717 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0186 | markers/100 tokens | 1717 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0326 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4565 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0761 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0326 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8043 | commas/sentence | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2813 | tokens/100 tokens | 1717 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: VIII

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 167 | sentences | 167 |  |
| `sentence.length.mean` | 15.7904 | tokens/sentence | 167 |  |
| `sentence.length.median` | 10 | tokens/sentence | 167 |  |
| `sentence.length.stdev` | 15.5963 | tokens | 167 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 20.0, "p90": 35.2} | tokens | 167 |  |
| `sentence.length.histogram` | {"0-5": 41, "11-15": 26, "16-20": 16, "21-25": 10, "26-30": 8, "31-40": 12, "41+": 11, "6-10": 43} | sentences | 167 |  |
| `sentence.length.cv` | 0.9877 | ratio | 167 |  |
| `paragraph.count` | 64 | paragraphs | 64 |  |
| `paragraph.sentence_count.mean` | 2.6094 | sentences/paragraph | 64 |  |
| `paragraph.word_count.mean` | 41.2031 | tokens/paragraph | 64 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3906 | ratio | 64 |  |
| `dialogue.character_ratio` | 0.085 | ratio | 64 |  |
| `lexical.token_count` | 2637 | tokens | 2637 |  |
| `lexical.type_count` | 749 | types | 749 |  |
| `lexical.type_token_ratio` | 0.284 | ratio | 2637 |  |
| `lexical.mattr` | 0.7882 | ratio | 2637 |  |
| `lexical.mtld` | 70.5212 | tokens/factor | 2637 |  |
| `lexical.hapax_ratio` | 0.1703 | ratio | 2637 |  |
| `repetition.repeated_content_word_types` | 209 | types | 1188 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "doctor"}, {"count": 24, "word": "ilyitch"}, {"count": 24, "word": "ivan"}, {"count": 14, "word": "always"}, {"count": 11, "word": "came"}, {"count": 11, "word": "pyotr"}, {"count": 10, "word": "pain"}, {"count": 9, "word": "now"}, {"count": 9, "word": "said"}, {"count": 9, "word": "still"}, {"count": 9, "word": "tea"}, {"count": 8, "word": "one"}, {"count": 8, "word": "praskovya"}, {"count": 8, "word": "something"}, {"count": 7, "word": "fyodorovna"}, {"count": 7, "word": "like"}, {"count": 7, "word": "made"}, {"count": 7, "word": "sake"}, {"count": 6, "word": "asked"}, {"count": 6, "word": "away"}] | word-count list | 1188 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 218 | ngram types | 2637 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 24, "n": 2, "ngram": "ivan ilyitch"}, {"count": 18, "n": 2, "ngram": "the doctor"}, {"count": 7, "n": 2, "ngram": "praskovya fyodorovna"}, {"count": 5, "n": 3, "ngram": "always the same"}, {"count": 5, "n": 2, "ngram": "always the"}, {"count": 5, "n": 2, "ngram": "celebrated doctor"}, {"count": 4, "n": 3, "ngram": "the celebrated doctor"}, {"count": 4, "n": 2, "ngram": "and always"}, {"count": 4, "n": 2, "ngram": "came in"}, {"count": 4, "n": 2, "ngram": "fyodor dmitryevitch"}] | ngram-count list | 2637 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0918 | ratio | 1188 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.7266 | score | 2636 |  |
| `readability.flesch_kincaid_grade` | 7.1577 | grade | 2636 |  |
| `readability.coleman_liau_index` | 7.498 | grade | 2636 |  |
| `readability.automated_readability_index` | 6.8251 | grade | 2636 |  |
| `readability.smog_index` | 9.7713 | grade | 162 |  |
| `syntax.clause_marker_rate` | 11.0732 | markers/100 tokens | 2637 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7023 | markers/100 tokens | 2637 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0778 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4012 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1018 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.012 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.479 | commas/sentence | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0618 | tokens/100 tokens | 2637 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IX

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 15.7712 | tokens/sentence | 118 |  |
| `sentence.length.median` | 12 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 13.6577 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.25, "p75": 21.0, "p90": 32.9} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 30, "11-15": 21, "16-20": 15, "21-25": 11, "26-30": 6, "31-40": 8, "41+": 6, "6-10": 21} | sentences | 118 |  |
| `sentence.length.cv` | 0.866 | ratio | 118 |  |
| `paragraph.count` | 34 | paragraphs | 34 |  |
| `paragraph.sentence_count.mean` | 3.4706 | sentences/paragraph | 34 |  |
| `paragraph.word_count.mean` | 54.7353 | tokens/paragraph | 34 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4412 | ratio | 34 |  |
| `dialogue.character_ratio` | 0.1573 | ratio | 34 |  |
| `lexical.token_count` | 1861 | tokens | 1861 |  |
| `lexical.type_count` | 560 | types | 560 |  |
| `lexical.type_token_ratio` | 0.3009 | ratio | 1861 |  |
| `lexical.mattr` | 0.7374 | ratio | 1861 |  |
| `lexical.mtld` | 47.9035 | tokens/factor | 1861 |  |
| `lexical.hapax_ratio` | 0.1859 | ratio | 1861 |  |
| `repetition.repeated_content_word_types` | 143 | types | 777 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "life"}, {"count": 12, "word": "one"}, {"count": 10, "word": "back"}, {"count": 10, "word": "live"}, {"count": 9, "word": "away"}, {"count": 7, "word": "death"}, {"count": 7, "word": "good"}, {"count": 7, "word": "ilyitch"}, {"count": 7, "word": "ivan"}, {"count": 7, "word": "loneliness"}, {"count": 7, "word": "now"}, {"count": 7, "word": "said"}, {"count": 7, "word": "went"}, {"count": 6, "word": "childhood"}, {"count": 6, "word": "going"}, {"count": 6, "word": "pain"}, {"count": 6, "word": "something"}, {"count": 6, "word": "voice"}, {"count": 5, "word": "always"}, {"count": 5, "word": "came"}] | word-count list | 777 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 178 | ngram types | 1861 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "ivan ilyitch"}, {"count": 5, "n": 3, "ngram": "said to himself"}, {"count": 5, "n": 2, "ngram": "he said"}, {"count": 5, "n": 2, "ngram": "life and"}, {"count": 5, "n": 2, "ngram": "said to"}, {"count": 5, "n": 2, "ngram": "the sofa"}, {"count": 5, "n": 2, "ngram": "to live"}, {"count": 4, "n": 3, "ngram": "he said to"}, {"count": 4, "n": 2, "ngram": "beginning of"}, {"count": 4, "n": 2, "ngram": "the back"}] | ngram-count list | 1861 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1351 | ratio | 777 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.9052 | score | 1861 |  |
| `readability.flesch_kincaid_grade` | 6.9025 | grade | 1861 |  |
| `readability.coleman_liau_index` | 7.1166 | grade | 1861 |  |
| `readability.automated_readability_index` | 6.3703 | grade | 1861 |  |
| `readability.smog_index` | 9.9338 | grade | 117 |  |
| `syntax.clause_marker_rate` | 11.6067 | markers/100 tokens | 1861 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6539 | markers/100 tokens | 1861 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0763 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4322 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2288 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0593 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2712 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1822 | tokens/100 tokens | 1861 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: XI

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 69 | sentences | 69 |  |
| `sentence.length.mean` | 15.0725 | tokens/sentence | 69 |  |
| `sentence.length.median` | 11 | tokens/sentence | 69 |  |
| `sentence.length.stdev` | 11.2151 | tokens | 69 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 22.0, "p90": 31.2} | tokens | 69 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 10, "16-20": 7, "21-25": 4, "26-30": 4, "31-40": 8, "41+": 2, "6-10": 22} | sentences | 69 |  |
| `sentence.length.cv` | 0.7441 | ratio | 69 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 2.76 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 41.6 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.1247 | ratio | 25 |  |
| `lexical.token_count` | 1040 | tokens | 1040 |  |
| `lexical.type_count` | 371 | types | 371 |  |
| `lexical.type_token_ratio` | 0.3567 | ratio | 1040 |  |
| `lexical.mattr` | 0.7675 | ratio | 1040 |  |
| `lexical.mtld` | 58.5491 | tokens/factor | 1040 |  |
| `lexical.hapax_ratio` | 0.2192 | ratio | 1040 |  |
| `repetition.repeated_content_word_types` | 75 | types | 439 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "said"}, {"count": 9, "word": "life"}, {"count": 8, "word": "sufferings"}, {"count": 7, "word": "thing"}, {"count": 6, "word": "began"}, {"count": 6, "word": "came"}, {"count": 6, "word": "face"}, {"count": 6, "word": "right"}, {"count": 5, "word": "away"}, {"count": 5, "word": "doctor"}, {"count": 5, "word": "terrible"}, {"count": 5, "word": "wife"}, {"count": 5, "word": "yes"}, {"count": 4, "word": "let"}, {"count": 4, "word": "might"}, {"count": 4, "word": "physical"}, {"count": 4, "word": "saw"}, {"count": 4, "word": "side"}, {"count": 4, "word": "went"}, {"count": 3, "word": "daughter"}] | word-count list | 439 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 74 | ngram types | 1040 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "he said"}, {"count": 5, "n": 3, "ngram": "not the right"}, {"count": 5, "n": 3, "ngram": "the right thing"}, {"count": 5, "n": 2, "ngram": "his wife"}, {"count": 5, "n": 2, "ngram": "right thing"}, {"count": 5, "n": 2, "ngram": "the doctor"}, {"count": 5, "n": 2, "ngram": "the right"}, {"count": 4, "n": 2, "ngram": "let me"}, {"count": 4, "n": 2, "ngram": "might be"}, {"count": 3, "n": 3, "ngram": "let me be"}] | ngram-count list | 1040 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1071 | ratio | 439 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.8078 | score | 1040 |  |
| `readability.flesch_kincaid_grade` | 7.0187 | grade | 1040 |  |
| `readability.coleman_liau_index` | 7.3624 | grade | 1040 |  |
| `readability.automated_readability_index` | 6.507 | grade | 1040 |  |
| `readability.smog_index` | 10.67 | grade | 66 |  |
| `syntax.clause_marker_rate` | 11.8269 | markers/100 tokens | 1040 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4808 | markers/100 tokens | 1040 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1014 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5652 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1449 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.029 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3333 | commas/sentence | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8654 | tokens/100 tokens | 1040 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: XII

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 68 | sentences | 68 |  |
| `sentence.length.mean` | 12.7059 | tokens/sentence | 68 |  |
| `sentence.length.median` | 9 | tokens/sentence | 68 |  |
| `sentence.length.stdev` | 10.1345 | tokens | 68 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.75, "p75": 16.25, "p90": 29.0} | tokens | 68 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 12, "16-20": 5, "21-25": 4, "26-30": 4, "31-40": 4, "41+": 1, "6-10": 21} | sentences | 68 |  |
| `sentence.length.cv` | 0.7976 | ratio | 68 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 2.8333 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 36 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4167 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.1049 | ratio | 24 |  |
| `lexical.token_count` | 864 | tokens | 864 |  |
| `lexical.type_count` | 316 | types | 316 |  |
| `lexical.type_token_ratio` | 0.3657 | ratio | 864 |  |
| `lexical.mattr` | 0.7458 | ratio | 864 |  |
| `lexical.mtld` | 56.475 | tokens/factor | 864 |  |
| `lexical.hapax_ratio` | 0.2303 | ratio | 864 |  |
| `repetition.repeated_content_word_types` | 60 | types | 344 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "death"}, {"count": 7, "word": "right"}, {"count": 6, "word": "said"}, {"count": 5, "word": "felt"}, {"count": 5, "word": "moment"}, {"count": 5, "word": "sorry"}, {"count": 4, "word": "end"}, {"count": 4, "word": "oo"}, {"count": 4, "word": "still"}, {"count": 4, "word": "thing"}, {"count": 4, "word": "thought"}, {"count": 3, "word": "agony"}, {"count": 3, "word": "asked"}, {"count": 3, "word": "became"}, {"count": 3, "word": "forward"}, {"count": 3, "word": "gone"}, {"count": 3, "word": "hand"}, {"count": 3, "word": "hole"}, {"count": 3, "word": "life"}, {"count": 3, "word": "light"}] | word-count list | 344 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 57 | ngram types | 864 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "he felt"}, {"count": 4, "n": 3, "ngram": "the right thing"}, {"count": 4, "n": 2, "ngram": "right thing"}, {"count": 4, "n": 2, "ngram": "sorry for"}, {"count": 4, "n": 2, "ngram": "the end"}, {"count": 4, "n": 2, "ngram": "the right"}, {"count": 3, "n": 3, "ngram": "he asked himself"}, {"count": 3, "n": 2, "ngram": "asked himself"}, {"count": 3, "n": 2, "ngram": "he asked"}, {"count": 3, "n": 2, "ngram": "he thought"}] | ngram-count list | 864 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1105 | ratio | 344 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.5221 | score | 862 |  |
| `readability.flesch_kincaid_grade` | 4.5753 | grade | 862 |  |
| `readability.coleman_liau_index` | 5.5628 | grade | 862 |  |
| `readability.automated_readability_index` | 4.0277 | grade | 862 |  |
| `readability.smog_index` | 7.5765 | grade | 66 |  |
| `syntax.clause_marker_rate` | 10.7639 | markers/100 tokens | 864 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3981 | markers/100 tokens | 864 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0147 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4853 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1176 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1176 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8235 | commas/sentence | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.463 | tokens/100 tokens | 864 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
