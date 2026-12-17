# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `4e6f97f2bd7e6c8c2bb3480c476189ab8fd07b149912a0adeba4e8e6bad93033`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:34:40Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Pride and Prejudice

- Document ID: `doc-68e1cdc2d61c`
- Author: Jane Austen
- Source: `1342.txt`
- Sections: 64
- Paragraphs: 2446
- Tokens: 127510

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6323 | sentences | 6323 |  |
| `sentence.length.mean` | 20.1661 | tokens/sentence | 6323 |  |
| `sentence.length.median` | 16 | tokens/sentence | 6323 |  |
| `sentence.length.stdev` | 16.3928 | tokens | 6323 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 28.0, "p90": 42.0} | tokens | 6323 |  |
| `sentence.length.histogram` | {"0-5": 841, "11-15": 1014, "16-20": 806, "21-25": 612, "26-30": 444, "31-40": 635, "41+": 695, "6-10": 1276} | sentences | 6323 |  |
| `sentence.length.cv` | 0.8129 | ratio | 6323 |  |
| `paragraph.count` | 2446 | paragraphs | 2446 |  |
| `paragraph.sentence_count.mean` | 2.585 | sentences/paragraph | 2446 |  |
| `paragraph.word_count.mean` | 52.13 | tokens/paragraph | 2446 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5511 | ratio | 2446 |  |
| `dialogue.character_ratio` | 0.3789 | ratio | 2446 |  |
| `lexical.token_count` | 127510 | tokens | 127510 |  |
| `lexical.type_count` | 7016 | types | 7016 |  |
| `lexical.type_token_ratio` | 0.055 | ratio | 127510 |  |
| `lexical.mattr` | 0.8263 | ratio | 127510 |  |
| `lexical.mtld` | 102.2114 | tokens/factor | 127510 |  |
| `lexical.hapax_ratio` | 0.0223 | ratio | 127510 |  |
| `repetition.repeated_content_word_types` | 4046 | types | 57241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 808, "word": "mr"}, {"count": 605, "word": "elizabeth"}, {"count": 421, "word": "will"}, {"count": 406, "word": "said"}, {"count": 385, "word": "darcy"}, {"count": 354, "word": "mrs"}, {"count": 337, "word": "much"}, {"count": 315, "word": "miss"}, {"count": 315, "word": "must"}, {"count": 309, "word": "bennet"}, {"count": 289, "word": "one"}, {"count": 273, "word": "jane"}, {"count": 262, "word": "bingley"}, {"count": 244, "word": "know"}, {"count": 238, "word": "though"}, {"count": 230, "word": "never"}, {"count": 222, "word": "think"}, {"count": 217, "word": "soon"}, {"count": 217, "word": "well"}, {"count": 214, "word": "now"}] | word-count list | 57241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 20297 | ngram types | 127510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 247, "n": 2, "ngram": "mr darcy"}, {"count": 146, "n": 2, "ngram": "mrs bennet"}, {"count": 140, "n": 2, "ngram": "mr collins"}, {"count": 124, "n": 2, "ngram": "my dear"}, {"count": 106, "n": 2, "ngram": "lady catherine"}, {"count": 97, "n": 2, "ngram": "mr bingley"}, {"count": 87, "n": 2, "ngram": "will be"}, {"count": 86, "n": 2, "ngram": "i shall"}, {"count": 85, "n": 2, "ngram": "to make"}, {"count": 83, "n": 2, "ngram": "must be"}] | ngram-count list | 127510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0388 | ratio | 57241 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.9783 | score | 127369 |  |
| `readability.flesch_kincaid_grade` | 10.5843 | grade | 127369 |  |
| `readability.coleman_liau_index` | 8.8791 | grade | 127369 |  |
| `readability.automated_readability_index` | 10.5723 | grade | 127369 |  |
| `readability.smog_index` | 12.765 | grade | 5700 |  |
| `syntax.clause_marker_rate` | 9.9114 | markers/100 tokens | 127510 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4444 | markers/100 tokens | 127510 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1643 | ratio | 6323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0699 | ratio | 6323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0732 | ratio | 6323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0606 | ratio | 6323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5576 | commas/sentence | 6323 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4705 | tokens/100 tokens | 127510 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 138 | sentences | 138 |  |
| `sentence.length.mean` | 31.8478 | tokens/sentence | 138 |  |
| `sentence.length.median` | 30 | tokens/sentence | 138 |  |
| `sentence.length.stdev` | 21.6855 | tokens | 138 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 16.25, "p75": 45.0, "p90": 62.9} | tokens | 138 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 8, "16-20": 10, "21-25": 12, "26-30": 16, "31-40": 26, "41+": 40, "6-10": 8} | sentences | 138 |  |
| `sentence.length.cv` | 0.6809 | ratio | 138 |  |
| `paragraph.count` | 33 | paragraphs | 33 |  |
| `paragraph.sentence_count.mean` | 4.1818 | sentences/paragraph | 33 |  |
| `paragraph.word_count.mean` | 133.1818 | tokens/paragraph | 33 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 33 |  |
| `dialogue.character_ratio` | 0.035 | ratio | 33 |  |
| `lexical.token_count` | 4395 | tokens | 4395 |  |
| `lexical.type_count` | 1375 | types | 1375 |  |
| `lexical.type_token_ratio` | 0.3129 | ratio | 4395 |  |
| `lexical.mattr` | 0.8052 | ratio | 4395 |  |
| `lexical.mtld` | 93.0574 | tokens/factor | 4395 |  |
| `lexical.hapax_ratio` | 0.2123 | ratio | 4395 |  |
| `repetition.repeated_content_word_types` | 345 | types | 2122 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 30, "word": "miss"}, {"count": 23, "word": "one"}, {"count": 22, "word": "mr"}, {"count": 19, "word": "austen"}, {"count": 13, "word": "even"}, {"count": 13, "word": "sense"}, {"count": 12, "word": "first"}, {"count": 12, "word": "may"}, {"count": 12, "word": "though"}, {"count": 11, "word": "collins"}, {"count": 11, "word": "think"}, {"count": 10, "word": "nothing"}, {"count": 10, "word": "perhaps"}, {"count": 9, "word": "austen's"}, {"count": 9, "word": "darcy"}, {"count": 9, "word": "elizabeth"}, {"count": 8, "word": "bennet"}, {"count": 8, "word": "kind"}, {"count": 8, "word": "like"}, {"count": 8, "word": "love"}] | word-count list | 2122 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 263 | ngram types | 4395 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 17, "n": 2, "ngram": "miss austen"}, {"count": 11, "n": 2, "ngram": "mr collins"}, {"count": 8, "n": 2, "ngram": "miss austen's"}, {"count": 6, "n": 2, "ngram": "at least"}, {"count": 6, "n": 2, "ngram": "i think"}, {"count": 6, "n": 2, "ngram": "of miss"}, {"count": 6, "n": 2, "ngram": "one of"}, {"count": 6, "n": 2, "ngram": "seems to"}, {"count": 5, "n": 3, "ngram": "of miss austen's"}, {"count": 5, "n": 3, "ngram": "pride and prejudice"}] | ngram-count list | 4395 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0481 | ratio | 2122 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.3615 | score | 4389 |  |
| `readability.flesch_kincaid_grade` | 18.4229 | grade | 4389 |  |
| `readability.coleman_liau_index` | 10.7348 | grade | 4389 |  |
| `readability.automated_readability_index` | 20.7278 | grade | 4389 |  |
| `readability.smog_index` | 16.9376 | grade | 108 |  |
| `syntax.clause_marker_rate` | 10.5575 | markers/100 tokens | 4395 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4369 | markers/100 tokens | 4395 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1739 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.442 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0145 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5072 | commas/sentence | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8658 | tokens/100 tokens | 4395 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: _GEORGE SAINTSBURY._

Section ID: `s002`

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
| `repetition.repeated_content_word_types` | 0 | types | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | -8.725 | score | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 15.47 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 22.37 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.automated_readability_index` | 17.0725 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 4 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PAGE

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 128 | sentences | 128 |  |
| `sentence.length.mean` | 4.4453 | tokens/sentence | 128 |  |
| `sentence.length.median` | 4 | tokens/sentence | 128 |  |
| `sentence.length.stdev` | 2.394 | tokens | 128 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 3.0, "p75": 6.0, "p90": 8.0} | tokens | 128 |  |
| `sentence.length.histogram` | {"0-5": 88, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 39} | sentences | 128 |  |
| `sentence.length.cv` | 0.5386 | ratio | 128 |  |
| `paragraph.count` | 102 | paragraphs | 102 |  |
| `paragraph.sentence_count.mean` | 1.2549 | sentences/paragraph | 102 |  |
| `paragraph.word_count.mean` | 5.5784 | tokens/paragraph | 102 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6275 | ratio | 102 |  |
| `dialogue.character_ratio` | 0.6158 | ratio | 102 |  |
| `lexical.token_count` | 569 | tokens | 569 |  |
| `lexical.type_count` | 345 | types | 345 |  |
| `lexical.type_token_ratio` | 0.6063 | ratio | 569 |  |
| `lexical.mattr` | 0.8269 | ratio | 569 |  |
| `lexical.mtld` | 142.25 | tokens/factor | 569 |  |
| `lexical.hapax_ratio` | 0.5097 | ratio | 569 |  |
| `repetition.repeated_content_word_types` | 22 | types | 273 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 29, "word": "heading"}, {"count": 28, "word": "chapter"}, {"count": 3, "word": "bennet"}, {"count": 3, "word": "ladies"}, {"count": 3, "word": "mr"}, {"count": 3, "word": "mrs"}, {"count": 3, "word": "never"}, {"count": 3, "word": "see"}, {"count": 3, "word": "v"}, {"count": 2, "word": "accompanied"}, {"count": 2, "word": "aunt"}, {"count": 2, "word": "came"}, {"count": 2, "word": "dear"}, {"count": 2, "word": "entered"}, {"count": 2, "word": "iv"}, {"count": 2, "word": "like"}, {"count": 2, "word": "protested"}, {"count": 2, "word": "read"}, {"count": 2, "word": "speak"}, {"count": 2, "word": "two"}] | word-count list | 273 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 9 | ngram types | 569 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 29, "n": 2, "ngram": "heading to"}, {"count": 28, "n": 2, "ngram": "to chapter"}, {"count": 27, "n": 3, "ngram": "heading to chapter"}, {"count": 2, "n": 3, "ngram": "to chapter v"}, {"count": 2, "n": 2, "ngram": "chapter v"}, {"count": 2, "n": 2, "ngram": "he never"}, {"count": 2, "n": 2, "ngram": "mrs bennet"}, {"count": 2, "n": 2, "ngram": "to see"}, {"count": 2, "n": 2, "ngram": "to speak"}] | ngram-count list | 569 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1612 | ratio | 273 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.4545 | score | 473 |  |
| `readability.flesch_kincaid_grade` | 9.1792 | grade | 473 |  |
| `readability.coleman_liau_index` | 9.3868 | grade | 473 |  |
| `readability.automated_readability_index` | 8.8578 | grade | 473 |  |
| `readability.smog_index` | 11.2081 | grade | 27 | SMOG is unreliable with fewer than 30 sentences (found 27) |
| `syntax.clause_marker_rate` | 3.3392 | markers/100 tokens | 569 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.406 | markers/100 tokens | 569 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0234 | ratio | 128 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5859 | ratio | 128 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0078 | ratio | 128 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0078 | ratio | 128 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.0391 | commas/sentence | 128 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.703 | tokens/100 tokens | 569 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: Chapter I.]

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 65 | sentences | 65 |  |
| `sentence.length.mean` | 13.6308 | tokens/sentence | 65 |  |
| `sentence.length.median` | 8 | tokens/sentence | 65 |  |
| `sentence.length.stdev` | 13.3123 | tokens | 65 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 5.0, "p75": 17.0, "p90": 26.6} | tokens | 65 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 11, "16-20": 7, "21-25": 4, "26-30": 3, "31-40": 2, "41+": 3, "6-10": 17} | sentences | 65 |  |
| `sentence.length.cv` | 0.9766 | ratio | 65 |  |
| `paragraph.count` | 42 | paragraphs | 42 |  |
| `paragraph.sentence_count.mean` | 1.5476 | sentences/paragraph | 42 |  |
| `paragraph.word_count.mean` | 21.0952 | tokens/paragraph | 42 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7143 | ratio | 42 |  |
| `dialogue.character_ratio` | 0.7323 | ratio | 42 |  |
| `lexical.token_count` | 886 | tokens | 886 |  |
| `lexical.type_count` | 329 | types | 329 |  |
| `lexical.type_token_ratio` | 0.3713 | ratio | 886 |  |
| `lexical.mattr` | 0.8168 | ratio | 886 |  |
| `lexical.mtld` | 88.6 | tokens/factor | 886 |  |
| `lexical.hapax_ratio` | 0.2235 | ratio | 886 |  |
| `repetition.repeated_content_word_types` | 71 | types | 398 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "mr"}, {"count": 10, "word": "will"}, {"count": 8, "word": "dear"}, {"count": 7, "word": "bennet"}, {"count": 7, "word": "must"}, {"count": 6, "word": "see"}, {"count": 5, "word": "bingley"}, {"count": 5, "word": "know"}, {"count": 5, "word": "one"}, {"count": 5, "word": "visit"}, {"count": 4, "word": "daughters"}, {"count": 4, "word": "girls"}, {"count": 4, "word": "go"}, {"count": 4, "word": "man"}, {"count": 4, "word": "may"}, {"count": 4, "word": "single"}, {"count": 4, "word": "wife"}, {"count": 3, "word": "allen"}, {"count": 3, "word": "beauty"}, {"count": 3, "word": "copyright"}] | word-count list | 398 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 69 | ngram types | 886 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "my dear"}, {"count": 6, "n": 2, "ngram": "mr bennet"}, {"count": 5, "n": 2, "ngram": "you must"}, {"count": 4, "n": 2, "ngram": "mr bingley"}, {"count": 4, "n": 2, "ngram": "to see"}, {"count": 4, "n": 2, "ngram": "will be"}, {"count": 3, "n": 3, "ngram": "1894 by george"}, {"count": 3, "n": 3, "ngram": "by george allen"}, {"count": 3, "n": 3, "ngram": "copyright 1894 by"}, {"count": 3, "n": 3, "ngram": "my dear you"}] | ngram-count list | 886 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0854 | ratio | 398 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.4877 | score | 883 |  |
| `readability.flesch_kincaid_grade` | 6.3685 | grade | 883 |  |
| `readability.coleman_liau_index` | 5.9493 | grade | 883 |  |
| `readability.automated_readability_index` | 5.3793 | grade | 883 |  |
| `readability.smog_index` | 9.331 | grade | 56 |  |
| `syntax.clause_marker_rate` | 9.3679 | markers/100 tokens | 886 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8375 | markers/100 tokens | 886 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0615 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5077 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1385 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0462 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8308 | commas/sentence | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6772 | tokens/100 tokens | 886 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 56 | sentences | 56 |  |
| `sentence.length.mean` | 14.4464 | tokens/sentence | 56 |  |
| `sentence.length.median` | 13.5 | tokens/sentence | 56 |  |
| `sentence.length.stdev` | 9.5449 | tokens | 56 |  |
| `sentence.length.percentiles` | {"p10": 4.5, "p25": 7.0, "p75": 18.25, "p90": 27.0} | tokens | 56 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 13, "16-20": 9, "21-25": 5, "26-30": 3, "31-40": 2, "41+": 2, "6-10": 13} | sentences | 56 |  |
| `sentence.length.cv` | 0.6607 | ratio | 56 |  |
| `paragraph.count` | 31 | paragraphs | 31 |  |
| `paragraph.sentence_count.mean` | 1.8065 | sentences/paragraph | 31 |  |
| `paragraph.word_count.mean` | 26.0968 | tokens/paragraph | 31 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7097 | ratio | 31 |  |
| `dialogue.character_ratio` | 0.6876 | ratio | 31 |  |
| `lexical.token_count` | 809 | tokens | 809 |  |
| `lexical.type_count` | 313 | types | 313 |  |
| `lexical.type_token_ratio` | 0.3869 | ratio | 809 |  |
| `lexical.mattr` | 0.8238 | ratio | 809 |  |
| `lexical.mtld` | 96.0484 | tokens/factor | 809 |  |
| `lexical.hapax_ratio` | 0.241 | ratio | 809 |  |
| `repetition.repeated_content_word_types` | 56 | types | 359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "mr"}, {"count": 9, "word": "said"}, {"count": 9, "word": "will"}, {"count": 8, "word": "bennet"}, {"count": 7, "word": "bingley"}, {"count": 7, "word": "mrs"}, {"count": 5, "word": "know"}, {"count": 5, "word": "visit"}, {"count": 4, "word": "kitty"}, {"count": 4, "word": "long"}, {"count": 4, "word": "though"}, {"count": 3, "word": "acquaintance"}, {"count": 3, "word": "cried"}, {"count": 3, "word": "father"}, {"count": 3, "word": "girls"}, {"count": 3, "word": "illustration"}, {"count": 3, "word": "impossible"}, {"count": 3, "word": "introduce"}, {"count": 3, "word": "make"}, {"count": 3, "word": "mary"}] | word-count list | 359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 32 | ngram types | 809 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "mr bingley"}, {"count": 5, "n": 2, "ngram": "mr bennet"}, {"count": 4, "n": 2, "ngram": "mrs long"}, {"count": 3, "n": 2, "ngram": "his wife"}, {"count": 3, "n": 2, "ngram": "mrs bennet"}, {"count": 2, "n": 3, "ngram": "i'm the tallest"}, {"count": 2, "n": 3, "ngram": "mr bennet and"}, {"count": 2, "n": 3, "ngram": "mr bingley will"}, {"count": 2, "n": 3, "ngram": "said mr bennet"}, {"count": 2, "n": 3, "ngram": "to introduce him"}] | ngram-count list | 809 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0947 | ratio | 359 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.1217 | score | 809 |  |
| `readability.flesch_kincaid_grade` | 6.5826 | grade | 809 |  |
| `readability.coleman_liau_index` | 6.2828 | grade | 809 |  |
| `readability.automated_readability_index` | 5.6849 | grade | 809 |  |
| `readability.smog_index` | 9.4279 | grade | 51 |  |
| `syntax.clause_marker_rate` | 9.6415 | markers/100 tokens | 809 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6972 | markers/100 tokens | 809 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0179 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6429 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1071 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0714 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4286 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9889 | tokens/100 tokens | 809 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 91 | sentences | 91 |  |
| `sentence.length.mean` | 18.8901 | tokens/sentence | 91 |  |
| `sentence.length.median` | 14 | tokens/sentence | 91 |  |
| `sentence.length.stdev` | 15.065 | tokens | 91 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.5, "p75": 27.0, "p90": 38.0} | tokens | 91 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 15, "16-20": 9, "21-25": 6, "26-30": 10, "31-40": 12, "41+": 6, "6-10": 16} | sentences | 91 |  |
| `sentence.length.cv` | 0.7975 | ratio | 91 |  |
| `paragraph.count` | 29 | paragraphs | 29 |  |
| `paragraph.sentence_count.mean` | 3.1379 | sentences/paragraph | 29 |  |
| `paragraph.word_count.mean` | 59.2759 | tokens/paragraph | 29 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4483 | ratio | 29 |  |
| `dialogue.character_ratio` | 0.3123 | ratio | 29 |  |
| `lexical.token_count` | 1719 | tokens | 1719 |  |
| `lexical.type_count` | 573 | types | 573 |  |
| `lexical.type_token_ratio` | 0.3333 | ratio | 1719 |  |
| `lexical.mattr` | 0.8264 | ratio | 1719 |  |
| `lexical.mtld` | 105.0817 | tokens/factor | 1719 |  |
| `lexical.hapax_ratio` | 0.2071 | ratio | 1719 |  |
| `repetition.repeated_content_word_types` | 137 | types | 802 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "mr"}, {"count": 15, "word": "bingley"}, {"count": 12, "word": "bennet"}, {"count": 9, "word": "mrs"}, {"count": 8, "word": "much"}, {"count": 7, "word": "dance"}, {"count": 7, "word": "danced"}, {"count": 7, "word": "darcy"}, {"count": 7, "word": "one"}, {"count": 7, "word": "room"}, {"count": 7, "word": "sisters"}, {"count": 7, "word": "two"}, {"count": 6, "word": "evening"}, {"count": 6, "word": "handsome"}, {"count": 6, "word": "ladies"}, {"count": 6, "word": "party"}, {"count": 6, "word": "quite"}, {"count": 6, "word": "soon"}, {"count": 5, "word": "ball"}, {"count": 5, "word": "man"}] | word-count list | 802 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 111 | ngram types | 1719 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "mr bingley"}, {"count": 7, "n": 2, "ngram": "mrs bennet"}, {"count": 7, "n": 2, "ngram": "the room"}, {"count": 6, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "the two"}, {"count": 4, "n": 3, "ngram": "in the room"}, {"count": 4, "n": 2, "ngram": "danced with"}, {"count": 4, "n": 2, "ngram": "his friend"}, {"count": 4, "n": 2, "ngram": "my dear"}] | ngram-count list | 1719 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0349 | ratio | 802 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.2791 | score | 1717 |  |
| `readability.flesch_kincaid_grade` | 10.3905 | grade | 1717 |  |
| `readability.coleman_liau_index` | 8.9334 | grade | 1717 |  |
| `readability.automated_readability_index` | 10.3399 | grade | 1717 |  |
| `readability.smog_index` | 12.5315 | grade | 79 |  |
| `syntax.clause_marker_rate` | 8.9005 | markers/100 tokens | 1719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0832 | markers/100 tokens | 1719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1868 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5055 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.011 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1099 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4945 | commas/sentence | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2798 | tokens/100 tokens | 1719 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 53 | sentences | 53 |  |
| `sentence.length.mean` | 20.1698 | tokens/sentence | 53 |  |
| `sentence.length.median` | 15 | tokens/sentence | 53 |  |
| `sentence.length.stdev` | 15.1866 | tokens | 53 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 9.0, "p75": 30.0, "p90": 37.0} | tokens | 53 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 10, "16-20": 7, "21-25": 2, "26-30": 6, "31-40": 5, "41+": 5, "6-10": 15} | sentences | 53 |  |
| `sentence.length.cv` | 0.7529 | ratio | 53 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 2.9444 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 59.3889 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 18 |  |
| `dialogue.character_ratio` | 0.3035 | ratio | 18 |  |
| `lexical.token_count` | 1069 | tokens | 1069 |  |
| `lexical.type_count` | 420 | types | 420 |  |
| `lexical.type_token_ratio` | 0.3929 | ratio | 1069 |  |
| `lexical.mattr` | 0.8017 | ratio | 1069 |  |
| `lexical.mtld` | 85.3639 | tokens/factor | 1069 |  |
| `lexical.hapax_ratio` | 0.2582 | ratio | 1069 |  |
| `repetition.repeated_content_word_types` | 83 | types | 469 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "bingley"}, {"count": 6, "word": "darcy"}, {"count": 6, "word": "never"}, {"count": 5, "word": "good"}, {"count": 5, "word": "miss"}, {"count": 5, "word": "much"}, {"count": 4, "word": "house"}, {"count": 4, "word": "mr"}, {"count": 4, "word": "one"}, {"count": 4, "word": "people"}, {"count": 4, "word": "though"}, {"count": 3, "word": "agreeable"}, {"count": 3, "word": "bennet"}, {"count": 3, "word": "character"}, {"count": 3, "word": "elizabeth"}, {"count": 3, "word": "felt"}, {"count": 3, "word": "fortune"}, {"count": 3, "word": "great"}, {"count": 3, "word": "know"}, {"count": 3, "word": "like"}] | word-count list | 469 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 1069 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "bingley was"}, {"count": 4, "n": 2, "ngram": "mr bingley"}, {"count": 3, "n": 2, "ngram": "bingley had"}, {"count": 3, "n": 2, "ngram": "darcy was"}, {"count": 3, "n": 2, "ngram": "her sister"}, {"count": 3, "n": 2, "ngram": "miss bennet"}, {"count": 2, "n": 3, "ngram": "a sweet girl"}, {"count": 2, "n": 3, "ngram": "a young man"}, {"count": 2, "n": 3, "ngram": "bingley was by"}, {"count": 2, "n": 3, "ngram": "by no means"}] | ngram-count list | 1069 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0362 | ratio | 469 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.6106 | score | 1068 |  |
| `readability.flesch_kincaid_grade` | 9.8683 | grade | 1068 |  |
| `readability.coleman_liau_index` | 8.6849 | grade | 1068 |  |
| `readability.automated_readability_index` | 9.7858 | grade | 1068 |  |
| `readability.smog_index` | 12.2499 | grade | 51 |  |
| `syntax.clause_marker_rate` | 9.8223 | markers/100 tokens | 1069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5547 | markers/100 tokens | 1069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1509 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5849 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0566 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0566 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3585 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3096 | tokens/100 tokens | 1069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 54 | sentences | 54 |  |
| `sentence.length.mean` | 18 | tokens/sentence | 54 |  |
| `sentence.length.median` | 15 | tokens/sentence | 54 |  |
| `sentence.length.stdev` | 13.4412 | tokens | 54 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 21.75, "p90": 33.7} | tokens | 54 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 11, "16-20": 8, "21-25": 8, "26-30": 2, "31-40": 4, "41+": 4, "6-10": 10} | sentences | 54 |  |
| `sentence.length.cv` | 0.7467 | ratio | 54 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 1.9286 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 34.7143 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6786 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.6445 | ratio | 28 |  |
| `lexical.token_count` | 972 | tokens | 972 |  |
| `lexical.type_count` | 399 | types | 399 |  |
| `lexical.type_token_ratio` | 0.4105 | ratio | 972 |  |
| `lexical.mattr` | 0.8176 | ratio | 972 |  |
| `lexical.mtld` | 94.3122 | tokens/factor | 972 |  |
| `lexical.hapax_ratio` | 0.2695 | ratio | 972 |  |
| `repetition.repeated_content_word_types` | 74 | types | 441 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "said"}, {"count": 7, "word": "lucas"}, {"count": 7, "word": "miss"}, {"count": 7, "word": "mr"}, {"count": 7, "word": "mrs"}, {"count": 7, "word": "pride"}, {"count": 4, "word": "believe"}, {"count": 4, "word": "bennet"}, {"count": 4, "word": "illustration"}, {"count": 4, "word": "long"}, {"count": 4, "word": "may"}, {"count": 4, "word": "think"}, {"count": 3, "word": "darcy"}, {"count": 3, "word": "eliza"}, {"count": 3, "word": "family"}, {"count": 3, "word": "indeed"}, {"count": 3, "word": "intimate"}, {"count": 3, "word": "jane"}, {"count": 3, "word": "last"}, {"count": 3, "word": "liked"}] | word-count list | 441 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 972 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "mrs long"}, {"count": 3, "n": 2, "ngram": "miss lucas"}, {"count": 3, "n": 2, "ngram": "mr darcy"}, {"count": 3, "n": 2, "ngram": "mrs bennet"}, {"count": 3, "n": 2, "ngram": "to mrs"}, {"count": 2, "n": 3, "ngram": "dance with him"}, {"count": 2, "n": 3, "ngram": "how he liked"}, {"count": 2, "n": 3, "ngram": "once opening his"}, {"count": 2, "n": 3, "ngram": "opening his lips"}, {"count": 2, "n": 3, "ngram": "said miss lucas"}] | ngram-count list | 972 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0612 | ratio | 441 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.4993 | score | 971 |  |
| `readability.flesch_kincaid_grade` | 9.2885 | grade | 971 |  |
| `readability.coleman_liau_index` | 7.6435 | grade | 971 |  |
| `readability.automated_readability_index` | 8.6354 | grade | 971 |  |
| `readability.smog_index` | 11.6982 | grade | 48 |  |
| `syntax.clause_marker_rate` | 8.7449 | markers/100 tokens | 972 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8354 | markers/100 tokens | 972 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0556 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6852 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0926 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.037 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5741 | commas/sentence | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6461 | tokens/100 tokens | 972 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 20.0763 | tokens/sentence | 118 |  |
| `sentence.length.median` | 16 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 15.2611 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 28.75, "p90": 40.0} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 13, "16-20": 19, "21-25": 11, "26-30": 10, "31-40": 13, "41+": 11, "6-10": 28} | sentences | 118 |  |
| `sentence.length.cv` | 0.7602 | ratio | 118 |  |
| `paragraph.count` | 59 | paragraphs | 59 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 59 |  |
| `paragraph.word_count.mean` | 40.1525 | tokens/paragraph | 59 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6949 | ratio | 59 |  |
| `dialogue.character_ratio` | 0.5666 | ratio | 59 |  |
| `lexical.token_count` | 2369 | tokens | 2369 |  |
| `lexical.type_count` | 734 | types | 734 |  |
| `lexical.type_token_ratio` | 0.3098 | ratio | 2369 |  |
| `lexical.mattr` | 0.8249 | ratio | 2369 |  |
| `lexical.mtld` | 97.1702 | tokens/factor | 2369 |  |
| `lexical.hapax_ratio` | 0.1874 | ratio | 2369 |  |
| `repetition.repeated_content_word_types` | 202 | types | 1055 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "miss"}, {"count": 15, "word": "mr"}, {"count": 14, "word": "darcy"}, {"count": 11, "word": "elizabeth"}, {"count": 10, "word": "sir"}, {"count": 10, "word": "though"}, {"count": 9, "word": "much"}, {"count": 8, "word": "must"}, {"count": 7, "word": "bingley"}, {"count": 7, "word": "jane"}, {"count": 7, "word": "one"}, {"count": 6, "word": "always"}, {"count": 6, "word": "dance"}, {"count": 6, "word": "indeed"}, {"count": 6, "word": "know"}, {"count": 6, "word": "never"}, {"count": 6, "word": "said"}, {"count": 6, "word": "well"}, {"count": 6, "word": "will"}, {"count": 6, "word": "william"}] | word-count list | 1055 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 116 | ngram types | 2369 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "mr darcy"}, {"count": 6, "n": 2, "ngram": "sir william"}, {"count": 4, "n": 2, "ngram": "i shall"}, {"count": 4, "n": 2, "ngram": "miss bingley"}, {"count": 3, "n": 2, "ngram": "a good"}, {"count": 3, "n": 2, "ngram": "a woman"}, {"count": 3, "n": 2, "ngram": "and though"}, {"count": 3, "n": 2, "ngram": "at meryton"}, {"count": 3, "n": 2, "ngram": "enough to"}, {"count": 3, "n": 2, "ngram": "four evenings"}] | ngram-count list | 2369 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0521 | ratio | 1055 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.9683 | score | 2367 |  |
| `readability.flesch_kincaid_grade` | 10.4424 | grade | 2367 |  |
| `readability.coleman_liau_index` | 8.3544 | grade | 2367 |  |
| `readability.automated_readability_index` | 10.1451 | grade | 2367 |  |
| `readability.smog_index` | 12.6432 | grade | 106 |  |
| `syntax.clause_marker_rate` | 9.4133 | markers/100 tokens | 2369 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6433 | markers/100 tokens | 2369 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1356 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4576 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0678 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0508 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4492 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.393 | tokens/100 tokens | 2369 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 106 | sentences | 106 |  |
| `sentence.length.mean` | 18.9151 | tokens/sentence | 106 |  |
| `sentence.length.median` | 14.5 | tokens/sentence | 106 |  |
| `sentence.length.stdev` | 14.3455 | tokens | 106 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 10.25, "p75": 25.75, "p90": 40.5} | tokens | 106 |  |
| `sentence.length.histogram` | {"0-5": 16, "11-15": 32, "16-20": 12, "21-25": 8, "26-30": 8, "31-40": 8, "41+": 11, "6-10": 11} | sentences | 106 |  |
| `sentence.length.cv` | 0.7584 | ratio | 106 |  |
| `paragraph.count` | 55 | paragraphs | 55 |  |
| `paragraph.sentence_count.mean` | 1.9273 | sentences/paragraph | 55 |  |
| `paragraph.word_count.mean` | 36.4545 | tokens/paragraph | 55 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6364 | ratio | 55 |  |
| `dialogue.character_ratio` | 0.3081 | ratio | 55 |  |
| `lexical.token_count` | 2005 | tokens | 2005 |  |
| `lexical.type_count` | 665 | types | 665 |  |
| `lexical.type_token_ratio` | 0.3317 | ratio | 2005 |  |
| `lexical.mattr` | 0.8236 | ratio | 2005 |  |
| `lexical.mtld` | 99.1439 | tokens/factor | 2005 |  |
| `lexical.hapax_ratio` | 0.209 | ratio | 2005 |  |
| `repetition.repeated_content_word_types` | 164 | types | 936 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "elizabeth"}, {"count": 14, "word": "said"}, {"count": 13, "word": "mr"}, {"count": 12, "word": "jane"}, {"count": 10, "word": "bennet"}, {"count": 9, "word": "go"}, {"count": 8, "word": "miss"}, {"count": 7, "word": "bingley"}, {"count": 7, "word": "meryton"}, {"count": 7, "word": "mrs"}, {"count": 7, "word": "must"}, {"count": 7, "word": "officers"}, {"count": 7, "word": "well"}, {"count": 7, "word": "will"}, {"count": 6, "word": "dear"}, {"count": 6, "word": "father"}, {"count": 6, "word": "lydia"}, {"count": 6, "word": "much"}, {"count": 6, "word": "two"}, {"count": 5, "word": "better"}] | word-count list | 936 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 119 | ngram types | 2005 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "my dear"}, {"count": 5, "n": 2, "ngram": "miss bingley"}, {"count": 5, "n": 2, "ngram": "the officers"}, {"count": 4, "n": 2, "ngram": "mr bennet"}, {"count": 4, "n": 2, "ngram": "mrs bennet"}, {"count": 4, "n": 2, "ngram": "the carriage"}, {"count": 4, "n": 2, "ngram": "to think"}, {"count": 3, "n": 3, "ngram": "said mrs bennet"}, {"count": 3, "n": 2, "ngram": "and elizabeth"}, {"count": 3, "n": 2, "ngram": "captain carter"}] | ngram-count list | 2005 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.047 | ratio | 936 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.9682 | score | 2005 |  |
| `readability.flesch_kincaid_grade` | 10.2291 | grade | 2005 |  |
| `readability.coleman_liau_index` | 8.6494 | grade | 2005 |  |
| `readability.automated_readability_index` | 10.2471 | grade | 2005 |  |
| `readability.smog_index` | 12.1518 | grade | 91 |  |
| `syntax.clause_marker_rate` | 9.4763 | markers/100 tokens | 2005 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0898 | markers/100 tokens | 2005 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2547 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.434 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0566 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0283 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5755 | commas/sentence | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9476 | tokens/100 tokens | 2005 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VIII.

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 108 | sentences | 108 |  |
| `sentence.length.mean` | 18 | tokens/sentence | 108 |  |
| `sentence.length.median` | 15 | tokens/sentence | 108 |  |
| `sentence.length.stdev` | 12.8452 | tokens | 108 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 8.0, "p75": 23.25, "p90": 35.2} | tokens | 108 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 22, "16-20": 18, "21-25": 11, "26-30": 4, "31-40": 10, "41+": 8, "6-10": 25} | sentences | 108 |  |
| `sentence.length.cv` | 0.7136 | ratio | 108 |  |
| `paragraph.count` | 63 | paragraphs | 63 |  |
| `paragraph.sentence_count.mean` | 1.7143 | sentences/paragraph | 63 |  |
| `paragraph.word_count.mean` | 30.8571 | tokens/paragraph | 63 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7619 | ratio | 63 |  |
| `dialogue.character_ratio` | 0.5507 | ratio | 63 |  |
| `lexical.token_count` | 1944 | tokens | 1944 |  |
| `lexical.type_count` | 668 | types | 668 |  |
| `lexical.type_token_ratio` | 0.3436 | ratio | 1944 |  |
| `lexical.mattr` | 0.8395 | ratio | 1944 |  |
| `lexical.mtld` | 114.7509 | tokens/factor | 1944 |  |
| `lexical.hapax_ratio` | 0.2294 | ratio | 1944 |  |
| `repetition.repeated_content_word_types` | 141 | types | 909 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "bingley"}, {"count": 16, "word": "miss"}, {"count": 13, "word": "elizabeth"}, {"count": 13, "word": "said"}, {"count": 11, "word": "mr"}, {"count": 10, "word": "darcy"}, {"count": 10, "word": "sister"}, {"count": 8, "word": "accomplished"}, {"count": 8, "word": "much"}, {"count": 7, "word": "must"}, {"count": 6, "word": "bennet"}, {"count": 6, "word": "hurst"}, {"count": 6, "word": "ladies"}, {"count": 6, "word": "many"}, {"count": 6, "word": "one"}, {"count": 6, "word": "will"}, {"count": 5, "word": "jane"}, {"count": 5, "word": "never"}, {"count": 5, "word": "pemberley"}, {"count": 5, "word": "rather"}] | word-count list | 909 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 99 | ngram types | 1944 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "miss bingley"}, {"count": 7, "n": 2, "ngram": "her sister"}, {"count": 6, "n": 3, "ngram": "said miss bingley"}, {"count": 6, "n": 2, "ngram": "said miss"}, {"count": 5, "n": 3, "ngram": "i am sure"}, {"count": 5, "n": 2, "ngram": "am sure"}, {"count": 4, "n": 2, "ngram": "a great"}, {"count": 4, "n": 2, "ngram": "i never"}, {"count": 4, "n": 2, "ngram": "i wish"}, {"count": 4, "n": 2, "ngram": "mr darcy"}] | ngram-count list | 1944 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0506 | ratio | 909 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.4943 | score | 1943 |  |
| `readability.flesch_kincaid_grade` | 9.2749 | grade | 1943 |  |
| `readability.coleman_liau_index` | 8.684 | grade | 1943 |  |
| `readability.automated_readability_index` | 8.9513 | grade | 1943 |  |
| `readability.smog_index` | 11.8187 | grade | 102 |  |
| `syntax.clause_marker_rate` | 9.3621 | markers/100 tokens | 1944 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7551 | markers/100 tokens | 1944 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1574 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5185 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0648 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0741 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5185 | commas/sentence | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5947 | tokens/100 tokens | 1944 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IX.

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 102 | sentences | 102 |  |
| `sentence.length.mean` | 16.9902 | tokens/sentence | 102 |  |
| `sentence.length.median` | 14 | tokens/sentence | 102 |  |
| `sentence.length.stdev` | 11.7219 | tokens | 102 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 8.25, "p75": 23.0, "p90": 30.8} | tokens | 102 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 29, "16-20": 10, "21-25": 12, "26-30": 8, "31-40": 6, "41+": 5, "6-10": 22} | sentences | 102 |  |
| `sentence.length.cv` | 0.6899 | ratio | 102 |  |
| `paragraph.count` | 41 | paragraphs | 41 |  |
| `paragraph.sentence_count.mean` | 2.4878 | sentences/paragraph | 41 |  |
| `paragraph.word_count.mean` | 42.2683 | tokens/paragraph | 41 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7317 | ratio | 41 |  |
| `dialogue.character_ratio` | 0.5507 | ratio | 41 |  |
| `lexical.token_count` | 1733 | tokens | 1733 |  |
| `lexical.type_count` | 595 | types | 595 |  |
| `lexical.type_token_ratio` | 0.3433 | ratio | 1733 |  |
| `lexical.mattr` | 0.8398 | ratio | 1733 |  |
| `lexical.mtld` | 116.0263 | tokens/factor | 1733 |  |
| `lexical.hapax_ratio` | 0.2158 | ratio | 1733 |  |
| `repetition.repeated_content_word_types` | 136 | types | 807 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "bingley"}, {"count": 13, "word": "mr"}, {"count": 11, "word": "bennet"}, {"count": 11, "word": "country"}, {"count": 9, "word": "mrs"}, {"count": 9, "word": "said"}, {"count": 8, "word": "darcy"}, {"count": 8, "word": "elizabeth"}, {"count": 7, "word": "jane"}, {"count": 7, "word": "much"}, {"count": 6, "word": "mother"}, {"count": 6, "word": "must"}, {"count": 6, "word": "think"}, {"count": 6, "word": "yes"}, {"count": 5, "word": "away"}, {"count": 5, "word": "good"}, {"count": 5, "word": "however"}, {"count": 5, "word": "indeed"}, {"count": 5, "word": "miss"}, {"count": 5, "word": "netherfield"}] | word-count list | 807 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 80 | ngram types | 1733 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mr bingley"}, {"count": 9, "n": 2, "ngram": "mrs bennet"}, {"count": 9, "n": 2, "ngram": "the country"}, {"count": 5, "n": 2, "ngram": "her mother"}, {"count": 4, "n": 3, "ngram": "in the country"}, {"count": 4, "n": 2, "ngram": "in town"}, {"count": 3, "n": 3, "ngram": "i assure you"}, {"count": 3, "n": 2, "ngram": "assure you"}, {"count": 3, "n": 2, "ngram": "i assure"}, {"count": 3, "n": 2, "ngram": "mr darcy"}] | ngram-count list | 1733 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0434 | ratio | 807 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.535 | score | 1733 |  |
| `readability.flesch_kincaid_grade` | 8.6067 | grade | 1733 |  |
| `readability.coleman_liau_index` | 8.2616 | grade | 1733 |  |
| `readability.automated_readability_index` | 7.9509 | grade | 1733 |  |
| `readability.smog_index` | 11.2488 | grade | 99 |  |
| `syntax.clause_marker_rate` | 9.1171 | markers/100 tokens | 1733 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3278 | markers/100 tokens | 1733 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1471 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4608 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.049 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0392 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4706 | commas/sentence | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1541 | tokens/100 tokens | 1733 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER X.

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 129 | sentences | 129 |  |
| `sentence.length.mean` | 17.3256 | tokens/sentence | 129 |  |
| `sentence.length.median` | 14 | tokens/sentence | 129 |  |
| `sentence.length.stdev` | 12.9586 | tokens | 129 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 23.0, "p90": 35.2} | tokens | 129 |  |
| `sentence.length.histogram` | {"0-5": 19, "11-15": 19, "16-20": 21, "21-25": 11, "26-30": 6, "31-40": 11, "41+": 9, "6-10": 33} | sentences | 129 |  |
| `sentence.length.cv` | 0.7479 | ratio | 129 |  |
| `paragraph.count` | 73 | paragraphs | 73 |  |
| `paragraph.sentence_count.mean` | 1.7671 | sentences/paragraph | 73 |  |
| `paragraph.word_count.mean` | 30.6164 | tokens/paragraph | 73 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6986 | ratio | 73 |  |
| `dialogue.character_ratio` | 0.6637 | ratio | 73 |  |
| `lexical.token_count` | 2235 | tokens | 2235 |  |
| `lexical.type_count` | 726 | types | 726 |  |
| `lexical.type_token_ratio` | 0.3248 | ratio | 2235 |  |
| `lexical.mattr` | 0.83 | ratio | 2235 |  |
| `lexical.mtld` | 108.2268 | tokens/factor | 2235 |  |
| `lexical.hapax_ratio` | 0.2058 | ratio | 2235 |  |
| `repetition.repeated_content_word_types` | 175 | types | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "darcy"}, {"count": 18, "word": "bingley"}, {"count": 16, "word": "mr"}, {"count": 15, "word": "elizabeth"}, {"count": 15, "word": "miss"}, {"count": 12, "word": "said"}, {"count": 9, "word": "much"}, {"count": 9, "word": "write"}, {"count": 8, "word": "friend"}, {"count": 7, "word": "will"}, {"count": 6, "word": "hurst"}, {"count": 6, "word": "know"}, {"count": 6, "word": "letter"}, {"count": 6, "word": "mrs"}, {"count": 6, "word": "must"}, {"count": 6, "word": "without"}, {"count": 5, "word": "always"}, {"count": 5, "word": "bennet"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "great"}] | word-count list | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 98 | ngram types | 2235 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "mr darcy"}, {"count": 9, "n": 2, "ngram": "miss bingley"}, {"count": 5, "n": 2, "ngram": "mrs hurst"}, {"count": 4, "n": 2, "ngram": "his letter"}, {"count": 4, "n": 2, "ngram": "miss bennet"}, {"count": 4, "n": 2, "ngram": "mr bingley"}, {"count": 3, "n": 2, "ngram": "and miss"}, {"count": 3, "n": 2, "ngram": "and yet"}, {"count": 3, "n": 2, "ngram": "compliment to"}, {"count": 3, "n": 2, "ngram": "hurst and"}] | ngram-count list | 2235 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0549 | ratio | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.2997 | score | 2233 |  |
| `readability.flesch_kincaid_grade` | 9.271 | grade | 2233 |  |
| `readability.coleman_liau_index` | 8.5257 | grade | 2233 |  |
| `readability.automated_readability_index` | 8.7702 | grade | 2233 |  |
| `readability.smog_index` | 12.0694 | grade | 118 |  |
| `syntax.clause_marker_rate` | 9.5302 | markers/100 tokens | 2235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.34 | markers/100 tokens | 2235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1008 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4109 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.093 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.031 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4574 | commas/sentence | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7002 | tokens/100 tokens | 2235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XI.

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 97 | sentences | 97 |  |
| `sentence.length.mean` | 16.5361 | tokens/sentence | 97 |  |
| `sentence.length.median` | 13 | tokens/sentence | 97 |  |
| `sentence.length.stdev` | 11.8809 | tokens | 97 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 20.0, "p90": 33.4} | tokens | 97 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 16, "16-20": 20, "21-25": 7, "26-30": 3, "31-40": 7, "41+": 6, "6-10": 27} | sentences | 97 |  |
| `sentence.length.cv` | 0.7185 | ratio | 97 |  |
| `paragraph.count` | 36 | paragraphs | 36 |  |
| `paragraph.sentence_count.mean` | 2.6944 | sentences/paragraph | 36 |  |
| `paragraph.word_count.mean` | 44.5556 | tokens/paragraph | 36 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 36 |  |
| `dialogue.character_ratio` | 0.5137 | ratio | 36 |  |
| `lexical.token_count` | 1604 | tokens | 1604 |  |
| `lexical.type_count` | 585 | types | 585 |  |
| `lexical.type_token_ratio` | 0.3647 | ratio | 1604 |  |
| `lexical.mattr` | 0.8325 | ratio | 1604 |  |
| `lexical.mtld` | 104.1446 | tokens/factor | 1604 |  |
| `lexical.hapax_ratio` | 0.2456 | ratio | 1604 |  |
| `repetition.repeated_content_word_types` | 113 | types | 741 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "miss"}, {"count": 13, "word": "darcy"}, {"count": 13, "word": "elizabeth"}, {"count": 13, "word": "mr"}, {"count": 9, "word": "much"}, {"count": 9, "word": "said"}, {"count": 8, "word": "bingley"}, {"count": 8, "word": "one"}, {"count": 7, "word": "made"}, {"count": 6, "word": "book"}, {"count": 6, "word": "hurst"}, {"count": 6, "word": "laugh"}, {"count": 5, "word": "conversation"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "room"}, {"count": 5, "word": "soon"}, {"count": 5, "word": "will"}, {"count": 4, "word": "attention"}, {"count": 4, "word": "ball"}, {"count": 4, "word": "bennet"}] | word-count list | 741 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 73 | ngram types | 1604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "miss bingley"}, {"count": 7, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "mr hurst"}, {"count": 4, "n": 2, "ngram": "i hope"}, {"count": 4, "n": 2, "ngram": "laugh at"}, {"count": 4, "n": 2, "ngram": "the room"}, {"count": 3, "n": 2, "ngram": "a ball"}, {"count": 3, "n": 2, "ngram": "and said"}, {"count": 3, "n": 2, "ngram": "miss bennet"}, {"count": 3, "n": 2, "ngram": "said he"}] | ngram-count list | 1604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0459 | ratio | 741 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.6442 | score | 1604 |  |
| `readability.flesch_kincaid_grade` | 8.5275 | grade | 1604 |  |
| `readability.coleman_liau_index` | 7.9797 | grade | 1604 |  |
| `readability.automated_readability_index` | 7.6164 | grade | 1604 |  |
| `readability.smog_index` | 11.4013 | grade | 93 |  |
| `syntax.clause_marker_rate` | 9.788 | markers/100 tokens | 1604 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0524 | markers/100 tokens | 1604 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1134 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4433 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0412 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0722 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3299 | commas/sentence | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4339 | tokens/100 tokens | 1604 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XII.

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 24 | sentences | 24 |  |
| `sentence.length.mean` | 28.25 | tokens/sentence | 24 |  |
| `sentence.length.median` | 26 | tokens/sentence | 24 |  |
| `sentence.length.stdev` | 16.2846 | tokens | 24 |  |
| `sentence.length.percentiles` | {"p10": 10.3, "p25": 14.0, "p75": 41.0, "p90": 50.8} | tokens | 24 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 4, "16-20": 1, "21-25": 2, "26-30": 3, "31-40": 5, "41+": 6, "6-10": 1} | sentences | 24 |  |
| `sentence.length.cv` | 0.5764 | ratio | 24 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 2.6667 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 75.3333 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 678 | tokens | 678 |  |
| `lexical.type_count` | 316 | types | 316 |  |
| `lexical.type_token_ratio` | 0.4661 | ratio | 678 |  |
| `lexical.mattr` | 0.8271 | ratio | 678 |  |
| `lexical.mtld` | 98.0964 | tokens/factor | 678 |  |
| `lexical.hapax_ratio` | 0.3289 | ratio | 678 |  |
| `repetition.repeated_content_word_types` | 44 | types | 322 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "elizabeth"}, {"count": 6, "word": "jane"}, {"count": 6, "word": "much"}, {"count": 4, "word": "bennet"}, {"count": 4, "word": "miss"}, {"count": 4, "word": "netherfield"}, {"count": 3, "word": "bingley"}, {"count": 3, "word": "carriage"}, {"count": 3, "word": "day"}, {"count": 3, "word": "enough"}, {"count": 3, "word": "morning"}, {"count": 3, "word": "mr"}, {"count": 3, "word": "mrs"}, {"count": 3, "word": "pleasure"}, {"count": 3, "word": "till"}, {"count": 2, "word": "affection"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "bingley's"}, {"count": 2, "word": "even"}, {"count": 2, "word": "felt"}] | word-count list | 322 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 678 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "jane and"}, {"count": 3, "n": 2, "ngram": "mrs bennet"}, {"count": 3, "n": 2, "ngram": "till the"}, {"count": 2, "n": 3, "ngram": "her affection for"}, {"count": 2, "n": 3, "ngram": "miss bingley was"}, {"count": 2, "n": 3, "ngram": "much had been"}, {"count": 2, "n": 3, "ngram": "them to stay"}, {"count": 2, "n": 3, "ngram": "till the following"}, {"count": 2, "n": 2, "ngram": "affection for"}, {"count": 2, "n": 2, "ngram": "almost all"}] | ngram-count list | 678 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0155 | ratio | 322 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.159 | score | 678 |  |
| `readability.flesch_kincaid_grade` | 14.4772 | grade | 678 |  |
| `readability.coleman_liau_index` | 10.7749 | grade | 678 |  |
| `readability.automated_readability_index` | 16.0355 | grade | 678 |  |
| `readability.smog_index` | 15.3087 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 10.767 | markers/100 tokens | 678 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5723 | markers/100 tokens | 678 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.25 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7083 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7917 | commas/sentence | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3599 | tokens/100 tokens | 678 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIII

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 81 | sentences | 81 |  |
| `sentence.length.mean` | 20.9383 | tokens/sentence | 81 |  |
| `sentence.length.median` | 15 | tokens/sentence | 81 |  |
| `sentence.length.stdev` | 22.2069 | tokens | 81 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 26.0, "p90": 39.0} | tokens | 81 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 16, "16-20": 7, "21-25": 7, "26-30": 8, "31-40": 8, "41+": 7, "6-10": 18} | sentences | 81 |  |
| `sentence.length.cv` | 1.0606 | ratio | 81 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 2.5312 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 53 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6562 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.4624 | ratio | 32 |  |
| `lexical.token_count` | 1696 | tokens | 1696 |  |
| `lexical.type_count` | 602 | types | 602 |  |
| `lexical.type_token_ratio` | 0.355 | ratio | 1696 |  |
| `lexical.mattr` | 0.8365 | ratio | 1696 |  |
| `lexical.mtld` | 109.5654 | tokens/factor | 1696 |  |
| `lexical.hapax_ratio` | 0.2323 | ratio | 1696 |  |
| `repetition.repeated_content_word_types` | 127 | types | 756 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "mr"}, {"count": 9, "word": "bennet"}, {"count": 9, "word": "said"}, {"count": 7, "word": "daughters"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "mrs"}, {"count": 7, "word": "will"}, {"count": 6, "word": "dear"}, {"count": 6, "word": "man"}, {"count": 6, "word": "sir"}, {"count": 6, "word": "sure"}, {"count": 6, "word": "well"}, {"count": 5, "word": "catherine"}, {"count": 5, "word": "collins"}, {"count": 5, "word": "family"}, {"count": 5, "word": "good"}, {"count": 5, "word": "lady"}, {"count": 5, "word": "much"}, {"count": 5, "word": "shall"}, {"count": 5, "word": "think"}] | word-count list | 756 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 95 | ngram types | 1696 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 3, "ngram": "i am sure"}, {"count": 6, "n": 2, "ngram": "am sure"}, {"count": 5, "n": 2, "ngram": "mrs bennet"}, {"count": 4, "n": 2, "ngram": "i think"}, {"count": 4, "n": 2, "ngram": "lady catherine"}, {"count": 4, "n": 2, "ngram": "mr bennet"}, {"count": 4, "n": 2, "ngram": "mr collins"}, {"count": 4, "n": 2, "ngram": "my dear"}, {"count": 3, "n": 3, "ngram": "said mr bennet"}, {"count": 3, "n": 2, "ngram": "his letter"}] | ngram-count list | 1696 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0212 | ratio | 756 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.6411 | score | 1696 |  |
| `readability.flesch_kincaid_grade` | 10.4333 | grade | 1696 |  |
| `readability.coleman_liau_index` | 7.9783 | grade | 1696 |  |
| `readability.automated_readability_index` | 10.2539 | grade | 1696 |  |
| `readability.smog_index` | 12.3939 | grade | 73 |  |
| `syntax.clause_marker_rate` | 9.1981 | markers/100 tokens | 1696 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9505 | markers/100 tokens | 1696 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1605 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4815 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0494 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.037 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7654 | commas/sentence | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9434 | tokens/100 tokens | 1696 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIV

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 54 | sentences | 54 |  |
| `sentence.length.mean` | 20.9259 | tokens/sentence | 54 |  |
| `sentence.length.median` | 20 | tokens/sentence | 54 |  |
| `sentence.length.stdev` | 14.5001 | tokens | 54 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 8.25, "p75": 29.75, "p90": 43.0} | tokens | 54 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 7, "16-20": 6, "21-25": 9, "26-30": 4, "31-40": 4, "41+": 8, "6-10": 11} | sentences | 54 |  |
| `sentence.length.cv` | 0.6929 | ratio | 54 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.4545 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 51.3636 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5909 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.4671 | ratio | 22 |  |
| `lexical.token_count` | 1130 | tokens | 1130 |  |
| `lexical.type_count` | 489 | types | 489 |  |
| `lexical.type_token_ratio` | 0.4327 | ratio | 1130 |  |
| `lexical.mattr` | 0.8294 | ratio | 1130 |  |
| `lexical.mtld` | 103.982 | tokens/factor | 1130 |  |
| `lexical.hapax_ratio` | 0.3062 | ratio | 1130 |  |
| `repetition.repeated_content_word_types` | 71 | types | 531 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "mr"}, {"count": 10, "word": "bennet"}, {"count": 9, "word": "lady"}, {"count": 6, "word": "catherine"}, {"count": 6, "word": "young"}, {"count": 5, "word": "ladies"}, {"count": 5, "word": "little"}, {"count": 5, "word": "never"}, {"count": 4, "word": "collins"}, {"count": 4, "word": "read"}, {"count": 4, "word": "said"}, {"count": 3, "word": "always"}, {"count": 3, "word": "book"}, {"count": 3, "word": "cousin"}, {"count": 3, "word": "humble"}, {"count": 3, "word": "illustration"}, {"count": 3, "word": "lydia"}, {"count": 3, "word": "many"}, {"count": 3, "word": "may"}, {"count": 3, "word": "mrs"}] | word-count list | 531 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 35 | ngram types | 1130 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "mr bennet"}, {"count": 6, "n": 2, "ngram": "lady catherine"}, {"count": 4, "n": 2, "ngram": "bennet and"}, {"count": 4, "n": 2, "ngram": "mr collins"}, {"count": 3, "n": 3, "ngram": "protested that he"}, {"count": 3, "n": 2, "ngram": "mrs bennet"}, {"count": 3, "n": 2, "ngram": "protested that"}, {"count": 2, "n": 3, "ngram": "but mr collins"}, {"count": 2, "n": 3, "ngram": "he had never"}, {"count": 2, "n": 3, "ngram": "he never read"}] | ngram-count list | 1130 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0301 | ratio | 531 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.1957 | score | 1129 |  |
| `readability.flesch_kincaid_grade` | 12.2256 | grade | 1129 |  |
| `readability.coleman_liau_index` | 9.8939 | grade | 1129 |  |
| `readability.automated_readability_index` | 12.149 | grade | 1129 |  |
| `readability.smog_index` | 14.0576 | grade | 47 |  |
| `syntax.clause_marker_rate` | 10.354 | markers/100 tokens | 1130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.1327 | markers/100 tokens | 1130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2037 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5741 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1296 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5044 | tokens/100 tokens | 1130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XV.

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 34.7143 | tokens/sentence | 49 |  |
| `sentence.length.median` | 29 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 22.8366 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 8.8, "p25": 16.0, "p75": 51.0, "p90": 64.2} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 6, "21-25": 5, "26-30": 3, "31-40": 6, "41+": 18, "6-10": 4} | sentences | 49 |  |
| `sentence.length.cv` | 0.6578 | ratio | 49 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 3.2667 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 113.4 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.031 | ratio | 15 |  |
| `lexical.token_count` | 1701 | tokens | 1701 |  |
| `lexical.type_count` | 624 | types | 624 |  |
| `lexical.type_token_ratio` | 0.3668 | ratio | 1701 |  |
| `lexical.mattr` | 0.8086 | ratio | 1701 |  |
| `lexical.mtld` | 93.0444 | tokens/factor | 1701 |  |
| `lexical.hapax_ratio` | 0.2475 | ratio | 1701 |  |
| `repetition.repeated_content_word_types` | 135 | types | 811 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 26, "word": "mr"}, {"count": 9, "word": "collins"}, {"count": 9, "word": "mrs"}, {"count": 8, "word": "bennet"}, {"count": 7, "word": "good"}, {"count": 7, "word": "one"}, {"count": 6, "word": "elizabeth"}, {"count": 5, "word": "jane"}, {"count": 5, "word": "soon"}, {"count": 5, "word": "street"}, {"count": 5, "word": "two"}, {"count": 5, "word": "wickham"}, {"count": 4, "word": "civility"}, {"count": 4, "word": "daughters"}, {"count": 4, "word": "denny"}, {"count": 4, "word": "house"}, {"count": 4, "word": "longbourn"}, {"count": 4, "word": "man"}, {"count": 4, "word": "might"}, {"count": 4, "word": "miss"}] | word-count list | 811 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 89 | ngram types | 1701 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mr collins"}, {"count": 5, "n": 2, "ngram": "mr wickham"}, {"count": 5, "n": 2, "ngram": "the street"}, {"count": 4, "n": 2, "ngram": "mr denny"}, {"count": 4, "n": 2, "ngram": "mrs bennet"}, {"count": 4, "n": 2, "ngram": "the two"}, {"count": 3, "n": 3, "ngram": "one of the"}, {"count": 3, "n": 3, "ngram": "the two gentlemen"}, {"count": 3, "n": 2, "ngram": "a good"}, {"count": 3, "n": 2, "ngram": "and mr"}] | ngram-count list | 1701 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0432 | ratio | 811 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.2911 | score | 1701 |  |
| `readability.flesch_kincaid_grade` | 16.6305 | grade | 1701 |  |
| `readability.coleman_liau_index` | 10.3762 | grade | 1701 |  |
| `readability.automated_readability_index` | 18.2885 | grade | 1701 |  |
| `readability.smog_index` | 15.9845 | grade | 47 |  |
| `syntax.clause_marker_rate` | 9.6414 | markers/100 tokens | 1701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7625 | markers/100 tokens | 1701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2245 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5306 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0204 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8163 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.94 | tokens/100 tokens | 1701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVI.

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 154 | sentences | 154 |  |
| `sentence.length.mean` | 22.0584 | tokens/sentence | 154 |  |
| `sentence.length.median` | 18 | tokens/sentence | 154 |  |
| `sentence.length.stdev` | 18.7998 | tokens | 154 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.25, "p75": 27.0, "p90": 47.4} | tokens | 154 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 18, "16-20": 20, "21-25": 21, "26-30": 10, "31-40": 14, "41+": 21, "6-10": 33} | sentences | 154 |  |
| `sentence.length.cv` | 0.8523 | ratio | 154 |  |
| `paragraph.count` | 66 | paragraphs | 66 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 66 |  |
| `paragraph.word_count.mean` | 51.4697 | tokens/paragraph | 66 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6364 | ratio | 66 |  |
| `dialogue.character_ratio` | 0.5954 | ratio | 66 |  |
| `lexical.token_count` | 3397 | tokens | 3397 |  |
| `lexical.type_count` | 985 | types | 985 |  |
| `lexical.type_token_ratio` | 0.29 | ratio | 3397 |  |
| `lexical.mattr` | 0.8137 | ratio | 3397 |  |
| `lexical.mtld` | 93.5795 | tokens/factor | 3397 |  |
| `lexical.hapax_ratio` | 0.1843 | ratio | 3397 |  |
| `repetition.repeated_content_word_types` | 261 | types | 1520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 45, "word": "mr"}, {"count": 21, "word": "darcy"}, {"count": 18, "word": "elizabeth"}, {"count": 17, "word": "wickham"}, {"count": 11, "word": "man"}, {"count": 11, "word": "pride"}, {"count": 11, "word": "said"}, {"count": 10, "word": "much"}, {"count": 9, "word": "lady"}, {"count": 9, "word": "mrs"}, {"count": 9, "word": "philips"}, {"count": 9, "word": "will"}, {"count": 8, "word": "collins"}, {"count": 8, "word": "know"}, {"count": 8, "word": "nothing"}, {"count": 7, "word": "believe"}, {"count": 7, "word": "manner"}, {"count": 6, "word": "father"}, {"count": 6, "word": "friend"}, {"count": 6, "word": "given"}] | word-count list | 1520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 213 | ngram types | 3397 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "mr darcy"}, {"count": 10, "n": 2, "ngram": "mr wickham"}, {"count": 8, "n": 2, "ngram": "mr collins"}, {"count": 7, "n": 2, "ngram": "mrs philips"}, {"count": 5, "n": 2, "ngram": "de bourgh"}, {"count": 5, "n": 2, "ngram": "his father"}, {"count": 5, "n": 2, "ngram": "lady catherine"}, {"count": 4, "n": 3, "ngram": "late mr darcy"}, {"count": 4, "n": 3, "ngram": "the late mr"}, {"count": 4, "n": 2, "ngram": "elizabeth and"}] | ngram-count list | 3397 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0467 | ratio | 1520 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.9735 | score | 3396 |  |
| `readability.flesch_kincaid_grade` | 11.0912 | grade | 3396 |  |
| `readability.coleman_liau_index` | 8.8645 | grade | 3396 |  |
| `readability.automated_readability_index` | 10.9763 | grade | 3396 |  |
| `readability.smog_index` | 13.125 | grade | 146 |  |
| `syntax.clause_marker_rate` | 9.4495 | markers/100 tokens | 3397 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5914 | markers/100 tokens | 3397 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1688 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3701 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0649 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0455 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7922 | commas/sentence | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5013 | tokens/100 tokens | 3397 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVII.

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 26.1429 | tokens/sentence | 49 |  |
| `sentence.length.median` | 22 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 20.9713 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 6.8, "p25": 11.0, "p75": 34.0, "p90": 53.0} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 7, "16-20": 5, "21-25": 6, "26-30": 4, "31-40": 5, "41+": 10, "6-10": 8} | sentences | 49 |  |
| `sentence.length.cv` | 0.8022 | ratio | 49 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 2.8824 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 75.3529 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4706 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.3002 | ratio | 17 |  |
| `lexical.token_count` | 1281 | tokens | 1281 |  |
| `lexical.type_count` | 517 | types | 517 |  |
| `lexical.type_token_ratio` | 0.4036 | ratio | 1281 |  |
| `lexical.mattr` | 0.8263 | ratio | 1281 |  |
| `lexical.mtld` | 107.776 | tokens/factor | 1281 |  |
| `lexical.hapax_ratio` | 0.2771 | ratio | 1281 |  |
| `repetition.repeated_content_word_types` | 91 | types | 589 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "mr"}, {"count": 8, "word": "elizabeth"}, {"count": 7, "word": "ball"}, {"count": 7, "word": "think"}, {"count": 7, "word": "wickham"}, {"count": 6, "word": "jane"}, {"count": 5, "word": "much"}, {"count": 5, "word": "one"}, {"count": 4, "word": "evening"}, {"count": 4, "word": "invitation"}, {"count": 4, "word": "man"}, {"count": 4, "word": "netherfield"}, {"count": 4, "word": "two"}, {"count": 3, "word": "bingley"}, {"count": 3, "word": "bingley's"}, {"count": 3, "word": "collins"}, {"count": 3, "word": "consider"}, {"count": 3, "word": "dance"}, {"count": 3, "word": "darcy"}, {"count": 3, "word": "day"}] | word-count list | 589 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 52 | ngram types | 1281 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "mr wickham"}, {"count": 4, "n": 2, "ngram": "to think"}, {"count": 3, "n": 3, "ngram": "mr wickham and"}, {"count": 3, "n": 3, "ngram": "with mr wickham"}, {"count": 3, "n": 2, "ngram": "a ball"}, {"count": 3, "n": 2, "ngram": "and nothing"}, {"count": 3, "n": 2, "ngram": "man of"}, {"count": 3, "n": 2, "ngram": "mr bingley"}, {"count": 3, "n": 2, "ngram": "mr bingley's"}, {"count": 3, "n": 2, "ngram": "mr collins"}] | ngram-count list | 1281 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0374 | ratio | 589 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.1268 | score | 1281 |  |
| `readability.flesch_kincaid_grade` | 13.3253 | grade | 1281 |  |
| `readability.coleman_liau_index` | 9.6682 | grade | 1281 |  |
| `readability.automated_readability_index` | 13.7459 | grade | 1281 |  |
| `readability.smog_index` | 14.9213 | grade | 46 |  |
| `syntax.clause_marker_rate` | 9.5238 | markers/100 tokens | 1281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1374 | markers/100 tokens | 1281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2041 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5918 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0408 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0204 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.898 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.171 | tokens/100 tokens | 1281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVIII.

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 213 | sentences | 213 |  |
| `sentence.length.mean` | 24.4225 | tokens/sentence | 213 |  |
| `sentence.length.median` | 19 | tokens/sentence | 213 |  |
| `sentence.length.stdev` | 18.2983 | tokens | 213 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 9.0, "p75": 36.0, "p90": 47.8} | tokens | 213 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 26, "16-20": 25, "21-25": 26, "26-30": 11, "31-40": 22, "41+": 43, "6-10": 46} | sentences | 213 |  |
| `sentence.length.cv` | 0.7492 | ratio | 213 |  |
| `paragraph.count` | 83 | paragraphs | 83 |  |
| `paragraph.sentence_count.mean` | 2.5663 | sentences/paragraph | 83 |  |
| `paragraph.word_count.mean` | 62.6747 | tokens/paragraph | 83 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6506 | ratio | 83 |  |
| `dialogue.character_ratio` | 0.392 | ratio | 83 |  |
| `lexical.token_count` | 5202 | tokens | 5202 |  |
| `lexical.type_count` | 1279 | types | 1279 |  |
| `lexical.type_token_ratio` | 0.2459 | ratio | 5202 |  |
| `lexical.mattr` | 0.8313 | ratio | 5202 |  |
| `lexical.mtld` | 105.4215 | tokens/factor | 5202 |  |
| `lexical.hapax_ratio` | 0.1453 | ratio | 5202 |  |
| `repetition.repeated_content_word_types` | 420 | types | 2392 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 66, "word": "mr"}, {"count": 33, "word": "darcy"}, {"count": 25, "word": "elizabeth"}, {"count": 21, "word": "said"}, {"count": 19, "word": "bingley"}, {"count": 19, "word": "though"}, {"count": 16, "word": "wickham"}, {"count": 15, "word": "much"}, {"count": 15, "word": "say"}, {"count": 13, "word": "lady"}, {"count": 13, "word": "may"}, {"count": 13, "word": "must"}, {"count": 11, "word": "collins"}, {"count": 11, "word": "however"}, {"count": 11, "word": "make"}, {"count": 11, "word": "miss"}, {"count": 11, "word": "time"}, {"count": 11, "word": "will"}, {"count": 10, "word": "bennet"}, {"count": 10, "word": "jane"}] | word-count list | 2392 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 414 | ngram types | 5202 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 25, "n": 2, "ngram": "mr darcy"}, {"count": 11, "n": 2, "ngram": "mr collins"}, {"count": 11, "n": 2, "ngram": "to mr"}, {"count": 10, "n": 2, "ngram": "mr bingley"}, {"count": 10, "n": 2, "ngram": "to say"}, {"count": 8, "n": 2, "ngram": "to make"}, {"count": 7, "n": 2, "ngram": "bingley and"}, {"count": 7, "n": 2, "ngram": "mr darcy's"}, {"count": 7, "n": 2, "ngram": "mr wickham"}, {"count": 7, "n": 2, "ngram": "mrs bennet"}] | ngram-count list | 5202 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0414 | ratio | 2392 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.245 | score | 5201 |  |
| `readability.flesch_kincaid_grade` | 12.1861 | grade | 5201 |  |
| `readability.coleman_liau_index` | 9.1312 | grade | 5201 |  |
| `readability.automated_readability_index` | 12.5154 | grade | 5201 |  |
| `readability.smog_index` | 13.5722 | grade | 199 |  |
| `syntax.clause_marker_rate` | 9.2849 | markers/100 tokens | 5202 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3445 | markers/100 tokens | 5202 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1502 | ratio | 213 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.338 | ratio | 213 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.061 | ratio | 213 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0376 | ratio | 213 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.831 | commas/sentence | 213 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6724 | tokens/100 tokens | 5202 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIX.

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 80 | sentences | 80 |  |
| `sentence.length.mean` | 23.975 | tokens/sentence | 80 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 80 |  |
| `sentence.length.stdev` | 18.5432 | tokens | 80 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.75, "p75": 35.25, "p90": 51.4} | tokens | 80 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 5, "16-20": 8, "21-25": 14, "26-30": 5, "31-40": 11, "41+": 12, "6-10": 15} | sentences | 80 |  |
| `sentence.length.cv` | 0.7734 | ratio | 80 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 3.3333 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 79.9167 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.7864 | ratio | 24 |  |
| `lexical.token_count` | 1918 | tokens | 1918 |  |
| `lexical.type_count` | 655 | types | 655 |  |
| `lexical.type_token_ratio` | 0.3415 | ratio | 1918 |  |
| `lexical.mattr` | 0.8302 | ratio | 1918 |  |
| `lexical.mtld` | 108.1542 | tokens/factor | 1918 |  |
| `lexical.hapax_ratio` | 0.2195 | ratio | 1918 |  |
| `repetition.repeated_content_word_types` | 157 | types | 868 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "will"}, {"count": 11, "word": "collins"}, {"count": 11, "word": "may"}, {"count": 11, "word": "mr"}, {"count": 10, "word": "elizabeth"}, {"count": 9, "word": "must"}, {"count": 7, "word": "shall"}, {"count": 6, "word": "assure"}, {"count": 6, "word": "feelings"}, {"count": 6, "word": "honour"}, {"count": 6, "word": "make"}, {"count": 6, "word": "now"}, {"count": 6, "word": "said"}, {"count": 5, "word": "one"}, {"count": 5, "word": "soon"}, {"count": 5, "word": "time"}, {"count": 4, "word": "amiable"}, {"count": 4, "word": "away"}, {"count": 4, "word": "choose"}, {"count": 4, "word": "cried"}] | word-count list | 868 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 136 | ngram types | 1918 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "mr collins"}, {"count": 6, "n": 2, "ngram": "the honour"}, {"count": 5, "n": 3, "ngram": "the honour of"}, {"count": 5, "n": 2, "ngram": "assure you"}, {"count": 5, "n": 2, "ngram": "honour of"}, {"count": 5, "n": 2, "ngram": "you must"}, {"count": 4, "n": 2, "ngram": "as soon"}, {"count": 4, "n": 2, "ngram": "i shall"}, {"count": 4, "n": 2, "ngram": "it will"}, {"count": 4, "n": 2, "ngram": "will not"}] | ngram-count list | 1918 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0311 | ratio | 868 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.3299 | score | 1917 |  |
| `readability.flesch_kincaid_grade` | 12.4353 | grade | 1917 |  |
| `readability.coleman_liau_index` | 8.8351 | grade | 1917 |  |
| `readability.automated_readability_index` | 12.5063 | grade | 1917 |  |
| `readability.smog_index` | 14.0058 | grade | 72 |  |
| `syntax.clause_marker_rate` | 10.1147 | markers/100 tokens | 1918 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4745 | markers/100 tokens | 1918 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.175 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5625 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.025 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0375 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.025 | commas/sentence | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6163 | tokens/100 tokens | 1918 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XX.

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 90 | sentences | 90 |  |
| `sentence.length.mean` | 18.3778 | tokens/sentence | 90 |  |
| `sentence.length.median` | 12.5 | tokens/sentence | 90 |  |
| `sentence.length.stdev` | 15.4988 | tokens | 90 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 25.75, "p90": 36.4} | tokens | 90 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 16, "16-20": 6, "21-25": 8, "26-30": 4, "31-40": 11, "41+": 8, "6-10": 22} | sentences | 90 |  |
| `sentence.length.cv` | 0.8433 | ratio | 90 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 2.3077 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 42.4103 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5641 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.5484 | ratio | 39 |  |
| `lexical.token_count` | 1654 | tokens | 1654 |  |
| `lexical.type_count` | 564 | types | 564 |  |
| `lexical.type_token_ratio` | 0.341 | ratio | 1654 |  |
| `lexical.mattr` | 0.8213 | ratio | 1654 |  |
| `lexical.mtld` | 100.3694 | tokens/factor | 1654 |  |
| `lexical.hapax_ratio` | 0.2243 | ratio | 1654 |  |
| `repetition.repeated_content_word_types` | 116 | types | 744 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "mr"}, {"count": 16, "word": "collins"}, {"count": 15, "word": "bennet"}, {"count": 15, "word": "will"}, {"count": 10, "word": "lizzy"}, {"count": 10, "word": "mrs"}, {"count": 9, "word": "elizabeth"}, {"count": 8, "word": "never"}, {"count": 6, "word": "entered"}, {"count": 5, "word": "family"}, {"count": 5, "word": "husband"}, {"count": 5, "word": "know"}, {"count": 5, "word": "shall"}, {"count": 5, "word": "talking"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "come"}, {"count": 4, "word": "dear"}, {"count": 4, "word": "jane"}, {"count": 4, "word": "library"}, {"count": 4, "word": "marriage"}] | word-count list | 744 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 104 | ngram types | 1654 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "mr collins"}, {"count": 10, "n": 2, "ngram": "mrs bennet"}, {"count": 5, "n": 2, "ngram": "i will"}, {"count": 5, "n": 2, "ngram": "mr bennet"}, {"count": 5, "n": 2, "ngram": "will not"}, {"count": 4, "n": 3, "ngram": "mr collins and"}, {"count": 4, "n": 3, "ngram": "will not have"}, {"count": 4, "n": 2, "ngram": "collins and"}, {"count": 4, "n": 2, "ngram": "entered the"}, {"count": 4, "n": 2, "ngram": "her husband"}] | ngram-count list | 1654 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0538 | ratio | 744 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.0473 | score | 1654 |  |
| `readability.flesch_kincaid_grade` | 9.7554 | grade | 1654 |  |
| `readability.coleman_liau_index` | 8.318 | grade | 1654 |  |
| `readability.automated_readability_index` | 9.1498 | grade | 1654 |  |
| `readability.smog_index` | 12.1176 | grade | 82 |  |
| `syntax.clause_marker_rate` | 9.1294 | markers/100 tokens | 1654 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9903 | markers/100 tokens | 1654 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1222 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5556 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0778 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0333 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5778 | commas/sentence | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2092 | tokens/100 tokens | 1654 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXI.

Section ID: `s024`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 81 | sentences | 81 |  |
| `sentence.length.mean` | 24.8519 | tokens/sentence | 81 |  |
| `sentence.length.median` | 22 | tokens/sentence | 81 |  |
| `sentence.length.stdev` | 18.8051 | tokens | 81 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 35.0, "p90": 52.0} | tokens | 81 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 11, "16-20": 6, "21-25": 10, "26-30": 5, "31-40": 9, "41+": 17, "6-10": 13} | sentences | 81 |  |
| `sentence.length.cv` | 0.7567 | ratio | 81 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 2.5312 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 62.9062 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5625 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.5565 | ratio | 32 |  |
| `lexical.token_count` | 2013 | tokens | 2013 |  |
| `lexical.type_count` | 690 | types | 690 |  |
| `lexical.type_token_ratio` | 0.3428 | ratio | 2013 |  |
| `lexical.mattr` | 0.8336 | ratio | 2013 |  |
| `lexical.mtld` | 107.2891 | tokens/factor | 2013 |  |
| `lexical.hapax_ratio` | 0.231 | ratio | 2013 |  |
| `repetition.repeated_content_word_types` | 143 | types | 898 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "will"}, {"count": 12, "word": "jane"}, {"count": 12, "word": "miss"}, {"count": 10, "word": "bingley"}, {"count": 10, "word": "mr"}, {"count": 9, "word": "hope"}, {"count": 8, "word": "elizabeth"}, {"count": 7, "word": "darcy"}, {"count": 7, "word": "may"}, {"count": 6, "word": "brother"}, {"count": 6, "word": "leave"}, {"count": 6, "word": "said"}, {"count": 6, "word": "soon"}, {"count": 5, "word": "might"}, {"count": 5, "word": "must"}, {"count": 5, "word": "netherfield"}, {"count": 5, "word": "sister"}, {"count": 5, "word": "think"}, {"count": 5, "word": "town"}, {"count": 4, "word": "back"}] | word-count list | 898 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 101 | ngram types | 2013 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "miss bingley"}, {"count": 4, "n": 2, "ngram": "i will"}, {"count": 4, "n": 2, "ngram": "my dearest"}, {"count": 4, "n": 2, "ngram": "the hope"}, {"count": 4, "n": 2, "ngram": "to town"}, {"count": 4, "n": 2, "ngram": "will be"}, {"count": 4, "n": 2, "ngram": "will not"}, {"count": 3, "n": 3, "ngram": "in love with"}, {"count": 3, "n": 3, "ngram": "on the subject"}, {"count": 3, "n": 2, "ngram": "her brother"}] | ngram-count list | 2013 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0323 | ratio | 898 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.1666 | score | 2012 |  |
| `readability.flesch_kincaid_grade` | 12.1415 | grade | 2012 |  |
| `readability.coleman_liau_index` | 9.3081 | grade | 2012 |  |
| `readability.automated_readability_index` | 12.8146 | grade | 2012 |  |
| `readability.smog_index` | 13.7764 | grade | 76 |  |
| `syntax.clause_marker_rate` | 10.2832 | markers/100 tokens | 2013 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0671 | markers/100 tokens | 2013 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2099 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4938 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1111 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0123 | ratio | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6667 | commas/sentence | 81 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9374 | tokens/100 tokens | 2013 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXII.

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 70 | sentences | 70 |  |
| `sentence.length.mean` | 25.0714 | tokens/sentence | 70 |  |
| `sentence.length.median` | 22 | tokens/sentence | 70 |  |
| `sentence.length.stdev` | 17.1817 | tokens | 70 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 11.0, "p75": 36.0, "p90": 49.2} | tokens | 70 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 7, "16-20": 8, "21-25": 8, "26-30": 6, "31-40": 13, "41+": 11, "6-10": 9} | sentences | 70 |  |
| `sentence.length.cv` | 0.6853 | ratio | 70 |  |
| `paragraph.count` | 27 | paragraphs | 27 |  |
| `paragraph.sentence_count.mean` | 2.5926 | sentences/paragraph | 27 |  |
| `paragraph.word_count.mean` | 65 | tokens/paragraph | 27 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3704 | ratio | 27 |  |
| `dialogue.character_ratio` | 0.2103 | ratio | 27 |  |
| `lexical.token_count` | 1755 | tokens | 1755 |  |
| `lexical.type_count` | 634 | types | 634 |  |
| `lexical.type_token_ratio` | 0.3613 | ratio | 1755 |  |
| `lexical.mattr` | 0.8532 | ratio | 1755 |  |
| `lexical.mtld` | 124.4589 | tokens/factor | 1755 |  |
| `lexical.hapax_ratio` | 0.237 | ratio | 1755 |  |
| `repetition.repeated_content_word_types` | 139 | types | 817 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "mr"}, {"count": 10, "word": "elizabeth"}, {"count": 9, "word": "collins"}, {"count": 8, "word": "charlotte"}, {"count": 8, "word": "lucas"}, {"count": 8, "word": "must"}, {"count": 6, "word": "collins's"}, {"count": 6, "word": "miss"}, {"count": 6, "word": "much"}, {"count": 6, "word": "though"}, {"count": 6, "word": "time"}, {"count": 5, "word": "bennet"}, {"count": 5, "word": "dear"}, {"count": 5, "word": "happiness"}, {"count": 5, "word": "sir"}, {"count": 5, "word": "soon"}, {"count": 4, "word": "day"}, {"count": 4, "word": "family"}, {"count": 4, "word": "felt"}, {"count": 4, "word": "friend"}] | word-count list | 817 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 82 | ngram types | 1755 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mr collins"}, {"count": 6, "n": 2, "ngram": "mr collins's"}, {"count": 6, "n": 2, "ngram": "must be"}, {"count": 5, "n": 2, "ngram": "miss lucas"}, {"count": 5, "n": 2, "ngram": "my dear"}, {"count": 4, "n": 2, "ngram": "of mr"}, {"count": 3, "n": 3, "ngram": "of mr collins's"}, {"count": 3, "n": 3, "ngram": "of the family"}, {"count": 3, "n": 2, "ngram": "and though"}, {"count": 3, "n": 2, "ngram": "the day"}] | ngram-count list | 1755 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0171 | ratio | 817 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.1686 | score | 1753 |  |
| `readability.flesch_kincaid_grade` | 14.3405 | grade | 1753 |  |
| `readability.coleman_liau_index` | 10.4067 | grade | 1753 |  |
| `readability.automated_readability_index` | 15.2161 | grade | 1753 |  |
| `readability.smog_index` | 15.3046 | grade | 59 |  |
| `syntax.clause_marker_rate` | 10.3704 | markers/100 tokens | 1755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6724 | markers/100 tokens | 1755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2857 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5143 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0429 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0286 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5714 | commas/sentence | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9373 | tokens/100 tokens | 1755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIII.

Section ID: `s026`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 62 | sentences | 62 |  |
| `sentence.length.mean` | 26.1613 | tokens/sentence | 62 |  |
| `sentence.length.median` | 22 | tokens/sentence | 62 |  |
| `sentence.length.stdev` | 21.7606 | tokens | 62 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 9.25, "p75": 36.75, "p90": 50.9} | tokens | 62 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 9, "16-20": 1, "21-25": 5, "26-30": 6, "31-40": 8, "41+": 14, "6-10": 14} | sentences | 62 |  |
| `sentence.length.cv` | 0.8318 | ratio | 62 |  |
| `paragraph.count` | 29 | paragraphs | 29 |  |
| `paragraph.sentence_count.mean` | 2.1379 | sentences/paragraph | 29 |  |
| `paragraph.word_count.mean` | 55.931 | tokens/paragraph | 29 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3448 | ratio | 29 |  |
| `dialogue.character_ratio` | 0.1102 | ratio | 29 |  |
| `lexical.token_count` | 1622 | tokens | 1622 |  |
| `lexical.type_count` | 591 | types | 591 |  |
| `lexical.type_token_ratio` | 0.3644 | ratio | 1622 |  |
| `lexical.mattr` | 0.8284 | ratio | 1622 |  |
| `lexical.mtld` | 98.7289 | tokens/factor | 1622 |  |
| `lexical.hapax_ratio` | 0.2503 | ratio | 1622 |  |
| `repetition.repeated_content_word_types` | 113 | types | 754 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "mr"}, {"count": 12, "word": "bennet"}, {"count": 10, "word": "elizabeth"}, {"count": 10, "word": "lucas"}, {"count": 9, "word": "mrs"}, {"count": 8, "word": "collins"}, {"count": 7, "word": "charlotte"}, {"count": 6, "word": "day"}, {"count": 6, "word": "happiness"}, {"count": 6, "word": "jane"}, {"count": 6, "word": "longbourn"}, {"count": 6, "word": "might"}, {"count": 6, "word": "much"}, {"count": 6, "word": "sir"}, {"count": 5, "word": "away"}, {"count": 5, "word": "never"}, {"count": 5, "word": "william"}, {"count": 4, "word": "daughter"}, {"count": 4, "word": "house"}, {"count": 4, "word": "match"}] | word-count list | 754 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 86 | ngram types | 1622 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "mr collins"}, {"count": 8, "n": 2, "ngram": "mrs bennet"}, {"count": 5, "n": 2, "ngram": "sir william"}, {"count": 4, "n": 2, "ngram": "mr bennet"}, {"count": 4, "n": 2, "ngram": "the match"}, {"count": 3, "n": 3, "ngram": "mrs bennet and"}, {"count": 3, "n": 2, "ngram": "at longbourn"}, {"count": 3, "n": 2, "ngram": "bennet and"}, {"count": 3, "n": 2, "ngram": "bennet was"}, {"count": 3, "n": 2, "ngram": "her mother"}] | ngram-count list | 1622 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0345 | ratio | 754 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.0848 | score | 1622 |  |
| `readability.flesch_kincaid_grade` | 13.748 | grade | 1622 |  |
| `readability.coleman_liau_index` | 10.316 | grade | 1622 |  |
| `readability.automated_readability_index` | 14.7902 | grade | 1622 |  |
| `readability.smog_index` | 14.5035 | grade | 56 |  |
| `syntax.clause_marker_rate` | 9.7411 | markers/100 tokens | 1622 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5623 | markers/100 tokens | 1622 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1613 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6613 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0645 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0645 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6613 | commas/sentence | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4797 | tokens/100 tokens | 1622 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIV.

Section ID: `s027`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 102 | sentences | 102 |  |
| `sentence.length.mean` | 18.9216 | tokens/sentence | 102 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 102 |  |
| `sentence.length.stdev` | 14.5795 | tokens | 102 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.25, "p75": 27.0, "p90": 39.9} | tokens | 102 |  |
| `sentence.length.histogram` | {"0-5": 16, "11-15": 16, "16-20": 21, "21-25": 3, "26-30": 5, "31-40": 12, "41+": 10, "6-10": 19} | sentences | 102 |  |
| `sentence.length.cv` | 0.7705 | ratio | 102 |  |
| `paragraph.count` | 33 | paragraphs | 33 |  |
| `paragraph.sentence_count.mean` | 3.0909 | sentences/paragraph | 33 |  |
| `paragraph.word_count.mean` | 58.4848 | tokens/paragraph | 33 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5758 | ratio | 33 |  |
| `dialogue.character_ratio` | 0.5732 | ratio | 33 |  |
| `lexical.token_count` | 1930 | tokens | 1930 |  |
| `lexical.type_count` | 643 | types | 643 |  |
| `lexical.type_token_ratio` | 0.3332 | ratio | 1930 |  |
| `lexical.mattr` | 0.8194 | ratio | 1930 |  |
| `lexical.mtld` | 99.3507 | tokens/factor | 1930 |  |
| `lexical.hapax_ratio` | 0.2093 | ratio | 1930 |  |
| `repetition.repeated_content_word_types` | 155 | types | 877 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "mr"}, {"count": 12, "word": "think"}, {"count": 11, "word": "jane"}, {"count": 11, "word": "may"}, {"count": 9, "word": "elizabeth"}, {"count": 9, "word": "must"}, {"count": 8, "word": "will"}, {"count": 7, "word": "wish"}, {"count": 6, "word": "happiness"}, {"count": 6, "word": "miss"}, {"count": 6, "word": "nothing"}, {"count": 6, "word": "now"}, {"count": 5, "word": "always"}, {"count": 5, "word": "bennet"}, {"count": 5, "word": "darcy"}, {"count": 5, "word": "day"}, {"count": 5, "word": "dear"}, {"count": 5, "word": "little"}, {"count": 5, "word": "man"}, {"count": 5, "word": "one"}] | word-count list | 877 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 95 | ngram types | 1930 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "may be"}, {"count": 5, "n": 2, "ngram": "to think"}, {"count": 4, "n": 2, "ngram": "must be"}, {"count": 4, "n": 2, "ngram": "my dear"}, {"count": 4, "n": 2, "ngram": "try to"}, {"count": 3, "n": 3, "ngram": "they may wish"}, {"count": 3, "n": 3, "ngram": "we must not"}, {"count": 3, "n": 2, "ngram": "her brother's"}, {"count": 3, "n": 2, "ngram": "her sister's"}, {"count": 3, "n": 2, "ngram": "may wish"}] | ngram-count list | 1930 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0456 | ratio | 877 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.2251 | score | 1930 |  |
| `readability.flesch_kincaid_grade` | 9.4727 | grade | 1930 |  |
| `readability.coleman_liau_index` | 8.6299 | grade | 1930 |  |
| `readability.automated_readability_index` | 9.1897 | grade | 1930 |  |
| `readability.smog_index` | 12.013 | grade | 98 |  |
| `syntax.clause_marker_rate` | 9.1192 | markers/100 tokens | 1930 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.886 | markers/100 tokens | 1930 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1569 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4608 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.049 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0196 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2941 | commas/sentence | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.399 | tokens/100 tokens | 1930 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXV.

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 78 | sentences | 78 |  |
| `sentence.length.mean` | 19.6795 | tokens/sentence | 78 |  |
| `sentence.length.median` | 16 | tokens/sentence | 78 |  |
| `sentence.length.stdev` | 13.7519 | tokens | 78 |  |
| `sentence.length.percentiles` | {"p10": 5.7, "p25": 8.25, "p75": 27.0, "p90": 42.3} | tokens | 78 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 14, "16-20": 10, "21-25": 5, "26-30": 10, "31-40": 6, "41+": 9, "6-10": 16} | sentences | 78 |  |
| `sentence.length.cv` | 0.6988 | ratio | 78 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 59.0385 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4231 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.4032 | ratio | 26 |  |
| `lexical.token_count` | 1535 | tokens | 1535 |  |
| `lexical.type_count` | 572 | types | 572 |  |
| `lexical.type_token_ratio` | 0.3726 | ratio | 1535 |  |
| `lexical.mattr` | 0.8316 | ratio | 1535 |  |
| `lexical.mtld` | 107.152 | tokens/factor | 1535 |  |
| `lexical.hapax_ratio` | 0.2534 | ratio | 1535 |  |
| `repetition.repeated_content_word_types` | 108 | types | 701 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "mr"}, {"count": 12, "word": "mrs"}, {"count": 8, "word": "jane"}, {"count": 8, "word": "love"}, {"count": 8, "word": "will"}, {"count": 7, "word": "gardiner"}, {"count": 7, "word": "sister"}, {"count": 6, "word": "might"}, {"count": 6, "word": "part"}, {"count": 6, "word": "think"}, {"count": 5, "word": "bennet"}, {"count": 5, "word": "elizabeth"}, {"count": 5, "word": "little"}, {"count": 5, "word": "longbourn"}, {"count": 5, "word": "man"}, {"count": 5, "word": "time"}, {"count": 5, "word": "without"}, {"count": 5, "word": "young"}, {"count": 4, "word": "darcy"}, {"count": 4, "word": "made"}] | word-count list | 701 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1535 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "mrs gardiner"}, {"count": 5, "n": 2, "ngram": "part of"}, {"count": 4, "n": 2, "ngram": "in love"}, {"count": 4, "n": 2, "ngram": "mrs bennet"}, {"count": 3, "n": 3, "ngram": "i am sorry"}, {"count": 3, "n": 3, "ngram": "mrs bennet had"}, {"count": 3, "n": 3, "ngram": "on the subject"}, {"count": 3, "n": 2, "ngram": "am sorry"}, {"count": 3, "n": 2, "ngram": "at longbourn"}, {"count": 3, "n": 2, "ngram": "bennet had"}] | ngram-count list | 1535 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0314 | ratio | 701 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.8877 | score | 1534 |  |
| `readability.flesch_kincaid_grade` | 10.4131 | grade | 1534 |  |
| `readability.coleman_liau_index` | 9.1635 | grade | 1534 |  |
| `readability.automated_readability_index` | 10.4665 | grade | 1534 |  |
| `readability.smog_index` | 13.0006 | grade | 71 |  |
| `syntax.clause_marker_rate` | 10.228 | markers/100 tokens | 1535 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.886 | markers/100 tokens | 1535 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0769 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5128 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0897 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0769 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6667 | commas/sentence | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5635 | tokens/100 tokens | 1535 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVI.

Section ID: `s029`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 19.8136 | tokens/sentence | 118 |  |
| `sentence.length.median` | 15 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 14.3497 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 9.0, "p75": 27.75, "p90": 36.3} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 27, "16-20": 8, "21-25": 11, "26-30": 9, "31-40": 17, "41+": 10, "6-10": 27} | sentences | 118 |  |
| `sentence.length.cv` | 0.7242 | ratio | 118 |  |
| `paragraph.count` | 33 | paragraphs | 33 |  |
| `paragraph.sentence_count.mean` | 3.5758 | sentences/paragraph | 33 |  |
| `paragraph.word_count.mean` | 70.8485 | tokens/paragraph | 33 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5455 | ratio | 33 |  |
| `dialogue.character_ratio` | 0.3636 | ratio | 33 |  |
| `lexical.token_count` | 2338 | tokens | 2338 |  |
| `lexical.type_count` | 711 | types | 711 |  |
| `lexical.type_token_ratio` | 0.3041 | ratio | 2338 |  |
| `lexical.mattr` | 0.8269 | ratio | 2338 |  |
| `lexical.mtld` | 94.7991 | tokens/factor | 2338 |  |
| `lexical.hapax_ratio` | 0.195 | ratio | 2338 |  |
| `repetition.repeated_content_word_types` | 170 | types | 999 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "will"}, {"count": 17, "word": "elizabeth"}, {"count": 10, "word": "see"}, {"count": 9, "word": "mr"}, {"count": 8, "word": "every"}, {"count": 8, "word": "miss"}, {"count": 8, "word": "say"}, {"count": 7, "word": "aunt"}, {"count": 7, "word": "jane"}, {"count": 7, "word": "now"}, {"count": 7, "word": "think"}, {"count": 7, "word": "though"}, {"count": 6, "word": "dear"}, {"count": 6, "word": "letter"}, {"count": 6, "word": "love"}, {"count": 6, "word": "must"}, {"count": 6, "word": "shall"}, {"count": 6, "word": "sister"}, {"count": 6, "word": "visit"}, {"count": 6, "word": "well"}] | word-count list | 999 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 135 | ngram types | 2338 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "i will"}, {"count": 5, "n": 2, "ngram": "in love"}, {"count": 5, "n": 2, "ngram": "my dear"}, {"count": 5, "n": 2, "ngram": "to say"}, {"count": 5, "n": 2, "ngram": "will be"}, {"count": 4, "n": 3, "ngram": "i am sure"}, {"count": 4, "n": 2, "ngram": "am sure"}, {"count": 4, "n": 2, "ngram": "as well"}, {"count": 4, "n": 2, "ngram": "i hope"}, {"count": 4, "n": 2, "ngram": "it will"}] | ngram-count list | 2338 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.032 | ratio | 999 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.9343 | score | 2338 |  |
| `readability.flesch_kincaid_grade` | 9.7139 | grade | 2338 |  |
| `readability.coleman_liau_index` | 7.9519 | grade | 2338 |  |
| `readability.automated_readability_index` | 9.253 | grade | 2338 |  |
| `readability.smog_index` | 12.1373 | grade | 111 |  |
| `syntax.clause_marker_rate` | 10.3507 | markers/100 tokens | 2338 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.876 | markers/100 tokens | 2338 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1356 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4237 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0169 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0085 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5593 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5825 | tokens/100 tokens | 2338 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVII.

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 66 | sentences | 66 |  |
| `sentence.length.mean` | 19.1515 | tokens/sentence | 66 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 66 |  |
| `sentence.length.stdev` | 16.3329 | tokens | 66 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 9.0, "p75": 24.5, "p90": 38.0} | tokens | 66 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 10, "16-20": 12, "21-25": 5, "26-30": 3, "31-40": 9, "41+": 4, "6-10": 16} | sentences | 66 |  |
| `sentence.length.cv` | 0.8528 | ratio | 66 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 2.5385 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 48.6154 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5769 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.3825 | ratio | 26 |  |
| `lexical.token_count` | 1264 | tokens | 1264 |  |
| `lexical.type_count` | 529 | types | 529 |  |
| `lexical.type_token_ratio` | 0.4185 | ratio | 1264 |  |
| `lexical.mattr` | 0.8213 | ratio | 1264 |  |
| `lexical.mtld` | 100.4404 | tokens/factor | 1264 |  |
| `lexical.hapax_ratio` | 0.2888 | ratio | 1264 |  |
| `repetition.repeated_content_word_types` | 84 | types | 581 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "elizabeth"}, {"count": 8, "word": "shall"}, {"count": 7, "word": "first"}, {"count": 6, "word": "girl"}, {"count": 4, "word": "aunt"}, {"count": 4, "word": "dear"}, {"count": 4, "word": "jane"}, {"count": 4, "word": "know"}, {"count": 4, "word": "little"}, {"count": 4, "word": "mercenary"}, {"count": 4, "word": "miss"}, {"count": 4, "word": "think"}, {"count": 4, "word": "will"}, {"count": 3, "word": "agreeable"}, {"count": 3, "word": "always"}, {"count": 3, "word": "gardiner"}, {"count": 3, "word": "give"}, {"count": 3, "word": "going"}, {"count": 3, "word": "greater"}, {"count": 3, "word": "long"}] | word-count list | 581 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 41 | ngram types | 1264 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "the first to"}, {"count": 3, "n": 2, "ngram": "first to"}, {"count": 3, "n": 2, "ngram": "mrs gardiner"}, {"count": 3, "n": 2, "ngram": "my dear"}, {"count": 3, "n": 2, "ngram": "of girl"}, {"count": 3, "n": 2, "ngram": "opinion of"}, {"count": 3, "n": 2, "ngram": "the first"}, {"count": 3, "n": 2, "ngram": "to think"}, {"count": 2, "n": 3, "ngram": "in gracechurch street"}, {"count": 2, "n": 3, "ngram": "man who has"}] | ngram-count list | 1264 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0379 | ratio | 581 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.5785 | score | 1264 |  |
| `readability.flesch_kincaid_grade` | 9.6547 | grade | 1264 |  |
| `readability.coleman_liau_index` | 9.2591 | grade | 1264 |  |
| `readability.automated_readability_index` | 9.8564 | grade | 1264 |  |
| `readability.smog_index` | 12.2332 | grade | 63 |  |
| `syntax.clause_marker_rate` | 10.443 | markers/100 tokens | 1264 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6677 | markers/100 tokens | 1264 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1212 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6364 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1212 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0455 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6212 | commas/sentence | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9494 | tokens/100 tokens | 1264 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVIII.

Section ID: `s031`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 71 | sentences | 71 |  |
| `sentence.length.mean` | 20.7887 | tokens/sentence | 71 |  |
| `sentence.length.median` | 15 | tokens/sentence | 71 |  |
| `sentence.length.stdev` | 15.9858 | tokens | 71 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 30.0, "p90": 45.0} | tokens | 71 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 11, "16-20": 6, "21-25": 7, "26-30": 4, "31-40": 8, "41+": 10, "6-10": 17} | sentences | 71 |  |
| `sentence.length.cv` | 0.769 | ratio | 71 |  |
| `paragraph.count` | 27 | paragraphs | 27 |  |
| `paragraph.sentence_count.mean` | 2.6296 | sentences/paragraph | 27 |  |
| `paragraph.word_count.mean` | 54.6667 | tokens/paragraph | 27 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4074 | ratio | 27 |  |
| `dialogue.character_ratio` | 0.222 | ratio | 27 |  |
| `lexical.token_count` | 1476 | tokens | 1476 |  |
| `lexical.type_count` | 574 | types | 574 |  |
| `lexical.type_token_ratio` | 0.3889 | ratio | 1476 |  |
| `lexical.mattr` | 0.8184 | ratio | 1476 |  |
| `lexical.mtld` | 102.5541 | tokens/factor | 1476 |  |
| `lexical.hapax_ratio` | 0.2724 | ratio | 1476 |  |
| `repetition.repeated_content_word_types` | 103 | types | 696 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "charlotte"}, {"count": 12, "word": "elizabeth"}, {"count": 10, "word": "collins"}, {"count": 9, "word": "every"}, {"count": 9, "word": "mr"}, {"count": 7, "word": "garden"}, {"count": 7, "word": "house"}, {"count": 7, "word": "lady"}, {"count": 7, "word": "well"}, {"count": 7, "word": "will"}, {"count": 6, "word": "catherine"}, {"count": 5, "word": "ladies"}, {"count": 5, "word": "rosings"}, {"count": 5, "word": "said"}, {"count": 5, "word": "walk"}, {"count": 4, "word": "bourgh"}, {"count": 4, "word": "de"}, {"count": 4, "word": "dear"}, {"count": 4, "word": "gate"}, {"count": 4, "word": "make"}] | word-count list | 696 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1476 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mr collins"}, {"count": 6, "n": 2, "ngram": "lady catherine"}, {"count": 5, "n": 2, "ngram": "the house"}, {"count": 4, "n": 2, "ngram": "de bourgh"}, {"count": 4, "n": 2, "ngram": "my dear"}, {"count": 4, "n": 2, "ngram": "the garden"}, {"count": 4, "n": 2, "ngram": "the ladies"}, {"count": 3, "n": 3, "ngram": "miss de bourgh"}, {"count": 3, "n": 3, "ngram": "mr collins and"}, {"count": 3, "n": 3, "ngram": "when mr collins"}] | ngram-count list | 1476 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0359 | ratio | 696 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.876 | score | 1474 |  |
| `readability.flesch_kincaid_grade` | 11.1387 | grade | 1474 |  |
| `readability.coleman_liau_index` | 9.5385 | grade | 1474 |  |
| `readability.automated_readability_index` | 11.5784 | grade | 1474 |  |
| `readability.smog_index` | 12.9977 | grade | 63 |  |
| `syntax.clause_marker_rate` | 9.2818 | markers/100 tokens | 1476 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7263 | markers/100 tokens | 1476 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1972 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.493 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0282 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0563 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5775 | commas/sentence | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.626 | tokens/100 tokens | 1476 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIX.

Section ID: `s032`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 125 | sentences | 125 |  |
| `sentence.length.mean` | 19.088 | tokens/sentence | 125 |  |
| `sentence.length.median` | 14 | tokens/sentence | 125 |  |
| `sentence.length.stdev` | 15.5435 | tokens | 125 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 28.0, "p90": 43.6} | tokens | 125 |  |
| `sentence.length.histogram` | {"0-5": 21, "11-15": 18, "16-20": 15, "21-25": 9, "26-30": 6, "31-40": 12, "41+": 16, "6-10": 28} | sentences | 125 |  |
| `sentence.length.cv` | 0.8143 | ratio | 125 |  |
| `paragraph.count` | 44 | paragraphs | 44 |  |
| `paragraph.sentence_count.mean` | 2.8409 | sentences/paragraph | 44 |  |
| `paragraph.word_count.mean` | 54.2273 | tokens/paragraph | 44 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5909 | ratio | 44 |  |
| `dialogue.character_ratio` | 0.3206 | ratio | 44 |  |
| `lexical.token_count` | 2386 | tokens | 2386 |  |
| `lexical.type_count` | 780 | types | 780 |  |
| `lexical.type_token_ratio` | 0.3269 | ratio | 2386 |  |
| `lexical.mattr` | 0.8328 | ratio | 2386 |  |
| `lexical.mtld` | 109.8077 | tokens/factor | 2386 |  |
| `lexical.hapax_ratio` | 0.2062 | ratio | 2386 |  |
| `repetition.repeated_content_word_types` | 199 | types | 1117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "lady"}, {"count": 19, "word": "catherine"}, {"count": 14, "word": "collins"}, {"count": 13, "word": "mr"}, {"count": 12, "word": "elizabeth"}, {"count": 12, "word": "mrs"}, {"count": 9, "word": "miss"}, {"count": 9, "word": "much"}, {"count": 9, "word": "said"}, {"count": 9, "word": "sir"}, {"count": 7, "word": "de"}, {"count": 7, "word": "governess"}, {"count": 7, "word": "without"}, {"count": 6, "word": "every"}, {"count": 6, "word": "jenkinson"}, {"count": 6, "word": "little"}, {"count": 6, "word": "many"}, {"count": 6, "word": "nothing"}, {"count": 6, "word": "sisters"}, {"count": 6, "word": "william"}] | word-count list | 1117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 137 | ngram types | 2386 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 19, "n": 2, "ngram": "lady catherine"}, {"count": 8, "n": 2, "ngram": "mr collins"}, {"count": 6, "n": 2, "ngram": "mrs collins"}, {"count": 6, "n": 2, "ngram": "mrs jenkinson"}, {"count": 6, "n": 2, "ngram": "sir william"}, {"count": 5, "n": 2, "ngram": "de bourgh"}, {"count": 5, "n": 2, "ngram": "miss de"}, {"count": 4, "n": 3, "ngram": "miss de bourgh"}, {"count": 4, "n": 2, "ngram": "a governess"}, {"count": 4, "n": 2, "ngram": "her ladyship"}] | ngram-count list | 2386 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0304 | ratio | 1117 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.4665 | score | 2386 |  |
| `readability.flesch_kincaid_grade` | 10.0032 | grade | 2386 |  |
| `readability.coleman_liau_index` | 9.4004 | grade | 2386 |  |
| `readability.automated_readability_index` | 9.818 | grade | 2386 |  |
| `readability.smog_index` | 12.6629 | grade | 121 |  |
| `syntax.clause_marker_rate` | 9.9329 | markers/100 tokens | 2386 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3168 | markers/100 tokens | 2386 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.168 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.496 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.136 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.048 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.344 | commas/sentence | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7603 | tokens/100 tokens | 2386 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXX.

Section ID: `s033`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 29.0465 | tokens/sentence | 43 |  |
| `sentence.length.median` | 23 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 25.8717 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 2.4, "p25": 9.5, "p75": 44.0, "p90": 58.0} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 5, "16-20": 3, "21-25": 2, "26-30": 5, "31-40": 2, "41+": 13, "6-10": 6} | sentences | 43 |  |
| `sentence.length.cv` | 0.8907 | ratio | 43 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 2.0476 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 59.4762 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2381 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.0393 | ratio | 21 |  |
| `lexical.token_count` | 1249 | tokens | 1249 |  |
| `lexical.type_count` | 487 | types | 487 |  |
| `lexical.type_token_ratio` | 0.3899 | ratio | 1249 |  |
| `lexical.mattr` | 0.8353 | ratio | 1249 |  |
| `lexical.mtld` | 114.2733 | tokens/factor | 1249 |  |
| `lexical.hapax_ratio` | 0.2626 | ratio | 1249 |  |
| `repetition.repeated_content_word_types` | 91 | types | 588 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "mr"}, {"count": 9, "word": "collins"}, {"count": 9, "word": "elizabeth"}, {"count": 7, "word": "soon"}, {"count": 6, "word": "never"}, {"count": 6, "word": "room"}, {"count": 5, "word": "charlotte"}, {"count": 5, "word": "family"}, {"count": 5, "word": "lady"}, {"count": 5, "word": "rosings"}, {"count": 5, "word": "time"}, {"count": 4, "word": "darcy"}, {"count": 4, "word": "gentlemen"}, {"count": 4, "word": "great"}, {"count": 4, "word": "illustration"}, {"count": 4, "word": "might"}, {"count": 4, "word": "miss"}, {"count": 4, "word": "one"}, {"count": 4, "word": "passed"}, {"count": 4, "word": "went"}] | word-count list | 588 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 55 | ngram types | 1249 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "mr collins"}, {"count": 4, "n": 2, "ngram": "mr darcy"}, {"count": 3, "n": 2, "ngram": "colonel fitzwilliam"}, {"count": 3, "n": 2, "ngram": "for mr"}, {"count": 3, "n": 2, "ngram": "he never"}, {"count": 3, "n": 2, "ngram": "lady catherine"}, {"count": 3, "n": 2, "ngram": "might be"}, {"count": 3, "n": 2, "ngram": "sir william"}, {"count": 3, "n": 2, "ngram": "the gentlemen"}, {"count": 3, "n": 2, "ngram": "the room"}] | ngram-count list | 1249 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0119 | ratio | 588 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 37.1072 | score | 1248 |  |
| `readability.flesch_kincaid_grade` | 18.0848 | grade | 1248 |  |
| `readability.coleman_liau_index` | 10.6456 | grade | 1248 |  |
| `readability.automated_readability_index` | 20.4715 | grade | 1248 |  |
| `readability.smog_index` | 16.7411 | grade | 31 |  |
| `syntax.clause_marker_rate` | 10.3283 | markers/100 tokens | 1249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0833 | markers/100 tokens | 1249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2093 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6047 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0233 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1395 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6813 | tokens/100 tokens | 1249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXI.

Section ID: `s034`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 83 | sentences | 83 |  |
| `sentence.length.mean` | 18.7831 | tokens/sentence | 83 |  |
| `sentence.length.median` | 14 | tokens/sentence | 83 |  |
| `sentence.length.stdev` | 16.0894 | tokens | 83 |  |
| `sentence.length.percentiles` | {"p10": 5.2, "p25": 8.5, "p75": 22.0, "p90": 35.8} | tokens | 83 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 14, "16-20": 12, "21-25": 11, "26-30": 4, "31-40": 4, "41+": 8, "6-10": 21} | sentences | 83 |  |
| `sentence.length.cv` | 0.8566 | ratio | 83 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 2.5938 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 48.7188 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5938 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.557 | ratio | 32 |  |
| `lexical.token_count` | 1559 | tokens | 1559 |  |
| `lexical.type_count` | 544 | types | 544 |  |
| `lexical.type_token_ratio` | 0.3489 | ratio | 1559 |  |
| `lexical.mattr` | 0.832 | ratio | 1559 |  |
| `lexical.mtld` | 111.6837 | tokens/factor | 1559 |  |
| `lexical.hapax_ratio` | 0.2181 | ratio | 1559 |  |
| `repetition.repeated_content_word_types` | 119 | types | 696 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "darcy"}, {"count": 12, "word": "said"}, {"count": 10, "word": "lady"}, {"count": 9, "word": "elizabeth"}, {"count": 9, "word": "fitzwilliam"}, {"count": 8, "word": "colonel"}, {"count": 7, "word": "catherine"}, {"count": 7, "word": "mr"}, {"count": 7, "word": "much"}, {"count": 6, "word": "hear"}, {"count": 6, "word": "music"}, {"count": 6, "word": "play"}, {"count": 6, "word": "well"}, {"count": 6, "word": "will"}, {"count": 5, "word": "know"}, {"count": 5, "word": "miss"}, {"count": 5, "word": "shall"}, {"count": 4, "word": "better"}, {"count": 4, "word": "instrument"}, {"count": 4, "word": "never"}] | word-count list | 696 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 73 | ngram types | 1559 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "colonel fitzwilliam"}, {"count": 7, "n": 2, "ngram": "lady catherine"}, {"count": 7, "n": 2, "ngram": "mr darcy"}, {"count": 4, "n": 2, "ngram": "of music"}, {"count": 3, "n": 2, "ngram": "and said"}, {"count": 3, "n": 2, "ngram": "miss bennet"}, {"count": 3, "n": 2, "ngram": "my fingers"}, {"count": 3, "n": 2, "ngram": "so well"}, {"count": 3, "n": 2, "ngram": "talking of"}, {"count": 3, "n": 2, "ngram": "to hear"}] | ngram-count list | 1559 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0374 | ratio | 696 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.5744 | score | 1559 |  |
| `readability.flesch_kincaid_grade` | 9.6363 | grade | 1559 |  |
| `readability.coleman_liau_index` | 8.585 | grade | 1559 |  |
| `readability.automated_readability_index` | 9.2828 | grade | 1559 |  |
| `readability.smog_index` | 12.2539 | grade | 78 |  |
| `syntax.clause_marker_rate` | 8.916 | markers/100 tokens | 1559 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2335 | markers/100 tokens | 1559 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0964 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4578 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0964 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0241 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.494 | commas/sentence | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5394 | tokens/100 tokens | 1559 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXII.

Section ID: `s035`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 69 | sentences | 69 |  |
| `sentence.length.mean` | 21.913 | tokens/sentence | 69 |  |
| `sentence.length.median` | 17 | tokens/sentence | 69 |  |
| `sentence.length.stdev` | 17.1208 | tokens | 69 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 29.0, "p90": 40.4} | tokens | 69 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 10, "16-20": 12, "21-25": 5, "26-30": 7, "31-40": 9, "41+": 7, "6-10": 7} | sentences | 69 |  |
| `sentence.length.cv` | 0.7813 | ratio | 69 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 1.9714 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 43.2 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4857 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.371 | ratio | 35 |  |
| `lexical.token_count` | 1512 | tokens | 1512 |  |
| `lexical.type_count` | 532 | types | 532 |  |
| `lexical.type_token_ratio` | 0.3519 | ratio | 1512 |  |
| `lexical.mattr` | 0.8326 | ratio | 1512 |  |
| `lexical.mtld` | 107.0601 | tokens/factor | 1512 |  |
| `lexical.hapax_ratio` | 0.211 | ratio | 1512 |  |
| `repetition.repeated_content_word_types` | 138 | types | 686 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "mr"}, {"count": 10, "word": "elizabeth"}, {"count": 8, "word": "collins"}, {"count": 8, "word": "darcy"}, {"count": 6, "word": "distance"}, {"count": 6, "word": "must"}, {"count": 5, "word": "family"}, {"count": 5, "word": "friend"}, {"count": 5, "word": "mrs"}, {"count": 5, "word": "much"}, {"count": 5, "word": "said"}, {"count": 5, "word": "soon"}, {"count": 4, "word": "came"}, {"count": 4, "word": "colonel"}, {"count": 4, "word": "friends"}, {"count": 4, "word": "little"}, {"count": 4, "word": "might"}, {"count": 4, "word": "near"}, {"count": 4, "word": "netherfield"}, {"count": 4, "word": "never"}] | word-count list | 686 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 70 | ngram types | 1512 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "mrs collins"}, {"count": 4, "n": 2, "ngram": "must be"}, {"count": 3, "n": 3, "ngram": "near her family"}, {"count": 3, "n": 2, "ngram": "her family"}, {"count": 3, "n": 2, "ngram": "lady catherine"}, {"count": 3, "n": 2, "ngram": "mr bingley"}, {"count": 3, "n": 2, "ngram": "mr collins"}, {"count": 3, "n": 2, "ngram": "near her"}, {"count": 3, "n": 2, "ngram": "never have"}] | ngram-count list | 1512 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0335 | ratio | 686 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.2418 | score | 1511 |  |
| `readability.flesch_kincaid_grade` | 11.8105 | grade | 1511 |  |
| `readability.coleman_liau_index` | 9.2219 | grade | 1511 |  |
| `readability.automated_readability_index` | 12.1463 | grade | 1511 |  |
| `readability.smog_index` | 13.3484 | grade | 60 |  |
| `syntax.clause_marker_rate` | 9.8545 | markers/100 tokens | 1512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2989 | markers/100 tokens | 1512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1014 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4493 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.087 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0145 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6957 | commas/sentence | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1905 | tokens/100 tokens | 1512 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIII.

Section ID: `s036`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 99 | sentences | 99 |  |
| `sentence.length.mean` | 18.8283 | tokens/sentence | 99 |  |
| `sentence.length.median` | 14 | tokens/sentence | 99 |  |
| `sentence.length.stdev` | 15.6173 | tokens | 99 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 22.0, "p90": 40.0} | tokens | 99 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 24, "16-20": 14, "21-25": 8, "26-30": 5, "31-40": 9, "41+": 8, "6-10": 19} | sentences | 99 |  |
| `sentence.length.cv` | 0.8295 | ratio | 99 |  |
| `paragraph.count` | 43 | paragraphs | 43 |  |
| `paragraph.sentence_count.mean` | 2.3023 | sentences/paragraph | 43 |  |
| `paragraph.word_count.mean` | 43.3488 | tokens/paragraph | 43 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7674 | ratio | 43 |  |
| `dialogue.character_ratio` | 0.5086 | ratio | 43 |  |
| `lexical.token_count` | 1864 | tokens | 1864 |  |
| `lexical.type_count` | 631 | types | 631 |  |
| `lexical.type_token_ratio` | 0.3385 | ratio | 1864 |  |
| `lexical.mattr` | 0.8304 | ratio | 1864 |  |
| `lexical.mtld` | 110.8619 | tokens/factor | 1864 |  |
| `lexical.hapax_ratio` | 0.2146 | ratio | 1864 |  |
| `repetition.repeated_content_word_types` | 145 | types | 809 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "darcy"}, {"count": 16, "word": "mr"}, {"count": 10, "word": "said"}, {"count": 9, "word": "bingley"}, {"count": 8, "word": "much"}, {"count": 7, "word": "fitzwilliam"}, {"count": 7, "word": "know"}, {"count": 6, "word": "care"}, {"count": 6, "word": "little"}, {"count": 5, "word": "colonel"}, {"count": 5, "word": "one"}, {"count": 4, "word": "elizabeth"}, {"count": 4, "word": "give"}, {"count": 4, "word": "great"}, {"count": 4, "word": "jane"}, {"count": 4, "word": "kind"}, {"count": 4, "word": "like"}, {"count": 4, "word": "many"}, {"count": 4, "word": "may"}, {"count": 4, "word": "meant"}] | word-count list | 809 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 97 | ngram types | 1864 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "colonel fitzwilliam"}, {"count": 4, "n": 2, "ngram": "the parsonage"}, {"count": 4, "n": 2, "ngram": "want of"}, {"count": 3, "n": 3, "ngram": "care of him"}, {"count": 3, "n": 3, "ngram": "in the world"}, {"count": 3, "n": 2, "ngram": "care of"}, {"count": 3, "n": 2, "ngram": "he likes"}, {"count": 3, "n": 2, "ngram": "mr bingley"}] | ngram-count list | 1864 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0383 | ratio | 809 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.5733 | score | 1864 |  |
| `readability.flesch_kincaid_grade` | 9.1789 | grade | 1864 |  |
| `readability.coleman_liau_index` | 8.3093 | grade | 1864 |  |
| `readability.automated_readability_index` | 8.9926 | grade | 1864 |  |
| `readability.smog_index` | 11.7688 | grade | 94 |  |
| `syntax.clause_marker_rate` | 9.5494 | markers/100 tokens | 1864 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6674 | markers/100 tokens | 1864 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1212 | ratio | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4949 | ratio | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1414 | ratio | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0303 | ratio | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3333 | commas/sentence | 99 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6631 | tokens/100 tokens | 1864 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIV.

Section ID: `s037`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 100 | sentences | 100 |  |
| `sentence.length.mean` | 21.06 | tokens/sentence | 100 |  |
| `sentence.length.median` | 18 | tokens/sentence | 100 |  |
| `sentence.length.stdev` | 16.0554 | tokens | 100 |  |
| `sentence.length.percentiles` | {"p10": 5.9, "p25": 9.0, "p75": 25.0, "p90": 44.2} | tokens | 100 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 15, "16-20": 17, "21-25": 16, "26-30": 5, "31-40": 6, "41+": 13, "6-10": 18} | sentences | 100 |  |
| `sentence.length.cv` | 0.7624 | ratio | 100 |  |
| `paragraph.count` | 34 | paragraphs | 34 |  |
| `paragraph.sentence_count.mean` | 2.9412 | sentences/paragraph | 34 |  |
| `paragraph.word_count.mean` | 61.9412 | tokens/paragraph | 34 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 34 |  |
| `dialogue.character_ratio` | 0.4338 | ratio | 34 |  |
| `lexical.token_count` | 2106 | tokens | 2106 |  |
| `lexical.type_count` | 715 | types | 715 |  |
| `lexical.type_token_ratio` | 0.3395 | ratio | 2106 |  |
| `lexical.mattr` | 0.8189 | ratio | 2106 |  |
| `lexical.mtld` | 97.9352 | tokens/factor | 2106 |  |
| `lexical.hapax_ratio` | 0.2227 | ratio | 2106 |  |
| `repetition.repeated_content_word_types` | 156 | types | 885 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "darcy"}, {"count": 9, "word": "mr"}, {"count": 8, "word": "feelings"}, {"count": 8, "word": "said"}, {"count": 7, "word": "elizabeth"}, {"count": 7, "word": "every"}, {"count": 6, "word": "felt"}, {"count": 6, "word": "might"}, {"count": 6, "word": "towards"}, {"count": 5, "word": "done"}, {"count": 5, "word": "now"}, {"count": 5, "word": "room"}, {"count": 4, "word": "continued"}, {"count": 4, "word": "less"}, {"count": 4, "word": "long"}, {"count": 4, "word": "made"}, {"count": 4, "word": "manner"}, {"count": 4, "word": "misfortunes"}, {"count": 4, "word": "moment"}, {"count": 4, "word": "pride"}] | word-count list | 885 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 91 | ngram types | 2106 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "mr darcy"}, {"count": 4, "n": 2, "ngram": "his misfortunes"}, {"count": 4, "n": 2, "ngram": "she continued"}, {"count": 4, "n": 2, "ngram": "the room"}, {"count": 3, "n": 3, "ngram": "in spite of"}, {"count": 3, "n": 2, "ngram": "have done"}, {"count": 3, "n": 2, "ngram": "he said"}, {"count": 3, "n": 2, "ngram": "her spirits"}, {"count": 3, "n": 2, "ngram": "i might"}, {"count": 3, "n": 2, "ngram": "in spite"}] | ngram-count list | 2106 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0158 | ratio | 885 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.8139 | score | 2106 |  |
| `readability.flesch_kincaid_grade` | 11.5666 | grade | 2106 |  |
| `readability.coleman_liau_index` | 9.624 | grade | 2106 |  |
| `readability.automated_readability_index` | 11.6484 | grade | 2106 |  |
| `readability.smog_index` | 14.0017 | grade | 90 |  |
| `syntax.clause_marker_rate` | 9.6866 | markers/100 tokens | 2106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.416 | markers/100 tokens | 2106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.18 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.42 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.08 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.07 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.57 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1396 | tokens/100 tokens | 2106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXV.

Section ID: `s038`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 111 | sentences | 111 |  |
| `sentence.length.mean` | 27.0541 | tokens/sentence | 111 |  |
| `sentence.length.median` | 26 | tokens/sentence | 111 |  |
| `sentence.length.stdev` | 17.5298 | tokens | 111 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 13.5, "p75": 38.0, "p90": 48.0} | tokens | 111 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 13, "16-20": 11, "21-25": 10, "26-30": 15, "31-40": 21, "41+": 20, "6-10": 16} | sentences | 111 |  |
| `sentence.length.cv` | 0.648 | ratio | 111 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 13.875 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 375.375 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0084 | ratio | 8 |  |
| `lexical.token_count` | 3003 | tokens | 3003 |  |
| `lexical.type_count` | 952 | types | 952 |  |
| `lexical.type_token_ratio` | 0.317 | ratio | 3003 |  |
| `lexical.mattr` | 0.8227 | ratio | 3003 |  |
| `lexical.mtld` | 95.0391 | tokens/factor | 3003 |  |
| `lexical.hapax_ratio` | 0.2038 | ratio | 3003 |  |
| `repetition.repeated_content_word_types` | 244 | types | 1297 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "mr"}, {"count": 11, "word": "wickham"}, {"count": 9, "word": "father"}, {"count": 9, "word": "must"}, {"count": 9, "word": "will"}, {"count": 8, "word": "last"}, {"count": 8, "word": "letter"}, {"count": 8, "word": "soon"}, {"count": 7, "word": "now"}, {"count": 7, "word": "one"}, {"count": 7, "word": "sister"}, {"count": 6, "word": "every"}, {"count": 6, "word": "may"}, {"count": 6, "word": "shall"}, {"count": 6, "word": "sister's"}, {"count": 6, "word": "though"}, {"count": 5, "word": "also"}, {"count": 5, "word": "might"}, {"count": 5, "word": "night"}, {"count": 5, "word": "two"}] | word-count list | 1297 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 155 | ngram types | 3003 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "mr wickham"}, {"count": 5, "n": 2, "ngram": "i shall"}, {"count": 5, "n": 2, "ngram": "last night"}, {"count": 4, "n": 2, "ngram": "must be"}, {"count": 4, "n": 2, "ngram": "my father"}, {"count": 4, "n": 2, "ngram": "the park"}, {"count": 4, "n": 2, "ngram": "thousand pounds"}, {"count": 4, "n": 2, "ngram": "your sister"}, {"count": 4, "n": 2, "ngram": "your sister's"}, {"count": 3, "n": 2, "ngram": "i know"}] | ngram-count list | 3003 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0285 | ratio | 1297 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.6981 | score | 3003 |  |
| `readability.flesch_kincaid_grade` | 13.2351 | grade | 3003 |  |
| `readability.coleman_liau_index` | 9.6787 | grade | 3003 |  |
| `readability.automated_readability_index` | 13.7344 | grade | 3003 |  |
| `readability.smog_index` | 14.6599 | grade | 108 |  |
| `syntax.clause_marker_rate` | 9.9234 | markers/100 tokens | 3003 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9617 | markers/100 tokens | 3003 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2432 | ratio | 111 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3964 | ratio | 111 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.009 | ratio | 111 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 111 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0721 | commas/sentence | 111 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7982 | tokens/100 tokens | 3003 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVI.

Section ID: `s039`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 77 | sentences | 77 |  |
| `sentence.length.mean` | 26.3117 | tokens/sentence | 77 |  |
| `sentence.length.median` | 19 | tokens/sentence | 77 |  |
| `sentence.length.stdev` | 25.9236 | tokens | 77 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 7.0, "p75": 38.0, "p90": 56.6} | tokens | 77 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 6, "16-20": 9, "21-25": 4, "26-30": 6, "31-40": 10, "41+": 16, "6-10": 15} | sentences | 77 |  |
| `sentence.length.cv` | 0.9853 | ratio | 77 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.85 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 101.3 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.15 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.0668 | ratio | 20 |  |
| `lexical.token_count` | 2026 | tokens | 2026 |  |
| `lexical.type_count` | 712 | types | 712 |  |
| `lexical.type_token_ratio` | 0.3514 | ratio | 2026 |  |
| `lexical.mattr` | 0.8093 | ratio | 2026 |  |
| `lexical.mtld` | 90.3524 | tokens/factor | 2026 |  |
| `lexical.hapax_ratio` | 0.2389 | ratio | 2026 |  |
| `repetition.repeated_content_word_types` | 155 | types | 887 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "mr"}, {"count": 11, "word": "darcy"}, {"count": 9, "word": "every"}, {"count": 7, "word": "read"}, {"count": 7, "word": "wickham"}, {"count": 6, "word": "letter"}, {"count": 6, "word": "must"}, {"count": 6, "word": "never"}, {"count": 6, "word": "one"}, {"count": 5, "word": "anything"}, {"count": 5, "word": "well"}, {"count": 4, "word": "account"}, {"count": 4, "word": "acquaintance"}, {"count": 4, "word": "colonel"}, {"count": 4, "word": "everything"}, {"count": 4, "word": "family"}, {"count": 4, "word": "fitzwilliam"}, {"count": 4, "word": "jane"}, {"count": 4, "word": "might"}, {"count": 4, "word": "netherfield"}] | word-count list | 887 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 89 | ngram types | 2026 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mr darcy"}, {"count": 6, "n": 2, "ngram": "she read"}, {"count": 4, "n": 2, "ngram": "account of"}, {"count": 4, "n": 2, "ngram": "colonel fitzwilliam"}, {"count": 4, "n": 2, "ngram": "that mr"}, {"count": 4, "n": 2, "ngram": "the letter"}, {"count": 3, "n": 3, "ngram": "his account of"}, {"count": 3, "n": 3, "ngram": "she had never"}, {"count": 3, "n": 2, "ngram": "capable of"}, {"count": 3, "n": 2, "ngram": "had never"}] | ngram-count list | 2026 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0237 | ratio | 887 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.2849 | score | 2025 |  |
| `readability.flesch_kincaid_grade` | 14.2691 | grade | 2025 |  |
| `readability.coleman_liau_index` | 10.942 | grade | 2025 |  |
| `readability.automated_readability_index` | 15.2748 | grade | 2025 |  |
| `readability.smog_index` | 15.8483 | grade | 70 |  |
| `syntax.clause_marker_rate` | 11.155 | markers/100 tokens | 2026 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.6269 | markers/100 tokens | 2026 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1429 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4805 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.013 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1299 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8442 | commas/sentence | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9743 | tokens/100 tokens | 2026 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVII.

Section ID: `s040`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 74 | sentences | 74 |  |
| `sentence.length.mean` | 18.7162 | tokens/sentence | 74 |  |
| `sentence.length.median` | 13 | tokens/sentence | 74 |  |
| `sentence.length.stdev` | 16.0435 | tokens | 74 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 27.5, "p90": 41.7} | tokens | 74 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 10, "16-20": 3, "21-25": 9, "26-30": 5, "31-40": 5, "41+": 10, "6-10": 17} | sentences | 74 |  |
| `sentence.length.cv` | 0.8572 | ratio | 74 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 2.8462 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 53.2692 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3846 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.353 | ratio | 26 |  |
| `lexical.token_count` | 1385 | tokens | 1385 |  |
| `lexical.type_count` | 540 | types | 540 |  |
| `lexical.type_token_ratio` | 0.3899 | ratio | 1385 |  |
| `lexical.mattr` | 0.8259 | ratio | 1385 |  |
| `lexical.mtld` | 97.0221 | tokens/factor | 1385 |  |
| `lexical.hapax_ratio` | 0.2621 | ratio | 1385 |  |
| `repetition.repeated_content_word_types` | 104 | types | 640 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "catherine"}, {"count": 8, "word": "lady"}, {"count": 7, "word": "must"}, {"count": 6, "word": "collins"}, {"count": 6, "word": "last"}, {"count": 6, "word": "rosings"}, {"count": 6, "word": "will"}, {"count": 5, "word": "mr"}, {"count": 5, "word": "mrs"}, {"count": 5, "word": "much"}, {"count": 4, "word": "always"}, {"count": 4, "word": "elizabeth"}, {"count": 4, "word": "father"}, {"count": 4, "word": "go"}, {"count": 4, "word": "good"}, {"count": 4, "word": "mother"}, {"count": 4, "word": "send"}, {"count": 4, "word": "spirits"}, {"count": 4, "word": "stay"}, {"count": 4, "word": "two"}] | word-count list | 640 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 1385 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "lady catherine"}, {"count": 4, "n": 2, "ngram": "mrs collins"}, {"count": 4, "n": 2, "ngram": "so much"}, {"count": 4, "n": 2, "ngram": "will be"}, {"count": 4, "n": 2, "ngram": "you must"}, {"count": 3, "n": 2, "ngram": "she might"}, {"count": 3, "n": 2, "ngram": "to make"}, {"count": 3, "n": 2, "ngram": "you will"}, {"count": 2, "n": 3, "ngram": "as to make"}, {"count": 2, "n": 3, "ngram": "in my power"}] | ngram-count list | 1385 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0328 | ratio | 640 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.1006 | score | 1384 |  |
| `readability.flesch_kincaid_grade` | 10.3649 | grade | 1384 |  |
| `readability.coleman_liau_index` | 9.2697 | grade | 1384 |  |
| `readability.automated_readability_index` | 10.2669 | grade | 1384 |  |
| `readability.smog_index` | 12.8728 | grade | 66 |  |
| `syntax.clause_marker_rate` | 9.9639 | markers/100 tokens | 1385 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8989 | markers/100 tokens | 1385 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1622 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5135 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0541 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0676 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2973 | commas/sentence | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8051 | tokens/100 tokens | 1385 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVIII.

Section ID: `s041`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 47 | sentences | 47 |  |
| `sentence.length.mean` | 22.4255 | tokens/sentence | 47 |  |
| `sentence.length.median` | 18 | tokens/sentence | 47 |  |
| `sentence.length.stdev` | 17.1771 | tokens | 47 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 11.0, "p75": 30.5, "p90": 39.8} | tokens | 47 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 9, "16-20": 4, "21-25": 6, "26-30": 5, "31-40": 7, "41+": 5, "6-10": 8} | sentences | 47 |  |
| `sentence.length.cv` | 0.766 | ratio | 47 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.1364 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 47.9091 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4091 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.438 | ratio | 22 |  |
| `lexical.token_count` | 1054 | tokens | 1054 |  |
| `lexical.type_count` | 444 | types | 444 |  |
| `lexical.type_token_ratio` | 0.4213 | ratio | 1054 |  |
| `lexical.mattr` | 0.8338 | ratio | 1054 |  |
| `lexical.mtld` | 100.9733 | tokens/factor | 1054 |  |
| `lexical.hapax_ratio` | 0.2865 | ratio | 1054 |  |
| `repetition.repeated_content_word_types` | 75 | types | 481 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "elizabeth"}, {"count": 6, "word": "mr"}, {"count": 5, "word": "collins"}, {"count": 5, "word": "will"}, {"count": 4, "word": "great"}, {"count": 4, "word": "humble"}, {"count": 4, "word": "kindness"}, {"count": 4, "word": "lady"}, {"count": 4, "word": "leave"}, {"count": 4, "word": "much"}, {"count": 4, "word": "must"}, {"count": 4, "word": "rosings"}, {"count": 4, "word": "thanks"}, {"count": 4, "word": "us"}, {"count": 4, "word": "yet"}, {"count": 3, "word": "charlotte"}, {"count": 3, "word": "dear"}, {"count": 3, "word": "home"}, {"count": 3, "word": "hunsford"}, {"count": 3, "word": "illustration"}] | word-count list | 481 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 52 | ngram types | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "you will"}, {"count": 3, "n": 2, "ngram": "mr collins"}, {"count": 3, "n": 2, "ngram": "my dear"}, {"count": 3, "n": 2, "ngram": "thanks for"}, {"count": 3, "n": 2, "ngram": "to leave"}, {"count": 2, "n": 3, "ngram": "a few minutes"}, {"count": 2, "n": 3, "ngram": "forgotten to leave"}, {"count": 2, "n": 3, "ngram": "had not yet"}, {"count": 2, "n": 3, "ngram": "how much i"}, {"count": 2, "n": 3, "ngram": "i shall have"}] | ngram-count list | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.027 | ratio | 481 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.1463 | score | 1054 |  |
| `readability.flesch_kincaid_grade` | 12.532 | grade | 1054 |  |
| `readability.coleman_liau_index` | 9.9495 | grade | 1054 |  |
| `readability.automated_readability_index` | 13.2707 | grade | 1054 |  |
| `readability.smog_index` | 14.0433 | grade | 40 |  |
| `syntax.clause_marker_rate` | 9.962 | markers/100 tokens | 1054 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6053 | markers/100 tokens | 1054 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.234 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6383 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1064 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6596 | commas/sentence | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8027 | tokens/100 tokens | 1054 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIX.

Section ID: `s042`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 88 | sentences | 88 |  |
| `sentence.length.mean` | 18.5455 | tokens/sentence | 88 |  |
| `sentence.length.median` | 15 | tokens/sentence | 88 |  |
| `sentence.length.stdev` | 16.6726 | tokens | 88 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 9.0, "p75": 22.25, "p90": 32.3} | tokens | 88 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 15, "16-20": 16, "21-25": 10, "26-30": 5, "31-40": 5, "41+": 6, "6-10": 23} | sentences | 88 |  |
| `sentence.length.cv` | 0.899 | ratio | 88 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 3.1429 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 58.2857 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4643 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.558 | ratio | 28 |  |
| `lexical.token_count` | 1632 | tokens | 1632 |  |
| `lexical.type_count` | 566 | types | 566 |  |
| `lexical.type_token_ratio` | 0.3468 | ratio | 1632 |  |
| `lexical.mattr` | 0.8218 | ratio | 1632 |  |
| `lexical.mtld` | 96.5408 | tokens/factor | 1632 |  |
| `lexical.hapax_ratio` | 0.2224 | ratio | 1632 |  |
| `repetition.repeated_content_word_types` | 128 | types | 724 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "lydia"}, {"count": 10, "word": "think"}, {"count": 9, "word": "elizabeth"}, {"count": 8, "word": "us"}, {"count": 7, "word": "gone"}, {"count": 6, "word": "fun"}, {"count": 6, "word": "home"}, {"count": 6, "word": "mrs"}, {"count": 6, "word": "said"}, {"count": 5, "word": "jane"}, {"count": 5, "word": "kitty"}, {"count": 5, "word": "mary"}, {"count": 5, "word": "never"}, {"count": 5, "word": "news"}, {"count": 5, "word": "one"}, {"count": 5, "word": "thought"}, {"count": 5, "word": "three"}, {"count": 5, "word": "way"}, {"count": 4, "word": "came"}, {"count": 4, "word": "forster"}] | word-count list | 724 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 81 | ngram types | 1632 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 3, "ngram": "all the way"}, {"count": 4, "n": 2, "ngram": "kitty and"}, {"count": 4, "n": 2, "ngram": "mrs forster"}, {"count": 4, "n": 2, "ngram": "the way"}, {"count": 3, "n": 3, "ngram": "i am glad"}, {"count": 3, "n": 3, "ngram": "kitty and me"}, {"count": 3, "n": 2, "ngram": "am glad"}, {"count": 3, "n": 2, "ngram": "at home"}, {"count": 3, "n": 2, "ngram": "have got"}, {"count": 3, "n": 2, "ngram": "i thought"}] | ngram-count list | 1632 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0442 | ratio | 724 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.8937 | score | 1632 |  |
| `readability.flesch_kincaid_grade` | 8.1977 | grade | 1632 |  |
| `readability.coleman_liau_index` | 7.1621 | grade | 1632 |  |
| `readability.automated_readability_index` | 7.8977 | grade | 1632 |  |
| `readability.smog_index` | 10.6348 | grade | 84 |  |
| `syntax.clause_marker_rate` | 10.5392 | markers/100 tokens | 1632 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6152 | markers/100 tokens | 1632 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5114 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0909 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2614 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4318 | commas/sentence | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9804 | tokens/100 tokens | 1632 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XL.

Section ID: `s043`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 104 | sentences | 104 |  |
| `sentence.length.mean` | 16.3654 | tokens/sentence | 104 |  |
| `sentence.length.median` | 14 | tokens/sentence | 104 |  |
| `sentence.length.stdev` | 11.5908 | tokens | 104 |  |
| `sentence.length.percentiles` | {"p10": 4.3, "p25": 9.0, "p75": 20.0, "p90": 30.7} | tokens | 104 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 23, "16-20": 22, "21-25": 8, "26-30": 6, "31-40": 9, "41+": 2, "6-10": 19} | sentences | 104 |  |
| `sentence.length.cv` | 0.7083 | ratio | 104 |  |
| `paragraph.count` | 41 | paragraphs | 41 |  |
| `paragraph.sentence_count.mean` | 2.5366 | sentences/paragraph | 41 |  |
| `paragraph.word_count.mean` | 41.5122 | tokens/paragraph | 41 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7073 | ratio | 41 |  |
| `dialogue.character_ratio` | 0.6731 | ratio | 41 |  |
| `lexical.token_count` | 1702 | tokens | 1702 |  |
| `lexical.type_count` | 560 | types | 560 |  |
| `lexical.type_token_ratio` | 0.329 | ratio | 1702 |  |
| `lexical.mattr` | 0.8351 | ratio | 1702 |  |
| `lexical.mtld` | 105.2884 | tokens/factor | 1702 |  |
| `lexical.hapax_ratio` | 0.2021 | ratio | 1702 |  |
| `repetition.repeated_content_word_types` | 130 | types | 746 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "will"}, {"count": 12, "word": "one"}, {"count": 9, "word": "mr"}, {"count": 9, "word": "well"}, {"count": 8, "word": "jane"}, {"count": 8, "word": "much"}, {"count": 7, "word": "darcy"}, {"count": 7, "word": "must"}, {"count": 7, "word": "now"}, {"count": 7, "word": "say"}, {"count": 6, "word": "good"}, {"count": 6, "word": "make"}, {"count": 6, "word": "never"}, {"count": 6, "word": "wickham"}, {"count": 5, "word": "know"}, {"count": 5, "word": "may"}, {"count": 5, "word": "said"}, {"count": 5, "word": "sister"}, {"count": 5, "word": "without"}, {"count": 4, "word": "elizabeth"}] | word-count list | 746 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1702 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "mr darcy"}, {"count": 4, "n": 2, "ngram": "to make"}, {"count": 4, "n": 2, "ngram": "will be"}, {"count": 3, "n": 3, "ngram": "i am sure"}, {"count": 3, "n": 3, "ngram": "i dare say"}, {"count": 3, "n": 2, "ngram": "am sure"}, {"count": 3, "n": 2, "ngram": "dare say"}, {"count": 3, "n": 2, "ngram": "i dare"}, {"count": 3, "n": 2, "ngram": "it will"}, {"count": 3, "n": 2, "ngram": "must have"}] | ngram-count list | 1702 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0429 | ratio | 746 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.297 | score | 1701 |  |
| `readability.flesch_kincaid_grade` | 8.2746 | grade | 1701 |  |
| `readability.coleman_liau_index` | 7.6741 | grade | 1701 |  |
| `readability.automated_readability_index` | 7.5708 | grade | 1701 |  |
| `readability.smog_index` | 11.3127 | grade | 96 |  |
| `syntax.clause_marker_rate` | 9.6945 | markers/100 tokens | 1702 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0541 | markers/100 tokens | 1702 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1154 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4808 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0673 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1058 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0288 | commas/sentence | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3514 | tokens/100 tokens | 1702 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLI.

Section ID: `s044`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 114 | sentences | 114 |  |
| `sentence.length.mean` | 20.0351 | tokens/sentence | 114 |  |
| `sentence.length.median` | 17 | tokens/sentence | 114 |  |
| `sentence.length.stdev` | 15.7207 | tokens | 114 |  |
| `sentence.length.percentiles` | {"p10": 4.3, "p25": 7.25, "p75": 26.5, "p90": 40.7} | tokens | 114 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 14, "16-20": 15, "21-25": 18, "26-30": 6, "31-40": 11, "41+": 12, "6-10": 20} | sentences | 114 |  |
| `sentence.length.cv` | 0.7847 | ratio | 114 |  |
| `paragraph.count` | 46 | paragraphs | 46 |  |
| `paragraph.sentence_count.mean` | 2.4783 | sentences/paragraph | 46 |  |
| `paragraph.word_count.mean` | 49.6522 | tokens/paragraph | 46 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 46 |  |
| `dialogue.character_ratio` | 0.3762 | ratio | 46 |  |
| `lexical.token_count` | 2284 | tokens | 2284 |  |
| `lexical.type_count` | 804 | types | 804 |  |
| `lexical.type_token_ratio` | 0.352 | ratio | 2284 |  |
| `lexical.mattr` | 0.824 | ratio | 2284 |  |
| `lexical.mtld` | 104.794 | tokens/factor | 2284 |  |
| `lexical.hapax_ratio` | 0.236 | ratio | 2284 |  |
| `repetition.repeated_content_word_types` | 181 | types | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "will"}, {"count": 13, "word": "lydia"}, {"count": 10, "word": "elizabeth"}, {"count": 9, "word": "said"}, {"count": 8, "word": "brighton"}, {"count": 8, "word": "lydia's"}, {"count": 8, "word": "mrs"}, {"count": 8, "word": "must"}, {"count": 7, "word": "little"}, {"count": 7, "word": "mr"}, {"count": 7, "word": "saw"}, {"count": 6, "word": "forster"}, {"count": 6, "word": "go"}, {"count": 6, "word": "good"}, {"count": 6, "word": "kitty"}, {"count": 6, "word": "much"}, {"count": 5, "word": "bennet"}, {"count": 5, "word": "known"}, {"count": 5, "word": "never"}, {"count": 4, "word": "acquaintance"}] | word-count list | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 91 | ngram types | 2284 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "to brighton"}, {"count": 5, "n": 2, "ngram": "mrs forster"}, {"count": 5, "n": 2, "ngram": "she saw"}, {"count": 4, "n": 2, "ngram": "of lydia's"}, {"count": 4, "n": 2, "ngram": "she will"}, {"count": 4, "n": 2, "ngram": "will not"}, {"count": 3, "n": 3, "ngram": "go to brighton"}, {"count": 3, "n": 3, "ngram": "i am sure"}, {"count": 3, "n": 2, "ngram": "am sure"}, {"count": 3, "n": 2, "ngram": "and lydia"}] | ngram-count list | 2284 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0351 | ratio | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.3808 | score | 2283 |  |
| `readability.flesch_kincaid_grade` | 11.0412 | grade | 2283 |  |
| `readability.coleman_liau_index` | 9.5242 | grade | 2283 |  |
| `readability.automated_readability_index` | 11.0074 | grade | 2283 |  |
| `readability.smog_index` | 13.308 | grade | 103 |  |
| `syntax.clause_marker_rate` | 9.6322 | markers/100 tokens | 2284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.028 | markers/100 tokens | 2284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1491 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0877 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0789 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5614 | commas/sentence | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4886 | tokens/100 tokens | 2284 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLII.

Section ID: `s045`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 66 | sentences | 66 |  |
| `sentence.length.mean` | 27.8485 | tokens/sentence | 66 |  |
| `sentence.length.median` | 20.5 | tokens/sentence | 66 |  |
| `sentence.length.stdev` | 22.6436 | tokens | 66 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 12.0, "p75": 38.0, "p90": 57.5} | tokens | 66 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 5, "16-20": 13, "21-25": 7, "26-30": 5, "31-40": 8, "41+": 13, "6-10": 8} | sentences | 66 |  |
| `sentence.length.cv` | 0.8131 | ratio | 66 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 3.1429 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 87.5238 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.0906 | ratio | 21 |  |
| `lexical.token_count` | 1838 | tokens | 1838 |  |
| `lexical.type_count` | 680 | types | 680 |  |
| `lexical.type_token_ratio` | 0.37 | ratio | 1838 |  |
| `lexical.mattr` | 0.8219 | ratio | 1838 |  |
| `lexical.mtld` | 102.1264 | tokens/factor | 1838 |  |
| `lexical.hapax_ratio` | 0.2486 | ratio | 1838 |  |
| `repetition.repeated_content_word_types` | 147 | types | 848 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "elizabeth"}, {"count": 8, "word": "mrs"}, {"count": 7, "word": "gardiner"}, {"count": 7, "word": "might"}, {"count": 6, "word": "little"}, {"count": 6, "word": "now"}, {"count": 6, "word": "place"}, {"count": 6, "word": "see"}, {"count": 5, "word": "kitty"}, {"count": 5, "word": "mr"}, {"count": 5, "word": "pemberley"}, {"count": 4, "word": "children"}, {"count": 4, "word": "derbyshire"}, {"count": 4, "word": "disappointment"}, {"count": 4, "word": "every"}, {"count": 4, "word": "found"}, {"count": 4, "word": "mother"}, {"count": 4, "word": "much"}, {"count": 4, "word": "pleasure"}, {"count": 4, "word": "said"}] | word-count list | 848 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 78 | ngram types | 1838 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "mrs gardiner"}, {"count": 5, "n": 2, "ngram": "to see"}, {"count": 4, "n": 2, "ngram": "his wife"}, {"count": 3, "n": 3, "ngram": "to see the"}, {"count": 3, "n": 2, "ngram": "at longbourn"}, {"count": 3, "n": 2, "ngram": "elizabeth was"}, {"count": 3, "n": 2, "ngram": "her aunt"}, {"count": 3, "n": 2, "ngram": "her mother"}, {"count": 3, "n": 2, "ngram": "might be"}, {"count": 3, "n": 2, "ngram": "mother and"}] | ngram-count list | 1838 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.033 | ratio | 848 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.5024 | score | 1838 |  |
| `readability.flesch_kincaid_grade` | 14.021 | grade | 1838 |  |
| `readability.coleman_liau_index` | 10.5636 | grade | 1838 |  |
| `readability.automated_readability_index` | 15.0878 | grade | 1838 |  |
| `readability.smog_index` | 15.237 | grade | 63 |  |
| `syntax.clause_marker_rate` | 11.6975 | markers/100 tokens | 1838 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5702 | markers/100 tokens | 1838 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2727 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4848 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0303 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0152 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0303 | commas/sentence | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.741 | tokens/100 tokens | 1838 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLIII.

Section ID: `s046`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 222 | sentences | 222 |  |
| `sentence.length.mean` | 21.8919 | tokens/sentence | 222 |  |
| `sentence.length.median` | 18.5 | tokens/sentence | 222 |  |
| `sentence.length.stdev` | 14.5481 | tokens | 222 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 12.0, "p75": 28.5, "p90": 43.0} | tokens | 222 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 50, "16-20": 37, "21-25": 29, "26-30": 12, "31-40": 23, "41+": 27, "6-10": 36} | sentences | 222 |  |
| `sentence.length.cv` | 0.6645 | ratio | 222 |  |
| `paragraph.count` | 81 | paragraphs | 81 |  |
| `paragraph.sentence_count.mean` | 2.7407 | sentences/paragraph | 81 |  |
| `paragraph.word_count.mean` | 60 | tokens/paragraph | 81 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3951 | ratio | 81 |  |
| `dialogue.character_ratio` | 0.2092 | ratio | 81 |  |
| `lexical.token_count` | 4860 | tokens | 4860 |  |
| `lexical.type_count` | 1145 | types | 1145 |  |
| `lexical.type_token_ratio` | 0.2356 | ratio | 4860 |  |
| `lexical.mattr` | 0.8256 | ratio | 4860 |  |
| `lexical.mtld` | 102.7761 | tokens/factor | 4860 |  |
| `lexical.hapax_ratio` | 0.1313 | ratio | 4860 |  |
| `repetition.repeated_content_word_types` | 400 | types | 2136 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 36, "word": "elizabeth"}, {"count": 23, "word": "mr"}, {"count": 21, "word": "mrs"}, {"count": 17, "word": "gardiner"}, {"count": 16, "word": "might"}, {"count": 16, "word": "said"}, {"count": 14, "word": "darcy"}, {"count": 14, "word": "much"}, {"count": 13, "word": "every"}, {"count": 13, "word": "master"}, {"count": 11, "word": "aunt"}, {"count": 11, "word": "now"}, {"count": 11, "word": "thought"}, {"count": 11, "word": "time"}, {"count": 10, "word": "good"}, {"count": 10, "word": "house"}, {"count": 10, "word": "know"}, {"count": 10, "word": "little"}, {"count": 10, "word": "seen"}, {"count": 10, "word": "uncle"}] | word-count list | 2136 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 375 | ngram types | 4860 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "mrs gardiner"}, {"count": 9, "n": 2, "ngram": "mr darcy"}, {"count": 9, "n": 2, "ngram": "mrs reynolds"}, {"count": 8, "n": 2, "ngram": "her uncle"}, {"count": 8, "n": 2, "ngram": "the house"}, {"count": 8, "n": 2, "ngram": "the housekeeper"}, {"count": 6, "n": 2, "ngram": "a little"}, {"count": 6, "n": 2, "ngram": "her aunt"}, {"count": 6, "n": 2, "ngram": "might be"}, {"count": 6, "n": 2, "ngram": "mr gardiner"}] | ngram-count list | 4860 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0243 | ratio | 2136 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.4122 | score | 4860 |  |
| `readability.flesch_kincaid_grade` | 10.4856 | grade | 4860 |  |
| `readability.coleman_liau_index` | 9.0636 | grade | 4860 |  |
| `readability.automated_readability_index` | 10.6506 | grade | 4860 |  |
| `readability.smog_index` | 12.803 | grade | 219 |  |
| `syntax.clause_marker_rate` | 10.2675 | markers/100 tokens | 4860 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.465 | markers/100 tokens | 4860 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1532 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2568 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0541 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0811 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7477 | commas/sentence | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3169 | tokens/100 tokens | 4860 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLIV.

Section ID: `s047`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 77 | sentences | 77 |  |
| `sentence.length.mean` | 30.5714 | tokens/sentence | 77 |  |
| `sentence.length.median` | 28 | tokens/sentence | 77 |  |
| `sentence.length.stdev` | 19.5863 | tokens | 77 |  |
| `sentence.length.percentiles` | {"p10": 6.6, "p25": 17.0, "p75": 46.0, "p90": 55.4} | tokens | 77 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 5, "16-20": 9, "21-25": 6, "26-30": 10, "31-40": 11, "41+": 22, "6-10": 8} | sentences | 77 |  |
| `sentence.length.cv` | 0.6407 | ratio | 77 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 3.2083 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 98.0833 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0833 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0181 | ratio | 24 |  |
| `lexical.token_count` | 2354 | tokens | 2354 |  |
| `lexical.type_count` | 746 | types | 746 |  |
| `lexical.type_token_ratio` | 0.3169 | ratio | 2354 |  |
| `lexical.mattr` | 0.8207 | ratio | 2354 |  |
| `lexical.mtld` | 96.2897 | tokens/factor | 2354 |  |
| `lexical.hapax_ratio` | 0.2035 | ratio | 2354 |  |
| `repetition.repeated_content_word_types` | 184 | types | 1034 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "darcy"}, {"count": 13, "word": "mr"}, {"count": 12, "word": "elizabeth"}, {"count": 12, "word": "though"}, {"count": 11, "word": "much"}, {"count": 10, "word": "long"}, {"count": 7, "word": "miss"}, {"count": 6, "word": "day"}, {"count": 6, "word": "feelings"}, {"count": 6, "word": "little"}, {"count": 6, "word": "pemberley"}, {"count": 6, "word": "saw"}, {"count": 6, "word": "seeing"}, {"count": 6, "word": "sister"}, {"count": 5, "word": "acquaintance"}, {"count": 5, "word": "bingley"}, {"count": 5, "word": "friends"}, {"count": 5, "word": "manner"}, {"count": 5, "word": "now"}, {"count": 5, "word": "pleased"}] | word-count list | 1034 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 137 | ngram types | 2354 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "at pemberley"}, {"count": 5, "n": 2, "ngram": "miss darcy"}, {"count": 4, "n": 2, "ngram": "his sister"}, {"count": 4, "n": 2, "ngram": "to make"}, {"count": 3, "n": 3, "ngram": "her uncle and"}, {"count": 3, "n": 3, "ngram": "mr and mrs"}, {"count": 3, "n": 3, "ngram": "uncle and aunt"}, {"count": 3, "n": 2, "ngram": "and aunt"}, {"count": 3, "n": 2, "ngram": "and mrs"}] | ngram-count list | 2354 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0251 | ratio | 1034 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.1446 | score | 2353 |  |
| `readability.flesch_kincaid_grade` | 15.4528 | grade | 2353 |  |
| `readability.coleman_liau_index` | 10.233 | grade | 2353 |  |
| `readability.automated_readability_index` | 16.9355 | grade | 2353 |  |
| `readability.smog_index` | 16.0664 | grade | 70 |  |
| `syntax.clause_marker_rate` | 11.2999 | markers/100 tokens | 2354 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.565 | markers/100 tokens | 2354 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2597 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4675 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.013 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5195 | commas/sentence | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3169 | tokens/100 tokens | 2354 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLV.

Section ID: `s048`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 57 | sentences | 57 |  |
| `sentence.length.mean` | 30.386 | tokens/sentence | 57 |  |
| `sentence.length.median` | 31 | tokens/sentence | 57 |  |
| `sentence.length.stdev` | 16.0249 | tokens | 57 |  |
| `sentence.length.percentiles` | {"p10": 10.2, "p25": 18.0, "p75": 40.0, "p90": 49.4} | tokens | 57 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 7, "16-20": 3, "21-25": 5, "26-30": 7, "31-40": 15, "41+": 14, "6-10": 4} | sentences | 57 |  |
| `sentence.length.cv` | 0.5274 | ratio | 57 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.5909 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 78.7273 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2273 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.141 | ratio | 22 |  |
| `lexical.token_count` | 1732 | tokens | 1732 |  |
| `lexical.type_count` | 643 | types | 643 |  |
| `lexical.type_token_ratio` | 0.3712 | ratio | 1732 |  |
| `lexical.mattr` | 0.8388 | ratio | 1732 |  |
| `lexical.mtld` | 118.7157 | tokens/factor | 1732 |  |
| `lexical.hapax_ratio` | 0.2587 | ratio | 1732 |  |
| `repetition.repeated_content_word_types` | 121 | types | 802 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "miss"}, {"count": 16, "word": "elizabeth"}, {"count": 14, "word": "darcy"}, {"count": 10, "word": "bingley"}, {"count": 9, "word": "mrs"}, {"count": 6, "word": "gardiner"}, {"count": 6, "word": "mr"}, {"count": 5, "word": "first"}, {"count": 5, "word": "house"}, {"count": 5, "word": "much"}, {"count": 5, "word": "one"}, {"count": 5, "word": "saw"}, {"count": 5, "word": "without"}, {"count": 4, "word": "behaviour"}, {"count": 4, "word": "bingley's"}, {"count": 4, "word": "family"}, {"count": 4, "word": "feared"}, {"count": 4, "word": "georgiana"}, {"count": 4, "word": "however"}, {"count": 4, "word": "might"}] | word-count list | 802 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 81 | ngram types | 1732 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "miss bingley"}, {"count": 5, "n": 2, "ngram": "miss darcy"}, {"count": 5, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "mrs gardiner"}, {"count": 4, "n": 2, "ngram": "his sister"}, {"count": 4, "n": 2, "ngram": "the house"}, {"count": 3, "n": 3, "ngram": "and miss bingley"}, {"count": 3, "n": 3, "ngram": "miss bingley was"}, {"count": 3, "n": 2, "ngram": "and miss"}, {"count": 3, "n": 2, "ngram": "bingley was"}] | ngram-count list | 1732 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0212 | ratio | 802 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.4672 | score | 1732 |  |
| `readability.flesch_kincaid_grade` | 15.4544 | grade | 1732 |  |
| `readability.coleman_liau_index` | 10.7421 | grade | 1732 |  |
| `readability.automated_readability_index` | 16.896 | grade | 1732 |  |
| `readability.smog_index` | 15.9513 | grade | 53 |  |
| `syntax.clause_marker_rate` | 10.5081 | markers/100 tokens | 1732 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9654 | markers/100 tokens | 1732 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3158 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6316 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0175 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0351 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3333 | commas/sentence | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6744 | tokens/100 tokens | 1732 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: Chapter XLVI.

Section ID: `s049`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 149 | sentences | 149 |  |
| `sentence.length.mean` | 20.396 | tokens/sentence | 149 |  |
| `sentence.length.median` | 16 | tokens/sentence | 149 |  |
| `sentence.length.stdev` | 16.6229 | tokens | 149 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 27.0, "p90": 43.0} | tokens | 149 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 23, "16-20": 22, "21-25": 13, "26-30": 11, "31-40": 12, "41+": 18, "6-10": 33} | sentences | 149 |  |
| `sentence.length.cv` | 0.815 | ratio | 149 |  |
| `paragraph.count` | 37 | paragraphs | 37 |  |
| `paragraph.sentence_count.mean` | 4.027 | sentences/paragraph | 37 |  |
| `paragraph.word_count.mean` | 82.1351 | tokens/paragraph | 37 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4595 | ratio | 37 |  |
| `dialogue.character_ratio` | 0.4804 | ratio | 37 |  |
| `lexical.token_count` | 3039 | tokens | 3039 |  |
| `lexical.type_count` | 907 | types | 907 |  |
| `lexical.type_token_ratio` | 0.2985 | ratio | 3039 |  |
| `lexical.mattr` | 0.847 | ratio | 3039 |  |
| `lexical.mtld` | 125.4264 | tokens/factor | 3039 |  |
| `lexical.hapax_ratio` | 0.1862 | ratio | 3039 |  |
| `repetition.repeated_content_word_types` | 246 | types | 1384 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "lydia"}, {"count": 12, "word": "must"}, {"count": 11, "word": "elizabeth"}, {"count": 11, "word": "nothing"}, {"count": 11, "word": "one"}, {"count": 11, "word": "though"}, {"count": 10, "word": "know"}, {"count": 10, "word": "mr"}, {"count": 9, "word": "darcy"}, {"count": 9, "word": "first"}, {"count": 9, "word": "now"}, {"count": 9, "word": "us"}, {"count": 8, "word": "colonel"}, {"count": 8, "word": "letter"}, {"count": 8, "word": "never"}, {"count": 7, "word": "done"}, {"count": 7, "word": "father"}, {"count": 7, "word": "gardiner"}, {"count": 7, "word": "ill"}, {"count": 7, "word": "well"}] | word-count list | 1384 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 184 | ngram types | 3039 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "my father"}, {"count": 5, "n": 2, "ngram": "be done"}, {"count": 5, "n": 2, "ngram": "colonel forster"}, {"count": 5, "n": 2, "ngram": "i know"}, {"count": 5, "n": 2, "ngram": "the first"}, {"count": 4, "n": 2, "ngram": "and mrs"}, {"count": 4, "n": 2, "ngram": "gone to"}, {"count": 4, "n": 2, "ngram": "i must"}, {"count": 4, "n": 2, "ngram": "mrs gardiner"}, {"count": 4, "n": 2, "ngram": "the room"}] | ngram-count list | 3039 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0267 | ratio | 1384 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.9097 | score | 3039 |  |
| `readability.flesch_kincaid_grade` | 10.2575 | grade | 3039 |  |
| `readability.coleman_liau_index` | 8.7575 | grade | 3039 |  |
| `readability.automated_readability_index` | 10.1177 | grade | 3039 |  |
| `readability.smog_index` | 12.5812 | grade | 141 |  |
| `syntax.clause_marker_rate` | 10.1678 | markers/100 tokens | 3039 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2777 | markers/100 tokens | 3039 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2685 | ratio | 149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4631 | ratio | 149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.094 | ratio | 149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1074 | ratio | 149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6913 | commas/sentence | 149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4149 | tokens/100 tokens | 3039 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLVII.

Section ID: `s050`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 208 | sentences | 208 |  |
| `sentence.length.mean` | 19.6683 | tokens/sentence | 208 |  |
| `sentence.length.median` | 16 | tokens/sentence | 208 |  |
| `sentence.length.stdev` | 14.5338 | tokens | 208 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 28.25, "p90": 38.3} | tokens | 208 |  |
| `sentence.length.histogram` | {"0-5": 23, "11-15": 29, "16-20": 29, "21-25": 16, "26-30": 19, "31-40": 28, "41+": 16, "6-10": 48} | sentences | 208 |  |
| `sentence.length.cv` | 0.7389 | ratio | 208 |  |
| `paragraph.count` | 77 | paragraphs | 77 |  |
| `paragraph.sentence_count.mean` | 2.7013 | sentences/paragraph | 77 |  |
| `paragraph.word_count.mean` | 53.1299 | tokens/paragraph | 77 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7273 | ratio | 77 |  |
| `dialogue.character_ratio` | 0.6916 | ratio | 77 |  |
| `lexical.token_count` | 4091 | tokens | 4091 |  |
| `lexical.type_count` | 1014 | types | 1014 |  |
| `lexical.type_token_ratio` | 0.2479 | ratio | 4091 |  |
| `lexical.mattr` | 0.8261 | ratio | 4091 |  |
| `lexical.mtld` | 100.703 | tokens/factor | 4091 |  |
| `lexical.hapax_ratio` | 0.1494 | ratio | 4091 |  |
| `repetition.repeated_content_word_types` | 304 | types | 1739 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "elizabeth"}, {"count": 18, "word": "know"}, {"count": 15, "word": "jane"}, {"count": 15, "word": "will"}, {"count": 14, "word": "lydia"}, {"count": 14, "word": "well"}, {"count": 13, "word": "give"}, {"count": 12, "word": "might"}, {"count": 12, "word": "must"}, {"count": 12, "word": "us"}, {"count": 11, "word": "much"}, {"count": 11, "word": "think"}, {"count": 11, "word": "wickham"}, {"count": 10, "word": "every"}, {"count": 10, "word": "make"}, {"count": 9, "word": "colonel"}, {"count": 9, "word": "forster"}, {"count": 9, "word": "hope"}, {"count": 9, "word": "mr"}, {"count": 9, "word": "never"}] | word-count list | 1739 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 245 | ngram types | 4091 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "colonel forster"}, {"count": 7, "n": 2, "ngram": "to give"}, {"count": 6, "n": 2, "ngram": "the whole"}, {"count": 5, "n": 2, "ngram": "cried elizabeth"}, {"count": 5, "n": 2, "ngram": "i hope"}, {"count": 5, "n": 2, "ngram": "must be"}, {"count": 5, "n": 2, "ngram": "not know"}, {"count": 5, "n": 2, "ngram": "of wickham"}, {"count": 5, "n": 2, "ngram": "to make"}, {"count": 4, "n": 2, "ngram": "i know"}] | ngram-count list | 4091 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0408 | ratio | 1739 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.3385 | score | 4091 |  |
| `readability.flesch_kincaid_grade` | 9.0627 | grade | 4091 |  |
| `readability.coleman_liau_index` | 7.7576 | grade | 4091 |  |
| `readability.automated_readability_index` | 8.7817 | grade | 4091 |  |
| `readability.smog_index` | 11.5332 | grade | 201 |  |
| `syntax.clause_marker_rate` | 11.0731 | markers/100 tokens | 4091 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.231 | markers/100 tokens | 4091 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1394 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3221 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1731 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0673 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5577 | commas/sentence | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1489 | tokens/100 tokens | 4091 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLVIII.

Section ID: `s051`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 100 | sentences | 100 |  |
| `sentence.length.mean` | 22.68 | tokens/sentence | 100 |  |
| `sentence.length.median` | 19 | tokens/sentence | 100 |  |
| `sentence.length.stdev` | 14.9338 | tokens | 100 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 11.0, "p75": 32.0, "p90": 40.2} | tokens | 100 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 18, "16-20": 15, "21-25": 7, "26-30": 13, "31-40": 16, "41+": 10, "6-10": 12} | sentences | 100 |  |
| `sentence.length.cv` | 0.6585 | ratio | 100 |  |
| `paragraph.count` | 40 | paragraphs | 40 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 40 |  |
| `paragraph.word_count.mean` | 56.7 | tokens/paragraph | 40 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 40 |  |
| `dialogue.character_ratio` | 0.2071 | ratio | 40 |  |
| `lexical.token_count` | 2268 | tokens | 2268 |  |
| `lexical.type_count` | 728 | types | 728 |  |
| `lexical.type_token_ratio` | 0.321 | ratio | 2268 |  |
| `lexical.mattr` | 0.8382 | ratio | 2268 |  |
| `lexical.mtld` | 104.5694 | tokens/factor | 2268 |  |
| `lexical.hapax_ratio` | 0.2094 | ratio | 2268 |  |
| `repetition.repeated_content_word_types` | 167 | types | 1004 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "mr"}, {"count": 11, "word": "bennet"}, {"count": 11, "word": "gardiner"}, {"count": 11, "word": "will"}, {"count": 9, "word": "mrs"}, {"count": 8, "word": "elizabeth"}, {"count": 8, "word": "one"}, {"count": 7, "word": "away"}, {"count": 7, "word": "family"}, {"count": 7, "word": "must"}, {"count": 7, "word": "time"}, {"count": 6, "word": "day"}, {"count": 6, "word": "every"}, {"count": 6, "word": "letter"}, {"count": 6, "word": "london"}, {"count": 6, "word": "might"}, {"count": 6, "word": "nothing"}, {"count": 6, "word": "now"}, {"count": 6, "word": "said"}, {"count": 5, "word": "came"}] | word-count list | 1004 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 113 | ngram types | 2268 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "mr bennet"}, {"count": 7, "n": 2, "ngram": "mr gardiner"}, {"count": 5, "n": 2, "ngram": "a letter"}, {"count": 4, "n": 3, "ngram": "a letter from"}, {"count": 4, "n": 2, "ngram": "colonel forster"}, {"count": 4, "n": 2, "ngram": "dear sir"}, {"count": 4, "n": 2, "ngram": "go to"}, {"count": 4, "n": 2, "ngram": "letter from"}, {"count": 4, "n": 2, "ngram": "mrs gardiner"}, {"count": 4, "n": 2, "ngram": "my dear"}] | ngram-count list | 2268 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0309 | ratio | 1004 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.7007 | score | 2267 |  |
| `readability.flesch_kincaid_grade` | 11.6083 | grade | 2267 |  |
| `readability.coleman_liau_index` | 8.8351 | grade | 2267 |  |
| `readability.automated_readability_index` | 11.839 | grade | 2267 |  |
| `readability.smog_index` | 13.3484 | grade | 90 |  |
| `syntax.clause_marker_rate` | 9.5238 | markers/100 tokens | 2268 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4233 | markers/100 tokens | 2268 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.19 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.48 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.06 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.06 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.83 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8818 | tokens/100 tokens | 2268 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLIX.

Section ID: `s052`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 157 | sentences | 157 |  |
| `sentence.length.mean` | 14.4459 | tokens/sentence | 157 |  |
| `sentence.length.median` | 11 | tokens/sentence | 157 |  |
| `sentence.length.stdev` | 11.9625 | tokens | 157 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 20.0, "p90": 29.8} | tokens | 157 |  |
| `sentence.length.histogram` | {"0-5": 30, "11-15": 28, "16-20": 13, "21-25": 20, "26-30": 3, "31-40": 10, "41+": 6, "6-10": 47} | sentences | 157 |  |
| `sentence.length.cv` | 0.8281 | ratio | 157 |  |
| `paragraph.count` | 62 | paragraphs | 62 |  |
| `paragraph.sentence_count.mean` | 2.5323 | sentences/paragraph | 62 |  |
| `paragraph.word_count.mean` | 36.5806 | tokens/paragraph | 62 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6774 | ratio | 62 |  |
| `dialogue.character_ratio` | 0.5138 | ratio | 62 |  |
| `lexical.token_count` | 2268 | tokens | 2268 |  |
| `lexical.type_count` | 647 | types | 647 |  |
| `lexical.type_token_ratio` | 0.2853 | ratio | 2268 |  |
| `lexical.mattr` | 0.8353 | ratio | 2268 |  |
| `lexical.mtld` | 104.6225 | tokens/factor | 2268 |  |
| `lexical.hapax_ratio` | 0.1645 | ratio | 2268 |  |
| `repetition.repeated_content_word_types` | 183 | types | 1034 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "will"}, {"count": 13, "word": "elizabeth"}, {"count": 13, "word": "said"}, {"count": 12, "word": "dear"}, {"count": 11, "word": "father"}, {"count": 11, "word": "jane"}, {"count": 10, "word": "good"}, {"count": 10, "word": "married"}, {"count": 10, "word": "must"}, {"count": 9, "word": "cried"}, {"count": 9, "word": "soon"}, {"count": 8, "word": "mr"}, {"count": 8, "word": "write"}, {"count": 7, "word": "know"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "marry"}, {"count": 7, "word": "news"}, {"count": 7, "word": "read"}, {"count": 7, "word": "shall"}, {"count": 7, "word": "sister"}] | word-count list | 1034 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 161 | ngram types | 2268 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "my dear"}, {"count": 7, "n": 2, "ngram": "i will"}, {"count": 6, "n": 2, "ngram": "be married"}, {"count": 5, "n": 3, "ngram": "as soon as"}, {"count": 5, "n": 2, "ngram": "as soon"}, {"count": 5, "n": 2, "ngram": "soon as"}, {"count": 5, "n": 2, "ngram": "their father"}, {"count": 5, "n": 2, "ngram": "thousand pounds"}, {"count": 4, "n": 3, "ngram": "ten thousand pounds"}, {"count": 4, "n": 2, "ngram": "good news"}] | ngram-count list | 2268 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0687 | ratio | 1034 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.8485 | score | 2265 |  |
| `readability.flesch_kincaid_grade` | 6.9215 | grade | 2265 |  |
| `readability.coleman_liau_index` | 7.0351 | grade | 2265 |  |
| `readability.automated_readability_index` | 6.3232 | grade | 2265 |  |
| `readability.smog_index` | 9.8578 | grade | 142 |  |
| `syntax.clause_marker_rate` | 9.2152 | markers/100 tokens | 2268 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9242 | markers/100 tokens | 2268 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.172 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5032 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1019 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1847 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3057 | commas/sentence | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1905 | tokens/100 tokens | 2268 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER L.

Section ID: `s053`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 91 | sentences | 91 |  |
| `sentence.length.mean` | 24.3077 | tokens/sentence | 91 |  |
| `sentence.length.median` | 22 | tokens/sentence | 91 |  |
| `sentence.length.stdev` | 13.8077 | tokens | 91 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 14.0, "p75": 32.0, "p90": 41.0} | tokens | 91 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 16, "16-20": 16, "21-25": 7, "26-30": 13, "31-40": 15, "41+": 12, "6-10": 7} | sentences | 91 |  |
| `sentence.length.cv` | 0.568 | ratio | 91 |  |
| `paragraph.count` | 27 | paragraphs | 27 |  |
| `paragraph.sentence_count.mean` | 3.3704 | sentences/paragraph | 27 |  |
| `paragraph.word_count.mean` | 81.9259 | tokens/paragraph | 27 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1852 | ratio | 27 |  |
| `dialogue.character_ratio` | 0.0654 | ratio | 27 |  |
| `lexical.token_count` | 2212 | tokens | 2212 |  |
| `lexical.type_count` | 743 | types | 743 |  |
| `lexical.type_token_ratio` | 0.3359 | ratio | 2212 |  |
| `lexical.mattr` | 0.8234 | ratio | 2212 |  |
| `lexical.mtld` | 96.2207 | tokens/factor | 2212 |  |
| `lexical.hapax_ratio` | 0.2306 | ratio | 2212 |  |
| `repetition.repeated_content_word_types` | 149 | types | 942 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "bennet"}, {"count": 14, "word": "mr"}, {"count": 10, "word": "mrs"}, {"count": 10, "word": "now"}, {"count": 9, "word": "soon"}, {"count": 9, "word": "will"}, {"count": 8, "word": "marriage"}, {"count": 7, "word": "daughter"}, {"count": 7, "word": "might"}, {"count": 6, "word": "little"}, {"count": 6, "word": "lydia"}, {"count": 6, "word": "wickham"}, {"count": 5, "word": "first"}, {"count": 5, "word": "husband"}, {"count": 4, "word": "advantage"}, {"count": 4, "word": "brother"}, {"count": 4, "word": "come"}, {"count": 4, "word": "done"}, {"count": 4, "word": "family"}, {"count": 4, "word": "gardiner"}] | word-count list | 942 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 110 | ngram types | 2212 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "mrs bennet"}, {"count": 6, "n": 2, "ngram": "mr bennet"}, {"count": 5, "n": 3, "ngram": "as soon as"}, {"count": 5, "n": 2, "ngram": "as soon"}, {"count": 5, "n": 2, "ngram": "soon as"}, {"count": 4, "n": 2, "ngram": "bennet had"}, {"count": 4, "n": 2, "ngram": "her husband"}, {"count": 4, "n": 2, "ngram": "his brother"}, {"count": 4, "n": 2, "ngram": "the north"}, {"count": 3, "n": 3, "ngram": "to his brother"}] | ngram-count list | 2212 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.017 | ratio | 942 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.9637 | score | 2211 |  |
| `readability.flesch_kincaid_grade` | 11.8404 | grade | 2211 |  |
| `readability.coleman_liau_index` | 9.5978 | grade | 2211 |  |
| `readability.automated_readability_index` | 12.691 | grade | 2211 |  |
| `readability.smog_index` | 13.4371 | grade | 86 |  |
| `syntax.clause_marker_rate` | 10.9855 | markers/100 tokens | 2212 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2893 | markers/100 tokens | 2212 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3516 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3956 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.011 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.022 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7473 | commas/sentence | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5371 | tokens/100 tokens | 2212 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LI.

Section ID: `s054`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 109 | sentences | 109 |  |
| `sentence.length.mean` | 19.0826 | tokens/sentence | 109 |  |
| `sentence.length.median` | 15 | tokens/sentence | 109 |  |
| `sentence.length.stdev` | 14.1253 | tokens | 109 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 9.0, "p75": 25.0, "p90": 39.2} | tokens | 109 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 20, "16-20": 15, "21-25": 14, "26-30": 4, "31-40": 12, "41+": 9, "6-10": 25} | sentences | 109 |  |
| `sentence.length.cv` | 0.7402 | ratio | 109 |  |
| `paragraph.count` | 43 | paragraphs | 43 |  |
| `paragraph.sentence_count.mean` | 2.5349 | sentences/paragraph | 43 |  |
| `paragraph.word_count.mean` | 48.3721 | tokens/paragraph | 43 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5349 | ratio | 43 |  |
| `dialogue.character_ratio` | 0.3211 | ratio | 43 |  |
| `lexical.token_count` | 2080 | tokens | 2080 |  |
| `lexical.type_count` | 645 | types | 645 |  |
| `lexical.type_token_ratio` | 0.3101 | ratio | 2080 |  |
| `lexical.mattr` | 0.8323 | ratio | 2080 |  |
| `lexical.mtld` | 105.8971 | tokens/factor | 2080 |  |
| `lexical.hapax_ratio` | 0.1928 | ratio | 2080 |  |
| `repetition.repeated_content_word_types` | 159 | types | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "elizabeth"}, {"count": 14, "word": "lydia"}, {"count": 10, "word": "wickham"}, {"count": 9, "word": "know"}, {"count": 9, "word": "must"}, {"count": 9, "word": "said"}, {"count": 7, "word": "away"}, {"count": 7, "word": "married"}, {"count": 7, "word": "time"}, {"count": 6, "word": "go"}, {"count": 6, "word": "jane"}, {"count": 6, "word": "mr"}, {"count": 6, "word": "one"}, {"count": 6, "word": "well"}, {"count": 5, "word": "aunt"}, {"count": 5, "word": "came"}, {"count": 5, "word": "good"}, {"count": 5, "word": "like"}, {"count": 5, "word": "may"}, {"count": 5, "word": "mrs"}] | word-count list | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 120 | ngram types | 2080 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "i shall"}, {"count": 4, "n": 2, "ngram": "my uncle"}, {"count": 4, "n": 2, "ngram": "the time"}, {"count": 4, "n": 2, "ngram": "you know"}, {"count": 4, "n": 2, "ngram": "you may"}, {"count": 3, "n": 3, "ngram": "i am sure"}, {"count": 3, "n": 2, "ngram": "a fortnight"}, {"count": 3, "n": 2, "ngram": "am sure"}, {"count": 3, "n": 2, "ngram": "and jane"}, {"count": 3, "n": 2, "ngram": "elizabeth was"}] | ngram-count list | 2080 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0421 | ratio | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.386 | score | 2080 |  |
| `readability.flesch_kincaid_grade` | 8.7377 | grade | 2080 |  |
| `readability.coleman_liau_index` | 7.4076 | grade | 2080 |  |
| `readability.automated_readability_index` | 8.431 | grade | 2080 |  |
| `readability.smog_index` | 11.0096 | grade | 103 |  |
| `syntax.clause_marker_rate` | 9.9519 | markers/100 tokens | 2080 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7981 | markers/100 tokens | 2080 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2294 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4587 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.055 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1284 | ratio | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6606 | commas/sentence | 109 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3462 | tokens/100 tokens | 2080 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LII.

Section ID: `s055`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 167 | sentences | 167 |  |
| `sentence.length.mean` | 18.1737 | tokens/sentence | 167 |  |
| `sentence.length.median` | 15 | tokens/sentence | 167 |  |
| `sentence.length.stdev` | 14.1375 | tokens | 167 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 8.0, "p75": 25.0, "p90": 35.4} | tokens | 167 |  |
| `sentence.length.histogram` | {"0-5": 24, "11-15": 30, "16-20": 27, "21-25": 15, "26-30": 14, "31-40": 15, "41+": 11, "6-10": 31} | sentences | 167 |  |
| `sentence.length.cv` | 0.7779 | ratio | 167 |  |
| `paragraph.count` | 42 | paragraphs | 42 |  |
| `paragraph.sentence_count.mean` | 3.9762 | sentences/paragraph | 42 |  |
| `paragraph.word_count.mean` | 72.2619 | tokens/paragraph | 42 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7857 | ratio | 42 |  |
| `dialogue.character_ratio` | 0.1849 | ratio | 42 |  |
| `lexical.token_count` | 3035 | tokens | 3035 |  |
| `lexical.type_count` | 846 | types | 846 |  |
| `lexical.type_token_ratio` | 0.2787 | ratio | 3035 |  |
| `lexical.mattr` | 0.827 | ratio | 3035 |  |
| `lexical.mtld` | 98.3108 | tokens/factor | 3035 |  |
| `lexical.hapax_ratio` | 0.172 | ratio | 3035 |  |
| `repetition.repeated_content_word_types` | 226 | types | 1238 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "wickham"}, {"count": 13, "word": "mr"}, {"count": 11, "word": "must"}, {"count": 10, "word": "darcy"}, {"count": 10, "word": "uncle"}, {"count": 8, "word": "done"}, {"count": 8, "word": "know"}, {"count": 8, "word": "much"}, {"count": 7, "word": "lydia"}, {"count": 7, "word": "never"}, {"count": 7, "word": "soon"}, {"count": 7, "word": "though"}, {"count": 7, "word": "town"}, {"count": 7, "word": "us"}, {"count": 6, "word": "dear"}, {"count": 6, "word": "first"}, {"count": 6, "word": "letter"}, {"count": 6, "word": "little"}, {"count": 6, "word": "nothing"}, {"count": 6, "word": "sister"}] | word-count list | 1238 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 145 | ngram types | 3035 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "your uncle"}, {"count": 7, "n": 2, "ngram": "mr darcy"}, {"count": 6, "n": 2, "ngram": "my dear"}, {"count": 5, "n": 2, "ngram": "able to"}, {"count": 4, "n": 3, "ngram": "as soon as"}, {"count": 4, "n": 2, "ngram": "as soon"}, {"count": 4, "n": 2, "ngram": "must be"}, {"count": 4, "n": 2, "ngram": "soon as"}, {"count": 4, "n": 2, "ngram": "you know"}, {"count": 3, "n": 3, "ngram": "been able to"}] | ngram-count list | 3035 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0178 | ratio | 1238 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.7741 | score | 3034 |  |
| `readability.flesch_kincaid_grade` | 8.7161 | grade | 3034 |  |
| `readability.coleman_liau_index` | 7.7445 | grade | 3034 |  |
| `readability.automated_readability_index` | 8.2656 | grade | 3034 |  |
| `readability.smog_index` | 11.4846 | grade | 158 |  |
| `syntax.clause_marker_rate` | 10.313 | markers/100 tokens | 3035 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9094 | markers/100 tokens | 3035 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1557 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3593 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0599 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0539 | ratio | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3174 | commas/sentence | 167 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5486 | tokens/100 tokens | 3035 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LIII.

Section ID: `s056`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 160 | sentences | 160 |  |
| `sentence.length.mean` | 18.425 | tokens/sentence | 160 |  |
| `sentence.length.median` | 16 | tokens/sentence | 160 |  |
| `sentence.length.stdev` | 12.2783 | tokens | 160 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 25.0, "p90": 34.1} | tokens | 160 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 28, "16-20": 22, "21-25": 22, "26-30": 9, "31-40": 18, "41+": 10, "6-10": 34} | sentences | 160 |  |
| `sentence.length.cv` | 0.6664 | ratio | 160 |  |
| `paragraph.count` | 63 | paragraphs | 63 |  |
| `paragraph.sentence_count.mean` | 2.5397 | sentences/paragraph | 63 |  |
| `paragraph.word_count.mean` | 46.7937 | tokens/paragraph | 63 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4921 | ratio | 63 |  |
| `dialogue.character_ratio` | 0.3908 | ratio | 63 |  |
| `lexical.token_count` | 2948 | tokens | 2948 |  |
| `lexical.type_count` | 816 | types | 816 |  |
| `lexical.type_token_ratio` | 0.2768 | ratio | 2948 |  |
| `lexical.mattr` | 0.8338 | ratio | 2948 |  |
| `lexical.mtld` | 118.6838 | tokens/factor | 2948 |  |
| `lexical.hapax_ratio` | 0.1696 | ratio | 2948 |  |
| `repetition.repeated_content_word_types` | 225 | types | 1312 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "mr"}, {"count": 20, "word": "said"}, {"count": 15, "word": "know"}, {"count": 14, "word": "elizabeth"}, {"count": 14, "word": "mrs"}, {"count": 14, "word": "will"}, {"count": 13, "word": "bingley"}, {"count": 13, "word": "jane"}, {"count": 12, "word": "bennet"}, {"count": 10, "word": "see"}, {"count": 10, "word": "sister"}, {"count": 9, "word": "looked"}, {"count": 9, "word": "without"}, {"count": 8, "word": "come"}, {"count": 8, "word": "coming"}, {"count": 8, "word": "much"}, {"count": 8, "word": "must"}, {"count": 8, "word": "never"}, {"count": 8, "word": "one"}, {"count": 8, "word": "soon"}] | word-count list | 1312 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 205 | ngram types | 2948 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "mrs bennet"}, {"count": 8, "n": 2, "ngram": "mr bingley"}, {"count": 6, "n": 2, "ngram": "her sister"}, {"count": 5, "n": 2, "ngram": "mr darcy"}, {"count": 4, "n": 3, "ngram": "as soon as"}, {"count": 4, "n": 2, "ngram": "as soon"}, {"count": 4, "n": 2, "ngram": "her eyes"}, {"count": 4, "n": 2, "ngram": "her mother"}, {"count": 4, "n": 2, "ngram": "his coming"}, {"count": 4, "n": 2, "ngram": "in derbyshire"}] | ngram-count list | 2948 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0297 | ratio | 1312 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.6038 | score | 2948 |  |
| `readability.flesch_kincaid_grade` | 8.5549 | grade | 2948 |  |
| `readability.coleman_liau_index` | 7.5858 | grade | 2948 |  |
| `readability.automated_readability_index` | 8.0588 | grade | 2948 |  |
| `readability.smog_index` | 11.1032 | grade | 155 |  |
| `syntax.clause_marker_rate` | 11.0923 | markers/100 tokens | 2948 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.156 | markers/100 tokens | 2948 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1688 | ratio | 160 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3688 | ratio | 160 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0437 | ratio | 160 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 160 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 160 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1533 | tokens/100 tokens | 2948 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LIV.

Section ID: `s057`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 97 | sentences | 97 |  |
| `sentence.length.mean` | 16.6186 | tokens/sentence | 97 |  |
| `sentence.length.median` | 13 | tokens/sentence | 97 |  |
| `sentence.length.stdev` | 13.0348 | tokens | 97 |  |
| `sentence.length.percentiles` | {"p10": 3.6, "p25": 7.0, "p75": 21.0, "p90": 34.6} | tokens | 97 |  |
| `sentence.length.histogram` | {"0-5": 16, "11-15": 17, "16-20": 13, "21-25": 9, "26-30": 4, "31-40": 10, "41+": 5, "6-10": 23} | sentences | 97 |  |
| `sentence.length.cv` | 0.7844 | ratio | 97 |  |
| `paragraph.count` | 40 | paragraphs | 40 |  |
| `paragraph.sentence_count.mean` | 2.425 | sentences/paragraph | 40 |  |
| `paragraph.word_count.mean` | 40.3 | tokens/paragraph | 40 |  |
| `paragraph.dialogue_tagged_ratio` | 0.525 | ratio | 40 |  |
| `dialogue.character_ratio` | 0.3784 | ratio | 40 |  |
| `lexical.token_count` | 1612 | tokens | 1612 |  |
| `lexical.type_count` | 568 | types | 568 |  |
| `lexical.type_token_ratio` | 0.3524 | ratio | 1612 |  |
| `lexical.mattr` | 0.8261 | ratio | 1612 |  |
| `lexical.mtld` | 109.01 | tokens/factor | 1612 |  |
| `lexical.hapax_ratio` | 0.2177 | ratio | 1612 |  |
| `repetition.repeated_content_word_types` | 142 | types | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "elizabeth"}, {"count": 11, "word": "said"}, {"count": 7, "word": "mrs"}, {"count": 7, "word": "think"}, {"count": 6, "word": "bennet"}, {"count": 6, "word": "ever"}, {"count": 5, "word": "now"}, {"count": 5, "word": "pleasure"}, {"count": 5, "word": "sister"}, {"count": 5, "word": "well"}, {"count": 4, "word": "behaviour"}, {"count": 4, "word": "come"}, {"count": 4, "word": "darcy"}, {"count": 4, "word": "enough"}, {"count": 4, "word": "gentlemen"}, {"count": 4, "word": "jane"}, {"count": 4, "word": "last"}, {"count": 4, "word": "make"}, {"count": 4, "word": "man"}, {"count": 4, "word": "mr"}] | word-count list | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 66 | ngram types | 1612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "her sister"}, {"count": 4, "n": 2, "ngram": "mrs bennet"}, {"count": 4, "n": 2, "ngram": "said she"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "enough to"}, {"count": 3, "n": 2, "ngram": "mr darcy"}, {"count": 3, "n": 2, "ngram": "my dear"}, {"count": 3, "n": 2, "ngram": "opportunity of"}, {"count": 3, "n": 2, "ngram": "the evening"}, {"count": 3, "n": 2, "ngram": "the gentlemen"}] | ngram-count list | 1612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0348 | ratio | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.7495 | score | 1612 |  |
| `readability.flesch_kincaid_grade` | 8.5882 | grade | 1612 |  |
| `readability.coleman_liau_index` | 7.9643 | grade | 1612 |  |
| `readability.automated_readability_index` | 7.9709 | grade | 1612 |  |
| `readability.smog_index` | 11.1626 | grade | 89 |  |
| `syntax.clause_marker_rate` | 9.6774 | markers/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8387 | markers/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1546 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4227 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.134 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0928 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3196 | commas/sentence | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1166 | tokens/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LV.

Section ID: `s058`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 131 | sentences | 131 |  |
| `sentence.length.mean` | 17.7634 | tokens/sentence | 131 |  |
| `sentence.length.median` | 14 | tokens/sentence | 131 |  |
| `sentence.length.stdev` | 12.796 | tokens | 131 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 25.0, "p90": 34.0} | tokens | 131 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 27, "16-20": 18, "21-25": 11, "26-30": 11, "31-40": 13, "41+": 8, "6-10": 25} | sentences | 131 |  |
| `sentence.length.cv` | 0.7204 | ratio | 131 |  |
| `paragraph.count` | 58 | paragraphs | 58 |  |
| `paragraph.sentence_count.mean` | 2.2586 | sentences/paragraph | 58 |  |
| `paragraph.word_count.mean` | 40.1207 | tokens/paragraph | 58 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4483 | ratio | 58 |  |
| `dialogue.character_ratio` | 0.3125 | ratio | 58 |  |
| `lexical.token_count` | 2327 | tokens | 2327 |  |
| `lexical.type_count` | 704 | types | 704 |  |
| `lexical.type_token_ratio` | 0.3025 | ratio | 2327 |  |
| `lexical.mattr` | 0.8308 | ratio | 2327 |  |
| `lexical.mtld` | 102.5498 | tokens/factor | 2327 |  |
| `lexical.hapax_ratio` | 0.1835 | ratio | 2327 |  |
| `repetition.repeated_content_word_types` | 185 | types | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "jane"}, {"count": 17, "word": "elizabeth"}, {"count": 13, "word": "bingley"}, {"count": 12, "word": "said"}, {"count": 11, "word": "bennet"}, {"count": 10, "word": "happy"}, {"count": 10, "word": "mrs"}, {"count": 10, "word": "will"}, {"count": 9, "word": "kitty"}, {"count": 9, "word": "time"}, {"count": 8, "word": "good"}, {"count": 8, "word": "mother"}, {"count": 8, "word": "mr"}, {"count": 7, "word": "come"}, {"count": 7, "word": "dear"}, {"count": 7, "word": "ever"}, {"count": 7, "word": "must"}, {"count": 7, "word": "nothing"}, {"count": 7, "word": "sister"}, {"count": 7, "word": "soon"}] | word-count list | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 116 | ngram types | 2327 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "mrs bennet"}, {"count": 6, "n": 2, "ngram": "my dear"}, {"count": 5, "n": 2, "ngram": "her mother"}, {"count": 5, "n": 2, "ngram": "her sister"}, {"count": 4, "n": 3, "ngram": "as soon as"}, {"count": 4, "n": 2, "ngram": "as soon"}, {"count": 4, "n": 2, "ngram": "mr bennet"}, {"count": 4, "n": 2, "ngram": "soon as"}, {"count": 4, "n": 2, "ngram": "the door"}, {"count": 4, "n": 2, "ngram": "will be"}] | ngram-count list | 2327 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0391 | ratio | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.1298 | score | 2327 |  |
| `readability.flesch_kincaid_grade` | 8.7998 | grade | 2327 |  |
| `readability.coleman_liau_index` | 8.2045 | grade | 2327 |  |
| `readability.automated_readability_index` | 8.3798 | grade | 2327 |  |
| `readability.smog_index` | 11.5871 | grade | 125 |  |
| `syntax.clause_marker_rate` | 10.3567 | markers/100 tokens | 2327 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3404 | markers/100 tokens | 2327 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.145 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4427 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0992 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1069 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5344 | commas/sentence | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7619 | tokens/100 tokens | 2327 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LVI.

Section ID: `s059`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 197 | sentences | 197 |  |
| `sentence.length.mean` | 13.9543 | tokens/sentence | 197 |  |
| `sentence.length.median` | 11 | tokens/sentence | 197 |  |
| `sentence.length.stdev` | 9.5611 | tokens | 197 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.0, "p75": 20.0, "p90": 26.0} | tokens | 197 |  |
| `sentence.length.histogram` | {"0-5": 31, "11-15": 39, "16-20": 20, "21-25": 26, "26-30": 8, "31-40": 10, "41+": 4, "6-10": 59} | sentences | 197 |  |
| `sentence.length.cv` | 0.6852 | ratio | 197 |  |
| `paragraph.count` | 82 | paragraphs | 82 |  |
| `paragraph.sentence_count.mean` | 2.4024 | sentences/paragraph | 82 |  |
| `paragraph.word_count.mean` | 33.5244 | tokens/paragraph | 82 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7195 | ratio | 82 |  |
| `dialogue.character_ratio` | 0.7158 | ratio | 82 |  |
| `lexical.token_count` | 2749 | tokens | 2749 |  |
| `lexical.type_count` | 795 | types | 795 |  |
| `lexical.type_token_ratio` | 0.2892 | ratio | 2749 |  |
| `lexical.mattr` | 0.8125 | ratio | 2749 |  |
| `lexical.mtld` | 85.5761 | tokens/factor | 2749 |  |
| `lexical.hapax_ratio` | 0.1852 | ratio | 2749 |  |
| `repetition.repeated_content_word_types` | 192 | types | 1194 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "elizabeth"}, {"count": 19, "word": "will"}, {"count": 18, "word": "bennet"}, {"count": 16, "word": "lady"}, {"count": 15, "word": "miss"}, {"count": 14, "word": "catherine"}, {"count": 10, "word": "ladyship"}, {"count": 10, "word": "nephew"}, {"count": 9, "word": "know"}, {"count": 9, "word": "make"}, {"count": 9, "word": "must"}, {"count": 9, "word": "said"}, {"count": 9, "word": "say"}, {"count": 9, "word": "shall"}, {"count": 8, "word": "family"}, {"count": 8, "word": "mother"}, {"count": 8, "word": "though"}, {"count": 8, "word": "well"}, {"count": 7, "word": "may"}, {"count": 7, "word": "mr"}] | word-count list | 1194 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 171 | ngram types | 2749 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "lady catherine"}, {"count": 12, "n": 2, "ngram": "miss bennet"}, {"count": 6, "n": 2, "ngram": "i shall"}, {"count": 6, "n": 2, "ngram": "mr darcy"}, {"count": 5, "n": 2, "ngram": "her ladyship"}, {"count": 5, "n": 2, "ngram": "mrs bennet"}, {"count": 5, "n": 2, "ngram": "the world"}, {"count": 5, "n": 2, "ngram": "to say"}, {"count": 5, "n": 2, "ngram": "your ladyship"}, {"count": 4, "n": 2, "ngram": "a report"}] | ngram-count list | 2749 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0444 | ratio | 1194 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.1095 | score | 2748 |  |
| `readability.flesch_kincaid_grade` | 7.7689 | grade | 2748 |  |
| `readability.coleman_liau_index` | 7.8286 | grade | 2748 |  |
| `readability.automated_readability_index` | 6.5842 | grade | 2748 |  |
| `readability.smog_index` | 11.175 | grade | 183 |  |
| `syntax.clause_marker_rate` | 8.3667 | markers/100 tokens | 2749 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7468 | markers/100 tokens | 2749 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.203 | ratio | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3249 | ratio | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1827 | ratio | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0609 | ratio | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1015 | commas/sentence | 197 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2368 | tokens/100 tokens | 2749 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LVII.

Section ID: `s060`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 77 | sentences | 77 |  |
| `sentence.length.mean` | 21.6234 | tokens/sentence | 77 |  |
| `sentence.length.median` | 19 | tokens/sentence | 77 |  |
| `sentence.length.stdev` | 15.7505 | tokens | 77 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 9.0, "p75": 29.0, "p90": 44.4} | tokens | 77 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 10, "16-20": 8, "21-25": 6, "26-30": 11, "31-40": 5, "41+": 13, "6-10": 12} | sentences | 77 |  |
| `sentence.length.cv` | 0.7284 | ratio | 77 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 3.08 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 66.6 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0.48 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.5353 | ratio | 25 |  |
| `lexical.token_count` | 1665 | tokens | 1665 |  |
| `lexical.type_count` | 606 | types | 606 |  |
| `lexical.type_token_ratio` | 0.364 | ratio | 1665 |  |
| `lexical.mattr` | 0.8384 | ratio | 1665 |  |
| `lexical.mtld` | 113.4319 | tokens/factor | 1665 |  |
| `lexical.hapax_ratio` | 0.245 | ratio | 1665 |  |
| `repetition.repeated_content_word_types` | 113 | types | 721 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "elizabeth"}, {"count": 8, "word": "letter"}, {"count": 8, "word": "mr"}, {"count": 7, "word": "lady"}, {"count": 7, "word": "much"}, {"count": 6, "word": "catherine"}, {"count": 6, "word": "lizzy"}, {"count": 6, "word": "marriage"}, {"count": 6, "word": "might"}, {"count": 6, "word": "never"}, {"count": 5, "word": "aunt"}, {"count": 5, "word": "give"}, {"count": 5, "word": "said"}, {"count": 4, "word": "collins"}, {"count": 4, "word": "cousin"}, {"count": 4, "word": "father"}, {"count": 4, "word": "know"}, {"count": 4, "word": "look"}, {"count": 4, "word": "make"}, {"count": 4, "word": "may"}] | word-count list | 721 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 63 | ngram types | 1665 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "lady catherine"}, {"count": 4, "n": 2, "ngram": "a letter"}, {"count": 4, "n": 2, "ngram": "her father"}, {"count": 4, "n": 2, "ngram": "his aunt"}, {"count": 4, "n": 2, "ngram": "i shall"}, {"count": 4, "n": 2, "ngram": "my cousin"}, {"count": 3, "n": 2, "ngram": "let me"}, {"count": 3, "n": 2, "ngram": "mr collins"}, {"count": 3, "n": 2, "ngram": "mr darcy"}, {"count": 3, "n": 2, "ngram": "the marriage"}] | ngram-count list | 1665 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0264 | ratio | 721 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.9775 | score | 1664 |  |
| `readability.flesch_kincaid_grade` | 11.4134 | grade | 1664 |  |
| `readability.coleman_liau_index` | 9.3511 | grade | 1664 |  |
| `readability.automated_readability_index` | 11.4465 | grade | 1664 |  |
| `readability.smog_index` | 13.6323 | grade | 71 |  |
| `syntax.clause_marker_rate` | 8.8889 | markers/100 tokens | 1665 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4444 | markers/100 tokens | 1665 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2078 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5714 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1039 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1039 | ratio | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6883 | commas/sentence | 77 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3814 | tokens/100 tokens | 1665 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LVIII.

Section ID: `s061`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 137 | sentences | 137 |  |
| `sentence.length.mean` | 17.8394 | tokens/sentence | 137 |  |
| `sentence.length.median` | 14 | tokens/sentence | 137 |  |
| `sentence.length.stdev` | 14.4324 | tokens | 137 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 7.0, "p75": 23.0, "p90": 34.4} | tokens | 137 |  |
| `sentence.length.histogram` | {"0-5": 21, "11-15": 28, "16-20": 25, "21-25": 10, "26-30": 11, "31-40": 10, "41+": 8, "6-10": 24} | sentences | 137 |  |
| `sentence.length.cv` | 0.809 | ratio | 137 |  |
| `paragraph.count` | 50 | paragraphs | 50 |  |
| `paragraph.sentence_count.mean` | 2.74 | sentences/paragraph | 50 |  |
| `paragraph.word_count.mean` | 48.88 | tokens/paragraph | 50 |  |
| `paragraph.dialogue_tagged_ratio` | 0.68 | ratio | 50 |  |
| `dialogue.character_ratio` | 0.6458 | ratio | 50 |  |
| `lexical.token_count` | 2444 | tokens | 2444 |  |
| `lexical.type_count` | 765 | types | 765 |  |
| `lexical.type_token_ratio` | 0.313 | ratio | 2444 |  |
| `lexical.mattr` | 0.8129 | ratio | 2444 |  |
| `lexical.mtld` | 93.2764 | tokens/factor | 2444 |  |
| `lexical.hapax_ratio` | 0.2034 | ratio | 2444 |  |
| `repetition.repeated_content_word_types` | 180 | types | 1031 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "elizabeth"}, {"count": 13, "word": "said"}, {"count": 9, "word": "much"}, {"count": 9, "word": "must"}, {"count": 9, "word": "think"}, {"count": 8, "word": "darcy"}, {"count": 8, "word": "though"}, {"count": 7, "word": "bingley"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "soon"}, {"count": 7, "word": "will"}, {"count": 6, "word": "believe"}, {"count": 6, "word": "felt"}, {"count": 6, "word": "might"}, {"count": 6, "word": "never"}, {"count": 6, "word": "time"}, {"count": 6, "word": "told"}, {"count": 5, "word": "easily"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "every"}] | word-count list | 1031 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 116 | ngram types | 2444 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "said he"}, {"count": 4, "n": 2, "ngram": "the letter"}, {"count": 3, "n": 3, "ngram": "was too much"}, {"count": 3, "n": 2, "ngram": "doubt of"}, {"count": 3, "n": 2, "ngram": "his friend"}, {"count": 3, "n": 2, "ngram": "i believe"}, {"count": 3, "n": 2, "ngram": "i believed"}, {"count": 3, "n": 2, "ngram": "i felt"}, {"count": 3, "n": 2, "ngram": "i hope"}, {"count": 3, "n": 2, "ngram": "i knew"}] | ngram-count list | 2444 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0301 | ratio | 1031 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.9636 | score | 2443 |  |
| `readability.flesch_kincaid_grade` | 9.2144 | grade | 2443 |  |
| `readability.coleman_liau_index` | 8.4914 | grade | 2443 |  |
| `readability.automated_readability_index` | 8.5628 | grade | 2443 |  |
| `readability.smog_index` | 12.1068 | grade | 132 |  |
| `syntax.clause_marker_rate` | 9.6563 | markers/100 tokens | 2444 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0327 | markers/100 tokens | 2444 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1898 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4015 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0657 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0292 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4234 | commas/sentence | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2913 | tokens/100 tokens | 2444 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LIX.

Section ID: `s062`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 161 | sentences | 161 |  |
| `sentence.length.mean` | 15.4224 | tokens/sentence | 161 |  |
| `sentence.length.median` | 11 | tokens/sentence | 161 |  |
| `sentence.length.stdev` | 13.8513 | tokens | 161 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 20.0, "p90": 31.0} | tokens | 161 |  |
| `sentence.length.histogram` | {"0-5": 30, "11-15": 28, "16-20": 18, "21-25": 11, "26-30": 10, "31-40": 8, "41+": 9, "6-10": 47} | sentences | 161 |  |
| `sentence.length.cv` | 0.8981 | ratio | 161 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 3.0962 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 47.75 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5385 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.476 | ratio | 52 |  |
| `lexical.token_count` | 2483 | tokens | 2483 |  |
| `lexical.type_count` | 720 | types | 720 |  |
| `lexical.type_token_ratio` | 0.29 | ratio | 2483 |  |
| `lexical.mattr` | 0.8269 | ratio | 2483 |  |
| `lexical.mtld` | 101.6739 | tokens/factor | 2483 |  |
| `lexical.hapax_ratio` | 0.1752 | ratio | 2483 |  |
| `repetition.repeated_content_word_types` | 195 | types | 1091 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "lizzy"}, {"count": 17, "word": "mr"}, {"count": 15, "word": "darcy"}, {"count": 15, "word": "will"}, {"count": 13, "word": "know"}, {"count": 12, "word": "elizabeth"}, {"count": 10, "word": "bennet"}, {"count": 10, "word": "dear"}, {"count": 10, "word": "now"}, {"count": 9, "word": "nothing"}, {"count": 9, "word": "said"}, {"count": 8, "word": "jane"}, {"count": 8, "word": "quite"}, {"count": 8, "word": "shall"}, {"count": 7, "word": "bingley"}, {"count": 7, "word": "good"}, {"count": 7, "word": "happy"}, {"count": 7, "word": "love"}, {"count": 7, "word": "must"}, {"count": 7, "word": "really"}] | word-count list | 1091 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 128 | ngram types | 2483 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "mr darcy"}, {"count": 6, "n": 2, "ngram": "mrs bennet"}, {"count": 6, "n": 2, "ngram": "you will"}, {"count": 5, "n": 2, "ngram": "i know"}, {"count": 5, "n": 2, "ngram": "i must"}, {"count": 5, "n": 2, "ngram": "will be"}, {"count": 4, "n": 2, "ngram": "and elizabeth"}, {"count": 4, "n": 2, "ngram": "dear lizzy"}, {"count": 4, "n": 2, "ngram": "her mother"}, {"count": 4, "n": 2, "ngram": "i shall"}] | ngram-count list | 2483 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0467 | ratio | 1091 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.8874 | score | 2482 |  |
| `readability.flesch_kincaid_grade` | 7.464 | grade | 2482 |  |
| `readability.coleman_liau_index` | 7.2928 | grade | 2482 |  |
| `readability.automated_readability_index` | 6.5132 | grade | 2482 |  |
| `readability.smog_index` | 10.6168 | grade | 156 |  |
| `syntax.clause_marker_rate` | 9.7463 | markers/100 tokens | 2483 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0274 | markers/100 tokens | 2483 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0807 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.441 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1304 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1553 | ratio | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.205 | commas/sentence | 161 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.329 | tokens/100 tokens | 2483 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LX.

Section ID: `s063`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 89 | sentences | 89 |  |
| `sentence.length.mean` | 17.8539 | tokens/sentence | 89 |  |
| `sentence.length.median` | 14 | tokens/sentence | 89 |  |
| `sentence.length.stdev` | 15.0008 | tokens | 89 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 22.0, "p90": 37.0} | tokens | 89 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 16, "16-20": 17, "21-25": 7, "26-30": 4, "31-40": 6, "41+": 7, "6-10": 20} | sentences | 89 |  |
| `sentence.length.cv` | 0.8402 | ratio | 89 |  |
| `paragraph.count` | 31 | paragraphs | 31 |  |
| `paragraph.sentence_count.mean` | 2.871 | sentences/paragraph | 31 |  |
| `paragraph.word_count.mean` | 51.2581 | tokens/paragraph | 31 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6774 | ratio | 31 |  |
| `dialogue.character_ratio` | 0.5912 | ratio | 31 |  |
| `lexical.token_count` | 1589 | tokens | 1589 |  |
| `lexical.type_count` | 564 | types | 564 |  |
| `lexical.type_token_ratio` | 0.3549 | ratio | 1589 |  |
| `lexical.mattr` | 0.801 | ratio | 1589 |  |
| `lexical.mtld` | 79.1926 | tokens/factor | 1589 |  |
| `lexical.hapax_ratio` | 0.2366 | ratio | 1589 |  |
| `repetition.repeated_content_word_types` | 114 | types | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "mr"}, {"count": 7, "word": "lady"}, {"count": 7, "word": "much"}, {"count": 6, "word": "darcy"}, {"count": 6, "word": "elizabeth"}, {"count": 6, "word": "will"}, {"count": 5, "word": "catherine"}, {"count": 5, "word": "give"}, {"count": 5, "word": "jane"}, {"count": 5, "word": "made"}, {"count": 5, "word": "make"}, {"count": 5, "word": "might"}, {"count": 5, "word": "must"}, {"count": 5, "word": "though"}, {"count": 4, "word": "come"}, {"count": 4, "word": "done"}, {"count": 4, "word": "ever"}, {"count": 4, "word": "letter"}, {"count": 4, "word": "long"}, {"count": 4, "word": "love"}] | word-count list | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 57 | ngram types | 1589 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "lady catherine"}, {"count": 5, "n": 2, "ngram": "mr darcy"}, {"count": 4, "n": 2, "ngram": "to make"}, {"count": 3, "n": 2, "ngram": "and though"}, {"count": 3, "n": 2, "ngram": "as well"}, {"count": 3, "n": 2, "ngram": "to give"}, {"count": 2, "n": 3, "ngram": "as much as"}, {"count": 2, "n": 3, "ngram": "as well as"}, {"count": 2, "n": 3, "ngram": "her delight and"}, {"count": 2, "n": 3, "ngram": "in the world"}] | ngram-count list | 1589 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0399 | ratio | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.9066 | score | 1589 |  |
| `readability.flesch_kincaid_grade` | 8.9402 | grade | 1589 |  |
| `readability.coleman_liau_index` | 7.8615 | grade | 1589 |  |
| `readability.automated_readability_index` | 8.5406 | grade | 1589 |  |
| `readability.smog_index` | 11.4052 | grade | 81 |  |
| `syntax.clause_marker_rate` | 11.0761 | markers/100 tokens | 1589 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9087 | markers/100 tokens | 1589 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1124 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4831 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1348 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0449 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2135 | commas/sentence | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3216 | tokens/100 tokens | 1589 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER LXI.

Section ID: `s064`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 25.5306 | tokens/sentence | 49 |  |
| `sentence.length.median` | 21 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 18.991 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 12.0, "p75": 33.0, "p90": 50.4} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 5, "16-20": 7, "21-25": 6, "26-30": 6, "31-40": 6, "41+": 9, "6-10": 3} | sentences | 49 |  |
| `sentence.length.cv` | 0.7439 | ratio | 49 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 2.7222 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 69.5 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1111 | ratio | 18 |  |
| `dialogue.character_ratio` | 0.0013 | ratio | 18 |  |
| `lexical.token_count` | 1251 | tokens | 1251 |  |
| `lexical.type_count` | 505 | types | 505 |  |
| `lexical.type_token_ratio` | 0.4037 | ratio | 1251 |  |
| `lexical.mattr` | 0.819 | ratio | 1251 |  |
| `lexical.mtld` | 98.2254 | tokens/factor | 1251 |  |
| `lexical.hapax_ratio` | 0.2758 | ratio | 1251 |  |
| `repetition.repeated_content_word_types` | 94 | types | 585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "darcy"}, {"count": 8, "word": "elizabeth"}, {"count": 6, "word": "always"}, {"count": 5, "word": "marriage"}, {"count": 5, "word": "mrs"}, {"count": 5, "word": "pemberley"}, {"count": 5, "word": "sisters"}, {"count": 4, "word": "affection"}, {"count": 4, "word": "even"}, {"count": 4, "word": "every"}, {"count": 4, "word": "home"}, {"count": 4, "word": "lydia"}, {"count": 4, "word": "mr"}, {"count": 4, "word": "place"}, {"count": 4, "word": "though"}, {"count": 4, "word": "wickham"}, {"count": 3, "word": "bingley"}, {"count": 3, "word": "elizabeth's"}, {"count": 3, "word": "end"}, {"count": 3, "word": "frequently"}] | word-count list | 585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 58 | ngram types | 1251 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "in spite of"}, {"count": 3, "n": 2, "ngram": "affection for"}, {"count": 3, "n": 2, "ngram": "at pemberley"}, {"count": 3, "n": 2, "ngram": "her husband"}, {"count": 3, "n": 2, "ngram": "in spite"}, {"count": 3, "n": 2, "ngram": "spite of"}, {"count": 3, "n": 2, "ngram": "well as"}, {"count": 2, "n": 3, "ngram": "affection for her"}, {"count": 2, "n": 3, "ngram": "and in spite"}, {"count": 2, "n": 3, "ngram": "as well as"}] | ngram-count list | 1251 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0256 | ratio | 585 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.6111 | score | 1251 |  |
| `readability.flesch_kincaid_grade` | 14.2971 | grade | 1251 |  |
| `readability.coleman_liau_index` | 10.1668 | grade | 1251 |  |
| `readability.automated_readability_index` | 15.0588 | grade | 1251 |  |
| `readability.smog_index` | 15.3752 | grade | 42 |  |
| `syntax.clause_marker_rate` | 10.2318 | markers/100 tokens | 1251 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4764 | markers/100 tokens | 1251 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1837 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7959 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5188 | tokens/100 tokens | 1251 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
