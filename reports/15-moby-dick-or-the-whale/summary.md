# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `9c26c8d0940b04436cf913a07f05c841498f53276ac2dcdb1cd0f564ff25b7e4`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:21:16Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Moby-Dick; or, The Whale

- Document ID: `doc-e362353d1489`
- Author: Herman Melville
- Source: `15.txt`
- Sections: 139
- Paragraphs: 2730
- Tokens: 214086

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8825 | sentences | 8825 |  |
| `sentence.length.mean` | 24.259 | tokens/sentence | 8825 |  |
| `sentence.length.median` | 19 | tokens/sentence | 8825 |  |
| `sentence.length.stdev` | 21.0422 | tokens | 8825 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 9.0, "p75": 33.0, "p90": 50.0} | tokens | 8825 |  |
| `sentence.length.histogram` | {"0-5": 1185, "11-15": 1154, "16-20": 1045, "21-25": 920, "26-30": 787, "31-40": 1003, "41+": 1466, "6-10": 1265} | sentences | 8825 |  |
| `sentence.length.cv` | 0.8674 | ratio | 8825 |  |
| `paragraph.count` | 2730 | paragraphs | 2730 |  |
| `paragraph.sentence_count.mean` | 3.2326 | sentences/paragraph | 2730 |  |
| `paragraph.word_count.mean` | 78.4198 | tokens/paragraph | 2730 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3795 | ratio | 2730 |  |
| `dialogue.character_ratio` | 0.1696 | ratio | 2730 |  |
| `lexical.token_count` | 214086 | tokens | 214086 |  |
| `lexical.type_count` | 18837 | types | 18837 |  |
| `lexical.type_token_ratio` | 0.088 | ratio | 214086 |  |
| `lexical.mattr` | 0.821 | ratio | 214086 |  |
| `lexical.mtld` | 107.1051 | tokens/factor | 214086 |  |
| `lexical.hapax_ratio` | 0.042 | ratio | 214086 |  |
| `repetition.repeated_content_word_types` | 9642 | types | 109096 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 981, "word": "whale"}, {"count": 904, "word": "one"}, {"count": 782, "word": "now"}, {"count": 581, "word": "like"}, {"count": 565, "word": "upon"}, {"count": 448, "word": "man"}, {"count": 443, "word": "ahab"}, {"count": 443, "word": "old"}, {"count": 430, "word": "ye"}, {"count": 392, "word": "ship"}, {"count": 388, "word": "will"}, {"count": 384, "word": "though"}, {"count": 383, "word": "sea"}, {"count": 344, "word": "yet"}, {"count": 326, "word": "time"}, {"count": 318, "word": "long"}, {"count": 312, "word": "still"}, {"count": 305, "word": "great"}, {"count": 305, "word": "said"}, {"count": 304, "word": "captain"}] | word-count list | 109096 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 28228 | ngram types | 214086 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 317, "n": 2, "ngram": "the whale"}, {"count": 220, "n": 2, "ngram": "upon the"}, {"count": 214, "n": 2, "ngram": "the sea"}, {"count": 198, "n": 2, "ngram": "the ship"}, {"count": 161, "n": 2, "ngram": "like a"}, {"count": 152, "n": 2, "ngram": "one of"}, {"count": 145, "n": 2, "ngram": "sperm whale"}, {"count": 144, "n": 2, "ngram": "at last"}, {"count": 134, "n": 2, "ngram": "the white"}, {"count": 126, "n": 2, "ngram": "sort of"}] | ngram-count list | 214086 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0582 | ratio | 109096 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.0461 | score | 213929 |  |
| `readability.flesch_kincaid_grade` | 11.2084 | grade | 213929 |  |
| `readability.coleman_liau_index` | 9.229 | grade | 213929 |  |
| `readability.automated_readability_index` | 12.019 | grade | 213929 |  |
| `readability.smog_index` | 12.3668 | grade | 8593 |  |
| `syntax.clause_marker_rate` | 9.6807 | markers/100 tokens | 214086 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0077 | markers/100 tokens | 214086 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1339 | ratio | 8825 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1407 | ratio | 8825 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1036 | ratio | 8825 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1483 | ratio | 8825 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1841 | commas/sentence | 8825 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4536 | tokens/100 tokens | 214086 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 27 | sentences | 27 |  |
| `sentence.length.mean` | 24.2593 | tokens/sentence | 27 |  |
| `sentence.length.median` | 7 | tokens/sentence | 27 |  |
| `sentence.length.stdev` | 38.316 | tokens | 27 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 3.5, "p75": 21.0, "p90": 89.6} | tokens | 27 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 3, "16-20": 1, "21-25": 1, "26-30": 2, "31-40": 0, "41+": 4, "6-10": 4} | sentences | 27 |  |
| `sentence.length.cv` | 1.5794 | ratio | 27 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 2.0769 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 50.3846 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0139 | ratio | 13 |  |
| `lexical.token_count` | 655 | tokens | 655 |  |
| `lexical.type_count` | 412 | types | 412 |  |
| `lexical.type_token_ratio` | 0.629 | ratio | 655 |  |
| `lexical.mattr` | 0.7731 | ratio | 655 |  |
| `lexical.mtld` | 82.9477 | tokens/factor | 655 |  |
| `lexical.hapax_ratio` | 0.5511 | ratio | 655 |  |
| `repetition.repeated_content_word_types` | 35 | types | 453 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "whale"}, {"count": 8, "word": "meets"}, {"count": 8, "word": "pequod"}, {"count": 7, "word": "ahab"}, {"count": 3, "word": "cabin"}, {"count": 3, "word": "carpenter"}, {"count": 3, "word": "chase"}, {"count": 3, "word": "day"}, {"count": 3, "word": "first"}, {"count": 3, "word": "midnight"}, {"count": 3, "word": "stubb"}, {"count": 3, "word": "whale's"}, {"count": 3, "word": "whales"}, {"count": 2, "word": "ahab's"}, {"count": 2, "word": "c"}, {"count": 2, "word": "deck"}, {"count": 2, "word": "district"}, {"count": 2, "word": "fish"}, {"count": 2, "word": "forecastle"}, {"count": 2, "word": "grammars"}] | word-count list | 453 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 31 | ngram types | 655 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 3, "ngram": "pequod meets the"}, {"count": 8, "n": 3, "ngram": "the pequod meets"}, {"count": 8, "n": 2, "ngram": "meets the"}, {"count": 8, "n": 2, "ngram": "pequod meets"}, {"count": 8, "n": 2, "ngram": "the pequod"}, {"count": 5, "n": 2, "ngram": "ahab and"}, {"count": 5, "n": 2, "ngram": "the whale"}, {"count": 3, "n": 2, "ngram": "of whales"}, {"count": 3, "n": 2, "ngram": "the cabin"}, {"count": 3, "n": 2, "ngram": "the carpenter"}] | ngram-count list | 655 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0662 | ratio | 453 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.2776 | score | 653 |  |
| `readability.flesch_kincaid_grade` | 13.0625 | grade | 653 |  |
| `readability.coleman_liau_index` | 10.9459 | grade | 653 |  |
| `readability.automated_readability_index` | 15.6337 | grade | 653 |  |
| `readability.smog_index` | 13.3918 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 3.2061 | markers/100 tokens | 655 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0.1527 | markers/100 tokens | 655 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.037 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8148 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.037 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.037 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8519 | commas/sentence | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.458 | tokens/100 tokens | 655 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ETYMOLOGY

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 174 | sentences | 174 |  |
| `sentence.length.mean` | 20.3793 | tokens/sentence | 174 |  |
| `sentence.length.median` | 17 | tokens/sentence | 174 |  |
| `sentence.length.stdev` | 17.7898 | tokens | 174 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 5.0, "p75": 31.0, "p90": 44.1} | tokens | 174 |  |
| `sentence.length.histogram` | {"0-5": 52, "11-15": 14, "16-20": 15, "21-25": 16, "26-30": 11, "31-40": 27, "41+": 22, "6-10": 17} | sentences | 174 |  |
| `sentence.length.cv` | 0.8729 | ratio | 174 |  |
| `paragraph.count` | 107 | paragraphs | 107 |  |
| `paragraph.sentence_count.mean` | 1.6262 | sentences/paragraph | 107 |  |
| `paragraph.word_count.mean` | 33.1402 | tokens/paragraph | 107 |  |
| `paragraph.dialogue_tagged_ratio` | 0.8785 | ratio | 107 |  |
| `dialogue.character_ratio` | 0.6689 | ratio | 107 |  |
| `lexical.token_count` | 3546 | tokens | 3546 |  |
| `lexical.type_count` | 1387 | types | 1387 |  |
| `lexical.type_token_ratio` | 0.3911 | ratio | 3546 |  |
| `lexical.mattr` | 0.8203 | ratio | 3546 |  |
| `lexical.mtld` | 117.8366 | tokens/factor | 3546 |  |
| `lexical.hapax_ratio` | 0.2817 | ratio | 3546 |  |
| `repetition.repeated_content_word_types` | 295 | types | 1926 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 63, "word": "whale"}, {"count": 22, "word": "whales"}, {"count": 17, "word": "sea"}, {"count": 14, "word": "great"}, {"count": 14, "word": "one"}, {"count": 13, "word": "leviathan"}, {"count": 11, "word": "saw"}, {"count": 10, "word": "ocean"}, {"count": 9, "word": "sir"}, {"count": 9, "word": "will"}, {"count": 8, "word": "like"}, {"count": 8, "word": "nantucket"}, {"count": 7, "word": "every"}, {"count": 7, "word": "sperm"}, {"count": 7, "word": "take"}, {"count": 7, "word": "voyage"}, {"count": 7, "word": "water"}, {"count": 6, "word": "head"}, {"count": 6, "word": "king"}, {"count": 6, "word": "near"}] | word-count list | 1926 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 165 | ngram types | 3546 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 21, "n": 2, "ngram": "the whale"}, {"count": 13, "n": 2, "ngram": "a whale"}, {"count": 9, "n": 2, "ngram": "the sea"}, {"count": 8, "n": 3, "ngram": "of the whale"}, {"count": 7, "n": 2, "ngram": "whale is"}, {"count": 6, "n": 2, "ngram": "sperm whale"}, {"count": 6, "n": 2, "ngram": "whale in"}, {"count": 5, "n": 3, "ngram": "of a whale"}, {"count": 5, "n": 3, "ngram": "the whale is"}, {"count": 5, "n": 2, "ngram": "a d"}] | ngram-count list | 3546 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0509 | ratio | 1926 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.0452 | score | 3525 |  |
| `readability.flesch_kincaid_grade` | 16.1944 | grade | 3525 |  |
| `readability.coleman_liau_index` | 9.9849 | grade | 3525 |  |
| `readability.automated_readability_index` | 18.4158 | grade | 3525 |  |
| `readability.smog_index` | 14.5094 | grade | 95 |  |
| `syntax.clause_marker_rate` | 8.3192 | markers/100 tokens | 3546 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3559 | markers/100 tokens | 3546 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1207 | ratio | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6207 | ratio | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0287 | ratio | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1322 | ratio | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.592 | commas/sentence | 174 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8742 | tokens/100 tokens | 3546 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER I.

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

### Section: LOOMINGS

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 98 | sentences | 98 |  |
| `sentence.length.mean` | 22.6224 | tokens/sentence | 98 |  |
| `sentence.length.median` | 18 | tokens/sentence | 98 |  |
| `sentence.length.stdev` | 18.6649 | tokens | 98 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 30.5, "p90": 40.9} | tokens | 98 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 13, "16-20": 11, "21-25": 17, "26-30": 4, "31-40": 15, "41+": 10, "6-10": 16} | sentences | 98 |  |
| `sentence.length.cv` | 0.8251 | ratio | 98 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 6.5333 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 147.8 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0667 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0115 | ratio | 15 |  |
| `lexical.token_count` | 2217 | tokens | 2217 |  |
| `lexical.type_count` | 847 | types | 847 |  |
| `lexical.type_token_ratio` | 0.382 | ratio | 2217 |  |
| `lexical.mattr` | 0.8123 | ratio | 2217 |  |
| `lexical.mtld` | 97.5777 | tokens/factor | 2217 |  |
| `lexical.hapax_ratio` | 0.2729 | ratio | 2217 |  |
| `repetition.repeated_content_word_types` | 149 | types | 1059 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "go"}, {"count": 10, "word": "one"}, {"count": 10, "word": "sea"}, {"count": 9, "word": "upon"}, {"count": 7, "word": "part"}, {"count": 7, "word": "though"}, {"count": 7, "word": "water"}, {"count": 6, "word": "get"}, {"count": 6, "word": "land"}, {"count": 6, "word": "like"}, {"count": 6, "word": "old"}, {"count": 6, "word": "see"}, {"count": 6, "word": "take"}, {"count": 6, "word": "time"}, {"count": 6, "word": "voyage"}, {"count": 6, "word": "way"}, {"count": 6, "word": "will"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "never"}, {"count": 5, "word": "now"}] | word-count list | 1059 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 108 | ngram types | 2217 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "to sea"}, {"count": 6, "n": 3, "ngram": "go to sea"}, {"count": 6, "n": 2, "ngram": "go to"}, {"count": 6, "n": 2, "ngram": "sea as"}, {"count": 5, "n": 3, "ngram": "sea as a"}, {"count": 5, "n": 3, "ngram": "to sea as"}, {"count": 5, "n": 2, "ngram": "whaling voyage"}, {"count": 4, "n": 3, "ngram": "as a passenger"}, {"count": 4, "n": 2, "ngram": "a passenger"}, {"count": 4, "n": 2, "ngram": "part of"}] | ngram-count list | 2217 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0482 | ratio | 1059 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.1361 | score | 2217 |  |
| `readability.flesch_kincaid_grade` | 10.2706 | grade | 2217 |  |
| `readability.coleman_liau_index` | 8.4247 | grade | 2217 |  |
| `readability.automated_readability_index` | 10.4397 | grade | 2217 |  |
| `readability.smog_index` | 11.8875 | grade | 97 |  |
| `syntax.clause_marker_rate` | 10.3293 | markers/100 tokens | 2217 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7812 | markers/100 tokens | 2217 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0918 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5816 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1837 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0408 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7449 | commas/sentence | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4434 | tokens/100 tokens | 2217 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 55 | sentences | 55 |  |
| `sentence.length.mean` | 26.1091 | tokens/sentence | 55 |  |
| `sentence.length.median` | 22 | tokens/sentence | 55 |  |
| `sentence.length.stdev` | 17.1895 | tokens | 55 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 16.0, "p75": 31.5, "p90": 46.8} | tokens | 55 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 5, "16-20": 9, "21-25": 14, "26-30": 3, "31-40": 8, "41+": 8, "6-10": 5} | sentences | 55 |  |
| `sentence.length.cv` | 0.6584 | ratio | 55 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 4.2308 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 110.4615 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0613 | ratio | 13 |  |
| `lexical.token_count` | 1436 | tokens | 1436 |  |
| `lexical.type_count` | 617 | types | 617 |  |
| `lexical.type_token_ratio` | 0.4297 | ratio | 1436 |  |
| `lexical.mattr` | 0.817 | ratio | 1436 |  |
| `lexical.mtld` | 105.729 | tokens/factor | 1436 |  |
| `lexical.hapax_ratio` | 0.3029 | ratio | 1436 |  |
| `repetition.repeated_content_word_types` | 106 | types | 706 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "old"}, {"count": 7, "word": "nantucket"}, {"count": 7, "word": "night"}, {"count": 7, "word": "one"}, {"count": 6, "word": "now"}, {"count": 6, "word": "place"}, {"count": 5, "word": "door"}, {"count": 5, "word": "euroclydon"}, {"count": 5, "word": "sign"}, {"count": 5, "word": "thought"}, {"count": 4, "word": "bedford"}, {"count": 4, "word": "first"}, {"count": 4, "word": "frost"}, {"count": 4, "word": "house"}, {"count": 4, "word": "ishmael"}, {"count": 4, "word": "lazarus"}, {"count": 4, "word": "little"}, {"count": 4, "word": "looked"}, {"count": 4, "word": "new"}, {"count": 4, "word": "rather"}] | word-count list | 706 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 65 | ngram types | 1436 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "new bedford"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "the door"}, {"count": 4, "n": 2, "ngram": "thought i"}, {"count": 3, "n": 3, "ngram": "sign of the"}, {"count": 3, "n": 3, "ngram": "the sign of"}, {"count": 3, "n": 2, "ngram": "sign of"}, {"count": 3, "n": 2, "ngram": "the place"}, {"count": 3, "n": 2, "ngram": "the sign"}, {"count": 2, "n": 3, "ngram": "before the door"}] | ngram-count list | 1436 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0496 | ratio | 706 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.2713 | score | 1436 |  |
| `readability.flesch_kincaid_grade` | 11.06 | grade | 1436 |  |
| `readability.coleman_liau_index` | 8.5845 | grade | 1436 |  |
| `readability.automated_readability_index` | 12.0652 | grade | 1436 |  |
| `readability.smog_index` | 11.7758 | grade | 55 |  |
| `syntax.clause_marker_rate` | 9.9582 | markers/100 tokens | 1436 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8997 | markers/100 tokens | 1436 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0909 | ratio | 55 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 55 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1818 | ratio | 55 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1091 | ratio | 55 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4182 | commas/sentence | 55 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8357 | tokens/100 tokens | 1436 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 248 | sentences | 248 |  |
| `sentence.length.mean` | 23.5887 | tokens/sentence | 248 |  |
| `sentence.length.median` | 22 | tokens/sentence | 248 |  |
| `sentence.length.stdev` | 14.1783 | tokens | 248 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 13.0, "p75": 31.0, "p90": 42.3} | tokens | 248 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 35, "16-20": 37, "21-25": 31, "26-30": 37, "31-40": 36, "41+": 28, "6-10": 27} | sentences | 248 |  |
| `sentence.length.cv` | 0.6011 | ratio | 248 |  |
| `paragraph.count` | 75 | paragraphs | 75 |  |
| `paragraph.sentence_count.mean` | 3.3067 | sentences/paragraph | 75 |  |
| `paragraph.word_count.mean` | 78 | tokens/paragraph | 75 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4533 | ratio | 75 |  |
| `dialogue.character_ratio` | 0.1791 | ratio | 75 |  |
| `lexical.token_count` | 5850 | tokens | 5850 |  |
| `lexical.type_count` | 1642 | types | 1642 |  |
| `lexical.type_token_ratio` | 0.2807 | ratio | 5850 |  |
| `lexical.mattr` | 0.8279 | ratio | 5850 |  |
| `lexical.mtld` | 105.0843 | tokens/factor | 5850 |  |
| `lexical.hapax_ratio` | 0.1856 | ratio | 5850 |  |
| `repetition.repeated_content_word_types` | 439 | types | 2800 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 32, "word": "harpooneer"}, {"count": 30, "word": "bed"}, {"count": 27, "word": "landlord"}, {"count": 27, "word": "one"}, {"count": 24, "word": "now"}, {"count": 19, "word": "room"}, {"count": 18, "word": "said"}, {"count": 18, "word": "thought"}, {"count": 17, "word": "little"}, {"count": 15, "word": "head"}, {"count": 15, "word": "like"}, {"count": 15, "word": "man"}, {"count": 15, "word": "upon"}, {"count": 14, "word": "good"}, {"count": 14, "word": "old"}, {"count": 13, "word": "night"}, {"count": 13, "word": "sleep"}, {"count": 12, "word": "light"}, {"count": 11, "word": "heads"}, {"count": 11, "word": "just"}] | word-count list | 2800 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 430 | ngram types | 5850 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "the landlord"}, {"count": 13, "n": 2, "ngram": "the room"}, {"count": 10, "n": 2, "ngram": "at last"}, {"count": 10, "n": 2, "ngram": "i thought"}, {"count": 10, "n": 2, "ngram": "sort of"}, {"count": 8, "n": 2, "ngram": "a little"}, {"count": 8, "n": 2, "ngram": "like a"}, {"count": 7, "n": 2, "ngram": "a good"}, {"count": 7, "n": 2, "ngram": "harpooneer is"}, {"count": 7, "n": 2, "ngram": "his head"}] | ngram-count list | 5850 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0439 | ratio | 2800 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.7495 | score | 5850 |  |
| `readability.flesch_kincaid_grade` | 10.1358 | grade | 5850 |  |
| `readability.coleman_liau_index` | 8.0091 | grade | 5850 |  |
| `readability.automated_readability_index` | 10.5289 | grade | 5850 |  |
| `readability.smog_index` | 11.4109 | grade | 246 |  |
| `syntax.clause_marker_rate` | 8.8547 | markers/100 tokens | 5850 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1966 | markers/100 tokens | 5850 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0847 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4274 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0927 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0605 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9798 | commas/sentence | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0598 | tokens/100 tokens | 5850 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 54 | sentences | 54 |  |
| `sentence.length.mean` | 30.7407 | tokens/sentence | 54 |  |
| `sentence.length.median` | 26 | tokens/sentence | 54 |  |
| `sentence.length.stdev` | 22.4847 | tokens | 54 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 14.25, "p75": 40.0, "p90": 61.4} | tokens | 54 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 5, "16-20": 8, "21-25": 3, "26-30": 6, "31-40": 9, "41+": 13, "6-10": 5} | sentences | 54 |  |
| `sentence.length.cv` | 0.7314 | ratio | 54 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 6.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 207.5 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0076 | ratio | 8 |  |
| `lexical.token_count` | 1660 | tokens | 1660 |  |
| `lexical.type_count` | 654 | types | 654 |  |
| `lexical.type_token_ratio` | 0.394 | ratio | 1660 |  |
| `lexical.mattr` | 0.8168 | ratio | 1660 |  |
| `lexical.mtld` | 95.7089 | tokens/factor | 1660 |  |
| `lexical.hapax_ratio` | 0.2777 | ratio | 1660 |  |
| `repetition.repeated_content_word_types` | 121 | types | 780 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "queequeg"}, {"count": 9, "word": "arm"}, {"count": 8, "word": "bed"}, {"count": 6, "word": "boots"}, {"count": 6, "word": "lay"}, {"count": 6, "word": "room"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "last"}, {"count": 5, "word": "little"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "though"}, {"count": 5, "word": "time"}, {"count": 4, "word": "counterpane"}, {"count": 4, "word": "felt"}, {"count": 4, "word": "great"}, {"count": 4, "word": "hat"}, {"count": 4, "word": "like"}, {"count": 4, "word": "made"}] | word-count list | 780 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1660 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "at last"}, {"count": 5, "n": 2, "ngram": "i lay"}, {"count": 4, "n": 2, "ngram": "the bed"}, {"count": 4, "n": 2, "ngram": "the counterpane"}, {"count": 3, "n": 3, "ngram": "i lay there"}, {"count": 3, "n": 2, "ngram": "his arm"}, {"count": 3, "n": 2, "ngram": "i felt"}, {"count": 3, "n": 2, "ngram": "lay there"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "the room"}] | ngram-count list | 1660 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0321 | ratio | 780 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.645 | score | 1660 |  |
| `readability.flesch_kincaid_grade` | 13.2743 | grade | 1660 |  |
| `readability.coleman_liau_index` | 8.7266 | grade | 1660 |  |
| `readability.automated_readability_index` | 14.3579 | grade | 1660 |  |
| `readability.smog_index` | 13.0239 | grade | 54 |  |
| `syntax.clause_marker_rate` | 9.9398 | markers/100 tokens | 1660 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6747 | markers/100 tokens | 1660 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0556 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5185 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0741 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7037 | commas/sentence | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.747 | tokens/100 tokens | 1660 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 28 | sentences | 28 |  |
| `sentence.length.mean` | 26.5 | tokens/sentence | 28 |  |
| `sentence.length.median` | 24 | tokens/sentence | 28 |  |
| `sentence.length.stdev` | 15.569 | tokens | 28 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 15.75, "p75": 32.5, "p90": 42.5} | tokens | 28 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 4, "21-25": 5, "26-30": 4, "31-40": 3, "41+": 5, "6-10": 3} | sentences | 28 |  |
| `sentence.length.cv` | 0.5875 | ratio | 28 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 2.8 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 74.2 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0029 | ratio | 10 |  |
| `lexical.token_count` | 742 | tokens | 742 |  |
| `lexical.type_count` | 378 | types | 378 |  |
| `lexical.type_token_ratio` | 0.5094 | ratio | 742 |  |
| `lexical.mattr` | 0.8381 | ratio | 742 |  |
| `lexical.mtld` | 134.0662 | tokens/factor | 742 |  |
| `lexical.hapax_ratio` | 0.3679 | ratio | 742 |  |
| `repetition.repeated_content_word_types` | 47 | types | 374 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "good"}, {"count": 5, "word": "breakfast"}, {"count": 5, "word": "man"}, {"count": 5, "word": "one"}, {"count": 4, "word": "like"}, {"count": 4, "word": "say"}, {"count": 4, "word": "table"}, {"count": 3, "word": "mates"}, {"count": 3, "word": "queequeg"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "thing"}, {"count": 3, "word": "though"}, {"count": 3, "word": "without"}, {"count": 2, "word": "among"}, {"count": 2, "word": "anything"}, {"count": 2, "word": "ashore"}, {"count": 2, "word": "bar-room"}, {"count": 2, "word": "beefsteaks"}, {"count": 2, "word": "cheek"}, {"count": 2, "word": "company"}] | word-count list | 374 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 742 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "a good"}, {"count": 3, "n": 2, "ngram": "and sea"}, {"count": 3, "n": 2, "ngram": "mates and"}, {"count": 3, "n": 2, "ngram": "the table"}, {"count": 2, "n": 2, "ngram": "be sure"}, {"count": 2, "n": 2, "ngram": "good thing"}, {"count": 2, "n": 2, "ngram": "let him"}, {"count": 2, "n": 2, "ngram": "like the"}, {"count": 2, "n": 2, "ngram": "that man"}, {"count": 2, "n": 2, "ngram": "the bar-room"}] | ngram-count list | 742 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0508 | ratio | 374 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.6504 | score | 742 |  |
| `readability.flesch_kincaid_grade` | 11.5226 | grade | 742 |  |
| `readability.coleman_liau_index` | 9.2815 | grade | 742 |  |
| `readability.automated_readability_index` | 12.8055 | grade | 742 |  |
| `readability.smog_index` | 11.6299 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 10.6469 | markers/100 tokens | 742 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4474 | markers/100 tokens | 742 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0357 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7857 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0357 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0714 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3929 | commas/sentence | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0216 | tokens/100 tokens | 742 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 42 | sentences | 42 |  |
| `sentence.length.mean` | 19.3571 | tokens/sentence | 42 |  |
| `sentence.length.median` | 18 | tokens/sentence | 42 |  |
| `sentence.length.stdev` | 9.8048 | tokens | 42 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 13.0, "p75": 23.75, "p90": 33.8} | tokens | 42 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 9, "16-20": 9, "21-25": 7, "26-30": 3, "31-40": 5, "41+": 2, "6-10": 4} | sentences | 42 |  |
| `sentence.length.cv` | 0.5065 | ratio | 42 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 4.2 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 81.3 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0 | ratio | 10 |  |
| `lexical.token_count` | 813 | tokens | 813 |  |
| `lexical.type_count` | 435 | types | 435 |  |
| `lexical.type_token_ratio` | 0.5351 | ratio | 813 |  |
| `lexical.mattr` | 0.8317 | ratio | 813 |  |
| `lexical.mtld` | 128.527 | tokens/factor | 813 |  |
| `lexical.hapax_ratio` | 0.4194 | ratio | 813 |  |
| `repetition.repeated_content_word_types` | 50 | types | 458 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "new"}, {"count": 9, "word": "bedford"}, {"count": 8, "word": "will"}, {"count": 5, "word": "green"}, {"count": 5, "word": "see"}, {"count": 5, "word": "town"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "like"}, {"count": 4, "word": "street"}, {"count": 4, "word": "streets"}, {"count": 3, "word": "bloom"}, {"count": 3, "word": "came"}, {"count": 3, "word": "country"}, {"count": 3, "word": "dandy"}, {"count": 3, "word": "first"}, {"count": 3, "word": "land"}, {"count": 3, "word": "many"}, {"count": 3, "word": "one"}, {"count": 3, "word": "straps"}, {"count": 2, "word": "art"}] | word-count list | 458 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 17 | ngram types | 813 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "new bedford"}, {"count": 3, "n": 3, "ngram": "in new bedford"}, {"count": 3, "n": 3, "ngram": "of new bedford"}, {"count": 3, "n": 2, "ngram": "in new"}, {"count": 3, "n": 2, "ngram": "of new"}, {"count": 3, "n": 2, "ngram": "the streets"}, {"count": 2, "n": 2, "ngram": "a country"}, {"count": 2, "n": 2, "ngram": "a land"}, {"count": 2, "n": 2, "ngram": "besides the"}, {"count": 2, "n": 2, "ngram": "in summer"}] | ngram-count list | 813 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0546 | ratio | 458 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.0045 | score | 813 |  |
| `readability.flesch_kincaid_grade` | 9.4198 | grade | 813 |  |
| `readability.coleman_liau_index` | 10.4435 | grade | 813 |  |
| `readability.automated_readability_index` | 10.4951 | grade | 813 |  |
| `readability.smog_index` | 11.3038 | grade | 42 |  |
| `syntax.clause_marker_rate` | 8.9791 | markers/100 tokens | 813 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.075 | markers/100 tokens | 813 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0714 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0476 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0476 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5238 | commas/sentence | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.861 | tokens/100 tokens | 813 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 22.0465 | tokens/sentence | 43 |  |
| `sentence.length.median` | 15 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 24.4568 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 27.5, "p90": 34.0} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 11, "16-20": 4, "21-25": 3, "26-30": 4, "31-40": 5, "41+": 4, "6-10": 8} | sentences | 43 |  |
| `sentence.length.cv` | 1.1093 | ratio | 43 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 3.3077 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 72.9231 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1538 | ratio | 13 |  |
| `dialogue.character_ratio` | 0 | ratio | 13 |  |
| `lexical.token_count` | 948 | tokens | 948 |  |
| `lexical.type_count` | 484 | types | 484 |  |
| `lexical.type_token_ratio` | 0.5105 | ratio | 948 |  |
| `lexical.mattr` | 0.8378 | ratio | 948 |  |
| `lexical.mtld` | 124.5313 | tokens/factor | 948 |  |
| `lexical.hapax_ratio` | 0.385 | ratio | 948 |  |
| `repetition.repeated_content_word_types` | 61 | types | 482 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "memory"}, {"count": 4, "word": "dead"}, {"count": 4, "word": "like"}, {"count": 4, "word": "methinks"}, {"count": 4, "word": "tablets"}, {"count": 4, "word": "will"}, {"count": 3, "word": "among"}, {"count": 3, "word": "boat"}, {"count": 3, "word": "body"}, {"count": 3, "word": "living"}, {"count": 3, "word": "marble"}, {"count": 3, "word": "near"}, {"count": 3, "word": "sacred"}, {"count": 3, "word": "silent"}, {"count": 3, "word": "stove"}, {"count": 3, "word": "upon"}, {"count": 3, "word": "whose"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "chapel"}, {"count": 2, "word": "congregation"}] | word-count list | 482 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 34 | ngram types | 948 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "sacred to the"}, {"count": 3, "n": 3, "ngram": "the memory of"}, {"count": 3, "n": 3, "ngram": "to the memory"}, {"count": 3, "n": 2, "ngram": "memory of"}, {"count": 3, "n": 2, "ngram": "sacred to"}, {"count": 3, "n": 2, "ngram": "the memory"}, {"count": 2, "n": 3, "ngram": "a stove boat"}, {"count": 2, "n": 3, "ngram": "erected to his"}, {"count": 2, "n": 3, "ngram": "his memory by"}, {"count": 2, "n": 3, "ngram": "is erected to"}] | ngram-count list | 948 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0436 | ratio | 482 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.3789 | score | 942 |  |
| `readability.flesch_kincaid_grade` | 11.1066 | grade | 942 |  |
| `readability.coleman_liau_index` | 9.4842 | grade | 942 |  |
| `readability.automated_readability_index` | 11.605 | grade | 942 |  |
| `readability.smog_index` | 12.7733 | grade | 40 |  |
| `syntax.clause_marker_rate` | 9.2827 | markers/100 tokens | 948 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3249 | markers/100 tokens | 948 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1628 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5581 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0233 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0698 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7674 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1603 | tokens/100 tokens | 948 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VIII.

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 29 | sentences | 29 |  |
| `sentence.length.mean` | 32.7241 | tokens/sentence | 29 |  |
| `sentence.length.median` | 30 | tokens/sentence | 29 |  |
| `sentence.length.stdev` | 15.4337 | tokens | 29 |  |
| `sentence.length.percentiles` | {"p10": 17.8, "p25": 20.0, "p75": 42.0, "p90": 51.2} | tokens | 29 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 6, "21-25": 2, "26-30": 5, "31-40": 5, "41+": 9, "6-10": 0} | sentences | 29 |  |
| `sentence.length.cv` | 0.4716 | ratio | 29 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 3.625 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 118.625 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.031 | ratio | 8 |  |
| `lexical.token_count` | 949 | tokens | 949 |  |
| `lexical.type_count` | 459 | types | 459 |  |
| `lexical.type_token_ratio` | 0.4837 | ratio | 949 |  |
| `lexical.mattr` | 0.8198 | ratio | 949 |  |
| `lexical.mtld` | 108.0091 | tokens/factor | 949 |  |
| `lexical.hapax_ratio` | 0.3699 | ratio | 949 |  |
| `repetition.repeated_content_word_types` | 59 | types | 496 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "pulpit"}, {"count": 7, "word": "father"}, {"count": 7, "word": "ladder"}, {"count": 7, "word": "mapple"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "seemed"}, {"count": 4, "word": "first"}, {"count": 4, "word": "hand"}, {"count": 4, "word": "old"}, {"count": 4, "word": "one"}, {"count": 4, "word": "time"}, {"count": 4, "word": "without"}, {"count": 3, "word": "certain"}, {"count": 3, "word": "chapel"}, {"count": 3, "word": "like"}, {"count": 3, "word": "little"}, {"count": 3, "word": "man"}, {"count": 3, "word": "must"}, {"count": 3, "word": "ship's"}, {"count": 3, "word": "side"}] | word-count list | 496 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 31 | ngram types | 949 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the pulpit"}, {"count": 7, "n": 2, "ngram": "father mapple"}, {"count": 3, "n": 2, "ngram": "a ship"}, {"count": 3, "n": 2, "ngram": "side ladder"}, {"count": 3, "n": 2, "ngram": "the ladder"}, {"count": 2, "n": 3, "ngram": "from thence it"}, {"count": 2, "n": 3, "ngram": "of father mapple"}, {"count": 2, "n": 3, "ngram": "of the pulpit"}, {"count": 2, "n": 3, "ngram": "reason for this"}, {"count": 2, "n": 3, "ngram": "the ladder and"}] | ngram-count list | 949 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0323 | ratio | 496 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.3692 | score | 949 |  |
| `readability.flesch_kincaid_grade` | 14.6424 | grade | 949 |  |
| `readability.coleman_liau_index` | 9.9073 | grade | 949 |  |
| `readability.automated_readability_index` | 16.2487 | grade | 949 |  |
| `readability.smog_index` | 14.2552 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 7.9031 | markers/100 tokens | 949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8451 | markers/100 tokens | 949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1034 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6897 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.069 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0345 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7931 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4752 | tokens/100 tokens | 949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IX.

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 155 | sentences | 155 |  |
| `sentence.length.mean` | 23.129 | tokens/sentence | 155 |  |
| `sentence.length.median` | 20 | tokens/sentence | 155 |  |
| `sentence.length.stdev` | 16.5485 | tokens | 155 |  |
| `sentence.length.percentiles` | {"p10": 6.4, "p25": 11.0, "p75": 30.0, "p90": 44.6} | tokens | 155 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 29, "16-20": 16, "21-25": 16, "26-30": 22, "31-40": 19, "41+": 19, "6-10": 19} | sentences | 155 |  |
| `sentence.length.cv` | 0.7155 | ratio | 155 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 5.5357 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 128.0357 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5714 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.2185 | ratio | 28 |  |
| `lexical.token_count` | 3585 | tokens | 3585 |  |
| `lexical.type_count` | 1187 | types | 1187 |  |
| `lexical.type_token_ratio` | 0.3311 | ratio | 3585 |  |
| `lexical.mattr` | 0.8038 | ratio | 3585 |  |
| `lexical.mtld` | 88.6359 | tokens/factor | 3585 |  |
| `lexical.hapax_ratio` | 0.2287 | ratio | 3585 |  |
| `repetition.repeated_content_word_types` | 270 | types | 1785 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 48, "word": "jonah"}, {"count": 33, "word": "god"}, {"count": 18, "word": "shipmates"}, {"count": 16, "word": "ship"}, {"count": 16, "word": "upon"}, {"count": 15, "word": "now"}, {"count": 14, "word": "sea"}, {"count": 13, "word": "still"}, {"count": 12, "word": "woe"}, {"count": 10, "word": "captain"}, {"count": 10, "word": "delight"}, {"count": 10, "word": "lesson"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "jonah's"}, {"count": 9, "word": "last"}, {"count": 9, "word": "one"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "like"}, {"count": 8, "word": "us"}, {"count": 7, "word": "lord"}] | word-count list | 1785 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 209 | ngram types | 3585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the sea"}, {"count": 8, "n": 2, "ngram": "the ship"}, {"count": 8, "n": 2, "ngram": "the whale"}, {"count": 8, "n": 2, "ngram": "woe to"}, {"count": 7, "n": 3, "ngram": "woe to him"}, {"count": 6, "n": 2, "ngram": "at last"}, {"count": 6, "n": 2, "ngram": "the captain"}, {"count": 6, "n": 2, "ngram": "the lord"}, {"count": 6, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 3, "ngram": "delight is to"}] | ngram-count list | 3585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.07 | ratio | 1785 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.5472 | score | 3585 |  |
| `readability.flesch_kincaid_grade` | 9.7983 | grade | 3585 |  |
| `readability.coleman_liau_index` | 8.1559 | grade | 3585 |  |
| `readability.automated_readability_index` | 10.4868 | grade | 3585 |  |
| `readability.smog_index` | 10.4607 | grade | 153 |  |
| `syntax.clause_marker_rate` | 10.7113 | markers/100 tokens | 3585 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4351 | markers/100 tokens | 3585 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0645 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4194 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0968 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1742 | ratio | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0129 | commas/sentence | 155 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.06 | tokens/100 tokens | 3585 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER X.

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 65 | sentences | 65 |  |
| `sentence.length.mean` | 24 | tokens/sentence | 65 |  |
| `sentence.length.median` | 19 | tokens/sentence | 65 |  |
| `sentence.length.stdev` | 15.6343 | tokens | 65 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 14.0, "p75": 30.0, "p90": 48.4} | tokens | 65 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 13, "16-20": 14, "21-25": 5, "26-30": 8, "31-40": 6, "41+": 10, "6-10": 5} | sentences | 65 |  |
| `sentence.length.cv` | 0.6514 | ratio | 65 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 5.9091 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 141.8182 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.0028 | ratio | 11 |  |
| `lexical.token_count` | 1560 | tokens | 1560 |  |
| `lexical.type_count` | 620 | types | 620 |  |
| `lexical.type_token_ratio` | 0.3974 | ratio | 1560 |  |
| `lexical.mattr` | 0.8338 | ratio | 1560 |  |
| `lexical.mtld` | 99.0189 | tokens/factor | 1560 |  |
| `lexical.hapax_ratio` | 0.2712 | ratio | 1560 |  |
| `repetition.repeated_content_word_types` | 118 | types | 733 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "man"}, {"count": 7, "word": "queequeg"}, {"count": 6, "word": "little"}, {"count": 6, "word": "never"}, {"count": 6, "word": "thought"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "soon"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "god"}, {"count": 4, "word": "head"}, {"count": 4, "word": "like"}, {"count": 4, "word": "looked"}, {"count": 4, "word": "made"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "one"}, {"count": 4, "word": "sat"}, {"count": 4, "word": "smoke"}, {"count": 4, "word": "strange"}, {"count": 4, "word": "though"}] | word-count list | 733 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 1560 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "i thought"}, {"count": 3, "n": 3, "ngram": "my fellow man"}, {"count": 3, "n": 3, "ngram": "the will of"}, {"count": 3, "n": 3, "ngram": "will of god"}, {"count": 3, "n": 2, "ngram": "a man"}, {"count": 3, "n": 2, "ngram": "fellow man"}, {"count": 3, "n": 2, "ngram": "he made"}, {"count": 3, "n": 2, "ngram": "he seemed"}, {"count": 3, "n": 2, "ngram": "is worship"}, {"count": 3, "n": 2, "ngram": "my fellow"}] | ngram-count list | 1560 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0409 | ratio | 733 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.4254 | score | 1560 |  |
| `readability.flesch_kincaid_grade` | 10.9329 | grade | 1560 |  |
| `readability.coleman_liau_index` | 8.9442 | grade | 1560 |  |
| `readability.automated_readability_index` | 11.3785 | grade | 1560 |  |
| `readability.smog_index` | 12.2033 | grade | 65 |  |
| `syntax.clause_marker_rate` | 9.1026 | markers/100 tokens | 1560 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5256 | markers/100 tokens | 1560 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0923 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0769 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0154 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6154 | commas/sentence | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7308 | tokens/100 tokens | 1560 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XI.

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 31.3913 | tokens/sentence | 23 |  |
| `sentence.length.median` | 31 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 17.3224 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 21.5, "p75": 39.5, "p90": 54.8} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 3, "31-40": 7, "41+": 6, "6-10": 0} | sentences | 23 |  |
| `sentence.length.cv` | 0.5518 | ratio | 23 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 4.6 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 144.4 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 722 | tokens | 722 |  |
| `lexical.type_count` | 348 | types | 348 |  |
| `lexical.type_token_ratio` | 0.482 | ratio | 722 |  |
| `lexical.mattr` | 0.8284 | ratio | 722 |  |
| `lexical.mtld` | 105.4525 | tokens/factor | 722 |  |
| `lexical.hapax_ratio` | 0.3518 | ratio | 722 |  |
| `repetition.repeated_content_word_types` | 39 | types | 327 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "bed"}, {"count": 5, "word": "felt"}, {"count": 5, "word": "now"}, {"count": 4, "word": "eyes"}, {"count": 4, "word": "queequeg"}, {"count": 4, "word": "though"}, {"count": 3, "word": "indeed"}, {"count": 3, "word": "like"}, {"count": 3, "word": "little"}, {"count": 3, "word": "nothing"}, {"count": 3, "word": "one"}, {"count": 3, "word": "time"}, {"count": 3, "word": "us"}, {"count": 3, "word": "whether"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "awake"}, {"count": 2, "word": "blanket"}, {"count": 2, "word": "cold"}, {"count": 2, "word": "comfortable"}, {"count": 2, "word": "darkness"}] | word-count list | 327 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 722 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "in bed"}, {"count": 3, "n": 2, "ngram": "my eyes"}, {"count": 2, "n": 3, "ngram": "in bed because"}, {"count": 2, "n": 3, "ngram": "in the bed"}, {"count": 2, "n": 3, "ngram": "the bed the"}, {"count": 2, "n": 2, "ngram": "a strong"}, {"count": 2, "n": 2, "ngram": "bed because"}, {"count": 2, "n": 2, "ngram": "bed the"}, {"count": 2, "n": 2, "ngram": "seeing that"}, {"count": 2, "n": 2, "ngram": "the bed"}] | ngram-count list | 722 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0275 | ratio | 327 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.7518 | score | 722 |  |
| `readability.flesch_kincaid_grade` | 13.421 | grade | 722 |  |
| `readability.coleman_liau_index` | 8.6583 | grade | 722 |  |
| `readability.automated_readability_index` | 14.6126 | grade | 722 |  |
| `readability.smog_index` | 12.9519 | grade | 23 | SMOG is unreliable with fewer than 30 sentences (found 23) |
| `syntax.clause_marker_rate` | 11.0803 | markers/100 tokens | 722 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1551 | markers/100 tokens | 722 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7826 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1739 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.662 | tokens/100 tokens | 722 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XII.

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 25.9118 | tokens/sentence | 34 |  |
| `sentence.length.median` | 24 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 15.4241 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 11.3, "p25": 15.0, "p75": 34.0, "p90": 45.6} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 8, "16-20": 4, "21-25": 5, "26-30": 4, "31-40": 7, "41+": 4, "6-10": 0} | sentences | 34 |  |
| `sentence.length.cv` | 0.5953 | ratio | 34 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.7778 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 97.8889 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 881 | tokens | 881 |  |
| `lexical.type_count` | 420 | types | 420 |  |
| `lexical.type_token_ratio` | 0.4767 | ratio | 881 |  |
| `lexical.mattr` | 0.8367 | ratio | 881 |  |
| `lexical.mtld` | 120.3314 | tokens/factor | 881 |  |
| `lexical.hapax_ratio` | 0.3439 | ratio | 881 |  |
| `repetition.repeated_content_word_types` | 56 | types | 431 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "queequeg"}, {"count": 5, "word": "ship"}, {"count": 4, "word": "among"}, {"count": 4, "word": "christians"}, {"count": 4, "word": "last"}, {"count": 4, "word": "might"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "though"}, {"count": 3, "word": "canoe"}, {"count": 3, "word": "desire"}, {"count": 3, "word": "father's"}, {"count": 3, "word": "island"}, {"count": 3, "word": "king"}, {"count": 3, "word": "like"}, {"count": 3, "word": "one"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "side"}, {"count": 3, "word": "soon"}, {"count": 3, "word": "still"}] | word-count list | 431 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 27 | ngram types | 881 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "desire to"}, {"count": 3, "n": 2, "ngram": "he might"}, {"count": 3, "n": 2, "ngram": "his canoe"}, {"count": 3, "n": 2, "ngram": "his father's"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "i asked him"}, {"count": 2, "n": 2, "ngram": "a high"}, {"count": 2, "n": 2, "ngram": "a king"}, {"count": 2, "n": 2, "ngram": "among the"}, {"count": 2, "n": 2, "ngram": "among these"}] | ngram-count list | 881 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0209 | ratio | 431 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.5568 | score | 881 |  |
| `readability.flesch_kincaid_grade` | 11.1106 | grade | 881 |  |
| `readability.coleman_liau_index` | 8.6734 | grade | 881 |  |
| `readability.automated_readability_index` | 12.0446 | grade | 881 |  |
| `readability.smog_index` | 12.0009 | grade | 34 |  |
| `syntax.clause_marker_rate` | 9.0806 | markers/100 tokens | 881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2917 | markers/100 tokens | 881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0588 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7059 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3824 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.681 | tokens/100 tokens | 881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIII.

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 66 | sentences | 66 |  |
| `sentence.length.mean` | 25.7121 | tokens/sentence | 66 |  |
| `sentence.length.median` | 23 | tokens/sentence | 66 |  |
| `sentence.length.stdev` | 18.3218 | tokens | 66 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 12.0, "p75": 34.75, "p90": 48.0} | tokens | 66 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 11, "16-20": 5, "21-25": 8, "26-30": 9, "31-40": 6, "41+": 14, "6-10": 6} | sentences | 66 |  |
| `sentence.length.cv` | 0.7126 | ratio | 66 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 4.125 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 106.0625 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0746 | ratio | 16 |  |
| `lexical.token_count` | 1697 | tokens | 1697 |  |
| `lexical.type_count` | 716 | types | 716 |  |
| `lexical.type_token_ratio` | 0.4219 | ratio | 1697 |  |
| `lexical.mattr` | 0.8219 | ratio | 1697 |  |
| `lexical.mtld` | 123.2528 | tokens/factor | 1697 |  |
| `lexical.hapax_ratio` | 0.2935 | ratio | 1697 |  |
| `repetition.repeated_content_word_types` | 141 | types | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "queequeg"}, {"count": 9, "word": "one"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "like"}, {"count": 7, "word": "now"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "said"}, {"count": 6, "word": "seemed"}, {"count": 6, "word": "side"}, {"count": 5, "word": "boom"}, {"count": 5, "word": "kill-e"}, {"count": 5, "word": "people"}, {"count": 5, "word": "though"}, {"count": 5, "word": "water"}, {"count": 4, "word": "barrow"}, {"count": 4, "word": "capting"}, {"count": 4, "word": "fellow"}, {"count": 4, "word": "hands"}, {"count": 4, "word": "harpoon"}, {"count": 4, "word": "high"}] | word-count list | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 72 | ngram types | 1697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "the captain"}, {"count": 4, "n": 2, "ngram": "the barrow"}, {"count": 4, "n": 2, "ngram": "the boom"}, {"count": 3, "n": 2, "ngram": "the people"}, {"count": 3, "n": 2, "ngram": "told me"}, {"count": 2, "n": 3, "ngram": "as well as"}, {"count": 2, "n": 3, "ngram": "ended only begins"}, {"count": 2, "n": 3, "ngram": "he told me"}, {"count": 2, "n": 3, "ngram": "his own harpoon"}] | ngram-count list | 1697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.058 | ratio | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.7916 | score | 1697 |  |
| `readability.flesch_kincaid_grade` | 11.1677 | grade | 1697 |  |
| `readability.coleman_liau_index` | 9.5244 | grade | 1697 |  |
| `readability.automated_readability_index` | 12.6336 | grade | 1697 |  |
| `readability.smog_index` | 10.8 | grade | 66 |  |
| `syntax.clause_marker_rate` | 9.3105 | markers/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7124 | markers/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1061 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6818 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0909 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0606 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4242 | commas/sentence | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1786 | tokens/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIV.

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 26 | sentences | 26 |  |
| `sentence.length.mean` | 29.0385 | tokens/sentence | 26 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 26 |  |
| `sentence.length.stdev` | 28.4814 | tokens | 26 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 15.25, "p75": 33.75, "p90": 50.5} | tokens | 26 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 1, "16-20": 5, "21-25": 4, "26-30": 3, "31-40": 1, "41+": 6, "6-10": 3} | sentences | 26 |  |
| `sentence.length.cv` | 0.9808 | ratio | 26 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 4.3333 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 125.8333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 755 | tokens | 755 |  |
| `lexical.type_count` | 397 | types | 397 |  |
| `lexical.type_token_ratio` | 0.5258 | ratio | 755 |  |
| `lexical.mattr` | 0.8273 | ratio | 755 |  |
| `lexical.mtld` | 120.3365 | tokens/factor | 755 |  |
| `lexical.hapax_ratio` | 0.4132 | ratio | 755 |  |
| `repetition.repeated_content_word_types` | 37 | types | 382 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "sea"}, {"count": 5, "word": "like"}, {"count": 5, "word": "nantucket"}, {"count": 4, "word": "ships"}, {"count": 4, "word": "world"}, {"count": 3, "word": "island"}, {"count": 3, "word": "land"}, {"count": 3, "word": "look"}, {"count": 3, "word": "prairie"}, {"count": 3, "word": "sand"}, {"count": 2, "word": "alone"}, {"count": 2, "word": "among"}, {"count": 2, "word": "beach"}, {"count": 2, "word": "canada"}, {"count": 2, "word": "carried"}, {"count": 2, "word": "flood"}, {"count": 2, "word": "found"}, {"count": 2, "word": "goes"}, {"count": 2, "word": "indian"}, {"count": 2, "word": "last"}] | word-count list | 382 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 14 | ngram types | 755 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the sea"}, {"count": 3, "n": 3, "ngram": "on the sea"}, {"count": 2, "n": 3, "ngram": "look at it"}, {"count": 2, "n": 3, "ngram": "out of sight"}, {"count": 2, "n": 3, "ngram": "the sea as"}, {"count": 2, "n": 2, "ngram": "at last"}, {"count": 2, "n": 2, "ngram": "he alone"}, {"count": 2, "n": 2, "ngram": "in nantucket"}, {"count": 2, "n": 2, "ngram": "look at"}, {"count": 2, "n": 2, "ngram": "of sight"}] | ngram-count list | 755 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0236 | ratio | 382 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.1027 | score | 755 |  |
| `readability.flesch_kincaid_grade` | 12.9271 | grade | 755 |  |
| `readability.coleman_liau_index` | 9.995 | grade | 755 |  |
| `readability.automated_readability_index` | 14.5681 | grade | 755 |  |
| `readability.smog_index` | 13.3974 | grade | 26 | SMOG is unreliable with fewer than 30 sentences (found 26) |
| `syntax.clause_marker_rate` | 9.5364 | markers/100 tokens | 755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2384 | markers/100 tokens | 755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1538 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8077 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1538 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2692 | commas/sentence | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3974 | tokens/100 tokens | 755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XV.

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 46 | sentences | 46 |  |
| `sentence.length.mean` | 25.7174 | tokens/sentence | 46 |  |
| `sentence.length.median` | 22 | tokens/sentence | 46 |  |
| `sentence.length.stdev` | 20.004 | tokens | 46 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 10.25, "p75": 35.0, "p90": 53.0} | tokens | 46 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 5, "16-20": 4, "21-25": 7, "26-30": 4, "31-40": 5, "41+": 9, "6-10": 7} | sentences | 46 |  |
| `sentence.length.cv` | 0.7778 | ratio | 46 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 2.7059 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 69.5882 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4118 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.1722 | ratio | 17 |  |
| `lexical.token_count` | 1183 | tokens | 1183 |  |
| `lexical.type_count` | 513 | types | 513 |  |
| `lexical.type_token_ratio` | 0.4336 | ratio | 1183 |  |
| `lexical.mattr` | 0.8281 | ratio | 1183 |  |
| `lexical.mtld` | 118.8622 | tokens/factor | 1183 |  |
| `lexical.hapax_ratio` | 0.3077 | ratio | 1183 |  |
| `repetition.repeated_content_word_types` | 89 | types | 612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "hussey"}, {"count": 10, "word": "us"}, {"count": 9, "word": "clam"}, {"count": 9, "word": "mrs"}, {"count": 9, "word": "queequeg"}, {"count": 7, "word": "chowder"}, {"count": 6, "word": "little"}, {"count": 6, "word": "pots"}, {"count": 6, "word": "said"}, {"count": 6, "word": "supper"}, {"count": 5, "word": "cod"}, {"count": 5, "word": "first"}, {"count": 5, "word": "harpoon"}, {"count": 5, "word": "one"}, {"count": 5, "word": "till"}, {"count": 5, "word": "try"}, {"count": 4, "word": "came"}, {"count": 4, "word": "hosea"}, {"count": 4, "word": "man"}, {"count": 4, "word": "old"}] | word-count list | 612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1183 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "mrs hussey"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "said i"}, {"count": 3, "n": 3, "ngram": "clam or cod"}, {"count": 3, "n": 3, "ngram": "the try pots"}, {"count": 3, "n": 2, "ngram": "a supper"}, {"count": 3, "n": 2, "ngram": "chowder for"}, {"count": 3, "n": 2, "ngram": "clam or"}, {"count": 3, "n": 2, "ngram": "his harpoon"}, {"count": 3, "n": 2, "ngram": "hosea hussey"}] | ngram-count list | 1183 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0784 | ratio | 612 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.9486 | score | 1183 |  |
| `readability.flesch_kincaid_grade` | 11.0077 | grade | 1183 |  |
| `readability.coleman_liau_index` | 8.5125 | grade | 1183 |  |
| `readability.automated_readability_index` | 11.8254 | grade | 1183 |  |
| `readability.smog_index` | 11.5099 | grade | 46 |  |
| `syntax.clause_marker_rate` | 9.9746 | markers/100 tokens | 1183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2967 | markers/100 tokens | 1183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1304 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7391 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2609 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0652 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1522 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9298 | tokens/100 tokens | 1183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVI.

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 233 | sentences | 233 |  |
| `sentence.length.mean` | 23.5021 | tokens/sentence | 233 |  |
| `sentence.length.median` | 17 | tokens/sentence | 233 |  |
| `sentence.length.stdev` | 20.9363 | tokens | 233 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 31.0, "p90": 48.8} | tokens | 233 |  |
| `sentence.length.histogram` | {"0-5": 29, "11-15": 38, "16-20": 28, "21-25": 25, "26-30": 15, "31-40": 26, "41+": 33, "6-10": 39} | sentences | 233 |  |
| `sentence.length.cv` | 0.8908 | ratio | 233 |  |
| `paragraph.count` | 83 | paragraphs | 83 |  |
| `paragraph.sentence_count.mean` | 2.8072 | sentences/paragraph | 83 |  |
| `paragraph.word_count.mean` | 65.9759 | tokens/paragraph | 83 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6386 | ratio | 83 |  |
| `dialogue.character_ratio` | 0.2994 | ratio | 83 |  |
| `lexical.token_count` | 5476 | tokens | 5476 |  |
| `lexical.type_count` | 1535 | types | 1535 |  |
| `lexical.type_token_ratio` | 0.2803 | ratio | 5476 |  |
| `lexical.mattr` | 0.8177 | ratio | 5476 |  |
| `lexical.mtld` | 97.0979 | tokens/factor | 5476 |  |
| `lexical.hapax_ratio` | 0.1852 | ratio | 5476 |  |
| `repetition.repeated_content_word_types` | 410 | types | 2794 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 49, "word": "captain"}, {"count": 42, "word": "bildad"}, {"count": 38, "word": "peleg"}, {"count": 32, "word": "ye"}, {"count": 30, "word": "thou"}, {"count": 28, "word": "old"}, {"count": 26, "word": "man"}, {"count": 23, "word": "one"}, {"count": 22, "word": "now"}, {"count": 22, "word": "said"}, {"count": 20, "word": "like"}, {"count": 19, "word": "ship"}, {"count": 17, "word": "ahab"}, {"count": 17, "word": "see"}, {"count": 17, "word": "well"}, {"count": 16, "word": "know"}, {"count": 16, "word": "lay"}, {"count": 15, "word": "little"}, {"count": 14, "word": "good"}, {"count": 14, "word": "never"}] | word-count list | 2794 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 404 | ngram types | 5476 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "captain peleg"}, {"count": 12, "n": 2, "ngram": "a little"}, {"count": 12, "n": 2, "ngram": "captain ahab"}, {"count": 11, "n": 2, "ngram": "the pequod"}, {"count": 10, "n": 2, "ngram": "young man"}, {"count": 8, "n": 2, "ngram": "captain bildad"}, {"count": 8, "n": 2, "ngram": "i thought"}, {"count": 8, "n": 2, "ngram": "the captain"}, {"count": 7, "n": 3, "ngram": "seven hundred and"}, {"count": 7, "n": 2, "ngram": "hundred and"}] | ngram-count list | 5476 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0934 | ratio | 2794 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.3799 | score | 5476 |  |
| `readability.flesch_kincaid_grade` | 10.6386 | grade | 5476 |  |
| `readability.coleman_liau_index` | 8.4429 | grade | 5476 |  |
| `readability.automated_readability_index` | 10.9369 | grade | 5476 |  |
| `readability.smog_index` | 11.7624 | grade | 229 |  |
| `syntax.clause_marker_rate` | 10.0438 | markers/100 tokens | 5476 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1271 | markers/100 tokens | 5476 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0944 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4549 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1502 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0815 | ratio | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3176 | commas/sentence | 233 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4609 | tokens/100 tokens | 5476 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVII.

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 101 | sentences | 101 |  |
| `sentence.length.mean` | 22.5644 | tokens/sentence | 101 |  |
| `sentence.length.median` | 18 | tokens/sentence | 101 |  |
| `sentence.length.stdev` | 19.2263 | tokens | 101 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 33.0, "p90": 47.0} | tokens | 101 |  |
| `sentence.length.histogram` | {"0-5": 16, "11-15": 11, "16-20": 14, "21-25": 10, "26-30": 5, "31-40": 15, "41+": 13, "6-10": 17} | sentences | 101 |  |
| `sentence.length.cv` | 0.8521 | ratio | 101 |  |
| `paragraph.count` | 31 | paragraphs | 31 |  |
| `paragraph.sentence_count.mean` | 3.2581 | sentences/paragraph | 31 |  |
| `paragraph.word_count.mean` | 73.5161 | tokens/paragraph | 31 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3871 | ratio | 31 |  |
| `dialogue.character_ratio` | 0.1592 | ratio | 31 |  |
| `lexical.token_count` | 2279 | tokens | 2279 |  |
| `lexical.type_count` | 812 | types | 812 |  |
| `lexical.type_token_ratio` | 0.3563 | ratio | 2279 |  |
| `lexical.mattr` | 0.8273 | ratio | 2279 |  |
| `lexical.mtld` | 114.6911 | tokens/factor | 2279 |  |
| `lexical.hapax_ratio` | 0.2418 | ratio | 2279 |  |
| `repetition.repeated_content_word_types` | 164 | types | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "queequeg"}, {"count": 12, "word": "one"}, {"count": 12, "word": "said"}, {"count": 10, "word": "ramadan"}, {"count": 9, "word": "thought"}, {"count": 8, "word": "door"}, {"count": 8, "word": "open"}, {"count": 7, "word": "must"}, {"count": 7, "word": "time"}, {"count": 6, "word": "get"}, {"count": 6, "word": "great"}, {"count": 6, "word": "just"}, {"count": 6, "word": "landlady"}, {"count": 5, "word": "bed"}, {"count": 5, "word": "matter"}, {"count": 5, "word": "now"}, {"count": 5, "word": "room"}, {"count": 5, "word": "towards"}, {"count": 5, "word": "upon"}, {"count": 5, "word": "way"}] | word-count list | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 122 | ngram types | 2279 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the door"}, {"count": 7, "n": 2, "ngram": "said i"}, {"count": 6, "n": 2, "ngram": "his ramadan"}, {"count": 6, "n": 2, "ngram": "the landlady"}, {"count": 5, "n": 3, "ngram": "queequeg said i"}, {"count": 5, "n": 2, "ngram": "a great"}, {"count": 5, "n": 2, "ngram": "queequeg said"}, {"count": 5, "n": 2, "ngram": "the matter"}, {"count": 4, "n": 3, "ngram": "matter with you"}, {"count": 4, "n": 3, "ngram": "the matter with"}] | ngram-count list | 2279 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0455 | ratio | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.3266 | score | 2279 |  |
| `readability.flesch_kincaid_grade` | 9.8927 | grade | 2279 |  |
| `readability.coleman_liau_index` | 8.191 | grade | 2279 |  |
| `readability.automated_readability_index` | 10.1203 | grade | 2279 |  |
| `readability.smog_index` | 11.2679 | grade | 101 |  |
| `syntax.clause_marker_rate` | 10.5748 | markers/100 tokens | 2279 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6858 | markers/100 tokens | 2279 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0594 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4554 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1287 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.198 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9703 | commas/sentence | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3602 | tokens/100 tokens | 2279 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVIII.

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 63 | sentences | 63 |  |
| `sentence.length.mean` | 21.4444 | tokens/sentence | 63 |  |
| `sentence.length.median` | 18 | tokens/sentence | 63 |  |
| `sentence.length.stdev` | 18.7556 | tokens | 63 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 9.0, "p75": 25.0, "p90": 40.8} | tokens | 63 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 9, "16-20": 7, "21-25": 13, "26-30": 5, "31-40": 3, "41+": 7, "6-10": 13} | sentences | 63 |  |
| `sentence.length.cv` | 0.8746 | ratio | 63 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 2.25 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 48.25 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6071 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.5752 | ratio | 28 |  |
| `lexical.token_count` | 1351 | tokens | 1351 |  |
| `lexical.type_count` | 550 | types | 550 |  |
| `lexical.type_token_ratio` | 0.4071 | ratio | 1351 |  |
| `lexical.mattr` | 0.8384 | ratio | 1351 |  |
| `lexical.mtld` | 124.1794 | tokens/factor | 1351 |  |
| `lexical.hapax_ratio` | 0.2657 | ratio | 1351 |  |
| `repetition.repeated_content_word_types` | 124 | types | 740 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "said"}, {"count": 13, "word": "peleg"}, {"count": 12, "word": "thou"}, {"count": 11, "word": "queequeg"}, {"count": 10, "word": "bildad"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "quohog"}, {"count": 6, "word": "church"}, {"count": 6, "word": "cried"}, {"count": 6, "word": "hands"}, {"count": 6, "word": "now"}, {"count": 5, "word": "deacon"}, {"count": 5, "word": "death"}, {"count": 5, "word": "mean"}, {"count": 5, "word": "never"}, {"count": 5, "word": "say"}, {"count": 5, "word": "us"}, {"count": 5, "word": "young"}, {"count": 4, "word": "come"}, {"count": 4, "word": "every"}] | word-count list | 740 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 94 | ngram types | 1351 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "i say"}, {"count": 4, "n": 2, "ngram": "said i"}, {"count": 3, "n": 3, "ngram": "and the judgment"}, {"count": 3, "n": 3, "ngram": "death and the"}, {"count": 3, "n": 3, "ngram": "first congregational church"}, {"count": 3, "n": 3, "ngram": "the judgment then"}, {"count": 3, "n": 2, "ngram": "captain peleg"}, {"count": 3, "n": 2, "ngram": "congregational church"}, {"count": 3, "n": 2, "ngram": "cried peleg"}, {"count": 3, "n": 2, "ngram": "deacon deuteronomy"}] | ngram-count list | 1351 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0919 | ratio | 740 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.9422 | score | 1351 |  |
| `readability.flesch_kincaid_grade` | 9.4243 | grade | 1351 |  |
| `readability.coleman_liau_index` | 8.6859 | grade | 1351 |  |
| `readability.automated_readability_index` | 10.328 | grade | 1351 |  |
| `readability.smog_index` | 10.333 | grade | 61 |  |
| `syntax.clause_marker_rate` | 7.9941 | markers/100 tokens | 1351 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8127 | markers/100 tokens | 1351 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0794 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.254 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1587 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5079 | commas/sentence | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0363 | tokens/100 tokens | 1351 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIX.

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 71 | sentences | 71 |  |
| `sentence.length.mean` | 17.0423 | tokens/sentence | 71 |  |
| `sentence.length.median` | 13 | tokens/sentence | 71 |  |
| `sentence.length.stdev` | 14.0226 | tokens | 71 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 7.0, "p75": 23.5, "p90": 35.0} | tokens | 71 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 12, "16-20": 3, "21-25": 9, "26-30": 6, "31-40": 8, "41+": 3, "6-10": 17} | sentences | 71 |  |
| `sentence.length.cv` | 0.8228 | ratio | 71 |  |
| `paragraph.count` | 36 | paragraphs | 36 |  |
| `paragraph.sentence_count.mean` | 1.9722 | sentences/paragraph | 36 |  |
| `paragraph.word_count.mean` | 33.6111 | tokens/paragraph | 36 |  |
| `paragraph.dialogue_tagged_ratio` | 0.8611 | ratio | 36 |  |
| `dialogue.character_ratio` | 0.5719 | ratio | 36 |  |
| `lexical.token_count` | 1210 | tokens | 1210 |  |
| `lexical.type_count` | 422 | types | 422 |  |
| `lexical.type_token_ratio` | 0.3488 | ratio | 1210 |  |
| `lexical.mattr` | 0.8086 | ratio | 1210 |  |
| `lexical.mtld` | 88.2839 | tokens/factor | 1210 |  |
| `lexical.hapax_ratio` | 0.2041 | ratio | 1210 |  |
| `repetition.repeated_content_word_types` | 99 | types | 567 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "ye"}, {"count": 16, "word": "said"}, {"count": 11, "word": "us"}, {"count": 8, "word": "captain"}, {"count": 7, "word": "morning"}, {"count": 7, "word": "nothing"}, {"count": 7, "word": "pequod"}, {"count": 7, "word": "tell"}, {"count": 6, "word": "know"}, {"count": 6, "word": "ship"}, {"count": 6, "word": "stranger"}, {"count": 5, "word": "ahab"}, {"count": 5, "word": "elijah"}, {"count": 5, "word": "hav'n't"}, {"count": 5, "word": "leg"}, {"count": 5, "word": "queequeg"}, {"count": 4, "word": "em"}, {"count": 4, "word": "heard"}, {"count": 4, "word": "left"}, {"count": 4, "word": "look"}] | word-count list | 567 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 86 | ngram types | 1210 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "said i"}, {"count": 6, "n": 2, "ngram": "the pequod"}, {"count": 5, "n": 2, "ngram": "captain ahab"}, {"count": 5, "n": 2, "ngram": "have ye"}, {"count": 5, "n": 2, "ngram": "nothing about"}, {"count": 4, "n": 2, "ngram": "all right"}, {"count": 4, "n": 2, "ngram": "the stranger"}, {"count": 3, "n": 3, "ngram": "morning to ye"}, {"count": 3, "n": 3, "ngram": "nothing about that"}, {"count": 3, "n": 3, "ngram": "to ye shipmates"}] | ngram-count list | 1210 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1076 | ratio | 567 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.5832 | score | 1210 |  |
| `readability.flesch_kincaid_grade` | 6.8718 | grade | 1210 |  |
| `readability.coleman_liau_index` | 6.4644 | grade | 1210 |  |
| `readability.automated_readability_index` | 6.4188 | grade | 1210 |  |
| `readability.smog_index` | 9.198 | grade | 70 |  |
| `syntax.clause_marker_rate` | 10.5785 | markers/100 tokens | 1210 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6281 | markers/100 tokens | 1210 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0704 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6197 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2817 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1127 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7746 | commas/sentence | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6612 | tokens/100 tokens | 1210 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XX.

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 31 | sentences | 31 |  |
| `sentence.length.mean` | 29.7097 | tokens/sentence | 31 |  |
| `sentence.length.median` | 29 | tokens/sentence | 31 |  |
| `sentence.length.stdev` | 16.5631 | tokens | 31 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 16.5, "p75": 37.5, "p90": 51.0} | tokens | 31 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 3, "21-25": 4, "26-30": 6, "31-40": 5, "41+": 7, "6-10": 3} | sentences | 31 |  |
| `sentence.length.cv` | 0.5575 | ratio | 31 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.4444 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 102.3333 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 921 | tokens | 921 |  |
| `lexical.type_count` | 412 | types | 412 |  |
| `lexical.type_token_ratio` | 0.4473 | ratio | 921 |  |
| `lexical.mattr` | 0.809 | ratio | 921 |  |
| `lexical.mtld` | 88.0703 | tokens/factor | 921 |  |
| `lexical.hapax_ratio` | 0.3094 | ratio | 921 |  |
| `repetition.repeated_content_word_types` | 65 | types | 449 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "board"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "bildad"}, {"count": 5, "word": "captain"}, {"count": 5, "word": "day"}, {"count": 5, "word": "long"}, {"count": 5, "word": "spare"}, {"count": 5, "word": "time"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "charity"}, {"count": 4, "word": "every"}, {"count": 4, "word": "peleg"}, {"count": 4, "word": "pequod"}, {"count": 4, "word": "things"}, {"count": 4, "word": "voyage"}, {"count": 4, "word": "whaling"}, {"count": 3, "word": "articles"}, {"count": 3, "word": "better"}, {"count": 3, "word": "last"}, {"count": 3, "word": "nothing"}] | word-count list | 449 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 921 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "on board"}, {"count": 4, "n": 2, "ngram": "the pequod"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "queequeg and i"}, {"count": 3, "n": 2, "ngram": "queequeg and"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "come on board"}, {"count": 2, "n": 3, "ngram": "coming on board"}, {"count": 2, "n": 3, "ngram": "fetching and carrying"}, {"count": 2, "n": 3, "ngram": "no telling how"}] | ngram-count list | 921 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0557 | ratio | 449 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.4184 | score | 921 |  |
| `readability.flesch_kincaid_grade` | 13.0498 | grade | 921 |  |
| `readability.coleman_liau_index` | 9.2519 | grade | 921 |  |
| `readability.automated_readability_index` | 14.29 | grade | 921 |  |
| `readability.smog_index` | 12.863 | grade | 31 |  |
| `syntax.clause_marker_rate` | 12.595 | markers/100 tokens | 921 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2345 | markers/100 tokens | 921 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2581 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6774 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8065 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.76 | tokens/100 tokens | 921 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXI.

Section ID: `s024`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 74 | sentences | 74 |  |
| `sentence.length.mean` | 14.4865 | tokens/sentence | 74 |  |
| `sentence.length.median` | 11.5 | tokens/sentence | 74 |  |
| `sentence.length.stdev` | 13.0324 | tokens | 74 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 18.75, "p90": 30.7} | tokens | 74 |  |
| `sentence.length.histogram` | {"0-5": 21, "11-15": 10, "16-20": 10, "21-25": 4, "26-30": 6, "31-40": 4, "41+": 4, "6-10": 15} | sentences | 74 |  |
| `sentence.length.cv` | 0.8996 | ratio | 74 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 1.8974 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 27.4872 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7179 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.3229 | ratio | 39 |  |
| `lexical.token_count` | 1072 | tokens | 1072 |  |
| `lexical.type_count` | 482 | types | 482 |  |
| `lexical.type_token_ratio` | 0.4496 | ratio | 1072 |  |
| `lexical.mattr` | 0.8408 | ratio | 1072 |  |
| `lexical.mtld` | 110.0768 | tokens/factor | 1072 |  |
| `lexical.hapax_ratio` | 0.3181 | ratio | 1072 |  |
| `repetition.repeated_content_word_types` | 76 | types | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "queequeg"}, {"count": 16, "word": "said"}, {"count": 13, "word": "ye"}, {"count": 10, "word": "going"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "elijah"}, {"count": 5, "word": "face"}, {"count": 5, "word": "now"}, {"count": 5, "word": "see"}, {"count": 5, "word": "us"}, {"count": 4, "word": "aboard"}, {"count": 4, "word": "last"}, {"count": 4, "word": "morning"}, {"count": 4, "word": "sleeper"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "board"}, {"count": 3, "word": "came"}, {"count": 3, "word": "captain"}, {"count": 3, "word": "come"}, {"count": 3, "word": "dim"}] | word-count list | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 1072 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "said i"}, {"count": 4, "n": 2, "ngram": "the sleeper"}, {"count": 4, "n": 2, "ngram": "to ye"}, {"count": 3, "n": 3, "ngram": "morning to ye"}, {"count": 3, "n": 2, "ngram": "be ye"}, {"count": 3, "n": 2, "ngram": "come on"}, {"count": 3, "n": 2, "ngram": "going aboard"}, {"count": 3, "n": 2, "ngram": "going to"}, {"count": 3, "n": 2, "ngram": "morning to"}, {"count": 3, "n": 2, "ngram": "never mind"}] | ngram-count list | 1072 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1067 | ratio | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.373 | score | 1072 |  |
| `readability.flesch_kincaid_grade` | 7.003 | grade | 1072 |  |
| `readability.coleman_liau_index` | 7.8711 | grade | 1072 |  |
| `readability.automated_readability_index` | 6.568 | grade | 1072 |  |
| `readability.smog_index` | 9.7256 | grade | 72 |  |
| `syntax.clause_marker_rate` | 7.556 | markers/100 tokens | 1072 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2649 | markers/100 tokens | 1072 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0676 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6757 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2432 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1757 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6892 | commas/sentence | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7724 | tokens/100 tokens | 1072 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXII.

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 72 | sentences | 72 |  |
| `sentence.length.mean` | 22.7639 | tokens/sentence | 72 |  |
| `sentence.length.median` | 15 | tokens/sentence | 72 |  |
| `sentence.length.stdev` | 26.8212 | tokens | 72 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 26.75, "p90": 43.0} | tokens | 72 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 14, "16-20": 8, "21-25": 7, "26-30": 4, "31-40": 5, "41+": 10, "6-10": 13} | sentences | 72 |  |
| `sentence.length.cv` | 1.1782 | ratio | 72 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 3.1304 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 71.2609 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3913 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.2582 | ratio | 23 |  |
| `lexical.token_count` | 1639 | tokens | 1639 |  |
| `lexical.type_count` | 663 | types | 663 |  |
| `lexical.type_token_ratio` | 0.4045 | ratio | 1639 |  |
| `lexical.mattr` | 0.8144 | ratio | 1639 |  |
| `lexical.mtld` | 112.958 | tokens/factor | 1639 |  |
| `lexical.hapax_ratio` | 0.2733 | ratio | 1639 |  |
| `repetition.repeated_content_word_types` | 138 | types | 882 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "bildad"}, {"count": 17, "word": "ye"}, {"count": 14, "word": "captain"}, {"count": 14, "word": "peleg"}, {"count": 10, "word": "spring"}, {"count": 9, "word": "now"}, {"count": 9, "word": "ship"}, {"count": 8, "word": "mr"}, {"count": 8, "word": "old"}, {"count": 7, "word": "starbuck"}, {"count": 6, "word": "come"}, {"count": 6, "word": "good"}, {"count": 6, "word": "last"}, {"count": 6, "word": "looked"}, {"count": 6, "word": "say"}, {"count": 5, "word": "anchor"}, {"count": 5, "word": "cabin"}, {"count": 5, "word": "pilot"}, {"count": 4, "word": "ahab"}, {"count": 4, "word": "almost"}] | word-count list | 882 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 104 | ngram types | 1639 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "captain peleg"}, {"count": 5, "n": 2, "ngram": "the ship"}, {"count": 4, "n": 3, "ngram": "luck to ye"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "captain bildad"}, {"count": 4, "n": 2, "ngram": "luck to"}, {"count": 4, "n": 2, "ngram": "mr starbuck"}, {"count": 4, "n": 2, "ngram": "the anchor"}, {"count": 4, "n": 2, "ngram": "the cabin"}] | ngram-count list | 1639 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0771 | ratio | 882 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.0903 | score | 1639 |  |
| `readability.flesch_kincaid_grade` | 10.0816 | grade | 1639 |  |
| `readability.coleman_liau_index` | 8.447 | grade | 1639 |  |
| `readability.automated_readability_index` | 10.8673 | grade | 1639 |  |
| `readability.smog_index` | 10.5042 | grade | 69 |  |
| `syntax.clause_marker_rate` | 9.0299 | markers/100 tokens | 1639 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1117 | markers/100 tokens | 1639 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7222 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0417 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2361 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5833 | commas/sentence | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0372 | tokens/100 tokens | 1639 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIII.

Section ID: `s026`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 20.2778 | tokens/sentence | 18 |  |
| `sentence.length.median` | 19.5 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 14.023 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.75, "p75": 30.75, "p90": 37.7} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 2, "31-40": 3, "41+": 2, "6-10": 4} | sentences | 18 |  |
| `sentence.length.cv` | 0.6915 | ratio | 18 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3.6 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 73 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 365 | tokens | 365 |  |
| `lexical.type_count` | 227 | types | 227 |  |
| `lexical.type_token_ratio` | 0.6219 | ratio | 365 |  |
| `lexical.mattr` | 0.8436 | ratio | 365 |  |
| `lexical.mtld` | 142.177 | tokens/factor | 365 |  |
| `lexical.hapax_ratio` | 0.4904 | ratio | 365 |  |
| `repetition.repeated_content_word_types` | 18 | types | 203 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "bulkington"}, {"count": 5, "word": "land"}, {"count": 4, "word": "port"}, {"count": 3, "word": "shore"}, {"count": 2, "word": "deep"}, {"count": 2, "word": "fain"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "landlessness"}, {"count": 2, "word": "lee"}, {"count": 2, "word": "one"}, {"count": 2, "word": "safety"}, {"count": 2, "word": "see"}, {"count": 2, "word": "take"}, {"count": 2, "word": "thy"}, {"count": 2, "word": "truth"}, {"count": 2, "word": "upon"}, {"count": 2, "word": "winds"}, {"count": 2, "word": "ye"}] | word-count list | 203 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 365 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the port"}, {"count": 2, "n": 3, "ngram": "the port is"}, {"count": 2, "n": 2, "ngram": "port is"}, {"count": 2, "n": 2, "ngram": "take heart"}, {"count": 2, "n": 2, "ngram": "the land"}, {"count": 2, "n": 2, "ngram": "the lee"}, {"count": 2, "n": 2, "ngram": "upon the"}] | ngram-count list | 365 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0394 | ratio | 203 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.7007 | score | 365 |  |
| `readability.flesch_kincaid_grade` | 9.9698 | grade | 365 |  |
| `readability.coleman_liau_index` | 10.4488 | grade | 365 |  |
| `readability.automated_readability_index` | 10.904 | grade | 365 |  |
| `readability.smog_index` | 12.8389 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 9.589 | markers/100 tokens | 365 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4795 | markers/100 tokens | 365 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1111 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8333 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4444 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6438 | tokens/100 tokens | 365 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIV.

Section ID: `s027`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 67 | sentences | 67 |  |
| `sentence.length.mean` | 24.791 | tokens/sentence | 67 |  |
| `sentence.length.median` | 20 | tokens/sentence | 67 |  |
| `sentence.length.stdev` | 19.378 | tokens | 67 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 11.0, "p75": 38.0, "p90": 50.2} | tokens | 67 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 12, "16-20": 8, "21-25": 6, "26-30": 2, "31-40": 10, "41+": 13, "6-10": 7} | sentences | 67 |  |
| `sentence.length.cv` | 0.7817 | ratio | 67 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 2.7917 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 69.2083 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0015 | ratio | 24 |  |
| `lexical.token_count` | 1661 | tokens | 1661 |  |
| `lexical.type_count` | 700 | types | 700 |  |
| `lexical.type_token_ratio` | 0.4214 | ratio | 1661 |  |
| `lexical.mattr` | 0.805 | ratio | 1661 |  |
| `lexical.mtld` | 98.6854 | tokens/factor | 1661 |  |
| `lexical.hapax_ratio` | 0.307 | ratio | 1661 |  |
| `repetition.repeated_content_word_types` | 115 | types | 826 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "whaling"}, {"count": 10, "word": "whale-ship"}, {"count": 10, "word": "world"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "first"}, {"count": 7, "word": "one"}, {"count": 7, "word": "whalemen"}, {"count": 6, "word": "business"}, {"count": 6, "word": "many"}, {"count": 6, "word": "way"}, {"count": 5, "word": "will"}, {"count": 4, "word": "famous"}, {"count": 4, "word": "great"}, {"count": 4, "word": "man"}, {"count": 4, "word": "mighty"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "say"}, {"count": 4, "word": "true"}, {"count": 4, "word": "upon"}] | word-count list | 826 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 83 | ngram types | 1661 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale-ship"}, {"count": 7, "n": 2, "ngram": "the world"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 4, "n": 3, "ngram": "business of whaling"}, {"count": 4, "n": 2, "ngram": "business of"}, {"count": 4, "n": 2, "ngram": "no famous"}, {"count": 4, "n": 2, "ngram": "of whaling"}, {"count": 4, "n": 2, "ngram": "the first"}, {"count": 3, "n": 3, "ngram": "upon the whole"}, {"count": 3, "n": 2, "ngram": "honor and"}] | ngram-count list | 1661 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0654 | ratio | 826 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.8236 | score | 1644 |  |
| `readability.flesch_kincaid_grade` | 13.5353 | grade | 1644 |  |
| `readability.coleman_liau_index` | 10.6813 | grade | 1644 |  |
| `readability.automated_readability_index` | 14.3474 | grade | 1644 |  |
| `readability.smog_index` | 15.044 | grade | 60 |  |
| `syntax.clause_marker_rate` | 10.1746 | markers/100 tokens | 1661 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.696 | markers/100 tokens | 1661 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1343 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5224 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1791 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.194 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0299 | commas/sentence | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6255 | tokens/100 tokens | 1661 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXV.

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 15 | sentences | 15 |  |
| `sentence.length.mean` | 18.7333 | tokens/sentence | 15 |  |
| `sentence.length.median` | 19 | tokens/sentence | 15 |  |
| `sentence.length.stdev` | 8.1606 | tokens | 15 |  |
| `sentence.length.percentiles` | {"p10": 9.6, "p25": 15.5, "p75": 21.0, "p90": 29.2} | tokens | 15 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 5, "21-25": 3, "26-30": 2, "31-40": 1, "41+": 0, "6-10": 1} | sentences | 15 |  |
| `sentence.length.cv` | 0.4356 | ratio | 15 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 56.2 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 281 | tokens | 281 |  |
| `lexical.type_count` | 165 | types | 165 |  |
| `lexical.type_token_ratio` | 0.5872 | ratio | 281 |  |
| `lexical.mattr` | 0.8147 | ratio | 281 |  |
| `lexical.mtld` | 88.3889 | tokens/factor | 281 |  |
| `lexical.hapax_ratio` | 0.4199 | ratio | 281 |  |
| `repetition.repeated_content_word_types` | 17 | types | 140 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "oil"}, {"count": 3, "word": "coronation"}, {"count": 3, "word": "state"}, {"count": 2, "word": "advocate"}, {"count": 2, "word": "anoint"}, {"count": 2, "word": "certain"}, {"count": 2, "word": "dignity"}, {"count": 2, "word": "even"}, {"count": 2, "word": "facts"}, {"count": 2, "word": "head"}, {"count": 2, "word": "kings"}, {"count": 2, "word": "man"}, {"count": 2, "word": "might"}, {"count": 2, "word": "much"}, {"count": 2, "word": "process"}, {"count": 2, "word": "queens"}, {"count": 2, "word": "well"}] | word-count list | 140 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8 | ngram types | 281 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "oil nor"}, {"count": 2, "n": 3, "ngram": "kings and queens"}, {"count": 2, "n": 2, "ngram": "an advocate"}, {"count": 2, "n": 2, "ngram": "and queens"}, {"count": 2, "n": 2, "ngram": "dignity of"}, {"count": 2, "n": 2, "ngram": "kings and"}, {"count": 2, "n": 2, "ngram": "of state"}, {"count": 2, "n": 2, "ngram": "they anoint"}] | ngram-count list | 281 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0929 | ratio | 140 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.9637 | score | 281 |  |
| `readability.flesch_kincaid_grade` | 9.689 | grade | 281 |  |
| `readability.coleman_liau_index` | 9.1532 | grade | 281 |  |
| `readability.automated_readability_index` | 9.1903 | grade | 281 |  |
| `readability.smog_index` | 12.3406 | grade | 15 | SMOG is unreliable with fewer than 30 sentences (found 15) |
| `syntax.clause_marker_rate` | 12.4555 | markers/100 tokens | 281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.4057 | markers/100 tokens | 281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1333 | commas/sentence | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.9146 | tokens/100 tokens | 281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVI.

Section ID: `s029`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 41 | sentences | 41 |  |
| `sentence.length.mean` | 29.7317 | tokens/sentence | 41 |  |
| `sentence.length.median` | 25 | tokens/sentence | 41 |  |
| `sentence.length.stdev` | 20.8444 | tokens | 41 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 17.0, "p75": 37.0, "p90": 65.0} | tokens | 41 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 2, "16-20": 4, "21-25": 7, "26-30": 6, "31-40": 4, "41+": 10, "6-10": 5} | sentences | 41 |  |
| `sentence.length.cv` | 0.7011 | ratio | 41 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 5.8571 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 174.1429 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.0233 | ratio | 7 |  |
| `lexical.token_count` | 1219 | tokens | 1219 |  |
| `lexical.type_count` | 570 | types | 570 |  |
| `lexical.type_token_ratio` | 0.4676 | ratio | 1219 |  |
| `lexical.mattr` | 0.8393 | ratio | 1219 |  |
| `lexical.mtld` | 123.8241 | tokens/factor | 1219 |  |
| `lexical.hapax_ratio` | 0.356 | ratio | 1219 |  |
| `repetition.repeated_content_word_types` | 69 | types | 611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "man"}, {"count": 8, "word": "starbuck"}, {"count": 7, "word": "seemed"}, {"count": 6, "word": "like"}, {"count": 6, "word": "thou"}, {"count": 5, "word": "courage"}, {"count": 5, "word": "didst"}, {"count": 5, "word": "men"}, {"count": 5, "word": "shall"}, {"count": 4, "word": "dignity"}, {"count": 4, "word": "god"}, {"count": 4, "word": "well"}, {"count": 3, "word": "arm"}, {"count": 3, "word": "bear"}, {"count": 3, "word": "endure"}, {"count": 3, "word": "great"}, {"count": 3, "word": "life"}, {"count": 3, "word": "long"}, {"count": 3, "word": "may"}, {"count": 3, "word": "nature"}] | word-count list | 611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 31 | ngram types | 1219 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "who didst"}, {"count": 3, "n": 3, "ngram": "bear me out"}, {"count": 3, "n": 2, "ngram": "a man"}, {"count": 3, "n": 2, "ngram": "at times"}, {"count": 3, "n": 2, "ngram": "bear me"}, {"count": 3, "n": 2, "ngram": "courage was"}, {"count": 3, "n": 2, "ngram": "i shall"}, {"count": 3, "n": 2, "ngram": "thou who"}, {"count": 3, "n": 2, "ngram": "to endure"}, {"count": 2, "n": 3, "ngram": "if i shall"}] | ngram-count list | 1219 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0606 | ratio | 611 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.0002 | score | 1219 |  |
| `readability.flesch_kincaid_grade` | 13.6715 | grade | 1219 |  |
| `readability.coleman_liau_index` | 10.1154 | grade | 1219 |  |
| `readability.automated_readability_index` | 14.9921 | grade | 1219 |  |
| `readability.smog_index` | 14.5546 | grade | 41 |  |
| `syntax.clause_marker_rate` | 11.5669 | markers/100 tokens | 1219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9221 | markers/100 tokens | 1219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0732 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7317 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0488 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1707 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.9756 | commas/sentence | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4766 | tokens/100 tokens | 1219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVII.

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 56 | sentences | 56 |  |
| `sentence.length.mean` | 29.8214 | tokens/sentence | 56 |  |
| `sentence.length.median` | 25 | tokens/sentence | 56 |  |
| `sentence.length.stdev` | 20.4347 | tokens | 56 |  |
| `sentence.length.percentiles` | {"p10": 9.5, "p25": 15.0, "p75": 42.25, "p90": 58.5} | tokens | 56 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 10, "16-20": 6, "21-25": 6, "26-30": 6, "31-40": 4, "41+": 17, "6-10": 3} | sentences | 56 |  |
| `sentence.length.cv` | 0.6852 | ratio | 56 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 5.6 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 167 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0 | ratio | 10 |  |
| `lexical.token_count` | 1670 | tokens | 1670 |  |
| `lexical.type_count` | 732 | types | 732 |  |
| `lexical.type_token_ratio` | 0.4383 | ratio | 1670 |  |
| `lexical.mattr` | 0.8133 | ratio | 1670 |  |
| `lexical.mtld` | 98.0337 | tokens/factor | 1670 |  |
| `lexical.hapax_ratio` | 0.3305 | ratio | 1670 |  |
| `repetition.repeated_content_word_types` | 111 | types | 838 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "one"}, {"count": 6, "word": "like"}, {"count": 6, "word": "little"}, {"count": 6, "word": "long"}, {"count": 6, "word": "many"}, {"count": 6, "word": "stubb"}, {"count": 5, "word": "american"}, {"count": 5, "word": "fishery"}, {"count": 5, "word": "men"}, {"count": 4, "word": "called"}, {"count": 4, "word": "daggoo"}, {"count": 4, "word": "flask"}, {"count": 4, "word": "great"}, {"count": 4, "word": "harpooneers"}, {"count": 4, "word": "mate"}, {"count": 4, "word": "native"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "pequod's"}, {"count": 4, "word": "pipe"}] | word-count list | 838 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1670 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the american"}, {"count": 4, "n": 2, "ngram": "the great"}, {"count": 3, "n": 3, "ngram": "a sort of"}, {"count": 3, "n": 2, "ngram": "a sort"}, {"count": 3, "n": 2, "ngram": "his pipe"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "sort of"}, {"count": 3, "n": 2, "ngram": "the pequod"}, {"count": 3, "n": 2, "ngram": "the pequod's"}, {"count": 2, "n": 3, "ngram": "a native of"}] | ngram-count list | 1670 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0358 | ratio | 838 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.5274 | score | 1670 |  |
| `readability.flesch_kincaid_grade` | 13.6202 | grade | 1670 |  |
| `readability.coleman_liau_index` | 9.8329 | grade | 1670 |  |
| `readability.automated_readability_index` | 14.8083 | grade | 1670 |  |
| `readability.smog_index` | 14.2181 | grade | 56 |  |
| `syntax.clause_marker_rate` | 8.8623 | markers/100 tokens | 1670 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1317 | markers/100 tokens | 1670 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0893 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7321 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0714 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6071 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.497 | tokens/100 tokens | 1670 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVIII.

Section ID: `s031`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 32.5581 | tokens/sentence | 43 |  |
| `sentence.length.median` | 30 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 16.4689 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 22.0, "p75": 44.0, "p90": 54.0} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 4, "21-25": 4, "26-30": 9, "31-40": 7, "41+": 13, "6-10": 3} | sentences | 43 |  |
| `sentence.length.cv` | 0.5058 | ratio | 43 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 5.375 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 175 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0175 | ratio | 8 |  |
| `lexical.token_count` | 1400 | tokens | 1400 |  |
| `lexical.type_count` | 612 | types | 612 |  |
| `lexical.type_token_ratio` | 0.4371 | ratio | 1400 |  |
| `lexical.mattr` | 0.8474 | ratio | 1400 |  |
| `lexical.mtld` | 138.9361 | tokens/factor | 1400 |  |
| `lexical.hapax_ratio` | 0.3157 | ratio | 1400 |  |
| `repetition.repeated_content_word_types` | 101 | types | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "ahab"}, {"count": 9, "word": "upon"}, {"count": 7, "word": "old"}, {"count": 7, "word": "one"}, {"count": 7, "word": "seemed"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "captain"}, {"count": 5, "word": "deck"}, {"count": 5, "word": "every"}, {"count": 5, "word": "little"}, {"count": 5, "word": "now"}, {"count": 4, "word": "away"}, {"count": 4, "word": "came"}, {"count": 4, "word": "ere"}, {"count": 4, "word": "less"}, {"count": 4, "word": "made"}, {"count": 4, "word": "man"}, {"count": 4, "word": "mates"}, {"count": 4, "word": "sea"}, {"count": 4, "word": "still"}] | word-count list | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 38 | ngram types | 1400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the ship"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "the mates"}, {"count": 3, "n": 2, "ngram": "a little"}, {"count": 3, "n": 2, "ngram": "ahab stood"}, {"count": 3, "n": 2, "ngram": "came to"}, {"count": 3, "n": 2, "ngram": "the crew"}, {"count": 3, "n": 2, "ngram": "the deck"}, {"count": 2, "n": 3, "ngram": "captain ahab stood"}, {"count": 2, "n": 3, "ngram": "in the air"}] | ngram-count list | 1400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0293 | ratio | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.2901 | score | 1400 |  |
| `readability.flesch_kincaid_grade` | 15.1701 | grade | 1400 |  |
| `readability.coleman_liau_index` | 10.3221 | grade | 1400 |  |
| `readability.automated_readability_index` | 16.5016 | grade | 1400 |  |
| `readability.smog_index` | 14.9785 | grade | 43 |  |
| `syntax.clause_marker_rate` | 10.7143 | markers/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8571 | markers/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1395 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6512 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.1628 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.7143 | tokens/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIX.

Section ID: `s032`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 53 | sentences | 53 |  |
| `sentence.length.mean` | 22.6038 | tokens/sentence | 53 |  |
| `sentence.length.median` | 19 | tokens/sentence | 53 |  |
| `sentence.length.stdev` | 18.6733 | tokens | 53 |  |
| `sentence.length.percentiles` | {"p10": 5.2, "p25": 12.0, "p75": 27.0, "p90": 38.8} | tokens | 53 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 8, "16-20": 11, "21-25": 8, "26-30": 4, "31-40": 5, "41+": 5, "6-10": 6} | sentences | 53 |  |
| `sentence.length.cv` | 0.8261 | ratio | 53 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 4.8182 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 108.9091 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4545 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.4747 | ratio | 11 |  |
| `lexical.token_count` | 1198 | tokens | 1198 |  |
| `lexical.type_count` | 529 | types | 529 |  |
| `lexical.type_token_ratio` | 0.4416 | ratio | 1198 |  |
| `lexical.mattr` | 0.8372 | ratio | 1198 |  |
| `lexical.mtld` | 124.0829 | tokens/factor | 1198 |  |
| `lexical.hapax_ratio` | 0.3155 | ratio | 1198 |  |
| `repetition.repeated_content_word_types` | 76 | types | 577 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "old"}, {"count": 10, "word": "stubb"}, {"count": 8, "word": "like"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "man"}, {"count": 7, "word": "queer"}, {"count": 6, "word": "now"}, {"count": 4, "word": "goes"}, {"count": 4, "word": "know"}, {"count": 4, "word": "said"}, {"count": 4, "word": "sir"}, {"count": 4, "word": "sort"}, {"count": 4, "word": "well"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "called"}, {"count": 3, "word": "clear"}, {"count": 3, "word": "days"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "dog"}, {"count": 3, "word": "go"}] | word-count list | 577 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 34 | ngram types | 1198 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "old man"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "the old"}, {"count": 3, "n": 3, "ngram": "a sort of"}, {"count": 3, "n": 2, "ngram": "a sort"}, {"count": 3, "n": 2, "ngram": "here goes"}, {"count": 2, "n": 3, "ngram": "a donkey and"}, {"count": 2, "n": 3, "ngram": "old man stubb"}, {"count": 2, "n": 3, "ngram": "so here goes"}, {"count": 2, "n": 3, "ngram": "ten times a"}] | ngram-count list | 1198 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0451 | ratio | 577 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.0678 | score | 1198 |  |
| `readability.flesch_kincaid_grade` | 9.2412 | grade | 1198 |  |
| `readability.coleman_liau_index` | 7.721 | grade | 1198 |  |
| `readability.automated_readability_index` | 9.7616 | grade | 1198 |  |
| `readability.smog_index` | 10.6965 | grade | 53 |  |
| `syntax.clause_marker_rate` | 10.4341 | markers/100 tokens | 1198 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5075 | markers/100 tokens | 1198 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0943 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7358 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1887 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1509 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3585 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.419 | tokens/100 tokens | 1198 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXX.

Section ID: `s033`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 16 | sentences | 16 |  |
| `sentence.length.mean` | 18.125 | tokens/sentence | 16 |  |
| `sentence.length.median` | 19.5 | tokens/sentence | 16 |  |
| `sentence.length.stdev` | 10.9252 | tokens | 16 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 8.75, "p75": 22.5, "p90": 32.0} | tokens | 16 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 2, "16-20": 2, "21-25": 5, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 3} | sentences | 16 |  |
| `sentence.length.cv` | 0.6028 | ratio | 16 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3.2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 58 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0.3408 | ratio | 5 |  |
| `lexical.token_count` | 290 | tokens | 290 |  |
| `lexical.type_count` | 180 | types | 180 |  |
| `lexical.type_token_ratio` | 0.6207 | ratio | 290 |  |
| `lexical.mattr` | 0.8124 | ratio | 290 |  |
| `lexical.mtld` | 98.6894 | tokens/factor | 290 |  |
| `lexical.hapax_ratio` | 0.4793 | ratio | 290 |  |
| `repetition.repeated_content_word_types` | 10 | types | 145 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "pipe"}, {"count": 4, "word": "ahab"}, {"count": 2, "word": "among"}, {"count": 2, "word": "like"}, {"count": 2, "word": "mild"}, {"count": 2, "word": "sea"}, {"count": 2, "word": "smoking"}, {"count": 2, "word": "stool"}, {"count": 2, "word": "white"}, {"count": 2, "word": "windward"}] | word-count list | 145 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 290 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "mild white"}, {"count": 2, "n": 2, "ngram": "the pipe"}, {"count": 2, "n": 2, "ngram": "the sea"}, {"count": 2, "n": 2, "ngram": "to windward"}] | ngram-count list | 290 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0552 | ratio | 145 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.2724 | score | 290 |  |
| `readability.flesch_kincaid_grade` | 7.9817 | grade | 290 |  |
| `readability.coleman_liau_index` | 7.811 | grade | 290 |  |
| `readability.automated_readability_index` | 8.376 | grade | 290 |  |
| `readability.smog_index` | 9.5586 | grade | 15 | SMOG is unreliable with fewer than 30 sentences (found 15) |
| `syntax.clause_marker_rate` | 8.6207 | markers/100 tokens | 290 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7931 | markers/100 tokens | 290 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0625 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8125 | commas/sentence | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0345 | tokens/100 tokens | 290 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXI.

Section ID: `s034`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 63 | sentences | 63 |  |
| `sentence.length.mean` | 13.619 | tokens/sentence | 63 |  |
| `sentence.length.median` | 9 | tokens/sentence | 63 |  |
| `sentence.length.stdev` | 11.3059 | tokens | 63 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 17.5, "p90": 28.2} | tokens | 63 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 10, "16-20": 5, "21-25": 6, "26-30": 1, "31-40": 3, "41+": 3, "6-10": 21} | sentences | 63 |  |
| `sentence.length.cv` | 0.8302 | ratio | 63 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 9 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 122.5714 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7143 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.9891 | ratio | 7 |  |
| `lexical.token_count` | 858 | tokens | 858 |  |
| `lexical.type_count` | 314 | types | 314 |  |
| `lexical.type_token_ratio` | 0.366 | ratio | 858 |  |
| `lexical.mattr` | 0.79 | ratio | 858 |  |
| `lexical.mtld` | 79.3798 | tokens/factor | 858 |  |
| `lexical.hapax_ratio` | 0.2191 | ratio | 858 |  |
| `repetition.repeated_content_word_types` | 66 | types | 400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "flask"}, {"count": 10, "word": "says"}, {"count": 10, "word": "stubb"}, {"count": 9, "word": "man"}, {"count": 9, "word": "wise"}, {"count": 8, "word": "kicked"}, {"count": 8, "word": "leg"}, {"count": 7, "word": "kick"}, {"count": 7, "word": "old"}, {"count": 7, "word": "ye"}, {"count": 6, "word": "ahab"}, {"count": 5, "word": "insult"}, {"count": 5, "word": "now"}, {"count": 5, "word": "pyramid"}, {"count": 4, "word": "know"}, {"count": 4, "word": "look"}, {"count": 4, "word": "sort"}, {"count": 4, "word": "think"}, {"count": 4, "word": "thinks"}, {"count": 4, "word": "well"}] | word-count list | 400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 60 | ngram types | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "wise stubb"}, {"count": 5, "n": 2, "ngram": "says i"}, {"count": 4, "n": 2, "ngram": "says he"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "thinks i"}, {"count": 3, "n": 3, "ngram": "a sort of"}, {"count": 3, "n": 2, "ngram": "a sort"}, {"count": 3, "n": 2, "ngram": "ivory leg"}, {"count": 3, "n": 2, "ngram": "kicked by"}, {"count": 2, "n": 3, "ngram": "a blow from"}] | ngram-count list | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1225 | ratio | 400 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 87.2124 | score | 858 |  |
| `readability.flesch_kincaid_grade` | 4.4783 | grade | 858 |  |
| `readability.coleman_liau_index` | 4.4912 | grade | 858 |  |
| `readability.automated_readability_index` | 3.3741 | grade | 858 |  |
| `readability.smog_index` | 7.3871 | grade | 63 |  |
| `syntax.clause_marker_rate` | 7.1096 | markers/100 tokens | 858 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4965 | markers/100 tokens | 858 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0635 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6825 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2698 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1905 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.746 | commas/sentence | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1166 | tokens/100 tokens | 858 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXII.

Section ID: `s035`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 248 | sentences | 248 |  |
| `sentence.length.mean` | 20.7379 | tokens/sentence | 248 |  |
| `sentence.length.median` | 18 | tokens/sentence | 248 |  |
| `sentence.length.stdev` | 14.6097 | tokens | 248 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 28.0, "p90": 36.3} | tokens | 248 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 35, "16-20": 44, "21-25": 36, "26-30": 23, "31-40": 24, "41+": 21, "6-10": 43} | sentences | 248 |  |
| `sentence.length.cv` | 0.7045 | ratio | 248 |  |
| `paragraph.count` | 48 | paragraphs | 48 |  |
| `paragraph.sentence_count.mean` | 5.1667 | sentences/paragraph | 48 |  |
| `paragraph.word_count.mean` | 107.1458 | tokens/paragraph | 48 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0625 | ratio | 48 |  |
| `dialogue.character_ratio` | 0.0357 | ratio | 48 |  |
| `lexical.token_count` | 5143 | tokens | 5143 |  |
| `lexical.type_count` | 1509 | types | 1509 |  |
| `lexical.type_token_ratio` | 0.2934 | ratio | 5143 |  |
| `lexical.mattr` | 0.8093 | ratio | 5143 |  |
| `lexical.mtld` | 84.0383 | tokens/factor | 5143 |  |
| `lexical.hapax_ratio` | 0.1948 | ratio | 5143 |  |
| `repetition.repeated_content_word_types` | 411 | types | 2643 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 99, "word": "whale"}, {"count": 41, "word": "whales"}, {"count": 21, "word": "fish"}, {"count": 20, "word": "book"}, {"count": 17, "word": "great"}, {"count": 17, "word": "porpoise"}, {"count": 16, "word": "sperm"}, {"count": 16, "word": "upon"}, {"count": 14, "word": "among"}, {"count": 14, "word": "chapter"}, {"count": 14, "word": "folio"}, {"count": 14, "word": "ii"}, {"count": 14, "word": "one"}, {"count": 13, "word": "back"}, {"count": 13, "word": "greenland"}, {"count": 13, "word": "known"}, {"count": 13, "word": "may"}, {"count": 12, "word": "octavo"}, {"count": 12, "word": "though"}, {"count": 12, "word": "will"}] | word-count list | 2643 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 387 | ngram types | 5143 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "whale the"}, {"count": 16, "n": 2, "ngram": "sperm whale"}, {"count": 15, "n": 2, "ngram": "the whale"}, {"count": 13, "n": 2, "ngram": "the greenland"}, {"count": 11, "n": 2, "ngram": "the great"}, {"count": 10, "n": 3, "ngram": "the greenland whale"}, {"count": 10, "n": 2, "ngram": "greenland whale"}, {"count": 10, "n": 2, "ngram": "the whales"}, {"count": 9, "n": 3, "ngram": "the sperm whale"}, {"count": 9, "n": 2, "ngram": "right whale"}] | ngram-count list | 5143 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0704 | ratio | 2643 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.8097 | score | 5135 |  |
| `readability.flesch_kincaid_grade` | 10.8427 | grade | 5135 |  |
| `readability.coleman_liau_index` | 9.8232 | grade | 5135 |  |
| `readability.automated_readability_index` | 10.7439 | grade | 5135 |  |
| `readability.smog_index` | 12.819 | grade | 244 |  |
| `syntax.clause_marker_rate` | 8.3414 | markers/100 tokens | 5143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3249 | markers/100 tokens | 5143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1613 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.375 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0242 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0242 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.621 | commas/sentence | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6916 | tokens/100 tokens | 5143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIII.

Section ID: `s036`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 41.9565 | tokens/sentence | 23 |  |
| `sentence.length.median` | 33 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 27.937 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 20.0, "p25": 26.0, "p75": 48.5, "p90": 86.2} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 2, "21-25": 2, "26-30": 4, "31-40": 5, "41+": 8, "6-10": 0} | sentences | 23 |  |
| `sentence.length.cv` | 0.6659 | ratio | 23 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 2.875 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 120.625 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0 | ratio | 8 |  |
| `lexical.token_count` | 965 | tokens | 965 |  |
| `lexical.type_count` | 468 | types | 468 |  |
| `lexical.type_token_ratio` | 0.485 | ratio | 965 |  |
| `lexical.mattr` | 0.8298 | ratio | 965 |  |
| `lexical.mtld` | 105.0642 | tokens/factor | 965 |  |
| `lexical.hapax_ratio` | 0.3492 | ratio | 965 |  |
| `repetition.repeated_content_word_types` | 72 | types | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "though"}, {"count": 5, "word": "captain"}, {"count": 4, "word": "ever"}, {"count": 4, "word": "harpooneer"}, {"count": 4, "word": "men"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "upon"}, {"count": 4, "word": "will"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "captain's"}, {"count": 3, "word": "fishery"}, {"count": 3, "word": "forms"}, {"count": 3, "word": "good"}, {"count": 3, "word": "grand"}, {"count": 3, "word": "man"}, {"count": 3, "word": "officer"}, {"count": 3, "word": "quarter-deck"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "specksnyder"}] | word-count list | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 30 | ngram types | 965 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "and though"}, {"count": 3, "n": 2, "ngram": "the captain's"}, {"count": 3, "n": 2, "ngram": "the specksnyder"}, {"count": 2, "n": 3, "ngram": "forms and usages"}, {"count": 2, "n": 3, "ngram": "lodged in the"}, {"count": 2, "n": 3, "ngram": "of the sea"}, {"count": 2, "n": 3, "ngram": "the command of"}, {"count": 2, "n": 2, "ngram": "a place"}, {"count": 2, "n": 2, "ngram": "a whaling"}, {"count": 2, "n": 2, "ngram": "and usages"}] | ngram-count list | 965 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0262 | ratio | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 27.2234 | score | 965 |  |
| `readability.flesch_kincaid_grade` | 19.8854 | grade | 965 |  |
| `readability.coleman_liau_index` | 12.0171 | grade | 965 |  |
| `readability.automated_readability_index` | 22.3954 | grade | 965 |  |
| `readability.smog_index` | 18.9769 | grade | 23 | SMOG is unreliable with fewer than 30 sentences (found 23) |
| `syntax.clause_marker_rate` | 10.6736 | markers/100 tokens | 965 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7668 | markers/100 tokens | 965 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3478 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7826 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0435 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.8696 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5544 | tokens/100 tokens | 965 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIV.

Section ID: `s037`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 79 | sentences | 79 |  |
| `sentence.length.mean` | 27.7468 | tokens/sentence | 79 |  |
| `sentence.length.median` | 24 | tokens/sentence | 79 |  |
| `sentence.length.stdev` | 19.1347 | tokens | 79 |  |
| `sentence.length.percentiles` | {"p10": 8.6, "p25": 15.0, "p75": 39.0, "p90": 56.2} | tokens | 79 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 13, "16-20": 12, "21-25": 7, "26-30": 9, "31-40": 13, "41+": 16, "6-10": 1} | sentences | 79 |  |
| `sentence.length.cv` | 0.6896 | ratio | 79 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 6.5833 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 182.6667 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.0054 | ratio | 12 |  |
| `lexical.token_count` | 2192 | tokens | 2192 |  |
| `lexical.type_count` | 880 | types | 880 |  |
| `lexical.type_token_ratio` | 0.4015 | ratio | 2192 |  |
| `lexical.mattr` | 0.8265 | ratio | 2192 |  |
| `lexical.mtld` | 103.6743 | tokens/factor | 2192 |  |
| `lexical.hapax_ratio` | 0.3016 | ratio | 2192 |  |
| `repetition.repeated_content_word_types` | 138 | types | 1078 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "flask"}, {"count": 13, "word": "ahab"}, {"count": 12, "word": "cabin"}, {"count": 8, "word": "dinner"}, {"count": 7, "word": "little"}, {"count": 6, "word": "harpooneers"}, {"count": 6, "word": "table"}, {"count": 5, "word": "dough-boy"}, {"count": 5, "word": "head"}, {"count": 5, "word": "like"}, {"count": 5, "word": "lived"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "stubb"}, {"count": 5, "word": "tashtego"}, {"count": 5, "word": "three"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "air"}, {"count": 4, "word": "beef"}] | word-count list | 1078 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 66 | ngram types | 2192 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the cabin"}, {"count": 4, "n": 2, "ngram": "the deck"}, {"count": 4, "n": 2, "ngram": "the first"}, {"count": 4, "n": 2, "ngram": "the harpooneers"}, {"count": 3, "n": 2, "ngram": "ahab and"}, {"count": 3, "n": 2, "ngram": "and yet"}, {"count": 3, "n": 2, "ngram": "dinner mr"}, {"count": 3, "n": 2, "ngram": "so much"}, {"count": 3, "n": 2, "ngram": "the last"}, {"count": 3, "n": 2, "ngram": "to say"}] | ngram-count list | 2192 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0343 | ratio | 1078 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.4246 | score | 2192 |  |
| `readability.flesch_kincaid_grade` | 12.9797 | grade | 2192 |  |
| `readability.coleman_liau_index` | 10.1378 | grade | 2192 |  |
| `readability.automated_readability_index` | 14.0746 | grade | 2192 |  |
| `readability.smog_index` | 13.5525 | grade | 79 |  |
| `syntax.clause_marker_rate` | 9.854 | markers/100 tokens | 2192 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0602 | markers/100 tokens | 2192 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1139 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5696 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0253 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0886 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7975 | commas/sentence | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5055 | tokens/100 tokens | 2192 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXV.

Section ID: `s038`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 64 | sentences | 64 |  |
| `sentence.length.mean` | 39.6719 | tokens/sentence | 64 |  |
| `sentence.length.median` | 32 | tokens/sentence | 64 |  |
| `sentence.length.stdev` | 29.5984 | tokens | 64 |  |
| `sentence.length.percentiles` | {"p10": 9.6, "p25": 20.0, "p75": 53.0, "p90": 78.7} | tokens | 64 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 7, "21-25": 6, "26-30": 8, "31-40": 10, "41+": 23, "6-10": 4} | sentences | 64 |  |
| `sentence.length.cv` | 0.7461 | ratio | 64 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 4.5714 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 181.3571 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.0403 | ratio | 14 |  |
| `lexical.token_count` | 2539 | tokens | 2539 |  |
| `lexical.type_count` | 1028 | types | 1028 |  |
| `lexical.type_token_ratio` | 0.4049 | ratio | 2539 |  |
| `lexical.mattr` | 0.8302 | ratio | 2539 |  |
| `lexical.mtld` | 117.6195 | tokens/factor | 2539 |  |
| `lexical.hapax_ratio` | 0.2911 | ratio | 2539 |  |
| `repetition.repeated_content_word_types` | 200 | types | 1308 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "one"}, {"count": 11, "word": "mast-head"}, {"count": 11, "word": "upon"}, {"count": 9, "word": "sea"}, {"count": 8, "word": "captain"}, {"count": 7, "word": "mast-heads"}, {"count": 7, "word": "though"}, {"count": 6, "word": "even"}, {"count": 6, "word": "may"}, {"count": 6, "word": "now"}, {"count": 6, "word": "ship"}, {"count": 6, "word": "sleet"}, {"count": 6, "word": "three"}, {"count": 6, "word": "weather"}, {"count": 6, "word": "whale"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "crow's-nest"}, {"count": 5, "word": "every"}, {"count": 5, "word": "last"}, {"count": 5, "word": "life"}] | word-count list | 1308 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 117 | ngram types | 2539 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 2, "ngram": "captain sleet"}, {"count": 5, "n": 2, "ngram": "the mast-head"}, {"count": 4, "n": 2, "ngram": "mast-heads are"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "of the sea"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "mast-head in"}, {"count": 3, "n": 2, "ngram": "must be"}, {"count": 3, "n": 2, "ngram": "one of"}] | ngram-count list | 2539 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0329 | ratio | 1308 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.7123 | score | 2539 |  |
| `readability.flesch_kincaid_grade` | 17.8718 | grade | 2539 |  |
| `readability.coleman_liau_index` | 10.5612 | grade | 2539 |  |
| `readability.automated_readability_index` | 20.425 | grade | 2539 |  |
| `readability.smog_index` | 15.8626 | grade | 63 |  |
| `syntax.clause_marker_rate` | 9.3344 | markers/100 tokens | 2539 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8204 | markers/100 tokens | 2539 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2656 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5781 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0156 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0469 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.4062 | commas/sentence | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.536 | tokens/100 tokens | 2539 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVI.

Section ID: `s039`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 168 | sentences | 168 |  |
| `sentence.length.mean` | 16.6429 | tokens/sentence | 168 |  |
| `sentence.length.median` | 12 | tokens/sentence | 168 |  |
| `sentence.length.stdev` | 14.5824 | tokens | 168 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 22.5, "p90": 37.6} | tokens | 168 |  |
| `sentence.length.histogram` | {"0-5": 35, "11-15": 29, "16-20": 15, "21-25": 12, "26-30": 12, "31-40": 11, "41+": 13, "6-10": 41} | sentences | 168 |  |
| `sentence.length.cv` | 0.8762 | ratio | 168 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 3.2308 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 53.7692 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6923 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.4726 | ratio | 52 |  |
| `lexical.token_count` | 2796 | tokens | 2796 |  |
| `lexical.type_count` | 986 | types | 986 |  |
| `lexical.type_token_ratio` | 0.3526 | ratio | 2796 |  |
| `lexical.mattr` | 0.8211 | ratio | 2796 |  |
| `lexical.mtld` | 100.2964 | tokens/factor | 2796 |  |
| `lexical.hapax_ratio` | 0.2346 | ratio | 2796 |  |
| `repetition.repeated_content_word_types` | 243 | types | 1549 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 48, "word": "ye"}, {"count": 26, "word": "ahab"}, {"count": 19, "word": "whale"}, {"count": 18, "word": "now"}, {"count": 17, "word": "starbuck"}, {"count": 16, "word": "white"}, {"count": 15, "word": "aye"}, {"count": 15, "word": "men"}, {"count": 13, "word": "dick"}, {"count": 13, "word": "moby"}, {"count": 13, "word": "three"}, {"count": 12, "word": "one"}, {"count": 12, "word": "round"}, {"count": 12, "word": "see"}, {"count": 10, "word": "cried"}, {"count": 10, "word": "man"}, {"count": 10, "word": "thee"}, {"count": 9, "word": "will"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "hand"}] | word-count list | 1549 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 158 | ngram types | 2796 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "white whale"}, {"count": 13, "n": 2, "ngram": "moby dick"}, {"count": 7, "n": 3, "ngram": "the white whale"}, {"count": 7, "n": 2, "ngram": "captain ahab"}, {"count": 7, "n": 2, "ngram": "the white"}, {"count": 5, "n": 2, "ngram": "aye aye"}, {"count": 5, "n": 2, "ngram": "cried ahab"}, {"count": 4, "n": 2, "ngram": "and round"}, {"count": 4, "n": 2, "ngram": "the crew"}, {"count": 4, "n": 2, "ngram": "the sun"}] | ngram-count list | 2796 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1072 | ratio | 1549 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.9192 | score | 2796 |  |
| `readability.flesch_kincaid_grade` | 7.6552 | grade | 2796 |  |
| `readability.coleman_liau_index` | 8.2552 | grade | 2796 |  |
| `readability.automated_readability_index` | 7.8421 | grade | 2796 |  |
| `readability.smog_index` | 10.1545 | grade | 162 |  |
| `syntax.clause_marker_rate` | 9.6209 | markers/100 tokens | 2796 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0415 | markers/100 tokens | 2796 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0417 | ratio | 168 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5833 | ratio | 168 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1607 | ratio | 168 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3452 | ratio | 168 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6964 | commas/sentence | 168 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2876 | tokens/100 tokens | 2796 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVII.

Section ID: `s040`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 38 | sentences | 38 |  |
| `sentence.length.mean` | 13.3947 | tokens/sentence | 38 |  |
| `sentence.length.median` | 12 | tokens/sentence | 38 |  |
| `sentence.length.stdev` | 11.2567 | tokens | 38 |  |
| `sentence.length.percentiles` | {"p10": 4.7, "p25": 8.25, "p75": 15.0, "p90": 20.2} | tokens | 38 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 12, "16-20": 5, "21-25": 2, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 11} | sentences | 38 |  |
| `sentence.length.cv` | 0.8404 | ratio | 38 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 6.3333 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 84.8333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 509 | tokens | 509 |  |
| `lexical.type_count` | 297 | types | 297 |  |
| `lexical.type_token_ratio` | 0.5835 | ratio | 509 |  |
| `lexical.mattr` | 0.8078 | ratio | 509 |  |
| `lexical.mtld` | 89.1682 | tokens/factor | 509 |  |
| `lexical.hapax_ratio` | 0.4381 | ratio | 509 |  |
| `repetition.repeated_content_word_types` | 30 | types | 272 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "ye"}, {"count": 5, "word": "swerve"}, {"count": 4, "word": "iron"}, {"count": 4, "word": "one"}, {"count": 3, "word": "come"}, {"count": 3, "word": "will"}, {"count": 2, "word": "aye"}, {"count": 2, "word": "brow"}, {"count": 2, "word": "crown"}, {"count": 2, "word": "damned"}, {"count": 2, "word": "feel"}, {"count": 2, "word": "gold"}, {"count": 2, "word": "good"}, {"count": 2, "word": "hard"}, {"count": 2, "word": "like"}, {"count": 2, "word": "madness"}, {"count": 2, "word": "many"}, {"count": 2, "word": "match"}, {"count": 2, "word": "naught's"}, {"count": 2, "word": "needs"}] | word-count list | 272 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 10 | ngram types | 509 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "swerve me"}, {"count": 2, "n": 3, "ngram": "that i wear"}, {"count": 2, "n": 2, "ngram": "good night"}, {"count": 2, "n": 2, "ngram": "i wear"}, {"count": 2, "n": 2, "ngram": "i will"}, {"count": 2, "n": 2, "ngram": "i've willed"}, {"count": 2, "n": 2, "ngram": "my soul"}, {"count": 2, "n": 2, "ngram": "naught's an"}, {"count": 2, "n": 2, "ngram": "ye come"}, {"count": 2, "n": 2, "ngram": "ye ye"}] | ngram-count list | 509 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1103 | ratio | 272 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.8807 | score | 509 |  |
| `readability.flesch_kincaid_grade` | 5.5909 | grade | 509 |  |
| `readability.coleman_liau_index` | 6.5164 | grade | 509 |  |
| `readability.automated_readability_index` | 5.3477 | grade | 509 |  |
| `readability.smog_index` | 8.1467 | grade | 35 |  |
| `syntax.clause_marker_rate` | 8.2515 | markers/100 tokens | 509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5363 | markers/100 tokens | 509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0526 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6053 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1053 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4211 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3158 | commas/sentence | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3752 | tokens/100 tokens | 509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVIII.

Section ID: `s041`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 29 | sentences | 29 |  |
| `sentence.length.mean` | 13.5517 | tokens/sentence | 29 |  |
| `sentence.length.median` | 11 | tokens/sentence | 29 |  |
| `sentence.length.stdev` | 13.1924 | tokens | 29 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 6.0, "p75": 18.0, "p90": 22.2} | tokens | 29 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 5, "16-20": 6, "21-25": 2, "26-30": 0, "31-40": 0, "41+": 2, "6-10": 8} | sentences | 29 |  |
| `sentence.length.cv` | 0.9735 | ratio | 29 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 5.8 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 78.6 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 393 | tokens | 393 |  |
| `lexical.type_count` | 231 | types | 231 |  |
| `lexical.type_token_ratio` | 0.5878 | ratio | 393 |  |
| `lexical.mattr` | 0.8482 | ratio | 393 |  |
| `lexical.mtld` | 124.4696 | tokens/factor | 393 |  |
| `lexical.hapax_ratio` | 0.458 | ratio | 393 |  |
| `repetition.repeated_content_word_types` | 18 | types | 196 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "oh"}, {"count": 4, "word": "ye"}, {"count": 3, "word": "life"}, {"count": 3, "word": "tis"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "feel"}, {"count": 2, "word": "god"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "human"}, {"count": 2, "word": "like"}, {"count": 2, "word": "revelry"}, {"count": 2, "word": "sea"}, {"count": 2, "word": "see"}, {"count": 2, "word": "small"}, {"count": 2, "word": "soul"}, {"count": 2, "word": "touch"}, {"count": 2, "word": "whale"}, {"count": 2, "word": "will"}] | word-count list | 196 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 5 | ngram types | 393 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "oh life tis"}, {"count": 2, "n": 2, "ngram": "life tis"}, {"count": 2, "n": 2, "ngram": "oh life"}, {"count": 2, "n": 2, "ngram": "touch of"}, {"count": 2, "n": 2, "ngram": "will i"}] | ngram-count list | 393 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0459 | ratio | 196 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.1555 | score | 393 |  |
| `readability.flesch_kincaid_grade` | 6.124 | grade | 393 |  |
| `readability.coleman_liau_index` | 6.0615 | grade | 393 |  |
| `readability.automated_readability_index` | 5.4498 | grade | 393 |  |
| `readability.smog_index` | 8.955 | grade | 25 | SMOG is unreliable with fewer than 30 sentences (found 25) |
| `syntax.clause_marker_rate` | 6.8702 | markers/100 tokens | 393 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5445 | markers/100 tokens | 393 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0345 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7586 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4483 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2069 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2545 | tokens/100 tokens | 393 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIX.

Section ID: `s042`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 22 | sentences | 22 |  |
| `sentence.length.mean` | 12.1364 | tokens/sentence | 22 |  |
| `sentence.length.median` | 9 | tokens/sentence | 22 |  |
| `sentence.length.stdev` | 9.9558 | tokens | 22 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 22.75, "p90": 26.0} | tokens | 22 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 1, "16-20": 1, "21-25": 3, "26-30": 4, "31-40": 0, "41+": 0, "6-10": 5} | sentences | 22 |  |
| `sentence.length.cv` | 0.8203 | ratio | 22 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 3.6667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 44.5 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 267 | tokens | 267 |  |
| `lexical.type_count` | 171 | types | 171 |  |
| `lexical.type_token_ratio` | 0.6404 | ratio | 267 |  |
| `lexical.mattr` | 0.8263 | ratio | 267 |  |
| `lexical.mtld` | 135.505 | tokens/factor | 267 |  |
| `lexical.hapax_ratio` | 0.5056 | ratio | 267 |  |
| `repetition.repeated_content_word_types` | 14 | types | 138 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "ha"}, {"count": 5, "word": "stubb"}, {"count": 4, "word": "aye"}, {"count": 3, "word": "starbuck"}, {"count": 2, "word": "coming"}, {"count": 2, "word": "eye"}, {"count": 2, "word": "fa"}, {"count": 2, "word": "gay"}, {"count": 2, "word": "la"}, {"count": 2, "word": "lirra"}, {"count": 2, "word": "sir"}, {"count": 2, "word": "skirra"}, {"count": 2, "word": "well"}, {"count": 2, "word": "will"}] | word-count list | 138 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 267 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "ha ha"}, {"count": 2, "n": 3, "ngram": "aye aye sir"}, {"count": 2, "n": 3, "ngram": "fa la lirra"}, {"count": 2, "n": 3, "ngram": "ha ha ha"}, {"count": 2, "n": 3, "ngram": "la lirra skirra"}, {"count": 2, "n": 2, "ngram": "aye aye"}, {"count": 2, "n": 2, "ngram": "aye sir"}, {"count": 2, "n": 2, "ngram": "fa la"}, {"count": 2, "n": 2, "ngram": "la lirra"}, {"count": 2, "n": 2, "ngram": "lirra skirra"}] | ngram-count list | 267 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1014 | ratio | 138 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.9401 | score | 267 |  |
| `readability.flesch_kincaid_grade` | 5.1819 | grade | 267 |  |
| `readability.coleman_liau_index` | 5.5476 | grade | 267 |  |
| `readability.automated_readability_index` | 4.3834 | grade | 267 |  |
| `readability.smog_index` | 8.0329 | grade | 19 | SMOG is unreliable with fewer than 30 sentences (found 19) |
| `syntax.clause_marker_rate` | 10.4869 | markers/100 tokens | 267 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.367 | markers/100 tokens | 267 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8636 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2727 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1818 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5455 | commas/sentence | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3745 | tokens/100 tokens | 267 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XL.

Section ID: `s043`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 201 | sentences | 201 |  |
| `sentence.length.mean` | 7.6816 | tokens/sentence | 201 |  |
| `sentence.length.median` | 5 | tokens/sentence | 201 |  |
| `sentence.length.stdev` | 7.0173 | tokens | 201 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 10.0, "p90": 18.0} | tokens | 201 |  |
| `sentence.length.histogram` | {"0-5": 104, "11-15": 20, "16-20": 12, "21-25": 6, "26-30": 4, "31-40": 2, "41+": 1, "6-10": 52} | sentences | 201 |  |
| `sentence.length.cv` | 0.9135 | ratio | 201 |  |
| `paragraph.count` | 96 | paragraphs | 96 |  |
| `paragraph.sentence_count.mean` | 2.0938 | sentences/paragraph | 96 |  |
| `paragraph.word_count.mean` | 16.0833 | tokens/paragraph | 96 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 96 |  |
| `dialogue.character_ratio` | 0 | ratio | 96 |  |
| `lexical.token_count` | 1544 | tokens | 1544 |  |
| `lexical.type_count` | 696 | types | 696 |  |
| `lexical.type_token_ratio` | 0.4508 | ratio | 1544 |  |
| `lexical.mattr` | 0.8412 | ratio | 1544 |  |
| `lexical.mtld` | 127.4298 | tokens/factor | 1544 |  |
| `lexical.hapax_ratio` | 0.3122 | ratio | 1544 |  |
| `repetition.repeated_content_word_types` | 144 | types | 913 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 32, "word": "sailor"}, {"count": 11, "word": "old"}, {"count": 10, "word": "pip"}, {"count": 10, "word": "ye"}, {"count": 8, "word": "go"}, {"count": 8, "word": "now"}, {"count": 8, "word": "row"}, {"count": 8, "word": "thou"}, {"count": 8, "word": "thy"}, {"count": 8, "word": "white"}, {"count": 7, "word": "boys"}, {"count": 6, "word": "em"}, {"count": 5, "word": "aye"}, {"count": 5, "word": "dance"}, {"count": 5, "word": "nantucket"}, {"count": 5, "word": "say"}, {"count": 5, "word": "well"}, {"count": 4, "word": "ah"}, {"count": 4, "word": "daggoo"}, {"count": 4, "word": "dancing"}] | word-count list | 913 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 72 | ngram types | 1544 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "a row"}, {"count": 5, "n": 2, "ngram": "nantucket sailor"}, {"count": 3, "n": 3, "ngram": "eight bells there"}, {"count": 3, "n": 3, "ngram": "old manx sailor"}, {"count": 3, "n": 2, "ngram": "bells there"}, {"count": 3, "n": 2, "ngram": "comes the"}, {"count": 3, "n": 2, "ngram": "eight bells"}, {"count": 3, "n": 2, "ngram": "french sailor"}, {"count": 3, "n": 2, "ngram": "manx sailor"}, {"count": 3, "n": 2, "ngram": "old manx"}] | ngram-count list | 1544 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0997 | ratio | 913 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 86.3374 | score | 1544 |  |
| `readability.flesch_kincaid_grade` | 3.3245 | grade | 1544 |  |
| `readability.coleman_liau_index` | 6.0589 | grade | 1544 |  |
| `readability.automated_readability_index` | 3.116 | grade | 1544 |  |
| `readability.smog_index` | 7.1015 | grade | 182 |  |
| `syntax.clause_marker_rate` | 6.2824 | markers/100 tokens | 1544 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.2021 | markers/100 tokens | 1544 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0149 | ratio | 201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6667 | ratio | 201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0846 | ratio | 201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4627 | ratio | 201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6816 | commas/sentence | 201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.4534 | tokens/100 tokens | 1544 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLI.

Section ID: `s044`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 96 | sentences | 96 |  |
| `sentence.length.mean` | 39.3021 | tokens/sentence | 96 |  |
| `sentence.length.median` | 35 | tokens/sentence | 96 |  |
| `sentence.length.stdev` | 24.5442 | tokens | 96 |  |
| `sentence.length.percentiles` | {"p10": 11.5, "p25": 18.5, "p75": 56.0, "p90": 73.5} | tokens | 96 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 8, "16-20": 8, "21-25": 9, "26-30": 9, "31-40": 11, "41+": 42, "6-10": 7} | sentences | 96 |  |
| `sentence.length.cv` | 0.6245 | ratio | 96 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 3.84 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 150.92 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.0079 | ratio | 25 |  |
| `lexical.token_count` | 3773 | tokens | 3773 |  |
| `lexical.type_count` | 1315 | types | 1315 |  |
| `lexical.type_token_ratio` | 0.3485 | ratio | 3773 |  |
| `lexical.mattr` | 0.8351 | ratio | 3773 |  |
| `lexical.mtld` | 120.105 | tokens/factor | 3773 |  |
| `lexical.hapax_ratio` | 0.2465 | ratio | 3773 |  |
| `repetition.repeated_content_word_types` | 291 | types | 1873 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 39, "word": "whale"}, {"count": 17, "word": "one"}, {"count": 17, "word": "white"}, {"count": 14, "word": "sperm"}, {"count": 14, "word": "yet"}, {"count": 12, "word": "dick"}, {"count": 12, "word": "moby"}, {"count": 11, "word": "even"}, {"count": 10, "word": "ahab"}, {"count": 10, "word": "time"}, {"count": 9, "word": "still"}, {"count": 8, "word": "great"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "far"}, {"count": 7, "word": "rumors"}, {"count": 6, "word": "encounter"}, {"count": 6, "word": "fishery"}, {"count": 6, "word": "long"}, {"count": 6, "word": "minds"}, {"count": 6, "word": "much"}] | word-count list | 1873 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 151 | ngram types | 3773 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "sperm whale"}, {"count": 13, "n": 2, "ngram": "the white"}, {"count": 13, "n": 2, "ngram": "white whale"}, {"count": 12, "n": 2, "ngram": "moby dick"}, {"count": 11, "n": 3, "ngram": "the sperm whale"}, {"count": 11, "n": 3, "ngram": "the white whale"}, {"count": 11, "n": 2, "ngram": "the sperm"}, {"count": 9, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 3, "ngram": "of the white"}, {"count": 5, "n": 3, "ngram": "of the sperm"}] | ngram-count list | 3773 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0251 | ratio | 1873 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.9737 | score | 3773 |  |
| `readability.flesch_kincaid_grade` | 18.0055 | grade | 3773 |  |
| `readability.coleman_liau_index` | 10.8536 | grade | 3773 |  |
| `readability.automated_readability_index` | 20.1744 | grade | 3773 |  |
| `readability.smog_index` | 16.6781 | grade | 96 |  |
| `syntax.clause_marker_rate` | 10.9197 | markers/100 tokens | 3773 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8768 | markers/100 tokens | 3773 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2604 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5104 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0312 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0417 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.7083 | commas/sentence | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9083 | tokens/100 tokens | 3773 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLII.

Section ID: `s045`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 98 | sentences | 98 |  |
| `sentence.length.mean` | 37.0204 | tokens/sentence | 98 |  |
| `sentence.length.median` | 26.5 | tokens/sentence | 98 |  |
| `sentence.length.stdev` | 50.6351 | tokens | 98 |  |
| `sentence.length.percentiles` | {"p10": 8.7, "p25": 16.0, "p75": 42.75, "p90": 64.3} | tokens | 98 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 10, "16-20": 11, "21-25": 14, "26-30": 13, "31-40": 12, "41+": 27, "6-10": 6} | sentences | 98 |  |
| `sentence.length.cv` | 1.3678 | ratio | 98 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 3.0625 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 113.375 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.0086 | ratio | 32 |  |
| `lexical.token_count` | 3628 | tokens | 3628 |  |
| `lexical.type_count` | 1353 | types | 1353 |  |
| `lexical.type_token_ratio` | 0.3729 | ratio | 3628 |  |
| `lexical.mattr` | 0.8116 | ratio | 3628 |  |
| `lexical.mtld` | 99.6862 | tokens/factor | 3628 |  |
| `lexical.hapax_ratio` | 0.2751 | ratio | 3628 |  |
| `repetition.repeated_content_word_types` | 264 | types | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 38, "word": "white"}, {"count": 27, "word": "whiteness"}, {"count": 20, "word": "though"}, {"count": 14, "word": "yet"}, {"count": 11, "word": "even"}, {"count": 10, "word": "things"}, {"count": 10, "word": "upon"}, {"count": 9, "word": "us"}, {"count": 8, "word": "like"}, {"count": 8, "word": "man"}, {"count": 7, "word": "great"}, {"count": 7, "word": "name"}, {"count": 7, "word": "soul"}, {"count": 7, "word": "thing"}, {"count": 6, "word": "hue"}, {"count": 6, "word": "made"}, {"count": 6, "word": "one"}, {"count": 6, "word": "time"}, {"count": 5, "word": "albatross"}, {"count": 5, "word": "aspect"}] | word-count list | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 138 | ngram types | 3628 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 21, "n": 2, "ngram": "the white"}, {"count": 8, "n": 2, "ngram": "and though"}, {"count": 5, "n": 2, "ngram": "and yet"}, {"count": 5, "n": 2, "ngram": "the soul"}, {"count": 5, "n": 2, "ngram": "this whiteness"}, {"count": 5, "n": 2, "ngram": "though in"}, {"count": 4, "n": 3, "ngram": "of the white"}, {"count": 4, "n": 2, "ngram": "a white"}, {"count": 4, "n": 2, "ngram": "of whiteness"}, {"count": 4, "n": 2, "ngram": "the great"}] | ngram-count list | 3628 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0382 | ratio | 1831 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.3348 | score | 3624 |  |
| `readability.flesch_kincaid_grade` | 17.0116 | grade | 3624 |  |
| `readability.coleman_liau_index` | 10.9159 | grade | 3624 |  |
| `readability.automated_readability_index` | 19.4731 | grade | 3624 |  |
| `readability.smog_index` | 15.9165 | grade | 96 |  |
| `syntax.clause_marker_rate` | 10.6946 | markers/100 tokens | 3628 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0441 | markers/100 tokens | 3628 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1429 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1837 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0612 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.0408 | commas/sentence | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2128 | tokens/100 tokens | 3628 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLIII.

Section ID: `s046`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 13.1739 | tokens/sentence | 23 |  |
| `sentence.length.median` | 10 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 9.7475 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.5, "p75": 20.0, "p90": 29.0} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 2, "16-20": 3, "21-25": 2, "26-30": 4, "31-40": 0, "41+": 0, "6-10": 6} | sentences | 23 |  |
| `sentence.length.cv` | 0.7399 | ratio | 23 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 1.6429 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 21.6429 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7857 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.5912 | ratio | 14 |  |
| `lexical.token_count` | 303 | tokens | 303 |  |
| `lexical.type_count` | 167 | types | 167 |  |
| `lexical.type_token_ratio` | 0.5512 | ratio | 303 |  |
| `lexical.mattr` | 0.7804 | ratio | 303 |  |
| `lexical.mtld` | 73.5081 | tokens/factor | 303 |  |
| `lexical.hapax_ratio` | 0.3828 | ratio | 303 |  |
| `repetition.repeated_content_word_types` | 26 | types | 159 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "ye"}, {"count": 4, "word": "bucket"}, {"count": 3, "word": "cabaco"}, {"count": 3, "word": "cough"}, {"count": 3, "word": "hear"}, {"count": 3, "word": "noise"}, {"count": 3, "word": "one"}, {"count": 3, "word": "will"}, {"count": 2, "word": "archy"}, {"count": 2, "word": "buckets"}, {"count": 2, "word": "chap"}, {"count": 2, "word": "cordon"}, {"count": 2, "word": "hand"}, {"count": 2, "word": "hark"}, {"count": 2, "word": "heard"}, {"count": 2, "word": "hist"}, {"count": 2, "word": "hum"}, {"count": 2, "word": "like"}, {"count": 2, "word": "near"}, {"count": 2, "word": "old"}] | word-count list | 159 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 23 | ngram types | 303 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "the bucket"}, {"count": 3, "n": 2, "ngram": "you hear"}, {"count": 2, "n": 3, "ngram": "did you hear"}, {"count": 2, "n": 3, "ngram": "hear that noise"}, {"count": 2, "n": 3, "ngram": "hist did you"}, {"count": 2, "n": 3, "ngram": "hum of the"}, {"count": 2, "n": 3, "ngram": "one of the"}, {"count": 2, "n": 3, "ngram": "that noise cabaco"}, {"count": 2, "n": 3, "ngram": "you hear that"}, {"count": 2, "n": 2, "ngram": "a cough"}] | ngram-count list | 303 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1132 | ratio | 159 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.3804 | score | 303 |  |
| `readability.flesch_kincaid_grade` | 5.7484 | grade | 303 |  |
| `readability.coleman_liau_index` | 7.2785 | grade | 303 |  |
| `readability.automated_readability_index` | 5.6643 | grade | 303 |  |
| `readability.smog_index` | 9.0959 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 5.2805 | markers/100 tokens | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9703 | markers/100 tokens | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.087 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8261 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1739 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3478 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3043 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.33 | tokens/100 tokens | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLIV.

Section ID: `s047`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 53 | sentences | 53 |  |
| `sentence.length.mean` | 38.2642 | tokens/sentence | 53 |  |
| `sentence.length.median` | 35 | tokens/sentence | 53 |  |
| `sentence.length.stdev` | 24.789 | tokens | 53 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 19.0, "p75": 58.0, "p90": 68.6} | tokens | 53 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 6, "21-25": 6, "26-30": 3, "31-40": 10, "41+": 19, "6-10": 2} | sentences | 53 |  |
| `sentence.length.cv` | 0.6478 | ratio | 53 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 4.0769 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 156 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0367 | ratio | 13 |  |
| `lexical.token_count` | 2028 | tokens | 2028 |  |
| `lexical.type_count` | 811 | types | 811 |  |
| `lexical.type_token_ratio` | 0.3999 | ratio | 2028 |  |
| `lexical.mattr` | 0.8297 | ratio | 2028 |  |
| `lexical.mtld` | 108.7222 | tokens/factor | 2028 |  |
| `lexical.hapax_ratio` | 0.2865 | ratio | 2028 |  |
| `repetition.repeated_content_word_types` | 149 | types | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "ahab"}, {"count": 13, "word": "one"}, {"count": 9, "word": "sperm"}, {"count": 9, "word": "whale"}, {"count": 7, "word": "time"}, {"count": 6, "word": "charts"}, {"count": 6, "word": "particular"}, {"count": 6, "word": "though"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "whales"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "chart"}, {"count": 5, "word": "lines"}, {"count": 5, "word": "night"}, {"count": 5, "word": "place"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "seen"}, {"count": 5, "word": "times"}, {"count": 4, "word": "almost"}, {"count": 4, "word": "dick"}] | word-count list | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 94 | ngram types | 2028 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the sperm"}, {"count": 4, "n": 3, "ngram": "of the sperm"}, {"count": 4, "n": 2, "ngram": "moby dick"}, {"count": 4, "n": 2, "ngram": "sperm whales"}, {"count": 3, "n": 3, "ngram": "for the time"}, {"count": 3, "n": 3, "ngram": "the white whale"}, {"count": 3, "n": 2, "ngram": "any one"}, {"count": 3, "n": 2, "ngram": "degrees of"}, {"count": 3, "n": 2, "ngram": "lines and"}, {"count": 3, "n": 2, "ngram": "the time"}] | ngram-count list | 2028 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0477 | ratio | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.0063 | score | 2025 |  |
| `readability.flesch_kincaid_grade` | 17.6326 | grade | 2025 |  |
| `readability.coleman_liau_index` | 11.2748 | grade | 2025 |  |
| `readability.automated_readability_index` | 20.3375 | grade | 2025 |  |
| `readability.smog_index` | 15.8045 | grade | 52 |  |
| `syntax.clause_marker_rate` | 11.0454 | markers/100 tokens | 2028 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.783 | markers/100 tokens | 2028 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3396 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5849 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0377 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0377 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.4906 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4793 | tokens/100 tokens | 2028 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLV.

Section ID: `s048`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 108 | sentences | 108 |  |
| `sentence.length.mean` | 32.8241 | tokens/sentence | 108 |  |
| `sentence.length.median` | 27.5 | tokens/sentence | 108 |  |
| `sentence.length.stdev` | 20.6101 | tokens | 108 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 17.0, "p75": 46.25, "p90": 61.3} | tokens | 108 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 9, "16-20": 11, "21-25": 13, "26-30": 13, "31-40": 14, "41+": 34, "6-10": 11} | sentences | 108 |  |
| `sentence.length.cv` | 0.6279 | ratio | 108 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 4.1538 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 136.3462 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0385 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.1692 | ratio | 26 |  |
| `lexical.token_count` | 3545 | tokens | 3545 |  |
| `lexical.type_count` | 1187 | types | 1187 |  |
| `lexical.type_token_ratio` | 0.3348 | ratio | 3545 |  |
| `lexical.mattr` | 0.8264 | ratio | 3545 |  |
| `lexical.mtld` | 109.4444 | tokens/factor | 3545 |  |
| `lexical.hapax_ratio` | 0.2324 | ratio | 3545 |  |
| `repetition.repeated_content_word_types` | 260 | types | 1716 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 37, "word": "whale"}, {"count": 23, "word": "one"}, {"count": 21, "word": "ship"}, {"count": 17, "word": "sperm"}, {"count": 17, "word": "upon"}, {"count": 10, "word": "three"}, {"count": 10, "word": "two"}, {"count": 10, "word": "will"}, {"count": 9, "word": "time"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "found"}, {"count": 8, "word": "great"}, {"count": 8, "word": "now"}, {"count": 8, "word": "whales"}, {"count": 7, "word": "instances"}, {"count": 7, "word": "known"}, {"count": 7, "word": "made"}, {"count": 7, "word": "may"}, {"count": 7, "word": "new"}, {"count": 7, "word": "shock"}] | word-count list | 1716 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 182 | ngram types | 3545 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "sperm whale"}, {"count": 13, "n": 2, "ngram": "the ship"}, {"count": 9, "n": 3, "ngram": "the sperm whale"}, {"count": 9, "n": 2, "ngram": "the sperm"}, {"count": 6, "n": 2, "ngram": "a whale"}, {"count": 6, "n": 2, "ngram": "the shock"}, {"count": 5, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 3, "ngram": "a sperm whale"}, {"count": 4, "n": 3, "ngram": "not so o"}] | ngram-count list | 3545 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0408 | ratio | 1716 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.8289 | score | 3540 |  |
| `readability.flesch_kincaid_grade` | 15.0861 | grade | 3540 |  |
| `readability.coleman_liau_index` | 9.9048 | grade | 3540 |  |
| `readability.automated_readability_index` | 16.4188 | grade | 3540 |  |
| `readability.smog_index` | 15.1909 | grade | 107 |  |
| `syntax.clause_marker_rate` | 9.9013 | markers/100 tokens | 3545 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0494 | markers/100 tokens | 3545 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2315 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4537 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0556 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0556 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6852 | commas/sentence | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6925 | tokens/100 tokens | 3545 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLVI.

Section ID: `s049`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 27 | sentences | 27 |  |
| `sentence.length.mean` | 36.8148 | tokens/sentence | 27 |  |
| `sentence.length.median` | 32 | tokens/sentence | 27 |  |
| `sentence.length.stdev` | 24.5373 | tokens | 27 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 15.0, "p75": 50.0, "p90": 70.6} | tokens | 27 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 5, "16-20": 1, "21-25": 1, "26-30": 2, "31-40": 6, "41+": 9, "6-10": 2} | sentences | 27 |  |
| `sentence.length.cv` | 0.6665 | ratio | 27 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 3.8571 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 142 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 994 | tokens | 994 |  |
| `lexical.type_count` | 469 | types | 469 |  |
| `lexical.type_token_ratio` | 0.4718 | ratio | 994 |  |
| `lexical.mattr` | 0.8498 | ratio | 994 |  |
| `lexical.mtld` | 144.721 | tokens/factor | 994 |  |
| `lexical.hapax_ratio` | 0.3501 | ratio | 994 |  |
| `repetition.repeated_content_word_types` | 63 | types | 510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "ahab"}, {"count": 7, "word": "even"}, {"count": 6, "word": "long"}, {"count": 6, "word": "must"}, {"count": 5, "word": "cash"}, {"count": 5, "word": "still"}, {"count": 4, "word": "crew"}, {"count": 4, "word": "dick"}, {"count": 4, "word": "moby"}, {"count": 4, "word": "object"}, {"count": 4, "word": "voyage"}, {"count": 4, "word": "whale"}, {"count": 3, "word": "final"}, {"count": 3, "word": "however"}, {"count": 3, "word": "may"}, {"count": 3, "word": "men"}, {"count": 3, "word": "much"}, {"count": 3, "word": "now"}, {"count": 3, "word": "one"}, {"count": 3, "word": "passion"}] | word-count list | 510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 31 | ngram types | 994 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "moby dick"}, {"count": 3, "n": 3, "ngram": "the white whale"}, {"count": 3, "n": 2, "ngram": "the white"}, {"count": 3, "n": 2, "ngram": "white whale"}, {"count": 2, "n": 3, "ngram": "and romantic object"}, {"count": 2, "n": 3, "ngram": "final and romantic"}, {"count": 2, "n": 3, "ngram": "of the pequod's"}, {"count": 2, "n": 3, "ngram": "of the voyage"}, {"count": 2, "n": 3, "ngram": "of usurpation and"}, {"count": 2, "n": 3, "ngram": "purpose of the"}] | ngram-count list | 994 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0451 | ratio | 510 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 33.8867 | score | 994 |  |
| `readability.flesch_kincaid_grade` | 17.6786 | grade | 994 |  |
| `readability.coleman_liau_index` | 12.1157 | grade | 994 |  |
| `readability.automated_readability_index` | 19.9825 | grade | 994 |  |
| `readability.smog_index` | 17.1655 | grade | 27 | SMOG is unreliable with fewer than 30 sentences (found 27) |
| `syntax.clause_marker_rate` | 10.7646 | markers/100 tokens | 994 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8229 | markers/100 tokens | 994 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1852 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8519 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5556 | commas/sentence | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3139 | tokens/100 tokens | 994 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLVII.

Section ID: `s050`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 35 | sentences | 35 |  |
| `sentence.length.mean` | 26.3714 | tokens/sentence | 35 |  |
| `sentence.length.median` | 19 | tokens/sentence | 35 |  |
| `sentence.length.stdev` | 24.481 | tokens | 35 |  |
| `sentence.length.percentiles` | {"p10": 2.8, "p25": 11.5, "p75": 33.5, "p90": 63.8} | tokens | 35 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 6, "16-20": 4, "21-25": 6, "26-30": 1, "31-40": 3, "41+": 7, "6-10": 2} | sentences | 35 |  |
| `sentence.length.cv` | 0.9283 | ratio | 35 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 2.1875 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 57.6875 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3125 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0353 | ratio | 16 |  |
| `lexical.token_count` | 923 | tokens | 923 |  |
| `lexical.type_count` | 441 | types | 441 |  |
| `lexical.type_token_ratio` | 0.4778 | ratio | 923 |  |
| `lexical.mattr` | 0.8184 | ratio | 923 |  |
| `lexical.mtld` | 113.762 | tokens/factor | 923 |  |
| `lexical.hapax_ratio` | 0.3499 | ratio | 923 |  |
| `repetition.repeated_content_word_types` | 60 | types | 473 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "free"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "one"}, {"count": 5, "word": "sword"}, {"count": 5, "word": "tashtego"}, {"count": 5, "word": "threads"}, {"count": 5, "word": "warp"}, {"count": 5, "word": "weaving"}, {"count": 4, "word": "air"}, {"count": 4, "word": "blows"}, {"count": 4, "word": "chance"}, {"count": 4, "word": "necessity"}, {"count": 4, "word": "seemed"}, {"count": 4, "word": "shuttle"}, {"count": 4, "word": "time"}, {"count": 4, "word": "will"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "away"}, {"count": 3, "word": "every"}, {"count": 3, "word": "high"}] | word-count list | 473 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 32 | ngram types | 923 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "free will"}, {"count": 3, "n": 2, "ngram": "she blows"}, {"count": 2, "n": 3, "ngram": "and weaving away"}, {"count": 2, "n": 3, "ngram": "in the air"}, {"count": 2, "n": 3, "ngram": "my own hand"}, {"count": 2, "n": 3, "ngram": "of the warp"}, {"count": 2, "n": 3, "ngram": "over the sea"}, {"count": 2, "n": 3, "ngram": "the sperm whale"}, {"count": 2, "n": 3, "ngram": "there she blows"}, {"count": 2, "n": 3, "ngram": "weaving and weaving"}] | ngram-count list | 923 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0507 | ratio | 473 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.1415 | score | 923 |  |
| `readability.flesch_kincaid_grade` | 12.9351 | grade | 923 |  |
| `readability.coleman_liau_index` | 10.2611 | grade | 923 |  |
| `readability.automated_readability_index` | 14.278 | grade | 923 |  |
| `readability.smog_index` | 13.7935 | grade | 33 |  |
| `syntax.clause_marker_rate` | 10.0758 | markers/100 tokens | 923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6836 | markers/100 tokens | 923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1429 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7429 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0286 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1429 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.6002 | tokens/100 tokens | 923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLVIII.

Section ID: `s051`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 184 | sentences | 184 |  |
| `sentence.length.mean` | 21.4293 | tokens/sentence | 184 |  |
| `sentence.length.median` | 17 | tokens/sentence | 184 |  |
| `sentence.length.stdev` | 18.6202 | tokens | 184 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.75, "p75": 28.5, "p90": 44.0} | tokens | 184 |  |
| `sentence.length.histogram` | {"0-5": 26, "11-15": 18, "16-20": 23, "21-25": 19, "26-30": 13, "31-40": 17, "41+": 27, "6-10": 41} | sentences | 184 |  |
| `sentence.length.cv` | 0.8689 | ratio | 184 |  |
| `paragraph.count` | 51 | paragraphs | 51 |  |
| `paragraph.sentence_count.mean` | 3.6078 | sentences/paragraph | 51 |  |
| `paragraph.word_count.mean` | 77.3137 | tokens/paragraph | 51 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4118 | ratio | 51 |  |
| `dialogue.character_ratio` | 0.1829 | ratio | 51 |  |
| `lexical.token_count` | 3943 | tokens | 3943 |  |
| `lexical.type_count` | 1317 | types | 1317 |  |
| `lexical.type_token_ratio` | 0.334 | ratio | 3943 |  |
| `lexical.mattr` | 0.8167 | ratio | 3943 |  |
| `lexical.mtld` | 106.6768 | tokens/factor | 3943 |  |
| `lexical.hapax_ratio` | 0.2234 | ratio | 3943 |  |
| `repetition.repeated_content_word_types` | 338 | types | 2106 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 26, "word": "boat"}, {"count": 24, "word": "pull"}, {"count": 18, "word": "boats"}, {"count": 18, "word": "like"}, {"count": 17, "word": "upon"}, {"count": 17, "word": "ye"}, {"count": 15, "word": "crew"}, {"count": 15, "word": "now"}, {"count": 14, "word": "one"}, {"count": 13, "word": "starbuck"}, {"count": 13, "word": "white"}, {"count": 11, "word": "ahab"}, {"count": 11, "word": "give"}, {"count": 11, "word": "sea"}, {"count": 11, "word": "seemed"}, {"count": 11, "word": "still"}, {"count": 11, "word": "stubb"}, {"count": 11, "word": "water"}, {"count": 11, "word": "way"}, {"count": 10, "word": "boys"}] | word-count list | 2106 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 211 | ngram types | 3943 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "the boat"}, {"count": 9, "n": 3, "ngram": "of the boat"}, {"count": 9, "n": 2, "ngram": "his crew"}, {"count": 9, "n": 2, "ngram": "like a"}, {"count": 9, "n": 2, "ngram": "the sea"}, {"count": 9, "n": 2, "ngram": "upon the"}, {"count": 7, "n": 2, "ngram": "give way"}, {"count": 6, "n": 2, "ngram": "pull my"}, {"count": 5, "n": 3, "ngram": "the other boats"}, {"count": 5, "n": 3, "ngram": "to his crew"}] | ngram-count list | 3943 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0655 | ratio | 2106 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.211 | score | 3943 |  |
| `readability.flesch_kincaid_grade` | 9.4874 | grade | 3943 |  |
| `readability.coleman_liau_index` | 9.0856 | grade | 3943 |  |
| `readability.automated_readability_index` | 10.325 | grade | 3943 |  |
| `readability.smog_index` | 11.2628 | grade | 184 |  |
| `syntax.clause_marker_rate` | 8.2425 | markers/100 tokens | 3943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0434 | markers/100 tokens | 3943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1087 | ratio | 184 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5489 | ratio | 184 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0815 | ratio | 184 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2337 | ratio | 184 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9457 | commas/sentence | 184 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8514 | tokens/100 tokens | 3943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLIX.

Section ID: `s052`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 29 | sentences | 29 |  |
| `sentence.length.mean` | 28.7241 | tokens/sentence | 29 |  |
| `sentence.length.median` | 23 | tokens/sentence | 29 |  |
| `sentence.length.stdev` | 29.6414 | tokens | 29 |  |
| `sentence.length.percentiles` | {"p10": 6.4, "p25": 13.0, "p75": 36.0, "p90": 49.6} | tokens | 29 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 5, "16-20": 3, "21-25": 4, "26-30": 2, "31-40": 5, "41+": 5, "6-10": 2} | sentences | 29 |  |
| `sentence.length.cv` | 1.0319 | ratio | 29 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 2.9 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 83.3 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.2025 | ratio | 10 |  |
| `lexical.token_count` | 833 | tokens | 833 |  |
| `lexical.type_count` | 411 | types | 411 |  |
| `lexical.type_token_ratio` | 0.4934 | ratio | 833 |  |
| `lexical.mattr` | 0.8211 | ratio | 833 |  |
| `lexical.mtld` | 111.5098 | tokens/factor | 833 |  |
| `lexical.hapax_ratio` | 0.3613 | ratio | 833 |  |
| `repetition.repeated_content_word_types` | 54 | types | 419 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "whale"}, {"count": 6, "word": "considering"}, {"count": 5, "word": "life"}, {"count": 5, "word": "mr"}, {"count": 5, "word": "now"}, {"count": 5, "word": "said"}, {"count": 4, "word": "like"}, {"count": 4, "word": "things"}, {"count": 3, "word": "boat"}, {"count": 3, "word": "death"}, {"count": 3, "word": "flask"}, {"count": 3, "word": "joke"}, {"count": 3, "word": "man"}, {"count": 3, "word": "might"}, {"count": 3, "word": "nothing"}, {"count": 3, "word": "queequeg"}, {"count": 3, "word": "sort"}, {"count": 3, "word": "thing"}, {"count": 3, "word": "water"}, {"count": 2, "word": "case"}] | word-count list | 419 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "considering that"}, {"count": 4, "n": 2, "ngram": "said i"}, {"count": 3, "n": 2, "ngram": "sort of"}, {"count": 2, "n": 3, "ngram": "i turning to"}, {"count": 2, "n": 3, "ngram": "queequeg said i"}, {"count": 2, "n": 3, "ngram": "said i turning"}, {"count": 2, "n": 2, "ngram": "a man"}, {"count": 2, "n": 2, "ngram": "death and"}, {"count": 2, "n": 2, "ngram": "i turning"}, {"count": 2, "n": 2, "ngram": "mr flask"}] | ngram-count list | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0501 | ratio | 419 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.6197 | score | 833 |  |
| `readability.flesch_kincaid_grade` | 12.4979 | grade | 833 |  |
| `readability.coleman_liau_index` | 9.0895 | grade | 833 |  |
| `readability.automated_readability_index` | 13.6945 | grade | 833 |  |
| `readability.smog_index` | 13.0239 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 9.7239 | markers/100 tokens | 833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4418 | markers/100 tokens | 833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1379 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7931 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1379 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0345 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5172 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2005 | tokens/100 tokens | 833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER L.

Section ID: `s053`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 26 | sentences | 26 |  |
| `sentence.length.mean` | 38.7308 | tokens/sentence | 26 |  |
| `sentence.length.median` | 20 | tokens/sentence | 26 |  |
| `sentence.length.stdev` | 48.6815 | tokens | 26 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 13.0, "p75": 41.5, "p90": 92.5} | tokens | 26 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 5, "16-20": 2, "21-25": 2, "26-30": 1, "31-40": 3, "41+": 7, "6-10": 3} | sentences | 26 |  |
| `sentence.length.cv` | 1.2569 | ratio | 26 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 2.6 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 100.7 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0772 | ratio | 10 |  |
| `lexical.token_count` | 1007 | tokens | 1007 |  |
| `lexical.type_count` | 465 | types | 465 |  |
| `lexical.type_token_ratio` | 0.4618 | ratio | 1007 |  |
| `lexical.mattr` | 0.8287 | ratio | 1007 |  |
| `lexical.mtld` | 113.1905 | tokens/factor | 1007 |  |
| `lexical.hapax_ratio` | 0.3386 | ratio | 1007 |  |
| `repetition.repeated_content_word_types` | 63 | types | 489 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "boat"}, {"count": 6, "word": "ahab"}, {"count": 6, "word": "little"}, {"count": 6, "word": "man"}, {"count": 5, "word": "crew"}, {"count": 5, "word": "now"}, {"count": 4, "word": "boat's"}, {"count": 4, "word": "captain"}, {"count": 4, "word": "often"}, {"count": 4, "word": "one"}, {"count": 4, "word": "soon"}, {"count": 3, "word": "among"}, {"count": 3, "word": "chase"}, {"count": 3, "word": "considering"}, {"count": 3, "word": "even"}, {"count": 3, "word": "fedallah"}, {"count": 3, "word": "found"}, {"count": 3, "word": "hunt"}, {"count": 3, "word": "knee"}, {"count": 3, "word": "knew"}] | word-count list | 489 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 32 | ngram types | 1007 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "now and then"}, {"count": 3, "n": 2, "ngram": "a boat"}, {"count": 3, "n": 2, "ngram": "a little"}, {"count": 3, "n": 2, "ngram": "boat's crew"}, {"count": 3, "n": 2, "ngram": "now and"}, {"count": 2, "n": 3, "ngram": "captain ahab to"}, {"count": 2, "n": 3, "ngram": "for captain ahab"}, {"count": 2, "n": 3, "ngram": "in the hunt"}, {"count": 2, "n": 3, "ngram": "of the chase"}, {"count": 2, "n": 3, "ngram": "of the pequod"}] | ngram-count list | 1007 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0307 | ratio | 489 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 36.8012 | score | 1007 |  |
| `readability.flesch_kincaid_grade` | 18.5499 | grade | 1007 |  |
| `readability.coleman_liau_index` | 10.1793 | grade | 1007 |  |
| `readability.automated_readability_index` | 20.9242 | grade | 1007 |  |
| `readability.smog_index` | 16.5773 | grade | 24 | SMOG is unreliable with fewer than 30 sentences (found 24) |
| `syntax.clause_marker_rate` | 11.0228 | markers/100 tokens | 1007 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.6604 | markers/100 tokens | 1007 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2692 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7692 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0385 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0769 | ratio | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5769 | commas/sentence | 26 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.993 | tokens/100 tokens | 1007 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LI.

Section ID: `s054`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 48 | sentences | 48 |  |
| `sentence.length.mean` | 31.3542 | tokens/sentence | 48 |  |
| `sentence.length.median` | 28 | tokens/sentence | 48 |  |
| `sentence.length.stdev` | 19.1175 | tokens | 48 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 18.0, "p75": 47.75, "p90": 59.0} | tokens | 48 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 2, "16-20": 5, "21-25": 6, "26-30": 7, "31-40": 5, "41+": 15, "6-10": 5} | sentences | 48 |  |
| `sentence.length.cv` | 0.6097 | ratio | 48 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 3.6923 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 115.7692 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0022 | ratio | 13 |  |
| `lexical.token_count` | 1505 | tokens | 1505 |  |
| `lexical.type_count` | 669 | types | 669 |  |
| `lexical.type_token_ratio` | 0.4445 | ratio | 1505 |  |
| `lexical.mattr` | 0.8451 | ratio | 1505 |  |
| `lexical.mtld` | 137.3553 | tokens/factor | 1505 |  |
| `lexical.hapax_ratio` | 0.3243 | ratio | 1505 |  |
| `repetition.repeated_content_word_types` | 109 | types | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "one"}, {"count": 10, "word": "still"}, {"count": 9, "word": "every"}, {"count": 9, "word": "night"}, {"count": 9, "word": "us"}, {"count": 7, "word": "seemed"}, {"count": 7, "word": "though"}, {"count": 6, "word": "jet"}, {"count": 6, "word": "like"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "days"}, {"count": 5, "word": "time"}, {"count": 4, "word": "ahab"}, {"count": 4, "word": "along"}, {"count": 4, "word": "cape"}, {"count": 4, "word": "day"}, {"count": 4, "word": "deck"}, {"count": 4, "word": "descried"}, {"count": 4, "word": "long"}, {"count": 4, "word": "man"}] | word-count list | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 39 | ngram types | 1505 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the ship"}, {"count": 3, "n": 2, "ngram": "us on"}, {"count": 2, "n": 3, "ngram": "beckoning us on"}, {"count": 2, "n": 3, "ngram": "of the ship"}, {"count": 2, "n": 3, "ngram": "silvery jet was"}, {"count": 2, "n": 3, "ngram": "to the blast"}, {"count": 2, "n": 2, "ngram": "a lowering"}, {"count": 2, "n": 2, "ngram": "a silvery"}, {"count": 2, "n": 2, "ngram": "along the"}, {"count": 2, "n": 2, "ngram": "and every"}] | ngram-count list | 1505 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0376 | ratio | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.3059 | score | 1503 |  |
| `readability.flesch_kincaid_grade` | 14.3265 | grade | 1503 |  |
| `readability.coleman_liau_index` | 10.3075 | grade | 1503 |  |
| `readability.automated_readability_index` | 16.2135 | grade | 1503 |  |
| `readability.smog_index` | 14.2153 | grade | 47 |  |
| `syntax.clause_marker_rate` | 12.2259 | markers/100 tokens | 1505 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5814 | markers/100 tokens | 1505 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2083 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7292 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0208 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8542 | commas/sentence | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5282 | tokens/100 tokens | 1505 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LII.

Section ID: `s055`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 28 | sentences | 28 |  |
| `sentence.length.mean` | 25.5357 | tokens/sentence | 28 |  |
| `sentence.length.median` | 24 | tokens/sentence | 28 |  |
| `sentence.length.stdev` | 19.0872 | tokens | 28 |  |
| `sentence.length.percentiles` | {"p10": 5.1, "p25": 8.75, "p75": 34.5, "p90": 49.2} | tokens | 28 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 2, "16-20": 2, "21-25": 4, "26-30": 3, "31-40": 4, "41+": 5, "6-10": 5} | sentences | 28 |  |
| `sentence.length.cv` | 0.7475 | ratio | 28 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.1111 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 79.4444 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2222 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.0753 | ratio | 9 |  |
| `lexical.token_count` | 715 | tokens | 715 |  |
| `lexical.type_count` | 375 | types | 375 |  |
| `lexical.type_token_ratio` | 0.5245 | ratio | 715 |  |
| `lexical.mattr` | 0.8392 | ratio | 715 |  |
| `lexical.mtld` | 125.7799 | tokens/factor | 715 |  |
| `lexical.hapax_ratio` | 0.3902 | ratio | 715 |  |
| `repetition.repeated_content_word_types` | 46 | types | 362 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "ship"}, {"count": 4, "word": "round"}, {"count": 4, "word": "seemed"}, {"count": 4, "word": "us"}, {"count": 4, "word": "world"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "far"}, {"count": 3, "word": "home"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "sight"}, {"count": 3, "word": "though"}, {"count": 3, "word": "time"}, {"count": 3, "word": "wind"}, {"count": 2, "word": "address"}, {"count": 2, "word": "ahoy"}, {"count": 2, "word": "albatross"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "away"}, {"count": 2, "word": "bound"}, {"count": 2, "word": "cruising"}] | word-count list | 362 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 16 | ngram types | 715 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "round the world"}, {"count": 3, "n": 2, "ngram": "round the"}, {"count": 3, "n": 2, "ngram": "sea and"}, {"count": 3, "n": 2, "ngram": "the world"}, {"count": 2, "n": 3, "ngram": "tell them to"}, {"count": 2, "n": 3, "ngram": "them to address"}, {"count": 2, "n": 2, "ngram": "a good"}, {"count": 2, "n": 2, "ngram": "his trumpet"}, {"count": 2, "n": 2, "ngram": "like the"}, {"count": 2, "n": 2, "ngram": "tell them"}] | ngram-count list | 715 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0359 | ratio | 362 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.6346 | score | 715 |  |
| `readability.flesch_kincaid_grade` | 11.2413 | grade | 715 |  |
| `readability.coleman_liau_index` | 9.4148 | grade | 715 |  |
| `readability.automated_readability_index` | 12.9036 | grade | 715 |  |
| `readability.smog_index` | 11.133 | grade | 27 | SMOG is unreliable with fewer than 30 sentences (found 27) |
| `syntax.clause_marker_rate` | 9.5105 | markers/100 tokens | 715 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6154 | markers/100 tokens | 715 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1071 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7857 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1071 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9643 | commas/sentence | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3986 | tokens/100 tokens | 715 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LIII.

Section ID: `s056`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 52 | sentences | 52 |  |
| `sentence.length.mean` | 31 | tokens/sentence | 52 |  |
| `sentence.length.median` | 28 | tokens/sentence | 52 |  |
| `sentence.length.stdev` | 20.6193 | tokens | 52 |  |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 17.5, "p75": 43.0, "p90": 48.9} | tokens | 52 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 8, "16-20": 5, "21-25": 5, "26-30": 7, "31-40": 8, "41+": 15, "6-10": 1} | sentences | 52 |  |
| `sentence.length.cv` | 0.6651 | ratio | 52 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 5.2 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 161.2 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0089 | ratio | 10 |  |
| `lexical.token_count` | 1612 | tokens | 1612 |  |
| `lexical.type_count` | 648 | types | 648 |  |
| `lexical.type_token_ratio` | 0.402 | ratio | 1612 |  |
| `lexical.mattr` | 0.8408 | ratio | 1612 |  |
| `lexical.mtld` | 114.4491 | tokens/factor | 1612 |  |
| `lexical.hapax_ratio` | 0.2754 | ratio | 1612 |  |
| `repetition.repeated_content_word_types` | 122 | types | 776 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "two"}, {"count": 7, "word": "like"}, {"count": 6, "word": "captain"}, {"count": 6, "word": "english"}, {"count": 6, "word": "never"}, {"count": 6, "word": "one"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "hold"}, {"count": 5, "word": "much"}, {"count": 5, "word": "other's"}, {"count": 5, "word": "perhaps"}, {"count": 5, "word": "say"}, {"count": 5, "word": "ships"}, {"count": 5, "word": "sort"}, {"count": 5, "word": "whalers"}, {"count": 5, "word": "whaling"}, {"count": 5, "word": "will"}, {"count": 4, "word": "case"}, {"count": 4, "word": "cruising-ground"}, {"count": 4, "word": "even"}] | word-count list | 776 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 72 | ngram types | 1612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "each other's"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "the case"}, {"count": 4, "n": 2, "ngram": "the english"}, {"count": 3, "n": 2, "ngram": "on board"}, {"count": 3, "n": 2, "ngram": "the captain"}, {"count": 3, "n": 2, "ngram": "the two"}, {"count": 2, "n": 3, "ngram": "a sort of"}, {"count": 2, "n": 3, "ngram": "be hard to"}, {"count": 2, "n": 3, "ngram": "crossing each other's"}] | ngram-count list | 1612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0438 | ratio | 776 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.1708 | score | 1612 |  |
| `readability.flesch_kincaid_grade` | 14.5322 | grade | 1612 |  |
| `readability.coleman_liau_index` | 10.4166 | grade | 1612 |  |
| `readability.automated_readability_index` | 16.1241 | grade | 1612 |  |
| `readability.smog_index` | 14.2997 | grade | 51 |  |
| `syntax.clause_marker_rate` | 10.732 | markers/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1563 | markers/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1538 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5962 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0577 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0192 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8654 | commas/sentence | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.737 | tokens/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LIV.

Section ID: `s057`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 304 | sentences | 304 |  |
| `sentence.length.mean` | 26.1711 | tokens/sentence | 304 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 304 |  |
| `sentence.length.stdev` | 22.4427 | tokens | 304 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 35.25, "p90": 54.7} | tokens | 304 |  |
| `sentence.length.histogram` | {"0-5": 34, "11-15": 31, "16-20": 35, "21-25": 30, "26-30": 22, "31-40": 46, "41+": 57, "6-10": 49} | sentences | 304 |  |
| `sentence.length.cv` | 0.8575 | ratio | 304 |  |
| `paragraph.count` | 113 | paragraphs | 113 |  |
| `paragraph.sentence_count.mean` | 2.6903 | sentences/paragraph | 113 |  |
| `paragraph.word_count.mean` | 70.4071 | tokens/paragraph | 113 |  |
| `paragraph.dialogue_tagged_ratio` | 0.9381 | ratio | 113 |  |
| `dialogue.character_ratio` | 0.1823 | ratio | 113 |  |
| `lexical.token_count` | 7956 | tokens | 7956 |  |
| `lexical.type_count` | 2189 | types | 2189 |  |
| `lexical.type_token_ratio` | 0.2751 | ratio | 7956 |  |
| `lexical.mattr` | 0.8258 | ratio | 7956 |  |
| `lexical.mtld` | 113.4877 | tokens/factor | 7956 |  |
| `lexical.hapax_ratio` | 0.1835 | ratio | 7956 |  |
| `repetition.repeated_content_word_types` | 615 | types | 3899 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 37, "word": "steelkilt"}, {"count": 36, "word": "captain"}, {"count": 30, "word": "gentlemen"}, {"count": 29, "word": "now"}, {"count": 25, "word": "one"}, {"count": 24, "word": "upon"}, {"count": 23, "word": "ye"}, {"count": 22, "word": "lakeman"}, {"count": 21, "word": "radney"}, {"count": 19, "word": "man"}, {"count": 19, "word": "men"}, {"count": 19, "word": "ship"}, {"count": 19, "word": "two"}, {"count": 18, "word": "don"}, {"count": 18, "word": "like"}, {"count": 17, "word": "mate"}, {"count": 17, "word": "said"}, {"count": 16, "word": "still"}, {"count": 15, "word": "three"}, {"count": 14, "word": "deck"}] | word-count list | 3899 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 502 | ngram types | 7956 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 27, "n": 2, "ngram": "the captain"}, {"count": 16, "n": 2, "ngram": "the lakeman"}, {"count": 15, "n": 2, "ngram": "the ship"}, {"count": 14, "n": 2, "ngram": "the mate"}, {"count": 10, "n": 2, "ngram": "one of"}, {"count": 10, "n": 2, "ngram": "upon the"}, {"count": 9, "n": 2, "ngram": "the deck"}, {"count": 9, "n": 2, "ngram": "the forecastle"}, {"count": 9, "n": 2, "ngram": "the pumps"}, {"count": 9, "n": 2, "ngram": "turn to"}] | ngram-count list | 7956 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.038 | ratio | 3899 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.9639 | score | 7954 |  |
| `readability.flesch_kincaid_grade` | 11.8277 | grade | 7954 |  |
| `readability.coleman_liau_index` | 9.1038 | grade | 7954 |  |
| `readability.automated_readability_index` | 12.7944 | grade | 7954 |  |
| `readability.smog_index` | 12.8049 | grade | 297 |  |
| `syntax.clause_marker_rate` | 9.6405 | markers/100 tokens | 7956 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.909 | markers/100 tokens | 7956 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1579 | ratio | 304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4375 | ratio | 304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0987 | ratio | 304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.125 | ratio | 304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3322 | commas/sentence | 304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4832 | tokens/100 tokens | 7956 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LV.

Section ID: `s058`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 70 | sentences | 70 |  |
| `sentence.length.mean` | 26.9286 | tokens/sentence | 70 |  |
| `sentence.length.median` | 24 | tokens/sentence | 70 |  |
| `sentence.length.stdev` | 14.0115 | tokens | 70 |  |
| `sentence.length.percentiles` | {"p10": 13.0, "p25": 18.0, "p75": 34.75, "p90": 44.2} | tokens | 70 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 6, "16-20": 16, "21-25": 13, "26-30": 9, "31-40": 10, "41+": 11, "6-10": 3} | sentences | 70 |  |
| `sentence.length.cv` | 0.5203 | ratio | 70 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 4.6667 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 125.6667 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0523 | ratio | 15 |  |
| `lexical.token_count` | 1885 | tokens | 1885 |  |
| `lexical.type_count` | 757 | types | 757 |  |
| `lexical.type_token_ratio` | 0.4016 | ratio | 1885 |  |
| `lexical.mattr` | 0.8185 | ratio | 1885 |  |
| `lexical.mtld` | 107.7497 | tokens/factor | 1885 |  |
| `lexical.hapax_ratio` | 0.2865 | ratio | 1885 |  |
| `repetition.repeated_content_word_types` | 140 | types | 951 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 32, "word": "whale"}, {"count": 16, "word": "one"}, {"count": 10, "word": "like"}, {"count": 9, "word": "leviathan"}, {"count": 9, "word": "whales"}, {"count": 8, "word": "old"}, {"count": 7, "word": "may"}, {"count": 7, "word": "picture"}, {"count": 6, "word": "scientific"}, {"count": 5, "word": "even"}, {"count": 5, "word": "great"}, {"count": 5, "word": "pictures"}, {"count": 5, "word": "us"}, {"count": 4, "word": "book"}, {"count": 4, "word": "captain"}, {"count": 4, "word": "curious"}, {"count": 4, "word": "eye"}, {"count": 4, "word": "living"}, {"count": 4, "word": "man"}, {"count": 4, "word": "portrait"}] | word-count list | 951 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 97 | ngram types | 1885 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "pictures of"}, {"count": 4, "n": 3, "ngram": "of the whale"}, {"count": 4, "n": 2, "ngram": "may be"}, {"count": 4, "n": 2, "ngram": "picture of"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 3, "n": 3, "ngram": "it may be"}, {"count": 3, "n": 3, "ngram": "pictures of the"}, {"count": 3, "n": 3, "ngram": "purporting to be"}] | ngram-count list | 1885 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0473 | ratio | 951 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.535 | score | 1880 |  |
| `readability.flesch_kincaid_grade` | 13.1617 | grade | 1880 |  |
| `readability.coleman_liau_index` | 10.3116 | grade | 1880 |  |
| `readability.automated_readability_index` | 13.7974 | grade | 1880 |  |
| `readability.smog_index` | 14.5546 | grade | 70 |  |
| `syntax.clause_marker_rate` | 8.7003 | markers/100 tokens | 1885 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8727 | markers/100 tokens | 1885 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4429 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0571 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0286 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1571 | commas/sentence | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7507 | tokens/100 tokens | 1885 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LVI.

Section ID: `s059`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 40 | sentences | 40 |  |
| `sentence.length.mean` | 32.6 | tokens/sentence | 40 |  |
| `sentence.length.median` | 29 | tokens/sentence | 40 |  |
| `sentence.length.stdev` | 17.2073 | tokens | 40 |  |
| `sentence.length.percentiles` | {"p10": 10.9, "p25": 17.75, "p75": 45.25, "p90": 54.1} | tokens | 40 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 5, "16-20": 3, "21-25": 6, "26-30": 3, "31-40": 3, "41+": 16, "6-10": 4} | sentences | 40 |  |
| `sentence.length.cv` | 0.5278 | ratio | 40 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 4.4444 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 144.8889 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.0018 | ratio | 9 |  |
| `lexical.token_count` | 1304 | tokens | 1304 |  |
| `lexical.type_count` | 575 | types | 575 |  |
| `lexical.type_token_ratio` | 0.441 | ratio | 1304 |  |
| `lexical.mattr` | 0.7922 | ratio | 1304 |  |
| `lexical.mtld` | 82.5225 | tokens/factor | 1304 |  |
| `lexical.hapax_ratio` | 0.3298 | ratio | 1304 |  |
| `repetition.repeated_content_word_types` | 90 | types | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "whale"}, {"count": 8, "word": "one"}, {"count": 8, "word": "sea"}, {"count": 7, "word": "like"}, {"count": 6, "word": "boat"}, {"count": 6, "word": "right"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "whales"}, {"count": 5, "word": "engravings"}, {"count": 5, "word": "french"}, {"count": 5, "word": "pictures"}, {"count": 5, "word": "ship"}, {"count": 5, "word": "sperm"}, {"count": 4, "word": "black"}, {"count": 4, "word": "garnery"}, {"count": 4, "word": "great"}, {"count": 4, "word": "scenes"}, {"count": 4, "word": "though"}, {"count": 4, "word": "whaling"}, {"count": 3, "word": "act"}] | word-count list | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 56 | ngram types | 1304 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "right whale"}, {"count": 4, "n": 2, "ngram": "like a"}, {"count": 4, "n": 2, "ngram": "the ship"}, {"count": 4, "n": 2, "ngram": "the whale"}, {"count": 4, "n": 2, "ngram": "whaling scenes"}, {"count": 3, "n": 3, "ngram": "in the act"}, {"count": 3, "n": 3, "ngram": "of the whale"}, {"count": 3, "n": 3, "ngram": "the act of"}, {"count": 3, "n": 2, "ngram": "act of"}, {"count": 3, "n": 2, "ngram": "of whales"}] | ngram-count list | 1304 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0429 | ratio | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.705 | score | 1304 |  |
| `readability.flesch_kincaid_grade` | 15.1226 | grade | 1304 |  |
| `readability.coleman_liau_index` | 10.5952 | grade | 1304 |  |
| `readability.automated_readability_index` | 16.7404 | grade | 1304 |  |
| `readability.smog_index` | 15.214 | grade | 40 |  |
| `syntax.clause_marker_rate` | 8.2055 | markers/100 tokens | 1304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0675 | markers/100 tokens | 1304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.625 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.025 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.575 | commas/sentence | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4571 | tokens/100 tokens | 1304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LVII.

Section ID: `s060`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 31 | sentences | 31 |  |
| `sentence.length.mean` | 30.4194 | tokens/sentence | 31 |  |
| `sentence.length.median` | 26 | tokens/sentence | 31 |  |
| `sentence.length.stdev` | 17.7433 | tokens | 31 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 17.5, "p75": 38.5, "p90": 57.0} | tokens | 31 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 3, "16-20": 2, "21-25": 4, "26-30": 6, "31-40": 5, "41+": 7, "6-10": 4} | sentences | 31 |  |
| `sentence.length.cv` | 0.5833 | ratio | 31 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 2.5833 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 78.5833 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.0028 | ratio | 12 |  |
| `lexical.token_count` | 943 | tokens | 943 |  |
| `lexical.type_count` | 481 | types | 481 |  |
| `lexical.type_token_ratio` | 0.5101 | ratio | 943 |  |
| `lexical.mattr` | 0.8112 | ratio | 943 |  |
| `lexical.mtld` | 99.7834 | tokens/factor | 943 |  |
| `lexical.hapax_ratio` | 0.403 | ratio | 943 |  |
| `repetition.repeated_content_word_types` | 51 | types | 486 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "whales"}, {"count": 8, "word": "will"}, {"count": 6, "word": "savage"}, {"count": 4, "word": "see"}, {"count": 4, "word": "stump"}, {"count": 3, "word": "boats"}, {"count": 3, "word": "old"}, {"count": 3, "word": "one"}, {"count": 3, "word": "three"}, {"count": 3, "word": "whale"}, {"count": 2, "word": "beyond"}, {"count": 2, "word": "bit"}, {"count": 2, "word": "broken"}, {"count": 2, "word": "carve"}, {"count": 2, "word": "come"}, {"count": 2, "word": "defined"}, {"count": 2, "word": "ever"}, {"count": 2, "word": "first"}, {"count": 2, "word": "full"}, {"count": 2, "word": "great"}] | word-count list | 486 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 943 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "you will"}, {"count": 3, "n": 2, "ngram": "of whales"}, {"count": 2, "n": 3, "ngram": "a bit of"}, {"count": 2, "n": 3, "ngram": "one of the"}, {"count": 2, "n": 3, "ngram": "you must be"}, {"count": 2, "n": 3, "ngram": "you will see"}, {"count": 2, "n": 2, "ngram": "a bit"}, {"count": 2, "n": 2, "ngram": "a savage"}, {"count": 2, "n": 2, "ngram": "bit of"}, {"count": 2, "n": 2, "ngram": "must be"}] | ngram-count list | 943 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0412 | ratio | 486 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.6528 | score | 943 |  |
| `readability.flesch_kincaid_grade` | 14.7006 | grade | 943 |  |
| `readability.coleman_liau_index` | 10.9935 | grade | 943 |  |
| `readability.automated_readability_index` | 16.5031 | grade | 943 |  |
| `readability.smog_index` | 14.9293 | grade | 30 |  |
| `syntax.clause_marker_rate` | 11.0286 | markers/100 tokens | 943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.772 | markers/100 tokens | 943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.129 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7742 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0645 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1613 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1665 | tokens/100 tokens | 943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LVIII.

Section ID: `s061`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 30 | sentences | 30 |  |
| `sentence.length.mean` | 33.6333 | tokens/sentence | 30 |  |
| `sentence.length.median` | 25 | tokens/sentence | 30 |  |
| `sentence.length.stdev` | 28.4482 | tokens | 30 |  |
| `sentence.length.percentiles` | {"p10": 9.9, "p25": 19.0, "p75": 44.5, "p90": 57.1} | tokens | 30 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 5, "21-25": 5, "26-30": 3, "31-40": 3, "41+": 9, "6-10": 2} | sentences | 30 |  |
| `sentence.length.cv` | 0.8458 | ratio | 30 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 2.3077 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 77.6154 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0027 | ratio | 13 |  |
| `lexical.token_count` | 1009 | tokens | 1009 |  |
| `lexical.type_count` | 482 | types | 482 |  |
| `lexical.type_token_ratio` | 0.4777 | ratio | 1009 |  |
| `lexical.mattr` | 0.8045 | ratio | 1009 |  |
| `lexical.mtld` | 96.5277 | tokens/factor | 1009 |  |
| `lexical.hapax_ratio` | 0.3598 | ratio | 1009 |  |
| `repetition.repeated_content_word_types` | 58 | types | 520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "sea"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "ocean"}, {"count": 6, "word": "though"}, {"count": 5, "word": "brit"}, {"count": 5, "word": "consider"}, {"count": 5, "word": "creatures"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "one"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "even"}, {"count": 4, "word": "land"}, {"count": 4, "word": "like"}, {"count": 4, "word": "man"}, {"count": 4, "word": "side"}, {"count": 4, "word": "vast"}, {"count": 3, "word": "may"}, {"count": 3, "word": "right"}, {"count": 3, "word": "ships"}, {"count": 3, "word": "will"}] | word-count list | 520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 39 | ngram types | 1009 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 3, "ngram": "of the sea"}, {"count": 4, "n": 3, "ngram": "the sea and"}, {"count": 4, "n": 2, "ngram": "sea and"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 2, "ngram": "for ever"}, {"count": 3, "n": 2, "ngram": "the land"}, {"count": 2, "n": 3, "ngram": "a miracle upon"}, {"count": 2, "n": 3, "ngram": "and the land"}, {"count": 2, "n": 3, "ngram": "creatures of the"}] | ngram-count list | 1009 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0654 | ratio | 520 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.0843 | score | 1007 |  |
| `readability.flesch_kincaid_grade` | 15.3185 | grade | 1007 |  |
| `readability.coleman_liau_index` | 10.2017 | grade | 1007 |  |
| `readability.automated_readability_index` | 17.4428 | grade | 1007 |  |
| `readability.smog_index` | 14.3559 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 11.9921 | markers/100 tokens | 1009 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.6492 | markers/100 tokens | 1009 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0667 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5667 | commas/sentence | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4866 | tokens/100 tokens | 1009 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LIX.

Section ID: `s062`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 31 | sentences | 31 |  |
| `sentence.length.mean` | 29.6774 | tokens/sentence | 31 |  |
| `sentence.length.median` | 27 | tokens/sentence | 31 |  |
| `sentence.length.stdev` | 18.0383 | tokens | 31 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 16.5, "p75": 42.5, "p90": 52.0} | tokens | 31 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 6, "21-25": 1, "26-30": 3, "31-40": 5, "41+": 9, "6-10": 3} | sentences | 31 |  |
| `sentence.length.cv` | 0.6078 | ratio | 31 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 2.2143 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 65.7143 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.0592 | ratio | 14 |  |
| `lexical.token_count` | 920 | tokens | 920 |  |
| `lexical.type_count` | 465 | types | 465 |  |
| `lexical.type_token_ratio` | 0.5054 | ratio | 920 |  |
| `lexical.mattr` | 0.8358 | ratio | 920 |  |
| `lexical.mtld` | 121.8411 | tokens/factor | 920 |  |
| `lexical.hapax_ratio` | 0.3815 | ratio | 920 |  |
| `repetition.repeated_content_word_types` | 58 | types | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "whale"}, {"count": 5, "word": "one"}, {"count": 5, "word": "seen"}, {"count": 5, "word": "white"}, {"count": 4, "word": "food"}, {"count": 4, "word": "slowly"}, {"count": 4, "word": "squid"}, {"count": 4, "word": "still"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "arms"}, {"count": 3, "word": "daggoo"}, {"count": 3, "word": "dick"}, {"count": 3, "word": "great"}, {"count": 3, "word": "mass"}, {"count": 3, "word": "moby"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "water"}, {"count": 2, "word": "beheld"}, {"count": 2, "word": "bishop"}] | word-count list | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "moby dick"}, {"count": 3, "n": 2, "ngram": "the sperm"}, {"count": 3, "n": 2, "ngram": "the white"}, {"count": 2, "n": 3, "ngram": "on the water"}, {"count": 2, "n": 3, "ngram": "the sperm whale"}, {"count": 2, "n": 3, "ngram": "the white whale"}, {"count": 2, "n": 2, "ngram": "be seen"}, {"count": 2, "n": 2, "ngram": "higher and"}, {"count": 2, "n": 2, "ngram": "in length"}, {"count": 2, "n": 2, "ngram": "it slowly"}] | ngram-count list | 920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0295 | ratio | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.7205 | score | 920 |  |
| `readability.flesch_kincaid_grade` | 13.697 | grade | 920 |  |
| `readability.coleman_liau_index` | 10.3657 | grade | 920 |  |
| `readability.automated_readability_index` | 15.1669 | grade | 920 |  |
| `readability.smog_index` | 13.9877 | grade | 31 |  |
| `syntax.clause_marker_rate` | 9.0217 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1304 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1935 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8387 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0645 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.129 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5484 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3913 | tokens/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LX.

Section ID: `s063`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 43 | tokens/sentence | 34 |  |
| `sentence.length.median` | 36 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 28.6921 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 11.3, "p25": 20.0, "p75": 67.25, "p90": 80.7} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 4, "16-20": 3, "21-25": 0, "26-30": 1, "31-40": 10, "41+": 13, "6-10": 1} | sentences | 34 |  |
| `sentence.length.cv` | 0.6673 | ratio | 34 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 3.0909 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 132.9091 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.0027 | ratio | 11 |  |
| `lexical.token_count` | 1462 | tokens | 1462 |  |
| `lexical.type_count` | 605 | types | 605 |  |
| `lexical.type_token_ratio` | 0.4138 | ratio | 1462 |  |
| `lexical.mattr` | 0.8035 | ratio | 1462 |  |
| `lexical.mtld` | 84.2216 | tokens/factor | 1462 |  |
| `lexical.hapax_ratio` | 0.2982 | ratio | 1462 |  |
| `repetition.repeated_content_word_types` | 99 | types | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "boat"}, {"count": 15, "word": "line"}, {"count": 9, "word": "one"}, {"count": 8, "word": "like"}, {"count": 7, "word": "will"}, {"count": 6, "word": "hemp"}, {"count": 6, "word": "tub"}, {"count": 5, "word": "end"}, {"count": 5, "word": "much"}, {"count": 5, "word": "though"}, {"count": 4, "word": "almost"}, {"count": 4, "word": "common"}, {"count": 4, "word": "entire"}, {"count": 4, "word": "every"}, {"count": 4, "word": "first"}, {"count": 4, "word": "harpoon"}, {"count": 4, "word": "rope"}, {"count": 4, "word": "seated"}, {"count": 4, "word": "two"}, {"count": 4, "word": "used"}] | word-count list | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 62 | ngram types | 1462 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the boat"}, {"count": 11, "n": 2, "ngram": "the line"}, {"count": 4, "n": 3, "ngram": "of the boat"}, {"count": 4, "n": 3, "ngram": "of the line"}, {"count": 4, "n": 2, "ngram": "the tub"}, {"count": 3, "n": 3, "ngram": "attached to the"}, {"count": 3, "n": 3, "ngram": "the lower end"}, {"count": 3, "n": 2, "ngram": "attached to"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "line is"}] | ngram-count list | 1462 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0474 | ratio | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.1254 | score | 1462 |  |
| `readability.flesch_kincaid_grade` | 18.4845 | grade | 1462 |  |
| `readability.coleman_liau_index` | 9.7223 | grade | 1462 |  |
| `readability.automated_readability_index` | 21.0653 | grade | 1462 |  |
| `readability.smog_index` | 15.2477 | grade | 34 |  |
| `syntax.clause_marker_rate` | 10.6703 | markers/100 tokens | 1462 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3092 | markers/100 tokens | 1462 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.5 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8235 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0588 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2353 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6416 | tokens/100 tokens | 1462 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXI.

Section ID: `s064`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 80 | sentences | 80 |  |
| `sentence.length.mean` | 24.6125 | tokens/sentence | 80 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 80 |  |
| `sentence.length.stdev` | 16.7567 | tokens | 80 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 11.0, "p75": 35.0, "p90": 48.2} | tokens | 80 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 10, "16-20": 9, "21-25": 10, "26-30": 7, "31-40": 10, "41+": 16, "6-10": 7} | sentences | 80 |  |
| `sentence.length.cv` | 0.6808 | ratio | 80 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 3.2 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 78.76 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0.44 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.0757 | ratio | 25 |  |
| `lexical.token_count` | 1969 | tokens | 1969 |  |
| `lexical.type_count` | 818 | types | 818 |  |
| `lexical.type_token_ratio` | 0.4154 | ratio | 1969 |  |
| `lexical.mattr` | 0.8203 | ratio | 1969 |  |
| `lexical.mtld` | 107.6678 | tokens/factor | 1969 |  |
| `lexical.hapax_ratio` | 0.293 | ratio | 1969 |  |
| `repetition.repeated_content_word_types` | 163 | types | 1025 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "whale"}, {"count": 14, "word": "like"}, {"count": 14, "word": "stubb"}, {"count": 11, "word": "now"}, {"count": 10, "word": "boat"}, {"count": 9, "word": "start"}, {"count": 8, "word": "line"}, {"count": 7, "word": "air"}, {"count": 7, "word": "sea"}, {"count": 6, "word": "every"}, {"count": 6, "word": "part"}, {"count": 6, "word": "water"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "fish"}, {"count": 5, "word": "pipe"}, {"count": 4, "word": "back"}, {"count": 4, "word": "head"}, {"count": 4, "word": "last"}, {"count": 4, "word": "red"}, {"count": 4, "word": "round"}] | word-count list | 1025 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 74 | ngram types | 1969 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the whale"}, {"count": 9, "n": 2, "ngram": "start her"}, {"count": 7, "n": 2, "ngram": "the boat"}, {"count": 6, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "the line"}, {"count": 4, "n": 2, "ngram": "his pipe"}, {"count": 4, "n": 2, "ngram": "the air"}, {"count": 3, "n": 3, "ngram": "part of the"}, {"count": 3, "n": 2, "ngram": "air and"}] | ngram-count list | 1969 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0498 | ratio | 1025 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.1027 | score | 1965 |  |
| `readability.flesch_kincaid_grade` | 10.9952 | grade | 1965 |  |
| `readability.coleman_liau_index` | 9.1634 | grade | 1965 |  |
| `readability.automated_readability_index` | 12.1035 | grade | 1965 |  |
| `readability.smog_index` | 11.637 | grade | 78 |  |
| `syntax.clause_marker_rate` | 8.583 | markers/100 tokens | 1969 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7075 | markers/100 tokens | 1969 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0625 | commas/sentence | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9807 | tokens/100 tokens | 1969 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXII.

Section ID: `s065`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 15 | sentences | 15 |  |
| `sentence.length.mean` | 37.8667 | tokens/sentence | 15 |  |
| `sentence.length.median` | 36 | tokens/sentence | 15 |  |
| `sentence.length.stdev` | 26.204 | tokens | 15 |  |
| `sentence.length.percentiles` | {"p10": 11.8, "p25": 21.5, "p75": 40.0, "p90": 73.4} | tokens | 15 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 2, "21-25": 0, "26-30": 3, "31-40": 4, "41+": 4, "6-10": 1} | sentences | 15 |  |
| `sentence.length.cv` | 0.692 | ratio | 15 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 94.6667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.0097 | ratio | 6 |  |
| `lexical.token_count` | 568 | tokens | 568 |  |
| `lexical.type_count` | 275 | types | 275 |  |
| `lexical.type_token_ratio` | 0.4842 | ratio | 568 |  |
| `lexical.mattr` | 0.7926 | ratio | 568 |  |
| `lexical.mtld` | 78.8246 | tokens/factor | 568 |  |
| `lexical.hapax_ratio` | 0.3486 | ratio | 568 |  |
| `repetition.repeated_content_word_types` | 32 | types | 257 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "dart"}, {"count": 6, "word": "harpooneer"}, {"count": 5, "word": "one"}, {"count": 5, "word": "wonder"}, {"count": 3, "word": "expected"}, {"count": 3, "word": "headsman"}, {"count": 3, "word": "now"}, {"count": 3, "word": "oar"}, {"count": 3, "word": "whale"}, {"count": 3, "word": "whalemen"}, {"count": 2, "word": "boat"}, {"count": 2, "word": "body"}, {"count": 2, "word": "bows"}, {"count": 2, "word": "chase"}, {"count": 2, "word": "feet"}, {"count": 2, "word": "first"}, {"count": 2, "word": "fish"}, {"count": 2, "word": "fishery"}, {"count": 2, "word": "four"}, {"count": 2, "word": "half"}] | word-count list | 257 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 568 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "no wonder"}, {"count": 4, "n": 3, "ngram": "no wonder that"}, {"count": 4, "n": 2, "ngram": "the harpooneer"}, {"count": 4, "n": 2, "ngram": "wonder that"}, {"count": 3, "n": 2, "ngram": "dart the"}, {"count": 3, "n": 2, "ngram": "the dart"}, {"count": 3, "n": 2, "ngram": "the headsman"}, {"count": 3, "n": 2, "ngram": "the whale"}, {"count": 2, "n": 3, "ngram": "in the bows"}, {"count": 2, "n": 3, "ngram": "is expected to"}] | ngram-count list | 568 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0311 | ratio | 257 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.8623 | score | 568 |  |
| `readability.flesch_kincaid_grade` | 16.1301 | grade | 568 |  |
| `readability.coleman_liau_index` | 9.1744 | grade | 568 |  |
| `readability.automated_readability_index` | 18.1345 | grade | 568 |  |
| `readability.smog_index` | 15.5579 | grade | 15 | SMOG is unreliable with fewer than 30 sentences (found 15) |
| `syntax.clause_marker_rate` | 10.0352 | markers/100 tokens | 568 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8732 | markers/100 tokens | 568 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8 | commas/sentence | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7042 | tokens/100 tokens | 568 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXIII.

Section ID: `s066`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 26.3333 | tokens/sentence | 18 |  |
| `sentence.length.median` | 25.5 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 15.8465 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 12.75, "p75": 39.75, "p90": 49.9} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 2, "21-25": 1, "26-30": 3, "31-40": 2, "41+": 4, "6-10": 2} | sentences | 18 |  |
| `sentence.length.cv` | 0.6018 | ratio | 18 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 79 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 474 | tokens | 474 |  |
| `lexical.type_count` | 251 | types | 251 |  |
| `lexical.type_token_ratio` | 0.5295 | ratio | 474 |  |
| `lexical.mattr` | 0.8191 | ratio | 474 |  |
| `lexical.mtld` | 91.5112 | tokens/factor | 474 |  |
| `lexical.hapax_ratio` | 0.3924 | ratio | 474 |  |
| `repetition.repeated_content_word_types` | 26 | types | 237 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "line"}, {"count": 5, "word": "second"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "iron"}, {"count": 4, "word": "one"}, {"count": 3, "word": "boat"}, {"count": 3, "word": "crotch"}, {"count": 3, "word": "first"}, {"count": 3, "word": "harpoons"}, {"count": 3, "word": "must"}, {"count": 3, "word": "two"}, {"count": 2, "word": "becomes"}, {"count": 2, "word": "connected"}, {"count": 2, "word": "dangling"}, {"count": 2, "word": "grow"}, {"count": 2, "word": "however"}, {"count": 2, "word": "instantly"}, {"count": 2, "word": "irons"}, {"count": 2, "word": "making"}, {"count": 2, "word": "may"}] | word-count list | 237 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 15 | ngram types | 474 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the line"}, {"count": 3, "n": 3, "ngram": "the second iron"}, {"count": 3, "n": 2, "ngram": "second iron"}, {"count": 3, "n": 2, "ngram": "the crotch"}, {"count": 3, "n": 2, "ngram": "the first"}, {"count": 3, "n": 2, "ngram": "the second"}, {"count": 2, "n": 3, "ngram": "connected with the"}, {"count": 2, "n": 3, "ngram": "second iron is"}, {"count": 2, "n": 3, "ngram": "with the line"}, {"count": 2, "n": 2, "ngram": "connected with"}] | ngram-count list | 474 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0464 | ratio | 237 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.175 | score | 474 |  |
| `readability.flesch_kincaid_grade` | 13.5003 | grade | 474 |  |
| `readability.coleman_liau_index` | 11.1238 | grade | 474 |  |
| `readability.automated_readability_index` | 14.2036 | grade | 474 |  |
| `readability.smog_index` | 15.3964 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 8.2278 | markers/100 tokens | 474 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0084 | markers/100 tokens | 474 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2778 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7222 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8333 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.1646 | tokens/100 tokens | 474 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXIV.

Section ID: `s067`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 138 | sentences | 138 |  |
| `sentence.length.mean` | 21.6232 | tokens/sentence | 138 |  |
| `sentence.length.median` | 14 | tokens/sentence | 138 |  |
| `sentence.length.stdev` | 26.2425 | tokens | 138 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 26.75, "p90": 41.6} | tokens | 138 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 23, "16-20": 18, "21-25": 11, "26-30": 13, "31-40": 9, "41+": 15, "6-10": 27} | sentences | 138 |  |
| `sentence.length.cv` | 1.2136 | ratio | 138 |  |
| `paragraph.count` | 60 | paragraphs | 60 |  |
| `paragraph.sentence_count.mean` | 2.3 | sentences/paragraph | 60 |  |
| `paragraph.word_count.mean` | 49.7333 | tokens/paragraph | 60 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7333 | ratio | 60 |  |
| `dialogue.character_ratio` | 0.3988 | ratio | 60 |  |
| `lexical.token_count` | 2984 | tokens | 2984 |  |
| `lexical.type_count` | 998 | types | 998 |  |
| `lexical.type_token_ratio` | 0.3345 | ratio | 2984 |  |
| `lexical.mattr` | 0.8186 | ratio | 2984 |  |
| `lexical.mtld` | 98.6289 | tokens/factor | 2984 |  |
| `lexical.hapax_ratio` | 0.2195 | ratio | 2984 |  |
| `repetition.repeated_content_word_types` | 238 | types | 1576 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 40, "word": "cook"}, {"count": 23, "word": "de"}, {"count": 20, "word": "dat"}, {"count": 19, "word": "now"}, {"count": 19, "word": "stubb"}, {"count": 18, "word": "go"}, {"count": 18, "word": "one"}, {"count": 18, "word": "whale"}, {"count": 15, "word": "old"}, {"count": 14, "word": "said"}, {"count": 11, "word": "fleece"}, {"count": 11, "word": "sharks"}, {"count": 10, "word": "hear"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "dam"}, {"count": 9, "word": "say"}, {"count": 9, "word": "steak"}, {"count": 8, "word": "dead"}, {"count": 8, "word": "get"}, {"count": 8, "word": "though"}] | word-count list | 1576 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 187 | ngram types | 2984 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the old"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 2, "ngram": "you cook"}, {"count": 5, "n": 2, "ngram": "and though"}, {"count": 5, "n": 2, "ngram": "said stubb"}, {"count": 4, "n": 2, "ngram": "cook and"}, {"count": 4, "n": 2, "ngram": "cook you"}, {"count": 4, "n": 2, "ngram": "dat dam"}, {"count": 4, "n": 2, "ngram": "dat whale"}, {"count": 4, "n": 2, "ngram": "his tongs"}] | ngram-count list | 2984 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1015 | ratio | 1576 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.26 | score | 2982 |  |
| `readability.flesch_kincaid_grade` | 9.0864 | grade | 2982 |  |
| `readability.coleman_liau_index` | 7.8647 | grade | 2982 |  |
| `readability.automated_readability_index` | 9.6438 | grade | 2982 |  |
| `readability.smog_index` | 10.4878 | grade | 135 |  |
| `syntax.clause_marker_rate` | 9.5509 | markers/100 tokens | 2984 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1555 | markers/100 tokens | 2984 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.087 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5942 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2319 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1522 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3551 | commas/sentence | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4075 | tokens/100 tokens | 2984 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXV.

Section ID: `s068`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 38 | sentences | 38 |  |
| `sentence.length.mean` | 26 | tokens/sentence | 38 |  |
| `sentence.length.median` | 21 | tokens/sentence | 38 |  |
| `sentence.length.stdev` | 18.4548 | tokens | 38 |  |
| `sentence.length.percentiles` | {"p10": 8.7, "p25": 14.25, "p75": 33.75, "p90": 45.6} | tokens | 38 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 6, "16-20": 5, "21-25": 4, "26-30": 6, "31-40": 3, "41+": 7, "6-10": 6} | sentences | 38 |  |
| `sentence.length.cv` | 0.7098 | ratio | 38 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 4.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 123.5 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0051 | ratio | 8 |  |
| `lexical.token_count` | 988 | tokens | 988 |  |
| `lexical.type_count` | 446 | types | 446 |  |
| `lexical.type_token_ratio` | 0.4514 | ratio | 988 |  |
| `lexical.mattr` | 0.8259 | ratio | 988 |  |
| `lexical.mtld` | 107.6774 | tokens/factor | 988 |  |
| `lexical.hapax_ratio` | 0.3117 | ratio | 988 |  |
| `repetition.repeated_content_word_types` | 70 | types | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "whale"}, {"count": 6, "word": "dish"}, {"count": 5, "word": "one"}, {"count": 4, "word": "among"}, {"count": 4, "word": "eating"}, {"count": 4, "word": "head"}, {"count": 4, "word": "like"}, {"count": 4, "word": "long"}, {"count": 4, "word": "old"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "balls"}, {"count": 3, "word": "brains"}, {"count": 3, "word": "civilized"}, {"count": 3, "word": "eat"}, {"count": 3, "word": "fat"}, {"count": 3, "word": "fine"}, {"count": 3, "word": "great"}, {"count": 3, "word": "indeed"}, {"count": 3, "word": "light"}, {"count": 3, "word": "look"}] | word-count list | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 988 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the whale"}, {"count": 3, "n": 2, "ngram": "own light"}, {"count": 2, "n": 3, "ngram": "and enlightened gourmand"}, {"count": 2, "n": 3, "ngram": "be more tolerable"}, {"count": 2, "n": 3, "ngram": "civilized and enlightened"}, {"count": 2, "n": 3, "ngram": "it will be"}, {"count": 2, "n": 3, "ngram": "its own light"}, {"count": 2, "n": 3, "ngram": "more tolerable for"}, {"count": 2, "n": 3, "ngram": "of the sea"}, {"count": 2, "n": 3, "ngram": "the whale as"}] | ngram-count list | 988 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0526 | ratio | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.7683 | score | 988 |  |
| `readability.flesch_kincaid_grade` | 11.5215 | grade | 988 |  |
| `readability.coleman_liau_index` | 8.8014 | grade | 988 |  |
| `readability.automated_readability_index` | 12.1882 | grade | 988 |  |
| `readability.smog_index` | 13.0672 | grade | 38 |  |
| `syntax.clause_marker_rate` | 10.9312 | markers/100 tokens | 988 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.3644 | markers/100 tokens | 988 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2368 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5789 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1579 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0263 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8421 | commas/sentence | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6194 | tokens/100 tokens | 988 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXVI.

Section ID: `s069`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 35 | tokens/sentence | 18 |  |
| `sentence.length.median` | 34.5 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 20.2265 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 10.3, "p25": 20.25, "p75": 49.0, "p90": 53.7} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 1, "31-40": 4, "41+": 7, "6-10": 0} | sentences | 18 |  |
| `sentence.length.cv` | 0.5779 | ratio | 18 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 105 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1667 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.0352 | ratio | 6 |  |
| `lexical.token_count` | 630 | tokens | 630 |  |
| `lexical.type_count` | 344 | types | 344 |  |
| `lexical.type_token_ratio` | 0.546 | ratio | 630 |  |
| `lexical.mattr` | 0.8485 | ratio | 630 |  |
| `lexical.mtld` | 137.3136 | tokens/factor | 630 |  |
| `lexical.hapax_ratio` | 0.4143 | ratio | 630 |  |
| `repetition.repeated_content_word_types` | 32 | types | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "sharks"}, {"count": 5, "word": "one"}, {"count": 4, "word": "god"}, {"count": 4, "word": "long"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "hand"}, {"count": 3, "word": "kept"}, {"count": 3, "word": "made"}, {"count": 3, "word": "round"}, {"count": 3, "word": "shark"}, {"count": 3, "word": "two"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "always"}, {"count": 2, "word": "brought"}, {"count": 2, "word": "business"}, {"count": 2, "word": "considerably"}, {"count": 2, "word": "cutting"}, {"count": 2, "word": "general"}, {"count": 2, "word": "hosts"}, {"count": 2, "word": "like"}] | word-count list | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 630 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "on deck"}, {"count": 2, "n": 2, "ngram": "the sharks"}] | ngram-count list | 630 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0283 | ratio | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.9786 | score | 628 |  |
| `readability.flesch_kincaid_grade` | 16.4419 | grade | 628 |  |
| `readability.coleman_liau_index` | 10.2426 | grade | 628 |  |
| `readability.automated_readability_index` | 18.5431 | grade | 628 |  |
| `readability.smog_index` | 15.2872 | grade | 17 | SMOG is unreliable with fewer than 30 sentences (found 17) |
| `syntax.clause_marker_rate` | 9.8413 | markers/100 tokens | 630 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9683 | markers/100 tokens | 630 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8333 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3333 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2222 | tokens/100 tokens | 630 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXVII.

Section ID: `s070`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 19 | sentences | 19 |  |
| `sentence.length.mean` | 38.4211 | tokens/sentence | 19 |  |
| `sentence.length.median` | 36 | tokens/sentence | 19 |  |
| `sentence.length.stdev` | 28.4925 | tokens | 19 |  |
| `sentence.length.percentiles` | {"p10": 10.6, "p25": 20.0, "p75": 45.0, "p90": 59.0} | tokens | 19 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 1, "21-25": 1, "26-30": 1, "31-40": 5, "41+": 7, "6-10": 1} | sentences | 19 |  |
| `sentence.length.cv` | 0.7416 | ratio | 19 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 4.75 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 182.5 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0.0023 | ratio | 4 |  |
| `lexical.token_count` | 730 | tokens | 730 |  |
| `lexical.type_count` | 350 | types | 350 |  |
| `lexical.type_token_ratio` | 0.4795 | ratio | 730 |  |
| `lexical.mattr` | 0.795 | ratio | 730 |  |
| `lexical.mtld` | 90.3331 | tokens/factor | 730 |  |
| `lexical.hapax_ratio` | 0.3466 | ratio | 730 |  |
| `repetition.repeated_content_word_types` | 58 | types | 393 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "whale"}, {"count": 6, "word": "one"}, {"count": 6, "word": "windlass"}, {"count": 5, "word": "blubber"}, {"count": 5, "word": "now"}, {"count": 5, "word": "strip"}, {"count": 4, "word": "called"}, {"count": 4, "word": "end"}, {"count": 4, "word": "every"}, {"count": 4, "word": "great"}, {"count": 4, "word": "hole"}, {"count": 4, "word": "long"}, {"count": 4, "word": "lower"}, {"count": 4, "word": "mass"}, {"count": 3, "word": "body"}, {"count": 3, "word": "cutting"}, {"count": 3, "word": "first"}, {"count": 3, "word": "hands"}, {"count": 3, "word": "heaving"}, {"count": 3, "word": "hook"}] | word-count list | 393 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 730 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "the windlass"}, {"count": 3, "n": 3, "ngram": "end of the"}, {"count": 3, "n": 2, "ngram": "end of"}, {"count": 3, "n": 2, "ngram": "the blubber"}, {"count": 3, "n": 2, "ngram": "the first"}, {"count": 3, "n": 2, "ngram": "the mates"}, {"count": 2, "n": 3, "ngram": "and stubb the"}, {"count": 2, "n": 3, "ngram": "as the blubber"}, {"count": 2, "n": 3, "ngram": "at the windlass"}] | ngram-count list | 730 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0433 | ratio | 393 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.5601 | score | 730 |  |
| `readability.flesch_kincaid_grade` | 16.8679 | grade | 730 |  |
| `readability.coleman_liau_index` | 10.4212 | grade | 730 |  |
| `readability.automated_readability_index` | 19.4014 | grade | 730 |  |
| `readability.smog_index` | 14.0157 | grade | 19 | SMOG is unreliable with fewer than 30 sentences (found 19) |
| `syntax.clause_marker_rate` | 8.3562 | markers/100 tokens | 730 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8767 | markers/100 tokens | 730 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4211 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7895 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0526 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.1053 | commas/sentence | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0548 | tokens/100 tokens | 730 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXVIII.

Section ID: `s071`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 47 | sentences | 47 |  |
| `sentence.length.mean` | 25.4468 | tokens/sentence | 47 |  |
| `sentence.length.median` | 19 | tokens/sentence | 47 |  |
| `sentence.length.stdev` | 19.8417 | tokens | 47 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 11.0, "p75": 31.0, "p90": 57.0} | tokens | 47 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 8, "16-20": 6, "21-25": 4, "26-30": 6, "31-40": 5, "41+": 8, "6-10": 7} | sentences | 47 |  |
| `sentence.length.cv` | 0.7797 | ratio | 47 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 5.2222 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 132.8889 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 1196 | tokens | 1196 |  |
| `lexical.type_count` | 504 | types | 504 |  |
| `lexical.type_token_ratio` | 0.4214 | ratio | 1196 |  |
| `lexical.mattr` | 0.8033 | ratio | 1196 |  |
| `lexical.mtld` | 87.7214 | tokens/factor | 1196 |  |
| `lexical.hapax_ratio` | 0.2943 | ratio | 1196 |  |
| `repetition.repeated_content_word_types` | 82 | types | 569 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "whale"}, {"count": 13, "word": "skin"}, {"count": 7, "word": "like"}, {"count": 6, "word": "blubber"}, {"count": 5, "word": "body"}, {"count": 5, "word": "marks"}, {"count": 5, "word": "say"}, {"count": 5, "word": "sperm"}, {"count": 4, "word": "blood"}, {"count": 4, "word": "found"}, {"count": 4, "word": "great"}, {"count": 4, "word": "man"}, {"count": 4, "word": "may"}, {"count": 4, "word": "rocks"}, {"count": 4, "word": "seem"}, {"count": 4, "word": "substance"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "indian"}, {"count": 3, "word": "isinglass"}, {"count": 3, "word": "one"}] | word-count list | 569 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 1196 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the whale"}, {"count": 9, "n": 2, "ngram": "the skin"}, {"count": 7, "n": 2, "ngram": "skin of"}, {"count": 6, "n": 3, "ngram": "of the whale"}, {"count": 6, "n": 3, "ngram": "skin of the"}, {"count": 6, "n": 3, "ngram": "the skin of"}, {"count": 6, "n": 2, "ngram": "whale is"}, {"count": 5, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "seem to"}, {"count": 3, "n": 3, "ngram": "rare virtue of"}] | ngram-count list | 1196 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0791 | ratio | 569 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.8749 | score | 1196 |  |
| `readability.flesch_kincaid_grade` | 11.7876 | grade | 1196 |  |
| `readability.coleman_liau_index` | 9.4132 | grade | 1196 |  |
| `readability.automated_readability_index` | 12.4215 | grade | 1196 |  |
| `readability.smog_index` | 13.3007 | grade | 47 |  |
| `syntax.clause_marker_rate` | 10.2007 | markers/100 tokens | 1196 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5184 | markers/100 tokens | 1196 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1702 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.617 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0638 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1064 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4043 | commas/sentence | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8361 | tokens/100 tokens | 1196 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXIX.

Section ID: `s072`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 22 | sentences | 22 |  |
| `sentence.length.mean` | 19.6364 | tokens/sentence | 22 |  |
| `sentence.length.median` | 14 | tokens/sentence | 22 |  |
| `sentence.length.stdev` | 18.5853 | tokens | 22 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 5.75, "p75": 30.5, "p90": 34.0} | tokens | 22 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 4, "16-20": 1, "21-25": 1, "26-30": 1, "31-40": 5, "41+": 1, "6-10": 3} | sentences | 22 |  |
| `sentence.length.cv` | 0.9465 | ratio | 22 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 3.1429 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 61.7143 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.0193 | ratio | 7 |  |
| `lexical.token_count` | 432 | tokens | 432 |  |
| `lexical.type_count` | 255 | types | 255 |  |
| `lexical.type_token_ratio` | 0.5903 | ratio | 432 |  |
| `lexical.mattr` | 0.8067 | ratio | 432 |  |
| `lexical.mtld` | 110.6228 | tokens/factor | 432 |  |
| `lexical.hapax_ratio` | 0.4537 | ratio | 432 |  |
| `repetition.repeated_content_word_types` | 25 | types | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "floats"}, {"count": 4, "word": "whale"}, {"count": 4, "word": "white"}, {"count": 3, "word": "body"}, {"count": 3, "word": "fowls"}, {"count": 3, "word": "funeral"}, {"count": 2, "word": "air"}, {"count": 2, "word": "death"}, {"count": 2, "word": "earth"}, {"count": 2, "word": "ghost"}, {"count": 2, "word": "ghosts"}, {"count": 2, "word": "great"}, {"count": 2, "word": "hours"}, {"count": 2, "word": "life"}, {"count": 2, "word": "like"}, {"count": 2, "word": "lost"}, {"count": 2, "word": "mass"}, {"count": 2, "word": "now"}, {"count": 2, "word": "roods"}, {"count": 2, "word": "sharks"}] | word-count list | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8 | ngram types | 432 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "in life"}, {"count": 2, "n": 2, "ngram": "roods of"}, {"count": 2, "n": 2, "ngram": "sharks and"}, {"count": 2, "n": 2, "ngram": "the air"}, {"count": 2, "n": 2, "ngram": "the vast"}, {"count": 2, "n": 2, "ngram": "the whale"}, {"count": 2, "n": 2, "ngram": "the white"}, {"count": 2, "n": 2, "ngram": "upon the"}] | ngram-count list | 432 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0217 | ratio | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.5291 | score | 432 |  |
| `readability.flesch_kincaid_grade` | 9.2765 | grade | 432 |  |
| `readability.coleman_liau_index` | 9.7651 | grade | 432 |  |
| `readability.automated_readability_index` | 10.0738 | grade | 432 |  |
| `readability.smog_index` | 11.2994 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 9.0278 | markers/100 tokens | 432 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2407 | markers/100 tokens | 432 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0455 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7273 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0455 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3182 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3636 | commas/sentence | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1574 | tokens/100 tokens | 432 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXX.

Section ID: `s073`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 25.5882 | tokens/sentence | 34 |  |
| `sentence.length.median` | 20 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 16.4283 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 8.3, "p25": 15.0, "p75": 35.0, "p90": 52.1} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 4, "16-20": 7, "21-25": 4, "26-30": 2, "31-40": 6, "41+": 5, "6-10": 3} | sentences | 34 |  |
| `sentence.length.cv` | 0.642 | ratio | 34 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 2.8333 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 72.5 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.3604 | ratio | 12 |  |
| `lexical.token_count` | 870 | tokens | 870 |  |
| `lexical.type_count` | 456 | types | 456 |  |
| `lexical.type_token_ratio` | 0.5241 | ratio | 870 |  |
| `lexical.mattr` | 0.8448 | ratio | 870 |  |
| `lexical.mtld` | 138.1703 | tokens/factor | 870 |  |
| `lexical.hapax_ratio` | 0.4011 | ratio | 870 |  |
| `repetition.repeated_content_word_types` | 57 | types | 472 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "head"}, {"count": 6, "word": "thou"}, {"count": 6, "word": "whale"}, {"count": 5, "word": "now"}, {"count": 4, "word": "body"}, {"count": 4, "word": "hast"}, {"count": 4, "word": "one"}, {"count": 4, "word": "side"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "better"}, {"count": 3, "word": "calm"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "like"}, {"count": 3, "word": "man"}, {"count": 3, "word": "o"}, {"count": 3, "word": "part"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "sperm"}, {"count": 2, "word": "almost"}] | word-count list | 472 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 18 | ngram types | 870 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "head and"}, {"count": 3, "n": 2, "ngram": "the body"}, {"count": 3, "n": 2, "ngram": "thou hast"}, {"count": 2, "n": 3, "ngram": "thou saw'st the"}, {"count": 2, "n": 2, "ngram": "better man"}, {"count": 2, "n": 2, "ngram": "in mind"}, {"count": 2, "n": 2, "ngram": "leaning over"}, {"count": 2, "n": 2, "ngram": "like a"}, {"count": 2, "n": 2, "ngram": "part of"}, {"count": 2, "n": 2, "ngram": "saw'st the"}] | ngram-count list | 870 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0487 | ratio | 472 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.4912 | score | 870 |  |
| `readability.flesch_kincaid_grade` | 11.7368 | grade | 870 |  |
| `readability.coleman_liau_index` | 10.0101 | grade | 870 |  |
| `readability.automated_readability_index` | 12.9652 | grade | 870 |  |
| `readability.smog_index` | 12.3718 | grade | 34 |  |
| `syntax.clause_marker_rate` | 10.5747 | markers/100 tokens | 870 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0575 | markers/100 tokens | 870 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2059 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7647 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0882 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1471 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0294 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4943 | tokens/100 tokens | 870 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXI.

Section ID: `s074`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 90 | sentences | 90 |  |
| `sentence.length.mean` | 25.0111 | tokens/sentence | 90 |  |
| `sentence.length.median` | 24 | tokens/sentence | 90 |  |
| `sentence.length.stdev` | 16.4205 | tokens | 90 |  |
| `sentence.length.percentiles` | {"p10": 5.9, "p25": 11.25, "p75": 32.0, "p90": 46.2} | tokens | 90 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 9, "16-20": 3, "21-25": 16, "26-30": 12, "31-40": 15, "41+": 13, "6-10": 13} | sentences | 90 |  |
| `sentence.length.cv` | 0.6565 | ratio | 90 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 75.0333 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.0836 | ratio | 30 |  |
| `lexical.token_count` | 2251 | tokens | 2251 |  |
| `lexical.type_count` | 871 | types | 871 |  |
| `lexical.type_token_ratio` | 0.3869 | ratio | 2251 |  |
| `lexical.mattr` | 0.8244 | ratio | 2251 |  |
| `lexical.mtld` | 111.8908 | tokens/factor | 2251 |  |
| `lexical.hapax_ratio` | 0.2692 | ratio | 2251 |  |
| `repetition.repeated_content_word_types` | 183 | types | 1154 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "gabriel"}, {"count": 15, "word": "captain"}, {"count": 14, "word": "ship"}, {"count": 13, "word": "boat"}, {"count": 11, "word": "man"}, {"count": 9, "word": "ahab"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "hand"}, {"count": 8, "word": "mayhew"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "one"}, {"count": 7, "word": "pequod"}, {"count": 6, "word": "jeroboam"}, {"count": 6, "word": "macey"}, {"count": 6, "word": "sea"}, {"count": 6, "word": "soon"}, {"count": 6, "word": "think"}, {"count": 6, "word": "way"}, {"count": 5, "word": "archangel"}] | word-count list | 1154 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 105 | ngram types | 2251 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the ship"}, {"count": 8, "n": 2, "ngram": "the boat"}, {"count": 7, "n": 2, "ngram": "the pequod"}, {"count": 6, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 2, "ngram": "the captain"}, {"count": 5, "n": 2, "ngram": "the jeroboam"}, {"count": 4, "n": 3, "ngram": "the white whale"}, {"count": 4, "n": 2, "ngram": "captain mayhew"}, {"count": 4, "n": 2, "ngram": "the archangel"}, {"count": 4, "n": 2, "ngram": "the jeroboam's"}] | ngram-count list | 2251 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0399 | ratio | 1154 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.3279 | score | 2251 |  |
| `readability.flesch_kincaid_grade` | 12.2439 | grade | 2251 |  |
| `readability.coleman_liau_index` | 10.2355 | grade | 2251 |  |
| `readability.automated_readability_index` | 13.0084 | grade | 2251 |  |
| `readability.smog_index` | 13.4056 | grade | 89 |  |
| `syntax.clause_marker_rate` | 8.7961 | markers/100 tokens | 2251 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8205 | markers/100 tokens | 2251 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2667 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6222 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0333 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1333 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4111 | commas/sentence | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2439 | tokens/100 tokens | 2251 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXII.

Section ID: `s075`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 71 | sentences | 71 |  |
| `sentence.length.mean` | 23.0704 | tokens/sentence | 71 |  |
| `sentence.length.median` | 21 | tokens/sentence | 71 |  |
| `sentence.length.stdev` | 12.6417 | tokens | 71 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 12.5, "p75": 30.0, "p90": 39.0} | tokens | 71 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 12, "16-20": 9, "21-25": 12, "26-30": 10, "31-40": 11, "41+": 6, "6-10": 8} | sentences | 71 |  |
| `sentence.length.cv` | 0.548 | ratio | 71 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 3.381 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 78 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4286 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.1882 | ratio | 21 |  |
| `lexical.token_count` | 1638 | tokens | 1638 |  |
| `lexical.type_count` | 660 | types | 660 |  |
| `lexical.type_token_ratio` | 0.4029 | ratio | 1638 |  |
| `lexical.mattr` | 0.822 | ratio | 1638 |  |
| `lexical.mtld` | 105.1506 | tokens/factor | 1638 |  |
| `lexical.hapax_ratio` | 0.2839 | ratio | 1638 |  |
| `repetition.repeated_content_word_types` | 112 | types | 796 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "ginger"}, {"count": 13, "word": "queequeg"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "one"}, {"count": 9, "word": "poor"}, {"count": 8, "word": "now"}, {"count": 7, "word": "monkey-rope"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "hands"}, {"count": 6, "word": "harpooneer"}, {"count": 6, "word": "sharks"}, {"count": 5, "word": "sort"}, {"count": 5, "word": "starbuck"}, {"count": 5, "word": "steward"}, {"count": 5, "word": "us"}, {"count": 5, "word": "will"}, {"count": 4, "word": "back"}, {"count": 4, "word": "get"}, {"count": 4, "word": "life"}, {"count": 4, "word": "may"}] | word-count list | 796 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 75 | ngram types | 1638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "poor queequeg"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "the monkey-rope"}, {"count": 3, "n": 3, "ngram": "the whale and"}, {"count": 3, "n": 2, "ngram": "a whale"}, {"count": 3, "n": 2, "ngram": "hands him"}, {"count": 3, "n": 2, "ngram": "is ginger"}, {"count": 3, "n": 2, "ngram": "the steward"}, {"count": 3, "n": 2, "ngram": "upon the"}] | ngram-count list | 1638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0616 | ratio | 796 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.5065 | score | 1636 |  |
| `readability.flesch_kincaid_grade` | 10.9891 | grade | 1636 |  |
| `readability.coleman_liau_index` | 9.2211 | grade | 1636 |  |
| `readability.automated_readability_index` | 11.4675 | grade | 1636 |  |
| `readability.smog_index` | 12.5588 | grade | 69 |  |
| `syntax.clause_marker_rate` | 10.3785 | markers/100 tokens | 1638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4567 | markers/100 tokens | 1638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1831 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6479 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1972 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0704 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9296 | commas/sentence | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5263 | tokens/100 tokens | 1638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXIII.

Section ID: `s076`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 100 | sentences | 100 |  |
| `sentence.length.mean` | 21.7 | tokens/sentence | 100 |  |
| `sentence.length.median` | 16 | tokens/sentence | 100 |  |
| `sentence.length.stdev` | 19.1904 | tokens | 100 |  |
| `sentence.length.percentiles` | {"p10": 4.9, "p25": 8.75, "p75": 30.0, "p90": 47.0} | tokens | 100 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 14, "16-20": 14, "21-25": 8, "26-30": 8, "31-40": 10, "41+": 13, "6-10": 20} | sentences | 100 |  |
| `sentence.length.cv` | 0.8843 | ratio | 100 |  |
| `paragraph.count` | 43 | paragraphs | 43 |  |
| `paragraph.sentence_count.mean` | 2.3256 | sentences/paragraph | 43 |  |
| `paragraph.word_count.mean` | 50.4651 | tokens/paragraph | 43 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7442 | ratio | 43 |  |
| `dialogue.character_ratio` | 0.4953 | ratio | 43 |  |
| `lexical.token_count` | 2170 | tokens | 2170 |  |
| `lexical.type_count` | 725 | types | 725 |  |
| `lexical.type_token_ratio` | 0.3341 | ratio | 2170 |  |
| `lexical.mattr` | 0.8055 | ratio | 2170 |  |
| `lexical.mtld` | 90.1597 | tokens/factor | 2170 |  |
| `lexical.hapax_ratio` | 0.2124 | ratio | 2170 |  |
| `repetition.repeated_content_word_types` | 163 | types | 1027 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "devil"}, {"count": 14, "word": "now"}, {"count": 14, "word": "ship"}, {"count": 14, "word": "whale"}, {"count": 13, "word": "flask"}, {"count": 12, "word": "stubb"}, {"count": 11, "word": "see"}, {"count": 10, "word": "head"}, {"count": 9, "word": "old"}, {"count": 9, "word": "right"}, {"count": 8, "word": "boats"}, {"count": 8, "word": "ever"}, {"count": 8, "word": "one"}, {"count": 8, "word": "suppose"}, {"count": 8, "word": "take"}, {"count": 7, "word": "fedallah"}, {"count": 7, "word": "get"}, {"count": 7, "word": "tail"}, {"count": 7, "word": "whale's"}, {"count": 6, "word": "side"}] | word-count list | 1027 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 131 | ngram types | 2170 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "the devil"}, {"count": 11, "n": 2, "ngram": "the ship"}, {"count": 7, "n": 2, "ngram": "the old"}, {"count": 5, "n": 2, "ngram": "his tail"}, {"count": 5, "n": 2, "ngram": "the boats"}, {"count": 5, "n": 2, "ngram": "the pequod"}, {"count": 5, "n": 2, "ngram": "you suppose"}, {"count": 4, "n": 3, "ngram": "do you suppose"}, {"count": 4, "n": 2, "ngram": "a right"}, {"count": 4, "n": 2, "ngram": "a sperm"}] | ngram-count list | 2170 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0798 | ratio | 1027 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.3617 | score | 2170 |  |
| `readability.flesch_kincaid_grade` | 8.2783 | grade | 2170 |  |
| `readability.coleman_liau_index` | 6.9954 | grade | 2170 |  |
| `readability.automated_readability_index` | 8.7722 | grade | 2170 |  |
| `readability.smog_index` | 9.6175 | grade | 100 |  |
| `syntax.clause_marker_rate` | 11.0138 | markers/100 tokens | 2170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7926 | markers/100 tokens | 2170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.08 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.54 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.33 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.07 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.92 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8295 | tokens/100 tokens | 2170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXIV.

Section ID: `s077`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 56 | sentences | 56 |  |
| `sentence.length.mean` | 29.1964 | tokens/sentence | 56 |  |
| `sentence.length.median` | 25.5 | tokens/sentence | 56 |  |
| `sentence.length.stdev` | 17.665 | tokens | 56 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 16.0, "p75": 37.75, "p90": 53.0} | tokens | 56 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 5, "16-20": 8, "21-25": 7, "26-30": 6, "31-40": 9, "41+": 13, "6-10": 7} | sentences | 56 |  |
| `sentence.length.cv` | 0.605 | ratio | 56 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 3.7333 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 109 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0038 | ratio | 15 |  |
| `lexical.token_count` | 1635 | tokens | 1635 |  |
| `lexical.type_count` | 606 | types | 606 |  |
| `lexical.type_token_ratio` | 0.3706 | ratio | 1635 |  |
| `lexical.mattr` | 0.8256 | ratio | 1635 |  |
| `lexical.mtld` | 102.2183 | tokens/factor | 1635 |  |
| `lexical.hapax_ratio` | 0.2557 | ratio | 1635 |  |
| `repetition.repeated_content_word_types` | 112 | types | 774 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "two"}, {"count": 12, "word": "whale"}, {"count": 11, "word": "one"}, {"count": 10, "word": "whale's"}, {"count": 9, "word": "eyes"}, {"count": 9, "word": "side"}, {"count": 8, "word": "head"}, {"count": 8, "word": "jaw"}, {"count": 8, "word": "now"}, {"count": 7, "word": "must"}, {"count": 7, "word": "see"}, {"count": 6, "word": "eye"}, {"count": 6, "word": "sperm"}, {"count": 5, "word": "distinct"}, {"count": 5, "word": "ear"}, {"count": 5, "word": "heads"}, {"count": 5, "word": "like"}, {"count": 5, "word": "may"}, {"count": 5, "word": "teeth"}, {"count": 5, "word": "us"}] | word-count list | 774 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 73 | ngram types | 1635 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 4, "n": 3, "ngram": "of the whale's"}, {"count": 4, "n": 3, "ngram": "the sperm whale's"}, {"count": 4, "n": 3, "ngram": "the whale's eyes"}, {"count": 4, "n": 2, "ngram": "let us"}, {"count": 4, "n": 2, "ngram": "sperm whale's"}, {"count": 4, "n": 2, "ngram": "the ear"}, {"count": 4, "n": 2, "ngram": "the whale's"}, {"count": 4, "n": 2, "ngram": "whale's eyes"}] | ngram-count list | 1635 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0491 | ratio | 774 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.2421 | score | 1635 |  |
| `readability.flesch_kincaid_grade` | 12.8074 | grade | 1635 |  |
| `readability.coleman_liau_index` | 8.9395 | grade | 1635 |  |
| `readability.automated_readability_index` | 13.7972 | grade | 1635 |  |
| `readability.smog_index` | 13.3141 | grade | 56 |  |
| `syntax.clause_marker_rate` | 10.0306 | markers/100 tokens | 1635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6483 | markers/100 tokens | 1635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2143 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5536 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0357 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5536 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2018 | tokens/100 tokens | 1635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXV.

Section ID: `s078`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 47 | sentences | 47 |  |
| `sentence.length.mean` | 26.1277 | tokens/sentence | 47 |  |
| `sentence.length.median` | 21 | tokens/sentence | 47 |  |
| `sentence.length.stdev` | 15.882 | tokens | 47 |  |
| `sentence.length.percentiles` | {"p10": 10.6, "p25": 16.0, "p75": 32.0, "p90": 45.6} | tokens | 47 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 6, "16-20": 12, "21-25": 5, "26-30": 6, "31-40": 6, "41+": 7, "6-10": 5} | sentences | 47 |  |
| `sentence.length.cv` | 0.6079 | ratio | 47 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 3.9167 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 102.3333 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.0369 | ratio | 12 |  |
| `lexical.token_count` | 1228 | tokens | 1228 |  |
| `lexical.type_count` | 514 | types | 514 |  |
| `lexical.type_token_ratio` | 0.4186 | ratio | 1228 |  |
| `lexical.mattr` | 0.8252 | ratio | 1228 |  |
| `lexical.mtld` | 108.1161 | tokens/factor | 1228 |  |
| `lexical.hapax_ratio` | 0.2956 | ratio | 1228 |  |
| `repetition.repeated_content_word_types` | 86 | types | 624 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "whale"}, {"count": 12, "word": "right"}, {"count": 9, "word": "head"}, {"count": 9, "word": "whale's"}, {"count": 8, "word": "sperm"}, {"count": 7, "word": "now"}, {"count": 7, "word": "will"}, {"count": 6, "word": "blinds"}, {"count": 6, "word": "bone"}, {"count": 5, "word": "great"}, {"count": 5, "word": "long"}, {"count": 5, "word": "look"}, {"count": 5, "word": "lower"}, {"count": 5, "word": "mouth"}, {"count": 5, "word": "take"}, {"count": 4, "word": "crown"}, {"count": 4, "word": "lip"}, {"count": 4, "word": "old"}, {"count": 4, "word": "one"}, {"count": 4, "word": "seem"}] | word-count list | 624 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 61 | ngram types | 1228 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the right"}, {"count": 7, "n": 2, "ngram": "right whale"}, {"count": 6, "n": 3, "ngram": "the right whale"}, {"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 3, "ngram": "the right whale's"}, {"count": 5, "n": 2, "ngram": "right whale's"}, {"count": 4, "n": 3, "ngram": "the sperm whale"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "whale's head"}, {"count": 3, "n": 3, "ngram": "right whale's head"}] | ngram-count list | 1228 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0625 | ratio | 624 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.4673 | score | 1225 |  |
| `readability.flesch_kincaid_grade` | 11.4411 | grade | 1225 |  |
| `readability.coleman_liau_index` | 8.7253 | grade | 1225 |  |
| `readability.automated_readability_index` | 12.4208 | grade | 1225 |  |
| `readability.smog_index` | 12.356 | grade | 46 |  |
| `syntax.clause_marker_rate` | 7.899 | markers/100 tokens | 1228 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0717 | markers/100 tokens | 1228 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1489 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6809 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0851 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0426 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1915 | commas/sentence | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1401 | tokens/100 tokens | 1228 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXVI.

Section ID: `s079`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 29 | sentences | 29 |  |
| `sentence.length.mean` | 29.9655 | tokens/sentence | 29 |  |
| `sentence.length.median` | 21 | tokens/sentence | 29 |  |
| `sentence.length.stdev` | 26.338 | tokens | 29 |  |
| `sentence.length.percentiles` | {"p10": 9.2, "p25": 15.0, "p75": 36.0, "p90": 55.8} | tokens | 29 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 5, "21-25": 3, "26-30": 3, "31-40": 2, "41+": 7, "6-10": 2} | sentences | 29 |  |
| `sentence.length.cv` | 0.8789 | ratio | 29 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 5.8 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 173.8 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 869 | tokens | 869 |  |
| `lexical.type_count` | 406 | types | 406 |  |
| `lexical.type_token_ratio` | 0.4672 | ratio | 869 |  |
| `lexical.mattr` | 0.8129 | ratio | 869 |  |
| `lexical.mtld` | 94.4019 | tokens/factor | 869 |  |
| `lexical.hapax_ratio` | 0.359 | ratio | 869 |  |
| `repetition.repeated_content_word_types` | 42 | types | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "head"}, {"count": 7, "word": "whale"}, {"count": 6, "word": "front"}, {"count": 6, "word": "now"}, {"count": 6, "word": "sperm"}, {"count": 5, "word": "observe"}, {"count": 5, "word": "one"}, {"count": 5, "word": "though"}, {"count": 3, "word": "considering"}, {"count": 3, "word": "lower"}, {"count": 3, "word": "thing"}, {"count": 3, "word": "will"}, {"count": 2, "word": "battering-ram"}, {"count": 2, "word": "boneless"}, {"count": 2, "word": "contraction"}, {"count": 2, "word": "dead"}, {"count": 2, "word": "distension"}, {"count": 2, "word": "entirely"}, {"count": 2, "word": "forehead"}, {"count": 2, "word": "hypothetically"}] | word-count list | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 44 | ngram types | 869 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 3, "ngram": "you observe that"}, {"count": 5, "n": 2, "ngram": "his head"}, {"count": 5, "n": 2, "ngram": "observe that"}, {"count": 5, "n": 2, "ngram": "you observe"}, {"count": 4, "n": 3, "ngram": "of his head"}, {"count": 4, "n": 3, "ngram": "the sperm whale"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "the front"}, {"count": 4, "n": 2, "ngram": "the head"}] | ngram-count list | 869 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0504 | ratio | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.3825 | score | 869 |  |
| `readability.flesch_kincaid_grade` | 14.3737 | grade | 869 |  |
| `readability.coleman_liau_index` | 10.6026 | grade | 869 |  |
| `readability.automated_readability_index` | 15.493 | grade | 869 |  |
| `readability.smog_index` | 15.0841 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 10.702 | markers/100 tokens | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.6387 | markers/100 tokens | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1724 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8621 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1034 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2759 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3015 | tokens/100 tokens | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXVII.

Section ID: `s080`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 21 | sentences | 21 |  |
| `sentence.length.mean` | 30.4762 | tokens/sentence | 21 |  |
| `sentence.length.median` | 31 | tokens/sentence | 21 |  |
| `sentence.length.stdev` | 19.2097 | tokens | 21 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 14.0, "p75": 43.0, "p90": 48.0} | tokens | 21 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 2, "21-25": 0, "26-30": 2, "31-40": 5, "41+": 6, "6-10": 4} | sentences | 21 |  |
| `sentence.length.cv` | 0.6303 | ratio | 21 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 71.1111 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 640 | tokens | 640 |  |
| `lexical.type_count` | 333 | types | 333 |  |
| `lexical.type_token_ratio` | 0.5203 | ratio | 640 |  |
| `lexical.mattr` | 0.8153 | ratio | 640 |  |
| `lexical.mtld` | 104.2753 | tokens/factor | 640 |  |
| `lexical.hapax_ratio` | 0.3937 | ratio | 640 |  |
| `repetition.repeated_content_word_types` | 41 | types | 353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "tun"}, {"count": 6, "word": "heidelburgh"}, {"count": 6, "word": "sperm"}, {"count": 6, "word": "whale"}, {"count": 5, "word": "whale's"}, {"count": 4, "word": "case"}, {"count": 4, "word": "forming"}, {"count": 4, "word": "great"}, {"count": 4, "word": "head"}, {"count": 4, "word": "one"}, {"count": 3, "word": "end"}, {"count": 3, "word": "forehead"}, {"count": 3, "word": "know"}, {"count": 3, "word": "length"}, {"count": 3, "word": "part"}, {"count": 3, "word": "quoin"}, {"count": 3, "word": "side"}, {"count": 3, "word": "upper"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "creature"}] | word-count list | 353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 640 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "heidelburgh tun"}, {"count": 5, "n": 2, "ngram": "the sperm"}, {"count": 3, "n": 3, "ngram": "great heidelburgh tun"}, {"count": 3, "n": 3, "ngram": "of the sperm"}, {"count": 3, "n": 3, "ngram": "the sperm whale's"}, {"count": 3, "n": 3, "ngram": "tun of the"}, {"count": 3, "n": 2, "ngram": "forming the"}, {"count": 3, "n": 2, "ngram": "great heidelburgh"}, {"count": 3, "n": 2, "ngram": "sperm whale's"}, {"count": 3, "n": 2, "ngram": "the head"}] | ngram-count list | 640 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.051 | ratio | 353 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.6612 | score | 638 |  |
| `readability.flesch_kincaid_grade` | 15.5128 | grade | 638 |  |
| `readability.coleman_liau_index` | 11.4187 | grade | 638 |  |
| `readability.automated_readability_index` | 17.066 | grade | 638 |  |
| `readability.smog_index` | 15.7748 | grade | 20 | SMOG is unreliable with fewer than 30 sentences (found 20) |
| `syntax.clause_marker_rate` | 8.2812 | markers/100 tokens | 640 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6875 | markers/100 tokens | 640 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4286 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5714 | commas/sentence | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3438 | tokens/100 tokens | 640 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXVIII.

Section ID: `s081`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 51 | sentences | 51 |  |
| `sentence.length.mean` | 32.2941 | tokens/sentence | 51 |  |
| `sentence.length.median` | 30 | tokens/sentence | 51 |  |
| `sentence.length.stdev` | 22.2467 | tokens | 51 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 15.0, "p75": 44.5, "p90": 62.0} | tokens | 51 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 8, "16-20": 2, "21-25": 6, "26-30": 4, "31-40": 8, "41+": 16, "6-10": 4} | sentences | 51 |  |
| `sentence.length.cv` | 0.6889 | ratio | 51 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 3.1875 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 102.9375 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0327 | ratio | 16 |  |
| `lexical.token_count` | 1647 | tokens | 1647 |  |
| `lexical.type_count` | 673 | types | 673 |  |
| `lexical.type_token_ratio` | 0.4086 | ratio | 1647 |  |
| `lexical.mattr` | 0.8254 | ratio | 1647 |  |
| `lexical.mtld` | 118.5786 | tokens/factor | 1647 |  |
| `lexical.hapax_ratio` | 0.2908 | ratio | 1647 |  |
| `repetition.repeated_content_word_types` | 118 | types | 834 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "head"}, {"count": 11, "word": "now"}, {"count": 11, "word": "one"}, {"count": 10, "word": "bucket"}, {"count": 10, "word": "tashtego"}, {"count": 7, "word": "like"}, {"count": 6, "word": "daggoo"}, {"count": 6, "word": "great"}, {"count": 6, "word": "indian"}, {"count": 6, "word": "queequeg"}, {"count": 6, "word": "well"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "end"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "long"}, {"count": 5, "word": "moment"}, {"count": 5, "word": "poor"}, {"count": 5, "word": "tun"}, {"count": 5, "word": "whip"}, {"count": 4, "word": "far"}] | word-count list | 834 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 70 | ngram types | 1647 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the head"}, {"count": 6, "n": 2, "ngram": "the bucket"}, {"count": 5, "n": 3, "ngram": "of the head"}, {"count": 4, "n": 2, "ngram": "the indian"}, {"count": 4, "n": 2, "ngram": "the sea"}, {"count": 4, "n": 2, "ngram": "the whip"}, {"count": 3, "n": 3, "ngram": "into the tun"}, {"count": 3, "n": 2, "ngram": "cried daggoo"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "tashtego was"}] | ngram-count list | 1647 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0408 | ratio | 834 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.0619 | score | 1647 |  |
| `readability.flesch_kincaid_grade` | 14.0205 | grade | 1647 |  |
| `readability.coleman_liau_index` | 9.4917 | grade | 1647 |  |
| `readability.automated_readability_index` | 15.7104 | grade | 1647 |  |
| `readability.smog_index` | 13.3734 | grade | 51 |  |
| `syntax.clause_marker_rate` | 8.8646 | markers/100 tokens | 1647 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9466 | markers/100 tokens | 1647 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2549 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8039 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.098 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1961 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.902 | commas/sentence | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7608 | tokens/100 tokens | 1647 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXIX.

Section ID: `s082`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 44 | sentences | 44 |  |
| `sentence.length.mean` | 21.1364 | tokens/sentence | 44 |  |
| `sentence.length.median` | 20 | tokens/sentence | 44 |  |
| `sentence.length.stdev` | 14.7642 | tokens | 44 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 32.25, "p90": 44.2} | tokens | 44 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 6, "16-20": 5, "21-25": 5, "26-30": 2, "31-40": 7, "41+": 5, "6-10": 8} | sentences | 44 |  |
| `sentence.length.cv` | 0.6985 | ratio | 44 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 6.2857 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 132.8571 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.0059 | ratio | 7 |  |
| `lexical.token_count` | 930 | tokens | 930 |  |
| `lexical.type_count` | 442 | types | 442 |  |
| `lexical.type_token_ratio` | 0.4753 | ratio | 930 |  |
| `lexical.mattr` | 0.8155 | ratio | 930 |  |
| `lexical.mtld` | 89.9537 | tokens/factor | 930 |  |
| `lexical.hapax_ratio` | 0.3538 | ratio | 930 |  |
| `repetition.repeated_content_word_types` | 56 | types | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "whale"}, {"count": 9, "word": "brow"}, {"count": 9, "word": "sperm"}, {"count": 7, "word": "nose"}, {"count": 5, "word": "face"}, {"count": 5, "word": "great"}, {"count": 4, "word": "read"}, {"count": 4, "word": "seem"}, {"count": 3, "word": "every"}, {"count": 3, "word": "genius"}, {"count": 3, "word": "head"}, {"count": 3, "word": "high"}, {"count": 3, "word": "human"}, {"count": 3, "word": "like"}, {"count": 3, "word": "man"}, {"count": 3, "word": "one"}, {"count": 3, "word": "upon"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "beholding"}, {"count": 2, "word": "champollion"}] | word-count list | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 930 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "sperm whale"}, {"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 3, "ngram": "the sperm whale"}, {"count": 5, "n": 2, "ngram": "brow is"}, {"count": 3, "n": 3, "ngram": "great sperm whale"}, {"count": 3, "n": 3, "ngram": "the great sperm"}, {"count": 3, "n": 2, "ngram": "great sperm"}, {"count": 3, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "the nose"}, {"count": 3, "n": 2, "ngram": "the whale"}] | ngram-count list | 930 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0665 | ratio | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.9351 | score | 930 |  |
| `readability.flesch_kincaid_grade` | 10.5689 | grade | 930 |  |
| `readability.coleman_liau_index` | 9.8286 | grade | 930 |  |
| `readability.automated_readability_index` | 10.789 | grade | 930 |  |
| `readability.smog_index` | 13.0613 | grade | 44 |  |
| `syntax.clause_marker_rate` | 10.2151 | markers/100 tokens | 930 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3011 | markers/100 tokens | 930 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1136 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7045 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0909 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0227 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7273 | commas/sentence | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5054 | tokens/100 tokens | 930 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXX.

Section ID: `s083`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 36 | sentences | 36 |  |
| `sentence.length.mean` | 25.0556 | tokens/sentence | 36 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 36 |  |
| `sentence.length.stdev` | 10.9973 | tokens | 36 |  |
| `sentence.length.percentiles` | {"p10": 13.0, "p25": 16.0, "p75": 31.5, "p90": 39.5} | tokens | 36 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 5, "16-20": 5, "21-25": 6, "26-30": 8, "31-40": 6, "41+": 4, "6-10": 1} | sentences | 36 |  |
| `sentence.length.cv` | 0.4389 | ratio | 36 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 4.5 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 112.75 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0 | ratio | 8 |  |
| `lexical.token_count` | 902 | tokens | 902 |  |
| `lexical.type_count` | 392 | types | 392 |  |
| `lexical.type_token_ratio` | 0.4346 | ratio | 902 |  |
| `lexical.mattr` | 0.7992 | ratio | 902 |  |
| `lexical.mtld` | 92.699 | tokens/factor | 902 |  |
| `lexical.hapax_ratio` | 0.3115 | ratio | 902 |  |
| `repetition.repeated_content_word_types` | 61 | types | 438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "brain"}, {"count": 8, "word": "skull"}, {"count": 7, "word": "sperm"}, {"count": 7, "word": "spinal"}, {"count": 6, "word": "will"}, {"count": 5, "word": "spine"}, {"count": 5, "word": "vertebræ"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "canal"}, {"count": 4, "word": "resemblance"}, {"count": 4, "word": "view"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "cavity"}, {"count": 3, "word": "comparative"}, {"count": 3, "word": "cord"}, {"count": 3, "word": "end"}, {"count": 3, "word": "feet"}, {"count": 3, "word": "high"}, {"count": 3, "word": "hump"}, {"count": 3, "word": "like"}] | word-count list | 438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 51 | ngram types | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 2, "ngram": "the spinal"}, {"count": 4, "n": 3, "ngram": "the sperm whale"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "the brain"}, {"count": 3, "n": 2, "ngram": "part of"}, {"count": 3, "n": 2, "ngram": "spinal cord"}, {"count": 3, "n": 2, "ngram": "the skull"}, {"count": 3, "n": 2, "ngram": "view of"}, {"count": 3, "n": 2, "ngram": "will be"}] | ngram-count list | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0753 | ratio | 438 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.0664 | score | 902 |  |
| `readability.flesch_kincaid_grade` | 11.8032 | grade | 902 |  |
| `readability.coleman_liau_index` | 9.8567 | grade | 902 |  |
| `readability.automated_readability_index` | 12.5956 | grade | 902 |  |
| `readability.smog_index` | 13.2054 | grade | 36 |  |
| `syntax.clause_marker_rate` | 8.3149 | markers/100 tokens | 902 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.102 | markers/100 tokens | 902 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1389 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5833 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0278 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7222 | commas/sentence | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4412 | tokens/100 tokens | 902 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXI.

Section ID: `s084`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 173 | sentences | 173 |  |
| `sentence.length.mean` | 24.9942 | tokens/sentence | 173 |  |
| `sentence.length.median` | 21 | tokens/sentence | 173 |  |
| `sentence.length.stdev` | 19.5916 | tokens | 173 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 37.0, "p90": 51.8} | tokens | 173 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 17, "16-20": 16, "21-25": 16, "26-30": 17, "31-40": 18, "41+": 37, "6-10": 30} | sentences | 173 |  |
| `sentence.length.cv` | 0.7838 | ratio | 173 |  |
| `paragraph.count` | 48 | paragraphs | 48 |  |
| `paragraph.sentence_count.mean` | 3.6042 | sentences/paragraph | 48 |  |
| `paragraph.word_count.mean` | 90.0833 | tokens/paragraph | 48 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 48 |  |
| `dialogue.character_ratio` | 0.1568 | ratio | 48 |  |
| `lexical.token_count` | 4324 | tokens | 4324 |  |
| `lexical.type_count` | 1440 | types | 1440 |  |
| `lexical.type_token_ratio` | 0.333 | ratio | 4324 |  |
| `lexical.mattr` | 0.8288 | ratio | 4324 |  |
| `lexical.mtld` | 123.777 | tokens/factor | 4324 |  |
| `lexical.hapax_ratio` | 0.2283 | ratio | 4324 |  |
| `repetition.repeated_content_word_types` | 355 | types | 2189 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 29, "word": "whale"}, {"count": 21, "word": "now"}, {"count": 18, "word": "boats"}, {"count": 18, "word": "three"}, {"count": 16, "word": "cried"}, {"count": 15, "word": "one"}, {"count": 12, "word": "ye"}, {"count": 10, "word": "derick"}, {"count": 10, "word": "like"}, {"count": 10, "word": "oh"}, {"count": 10, "word": "starbuck"}, {"count": 9, "word": "great"}, {"count": 9, "word": "last"}, {"count": 9, "word": "men"}, {"count": 9, "word": "must"}, {"count": 9, "word": "ship"}, {"count": 9, "word": "upon"}, {"count": 9, "word": "water"}, {"count": 8, "word": "long"}, {"count": 8, "word": "old"}] | word-count list | 2189 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 212 | ngram types | 4324 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the three"}, {"count": 10, "n": 2, "ngram": "the whale"}, {"count": 7, "n": 2, "ngram": "the ship"}, {"count": 6, "n": 2, "ngram": "cried starbuck"}, {"count": 6, "n": 2, "ngram": "the body"}, {"count": 6, "n": 2, "ngram": "the pequod's"}, {"count": 6, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 2, "ngram": "sperm whale"}, {"count": 5, "n": 2, "ngram": "the boats"}, {"count": 5, "n": 2, "ngram": "the bows"}] | ngram-count list | 4324 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0466 | ratio | 2189 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.8047 | score | 4323 |  |
| `readability.flesch_kincaid_grade` | 10.9861 | grade | 4323 |  |
| `readability.coleman_liau_index` | 9.113 | grade | 4323 |  |
| `readability.automated_readability_index` | 11.9689 | grade | 4323 |  |
| `readability.smog_index` | 11.9237 | grade | 173 |  |
| `syntax.clause_marker_rate` | 8.95 | markers/100 tokens | 4324 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8622 | markers/100 tokens | 4324 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1734 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.474 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1156 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.185 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1734 | commas/sentence | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7808 | tokens/100 tokens | 4324 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXII.

Section ID: `s085`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 31 | sentences | 31 |  |
| `sentence.length.mean` | 37.129 | tokens/sentence | 31 |  |
| `sentence.length.median` | 30 | tokens/sentence | 31 |  |
| `sentence.length.stdev` | 27.9628 | tokens | 31 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 15.0, "p75": 55.5, "p90": 59.0} | tokens | 31 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 5, "16-20": 2, "21-25": 2, "26-30": 3, "31-40": 5, "41+": 10, "6-10": 4} | sentences | 31 |  |
| `sentence.length.cv` | 0.7531 | ratio | 31 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 3.1 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 115.1 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0092 | ratio | 10 |  |
| `lexical.token_count` | 1151 | tokens | 1151 |  |
| `lexical.type_count` | 499 | types | 499 |  |
| `lexical.type_token_ratio` | 0.4335 | ratio | 1151 |  |
| `lexical.mattr` | 0.8055 | ratio | 1151 |  |
| `lexical.mtld` | 90.4457 | tokens/factor | 1151 |  |
| `lexical.hapax_ratio` | 0.3128 | ratio | 1151 |  |
| `repetition.repeated_content_word_types` | 76 | types | 566 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "whale"}, {"count": 8, "word": "perseus"}, {"count": 8, "word": "st"}, {"count": 8, "word": "story"}, {"count": 8, "word": "vishnoo"}, {"count": 7, "word": "great"}, {"count": 7, "word": "one"}, {"count": 6, "word": "george"}, {"count": 6, "word": "whaleman"}, {"count": 4, "word": "dragon"}, {"count": 4, "word": "first"}, {"count": 4, "word": "let"}, {"count": 4, "word": "like"}, {"count": 4, "word": "though"}, {"count": 4, "word": "us"}, {"count": 3, "word": "andromeda"}, {"count": 3, "word": "considering"}, {"count": 3, "word": "even"}, {"count": 3, "word": "ever"}, {"count": 3, "word": "hercules"}] | word-count list | 566 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 54 | ngram types | 1151 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "a whale"}, {"count": 6, "n": 2, "ngram": "st george"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 4, "n": 2, "ngram": "story of"}, {"count": 4, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "a whaleman"}, {"count": 3, "n": 2, "ngram": "the first"}, {"count": 2, "n": 3, "ngram": "and considering that"}, {"count": 2, "n": 3, "ngram": "and the whale"}] | ngram-count list | 1151 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0442 | ratio | 566 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.5798 | score | 1151 |  |
| `readability.flesch_kincaid_grade` | 16.5442 | grade | 1151 |  |
| `readability.coleman_liau_index` | 9.6916 | grade | 1151 |  |
| `readability.automated_readability_index` | 18.1924 | grade | 1151 |  |
| `readability.smog_index` | 15.3126 | grade | 31 |  |
| `syntax.clause_marker_rate` | 10.5995 | markers/100 tokens | 1151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5178 | markers/100 tokens | 1151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4194 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8065 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0968 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0323 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2903 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3901 | tokens/100 tokens | 1151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXIII.

Section ID: `s086`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 29 | sentences | 29 |  |
| `sentence.length.mean` | 26.7241 | tokens/sentence | 29 |  |
| `sentence.length.median` | 19 | tokens/sentence | 29 |  |
| `sentence.length.stdev` | 19.8562 | tokens | 29 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 11.0, "p75": 41.0, "p90": 53.8} | tokens | 29 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 3, "16-20": 6, "21-25": 0, "26-30": 2, "31-40": 3, "41+": 8, "6-10": 3} | sentences | 29 |  |
| `sentence.length.cv` | 0.743 | ratio | 29 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 4.8333 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 129.1667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.016 | ratio | 6 |  |
| `lexical.token_count` | 775 | tokens | 775 |  |
| `lexical.type_count` | 359 | types | 359 |  |
| `lexical.type_token_ratio` | 0.4632 | ratio | 775 |  |
| `lexical.mattr` | 0.8185 | ratio | 775 |  |
| `lexical.mtld` | 95.0279 | tokens/factor | 775 |  |
| `lexical.hapax_ratio` | 0.3419 | ratio | 775 |  |
| `repetition.repeated_content_word_types` | 50 | types | 394 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "whale"}, {"count": 11, "word": "jonah"}, {"count": 5, "word": "story"}, {"count": 5, "word": "three"}, {"count": 4, "word": "another"}, {"count": 4, "word": "days"}, {"count": 4, "word": "good"}, {"count": 4, "word": "nineveh"}, {"count": 4, "word": "one"}, {"count": 4, "word": "reason"}, {"count": 4, "word": "right"}, {"count": 4, "word": "sag-harbor"}, {"count": 3, "word": "besides"}, {"count": 3, "word": "bishop"}, {"count": 3, "word": "cape"}, {"count": 3, "word": "foolish"}, {"count": 3, "word": "historical"}, {"count": 3, "word": "hope"}, {"count": 3, "word": "jonah's"}, {"count": 3, "word": "mediterranean"}] | word-count list | 394 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 775 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "of jonah"}, {"count": 4, "n": 2, "ngram": "story of"}, {"count": 4, "n": 2, "ngram": "three days"}, {"count": 3, "n": 3, "ngram": "and the whale"}, {"count": 3, "n": 3, "ngram": "cape of good"}, {"count": 3, "n": 3, "ngram": "historical story of"}, {"count": 3, "n": 3, "ngram": "of good hope"}, {"count": 3, "n": 3, "ngram": "of jonah and"}, {"count": 3, "n": 3, "ngram": "story of jonah"}] | ngram-count list | 775 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0787 | ratio | 394 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.8432 | score | 775 |  |
| `readability.flesch_kincaid_grade` | 13.2252 | grade | 775 |  |
| `readability.coleman_liau_index` | 10.5273 | grade | 775 |  |
| `readability.automated_readability_index` | 13.908 | grade | 775 |  |
| `readability.smog_index` | 14.2552 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 9.8065 | markers/100 tokens | 775 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6129 | markers/100 tokens | 775 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1379 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5862 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.069 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5484 | tokens/100 tokens | 775 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXIV.

Section ID: `s087`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 23.6471 | tokens/sentence | 34 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 14.5681 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 8.3, "p25": 13.25, "p75": 31.75, "p90": 45.7} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 6, "16-20": 3, "21-25": 6, "26-30": 2, "31-40": 5, "41+": 5, "6-10": 5} | sentences | 34 |  |
| `sentence.length.cv` | 0.6161 | ratio | 34 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.7778 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 89.3333 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1111 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.089 | ratio | 9 |  |
| `lexical.token_count` | 804 | tokens | 804 |  |
| `lexical.type_count` | 432 | types | 432 |  |
| `lexical.type_token_ratio` | 0.5373 | ratio | 804 |  |
| `lexical.mattr` | 0.8401 | ratio | 804 |  |
| `lexical.mtld` | 140.6103 | tokens/factor | 804 |  |
| `lexical.hapax_ratio` | 0.4241 | ratio | 804 |  |
| `repetition.repeated_content_word_types` | 43 | types | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "whale"}, {"count": 7, "word": "lance"}, {"count": 6, "word": "boat"}, {"count": 4, "word": "hand"}, {"count": 4, "word": "length"}, {"count": 4, "word": "long"}, {"count": 4, "word": "pitchpoling"}, {"count": 3, "word": "feet"}, {"count": 3, "word": "harpoon"}, {"count": 3, "word": "must"}, {"count": 3, "word": "now"}, {"count": 3, "word": "old"}, {"count": 3, "word": "one"}, {"count": 3, "word": "stubb"}, {"count": 3, "word": "upon"}, {"count": 2, "word": "bottom"}, {"count": 2, "word": "called"}, {"count": 2, "word": "distance"}, {"count": 2, "word": "done"}, {"count": 2, "word": "fast"}] | word-count list | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 13 | ngram types | 804 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the lance"}, {"count": 3, "n": 3, "ngram": "with the lance"}, {"count": 3, "n": 2, "ngram": "the harpoon"}, {"count": 2, "n": 3, "ngram": "of the harpoon"}, {"count": 2, "n": 3, "ngram": "the long lance"}, {"count": 2, "n": 2, "ngram": "feet in"}, {"count": 2, "n": 2, "ngram": "long lance"}, {"count": 2, "n": 2, "ngram": "that oil"}, {"count": 2, "n": 2, "ngram": "the boat"}, {"count": 2, "n": 2, "ngram": "the flying"}] | ngram-count list | 804 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0275 | ratio | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.1437 | score | 804 |  |
| `readability.flesch_kincaid_grade` | 11.303 | grade | 804 |  |
| `readability.coleman_liau_index` | 10.1908 | grade | 804 |  |
| `readability.automated_readability_index` | 12.2154 | grade | 804 |  |
| `readability.smog_index` | 12.8279 | grade | 34 |  |
| `syntax.clause_marker_rate` | 9.3284 | markers/100 tokens | 804 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1045 | markers/100 tokens | 804 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2647 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7941 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1471 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0882 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2388 | tokens/100 tokens | 804 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXV.

Section ID: `s088`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 72 | sentences | 72 |  |
| `sentence.length.mean` | 28.7083 | tokens/sentence | 72 |  |
| `sentence.length.median` | 23.5 | tokens/sentence | 72 |  |
| `sentence.length.stdev` | 20.6279 | tokens | 72 |  |
| `sentence.length.percentiles` | {"p10": 9.1, "p25": 13.75, "p75": 36.0, "p90": 55.9} | tokens | 72 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 10, "16-20": 11, "21-25": 6, "26-30": 9, "31-40": 10, "41+": 16, "6-10": 6} | sentences | 72 |  |
| `sentence.length.cv` | 0.7185 | ratio | 72 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 5.5385 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 159 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0 | ratio | 13 |  |
| `lexical.token_count` | 2067 | tokens | 2067 |  |
| `lexical.type_count` | 718 | types | 718 |  |
| `lexical.type_token_ratio` | 0.3474 | ratio | 2067 |  |
| `lexical.mattr` | 0.8141 | ratio | 2067 |  |
| `lexical.mtld` | 90.8413 | tokens/factor | 2067 |  |
| `lexical.hapax_ratio` | 0.2313 | ratio | 2067 |  |
| `repetition.repeated_content_word_types` | 155 | types | 953 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "whale"}, {"count": 13, "word": "spout"}, {"count": 12, "word": "will"}, {"count": 11, "word": "one"}, {"count": 11, "word": "water"}, {"count": 10, "word": "air"}, {"count": 8, "word": "head"}, {"count": 8, "word": "sperm"}, {"count": 8, "word": "whether"}, {"count": 7, "word": "vapor"}, {"count": 6, "word": "canal"}, {"count": 6, "word": "say"}, {"count": 6, "word": "surface"}, {"count": 5, "word": "breath"}, {"count": 5, "word": "even"}, {"count": 5, "word": "mouth"}, {"count": 5, "word": "sea"}, {"count": 5, "word": "thing"}, {"count": 4, "word": "always"}, {"count": 4, "word": "beneath"}] | word-count list | 953 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 125 | ngram types | 2067 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the whale"}, {"count": 8, "n": 2, "ngram": "the sperm"}, {"count": 7, "n": 2, "ngram": "the spout"}, {"count": 6, "n": 3, "ngram": "the sperm whale"}, {"count": 6, "n": 2, "ngram": "sperm whale"}, {"count": 5, "n": 2, "ngram": "of air"}, {"count": 5, "n": 2, "ngram": "the surface"}, {"count": 4, "n": 2, "ngram": "beneath the"}, {"count": 3, "n": 3, "ngram": "contact with the"}, {"count": 3, "n": 3, "ngram": "of the sperm"}] | ngram-count list | 2067 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0661 | ratio | 953 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.0451 | score | 2066 |  |
| `readability.flesch_kincaid_grade` | 12.8496 | grade | 2066 |  |
| `readability.coleman_liau_index` | 8.9881 | grade | 2066 |  |
| `readability.automated_readability_index` | 13.5993 | grade | 2066 |  |
| `readability.smog_index` | 13.1829 | grade | 72 |  |
| `syntax.clause_marker_rate` | 11.2724 | markers/100 tokens | 2067 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0314 | markers/100 tokens | 2067 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2083 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5278 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0972 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0417 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3333 | commas/sentence | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5481 | tokens/100 tokens | 2067 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXVI.

Section ID: `s089`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 68 | sentences | 68 |  |
| `sentence.length.mean` | 27.1618 | tokens/sentence | 68 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 68 |  |
| `sentence.length.stdev` | 15.9278 | tokens | 68 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 17.0, "p75": 34.75, "p90": 50.6} | tokens | 68 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 7, "16-20": 8, "21-25": 12, "26-30": 12, "31-40": 8, "41+": 12, "6-10": 7} | sentences | 68 |  |
| `sentence.length.cv` | 0.5864 | ratio | 68 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 4.25 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 115.4375 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 16 |  |
| `dialogue.character_ratio` | 0 | ratio | 16 |  |
| `lexical.token_count` | 1847 | tokens | 1847 |  |
| `lexical.type_count` | 741 | types | 741 |  |
| `lexical.type_token_ratio` | 0.4012 | ratio | 1847 |  |
| `lexical.mattr` | 0.8039 | ratio | 1847 |  |
| `lexical.mtld` | 89.9626 | tokens/factor | 1847 |  |
| `lexical.hapax_ratio` | 0.2934 | ratio | 1847 |  |
| `repetition.repeated_content_word_types` | 123 | types | 893 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "tail"}, {"count": 16, "word": "whale"}, {"count": 12, "word": "flukes"}, {"count": 9, "word": "elephant"}, {"count": 7, "word": "much"}, {"count": 7, "word": "one"}, {"count": 7, "word": "trunk"}, {"count": 6, "word": "man"}, {"count": 6, "word": "power"}, {"count": 6, "word": "will"}, {"count": 5, "word": "face"}, {"count": 5, "word": "never"}, {"count": 5, "word": "seems"}, {"count": 5, "word": "side"}, {"count": 4, "word": "air"}, {"count": 4, "word": "body"}, {"count": 4, "word": "middle"}, {"count": 4, "word": "motions"}, {"count": 4, "word": "often"}, {"count": 4, "word": "sperm"}] | word-count list | 893 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1847 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the whale"}, {"count": 7, "n": 2, "ngram": "the tail"}, {"count": 5, "n": 2, "ngram": "the elephant"}, {"count": 4, "n": 2, "ngram": "his tail"}, {"count": 3, "n": 2, "ngram": "his trunk"}, {"count": 3, "n": 2, "ngram": "the air"}, {"count": 3, "n": 2, "ngram": "the middle"}, {"count": 3, "n": 2, "ngram": "the surface"}, {"count": 2, "n": 3, "ngram": "and the elephant"}, {"count": 2, "n": 3, "ngram": "between the whale"}] | ngram-count list | 1847 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0426 | ratio | 893 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.7871 | score | 1845 |  |
| `readability.flesch_kincaid_grade` | 12.7376 | grade | 1845 |  |
| `readability.coleman_liau_index` | 9.5739 | grade | 1845 |  |
| `readability.automated_readability_index` | 13.5247 | grade | 1845 |  |
| `readability.smog_index` | 13.6212 | grade | 67 |  |
| `syntax.clause_marker_rate` | 8.771 | markers/100 tokens | 1847 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0606 | markers/100 tokens | 1847 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2206 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6324 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0147 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0147 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1176 | commas/sentence | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6243 | tokens/100 tokens | 1847 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXVII.

Section ID: `s090`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 145 | sentences | 145 |  |
| `sentence.length.mean` | 32.7448 | tokens/sentence | 145 |  |
| `sentence.length.median` | 28 | tokens/sentence | 145 |  |
| `sentence.length.stdev` | 21.8395 | tokens | 145 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 16.0, "p75": 45.0, "p90": 63.6} | tokens | 145 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 14, "16-20": 11, "21-25": 17, "26-30": 19, "31-40": 23, "41+": 41, "6-10": 15} | sentences | 145 |  |
| `sentence.length.cv` | 0.667 | ratio | 145 |  |
| `paragraph.count` | 36 | paragraphs | 36 |  |
| `paragraph.sentence_count.mean` | 4.0278 | sentences/paragraph | 36 |  |
| `paragraph.word_count.mean` | 131.8889 | tokens/paragraph | 36 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1111 | ratio | 36 |  |
| `dialogue.character_ratio` | 0.0206 | ratio | 36 |  |
| `lexical.token_count` | 4748 | tokens | 4748 |  |
| `lexical.type_count` | 1605 | types | 1605 |  |
| `lexical.type_token_ratio` | 0.338 | ratio | 4748 |  |
| `lexical.mattr` | 0.8265 | ratio | 4748 |  |
| `lexical.mtld` | 124.5735 | tokens/factor | 4748 |  |
| `lexical.hapax_ratio` | 0.2291 | ratio | 4748 |  |
| `repetition.repeated_content_word_types` | 411 | types | 2472 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 33, "word": "whales"}, {"count": 26, "word": "now"}, {"count": 25, "word": "one"}, {"count": 23, "word": "whale"}, {"count": 20, "word": "like"}, {"count": 19, "word": "seemed"}, {"count": 18, "word": "us"}, {"count": 14, "word": "still"}, {"count": 14, "word": "time"}, {"count": 14, "word": "upon"}, {"count": 12, "word": "straits"}, {"count": 12, "word": "though"}, {"count": 11, "word": "two"}, {"count": 10, "word": "line"}, {"count": 10, "word": "long"}, {"count": 10, "word": "sea"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "almost"}, {"count": 9, "word": "away"}, {"count": 9, "word": "herd"}] | word-count list | 2472 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 247 | ngram types | 4748 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the whales"}, {"count": 8, "n": 2, "ngram": "at last"}, {"count": 8, "n": 2, "ngram": "the sea"}, {"count": 8, "n": 2, "ngram": "the straits"}, {"count": 8, "n": 2, "ngram": "upon the"}, {"count": 7, "n": 2, "ngram": "the herd"}, {"count": 6, "n": 3, "ngram": "straits of sunda"}, {"count": 6, "n": 2, "ngram": "like the"}, {"count": 6, "n": 2, "ngram": "of sunda"}, {"count": 6, "n": 2, "ngram": "one of"}] | ngram-count list | 4748 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0405 | ratio | 2472 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.1614 | score | 4746 |  |
| `readability.flesch_kincaid_grade` | 15.0085 | grade | 4746 |  |
| `readability.coleman_liau_index` | 10.7642 | grade | 4746 |  |
| `readability.automated_readability_index` | 17.047 | grade | 4746 |  |
| `readability.smog_index` | 14.6533 | grade | 144 |  |
| `syntax.clause_marker_rate` | 9.8357 | markers/100 tokens | 4748 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3176 | markers/100 tokens | 4748 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2345 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5241 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0207 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0897 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8 | commas/sentence | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1272 | tokens/100 tokens | 4748 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXVIII.

Section ID: `s091`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 40 | sentences | 40 |  |
| `sentence.length.mean` | 29.725 | tokens/sentence | 40 |  |
| `sentence.length.median` | 27 | tokens/sentence | 40 |  |
| `sentence.length.stdev` | 15.9012 | tokens | 40 |  |
| `sentence.length.percentiles` | {"p10": 13.8, "p25": 18.75, "p75": 38.25, "p90": 44.0} | tokens | 40 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 4, "16-20": 4, "21-25": 4, "26-30": 9, "31-40": 10, "41+": 6, "6-10": 2} | sentences | 40 |  |
| `sentence.length.cv` | 0.5349 | ratio | 40 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 3.3333 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 99.0833 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0 | ratio | 12 |  |
| `lexical.token_count` | 1189 | tokens | 1189 |  |
| `lexical.type_count` | 559 | types | 559 |  |
| `lexical.type_token_ratio` | 0.4701 | ratio | 1189 |  |
| `lexical.mattr` | 0.8347 | ratio | 1189 |  |
| `lexical.mtld` | 137.0233 | tokens/factor | 1189 |  |
| `lexical.hapax_ratio` | 0.3431 | ratio | 1189 |  |
| `repetition.repeated_content_word_types` | 85 | types | 625 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "harem"}, {"count": 8, "word": "like"}, {"count": 8, "word": "young"}, {"count": 7, "word": "schools"}, {"count": 7, "word": "whales"}, {"count": 6, "word": "lord"}, {"count": 6, "word": "one"}, {"count": 5, "word": "school"}, {"count": 5, "word": "upon"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "among"}, {"count": 4, "word": "full"}, {"count": 4, "word": "ladies"}, {"count": 4, "word": "ottoman"}, {"count": 4, "word": "sometimes"}, {"count": 4, "word": "though"}, {"count": 4, "word": "will"}, {"count": 3, "word": "grown"}, {"count": 3, "word": "leviathan"}, {"count": 3, "word": "love"}] | word-count list | 625 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 42 | ngram types | 1189 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the harem"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 2, "ngram": "one of"}, {"count": 3, "n": 2, "ngram": "the ladies"}, {"count": 2, "n": 3, "ngram": "my lord whale"}, {"count": 2, "n": 3, "ngram": "none but young"}, {"count": 2, "n": 3, "ngram": "of domestic bliss"}, {"count": 2, "n": 3, "ngram": "of the harem"}, {"count": 2, "n": 3, "ngram": "one of these"}, {"count": 2, "n": 3, "ngram": "the harem schools"}] | ngram-count list | 1189 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0416 | ratio | 625 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.6133 | score | 1189 |  |
| `readability.flesch_kincaid_grade` | 14.7001 | grade | 1189 |  |
| `readability.coleman_liau_index` | 11.4767 | grade | 1189 |  |
| `readability.automated_readability_index` | 16.0793 | grade | 1189 |  |
| `readability.smog_index` | 15.6777 | grade | 40 |  |
| `syntax.clause_marker_rate` | 9.8402 | markers/100 tokens | 1189 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4483 | markers/100 tokens | 1189 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.225 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.075 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.85 | commas/sentence | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1026 | tokens/100 tokens | 1189 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXXXIX.

Section ID: `s092`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 57 | sentences | 57 |  |
| `sentence.length.mean` | 24.5614 | tokens/sentence | 57 |  |
| `sentence.length.median` | 17 | tokens/sentence | 57 |  |
| `sentence.length.stdev` | 21.6844 | tokens | 57 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 10.0, "p75": 28.0, "p90": 52.4} | tokens | 57 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 13, "16-20": 4, "21-25": 5, "26-30": 6, "31-40": 3, "41+": 11, "6-10": 9} | sentences | 57 |  |
| `sentence.length.cv` | 0.8829 | ratio | 57 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 3.1667 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 77.7778 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 18 |  |
| `dialogue.character_ratio` | 0 | ratio | 18 |  |
| `lexical.token_count` | 1400 | tokens | 1400 |  |
| `lexical.type_count` | 556 | types | 556 |  |
| `lexical.type_token_ratio` | 0.3971 | ratio | 1400 |  |
| `lexical.mattr` | 0.7628 | ratio | 1400 |  |
| `lexical.mtld` | 58.7585 | tokens/factor | 1400 |  |
| `lexical.hapax_ratio` | 0.2857 | ratio | 1400 |  |
| `repetition.repeated_content_word_types` | 96 | types | 665 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "fast-fish"}, {"count": 14, "word": "loose-fish"}, {"count": 11, "word": "whale"}, {"count": 8, "word": "possession"}, {"count": 7, "word": "fish"}, {"count": 7, "word": "law"}, {"count": 6, "word": "last"}, {"count": 6, "word": "plaintiffs"}, {"count": 5, "word": "boat"}, {"count": 5, "word": "defendants"}, {"count": 5, "word": "line"}, {"count": 4, "word": "case"}, {"count": 4, "word": "erskine"}, {"count": 4, "word": "fast"}, {"count": 4, "word": "harpoons"}, {"count": 4, "word": "laws"}, {"count": 4, "word": "now"}, {"count": 4, "word": "one"}, {"count": 4, "word": "party"}, {"count": 3, "word": "abandoned"}] | word-count list | 665 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 109 | ngram types | 1400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "a fast-fish"}, {"count": 7, "n": 2, "ngram": "a loose-fish"}, {"count": 6, "n": 3, "ngram": "but a fast-fish"}, {"count": 6, "n": 2, "ngram": "fast-fish what"}, {"count": 6, "n": 2, "ngram": "the plaintiffs"}, {"count": 5, "n": 3, "ngram": "a fast-fish what"}, {"count": 5, "n": 3, "ngram": "of the law"}, {"count": 5, "n": 2, "ngram": "the fish"}, {"count": 5, "n": 2, "ngram": "the law"}, {"count": 5, "n": 2, "ngram": "the whale"}] | ngram-count list | 1400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0812 | ratio | 665 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.9852 | score | 1394 |  |
| `readability.flesch_kincaid_grade` | 12.2235 | grade | 1394 |  |
| `readability.coleman_liau_index` | 10.3397 | grade | 1394 |  |
| `readability.automated_readability_index` | 12.706 | grade | 1394 |  |
| `readability.smog_index` | 14.2241 | grade | 57 |  |
| `syntax.clause_marker_rate` | 10.7857 | markers/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5 | markers/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1228 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5088 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.386 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8947 | commas/sentence | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4286 | tokens/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XC.

Section ID: `s093`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 21.3878 | tokens/sentence | 49 |  |
| `sentence.length.median` | 16 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 18.8461 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 8.0, "p75": 25.0, "p90": 45.6} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 5, "16-20": 9, "21-25": 8, "26-30": 0, "31-40": 6, "41+": 6, "6-10": 7} | sentences | 49 |  |
| `sentence.length.cv` | 0.8812 | ratio | 49 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.2273 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 47.6364 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5909 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.1435 | ratio | 22 |  |
| `lexical.token_count` | 1048 | tokens | 1048 |  |
| `lexical.type_count` | 460 | types | 460 |  |
| `lexical.type_token_ratio` | 0.4389 | ratio | 1048 |  |
| `lexical.mattr` | 0.7985 | ratio | 1048 |  |
| `lexical.mtld` | 87.1546 | tokens/factor | 1048 |  |
| `lexical.hapax_ratio` | 0.3197 | ratio | 1048 |  |
| `repetition.repeated_content_word_types` | 70 | types | 510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "whale"}, {"count": 7, "word": "duke"}, {"count": 6, "word": "law"}, {"count": 5, "word": "fish"}, {"count": 5, "word": "head"}, {"count": 5, "word": "lord"}, {"count": 5, "word": "one"}, {"count": 5, "word": "tail"}, {"count": 5, "word": "ye"}, {"count": 4, "word": "gentleman"}, {"count": 4, "word": "king"}, {"count": 4, "word": "mariners"}, {"count": 4, "word": "now"}, {"count": 4, "word": "queen"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "bone"}, {"count": 3, "word": "case"}, {"count": 3, "word": "cinque"}, {"count": 3, "word": "english"}, {"count": 3, "word": "hard"}] | word-count list | 510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 49 | ngram types | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 2, "ngram": "the duke"}, {"count": 4, "n": 2, "ngram": "the king"}, {"count": 3, "n": 2, "ngram": "lord warden"}, {"count": 3, "n": 2, "ngram": "the cinque"}, {"count": 3, "n": 2, "ngram": "the head"}, {"count": 3, "n": 2, "ngram": "the lord"}, {"count": 3, "n": 2, "ngram": "the queen"}, {"count": 3, "n": 2, "ngram": "the tail"}, {"count": 3, "n": 2, "ngram": "whale was"}] | ngram-count list | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0569 | ratio | 510 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.845 | score | 1045 |  |
| `readability.flesch_kincaid_grade` | 10.0417 | grade | 1045 |  |
| `readability.coleman_liau_index` | 8.8531 | grade | 1045 |  |
| `readability.automated_readability_index` | 10.2921 | grade | 1045 |  |
| `readability.smog_index` | 12.0481 | grade | 48 |  |
| `syntax.clause_marker_rate` | 9.2557 | markers/100 tokens | 1048 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8168 | markers/100 tokens | 1048 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2653 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5102 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1633 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0408 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4694 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0038 | tokens/100 tokens | 1048 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCI.

Section ID: `s094`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 106 | sentences | 106 |  |
| `sentence.length.mean` | 23.5189 | tokens/sentence | 106 |  |
| `sentence.length.median` | 21 | tokens/sentence | 106 |  |
| `sentence.length.stdev` | 16.1708 | tokens | 106 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 12.0, "p75": 32.0, "p90": 43.5} | tokens | 106 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 14, "16-20": 15, "21-25": 13, "26-30": 11, "31-40": 16, "41+": 14, "6-10": 13} | sentences | 106 |  |
| `sentence.length.cv` | 0.6876 | ratio | 106 |  |
| `paragraph.count` | 51 | paragraphs | 51 |  |
| `paragraph.sentence_count.mean` | 2.0784 | sentences/paragraph | 51 |  |
| `paragraph.word_count.mean` | 48.8824 | tokens/paragraph | 51 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5882 | ratio | 51 |  |
| `dialogue.character_ratio` | 0.3121 | ratio | 51 |  |
| `lexical.token_count` | 2493 | tokens | 2493 |  |
| `lexical.type_count` | 897 | types | 897 |  |
| `lexical.type_token_ratio` | 0.3598 | ratio | 2493 |  |
| `lexical.mattr` | 0.8366 | ratio | 2493 |  |
| `lexical.mtld` | 119.9415 | tokens/factor | 2493 |  |
| `lexical.hapax_ratio` | 0.2395 | ratio | 2493 |  |
| `repetition.repeated_content_word_types` | 206 | types | 1228 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "whale"}, {"count": 23, "word": "stubb"}, {"count": 16, "word": "now"}, {"count": 12, "word": "guernsey-man"}, {"count": 10, "word": "captain"}, {"count": 9, "word": "one"}, {"count": 9, "word": "whales"}, {"count": 8, "word": "oil"}, {"count": 8, "word": "said"}, {"count": 8, "word": "well"}, {"count": 7, "word": "get"}, {"count": 7, "word": "monsieur"}, {"count": 7, "word": "nose"}, {"count": 7, "word": "ship"}, {"count": 7, "word": "tell"}, {"count": 7, "word": "will"}, {"count": 6, "word": "good"}, {"count": 6, "word": "pequod"}, {"count": 6, "word": "yes"}, {"count": 5, "word": "alongside"}] | word-count list | 1228 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 135 | ngram types | 2493 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the guernsey-man"}, {"count": 7, "n": 2, "ngram": "the captain"}, {"count": 6, "n": 2, "ngram": "tell him"}, {"count": 6, "n": 2, "ngram": "the pequod"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "his nose"}, {"count": 4, "n": 2, "ngram": "said the"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "stubb was"}, {"count": 4, "n": 2, "ngram": "the sea"}] | ngram-count list | 2493 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0513 | ratio | 1228 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.3245 | score | 2493 |  |
| `readability.flesch_kincaid_grade` | 10.3819 | grade | 2493 |  |
| `readability.coleman_liau_index` | 8.8202 | grade | 2493 |  |
| `readability.automated_readability_index` | 11.266 | grade | 2493 |  |
| `readability.smog_index` | 11.6062 | grade | 104 |  |
| `syntax.clause_marker_rate` | 9.4264 | markers/100 tokens | 2493 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.931 | markers/100 tokens | 2493 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.066 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.566 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1509 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1038 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1509 | commas/sentence | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1633 | tokens/100 tokens | 2493 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCII.

Section ID: `s095`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 28.4412 | tokens/sentence | 34 |  |
| `sentence.length.median` | 25 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 16.194 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 7.3, "p25": 19.25, "p75": 40.25, "p90": 49.8} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 2, "16-20": 3, "21-25": 9, "26-30": 3, "31-40": 3, "41+": 9, "6-10": 3} | sentences | 34 |  |
| `sentence.length.cv` | 0.5694 | ratio | 34 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 4.25 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 120.875 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0 | ratio | 8 |  |
| `lexical.token_count` | 967 | tokens | 967 |  |
| `lexical.type_count` | 474 | types | 474 |  |
| `lexical.type_token_ratio` | 0.4902 | ratio | 967 |  |
| `lexical.mattr` | 0.8304 | ratio | 967 |  |
| `lexical.mtld` | 119.1208 | tokens/factor | 967 |  |
| `lexical.hapax_ratio` | 0.3702 | ratio | 967 |  |
| `repetition.repeated_content_word_types` | 58 | types | 484 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "ambergris"}, {"count": 6, "word": "whale"}, {"count": 5, "word": "found"}, {"count": 4, "word": "also"}, {"count": 4, "word": "amber"}, {"count": 4, "word": "now"}, {"count": 4, "word": "oil"}, {"count": 3, "word": "always"}, {"count": 3, "word": "fragrant"}, {"count": 3, "word": "greenland"}, {"count": 3, "word": "hard"}, {"count": 3, "word": "say"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "though"}, {"count": 3, "word": "two"}, {"count": 3, "word": "used"}, {"count": 3, "word": "whalemen"}, {"count": 3, "word": "whales"}, {"count": 2, "word": "blubber"}] | word-count list | 484 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 18 | ngram types | 967 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "ambergris is"}, {"count": 3, "n": 2, "ngram": "found in"}, {"count": 2, "n": 3, "ngram": "found in the"}, {"count": 2, "n": 3, "ngram": "in that manner"}, {"count": 2, "n": 3, "ngram": "on that subject"}, {"count": 2, "n": 3, "ngram": "that saying of"}, {"count": 2, "n": 2, "ngram": "carry it"}, {"count": 2, "n": 2, "ngram": "might be"}, {"count": 2, "n": 2, "ngram": "say that"}, {"count": 2, "n": 2, "ngram": "saying of"}] | ngram-count list | 967 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0372 | ratio | 484 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.5859 | score | 966 |  |
| `readability.flesch_kincaid_grade` | 12.9829 | grade | 966 |  |
| `readability.coleman_liau_index` | 9.746 | grade | 966 |  |
| `readability.automated_readability_index` | 14.0733 | grade | 966 |  |
| `readability.smog_index` | 13.6355 | grade | 34 |  |
| `syntax.clause_marker_rate` | 11.0651 | markers/100 tokens | 967 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.7911 | markers/100 tokens | 967 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3529 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7059 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1176 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8235 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.241 | tokens/100 tokens | 967 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCIII.

Section ID: `s096`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 63 | sentences | 63 |  |
| `sentence.length.mean` | 25.3968 | tokens/sentence | 63 |  |
| `sentence.length.median` | 21 | tokens/sentence | 63 |  |
| `sentence.length.stdev` | 19.3649 | tokens | 63 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 11.5, "p75": 30.5, "p90": 53.0} | tokens | 63 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 7, "16-20": 9, "21-25": 8, "26-30": 8, "31-40": 5, "41+": 11, "6-10": 10} | sentences | 63 |  |
| `sentence.length.cv` | 0.7625 | ratio | 63 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 4.2 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 106.6667 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0667 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0278 | ratio | 15 |  |
| `lexical.token_count` | 1600 | tokens | 1600 |  |
| `lexical.type_count` | 716 | types | 716 |  |
| `lexical.type_token_ratio` | 0.4475 | ratio | 1600 |  |
| `lexical.mattr` | 0.837 | ratio | 1600 |  |
| `lexical.mtld` | 125.4898 | tokens/factor | 1600 |  |
| `lexical.hapax_ratio` | 0.3331 | ratio | 1600 |  |
| `repetition.repeated_content_word_types` | 113 | types | 846 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "pip"}, {"count": 11, "word": "stubb"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "though"}, {"count": 8, "word": "boat"}, {"count": 6, "word": "like"}, {"count": 6, "word": "poor"}, {"count": 6, "word": "sea"}, {"count": 5, "word": "boats"}, {"count": 5, "word": "line"}, {"count": 5, "word": "little"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "advice"}, {"count": 4, "word": "jump"}, {"count": 4, "word": "last"}, {"count": 4, "word": "negro"}, {"count": 4, "word": "pip's"}, {"count": 4, "word": "ship"}] | word-count list | 846 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 51 | ngram types | 1600 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 2, "ngram": "the boat"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "little negro"}, {"count": 4, "n": 2, "ngram": "the line"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "now in"}, {"count": 3, "n": 2, "ngram": "pip was"}, {"count": 3, "n": 2, "ngram": "poor pip"}, {"count": 3, "n": 2, "ngram": "the boats"}] | ngram-count list | 1600 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0461 | ratio | 846 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.84 | score | 1600 |  |
| `readability.flesch_kincaid_grade` | 12.059 | grade | 1600 |  |
| `readability.coleman_liau_index` | 9.8693 | grade | 1600 |  |
| `readability.automated_readability_index` | 12.7637 | grade | 1600 |  |
| `readability.smog_index` | 13.1797 | grade | 63 |  |
| `syntax.clause_marker_rate` | 11 | markers/100 tokens | 1600 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6875 | markers/100 tokens | 1600 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1587 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5556 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0476 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1111 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6508 | commas/sentence | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.125 | tokens/100 tokens | 1600 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCIV.

Section ID: `s097`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 52 | sentences | 52 |  |
| `sentence.length.mean` | 24.3269 | tokens/sentence | 52 |  |
| `sentence.length.median` | 19 | tokens/sentence | 52 |  |
| `sentence.length.stdev` | 23.7379 | tokens | 52 |  |
| `sentence.length.percentiles` | {"p10": 7.1, "p25": 10.75, "p75": 29.0, "p90": 43.6} | tokens | 52 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 9, "16-20": 6, "21-25": 6, "26-30": 7, "31-40": 5, "41+": 6, "6-10": 9} | sentences | 52 |  |
| `sentence.length.cv` | 0.9758 | ratio | 52 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 3.4667 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 84.3333 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0 | ratio | 15 |  |
| `lexical.token_count` | 1265 | tokens | 1265 |  |
| `lexical.type_count` | 584 | types | 584 |  |
| `lexical.type_token_ratio` | 0.4617 | ratio | 1265 |  |
| `lexical.mattr` | 0.8014 | ratio | 1265 |  |
| `lexical.mtld` | 89.1843 | tokens/factor | 1265 |  |
| `lexical.hapax_ratio` | 0.3478 | ratio | 1265 |  |
| `repetition.repeated_content_word_types` | 78 | types | 626 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "sperm"}, {"count": 9, "word": "squeeze"}, {"count": 8, "word": "hands"}, {"count": 7, "word": "like"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "much"}, {"count": 4, "word": "one"}, {"count": 4, "word": "part"}, {"count": 4, "word": "squeezing"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "along"}, {"count": 3, "word": "business"}, {"count": 3, "word": "called"}, {"count": 3, "word": "case"}, {"count": 3, "word": "first"}, {"count": 3, "word": "found"}, {"count": 3, "word": "let"}, {"count": 3, "word": "long"}, {"count": 3, "word": "now"}, {"count": 3, "word": "substance"}] | word-count list | 626 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 56 | ngram types | 1265 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "that sperm"}, {"count": 3, "n": 2, "ngram": "hands in"}, {"count": 3, "n": 2, "ngram": "let us"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "my hands"}, {"count": 3, "n": 2, "ngram": "part of"}, {"count": 3, "n": 2, "ngram": "the sperm"}, {"count": 2, "n": 3, "ngram": "ere going to"}, {"count": 2, "n": 3, "ngram": "from the tapering"}, {"count": 2, "n": 3, "ngram": "from the whale"}] | ngram-count list | 1265 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0511 | ratio | 626 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.7476 | score | 1265 |  |
| `readability.flesch_kincaid_grade` | 12.3268 | grade | 1265 |  |
| `readability.coleman_liau_index` | 9.9572 | grade | 1265 |  |
| `readability.automated_readability_index` | 12.7892 | grade | 1265 |  |
| `readability.smog_index` | 13.8776 | grade | 50 |  |
| `syntax.clause_marker_rate` | 9.4862 | markers/100 tokens | 1265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5059 | markers/100 tokens | 1265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1346 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6346 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0192 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0962 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1731 | commas/sentence | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.4506 | tokens/100 tokens | 1265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCV.

Section ID: `s098`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 17 | sentences | 17 |  |
| `sentence.length.mean` | 29.3529 | tokens/sentence | 17 |  |
| `sentence.length.median` | 28 | tokens/sentence | 17 |  |
| `sentence.length.stdev` | 19.3754 | tokens | 17 |  |
| `sentence.length.percentiles` | {"p10": 2.6, "p25": 14.0, "p75": 46.0, "p90": 54.8} | tokens | 17 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 0, "21-25": 2, "26-30": 1, "31-40": 2, "41+": 6, "6-10": 0} | sentences | 17 |  |
| `sentence.length.cv` | 0.6601 | ratio | 17 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3.4 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 99.8 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 499 | tokens | 499 |  |
| `lexical.type_count` | 287 | types | 287 |  |
| `lexical.type_token_ratio` | 0.5752 | ratio | 499 |  |
| `lexical.mattr` | 0.7979 | ratio | 499 |  |
| `lexical.mtld` | 98.5284 | tokens/factor | 499 |  |
| `lexical.hapax_ratio` | 0.481 | ratio | 499 |  |
| `repetition.repeated_content_word_types` | 12 | types | 246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "idol"}, {"count": 4, "word": "mincer"}, {"count": 3, "word": "bible"}, {"count": 3, "word": "leaves"}, {"count": 3, "word": "now"}, {"count": 3, "word": "pelt"}, {"count": 2, "word": "along"}, {"count": 2, "word": "diameter"}, {"count": 2, "word": "lengthwise"}, {"count": 2, "word": "nigh"}, {"count": 2, "word": "office"}, {"count": 2, "word": "two"}] | word-count list | 246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 499 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "bible leaves"}, {"count": 3, "n": 2, "ngram": "the mincer"}, {"count": 2, "n": 2, "ngram": "an idol"}, {"count": 2, "n": 2, "ngram": "the pelt"}] | ngram-count list | 499 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0447 | ratio | 246 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.8108 | score | 497 |  |
| `readability.flesch_kincaid_grade` | 14.3075 | grade | 497 |  |
| `readability.coleman_liau_index` | 9.5474 | grade | 497 |  |
| `readability.automated_readability_index` | 15.1683 | grade | 497 |  |
| `readability.smog_index` | 13.8167 | grade | 16 | SMOG is unreliable with fewer than 30 sentences (found 16) |
| `syntax.clause_marker_rate` | 9.6192 | markers/100 tokens | 499 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.01 | markers/100 tokens | 499 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1176 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8824 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1765 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8824 | commas/sentence | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2024 | tokens/100 tokens | 499 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCVI.

Section ID: `s099`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 82 | sentences | 82 |  |
| `sentence.length.mean` | 22.1341 | tokens/sentence | 82 |  |
| `sentence.length.median` | 19 | tokens/sentence | 82 |  |
| `sentence.length.stdev` | 17.2434 | tokens | 82 |  |
| `sentence.length.percentiles` | {"p10": 6.1, "p25": 12.25, "p75": 28.0, "p90": 35.0} | tokens | 82 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 11, "16-20": 17, "21-25": 12, "26-30": 7, "31-40": 11, "41+": 6, "6-10": 10} | sentences | 82 |  |
| `sentence.length.cv` | 0.779 | ratio | 82 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 6.3077 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 139.6154 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0769 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0195 | ratio | 13 |  |
| `lexical.token_count` | 1815 | tokens | 1815 |  |
| `lexical.type_count` | 774 | types | 774 |  |
| `lexical.type_token_ratio` | 0.4264 | ratio | 1815 |  |
| `lexical.mattr` | 0.7923 | ratio | 1815 |  |
| `lexical.mtld` | 80.7826 | tokens/factor | 1815 |  |
| `lexical.hapax_ratio` | 0.3113 | ratio | 1815 |  |
| `repetition.repeated_content_word_types` | 134 | types | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "fire"}, {"count": 7, "word": "man"}, {"count": 6, "word": "side"}, {"count": 6, "word": "try-works"}, {"count": 6, "word": "works"}, {"count": 5, "word": "even"}, {"count": 5, "word": "flames"}, {"count": 5, "word": "like"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "smoke"}, {"count": 5, "word": "time"}, {"count": 4, "word": "back"}, {"count": 4, "word": "darkness"}, {"count": 4, "word": "first"}, {"count": 4, "word": "iron"}, {"count": 4, "word": "night"}, {"count": 4, "word": "now"}, {"count": 4, "word": "ship"}, {"count": 4, "word": "sun"}, {"count": 4, "word": "tiller"}] | word-count list | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 68 | ngram types | 1815 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the works"}, {"count": 4, "n": 3, "ngram": "of the works"}, {"count": 4, "n": 2, "ngram": "the try-works"}, {"count": 4, "n": 2, "ngram": "the wind"}, {"count": 3, "n": 3, "ngram": "of the fire"}, {"count": 3, "n": 2, "ngram": "the deck"}, {"count": 3, "n": 2, "ngram": "the fire"}, {"count": 3, "n": 2, "ngram": "the sea"}, {"count": 2, "n": 3, "ngram": "for the time"}, {"count": 2, "n": 3, "ngram": "heat of the"}] | ngram-count list | 1815 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0498 | ratio | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.5262 | score | 1815 |  |
| `readability.flesch_kincaid_grade` | 10.0369 | grade | 1815 |  |
| `readability.coleman_liau_index` | 9.1397 | grade | 1815 |  |
| `readability.automated_readability_index` | 10.6855 | grade | 1815 |  |
| `readability.smog_index` | 11.6866 | grade | 82 |  |
| `syntax.clause_marker_rate` | 9.146 | markers/100 tokens | 1815 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6915 | markers/100 tokens | 1815 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2073 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.561 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0244 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0732 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9024 | commas/sentence | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4325 | tokens/100 tokens | 1815 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCVII.

Section ID: `s100`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 22 | tokens/sentence | 11 |  |
| `sentence.length.median` | 22 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 10.8962 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 14.5, "p75": 29.0, "p90": 37.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 0, "21-25": 3, "26-30": 1, "31-40": 3, "41+": 0, "6-10": 1} | sentences | 11 |  |
| `sentence.length.cv` | 0.4953 | ratio | 11 |  |
| `paragraph.count` | 4 | paragraphs | 4 |  |
| `paragraph.sentence_count.mean` | 2.75 | sentences/paragraph | 4 |  |
| `paragraph.word_count.mean` | 60.5 | tokens/paragraph | 4 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 4 |  |
| `dialogue.character_ratio` | 0 | ratio | 4 |  |
| `lexical.token_count` | 242 | tokens | 242 |  |
| `lexical.type_count` | 152 | types | 152 |  |
| `lexical.type_token_ratio` | 0.6281 | ratio | 242 |  |
| `lexical.mattr` | 0.8044 | ratio | 242 |  |
| `lexical.mtld` | 85.2012 | tokens/factor | 242 |  |
| `lexical.hapax_ratio` | 0.5083 | ratio | 242 |  |
| `repetition.repeated_content_word_types` | 9 | types | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "oil"}, {"count": 2, "word": "dark"}, {"count": 2, "word": "hunts"}, {"count": 2, "word": "lamp"}, {"count": 2, "word": "lamps"}, {"count": 2, "word": "light"}, {"count": 2, "word": "pequod's"}, {"count": 2, "word": "try-works"}, {"count": 2, "word": "whaleman"}] | word-count list | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "in the dark"}, {"count": 2, "n": 3, "ngram": "the dark and"}, {"count": 2, "n": 2, "ngram": "dark and"}, {"count": 2, "n": 2, "ngram": "of lamps"}, {"count": 2, "n": 2, "ngram": "the dark"}, {"count": 2, "n": 2, "ngram": "the pequod's"}, {"count": 2, "n": 2, "ngram": "the whaleman"}] | ngram-count list | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0342 | ratio | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.6455 | score | 242 |  |
| `readability.flesch_kincaid_grade` | 9.5685 | grade | 242 |  |
| `readability.coleman_liau_index` | 8.4398 | grade | 242 |  |
| `readability.automated_readability_index` | 10.0643 | grade | 242 |  |
| `readability.smog_index` | 11.0224 | grade | 11 | SMOG is unreliable with fewer than 30 sentences (found 11) |
| `syntax.clause_marker_rate` | 10.7438 | markers/100 tokens | 242 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3058 | markers/100 tokens | 242 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8182 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0909 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 242 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCVIII.

Section ID: `s101`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 27 | sentences | 27 |  |
| `sentence.length.mean` | 37.7778 | tokens/sentence | 27 |  |
| `sentence.length.median` | 19 | tokens/sentence | 27 |  |
| `sentence.length.stdev` | 40.8995 | tokens | 27 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 8.5, "p75": 46.0, "p90": 87.0} | tokens | 27 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 1, "16-20": 4, "21-25": 1, "26-30": 0, "31-40": 3, "41+": 9, "6-10": 4} | sentences | 27 |  |
| `sentence.length.cv` | 1.0826 | ratio | 27 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 113.3333 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.0033 | ratio | 9 |  |
| `lexical.token_count` | 1020 | tokens | 1020 |  |
| `lexical.type_count` | 499 | types | 499 |  |
| `lexical.type_token_ratio` | 0.4892 | ratio | 1020 |  |
| `lexical.mattr` | 0.808 | ratio | 1020 |  |
| `lexical.mtld` | 104.5802 | tokens/factor | 1020 |  |
| `lexical.hapax_ratio` | 0.3706 | ratio | 1020 |  |
| `repetition.repeated_content_word_types` | 63 | types | 521 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "oil"}, {"count": 6, "word": "go"}, {"count": 6, "word": "great"}, {"count": 5, "word": "casks"}, {"count": 5, "word": "last"}, {"count": 5, "word": "ship"}, {"count": 4, "word": "away"}, {"count": 4, "word": "deck"}, {"count": 4, "word": "like"}, {"count": 4, "word": "many"}, {"count": 4, "word": "try-works"}, {"count": 3, "word": "along"}, {"count": 3, "word": "day"}, {"count": 3, "word": "leviathan"}, {"count": 3, "word": "now"}, {"count": 3, "word": "oh"}, {"count": 3, "word": "old"}, {"count": 3, "word": "one"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "time"}] | word-count list | 521 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "and go through"}, {"count": 2, "n": 3, "ngram": "by the combined"}, {"count": 2, "n": 3, "ngram": "is the time"}, {"count": 2, "n": 3, "ngram": "many is the"}, {"count": 2, "n": 3, "ngram": "of the whale"}, {"count": 2, "n": 3, "ngram": "oil and bone"}, {"count": 2, "n": 3, "ngram": "there she blows"}, {"count": 2, "n": 2, "ngram": "along the"}] | ngram-count list | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0269 | ratio | 521 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.3182 | score | 1020 |  |
| `readability.flesch_kincaid_grade` | 16.1839 | grade | 1020 |  |
| `readability.coleman_liau_index` | 9.9053 | grade | 1020 |  |
| `readability.automated_readability_index` | 18.677 | grade | 1020 |  |
| `readability.smog_index` | 14.8161 | grade | 27 | SMOG is unreliable with fewer than 30 sentences (found 27) |
| `syntax.clause_marker_rate` | 10.3922 | markers/100 tokens | 1020 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2353 | markers/100 tokens | 1020 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7778 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2963 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.7407 | commas/sentence | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6667 | tokens/100 tokens | 1020 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XCIX.

Section ID: `s102`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 131 | sentences | 131 |  |
| `sentence.length.mean` | 18.5344 | tokens/sentence | 131 |  |
| `sentence.length.median` | 13 | tokens/sentence | 131 |  |
| `sentence.length.stdev` | 17.9479 | tokens | 131 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 26.0, "p90": 36.0} | tokens | 131 |  |
| `sentence.length.histogram` | {"0-5": 24, "11-15": 18, "16-20": 16, "21-25": 11, "26-30": 14, "31-40": 8, "41+": 12, "6-10": 28} | sentences | 131 |  |
| `sentence.length.cv` | 0.9684 | ratio | 131 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 5.6957 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 105.5652 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6957 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.7318 | ratio | 23 |  |
| `lexical.token_count` | 2428 | tokens | 2428 |  |
| `lexical.type_count` | 906 | types | 906 |  |
| `lexical.type_token_ratio` | 0.3731 | ratio | 2428 |  |
| `lexical.mattr` | 0.8079 | ratio | 2428 |  |
| `lexical.mtld` | 85.2748 | tokens/factor | 2428 |  |
| `lexical.hapax_ratio` | 0.2566 | ratio | 2428 |  |
| `repetition.repeated_content_word_types` | 185 | types | 1225 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "look"}, {"count": 20, "word": "now"}, {"count": 18, "word": "old"}, {"count": 13, "word": "sun"}, {"count": 12, "word": "doubloon"}, {"count": 11, "word": "gold"}, {"count": 10, "word": "comes"}, {"count": 10, "word": "round"}, {"count": 8, "word": "one"}, {"count": 8, "word": "sign"}, {"count": 8, "word": "signs"}, {"count": 8, "word": "us"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "coin"}, {"count": 6, "word": "caw"}, {"count": 6, "word": "doubloons"}, {"count": 6, "word": "goes"}, {"count": 6, "word": "like"}, {"count": 6, "word": "things"}, {"count": 6, "word": "ye"}] | word-count list | 1225 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 146 | ngram types | 2428 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the sun"}, {"count": 6, "n": 2, "ngram": "the doubloon"}, {"count": 5, "n": 3, "ngram": "your doubloons of"}, {"count": 5, "n": 2, "ngram": "caw caw"}, {"count": 5, "n": 2, "ngram": "doubloons of"}, {"count": 5, "n": 2, "ngram": "signs and"}, {"count": 5, "n": 2, "ngram": "the old"}, {"count": 5, "n": 2, "ngram": "your doubloons"}, {"count": 4, "n": 3, "ngram": "caw caw caw"}, {"count": 4, "n": 2, "ngram": "here comes"}] | ngram-count list | 2428 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0931 | ratio | 1225 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.8057 | score | 2428 |  |
| `readability.flesch_kincaid_grade` | 7.5694 | grade | 2428 |  |
| `readability.coleman_liau_index` | 7.4089 | grade | 2428 |  |
| `readability.automated_readability_index` | 7.7072 | grade | 2428 |  |
| `readability.smog_index` | 9.6751 | grade | 131 |  |
| `syntax.clause_marker_rate` | 10.832 | markers/100 tokens | 2428 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4596 | markers/100 tokens | 2428 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0382 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5802 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0992 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2824 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0229 | commas/sentence | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8237 | tokens/100 tokens | 2428 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER C. LEG AND ARM.

Section ID: `s103`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 107 | sentences | 107 |  |
| `sentence.length.mean` | 25.2523 | tokens/sentence | 107 |  |
| `sentence.length.median` | 17 | tokens/sentence | 107 |  |
| `sentence.length.stdev` | 21.3213 | tokens | 107 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 35.5, "p90": 58.4} | tokens | 107 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 12, "16-20": 16, "21-25": 8, "26-30": 7, "31-40": 9, "41+": 23, "6-10": 20} | sentences | 107 |  |
| `sentence.length.cv` | 0.8443 | ratio | 107 |  |
| `paragraph.count` | 43 | paragraphs | 43 |  |
| `paragraph.sentence_count.mean` | 2.4884 | sentences/paragraph | 43 |  |
| `paragraph.word_count.mean` | 62.8372 | tokens/paragraph | 43 |  |
| `paragraph.dialogue_tagged_ratio` | 0.814 | ratio | 43 |  |
| `dialogue.character_ratio` | 0.5867 | ratio | 43 |  |
| `lexical.token_count` | 2702 | tokens | 2702 |  |
| `lexical.type_count` | 936 | types | 936 |  |
| `lexical.type_token_ratio` | 0.3464 | ratio | 2702 |  |
| `lexical.mattr` | 0.823 | ratio | 2702 |  |
| `lexical.mtld` | 97.4207 | tokens/factor | 2702 |  |
| `lexical.hapax_ratio` | 0.2321 | ratio | 2702 |  |
| `repetition.repeated_content_word_types` | 218 | types | 1360 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "captain"}, {"count": 19, "word": "ahab"}, {"count": 19, "word": "arm"}, {"count": 13, "word": "bunger"}, {"count": 13, "word": "whale"}, {"count": 12, "word": "like"}, {"count": 12, "word": "one"}, {"count": 11, "word": "cried"}, {"count": 11, "word": "see"}, {"count": 11, "word": "white"}, {"count": 9, "word": "know"}, {"count": 8, "word": "boat"}, {"count": 8, "word": "ivory"}, {"count": 8, "word": "leg"}, {"count": 8, "word": "line"}, {"count": 8, "word": "man"}, {"count": 8, "word": "way"}, {"count": 7, "word": "now"}, {"count": 7, "word": "old"}, {"count": 7, "word": "said"}] | word-count list | 1360 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 186 | ngram types | 2702 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the white"}, {"count": 7, "n": 2, "ngram": "like a"}, {"count": 6, "n": 3, "ngram": "the white whale"}, {"count": 6, "n": 2, "ngram": "said the"}, {"count": 6, "n": 2, "ngram": "the line"}, {"count": 6, "n": 2, "ngram": "white whale"}, {"count": 5, "n": 2, "ngram": "cried ahab"}, {"count": 5, "n": 2, "ngram": "the captain"}, {"count": 4, "n": 3, "ngram": "on the line"}, {"count": 4, "n": 2, "ngram": "his ivory"}] | ngram-count list | 2702 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.061 | ratio | 1360 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.8029 | score | 2702 |  |
| `readability.flesch_kincaid_grade` | 10.8144 | grade | 2702 |  |
| `readability.coleman_liau_index` | 7.9038 | grade | 2702 |  |
| `readability.automated_readability_index` | 11.4602 | grade | 2702 |  |
| `readability.smog_index` | 11.2081 | grade | 104 |  |
| `syntax.clause_marker_rate` | 8.3642 | markers/100 tokens | 2702 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1458 | markers/100 tokens | 2702 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1028 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.486 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1963 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1682 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7009 | commas/sentence | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5914 | tokens/100 tokens | 2702 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CI.

Section ID: `s104`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 67 | sentences | 67 |  |
| `sentence.length.mean` | 26.4478 | tokens/sentence | 67 |  |
| `sentence.length.median` | 21 | tokens/sentence | 67 |  |
| `sentence.length.stdev` | 22.0104 | tokens | 67 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 41.5, "p90": 54.8} | tokens | 67 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 4, "16-20": 8, "21-25": 6, "26-30": 5, "31-40": 5, "41+": 18, "6-10": 7} | sentences | 67 |  |
| `sentence.length.cv` | 0.8322 | ratio | 67 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 4.7857 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 126.5714 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.011 | ratio | 14 |  |
| `lexical.token_count` | 1772 | tokens | 1772 |  |
| `lexical.type_count` | 707 | types | 707 |  |
| `lexical.type_token_ratio` | 0.399 | ratio | 1772 |  |
| `lexical.mattr` | 0.8136 | ratio | 1772 |  |
| `lexical.mtld` | 99.2334 | tokens/factor | 1772 |  |
| `lexical.hapax_ratio` | 0.2782 | ratio | 1772 |  |
| `repetition.repeated_content_word_types` | 130 | types | 866 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "english"}, {"count": 9, "word": "good"}, {"count": 9, "word": "ship"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "dutch"}, {"count": 7, "word": "beer"}, {"count": 7, "word": "lbs"}, {"count": 6, "word": "fishery"}, {"count": 6, "word": "house"}, {"count": 6, "word": "whaling"}, {"count": 5, "word": "beef"}, {"count": 5, "word": "bread"}, {"count": 5, "word": "fine"}, {"count": 5, "word": "first"}, {"count": 5, "word": "flip"}, {"count": 5, "word": "great"}, {"count": 5, "word": "long"}, {"count": 5, "word": "must"}, {"count": 5, "word": "samuel"}, {"count": 5, "word": "say"}] | word-count list | 866 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 77 | ngram types | 1772 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "000 lbs"}, {"count": 6, "n": 2, "ngram": "the english"}, {"count": 4, "n": 3, "ngram": "000 lbs of"}, {"count": 4, "n": 2, "ngram": "lbs of"}, {"count": 4, "n": 2, "ngram": "low dutch"}, {"count": 4, "n": 2, "ngram": "the first"}, {"count": 4, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "dr snodhead"}, {"count": 3, "n": 2, "ngram": "english whalers"}, {"count": 3, "n": 2, "ngram": "fitted out"}] | ngram-count list | 1772 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0577 | ratio | 866 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.2811 | score | 1740 |  |
| `readability.flesch_kincaid_grade` | 11.6797 | grade | 1740 |  |
| `readability.coleman_liau_index` | 9.1081 | grade | 1740 |  |
| `readability.automated_readability_index` | 12.603 | grade | 1740 |  |
| `readability.smog_index` | 12.7964 | grade | 66 |  |
| `syntax.clause_marker_rate` | 10.6659 | markers/100 tokens | 1772 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7246 | markers/100 tokens | 1772 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1791 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5672 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0448 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7015 | commas/sentence | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9029 | tokens/100 tokens | 1772 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CII.

Section ID: `s105`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 59 | sentences | 59 |  |
| `sentence.length.mean` | 26.2203 | tokens/sentence | 59 |  |
| `sentence.length.median` | 23 | tokens/sentence | 59 |  |
| `sentence.length.stdev` | 16.5264 | tokens | 59 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 12.5, "p75": 37.5, "p90": 50.2} | tokens | 59 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 4, "16-20": 9, "21-25": 7, "26-30": 5, "31-40": 9, "41+": 13, "6-10": 4} | sentences | 59 |  |
| `sentence.length.cv` | 0.6303 | ratio | 59 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 3.9333 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 103.1333 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0213 | ratio | 15 |  |
| `lexical.token_count` | 1547 | tokens | 1547 |  |
| `lexical.type_count` | 719 | types | 719 |  |
| `lexical.type_token_ratio` | 0.4648 | ratio | 1547 |  |
| `lexical.mattr` | 0.8139 | ratio | 1547 |  |
| `lexical.mtld` | 100.8353 | tokens/factor | 1547 |  |
| `lexical.hapax_ratio` | 0.3478 | ratio | 1547 |  |
| `repetition.repeated_content_word_types` | 107 | types | 810 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "whale"}, {"count": 9, "word": "skeleton"}, {"count": 8, "word": "now"}, {"count": 8, "word": "upon"}, {"count": 6, "word": "great"}, {"count": 5, "word": "among"}, {"count": 5, "word": "loom"}, {"count": 4, "word": "arsacidean"}, {"count": 4, "word": "bones"}, {"count": 4, "word": "king"}, {"count": 4, "word": "one"}, {"count": 4, "word": "parts"}, {"count": 4, "word": "priests"}, {"count": 4, "word": "sir"}, {"count": 4, "word": "skull"}, {"count": 4, "word": "sperm"}, {"count": 4, "word": "tranquo"}, {"count": 4, "word": "weaver"}, {"count": 3, "word": "clifford"}, {"count": 3, "word": "deck"}] | word-count list | 810 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 49 | ngram types | 1547 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "the great"}, {"count": 4, "n": 2, "ngram": "the skeleton"}, {"count": 3, "n": 2, "ngram": "sir clifford"}, {"count": 3, "n": 2, "ngram": "the priests"}, {"count": 3, "n": 2, "ngram": "the skull"}, {"count": 2, "n": 3, "ngram": "i marvelled that"}, {"count": 2, "n": 3, "ngram": "in the skull"}, {"count": 2, "n": 3, "ngram": "marvelled that the"}, {"count": 2, "n": 3, "ngram": "of the whale"}] | ngram-count list | 1547 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0444 | ratio | 810 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.0362 | score | 1547 |  |
| `readability.flesch_kincaid_grade` | 12.5152 | grade | 1547 |  |
| `readability.coleman_liau_index` | 10.4756 | grade | 1547 |  |
| `readability.automated_readability_index` | 13.6318 | grade | 1547 |  |
| `readability.smog_index` | 13.6208 | grade | 59 |  |
| `syntax.clause_marker_rate` | 8.8559 | markers/100 tokens | 1547 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.426 | markers/100 tokens | 1547 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2203 | ratio | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7119 | ratio | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1186 | ratio | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0847 | ratio | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3898 | commas/sentence | 59 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.905 | tokens/100 tokens | 1547 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CIII.

Section ID: `s106`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 35 | sentences | 35 |  |
| `sentence.length.mean` | 26.2857 | tokens/sentence | 35 |  |
| `sentence.length.median` | 23 | tokens/sentence | 35 |  |
| `sentence.length.stdev` | 18.9805 | tokens | 35 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 17.0, "p75": 31.0, "p90": 43.6} | tokens | 35 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 1, "16-20": 7, "21-25": 6, "26-30": 5, "31-40": 4, "41+": 5, "6-10": 4} | sentences | 35 |  |
| `sentence.length.cv` | 0.7221 | ratio | 35 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 3.1818 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 83.6364 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 11 |  |
| `dialogue.character_ratio` | 0 | ratio | 11 |  |
| `lexical.token_count` | 920 | tokens | 920 |  |
| `lexical.type_count` | 409 | types | 409 |  |
| `lexical.type_token_ratio` | 0.4446 | ratio | 920 |  |
| `lexical.mattr` | 0.8265 | ratio | 920 |  |
| `lexical.mtld` | 107.5889 | tokens/factor | 920 |  |
| `lexical.hapax_ratio` | 0.2957 | ratio | 920 |  |
| `repetition.repeated_content_word_types` | 79 | types | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "feet"}, {"count": 8, "word": "skeleton"}, {"count": 8, "word": "whale"}, {"count": 7, "word": "ribs"}, {"count": 6, "word": "length"}, {"count": 6, "word": "one"}, {"count": 5, "word": "spine"}, {"count": 4, "word": "invested"}, {"count": 4, "word": "largest"}, {"count": 4, "word": "like"}, {"count": 4, "word": "living"}, {"count": 4, "word": "long"}, {"count": 4, "word": "middle"}, {"count": 4, "word": "now"}, {"count": 4, "word": "part"}, {"count": 4, "word": "something"}, {"count": 3, "word": "bulk"}, {"count": 3, "word": "depth"}, {"count": 3, "word": "general"}, {"count": 3, "word": "inches"}] | word-count list | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 58 | ngram types | 920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "in length"}, {"count": 4, "n": 2, "ngram": "the largest"}, {"count": 4, "n": 2, "ngram": "the skeleton"}, {"count": 3, "n": 3, "ngram": "something less than"}, {"count": 3, "n": 2, "ngram": "feet and"}, {"count": 3, "n": 2, "ngram": "feet in"}, {"count": 3, "n": 2, "ngram": "less than"}, {"count": 3, "n": 2, "ngram": "something less"}, {"count": 3, "n": 2, "ngram": "that part"}, {"count": 3, "n": 2, "ngram": "the living"}] | ngram-count list | 920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0695 | ratio | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.0252 | score | 920 |  |
| `readability.flesch_kincaid_grade` | 11.8356 | grade | 920 |  |
| `readability.coleman_liau_index` | 9.3102 | grade | 920 |  |
| `readability.automated_readability_index` | 12.7287 | grade | 920 |  |
| `readability.smog_index` | 13.1642 | grade | 35 |  |
| `syntax.clause_marker_rate` | 8.3696 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3696 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1143 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6571 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0286 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0286 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6857 | commas/sentence | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5217 | tokens/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CIV.

Section ID: `s107`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 53 | sentences | 53 |  |
| `sentence.length.mean` | 26.7358 | tokens/sentence | 53 |  |
| `sentence.length.median` | 23 | tokens/sentence | 53 |  |
| `sentence.length.stdev` | 18.586 | tokens | 53 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 11.0, "p75": 37.0, "p90": 49.6} | tokens | 53 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 5, "16-20": 7, "21-25": 4, "26-30": 2, "31-40": 11, "41+": 11, "6-10": 8} | sentences | 53 |  |
| `sentence.length.cv` | 0.6952 | ratio | 53 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 4.4167 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 118.0833 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0833 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.1126 | ratio | 12 |  |
| `lexical.token_count` | 1417 | tokens | 1417 |  |
| `lexical.type_count` | 656 | types | 656 |  |
| `lexical.type_token_ratio` | 0.4629 | ratio | 1417 |  |
| `lexical.mattr` | 0.8117 | ratio | 1417 |  |
| `lexical.mtld` | 105.4656 | tokens/factor | 1417 |  |
| `lexical.hapax_ratio` | 0.3557 | ratio | 1417 |  |
| `repetition.repeated_content_word_types` | 84 | types | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "upon"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "leviathan"}, {"count": 7, "word": "temple"}, {"count": 7, "word": "time"}, {"count": 6, "word": "whales"}, {"count": 5, "word": "great"}, {"count": 5, "word": "one"}, {"count": 5, "word": "present"}, {"count": 4, "word": "almost"}, {"count": 4, "word": "bones"}, {"count": 4, "word": "mighty"}, {"count": 4, "word": "said"}, {"count": 4, "word": "though"}, {"count": 3, "word": "alabama"}, {"count": 3, "word": "among"}, {"count": 3, "word": "bulk"}, {"count": 3, "word": "discovered"}, {"count": 3, "word": "fossil"}, {"count": 3, "word": "fossils"}] | word-count list | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 36 | ngram types | 1417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 3, "ngram": "of the whale"}, {"count": 4, "n": 2, "ngram": "this leviathan"}, {"count": 3, "n": 3, "ngram": "said to have"}, {"count": 3, "n": 2, "ngram": "said to"}, {"count": 3, "n": 2, "ngram": "the temple"}, {"count": 3, "n": 2, "ngram": "the whole"}, {"count": 2, "n": 3, "ngram": "at the base"}, {"count": 2, "n": 3, "ngram": "base of the"}] | ngram-count list | 1417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0307 | ratio | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.0613 | score | 1413 |  |
| `readability.flesch_kincaid_grade` | 13.5974 | grade | 1413 |  |
| `readability.coleman_liau_index` | 10.95 | grade | 1413 |  |
| `readability.automated_readability_index` | 14.2169 | grade | 1413 |  |
| `readability.smog_index` | 14.8735 | grade | 53 |  |
| `syntax.clause_marker_rate` | 8.398 | markers/100 tokens | 1417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7403 | markers/100 tokens | 1417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2264 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7736 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0377 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0755 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.434 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0586 | tokens/100 tokens | 1417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CV.

Section ID: `s108`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 39 | sentences | 39 |  |
| `sentence.length.mean` | 39.8462 | tokens/sentence | 39 |  |
| `sentence.length.median` | 34 | tokens/sentence | 39 |  |
| `sentence.length.stdev` | 25.2186 | tokens | 39 |  |
| `sentence.length.percentiles` | {"p10": 10.8, "p25": 21.5, "p75": 56.0, "p90": 74.2} | tokens | 39 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 2, "21-25": 5, "26-30": 2, "31-40": 8, "41+": 15, "6-10": 3} | sentences | 39 |  |
| `sentence.length.cv` | 0.6329 | ratio | 39 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 2.4375 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 97.125 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 16 |  |
| `dialogue.character_ratio` | 0 | ratio | 16 |  |
| `lexical.token_count` | 1554 | tokens | 1554 |  |
| `lexical.type_count` | 657 | types | 657 |  |
| `lexical.type_token_ratio` | 0.4228 | ratio | 1554 |  |
| `lexical.mattr` | 0.8153 | ratio | 1554 |  |
| `lexical.mtld` | 109.0704 | tokens/factor | 1554 |  |
| `lexical.hapax_ratio` | 0.3082 | ratio | 1554 |  |
| `repetition.repeated_content_word_types` | 109 | types | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "whales"}, {"count": 11, "word": "whale"}, {"count": 10, "word": "one"}, {"count": 9, "word": "last"}, {"count": 7, "word": "now"}, {"count": 6, "word": "feet"}, {"count": 6, "word": "hundred"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "will"}, {"count": 6, "word": "years"}, {"count": 5, "word": "forty"}, {"count": 5, "word": "may"}, {"count": 5, "word": "present"}, {"count": 5, "word": "time"}, {"count": 4, "word": "even"}, {"count": 4, "word": "far"}, {"count": 4, "word": "magnitude"}, {"count": 4, "word": "man"}, {"count": 4, "word": "men"}, {"count": 4, "word": "much"}] | word-count list | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 82 | ngram types | 1554 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "of whales"}, {"count": 4, "n": 2, "ngram": "the last"}, {"count": 4, "n": 2, "ngram": "the present"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "at one"}, {"count": 3, "n": 2, "ngram": "hundred and"}, {"count": 3, "n": 2, "ngram": "in magnitude"}, {"count": 3, "n": 2, "ngram": "number of"}, {"count": 3, "n": 2, "ngram": "the whale"}, {"count": 3, "n": 2, "ngram": "the whales"}] | ngram-count list | 1554 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0514 | ratio | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.4978 | score | 1549 |  |
| `readability.flesch_kincaid_grade` | 18.1751 | grade | 1549 |  |
| `readability.coleman_liau_index` | 10.9036 | grade | 1549 |  |
| `readability.automated_readability_index` | 20.4161 | grade | 1549 |  |
| `readability.smog_index` | 16.8811 | grade | 39 |  |
| `syntax.clause_marker_rate` | 11.6474 | markers/100 tokens | 1554 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.148 | markers/100 tokens | 1554 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2564 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5641 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0769 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0256 | ratio | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.641 | commas/sentence | 39 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9009 | tokens/100 tokens | 1554 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CVI.

Section ID: `s109`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 40.087 | tokens/sentence | 23 |  |
| `sentence.length.median` | 40 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 21.4474 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 14.8, "p25": 22.0, "p75": 57.5, "p90": 67.6} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 2, "21-25": 2, "26-30": 1, "31-40": 4, "41+": 11, "6-10": 0} | sentences | 23 |  |
| `sentence.length.cv` | 0.535 | ratio | 23 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 3.2857 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 131.7143 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 922 | tokens | 922 |  |
| `lexical.type_count` | 436 | types | 436 |  |
| `lexical.type_token_ratio` | 0.4729 | ratio | 922 |  |
| `lexical.mattr` | 0.8291 | ratio | 922 |  |
| `lexical.mtld` | 97.942 | tokens/factor | 922 |  |
| `lexical.hapax_ratio` | 0.3525 | ratio | 922 |  |
| `repetition.repeated_content_word_types` | 56 | types | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "ahab"}, {"count": 5, "word": "leg"}, {"count": 4, "word": "one"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "certain"}, {"count": 3, "word": "entirely"}, {"count": 3, "word": "ever"}, {"count": 3, "word": "ivory"}, {"count": 3, "word": "matter"}, {"count": 3, "word": "might"}, {"count": 3, "word": "received"}, {"count": 3, "word": "shall"}, {"count": 3, "word": "still"}, {"count": 3, "word": "thing"}, {"count": 2, "word": "ahab's"}, {"count": 2, "word": "among"}, {"count": 2, "word": "ancestry"}, {"count": 2, "word": "appeared"}, {"count": 2, "word": "beget"}, {"count": 2, "word": "bottom"}] | word-count list | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 24 | ngram types | 922 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "ancestry and posterity"}, {"count": 2, "n": 3, "ngram": "and posterity of"}, {"count": 2, "n": 3, "ngram": "hint of this"}, {"count": 2, "n": 3, "ngram": "the ancestry and"}, {"count": 2, "n": 3, "ngram": "to hint of"}, {"count": 2, "n": 2, "ngram": "a certain"}, {"count": 2, "n": 2, "ngram": "ahab did"}, {"count": 2, "n": 2, "ngram": "among the"}, {"count": 2, "n": 2, "ngram": "ancestry and"}, {"count": 2, "n": 2, "ngram": "and posterity"}] | ngram-count list | 922 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0275 | ratio | 437 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 31.9979 | score | 922 |  |
| `readability.flesch_kincaid_grade` | 18.755 | grade | 922 |  |
| `readability.coleman_liau_index` | 11.1971 | grade | 922 |  |
| `readability.automated_readability_index` | 20.8302 | grade | 922 |  |
| `readability.smog_index` | 17.5715 | grade | 23 | SMOG is unreliable with fewer than 30 sentences (found 23) |
| `syntax.clause_marker_rate` | 11.9306 | markers/100 tokens | 922 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5315 | markers/100 tokens | 922 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2609 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6957 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4.3478 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1692 | tokens/100 tokens | 922 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CVII.

Section ID: `s110`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 32 | sentences | 32 |  |
| `sentence.length.mean` | 32.375 | tokens/sentence | 32 |  |
| `sentence.length.median` | 29.5 | tokens/sentence | 32 |  |
| `sentence.length.stdev` | 17.8304 | tokens | 32 |  |
| `sentence.length.percentiles` | {"p10": 14.2, "p25": 17.75, "p75": 43.75, "p90": 59.0} | tokens | 32 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 2, "16-20": 6, "21-25": 5, "26-30": 2, "31-40": 5, "41+": 10, "6-10": 0} | sentences | 32 |  |
| `sentence.length.cv` | 0.5507 | ratio | 32 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 4.5714 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 148 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 1036 | tokens | 1036 |  |
| `lexical.type_count` | 517 | types | 517 |  |
| `lexical.type_token_ratio` | 0.499 | ratio | 1036 |  |
| `lexical.mattr` | 0.8372 | ratio | 1036 |  |
| `lexical.mtld` | 113.2178 | tokens/factor | 1036 |  |
| `lexical.hapax_ratio` | 0.4006 | ratio | 1036 |  |
| `repetition.repeated_content_word_types` | 46 | types | 517 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "carpenter"}, {"count": 6, "word": "one"}, {"count": 4, "word": "now"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "certain"}, {"count": 3, "word": "like"}, {"count": 3, "word": "might"}, {"count": 3, "word": "numerous"}, {"count": 3, "word": "part"}, {"count": 3, "word": "seem"}, {"count": 3, "word": "stolidity"}, {"count": 3, "word": "take"}, {"count": 3, "word": "though"}, {"count": 3, "word": "time"}, {"count": 3, "word": "wood"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "alike"}, {"count": 2, "word": "also"}, {"count": 2, "word": "bench"}, {"count": 2, "word": "common"}] | word-count list | 517 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 13 | ngram types | 1036 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the carpenter"}, {"count": 3, "n": 2, "ngram": "a certain"}, {"count": 3, "n": 2, "ngram": "carpenter was"}, {"count": 3, "n": 2, "ngram": "the time"}, {"count": 2, "n": 2, "ngram": "a common"}, {"count": 2, "n": 2, "ngram": "might have"}, {"count": 2, "n": 2, "ngram": "numerous trades"}, {"count": 2, "n": 2, "ngram": "of wood"}, {"count": 2, "n": 2, "ngram": "one of"}, {"count": 2, "n": 2, "ngram": "part of"}] | ngram-count list | 1036 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0271 | ratio | 517 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.0101 | score | 1036 |  |
| `readability.flesch_kincaid_grade` | 16.0005 | grade | 1036 |  |
| `readability.coleman_liau_index` | 11.5279 | grade | 1036 |  |
| `readability.automated_readability_index` | 17.38 | grade | 1036 |  |
| `readability.smog_index` | 16.6781 | grade | 32 |  |
| `syntax.clause_marker_rate` | 10.7143 | markers/100 tokens | 1036 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0888 | markers/100 tokens | 1036 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1875 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.625 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0312 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.1562 | commas/sentence | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2201 | tokens/100 tokens | 1036 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CVIII.

Section ID: `s111`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 4 | tokens/sentence | 1 |  |
| `sentence.length.median` | 4 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 4.0, "p75": 4.0, "p90": 4.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 4 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 4 | tokens | 4 |  |
| `lexical.type_count` | 4 | types | 4 |  |
| `lexical.type_token_ratio` | 1 | ratio | 4 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 4 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 4 | tokens/factor | 4 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 4 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 54.725 | score | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 6.62 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 4.73 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.automated_readability_index` | 2.9425 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 4 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 25 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE DECK—FIRST NIGHT WATCH

Section ID: `s112`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 116 | sentences | 116 |  |
| `sentence.length.mean` | 13.4569 | tokens/sentence | 116 |  |
| `sentence.length.median` | 10 | tokens/sentence | 116 |  |
| `sentence.length.stdev` | 11.6318 | tokens | 116 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 5.0, "p75": 17.5, "p90": 29.5} | tokens | 116 |  |
| `sentence.length.histogram` | {"0-5": 32, "11-15": 21, "16-20": 11, "21-25": 6, "26-30": 8, "31-40": 5, "41+": 5, "6-10": 28} | sentences | 116 |  |
| `sentence.length.cv` | 0.8644 | ratio | 116 |  |
| `paragraph.count` | 36 | paragraphs | 36 |  |
| `paragraph.sentence_count.mean` | 3.2222 | sentences/paragraph | 36 |  |
| `paragraph.word_count.mean` | 43.3611 | tokens/paragraph | 36 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 36 |  |
| `dialogue.character_ratio` | 0 | ratio | 36 |  |
| `lexical.token_count` | 1561 | tokens | 1561 |  |
| `lexical.type_count` | 588 | types | 588 |  |
| `lexical.type_token_ratio` | 0.3767 | ratio | 1561 |  |
| `lexical.mattr` | 0.823 | ratio | 1561 |  |
| `lexical.mtld` | 93.097 | tokens/factor | 1561 |  |
| `lexical.hapax_ratio` | 0.2422 | ratio | 1561 |  |
| `repetition.repeated_content_word_types` | 131 | types | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "sir"}, {"count": 18, "word": "now"}, {"count": 17, "word": "leg"}, {"count": 14, "word": "thou"}, {"count": 12, "word": "old"}, {"count": 11, "word": "carpenter"}, {"count": 11, "word": "one"}, {"count": 10, "word": "queer"}, {"count": 9, "word": "must"}, {"count": 8, "word": "sneezes"}, {"count": 8, "word": "standing"}, {"count": 7, "word": "legs"}, {"count": 7, "word": "like"}, {"count": 7, "word": "well"}, {"count": 7, "word": "will"}, {"count": 6, "word": "bone"}, {"count": 6, "word": "oh"}, {"count": 6, "word": "time"}, {"count": 5, "word": "feel"}, {"count": 5, "word": "good"}] | word-count list | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 78 | ngram types | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "let me"}, {"count": 3, "n": 2, "ngram": "a leg"}, {"count": 3, "n": 2, "ngram": "he must"}, {"count": 3, "n": 2, "ngram": "he's queer"}, {"count": 3, "n": 2, "ngram": "i must"}, {"count": 3, "n": 2, "ngram": "like to"}, {"count": 3, "n": 2, "ngram": "must be"}, {"count": 3, "n": 2, "ngram": "queer queer"}, {"count": 2, "n": 3, "ngram": "bear a hand"}, {"count": 2, "n": 3, "ngram": "he's queer says"}] | ngram-count list | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1212 | ratio | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.495 | score | 1561 |  |
| `readability.flesch_kincaid_grade` | 5.3242 | grade | 1561 |  |
| `readability.coleman_liau_index` | 6.2478 | grade | 1561 |  |
| `readability.automated_readability_index` | 4.8542 | grade | 1561 |  |
| `readability.smog_index` | 8.6359 | grade | 113 |  |
| `syntax.clause_marker_rate` | 9.8014 | markers/100 tokens | 1561 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8437 | markers/100 tokens | 1561 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0259 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5948 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1724 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2414 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5345 | commas/sentence | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1531 | tokens/100 tokens | 1561 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CIX.

Section ID: `s113`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 18.5918 | tokens/sentence | 49 |  |
| `sentence.length.median` | 14 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 16.0216 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 6.0, "p75": 30.0, "p90": 42.0} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 10, "16-20": 5, "21-25": 1, "26-30": 4, "31-40": 4, "41+": 7, "6-10": 8} | sentences | 49 |  |
| `sentence.length.cv` | 0.8618 | ratio | 49 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 43.381 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.4394 | ratio | 21 |  |
| `lexical.token_count` | 911 | tokens | 911 |  |
| `lexical.type_count` | 420 | types | 420 |  |
| `lexical.type_token_ratio` | 0.461 | ratio | 911 |  |
| `lexical.mattr` | 0.8005 | ratio | 911 |  |
| `lexical.mtld` | 84.5568 | tokens/factor | 911 |  |
| `lexical.hapax_ratio` | 0.3348 | ratio | 911 |  |
| `repetition.repeated_content_word_types` | 61 | types | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "ahab"}, {"count": 10, "word": "starbuck"}, {"count": 8, "word": "sir"}, {"count": 6, "word": "cabin"}, {"count": 6, "word": "owners"}, {"count": 5, "word": "burtons"}, {"count": 5, "word": "captain"}, {"count": 5, "word": "casks"}, {"count": 5, "word": "deck"}, {"count": 5, "word": "man"}, {"count": 5, "word": "oil"}, {"count": 5, "word": "one"}, {"count": 5, "word": "thou"}, {"count": 4, "word": "beware"}, {"count": 4, "word": "old"}, {"count": 4, "word": "said"}, {"count": 3, "word": "break"}, {"count": 3, "word": "hold"}, {"count": 3, "word": "leak"}, {"count": 3, "word": "leaky"}] | word-count list | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 911 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "beware of"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "on deck"}, {"count": 4, "n": 2, "ngram": "the cabin"}, {"count": 3, "n": 3, "ngram": "ahab beware of"}, {"count": 3, "n": 3, "ngram": "and break out"}, {"count": 3, "n": 3, "ngram": "burtons and break"}, {"count": 3, "n": 3, "ngram": "up burtons and"}, {"count": 3, "n": 2, "ngram": "ahab beware"}, {"count": 3, "n": 2, "ngram": "and break"}] | ngram-count list | 911 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0858 | ratio | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.4372 | score | 909 |  |
| `readability.flesch_kincaid_grade` | 8.6973 | grade | 909 |  |
| `readability.coleman_liau_index` | 8.1364 | grade | 909 |  |
| `readability.automated_readability_index` | 8.4643 | grade | 909 |  |
| `readability.smog_index` | 10.5042 | grade | 48 |  |
| `syntax.clause_marker_rate` | 9.2206 | markers/100 tokens | 911 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7442 | markers/100 tokens | 911 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0408 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7551 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1837 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2857 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4286 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5368 | tokens/100 tokens | 911 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CX.

Section ID: `s114`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 74 | sentences | 74 |  |
| `sentence.length.mean` | 30.2838 | tokens/sentence | 74 |  |
| `sentence.length.median` | 24 | tokens/sentence | 74 |  |
| `sentence.length.stdev` | 24.9315 | tokens | 74 |  |
| `sentence.length.percentiles` | {"p10": 7.3, "p25": 13.25, "p75": 38.0, "p90": 59.7} | tokens | 74 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 11, "16-20": 9, "21-25": 9, "26-30": 6, "31-40": 12, "41+": 16, "6-10": 5} | sentences | 74 |  |
| `sentence.length.cv` | 0.8233 | ratio | 74 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.7 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 112.05 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.1429 | ratio | 20 |  |
| `lexical.token_count` | 2241 | tokens | 2241 |  |
| `lexical.type_count` | 846 | types | 846 |  |
| `lexical.type_token_ratio` | 0.3775 | ratio | 2241 |  |
| `lexical.mattr` | 0.8222 | ratio | 2241 |  |
| `lexical.mtld` | 104.8774 | tokens/factor | 2241 |  |
| `lexical.hapax_ratio` | 0.2677 | ratio | 2241 |  |
| `repetition.repeated_content_word_types` | 169 | types | 1115 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "queequeg"}, {"count": 14, "word": "now"}, {"count": 11, "word": "coffin"}, {"count": 10, "word": "poor"}, {"count": 10, "word": "ye"}, {"count": 9, "word": "like"}, {"count": 9, "word": "little"}, {"count": 9, "word": "pip"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "game"}, {"count": 7, "word": "last"}, {"count": 7, "word": "one"}, {"count": 6, "word": "away"}, {"count": 6, "word": "hammock"}, {"count": 6, "word": "lay"}, {"count": 6, "word": "seemed"}, {"count": 5, "word": "called"}, {"count": 5, "word": "die"}, {"count": 5, "word": "dying"}, {"count": 5, "word": "go"}] | word-count list | 1115 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 87 | ngram types | 2241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the coffin"}, {"count": 5, "n": 3, "ngram": "in his hammock"}, {"count": 5, "n": 2, "ngram": "his hammock"}, {"count": 4, "n": 2, "ngram": "a coward"}, {"count": 4, "n": 2, "ngram": "his coffin"}, {"count": 4, "n": 2, "ngram": "poor queequeg"}, {"count": 3, "n": 3, "ngram": "queequeg dies game"}, {"count": 3, "n": 3, "ngram": "queequeg in his"}, {"count": 3, "n": 2, "ngram": "a whale-boat"}, {"count": 3, "n": 2, "ngram": "at last"}] | ngram-count list | 2241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0628 | ratio | 1115 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.0865 | score | 2241 |  |
| `readability.flesch_kincaid_grade` | 12.9597 | grade | 2241 |  |
| `readability.coleman_liau_index` | 9.0909 | grade | 2241 |  |
| `readability.automated_readability_index` | 14.4329 | grade | 2241 |  |
| `readability.smog_index` | 12.4027 | grade | 74 |  |
| `syntax.clause_marker_rate` | 11.245 | markers/100 tokens | 2241 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5962 | markers/100 tokens | 2241 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2162 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6757 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0541 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2297 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.0405 | commas/sentence | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2941 | tokens/100 tokens | 2241 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXI.

Section ID: `s115`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 12 | sentences | 12 |  |
| `sentence.length.mean` | 34.75 | tokens/sentence | 12 |  |
| `sentence.length.median` | 30.5 | tokens/sentence | 12 |  |
| `sentence.length.stdev` | 20.8891 | tokens | 12 |  |
| `sentence.length.percentiles` | {"p10": 17.0, "p25": 18.5, "p75": 50.75, "p90": 65.6} | tokens | 12 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 4, "21-25": 1, "26-30": 0, "31-40": 2, "41+": 4, "6-10": 0} | sentences | 12 |  |
| `sentence.length.cv` | 0.6011 | ratio | 12 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 2.4 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 83.4 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0.0198 | ratio | 5 |  |
| `lexical.token_count` | 417 | tokens | 417 |  |
| `lexical.type_count` | 273 | types | 273 |  |
| `lexical.type_token_ratio` | 0.6547 | ratio | 417 |  |
| `lexical.mattr` | 0.8634 | ratio | 417 |  |
| `lexical.mtld` | 223.1934 | tokens/factor | 417 |  |
| `lexical.hapax_ratio` | 0.5372 | ratio | 417 |  |
| `repetition.repeated_content_word_types` | 21 | types | 245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "like"}, {"count": 5, "word": "sea"}, {"count": 4, "word": "must"}, {"count": 4, "word": "pacific"}, {"count": 3, "word": "isles"}, {"count": 3, "word": "one"}, {"count": 3, "word": "waves"}, {"count": 2, "word": "bashee"}, {"count": 2, "word": "dreaming"}, {"count": 2, "word": "gliding"}, {"count": 2, "word": "lips"}, {"count": 2, "word": "ocean"}, {"count": 2, "word": "pan"}, {"count": 2, "word": "serene"}, {"count": 2, "word": "still"}, {"count": 2, "word": "sweet"}, {"count": 2, "word": "upon"}, {"count": 2, "word": "waters"}, {"count": 2, "word": "whale"}, {"count": 2, "word": "white"}] | word-count list | 245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the bashee isles"}, {"count": 2, "n": 2, "ngram": "bashee isles"}, {"count": 2, "n": 2, "ngram": "the bashee"}, {"count": 2, "n": 2, "ngram": "white whale"}] | ngram-count list | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0286 | ratio | 245 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.7508 | score | 417 |  |
| `readability.flesch_kincaid_grade` | 15.7898 | grade | 417 |  |
| `readability.coleman_liau_index` | 11.4791 | grade | 417 |  |
| `readability.automated_readability_index` | 18.4785 | grade | 417 |  |
| `readability.smog_index` | 14.435 | grade | 12 | SMOG is unreliable with fewer than 30 sentences (found 12) |
| `syntax.clause_marker_rate` | 7.9137 | markers/100 tokens | 417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6379 | markers/100 tokens | 417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0833 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9167 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0833 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9592 | tokens/100 tokens | 417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXII.

Section ID: `s116`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 30 | sentences | 30 |  |
| `sentence.length.mean` | 30.8667 | tokens/sentence | 30 |  |
| `sentence.length.median` | 22 | tokens/sentence | 30 |  |
| `sentence.length.stdev` | 29.1075 | tokens | 30 |  |
| `sentence.length.percentiles` | {"p10": 4.9, "p25": 10.25, "p75": 34.0, "p90": 87.6} | tokens | 30 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 2, "16-20": 3, "21-25": 3, "26-30": 2, "31-40": 6, "41+": 6, "6-10": 3} | sentences | 30 |  |
| `sentence.length.cv` | 0.943 | ratio | 30 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.3333 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 102.8889 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.07 | ratio | 9 |  |
| `lexical.token_count` | 926 | tokens | 926 |  |
| `lexical.type_count` | 487 | types | 487 |  |
| `lexical.type_token_ratio` | 0.5259 | ratio | 926 |  |
| `lexical.mattr` | 0.8208 | ratio | 926 |  |
| `lexical.mtld` | 119.2893 | tokens/factor | 926 |  |
| `lexical.hapax_ratio` | 0.4093 | ratio | 926 |  |
| `repetition.repeated_content_word_types` | 54 | types | 504 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "old"}, {"count": 6, "word": "come"}, {"count": 6, "word": "death"}, {"count": 6, "word": "every"}, {"count": 5, "word": "blacksmith"}, {"count": 5, "word": "now"}, {"count": 4, "word": "came"}, {"count": 4, "word": "hammer"}, {"count": 4, "word": "hither"}, {"count": 4, "word": "life"}, {"count": 4, "word": "man"}, {"count": 4, "word": "one"}, {"count": 3, "word": "blacksmith's"}, {"count": 3, "word": "children"}, {"count": 3, "word": "still"}, {"count": 3, "word": "wife"}, {"count": 3, "word": "woe"}, {"count": 2, "word": "basement"}, {"count": 2, "word": "beating"}, {"count": 2, "word": "burglar"}] | word-count list | 504 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 26 | ngram types | 926 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "come hither"}, {"count": 4, "n": 2, "ngram": "old man"}, {"count": 3, "n": 2, "ngram": "the blacksmith"}, {"count": 3, "n": 2, "ngram": "the blacksmith's"}, {"count": 3, "n": 2, "ngram": "this old"}, {"count": 2, "n": 3, "ngram": "beating of his"}, {"count": 2, "n": 3, "ngram": "every day grew"}, {"count": 2, "n": 3, "ngram": "had the young"}, {"count": 2, "n": 3, "ngram": "heavy beating of"}, {"count": 2, "n": 3, "ngram": "the heavy beating"}] | ngram-count list | 926 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0496 | ratio | 504 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.2151 | score | 926 |  |
| `readability.flesch_kincaid_grade` | 14.8998 | grade | 926 |  |
| `readability.coleman_liau_index` | 11.2758 | grade | 926 |  |
| `readability.automated_readability_index` | 16.4598 | grade | 926 |  |
| `readability.smog_index` | 15.0211 | grade | 30 |  |
| `syntax.clause_marker_rate` | 8.5313 | markers/100 tokens | 926 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.7279 | markers/100 tokens | 926 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0667 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2333 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.5333 | commas/sentence | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1598 | tokens/100 tokens | 926 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXIII.

Section ID: `s117`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 67 | sentences | 67 |  |
| `sentence.length.mean` | 18.2537 | tokens/sentence | 67 |  |
| `sentence.length.median` | 16 | tokens/sentence | 67 |  |
| `sentence.length.stdev` | 14.5288 | tokens | 67 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 25.5, "p90": 38.4} | tokens | 67 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 8, "16-20": 12, "21-25": 6, "26-30": 7, "31-40": 4, "41+": 6, "6-10": 10} | sentences | 67 |  |
| `sentence.length.cv` | 0.7959 | ratio | 67 |  |
| `paragraph.count` | 29 | paragraphs | 29 |  |
| `paragraph.sentence_count.mean` | 2.3103 | sentences/paragraph | 29 |  |
| `paragraph.word_count.mean` | 42.1724 | tokens/paragraph | 29 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6897 | ratio | 29 |  |
| `dialogue.character_ratio` | 0.4697 | ratio | 29 |  |
| `lexical.token_count` | 1223 | tokens | 1223 |  |
| `lexical.type_count` | 523 | types | 523 |  |
| `lexical.type_token_ratio` | 0.4276 | ratio | 1223 |  |
| `lexical.mattr` | 0.8126 | ratio | 1223 |  |
| `lexical.mtld` | 88.1128 | tokens/factor | 1223 |  |
| `lexical.hapax_ratio` | 0.3017 | ratio | 1223 |  |
| `repetition.repeated_content_word_types` | 94 | types | 682 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "thou"}, {"count": 15, "word": "ahab"}, {"count": 15, "word": "one"}, {"count": 11, "word": "perth"}, {"count": 9, "word": "blacksmith"}, {"count": 8, "word": "like"}, {"count": 8, "word": "thy"}, {"count": 7, "word": "iron"}, {"count": 7, "word": "ye"}, {"count": 6, "word": "can'st"}, {"count": 6, "word": "forge"}, {"count": 5, "word": "anvil"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "last"}, {"count": 5, "word": "look"}, {"count": 5, "word": "mad"}, {"count": 5, "word": "sir"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "barbs"}, {"count": 4, "word": "captain"}] | word-count list | 682 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 73 | ngram types | 1223 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 3, "ngram": "seams and dents"}, {"count": 4, "n": 2, "ngram": "and dents"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "can'st thou"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "look ye"}, {"count": 4, "n": 2, "ngram": "seams and"}, {"count": 3, "n": 3, "ngram": "for a moment"}, {"count": 3, "n": 3, "ngram": "look ye here"}, {"count": 3, "n": 2, "ngram": "a moment"}] | ngram-count list | 1223 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0968 | ratio | 682 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.5851 | score | 1223 |  |
| `readability.flesch_kincaid_grade` | 7.3909 | grade | 1223 |  |
| `readability.coleman_liau_index` | 7.8196 | grade | 1223 |  |
| `readability.automated_readability_index` | 7.9156 | grade | 1223 |  |
| `readability.smog_index` | 9.2533 | grade | 67 |  |
| `syntax.clause_marker_rate` | 8.5037 | markers/100 tokens | 1223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.78 | markers/100 tokens | 1223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0597 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7463 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.194 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2239 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1642 | commas/sentence | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.063 | tokens/100 tokens | 1223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXIV.

Section ID: `s118`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 27.7391 | tokens/sentence | 23 |  |
| `sentence.length.median` | 21 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 21.1356 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 8.4, "p25": 14.5, "p75": 34.5, "p90": 52.6} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 4, "21-25": 4, "26-30": 2, "31-40": 1, "41+": 5, "6-10": 3} | sentences | 23 |  |
| `sentence.length.cv` | 0.7619 | ratio | 23 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 2.0909 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 58 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1818 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.085 | ratio | 11 |  |
| `lexical.token_count` | 638 | tokens | 638 |  |
| `lexical.type_count` | 385 | types | 385 |  |
| `lexical.type_token_ratio` | 0.6034 | ratio | 638 |  |
| `lexical.mattr` | 0.8557 | ratio | 638 |  |
| `lexical.mtld` | 175.5883 | tokens/factor | 638 |  |
| `lexical.hapax_ratio` | 0.4718 | ratio | 638 |  |
| `repetition.repeated_content_word_types` | 34 | types | 351 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "golden"}, {"count": 4, "word": "life"}, {"count": 4, "word": "stubb"}, {"count": 3, "word": "last"}, {"count": 3, "word": "like"}, {"count": 3, "word": "one"}, {"count": 3, "word": "secret"}, {"count": 3, "word": "times"}, {"count": 2, "word": "calms"}, {"count": 2, "word": "day"}, {"count": 2, "word": "ever"}, {"count": 2, "word": "fact"}, {"count": 2, "word": "faith"}, {"count": 2, "word": "fancy"}, {"count": 2, "word": "heart"}, {"count": 2, "word": "hidden"}, {"count": 2, "word": "horses"}, {"count": 2, "word": "let"}, {"count": 2, "word": "lies"}, {"count": 2, "word": "light"}] | word-count list | 351 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "are the times"}, {"count": 2, "n": 3, "ngram": "that same golden"}, {"count": 2, "n": 2, "ngram": "and stubb"}, {"count": 2, "n": 2, "ngram": "in ye"}, {"count": 2, "n": 2, "ngram": "same golden"}, {"count": 2, "n": 2, "ngram": "secret golden"}, {"count": 2, "n": 2, "ngram": "the times"}] | ngram-count list | 638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0484 | ratio | 351 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.872 | score | 638 |  |
| `readability.flesch_kincaid_grade` | 13.2927 | grade | 638 |  |
| `readability.coleman_liau_index` | 10.6073 | grade | 638 |  |
| `readability.automated_readability_index` | 15.6937 | grade | 638 |  |
| `readability.smog_index` | 12.6231 | grade | 21 | SMOG is unreliable with fewer than 30 sentences (found 21) |
| `syntax.clause_marker_rate` | 11.5987 | markers/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7022 | markers/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7391 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8696 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4107 | tokens/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXV.

Section ID: `s119`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 32 | sentences | 32 |  |
| `sentence.length.mean` | 27.3438 | tokens/sentence | 32 |  |
| `sentence.length.median` | 24 | tokens/sentence | 32 |  |
| `sentence.length.stdev` | 21.1048 | tokens | 32 |  |
| `sentence.length.percentiles` | {"p10": 4.1, "p25": 8.75, "p75": 44.25, "p90": 52.0} | tokens | 32 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 2, "16-20": 3, "21-25": 2, "26-30": 3, "31-40": 3, "41+": 9, "6-10": 4} | sentences | 32 |  |
| `sentence.length.cv` | 0.7718 | ratio | 32 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 2.1333 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 58.3333 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.1204 | ratio | 15 |  |
| `lexical.token_count` | 875 | tokens | 875 |  |
| `lexical.type_count` | 440 | types | 440 |  |
| `lexical.type_token_ratio` | 0.5029 | ratio | 875 |  |
| `lexical.mattr` | 0.8181 | ratio | 875 |  |
| `lexical.mtld` | 120.1383 | tokens/factor | 875 |  |
| `lexical.hapax_ratio` | 0.3829 | ratio | 875 |  |
| `repetition.repeated_content_word_types` | 60 | types | 463 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "come"}, {"count": 7, "word": "ship"}, {"count": 6, "word": "filled"}, {"count": 6, "word": "two"}, {"count": 4, "word": "aboard"}, {"count": 4, "word": "ahab"}, {"count": 4, "word": "bachelor"}, {"count": 4, "word": "men"}, {"count": 3, "word": "along"}, {"count": 3, "word": "black"}, {"count": 3, "word": "full"}, {"count": 3, "word": "long"}, {"count": 3, "word": "pequod"}, {"count": 3, "word": "quarter-deck"}, {"count": 3, "word": "seen"}, {"count": 3, "word": "ships"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "thou"}, {"count": 3, "word": "three"}, {"count": 3, "word": "vial"}] | word-count list | 463 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 29 | ngram types | 875 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "and filled"}, {"count": 4, "n": 2, "ngram": "come aboard"}, {"count": 3, "n": 2, "ngram": "ship and"}, {"count": 3, "n": 2, "ngram": "the bachelor"}, {"count": 2, "n": 3, "ngram": "a full ship"}, {"count": 2, "n": 3, "ngram": "and filled it"}, {"count": 2, "n": 3, "ngram": "and filled them"}, {"count": 2, "n": 3, "ngram": "filled it that"}, {"count": 2, "n": 3, "ngram": "full ship and"}, {"count": 2, "n": 3, "ngram": "was filled with"}] | ngram-count list | 875 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0518 | ratio | 463 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.0665 | score | 875 |  |
| `readability.flesch_kincaid_grade` | 12.5111 | grade | 875 |  |
| `readability.coleman_liau_index` | 10.5082 | grade | 875 |  |
| `readability.automated_readability_index` | 14.1824 | grade | 875 |  |
| `readability.smog_index` | 13.1773 | grade | 32 |  |
| `syntax.clause_marker_rate` | 9.3714 | markers/100 tokens | 875 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2 | markers/100 tokens | 875 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2812 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7188 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0625 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1562 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2812 | commas/sentence | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4857 | tokens/100 tokens | 875 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXVI.

Section ID: `s120`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 19 | sentences | 19 |  |
| `sentence.length.mean` | 27.1053 | tokens/sentence | 19 |  |
| `sentence.length.median` | 22 | tokens/sentence | 19 |  |
| `sentence.length.stdev` | 20.4576 | tokens | 19 |  |
| `sentence.length.percentiles` | {"p10": 7.6, "p25": 16.0, "p75": 31.0, "p90": 53.4} | tokens | 19 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 3, "21-25": 5, "26-30": 1, "31-40": 2, "41+": 3, "6-10": 2} | sentences | 19 |  |
| `sentence.length.cv` | 0.7547 | ratio | 19 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 2.375 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 64.375 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0685 | ratio | 8 |  |
| `lexical.token_count` | 515 | tokens | 515 |  |
| `lexical.type_count` | 302 | types | 302 |  |
| `lexical.type_token_ratio` | 0.5864 | ratio | 515 |  |
| `lexical.mattr` | 0.8612 | ratio | 515 |  |
| `lexical.mtld` | 175.3181 | tokens/factor | 515 |  |
| `lexical.hapax_ratio` | 0.4369 | ratio | 515 |  |
| `repetition.repeated_content_word_types` | 37 | types | 293 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "oh"}, {"count": 5, "word": "thou"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "dying"}, {"count": 4, "word": "sea"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "far"}, {"count": 3, "word": "life"}, {"count": 3, "word": "one"}, {"count": 3, "word": "sun"}, {"count": 3, "word": "sunwards"}, {"count": 3, "word": "thy"}, {"count": 2, "word": "air"}, {"count": 2, "word": "billows"}, {"count": 2, "word": "darker"}, {"count": 2, "word": "dost"}, {"count": 2, "word": "faith"}, {"count": 2, "word": "gone"}, {"count": 2, "word": "hail"}, {"count": 2, "word": "half"}] | word-count list | 293 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 515 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "that strange spectacle"}, {"count": 2, "n": 2, "ngram": "dost thou"}, {"count": 2, "n": 2, "ngram": "head and"}, {"count": 2, "n": 2, "ngram": "in vain"}, {"count": 2, "n": 2, "ngram": "strange spectacle"}, {"count": 2, "n": 2, "ngram": "that strange"}, {"count": 2, "n": 2, "ngram": "these too-favoring"}] | ngram-count list | 515 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0546 | ratio | 293 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.5621 | score | 515 |  |
| `readability.flesch_kincaid_grade` | 12.4778 | grade | 515 |  |
| `readability.coleman_liau_index` | 9.9623 | grade | 515 |  |
| `readability.automated_readability_index` | 14.3404 | grade | 515 |  |
| `readability.smog_index` | 12.3603 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 11.6505 | markers/100 tokens | 515 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0485 | markers/100 tokens | 515 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1053 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7895 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2632 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2105 | commas/sentence | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7476 | tokens/100 tokens | 515 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXVII.

Section ID: `s121`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 25 | sentences | 25 |  |
| `sentence.length.mean` | 18.88 | tokens/sentence | 25 |  |
| `sentence.length.median` | 15 | tokens/sentence | 25 |  |
| `sentence.length.stdev` | 12.5613 | tokens | 25 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 8.0, "p75": 26.0, "p90": 35.6} | tokens | 25 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 5, "16-20": 1, "21-25": 4, "26-30": 3, "31-40": 2, "41+": 2, "6-10": 5} | sentences | 25 |  |
| `sentence.length.cv` | 0.6653 | ratio | 25 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 1.5625 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 29.5 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.625 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.4472 | ratio | 16 |  |
| `lexical.token_count` | 472 | tokens | 472 |  |
| `lexical.type_count` | 245 | types | 245 |  |
| `lexical.type_token_ratio` | 0.5191 | ratio | 472 |  |
| `lexical.mattr` | 0.8093 | ratio | 472 |  |
| `lexical.mtld` | 120.3739 | tokens/factor | 472 |  |
| `lexical.hapax_ratio` | 0.3581 | ratio | 472 |  |
| `repetition.repeated_content_word_types` | 44 | types | 262 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "one"}, {"count": 5, "word": "man"}, {"count": 4, "word": "ere"}, {"count": 4, "word": "last"}, {"count": 4, "word": "old"}, {"count": 4, "word": "parsee"}, {"count": 4, "word": "said"}, {"count": 4, "word": "sea"}, {"count": 4, "word": "thou"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "die"}, {"count": 3, "word": "like"}, {"count": 3, "word": "must"}, {"count": 3, "word": "pilot"}, {"count": 3, "word": "shall"}, {"count": 3, "word": "still"}, {"count": 3, "word": "thee"}, {"count": 3, "word": "upon"}, {"count": 3, "word": "whale"}, {"count": 2, "word": "aye"}] | word-count list | 262 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 23 | ngram types | 472 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "old man"}, {"count": 3, "n": 2, "ngram": "the last"}, {"count": 3, "n": 2, "ngram": "the parsee"}, {"count": 2, "n": 3, "ngram": "and on sea"}, {"count": 2, "n": 3, "ngram": "land and on"}, {"count": 2, "n": 3, "ngram": "old man that"}, {"count": 2, "n": 3, "ngram": "on land and"}, {"count": 2, "n": 3, "ngram": "on the sea"}, {"count": 2, "n": 3, "ngram": "said old man"}, {"count": 2, "n": 2, "ngram": "be seen"}] | ngram-count list | 472 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1031 | ratio | 262 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.5917 | score | 472 |  |
| `readability.flesch_kincaid_grade` | 6.8482 | grade | 472 |  |
| `readability.coleman_liau_index` | 6.6505 | grade | 472 |  |
| `readability.automated_readability_index` | 7.2492 | grade | 472 |  |
| `readability.smog_index` | 8.2387 | grade | 25 | SMOG is unreliable with fewer than 30 sentences (found 25) |
| `syntax.clause_marker_rate` | 9.9576 | markers/100 tokens | 472 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4492 | markers/100 tokens | 472 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.16 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.72 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.16 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.64 | commas/sentence | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6356 | tokens/100 tokens | 472 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXVIII.

Section ID: `s122`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 33 | sentences | 33 |  |
| `sentence.length.mean` | 26.9091 | tokens/sentence | 33 |  |
| `sentence.length.median` | 27 | tokens/sentence | 33 |  |
| `sentence.length.stdev` | 17.1806 | tokens | 33 |  |
| `sentence.length.percentiles` | {"p10": 4.4, "p25": 15.0, "p75": 37.0, "p90": 43.6} | tokens | 33 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 4, "16-20": 3, "21-25": 2, "26-30": 5, "31-40": 6, "41+": 7, "6-10": 2} | sentences | 33 |  |
| `sentence.length.cv` | 0.6385 | ratio | 33 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.6667 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 98.6667 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2222 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.4347 | ratio | 9 |  |
| `lexical.token_count` | 888 | tokens | 888 |  |
| `lexical.type_count` | 426 | types | 426 |  |
| `lexical.type_token_ratio` | 0.4797 | ratio | 888 |  |
| `lexical.mattr` | 0.8007 | ratio | 888 |  |
| `lexical.mtld` | 96.1311 | tokens/factor | 888 |  |
| `lexical.hapax_ratio` | 0.348 | ratio | 888 |  |
| `repetition.repeated_content_word_types` | 65 | types | 495 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "thou"}, {"count": 8, "word": "sun"}, {"count": 8, "word": "thee"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "eyes"}, {"count": 7, "word": "one"}, {"count": 5, "word": "deck"}, {"count": 4, "word": "canst"}, {"count": 4, "word": "instant"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "quadrant"}, {"count": 4, "word": "thus"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "ahab's"}, {"count": 3, "word": "aye"}, {"count": 3, "word": "cast"}, {"count": 3, "word": "even"}, {"count": 3, "word": "eye"}, {"count": 3, "word": "face"}] | word-count list | 495 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 888 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the deck"}, {"count": 4, "n": 2, "ngram": "the sun"}, {"count": 4, "n": 2, "ngram": "thee thou"}, {"count": 3, "n": 2, "ngram": "at length"}, {"count": 3, "n": 2, "ngram": "canst thou"}, {"count": 3, "n": 2, "ngram": "even now"}, {"count": 2, "n": 3, "ngram": "curse thee thou"}, {"count": 2, "n": 3, "ngram": "eye that is"}, {"count": 2, "n": 3, "ngram": "is even now"}, {"count": 2, "n": 3, "ngram": "seemed meant for"}] | ngram-count list | 888 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0848 | ratio | 495 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.5297 | score | 888 |  |
| `readability.flesch_kincaid_grade` | 11.5016 | grade | 888 |  |
| `readability.coleman_liau_index` | 9.2753 | grade | 888 |  |
| `readability.automated_readability_index` | 12.9915 | grade | 888 |  |
| `readability.smog_index` | 11.7986 | grade | 33 |  |
| `syntax.clause_marker_rate` | 10.3604 | markers/100 tokens | 888 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5045 | markers/100 tokens | 888 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1515 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7879 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0909 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3636 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.303 | commas/sentence | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3514 | tokens/100 tokens | 888 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXIX.

Section ID: `s123`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 117 | sentences | 117 |  |
| `sentence.length.mean` | 21.5726 | tokens/sentence | 117 |  |
| `sentence.length.median` | 18 | tokens/sentence | 117 |  |
| `sentence.length.stdev` | 16.5645 | tokens | 117 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 28.0, "p90": 41.4} | tokens | 117 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 16, "16-20": 17, "21-25": 17, "26-30": 14, "31-40": 8, "41+": 13, "6-10": 19} | sentences | 117 |  |
| `sentence.length.cv` | 0.7678 | ratio | 117 |  |
| `paragraph.count` | 41 | paragraphs | 41 |  |
| `paragraph.sentence_count.mean` | 2.8537 | sentences/paragraph | 41 |  |
| `paragraph.word_count.mean` | 61.561 | tokens/paragraph | 41 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5122 | ratio | 41 |  |
| `dialogue.character_ratio` | 0.4392 | ratio | 41 |  |
| `lexical.token_count` | 2524 | tokens | 2524 |  |
| `lexical.type_count` | 923 | types | 923 |  |
| `lexical.type_token_ratio` | 0.3657 | ratio | 2524 |  |
| `lexical.mattr` | 0.8188 | ratio | 2524 |  |
| `lexical.mtld` | 111.8417 | tokens/factor | 2524 |  |
| `lexical.hapax_ratio` | 0.2472 | ratio | 2524 |  |
| `repetition.repeated_content_word_types` | 209 | types | 1367 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 27, "word": "thou"}, {"count": 15, "word": "starbuck"}, {"count": 15, "word": "thy"}, {"count": 14, "word": "thee"}, {"count": 12, "word": "now"}, {"count": 12, "word": "oh"}, {"count": 11, "word": "cried"}, {"count": 11, "word": "like"}, {"count": 11, "word": "will"}, {"count": 10, "word": "ahab"}, {"count": 9, "word": "fire"}, {"count": 9, "word": "man"}, {"count": 9, "word": "see"}, {"count": 8, "word": "eyes"}, {"count": 8, "word": "lightning"}, {"count": 8, "word": "sea"}, {"count": 8, "word": "stubb"}, {"count": 7, "word": "flames"}, {"count": 7, "word": "look"}, {"count": 7, "word": "one"}] | word-count list | 1367 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 156 | ngram types | 2524 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "cried starbuck"}, {"count": 5, "n": 2, "ngram": "oh thou"}, {"count": 5, "n": 2, "ngram": "the corpusants"}, {"count": 5, "n": 2, "ngram": "the lightning"}, {"count": 4, "n": 3, "ngram": "have mercy on"}, {"count": 4, "n": 3, "ngram": "thou clear spirit"}, {"count": 4, "n": 2, "ngram": "clear spirit"}, {"count": 4, "n": 2, "ngram": "have mercy"}, {"count": 4, "n": 2, "ngram": "mercy on"}] | ngram-count list | 2524 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0914 | ratio | 1367 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.0654 | score | 2524 |  |
| `readability.flesch_kincaid_grade` | 8.9869 | grade | 2524 |  |
| `readability.coleman_liau_index` | 8.0721 | grade | 2524 |  |
| `readability.automated_readability_index` | 9.8331 | grade | 2524 |  |
| `readability.smog_index` | 10.1258 | grade | 114 |  |
| `syntax.clause_marker_rate` | 9.1521 | markers/100 tokens | 2524 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6054 | markers/100 tokens | 2524 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0855 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5128 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0769 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2906 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0256 | commas/sentence | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.832 | tokens/100 tokens | 2524 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXX.

Section ID: `s124`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 7.8261 | tokens/sentence | 23 |  |
| `sentence.length.median` | 5 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 5.0618 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 3.2, "p25": 5.0, "p75": 10.5, "p90": 16.2} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 3, "16-20": 3, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 4} | sentences | 23 |  |
| `sentence.length.cv` | 0.6468 | ratio | 23 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 2.875 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 22.5 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0.75 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.8955 | ratio | 8 |  |
| `lexical.token_count` | 180 | tokens | 180 |  |
| `lexical.type_count` | 115 | types | 115 |  |
| `lexical.type_token_ratio` | 0.6389 | ratio | 180 |  |
| `lexical.mattr` | 0.8258 | ratio | 180 |  |
| `lexical.mtld` | 64.2252 | tokens/factor | 180 |  |
| `lexical.hapax_ratio` | 0.4667 | ratio | 180 |  |
| `repetition.repeated_content_word_types` | 13 | types | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "sir"}, {"count": 4, "word": "strike"}, {"count": 3, "word": "nothing"}, {"count": 3, "word": "send"}, {"count": 3, "word": "shall"}, {"count": 3, "word": "take"}, {"count": 2, "word": "lash"}, {"count": 2, "word": "main-top-sail"}, {"count": 2, "word": "medicine"}, {"count": 2, "word": "now"}, {"count": 2, "word": "oh"}, {"count": 2, "word": "working"}, {"count": 2, "word": "yard"}] | word-count list | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 180 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "send down"}, {"count": 3, "n": 2, "ngram": "shall i"}, {"count": 2, "n": 3, "ngram": "shall i strike"}, {"count": 2, "n": 2, "ngram": "i strike"}, {"count": 2, "n": 2, "ngram": "main-top-sail yard"}, {"count": 2, "n": 2, "ngram": "strike nothing"}, {"count": 2, "n": 2, "ngram": "take medicine"}] | ngram-count list | 180 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1176 | ratio | 102 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 89.095 | score | 180 |  |
| `readability.flesch_kincaid_grade` | 2.9617 | grade | 180 |  |
| `readability.coleman_liau_index` | 5.8347 | grade | 180 |  |
| `readability.automated_readability_index` | 2.9517 | grade | 180 |  |
| `readability.smog_index` | 7.0713 | grade | 21 | SMOG is unreliable with fewer than 30 sentences (found 21) |
| `syntax.clause_marker_rate` | 8.3333 | markers/100 tokens | 180 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.6667 | markers/100 tokens | 180 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6957 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1739 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2609 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6522 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 180 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXI.

Section ID: `s125`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 14.4186 | tokens/sentence | 43 |  |
| `sentence.length.median` | 12 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 9.3342 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 4.2, "p25": 6.0, "p75": 20.0, "p90": 25.8} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 9, "16-20": 5, "21-25": 5, "26-30": 2, "31-40": 3, "41+": 0, "6-10": 13} | sentences | 43 |  |
| `sentence.length.cv` | 0.6474 | ratio | 43 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 7.1667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 103.3333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.9591 | ratio | 6 |  |
| `lexical.token_count` | 620 | tokens | 620 |  |
| `lexical.type_count` | 315 | types | 315 |  |
| `lexical.type_token_ratio` | 0.5081 | ratio | 620 |  |
| `lexical.mattr` | 0.8525 | ratio | 620 |  |
| `lexical.mtld` | 129.1993 | tokens/factor | 620 |  |
| `lexical.hapax_ratio` | 0.3452 | ratio | 620 |  |
| `repetition.repeated_content_word_types` | 47 | types | 306 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "flask"}, {"count": 6, "word": "now"}, {"count": 5, "word": "ye"}, {"count": 4, "word": "man"}, {"count": 4, "word": "sensible"}, {"count": 3, "word": "anchors"}, {"count": 3, "word": "extra"}, {"count": 3, "word": "just"}, {"count": 3, "word": "lightning-rod"}, {"count": 3, "word": "like"}, {"count": 3, "word": "long"}, {"count": 3, "word": "lucifers"}, {"count": 3, "word": "never"}, {"count": 3, "word": "say"}, {"count": 3, "word": "see"}, {"count": 3, "word": "seems"}, {"count": 3, "word": "ship"}, {"count": 3, "word": "stubb"}, {"count": 3, "word": "though"}, {"count": 2, "word": "afire"}] | word-count list | 306 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 23 | ngram types | 620 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "be sensible"}, {"count": 2, "n": 3, "ngram": "barrels aft and"}, {"count": 2, "n": 3, "ngram": "don't you see"}, {"count": 2, "n": 3, "ngram": "loaded with powder"}, {"count": 2, "n": 3, "ngram": "powder barrels aft"}, {"count": 2, "n": 3, "ngram": "seems to me"}, {"count": 2, "n": 3, "ngram": "to be sensible"}, {"count": 2, "n": 3, "ngram": "why don't ye"}, {"count": 2, "n": 3, "ngram": "with powder barrels"}, {"count": 2, "n": 2, "ngram": "aft and"}] | ngram-count list | 620 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0784 | ratio | 306 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.1417 | score | 620 |  |
| `readability.flesch_kincaid_grade` | 5.8379 | grade | 620 |  |
| `readability.coleman_liau_index` | 7.2041 | grade | 620 |  |
| `readability.automated_readability_index` | 6.1257 | grade | 620 |  |
| `readability.smog_index` | 9.114 | grade | 41 |  |
| `syntax.clause_marker_rate` | 8.7097 | markers/100 tokens | 620 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0323 | markers/100 tokens | 620 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0698 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7674 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3256 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0465 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5814 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1613 | tokens/100 tokens | 620 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXII.

Section ID: `s126`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 9 | sentences | 9 |  |
| `sentence.length.mean` | 5.5556 | tokens/sentence | 9 |  |
| `sentence.length.median` | 5 | tokens/sentence | 9 |  |
| `sentence.length.stdev` | 3.2356 | tokens | 9 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 3.0, "p75": 6.0, "p90": 9.8} | tokens | 9 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 9 |  |
| `sentence.length.cv` | 0.5824 | ratio | 9 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 16.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 3 |  |
| `dialogue.character_ratio` | 0.6026 | ratio | 3 |  |
| `lexical.token_count` | 50 | tokens | 50 |  |
| `lexical.type_count` | 33 | types | 33 |  |
| `lexical.type_token_ratio` | 0.66 | ratio | 50 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.66 | ratio | 50 |  |
| `lexical.mtld` | 21.6532 | tokens/factor | 50 |  |
| `lexical.hapax_ratio` | 0.52 | ratio | 50 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 4 | types | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "um"}, {"count": 5, "word": "thunder"}, {"count": 2, "word": "rum"}, {"count": 2, "word": "want"}] | word-count list | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 50 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "um um"}, {"count": 3, "n": 3, "ngram": "um um um"}] | ngram-count list | 50 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.4 | ratio | 35 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 87.913 | score | 50 |  |
| `readability.flesch_kincaid_grade` | 2.7717 | grade | 50 |  |
| `readability.coleman_liau_index` | 4.2816 | grade | 50 |  |
| `readability.automated_readability_index` | 1.5466 | grade | 50 |  |
| `readability.smog_index` | 6.1827 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 4 | markers/100 tokens | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2 | markers/100 tokens | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7778 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1111 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2222 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXIII.

Section ID: `s127`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 57 | sentences | 57 |  |
| `sentence.length.mean` | 21.614 | tokens/sentence | 57 |  |
| `sentence.length.median` | 15 | tokens/sentence | 57 |  |
| `sentence.length.stdev` | 17.4353 | tokens | 57 |  |
| `sentence.length.percentiles` | {"p10": 3.6, "p25": 7.0, "p75": 34.0, "p90": 48.4} | tokens | 57 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 12, "16-20": 4, "21-25": 1, "26-30": 5, "31-40": 6, "41+": 10, "6-10": 9} | sentences | 57 |  |
| `sentence.length.cv` | 0.8067 | ratio | 57 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 4.0714 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 88 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2857 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.4887 | ratio | 14 |  |
| `lexical.token_count` | 1232 | tokens | 1232 |  |
| `lexical.type_count` | 540 | types | 540 |  |
| `lexical.type_token_ratio` | 0.4383 | ratio | 1232 |  |
| `lexical.mattr` | 0.8188 | ratio | 1232 |  |
| `lexical.mtld` | 100.5587 | tokens/factor | 1232 |  |
| `lexical.hapax_ratio` | 0.3028 | ratio | 1232 |  |
| `repetition.repeated_content_word_types` | 96 | types | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "aye"}, {"count": 8, "word": "fair"}, {"count": 7, "word": "one"}, {"count": 6, "word": "old"}, {"count": 6, "word": "thou"}, {"count": 6, "word": "way"}, {"count": 5, "word": "man"}, {"count": 5, "word": "now"}, {"count": 5, "word": "ship"}, {"count": 5, "word": "starbuck"}, {"count": 5, "word": "wind"}, {"count": 4, "word": "murderer"}, {"count": 4, "word": "musket"}, {"count": 4, "word": "round"}, {"count": 3, "word": "boy"}, {"count": 3, "word": "cabin"}, {"count": 3, "word": "come"}, {"count": 3, "word": "course"}, {"count": 3, "word": "crew"}, {"count": 3, "word": "deadly"}] | word-count list | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 57 | ngram types | 1232 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "aye and"}, {"count": 3, "n": 2, "ngram": "come to"}, {"count": 3, "n": 2, "ngram": "fair for"}, {"count": 3, "n": 2, "ngram": "fair wind"}, {"count": 3, "n": 2, "ngram": "old man"}, {"count": 3, "n": 2, "ngram": "old man's"}, {"count": 3, "n": 2, "ngram": "the deck"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "a fair wind"}, {"count": 2, "n": 3, "ngram": "he placed the"}] | ngram-count list | 1232 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0565 | ratio | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.3958 | score | 1232 |  |
| `readability.flesch_kincaid_grade` | 8.9495 | grade | 1232 |  |
| `readability.coleman_liau_index` | 8.0687 | grade | 1232 |  |
| `readability.automated_readability_index` | 9.5933 | grade | 1232 |  |
| `readability.smog_index` | 10.3075 | grade | 57 |  |
| `syntax.clause_marker_rate` | 9.0097 | markers/100 tokens | 1232 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5714 | markers/100 tokens | 1232 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1579 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7018 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2456 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1754 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6316 | commas/sentence | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8669 | tokens/100 tokens | 1232 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXIV.

Section ID: `s128`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 50 | sentences | 50 |  |
| `sentence.length.mean` | 24.02 | tokens/sentence | 50 |  |
| `sentence.length.median` | 21 | tokens/sentence | 50 |  |
| `sentence.length.stdev` | 15.7766 | tokens | 50 |  |
| `sentence.length.percentiles` | {"p10": 5.8, "p25": 12.0, "p75": 31.5, "p90": 48.0} | tokens | 50 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 7, "16-20": 7, "21-25": 6, "26-30": 7, "31-40": 5, "41+": 8, "6-10": 5} | sentences | 50 |  |
| `sentence.length.cv` | 0.6568 | ratio | 50 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.2727 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 54.5909 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2727 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.1521 | ratio | 22 |  |
| `lexical.token_count` | 1201 | tokens | 1201 |  |
| `lexical.type_count` | 547 | types | 547 |  |
| `lexical.type_token_ratio` | 0.4555 | ratio | 1201 |  |
| `lexical.mattr` | 0.8389 | ratio | 1201 |  |
| `lexical.mtld` | 133.6214 | tokens/factor | 1201 |  |
| `lexical.hapax_ratio` | 0.3239 | ratio | 1201 |  |
| `repetition.repeated_content_word_types` | 98 | types | 641 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "ahab"}, {"count": 10, "word": "one"}, {"count": 7, "word": "compasses"}, {"count": 6, "word": "needle"}, {"count": 6, "word": "old"}, {"count": 6, "word": "said"}, {"count": 6, "word": "sun"}, {"count": 5, "word": "binnacle"}, {"count": 5, "word": "needles"}, {"count": 5, "word": "starbuck"}, {"count": 5, "word": "steel"}, {"count": 4, "word": "crew"}, {"count": 4, "word": "man"}, {"count": 4, "word": "mate"}, {"count": 4, "word": "now"}, {"count": 4, "word": "ship"}, {"count": 4, "word": "thou"}, {"count": 4, "word": "turned"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "east"}] | word-count list | 641 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 1201 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the binnacle"}, {"count": 5, "n": 2, "ngram": "the sun"}, {"count": 4, "n": 3, "ngram": "the old man"}, {"count": 4, "n": 2, "ngram": "old man"}, {"count": 4, "n": 2, "ngram": "the old"}, {"count": 3, "n": 2, "ngram": "the crew"}, {"count": 3, "n": 2, "ngram": "the deck"}, {"count": 3, "n": 2, "ngram": "the mate"}, {"count": 3, "n": 2, "ngram": "the needle"}, {"count": 3, "n": 2, "ngram": "the steel"}] | ngram-count list | 1201 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0468 | ratio | 641 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.2805 | score | 1201 |  |
| `readability.flesch_kincaid_grade` | 11.2371 | grade | 1201 |  |
| `readability.coleman_liau_index` | 9.9148 | grade | 1201 |  |
| `readability.automated_readability_index` | 12.1652 | grade | 1201 |  |
| `readability.smog_index` | 12.6542 | grade | 50 |  |
| `syntax.clause_marker_rate` | 9.9084 | markers/100 tokens | 1201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.413 | markers/100 tokens | 1201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.14 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.68 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.02 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2 | commas/sentence | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1649 | tokens/100 tokens | 1201 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXV.

Section ID: `s129`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 101 | sentences | 101 |  |
| `sentence.length.mean` | 10.8911 | tokens/sentence | 101 |  |
| `sentence.length.median` | 8 | tokens/sentence | 101 |  |
| `sentence.length.stdev` | 10.3645 | tokens | 101 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 14.0, "p90": 23.0} | tokens | 101 |  |
| `sentence.length.histogram` | {"0-5": 37, "11-15": 17, "16-20": 9, "21-25": 5, "26-30": 2, "31-40": 2, "41+": 3, "6-10": 26} | sentences | 101 |  |
| `sentence.length.cv` | 0.9517 | ratio | 101 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 3.3667 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 36.6667 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7333 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.6245 | ratio | 30 |  |
| `lexical.token_count` | 1100 | tokens | 1100 |  |
| `lexical.type_count` | 501 | types | 501 |  |
| `lexical.type_token_ratio` | 0.4555 | ratio | 1100 |  |
| `lexical.mattr` | 0.8193 | ratio | 1100 |  |
| `lexical.mtld` | 103.8191 | tokens/factor | 1100 |  |
| `lexical.hapax_ratio` | 0.3209 | ratio | 1100 |  |
| `repetition.repeated_content_word_types` | 85 | types | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "pip"}, {"count": 11, "word": "line"}, {"count": 11, "word": "log"}, {"count": 11, "word": "man"}, {"count": 10, "word": "sir"}, {"count": 10, "word": "thou"}, {"count": 9, "word": "now"}, {"count": 8, "word": "ye"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "reel"}, {"count": 6, "word": "boy"}, {"count": 6, "word": "come"}, {"count": 6, "word": "long"}, {"count": 6, "word": "manxman"}, {"count": 5, "word": "haul"}, {"count": 5, "word": "hold"}, {"count": 5, "word": "old"}, {"count": 5, "word": "one"}, {"count": 5, "word": "see"}, {"count": 5, "word": "thee"}] | word-count list | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 57 | ngram types | 1100 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the log"}, {"count": 5, "n": 2, "ngram": "haul in"}, {"count": 5, "n": 2, "ngram": "the reel"}, {"count": 4, "n": 2, "ngram": "log and"}, {"count": 3, "n": 3, "ngram": "log and line"}, {"count": 3, "n": 2, "ngram": "a thing"}, {"count": 3, "n": 2, "ngram": "and line"}, {"count": 3, "n": 2, "ngram": "of man"}, {"count": 3, "n": 2, "ngram": "pip pip"}, {"count": 3, "n": 2, "ngram": "the old"}] | ngram-count list | 1100 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1125 | ratio | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.2627 | score | 1100 |  |
| `readability.flesch_kincaid_grade` | 4.491 | grade | 1100 |  |
| `readability.coleman_liau_index` | 6.4348 | grade | 1100 |  |
| `readability.automated_readability_index` | 4.0031 | grade | 1100 |  |
| `readability.smog_index` | 8.4006 | grade | 101 |  |
| `syntax.clause_marker_rate` | 8.0909 | markers/100 tokens | 1100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1818 | markers/100 tokens | 1100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0198 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.604 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1287 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2772 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1782 | commas/sentence | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3636 | tokens/100 tokens | 1100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXVI.

Section ID: `s130`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 67 | sentences | 67 |  |
| `sentence.length.mean` | 20.3881 | tokens/sentence | 67 |  |
| `sentence.length.median` | 14 | tokens/sentence | 67 |  |
| `sentence.length.stdev` | 21.9198 | tokens | 67 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.5, "p75": 26.0, "p90": 43.0} | tokens | 67 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 8, "16-20": 10, "21-25": 2, "26-30": 4, "31-40": 6, "41+": 7, "6-10": 18} | sentences | 67 |  |
| `sentence.length.cv` | 1.0751 | ratio | 67 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.35 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 68.3 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.55 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.3982 | ratio | 20 |  |
| `lexical.token_count` | 1366 | tokens | 1366 |  |
| `lexical.type_count` | 570 | types | 570 |  |
| `lexical.type_token_ratio` | 0.4173 | ratio | 1366 |  |
| `lexical.mattr` | 0.7958 | ratio | 1366 |  |
| `lexical.mtld` | 92.623 | tokens/factor | 1366 |  |
| `lexical.hapax_ratio` | 0.2862 | ratio | 1366 |  |
| `repetition.repeated_content_word_types` | 105 | types | 656 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "coffin"}, {"count": 9, "word": "now"}, {"count": 8, "word": "like"}, {"count": 8, "word": "old"}, {"count": 6, "word": "life-buoy"}, {"count": 6, "word": "long"}, {"count": 6, "word": "make"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "one"}, {"count": 5, "word": "said"}, {"count": 4, "word": "cask"}, {"count": 4, "word": "cry"}, {"count": 4, "word": "end"}, {"count": 4, "word": "flask"}, {"count": 4, "word": "job"}, {"count": 4, "word": "man"}, {"count": 4, "word": "sea"}, {"count": 4, "word": "seals"}, {"count": 4, "word": "wild"}, {"count": 3, "word": "cobbling"}] | word-count list | 656 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 80 | ngram types | 1366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "make a"}, {"count": 3, "n": 3, "ngram": "a life-buoy of"}, {"count": 3, "n": 3, "ngram": "and shall i"}, {"count": 3, "n": 3, "ngram": "hand as with"}, {"count": 3, "n": 3, "ngram": "his hand as"}, {"count": 3, "n": 3, "ngram": "i don't like"}, {"count": 3, "n": 3, "ngram": "moving his hand"}, {"count": 3, "n": 3, "ngram": "sir moving his"}, {"count": 3, "n": 2, "ngram": "a coffin"}, {"count": 3, "n": 2, "ngram": "a cry"}] | ngram-count list | 1366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0777 | ratio | 656 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.0174 | score | 1366 |  |
| `readability.flesch_kincaid_grade` | 8.5583 | grade | 1366 |  |
| `readability.coleman_liau_index` | 7.8006 | grade | 1366 |  |
| `readability.automated_readability_index` | 8.8315 | grade | 1366 |  |
| `readability.smog_index` | 10.8694 | grade | 67 |  |
| `syntax.clause_marker_rate` | 10.0293 | markers/100 tokens | 1366 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8067 | markers/100 tokens | 1366 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1194 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.597 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1194 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1343 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5672 | commas/sentence | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0981 | tokens/100 tokens | 1366 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXVII.

Section ID: `s131`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 76 | sentences | 76 |  |
| `sentence.length.mean` | 9.2237 | tokens/sentence | 76 |  |
| `sentence.length.median` | 7 | tokens/sentence | 76 |  |
| `sentence.length.stdev` | 8.7202 | tokens | 76 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 11.25, "p90": 21.0} | tokens | 76 |  |
| `sentence.length.histogram` | {"0-5": 34, "11-15": 9, "16-20": 5, "21-25": 3, "26-30": 3, "31-40": 1, "41+": 1, "6-10": 20} | sentences | 76 |  |
| `sentence.length.cv` | 0.9454 | ratio | 76 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 3.1667 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 29.2083 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.875 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.9162 | ratio | 24 |  |
| `lexical.token_count` | 701 | tokens | 701 |  |
| `lexical.type_count` | 333 | types | 333 |  |
| `lexical.type_token_ratio` | 0.475 | ratio | 701 |  |
| `lexical.mattr` | 0.8129 | ratio | 701 |  |
| `lexical.mtld` | 98.2949 | tokens/factor | 701 |  |
| `lexical.hapax_ratio` | 0.301 | ratio | 701 |  |
| `repetition.repeated_content_word_types` | 69 | types | 366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "sir"}, {"count": 9, "word": "thou"}, {"count": 8, "word": "coffin"}, {"count": 5, "word": "art"}, {"count": 5, "word": "ye"}, {"count": 4, "word": "go"}, {"count": 4, "word": "now"}, {"count": 4, "word": "oh"}, {"count": 4, "word": "thy"}, {"count": 3, "word": "carpenter"}, {"count": 3, "word": "come"}, {"count": 3, "word": "dost"}, {"count": 3, "word": "faith"}, {"count": 3, "word": "hatchway"}, {"count": 3, "word": "look"}, {"count": 3, "word": "middle"}, {"count": 3, "word": "one"}, {"count": 3, "word": "sing"}, {"count": 3, "word": "thing"}, {"count": 2, "word": "ahab"}] | word-count list | 366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 701 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "a coffin"}, {"count": 3, "n": 2, "ngram": "art thou"}, {"count": 3, "n": 2, "ngram": "dost thou"}, {"count": 3, "n": 2, "ngram": "the coffin"}, {"count": 3, "n": 2, "ngram": "thou not"}, {"count": 2, "n": 3, "ngram": "art thou not"}, {"count": 2, "n": 3, "ngram": "see that thing"}, {"count": 2, "n": 2, "ngram": "and yet"}, {"count": 2, "n": 2, "ngram": "faith sir"}, {"count": 2, "n": 2, "ngram": "full of"}] | ngram-count list | 701 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1038 | ratio | 366 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.4166 | score | 701 |  |
| `readability.flesch_kincaid_grade` | 4.3912 | grade | 701 |  |
| `readability.coleman_liau_index` | 5.9302 | grade | 701 |  |
| `readability.automated_readability_index` | 3.3511 | grade | 701 |  |
| `readability.smog_index` | 8.1467 | grade | 70 |  |
| `syntax.clause_marker_rate` | 7.9886 | markers/100 tokens | 701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.281 | markers/100 tokens | 701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0263 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6579 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2632 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2632 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.9079 | commas/sentence | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5706 | tokens/100 tokens | 701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXVIII.

Section ID: `s132`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 51 | sentences | 51 |  |
| `sentence.length.mean` | 27.5686 | tokens/sentence | 51 |  |
| `sentence.length.median` | 23 | tokens/sentence | 51 |  |
| `sentence.length.stdev` | 24.0198 | tokens | 51 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 35.5, "p90": 62.0} | tokens | 51 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 6, "16-20": 3, "21-25": 7, "26-30": 4, "31-40": 6, "41+": 11, "6-10": 7} | sentences | 51 |  |
| `sentence.length.cv` | 0.8713 | ratio | 51 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 2.55 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 70.3 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.2165 | ratio | 20 |  |
| `lexical.token_count` | 1406 | tokens | 1406 |  |
| `lexical.type_count` | 588 | types | 588 |  |
| `lexical.type_token_ratio` | 0.4182 | ratio | 1406 |  |
| `lexical.mattr` | 0.8261 | ratio | 1406 |  |
| `lexical.mtld` | 118.3988 | tokens/factor | 1406 |  |
| `lexical.hapax_ratio` | 0.2866 | ratio | 1406 |  |
| `repetition.repeated_content_word_types` | 114 | types | 721 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "ship"}, {"count": 9, "word": "ahab"}, {"count": 8, "word": "boat"}, {"count": 7, "word": "captain"}, {"count": 7, "word": "now"}, {"count": 7, "word": "stranger"}, {"count": 6, "word": "missing"}, {"count": 6, "word": "must"}, {"count": 6, "word": "one"}, {"count": 6, "word": "seen"}, {"count": 5, "word": "boats"}, {"count": 5, "word": "boy"}, {"count": 5, "word": "still"}, {"count": 5, "word": "three"}, {"count": 5, "word": "time"}, {"count": 5, "word": "will"}, {"count": 4, "word": "among"}, {"count": 4, "word": "every"}, {"count": 4, "word": "heard"}, {"count": 4, "word": "old"}] | word-count list | 721 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 65 | ngram types | 1406 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the stranger"}, {"count": 4, "n": 2, "ngram": "i will"}, {"count": 4, "n": 2, "ngram": "the pequod"}, {"count": 4, "n": 2, "ngram": "the ship"}, {"count": 3, "n": 3, "ngram": "the stranger captain"}, {"count": 3, "n": 2, "ngram": "among the"}, {"count": 3, "n": 2, "ngram": "had thus"}, {"count": 3, "n": 2, "ngram": "stranger captain"}, {"count": 3, "n": 2, "ngram": "the missing"}, {"count": 2, "n": 3, "ngram": "among the number"}] | ngram-count list | 1406 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0596 | ratio | 721 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.6366 | score | 1406 |  |
| `readability.flesch_kincaid_grade` | 11.927 | grade | 1406 |  |
| `readability.coleman_liau_index` | 8.8379 | grade | 1406 |  |
| `readability.automated_readability_index` | 13.2086 | grade | 1406 |  |
| `readability.smog_index` | 12.0892 | grade | 50 |  |
| `syntax.clause_marker_rate` | 10.3129 | markers/100 tokens | 1406 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4097 | markers/100 tokens | 1406 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2353 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7647 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1176 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0392 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2745 | commas/sentence | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8492 | tokens/100 tokens | 1406 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXIX.

Section ID: `s133`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 46 | sentences | 46 |  |
| `sentence.length.mean` | 12.6522 | tokens/sentence | 46 |  |
| `sentence.length.median` | 12 | tokens/sentence | 46 |  |
| `sentence.length.stdev` | 8.8052 | tokens | 46 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 17.5, "p90": 23.0} | tokens | 46 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 13, "16-20": 6, "21-25": 3, "26-30": 1, "31-40": 3, "41+": 0, "6-10": 9} | sentences | 46 |  |
| `sentence.length.cv` | 0.6959 | ratio | 46 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 4.1818 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 52.9091 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7273 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.9588 | ratio | 11 |  |
| `lexical.token_count` | 582 | tokens | 582 |  |
| `lexical.type_count` | 285 | types | 285 |  |
| `lexical.type_token_ratio` | 0.4897 | ratio | 582 |  |
| `lexical.mattr` | 0.8362 | ratio | 582 |  |
| `lexical.mtld` | 109.5208 | tokens/factor | 582 |  |
| `lexical.hapax_ratio` | 0.3196 | ratio | 582 |  |
| `repetition.repeated_content_word_types` | 49 | types | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "thee"}, {"count": 8, "word": "pip"}, {"count": 8, "word": "thou"}, {"count": 7, "word": "upon"}, {"count": 7, "word": "ye"}, {"count": 6, "word": "lad"}, {"count": 5, "word": "ahab"}, {"count": 5, "word": "master"}, {"count": 5, "word": "must"}, {"count": 5, "word": "now"}, {"count": 5, "word": "sir"}, {"count": 4, "word": "one"}, {"count": 4, "word": "poor"}, {"count": 3, "word": "black"}, {"count": 3, "word": "come"}, {"count": 3, "word": "epaulets"}, {"count": 3, "word": "oh"}, {"count": 3, "word": "seen"}, {"count": 3, "word": "shame"}, {"count": 3, "word": "tell"}] | word-count list | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 29 | ngram types | 582 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "master master"}, {"count": 3, "n": 2, "ngram": "must be"}, {"count": 3, "n": 2, "ngram": "shame upon"}, {"count": 2, "n": 3, "ngram": "foot upon the"}, {"count": 2, "n": 3, "ngram": "god for ever"}, {"count": 2, "n": 3, "ngram": "i tell thee"}, {"count": 2, "n": 3, "ngram": "shame upon all"}, {"count": 2, "n": 3, "ngram": "upon all cowards"}, {"count": 2, "n": 2, "ngram": "a black"}, {"count": 2, "n": 2, "ngram": "all cowards"}] | ngram-count list | 582 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1478 | ratio | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 86.802 | score | 582 |  |
| `readability.flesch_kincaid_grade` | 4.5947 | grade | 582 |  |
| `readability.coleman_liau_index` | 4.8262 | grade | 582 |  |
| `readability.automated_readability_index` | 3.7316 | grade | 582 |  |
| `readability.smog_index` | 7.3566 | grade | 42 |  |
| `syntax.clause_marker_rate` | 9.4502 | markers/100 tokens | 582 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0928 | markers/100 tokens | 582 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0435 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7391 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1087 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3261 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3696 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1718 | tokens/100 tokens | 582 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXX.

Section ID: `s134`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 39.3488 | tokens/sentence | 43 |  |
| `sentence.length.median` | 34 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 29.5492 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 12.2, "p25": 20.0, "p75": 51.5, "p90": 62.8} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 3, "21-25": 6, "26-30": 3, "31-40": 5, "41+": 18, "6-10": 1} | sentences | 43 |  |
| `sentence.length.cv` | 0.751 | ratio | 43 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 2.6875 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 105.75 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.125 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0235 | ratio | 16 |  |
| `lexical.token_count` | 1692 | tokens | 1692 |  |
| `lexical.type_count` | 695 | types | 695 |  |
| `lexical.type_token_ratio` | 0.4108 | ratio | 1692 |  |
| `lexical.mattr` | 0.8355 | ratio | 1692 |  |
| `lexical.mtld` | 119.1558 | tokens/factor | 1692 |  |
| `lexical.hapax_ratio` | 0.289 | ratio | 1692 |  |
| `repetition.repeated_content_word_types` | 131 | types | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "one"}, {"count": 14, "word": "seemed"}, {"count": 13, "word": "ahab"}, {"count": 12, "word": "upon"}, {"count": 11, "word": "now"}, {"count": 7, "word": "deck"}, {"count": 7, "word": "hat"}, {"count": 7, "word": "night"}, {"count": 6, "word": "day"}, {"count": 6, "word": "eyes"}, {"count": 6, "word": "man"}, {"count": 6, "word": "never"}, {"count": 6, "word": "round"}, {"count": 6, "word": "though"}, {"count": 5, "word": "ahab's"}, {"count": 5, "word": "head"}, {"count": 5, "word": "parsee"}, {"count": 5, "word": "still"}, {"count": 5, "word": "stood"}, {"count": 5, "word": "two"}] | word-count list | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 63 | ngram types | 1692 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "seemed to"}, {"count": 5, "n": 2, "ngram": "the deck"}, {"count": 4, "n": 2, "ngram": "now that"}, {"count": 4, "n": 2, "ngram": "the parsee"}, {"count": 3, "n": 3, "ngram": "the old man's"}, {"count": 3, "n": 3, "ngram": "upon the deck"}, {"count": 3, "n": 2, "ngram": "a single"}, {"count": 3, "n": 2, "ngram": "at times"}, {"count": 3, "n": 2, "ngram": "by night"}] | ngram-count list | 1692 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0632 | ratio | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.8959 | score | 1692 |  |
| `readability.flesch_kincaid_grade` | 16.7726 | grade | 1692 |  |
| `readability.coleman_liau_index` | 9.8243 | grade | 1692 |  |
| `readability.automated_readability_index` | 19.3726 | grade | 1692 |  |
| `readability.smog_index` | 14.2175 | grade | 43 |  |
| `syntax.clause_marker_rate` | 10.6974 | markers/100 tokens | 1692 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5508 | markers/100 tokens | 1692 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.186 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6744 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0233 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.093 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3953 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9504 | tokens/100 tokens | 1692 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXXI.

Section ID: `s135`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 20 | sentences | 20 |  |
| `sentence.length.mean` | 21.35 | tokens/sentence | 20 |  |
| `sentence.length.median` | 20.5 | tokens/sentence | 20 |  |
| `sentence.length.stdev` | 13.0816 | tokens | 20 |  |
| `sentence.length.percentiles` | {"p10": 4.8, "p25": 11.25, "p75": 31.5, "p90": 38.6} | tokens | 20 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 2, "16-20": 3, "21-25": 2, "26-30": 2, "31-40": 4, "41+": 2, "6-10": 1} | sentences | 20 |  |
| `sentence.length.cv` | 0.6127 | ratio | 20 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 1.5385 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 32.8462 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6154 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.3555 | ratio | 13 |  |
| `lexical.token_count` | 427 | tokens | 427 |  |
| `lexical.type_count` | 260 | types | 260 |  |
| `lexical.type_token_ratio` | 0.6089 | ratio | 427 |  |
| `lexical.mattr` | 0.8459 | ratio | 427 |  |
| `lexical.mtld` | 131.8508 | tokens/factor | 427 |  |
| `lexical.hapax_ratio` | 0.466 | ratio | 427 |  |
| `repetition.repeated_content_word_types` | 28 | types | 241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "ye"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "delight"}, {"count": 3, "word": "hammock"}, {"count": 3, "word": "look"}, {"count": 3, "word": "men"}, {"count": 3, "word": "pequod"}, {"count": 3, "word": "white"}, {"count": 2, "word": "bury"}, {"count": 2, "word": "cried"}, {"count": 2, "word": "forged"}, {"count": 2, "word": "god"}, {"count": 2, "word": "hast"}, {"count": 2, "word": "life"}, {"count": 2, "word": "lightning"}, {"count": 2, "word": "now"}, {"count": 2, "word": "oh"}, {"count": 2, "word": "one"}, {"count": 2, "word": "place"}] | word-count list | 241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 427 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the white whale"}, {"count": 2, "n": 2, "ngram": "i bury"}, {"count": 2, "n": 2, "ngram": "the delight"}, {"count": 2, "n": 2, "ngram": "the hammock"}, {"count": 2, "n": 2, "ngram": "the white"}, {"count": 2, "n": 2, "ngram": "us your"}, {"count": 2, "n": 2, "ngram": "white whale"}] | ngram-count list | 427 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0581 | ratio | 241 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.9315 | score | 427 |  |
| `readability.flesch_kincaid_grade` | 9.5068 | grade | 427 |  |
| `readability.coleman_liau_index` | 9.2947 | grade | 427 |  |
| `readability.automated_readability_index` | 10.9632 | grade | 427 |  |
| `readability.smog_index` | 10.6579 | grade | 19 | SMOG is unreliable with fewer than 30 sentences (found 19) |
| `syntax.clause_marker_rate` | 8.8993 | markers/100 tokens | 427 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9813 | markers/100 tokens | 427 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.15 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.15 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7 | commas/sentence | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6393 | tokens/100 tokens | 427 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXXII.

Section ID: `s136`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 75 | sentences | 75 |  |
| `sentence.length.mean` | 21.48 | tokens/sentence | 75 |  |
| `sentence.length.median` | 15 | tokens/sentence | 75 |  |
| `sentence.length.stdev` | 18.8604 | tokens | 75 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 9.0, "p75": 29.0, "p90": 46.2} | tokens | 75 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 18, "16-20": 6, "21-25": 9, "26-30": 4, "31-40": 7, "41+": 10, "6-10": 9} | sentences | 75 |  |
| `sentence.length.cv` | 0.878 | ratio | 75 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.75 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 80.55 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.35 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.628 | ratio | 20 |  |
| `lexical.token_count` | 1611 | tokens | 1611 |  |
| `lexical.type_count` | 672 | types | 672 |  |
| `lexical.type_token_ratio` | 0.4171 | ratio | 1611 |  |
| `lexical.mattr` | 0.7988 | ratio | 1611 |  |
| `lexical.mtld` | 82.962 | tokens/factor | 1611 |  |
| `lexical.hapax_ratio` | 0.2961 | ratio | 1611 |  |
| `repetition.repeated_content_word_types` | 119 | types | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "old"}, {"count": 12, "word": "ahab"}, {"count": 11, "word": "forty"}, {"count": 10, "word": "starbuck"}, {"count": 9, "word": "away"}, {"count": 9, "word": "one"}, {"count": 9, "word": "years"}, {"count": 8, "word": "air"}, {"count": 8, "word": "sea"}, {"count": 7, "word": "mild"}, {"count": 6, "word": "aye"}, {"count": 6, "word": "god"}, {"count": 6, "word": "heart"}, {"count": 6, "word": "let"}, {"count": 6, "word": "see"}, {"count": 6, "word": "sky"}, {"count": 6, "word": "wife"}, {"count": 5, "word": "last"}, {"count": 5, "word": "man"}, {"count": 5, "word": "oh"}] | word-count list | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 80 | ngram types | 1611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "forty years"}, {"count": 4, "n": 2, "ngram": "a mild"}, {"count": 4, "n": 2, "ngram": "let us"}, {"count": 4, "n": 2, "ngram": "my captain"}, {"count": 4, "n": 2, "ngram": "wife and"}, {"count": 3, "n": 3, "ngram": "for forty years"}, {"count": 3, "n": 3, "ngram": "wife and child"}, {"count": 3, "n": 2, "ngram": "and child"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "even as"}] | ngram-count list | 1611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.6574 | score | 1611 |  |
| `readability.flesch_kincaid_grade` | 8.7403 | grade | 1611 |  |
| `readability.coleman_liau_index` | 7.5282 | grade | 1611 |  |
| `readability.automated_readability_index` | 9.1002 | grade | 1611 |  |
| `readability.smog_index` | 10.079 | grade | 75 |  |
| `syntax.clause_marker_rate` | 10.4283 | markers/100 tokens | 1611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9106 | markers/100 tokens | 1611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.08 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6533 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.16 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4533 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2 | commas/sentence | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4277 | tokens/100 tokens | 1611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXXIII.

Section ID: `s137`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 142 | sentences | 142 |  |
| `sentence.length.mean` | 24.9296 | tokens/sentence | 142 |  |
| `sentence.length.median` | 18.5 | tokens/sentence | 142 |  |
| `sentence.length.stdev` | 22.0619 | tokens | 142 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.25, "p75": 34.0, "p90": 53.9} | tokens | 142 |  |
| `sentence.length.histogram` | {"0-5": 26, "11-15": 14, "16-20": 16, "21-25": 13, "26-30": 11, "31-40": 14, "41+": 28, "6-10": 20} | sentences | 142 |  |
| `sentence.length.cv` | 0.885 | ratio | 142 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 2.7308 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 68.0769 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4423 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.1634 | ratio | 52 |  |
| `lexical.token_count` | 3540 | tokens | 3540 |  |
| `lexical.type_count` | 1235 | types | 1235 |  |
| `lexical.type_token_ratio` | 0.3489 | ratio | 3540 |  |
| `lexical.mattr` | 0.8293 | ratio | 3540 |  |
| `lexical.mtld` | 121.6915 | tokens/factor | 3540 |  |
| `lexical.hapax_ratio` | 0.2364 | ratio | 3540 |  |
| `repetition.repeated_content_word_types` | 308 | types | 1918 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "now"}, {"count": 18, "word": "ahab"}, {"count": 18, "word": "whale"}, {"count": 17, "word": "boat"}, {"count": 16, "word": "white"}, {"count": 14, "word": "one"}, {"count": 13, "word": "sea"}, {"count": 13, "word": "still"}, {"count": 12, "word": "head"}, {"count": 11, "word": "like"}, {"count": 11, "word": "sir"}, {"count": 10, "word": "boats"}, {"count": 10, "word": "long"}, {"count": 9, "word": "moby"}, {"count": 9, "word": "seemed"}, {"count": 9, "word": "whale's"}, {"count": 8, "word": "air"}, {"count": 8, "word": "man"}, {"count": 8, "word": "men"}, {"count": 8, "word": "see"}] | word-count list | 1918 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 178 | ngram types | 3540 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the sea"}, {"count": 10, "n": 2, "ngram": "the white"}, {"count": 8, "n": 2, "ngram": "the boat"}, {"count": 7, "n": 2, "ngram": "moby dick"}, {"count": 7, "n": 2, "ngram": "the whale"}, {"count": 7, "n": 2, "ngram": "the whale's"}, {"count": 6, "n": 2, "ngram": "the air"}, {"count": 5, "n": 3, "ngram": "there she blows"}, {"count": 5, "n": 2, "ngram": "she blows"}, {"count": 5, "n": 2, "ngram": "stand by"}] | ngram-count list | 3540 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0464 | ratio | 1918 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.727 | score | 3538 |  |
| `readability.flesch_kincaid_grade` | 11.1622 | grade | 3538 |  |
| `readability.coleman_liau_index` | 9.5884 | grade | 3538 |  |
| `readability.automated_readability_index` | 12.3976 | grade | 3538 |  |
| `readability.smog_index` | 12.091 | grade | 141 |  |
| `syntax.clause_marker_rate` | 8.9831 | markers/100 tokens | 3540 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5311 | markers/100 tokens | 3540 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1127 | ratio | 142 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5493 | ratio | 142 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0845 | ratio | 142 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3099 | ratio | 142 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3521 | commas/sentence | 142 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1469 | tokens/100 tokens | 3540 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXXIV.

Section ID: `s138`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 122 | sentences | 122 |  |
| `sentence.length.mean` | 27.2377 | tokens/sentence | 122 |  |
| `sentence.length.median` | 19 | tokens/sentence | 122 |  |
| `sentence.length.stdev` | 25.4375 | tokens | 122 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 37.0, "p90": 55.5} | tokens | 122 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 19, "16-20": 14, "21-25": 9, "26-30": 5, "31-40": 16, "41+": 26, "6-10": 18} | sentences | 122 |  |
| `sentence.length.cv` | 0.9339 | ratio | 122 |  |
| `paragraph.count` | 48 | paragraphs | 48 |  |
| `paragraph.sentence_count.mean` | 2.5417 | sentences/paragraph | 48 |  |
| `paragraph.word_count.mean` | 69.2292 | tokens/paragraph | 48 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5833 | ratio | 48 |  |
| `dialogue.character_ratio` | 0.3044 | ratio | 48 |  |
| `lexical.token_count` | 3323 | tokens | 3323 |  |
| `lexical.type_count` | 1201 | types | 1201 |  |
| `lexical.type_token_ratio` | 0.3614 | ratio | 3323 |  |
| `lexical.mattr` | 0.8269 | ratio | 3323 |  |
| `lexical.mtld` | 121.7419 | tokens/factor | 3323 |  |
| `lexical.hapax_ratio` | 0.2516 | ratio | 3323 |  |
| `repetition.repeated_content_word_types` | 274 | types | 1751 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "ahab"}, {"count": 18, "word": "one"}, {"count": 18, "word": "whale"}, {"count": 14, "word": "men"}, {"count": 12, "word": "boats"}, {"count": 12, "word": "now"}, {"count": 11, "word": "like"}, {"count": 10, "word": "sea"}, {"count": 10, "word": "stubb"}, {"count": 10, "word": "will"}, {"count": 10, "word": "ye"}, {"count": 9, "word": "aye"}, {"count": 9, "word": "cried"}, {"count": 9, "word": "gone"}, {"count": 9, "word": "old"}, {"count": 8, "word": "line"}, {"count": 8, "word": "man"}, {"count": 8, "word": "white"}, {"count": 7, "word": "ahab's"}, {"count": 7, "word": "boat"}] | word-count list | 1751 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 158 | ngram types | 3323 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the sea"}, {"count": 7, "n": 2, "ngram": "the white"}, {"count": 7, "n": 2, "ngram": "white whale"}, {"count": 6, "n": 3, "ngram": "the white whale"}, {"count": 6, "n": 2, "ngram": "the boats"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "moby dick"}, {"count": 5, "n": 2, "ngram": "the men"}, {"count": 5, "n": 2, "ngram": "the parsee"}, {"count": 4, "n": 2, "ngram": "among the"}] | ngram-count list | 3323 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0463 | ratio | 1751 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.4419 | score | 3323 |  |
| `readability.flesch_kincaid_grade` | 11.5119 | grade | 3323 |  |
| `readability.coleman_liau_index` | 8.7638 | grade | 3323 |  |
| `readability.automated_readability_index` | 12.8409 | grade | 3323 |  |
| `readability.smog_index` | 11.5032 | grade | 121 |  |
| `syntax.clause_marker_rate` | 10.4123 | markers/100 tokens | 3323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3635 | markers/100 tokens | 3323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1393 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5492 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1311 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2787 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4508 | commas/sentence | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.294 | tokens/100 tokens | 3323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER CXXXV.

Section ID: `s139`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 243 | sentences | 243 |  |
| `sentence.length.mean` | 19.8848 | tokens/sentence | 243 |  |
| `sentence.length.median` | 13 | tokens/sentence | 243 |  |
| `sentence.length.stdev` | 18.9305 | tokens | 243 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.5, "p75": 28.0, "p90": 43.6} | tokens | 243 |  |
| `sentence.length.histogram` | {"0-5": 47, "11-15": 42, "16-20": 25, "21-25": 11, "26-30": 15, "31-40": 22, "41+": 31, "6-10": 50} | sentences | 243 |  |
| `sentence.length.cv` | 0.952 | ratio | 243 |  |
| `paragraph.count` | 70 | paragraphs | 70 |  |
| `paragraph.sentence_count.mean` | 3.4714 | sentences/paragraph | 70 |  |
| `paragraph.word_count.mean` | 69.0286 | tokens/paragraph | 70 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 70 |  |
| `dialogue.character_ratio` | 0.4241 | ratio | 70 |  |
| `lexical.token_count` | 4832 | tokens | 4832 |  |
| `lexical.type_count` | 1488 | types | 1488 |  |
| `lexical.type_token_ratio` | 0.3079 | ratio | 4832 |  |
| `lexical.mattr` | 0.8215 | ratio | 4832 |  |
| `lexical.mtld` | 117.1107 | tokens/factor | 4832 |  |
| `lexical.hapax_ratio` | 0.2001 | ratio | 4832 |  |
| `repetition.repeated_content_word_types` | 415 | types | 2621 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 31, "word": "ahab"}, {"count": 31, "word": "now"}, {"count": 27, "word": "whale"}, {"count": 21, "word": "boat"}, {"count": 20, "word": "ship"}, {"count": 19, "word": "one"}, {"count": 19, "word": "upon"}, {"count": 18, "word": "oh"}, {"count": 18, "word": "ye"}, {"count": 17, "word": "aye"}, {"count": 17, "word": "last"}, {"count": 17, "word": "thou"}, {"count": 16, "word": "yet"}, {"count": 14, "word": "round"}, {"count": 13, "word": "sea"}, {"count": 13, "word": "thee"}, {"count": 12, "word": "starbuck"}, {"count": 11, "word": "like"}, {"count": 10, "word": "day"}, {"count": 10, "word": "old"}] | word-count list | 2621 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 242 | ngram types | 4832 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "the whale"}, {"count": 11, "n": 2, "ngram": "the sea"}, {"count": 10, "n": 2, "ngram": "the boat"}, {"count": 10, "n": 2, "ngram": "the ship"}, {"count": 7, "n": 2, "ngram": "the last"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "and now"}, {"count": 6, "n": 2, "ngram": "and yet"}, {"count": 6, "n": 2, "ngram": "the white"}, {"count": 6, "n": 2, "ngram": "the wind"}] | ngram-count list | 4832 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0729 | ratio | 2621 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.053 | score | 4830 |  |
| `readability.flesch_kincaid_grade` | 8.3694 | grade | 4830 |  |
| `readability.coleman_liau_index` | 8.0911 | grade | 4830 |  |
| `readability.automated_readability_index` | 8.9851 | grade | 4830 |  |
| `readability.smog_index` | 9.8521 | grade | 239 |  |
| `syntax.clause_marker_rate` | 10.0786 | markers/100 tokens | 4832 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9114 | markers/100 tokens | 4832 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0741 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5267 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1152 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3621 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.856 | commas/sentence | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0762 | tokens/100 tokens | 4832 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
