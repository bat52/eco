# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `2600d5e4b35eb6f5adb1e5f582253389a54caaba2b2f431832b44a495ec97ff9`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:35:04Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## A Tale of Two Cities

- Document ID: `doc-c59deb4c6625`
- Author: Charles Dickens
- Source: `98.txt`
- Sections: 3
- Paragraphs: 3324
- Tokens: 136517

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7552 | sentences | 7552 |  |
| `sentence.length.mean` | 18.0769 | tokens/sentence | 7552 |  |
| `sentence.length.median` | 14 | tokens/sentence | 7552 |  |
| `sentence.length.stdev` | 16.3279 | tokens | 7552 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 25.0, "p90": 40.0} | tokens | 7552 |  |
| `sentence.length.histogram` | {"0-5": 1661, "11-15": 1126, "16-20": 865, "21-25": 658, "26-30": 513, "31-40": 624, "41+": 708, "6-10": 1397} | sentences | 7552 |  |
| `sentence.length.cv` | 0.9032 | ratio | 7552 |  |
| `paragraph.count` | 3324 | paragraphs | 3324 |  |
| `paragraph.sentence_count.mean` | 2.272 | sentences/paragraph | 3324 |  |
| `paragraph.word_count.mean` | 41.0701 | tokens/paragraph | 3324 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6134 | ratio | 3324 |  |
| `dialogue.character_ratio` | 0.311 | ratio | 3324 |  |
| `lexical.token_count` | 136517 | tokens | 136517 |  |
| `lexical.type_count` | 10209 | types | 10209 |  |
| `lexical.type_token_ratio` | 0.0748 | ratio | 136517 |  |
| `lexical.mattr` | 0.789 | ratio | 136517 |  |
| `lexical.mtld` | 76.409 | tokens/factor | 136517 |  |
| `lexical.hapax_ratio` | 0.034 | ratio | 136517 |  |
| `repetition.repeated_content_word_types` | 5407 | types | 63583 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 661, "word": "said"}, {"count": 622, "word": "mr"}, {"count": 437, "word": "one"}, {"count": 339, "word": "lorry"}, {"count": 290, "word": "will"}, {"count": 289, "word": "upon"}, {"count": 282, "word": "defarge"}, {"count": 280, "word": "man"}, {"count": 267, "word": "little"}, {"count": 265, "word": "time"}, {"count": 262, "word": "now"}, {"count": 249, "word": "hand"}, {"count": 233, "word": "miss"}, {"count": 231, "word": "know"}, {"count": 210, "word": "good"}, {"count": 209, "word": "like"}, {"count": 209, "word": "two"}, {"count": 197, "word": "see"}, {"count": 195, "word": "looked"}, {"count": 194, "word": "never"}] | word-count list | 63583 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 20466 | ngram types | 136517 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 313, "n": 2, "ngram": "mr lorry"}, {"count": 144, "n": 2, "ngram": "miss pross"}, {"count": 117, "n": 2, "ngram": "said the"}, {"count": 113, "n": 2, "ngram": "madame defarge"}, {"count": 110, "n": 2, "ngram": "said mr"}, {"count": 97, "n": 2, "ngram": "a little"}, {"count": 92, "n": 2, "ngram": "mr cruncher"}, {"count": 92, "n": 2, "ngram": "one of"}, {"count": 87, "n": 2, "ngram": "the prisoner"}, {"count": 82, "n": 2, "ngram": "the doctor"}] | ngram-count list | 136517 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0799 | ratio | 63583 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.5784 | score | 136512 |  |
| `readability.flesch_kincaid_grade` | 8.1743 | grade | 136512 |  |
| `readability.coleman_liau_index` | 7.8 | grade | 136512 |  |
| `readability.automated_readability_index` | 8.0471 | grade | 136512 |  |
| `readability.smog_index` | 10.5986 | grade | 7341 |  |
| `syntax.clause_marker_rate` | 9.9079 | markers/100 tokens | 136517 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2669 | markers/100 tokens | 136517 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1045 | ratio | 7552 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1075 | ratio | 7552 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1198 | ratio | 7552 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.122 | ratio | 7552 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7381 | commas/sentence | 7552 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0988 | tokens/100 tokens | 136517 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A TALE OF TWO CITIES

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

### Section: A STORY OF THE FRENCH REVOLUTION

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 3 | tokens/sentence | 1 |  |
| `sentence.length.median` | 3 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 3.0, "p75": 3.0, "p90": 3.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 3 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 3 | tokens | 3 |  |
| `lexical.type_count` | 3 | types | 3 |  |
| `lexical.type_token_ratio` | 1 | ratio | 3 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 3 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 3 | tokens/factor | 3 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 3 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 62.79 | score | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 5.2467 | grade | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 5.6933 | grade | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.automated_readability_index` | 5.19 | grade | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 1 | short sample: 3 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CONTENTS

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7551 | sentences | 7551 |  |
| `sentence.length.mean` | 18.0789 | tokens/sentence | 7551 |  |
| `sentence.length.median` | 14 | tokens/sentence | 7551 |  |
| `sentence.length.stdev` | 16.3281 | tokens | 7551 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 25.0, "p90": 40.0} | tokens | 7551 |  |
| `sentence.length.histogram` | {"0-5": 1660, "11-15": 1126, "16-20": 865, "21-25": 658, "26-30": 513, "31-40": 624, "41+": 708, "6-10": 1397} | sentences | 7551 |  |
| `sentence.length.cv` | 0.9032 | ratio | 7551 |  |
| `paragraph.count` | 3323 | paragraphs | 3323 |  |
| `paragraph.sentence_count.mean` | 2.2723 | sentences/paragraph | 3323 |  |
| `paragraph.word_count.mean` | 41.0816 | tokens/paragraph | 3323 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6136 | ratio | 3323 |  |
| `dialogue.character_ratio` | 0.311 | ratio | 3323 |  |
| `lexical.token_count` | 136514 | tokens | 136514 |  |
| `lexical.type_count` | 10208 | types | 10208 |  |
| `lexical.type_token_ratio` | 0.0748 | ratio | 136514 |  |
| `lexical.mattr` | 0.789 | ratio | 136514 |  |
| `lexical.mtld` | 76.386 | tokens/factor | 136514 |  |
| `lexical.hapax_ratio` | 0.034 | ratio | 136514 |  |
| `repetition.repeated_content_word_types` | 5407 | types | 63581 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 661, "word": "said"}, {"count": 622, "word": "mr"}, {"count": 437, "word": "one"}, {"count": 339, "word": "lorry"}, {"count": 290, "word": "will"}, {"count": 289, "word": "upon"}, {"count": 282, "word": "defarge"}, {"count": 280, "word": "man"}, {"count": 267, "word": "little"}, {"count": 265, "word": "time"}, {"count": 262, "word": "now"}, {"count": 249, "word": "hand"}, {"count": 233, "word": "miss"}, {"count": 231, "word": "know"}, {"count": 210, "word": "good"}, {"count": 209, "word": "like"}, {"count": 209, "word": "two"}, {"count": 197, "word": "see"}, {"count": 195, "word": "looked"}, {"count": 194, "word": "never"}] | word-count list | 63581 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 20466 | ngram types | 136514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 313, "n": 2, "ngram": "mr lorry"}, {"count": 144, "n": 2, "ngram": "miss pross"}, {"count": 117, "n": 2, "ngram": "said the"}, {"count": 113, "n": 2, "ngram": "madame defarge"}, {"count": 110, "n": 2, "ngram": "said mr"}, {"count": 97, "n": 2, "ngram": "a little"}, {"count": 92, "n": 2, "ngram": "mr cruncher"}, {"count": 92, "n": 2, "ngram": "one of"}, {"count": 87, "n": 2, "ngram": "the prisoner"}, {"count": 82, "n": 2, "ngram": "the doctor"}] | ngram-count list | 136514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0799 | ratio | 63581 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.5793 | score | 136509 |  |
| `readability.flesch_kincaid_grade` | 8.174 | grade | 136509 |  |
| `readability.coleman_liau_index` | 7.7999 | grade | 136509 |  |
| `readability.automated_readability_index` | 8.0467 | grade | 136509 |  |
| `readability.smog_index` | 10.5986 | grade | 7341 |  |
| `syntax.clause_marker_rate` | 9.9081 | markers/100 tokens | 136514 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.267 | markers/100 tokens | 136514 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1045 | ratio | 7551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1075 | ratio | 7551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1199 | ratio | 7551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.122 | ratio | 7551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7383 | commas/sentence | 7551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0988 | tokens/100 tokens | 136514 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
