# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `b30be857fa1107768537a9abe7d289aecbd26a4b1985bcfd0d495277b76eb3e7`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:22:17Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Riders to the Sea

- Document ID: `doc-c0bdb1affde0`
- Author: J. M. Synge
- Source: `994.txt`
- Sections: 6
- Paragraphs: 173
- Tokens: 5003

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 321 | sentences | 321 |  |
| `sentence.length.mean` | 15.5857 | tokens/sentence | 321 |  |
| `sentence.length.median` | 12 | tokens/sentence | 321 |  |
| `sentence.length.stdev` | 13.5534 | tokens | 321 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 5.0, "p75": 23.0, "p90": 37.0} | tokens | 321 |  |
| `sentence.length.histogram` | {"0-5": 84, "11-15": 56, "16-20": 33, "21-25": 20, "26-30": 22, "31-40": 31, "41+": 18, "6-10": 57} | sentences | 321 |  |
| `sentence.length.cv` | 0.8696 | ratio | 321 |  |
| `paragraph.count` | 173 | paragraphs | 173 |  |
| `paragraph.sentence_count.mean` | 1.8555 | sentences/paragraph | 173 |  |
| `paragraph.word_count.mean` | 28.9191 | tokens/paragraph | 173 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0058 | ratio | 173 |  |
| `dialogue.character_ratio` | 0.0531 | ratio | 173 |  |
| `lexical.token_count` | 5003 | tokens | 5003 |  |
| `lexical.type_count` | 974 | types | 974 |  |
| `lexical.type_token_ratio` | 0.1947 | ratio | 5003 |  |
| `lexical.mattr` | 0.7903 | ratio | 5003 |  |
| `lexical.mtld` | 74.7968 | tokens/factor | 5003 |  |
| `lexical.hapax_ratio` | 0.0985 | ratio | 5003 |  |
| `repetition.repeated_content_word_types` | 361 | types | 2316 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 68, "word": "cathleen"}, {"count": 64, "word": "nora"}, {"count": 41, "word": "maurya"}, {"count": 29, "word": "bartley"}, {"count": 25, "word": "god"}, {"count": 22, "word": "one"}, {"count": 21, "word": "man"}, {"count": 20, "word": "sea"}, {"count": 20, "word": "will"}, {"count": 19, "word": "now"}, {"count": 18, "word": "great"}, {"count": 18, "word": "michael"}, {"count": 17, "word": "old"}, {"count": 14, "word": "coming"}, {"count": 14, "word": "day"}, {"count": 14, "word": "looking"}, {"count": 14, "word": "women"}, {"count": 13, "word": "door"}, {"count": 13, "word": "way"}, {"count": 12, "word": "crying"}] | word-count list | 2316 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 751 | ngram types | 5003 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 20, "n": 2, "ngram": "the sea"}, {"count": 11, "n": 2, "ngram": "the door"}, {"count": 10, "n": 2, "ngram": "bit of"}, {"count": 9, "n": 2, "ngram": "the far"}, {"count": 9, "n": 2, "ngram": "the fire"}, {"count": 8, "n": 2, "ngram": "a great"}, {"count": 8, "n": 2, "ngram": "an old"}, {"count": 8, "n": 2, "ngram": "the bundle"}, {"count": 8, "n": 2, "ngram": "this day"}, {"count": 8, "n": 2, "ngram": "will be"}] | ngram-count list | 5003 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.095 | ratio | 2316 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.653 | score | 5000 |  |
| `readability.flesch_kincaid_grade` | 7.3186 | grade | 5000 |  |
| `readability.coleman_liau_index` | 6.388 | grade | 5000 |  |
| `readability.automated_readability_index` | 7.3901 | grade | 5000 |  |
| `readability.smog_index` | 8.211 | grade | 254 |  |
| `syntax.clause_marker_rate` | 8.8347 | markers/100 tokens | 5003 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1981 | markers/100 tokens | 5003 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0561 | ratio | 321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2523 | ratio | 321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1558 | ratio | 321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0062 | ratio | 321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.9533 | commas/sentence | 321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1593 | tokens/100 tokens | 5003 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 3 | tokens/sentence | 3 |  |
| `sentence.length.median` | 4 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 1.4142 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 1.6, "p25": 2.5, "p75": 4.0, "p90": 4.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.4714 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 3 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 9 | tokens | 9 |  |
| `lexical.type_count` | 9 | types | 9 |  |
| `lexical.type_token_ratio` | 1 | ratio | 9 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 9 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 9 | tokens/factor | 9 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 9 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 66.1 | score | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 6.2756 | grade | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.3911 | grade | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.48 | grade | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 9 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A PLAY IN ONE ACT

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 3.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 4 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 1.6997 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 1.6, "p25": 2.5, "p75": 4.5, "p90": 4.8} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.5099 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 3.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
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
| `readability.flesch_reading_ease` | 69.785 | score | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 6.01 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.524 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.823 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 10 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INTRODUCTION

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 30 | sentences | 30 |  |
| `sentence.length.mean` | 28.6333 | tokens/sentence | 30 |  |
| `sentence.length.median` | 29 | tokens/sentence | 30 |  |
| `sentence.length.stdev` | 16.1441 | tokens | 30 |  |
| `sentence.length.percentiles` | {"p10": 6.8, "p25": 16.0, "p75": 38.75, "p90": 51.5} | tokens | 30 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 4, "21-25": 3, "26-30": 3, "31-40": 6, "41+": 7, "6-10": 1} | sentences | 30 |  |
| `sentence.length.cv` | 0.5638 | ratio | 30 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 3.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 107.375 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0.125 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.16 | ratio | 8 |  |
| `lexical.token_count` | 859 | tokens | 859 |  |
| `lexical.type_count` | 379 | types | 379 |  |
| `lexical.type_token_ratio` | 0.4412 | ratio | 859 |  |
| `lexical.mattr` | 0.7909 | ratio | 859 |  |
| `lexical.mtld` | 84.6063 | tokens/factor | 859 |  |
| `lexical.hapax_ratio` | 0.3097 | ratio | 859 |  |
| `repetition.repeated_content_word_types` | 62 | types | 406 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "great"}, {"count": 6, "word": "play"}, {"count": 5, "word": "life"}, {"count": 5, "word": "synge"}, {"count": 5, "word": "synge's"}, {"count": 5, "word": "tragedy"}, {"count": 4, "word": "aran"}, {"count": 4, "word": "far"}, {"count": 4, "word": "may"}, {"count": 4, "word": "power"}, {"count": 4, "word": "riders"}, {"count": 4, "word": "sea"}, {"count": 3, "word": "inishmaan"}, {"count": 3, "word": "islands"}, {"count": 3, "word": "man"}, {"count": 3, "word": "must"}, {"count": 3, "word": "peace"}, {"count": 2, "word": "among"}, {"count": 2, "word": "art"}, {"count": 2, "word": "beauty"}] | word-count list | 406 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 28 | ngram types | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 3, "ngram": "riders to the"}, {"count": 4, "n": 3, "ngram": "to the sea"}, {"count": 4, "n": 2, "ngram": "riders to"}, {"count": 4, "n": 2, "ngram": "the aran"}, {"count": 4, "n": 2, "ngram": "the play"}, {"count": 4, "n": 2, "ngram": "the sea"}, {"count": 3, "n": 3, "ngram": "the aran islands"}, {"count": 3, "n": 2, "ngram": "aran islands"}, {"count": 3, "n": 2, "ngram": "the far"}, {"count": 2, "n": 3, "ngram": "be leaving things"}] | ngram-count list | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0369 | ratio | 406 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.0879 | score | 857 |  |
| `readability.flesch_kincaid_grade` | 13.2303 | grade | 857 |  |
| `readability.coleman_liau_index` | 9.4832 | grade | 857 |  |
| `readability.automated_readability_index` | 13.9357 | grade | 857 |  |
| `readability.smog_index` | 14.2163 | grade | 30 |  |
| `syntax.clause_marker_rate` | 10.7101 | markers/100 tokens | 859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.7043 | markers/100 tokens | 859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1667 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0333 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8626 | tokens/100 tokens | 859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: RIDERS TO THE SEA

Section ID: `s004`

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

### Section: A PLAY IN ONE ACT

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 10 | tokens/sentence | 1 |  |
| `sentence.length.median` | 10 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 10.0, "p75": 10.0, "p90": 10.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 10 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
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
| `readability.flesch_reading_ease` | 47.3 | score | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 8.8978 | grade | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 12.9244 | grade | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.7133 | grade | 9 | short sample: 9 words is below configured min_words=30 |
| `readability.smog_index` | 13.0239 | grade | 1 | short sample: 9 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PERSONS

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 284 | sentences | 284 |  |
| `sentence.length.mean` | 14.4894 | tokens/sentence | 284 |  |
| `sentence.length.median` | 12 | tokens/sentence | 284 |  |
| `sentence.length.stdev` | 12.5495 | tokens | 284 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 5.0, "p75": 21.0, "p90": 34.0} | tokens | 284 |  |
| `sentence.length.histogram` | {"0-5": 75, "11-15": 53, "16-20": 29, "21-25": 17, "26-30": 19, "31-40": 25, "41+": 11, "6-10": 55} | sentences | 284 |  |
| `sentence.length.cv` | 0.8661 | ratio | 284 |  |
| `paragraph.count` | 158 | paragraphs | 158 |  |
| `paragraph.sentence_count.mean` | 1.7975 | sentences/paragraph | 158 |  |
| `paragraph.word_count.mean` | 26.0443 | tokens/paragraph | 158 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 158 |  |
| `dialogue.character_ratio` | 0.0293 | ratio | 158 |  |
| `lexical.token_count` | 4115 | tokens | 4115 |  |
| `lexical.type_count` | 733 | types | 733 |  |
| `lexical.type_token_ratio` | 0.1781 | ratio | 4115 |  |
| `lexical.mattr` | 0.7886 | ratio | 4115 |  |
| `lexical.mtld` | 72.7046 | tokens/factor | 4115 |  |
| `lexical.hapax_ratio` | 0.0778 | ratio | 4115 |  |
| `repetition.repeated_content_word_types` | 300 | types | 1890 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 68, "word": "cathleen"}, {"count": 64, "word": "nora"}, {"count": 40, "word": "maurya"}, {"count": 28, "word": "bartley"}, {"count": 24, "word": "god"}, {"count": 21, "word": "one"}, {"count": 19, "word": "now"}, {"count": 18, "word": "man"}, {"count": 18, "word": "will"}, {"count": 17, "word": "michael"}, {"count": 15, "word": "old"}, {"count": 14, "word": "day"}, {"count": 14, "word": "looking"}, {"count": 14, "word": "sea"}, {"count": 13, "word": "coming"}, {"count": 13, "word": "door"}, {"count": 13, "word": "way"}, {"count": 13, "word": "women"}, {"count": 12, "word": "crying"}, {"count": 12, "word": "seen"}] | word-count list | 1890 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 626 | ngram types | 4115 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "the sea"}, {"count": 11, "n": 2, "ngram": "the door"}, {"count": 10, "n": 2, "ngram": "bit of"}, {"count": 9, "n": 2, "ngram": "the fire"}, {"count": 8, "n": 2, "ngram": "an old"}, {"count": 8, "n": 2, "ngram": "the bundle"}, {"count": 8, "n": 2, "ngram": "this day"}, {"count": 8, "n": 2, "ngram": "will be"}, {"count": 7, "n": 2, "ngram": "a great"}, {"count": 7, "n": 2, "ngram": "now and"}] | ngram-count list | 4115 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1069 | ratio | 1890 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.7408 | score | 4115 |  |
| `readability.flesch_kincaid_grade` | 6.3029 | grade | 4115 |  |
| `readability.coleman_liau_index` | 5.7144 | grade | 4115 |  |
| `readability.automated_readability_index` | 6.3148 | grade | 4115 |  |
| `readability.smog_index` | 6.6143 | grade | 223 |  |
| `syntax.clause_marker_rate` | 8.5055 | markers/100 tokens | 4115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6974 | markers/100 tokens | 4115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0458 | ratio | 284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2254 | ratio | 284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1725 | ratio | 284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.007 | ratio | 284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8556 | commas/sentence | 284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0207 | tokens/100 tokens | 4115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
