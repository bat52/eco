# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `960fba73a3cb714411424900b409df1478b906163b741ec78ac2fe9d8e9822a5`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:20:55Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## White Jacket; Or, The World on a Man-of-War

- Document ID: `doc-bce8079363f7`
- Author: Herman Melville
- Source: `10712.txt`
- Sections: 6
- Paragraphs: 2033
- Tokens: 140372

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5663 | sentences | 5663 |  |
| `sentence.length.mean` | 24.7876 | tokens/sentence | 5663 |  |
| `sentence.length.median` | 21 | tokens/sentence | 5663 |  |
| `sentence.length.stdev` | 18.5438 | tokens | 5663 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 12.0, "p75": 34.0, "p90": 47.0} | tokens | 5663 |  |
| `sentence.length.histogram` | {"0-5": 594, "11-15": 713, "16-20": 710, "21-25": 724, "26-30": 575, "31-40": 780, "41+": 915, "6-10": 652} | sentences | 5663 |  |
| `sentence.length.cv` | 0.7481 | ratio | 5663 |  |
| `paragraph.count` | 2033 | paragraphs | 2033 |  |
| `paragraph.sentence_count.mean` | 2.7855 | sentences/paragraph | 2033 |  |
| `paragraph.word_count.mean` | 69.0467 | tokens/paragraph | 2033 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2297 | ratio | 2033 |  |
| `dialogue.character_ratio` | 0.105 | ratio | 2033 |  |
| `lexical.token_count` | 140372 | tokens | 140372 |  |
| `lexical.type_count` | 14789 | types | 14789 |  |
| `lexical.type_token_ratio` | 0.1054 | ratio | 140372 |  |
| `lexical.mattr` | 0.8128 | ratio | 140372 |  |
| `lexical.mtld` | 100.0549 | tokens/factor | 140372 |  |
| `lexical.hapax_ratio` | 0.0514 | ratio | 140372 |  |
| `repetition.repeated_content_word_types` | 7413 | types | 69580 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 545, "word": "one"}, {"count": 405, "word": "upon"}, {"count": 365, "word": "captain"}, {"count": 356, "word": "like"}, {"count": 305, "word": "old"}, {"count": 304, "word": "man"}, {"count": 299, "word": "now"}, {"count": 272, "word": "time"}, {"count": 231, "word": "men"}, {"count": 231, "word": "ship"}, {"count": 230, "word": "must"}, {"count": 225, "word": "said"}, {"count": 217, "word": "though"}, {"count": 212, "word": "man-of-war"}, {"count": 198, "word": "officers"}, {"count": 191, "word": "every"}, {"count": 190, "word": "many"}, {"count": 189, "word": "may"}, {"count": 189, "word": "navy"}, {"count": 185, "word": "will"}] | word-count list | 69580 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 19565 | ngram types | 140372 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 172, "n": 2, "ngram": "the captain"}, {"count": 157, "n": 2, "ngram": "a man-of-war"}, {"count": 151, "n": 2, "ngram": "one of"}, {"count": 136, "n": 2, "ngram": "on board"}, {"count": 128, "n": 2, "ngram": "upon the"}, {"count": 112, "n": 2, "ngram": "the ship"}, {"count": 110, "n": 2, "ngram": "the first"}, {"count": 107, "n": 2, "ngram": "like a"}, {"count": 102, "n": 2, "ngram": "the navy"}, {"count": 93, "n": 2, "ngram": "the neversink"}] | ngram-count list | 140372 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0444 | ratio | 69580 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.3009 | score | 140287 |  |
| `readability.flesch_kincaid_grade` | 11.9189 | grade | 140287 |  |
| `readability.coleman_liau_index` | 9.8974 | grade | 140287 |  |
| `readability.automated_readability_index` | 12.6449 | grade | 140287 |  |
| `readability.smog_index` | 13.4061 | grade | 5591 |  |
| `syntax.clause_marker_rate` | 8.8892 | markers/100 tokens | 140372 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7301 | markers/100 tokens | 140372 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2025 | ratio | 5663 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1485 | ratio | 5663 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0733 | ratio | 5663 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.101 | ratio | 5663 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3655 | commas/sentence | 5663 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1947 | tokens/100 tokens | 140372 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 5.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 6 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 1.6997 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 3.6, "p25": 4.5, "p75": 6.5, "p90": 6.8} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 3 |  |
| `sentence.length.cv` | 0.3187 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 5.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0.2955 | ratio | 3 |  |
| `lexical.token_count` | 16 | tokens | 16 |  |
| `lexical.type_count` | 16 | types | 16 |  |
| `lexical.type_token_ratio` | 1 | ratio | 16 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 16 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 16 | tokens/factor | 16 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 16 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 37.2575 | score | 16 | short sample: 16 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 12.0375 | grade | 16 | short sample: 16 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 10.28 | grade | 16 | short sample: 16 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.9425 | grade | 16 | short sample: 16 words is below configured min_words=30 |
| `readability.smog_index` | 14.5546 | grade | 1 | short sample: 16 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 12.5 | markers/100 tokens | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: NEW YORK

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

### Section: UNITED STATES BOOK COMPANY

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

### Section: 5 AND 7 EAST SIXTEENTH STREET

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 9.0909 | tokens/sentence | 11 |  |
| `sentence.length.median` | 5 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 8.9082 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 2.0, "p75": 16.5, "p90": 22.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 1, "16-20": 0, "21-25": 3, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 11 |  |
| `sentence.length.cv` | 0.9799 | ratio | 11 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 1.5714 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 14.2857 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.2802 | ratio | 7 |  |
| `lexical.token_count` | 100 | tokens | 100 |  |
| `lexical.type_count` | 81 | types | 81 |  |
| `lexical.type_token_ratio` | 0.81 | ratio | 100 |  |
| `lexical.mattr` | 0.8349 | ratio | 100 |  |
| `lexical.mtld` | 147.3684 | tokens/factor | 100 |  |
| `lexical.hapax_ratio` | 0.72 | ratio | 100 |  |
| `repetition.repeated_content_word_types` | 3 | types | 53 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "frigate"}, {"count": 2, "word": "man-of-war"}, {"count": 2, "word": "year"}] | word-count list | 53 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 100 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 100 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0189 | ratio | 53 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.418 | score | 95 |  |
| `readability.flesch_kincaid_grade` | 8.1519 | grade | 95 |  |
| `readability.coleman_liau_index` | 9.6817 | grade | 95 |  |
| `readability.automated_readability_index` | 6.5054 | grade | 95 |  |
| `readability.smog_index` | 11.2081 | grade | 9 | SMOG is unreliable with fewer than 30 sentences (found 9) |
| `syntax.clause_marker_rate` | 6 | markers/100 tokens | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2 | markers/100 tokens | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1818 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9091 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7273 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5649 | sentences | 5649 |  |
| `sentence.length.mean` | 24.8285 | tokens/sentence | 5649 |  |
| `sentence.length.median` | 21 | tokens/sentence | 5649 |  |
| `sentence.length.stdev` | 18.5442 | tokens | 5649 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 12.0, "p75": 34.0, "p90": 47.0} | tokens | 5649 |  |
| `sentence.length.histogram` | {"0-5": 587, "11-15": 712, "16-20": 710, "21-25": 721, "26-30": 575, "31-40": 780, "41+": 915, "6-10": 649} | sentences | 5649 |  |
| `sentence.length.cv` | 0.7469 | ratio | 5649 |  |
| `paragraph.count` | 2023 | paragraphs | 2023 |  |
| `paragraph.sentence_count.mean` | 2.7924 | sentences/paragraph | 2023 |  |
| `paragraph.word_count.mean` | 69.3307 | tokens/paragraph | 2023 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2304 | ratio | 2023 |  |
| `dialogue.character_ratio` | 0.1049 | ratio | 2023 |  |
| `lexical.token_count` | 140256 | tokens | 140256 |  |
| `lexical.type_count` | 14768 | types | 14768 |  |
| `lexical.type_token_ratio` | 0.1053 | ratio | 140256 |  |
| `lexical.mattr` | 0.8128 | ratio | 140256 |  |
| `lexical.mtld` | 99.9436 | tokens/factor | 140256 |  |
| `lexical.hapax_ratio` | 0.0513 | ratio | 140256 |  |
| `repetition.repeated_content_word_types` | 7409 | types | 69518 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 545, "word": "one"}, {"count": 404, "word": "upon"}, {"count": 365, "word": "captain"}, {"count": 356, "word": "like"}, {"count": 305, "word": "old"}, {"count": 304, "word": "man"}, {"count": 298, "word": "now"}, {"count": 272, "word": "time"}, {"count": 231, "word": "men"}, {"count": 231, "word": "ship"}, {"count": 230, "word": "must"}, {"count": 225, "word": "said"}, {"count": 217, "word": "though"}, {"count": 209, "word": "man-of-war"}, {"count": 198, "word": "officers"}, {"count": 191, "word": "every"}, {"count": 190, "word": "many"}, {"count": 189, "word": "may"}, {"count": 189, "word": "navy"}, {"count": 185, "word": "will"}] | word-count list | 69518 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 19552 | ngram types | 140256 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 172, "n": 2, "ngram": "the captain"}, {"count": 155, "n": 2, "ngram": "a man-of-war"}, {"count": 151, "n": 2, "ngram": "one of"}, {"count": 135, "n": 2, "ngram": "on board"}, {"count": 127, "n": 2, "ngram": "upon the"}, {"count": 112, "n": 2, "ngram": "the ship"}, {"count": 110, "n": 2, "ngram": "the first"}, {"count": 107, "n": 2, "ngram": "like a"}, {"count": 102, "n": 2, "ngram": "the navy"}, {"count": 93, "n": 2, "ngram": "the neversink"}] | ngram-count list | 140256 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0444 | ratio | 69518 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.2968 | score | 140176 |  |
| `readability.flesch_kincaid_grade` | 11.9234 | grade | 140176 |  |
| `readability.coleman_liau_index` | 9.8971 | grade | 140176 |  |
| `readability.automated_readability_index` | 12.6521 | grade | 140176 |  |
| `readability.smog_index` | 13.4072 | grade | 5583 |  |
| `syntax.clause_marker_rate` | 8.8909 | markers/100 tokens | 140256 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7317 | markers/100 tokens | 140256 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2027 | ratio | 5649 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1475 | ratio | 5649 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0735 | ratio | 5649 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1013 | ratio | 5649 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3696 | commas/sentence | 5649 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1957 | tokens/100 tokens | 140256 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE END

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
