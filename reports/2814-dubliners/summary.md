# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `d31452f75a21e7c8f278efcc51c1f2c26f9f6e3ed272d5853ecf2e9df11239f5`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:22:02Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Dubliners

- Document ID: `doc-bbdf4cb6bb69`
- Author: James Joyce
- Source: `2814.txt`
- Sections: 21
- Paragraphs: 1672
- Tokens: 67569

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4719 | sentences | 4719 |  |
| `sentence.length.mean` | 14.3185 | tokens/sentence | 4719 |  |
| `sentence.length.median` | 12 | tokens/sentence | 4719 |  |
| `sentence.length.stdev` | 10.184 | tokens | 4719 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 19.0, "p90": 27.0} | tokens | 4719 |  |
| `sentence.length.histogram` | {"0-5": 819, "11-15": 967, "16-20": 706, "21-25": 440, "26-30": 248, "31-40": 218, "41+": 104, "6-10": 1217} | sentences | 4719 |  |
| `sentence.length.cv` | 0.7112 | ratio | 4719 |  |
| `paragraph.count` | 1672 | paragraphs | 1672 |  |
| `paragraph.sentence_count.mean` | 2.8224 | sentences/paragraph | 1672 |  |
| `paragraph.word_count.mean` | 40.4121 | tokens/paragraph | 1672 |  |
| `paragraph.dialogue_tagged_ratio` | 0.573 | ratio | 1672 |  |
| `dialogue.character_ratio` | 0.2084 | ratio | 1672 |  |
| `lexical.token_count` | 67569 | tokens | 67569 |  |
| `lexical.type_count` | 7516 | types | 7516 |  |
| `lexical.type_token_ratio` | 0.1112 | ratio | 67569 |  |
| `lexical.mattr` | 0.7922 | ratio | 67569 |  |
| `lexical.mtld` | 79.0738 | tokens/factor | 67569 |  |
| `lexical.hapax_ratio` | 0.0575 | ratio | 67569 |  |
| `repetition.repeated_content_word_types` | 3470 | types | 33218 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 755, "word": "said"}, {"count": 576, "word": "mr"}, {"count": 221, "word": "man"}, {"count": 210, "word": "little"}, {"count": 208, "word": "one"}, {"count": 145, "word": "old"}, {"count": 142, "word": "gabriel"}, {"count": 131, "word": "like"}, {"count": 131, "word": "now"}, {"count": 127, "word": "asked"}, {"count": 125, "word": "aunt"}, {"count": 117, "word": "mrs"}, {"count": 117, "word": "two"}, {"count": 114, "word": "time"}, {"count": 114, "word": "well"}, {"count": 113, "word": "know"}, {"count": 113, "word": "went"}, {"count": 111, "word": "young"}, {"count": 109, "word": "face"}, {"count": 101, "word": "came"}] | word-count list | 33218 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 9581 | ngram types | 67569 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 200, "n": 2, "ngram": "said mr"}, {"count": 124, "n": 2, "ngram": "he said"}, {"count": 87, "n": 2, "ngram": "began to"}, {"count": 80, "n": 2, "ngram": "a little"}, {"count": 72, "n": 2, "ngram": "the old"}, {"count": 65, "n": 2, "ngram": "aunt kate"}, {"count": 59, "n": 2, "ngram": "one of"}, {"count": 57, "n": 2, "ngram": "the room"}, {"count": 57, "n": 2, "ngram": "the table"}, {"count": 56, "n": 2, "ngram": "and said"}] | ngram-count list | 67569 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0878 | ratio | 33218 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.8809 | score | 67564 |  |
| `readability.flesch_kincaid_grade` | 6.5574 | grade | 67564 |  |
| `readability.coleman_liau_index` | 7.0855 | grade | 67564 |  |
| `readability.automated_readability_index` | 6.0079 | grade | 67564 |  |
| `readability.smog_index` | 9.476 | grade | 4485 |  |
| `syntax.clause_marker_rate` | 8.4935 | markers/100 tokens | 67569 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3773 | markers/100 tokens | 67569 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0617 | ratio | 4719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1017 | ratio | 4719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0835 | ratio | 4719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0615 | ratio | 4719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7372 | commas/sentence | 4719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3571 | tokens/100 tokens | 67569 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 1 | tokens/sentence | 1 |  |
| `sentence.length.median` | 1 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 1.0, "p90": 1.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 1 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 1 | tokens | 1 |  |
| `lexical.type_count` | 1 | types | 1 |  |
| `lexical.type_token_ratio` | 1 | ratio | 1 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 1 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 1 | tokens/factor | 1 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 1 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 1 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 1 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 1 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 1 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 1 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 36.62 | score | 1 | short sample: 1 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 8.4 | grade | 1 | short sample: 1 words is below configured min_words=30 |
| `readability.coleman_liau_index` | -16 | grade | 1 | short sample: 1 words is below configured min_words=30 |
| `readability.automated_readability_index` | 2.62 | grade | 1 | short sample: 1 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 1 | short sample: 1 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DUBLINERS

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 12.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 3 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 14.6363 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 1.4, "p25": 2.0, "p75": 18.0, "p90": 27.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 1.1867 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 12.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 37 | tokens | 37 |  |
| `lexical.type_count` | 31 | types | 31 |  |
| `lexical.type_token_ratio` | 0.8378 | ratio | 37 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8378 | ratio | 37 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 63.8867 | tokens/factor | 37 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7838 | ratio | 37 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 37 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 37 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.2368 | score | 37 |  |
| `readability.flesch_kincaid_grade` | 16.6995 | grade | 37 |  |
| `readability.coleman_liau_index` | 11.2108 | grade | 37 |  |
| `readability.automated_readability_index` | 19.347 | grade | 37 |  |
| `readability.smog_index` | 15.9032 | grade | 1 | SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 2.7027 | markers/100 tokens | 37 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7027 | markers/100 tokens | 37 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 37 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE SISTERS

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 200 | sentences | 200 |  |
| `sentence.length.mean` | 15.45 | tokens/sentence | 200 |  |
| `sentence.length.median` | 13 | tokens/sentence | 200 |  |
| `sentence.length.stdev` | 10.7605 | tokens | 200 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.0, "p75": 20.25, "p90": 30.1} | tokens | 200 |  |
| `sentence.length.histogram` | {"0-5": 29, "11-15": 35, "16-20": 33, "21-25": 23, "26-30": 7, "31-40": 15, "41+": 5, "6-10": 53} | sentences | 200 |  |
| `sentence.length.cv` | 0.6965 | ratio | 200 |  |
| `paragraph.count` | 75 | paragraphs | 75 |  |
| `paragraph.sentence_count.mean` | 2.6667 | sentences/paragraph | 75 |  |
| `paragraph.word_count.mean` | 41.2 | tokens/paragraph | 75 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5867 | ratio | 75 |  |
| `dialogue.character_ratio` | 0.3302 | ratio | 75 |  |
| `lexical.token_count` | 3090 | tokens | 3090 |  |
| `lexical.type_count` | 902 | types | 902 |  |
| `lexical.type_token_ratio` | 0.2919 | ratio | 3090 |  |
| `lexical.mattr` | 0.792 | ratio | 3090 |  |
| `lexical.mtld` | 75.5619 | tokens/factor | 3090 |  |
| `lexical.hapax_ratio` | 0.1809 | ratio | 3090 |  |
| `repetition.repeated_content_word_types` | 244 | types | 1381 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 37, "word": "said"}, {"count": 19, "word": "aunt"}, {"count": 19, "word": "old"}, {"count": 13, "word": "eliza"}, {"count": 11, "word": "cotter"}, {"count": 10, "word": "head"}, {"count": 10, "word": "one"}, {"count": 10, "word": "us"}, {"count": 9, "word": "little"}, {"count": 9, "word": "poor"}, {"count": 8, "word": "great"}, {"count": 8, "word": "say"}, {"count": 8, "word": "went"}, {"count": 7, "word": "house"}, {"count": 7, "word": "knew"}, {"count": 7, "word": "like"}, {"count": 7, "word": "night"}, {"count": 7, "word": "now"}, {"count": 7, "word": "something"}, {"count": 6, "word": "always"}] | word-count list | 1381 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 255 | ngram types | 3090 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 19, "n": 2, "ngram": "my aunt"}, {"count": 10, "n": 2, "ngram": "said my"}, {"count": 9, "n": 3, "ngram": "said my aunt"}, {"count": 8, "n": 2, "ngram": "the old"}, {"count": 7, "n": 2, "ngram": "old cotter"}, {"count": 6, "n": 2, "ngram": "she said"}, {"count": 6, "n": 2, "ngram": "used to"}, {"count": 5, "n": 3, "ngram": "he used to"}, {"count": 5, "n": 2, "ngram": "a great"}, {"count": 5, "n": 2, "ngram": "began to"}] | ngram-count list | 3090 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0659 | ratio | 1381 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.2865 | score | 3089 |  |
| `readability.flesch_kincaid_grade` | 6.6792 | grade | 3089 |  |
| `readability.coleman_liau_index` | 6.3962 | grade | 3089 |  |
| `readability.automated_readability_index` | 5.9723 | grade | 3089 |  |
| `readability.smog_index` | 9.6466 | grade | 189 |  |
| `syntax.clause_marker_rate` | 10.1294 | markers/100 tokens | 3090 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0777 | markers/100 tokens | 3090 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.04 | ratio | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.35 | ratio | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.055 | ratio | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.04 | ratio | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.66 | commas/sentence | 200 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2298 | tokens/100 tokens | 3090 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: AN ENCOUNTER

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 188 | sentences | 188 |  |
| `sentence.length.mean` | 17.266 | tokens/sentence | 188 |  |
| `sentence.length.median` | 16 | tokens/sentence | 188 |  |
| `sentence.length.stdev` | 9.973 | tokens | 188 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.75, "p75": 24.0, "p90": 31.0} | tokens | 188 |  |
| `sentence.length.histogram` | {"0-5": 24, "11-15": 36, "16-20": 34, "21-25": 26, "26-30": 18, "31-40": 18, "41+": 3, "6-10": 29} | sentences | 188 |  |
| `sentence.length.cv` | 0.5776 | ratio | 188 |  |
| `paragraph.count` | 40 | paragraphs | 40 |  |
| `paragraph.sentence_count.mean` | 4.7 | sentences/paragraph | 40 |  |
| `paragraph.word_count.mean` | 81.15 | tokens/paragraph | 40 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 40 |  |
| `dialogue.character_ratio` | 0.0766 | ratio | 40 |  |
| `lexical.token_count` | 3246 | tokens | 3246 |  |
| `lexical.type_count` | 981 | types | 981 |  |
| `lexical.type_token_ratio` | 0.3022 | ratio | 3246 |  |
| `lexical.mattr` | 0.7915 | ratio | 3246 |  |
| `lexical.mtld` | 79.8656 | tokens/factor | 3246 |  |
| `lexical.hapax_ratio` | 0.1922 | ratio | 3246 |  |
| `repetition.repeated_content_word_types` | 261 | types | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 27, "word": "us"}, {"count": 24, "word": "said"}, {"count": 21, "word": "mahony"}, {"count": 13, "word": "man"}, {"count": 12, "word": "dillon"}, {"count": 11, "word": "began"}, {"count": 11, "word": "came"}, {"count": 11, "word": "school"}, {"count": 10, "word": "boys"}, {"count": 10, "word": "eyes"}, {"count": 9, "word": "boy"}, {"count": 9, "word": "field"}, {"count": 9, "word": "leo"}, {"count": 9, "word": "one"}, {"count": 9, "word": "seemed"}, {"count": 9, "word": "slowly"}, {"count": 9, "word": "time"}, {"count": 7, "word": "asked"}, {"count": 7, "word": "girls"}, {"count": 7, "word": "saw"}] | word-count list | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 262 | ngram types | 3246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "he said"}, {"count": 10, "n": 2, "ngram": "began to"}, {"count": 10, "n": 2, "ngram": "the man"}, {"count": 9, "n": 2, "ngram": "seemed to"}, {"count": 8, "n": 2, "ngram": "leo dillon"}, {"count": 8, "n": 2, "ngram": "the field"}, {"count": 7, "n": 2, "ngram": "said that"}, {"count": 6, "n": 2, "ngram": "a boy"}, {"count": 5, "n": 3, "ngram": "he began to"}, {"count": 5, "n": 3, "ngram": "he said that"}] | ngram-count list | 3246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0746 | ratio | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.7861 | score | 3246 |  |
| `readability.flesch_kincaid_grade` | 7.5871 | grade | 3246 |  |
| `readability.coleman_liau_index` | 6.8467 | grade | 3246 |  |
| `readability.automated_readability_index` | 7.0419 | grade | 3246 |  |
| `readability.smog_index` | 10.2159 | grade | 180 |  |
| `syntax.clause_marker_rate` | 10.1047 | markers/100 tokens | 3246 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7135 | markers/100 tokens | 3246 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1117 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2979 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0426 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0691 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6011 | commas/sentence | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5096 | tokens/100 tokens | 3246 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ARABY

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 147 | sentences | 147 |  |
| `sentence.length.mean` | 15.8367 | tokens/sentence | 147 |  |
| `sentence.length.median` | 14 | tokens/sentence | 147 |  |
| `sentence.length.stdev` | 9.3627 | tokens | 147 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 10.0, "p75": 20.5, "p90": 27.4} | tokens | 147 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 38, "16-20": 30, "21-25": 19, "26-30": 12, "31-40": 4, "41+": 2, "6-10": 25} | sentences | 147 |  |
| `sentence.length.cv` | 0.5912 | ratio | 147 |  |
| `paragraph.count` | 37 | paragraphs | 37 |  |
| `paragraph.sentence_count.mean` | 3.973 | sentences/paragraph | 37 |  |
| `paragraph.word_count.mean` | 62.9189 | tokens/paragraph | 37 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3784 | ratio | 37 |  |
| `dialogue.character_ratio` | 0.0425 | ratio | 37 |  |
| `lexical.token_count` | 2328 | tokens | 2328 |  |
| `lexical.type_count` | 822 | types | 822 |  |
| `lexical.type_token_ratio` | 0.3531 | ratio | 2328 |  |
| `lexical.mattr` | 0.7802 | ratio | 2328 |  |
| `lexical.mtld` | 77.8671 | tokens/factor | 2328 |  |
| `lexical.hapax_ratio` | 0.241 | ratio | 2328 |  |
| `repetition.repeated_content_word_types` | 183 | types | 1093 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "go"}, {"count": 10, "word": "said"}, {"count": 10, "word": "street"}, {"count": 9, "word": "bazaar"}, {"count": 9, "word": "one"}, {"count": 8, "word": "came"}, {"count": 8, "word": "house"}, {"count": 8, "word": "stood"}, {"count": 7, "word": "asked"}, {"count": 7, "word": "dark"}, {"count": 6, "word": "heard"}, {"count": 6, "word": "like"}, {"count": 6, "word": "o"}, {"count": 6, "word": "two"}, {"count": 6, "word": "young"}, {"count": 5, "word": "aunt"}, {"count": 5, "word": "back"}, {"count": 5, "word": "hall"}, {"count": 5, "word": "left"}, {"count": 5, "word": "room"}] | word-count list | 1093 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 145 | ngram types | 2328 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the bazaar"}, {"count": 6, "n": 2, "ngram": "the street"}, {"count": 6, "n": 2, "ngram": "to go"}, {"count": 5, "n": 2, "ngram": "i heard"}, {"count": 5, "n": 2, "ngram": "my aunt"}, {"count": 5, "n": 2, "ngram": "my uncle"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "the dark"}, {"count": 4, "n": 3, "ngram": "one of the"}, {"count": 4, "n": 3, "ngram": "to go to"}] | ngram-count list | 2328 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0448 | ratio | 1093 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.5124 | score | 2328 |  |
| `readability.flesch_kincaid_grade` | 6.7712 | grade | 2328 |  |
| `readability.coleman_liau_index` | 6.6595 | grade | 2328 |  |
| `readability.automated_readability_index` | 6.1568 | grade | 2328 |  |
| `readability.smog_index` | 9.0189 | grade | 143 |  |
| `syntax.clause_marker_rate` | 7.8608 | markers/100 tokens | 2328 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4364 | markers/100 tokens | 2328 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0884 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3605 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0204 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0476 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5374 | commas/sentence | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7732 | tokens/100 tokens | 2328 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: EVELINE

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 133 | sentences | 133 |  |
| `sentence.length.mean` | 13.7368 | tokens/sentence | 133 |  |
| `sentence.length.median` | 11 | tokens/sentence | 133 |  |
| `sentence.length.stdev` | 9.8758 | tokens | 133 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 20.0, "p90": 28.0} | tokens | 133 |  |
| `sentence.length.histogram` | {"0-5": 28, "11-15": 22, "16-20": 15, "21-25": 11, "26-30": 12, "31-40": 5, "41+": 3, "6-10": 37} | sentences | 133 |  |
| `sentence.length.cv` | 0.7189 | ratio | 133 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 5.1154 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 70.2692 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3462 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.027 | ratio | 26 |  |
| `lexical.token_count` | 1827 | tokens | 1827 |  |
| `lexical.type_count` | 625 | types | 625 |  |
| `lexical.type_token_ratio` | 0.3421 | ratio | 1827 |  |
| `lexical.mattr` | 0.7568 | ratio | 1827 |  |
| `lexical.mtld` | 58.9957 | tokens/factor | 1827 |  |
| `lexical.hapax_ratio` | 0.2233 | ratio | 1827 |  |
| `repetition.repeated_content_word_types` | 148 | types | 824 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "father"}, {"count": 11, "word": "used"}, {"count": 10, "word": "home"}, {"count": 7, "word": "life"}, {"count": 6, "word": "frank"}, {"count": 6, "word": "go"}, {"count": 6, "word": "like"}, {"count": 5, "word": "always"}, {"count": 5, "word": "away"}, {"count": 5, "word": "come"}, {"count": 5, "word": "felt"}, {"count": 5, "word": "harry"}, {"count": 5, "word": "money"}, {"count": 5, "word": "mother"}, {"count": 5, "word": "mother's"}, {"count": 5, "word": "never"}, {"count": 5, "word": "now"}, {"count": 5, "word": "see"}, {"count": 4, "word": "avenue"}, {"count": 4, "word": "back"}] | word-count list | 824 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 137 | ngram types | 1827 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "her father"}, {"count": 10, "n": 2, "ngram": "used to"}, {"count": 6, "n": 2, "ngram": "to go"}, {"count": 4, "n": 3, "ngram": "to go away"}, {"count": 4, "n": 2, "ngram": "go away"}, {"count": 4, "n": 2, "ngram": "her home"}, {"count": 4, "n": 2, "ngram": "her mother"}, {"count": 4, "n": 2, "ngram": "her mother's"}, {"count": 4, "n": 2, "ngram": "she remembered"}, {"count": 4, "n": 2, "ngram": "the avenue"}] | ngram-count list | 1827 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0728 | ratio | 824 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.0115 | score | 1827 |  |
| `readability.flesch_kincaid_grade` | 5.7572 | grade | 1827 |  |
| `readability.coleman_liau_index` | 6.396 | grade | 1827 |  |
| `readability.automated_readability_index` | 5.105 | grade | 1827 |  |
| `readability.smog_index` | 8.7074 | grade | 129 |  |
| `syntax.clause_marker_rate` | 6.9513 | markers/100 tokens | 1827 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9009 | markers/100 tokens | 1827 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0677 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4135 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0376 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1053 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.4737 | commas/sentence | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0947 | tokens/100 tokens | 1827 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: AFTER THE RACE

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 141 | sentences | 141 |  |
| `sentence.length.mean` | 15.8652 | tokens/sentence | 141 |  |
| `sentence.length.median` | 14 | tokens/sentence | 141 |  |
| `sentence.length.stdev` | 10.9669 | tokens | 141 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 21.0, "p90": 30.0} | tokens | 141 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 39, "16-20": 18, "21-25": 12, "26-30": 11, "31-40": 10, "41+": 4, "6-10": 25} | sentences | 141 |  |
| `sentence.length.cv` | 0.6913 | ratio | 141 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 6.1304 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 97.2609 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2174 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.0112 | ratio | 23 |  |
| `lexical.token_count` | 2237 | tokens | 2237 |  |
| `lexical.type_count` | 857 | types | 857 |  |
| `lexical.type_token_ratio` | 0.3831 | ratio | 2237 |  |
| `lexical.mattr` | 0.7901 | ratio | 2237 |  |
| `lexical.mtld` | 75.7895 | tokens/factor | 2237 |  |
| `lexical.hapax_ratio` | 0.2763 | ratio | 2237 |  |
| `repetition.repeated_content_word_types` | 173 | types | 1152 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "jimmy"}, {"count": 13, "word": "men"}, {"count": 12, "word": "ségouin"}, {"count": 12, "word": "villona"}, {"count": 12, "word": "young"}, {"count": 11, "word": "car"}, {"count": 9, "word": "money"}, {"count": 8, "word": "good"}, {"count": 8, "word": "one"}, {"count": 7, "word": "farley"}, {"count": 7, "word": "father"}, {"count": 6, "word": "cars"}, {"count": 6, "word": "great"}, {"count": 6, "word": "made"}, {"count": 6, "word": "man"}, {"count": 6, "word": "party"}, {"count": 6, "word": "rivière"}, {"count": 5, "word": "cards"}, {"count": 5, "word": "french"}, {"count": 5, "word": "game"}] | word-count list | 1152 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 134 | ngram types | 2237 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "young men"}, {"count": 7, "n": 2, "ngram": "his father"}, {"count": 6, "n": 2, "ngram": "the car"}, {"count": 5, "n": 2, "ngram": "the french"}, {"count": 4, "n": 3, "ngram": "good humour because"}, {"count": 4, "n": 3, "ngram": "in good humour"}, {"count": 4, "n": 2, "ngram": "and rivière"}, {"count": 4, "n": 2, "ngram": "good humour"}, {"count": 4, "n": 2, "ngram": "humour because"}, {"count": 4, "n": 2, "ngram": "in good"}] | ngram-count list | 2237 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0642 | ratio | 1152 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.8136 | score | 2237 |  |
| `readability.flesch_kincaid_grade` | 8.0264 | grade | 2237 |  |
| `readability.coleman_liau_index` | 8.6935 | grade | 2237 |  |
| `readability.automated_readability_index` | 7.8556 | grade | 2237 |  |
| `readability.smog_index` | 10.8435 | grade | 136 |  |
| `syntax.clause_marker_rate` | 7.1971 | markers/100 tokens | 2237 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.4586 | markers/100 tokens | 2237 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1206 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.305 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0071 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1135 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6809 | commas/sentence | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8328 | tokens/100 tokens | 2237 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TWO GALLANTS

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 298 | sentences | 298 |  |
| `sentence.length.mean` | 13.0973 | tokens/sentence | 298 |  |
| `sentence.length.median` | 11 | tokens/sentence | 298 |  |
| `sentence.length.stdev` | 8.0885 | tokens | 298 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 18.0, "p90": 24.0} | tokens | 298 |  |
| `sentence.length.histogram` | {"0-5": 53, "11-15": 64, "16-20": 42, "21-25": 30, "26-30": 6, "31-40": 17, "41+": 0, "6-10": 86} | sentences | 298 |  |
| `sentence.length.cv` | 0.6176 | ratio | 298 |  |
| `paragraph.count` | 92 | paragraphs | 92 |  |
| `paragraph.sentence_count.mean` | 3.2391 | sentences/paragraph | 92 |  |
| `paragraph.word_count.mean` | 42.4239 | tokens/paragraph | 92 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5435 | ratio | 92 |  |
| `dialogue.character_ratio` | 0.1573 | ratio | 92 |  |
| `lexical.token_count` | 3903 | tokens | 3903 |  |
| `lexical.type_count` | 1142 | types | 1142 |  |
| `lexical.type_token_ratio` | 0.2926 | ratio | 3903 |  |
| `lexical.mattr` | 0.7917 | ratio | 3903 |  |
| `lexical.mtld` | 83.6479 | tokens/factor | 3903 |  |
| `lexical.hapax_ratio` | 0.1886 | ratio | 3903 |  |
| `repetition.repeated_content_word_types` | 312 | types | 1934 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 46, "word": "corley"}, {"count": 45, "word": "said"}, {"count": 29, "word": "lenehan"}, {"count": 26, "word": "street"}, {"count": 18, "word": "one"}, {"count": 14, "word": "young"}, {"count": 13, "word": "face"}, {"count": 12, "word": "know"}, {"count": 12, "word": "walked"}, {"count": 11, "word": "along"}, {"count": 11, "word": "eyes"}, {"count": 11, "word": "turned"}, {"count": 11, "word": "two"}, {"count": 11, "word": "went"}, {"count": 10, "word": "head"}, {"count": 10, "word": "right"}, {"count": 9, "word": "corner"}, {"count": 9, "word": "little"}, {"count": 9, "word": "time"}, {"count": 9, "word": "towards"}] | word-count list | 1934 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 365 | ngram types | 3903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 17, "n": 2, "ngram": "he said"}, {"count": 10, "n": 2, "ngram": "said corley"}, {"count": 9, "n": 2, "ngram": "said lenehan"}, {"count": 9, "n": 2, "ngram": "the young"}, {"count": 7, "n": 2, "ngram": "all right"}, {"count": 7, "n": 2, "ngram": "corner of"}, {"count": 7, "n": 2, "ngram": "his head"}, {"count": 7, "n": 2, "ngram": "the road"}, {"count": 7, "n": 2, "ngram": "you know"}, {"count": 6, "n": 2, "ngram": "a bit"}] | ngram-count list | 3903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0672 | ratio | 1934 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.9103 | score | 3903 |  |
| `readability.flesch_kincaid_grade` | 5.713 | grade | 3903 |  |
| `readability.coleman_liau_index` | 6.7077 | grade | 3903 |  |
| `readability.automated_readability_index` | 5.0562 | grade | 3903 |  |
| `readability.smog_index` | 8.9772 | grade | 292 |  |
| `syntax.clause_marker_rate` | 7.5327 | markers/100 tokens | 3903 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0489 | markers/100 tokens | 3903 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.057 | ratio | 298 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3121 | ratio | 298 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0705 | ratio | 298 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0403 | ratio | 298 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5503 | commas/sentence | 298 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7166 | tokens/100 tokens | 3903 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE BOARDING HOUSE

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 166 | sentences | 166 |  |
| `sentence.length.mean` | 16.7831 | tokens/sentence | 166 |  |
| `sentence.length.median` | 16 | tokens/sentence | 166 |  |
| `sentence.length.stdev` | 10.7429 | tokens | 166 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 9.0, "p75": 22.0, "p90": 30.5} | tokens | 166 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 26, "16-20": 34, "21-25": 23, "26-30": 11, "31-40": 12, "41+": 5, "6-10": 38} | sentences | 166 |  |
| `sentence.length.cv` | 0.6401 | ratio | 166 |  |
| `paragraph.count` | 31 | paragraphs | 31 |  |
| `paragraph.sentence_count.mean` | 5.3548 | sentences/paragraph | 31 |  |
| `paragraph.word_count.mean` | 89.871 | tokens/paragraph | 31 |  |
| `paragraph.dialogue_tagged_ratio` | 0.129 | ratio | 31 |  |
| `dialogue.character_ratio` | 0.0147 | ratio | 31 |  |
| `lexical.token_count` | 2786 | tokens | 2786 |  |
| `lexical.type_count` | 927 | types | 927 |  |
| `lexical.type_token_ratio` | 0.3327 | ratio | 2786 |  |
| `lexical.mattr` | 0.7827 | ratio | 2786 |  |
| `lexical.mtld` | 72.6214 | tokens/factor | 2786 |  |
| `lexical.hapax_ratio` | 0.2251 | ratio | 2786 |  |
| `repetition.repeated_content_word_types` | 221 | types | 1301 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "polly"}, {"count": 13, "word": "made"}, {"count": 13, "word": "mooney"}, {"count": 12, "word": "little"}, {"count": 11, "word": "mrs"}, {"count": 11, "word": "young"}, {"count": 10, "word": "house"}, {"count": 9, "word": "man"}, {"count": 9, "word": "mr"}, {"count": 9, "word": "one"}, {"count": 8, "word": "night"}, {"count": 7, "word": "knew"}, {"count": 7, "word": "men"}, {"count": 6, "word": "affair"}, {"count": 6, "word": "bed"}, {"count": 6, "word": "daughter"}, {"count": 6, "word": "eyes"}, {"count": 6, "word": "sure"}, {"count": 6, "word": "went"}, {"count": 5, "word": "away"}] | word-count list | 1301 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 215 | ngram types | 2786 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mrs mooney"}, {"count": 7, "n": 2, "ngram": "a little"}, {"count": 7, "n": 2, "ngram": "young men"}, {"count": 5, "n": 2, "ngram": "began to"}, {"count": 5, "n": 2, "ngram": "the affair"}, {"count": 5, "n": 2, "ngram": "the bed"}, {"count": 5, "n": 2, "ngram": "the young"}, {"count": 4, "n": 3, "ngram": "of the affair"}, {"count": 4, "n": 3, "ngram": "the young men"}, {"count": 4, "n": 2, "ngram": "boarding house"}] | ngram-count list | 2786 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0546 | ratio | 1301 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.2595 | score | 2786 |  |
| `readability.flesch_kincaid_grade` | 7.3134 | grade | 2786 |  |
| `readability.coleman_liau_index` | 7.3538 | grade | 2786 |  |
| `readability.automated_readability_index` | 7.0941 | grade | 2786 |  |
| `readability.smog_index` | 9.8616 | grade | 162 |  |
| `syntax.clause_marker_rate` | 9.1529 | markers/100 tokens | 2786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4099 | markers/100 tokens | 2786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1024 | ratio | 166 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3133 | ratio | 166 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0422 | ratio | 166 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0542 | ratio | 166 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5301 | commas/sentence | 166 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5434 | tokens/100 tokens | 2786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A LITTLE CLOUD

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 405 | sentences | 405 |  |
| `sentence.length.mean` | 12.1556 | tokens/sentence | 405 |  |
| `sentence.length.median` | 10 | tokens/sentence | 405 |  |
| `sentence.length.stdev` | 9.1906 | tokens | 405 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 16.0, "p90": 23.0} | tokens | 405 |  |
| `sentence.length.histogram` | {"0-5": 100, "11-15": 92, "16-20": 54, "21-25": 28, "26-30": 11, "31-40": 7, "41+": 9, "6-10": 104} | sentences | 405 |  |
| `sentence.length.cv` | 0.7561 | ratio | 405 |  |
| `paragraph.count` | 129 | paragraphs | 129 |  |
| `paragraph.sentence_count.mean` | 3.1395 | sentences/paragraph | 129 |  |
| `paragraph.word_count.mean` | 38.1628 | tokens/paragraph | 129 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5581 | ratio | 129 |  |
| `dialogue.character_ratio` | 0.2653 | ratio | 129 |  |
| `lexical.token_count` | 4923 | tokens | 4923 |  |
| `lexical.type_count` | 1383 | types | 1383 |  |
| `lexical.type_token_ratio` | 0.2809 | ratio | 4923 |  |
| `lexical.mattr` | 0.81 | ratio | 4923 |  |
| `lexical.mtld` | 87.1933 | tokens/factor | 4923 |  |
| `lexical.hapax_ratio` | 0.1792 | ratio | 4923 |  |
| `repetition.repeated_content_word_types` | 385 | types | 2436 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 56, "word": "little"}, {"count": 54, "word": "said"}, {"count": 48, "word": "gallaher"}, {"count": 41, "word": "chandler"}, {"count": 38, "word": "ignatius"}, {"count": 18, "word": "old"}, {"count": 17, "word": "one"}, {"count": 16, "word": "life"}, {"count": 15, "word": "like"}, {"count": 14, "word": "began"}, {"count": 13, "word": "child"}, {"count": 13, "word": "friend"}, {"count": 12, "word": "london"}, {"count": 11, "word": "know"}, {"count": 11, "word": "something"}, {"count": 10, "word": "back"}, {"count": 10, "word": "go"}, {"count": 10, "word": "head"}, {"count": 10, "word": "say"}, {"count": 9, "word": "eyes"}] | word-count list | 2436 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 399 | ngram types | 4923 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 38, "n": 2, "ngram": "little chandler"}, {"count": 36, "n": 2, "ngram": "ignatius gallaher"}, {"count": 16, "n": 3, "ngram": "said ignatius gallaher"}, {"count": 16, "n": 2, "ngram": "said ignatius"}, {"count": 15, "n": 2, "ngram": "he said"}, {"count": 14, "n": 2, "ngram": "began to"}, {"count": 12, "n": 3, "ngram": "said little chandler"}, {"count": 12, "n": 2, "ngram": "said little"}, {"count": 11, "n": 2, "ngram": "a little"}, {"count": 10, "n": 2, "ngram": "the child"}] | ngram-count list | 4923 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0698 | ratio | 2436 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.3749 | score | 4923 |  |
| `readability.flesch_kincaid_grade` | 5.7345 | grade | 4923 |  |
| `readability.coleman_liau_index` | 6.9385 | grade | 4923 |  |
| `readability.automated_readability_index` | 4.9625 | grade | 4923 |  |
| `readability.smog_index` | 9.1755 | grade | 391 |  |
| `syntax.clause_marker_rate` | 8.6939 | markers/100 tokens | 4923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0875 | markers/100 tokens | 4923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.037 | ratio | 405 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3111 | ratio | 405 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1309 | ratio | 405 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0617 | ratio | 405 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6247 | commas/sentence | 405 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4828 | tokens/100 tokens | 4923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: COUNTERPARTS

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 283 | sentences | 283 |  |
| `sentence.length.mean` | 14.4594 | tokens/sentence | 283 |  |
| `sentence.length.median` | 13 | tokens/sentence | 283 |  |
| `sentence.length.stdev` | 9.5129 | tokens | 283 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 7.0, "p75": 20.0, "p90": 26.0} | tokens | 283 |  |
| `sentence.length.histogram` | {"0-5": 53, "11-15": 61, "16-20": 51, "21-25": 30, "26-30": 20, "31-40": 8, "41+": 5, "6-10": 55} | sentences | 283 |  |
| `sentence.length.cv` | 0.6579 | ratio | 283 |  |
| `paragraph.count` | 80 | paragraphs | 80 |  |
| `paragraph.sentence_count.mean` | 3.5375 | sentences/paragraph | 80 |  |
| `paragraph.word_count.mean` | 51.15 | tokens/paragraph | 80 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5375 | ratio | 80 |  |
| `dialogue.character_ratio` | 0.1466 | ratio | 80 |  |
| `lexical.token_count` | 4092 | tokens | 4092 |  |
| `lexical.type_count` | 1104 | types | 1104 |  |
| `lexical.type_token_ratio` | 0.2698 | ratio | 4092 |  |
| `lexical.mattr` | 0.7856 | ratio | 4092 |  |
| `lexical.mtld` | 76.4562 | tokens/factor | 4092 |  |
| `lexical.hapax_ratio` | 0.1593 | ratio | 4092 |  |
| `repetition.repeated_content_word_types` | 357 | types | 1983 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 33, "word": "man"}, {"count": 33, "word": "mr"}, {"count": 26, "word": "alleyne"}, {"count": 26, "word": "said"}, {"count": 19, "word": "farrington"}, {"count": 19, "word": "little"}, {"count": 15, "word": "office"}, {"count": 14, "word": "stood"}, {"count": 12, "word": "round"}, {"count": 11, "word": "head"}, {"count": 11, "word": "two"}, {"count": 11, "word": "weathers"}, {"count": 10, "word": "began"}, {"count": 10, "word": "time"}, {"count": 9, "word": "back"}, {"count": 9, "word": "came"}, {"count": 9, "word": "clerk"}, {"count": 9, "word": "face"}, {"count": 9, "word": "miss"}, {"count": 9, "word": "went"}] | word-count list | 1983 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 437 | ngram types | 4092 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 26, "n": 2, "ngram": "the man"}, {"count": 25, "n": 2, "ngram": "mr alleyne"}, {"count": 11, "n": 2, "ngram": "the office"}, {"count": 8, "n": 3, "ngram": "the chief clerk"}, {"count": 8, "n": 2, "ngram": "chief clerk"}, {"count": 8, "n": 2, "ngram": "the chief"}, {"count": 7, "n": 2, "ngram": "a little"}, {"count": 7, "n": 2, "ngram": "the little"}, {"count": 7, "n": 2, "ngram": "the table"}, {"count": 6, "n": 2, "ngram": "began to"}] | ngram-count list | 4092 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0751 | ratio | 1983 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.6297 | score | 4092 |  |
| `readability.flesch_kincaid_grade` | 6.5322 | grade | 4092 |  |
| `readability.coleman_liau_index` | 7.0359 | grade | 4092 |  |
| `readability.automated_readability_index` | 6.0951 | grade | 4092 |  |
| `readability.smog_index` | 9.2563 | grade | 266 |  |
| `syntax.clause_marker_rate` | 8.6266 | markers/100 tokens | 4092 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5435 | markers/100 tokens | 4092 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0565 | ratio | 283 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3463 | ratio | 283 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0919 | ratio | 283 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1131 | ratio | 283 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5618 | commas/sentence | 283 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.173 | tokens/100 tokens | 4092 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CLAY

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 116 | sentences | 116 |  |
| `sentence.length.mean` | 22.7155 | tokens/sentence | 116 |  |
| `sentence.length.median` | 21 | tokens/sentence | 116 |  |
| `sentence.length.stdev` | 12.9087 | tokens | 116 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 14.0, "p75": 29.0, "p90": 34.0} | tokens | 116 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 17, "16-20": 20, "21-25": 19, "26-30": 22, "31-40": 13, "41+": 8, "6-10": 13} | sentences | 116 |  |
| `sentence.length.cv` | 0.5683 | ratio | 116 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 4.8333 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 109.7917 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1667 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0166 | ratio | 24 |  |
| `lexical.token_count` | 2635 | tokens | 2635 |  |
| `lexical.type_count` | 720 | types | 720 |  |
| `lexical.type_token_ratio` | 0.2732 | ratio | 2635 |  |
| `lexical.mattr` | 0.7741 | ratio | 2635 |  |
| `lexical.mtld` | 67.6904 | tokens/factor | 2635 |  |
| `lexical.hapax_ratio` | 0.159 | ratio | 2635 |  |
| `repetition.repeated_content_word_types` | 221 | types | 1186 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 40, "word": "maria"}, {"count": 28, "word": "said"}, {"count": 20, "word": "joe"}, {"count": 12, "word": "nice"}, {"count": 11, "word": "children"}, {"count": 11, "word": "donnelly"}, {"count": 11, "word": "mrs"}, {"count": 10, "word": "one"}, {"count": 9, "word": "got"}, {"count": 9, "word": "little"}, {"count": 9, "word": "thought"}, {"count": 8, "word": "made"}, {"count": 7, "word": "long"}, {"count": 7, "word": "much"}, {"count": 7, "word": "nearly"}, {"count": 7, "word": "two"}, {"count": 7, "word": "went"}, {"count": 7, "word": "young"}, {"count": 6, "word": "alphy"}, {"count": 6, "word": "always"}] | word-count list | 1186 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 265 | ngram types | 2635 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "mrs donnelly"}, {"count": 11, "n": 2, "ngram": "the children"}, {"count": 6, "n": 3, "ngram": "mrs donnelly said"}, {"count": 6, "n": 3, "ngram": "the tip of"}, {"count": 6, "n": 3, "ngram": "tip of her"}, {"count": 6, "n": 2, "ngram": "and joe"}, {"count": 6, "n": 2, "ngram": "donnelly said"}, {"count": 6, "n": 2, "ngram": "the tip"}, {"count": 6, "n": 2, "ngram": "tip of"}, {"count": 5, "n": 3, "ngram": "one of the"}] | ngram-count list | 2635 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.086 | ratio | 1186 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.3003 | score | 2635 |  |
| `readability.flesch_kincaid_grade` | 9.1259 | grade | 2635 |  |
| `readability.coleman_liau_index` | 6.8503 | grade | 2635 |  |
| `readability.automated_readability_index` | 9.6804 | grade | 2635 |  |
| `readability.smog_index` | 9.2674 | grade | 110 |  |
| `syntax.clause_marker_rate` | 11.537 | markers/100 tokens | 2635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7192 | markers/100 tokens | 2635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0345 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3017 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0603 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5862 | commas/sentence | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1006 | tokens/100 tokens | 2635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A PAINFUL CASE

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 114 | sentences | 114 |  |
| `sentence.length.mean` | 18.5965 | tokens/sentence | 114 |  |
| `sentence.length.median` | 16 | tokens/sentence | 114 |  |
| `sentence.length.stdev` | 10.0749 | tokens | 114 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 11.0, "p75": 24.0, "p90": 33.0} | tokens | 114 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 28, "16-20": 15, "21-25": 16, "26-30": 8, "31-40": 16, "41+": 3, "6-10": 23} | sentences | 114 |  |
| `sentence.length.cv` | 0.5418 | ratio | 114 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 7.125 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 132.5 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0625 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0086 | ratio | 16 |  |
| `lexical.token_count` | 2120 | tokens | 2120 |  |
| `lexical.type_count` | 862 | types | 862 |  |
| `lexical.type_token_ratio` | 0.4066 | ratio | 2120 |  |
| `lexical.mattr` | 0.8 | ratio | 2120 |  |
| `lexical.mtld` | 90.9167 | tokens/factor | 2120 |  |
| `lexical.hapax_ratio` | 0.3024 | ratio | 2120 |  |
| `repetition.repeated_content_word_types` | 149 | types | 1045 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "little"}, {"count": 8, "word": "life"}, {"count": 8, "word": "one"}, {"count": 6, "word": "dublin"}, {"count": 6, "word": "duffy"}, {"count": 6, "word": "evening"}, {"count": 6, "word": "every"}, {"count": 6, "word": "house"}, {"count": 6, "word": "mr"}, {"count": 6, "word": "read"}, {"count": 6, "word": "time"}, {"count": 5, "word": "desk"}, {"count": 5, "word": "gave"}, {"count": 5, "word": "music"}, {"count": 5, "word": "paragraph"}, {"count": 5, "word": "room"}, {"count": 5, "word": "said"}, {"count": 5, "word": "went"}, {"count": 4, "word": "came"}, {"count": 4, "word": "city"}] | word-count list | 1045 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 107 | ngram types | 2120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "mr duffy"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "he went"}, {"count": 4, "n": 2, "ngram": "read the"}, {"count": 4, "n": 2, "ngram": "the city"}, {"count": 4, "n": 2, "ngram": "the paragraph"}, {"count": 3, "n": 3, "ngram": "and read the"}, {"count": 3, "n": 3, "ngram": "read the paragraph"}, {"count": 3, "n": 2, "ngram": "and read"}, {"count": 3, "n": 2, "ngram": "end of"}] | ngram-count list | 2120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0507 | ratio | 1045 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.531 | score | 2120 |  |
| `readability.flesch_kincaid_grade` | 9.3378 | grade | 2120 |  |
| `readability.coleman_liau_index` | 9.2209 | grade | 2120 |  |
| `readability.automated_readability_index` | 9.2566 | grade | 2120 |  |
| `readability.smog_index` | 11.6263 | grade | 113 |  |
| `syntax.clause_marker_rate` | 7.6887 | markers/100 tokens | 2120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1132 | markers/100 tokens | 2120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0877 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3246 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0175 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0088 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0377 | tokens/100 tokens | 2120 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DEATH OF A LADY AT SYDNEY PARADE

Section ID: `s014`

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

### Section: A PAINFUL CASE

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 97 | sentences | 97 |  |
| `sentence.length.mean` | 15.3814 | tokens/sentence | 97 |  |
| `sentence.length.median` | 13 | tokens/sentence | 97 |  |
| `sentence.length.stdev` | 9.0673 | tokens | 97 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 20.0, "p90": 27.0} | tokens | 97 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 21, "16-20": 21, "21-25": 7, "26-30": 11, "31-40": 4, "41+": 1, "6-10": 18} | sentences | 97 |  |
| `sentence.length.cv` | 0.5895 | ratio | 97 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 5.1053 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 78.5263 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.0039 | ratio | 19 |  |
| `lexical.token_count` | 1492 | tokens | 1492 |  |
| `lexical.type_count` | 588 | types | 588 |  |
| `lexical.type_token_ratio` | 0.3941 | ratio | 1492 |  |
| `lexical.mattr` | 0.7738 | ratio | 1492 |  |
| `lexical.mtld` | 73.3996 | tokens/factor | 1492 |  |
| `lexical.hapax_ratio` | 0.2681 | ratio | 1492 |  |
| `repetition.repeated_content_word_types` | 131 | types | 727 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "night"}, {"count": 7, "word": "death"}, {"count": 6, "word": "deceased"}, {"count": 6, "word": "life"}, {"count": 5, "word": "dublin"}, {"count": 5, "word": "engine"}, {"count": 5, "word": "now"}, {"count": 5, "word": "railway"}, {"count": 5, "word": "train"}, {"count": 5, "word": "years"}, {"count": 4, "word": "along"}, {"count": 4, "word": "began"}, {"count": 4, "word": "blame"}, {"count": 4, "word": "company"}, {"count": 4, "word": "memory"}, {"count": 4, "word": "mr"}, {"count": 4, "word": "river"}, {"count": 4, "word": "saw"}, {"count": 4, "word": "seemed"}, {"count": 4, "word": "sinico"}] | word-count list | 727 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 125 | ngram types | 1492 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the deceased"}, {"count": 5, "n": 2, "ngram": "the engine"}, {"count": 4, "n": 3, "ngram": "of the engine"}, {"count": 4, "n": 2, "ngram": "began to"}, {"count": 4, "n": 2, "ngram": "seemed to"}, {"count": 4, "n": 2, "ngram": "stated that"}, {"count": 4, "n": 2, "ngram": "the railway"}, {"count": 3, "n": 3, "ngram": "that the deceased"}, {"count": 3, "n": 3, "ngram": "the railway company"}, {"count": 3, "n": 2, "ngram": "he felt"}] | ngram-count list | 1492 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0481 | ratio | 727 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.4736 | score | 1492 |  |
| `readability.flesch_kincaid_grade` | 7.6103 | grade | 1492 |  |
| `readability.coleman_liau_index` | 7.8925 | grade | 1492 |  |
| `readability.automated_readability_index` | 6.9105 | grade | 1492 |  |
| `readability.smog_index` | 10.5891 | grade | 95 |  |
| `syntax.clause_marker_rate` | 6.9035 | markers/100 tokens | 1492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2172 | markers/100 tokens | 1492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0619 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4021 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0515 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0412 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5773 | commas/sentence | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3405 | tokens/100 tokens | 1492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: IVY DAY IN THE COMMITTEE ROOM

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 15 | sentences | 15 |  |
| `sentence.length.mean` | 15.7333 | tokens/sentence | 15 |  |
| `sentence.length.median` | 14 | tokens/sentence | 15 |  |
| `sentence.length.stdev` | 9.5949 | tokens | 15 |  |
| `sentence.length.percentiles` | {"p10": 5.8, "p25": 9.0, "p75": 20.0, "p90": 30.6} | tokens | 15 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 3, "16-20": 2, "21-25": 2, "26-30": 0, "31-40": 2, "41+": 0, "6-10": 4} | sentences | 15 |  |
| `sentence.length.cv` | 0.6098 | ratio | 15 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 1.6667 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 26.2222 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5556 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.1073 | ratio | 9 |  |
| `lexical.token_count` | 236 | tokens | 236 |  |
| `lexical.type_count` | 140 | types | 140 |  |
| `lexical.type_token_ratio` | 0.5932 | ratio | 236 |  |
| `lexical.mattr` | 0.8018 | ratio | 236 |  |
| `lexical.mtld` | 93.7015 | tokens/factor | 236 |  |
| `lexical.hapax_ratio` | 0.4449 | ratio | 236 |  |
| `repetition.repeated_content_word_types` | 20 | types | 128 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "mr"}, {"count": 4, "word": "face"}, {"count": 4, "word": "o'connor"}, {"count": 3, "word": "old"}, {"count": 3, "word": "said"}, {"count": 2, "word": "began"}, {"count": 2, "word": "cardboard"}, {"count": 2, "word": "cards"}, {"count": 2, "word": "cigarette"}, {"count": 2, "word": "cinders"}, {"count": 2, "word": "dome"}, {"count": 2, "word": "fire"}, {"count": 2, "word": "man"}, {"count": 2, "word": "meditatively"}, {"count": 2, "word": "moist"}, {"count": 2, "word": "mouth"}, {"count": 2, "word": "piece"}, {"count": 2, "word": "say"}, {"count": 2, "word": "tobacco"}, {"count": 2, "word": "wall"}] | word-count list | 128 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 236 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "mr o'connor"}, {"count": 2, "n": 3, "ngram": "piece of cardboard"}, {"count": 2, "n": 2, "ngram": "began to"}, {"count": 2, "n": 2, "ngram": "cigarette into"}, {"count": 2, "n": 2, "ngram": "his face"}, {"count": 2, "n": 2, "ngram": "of cardboard"}, {"count": 2, "n": 2, "ngram": "piece of"}, {"count": 2, "n": 2, "ngram": "the cinders"}, {"count": 2, "n": 2, "ngram": "the fire"}, {"count": 2, "n": 2, "ngram": "the moist"}] | ngram-count list | 236 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0938 | ratio | 128 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.6928 | score | 236 |  |
| `readability.flesch_kincaid_grade` | 8.2843 | grade | 236 |  |
| `readability.coleman_liau_index` | 8.1068 | grade | 236 |  |
| `readability.automated_readability_index` | 7.5549 | grade | 236 |  |
| `readability.smog_index` | 11.0626 | grade | 14 | SMOG is unreliable with fewer than 30 sentences (found 14) |
| `syntax.clause_marker_rate` | 8.8983 | markers/100 tokens | 236 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3898 | markers/100 tokens | 236 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8 | commas/sentence | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.9661 | tokens/100 tokens | 236 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MUNICIPAL ELECTIONS

Section ID: `s017`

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

### Section: ROYAL EXCHANGE WARD

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 455 | sentences | 455 |  |
| `sentence.length.mean` | 10.9516 | tokens/sentence | 455 |  |
| `sentence.length.median` | 9 | tokens/sentence | 455 |  |
| `sentence.length.stdev` | 7.0892 | tokens | 455 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 14.0, "p90": 20.0} | tokens | 455 |  |
| `sentence.length.histogram` | {"0-5": 99, "11-15": 94, "16-20": 56, "21-25": 30, "26-30": 7, "31-40": 4, "41+": 2, "6-10": 163} | sentences | 455 |  |
| `sentence.length.cv` | 0.6473 | ratio | 455 |  |
| `paragraph.count` | 222 | paragraphs | 222 |  |
| `paragraph.sentence_count.mean` | 2.0495 | sentences/paragraph | 222 |  |
| `paragraph.word_count.mean` | 22.4459 | tokens/paragraph | 222 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7297 | ratio | 222 |  |
| `dialogue.character_ratio` | 0.5463 | ratio | 222 |  |
| `lexical.token_count` | 4983 | tokens | 4983 |  |
| `lexical.type_count` | 1191 | types | 1191 |  |
| `lexical.type_token_ratio` | 0.239 | ratio | 4983 |  |
| `lexical.mattr` | 0.801 | ratio | 4983 |  |
| `lexical.mtld` | 82.4363 | tokens/factor | 4983 |  |
| `lexical.hapax_ratio` | 0.1425 | ratio | 4983 |  |
| `repetition.repeated_content_word_types` | 361 | types | 2572 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 136, "word": "mr"}, {"count": 125, "word": "said"}, {"count": 63, "word": "man"}, {"count": 53, "word": "henchy"}, {"count": 48, "word": "old"}, {"count": 41, "word": "o'connor"}, {"count": 26, "word": "now"}, {"count": 24, "word": "hynes"}, {"count": 21, "word": "fire"}, {"count": 20, "word": "little"}, {"count": 16, "word": "asked"}, {"count": 16, "word": "o"}, {"count": 15, "word": "bottle"}, {"count": 15, "word": "think"}, {"count": 14, "word": "crofton"}, {"count": 14, "word": "one"}, {"count": 13, "word": "boy"}, {"count": 13, "word": "know"}, {"count": 13, "word": "table"}, {"count": 12, "word": "god"}] | word-count list | 2572 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 479 | ngram types | 4983 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 75, "n": 2, "ngram": "said mr"}, {"count": 53, "n": 2, "ngram": "mr henchy"}, {"count": 41, "n": 2, "ngram": "mr o'connor"}, {"count": 37, "n": 3, "ngram": "said mr henchy"}, {"count": 37, "n": 2, "ngram": "the old"}, {"count": 35, "n": 2, "ngram": "old man"}, {"count": 34, "n": 3, "ngram": "the old man"}, {"count": 26, "n": 3, "ngram": "said mr o'connor"}, {"count": 21, "n": 2, "ngram": "said the"}, {"count": 20, "n": 2, "ngram": "mr hynes"}] | ngram-count list | 4983 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1376 | ratio | 2572 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 84.7074 | score | 4981 |  |
| `readability.flesch_kincaid_grade` | 4.2567 | grade | 4981 |  |
| `readability.coleman_liau_index` | 4.8881 | grade | 4981 |  |
| `readability.automated_readability_index` | 2.8962 | grade | 4981 |  |
| `readability.smog_index` | 7.8541 | grade | 440 |  |
| `syntax.clause_marker_rate` | 7.064 | markers/100 tokens | 4983 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8296 | markers/100 tokens | 4983 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0176 | ratio | 455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3033 | ratio | 455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2022 | ratio | 455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1077 | ratio | 455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8308 | commas/sentence | 455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7626 | tokens/100 tokens | 4983 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: A MOTHER

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 297 | sentences | 297 |  |
| `sentence.length.mean` | 15.1886 | tokens/sentence | 297 |  |
| `sentence.length.median` | 13 | tokens/sentence | 297 |  |
| `sentence.length.stdev` | 9.531 | tokens | 297 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 20.0, "p90": 27.4} | tokens | 297 |  |
| `sentence.length.histogram` | {"0-5": 36, "11-15": 61, "16-20": 54, "21-25": 27, "26-30": 17, "31-40": 17, "41+": 7, "6-10": 78} | sentences | 297 |  |
| `sentence.length.cv` | 0.6275 | ratio | 297 |  |
| `paragraph.count` | 84 | paragraphs | 84 |  |
| `paragraph.sentence_count.mean` | 3.5357 | sentences/paragraph | 84 |  |
| `paragraph.word_count.mean` | 53.7024 | tokens/paragraph | 84 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4643 | ratio | 84 |  |
| `dialogue.character_ratio` | 0.0833 | ratio | 84 |  |
| `lexical.token_count` | 4511 | tokens | 4511 |  |
| `lexical.type_count` | 1185 | types | 1185 |  |
| `lexical.type_token_ratio` | 0.2627 | ratio | 4511 |  |
| `lexical.mattr` | 0.7988 | ratio | 4511 |  |
| `lexical.mtld` | 85.3219 | tokens/factor | 4511 |  |
| `lexical.hapax_ratio` | 0.1698 | ratio | 4511 |  |
| `repetition.repeated_content_word_types` | 329 | types | 2265 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 76, "word": "mr"}, {"count": 50, "word": "kearney"}, {"count": 49, "word": "mrs"}, {"count": 49, "word": "said"}, {"count": 37, "word": "holohan"}, {"count": 18, "word": "miss"}, {"count": 18, "word": "went"}, {"count": 16, "word": "daughter"}, {"count": 15, "word": "first"}, {"count": 15, "word": "fitzpatrick"}, {"count": 14, "word": "concert"}, {"count": 14, "word": "one"}, {"count": 13, "word": "hall"}, {"count": 12, "word": "came"}, {"count": 12, "word": "kathleen"}, {"count": 12, "word": "little"}, {"count": 11, "word": "four"}, {"count": 11, "word": "friends"}, {"count": 11, "word": "healy"}, {"count": 11, "word": "man"}] | word-count list | 2265 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 480 | ngram types | 4511 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 44, "n": 2, "ngram": "mrs kearney"}, {"count": 35, "n": 2, "ngram": "mr holohan"}, {"count": 15, "n": 2, "ngram": "mr fitzpatrick"}, {"count": 13, "n": 2, "ngram": "the first"}, {"count": 11, "n": 2, "ngram": "her daughter"}, {"count": 11, "n": 2, "ngram": "miss healy"}, {"count": 11, "n": 2, "ngram": "said that"}, {"count": 10, "n": 2, "ngram": "said mr"}, {"count": 10, "n": 2, "ngram": "the hall"}, {"count": 10, "n": 2, "ngram": "the room"}] | ngram-count list | 4511 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0812 | ratio | 2265 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.1452 | score | 4511 |  |
| `readability.flesch_kincaid_grade` | 7.6031 | grade | 4511 |  |
| `readability.coleman_liau_index` | 8.2589 | grade | 4511 |  |
| `readability.automated_readability_index` | 7.3453 | grade | 4511 |  |
| `readability.smog_index` | 10.6343 | grade | 281 |  |
| `syntax.clause_marker_rate` | 9.0889 | markers/100 tokens | 4511 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8129 | markers/100 tokens | 4511 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0909 | ratio | 297 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2424 | ratio | 297 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0337 | ratio | 297 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0337 | ratio | 297 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6498 | commas/sentence | 297 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6626 | tokens/100 tokens | 4511 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: GRACE

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 636 | sentences | 636 |  |
| `sentence.length.mean` | 11.8066 | tokens/sentence | 636 |  |
| `sentence.length.median` | 9 | tokens/sentence | 636 |  |
| `sentence.length.stdev` | 9.5538 | tokens | 636 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 15.0, "p90": 23.0} | tokens | 636 |  |
| `sentence.length.histogram` | {"0-5": 157, "11-15": 121, "16-20": 67, "21-25": 40, "26-30": 22, "31-40": 14, "41+": 11, "6-10": 204} | sentences | 636 |  |
| `sentence.length.cv` | 0.8092 | ratio | 636 |  |
| `paragraph.count` | 306 | paragraphs | 306 |  |
| `paragraph.sentence_count.mean` | 2.0784 | sentences/paragraph | 306 |  |
| `paragraph.word_count.mean` | 24.5392 | tokens/paragraph | 306 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6797 | ratio | 306 |  |
| `dialogue.character_ratio` | 0.3261 | ratio | 306 |  |
| `lexical.token_count` | 7509 | tokens | 7509 |  |
| `lexical.type_count` | 1796 | types | 1796 |  |
| `lexical.type_token_ratio` | 0.2392 | ratio | 7509 |  |
| `lexical.mattr` | 0.7826 | ratio | 7509 |  |
| `lexical.mtld` | 71.6904 | tokens/factor | 7509 |  |
| `lexical.hapax_ratio` | 0.1496 | ratio | 7509 |  |
| `repetition.repeated_content_word_types` | 551 | types | 3876 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 221, "word": "mr"}, {"count": 152, "word": "said"}, {"count": 66, "word": "kernan"}, {"count": 57, "word": "cunningham"}, {"count": 49, "word": "power"}, {"count": 42, "word": "man"}, {"count": 32, "word": "m'coy"}, {"count": 29, "word": "one"}, {"count": 26, "word": "well"}, {"count": 23, "word": "know"}, {"count": 21, "word": "o"}, {"count": 19, "word": "asked"}, {"count": 19, "word": "little"}, {"count": 18, "word": "yes"}, {"count": 16, "word": "mrs"}, {"count": 16, "word": "tom"}, {"count": 15, "word": "fogarty"}, {"count": 15, "word": "two"}, {"count": 14, "word": "now"}, {"count": 13, "word": "face"}] | word-count list | 3876 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 740 | ngram types | 7509 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 97, "n": 2, "ngram": "said mr"}, {"count": 56, "n": 2, "ngram": "mr cunningham"}, {"count": 50, "n": 2, "ngram": "mr kernan"}, {"count": 49, "n": 2, "ngram": "mr power"}, {"count": 32, "n": 3, "ngram": "said mr cunningham"}, {"count": 30, "n": 2, "ngram": "mr m'coy"}, {"count": 22, "n": 3, "ngram": "said mr power"}, {"count": 20, "n": 3, "ngram": "said mr kernan"}, {"count": 19, "n": 2, "ngram": "he said"}, {"count": 17, "n": 3, "ngram": "said mr m'coy"}] | ngram-count list | 7509 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.136 | ratio | 3876 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.3723 | score | 7507 |  |
| `readability.flesch_kincaid_grade` | 6.0361 | grade | 7507 |  |
| `readability.coleman_liau_index` | 6.9868 | grade | 7507 |  |
| `readability.automated_readability_index` | 5.0328 | grade | 7507 |  |
| `readability.smog_index` | 9.7326 | grade | 592 |  |
| `syntax.clause_marker_rate` | 6.9117 | markers/100 tokens | 7509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8233 | markers/100 tokens | 7509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0723 | ratio | 636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2248 | ratio | 636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0755 | ratio | 636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0582 | ratio | 636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8097 | commas/sentence | 636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1053 | tokens/100 tokens | 7509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE DEAD

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1024 | sentences | 1024 |  |
| `sentence.length.mean` | 15.2471 | tokens/sentence | 1024 |  |
| `sentence.length.median` | 13 | tokens/sentence | 1024 |  |
| `sentence.length.stdev` | 11.2952 | tokens | 1024 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 20.0, "p90": 29.0} | tokens | 1024 |  |
| `sentence.length.histogram` | {"0-5": 156, "11-15": 209, "16-20": 160, "21-25": 97, "26-30": 53, "31-40": 51, "41+": 36, "6-10": 262} | sentences | 1024 |  |
| `sentence.length.cv` | 0.7408 | ratio | 1024 |  |
| `paragraph.count` | 455 | paragraphs | 455 |  |
| `paragraph.sentence_count.mean` | 2.2505 | sentences/paragraph | 455 |  |
| `paragraph.word_count.mean` | 34.3143 | tokens/paragraph | 455 |  |
| `paragraph.dialogue_tagged_ratio` | 0.622 | ratio | 455 |  |
| `dialogue.character_ratio` | 0.284 | ratio | 455 |  |
| `lexical.token_count` | 15613 | tokens | 15613 |  |
| `lexical.type_count` | 2761 | types | 2761 |  |
| `lexical.type_token_ratio` | 0.1768 | ratio | 15613 |  |
| `lexical.mattr` | 0.8004 | ratio | 15613 |  |
| `lexical.mtld` | 82.7377 | tokens/factor | 15613 |  |
| `lexical.hapax_ratio` | 0.1012 | ratio | 15613 |  |
| `repetition.repeated_content_word_types` | 1043 | types | 7775 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 187, "word": "said"}, {"count": 142, "word": "gabriel"}, {"count": 101, "word": "aunt"}, {"count": 79, "word": "mr"}, {"count": 73, "word": "kate"}, {"count": 64, "word": "miss"}, {"count": 54, "word": "mary"}, {"count": 49, "word": "jane"}, {"count": 49, "word": "julia"}, {"count": 48, "word": "browne"}, {"count": 43, "word": "asked"}, {"count": 40, "word": "one"}, {"count": 39, "word": "malins"}, {"count": 39, "word": "o"}, {"count": 37, "word": "like"}, {"count": 36, "word": "now"}, {"count": 34, "word": "freddy"}, {"count": 34, "word": "well"}, {"count": 32, "word": "face"}, {"count": 30, "word": "voice"}] | word-count list | 7775 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1804 | ngram types | 15613 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 65, "n": 2, "ngram": "aunt kate"}, {"count": 49, "n": 2, "ngram": "mary jane"}, {"count": 44, "n": 2, "ngram": "mr browne"}, {"count": 29, "n": 2, "ngram": "aunt julia"}, {"count": 29, "n": 2, "ngram": "said aunt"}, {"count": 28, "n": 2, "ngram": "freddy malins"}, {"count": 25, "n": 3, "ngram": "said aunt kate"}, {"count": 24, "n": 2, "ngram": "miss ivors"}, {"count": 24, "n": 2, "ngram": "said gabriel"}, {"count": 22, "n": 2, "ngram": "she said"}] | ngram-count list | 15613 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0948 | ratio | 7775 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.5103 | score | 15613 |  |
| `readability.flesch_kincaid_grade` | 6.9324 | grade | 15613 |  |
| `readability.coleman_liau_index` | 7.3421 | grade | 15613 |  |
| `readability.automated_readability_index` | 6.739 | grade | 15613 |  |
| `readability.smog_index` | 9.1707 | grade | 954 |  |
| `syntax.clause_marker_rate` | 9.1206 | markers/100 tokens | 15613 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5739 | markers/100 tokens | 15613 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0527 | ratio | 1024 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1748 | ratio | 1024 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0986 | ratio | 1024 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0449 | ratio | 1024 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0098 | commas/sentence | 1024 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5756 | tokens/100 tokens | 15613 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
