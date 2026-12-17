# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `256eb51556aaa13176c0a7b0c604bfea0e8afc4ff02016f53cd71a3b48c36b3a`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:21:05Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Mardi, and a voyage thither, Vol. 1 (of 2)

- Document ID: `doc-9aed9c563191`
- Author: Herman Melville
- Source: `13720.txt`
- Sections: 4
- Paragraphs: 1823
- Tokens: 97069

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4896 | sentences | 4896 |  |
| `sentence.length.mean` | 19.8262 | tokens/sentence | 4896 |  |
| `sentence.length.median` | 17 | tokens/sentence | 4896 |  |
| `sentence.length.stdev` | 14.5624 | tokens | 4896 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 27.0, "p90": 37.0} | tokens | 4896 |  |
| `sentence.length.histogram` | {"0-5": 586, "11-15": 774, "16-20": 718, "21-25": 605, "26-30": 475, "31-40": 589, "41+": 349, "6-10": 800} | sentences | 4896 |  |
| `sentence.length.cv` | 0.7345 | ratio | 4896 |  |
| `paragraph.count` | 1823 | paragraphs | 1823 |  |
| `paragraph.sentence_count.mean` | 2.6857 | sentences/paragraph | 1823 |  |
| `paragraph.word_count.mean` | 53.2468 | tokens/paragraph | 1823 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1229 | ratio | 1823 |  |
| `dialogue.character_ratio` | 0.0956 | ratio | 1823 |  |
| `lexical.token_count` | 97069 | tokens | 97069 |  |
| `lexical.type_count` | 12506 | types | 12506 |  |
| `lexical.type_token_ratio` | 0.1288 | ratio | 97069 |  |
| `lexical.mattr` | 0.8293 | ratio | 97069 |  |
| `lexical.mtld` | 119.6797 | tokens/factor | 97069 |  |
| `lexical.hapax_ratio` | 0.0649 | ratio | 97069 |  |
| `repetition.repeated_content_word_types` | 6078 | types | 50192 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 370, "word": "upon"}, {"count": 354, "word": "one"}, {"count": 329, "word": "like"}, {"count": 316, "word": "now"}, {"count": 228, "word": "old"}, {"count": 213, "word": "chapter"}, {"count": 209, "word": "us"}, {"count": 190, "word": "sea"}, {"count": 167, "word": "long"}, {"count": 167, "word": "though"}, {"count": 165, "word": "samoa"}, {"count": 158, "word": "little"}, {"count": 154, "word": "time"}, {"count": 149, "word": "many"}, {"count": 142, "word": "jarl"}, {"count": 142, "word": "said"}, {"count": 136, "word": "much"}, {"count": 136, "word": "yet"}, {"count": 135, "word": "media"}, {"count": 135, "word": "round"}] | word-count list | 50192 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 12214 | ngram types | 97069 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 116, "n": 2, "ngram": "the sea"}, {"count": 116, "n": 2, "ngram": "upon the"}, {"count": 95, "n": 2, "ngram": "like a"}, {"count": 87, "n": 2, "ngram": "one of"}, {"count": 75, "n": 2, "ngram": "at last"}, {"count": 59, "n": 2, "ngram": "the water"}, {"count": 48, "n": 2, "ngram": "the sun"}, {"count": 47, "n": 2, "ngram": "the boat"}, {"count": 46, "n": 2, "ngram": "the air"}, {"count": 45, "n": 2, "ngram": "like the"}] | ngram-count list | 97069 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0381 | ratio | 50192 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.9061 | score | 97066 |  |
| `readability.flesch_kincaid_grade` | 9.8248 | grade | 97066 |  |
| `readability.coleman_liau_index` | 9.4584 | grade | 97066 |  |
| `readability.automated_readability_index` | 10.1517 | grade | 97066 |  |
| `readability.smog_index` | 11.9638 | grade | 4765 |  |
| `syntax.clause_marker_rate` | 9.1729 | markers/100 tokens | 97069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5768 | markers/100 tokens | 97069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1381 | ratio | 4896 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1585 | ratio | 4896 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0654 | ratio | 4896 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0621 | ratio | 4896 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9075 | commas/sentence | 4896 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3186 | tokens/100 tokens | 97069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 3.3333 | tokens/sentence | 6 |  |
| `sentence.length.median` | 3 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 1.6997 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 1.5, "p25": 2.25, "p75": 4.5, "p90": 5.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 6 |  |
| `sentence.length.cv` | 0.5099 | ratio | 6 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 3.3333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 20 | tokens | 20 |  |
| `lexical.type_count` | 19 | types | 19 |  |
| `lexical.type_token_ratio` | 0.95 | ratio | 20 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.95 | ratio | 20 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 112 | tokens/factor | 20 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.9 | ratio | 20 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "melville"}] | word-count list | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 20 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 20 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.0833 | ratio | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 40.6132 | score | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 12.3147 | grade | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 9.5663 | grade | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.automated_readability_index` | 9.6368 | grade | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.smog_index` | 14.5546 | grade | 1 | short sample: 19 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 5 | markers/100 tokens | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.1667 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CONTENTS

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 130.1667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 82.5 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 138.4454 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 25.5, "p25": 44.0, "p75": 135.25, "p90": 282.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 5, "6-10": 1} | sentences | 6 |  |
| `sentence.length.cv` | 1.0636 | ratio | 6 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 6 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 781 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0.0053 | ratio | 1 |  |
| `lexical.token_count` | 781 | tokens | 781 |  |
| `lexical.type_count` | 416 | types | 416 |  |
| `lexical.type_token_ratio` | 0.5327 | ratio | 781 |  |
| `lexical.mattr` | 0.7485 | ratio | 781 |  |
| `lexical.mtld` | 63.4526 | tokens/factor | 781 |  |
| `lexical.hapax_ratio` | 0.4558 | ratio | 781 |  |
| `repetition.repeated_content_word_types` | 36 | types | 522 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 104, "word": "chapter"}, {"count": 5, "word": "yillah"}, {"count": 4, "word": "babbalanja"}, {"count": 4, "word": "king"}, {"count": 4, "word": "lord"}, {"count": 4, "word": "taji"}, {"count": 3, "word": "chamois"}, {"count": 3, "word": "donjalolo"}, {"count": 3, "word": "island"}, {"count": 3, "word": "jolly"}, {"count": 3, "word": "samoa"}, {"count": 3, "word": "something"}, {"count": 3, "word": "time"}, {"count": 3, "word": "world"}, {"count": 2, "word": "borabolla"}, {"count": 2, "word": "braid-beard"}, {"count": 2, "word": "calm"}, {"count": 2, "word": "dinner"}, {"count": 2, "word": "ho"}, {"count": 2, "word": "jarl"}] | word-count list | 522 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 24 | ngram types | 781 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "that jolly"}, {"count": 3, "n": 2, "ngram": "the chamois"}, {"count": 2, "n": 3, "ngram": "a legend chapter"}, {"count": 2, "n": 3, "ngram": "jolly old lord"}, {"count": 2, "n": 3, "ngram": "old lord borabolla"}, {"count": 2, "n": 3, "ngram": "that jolly old"}, {"count": 2, "n": 3, "ngram": "they sail chapter"}, {"count": 2, "n": 2, "ngram": "a calm"}, {"count": 2, "n": 2, "ngram": "a legend"}, {"count": 2, "n": 2, "ngram": "and yoomy"}] | ngram-count list | 781 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.2241 | ratio | 522 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | -55.9213 | score | 781 |  |
| `readability.flesch_kincaid_grade` | 53.3963 | grade | 781 |  |
| `readability.coleman_liau_index` | 12.7251 | grade | 781 |  |
| `readability.automated_readability_index` | 66.6847 | grade | 781 |  |
| `readability.smog_index` | 22.9186 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 4.9936 | markers/100 tokens | 781 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.0243 | markers/100 tokens | 781 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.5 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.6667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3841 | tokens/100 tokens | 781 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PREFACE

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 25.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 12 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 24.7296 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 8.0, "p75": 36.0, "p90": 50.4} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 1, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.9762 | ratio | 3 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 38 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 76 | tokens | 76 |  |
| `lexical.type_count` | 59 | types | 59 |  |
| `lexical.type_token_ratio` | 0.7763 | ratio | 76 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8222 | ratio | 76 |  |
| `lexical.mtld` | 95.1341 | tokens/factor | 76 |  |
| `lexical.hapax_ratio` | 0.6579 | ratio | 76 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "received"}, {"count": 2, "word": "thought"}] | word-count list | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 76 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 76 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0263 | ratio | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.716 | score | 75 |  |
| `readability.flesch_kincaid_grade` | 13.512 | grade | 75 |  |
| `readability.coleman_liau_index` | 11.3184 | grade | 75 |  |
| `readability.automated_readability_index` | 13.7408 | grade | 75 |  |
| `readability.smog_index` | 15.9032 | grade | 3 | SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 6.5789 | markers/100 tokens | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9474 | markers/100 tokens | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3158 | tokens/100 tokens | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MARDI

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4881 | sentences | 4881 |  |
| `sentence.length.mean` | 19.7074 | tokens/sentence | 4881 |  |
| `sentence.length.median` | 17 | tokens/sentence | 4881 |  |
| `sentence.length.stdev` | 13.1697 | tokens | 4881 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 27.0, "p90": 37.0} | tokens | 4881 |  |
| `sentence.length.histogram` | {"0-5": 580, "11-15": 773, "16-20": 718, "21-25": 605, "26-30": 475, "31-40": 589, "41+": 343, "6-10": 798} | sentences | 4881 |  |
| `sentence.length.cv` | 0.6683 | ratio | 4881 |  |
| `paragraph.count` | 1814 | paragraphs | 1814 |  |
| `paragraph.sentence_count.mean` | 2.6907 | sentences/paragraph | 1814 |  |
| `paragraph.word_count.mean` | 53.0276 | tokens/paragraph | 1814 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1235 | ratio | 1814 |  |
| `dialogue.character_ratio` | 0.0965 | ratio | 1814 |  |
| `lexical.token_count` | 96192 | tokens | 96192 |  |
| `lexical.type_count` | 12494 | types | 12494 |  |
| `lexical.type_token_ratio` | 0.1299 | ratio | 96192 |  |
| `lexical.mattr` | 0.83 | ratio | 96192 |  |
| `lexical.mtld` | 120.3012 | tokens/factor | 96192 |  |
| `lexical.hapax_ratio` | 0.0669 | ratio | 96192 |  |
| `repetition.repeated_content_word_types` | 5928 | types | 49620 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 368, "word": "upon"}, {"count": 353, "word": "one"}, {"count": 329, "word": "like"}, {"count": 316, "word": "now"}, {"count": 226, "word": "old"}, {"count": 209, "word": "us"}, {"count": 189, "word": "sea"}, {"count": 167, "word": "though"}, {"count": 166, "word": "long"}, {"count": 162, "word": "samoa"}, {"count": 157, "word": "little"}, {"count": 151, "word": "time"}, {"count": 147, "word": "many"}, {"count": 142, "word": "said"}, {"count": 140, "word": "jarl"}, {"count": 136, "word": "much"}, {"count": 136, "word": "yet"}, {"count": 135, "word": "round"}, {"count": 134, "word": "media"}, {"count": 127, "word": "came"}] | word-count list | 49620 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11290 | ngram types | 96192 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 115, "n": 2, "ngram": "the sea"}, {"count": 115, "n": 2, "ngram": "upon the"}, {"count": 95, "n": 2, "ngram": "like a"}, {"count": 87, "n": 2, "ngram": "one of"}, {"count": 75, "n": 2, "ngram": "at last"}, {"count": 59, "n": 2, "ngram": "the water"}, {"count": 47, "n": 2, "ngram": "the boat"}, {"count": 47, "n": 2, "ngram": "the sun"}, {"count": 46, "n": 2, "ngram": "the air"}, {"count": 45, "n": 2, "ngram": "like the"}] | ngram-count list | 96192 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0361 | ratio | 49620 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.1122 | score | 96191 |  |
| `readability.flesch_kincaid_grade` | 9.7599 | grade | 96191 |  |
| `readability.coleman_liau_index` | 9.4301 | grade | 96191 |  |
| `readability.automated_readability_index` | 10.0647 | grade | 96191 |  |
| `readability.smog_index` | 11.9367 | grade | 4756 |  |
| `syntax.clause_marker_rate` | 9.2097 | markers/100 tokens | 96192 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.598 | markers/100 tokens | 96192 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1377 | ratio | 4881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1582 | ratio | 4881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0654 | ratio | 4881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0615 | ratio | 4881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9064 | commas/sentence | 4881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3265 | tokens/100 tokens | 96192 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
