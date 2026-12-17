# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `50ef93c03f840435542570688f96a3d824f36d968248ffd7a02247e723223c22`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:22:17Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The Importance of Being Earnest: A Trivial Comedy for Serious People

- Document ID: `doc-987676c8084e`
- Author: Oscar Wilde
- Source: `844.txt`
- Sections: 12
- Paragraphs: 945
- Tokens: 20618

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2893 | sentences | 2893 |  |
| `sentence.length.mean` | 7.1269 | tokens/sentence | 2893 |  |
| `sentence.length.median` | 5 | tokens/sentence | 2893 |  |
| `sentence.length.stdev` | 7.0142 | tokens | 2893 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 10.0, "p90": 16.0} | tokens | 2893 |  |
| `sentence.length.histogram` | {"0-5": 1465, "11-15": 338, "16-20": 163, "21-25": 82, "26-30": 33, "31-40": 33, "41+": 9, "6-10": 770} | sentences | 2893 |  |
| `sentence.length.cv` | 0.9842 | ratio | 2893 |  |
| `paragraph.count` | 945 | paragraphs | 945 |  |
| `paragraph.sentence_count.mean` | 3.0614 | sentences/paragraph | 945 |  |
| `paragraph.word_count.mean` | 21.818 | tokens/paragraph | 945 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 945 |  |
| `dialogue.character_ratio` | 0.0029 | ratio | 945 |  |
| `lexical.token_count` | 20618 | tokens | 20618 |  |
| `lexical.type_count` | 2665 | types | 2665 |  |
| `lexical.type_token_ratio` | 0.1293 | ratio | 20618 |  |
| `lexical.mattr` | 0.8014 | ratio | 20618 |  |
| `lexical.mtld` | 78.0549 | tokens/factor | 20618 |  |
| `lexical.hapax_ratio` | 0.0623 | ratio | 20618 |  |
| `repetition.repeated_content_word_types` | 1238 | types | 10501 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 287, "word": "jack"}, {"count": 269, "word": "algernon"}, {"count": 256, "word": "cecily"}, {"count": 177, "word": "gwendolen"}, {"count": 139, "word": "lady"}, {"count": 135, "word": "miss"}, {"count": 125, "word": "bracknell"}, {"count": 113, "word": "one"}, {"count": 88, "word": "mr"}, {"count": 84, "word": "prism"}, {"count": 80, "word": "ernest"}, {"count": 71, "word": "will"}, {"count": 68, "word": "quite"}, {"count": 66, "word": "yes"}, {"count": 65, "word": "well"}, {"count": 64, "word": "dear"}, {"count": 63, "word": "chasuble"}, {"count": 62, "word": "think"}, {"count": 61, "word": "worthing"}, {"count": 59, "word": "oh"}] | word-count list | 10501 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3061 | ngram types | 20618 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 120, "n": 2, "ngram": "lady bracknell"}, {"count": 79, "n": 2, "ngram": "miss prism"}, {"count": 46, "n": 2, "ngram": "mr worthing"}, {"count": 34, "n": 2, "ngram": "algernon i"}, {"count": 34, "n": 2, "ngram": "cecily i"}, {"count": 32, "n": 2, "ngram": "i think"}, {"count": 28, "n": 2, "ngram": "jack i"}, {"count": 28, "n": 2, "ngram": "of course"}, {"count": 26, "n": 2, "ngram": "my dear"}, {"count": 23, "n": 2, "ngram": "aunt augusta"}] | ngram-count list | 20618 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1523 | ratio | 10501 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.6793 | score | 20605 |  |
| `readability.flesch_kincaid_grade` | 4.6525 | grade | 20605 |  |
| `readability.coleman_liau_index` | 5.7306 | grade | 20605 |  |
| `readability.automated_readability_index` | 2.7136 | grade | 20605 |  |
| `readability.smog_index` | 8.6821 | grade | 2829 |  |
| `syntax.clause_marker_rate` | 6.5962 | markers/100 tokens | 20618 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4145 | markers/100 tokens | 20618 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0484 | ratio | 2893 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0978 | ratio | 2893 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0933 | ratio | 2893 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0805 | ratio | 2893 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.42 | commas/sentence | 2893 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.3951 | tokens/100 tokens | 20618 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 5.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 5.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 0.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 5.1, "p25": 5.25, "p75": 5.75, "p90": 5.9} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 2 |  |
| `sentence.length.cv` | 0.0909 | ratio | 2 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 5.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 11 | tokens | 11 |  |
| `lexical.type_count` | 11 | types | 11 |  |
| `lexical.type_token_ratio` | 1 | ratio | 11 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 11 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 11 | tokens/factor | 11 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 11 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 49.5427 | score | 11 | short sample: 11 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 9.0818 | grade | 11 | short sample: 11 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 11.9782 | grade | 11 | short sample: 11 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.4764 | grade | 11 | short sample: 11 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 11 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 9.0909 | markers/100 tokens | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE PERSONS IN THE PLAY

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 25 | tokens/sentence | 1 |  |
| `sentence.length.median` | 25 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 25.0, "p25": 25.0, "p75": 25.0, "p90": 25.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 25 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 25 | tokens | 25 |  |
| `lexical.type_count` | 24 | types | 24 |  |
| `lexical.type_token_ratio` | 0.96 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.96 | ratio | 25 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 175 | tokens/factor | 25 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.92 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "d"}] | word-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.04 | ratio | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 22.412 | score | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 16.344 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 15.7088 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.automated_readability_index` | 17.2576 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.smog_index` | 18.2436 | grade | 1 | short sample: 25 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 5 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 4 | tokens/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE SCENES OF THE PLAY

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 19 | sentences | 19 |  |
| `sentence.length.mean` | 4.8947 | tokens/sentence | 19 |  |
| `sentence.length.median` | 5 | tokens/sentence | 19 |  |
| `sentence.length.stdev` | 2.2453 | tokens | 19 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.5, "p75": 6.0, "p90": 7.4} | tokens | 19 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 7} | sentences | 19 |  |
| `sentence.length.cv` | 0.4587 | ratio | 19 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 2.1111 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 10.3333 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 93 | tokens | 93 |  |
| `lexical.type_count` | 70 | types | 70 |  |
| `lexical.type_token_ratio` | 0.7527 | ratio | 93 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7873 | ratio | 93 |  |
| `lexical.mtld` | 80.279 | tokens/factor | 93 |  |
| `lexical.hapax_ratio` | 0.6129 | ratio | 93 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 11 | types | 83 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "mr"}, {"count": 4, "word": "miss"}, {"count": 3, "word": "act"}, {"count": 3, "word": "george"}, {"count": 2, "word": "alexander"}, {"count": 2, "word": "algernon"}, {"count": 2, "word": "d"}, {"count": 2, "word": "h"}, {"count": 2, "word": "house"}, {"count": 2, "word": "manor"}, {"count": 2, "word": "woolton"}] | word-count list | 83 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 9 | ngram types | 93 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "at the manor"}, {"count": 2, "n": 3, "ngram": "manor house woolton"}, {"count": 2, "n": 3, "ngram": "mr george alexander"}, {"count": 2, "n": 3, "ngram": "the manor house"}, {"count": 2, "n": 2, "ngram": "george alexander"}, {"count": 2, "n": 2, "ngram": "house woolton"}, {"count": 2, "n": 2, "ngram": "manor house"}, {"count": 2, "n": 2, "ngram": "mr george"}, {"count": 2, "n": 2, "ngram": "the manor"}] | ngram-count list | 93 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.2048 | ratio | 83 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.9889 | score | 92 |  |
| `readability.flesch_kincaid_grade` | 5.8272 | grade | 92 |  |
| `readability.coleman_liau_index` | 8.3287 | grade | 92 |  |
| `readability.automated_readability_index` | 4.7914 | grade | 92 |  |
| `readability.smog_index` | 8.634 | grade | 14 | SMOG is unreliable with fewer than 30 sentences (found 14) |
| `syntax.clause_marker_rate` | 1.0753 | markers/100 tokens | 93 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 93 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8421 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3158 | commas/sentence | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0753 | tokens/100 tokens | 93 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FIRST ACT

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

### Section: SCENE

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1000 | sentences | 1000 |  |
| `sentence.length.mean` | 7.259 | tokens/sentence | 1000 |  |
| `sentence.length.median` | 6 | tokens/sentence | 1000 |  |
| `sentence.length.stdev` | 7.3599 | tokens | 1000 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 10.0, "p90": 16.0} | tokens | 1000 |  |
| `sentence.length.histogram` | {"0-5": 497, "11-15": 108, "16-20": 56, "21-25": 27, "26-30": 11, "31-40": 17, "41+": 3, "6-10": 281} | sentences | 1000 |  |
| `sentence.length.cv` | 1.0139 | ratio | 1000 |  |
| `paragraph.count` | 320 | paragraphs | 320 |  |
| `paragraph.sentence_count.mean` | 3.125 | sentences/paragraph | 320 |  |
| `paragraph.word_count.mean` | 22.6844 | tokens/paragraph | 320 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 320 |  |
| `dialogue.character_ratio` | 0.0038 | ratio | 320 |  |
| `lexical.token_count` | 7259 | tokens | 7259 |  |
| `lexical.type_count` | 1355 | types | 1355 |  |
| `lexical.type_token_ratio` | 0.1867 | ratio | 7259 |  |
| `lexical.mattr` | 0.7962 | ratio | 7259 |  |
| `lexical.mtld` | 75.4367 | tokens/factor | 7259 |  |
| `lexical.hapax_ratio` | 0.0981 | ratio | 7259 |  |
| `repetition.repeated_content_word_types` | 525 | types | 3657 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 136, "word": "jack"}, {"count": 121, "word": "algernon"}, {"count": 72, "word": "gwendolen"}, {"count": 57, "word": "lady"}, {"count": 50, "word": "bracknell"}, {"count": 50, "word": "one"}, {"count": 45, "word": "lane"}, {"count": 31, "word": "ernest"}, {"count": 30, "word": "know"}, {"count": 30, "word": "well"}, {"count": 28, "word": "will"}, {"count": 27, "word": "mr"}, {"count": 27, "word": "quite"}, {"count": 27, "word": "yes"}, {"count": 26, "word": "dear"}, {"count": 24, "word": "aunt"}, {"count": 24, "word": "name"}, {"count": 23, "word": "oh"}, {"count": 23, "word": "worthing"}, {"count": 22, "word": "say"}] | word-count list | 3657 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 918 | ngram types | 7259 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 49, "n": 2, "ngram": "lady bracknell"}, {"count": 18, "n": 2, "ngram": "mr worthing"}, {"count": 17, "n": 2, "ngram": "my dear"}, {"count": 16, "n": 2, "ngram": "algernon i"}, {"count": 13, "n": 2, "ngram": "jack i"}, {"count": 13, "n": 2, "ngram": "jack oh"}, {"count": 12, "n": 2, "ngram": "the country"}, {"count": 11, "n": 3, "ngram": "in the country"}, {"count": 11, "n": 2, "ngram": "aunt augusta"}, {"count": 11, "n": 2, "ngram": "cigarette case"}] | ngram-count list | 7259 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1567 | ratio | 3657 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.3169 | score | 7257 |  |
| `readability.flesch_kincaid_grade` | 4.3129 | grade | 7257 |  |
| `readability.coleman_liau_index` | 5.3368 | grade | 7257 |  |
| `readability.automated_readability_index` | 2.4049 | grade | 7257 |  |
| `readability.smog_index` | 8.4091 | grade | 981 |  |
| `syntax.clause_marker_rate` | 6.9844 | markers/100 tokens | 7259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7884 | markers/100 tokens | 7259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.046 | ratio | 1000 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.151 | ratio | 1000 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.093 | ratio | 1000 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.067 | ratio | 1000 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.469 | commas/sentence | 1000 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.4384 | tokens/100 tokens | 7259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ACT DROP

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

### Section: SECOND ACT

Section ID: `s007`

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

### Section: SCENE

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1252 | sentences | 1252 |  |
| `sentence.length.mean` | 6.8978 | tokens/sentence | 1252 |  |
| `sentence.length.median` | 5 | tokens/sentence | 1252 |  |
| `sentence.length.stdev` | 6.6162 | tokens | 1252 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 10.0, "p90": 16.0} | tokens | 1252 |  |
| `sentence.length.histogram` | {"0-5": 643, "11-15": 155, "16-20": 70, "21-25": 35, "26-30": 12, "31-40": 9, "41+": 3, "6-10": 325} | sentences | 1252 |  |
| `sentence.length.cv` | 0.9592 | ratio | 1252 |  |
| `paragraph.count` | 424 | paragraphs | 424 |  |
| `paragraph.sentence_count.mean` | 2.9528 | sentences/paragraph | 424 |  |
| `paragraph.word_count.mean` | 20.3679 | tokens/paragraph | 424 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 424 |  |
| `dialogue.character_ratio` | 0.0038 | ratio | 424 |  |
| `lexical.token_count` | 8636 | tokens | 8636 |  |
| `lexical.type_count` | 1550 | types | 1550 |  |
| `lexical.type_token_ratio` | 0.1795 | ratio | 8636 |  |
| `lexical.mattr` | 0.8013 | ratio | 8636 |  |
| `lexical.mtld` | 79.2942 | tokens/factor | 8636 |  |
| `lexical.hapax_ratio` | 0.0973 | ratio | 8636 |  |
| `repetition.repeated_content_word_types` | 588 | types | 4359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 189, "word": "cecily"}, {"count": 109, "word": "algernon"}, {"count": 96, "word": "jack"}, {"count": 78, "word": "miss"}, {"count": 62, "word": "gwendolen"}, {"count": 48, "word": "prism"}, {"count": 45, "word": "chasuble"}, {"count": 43, "word": "one"}, {"count": 42, "word": "ernest"}, {"count": 35, "word": "think"}, {"count": 32, "word": "oh"}, {"count": 31, "word": "merriman"}, {"count": 31, "word": "mr"}, {"count": 29, "word": "brother"}, {"count": 29, "word": "like"}, {"count": 29, "word": "never"}, {"count": 29, "word": "quite"}, {"count": 29, "word": "will"}, {"count": 28, "word": "well"}, {"count": 28, "word": "yes"}] | word-count list | 4359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1086 | ngram types | 8636 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 48, "n": 2, "ngram": "miss prism"}, {"count": 30, "n": 2, "ngram": "cecily i"}, {"count": 20, "n": 2, "ngram": "i think"}, {"count": 17, "n": 2, "ngram": "cecily oh"}, {"count": 16, "n": 2, "ngram": "uncle jack"}, {"count": 15, "n": 2, "ngram": "algernon i"}, {"count": 15, "n": 2, "ngram": "mr worthing"}, {"count": 14, "n": 2, "ngram": "dr chasuble"}, {"count": 14, "n": 2, "ngram": "i suppose"}, {"count": 14, "n": 2, "ngram": "of course"}] | ngram-count list | 8636 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1588 | ratio | 4359 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.1704 | score | 8631 |  |
| `readability.flesch_kincaid_grade` | 4.5249 | grade | 8631 |  |
| `readability.coleman_liau_index` | 5.378 | grade | 8631 |  |
| `readability.automated_readability_index` | 2.4221 | grade | 8631 |  |
| `readability.smog_index` | 8.6906 | grade | 1225 |  |
| `syntax.clause_marker_rate` | 6.4613 | markers/100 tokens | 8636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1496 | markers/100 tokens | 8636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0487 | ratio | 1252 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1302 | ratio | 1252 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0942 | ratio | 1252 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0783 | ratio | 1252 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3674 | commas/sentence | 1252 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 4.4581 | tokens/100 tokens | 8636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ACT DROP

Section ID: `s009`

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

### Section: THIRD ACT

Section ID: `s010`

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

### Section: SCENE

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 619 | sentences | 619 |  |
| `sentence.length.mean` | 7.4216 | tokens/sentence | 619 |  |
| `sentence.length.median` | 5 | tokens/sentence | 619 |  |
| `sentence.length.stdev` | 7.2692 | tokens | 619 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 2.0, "p75": 10.0, "p90": 17.0} | tokens | 619 |  |
| `sentence.length.histogram` | {"0-5": 312, "11-15": 75, "16-20": 37, "21-25": 19, "26-30": 10, "31-40": 7, "41+": 3, "6-10": 156} | sentences | 619 |  |
| `sentence.length.cv` | 0.9795 | ratio | 619 |  |
| `paragraph.count` | 189 | paragraphs | 189 |  |
| `paragraph.sentence_count.mean` | 3.2751 | sentences/paragraph | 189 |  |
| `paragraph.word_count.mean` | 24.3069 | tokens/paragraph | 189 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 189 |  |
| `dialogue.character_ratio` | 0 | ratio | 189 |  |
| `lexical.token_count` | 4594 | tokens | 4594 |  |
| `lexical.type_count` | 1180 | types | 1180 |  |
| `lexical.type_token_ratio` | 0.2569 | ratio | 4594 |  |
| `lexical.mattr` | 0.8098 | ratio | 4594 |  |
| `lexical.mtld` | 81.7754 | tokens/factor | 4594 |  |
| `lexical.hapax_ratio` | 0.1561 | ratio | 4594 |  |
| `repetition.repeated_content_word_types` | 358 | types | 2371 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 74, "word": "lady"}, {"count": 72, "word": "bracknell"}, {"count": 55, "word": "jack"}, {"count": 49, "word": "cecily"}, {"count": 42, "word": "miss"}, {"count": 41, "word": "gwendolen"}, {"count": 36, "word": "algernon"}, {"count": 33, "word": "prism"}, {"count": 24, "word": "mr"}, {"count": 20, "word": "one"}, {"count": 16, "word": "brother"}, {"count": 16, "word": "chasuble"}, {"count": 14, "word": "will"}, {"count": 13, "word": "seems"}, {"count": 13, "word": "worthing"}, {"count": 12, "word": "augusta"}, {"count": 12, "word": "aunt"}, {"count": 12, "word": "bunbury"}, {"count": 12, "word": "dear"}, {"count": 12, "word": "name"}] | word-count list | 2371 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 453 | ngram types | 4594 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 69, "n": 2, "ngram": "lady bracknell"}, {"count": 28, "n": 2, "ngram": "miss prism"}, {"count": 13, "n": 2, "ngram": "mr worthing"}, {"count": 12, "n": 2, "ngram": "aunt augusta"}, {"count": 10, "n": 2, "ngram": "seems to"}, {"count": 9, "n": 2, "ngram": "bracknell i"}, {"count": 8, "n": 3, "ngram": "lady bracknell i"}, {"count": 8, "n": 2, "ngram": "a brother"}, {"count": 8, "n": 2, "ngram": "to cecily"}, {"count": 7, "n": 2, "ngram": "a moment"}] | ngram-count list | 4594 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1329 | ratio | 2371 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.0468 | score | 4589 |  |
| `readability.flesch_kincaid_grade` | 5.3612 | grade | 4589 |  |
| `readability.coleman_liau_index` | 6.8824 | grade | 4589 |  |
| `readability.automated_readability_index` | 3.6533 | grade | 4589 |  |
| `readability.smog_index` | 9.0401 | grade | 609 |  |
| `syntax.clause_marker_rate` | 6.3779 | markers/100 tokens | 4594 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4175 | markers/100 tokens | 4594 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0533 | ratio | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2165 | ratio | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0953 | ratio | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1099 | ratio | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.4443 | commas/sentence | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.9604 | tokens/100 tokens | 4594 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TABLEAU

Section ID: `s012`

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
