# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `aff3286c81bee345947770f4eb9d1670fb4d54b59dcbf53b11c7c943d4e18b85`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:20:59Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## John Marr and Other Poems

- Document ID: `doc-e111f6d1f441`
- Author: Herman Melville
- Source: `12841.txt`
- Sections: 98
- Paragraphs: 411
- Tokens: 20546

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 883 | sentences | 883 |  |
| `sentence.length.mean` | 23.2684 | tokens/sentence | 883 |  |
| `sentence.length.median` | 21 | tokens/sentence | 883 |  |
| `sentence.length.stdev` | 15.8758 | tokens | 883 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 12.0, "p75": 32.0, "p90": 42.0} | tokens | 883 |  |
| `sentence.length.histogram` | {"0-5": 91, "11-15": 117, "16-20": 124, "21-25": 123, "26-30": 87, "31-40": 142, "41+": 101, "6-10": 98} | sentences | 883 |  |
| `sentence.length.cv` | 0.6823 | ratio | 883 |  |
| `paragraph.count` | 411 | paragraphs | 411 |  |
| `paragraph.sentence_count.mean` | 2.1484 | sentences/paragraph | 411 |  |
| `paragraph.word_count.mean` | 49.9903 | tokens/paragraph | 411 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0024 | ratio | 411 |  |
| `dialogue.character_ratio` | 0.0193 | ratio | 411 |  |
| `lexical.token_count` | 20546 | tokens | 20546 |  |
| `lexical.type_count` | 5672 | types | 5672 |  |
| `lexical.type_token_ratio` | 0.2761 | ratio | 20546 |  |
| `lexical.mattr` | 0.8299 | ratio | 20546 |  |
| `lexical.mtld` | 133.2402 | tokens/factor | 20546 |  |
| `lexical.hapax_ratio` | 0.1803 | ratio | 20546 |  |
| `repetition.repeated_content_word_types` | 1843 | types | 11752 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 76, "word": "o"}, {"count": 63, "word": "like"}, {"count": 61, "word": "never"}, {"count": 54, "word": "yet"}, {"count": 53, "word": "old"}, {"count": 50, "word": "one"}, {"count": 46, "word": "may"}, {"count": 46, "word": "shall"}, {"count": 45, "word": "now"}, {"count": 42, "word": "though"}, {"count": 40, "word": "us"}, {"count": 38, "word": "sea"}, {"count": 37, "word": "man"}, {"count": 34, "word": "heart"}, {"count": 34, "word": "will"}, {"count": 31, "word": "war"}, {"count": 30, "word": "let"}, {"count": 30, "word": "men"}, {"count": 27, "word": "go"}, {"count": 27, "word": "night"}] | word-count list | 11752 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1333 | ngram types | 20546 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 35, "n": 2, "ngram": "o the"}, {"count": 18, "n": 2, "ngram": "the south"}, {"count": 15, "n": 2, "ngram": "the north"}, {"count": 15, "n": 2, "ngram": "the sea"}, {"count": 12, "n": 2, "ngram": "like a"}, {"count": 12, "n": 2, "ngram": "like the"}, {"count": 12, "n": 2, "ngram": "the old"}, {"count": 11, "n": 2, "ngram": "along the"}, {"count": 11, "n": 2, "ngram": "at last"}, {"count": 11, "n": 2, "ngram": "the land"}] | ngram-count list | 20546 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0477 | ratio | 11752 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.6503 | score | 20527 |  |
| `readability.flesch_kincaid_grade` | 11.0427 | grade | 20527 |  |
| `readability.coleman_liau_index` | 9.6237 | grade | 20527 |  |
| `readability.automated_readability_index` | 12.7032 | grade | 20527 |  |
| `readability.smog_index` | 11.857 | grade | 799 |  |
| `syntax.clause_marker_rate` | 9.5736 | markers/100 tokens | 20546 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3924 | markers/100 tokens | 20546 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0838 | ratio | 883 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3873 | ratio | 883 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1359 | ratio | 883 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1869 | ratio | 883 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2865 | commas/sentence | 883 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7787 | tokens/100 tokens | 20546 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 5 | tokens/sentence | 3 |  |
| `sentence.length.median` | 5 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 1.633 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 3.4, "p25": 4.0, "p75": 6.0, "p90": 6.6} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 3 |  |
| `sentence.length.cv` | 0.3266 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 5 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 15 | tokens | 15 |  |
| `lexical.type_count` | 14 | types | 14 |  |
| `lexical.type_token_ratio` | 0.9333 | ratio | 15 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9333 | ratio | 15 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 63 | tokens/factor | 15 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8667 | ratio | 15 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 50.61 | score | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 9.9267 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 10.4507 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.678 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 15 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 6.6667 | markers/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MCMXXII

Section ID: `s002`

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

### Section: CONTENTS

Section ID: `s003`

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

### Section: INTRODUCTORY NOTE

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 42.6667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 31.5 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 38.0292 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 10.5, "p25": 16.5, "p75": 51.0, "p90": 86.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 2, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 3, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 0.8913 | ratio | 6 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 42.6667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.0125 | ratio | 6 |  |
| `lexical.token_count` | 256 | tokens | 256 |  |
| `lexical.type_count` | 165 | types | 165 |  |
| `lexical.type_token_ratio` | 0.6445 | ratio | 256 |  |
| `lexical.mattr` | 0.7422 | ratio | 256 |  |
| `lexical.mtld` | 57.9547 | tokens/factor | 256 |  |
| `lexical.hapax_ratio` | 0.5586 | ratio | 256 |  |
| `repetition.repeated_content_word_types` | 11 | types | 162 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "poems"}, {"count": 2, "word": "dirge"}, {"count": 2, "word": "john"}, {"count": 2, "word": "march"}, {"count": 2, "word": "marr"}, {"count": 2, "word": "pieces"}, {"count": 2, "word": "rebel"}, {"count": 2, "word": "sailors"}, {"count": 2, "word": "slain"}, {"count": 2, "word": "song"}, {"count": 2, "word": "virginia"}] | word-count list | 162 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 10 | ngram types | 256 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "poems from"}, {"count": 2, "n": 3, "ngram": "and other sailors"}, {"count": 2, "n": 3, "ngram": "john marr and"}, {"count": 2, "n": 3, "ngram": "marr and other"}, {"count": 2, "n": 3, "ngram": "on the slain"}, {"count": 2, "n": 2, "ngram": "john marr"}, {"count": 2, "n": 2, "ngram": "marr and"}, {"count": 2, "n": 2, "ngram": "other sailors"}, {"count": 2, "n": 2, "ngram": "pieces the"}, {"count": 2, "n": 2, "ngram": "the slain"}] | ngram-count list | 256 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0494 | ratio | 162 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | -191.4714 | score | 256 |  |
| `readability.flesch_kincaid_grade` | 103.5633 | grade | 256 |  |
| `readability.coleman_liau_index` | 13.0939 | grade | 256 |  |
| `readability.automated_readability_index` | 129.8072 | grade | 256 |  |
| `readability.smog_index` | 43.1183 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0.7812 | markers/100 tokens | 256 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 256 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3906 | tokens/100 tokens | 256 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INTRODUCTORY NOTE

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 28.5 | tokens/sentence | 6 |  |
| `sentence.length.median` | 34 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 14.2332 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 22.0, "p75": 38.5, "p90": 41.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 3, "41+": 1, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 0.4994 | ratio | 6 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 6 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 171 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 171 | tokens | 171 |  |
| `lexical.type_count` | 115 | types | 115 |  |
| `lexical.type_token_ratio` | 0.6725 | ratio | 171 |  |
| `lexical.mattr` | 0.8328 | ratio | 171 |  |
| `lexical.mtld` | 120.7074 | tokens/factor | 171 |  |
| `lexical.hapax_ratio` | 0.5322 | ratio | 171 |  |
| `repetition.repeated_content_word_types` | 7 | types | 88 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "pieces"}, {"count": 3, "word": "verse"}, {"count": 2, "word": "battle"}, {"count": 2, "word": "clear"}, {"count": 2, "word": "personality"}, {"count": 2, "word": "prose"}, {"count": 2, "word": "quality"}] | word-count list | 88 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 171 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "battle pieces"}] | ngram-count list | 171 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0341 | ratio | 88 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.8443 | score | 171 |  |
| `readability.flesch_kincaid_grade` | 14.3636 | grade | 171 |  |
| `readability.coleman_liau_index` | 11.0484 | grade | 171 |  |
| `readability.automated_readability_index` | 15.1581 | grade | 171 |  |
| `readability.smog_index` | 15.47 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 10.5263 | markers/100 tokens | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2632 | markers/100 tokens | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1696 | tokens/100 tokens | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: JOHN MARR AND OTHER SAILORS

Section ID: `s006`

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

### Section: JOHN MARR AND OTHER SAILORS

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 19 | sentences | 19 |  |
| `sentence.length.mean` | 19.1053 | tokens/sentence | 19 |  |
| `sentence.length.median` | 16 | tokens/sentence | 19 |  |
| `sentence.length.stdev` | 12.7523 | tokens | 19 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 9.5, "p75": 29.5, "p90": 36.0} | tokens | 19 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 3, "21-25": 1, "26-30": 3, "31-40": 1, "41+": 2, "6-10": 3} | sentences | 19 |  |
| `sentence.length.cv` | 0.6675 | ratio | 19 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3.8 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 72.6 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0.0116 | ratio | 5 |  |
| `lexical.token_count` | 363 | tokens | 363 |  |
| `lexical.type_count` | 246 | types | 246 |  |
| `lexical.type_token_ratio` | 0.6777 | ratio | 363 |  |
| `lexical.mattr` | 0.9127 | ratio | 363 |  |
| `lexical.mtld` | 231.3191 | tokens/factor | 363 |  |
| `lexical.hapax_ratio` | 0.5399 | ratio | 363 |  |
| `repetition.repeated_content_word_types` | 20 | types | 228 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "ye"}, {"count": 3, "word": "now"}, {"count": 2, "word": "ashore"}, {"count": 2, "word": "beat"}, {"count": 2, "word": "heart-beat"}, {"count": 2, "word": "life"}, {"count": 2, "word": "like"}, {"count": 2, "word": "long"}, {"count": 2, "word": "main"}, {"count": 2, "word": "memory"}, {"count": 2, "word": "musters"}, {"count": 2, "word": "never"}, {"count": 2, "word": "one"}, {"count": 2, "word": "sea"}, {"count": 2, "word": "see"}, {"count": 2, "word": "storm"}, {"count": 2, "word": "though"}, {"count": 2, "word": "vainly"}, {"count": 2, "word": "whither"}, {"count": 2, "word": "world"}] | word-count list | 228 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 363 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "now in"}, {"count": 2, "n": 2, "ngram": "the world"}] | ngram-count list | 363 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0482 | ratio | 228 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.1175 | score | 363 |  |
| `readability.flesch_kincaid_grade` | 8.5046 | grade | 363 |  |
| `readability.coleman_liau_index` | 10.1069 | grade | 363 |  |
| `readability.automated_readability_index` | 10.1156 | grade | 363 |  |
| `readability.smog_index` | 9.135 | grade | 19 | SMOG is unreliable with fewer than 30 sentences (found 19) |
| `syntax.clause_marker_rate` | 10.1928 | markers/100 tokens | 363 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2342 | markers/100 tokens | 363 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8421 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3684 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2632 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2105 | commas/sentence | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2039 | tokens/100 tokens | 363 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: BRIDEGROOM DICK

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 173 | sentences | 173 |  |
| `sentence.length.mean` | 20.3006 | tokens/sentence | 173 |  |
| `sentence.length.median` | 17 | tokens/sentence | 173 |  |
| `sentence.length.stdev` | 14.3003 | tokens | 173 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 9.0, "p75": 30.0, "p90": 37.8} | tokens | 173 |  |
| `sentence.length.histogram` | {"0-5": 25, "11-15": 30, "16-20": 24, "21-25": 14, "26-30": 14, "31-40": 28, "41+": 14, "6-10": 24} | sentences | 173 |  |
| `sentence.length.cv` | 0.7044 | ratio | 173 |  |
| `paragraph.count` | 45 | paragraphs | 45 |  |
| `paragraph.sentence_count.mean` | 3.8444 | sentences/paragraph | 45 |  |
| `paragraph.word_count.mean` | 78.0444 | tokens/paragraph | 45 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 45 |  |
| `dialogue.character_ratio` | 0.0651 | ratio | 45 |  |
| `lexical.token_count` | 3512 | tokens | 3512 |  |
| `lexical.type_count` | 1484 | types | 1484 |  |
| `lexical.type_token_ratio` | 0.4226 | ratio | 3512 |  |
| `lexical.mattr` | 0.8393 | ratio | 3512 |  |
| `lexical.mtld` | 168.167 | tokens/factor | 3512 |  |
| `lexical.hapax_ratio` | 0.3186 | ratio | 3512 |  |
| `repetition.repeated_content_word_types` | 276 | types | 2038 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 52, "word": "o"}, {"count": 27, "word": "old"}, {"count": 16, "word": "never"}, {"count": 16, "word": "wife"}, {"count": 15, "word": "like"}, {"count": 10, "word": "dick"}, {"count": 10, "word": "now"}, {"count": 10, "word": "will"}, {"count": 9, "word": "fine"}, {"count": 8, "word": "along"}, {"count": 8, "word": "heart"}, {"count": 8, "word": "long"}, {"count": 8, "word": "though"}, {"count": 8, "word": "tom"}, {"count": 8, "word": "war"}, {"count": 7, "word": "ay"}, {"count": 7, "word": "man"}, {"count": 7, "word": "may"}, {"count": 7, "word": "us"}, {"count": 6, "word": "ah"}] | word-count list | 2038 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 102 | ngram types | 3512 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 24, "n": 2, "ngram": "o the"}, {"count": 5, "n": 2, "ngram": "along the"}, {"count": 5, "n": 2, "ngram": "like a"}, {"count": 4, "n": 2, "ngram": "ah for"}, {"count": 4, "n": 2, "ngram": "ere the"}, {"count": 4, "n": 2, "ngram": "the old"}, {"count": 4, "n": 2, "ngram": "the sea"}, {"count": 3, "n": 3, "ngram": "o the sea"}, {"count": 3, "n": 3, "ngram": "the laced caps"}, {"count": 3, "n": 2, "ngram": "a grand"}] | ngram-count list | 3512 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0447 | ratio | 2038 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.8911 | score | 3511 |  |
| `readability.flesch_kincaid_grade` | 8.9817 | grade | 3511 |  |
| `readability.coleman_liau_index` | 8.7588 | grade | 3511 |  |
| `readability.automated_readability_index` | 9.826 | grade | 3511 |  |
| `readability.smog_index` | 10.6218 | grade | 168 |  |
| `syntax.clause_marker_rate` | 8.2005 | markers/100 tokens | 3512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9328 | markers/100 tokens | 3512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0636 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5838 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2717 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2254 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6358 | commas/sentence | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3986 | tokens/100 tokens | 3512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TOM DEADLIGHT

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 13 | sentences | 13 |  |
| `sentence.length.mean` | 31.8462 | tokens/sentence | 13 |  |
| `sentence.length.median` | 33 | tokens/sentence | 13 |  |
| `sentence.length.stdev` | 20.0186 | tokens | 13 |  |
| `sentence.length.percentiles` | {"p10": 10.2, "p25": 17.0, "p75": 41.0, "p90": 54.8} | tokens | 13 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 0, "31-40": 3, "41+": 4, "6-10": 2} | sentences | 13 |  |
| `sentence.length.cv` | 0.6286 | ratio | 13 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 1.625 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 51.75 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0 | ratio | 8 |  |
| `lexical.token_count` | 414 | tokens | 414 |  |
| `lexical.type_count` | 236 | types | 236 |  |
| `lexical.type_token_ratio` | 0.57 | ratio | 414 |  |
| `lexical.mattr` | 0.7885 | ratio | 414 |  |
| `lexical.mtld` | 81.2799 | tokens/factor | 414 |  |
| `lexical.hapax_ratio` | 0.4396 | ratio | 414 |  |
| `repetition.repeated_content_word_types` | 29 | types | 209 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "deadman"}, {"count": 3, "word": "good"}, {"count": 3, "word": "matt"}, {"count": 3, "word": "one"}, {"count": 2, "word": "adieu"}, {"count": 2, "word": "boys"}, {"count": 2, "word": "cape"}, {"count": 2, "word": "captains"}, {"count": 2, "word": "dead"}, {"count": 2, "word": "farewell"}, {"count": 2, "word": "feel"}, {"count": 2, "word": "fleet"}, {"count": 2, "word": "give"}, {"count": 2, "word": "grand"}, {"count": 2, "word": "hope"}, {"count": 2, "word": "hove"}, {"count": 2, "word": "jock"}, {"count": 2, "word": "joe"}, {"count": 2, "word": "last"}, {"count": 2, "word": "mind"}] | word-count list | 209 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 31 | ngram types | 414 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "for the deadman"}, {"count": 3, "n": 2, "ngram": "the deadman"}, {"count": 2, "n": 3, "ngram": "adieu to you"}, {"count": 2, "n": 3, "ngram": "and adieu to"}, {"count": 2, "n": 3, "ngram": "farewell and adieu"}, {"count": 2, "n": 3, "ngram": "for to sail"}, {"count": 2, "n": 3, "ngram": "good for to"}, {"count": 2, "n": 3, "ngram": "grand fleet to"}, {"count": 2, "n": 3, "ngram": "have hove my"}, {"count": 2, "n": 3, "ngram": "hove my ship"}] | ngram-count list | 414 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0478 | ratio | 209 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.6725 | score | 413 |  |
| `readability.flesch_kincaid_grade` | 12.8286 | grade | 413 |  |
| `readability.coleman_liau_index` | 8.753 | grade | 413 |  |
| `readability.automated_readability_index` | 14.8684 | grade | 413 |  |
| `readability.smog_index` | 12.231 | grade | 13 | SMOG is unreliable with fewer than 30 sentences (found 13) |
| `syntax.clause_marker_rate` | 10.3865 | markers/100 tokens | 414 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.4155 | markers/100 tokens | 414 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0769 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6154 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1538 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3846 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.9231 | commas/sentence | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2415 | tokens/100 tokens | 414 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: JACK ROY

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 10 | sentences | 10 |  |
| `sentence.length.mean` | 25.9 | tokens/sentence | 10 |  |
| `sentence.length.median` | 22.5 | tokens/sentence | 10 |  |
| `sentence.length.stdev` | 11.1126 | tokens | 10 |  |
| `sentence.length.percentiles` | {"p10": 16.0, "p25": 17.25, "p75": 30.0, "p90": 35.9} | tokens | 10 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 5, "21-25": 0, "26-30": 3, "31-40": 1, "41+": 1, "6-10": 0} | sentences | 10 |  |
| `sentence.length.cv` | 0.4291 | ratio | 10 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 51.8 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0.1712 | ratio | 5 |  |
| `lexical.token_count` | 259 | tokens | 259 |  |
| `lexical.type_count` | 180 | types | 180 |  |
| `lexical.type_token_ratio` | 0.695 | ratio | 259 |  |
| `lexical.mattr` | 0.8386 | ratio | 259 |  |
| `lexical.mtld` | 179.3092 | tokens/factor | 259 |  |
| `lexical.hapax_ratio` | 0.5753 | ratio | 259 |  |
| `repetition.repeated_content_word_types` | 11 | types | 158 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "o"}, {"count": 3, "word": "jack"}, {"count": 3, "word": "thy"}, {"count": 2, "word": "king"}, {"count": 2, "word": "life"}, {"count": 2, "word": "life's"}, {"count": 2, "word": "never"}, {"count": 2, "word": "seas"}, {"count": 2, "word": "shot"}, {"count": 2, "word": "splendid's"}, {"count": 2, "word": "thou"}] | word-count list | 158 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 259 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "o the"}, {"count": 2, "n": 2, "ngram": "in life's"}] | ngram-count list | 259 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0253 | ratio | 158 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.5033 | score | 259 |  |
| `readability.flesch_kincaid_grade` | 12.3705 | grade | 259 |  |
| `readability.coleman_liau_index` | 10.3912 | grade | 259 |  |
| `readability.automated_readability_index` | 13.4151 | grade | 259 |  |
| `readability.smog_index` | 13.0239 | grade | 10 | SMOG is unreliable with fewer than 30 sentences (found 10) |
| `syntax.clause_marker_rate` | 7.722 | markers/100 tokens | 259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0888 | markers/100 tokens | 259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2 | commas/sentence | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7722 | tokens/100 tokens | 259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SEA PIECES

Section ID: `s011`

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

### Section: THE HAGLETS

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 51 | sentences | 51 |  |
| `sentence.length.mean` | 31.6667 | tokens/sentence | 51 |  |
| `sentence.length.median` | 37 | tokens/sentence | 51 |  |
| `sentence.length.stdev` | 12.1117 | tokens | 51 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 25.0, "p75": 40.0, "p90": 41.0} | tokens | 51 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 6, "21-25": 0, "26-30": 2, "31-40": 28, "41+": 8, "6-10": 5} | sentences | 51 |  |
| `sentence.length.cv` | 0.3825 | ratio | 51 |  |
| `paragraph.count` | 40 | paragraphs | 40 |  |
| `paragraph.sentence_count.mean` | 1.275 | sentences/paragraph | 40 |  |
| `paragraph.word_count.mean` | 40.375 | tokens/paragraph | 40 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 40 |  |
| `dialogue.character_ratio` | 0.044 | ratio | 40 |  |
| `lexical.token_count` | 1615 | tokens | 1615 |  |
| `lexical.type_count` | 857 | types | 857 |  |
| `lexical.type_token_ratio` | 0.5307 | ratio | 1615 |  |
| `lexical.mattr` | 0.8532 | ratio | 1615 |  |
| `lexical.mtld` | 217.7642 | tokens/factor | 1615 |  |
| `lexical.hapax_ratio` | 0.4068 | ratio | 1615 |  |
| `repetition.repeated_content_word_types` | 144 | types | 1018 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "like"}, {"count": 6, "word": "hull"}, {"count": 6, "word": "now"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "admiral"}, {"count": 5, "word": "haglets"}, {"count": 5, "word": "old"}, {"count": 5, "word": "take"}, {"count": 5, "word": "trophy"}, {"count": 4, "word": "dream"}, {"count": 4, "word": "fleet"}, {"count": 4, "word": "follow"}, {"count": 4, "word": "heaven"}, {"count": 4, "word": "light"}, {"count": 4, "word": "night"}, {"count": 4, "word": "one"}, {"count": 4, "word": "sea"}, {"count": 4, "word": "seas"}, {"count": 4, "word": "shows"}, {"count": 4, "word": "us"}] | word-count list | 1018 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 60 | ngram types | 1615 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the admiral"}, {"count": 3, "n": 3, "ngram": "of the white"}, {"count": 3, "n": 3, "ngram": "the old year"}, {"count": 3, "n": 2, "ngram": "in dream"}, {"count": 3, "n": 2, "ngram": "now the"}, {"count": 3, "n": 2, "ngram": "old year"}, {"count": 3, "n": 2, "ngram": "the old"}, {"count": 3, "n": 2, "ngram": "the white"}, {"count": 2, "n": 3, "ngram": "a trophy and"}, {"count": 2, "n": 3, "ngram": "abreast their course"}] | ngram-count list | 1615 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0324 | ratio | 1018 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.0779 | score | 1615 |  |
| `readability.flesch_kincaid_grade` | 13.7961 | grade | 1615 |  |
| `readability.coleman_liau_index` | 10.6195 | grade | 1615 |  |
| `readability.automated_readability_index` | 17.2601 | grade | 1615 |  |
| `readability.smog_index` | 11.8943 | grade | 48 |  |
| `syntax.clause_marker_rate` | 9.4737 | markers/100 tokens | 1615 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6625 | markers/100 tokens | 1615 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0196 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6863 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1961 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1569 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3725 | commas/sentence | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.0619 | tokens/100 tokens | 1615 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE AEOLIAN HARP

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 14 | sentences | 14 |  |
| `sentence.length.mean` | 18.3571 | tokens/sentence | 14 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 14 |  |
| `sentence.length.stdev` | 12.0807 | tokens | 14 |  |
| `sentence.length.percentiles` | {"p10": 6.3, "p25": 10.25, "p75": 21.25, "p90": 36.1} | tokens | 14 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 3, "21-25": 1, "26-30": 0, "31-40": 2, "41+": 1, "6-10": 3} | sentences | 14 |  |
| `sentence.length.cv` | 0.6581 | ratio | 14 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 1.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 32.125 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0132 | ratio | 8 |  |
| `lexical.token_count` | 257 | tokens | 257 |  |
| `lexical.type_count` | 178 | types | 178 |  |
| `lexical.type_token_ratio` | 0.6926 | ratio | 257 |  |
| `lexical.mattr` | 0.8285 | ratio | 257 |  |
| `lexical.mtld` | 147.577 | tokens/factor | 257 |  |
| `lexical.hapax_ratio` | 0.5798 | ratio | 257 |  |
| `repetition.repeated_content_word_types` | 13 | types | 167 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "drifted"}, {"count": 4, "word": "never"}, {"count": 3, "word": "o"}, {"count": 3, "word": "wreck"}, {"count": 2, "word": "blue"}, {"count": 2, "word": "day"}, {"count": 2, "word": "harp"}, {"count": 2, "word": "leagues"}, {"count": 2, "word": "night"}, {"count": 2, "word": "real"}, {"count": 2, "word": "sails"}, {"count": 2, "word": "till"}, {"count": 2, "word": "well"}] | word-count list | 167 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 5 | ngram types | 257 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "o the"}, {"count": 2, "n": 3, "ngram": "it has drifted"}, {"count": 2, "n": 2, "ngram": "drifted drifted"}, {"count": 2, "n": 2, "ngram": "has drifted"}, {"count": 2, "n": 2, "ngram": "the harp"}] | ngram-count list | 257 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0958 | ratio | 167 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.3257 | score | 257 |  |
| `readability.flesch_kincaid_grade` | 9.3379 | grade | 257 |  |
| `readability.coleman_liau_index` | 10.6156 | grade | 257 |  |
| `readability.automated_readability_index` | 10.8134 | grade | 257 |  |
| `readability.smog_index` | 10.8912 | grade | 13 | SMOG is unreliable with fewer than 30 sentences (found 13) |
| `syntax.clause_marker_rate` | 5.0584 | markers/100 tokens | 257 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.3346 | markers/100 tokens | 257 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8571 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4286 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3891 | tokens/100 tokens | 257 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TO THE MASTER OF THE _METEOR_

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 31.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 31.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 9.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 23.9, "p25": 26.75, "p75": 36.25, "p90": 39.1} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.3016 | ratio | 2 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 31.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 63 | tokens | 63 |  |
| `lexical.type_count` | 48 | types | 48 |  |
| `lexical.type_token_ratio` | 0.7619 | ratio | 63 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7557 | ratio | 63 |  |
| `lexical.mtld` | 64.7397 | tokens/factor | 63 |  |
| `lexical.hapax_ratio` | 0.6349 | ratio | 63 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "dost"}, {"count": 2, "word": "thee"}, {"count": 2, "word": "think"}] | word-count list | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 5 | ngram types | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "of thee we"}, {"count": 2, "n": 3, "ngram": "thee we think"}, {"count": 2, "n": 2, "ngram": "of thee"}, {"count": 2, "n": 2, "ngram": "thee we"}, {"count": 2, "n": 2, "ngram": "we think"}] | ngram-count list | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0833 | ratio | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.1196 | score | 63 |  |
| `readability.flesch_kincaid_grade` | 11.3045 | grade | 63 |  |
| `readability.coleman_liau_index` | 7.4337 | grade | 63 |  |
| `readability.automated_readability_index` | 13.6833 | grade | 63 |  |
| `readability.smog_index` | 8.8418 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 7.9365 | markers/100 tokens | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7619 | markers/100 tokens | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FAR OFF-SHORE

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 11 | tokens/sentence | 3 |  |
| `sentence.length.median` | 8 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 4.9666 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 7.2, "p25": 7.5, "p75": 13.0, "p90": 16.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 3 |  |
| `sentence.length.cv` | 0.4515 | ratio | 3 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 16.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0.092 | ratio | 2 |  |
| `lexical.token_count` | 33 | tokens | 33 |  |
| `lexical.type_count` | 27 | types | 27 |  |
| `lexical.type_token_ratio` | 0.8182 | ratio | 33 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8182 | ratio | 33 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 50.82 | tokens/factor | 33 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7273 | ratio | 33 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "crew"}] | word-count list | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 33 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 33 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0435 | ratio | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.87 | score | 33 |  |
| `readability.flesch_kincaid_grade` | 4.4333 | grade | 33 |  |
| `readability.coleman_liau_index` | 7.3455 | grade | 33 |  |
| `readability.automated_readability_index` | 4.7655 | grade | 33 |  |
| `readability.smog_index` | 6.4274 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 6.0606 | markers/100 tokens | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE MAN-OF-WAR HAWK

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 23.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 23.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 4.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 19.9, "p25": 21.25, "p75": 25.75, "p90": 27.1} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.1915 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 47 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 47 | tokens | 47 |  |
| `lexical.type_count` | 36 | types | 36 |  |
| `lexical.type_token_ratio` | 0.766 | ratio | 47 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.766 | ratio | 47 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 56.2291 | tokens/factor | 47 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6383 | ratio | 47 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "black"}] | word-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 47 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 47 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.04 | ratio | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.3825 | score | 47 |  |
| `readability.flesch_kincaid_grade` | 7.8856 | grade | 47 |  |
| `readability.coleman_liau_index` | 8.0868 | grade | 47 |  |
| `readability.automated_readability_index` | 10.4628 | grade | 47 |  |
| `readability.smog_index` | 7.1686 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 4.2553 | markers/100 tokens | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.1277 | markers/100 tokens | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE FIGURE-HEAD

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 34.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 33 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 1.8856 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 33.0, "p25": 33.0, "p75": 35.0, "p90": 36.2} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 3, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.0549 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 34.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 103 | tokens | 103 |  |
| `lexical.type_count` | 78 | types | 78 |  |
| `lexical.type_token_ratio` | 0.7573 | ratio | 103 |  |
| `lexical.mattr` | 0.8007 | ratio | 103 |  |
| `lexical.mtld` | 118.8208 | tokens/factor | 103 |  |
| `lexical.hapax_ratio` | 0.6796 | ratio | 103 |  |
| `repetition.repeated_content_word_types` | 2 | types | 58 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "pair"}, {"count": 2, "word": "tears"}] | word-count list | 58 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 103 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 103 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0172 | ratio | 58 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.8527 | score | 103 |  |
| `readability.flesch_kincaid_grade` | 12.4641 | grade | 103 |  |
| `readability.coleman_liau_index` | 7.5429 | grade | 103 |  |
| `readability.automated_readability_index` | 15.1254 | grade | 103 |  |
| `readability.smog_index` | 9.7256 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 16.5049 | markers/100 tokens | 103 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.9417 | markers/100 tokens | 103 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6667 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.6667 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9709 | tokens/100 tokens | 103 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE GOOD CRAFT _SNOW BIRD_

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 17.875 | tokens/sentence | 8 |  |
| `sentence.length.median` | 22.5 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 9.2525 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 16.25, "p75": 23.5, "p90": 25.0} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 6, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 8 |  |
| `sentence.length.cv` | 0.5176 | ratio | 8 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 23.8333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 143 | tokens | 143 |  |
| `lexical.type_count` | 111 | types | 111 |  |
| `lexical.type_token_ratio` | 0.7762 | ratio | 143 |  |
| `lexical.mattr` | 0.8762 | ratio | 143 |  |
| `lexical.mtld` | 178.9288 | tokens/factor | 143 |  |
| `lexical.hapax_ratio` | 0.6573 | ratio | 143 |  |
| `repetition.repeated_content_word_types` | 5 | types | 87 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "bravo"}, {"count": 2, "word": "ice"}, {"count": 2, "word": "port"}, {"count": 2, "word": "though"}, {"count": 2, "word": "yet"}] | word-count list | 87 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 143 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 143 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.023 | ratio | 87 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.6647 | score | 142 |  |
| `readability.flesch_kincaid_grade` | 8.4426 | grade | 142 |  |
| `readability.coleman_liau_index` | 9.4907 | grade | 142 |  |
| `readability.automated_readability_index` | 10.14 | grade | 142 |  |
| `readability.smog_index` | 9.6067 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 11.8881 | markers/100 tokens | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8951 | markers/100 tokens | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.375 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3986 | tokens/100 tokens | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: OLD COUNSEL

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 19 | tokens/sentence | 2 |  |
| `sentence.length.median` | 19 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 10 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 14.0, "p75": 24.0, "p90": 27.0} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 2 |  |
| `sentence.length.cv` | 0.5263 | ratio | 2 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 19 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 38 | tokens | 38 |  |
| `lexical.type_count` | 34 | types | 34 |  |
| `lexical.type_token_ratio` | 0.8947 | ratio | 38 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8947 | ratio | 38 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 101.08 | tokens/factor | 38 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8421 | ratio | 38 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.0439 | score | 38 |  |
| `readability.flesch_kincaid_grade` | 15.9984 | grade | 38 |  |
| `readability.coleman_liau_index` | 10.3453 | grade | 38 |  |
| `readability.automated_readability_index` | 19.1368 | grade | 38 |  |
| `readability.smog_index` | 11.2081 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 5.2632 | markers/100 tokens | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE TUFT OF KELP

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 21 | tokens/sentence | 1 |  |
| `sentence.length.median` | 21 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 21.0, "p25": 21.0, "p75": 21.0, "p90": 21.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 21 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 21 | tokens | 21 |  |
| `lexical.type_count` | 21 | types | 21 |  |
| `lexical.type_token_ratio` | 1 | ratio | 21 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 21 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 21 | tokens/factor | 21 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 21 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 21 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 21 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 72.72 | score | 21 | short sample: 21 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 8.3333 | grade | 21 | short sample: 21 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 4.6305 | grade | 21 | short sample: 21 words is below configured min_words=30 |
| `readability.automated_readability_index` | 6.5643 | grade | 21 | short sample: 21 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 21 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 14.2857 | markers/100 tokens | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 9.5238 | markers/100 tokens | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 5 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE MALDIVE SHARK

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 37.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 30 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 15.5849 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 24.4, "p25": 26.5, "p75": 44.5, "p90": 53.2} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 1, "31-40": 0, "41+": 1, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.4175 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 112 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 112 | tokens | 112 |  |
| `lexical.type_count` | 81 | types | 81 |  |
| `lexical.type_token_ratio` | 0.7232 | ratio | 112 |  |
| `lexical.mattr` | 0.8076 | ratio | 112 |  |
| `lexical.mtld` | 112 | tokens/factor | 112 |  |
| `lexical.hapax_ratio` | 0.6339 | ratio | 112 |  |
| `repetition.repeated_content_word_types` | 1 | types | 60 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "pale"}] | word-count list | 60 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 60 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.3506 | score | 112 |  |
| `readability.flesch_kincaid_grade` | 15.5111 | grade | 112 |  |
| `readability.coleman_liau_index` | 8.9746 | grade | 112 |  |
| `readability.automated_readability_index` | 17.7168 | grade | 112 |  |
| `readability.smog_index` | 14.0682 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 9.8214 | markers/100 tokens | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.7857 | markers/100 tokens | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.6667 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7857 | tokens/100 tokens | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TO NED

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 22.875 | tokens/sentence | 8 |  |
| `sentence.length.median` | 22.5 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 8.9783 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 12.2, "p25": 17.0, "p75": 31.25, "p90": 32.9} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 2, "21-25": 0, "26-30": 1, "31-40": 3, "41+": 0, "6-10": 1} | sentences | 8 |  |
| `sentence.length.cv` | 0.3925 | ratio | 8 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 1.6 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 36.6 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 183 | tokens | 183 |  |
| `lexical.type_count` | 132 | types | 132 |  |
| `lexical.type_token_ratio` | 0.7213 | ratio | 183 |  |
| `lexical.mattr` | 0.8537 | ratio | 183 |  |
| `lexical.mtld` | 183 | tokens/factor | 183 |  |
| `lexical.hapax_ratio` | 0.5847 | ratio | 183 |  |
| `repetition.repeated_content_word_types` | 11 | types | 119 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "ned"}, {"count": 4, "word": "shall"}, {"count": 4, "word": "years"}, {"count": 2, "word": "edens"}, {"count": 2, "word": "ere"}, {"count": 2, "word": "isles"}, {"count": 2, "word": "lads"}, {"count": 2, "word": "old"}, {"count": 2, "word": "us"}, {"count": 2, "word": "world"}, {"count": 2, "word": "yet"}] | word-count list | 119 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 5 | ngram types | 183 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "what years and"}, {"count": 2, "n": 3, "ngram": "years and years"}, {"count": 2, "n": 2, "ngram": "and years"}, {"count": 2, "n": 2, "ngram": "what years"}, {"count": 2, "n": 2, "ngram": "years and"}] | ngram-count list | 183 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0672 | ratio | 119 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.4956 | score | 183 |  |
| `readability.flesch_kincaid_grade` | 10.2252 | grade | 183 |  |
| `readability.coleman_liau_index` | 10.5067 | grade | 183 |  |
| `readability.automated_readability_index` | 12.1162 | grade | 183 |  |
| `readability.smog_index` | 11.933 | grade | 8 | SMOG is unreliable with fewer than 30 sentences (found 8) |
| `syntax.clause_marker_rate` | 12.0219 | markers/100 tokens | 183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8251 | markers/100 tokens | 183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.25 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CROSSING THE TROPICS

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 24.6667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 15.107 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 8.5, "p25": 14.25, "p75": 34.75, "p90": 41.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 2, "41+": 1, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 0.6124 | ratio | 6 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 24.6667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.0278 | ratio | 6 |  |
| `lexical.token_count` | 148 | tokens | 148 |  |
| `lexical.type_count` | 106 | types | 106 |  |
| `lexical.type_token_ratio` | 0.7162 | ratio | 148 |  |
| `lexical.mattr` | 0.8453 | ratio | 148 |  |
| `lexical.mtld` | 126.9773 | tokens/factor | 148 |  |
| `lexical.hapax_ratio` | 0.5811 | ratio | 148 |  |
| `repetition.repeated_content_word_types` | 6 | types | 92 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "love"}, {"count": 4, "word": "thee"}, {"count": 3, "word": "o"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "world's"}, {"count": 2, "word": "yearn"}] | word-count list | 92 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "i yearn"}, {"count": 2, "n": 2, "ngram": "love love"}, {"count": 2, "n": 2, "ngram": "o love"}, {"count": 2, "n": 2, "ngram": "the world's"}] | ngram-count list | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1304 | ratio | 92 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.0424 | score | 148 |  |
| `readability.flesch_kincaid_grade` | 10.1459 | grade | 148 |  |
| `readability.coleman_liau_index` | 7.3954 | grade | 148 |  |
| `readability.automated_readability_index` | 12.751 | grade | 148 |  |
| `readability.smog_index` | 7.5542 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 12.1622 | markers/100 tokens | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7297 | markers/100 tokens | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.5 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6757 | tokens/100 tokens | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE BERG

Section ID: `s024`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 28.375 | tokens/sentence | 8 |  |
| `sentence.length.median` | 26 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 14.326 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 16.0, "p25": 22.75, "p75": 34.75, "p90": 44.5} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 2, "26-30": 2, "31-40": 2, "41+": 1, "6-10": 0} | sentences | 8 |  |
| `sentence.length.cv` | 0.5049 | ratio | 8 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2.6667 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 75.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 227 | tokens | 227 |  |
| `lexical.type_count` | 170 | types | 170 |  |
| `lexical.type_token_ratio` | 0.7489 | ratio | 227 |  |
| `lexical.mattr` | 0.9082 | ratio | 227 |  |
| `lexical.mtld` | 253.1249 | tokens/factor | 227 |  |
| `lexical.hapax_ratio` | 0.652 | ratio | 227 |  |
| `repetition.repeated_content_word_types` | 7 | types | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "ship"}, {"count": 3, "word": "one"}, {"count": 3, "word": "thy"}, {"count": 3, "word": "went"}, {"count": 2, "word": "along"}, {"count": 2, "word": "lumbering"}, {"count": 2, "word": "though"}] | word-count list | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 227 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "went down"}, {"count": 2, "n": 3, "ngram": "ship went down"}, {"count": 2, "n": 2, "ngram": "a lumbering"}, {"count": 2, "n": 2, "ngram": "ship went"}] | ngram-count list | 227 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.027 | ratio | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.0698 | score | 227 |  |
| `readability.flesch_kincaid_grade` | 14.4712 | grade | 227 |  |
| `readability.coleman_liau_index` | 11.5993 | grade | 227 |  |
| `readability.automated_readability_index` | 17.4628 | grade | 227 |  |
| `readability.smog_index` | 14.5546 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 10.5727 | markers/100 tokens | 227 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4053 | markers/100 tokens | 227 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.75 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 227 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE ENVIABLE ISLES

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 18.6667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 14.3023 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 9.25, "p75": 23.25, "p90": 35.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 2, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 2} | sentences | 6 |  |
| `sentence.length.cv` | 0.7662 | ratio | 6 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 28 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0.0161 | ratio | 4 |  |
| `lexical.token_count` | 112 | tokens | 112 |  |
| `lexical.type_count` | 85 | types | 85 |  |
| `lexical.type_token_ratio` | 0.7589 | ratio | 112 |  |
| `lexical.mattr` | 0.8225 | ratio | 112 |  |
| `lexical.mtld` | 130.0859 | tokens/factor | 112 |  |
| `lexical.hapax_ratio` | 0.6429 | ratio | 112 |  |
| `repetition.repeated_content_word_types` | 2 | types | 68 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "sleep"}, {"count": 2, "word": "storms"}] | word-count list | 68 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0294 | ratio | 68 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.5294 | score | 112 |  |
| `readability.flesch_kincaid_grade` | 9.2656 | grade | 112 |  |
| `readability.coleman_liau_index` | 10.4936 | grade | 112 |  |
| `readability.automated_readability_index` | 11.8902 | grade | 112 |  |
| `readability.smog_index` | 9.3871 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 10.7143 | markers/100 tokens | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4643 | markers/100 tokens | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8929 | tokens/100 tokens | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PEBBLES

Section ID: `s026`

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

Section ID: `s027`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 28 | tokens/sentence | 1 |  |
| `sentence.length.median` | 28 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 28.0, "p25": 28.0, "p75": 28.0, "p90": 28.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 28 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 28 | tokens | 28 |  |
| `lexical.type_count` | 23 | types | 23 |  |
| `lexical.type_token_ratio` | 0.8214 | ratio | 28 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8214 | ratio | 28 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 43.904 | tokens/factor | 28 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7143 | ratio | 28 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 28 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 28 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 66.6221 | score | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 10.9229 | grade | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 9.3929 | grade | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.automated_readability_index` | 13.5968 | grade | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 28 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 17.8571 | markers/100 tokens | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 7.1429 | markers/100 tokens | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 21 | tokens/sentence | 3 |  |
| `sentence.length.median` | 13 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 12.0277 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 12.2, "p25": 12.5, "p75": 25.5, "p90": 33.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.5727 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 63 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 63 | tokens | 63 |  |
| `lexical.type_count` | 47 | types | 47 |  |
| `lexical.type_token_ratio` | 0.746 | ratio | 63 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7814 | ratio | 63 |  |
| `lexical.mtld` | 54.475 | tokens/factor | 63 |  |
| `lexical.hapax_ratio` | 0.6032 | ratio | 63 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "schools"}, {"count": 2, "word": "shall"}, {"count": 2, "word": "truth"}] | word-count list | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "shall it"}, {"count": 2, "n": 2, "ngram": "the schools"}] | ngram-count list | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0833 | ratio | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.4057 | score | 63 |  |
| `readability.flesch_kincaid_grade` | 7.9587 | grade | 63 |  |
| `readability.coleman_liau_index` | 8.1771 | grade | 63 |  |
| `readability.automated_readability_index` | 9.4052 | grade | 63 |  |
| `readability.smog_index` | 10.5042 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 11.1111 | markers/100 tokens | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1746 | markers/100 tokens | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: III

Section ID: `s029`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 42 | tokens/sentence | 1 |  |
| `sentence.length.median` | 42 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 42.0, "p25": 42.0, "p75": 42.0, "p90": 42.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 42 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 42 | tokens | 42 |  |
| `lexical.type_count` | 32 | types | 32 |  |
| `lexical.type_token_ratio` | 0.7619 | ratio | 42 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7619 | ratio | 42 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 49.392 | tokens/factor | 42 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6429 | ratio | 42 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "echo"}] | word-count list | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 42 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 42 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0435 | ratio | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.4907 | score | 42 |  |
| `readability.flesch_kincaid_grade` | 14.8376 | grade | 42 |  |
| `readability.coleman_liau_index` | 6.8752 | grade | 42 |  |
| `readability.automated_readability_index` | 18.2979 | grade | 42 |  |
| `readability.smog_index` | 8.8418 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 9.5238 | markers/100 tokens | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7619 | markers/100 tokens | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IV

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 12 | tokens/sentence | 3 |  |
| `sentence.length.median` | 14 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 8.2865 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 3.6, "p25": 7.5, "p75": 17.5, "p90": 19.6} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.6905 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 12 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 36 | tokens | 36 |  |
| `lexical.type_count` | 30 | types | 30 |  |
| `lexical.type_token_ratio` | 0.8333 | ratio | 36 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8333 | ratio | 36 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 60.48 | tokens/factor | 36 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6944 | ratio | 36 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 21 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "implacable"}] | word-count list | 21 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0952 | ratio | 21 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.215 | score | 36 |  |
| `readability.flesch_kincaid_grade` | 11.4244 | grade | 36 |  |
| `readability.coleman_liau_index` | 11.9556 | grade | 36 |  |
| `readability.automated_readability_index` | 11.12 | grade | 36 |  |
| `readability.smog_index` | 14.5546 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 5.5556 | markers/100 tokens | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5556 | markers/100 tokens | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: VI

Section ID: `s031`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 15.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 1.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 14.3, "p25": 14.75, "p75": 16.25, "p90": 16.7} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.0968 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 31 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 31 | tokens | 31 |  |
| `lexical.type_count` | 26 | types | 26 |  |
| `lexical.type_token_ratio` | 0.8387 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8387 | ratio | 31 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 53.816 | tokens/factor | 31 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7419 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 18 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 18 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 31 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 31 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 18 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 65.567 | score | 31 |  |
| `readability.flesch_kincaid_grade` | 7.9647 | grade | 31 |  |
| `readability.coleman_liau_index` | 9.0348 | grade | 31 |  |
| `readability.automated_readability_index` | 7.7429 | grade | 31 |  |
| `readability.smog_index` | 10.1258 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 6.4516 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: VII

Section ID: `s032`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 32 | tokens/sentence | 1 |  |
| `sentence.length.median` | 32 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 32.0, "p25": 32.0, "p75": 32.0, "p90": 32.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 32 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 32 | tokens | 32 |  |
| `lexical.type_count` | 29 | types | 29 |  |
| `lexical.type_token_ratio` | 0.9062 | ratio | 32 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9062 | ratio | 32 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 95.5733 | tokens/factor | 32 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8125 | ratio | 32 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 19 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "healed"}] | word-count list | 19 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 32 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 32 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.0526 | ratio | 19 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 47.455 | score | 32 |  |
| `readability.flesch_kincaid_grade` | 14.59 | grade | 32 |  |
| `readability.coleman_liau_index` | 9.5512 | grade | 32 |  |
| `readability.automated_readability_index` | 15.6178 | grade | 32 |  |
| `readability.smog_index` | 15.9032 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 6.25 | markers/100 tokens | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.125 | markers/100 tokens | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: POEMS FROM TIMOLEON

Section ID: `s033`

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

### Section: LINES TRACED UNDER AN IMAGE OF AMOR THREATENING

Section ID: `s034`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 15.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 3.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 12.7, "p25": 13.75, "p75": 17.25, "p90": 18.3} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.2258 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 31 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 31 | tokens | 31 |  |
| `lexical.type_count` | 27 | types | 27 |  |
| `lexical.type_token_ratio` | 0.871 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.871 | ratio | 31 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 67.27 | tokens/factor | 31 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7742 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "fear"}, {"count": 2, "word": "never"}] | word-count list | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 31 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "fear me"}] | ngram-count list | 31 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.0251 | score | 31 |  |
| `readability.flesch_kincaid_grade` | 7.2034 | grade | 31 |  |
| `readability.coleman_liau_index` | 9.0348 | grade | 31 |  |
| `readability.automated_readability_index` | 7.7429 | grade | 31 |  |
| `readability.smog_index` | 7.1686 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 6.4516 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE NIGHT MARCH

Section ID: `s035`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 22 | tokens/sentence | 3 |  |
| `sentence.length.median` | 22 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 0.8165 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 21.2, "p25": 21.5, "p75": 22.5, "p90": 22.8} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 3, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.0371 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 22 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 66 | tokens | 66 |  |
| `lexical.type_count` | 53 | types | 53 |  |
| `lexical.type_token_ratio` | 0.803 | ratio | 66 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8035 | ratio | 66 |  |
| `lexical.mtld` | 93.8215 | tokens/factor | 66 |  |
| `lexical.hapax_ratio` | 0.7273 | ratio | 66 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 40 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "stream"}] | word-count list | 40 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 66 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 66 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.025 | ratio | 40 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.9868 | score | 66 |  |
| `readability.flesch_kincaid_grade` | 8.5445 | grade | 66 |  |
| `readability.coleman_liau_index` | 9.9382 | grade | 66 |  |
| `readability.automated_readability_index` | 11.2645 | grade | 66 |  |
| `readability.smog_index` | 6.4274 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 10.6061 | markers/100 tokens | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.5152 | markers/100 tokens | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6667 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE RAVAGED VILLA

Section ID: `s036`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 22 | tokens/sentence | 2 |  |
| `sentence.length.median` | 22 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 0 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 22.0, "p25": 22.0, "p75": 22.0, "p90": 22.0} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 2, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 44 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 44 | tokens | 44 |  |
| `lexical.type_count` | 36 | types | 36 |  |
| `lexical.type_token_ratio` | 0.8182 | ratio | 44 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8182 | ratio | 44 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 67.76 | tokens/factor | 44 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7273 | ratio | 44 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 28 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 28 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 28 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.2186 | score | 44 |  |
| `readability.flesch_kincaid_grade` | 9.3491 | grade | 44 |  |
| `readability.coleman_liau_index` | 8.5127 | grade | 44 |  |
| `readability.automated_readability_index` | 10.1227 | grade | 44 |  |
| `readability.smog_index` | 8.8418 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 6.8182 | markers/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE NEW ZEALOT TO THE SUN

Section ID: `s037`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 29.5 | tokens/sentence | 6 |  |
| `sentence.length.median` | 29 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 2.6926 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 26.5, "p25": 27.5, "p75": 32.0, "p90": 33.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 4, "31-40": 2, "41+": 0, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 0.0913 | ratio | 6 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 29.5 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 177 | tokens | 177 |  |
| `lexical.type_count` | 138 | types | 138 |  |
| `lexical.type_token_ratio` | 0.7797 | ratio | 177 |  |
| `lexical.mattr` | 0.8958 | ratio | 177 |  |
| `lexical.mtld` | 224.9262 | tokens/factor | 177 |  |
| `lexical.hapax_ratio` | 0.6893 | ratio | 177 |  |
| `repetition.repeated_content_word_types` | 5 | types | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "shall"}, {"count": 2, "word": "came"}, {"count": 2, "word": "climes"}, {"count": 2, "word": "man"}, {"count": 2, "word": "ray"}] | word-count list | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 177 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 177 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.025 | ratio | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.4891 | score | 177 |  |
| `readability.flesch_kincaid_grade` | 12.8483 | grade | 177 |  |
| `readability.coleman_liau_index` | 11.899 | grade | 177 |  |
| `readability.automated_readability_index` | 16.3112 | grade | 177 |  |
| `readability.smog_index` | 12.458 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 6.7797 | markers/100 tokens | 177 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.2599 | markers/100 tokens | 177 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.1667 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.565 | tokens/100 tokens | 177 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MONODY

Section ID: `s038`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 34.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 34.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 3.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 31.7, "p25": 32.75, "p75": 36.25, "p90": 37.3} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 2, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.1014 | ratio | 2 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 34.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 69 | tokens | 69 |  |
| `lexical.type_count` | 52 | types | 52 |  |
| `lexical.type_token_ratio` | 0.7536 | ratio | 69 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.79 | ratio | 69 |  |
| `lexical.mtld` | 59.0705 | tokens/factor | 69 |  |
| `lexical.hapax_ratio` | 0.6232 | ratio | 69 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "ease"}, {"count": 2, "word": "now"}] | word-count list | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 69 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 69 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0278 | ratio | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.6958 | score | 69 |  |
| `readability.flesch_kincaid_grade` | 13.0853 | grade | 69 |  |
| `readability.coleman_liau_index` | 8.9925 | grade | 69 |  |
| `readability.automated_readability_index` | 16.3665 | grade | 69 |  |
| `readability.smog_index` | 11.2081 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 10.1449 | markers/100 tokens | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8986 | markers/100 tokens | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: LONE FOUNTS

Section ID: `s039`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 27 | tokens/sentence | 2 |  |
| `sentence.length.median` | 27 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 7 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 21.4, "p25": 23.5, "p75": 30.5, "p90": 32.6} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.2593 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 54 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 54 | tokens | 54 |  |
| `lexical.type_count` | 42 | types | 42 |  |
| `lexical.type_token_ratio` | 0.7778 | ratio | 54 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.772 | ratio | 54 |  |
| `lexical.mtld` | 68.04 | tokens/factor | 54 |  |
| `lexical.hapax_ratio` | 0.6481 | ratio | 54 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "stand"}, {"count": 2, "word": "wise"}] | word-count list | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 54 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "stand where"}] | ngram-count list | 54 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0857 | ratio | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.0633 | score | 54 |  |
| `readability.flesch_kincaid_grade` | 10.8919 | grade | 54 |  |
| `readability.coleman_liau_index` | 12.177 | grade | 54 |  |
| `readability.automated_readability_index` | 15.3583 | grade | 54 |  |
| `readability.smog_index` | 11.2081 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 12.963 | markers/100 tokens | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 7.4074 | markers/100 tokens | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE BENCH OF BOORS

Section ID: `s040`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 22.25 | tokens/sentence | 4 |  |
| `sentence.length.median` | 24 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 8.1356 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 13.1, "p25": 16.25, "p75": 30.0, "p90": 30.0} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 1, "21-25": 0, "26-30": 2, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.3656 | ratio | 4 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 29.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 89 | tokens | 89 |  |
| `lexical.type_count` | 63 | types | 63 |  |
| `lexical.type_token_ratio` | 0.7079 | ratio | 89 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7805 | ratio | 89 |  |
| `lexical.mtld` | 89 | tokens/factor | 89 |  |
| `lexical.hapax_ratio` | 0.5843 | ratio | 89 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 6 | types | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "boors"}, {"count": 3, "word": "doors"}, {"count": 3, "word": "low"}, {"count": 3, "word": "within"}, {"count": 2, "word": "doze"}, {"count": 2, "word": "thought's"}] | word-count list | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6 | ngram types | 89 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "low doors the"}, {"count": 3, "n": 3, "ngram": "within low doors"}, {"count": 3, "n": 2, "ngram": "doors the"}, {"count": 3, "n": 2, "ngram": "low doors"}, {"count": 3, "n": 2, "ngram": "within low"}, {"count": 2, "n": 2, "ngram": "boors their"}] | ngram-count list | 89 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1587 | ratio | 63 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.431 | score | 89 |  |
| `readability.flesch_kincaid_grade` | 9.6605 | grade | 89 |  |
| `readability.coleman_liau_index` | 10.8822 | grade | 89 |  |
| `readability.automated_readability_index` | 12.1337 | grade | 89 |  |
| `readability.smog_index` | 10.6864 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 5.618 | markers/100 tokens | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.25 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1236 | tokens/100 tokens | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ART

Section ID: `s041`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 22 | tokens/sentence | 3 |  |
| `sentence.length.median` | 15 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 12.083 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 12.6, "p25": 13.5, "p75": 27.0, "p90": 34.2} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.5492 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 66 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 66 | tokens | 66 |  |
| `lexical.type_count` | 54 | types | 54 |  |
| `lexical.type_token_ratio` | 0.8182 | ratio | 66 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8141 | ratio | 66 |  |
| `lexical.mtld` | 101.64 | tokens/factor | 66 |  |
| `lexical.hapax_ratio` | 0.7273 | ratio | 66 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 45 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "mate"}, {"count": 2, "word": "must"}] | word-count list | 45 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 66 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 66 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0444 | ratio | 45 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.8595 | score | 66 |  |
| `readability.flesch_kincaid_grade` | 9.2597 | grade | 66 |  |
| `readability.coleman_liau_index` | 9.5818 | grade | 66 |  |
| `readability.automated_readability_index` | 10.9791 | grade | 66 |  |
| `readability.smog_index` | 11.2081 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 10.6061 | markers/100 tokens | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE ENTHUSIAST

Section ID: `s042`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 19.1818 | tokens/sentence | 11 |  |
| `sentence.length.median` | 22 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 9.8794 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 12.0, "p75": 23.0, "p90": 24.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 1, "21-25": 5, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 1} | sentences | 11 |  |
| `sentence.length.cv` | 0.515 | ratio | 11 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 1.375 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 26.375 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0357 | ratio | 8 |  |
| `lexical.token_count` | 211 | tokens | 211 |  |
| `lexical.type_count` | 155 | types | 155 |  |
| `lexical.type_token_ratio` | 0.7346 | ratio | 211 |  |
| `lexical.mattr` | 0.8575 | ratio | 211 |  |
| `lexical.mtld` | 222.605 | tokens/factor | 211 |  |
| `lexical.hapax_ratio` | 0.6114 | ratio | 211 |  |
| `repetition.repeated_content_word_types` | 9 | types | 129 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "shall"}, {"count": 3, "word": "light"}, {"count": 3, "word": "though"}, {"count": 2, "word": "go"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "pelted"}, {"count": 2, "word": "saw"}, {"count": 2, "word": "shadow"}, {"count": 2, "word": "ties"}] | word-count list | 129 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 211 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "i saw"}, {"count": 2, "n": 2, "ngram": "my shadow"}] | ngram-count list | 211 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0698 | ratio | 129 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.1744 | score | 211 |  |
| `readability.flesch_kincaid_grade` | 9.1562 | grade | 211 |  |
| `readability.coleman_liau_index` | 9.1327 | grade | 211 |  |
| `readability.automated_readability_index` | 11.2752 | grade | 211 |  |
| `readability.smog_index` | 9.995 | grade | 9 | SMOG is unreliable with fewer than 30 sentences (found 9) |
| `syntax.clause_marker_rate` | 11.3744 | markers/100 tokens | 211 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.1611 | markers/100 tokens | 211 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8182 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2727 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0909 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 211 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE MARCHIONESS OF BRINVILLIERS

Section ID: `s043`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 44 | tokens/sentence | 1 |  |
| `sentence.length.median` | 44 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 44.0, "p25": 44.0, "p75": 44.0, "p90": 44.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 44 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 44 | tokens | 44 |  |
| `lexical.type_count` | 38 | types | 38 |  |
| `lexical.type_token_ratio` | 0.8636 | ratio | 44 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8636 | ratio | 44 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 90.3467 | tokens/factor | 44 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7727 | ratio | 44 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 28 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 28 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 28 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.1205 | score | 44 |  |
| `readability.flesch_kincaid_grade` | 18.7336 | grade | 44 |  |
| `readability.coleman_liau_index` | 12.3927 | grade | 44 |  |
| `readability.automated_readability_index` | 23.6918 | grade | 44 |  |
| `readability.smog_index` | 13.0239 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 6.8182 | markers/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2727 | tokens/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE AGE OF THE ANTONINES

Section ID: `s044`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 24.625 | tokens/sentence | 8 |  |
| `sentence.length.median` | 24 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 9.8354 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 12.7, "p25": 19.75, "p75": 26.75, "p90": 35.9} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 0, "21-25": 4, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 0} | sentences | 8 |  |
| `sentence.length.cv` | 0.3994 | ratio | 8 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2.6667 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 65.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 197 | tokens | 197 |  |
| `lexical.type_count` | 120 | types | 120 |  |
| `lexical.type_token_ratio` | 0.6091 | ratio | 197 |  |
| `lexical.mattr` | 0.7526 | ratio | 197 |  |
| `lexical.mtld` | 61.2963 | tokens/factor | 197 |  |
| `lexical.hapax_ratio` | 0.5076 | ratio | 197 |  |
| `repetition.repeated_content_word_types` | 6 | types | 107 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "age"}, {"count": 6, "word": "antonines"}, {"count": 2, "word": "faith"}, {"count": 2, "word": "fate"}, {"count": 2, "word": "o"}, {"count": 2, "word": "world"}] | word-count list | 107 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 10 | ngram types | 197 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the antonines"}, {"count": 5, "n": 3, "ngram": "of the antonines"}, {"count": 5, "n": 2, "ngram": "the age"}, {"count": 4, "n": 3, "ngram": "age of the"}, {"count": 4, "n": 3, "ngram": "the age of"}, {"count": 4, "n": 2, "ngram": "age of"}, {"count": 3, "n": 3, "ngram": "in the age"}, {"count": 2, "n": 2, "ngram": "of fate"}, {"count": 2, "n": 2, "ngram": "the world"}, {"count": 2, "n": 2, "ngram": "while faith"}] | ngram-count list | 197 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0467 | ratio | 107 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.5909 | score | 197 |  |
| `readability.flesch_kincaid_grade` | 11.2046 | grade | 197 |  |
| `readability.coleman_liau_index` | 8.6073 | grade | 197 |  |
| `readability.automated_readability_index` | 11.3961 | grade | 197 |  |
| `readability.smog_index` | 13.4279 | grade | 8 | SMOG is unreliable with fewer than 30 sentences (found 8) |
| `syntax.clause_marker_rate` | 6.0914 | markers/100 tokens | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.5228 | markers/100 tokens | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.25 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.375 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5076 | tokens/100 tokens | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: HERBA SANTA

Section ID: `s045`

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

Section ID: `s046`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 19 | tokens/sentence | 2 |  |
| `sentence.length.median` | 19 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 6 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 14.2, "p25": 16.0, "p75": 22.0, "p90": 23.8} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.3158 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 38 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 38 | tokens | 38 |  |
| `lexical.type_count` | 36 | types | 36 |  |
| `lexical.type_token_ratio` | 0.9474 | ratio | 38 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9474 | ratio | 38 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 202.16 | tokens/factor | 38 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8947 | ratio | 38 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 26 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 26 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 26 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.3289 | score | 38 |  |
| `readability.flesch_kincaid_grade` | 8.5884 | grade | 38 |  |
| `readability.coleman_liau_index` | 10.6495 | grade | 38 |  |
| `readability.automated_readability_index` | 10.5045 | grade | 38 |  |
| `readability.smog_index` | 8.8418 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 10.5263 | markers/100 tokens | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 7.8947 | markers/100 tokens | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s047`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 15 | tokens/sentence | 5 |  |
| `sentence.length.median` | 16 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 5.6569 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 8.6, "p25": 14.0, "p75": 18.0, "p90": 20.4} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.3771 | ratio | 5 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 37.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 75 | tokens | 75 |  |
| `lexical.type_count` | 66 | types | 66 |  |
| `lexical.type_token_ratio` | 0.88 | ratio | 75 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9323 | ratio | 75 |  |
| `lexical.mtld` | 175 | tokens/factor | 75 |  |
| `lexical.hapax_ratio` | 0.8 | ratio | 75 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "world"}] | word-count list | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 75 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 75 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.554 | score | 75 |  |
| `readability.flesch_kincaid_grade` | 6.308 | grade | 75 |  |
| `readability.coleman_liau_index` | 8.9611 | grade | 75 |  |
| `readability.automated_readability_index` | 7.4848 | grade | 75 |  |
| `readability.smog_index` | 8.8418 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 5.3333 | markers/100 tokens | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6667 | markers/100 tokens | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: III

Section ID: `s048`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 29 | tokens/sentence | 1 |  |
| `sentence.length.median` | 29 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 29.0, "p25": 29.0, "p75": 29.0, "p90": 29.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 29 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 29 | tokens | 29 |  |
| `lexical.type_count` | 24 | types | 24 |  |
| `lexical.type_token_ratio` | 0.8276 | ratio | 29 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8276 | ratio | 29 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 33.8165 | tokens/factor | 29 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7241 | ratio | 29 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 29 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 29 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 17 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 69.4621 | score | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 10.7752 | grade | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 7.1048 | grade | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.automated_readability_index` | 12.2348 | grade | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.smog_index` | 13.0239 | grade | 1 | short sample: 29 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 6.8966 | markers/100 tokens | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4483 | markers/100 tokens | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 5 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IV

Section ID: `s049`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 20.5714 | tokens/sentence | 7 |  |
| `sentence.length.median` | 24 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 8.9898 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 9.4, "p25": 19.5, "p75": 25.0, "p90": 27.0} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 0, "21-25": 4, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 7 |  |
| `sentence.length.cv` | 0.437 | ratio | 7 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1.1667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 24 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 144 | tokens | 144 |  |
| `lexical.type_count` | 106 | types | 106 |  |
| `lexical.type_token_ratio` | 0.7361 | ratio | 144 |  |
| `lexical.mattr` | 0.8537 | ratio | 144 |  |
| `lexical.mtld` | 152.7916 | tokens/factor | 144 |  |
| `lexical.hapax_ratio` | 0.5972 | ratio | 144 |  |
| `repetition.repeated_content_word_types` | 8 | types | 85 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "thou"}, {"count": 2, "word": "come"}, {"count": 2, "word": "feel"}, {"count": 2, "word": "god"}, {"count": 2, "word": "helps"}, {"count": 2, "word": "man"}, {"count": 2, "word": "vainly"}, {"count": 2, "word": "win"}] | word-count list | 85 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 144 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "to come"}] | ngram-count list | 144 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0706 | ratio | 85 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.7875 | score | 144 |  |
| `readability.flesch_kincaid_grade` | 8.9297 | grade | 144 |  |
| `readability.coleman_liau_index` | 8.4467 | grade | 144 |  |
| `readability.automated_readability_index` | 10.98 | grade | 144 |  |
| `readability.smog_index` | 9.2996 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 9.7222 | markers/100 tokens | 144 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5556 | markers/100 tokens | 144 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2857 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3889 | tokens/100 tokens | 144 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: VI

Section ID: `s050`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 31 | tokens/sentence | 1 |  |
| `sentence.length.median` | 31 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 31.0, "p25": 31.0, "p75": 31.0, "p90": 31.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 31 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 31 | tokens | 31 |  |
| `lexical.type_count` | 27 | types | 27 |  |
| `lexical.type_token_ratio` | 0.871 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.871 | ratio | 31 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 67.27 | tokens/factor | 31 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7742 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 31 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 31 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.8345 | score | 31 |  |
| `readability.flesch_kincaid_grade` | 14.0097 | grade | 31 |  |
| `readability.coleman_liau_index` | 12.6452 | grade | 31 |  |
| `readability.automated_readability_index` | 17.62 | grade | 31 |  |
| `readability.smog_index` | 11.2081 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 9.6774 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2258 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: OFF CAPE COLONNA

Section ID: `s051`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 14.25 | tokens/sentence | 4 |  |
| `sentence.length.median` | 15 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 7.0843 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 6.4, "p25": 10.0, "p75": 19.25, "p90": 21.5} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 1, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.4971 | ratio | 4 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 28.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 57 | tokens | 57 |  |
| `lexical.type_count` | 46 | types | 46 |  |
| `lexical.type_token_ratio` | 0.807 | ratio | 57 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8275 | ratio | 57 |  |
| `lexical.mtld` | 82.7018 | tokens/factor | 57 |  |
| `lexical.hapax_ratio` | 0.7193 | ratio | 57 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.1502 | score | 57 |  |
| `readability.flesch_kincaid_grade` | 6.7359 | grade | 57 |  |
| `readability.coleman_liau_index` | 9.1502 | grade | 57 |  |
| `readability.automated_readability_index` | 7.3445 | grade | 57 |  |
| `readability.smog_index` | 9.5161 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 5.2632 | markers/100 tokens | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE APPARITION

Section ID: `s052`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 12 | sentences | 12 |  |
| `sentence.length.mean` | 13.5 | tokens/sentence | 12 |  |
| `sentence.length.median` | 13.5 | tokens/sentence | 12 |  |
| `sentence.length.stdev` | 6.627 | tokens | 12 |  |
| `sentence.length.percentiles` | {"p10": 4.5, "p25": 9.75, "p75": 18.0, "p90": 21.6} | tokens | 12 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 4, "16-20": 2, "21-25": 2, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 12 |  |
| `sentence.length.cv` | 0.4909 | ratio | 12 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 18 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 162 | tokens | 162 |  |
| `lexical.type_count` | 131 | types | 131 |  |
| `lexical.type_token_ratio` | 0.8086 | ratio | 162 |  |
| `lexical.mattr` | 0.9177 | ratio | 162 |  |
| `lexical.mtld` | 237.0426 | tokens/factor | 162 |  |
| `lexical.hapax_ratio` | 0.7037 | ratio | 162 |  |
| `repetition.repeated_content_word_types` | 3 | types | 98 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "man"}, {"count": 2, "word": "thee"}, {"count": 2, "word": "view"}] | word-count list | 98 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 162 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 162 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 98 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.448 | score | 161 |  |
| `readability.flesch_kincaid_grade` | 7.8773 | grade | 161 |  |
| `readability.coleman_liau_index` | 9.1332 | grade | 161 |  |
| `readability.automated_readability_index` | 8.8118 | grade | 161 |  |
| `readability.smog_index` | 10.5042 | grade | 9 | SMOG is unreliable with fewer than 30 sentences (found 9) |
| `syntax.clause_marker_rate` | 7.4074 | markers/100 tokens | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.2346 | markers/100 tokens | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0833 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9167 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3333 | commas/sentence | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SUPPLEMENT

Section ID: `s053`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 26.7458 | tokens/sentence | 118 |  |
| `sentence.length.median` | 22 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 19.4606 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 9.7, "p25": 15.0, "p75": 35.0, "p90": 44.6} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 20, "16-20": 18, "21-25": 20, "26-30": 5, "31-40": 18, "41+": 20, "6-10": 14} | sentences | 118 |  |
| `sentence.length.cv` | 0.7276 | ratio | 118 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 4.72 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 126.24 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 25 |  |
| `dialogue.character_ratio` | 0 | ratio | 25 |  |
| `lexical.token_count` | 3156 | tokens | 3156 |  |
| `lexical.type_count` | 1160 | types | 1160 |  |
| `lexical.type_token_ratio` | 0.3676 | ratio | 3156 |  |
| `lexical.mattr` | 0.8231 | ratio | 3156 |  |
| `lexical.mtld` | 108.7389 | tokens/factor | 3156 |  |
| `lexical.hapax_ratio` | 0.2709 | ratio | 3156 |  |
| `repetition.repeated_content_word_types` | 219 | types | 1585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "may"}, {"count": 17, "word": "us"}, {"count": 16, "word": "south"}, {"count": 13, "word": "one"}, {"count": 12, "word": "will"}, {"count": 12, "word": "yet"}, {"count": 11, "word": "toward"}, {"count": 10, "word": "let"}, {"count": 10, "word": "north"}, {"count": 10, "word": "war"}, {"count": 9, "word": "now"}, {"count": 9, "word": "people"}, {"count": 9, "word": "though"}, {"count": 8, "word": "men"}, {"count": 8, "word": "upon"}, {"count": 8, "word": "years"}, {"count": 7, "word": "must"}, {"count": 7, "word": "time"}, {"count": 6, "word": "certain"}, {"count": 6, "word": "country"}] | word-count list | 1585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 154 | ngram types | 3156 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "the south"}, {"count": 9, "n": 2, "ngram": "the north"}, {"count": 8, "n": 2, "ngram": "let us"}, {"count": 5, "n": 3, "ngram": "of the south"}, {"count": 5, "n": 3, "ngram": "the memory of"}, {"count": 5, "n": 2, "ngram": "memory of"}, {"count": 5, "n": 2, "ngram": "the memory"}, {"count": 5, "n": 2, "ngram": "the people"}, {"count": 5, "n": 2, "ngram": "the union"}, {"count": 5, "n": 2, "ngram": "the war"}] | ngram-count list | 3156 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0347 | ratio | 1585 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.709 | score | 3156 |  |
| `readability.flesch_kincaid_grade` | 13.9467 | grade | 3156 |  |
| `readability.coleman_liau_index` | 11.6847 | grade | 3156 |  |
| `readability.automated_readability_index` | 14.8452 | grade | 3156 |  |
| `readability.smog_index` | 15.7945 | grade | 118 |  |
| `syntax.clause_marker_rate` | 10.9632 | markers/100 tokens | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5944 | markers/100 tokens | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2627 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5254 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1356 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9576 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0596 | tokens/100 tokens | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: POEMS FROM BATTLE PIECES

Section ID: `s054`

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

### Section: THE PORTENT

Section ID: `s055`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 12.8 | tokens/sentence | 5 |  |
| `sentence.length.median` | 16 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 5.98 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 6.2, "p25": 14.0, "p75": 16.0, "p90": 16.6} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 3, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.4672 | ratio | 5 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1.6667 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 21.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 64 | tokens | 64 |  |
| `lexical.type_count` | 47 | types | 47 |  |
| `lexical.type_token_ratio` | 0.7344 | ratio | 64 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7507 | ratio | 64 |  |
| `lexical.mtld` | 57.8886 | tokens/factor | 64 |  |
| `lexical.hapax_ratio` | 0.625 | ratio | 64 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 34 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "brown"}, {"count": 2, "word": "john"}, {"count": 2, "word": "shenandoah"}] | word-count list | 34 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 64 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "john brown"}] | ngram-count list | 64 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 34 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 90.1345 | score | 63 |  |
| `readability.flesch_kincaid_grade` | 4.6001 | grade | 63 |  |
| `readability.coleman_liau_index` | 6.5873 | grade | 63 |  |
| `readability.automated_readability_index` | 5.8831 | grade | 63 |  |
| `readability.smog_index` | 7.1686 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 4.6875 | markers/100 tokens | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5625 | tokens/100 tokens | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FROM THE CONFLICT OF CONVICTIONS

Section ID: `s056`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 19.8571 | tokens/sentence | 7 |  |
| `sentence.length.median` | 25 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 10.3431 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 5.2, "p25": 14.0, "p75": 27.0, "p90": 28.6} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 1, "21-25": 1, "26-30": 2, "31-40": 1, "41+": 0, "6-10": 1} | sentences | 7 |  |
| `sentence.length.cv` | 0.5209 | ratio | 7 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 1.75 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 34.75 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 139 | tokens | 139 |  |
| `lexical.type_count` | 106 | types | 106 |  |
| `lexical.type_token_ratio` | 0.7626 | ratio | 139 |  |
| `lexical.mattr` | 0.8436 | ratio | 139 |  |
| `lexical.mtld` | 163.9358 | tokens/factor | 139 |  |
| `lexical.hapax_ratio` | 0.6547 | ratio | 139 |  |
| `repetition.repeated_content_word_types` | 4 | types | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "way"}, {"count": 2, "word": "age"}, {"count": 2, "word": "death"}, {"count": 2, "word": "forever"}] | word-count list | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 139 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 139 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0506 | ratio | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.8601 | score | 138 |  |
| `readability.flesch_kincaid_grade` | 10.6508 | grade | 138 |  |
| `readability.coleman_liau_index` | 8.3945 | grade | 138 |  |
| `readability.automated_readability_index` | 12.6093 | grade | 138 |  |
| `readability.smog_index` | 10.3552 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 10.0719 | markers/100 tokens | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8777 | markers/100 tokens | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8571 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE MARCH INTO VIRGINIA

Section ID: `s057`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 20.0556 | tokens/sentence | 18 |  |
| `sentence.length.median` | 16 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 14.9572 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 4.7, "p25": 8.0, "p75": 29.0, "p90": 44.0} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 4, "16-20": 4, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 4, "6-10": 2} | sentences | 18 |  |
| `sentence.length.cv` | 0.7458 | ratio | 18 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 40.1111 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 361 | tokens | 361 |  |
| `lexical.type_count` | 250 | types | 250 |  |
| `lexical.type_token_ratio` | 0.6925 | ratio | 361 |  |
| `lexical.mattr` | 0.8847 | ratio | 361 |  |
| `lexical.mtld` | 252.1049 | tokens/factor | 361 |  |
| `lexical.hapax_ratio` | 0.5734 | ratio | 361 |  |
| `repetition.repeated_content_word_types` | 12 | types | 220 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "like"}, {"count": 2, "word": "boys"}, {"count": 2, "word": "come"}, {"count": 2, "word": "fate"}, {"count": 2, "word": "left"}, {"count": 2, "word": "manassas"}, {"count": 2, "word": "marching"}, {"count": 2, "word": "mused"}, {"count": 2, "word": "party"}, {"count": 2, "word": "wars"}, {"count": 2, "word": "window"}, {"count": 2, "word": "youth"}] | word-count list | 220 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3 | ngram types | 361 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "at my window"}, {"count": 2, "n": 2, "ngram": "i mused"}, {"count": 2, "n": 2, "ngram": "my window"}] | ngram-count list | 361 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0091 | ratio | 220 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.5945 | score | 359 |  |
| `readability.flesch_kincaid_grade` | 10.4744 | grade | 359 |  |
| `readability.coleman_liau_index` | 9.89 | grade | 359 |  |
| `readability.automated_readability_index` | 12.1056 | grade | 359 |  |
| `readability.smog_index` | 11.2081 | grade | 15 | SMOG is unreliable with fewer than 30 sentences (found 15) |
| `syntax.clause_marker_rate` | 8.3102 | markers/100 tokens | 361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7701 | markers/100 tokens | 361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8889 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2222 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0556 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1667 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.108 | tokens/100 tokens | 361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE STONE FLEET

Section ID: `s058`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 14 | sentences | 14 |  |
| `sentence.length.mean` | 14.5 | tokens/sentence | 14 |  |
| `sentence.length.median` | 9.5 | tokens/sentence | 14 |  |
| `sentence.length.stdev` | 10.662 | tokens | 14 |  |
| `sentence.length.percentiles` | {"p10": 2.6, "p25": 5.25, "p75": 25.25, "p90": 28.7} | tokens | 14 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 0, "16-20": 1, "21-25": 1, "26-30": 3, "31-40": 1, "41+": 0, "6-10": 4} | sentences | 14 |  |
| `sentence.length.cv` | 0.7353 | ratio | 14 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 29 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 203 | tokens | 203 |  |
| `lexical.type_count` | 138 | types | 138 |  |
| `lexical.type_token_ratio` | 0.6798 | ratio | 203 |  |
| `lexical.mattr` | 0.8557 | ratio | 203 |  |
| `lexical.mtld` | 131.2922 | tokens/factor | 203 |  |
| `lexical.hapax_ratio` | 0.5567 | ratio | 203 |  |
| `repetition.repeated_content_word_types` | 6 | types | 116 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "fleet"}, {"count": 6, "word": "stone"}, {"count": 5, "word": "old"}, {"count": 2, "word": "one"}, {"count": 2, "word": "sunk"}, {"count": 2, "word": "will"}] | word-count list | 116 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6 | ngram types | 203 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "stone fleet"}, {"count": 3, "n": 3, "ngram": "old stone fleet"}, {"count": 3, "n": 2, "ngram": "old stone"}, {"count": 2, "n": 3, "ngram": "the old stone"}, {"count": 2, "n": 3, "ngram": "with the old"}, {"count": 2, "n": 2, "ngram": "the old"}] | ngram-count list | 203 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0345 | ratio | 116 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.5333 | score | 202 |  |
| `readability.flesch_kincaid_grade` | 5.9295 | grade | 202 |  |
| `readability.coleman_liau_index` | 7.0677 | grade | 202 |  |
| `readability.automated_readability_index` | 6.7127 | grade | 202 |  |
| `readability.smog_index` | 8.3441 | grade | 12 | SMOG is unreliable with fewer than 30 sentences (found 12) |
| `syntax.clause_marker_rate` | 10.3448 | markers/100 tokens | 203 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0.9852 | markers/100 tokens | 203 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0714 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9286 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3571 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4286 | commas/sentence | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.4926 | tokens/100 tokens | 203 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE TEMERAIRE

Section ID: `s059`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 22 | sentences | 22 |  |
| `sentence.length.mean` | 22.7727 | tokens/sentence | 22 |  |
| `sentence.length.median` | 20 | tokens/sentence | 22 |  |
| `sentence.length.stdev` | 12.9507 | tokens | 22 |  |
| `sentence.length.percentiles` | {"p10": 7.1, "p25": 15.25, "p75": 31.75, "p90": 33.9} | tokens | 22 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 6, "21-25": 1, "26-30": 2, "31-40": 6, "41+": 1, "6-10": 4} | sentences | 22 |  |
| `sentence.length.cv` | 0.5687 | ratio | 22 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 1.6923 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 38.5385 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0 | ratio | 13 |  |
| `lexical.token_count` | 501 | tokens | 501 |  |
| `lexical.type_count` | 314 | types | 314 |  |
| `lexical.type_token_ratio` | 0.6267 | ratio | 501 |  |
| `lexical.mattr` | 0.8186 | ratio | 501 |  |
| `lexical.mtld` | 132.5765 | tokens/factor | 501 |  |
| `lexical.hapax_ratio` | 0.5349 | ratio | 501 |  |
| `repetition.repeated_content_word_types` | 24 | types | 300 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "war"}, {"count": 5, "word": "temeraire"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "o"}, {"count": 3, "word": "fleets"}, {"count": 3, "word": "like"}, {"count": 3, "word": "now"}, {"count": 3, "word": "old"}, {"count": 3, "word": "victory"}, {"count": 2, "word": "battle"}, {"count": 2, "word": "battle-flags"}, {"count": 2, "word": "deadlier"}, {"count": 2, "word": "decay"}, {"count": 2, "word": "fight"}, {"count": 2, "word": "hulls"}, {"count": 2, "word": "iron"}, {"count": 2, "word": "navies"}, {"count": 2, "word": "o'er"}, {"count": 2, "word": "plain"}, {"count": 2, "word": "plates"}] | word-count list | 300 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3 | ngram types | 501 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "battle-flags your"}, {"count": 2, "n": 2, "ngram": "o the"}, {"count": 2, "n": 2, "ngram": "the victory"}] | ngram-count list | 501 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0333 | ratio | 300 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.199 | score | 501 |  |
| `readability.flesch_kincaid_grade` | 12.6025 | grade | 501 |  |
| `readability.coleman_liau_index` | 10.3305 | grade | 501 |  |
| `readability.automated_readability_index` | 15.0409 | grade | 501 |  |
| `readability.smog_index` | 12.6279 | grade | 17 | SMOG is unreliable with fewer than 30 sentences (found 17) |
| `syntax.clause_marker_rate` | 9.7804 | markers/100 tokens | 501 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5948 | markers/100 tokens | 501 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0455 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6818 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1364 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4091 | commas/sentence | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5988 | tokens/100 tokens | 501 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MALVERN HILL

Section ID: `s060`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 31.6667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 25 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 27.2315 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 8.5, "p75": 49.75, "p90": 67.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 1, "31-40": 0, "41+": 2, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 0.8599 | ratio | 6 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 47.5 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 190 | tokens | 190 |  |
| `lexical.type_count` | 138 | types | 138 |  |
| `lexical.type_token_ratio` | 0.7263 | ratio | 190 |  |
| `lexical.mattr` | 0.8627 | ratio | 190 |  |
| `lexical.mtld` | 194.3846 | tokens/factor | 190 |  |
| `lexical.hapax_ratio` | 0.6158 | ratio | 190 |  |
| `repetition.repeated_content_word_types` | 8 | types | 116 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "malvern"}, {"count": 2, "word": "ah"}, {"count": 2, "word": "elms"}, {"count": 2, "word": "hill"}, {"count": 2, "word": "recall"}, {"count": 2, "word": "will"}, {"count": 2, "word": "wood"}, {"count": 2, "word": "ye"}] | word-count list | 116 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 190 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "malvern hill"}] | ngram-count list | 190 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0259 | ratio | 116 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.5347 | score | 189 |  |
| `readability.flesch_kincaid_grade` | 15.3224 | grade | 189 |  |
| `readability.coleman_liau_index` | 9.9547 | grade | 189 |  |
| `readability.automated_readability_index` | 18.7273 | grade | 189 |  |
| `readability.smog_index` | 12.3406 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 6.8421 | markers/100 tokens | 190 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.5789 | markers/100 tokens | 190 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.6667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1667 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5263 | tokens/100 tokens | 190 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: STONEWALL JACKSON

Section ID: `s061`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 13.625 | tokens/sentence | 8 |  |
| `sentence.length.median` | 13 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 4.5809 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 8.8, "p25": 10.75, "p75": 17.0, "p90": 20.0} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 3, "16-20": 3, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 8 |  |
| `sentence.length.cv` | 0.3362 | ratio | 8 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 27.25 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 109 | tokens | 109 |  |
| `lexical.type_count` | 83 | types | 83 |  |
| `lexical.type_token_ratio` | 0.7615 | ratio | 109 |  |
| `lexical.mattr` | 0.835 | ratio | 109 |  |
| `lexical.mtld` | 127.9492 | tokens/factor | 109 |  |
| `lexical.hapax_ratio` | 0.6147 | ratio | 109 |  |
| `repetition.repeated_content_word_types` | 5 | types | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "stonewall"}, {"count": 2, "word": "dead"}, {"count": 2, "word": "man"}, {"count": 2, "word": "true"}, {"count": 2, "word": "whose"}] | word-count list | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 109 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "the man"}] | ngram-count list | 109 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0328 | ratio | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.725 | score | 108 |  |
| `readability.flesch_kincaid_grade` | 5.8327 | grade | 108 |  |
| `readability.coleman_liau_index` | 6.8904 | grade | 108 |  |
| `readability.automated_readability_index` | 5.9965 | grade | 108 |  |
| `readability.smog_index` | 8.8418 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 13.7615 | markers/100 tokens | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.422 | markers/100 tokens | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.375 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 4.5872 | tokens/100 tokens | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE HOUSE-TOP

Section ID: `s062`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 19 | tokens/sentence | 11 |  |
| `sentence.length.median` | 14 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 17.3048 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.5, "p75": 22.0, "p90": 35.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 2, "16-20": 2, "21-25": 0, "26-30": 1, "31-40": 1, "41+": 1, "6-10": 1} | sentences | 11 |  |
| `sentence.length.cv` | 0.9108 | ratio | 11 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 5.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 104.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 209 | tokens | 209 |  |
| `lexical.type_count` | 151 | types | 151 |  |
| `lexical.type_token_ratio` | 0.7225 | ratio | 209 |  |
| `lexical.mattr` | 0.834 | ratio | 209 |  |
| `lexical.mtld` | 169.1145 | tokens/factor | 209 |  |
| `lexical.hapax_ratio` | 0.6172 | ratio | 209 |  |
| `repetition.repeated_content_word_types` | 7 | types | 130 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "comes"}, {"count": 2, "word": "dull"}, {"count": 2, "word": "late"}, {"count": 2, "word": "man"}, {"count": 2, "word": "rats"}, {"count": 2, "word": "sway"}, {"count": 2, "word": "town"}] | word-count list | 130 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 209 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "he comes"}, {"count": 2, "n": 2, "ngram": "the town"}] | ngram-count list | 209 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0385 | ratio | 130 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.5509 | score | 208 |  |
| `readability.flesch_kincaid_grade` | 9.1441 | grade | 208 |  |
| `readability.coleman_liau_index` | 9.4913 | grade | 208 |  |
| `readability.automated_readability_index` | 10.3688 | grade | 208 |  |
| `readability.smog_index` | 9.8885 | grade | 10 | SMOG is unreliable with fewer than 30 sentences (found 10) |
| `syntax.clause_marker_rate` | 11.0048 | markers/100 tokens | 209 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8278 | markers/100 tokens | 209 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2727 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8182 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8182 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9139 | tokens/100 tokens | 209 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHATTANOOGA

Section ID: `s063`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 14 | sentences | 14 |  |
| `sentence.length.mean` | 28.2143 | tokens/sentence | 14 |  |
| `sentence.length.median` | 26 | tokens/sentence | 14 |  |
| `sentence.length.stdev` | 16.8234 | tokens | 14 |  |
| `sentence.length.percentiles` | {"p10": 4.9, "p25": 24.25, "p75": 31.75, "p90": 53.7} | tokens | 14 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 4, "26-30": 2, "31-40": 2, "41+": 3, "6-10": 1} | sentences | 14 |  |
| `sentence.length.cv` | 0.5963 | ratio | 14 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 1.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 49.375 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0136 | ratio | 8 |  |
| `lexical.token_count` | 395 | tokens | 395 |  |
| `lexical.type_count` | 254 | types | 254 |  |
| `lexical.type_token_ratio` | 0.643 | ratio | 395 |  |
| `lexical.mattr` | 0.8395 | ratio | 395 |  |
| `lexical.mtld` | 164.4977 | tokens/factor | 395 |  |
| `lexical.hapax_ratio` | 0.5114 | ratio | 395 |  |
| `repetition.repeated_content_word_types` | 25 | types | 234 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "grant"}, {"count": 4, "word": "like"}, {"count": 3, "word": "high"}, {"count": 3, "word": "men"}, {"count": 3, "word": "near"}, {"count": 2, "word": "air"}, {"count": 2, "word": "along"}, {"count": 2, "word": "brother"}, {"count": 2, "word": "caught"}, {"count": 2, "word": "creep"}, {"count": 2, "word": "death"}, {"count": 2, "word": "end"}, {"count": 2, "word": "far"}, {"count": 2, "word": "flag"}, {"count": 2, "word": "flame"}, {"count": 2, "word": "go"}, {"count": 2, "word": "hearts"}, {"count": 2, "word": "left"}, {"count": 2, "word": "must"}, {"count": 2, "word": "now"}] | word-count list | 234 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 395 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "along the"}] | ngram-count list | 395 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0598 | ratio | 234 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.7798 | score | 394 |  |
| `readability.flesch_kincaid_grade` | 11.4742 | grade | 394 |  |
| `readability.coleman_liau_index` | 9.2953 | grade | 394 |  |
| `readability.automated_readability_index` | 14.608 | grade | 394 |  |
| `readability.smog_index` | 10.5607 | grade | 13 | SMOG is unreliable with fewer than 30 sentences (found 13) |
| `syntax.clause_marker_rate` | 11.1392 | markers/100 tokens | 395 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5443 | markers/100 tokens | 395 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7857 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0714 | ratio | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3571 | commas/sentence | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2532 | tokens/100 tokens | 395 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ON THE PHOTOGRAPH OF A CORPS COMMANDER

Section ID: `s064`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 9 | sentences | 9 |  |
| `sentence.length.mean` | 16.3333 | tokens/sentence | 9 |  |
| `sentence.length.median` | 17 | tokens/sentence | 9 |  |
| `sentence.length.stdev` | 8.8318 | tokens | 9 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 12.0, "p75": 24.0, "p90": 26.8} | tokens | 9 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 2, "16-20": 2, "21-25": 1, "26-30": 2, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 9 |  |
| `sentence.length.cv` | 0.5407 | ratio | 9 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 2.25 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 36.75 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 147 | tokens | 147 |  |
| `lexical.type_count` | 103 | types | 103 |  |
| `lexical.type_token_ratio` | 0.7007 | ratio | 147 |  |
| `lexical.mattr` | 0.872 | ratio | 147 |  |
| `lexical.mtld` | 147 | tokens/factor | 147 |  |
| `lexical.hapax_ratio` | 0.5646 | ratio | 147 |  |
| `repetition.repeated_content_word_types` | 6 | types | 86 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "man"}, {"count": 2, "word": "great"}, {"count": 2, "word": "like"}, {"count": 2, "word": "manly"}, {"count": 2, "word": "men"}, {"count": 2, "word": "us"}] | word-count list | 86 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 86 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.3056 | score | 147 |  |
| `readability.flesch_kincaid_grade` | 6.6739 | grade | 147 |  |
| `readability.coleman_liau_index` | 8.0678 | grade | 147 |  |
| `readability.automated_readability_index` | 7.3069 | grade | 147 |  |
| `readability.smog_index` | 9.1509 | grade | 9 | SMOG is unreliable with fewer than 30 sentences (found 9) |
| `syntax.clause_marker_rate` | 9.5238 | markers/100 tokens | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0816 | markers/100 tokens | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8889 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4444 | commas/sentence | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0408 | tokens/100 tokens | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE SWAMP ANGEL

Section ID: `s065`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 28.2727 | tokens/sentence | 11 |  |
| `sentence.length.median` | 25 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 18.0459 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 14.5, "p75": 41.0, "p90": 54.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 1, "21-25": 2, "26-30": 2, "31-40": 0, "41+": 3, "6-10": 2} | sentences | 11 |  |
| `sentence.length.cv` | 0.6383 | ratio | 11 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 2.2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 62.2 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 311 | tokens | 311 |  |
| `lexical.type_count` | 166 | types | 166 |  |
| `lexical.type_token_ratio` | 0.5338 | ratio | 311 |  |
| `lexical.mattr` | 0.7156 | ratio | 311 |  |
| `lexical.mtld` | 46.144 | tokens/factor | 311 |  |
| `lexical.hapax_ratio` | 0.3987 | ratio | 311 |  |
| `repetition.repeated_content_word_types` | 16 | types | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "angel"}, {"count": 4, "word": "city"}, {"count": 4, "word": "farther"}, {"count": 3, "word": "night"}, {"count": 2, "word": "coal-black"}, {"count": 2, "word": "comes"}, {"count": 2, "word": "coming"}, {"count": 2, "word": "far"}, {"count": 2, "word": "like"}, {"count": 2, "word": "michael"}, {"count": 2, "word": "sea"}, {"count": 2, "word": "sends"}, {"count": 2, "word": "stone"}, {"count": 2, "word": "swamp"}, {"count": 2, "word": "walls"}, {"count": 2, "word": "weed"}] | word-count list | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 12 | ngram types | 311 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "by night"}, {"count": 2, "n": 3, "ngram": "by night with"}, {"count": 2, "n": 3, "ngram": "night with the"}, {"count": 2, "n": 2, "ngram": "and farther"}, {"count": 2, "n": 2, "ngram": "coal-black angel"}, {"count": 2, "n": 2, "ngram": "it comes"}, {"count": 2, "n": 2, "ngram": "like the"}, {"count": 2, "n": 2, "ngram": "night with"}, {"count": 2, "n": 2, "ngram": "sends after"}, {"count": 2, "n": 2, "ngram": "the angel"}] | ngram-count list | 311 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0608 | ratio | 148 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.2321 | score | 311 |  |
| `readability.flesch_kincaid_grade` | 10.3476 | grade | 311 |  |
| `readability.coleman_liau_index` | 7.4104 | grade | 311 |  |
| `readability.automated_readability_index` | 12.137 | grade | 311 |  |
| `readability.smog_index` | 6.9806 | grade | 11 | SMOG is unreliable with fewer than 30 sentences (found 11) |
| `syntax.clause_marker_rate` | 11.8971 | markers/100 tokens | 311 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5016 | markers/100 tokens | 311 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0909 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1818 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0909 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6431 | tokens/100 tokens | 311 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SHERIDAN AT CEDAR CREEK

Section ID: `s066`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 10 | sentences | 10 |  |
| `sentence.length.mean` | 20.7 | tokens/sentence | 10 |  |
| `sentence.length.median` | 22 | tokens/sentence | 10 |  |
| `sentence.length.stdev` | 12.8767 | tokens | 10 |  |
| `sentence.length.percentiles` | {"p10": 4.7, "p25": 12.25, "p75": 23.5, "p90": 33.7} | tokens | 10 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 1, "21-25": 4, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 1} | sentences | 10 |  |
| `sentence.length.cv` | 0.6221 | ratio | 10 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 41.4 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 207 | tokens | 207 |  |
| `lexical.type_count` | 127 | types | 127 |  |
| `lexical.type_token_ratio` | 0.6135 | ratio | 207 |  |
| `lexical.mattr` | 0.7678 | ratio | 207 |  |
| `lexical.mtld` | 79.9723 | tokens/factor | 207 |  |
| `lexical.hapax_ratio` | 0.4831 | ratio | 207 |  |
| `repetition.repeated_content_word_types` | 9 | types | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "horse"}, {"count": 2, "word": "calling"}, {"count": 2, "word": "dawning"}, {"count": 2, "word": "heard"}, {"count": 2, "word": "host"}, {"count": 2, "word": "lead"}, {"count": 2, "word": "lost"}, {"count": 2, "word": "october"}, {"count": 2, "word": "steed"}] | word-count list | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 207 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the horse in"}, {"count": 2, "n": 3, "ngram": "when he heard"}, {"count": 2, "n": 2, "ngram": "at dawning"}, {"count": 2, "n": 2, "ngram": "he heard"}, {"count": 2, "n": 2, "ngram": "horse in"}, {"count": 2, "n": 2, "ngram": "the horse"}, {"count": 2, "n": 2, "ngram": "the steed"}] | ngram-count list | 207 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0286 | ratio | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.5406 | score | 206 |  |
| `readability.flesch_kincaid_grade` | 8.6881 | grade | 206 |  |
| `readability.coleman_liau_index` | 7.8254 | grade | 206 |  |
| `readability.automated_readability_index` | 9.9748 | grade | 206 |  |
| `readability.smog_index` | 9.4448 | grade | 9 | SMOG is unreliable with fewer than 30 sentences (found 9) |
| `syntax.clause_marker_rate` | 10.1449 | markers/100 tokens | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8986 | markers/100 tokens | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6 | commas/sentence | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9662 | tokens/100 tokens | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IN THE PRISON PEN

Section ID: `s067`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 16.7143 | tokens/sentence | 7 |  |
| `sentence.length.median` | 21 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 9.4524 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 2.2, "p25": 12.0, "p75": 22.5, "p90": 24.2} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 4, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 7 |  |
| `sentence.length.cv` | 0.5655 | ratio | 7 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1.1667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 19.5 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 117 | tokens | 117 |  |
| `lexical.type_count` | 81 | types | 81 |  |
| `lexical.type_token_ratio` | 0.6923 | ratio | 117 |  |
| `lexical.mattr` | 0.8171 | ratio | 117 |  |
| `lexical.mtld` | 89.3377 | tokens/factor | 117 |  |
| `lexical.hapax_ratio` | 0.547 | ratio | 117 |  |
| `repetition.repeated_content_word_types` | 3 | types | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "dead"}, {"count": 2, "word": "hands"}, {"count": 2, "word": "throngs"}] | word-count list | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0328 | ratio | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.6198 | score | 116 |  |
| `readability.flesch_kincaid_grade` | 8.6149 | grade | 116 |  |
| `readability.coleman_liau_index` | 7.4072 | grade | 116 |  |
| `readability.automated_readability_index` | 9.7815 | grade | 116 |  |
| `readability.smog_index` | 9.3871 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 8.547 | markers/100 tokens | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5641 | markers/100 tokens | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1429 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE COLLEGE COLONEL

Section ID: `s068`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 33.3333 | tokens/sentence | 6 |  |
| `sentence.length.median` | 30 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 8.36 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 27.0, "p25": 27.5, "p75": 34.0, "p90": 43.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 3, "31-40": 2, "41+": 1, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 0.2508 | ratio | 6 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 33.3333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 200 | tokens | 200 |  |
| `lexical.type_count` | 135 | types | 135 |  |
| `lexical.type_token_ratio` | 0.675 | ratio | 200 |  |
| `lexical.mattr` | 0.8272 | ratio | 200 |  |
| `lexical.mtld` | 112.8529 | tokens/factor | 200 |  |
| `lexical.hapax_ratio` | 0.565 | ratio | 200 |  |
| `repetition.repeated_content_word_types` | 2 | types | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "arm"}, {"count": 2, "word": "years"}] | word-count list | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 200 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "arm is"}] | ngram-count list | 200 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.0217 | score | 200 |  |
| `readability.flesch_kincaid_grade` | 12.75 | grade | 200 |  |
| `readability.coleman_liau_index` | 7.8316 | grade | 200 |  |
| `readability.automated_readability_index` | 14.8774 | grade | 200 |  |
| `readability.smog_index` | 11.538 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 11.5 | markers/100 tokens | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3 | markers/100 tokens | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.8333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5 | tokens/100 tokens | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE MARTYR

Section ID: `s069`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 39.8 | tokens/sentence | 5 |  |
| `sentence.length.median` | 32 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 18.659 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 20.6, "p25": 32.0, "p75": 60.0, "p90": 61.2} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 2, "41+": 2, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.4688 | ratio | 5 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 39.8 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 199 | tokens | 199 |  |
| `lexical.type_count` | 78 | types | 78 |  |
| `lexical.type_token_ratio` | 0.392 | ratio | 199 |  |
| `lexical.mattr` | 0.6673 | ratio | 199 |  |
| `lexical.mtld` | 28.4286 | tokens/factor | 199 |  |
| `lexical.hapax_ratio` | 0.2211 | ratio | 199 |  |
| `repetition.repeated_content_word_types` | 17 | types | 85 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "killed"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "people"}, {"count": 4, "word": "bare"}, {"count": 4, "word": "iron"}, {"count": 4, "word": "weeping"}, {"count": 2, "word": "avenger"}, {"count": 2, "word": "beware"}, {"count": 2, "word": "blindness"}, {"count": 2, "word": "blood"}, {"count": 2, "word": "kindness"}, {"count": 2, "word": "land"}, {"count": 2, "word": "madness"}, {"count": 2, "word": "pall"}, {"count": 2, "word": "sobbing"}, {"count": 2, "word": "strong"}, {"count": 2, "word": "upon"}] | word-count list | 85 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 70 | ngram types | 199 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "killed him"}, {"count": 5, "n": 3, "ngram": "they killed him"}, {"count": 5, "n": 2, "ngram": "the people"}, {"count": 5, "n": 2, "ngram": "they killed"}, {"count": 4, "n": 3, "ngram": "bare the iron"}, {"count": 4, "n": 3, "ngram": "killed him in"}, {"count": 4, "n": 3, "ngram": "the iron hand"}, {"count": 4, "n": 2, "ngram": "bare the"}, {"count": 4, "n": 2, "ngram": "iron hand"}, {"count": 4, "n": 2, "ngram": "the iron"}] | ngram-count list | 199 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1882 | ratio | 85 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.938 | score | 198 |  |
| `readability.flesch_kincaid_grade` | 19.5675 | grade | 198 |  |
| `readability.coleman_liau_index` | 8.399 | grade | 198 |  |
| `readability.automated_readability_index` | 23.1829 | grade | 198 |  |
| `readability.smog_index` | 12.6026 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 10.5528 | markers/100 tokens | 199 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5176 | markers/100 tokens | 199 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5025 | tokens/100 tokens | 199 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: REBEL COLOR-BEARERS AT SHILOH

Section ID: `s070`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 10 | sentences | 10 |  |
| `sentence.length.mean` | 23 | tokens/sentence | 10 |  |
| `sentence.length.median` | 19.5 | tokens/sentence | 10 |  |
| `sentence.length.stdev` | 16.0748 | tokens | 10 |  |
| `sentence.length.percentiles` | {"p10": 8.5, "p25": 11.25, "p75": 27.5, "p90": 42.1} | tokens | 10 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 1, "31-40": 1, "41+": 1, "6-10": 2} | sentences | 10 |  |
| `sentence.length.cv` | 0.6989 | ratio | 10 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 46 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 230 | tokens | 230 |  |
| `lexical.type_count` | 163 | types | 163 |  |
| `lexical.type_token_ratio` | 0.7087 | ratio | 230 |  |
| `lexical.mattr` | 0.8317 | ratio | 230 |  |
| `lexical.mtld` | 126.8591 | tokens/factor | 230 |  |
| `lexical.hapax_ratio` | 0.5957 | ratio | 230 |  |
| `repetition.repeated_content_word_types` | 9 | types | 125 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "color-bearers"}, {"count": 2, "word": "courage"}, {"count": 2, "word": "death"}, {"count": 2, "word": "left"}, {"count": 2, "word": "mark"}, {"count": 2, "word": "martyrs"}, {"count": 2, "word": "shall"}, {"count": 2, "word": "stand"}, {"count": 2, "word": "wreath"}] | word-count list | 125 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "mark the"}] | ngram-count list | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.032 | ratio | 125 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.4561 | score | 230 |  |
| `readability.flesch_kincaid_grade` | 10.8967 | grade | 230 |  |
| `readability.coleman_liau_index` | 10.4988 | grade | 230 |  |
| `readability.automated_readability_index` | 13.3414 | grade | 230 |  |
| `readability.smog_index` | 10.9805 | grade | 9 | SMOG is unreliable with fewer than 30 sentences (found 9) |
| `syntax.clause_marker_rate` | 10 | markers/100 tokens | 230 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.913 | markers/100 tokens | 230 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3043 | tokens/100 tokens | 230 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: AURORA BOREALIS

Section ID: `s071`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 24.75 | tokens/sentence | 4 |  |
| `sentence.length.median` | 22.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 14.6863 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 10.3, "p25": 10.75, "p75": 36.5, "p90": 41.0} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 1} | sentences | 4 |  |
| `sentence.length.cv` | 0.5934 | ratio | 4 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 33 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 99 | tokens | 99 |  |
| `lexical.type_count` | 77 | types | 77 |  |
| `lexical.type_token_ratio` | 0.7778 | ratio | 99 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8376 | ratio | 99 |  |
| `lexical.mtld` | 124.74 | tokens/factor | 99 |  |
| `lexical.hapax_ratio` | 0.7172 | ratio | 99 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "alike"}] | word-count list | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 99 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 99 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0164 | ratio | 61 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.0089 | score | 98 |  |
| `readability.flesch_kincaid_grade` | 15.9337 | grade | 98 |  |
| `readability.coleman_liau_index` | 13.2339 | grade | 98 |  |
| `readability.automated_readability_index` | 18.8859 | grade | 98 |  |
| `readability.smog_index` | 15.0211 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 13.1313 | markers/100 tokens | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0404 | markers/100 tokens | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.25 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0101 | tokens/100 tokens | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE RELEASED REBEL PRISONER

Section ID: `s072`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 16 | sentences | 16 |  |
| `sentence.length.mean` | 20.6875 | tokens/sentence | 16 |  |
| `sentence.length.median` | 24 | tokens/sentence | 16 |  |
| `sentence.length.stdev` | 7.4223 | tokens | 16 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 20.75, "p75": 24.5, "p90": 26.0} | tokens | 16 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 1, "21-25": 8, "26-30": 4, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 16 |  |
| `sentence.length.cv` | 0.3588 | ratio | 16 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 20.6875 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0625 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0108 | ratio | 16 |  |
| `lexical.token_count` | 331 | tokens | 331 |  |
| `lexical.type_count` | 196 | types | 196 |  |
| `lexical.type_token_ratio` | 0.5921 | ratio | 331 |  |
| `lexical.mattr` | 0.8103 | ratio | 331 |  |
| `lexical.mtld` | 99.2779 | tokens/factor | 331 |  |
| `lexical.hapax_ratio` | 0.4532 | ratio | 331 |  |
| `repetition.repeated_content_word_types` | 20 | types | 178 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "home"}, {"count": 3, "word": "heart"}, {"count": 3, "word": "never"}, {"count": 3, "word": "shall"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "depth"}, {"count": 2, "word": "even"}, {"count": 2, "word": "eye"}, {"count": 2, "word": "face"}, {"count": 2, "word": "gone"}, {"count": 2, "word": "hand"}, {"count": 2, "word": "lingers"}, {"count": 2, "word": "marks"}, {"count": 2, "word": "now"}, {"count": 2, "word": "see"}, {"count": 2, "word": "sees"}, {"count": 2, "word": "thought"}, {"count": 2, "word": "tis"}, {"count": 2, "word": "tree"}, {"count": 2, "word": "upon"}] | word-count list | 178 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6 | ngram types | 331 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the depth of"}, {"count": 2, "n": 2, "ngram": "depth of"}, {"count": 2, "n": 2, "ngram": "face is"}, {"count": 2, "n": 2, "ngram": "his heart"}, {"count": 2, "n": 2, "ngram": "never shall"}, {"count": 2, "n": 2, "ngram": "the depth"}] | ngram-count list | 331 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0449 | ratio | 178 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.5477 | score | 329 |  |
| `readability.flesch_kincaid_grade` | 9.846 | grade | 329 |  |
| `readability.coleman_liau_index` | 8.1053 | grade | 329 |  |
| `readability.automated_readability_index` | 11.3093 | grade | 329 |  |
| `readability.smog_index` | 10.8912 | grade | 13 | SMOG is unreliable with fewer than 30 sentences (found 13) |
| `syntax.clause_marker_rate` | 9.0634 | markers/100 tokens | 331 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.4169 | markers/100 tokens | 331 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0625 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1875 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3125 | commas/sentence | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9063 | tokens/100 tokens | 331 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ON THE SLAIN COLLEGIANS

Section ID: `s073`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 13 | sentences | 13 |  |
| `sentence.length.mean` | 29.4615 | tokens/sentence | 13 |  |
| `sentence.length.median` | 24 | tokens/sentence | 13 |  |
| `sentence.length.stdev` | 22.1381 | tokens | 13 |  |
| `sentence.length.percentiles` | {"p10": 7.2, "p25": 19.0, "p75": 36.0, "p90": 52.8} | tokens | 13 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 2, "21-25": 2, "26-30": 1, "31-40": 3, "41+": 2, "6-10": 2} | sentences | 13 |  |
| `sentence.length.cv` | 0.7514 | ratio | 13 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 4.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 127.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 383 | tokens | 383 |  |
| `lexical.type_count` | 235 | types | 235 |  |
| `lexical.type_token_ratio` | 0.6136 | ratio | 383 |  |
| `lexical.mattr` | 0.8464 | ratio | 383 |  |
| `lexical.mtld` | 148.2202 | tokens/factor | 383 |  |
| `lexical.hapax_ratio` | 0.483 | ratio | 383 |  |
| `repetition.repeated_content_word_types` | 17 | types | 213 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "hearts"}, {"count": 3, "word": "life's"}, {"count": 3, "word": "north"}, {"count": 3, "word": "south"}, {"count": 3, "word": "wars"}, {"count": 2, "word": "armed"}, {"count": 2, "word": "felt"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "honor"}, {"count": 2, "word": "never"}, {"count": 2, "word": "one"}, {"count": 2, "word": "parts"}, {"count": 2, "word": "place"}, {"count": 2, "word": "stirring"}, {"count": 2, "word": "time"}, {"count": 2, "word": "went"}, {"count": 2, "word": "woe"}] | word-count list | 213 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 383 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the north and"}, {"count": 2, "n": 3, "ngram": "woe for the"}, {"count": 2, "n": 2, "ngram": "armed them"}, {"count": 2, "n": 2, "ngram": "felt life's"}, {"count": 2, "n": 2, "ngram": "north and"}, {"count": 2, "n": 2, "ngram": "one for"}, {"count": 2, "n": 2, "ngram": "place and"}, {"count": 2, "n": 2, "ngram": "stirring wars"}, {"count": 2, "n": 2, "ngram": "the north"}, {"count": 2, "n": 2, "ngram": "the south"}] | ngram-count list | 383 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0282 | ratio | 213 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.813 | score | 383 |  |
| `readability.flesch_kincaid_grade` | 11.1198 | grade | 383 |  |
| `readability.coleman_liau_index` | 8.8032 | grade | 383 |  |
| `readability.automated_readability_index` | 13.8132 | grade | 383 |  |
| `readability.smog_index` | 9.8513 | grade | 13 | SMOG is unreliable with fewer than 30 sentences (found 13) |
| `syntax.clause_marker_rate` | 12.5326 | markers/100 tokens | 383 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3943 | markers/100 tokens | 383 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7692 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2308 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2611 | tokens/100 tokens | 383 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: AMERICA

Section ID: `s074`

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

Section ID: `s075`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 28.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 28.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 8.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 21.7, "p25": 24.25, "p75": 32.75, "p90": 35.3} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.2982 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 57 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 57 | tokens | 57 |  |
| `lexical.type_count` | 48 | types | 48 |  |
| `lexical.type_token_ratio` | 0.8421 | ratio | 57 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8675 | ratio | 57 |  |
| `lexical.mtld` | 101.08 | tokens/factor | 57 |  |
| `lexical.hapax_ratio` | 0.7719 | ratio | 57 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.3601 | score | 57 |  |
| `readability.flesch_kincaid_grade` | 14.5706 | grade | 57 |  |
| `readability.coleman_liau_index` | 11.4267 | grade | 57 |  |
| `readability.automated_readability_index` | 15.4611 | grade | 57 |  |
| `readability.smog_index` | 15.2477 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 3.5088 | markers/100 tokens | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5088 | markers/100 tokens | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7544 | tokens/100 tokens | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: II

Section ID: `s076`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 25.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 25.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 0.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 25.1, "p25": 25.25, "p75": 25.75, "p90": 25.9} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.0196 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 51 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 51 | tokens | 51 |  |
| `lexical.type_count` | 38 | types | 38 |  |
| `lexical.type_token_ratio` | 0.7451 | ratio | 51 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.74 | ratio | 51 |  |
| `lexical.mtld` | 53.5108 | tokens/factor | 51 |  |
| `lexical.hapax_ratio` | 0.6275 | ratio | 51 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "valor"}] | word-count list | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.037 | ratio | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.8113 | score | 51 |  |
| `readability.flesch_kincaid_grade` | 9.857 | grade | 51 |  |
| `readability.coleman_liau_index` | 9.0957 | grade | 51 |  |
| `readability.automated_readability_index` | 12.1918 | grade | 51 |  |
| `readability.smog_index` | 7.1686 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 11.7647 | markers/100 tokens | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.9608 | markers/100 tokens | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: III

Section ID: `s077`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 22.75 | tokens/sentence | 4 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 3.9607 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 18.4, "p25": 22.0, "p75": 25.25, "p90": 25.7} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 2, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.1741 | ratio | 4 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 4 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 91 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 91 | tokens | 91 |  |
| `lexical.type_count` | 63 | types | 63 |  |
| `lexical.type_token_ratio` | 0.6923 | ratio | 91 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7838 | ratio | 91 |  |
| `lexical.mtld` | 85.8529 | tokens/factor | 91 |  |
| `lexical.hapax_ratio` | 0.5165 | ratio | 91 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 5 | types | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "sleeps"}, {"count": 2, "word": "fair"}, {"count": 2, "word": "shroud"}, {"count": 2, "word": "upon"}, {"count": 2, "word": "vision"}] | word-count list | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 91 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 91 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0588 | ratio | 51 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.113 | score | 91 |  |
| `readability.flesch_kincaid_grade` | 8.7133 | grade | 91 |  |
| `readability.coleman_liau_index` | 7.1297 | grade | 91 |  |
| `readability.automated_readability_index` | 9.3543 | grade | 91 |  |
| `readability.smog_index` | 9.5161 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 14.2857 | markers/100 tokens | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2967 | markers/100 tokens | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.25 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IV

Section ID: `s078`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 35.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 38 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 7.5865 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 27.6, "p25": 31.5, "p75": 40.5, "p90": 42.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.2147 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 106 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 106 | tokens | 106 |  |
| `lexical.type_count` | 81 | types | 81 |  |
| `lexical.type_token_ratio` | 0.7642 | ratio | 106 |  |
| `lexical.mattr` | 0.8846 | ratio | 106 |  |
| `lexical.mtld` | 125.8432 | tokens/factor | 106 |  |
| `lexical.hapax_ratio` | 0.6415 | ratio | 106 |  |
| `repetition.repeated_content_word_types` | 1 | types | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "trance"}] | word-count list | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 106 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "the trance"}] | ngram-count list | 106 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0175 | ratio | 57 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.6302 | score | 106 |  |
| `readability.flesch_kincaid_grade` | 13.4409 | grade | 106 |  |
| `readability.coleman_liau_index` | 7.8253 | grade | 106 |  |
| `readability.automated_readability_index` | 15.832 | grade | 106 |  |
| `readability.smog_index` | 11.2081 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 15.0943 | markers/100 tokens | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8302 | markers/100 tokens | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INSCRIPTION

Section ID: `s079`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 15.8 | tokens/sentence | 5 |  |
| `sentence.length.median` | 13 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 10.7033 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 6.8, "p25": 8.0, "p75": 16.0, "p90": 28.0} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 2} | sentences | 5 |  |
| `sentence.length.cv` | 0.6774 | ratio | 5 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 39.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 79 | tokens | 79 |  |
| `lexical.type_count` | 60 | types | 60 |  |
| `lexical.type_token_ratio` | 0.7595 | ratio | 79 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7707 | ratio | 79 |  |
| `lexical.mtld` | 91.9726 | tokens/factor | 79 |  |
| `lexical.hapax_ratio` | 0.6329 | ratio | 79 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 41 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "choice"}, {"count": 2, "word": "furious"}] | word-count list | 41 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0488 | ratio | 41 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.6293 | score | 79 |  |
| `readability.flesch_kincaid_grade` | 7.1986 | grade | 79 |  |
| `readability.coleman_liau_index` | 7.9332 | grade | 79 |  |
| `readability.automated_readability_index` | 8.6563 | grade | 79 |  |
| `readability.smog_index` | 8.8418 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 13.9241 | markers/100 tokens | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5316 | markers/100 tokens | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE FORTITUDE OF THE NORTH

Section ID: `s080`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 22.6667 | tokens/sentence | 3 |  |
| `sentence.length.median` | 28 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 11.2645 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 11.2, "p25": 17.5, "p75": 30.5, "p90": 32.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 1, "31-40": 1, "41+": 0, "6-10": 1} | sentences | 3 |  |
| `sentence.length.cv` | 0.497 | ratio | 3 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 34 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 68 | tokens | 68 |  |
| `lexical.type_count` | 60 | types | 60 |  |
| `lexical.type_token_ratio` | 0.8824 | ratio | 68 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9095 | ratio | 68 |  |
| `lexical.mtld` | 161.84 | tokens/factor | 68 |  |
| `lexical.hapax_ratio` | 0.8235 | ratio | 68 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 68 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 68 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.6456 | score | 68 |  |
| `readability.flesch_kincaid_grade` | 14.5024 | grade | 68 |  |
| `readability.coleman_liau_index` | 11.5188 | grade | 68 |  |
| `readability.automated_readability_index` | 18.1503 | grade | 68 |  |
| `readability.smog_index` | 13.8167 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 14.7059 | markers/100 tokens | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 7.3529 | markers/100 tokens | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4706 | tokens/100 tokens | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE MOUND BY THE LAKE

Section ID: `s081`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 21.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 11 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 17.5182 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 7.8, "p25": 9.0, "p75": 28.5, "p90": 39.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 1} | sentences | 3 |  |
| `sentence.length.cv` | 0.8212 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 64 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 64 | tokens | 64 |  |
| `lexical.type_count` | 57 | types | 57 |  |
| `lexical.type_token_ratio` | 0.8906 | ratio | 64 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8907 | ratio | 64 |  |
| `lexical.mtld` | 163.84 | tokens/factor | 64 |  |
| `lexical.hapax_ratio` | 0.8438 | ratio | 64 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 40 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 40 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 64 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 64 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 40 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.9598 | score | 64 |  |
| `readability.flesch_kincaid_grade` | 10.6144 | grade | 64 |  |
| `readability.coleman_liau_index` | 11.11 | grade | 64 |  |
| `readability.automated_readability_index` | 11.9035 | grade | 64 |  |
| `readability.smog_index` | 11.8555 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 10.9375 | markers/100 tokens | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6875 | markers/100 tokens | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ON THE SLAIN AT CHICKAMAUGA

Section ID: `s082`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 18.8 | tokens/sentence | 5 |  |
| `sentence.length.median` | 17 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 3.9699 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 15.4, "p25": 16.0, "p75": 20.0, "p90": 23.6} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 3, "21-25": 0, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.2112 | ratio | 5 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 47 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 94 | tokens | 94 |  |
| `lexical.type_count` | 78 | types | 78 |  |
| `lexical.type_token_ratio` | 0.8298 | ratio | 94 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9031 | ratio | 94 |  |
| `lexical.mtld` | 154.63 | tokens/factor | 94 |  |
| `lexical.hapax_ratio` | 0.7128 | ratio | 94 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 56 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "let"}, {"count": 2, "word": "whose"}] | word-count list | 56 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 94 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 94 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0357 | ratio | 56 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.353 | score | 94 |  |
| `readability.flesch_kincaid_grade` | 8.8143 | grade | 94 |  |
| `readability.coleman_liau_index` | 9.7111 | grade | 94 |  |
| `readability.automated_readability_index` | 9.6661 | grade | 94 |  |
| `readability.smog_index` | 11.2081 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 11.7021 | markers/100 tokens | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 7.4468 | markers/100 tokens | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0638 | tokens/100 tokens | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: AN UNINSCRIBED MONUMENT

Section ID: `s083`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 21.5714 | tokens/sentence | 7 |  |
| `sentence.length.median` | 23 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 9.752 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 11.6, "p25": 14.0, "p75": 26.5, "p90": 33.0} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 0, "21-25": 2, "26-30": 1, "31-40": 1, "41+": 0, "6-10": 1} | sentences | 7 |  |
| `sentence.length.cv` | 0.4521 | ratio | 7 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 1.75 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 37.75 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 151 | tokens | 151 |  |
| `lexical.type_count` | 112 | types | 112 |  |
| `lexical.type_token_ratio` | 0.7417 | ratio | 151 |  |
| `lexical.mattr` | 0.8365 | ratio | 151 |  |
| `lexical.mtld` | 122.8099 | tokens/factor | 151 |  |
| `lexical.hapax_ratio` | 0.6358 | ratio | 151 |  |
| `repetition.repeated_content_word_types` | 2 | types | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "silent"}, {"count": 2, "word": "thou"}] | word-count list | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 151 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 151 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0253 | ratio | 79 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.4482 | score | 151 |  |
| `readability.flesch_kincaid_grade` | 12.0516 | grade | 151 |  |
| `readability.coleman_liau_index` | 8.8037 | grade | 151 |  |
| `readability.automated_readability_index` | 14.1632 | grade | 151 |  |
| `readability.smog_index` | 13.3484 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 11.2583 | markers/100 tokens | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.9603 | markers/100 tokens | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8571 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A REQUIEM

Section ID: `s084`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 58 | tokens/sentence | 3 |  |
| `sentence.length.median` | 47 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 47.5885 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 14.2, "p25": 26.5, "p75": 84.0, "p90": 106.2} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 2, "6-10": 1} | sentences | 3 |  |
| `sentence.length.cv` | 0.8205 | ratio | 3 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 87 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 174 | tokens | 174 |  |
| `lexical.type_count` | 131 | types | 131 |  |
| `lexical.type_token_ratio` | 0.7529 | ratio | 174 |  |
| `lexical.mattr` | 0.872 | ratio | 174 |  |
| `lexical.mtld` | 197.146 | tokens/factor | 174 |  |
| `lexical.hapax_ratio` | 0.6264 | ratio | 174 |  |
| `repetition.repeated_content_word_types` | 6 | types | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "every"}, {"count": 2, "word": "light"}, {"count": 2, "word": "lone"}, {"count": 2, "word": "lost"}, {"count": 2, "word": "now"}, {"count": 2, "word": "save"}] | word-count list | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3 | ngram types | 174 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "now the"}, {"count": 2, "n": 2, "ngram": "save them"}, {"count": 2, "n": 2, "ngram": "the lone"}] | ngram-count list | 174 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0286 | ratio | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | -1.0769 | score | 174 |  |
| `readability.flesch_kincaid_grade` | 35.0228 | grade | 174 |  |
| `readability.coleman_liau_index` | 11.8743 | grade | 174 |  |
| `readability.automated_readability_index` | 44.5102 | grade | 174 |  |
| `readability.smog_index` | 17.6938 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 10.3448 | markers/100 tokens | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.3218 | markers/100 tokens | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 5.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5747 | tokens/100 tokens | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: COMMEMORATIVE OF A NAVAL VICTORY

Section ID: `s085`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 34.4 | tokens/sentence | 5 |  |
| `sentence.length.median` | 32 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 11.9766 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 24.2, "p25": 26.0, "p75": 34.0, "p90": 47.8} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 1, "31-40": 2, "41+": 1, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.3482 | ratio | 5 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1.6667 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 57.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 172 | tokens | 172 |  |
| `lexical.type_count` | 131 | types | 131 |  |
| `lexical.type_token_ratio` | 0.7616 | ratio | 172 |  |
| `lexical.mattr` | 0.8789 | ratio | 172 |  |
| `lexical.mtld` | 202.0371 | tokens/factor | 172 |  |
| `lexical.hapax_ratio` | 0.6512 | ratio | 172 |  |
| `repetition.repeated_content_word_types` | 3 | types | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "every"}, {"count": 2, "word": "last"}, {"count": 2, "word": "light"}] | word-count list | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 172 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "a light"}] | ngram-count list | 172 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0098 | ratio | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.3318 | score | 172 |  |
| `readability.flesch_kincaid_grade` | 13.9481 | grade | 172 |  |
| `readability.coleman_liau_index` | 9.6628 | grade | 172 |  |
| `readability.automated_readability_index` | 16.8555 | grade | 172 |  |
| `readability.smog_index` | 13.0239 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 8.1395 | markers/100 tokens | 172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4884 | markers/100 tokens | 172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5814 | tokens/100 tokens | 172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A MEDITATION

Section ID: `s086`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 12 | sentences | 12 |  |
| `sentence.length.mean` | 35.4167 | tokens/sentence | 12 |  |
| `sentence.length.median` | 41 | tokens/sentence | 12 |  |
| `sentence.length.stdev` | 10.428 | tokens | 12 |  |
| `sentence.length.percentiles` | {"p10": 19.6, "p25": 26.5, "p75": 43.25, "p90": 44.9} | tokens | 12 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 1, "21-25": 1, "26-30": 1, "31-40": 2, "41+": 6, "6-10": 0} | sentences | 12 |  |
| `sentence.length.cv` | 0.2944 | ratio | 12 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 1.2 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 42.5 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.029 | ratio | 10 |  |
| `lexical.token_count` | 425 | tokens | 425 |  |
| `lexical.type_count` | 272 | types | 272 |  |
| `lexical.type_token_ratio` | 0.64 | ratio | 425 |  |
| `lexical.mattr` | 0.8579 | ratio | 425 |  |
| `lexical.mtld` | 172.8603 | tokens/factor | 425 |  |
| `lexical.hapax_ratio` | 0.5224 | ratio | 425 |  |
| `repetition.repeated_content_word_types` | 16 | types | 233 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "men"}, {"count": 2, "word": "blood"}, {"count": 2, "word": "even"}, {"count": 2, "word": "face"}, {"count": 2, "word": "foe"}, {"count": 2, "word": "foeman"}, {"count": 2, "word": "mid"}, {"count": 2, "word": "much"}, {"count": 2, "word": "north"}, {"count": 2, "word": "o'er"}, {"count": 2, "word": "one"}, {"count": 2, "word": "sin"}, {"count": 2, "word": "soldiers"}, {"count": 2, "word": "strife"}, {"count": 2, "word": "war"}, {"count": 2, "word": "well"}] | word-count list | 233 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 425 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "much more"}, {"count": 2, "n": 2, "ngram": "the soldiers"}] | ngram-count list | 425 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0129 | ratio | 233 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.0113 | score | 425 |  |
| `readability.flesch_kincaid_grade` | 13.6874 | grade | 425 |  |
| `readability.coleman_liau_index` | 8.8627 | grade | 425 |  |
| `readability.automated_readability_index` | 16.7031 | grade | 425 |  |
| `readability.smog_index` | 11.538 | grade | 12 | SMOG is unreliable with fewer than 30 sentences (found 12) |
| `syntax.clause_marker_rate` | 10.3529 | markers/100 tokens | 425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2353 | markers/100 tokens | 425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1667 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9167 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1667 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8333 | commas/sentence | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.4706 | tokens/100 tokens | 425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: POEMS FROM MARDI

Section ID: `s087`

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

### Section: WE FISH

Section ID: `s088`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 23.8571 | tokens/sentence | 7 |  |
| `sentence.length.median` | 26 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 6.1279 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 14.6, "p25": 20.0, "p75": 28.5, "p90": 29.4} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 0, "21-25": 1, "26-30": 4, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 7 |  |
| `sentence.length.cv` | 0.2569 | ratio | 7 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 55.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 167 | tokens | 167 |  |
| `lexical.type_count` | 84 | types | 84 |  |
| `lexical.type_token_ratio` | 0.503 | ratio | 167 |  |
| `lexical.mattr` | 0.7453 | ratio | 167 |  |
| `lexical.mtld` | 39.1707 | tokens/factor | 167 |  |
| `lexical.hapax_ratio` | 0.3293 | ratio | 167 |  |
| `repetition.repeated_content_word_types` | 11 | types | 70 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "fish"}, {"count": 5, "word": "swim"}, {"count": 4, "word": "care"}, {"count": 2, "word": "fins"}, {"count": 2, "word": "foe"}, {"count": 2, "word": "friend"}, {"count": 2, "word": "go"}, {"count": 2, "word": "merrily"}, {"count": 2, "word": "seas"}, {"count": 2, "word": "stout"}, {"count": 2, "word": "tails"}] | word-count list | 70 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 43 | ngram types | 167 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "fish we"}, {"count": 4, "n": 3, "ngram": "we care not"}, {"count": 4, "n": 3, "ngram": "we fish we"}, {"count": 4, "n": 2, "ngram": "care not"}, {"count": 4, "n": 2, "ngram": "we care"}, {"count": 4, "n": 2, "ngram": "we fish"}, {"count": 3, "n": 3, "ngram": "care not for"}, {"count": 2, "n": 3, "ngram": "are stout our"}, {"count": 2, "n": 3, "ngram": "fins are stout"}, {"count": 2, "n": 3, "ngram": "fish we fish"}] | ngram-count list | 167 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1286 | ratio | 70 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.8224 | score | 167 |  |
| `readability.flesch_kincaid_grade` | 7.634 | grade | 167 |  |
| `readability.coleman_liau_index` | 4.8244 | grade | 167 |  |
| `readability.automated_readability_index` | 8.013 | grade | 167 |  |
| `readability.smog_index` | 7.9573 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 13.1737 | markers/100 tokens | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1916 | markers/100 tokens | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.8571 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3952 | tokens/100 tokens | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INVOCATION

Section ID: `s089`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 21.75 | tokens/sentence | 8 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 9.6144 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 10.7, "p25": 14.75, "p75": 25.5, "p90": 31.5} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 2, "21-25": 2, "26-30": 1, "31-40": 0, "41+": 1, "6-10": 1} | sentences | 8 |  |
| `sentence.length.cv` | 0.442 | ratio | 8 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 43.5 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 174 | tokens | 174 |  |
| `lexical.type_count` | 112 | types | 112 |  |
| `lexical.type_token_ratio` | 0.6437 | ratio | 174 |  |
| `lexical.mattr` | 0.8134 | ratio | 174 |  |
| `lexical.mtld` | 57.1548 | tokens/factor | 174 |  |
| `lexical.hapax_ratio` | 0.4828 | ratio | 174 |  |
| `repetition.repeated_content_word_types` | 13 | types | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "wine"}, {"count": 4, "word": "drink"}, {"count": 4, "word": "fill"}, {"count": 4, "word": "round"}, {"count": 3, "word": "high"}, {"count": 2, "word": "brim"}, {"count": 2, "word": "full"}, {"count": 2, "word": "gods"}, {"count": 2, "word": "ha"}, {"count": 2, "word": "kings"}, {"count": 2, "word": "let"}, {"count": 2, "word": "rim"}, {"count": 2, "word": "tide"}] | word-count list | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 174 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "gods and kings"}, {"count": 2, "n": 3, "ngram": "to the brim"}, {"count": 2, "n": 3, "ngram": "wine in him"}, {"count": 2, "n": 2, "ngram": "and kings"}, {"count": 2, "n": 2, "ngram": "gods and"}, {"count": 2, "n": 2, "ngram": "the brim"}, {"count": 2, "n": 2, "ngram": "wine in"}] | ngram-count list | 174 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1143 | ratio | 105 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.6829 | score | 174 |  |
| `readability.flesch_kincaid_grade` | 7.2695 | grade | 174 |  |
| `readability.coleman_liau_index` | 7.4067 | grade | 174 |  |
| `readability.automated_readability_index` | 9.1241 | grade | 174 |  |
| `readability.smog_index` | 7.6454 | grade | 8 | SMOG is unreliable with fewer than 30 sentences (found 8) |
| `syntax.clause_marker_rate` | 9.7701 | markers/100 tokens | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4483 | markers/100 tokens | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.25 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.625 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.25 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DIRGE

Section ID: `s090`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 25 | tokens/sentence | 4 |  |
| `sentence.length.median` | 25.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 2.1213 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 22.6, "p25": 23.5, "p75": 27.0, "p90": 27.0} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 2, "26-30": 2, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.0849 | ratio | 4 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 25 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 100 | tokens | 100 |  |
| `lexical.type_count` | 50 | types | 50 |  |
| `lexical.type_token_ratio` | 0.5 | ratio | 100 |  |
| `lexical.mattr` | 0.6322 | ratio | 100 |  |
| `lexical.mtld` | 23.3199 | tokens/factor | 100 |  |
| `lexical.hapax_ratio` | 0.33 | ratio | 100 |  |
| `repetition.repeated_content_word_types` | 8 | types | 53 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "sea"}, {"count": 5, "word": "bottomless"}, {"count": 4, "word": "dead"}, {"count": 3, "word": "drop"}, {"count": 3, "word": "night"}, {"count": 3, "word": "sink"}, {"count": 2, "word": "aye"}, {"count": 2, "word": "sinkest"}] | word-count list | 53 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 17 | ngram types | 100 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "bottomless sea"}, {"count": 4, "n": 2, "ngram": "the bottomless"}, {"count": 4, "n": 2, "ngram": "the sea"}, {"count": 3, "n": 3, "ngram": "dead in the"}, {"count": 3, "n": 3, "ngram": "drop our dead"}, {"count": 3, "n": 3, "ngram": "in the bottomless"}, {"count": 3, "n": 3, "ngram": "in the sea"}, {"count": 3, "n": 3, "ngram": "our dead in"}, {"count": 3, "n": 3, "ngram": "the bottomless sea"}, {"count": 3, "n": 3, "ngram": "the sea the"}] | ngram-count list | 100 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.3774 | ratio | 53 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.4817 | score | 100 |  |
| `readability.flesch_kincaid_grade` | 11.57 | grade | 100 |  |
| `readability.coleman_liau_index` | 6.3028 | grade | 100 |  |
| `readability.automated_readability_index` | 13.6528 | grade | 100 |  |
| `readability.smog_index` | 11.2081 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 8 | markers/100 tokens | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3 | markers/100 tokens | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MARLENA

Section ID: `s091`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 31.4 | tokens/sentence | 5 |  |
| `sentence.length.median` | 32 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 10.5376 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 20.0, "p25": 26.0, "p75": 35.0, "p90": 42.8} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 1, "31-40": 2, "41+": 1, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.3356 | ratio | 5 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 5 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 157 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 157 | tokens | 157 |  |
| `lexical.type_count` | 91 | types | 91 |  |
| `lexical.type_token_ratio` | 0.5796 | ratio | 157 |  |
| `lexical.mattr` | 0.6874 | ratio | 157 |  |
| `lexical.mtld` | 37.1295 | tokens/factor | 157 |  |
| `lexical.hapax_ratio` | 0.4586 | ratio | 157 |  |
| `repetition.repeated_content_word_types` | 9 | types | 89 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "thy"}, {"count": 4, "word": "marlena"}, {"count": 3, "word": "land"}, {"count": 3, "word": "oh"}, {"count": 3, "word": "soft"}, {"count": 2, "word": "ever"}, {"count": 2, "word": "full"}, {"count": 2, "word": "streams"}, {"count": 2, "word": "sweet"}] | word-count list | 89 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8 | ngram types | 157 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "land of"}, {"count": 3, "n": 2, "ngram": "oh the"}, {"count": 2, "n": 3, "ngram": "a land of"}, {"count": 2, "n": 3, "ngram": "and ever the"}, {"count": 2, "n": 2, "ngram": "a land"}, {"count": 2, "n": 2, "ngram": "and ever"}, {"count": 2, "n": 2, "ngram": "ever the"}, {"count": 2, "n": 2, "ngram": "how sweet"}] | ngram-count list | 157 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1348 | ratio | 89 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.1156 | score | 157 |  |
| `readability.flesch_kincaid_grade` | 11.8382 | grade | 157 |  |
| `readability.coleman_liau_index` | 7.3391 | grade | 157 |  |
| `readability.automated_readability_index` | 13.56 | grade | 157 |  |
| `readability.smog_index` | 9.8885 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 9.5541 | markers/100 tokens | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.9108 | markers/100 tokens | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4.6 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6369 | tokens/100 tokens | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PIPE SONG

Section ID: `s092`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 8.4286 | tokens/sentence | 7 |  |
| `sentence.length.median` | 5 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 6.8839 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 3.0, "p75": 13.5, "p90": 17.6} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 1, "16-20": 2, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 7 |  |
| `sentence.length.cv` | 0.8167 | ratio | 7 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 7 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 59 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 59 | tokens | 59 |  |
| `lexical.type_count` | 34 | types | 34 |  |
| `lexical.type_token_ratio` | 0.5763 | ratio | 59 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.66 | ratio | 59 |  |
| `lexical.mtld` | 17.3473 | tokens/factor | 59 |  |
| `lexical.hapax_ratio` | 0.4407 | ratio | 59 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "puff"}, {"count": 2, "word": "care"}, {"count": 2, "word": "stuff"}] | word-count list | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8 | ngram types | 59 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "puff puff"}, {"count": 3, "n": 3, "ngram": "puff puff puff"}, {"count": 2, "n": 3, "ngram": "a puff puff"}, {"count": 2, "n": 3, "ngram": "care is all"}, {"count": 2, "n": 3, "ngram": "is all stuff"}, {"count": 2, "n": 2, "ngram": "a puff"}, {"count": 2, "n": 2, "ngram": "all stuff"}, {"count": 2, "n": 2, "ngram": "care is"}] | ngram-count list | 59 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.4286 | ratio | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 109.3783 | score | 59 |  |
| `readability.flesch_kincaid_grade` | 0.0971 | grade | 59 |  |
| `readability.coleman_liau_index` | 2.2149 | grade | 59 |  |
| `readability.automated_readability_index` | 0.0277 | grade | 59 |  |
| `readability.smog_index` | 3.1291 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 5.0847 | markers/100 tokens | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.6949 | markers/100 tokens | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4286 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SONG OF YOOMY

Section ID: `s093`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 31.5 | tokens/sentence | 4 |  |
| `sentence.length.median` | 28.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 21.4534 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 9.9, "p25": 15.75, "p75": 44.25, "p90": 55.5} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 1} | sentences | 4 |  |
| `sentence.length.cv` | 0.6811 | ratio | 4 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 4 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 126 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 126 | tokens | 126 |  |
| `lexical.type_count` | 70 | types | 70 |  |
| `lexical.type_token_ratio` | 0.5556 | ratio | 126 |  |
| `lexical.mattr` | 0.6831 | ratio | 126 |  |
| `lexical.mtld` | 44.0173 | tokens/factor | 126 |  |
| `lexical.hapax_ratio` | 0.381 | ratio | 126 |  |
| `repetition.repeated_content_word_types` | 14 | types | 65 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "tears"}, {"count": 2, "word": "deep"}, {"count": 2, "word": "departed"}, {"count": 2, "word": "eyes"}, {"count": 2, "word": "glory"}, {"count": 2, "word": "isles"}, {"count": 2, "word": "mardi"}, {"count": 2, "word": "pride"}, {"count": 2, "word": "rain"}, {"count": 2, "word": "sea"}, {"count": 2, "word": "sleeps"}, {"count": 2, "word": "stand"}, {"count": 2, "word": "vaunt"}, {"count": 2, "word": "weep"}] | word-count list | 65 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 126 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "and the glory"}, {"count": 2, "n": 3, "ngram": "deep in the"}, {"count": 2, "n": 3, "ngram": "departed the pride"}, {"count": 2, "n": 3, "ngram": "eyes of the"}, {"count": 2, "n": 3, "ngram": "glory of mardi"}, {"count": 2, "n": 3, "ngram": "her isles sleeps"}, {"count": 2, "n": 3, "ngram": "in the eyes"}, {"count": 2, "n": 3, "ngram": "in the sea"}, {"count": 2, "n": 3, "ngram": "isles sleeps deep"}, {"count": 2, "n": 3, "ngram": "mardi the vaunt"}] | ngram-count list | 126 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0769 | ratio | 65 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.8054 | score | 126 |  |
| `readability.flesch_kincaid_grade` | 10.9299 | grade | 126 |  |
| `readability.coleman_liau_index` | 6.7803 | grade | 126 |  |
| `readability.automated_readability_index` | 13.16 | grade | 126 |  |
| `readability.smog_index` | 8.0765 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 7.1429 | markers/100 tokens | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.5873 | markers/100 tokens | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.75 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: GOLD

Section ID: `s094`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 11.7391 | tokens/sentence | 23 |  |
| `sentence.length.median` | 11 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 9.1662 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 1.4, "p25": 5.5, "p75": 16.0, "p90": 23.6} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 6, "16-20": 3, "21-25": 1, "26-30": 0, "31-40": 2, "41+": 0, "6-10": 5} | sentences | 23 |  |
| `sentence.length.cv` | 0.7808 | ratio | 23 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 23 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 270 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 270 | tokens | 270 |  |
| `lexical.type_count` | 164 | types | 164 |  |
| `lexical.type_token_ratio` | 0.6074 | ratio | 270 |  |
| `lexical.mattr` | 0.7902 | ratio | 270 |  |
| `lexical.mtld` | 73.3445 | tokens/factor | 270 |  |
| `lexical.hapax_ratio` | 0.5 | ratio | 270 |  |
| `repetition.repeated_content_word_types` | 12 | types | 168 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "golden"}, {"count": 9, "word": "gold"}, {"count": 3, "word": "land"}, {"count": 2, "word": "bold"}, {"count": 2, "word": "eager"}, {"count": 2, "word": "every"}, {"count": 2, "word": "fast"}, {"count": 2, "word": "fly"}, {"count": 2, "word": "kings"}, {"count": 2, "word": "rivers"}, {"count": 2, "word": "rovers"}, {"count": 2, "word": "see"}] | word-count list | 168 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 270 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the golden"}, {"count": 4, "n": 2, "ngram": "of gold"}, {"count": 4, "n": 2, "ngram": "with golden"}, {"count": 3, "n": 2, "ngram": "in golden"}, {"count": 2, "n": 3, "ngram": "we rovers bold"}, {"count": 2, "n": 2, "ngram": "and every"}, {"count": 2, "n": 2, "ngram": "gold gold"}, {"count": 2, "n": 2, "ngram": "kings are"}, {"count": 2, "n": 2, "ngram": "on golden"}, {"count": 2, "n": 2, "ngram": "rovers bold"}] | ngram-count list | 270 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1548 | ratio | 168 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.7331 | score | 270 |  |
| `readability.flesch_kincaid_grade` | 5.3334 | grade | 270 |  |
| `readability.coleman_liau_index` | 8.2474 | grade | 270 |  |
| `readability.automated_readability_index` | 5.7218 | grade | 270 |  |
| `readability.smog_index` | 6.896 | grade | 23 | SMOG is unreliable with fewer than 30 sentences (found 23) |
| `syntax.clause_marker_rate` | 5.9259 | markers/100 tokens | 270 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.2222 | markers/100 tokens | 270 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6957 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.913 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 270 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE LAND OF LOVE

Section ID: `s095`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 10 | sentences | 10 |  |
| `sentence.length.mean` | 12 | tokens/sentence | 10 |  |
| `sentence.length.median` | 11.5 | tokens/sentence | 10 |  |
| `sentence.length.stdev` | 9.0111 | tokens | 10 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 3.0, "p75": 21.0, "p90": 21.1} | tokens | 10 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 0, "16-20": 1, "21-25": 4, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 10 |  |
| `sentence.length.cv` | 0.7509 | ratio | 10 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 24 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 120 | tokens | 120 |  |
| `lexical.type_count` | 84 | types | 84 |  |
| `lexical.type_token_ratio` | 0.7 | ratio | 120 |  |
| `lexical.mattr` | 0.8144 | ratio | 120 |  |
| `lexical.mtld` | 61.6981 | tokens/factor | 120 |  |
| `lexical.hapax_ratio` | 0.5667 | ratio | 120 |  |
| `repetition.repeated_content_word_types` | 8 | types | 92 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "hail"}, {"count": 7, "word": "ye"}, {"count": 5, "word": "voyagers"}, {"count": 2, "word": "e'er"}, {"count": 2, "word": "full"}, {"count": 2, "word": "hither"}, {"count": 2, "word": "land"}, {"count": 2, "word": "may"}] | word-count list | 92 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 5 | ngram types | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 3, "ngram": "hail voyagers hail"}, {"count": 5, "n": 2, "ngram": "hail voyagers"}, {"count": 5, "n": 2, "ngram": "voyagers hail"}, {"count": 2, "n": 2, "ngram": "e'er ye"}, {"count": 2, "n": 2, "ngram": "ye may"}] | ngram-count list | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.2283 | ratio | 92 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 88.905 | score | 120 |  |
| `readability.flesch_kincaid_grade` | 3.84 | grade | 120 |  |
| `readability.coleman_liau_index` | 7.8993 | grade | 120 |  |
| `readability.automated_readability_index` | 5.5295 | grade | 120 |  |
| `readability.smog_index` | 5.6839 | grade | 10 | SMOG is unreliable with fewer than 30 sentences (found 10) |
| `syntax.clause_marker_rate` | 3.3333 | markers/100 tokens | 120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.6667 | markers/100 tokens | 120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.7 | ratio | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1 | commas/sentence | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: POEMS FROM CLAREL

Section ID: `s096`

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

### Section: DIRGE

Section ID: `s097`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 24 | tokens/sentence | 5 |  |
| `sentence.length.median` | 26 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 5.6569 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 17.2, "p25": 22.0, "p75": 28.0, "p90": 29.2} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 1, "26-30": 3, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.2357 | ratio | 5 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 5 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 120 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 120 | tokens | 120 |  |
| `lexical.type_count` | 97 | types | 97 |  |
| `lexical.type_token_ratio` | 0.8083 | ratio | 120 |  |
| `lexical.mattr` | 0.882 | ratio | 120 |  |
| `lexical.mtld` | 175.3043 | tokens/factor | 120 |  |
| `lexical.hapax_ratio` | 0.725 | ratio | 120 |  |
| `repetition.repeated_content_word_types` | 4 | types | 74 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "let"}, {"count": 2, "word": "hand"}, {"count": 2, "word": "thou"}, {"count": 2, "word": "thy"}] | word-count list | 74 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0405 | ratio | 74 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.495 | score | 120 |  |
| `readability.flesch_kincaid_grade` | 9.11 | grade | 120 |  |
| `readability.coleman_liau_index` | 7.8097 | grade | 120 |  |
| `readability.automated_readability_index` | 10.4697 | grade | 120 |  |
| `readability.smog_index` | 8.2387 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 8.3333 | markers/100 tokens | 120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5 | markers/100 tokens | 120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6667 | tokens/100 tokens | 120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: EPILOGUE

Section ID: `s098`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 32.75 | tokens/sentence | 8 |  |
| `sentence.length.median` | 31.5 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 17.0129 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 12.9, "p25": 23.25, "p75": 39.5, "p90": 52.7} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 2, "31-40": 2, "41+": 2, "6-10": 1} | sentences | 8 |  |
| `sentence.length.cv` | 0.5195 | ratio | 8 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 43.6667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 262 | tokens | 262 |  |
| `lexical.type_count` | 180 | types | 180 |  |
| `lexical.type_token_ratio` | 0.687 | ratio | 262 |  |
| `lexical.mattr` | 0.8263 | ratio | 262 |  |
| `lexical.mtld` | 154.151 | tokens/factor | 262 |  |
| `lexical.hapax_ratio` | 0.5725 | ratio | 262 |  |
| `repetition.repeated_content_word_types` | 11 | types | 153 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "even"}, {"count": 3, "word": "like"}, {"count": 2, "word": "death"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "heaven"}, {"count": 2, "word": "keep"}, {"count": 2, "word": "last"}, {"count": 2, "word": "may"}, {"count": 2, "word": "prove"}, {"count": 2, "word": "shall"}, {"count": 2, "word": "thy"}] | word-count list | 153 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 5 | ngram types | 262 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "that like"}, {"count": 2, "n": 3, "ngram": "that like a"}, {"count": 2, "n": 2, "ngram": "like a"}, {"count": 2, "n": 2, "ngram": "the last"}, {"count": 2, "n": 2, "ngram": "thy heart"}] | ngram-count list | 262 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0261 | ratio | 153 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.9462 | score | 262 |  |
| `readability.flesch_kincaid_grade` | 17.6988 | grade | 262 |  |
| `readability.coleman_liau_index` | 10.2739 | grade | 262 |  |
| `readability.automated_readability_index` | 21.832 | grade | 262 |  |
| `readability.smog_index` | 13.5591 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 12.5954 | markers/100 tokens | 262 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.7252 | markers/100 tokens | 262 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.25 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.75 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3817 | tokens/100 tokens | 262 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
