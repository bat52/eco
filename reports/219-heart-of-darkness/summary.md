# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `9b5bfe471ad1fd28f962fd070a8242236372bd6a25afa48a75d99e88653c33ac`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:34:48Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Heart of Darkness

- Document ID: `doc-72391c2c8d9a`
- Author: Joseph Conrad
- Source: `219.txt`
- Sections: 4
- Paragraphs: 202
- Tokens: 38512

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2390 | sentences | 2390 |  |
| `sentence.length.mean` | 16.1138 | tokens/sentence | 2390 |  |
| `sentence.length.median` | 12.5 | tokens/sentence | 2390 |  |
| `sentence.length.stdev` | 13.219 | tokens | 2390 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 22.0, "p90": 34.0} | tokens | 2390 |  |
| `sentence.length.histogram` | {"0-5": 501, "11-15": 399, "16-20": 318, "21-25": 231, "26-30": 129, "31-40": 163, "41+": 144, "6-10": 505} | sentences | 2390 |  |
| `sentence.length.cv` | 0.8204 | ratio | 2390 |  |
| `paragraph.count` | 202 | paragraphs | 202 |  |
| `paragraph.sentence_count.mean` | 11.8317 | sentences/paragraph | 202 |  |
| `paragraph.word_count.mean` | 190.6535 | tokens/paragraph | 202 |  |
| `paragraph.dialogue_tagged_ratio` | 0.896 | ratio | 202 |  |
| `dialogue.character_ratio` | 0.182 | ratio | 202 |  |
| `lexical.token_count` | 38512 | tokens | 38512 |  |
| `lexical.type_count` | 5546 | types | 5546 |  |
| `lexical.type_token_ratio` | 0.144 | ratio | 38512 |  |
| `lexical.mattr` | 0.8052 | ratio | 38512 |  |
| `lexical.mtld` | 89.9533 | tokens/factor | 38512 |  |
| `lexical.hapax_ratio` | 0.0776 | ratio | 38512 |  |
| `repetition.repeated_content_word_types` | 2421 | types | 17940 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 136, "word": "one"}, {"count": 131, "word": "said"}, {"count": 119, "word": "like"}, {"count": 108, "word": "man"}, {"count": 101, "word": "kurtz"}, {"count": 92, "word": "see"}, {"count": 88, "word": "know"}, {"count": 78, "word": "time"}, {"count": 69, "word": "seemed"}, {"count": 67, "word": "made"}, {"count": 63, "word": "came"}, {"count": 62, "word": "back"}, {"count": 62, "word": "little"}, {"count": 61, "word": "though"}, {"count": 56, "word": "looked"}, {"count": 56, "word": "upon"}, {"count": 54, "word": "river"}, {"count": 54, "word": "us"}, {"count": 52, "word": "mr"}, {"count": 52, "word": "something"}] | word-count list | 17940 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4441 | ngram types | 38512 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 46, "n": 2, "ngram": "seemed to"}, {"count": 45, "n": 2, "ngram": "like a"}, {"count": 43, "n": 2, "ngram": "he said"}, {"count": 43, "n": 2, "ngram": "i saw"}, {"count": 43, "n": 2, "ngram": "mr kurtz"}, {"count": 38, "n": 2, "ngram": "i said"}, {"count": 37, "n": 2, "ngram": "as though"}, {"count": 35, "n": 2, "ngram": "the manager"}, {"count": 33, "n": 2, "ngram": "you know"}, {"count": 31, "n": 2, "ngram": "one of"}] | ngram-count list | 38512 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0438 | ratio | 17940 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.6242 | score | 38512 |  |
| `readability.flesch_kincaid_grade` | 7.2959 | grade | 38512 |  |
| `readability.coleman_liau_index` | 7.3481 | grade | 38512 |  |
| `readability.automated_readability_index` | 6.6793 | grade | 38512 |  |
| `readability.smog_index` | 10.2348 | grade | 2376 |  |
| `syntax.clause_marker_rate` | 7.8469 | markers/100 tokens | 38512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3652 | markers/100 tokens | 38512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0603 | ratio | 2390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1331 | ratio | 2390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.064 | ratio | 2390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.064 | ratio | 2390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1925 | commas/sentence | 2390 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3788 | tokens/100 tokens | 38512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 2.5 | tokens/sentence | 4 |  |
| `sentence.length.median` | 3 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 0.866 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 1.6, "p25": 2.5, "p75": 3.0, "p90": 3.0} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.3464 | ratio | 4 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 2.5 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 10 | tokens | 10 |  |
| `lexical.type_count` | 10 | types | 10 |  |
| `lexical.type_token_ratio` | 1 | ratio | 10 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 10 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 10 | tokens/factor | 10 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 10 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 78.245 | score | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 4.83 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.524 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.823 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 1 | short sample: 10 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: I

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 869 | sentences | 869 |  |
| `sentence.length.mean` | 16.6329 | tokens/sentence | 869 |  |
| `sentence.length.median` | 14 | tokens/sentence | 869 |  |
| `sentence.length.stdev` | 12.7992 | tokens | 869 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 22.0, "p90": 34.0} | tokens | 869 |  |
| `sentence.length.histogram` | {"0-5": 149, "11-15": 162, "16-20": 124, "21-25": 77, "26-30": 50, "31-40": 68, "41+": 53, "6-10": 186} | sentences | 869 |  |
| `sentence.length.cv` | 0.7695 | ratio | 869 |  |
| `paragraph.count` | 74 | paragraphs | 74 |  |
| `paragraph.sentence_count.mean` | 11.7432 | sentences/paragraph | 74 |  |
| `paragraph.word_count.mean` | 195.3243 | tokens/paragraph | 74 |  |
| `paragraph.dialogue_tagged_ratio` | 0.8108 | ratio | 74 |  |
| `dialogue.character_ratio` | 0.1684 | ratio | 74 |  |
| `lexical.token_count` | 14454 | tokens | 14454 |  |
| `lexical.type_count` | 3137 | types | 3137 |  |
| `lexical.type_token_ratio` | 0.217 | ratio | 14454 |  |
| `lexical.mattr` | 0.8058 | ratio | 14454 |  |
| `lexical.mtld` | 93.1614 | tokens/factor | 14454 |  |
| `lexical.hapax_ratio` | 0.133 | ratio | 14454 |  |
| `repetition.repeated_content_word_types` | 1091 | types | 6821 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 65, "word": "one"}, {"count": 53, "word": "like"}, {"count": 45, "word": "man"}, {"count": 43, "word": "said"}, {"count": 42, "word": "see"}, {"count": 34, "word": "know"}, {"count": 30, "word": "men"}, {"count": 28, "word": "station"}, {"count": 27, "word": "great"}, {"count": 27, "word": "work"}, {"count": 26, "word": "nothing"}, {"count": 26, "word": "river"}, {"count": 26, "word": "white"}, {"count": 24, "word": "came"}, {"count": 24, "word": "get"}, {"count": 23, "word": "little"}, {"count": 23, "word": "seemed"}, {"count": 23, "word": "time"}, {"count": 23, "word": "went"}, {"count": 23, "word": "without"}] | word-count list | 6821 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1329 | ngram types | 14454 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 19, "n": 2, "ngram": "he said"}, {"count": 19, "n": 2, "ngram": "like a"}, {"count": 18, "n": 2, "ngram": "one of"}, {"count": 17, "n": 2, "ngram": "seemed to"}, {"count": 16, "n": 2, "ngram": "mr kurtz"}, {"count": 15, "n": 2, "ngram": "you know"}, {"count": 13, "n": 2, "ngram": "a little"}, {"count": 13, "n": 2, "ngram": "to get"}, {"count": 12, "n": 2, "ngram": "could see"}, {"count": 12, "n": 2, "ngram": "the station"}] | ngram-count list | 14454 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0415 | ratio | 6821 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.4557 | score | 14454 |  |
| `readability.flesch_kincaid_grade` | 7.4295 | grade | 14454 |  |
| `readability.coleman_liau_index` | 7.2975 | grade | 14454 |  |
| `readability.automated_readability_index` | 6.8215 | grade | 14454 |  |
| `readability.smog_index` | 10.2799 | grade | 868 |  |
| `syntax.clause_marker_rate` | 7.7418 | markers/100 tokens | 14454 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1756 | markers/100 tokens | 14454 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0621 | ratio | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2083 | ratio | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.046 | ratio | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0437 | ratio | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2819 | commas/sentence | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1485 | tokens/100 tokens | 14454 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 737 | sentences | 737 |  |
| `sentence.length.mean` | 16.616 | tokens/sentence | 737 |  |
| `sentence.length.median` | 13 | tokens/sentence | 737 |  |
| `sentence.length.stdev` | 14.2737 | tokens | 737 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 23.0, "p90": 35.0} | tokens | 737 |  |
| `sentence.length.histogram` | {"0-5": 162, "11-15": 129, "16-20": 90, "21-25": 71, "26-30": 39, "31-40": 55, "41+": 48, "6-10": 143} | sentences | 737 |  |
| `sentence.length.cv` | 0.859 | ratio | 737 |  |
| `paragraph.count` | 37 | paragraphs | 37 |  |
| `paragraph.sentence_count.mean` | 19.9189 | sentences/paragraph | 37 |  |
| `paragraph.word_count.mean` | 330.973 | tokens/paragraph | 37 |  |
| `paragraph.dialogue_tagged_ratio` | 0.9459 | ratio | 37 |  |
| `dialogue.character_ratio` | 0.2027 | ratio | 37 |  |
| `lexical.token_count` | 12246 | tokens | 12246 |  |
| `lexical.type_count` | 2724 | types | 2724 |  |
| `lexical.type_token_ratio` | 0.2224 | ratio | 12246 |  |
| `lexical.mattr` | 0.8101 | ratio | 12246 |  |
| `lexical.mtld` | 97.5787 | tokens/factor | 12246 |  |
| `lexical.hapax_ratio` | 0.1367 | ratio | 12246 |  |
| `repetition.repeated_content_word_types` | 928 | types | 5713 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 40, "word": "one"}, {"count": 39, "word": "like"}, {"count": 36, "word": "man"}, {"count": 31, "word": "kurtz"}, {"count": 31, "word": "made"}, {"count": 29, "word": "said"}, {"count": 28, "word": "see"}, {"count": 27, "word": "just"}, {"count": 26, "word": "time"}, {"count": 24, "word": "little"}, {"count": 23, "word": "though"}, {"count": 23, "word": "us"}, {"count": 22, "word": "back"}, {"count": 22, "word": "looked"}, {"count": 21, "word": "came"}, {"count": 21, "word": "well"}, {"count": 20, "word": "know"}, {"count": 20, "word": "manager"}, {"count": 19, "word": "eyes"}, {"count": 19, "word": "two"}] | word-count list | 5713 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1050 | ngram types | 12246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "like a"}, {"count": 18, "n": 2, "ngram": "the manager"}, {"count": 13, "n": 2, "ngram": "as though"}, {"count": 13, "n": 2, "ngram": "the bank"}, {"count": 12, "n": 2, "ngram": "i saw"}, {"count": 12, "n": 2, "ngram": "of course"}, {"count": 12, "n": 2, "ngram": "the pilgrims"}, {"count": 11, "n": 2, "ngram": "mr kurtz"}, {"count": 11, "n": 2, "ngram": "the river"}, {"count": 10, "n": 2, "ngram": "a little"}] | ngram-count list | 12246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0413 | ratio | 5713 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.5972 | score | 12246 |  |
| `readability.flesch_kincaid_grade` | 7.4121 | grade | 12246 |  |
| `readability.coleman_liau_index` | 7.4785 | grade | 12246 |  |
| `readability.automated_readability_index` | 6.9702 | grade | 12246 |  |
| `readability.smog_index` | 10.1936 | grade | 735 |  |
| `syntax.clause_marker_rate` | 8.1333 | markers/100 tokens | 12246 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5032 | markers/100 tokens | 12246 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0801 | ratio | 737 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2212 | ratio | 737 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0936 | ratio | 737 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0733 | ratio | 737 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2185 | commas/sentence | 737 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5352 | tokens/100 tokens | 12246 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: III

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 780 | sentences | 780 |  |
| `sentence.length.mean` | 15.1308 | tokens/sentence | 780 |  |
| `sentence.length.median` | 12 | tokens/sentence | 780 |  |
| `sentence.length.stdev` | 12.5678 | tokens | 780 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 21.0, "p90": 32.0} | tokens | 780 |  |
| `sentence.length.histogram` | {"0-5": 186, "11-15": 108, "16-20": 104, "21-25": 83, "26-30": 40, "31-40": 40, "41+": 43, "6-10": 176} | sentences | 780 |  |
| `sentence.length.cv` | 0.8306 | ratio | 780 |  |
| `paragraph.count` | 87 | paragraphs | 87 |  |
| `paragraph.sentence_count.mean` | 8.9655 | sentences/paragraph | 87 |  |
| `paragraph.word_count.mean` | 135.6552 | tokens/paragraph | 87 |  |
| `paragraph.dialogue_tagged_ratio` | 0.9885 | ratio | 87 |  |
| `dialogue.character_ratio` | 0.1772 | ratio | 87 |  |
| `lexical.token_count` | 11802 | tokens | 11802 |  |
| `lexical.type_count` | 2528 | types | 2528 |  |
| `lexical.type_token_ratio` | 0.2142 | ratio | 11802 |  |
| `lexical.mattr` | 0.799 | ratio | 11802 |  |
| `lexical.mtld` | 81.0138 | tokens/factor | 11802 |  |
| `lexical.hapax_ratio` | 0.1291 | ratio | 11802 |  |
| `repetition.repeated_content_word_types` | 879 | types | 5399 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 59, "word": "said"}, {"count": 48, "word": "kurtz"}, {"count": 34, "word": "know"}, {"count": 31, "word": "one"}, {"count": 31, "word": "seemed"}, {"count": 29, "word": "time"}, {"count": 27, "word": "like"}, {"count": 27, "word": "man"}, {"count": 25, "word": "mr"}, {"count": 25, "word": "upon"}, {"count": 24, "word": "last"}, {"count": 23, "word": "heard"}, {"count": 22, "word": "back"}, {"count": 22, "word": "see"}, {"count": 22, "word": "though"}, {"count": 21, "word": "saw"}, {"count": 20, "word": "head"}, {"count": 20, "word": "life"}, {"count": 20, "word": "something"}, {"count": 19, "word": "looked"}] | word-count list | 5399 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1084 | ngram types | 11802 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 23, "n": 2, "ngram": "seemed to"}, {"count": 21, "n": 2, "ngram": "i saw"}, {"count": 20, "n": 2, "ngram": "i said"}, {"count": 16, "n": 2, "ngram": "mr kurtz"}, {"count": 15, "n": 2, "ngram": "as though"}, {"count": 14, "n": 2, "ngram": "he said"}, {"count": 14, "n": 2, "ngram": "said i"}, {"count": 12, "n": 2, "ngram": "you know"}, {"count": 10, "n": 2, "ngram": "i heard"}, {"count": 10, "n": 2, "ngram": "the manager"}] | ngram-count list | 11802 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0495 | ratio | 5399 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.7857 | score | 11802 |  |
| `readability.flesch_kincaid_grade` | 7.0396 | grade | 11802 |  |
| `readability.coleman_liau_index` | 7.273 | grade | 11802 |  |
| `readability.automated_readability_index` | 6.2388 | grade | 11802 |  |
| `readability.smog_index` | 10.2231 | grade | 773 |  |
| `syntax.clause_marker_rate` | 7.6851 | markers/100 tokens | 11802 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.457 | markers/100 tokens | 11802 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0397 | ratio | 780 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1744 | ratio | 780 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0564 | ratio | 780 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0782 | ratio | 780 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0744 | commas/sentence | 780 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4997 | tokens/100 tokens | 11802 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
