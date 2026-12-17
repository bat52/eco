# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `7de6441f1d6b920ca4884833272de9eee491a1113b0de537e3ff3fd84aa47e37`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:34:55Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Adventures of Huckleberry Finn

- Document ID: `doc-72c432d33c08`
- Author: Mark Twain
- Source: `76.txt`
- Sections: 47
- Paragraphs: 2229
- Tokens: 112062

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6114 | sentences | 6114 |  |
| `sentence.length.mean` | 18.3288 | tokens/sentence | 6114 |  |
| `sentence.length.median` | 13 | tokens/sentence | 6114 |  |
| `sentence.length.stdev` | 18.6734 | tokens | 6114 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 23.0, "p90": 39.0} | tokens | 6114 |  |
| `sentence.length.histogram` | {"0-5": 1182, "11-15": 1037, "16-20": 679, "21-25": 534, "26-30": 350, "31-40": 421, "41+": 559, "6-10": 1352} | sentences | 6114 |  |
| `sentence.length.cv` | 1.0188 | ratio | 6114 |  |
| `paragraph.count` | 2229 | paragraphs | 2229 |  |
| `paragraph.sentence_count.mean` | 2.7429 | sentences/paragraph | 2229 |  |
| `paragraph.word_count.mean` | 50.2746 | tokens/paragraph | 2229 |  |
| `paragraph.dialogue_tagged_ratio` | 0.594 | ratio | 2229 |  |
| `dialogue.character_ratio` | 0.3436 | ratio | 2229 |  |
| `lexical.token_count` | 112062 | tokens | 112062 |  |
| `lexical.type_count` | 6732 | types | 6732 |  |
| `lexical.type_token_ratio` | 0.0601 | ratio | 112062 |  |
| `lexical.mattr` | 0.7749 | ratio | 112062 |  |
| `lexical.mtld` | 67.8499 | tokens/factor | 112062 |  |
| `lexical.hapax_ratio` | 0.0276 | ratio | 112062 |  |
| `repetition.repeated_content_word_types` | 3482 | types | 50604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 638, "word": "says"}, {"count": 624, "word": "got"}, {"count": 492, "word": "said"}, {"count": 477, "word": "see"}, {"count": 416, "word": "well"}, {"count": 398, "word": "come"}, {"count": 385, "word": "one"}, {"count": 355, "word": "jim"}, {"count": 334, "word": "get"}, {"count": 320, "word": "time"}, {"count": 304, "word": "right"}, {"count": 299, "word": "ain't"}, {"count": 295, "word": "went"}, {"count": 293, "word": "warn't"}, {"count": 278, "word": "good"}, {"count": 276, "word": "go"}, {"count": 274, "word": "just"}, {"count": 273, "word": "way"}, {"count": 266, "word": "like"}, {"count": 264, "word": "around"}] | word-count list | 50604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 18340 | ngram types | 112062 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 163, "n": 2, "ngram": "i says"}, {"count": 141, "n": 2, "ngram": "got to"}, {"count": 137, "n": 2, "ngram": "the king"}, {"count": 136, "n": 2, "ngram": "a little"}, {"count": 131, "n": 2, "ngram": "and says"}, {"count": 126, "n": 2, "ngram": "going to"}, {"count": 123, "n": 2, "ngram": "the duke"}, {"count": 121, "n": 2, "ngram": "he said"}, {"count": 118, "n": 2, "ngram": "to get"}, {"count": 116, "n": 2, "ngram": "the river"}] | ngram-count list | 112062 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0962 | ratio | 50604 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.5889 | score | 112052 |  |
| `readability.flesch_kincaid_grade` | 6.8343 | grade | 112052 |  |
| `readability.coleman_liau_index` | 5.1398 | grade | 112052 |  |
| `readability.automated_readability_index` | 6.5045 | grade | 112052 |  |
| `readability.smog_index` | 8.1739 | grade | 5618 |  |
| `syntax.clause_marker_rate` | 11.6043 | markers/100 tokens | 112062 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0581 | markers/100 tokens | 112062 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0342 | ratio | 6114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0934 | ratio | 6114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1151 | ratio | 6114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0703 | ratio | 6114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3225 | commas/sentence | 6114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2463 | tokens/100 tokens | 112062 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 104 | sentences | 104 |  |
| `sentence.length.mean` | 11.6827 | tokens/sentence | 104 |  |
| `sentence.length.median` | 6.5 | tokens/sentence | 104 |  |
| `sentence.length.stdev` | 20.3585 | tokens | 104 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 2.0, "p75": 12.0, "p90": 19.7} | tokens | 104 |  |
| `sentence.length.histogram` | {"0-5": 50, "11-15": 21, "16-20": 6, "21-25": 2, "26-30": 1, "31-40": 2, "41+": 5, "6-10": 17} | sentences | 104 |  |
| `sentence.length.cv` | 1.7426 | ratio | 104 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 23.3654 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.1156 | ratio | 52 |  |
| `lexical.token_count` | 1215 | tokens | 1215 |  |
| `lexical.type_count` | 629 | types | 629 |  |
| `lexical.type_token_ratio` | 0.5177 | ratio | 1215 |  |
| `lexical.mattr` | 0.8011 | ratio | 1215 |  |
| `lexical.mtld` | 121.3364 | tokens/factor | 1215 |  |
| `lexical.hapax_ratio` | 0.3909 | ratio | 1215 |  |
| `repetition.repeated_content_word_types` | 119 | types | 824 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 43, "word": "chapter"}, {"count": 20, "word": "huck"}, {"count": 14, "word": "jim"}, {"count": 11, "word": "tom"}, {"count": 7, "word": "doctor"}, {"count": 7, "word": "raft"}, {"count": 6, "word": "duke"}, {"count": 5, "word": "find"}, {"count": 5, "word": "king"}, {"count": 5, "word": "old"}, {"count": 4, "word": "dead"}, {"count": 4, "word": "miss"}, {"count": 4, "word": "one"}, {"count": 4, "word": "sawyer"}, {"count": 3, "word": "advises"}, {"count": 3, "word": "around"}, {"count": 3, "word": "attempting"}, {"count": 3, "word": "aunt"}, {"count": 3, "word": "bed"}, {"count": 3, "word": "camp"}] | word-count list | 824 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 99 | ngram types | 1215 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the raft"}, {"count": 5, "n": 2, "ngram": "the doctor"}, {"count": 5, "n": 2, "ngram": "the duke"}, {"count": 4, "n": 2, "ngram": "the king"}, {"count": 4, "n": 2, "ngram": "to find"}, {"count": 4, "n": 2, "ngram": "tom sawyer"}, {"count": 3, "n": 3, "ngram": "attempting to find"}, {"count": 3, "n": 3, "ngram": "on the raft"}, {"count": 3, "n": 3, "ngram": "persons attempting to"}, {"count": 3, "n": 3, "ngram": "to find a"}] | ngram-count list | 1215 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1238 | ratio | 824 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.1057 | score | 1215 |  |
| `readability.flesch_kincaid_grade` | 7.0573 | grade | 1215 |  |
| `readability.coleman_liau_index` | 9.7168 | grade | 1215 |  |
| `readability.automated_readability_index` | 7.0359 | grade | 1215 |  |
| `readability.smog_index` | 9.567 | grade | 100 |  |
| `syntax.clause_marker_rate` | 2.6337 | markers/100 tokens | 1215 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0.4938 | markers/100 tokens | 1215 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0096 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3846 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0673 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0673 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.1154 | commas/sentence | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.823 | tokens/100 tokens | 1215 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: EXPLANATORY

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 23.5 | tokens/sentence | 4 |  |
| `sentence.length.median` | 28.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 12.816 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 9.2, "p25": 20.0, "p75": 32.0, "p90": 33.8} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 1, "31-40": 2, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.5454 | ratio | 4 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 31.3333 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0.0247 | ratio | 3 |  |
| `lexical.token_count` | 94 | tokens | 94 |  |
| `lexical.type_count` | 69 | types | 69 |  |
| `lexical.type_token_ratio` | 0.734 | ratio | 94 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8213 | ratio | 94 |  |
| `lexical.mtld` | 98.9632 | tokens/factor | 94 |  |
| `lexical.hapax_ratio` | 0.6064 | ratio | 94 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 48 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "dialect"}] | word-count list | 48 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 94 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "dialect the"}] | ngram-count list | 94 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0417 | ratio | 48 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.9825 | score | 94 |  |
| `readability.flesch_kincaid_grade` | 12.4048 | grade | 94 |  |
| `readability.coleman_liau_index` | 12.4655 | grade | 94 |  |
| `readability.automated_readability_index` | 13.9702 | grade | 94 |  |
| `readability.smog_index` | 14.1918 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 9.5745 | markers/100 tokens | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.1277 | markers/100 tokens | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.25 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.75 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0638 | tokens/100 tokens | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: HUCKLEBERRY FINN

Section ID: `s003`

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
| `repetition.repeated_content_word_types` | 0 | types | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 61.325 | score | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 7.19 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 10.052 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.automated_readability_index` | 6.649 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 10 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER I.

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 66 | sentences | 66 |  |
| `sentence.length.mean` | 21.5152 | tokens/sentence | 66 |  |
| `sentence.length.median` | 17.5 | tokens/sentence | 66 |  |
| `sentence.length.stdev` | 14.1102 | tokens | 66 |  |
| `sentence.length.percentiles` | {"p10": 5.5, "p25": 12.0, "p75": 29.75, "p90": 39.5} | tokens | 66 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 12, "16-20": 11, "21-25": 7, "26-30": 6, "31-40": 11, "41+": 5, "6-10": 7} | sentences | 66 |  |
| `sentence.length.cv` | 0.6558 | ratio | 66 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 7.3333 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 157.7778 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.0337 | ratio | 9 |  |
| `lexical.token_count` | 1420 | tokens | 1420 |  |
| `lexical.type_count` | 438 | types | 438 |  |
| `lexical.type_token_ratio` | 0.3085 | ratio | 1420 |  |
| `lexical.mattr` | 0.7675 | ratio | 1420 |  |
| `lexical.mtld` | 60.7859 | tokens/factor | 1420 |  |
| `lexical.hapax_ratio` | 0.1789 | ratio | 1420 |  |
| `repetition.repeated_content_word_types` | 113 | types | 586 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "said"}, {"count": 11, "word": "widow"}, {"count": 10, "word": "got"}, {"count": 9, "word": "go"}, {"count": 6, "word": "book"}, {"count": 6, "word": "time"}, {"count": 5, "word": "going"}, {"count": 5, "word": "good"}, {"count": 5, "word": "heard"}, {"count": 5, "word": "made"}, {"count": 5, "word": "put"}, {"count": 5, "word": "say"}, {"count": 5, "word": "set"}, {"count": 5, "word": "told"}, {"count": 5, "word": "tom"}, {"count": 4, "word": "anybody"}, {"count": 4, "word": "away"}, {"count": 4, "word": "bad"}, {"count": 4, "word": "dead"}, {"count": 4, "word": "ever"}] | word-count list | 586 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 110 | ngram types | 1420 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the widow"}, {"count": 4, "n": 2, "ngram": "i heard"}, {"count": 4, "n": 2, "ngram": "i wanted"}, {"count": 4, "n": 2, "ngram": "pretty soon"}, {"count": 4, "n": 2, "ngram": "she said"}, {"count": 4, "n": 2, "ngram": "to go"}, {"count": 4, "n": 2, "ngram": "tom sawyer"}, {"count": 4, "n": 2, "ngram": "was going"}, {"count": 3, "n": 3, "ngram": "was going to"}, {"count": 3, "n": 2, "ngram": "aunt polly"}] | ngram-count list | 1420 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0734 | ratio | 586 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.8429 | score | 1420 |  |
| `readability.flesch_kincaid_grade` | 7.4678 | grade | 1420 |  |
| `readability.coleman_liau_index` | 4.9736 | grade | 1420 |  |
| `readability.automated_readability_index` | 7.0697 | grade | 1420 |  |
| `readability.smog_index` | 8.3913 | grade | 66 |  |
| `syntax.clause_marker_rate` | 12.6056 | markers/100 tokens | 1420 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.662 | markers/100 tokens | 1420 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0758 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4091 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0152 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0455 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3939 | commas/sentence | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7042 | tokens/100 tokens | 1420 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 143 | sentences | 143 |  |
| `sentence.length.mean` | 16.6573 | tokens/sentence | 143 |  |
| `sentence.length.median` | 14 | tokens/sentence | 143 |  |
| `sentence.length.stdev` | 13.0909 | tokens | 143 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 23.0, "p90": 33.8} | tokens | 143 |  |
| `sentence.length.histogram` | {"0-5": 32, "11-15": 20, "16-20": 22, "21-25": 18, "26-30": 8, "31-40": 13, "41+": 6, "6-10": 24} | sentences | 143 |  |
| `sentence.length.cv` | 0.7859 | ratio | 143 |  |
| `paragraph.count` | 42 | paragraphs | 42 |  |
| `paragraph.sentence_count.mean` | 3.4048 | sentences/paragraph | 42 |  |
| `paragraph.word_count.mean` | 56.7143 | tokens/paragraph | 42 |  |
| `paragraph.dialogue_tagged_ratio` | 0.619 | ratio | 42 |  |
| `dialogue.character_ratio` | 0.3 | ratio | 42 |  |
| `lexical.token_count` | 2382 | tokens | 2382 |  |
| `lexical.type_count` | 651 | types | 651 |  |
| `lexical.type_token_ratio` | 0.2733 | ratio | 2382 |  |
| `lexical.mattr` | 0.7737 | ratio | 2382 |  |
| `lexical.mtld` | 64.0489 | tokens/factor | 2382 |  |
| `lexical.hapax_ratio` | 0.1558 | ratio | 2382 |  |
| `repetition.repeated_content_word_types` | 189 | types | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "tom"}, {"count": 21, "word": "got"}, {"count": 21, "word": "said"}, {"count": 15, "word": "jim"}, {"count": 11, "word": "get"}, {"count": 10, "word": "kill"}, {"count": 10, "word": "well"}, {"count": 8, "word": "go"}, {"count": 8, "word": "know"}, {"count": 8, "word": "till"}, {"count": 8, "word": "went"}, {"count": 7, "word": "ben"}, {"count": 7, "word": "made"}, {"count": 7, "word": "must"}, {"count": 7, "word": "now"}, {"count": 7, "word": "rogers"}, {"count": 7, "word": "says"}, {"count": 7, "word": "set"}, {"count": 7, "word": "soon"}, {"count": 6, "word": "ain't"}] | word-count list | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 205 | ngram types | 2382 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "ben rogers"}, {"count": 7, "n": 2, "ngram": "got to"}, {"count": 6, "n": 2, "ngram": "we went"}, {"count": 5, "n": 2, "ngram": "begun to"}, {"count": 5, "n": 2, "ngram": "going to"}, {"count": 5, "n": 2, "ngram": "he got"}, {"count": 5, "n": 2, "ngram": "he said"}, {"count": 5, "n": 2, "ngram": "kill the"}, {"count": 5, "n": 2, "ngram": "said he"}, {"count": 5, "n": 2, "ngram": "the band"}] | ngram-count list | 2382 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.093 | ratio | 1054 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 84.5916 | score | 2382 |  |
| `readability.flesch_kincaid_grade` | 5.7799 | grade | 2382 |  |
| `readability.coleman_liau_index` | 4.8796 | grade | 2382 |  |
| `readability.automated_readability_index` | 5.1919 | grade | 2382 |  |
| `readability.smog_index` | 8.0825 | grade | 137 |  |
| `syntax.clause_marker_rate` | 12.3006 | markers/100 tokens | 2382 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6524 | markers/100 tokens | 2382 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0769 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4406 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1678 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.021 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0839 | commas/sentence | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1679 | tokens/100 tokens | 2382 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 80 | sentences | 80 |  |
| `sentence.length.mean` | 21.1 | tokens/sentence | 80 |  |
| `sentence.length.median` | 16 | tokens/sentence | 80 |  |
| `sentence.length.stdev` | 16.9098 | tokens | 80 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 9.0, "p75": 26.0, "p90": 46.1} | tokens | 80 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 15, "16-20": 15, "21-25": 7, "26-30": 3, "31-40": 8, "41+": 10, "6-10": 15} | sentences | 80 |  |
| `sentence.length.cv` | 0.8014 | ratio | 80 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 4.7059 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 99.2941 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6471 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.2295 | ratio | 17 |  |
| `lexical.token_count` | 1688 | tokens | 1688 |  |
| `lexical.type_count` | 473 | types | 473 |  |
| `lexical.type_token_ratio` | 0.2802 | ratio | 1688 |  |
| `lexical.mattr` | 0.774 | ratio | 1688 |  |
| `lexical.mtld` | 65.6475 | tokens/factor | 1688 |  |
| `lexical.hapax_ratio` | 0.1617 | ratio | 1688 |  |
| `repetition.repeated_content_word_types` | 126 | types | 707 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "said"}, {"count": 14, "word": "got"}, {"count": 12, "word": "warn't"}, {"count": 10, "word": "get"}, {"count": 9, "word": "see"}, {"count": 7, "word": "miss"}, {"count": 6, "word": "called"}, {"count": 6, "word": "come"}, {"count": 6, "word": "elephants"}, {"count": 6, "word": "long"}, {"count": 6, "word": "make"}, {"count": 6, "word": "man"}, {"count": 6, "word": "one"}, {"count": 6, "word": "people"}, {"count": 6, "word": "think"}, {"count": 6, "word": "time"}, {"count": 6, "word": "told"}, {"count": 6, "word": "watson"}, {"count": 6, "word": "woods"}, {"count": 5, "word": "a-rabs"}] | word-count list | 707 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 164 | ngram types | 1688 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "he said"}, {"count": 6, "n": 2, "ngram": "miss watson"}, {"count": 6, "n": 2, "ngram": "the woods"}, {"count": 5, "n": 3, "ngram": "the woods and"}, {"count": 5, "n": 2, "ngram": "it warn't"}, {"count": 5, "n": 2, "ngram": "woods and"}, {"count": 4, "n": 3, "ngram": "they've got to"}, {"count": 4, "n": 2, "ngram": "couldn't make"}, {"count": 4, "n": 2, "ngram": "got a"}, {"count": 4, "n": 2, "ngram": "got to"}] | ngram-count list | 1688 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0835 | ratio | 707 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.8666 | score | 1688 |  |
| `readability.flesch_kincaid_grade` | 7.5008 | grade | 1688 |  |
| `readability.coleman_liau_index` | 5.3662 | grade | 1688 |  |
| `readability.automated_readability_index` | 7.1983 | grade | 1688 |  |
| `readability.smog_index` | 8.806 | grade | 80 |  |
| `syntax.clause_marker_rate` | 13.3294 | markers/100 tokens | 1688 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3175 | markers/100 tokens | 1688 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.025 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3375 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1125 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0125 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 1688 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 97 | sentences | 97 |  |
| `sentence.length.mean` | 14.2268 | tokens/sentence | 97 |  |
| `sentence.length.median` | 12 | tokens/sentence | 97 |  |
| `sentence.length.stdev` | 10.6978 | tokens | 97 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 18.0, "p90": 22.8} | tokens | 97 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 30, "16-20": 11, "21-25": 9, "26-30": 2, "31-40": 4, "41+": 3, "6-10": 20} | sentences | 97 |  |
| `sentence.length.cv` | 0.7519 | ratio | 97 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 4.0417 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 57.5 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4167 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.2949 | ratio | 24 |  |
| `lexical.token_count` | 1380 | tokens | 1380 |  |
| `lexical.type_count` | 454 | types | 454 |  |
| `lexical.type_token_ratio` | 0.329 | ratio | 1380 |  |
| `lexical.mattr` | 0.7391 | ratio | 1380 |  |
| `lexical.mtld` | 52.8073 | tokens/factor | 1380 |  |
| `lexical.hapax_ratio` | 0.192 | ratio | 1380 |  |
| `repetition.repeated_content_word_types` | 117 | types | 626 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "en"}, {"count": 12, "word": "one"}, {"count": 12, "word": "said"}, {"count": 12, "word": "says"}, {"count": 9, "word": "de"}, {"count": 9, "word": "take"}, {"count": 8, "word": "got"}, {"count": 8, "word": "hair-ball"}, {"count": 8, "word": "jim"}, {"count": 7, "word": "gwyne"}, {"count": 6, "word": "going"}, {"count": 6, "word": "keep"}, {"count": 6, "word": "well"}, {"count": 5, "word": "sometimes"}, {"count": 5, "word": "time"}, {"count": 5, "word": "want"}, {"count": 5, "word": "warn't"}, {"count": 5, "word": "went"}, {"count": 4, "word": "along"}, {"count": 4, "word": "around"}] | word-count list | 626 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 116 | ngram types | 1380 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "gwyne to"}, {"count": 7, "n": 2, "ngram": "he said"}, {"count": 6, "n": 2, "ngram": "going to"}, {"count": 6, "n": 2, "ngram": "take it"}, {"count": 5, "n": 2, "ngram": "the hair-ball"}, {"count": 4, "n": 3, "ngram": "gwyne to git"}, {"count": 4, "n": 3, "ngram": "was going to"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "he says"}, {"count": 4, "n": 2, "ngram": "i got"}] | ngram-count list | 1380 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.139 | ratio | 626 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 87.4092 | score | 1380 |  |
| `readability.flesch_kincaid_grade` | 4.8349 | grade | 1380 |  |
| `readability.coleman_liau_index` | 3.9274 | grade | 1380 |  |
| `readability.automated_readability_index` | 3.518 | grade | 1380 |  |
| `readability.smog_index` | 7.2781 | grade | 91 |  |
| `syntax.clause_marker_rate` | 10.0725 | markers/100 tokens | 1380 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8261 | markers/100 tokens | 1380 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4124 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0619 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0309 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.9588 | commas/sentence | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1449 | tokens/100 tokens | 1380 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 106 | sentences | 106 |  |
| `sentence.length.mean` | 15.4906 | tokens/sentence | 106 |  |
| `sentence.length.median` | 10.5 | tokens/sentence | 106 |  |
| `sentence.length.stdev` | 15.545 | tokens | 106 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 18.0, "p90": 34.0} | tokens | 106 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 18, "16-20": 14, "21-25": 7, "26-30": 2, "31-40": 5, "41+": 7, "6-10": 31} | sentences | 106 |  |
| `sentence.length.cv` | 1.0035 | ratio | 106 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 3.0286 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 46.9143 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.3741 | ratio | 35 |  |
| `lexical.token_count` | 1642 | tokens | 1642 |  |
| `lexical.type_count` | 477 | types | 477 |  |
| `lexical.type_token_ratio` | 0.2905 | ratio | 1642 |  |
| `lexical.mattr` | 0.752 | ratio | 1642 |  |
| `lexical.mtld` | 54.4998 | tokens/factor | 1642 |  |
| `lexical.hapax_ratio` | 0.1681 | ratio | 1642 |  |
| `repetition.repeated_content_word_types` | 125 | types | 685 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "said"}, {"count": 14, "word": "judge"}, {"count": 14, "word": "man"}, {"count": 11, "word": "old"}, {"count": 10, "word": "got"}, {"count": 8, "word": "make"}, {"count": 8, "word": "says"}, {"count": 7, "word": "now"}, {"count": 7, "word": "take"}, {"count": 7, "word": "told"}, {"count": 6, "word": "ain't"}, {"count": 6, "word": "away"}, {"count": 6, "word": "hand"}, {"count": 6, "word": "see"}, {"count": 6, "word": "white"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "give"}, {"count": 5, "word": "good"}, {"count": 5, "word": "like"}, {"count": 5, "word": "money"}] | word-count list | 685 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 163 | ngram types | 1642 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 3, "ngram": "the old man"}, {"count": 8, "n": 2, "ngram": "old man"}, {"count": 8, "n": 2, "ngram": "said he"}, {"count": 8, "n": 2, "ngram": "the old"}, {"count": 7, "n": 2, "ngram": "the judge"}, {"count": 5, "n": 2, "ngram": "a man"}, {"count": 5, "n": 2, "ngram": "he said"}, {"count": 5, "n": 2, "ngram": "judge said"}, {"count": 5, "n": 2, "ngram": "the widow"}, {"count": 4, "n": 3, "ngram": "said he was"}] | ngram-count list | 1642 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1212 | ratio | 685 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 88.8616 | score | 1642 |  |
| `readability.flesch_kincaid_grade` | 4.9853 | grade | 1642 |  |
| `readability.coleman_liau_index` | 4.2093 | grade | 1642 |  |
| `readability.automated_readability_index` | 4.3203 | grade | 1642 |  |
| `readability.smog_index` | 7.3871 | grade | 99 |  |
| `syntax.clause_marker_rate` | 11.5713 | markers/100 tokens | 1642 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6541 | markers/100 tokens | 1642 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0472 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4245 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1038 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8774 | commas/sentence | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.0609 | tokens/100 tokens | 1642 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 135 | sentences | 135 |  |
| `sentence.length.mean` | 22.0296 | tokens/sentence | 135 |  |
| `sentence.length.median` | 18 | tokens/sentence | 135 |  |
| `sentence.length.stdev` | 15.4957 | tokens | 135 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 29.0, "p90": 43.0} | tokens | 135 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 21, "16-20": 20, "21-25": 14, "26-30": 14, "31-40": 12, "41+": 19, "6-10": 20} | sentences | 135 |  |
| `sentence.length.cv` | 0.7034 | ratio | 135 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 7.5 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 165.2222 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1667 | ratio | 18 |  |
| `dialogue.character_ratio` | 0.1411 | ratio | 18 |  |
| `lexical.token_count` | 2974 | tokens | 2974 |  |
| `lexical.type_count` | 710 | types | 710 |  |
| `lexical.type_token_ratio` | 0.2387 | ratio | 2974 |  |
| `lexical.mattr` | 0.7594 | ratio | 2974 |  |
| `lexical.mtld` | 59.8654 | tokens/factor | 2974 |  |
| `lexical.hapax_ratio` | 0.1352 | ratio | 2974 |  |
| `repetition.repeated_content_word_types` | 211 | types | 1275 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 30, "word": "got"}, {"count": 20, "word": "old"}, {"count": 18, "word": "said"}, {"count": 16, "word": "time"}, {"count": 15, "word": "went"}, {"count": 14, "word": "get"}, {"count": 13, "word": "man"}, {"count": 12, "word": "go"}, {"count": 12, "word": "govment"}, {"count": 12, "word": "pap"}, {"count": 10, "word": "one"}, {"count": 10, "word": "way"}, {"count": 9, "word": "see"}, {"count": 8, "word": "around"}, {"count": 8, "word": "cabin"}, {"count": 8, "word": "just"}, {"count": 8, "word": "like"}, {"count": 8, "word": "long"}, {"count": 8, "word": "pretty"}, {"count": 7, "word": "away"}] | word-count list | 1275 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 311 | ngram types | 2974 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "said he"}, {"count": 8, "n": 2, "ngram": "he got"}, {"count": 8, "n": 2, "ngram": "he said"}, {"count": 8, "n": 2, "ngram": "the old"}, {"count": 7, "n": 2, "ngram": "a govment"}, {"count": 7, "n": 2, "ngram": "and went"}, {"count": 7, "n": 2, "ngram": "got to"}, {"count": 7, "n": 2, "ngram": "to get"}, {"count": 6, "n": 3, "ngram": "the old man"}, {"count": 6, "n": 2, "ngram": "he went"}] | ngram-count list | 2974 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0894 | ratio | 1275 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.0187 | score | 2974 |  |
| `readability.flesch_kincaid_grade` | 7.556 | grade | 2974 |  |
| `readability.coleman_liau_index` | 4.7098 | grade | 2974 |  |
| `readability.automated_readability_index` | 7.3163 | grade | 2974 |  |
| `readability.smog_index` | 7.5205 | grade | 132 |  |
| `syntax.clause_marker_rate` | 12.7774 | markers/100 tokens | 2974 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2616 | markers/100 tokens | 2974 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0593 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2815 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.037 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0444 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3778 | commas/sentence | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2017 | tokens/100 tokens | 2974 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 137 | sentences | 137 |  |
| `sentence.length.mean` | 19.6861 | tokens/sentence | 137 |  |
| `sentence.length.median` | 16 | tokens/sentence | 137 |  |
| `sentence.length.stdev` | 13.8658 | tokens | 137 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 10.0, "p75": 25.0, "p90": 39.4} | tokens | 137 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 27, "16-20": 16, "21-25": 20, "26-30": 9, "31-40": 12, "41+": 13, "6-10": 26} | sentences | 137 |  |
| `sentence.length.cv` | 0.7043 | ratio | 137 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 4.5667 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 89.9 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2333 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.0443 | ratio | 30 |  |
| `lexical.token_count` | 2697 | tokens | 2697 |  |
| `lexical.type_count` | 654 | types | 654 |  |
| `lexical.type_token_ratio` | 0.2425 | ratio | 2697 |  |
| `lexical.mattr` | 0.7642 | ratio | 2697 |  |
| `lexical.mtld` | 64.3727 | tokens/factor | 2697 |  |
| `lexical.hapax_ratio` | 0.1283 | ratio | 2697 |  |
| `repetition.repeated_content_word_types` | 220 | types | 1157 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "took"}, {"count": 16, "word": "river"}, {"count": 13, "word": "went"}, {"count": 12, "word": "good"}, {"count": 12, "word": "got"}, {"count": 11, "word": "away"}, {"count": 11, "word": "canoe"}, {"count": 11, "word": "one"}, {"count": 10, "word": "man"}, {"count": 10, "word": "now"}, {"count": 10, "word": "warn't"}, {"count": 9, "word": "pap"}, {"count": 9, "word": "see"}, {"count": 8, "word": "along"}, {"count": 8, "word": "said"}, {"count": 8, "word": "time"}, {"count": 8, "word": "water"}, {"count": 8, "word": "well"}, {"count": 7, "word": "around"}, {"count": 7, "word": "bank"}] | word-count list | 1157 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 273 | ngram types | 2697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "the river"}, {"count": 13, "n": 2, "ngram": "i took"}, {"count": 10, "n": 2, "ngram": "the canoe"}, {"count": 8, "n": 2, "ngram": "took the"}, {"count": 7, "n": 2, "ngram": "i heard"}, {"count": 7, "n": 2, "ngram": "the bank"}, {"count": 6, "n": 3, "ngram": "i took the"}, {"count": 6, "n": 2, "ngram": "and took"}, {"count": 6, "n": 2, "ngram": "i got"}, {"count": 6, "n": 2, "ngram": "i knowed"}] | ngram-count list | 2697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0674 | ratio | 1157 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 83.3931 | score | 2697 |  |
| `readability.flesch_kincaid_grade` | 6.6277 | grade | 2697 |  |
| `readability.coleman_liau_index` | 4.6665 | grade | 2697 |  |
| `readability.automated_readability_index` | 6.2056 | grade | 2697 |  |
| `readability.smog_index` | 7.0462 | grade | 134 |  |
| `syntax.clause_marker_rate` | 11.5313 | markers/100 tokens | 2697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0033 | markers/100 tokens | 2697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0219 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3285 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0365 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0219 | ratio | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0511 | commas/sentence | 137 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1112 | tokens/100 tokens | 2697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VIII.

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 294 | sentences | 294 |  |
| `sentence.length.mean` | 15.3741 | tokens/sentence | 294 |  |
| `sentence.length.median` | 13 | tokens/sentence | 294 |  |
| `sentence.length.stdev` | 11.939 | tokens | 294 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 21.0, "p90": 30.7} | tokens | 294 |  |
| `sentence.length.histogram` | {"0-5": 48, "11-15": 68, "16-20": 25, "21-25": 36, "26-30": 12, "31-40": 15, "41+": 15, "6-10": 75} | sentences | 294 |  |
| `sentence.length.cv` | 0.7766 | ratio | 294 |  |
| `paragraph.count` | 86 | paragraphs | 86 |  |
| `paragraph.sentence_count.mean` | 3.4186 | sentences/paragraph | 86 |  |
| `paragraph.word_count.mean` | 52.5581 | tokens/paragraph | 86 |  |
| `paragraph.dialogue_tagged_ratio` | 0.686 | ratio | 86 |  |
| `dialogue.character_ratio` | 0.2629 | ratio | 86 |  |
| `lexical.token_count` | 4520 | tokens | 4520 |  |
| `lexical.type_count` | 985 | types | 985 |  |
| `lexical.type_token_ratio` | 0.2179 | ratio | 4520 |  |
| `lexical.mattr` | 0.7706 | ratio | 4520 |  |
| `lexical.mtld` | 65.9897 | tokens/factor | 4520 |  |
| `lexical.hapax_ratio` | 0.1111 | ratio | 4520 |  |
| `repetition.repeated_content_word_types` | 387 | types | 2359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 96, "word": "de"}, {"count": 72, "word": "en"}, {"count": 33, "word": "well"}, {"count": 30, "word": "see"}, {"count": 27, "word": "got"}, {"count": 22, "word": "jim"}, {"count": 21, "word": "come"}, {"count": 20, "word": "warn't"}, {"count": 20, "word": "went"}, {"count": 19, "word": "dey"}, {"count": 19, "word": "said"}, {"count": 18, "word": "says"}, {"count": 18, "word": "time"}, {"count": 16, "word": "along"}, {"count": 16, "word": "dat"}, {"count": 15, "word": "git"}, {"count": 15, "word": "wuz"}, {"count": 14, "word": "good"}, {"count": 14, "word": "uz"}, {"count": 13, "word": "long"}] | word-count list | 2359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 546 | ngram types | 4520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "i see"}, {"count": 11, "n": 2, "ngram": "i warn't"}, {"count": 11, "n": 2, "ngram": "well i"}, {"count": 10, "n": 2, "ngram": "gwyne to"}, {"count": 10, "n": 2, "ngram": "the island"}, {"count": 10, "n": 2, "ngram": "to de"}, {"count": 9, "n": 2, "ngram": "i got"}, {"count": 8, "n": 2, "ngram": "he said"}, {"count": 8, "n": 2, "ngram": "i says"}, {"count": 8, "n": 2, "ngram": "in de"}] | ngram-count list | 4520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1429 | ratio | 2359 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 88.4683 | score | 4520 |  |
| `readability.flesch_kincaid_grade` | 4.8736 | grade | 4520 |  |
| `readability.coleman_liau_index` | 3.8243 | grade | 4520 |  |
| `readability.automated_readability_index` | 3.737 | grade | 4520 |  |
| `readability.smog_index` | 6.827 | grade | 284 |  |
| `syntax.clause_marker_rate` | 9.1814 | markers/100 tokens | 4520 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.2566 | markers/100 tokens | 4520 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0136 | ratio | 294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2551 | ratio | 294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1054 | ratio | 294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0306 | ratio | 294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0034 | commas/sentence | 294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1549 | tokens/100 tokens | 4520 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IX.

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 75 | sentences | 75 |  |
| `sentence.length.mean` | 21.5067 | tokens/sentence | 75 |  |
| `sentence.length.median` | 15 | tokens/sentence | 75 |  |
| `sentence.length.stdev` | 25.5721 | tokens | 75 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 9.0, "p75": 23.0, "p90": 39.6} | tokens | 75 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 15, "16-20": 13, "21-25": 7, "26-30": 7, "31-40": 3, "41+": 7, "6-10": 16} | sentences | 75 |  |
| `sentence.length.cv` | 1.189 | ratio | 75 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 3.5714 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 76.8095 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2381 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.076 | ratio | 21 |  |
| `lexical.token_count` | 1613 | tokens | 1613 |  |
| `lexical.type_count` | 532 | types | 532 |  |
| `lexical.type_token_ratio` | 0.3298 | ratio | 1613 |  |
| `lexical.mattr` | 0.762 | ratio | 1613 |  |
| `lexical.mtld` | 64.4275 | tokens/factor | 1613 |  |
| `lexical.hapax_ratio` | 0.2133 | ratio | 1613 |  |
| `repetition.repeated_content_word_types` | 122 | types | 735 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "old"}, {"count": 11, "word": "jim"}, {"count": 10, "word": "good"}, {"count": 9, "word": "island"}, {"count": 8, "word": "see"}, {"count": 7, "word": "canoe"}, {"count": 7, "word": "cavern"}, {"count": 7, "word": "go"}, {"count": 7, "word": "got"}, {"count": 6, "word": "floor"}, {"count": 6, "word": "little"}, {"count": 6, "word": "long"}, {"count": 6, "word": "side"}, {"count": 6, "word": "two"}, {"count": 5, "word": "around"}, {"count": 5, "word": "ben"}, {"count": 5, "word": "come"}, {"count": 5, "word": "foot"}, {"count": 5, "word": "just"}, {"count": 5, "word": "looked"}] | word-count list | 735 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 109 | ngram types | 1613 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the island"}, {"count": 8, "n": 2, "ngram": "a good"}, {"count": 7, "n": 2, "ngram": "the canoe"}, {"count": 5, "n": 2, "ngram": "the cavern"}, {"count": 5, "n": 2, "ngram": "the floor"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "a mile"}, {"count": 4, "n": 2, "ngram": "begun to"}, {"count": 3, "n": 3, "ngram": "of the island"}, {"count": 3, "n": 3, "ngram": "on the floor"}] | ngram-count list | 1613 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0789 | ratio | 735 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.0411 | score | 1613 |  |
| `readability.flesch_kincaid_grade` | 7.8002 | grade | 1613 |  |
| `readability.coleman_liau_index` | 5.4035 | grade | 1613 |  |
| `readability.automated_readability_index` | 7.8142 | grade | 1613 |  |
| `readability.smog_index` | 7.8897 | grade | 72 |  |
| `syntax.clause_marker_rate` | 12.2133 | markers/100 tokens | 1613 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7278 | markers/100 tokens | 1613 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0267 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4267 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0133 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0267 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4933 | commas/sentence | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.186 | tokens/100 tokens | 1613 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER X.

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 73 | sentences | 73 |  |
| `sentence.length.mean` | 19.6986 | tokens/sentence | 73 |  |
| `sentence.length.median` | 17 | tokens/sentence | 73 |  |
| `sentence.length.stdev` | 12.4259 | tokens | 73 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 11.0, "p75": 26.0, "p90": 34.8} | tokens | 73 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 15, "16-20": 8, "21-25": 11, "26-30": 8, "31-40": 10, "41+": 3, "6-10": 12} | sentences | 73 |  |
| `sentence.length.cv` | 0.6308 | ratio | 73 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 5.6154 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 110.6154 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1538 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0702 | ratio | 13 |  |
| `lexical.token_count` | 1438 | tokens | 1438 |  |
| `lexical.type_count` | 456 | types | 456 |  |
| `lexical.type_token_ratio` | 0.3171 | ratio | 1438 |  |
| `lexical.mattr` | 0.776 | ratio | 1438 |  |
| `lexical.mtld` | 69.6411 | tokens/factor | 1438 |  |
| `lexical.hapax_ratio` | 0.1857 | ratio | 1438 |  |
| `repetition.repeated_content_word_types` | 119 | types | 625 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "said"}, {"count": 18, "word": "jim"}, {"count": 8, "word": "around"}, {"count": 8, "word": "come"}, {"count": 6, "word": "bad"}, {"count": 6, "word": "got"}, {"count": 6, "word": "luck"}, {"count": 6, "word": "well"}, {"count": 5, "word": "done"}, {"count": 5, "word": "found"}, {"count": 5, "word": "know"}, {"count": 5, "word": "like"}, {"count": 5, "word": "mind"}, {"count": 5, "word": "one"}, {"count": 5, "word": "reckoned"}, {"count": 5, "word": "snake-skin"}, {"count": 5, "word": "two"}, {"count": 4, "word": "big"}, {"count": 4, "word": "ever"}, {"count": 4, "word": "get"}] | word-count list | 625 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 130 | ngram types | 1438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "he said"}, {"count": 6, "n": 2, "ngram": "bad luck"}, {"count": 6, "n": 2, "ngram": "jim said"}, {"count": 5, "n": 2, "ngram": "said he"}, {"count": 5, "n": 2, "ngram": "said i"}, {"count": 4, "n": 2, "ngram": "a snake-skin"}, {"count": 4, "n": 2, "ngram": "it jim"}, {"count": 4, "n": 2, "ngram": "said it"}, {"count": 4, "n": 2, "ngram": "to get"}, {"count": 3, "n": 3, "ngram": "i wanted to"}] | ngram-count list | 1438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0736 | ratio | 625 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.5487 | score | 1438 |  |
| `readability.flesch_kincaid_grade` | 6.7071 | grade | 1438 |  |
| `readability.coleman_liau_index` | 4.6637 | grade | 1438 |  |
| `readability.automated_readability_index` | 6.1351 | grade | 1438 |  |
| `readability.smog_index` | 7.984 | grade | 72 |  |
| `syntax.clause_marker_rate` | 11.1961 | markers/100 tokens | 1438 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8248 | markers/100 tokens | 1438 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0548 | ratio | 73 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3425 | ratio | 73 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0274 | ratio | 73 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0137 | ratio | 73 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.9315 | commas/sentence | 73 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.0695 | tokens/100 tokens | 1438 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XI.

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 207 | sentences | 207 |  |
| `sentence.length.mean` | 14 | tokens/sentence | 207 |  |
| `sentence.length.median` | 9 | tokens/sentence | 207 |  |
| `sentence.length.stdev` | 13.4556 | tokens | 207 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 19.5, "p90": 30.0} | tokens | 207 |  |
| `sentence.length.histogram` | {"0-5": 56, "11-15": 27, "16-20": 16, "21-25": 14, "26-30": 14, "31-40": 9, "41+": 10, "6-10": 61} | sentences | 207 |  |
| `sentence.length.cv` | 0.9611 | ratio | 207 |  |
| `paragraph.count` | 69 | paragraphs | 69 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 69 |  |
| `paragraph.word_count.mean` | 42 | tokens/paragraph | 69 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7681 | ratio | 69 |  |
| `dialogue.character_ratio` | 0.5869 | ratio | 69 |  |
| `lexical.token_count` | 2898 | tokens | 2898 |  |
| `lexical.type_count` | 699 | types | 699 |  |
| `lexical.type_token_ratio` | 0.2412 | ratio | 2898 |  |
| `lexical.mattr` | 0.7816 | ratio | 2898 |  |
| `lexical.mtld` | 72.9053 | tokens/factor | 2898 |  |
| `lexical.hapax_ratio` | 0.1215 | ratio | 2898 |  |
| `repetition.repeated_content_word_types` | 248 | types | 1274 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "says"}, {"count": 14, "word": "ain't"}, {"count": 14, "word": "got"}, {"count": 12, "word": "see"}, {"count": 11, "word": "said"}, {"count": 10, "word": "back"}, {"count": 10, "word": "now"}, {"count": 10, "word": "old"}, {"count": 10, "word": "reckon"}, {"count": 10, "word": "way"}, {"count": 10, "word": "well"}, {"count": 10, "word": "went"}, {"count": 9, "word": "come"}, {"count": 9, "word": "done"}, {"count": 9, "word": "get"}, {"count": 9, "word": "know"}, {"count": 8, "word": "better"}, {"count": 8, "word": "like"}, {"count": 8, "word": "nigger"}, {"count": 8, "word": "told"}] | word-count list | 1274 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 284 | ngram types | 2898 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "i reckon"}, {"count": 9, "n": 2, "ngram": "the way"}, {"count": 7, "n": 2, "ngram": "the nigger"}, {"count": 7, "n": 2, "ngram": "the river"}, {"count": 6, "n": 2, "ngram": "done it"}, {"count": 5, "n": 2, "ngram": "a good"}, {"count": 5, "n": 2, "ngram": "and says"}, {"count": 5, "n": 2, "ngram": "i ain't"}, {"count": 5, "n": 2, "ngram": "the woman"}, {"count": 4, "n": 3, "ngram": "of the island"}] | ngram-count list | 2898 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0942 | ratio | 1274 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 88.0392 | score | 2898 |  |
| `readability.flesch_kincaid_grade` | 4.6907 | grade | 2898 |  |
| `readability.coleman_liau_index` | 4.1417 | grade | 2898 |  |
| `readability.automated_readability_index` | 3.6 | grade | 2898 |  |
| `readability.smog_index` | 6.7047 | grade | 194 |  |
| `syntax.clause_marker_rate` | 10.8006 | markers/100 tokens | 2898 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1746 | markers/100 tokens | 2898 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0435 | ratio | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3865 | ratio | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1353 | ratio | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0193 | ratio | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0097 | commas/sentence | 207 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1725 | tokens/100 tokens | 2898 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XII.

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 154 | sentences | 154 |  |
| `sentence.length.mean` | 18.6429 | tokens/sentence | 154 |  |
| `sentence.length.median` | 15 | tokens/sentence | 154 |  |
| `sentence.length.stdev` | 14.9152 | tokens | 154 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 25.75, "p90": 42.4} | tokens | 154 |  |
| `sentence.length.histogram` | {"0-5": 26, "11-15": 25, "16-20": 18, "21-25": 13, "26-30": 12, "31-40": 10, "41+": 17, "6-10": 33} | sentences | 154 |  |
| `sentence.length.cv` | 0.8 | ratio | 154 |  |
| `paragraph.count` | 46 | paragraphs | 46 |  |
| `paragraph.sentence_count.mean` | 3.3478 | sentences/paragraph | 46 |  |
| `paragraph.word_count.mean` | 62.413 | tokens/paragraph | 46 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4783 | ratio | 46 |  |
| `dialogue.character_ratio` | 0.3027 | ratio | 46 |  |
| `lexical.token_count` | 2871 | tokens | 2871 |  |
| `lexical.type_count` | 799 | types | 799 |  |
| `lexical.type_token_ratio` | 0.2783 | ratio | 2871 |  |
| `lexical.mattr` | 0.7993 | ratio | 2871 |  |
| `lexical.mtld` | 80.2333 | tokens/factor | 2871 |  |
| `lexical.hapax_ratio` | 0.1553 | ratio | 2871 |  |
| `repetition.repeated_content_word_types` | 248 | types | 1325 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "jim"}, {"count": 17, "word": "said"}, {"count": 16, "word": "see"}, {"count": 14, "word": "says"}, {"count": 14, "word": "time"}, {"count": 12, "word": "ain't"}, {"count": 12, "word": "come"}, {"count": 11, "word": "good"}, {"count": 11, "word": "night"}, {"count": 10, "word": "one"}, {"count": 10, "word": "say"}, {"count": 10, "word": "warn't"}, {"count": 9, "word": "get"}, {"count": 9, "word": "got"}, {"count": 9, "word": "now"}, {"count": 9, "word": "raft"}, {"count": 9, "word": "right"}, {"count": 9, "word": "river"}, {"count": 9, "word": "us"}, {"count": 8, "word": "ever"}] | word-count list | 1325 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 245 | ngram types | 2871 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the raft"}, {"count": 7, "n": 2, "ngram": "i says"}, {"count": 6, "n": 2, "ngram": "the river"}, {"count": 5, "n": 2, "ngram": "it ain't"}, {"count": 5, "n": 2, "ngram": "it warn't"}, {"count": 5, "n": 2, "ngram": "to come"}, {"count": 4, "n": 3, "ngram": "down the river"}, {"count": 4, "n": 3, "ngram": "in the dark"}, {"count": 4, "n": 3, "ngram": "on the floor"}, {"count": 4, "n": 2, "ngram": "a little"}] | ngram-count list | 2871 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0808 | ratio | 1325 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.6425 | score | 2871 |  |
| `readability.flesch_kincaid_grade` | 6.8595 | grade | 2871 |  |
| `readability.coleman_liau_index` | 5.4244 | grade | 2871 |  |
| `readability.automated_readability_index` | 6.7906 | grade | 2871 |  |
| `readability.smog_index` | 7.9775 | grade | 143 |  |
| `syntax.clause_marker_rate` | 11.3549 | markers/100 tokens | 2871 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1 | markers/100 tokens | 2871 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0195 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4416 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0844 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0779 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2597 | commas/sentence | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1045 | tokens/100 tokens | 2871 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIII.

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 124 | sentences | 124 |  |
| `sentence.length.mean` | 16.2742 | tokens/sentence | 124 |  |
| `sentence.length.median` | 12 | tokens/sentence | 124 |  |
| `sentence.length.stdev` | 17.1395 | tokens | 124 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 20.0, "p90": 34.4} | tokens | 124 |  |
| `sentence.length.histogram` | {"0-5": 34, "11-15": 23, "16-20": 13, "21-25": 7, "26-30": 7, "31-40": 5, "41+": 10, "6-10": 25} | sentences | 124 |  |
| `sentence.length.cv` | 1.0532 | ratio | 124 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 2.3846 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 38.8077 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6538 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.4209 | ratio | 52 |  |
| `lexical.token_count` | 2018 | tokens | 2018 |  |
| `lexical.type_count` | 577 | types | 577 |  |
| `lexical.type_token_ratio` | 0.2859 | ratio | 2018 |  |
| `lexical.mattr` | 0.7781 | ratio | 2018 |  |
| `lexical.mtld` | 69.3445 | tokens/factor | 2018 |  |
| `lexical.hapax_ratio` | 0.1615 | ratio | 2018 |  |
| `repetition.repeated_content_word_types` | 156 | types | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "got"}, {"count": 12, "word": "says"}, {"count": 11, "word": "come"}, {"count": 11, "word": "go"}, {"count": 11, "word": "wreck"}, {"count": 10, "word": "went"}, {"count": 9, "word": "along"}, {"count": 9, "word": "get"}, {"count": 9, "word": "light"}, {"count": 9, "word": "time"}, {"count": 8, "word": "around"}, {"count": 8, "word": "jim"}, {"count": 8, "word": "see"}, {"count": 7, "word": "miss"}, {"count": 7, "word": "now"}, {"count": 7, "word": "said"}, {"count": 6, "word": "ain't"}, {"count": 6, "word": "boat"}, {"count": 6, "word": "ever"}, {"count": 6, "word": "like"}] | word-count list | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 173 | ngram types | 2018 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the wreck"}, {"count": 5, "n": 2, "ngram": "miss hooker"}, {"count": 5, "n": 2, "ngram": "there ain't"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "along down"}, {"count": 4, "n": 2, "ngram": "and went"}, {"count": 4, "n": 2, "ngram": "begun to"}, {"count": 4, "n": 2, "ngram": "got to"}, {"count": 4, "n": 2, "ngram": "her uncle"}, {"count": 4, "n": 2, "ngram": "hundred yards"}] | ngram-count list | 2018 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0675 | ratio | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 83.1371 | score | 2018 |  |
| `readability.flesch_kincaid_grade` | 6.3487 | grade | 2018 |  |
| `readability.coleman_liau_index` | 4.9646 | grade | 2018 |  |
| `readability.automated_readability_index` | 5.89 | grade | 2018 |  |
| `readability.smog_index` | 7.6833 | grade | 107 |  |
| `syntax.clause_marker_rate` | 13.2309 | markers/100 tokens | 2018 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0228 | markers/100 tokens | 2018 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0081 | ratio | 124 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4516 | ratio | 124 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1532 | ratio | 124 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0968 | ratio | 124 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2581 | commas/sentence | 124 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1982 | tokens/100 tokens | 2018 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIV.

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 131 | sentences | 131 |  |
| `sentence.length.mean` | 11.6412 | tokens/sentence | 131 |  |
| `sentence.length.median` | 9 | tokens/sentence | 131 |  |
| `sentence.length.stdev` | 11.1438 | tokens | 131 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 4.0, "p75": 15.0, "p90": 23.0} | tokens | 131 |  |
| `sentence.length.histogram` | {"0-5": 42, "11-15": 21, "16-20": 16, "21-25": 5, "26-30": 4, "31-40": 2, "41+": 5, "6-10": 36} | sentences | 131 |  |
| `sentence.length.cv` | 0.9573 | ratio | 131 |  |
| `paragraph.count` | 58 | paragraphs | 58 |  |
| `paragraph.sentence_count.mean` | 2.2586 | sentences/paragraph | 58 |  |
| `paragraph.word_count.mean` | 26.2931 | tokens/paragraph | 58 |  |
| `paragraph.dialogue_tagged_ratio` | 0.9138 | ratio | 58 |  |
| `dialogue.character_ratio` | 0.7343 | ratio | 58 |  |
| `lexical.token_count` | 1525 | tokens | 1525 |  |
| `lexical.type_count` | 471 | types | 471 |  |
| `lexical.type_token_ratio` | 0.3089 | ratio | 1525 |  |
| `lexical.mattr` | 0.7513 | ratio | 1525 |  |
| `lexical.mtld` | 54.5608 | tokens/factor | 1525 |  |
| `lexical.hapax_ratio` | 0.1816 | ratio | 1525 |  |
| `repetition.repeated_content_word_types` | 122 | types | 816 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 39, "word": "de"}, {"count": 20, "word": "en"}, {"count": 18, "word": "dat"}, {"count": 15, "word": "man"}, {"count": 14, "word": "talk"}, {"count": 12, "word": "well"}, {"count": 10, "word": "chile"}, {"count": 10, "word": "dey"}, {"count": 10, "word": "got"}, {"count": 9, "word": "bout"}, {"count": 9, "word": "cat"}, {"count": 9, "word": "er"}, {"count": 8, "word": "ain't"}, {"count": 8, "word": "dat's"}, {"count": 8, "word": "doan"}, {"count": 8, "word": "get"}, {"count": 8, "word": "know"}, {"count": 7, "word": "cow"}, {"count": 7, "word": "den"}, {"count": 7, "word": "sollermun"}] | word-count list | 816 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 163 | ngram types | 1525 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "a cat"}, {"count": 8, "n": 2, "ngram": "a man"}, {"count": 7, "n": 2, "ngram": "a cow"}, {"count": 6, "n": 2, "ngram": "to talk"}, {"count": 5, "n": 2, "ngram": "a chile"}, {"count": 5, "n": 2, "ngram": "talk like"}, {"count": 5, "n": 2, "ngram": "well den"}, {"count": 4, "n": 2, "ngram": "gwyne to"}, {"count": 4, "n": 2, "ngram": "half a"}, {"count": 4, "n": 2, "ngram": "i knows"}] | ngram-count list | 1525 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.2243 | ratio | 816 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 92.8765 | score | 1525 |  |
| `readability.flesch_kincaid_grade` | 3.3357 | grade | 1525 |  |
| `readability.coleman_liau_index` | 2.9186 | grade | 1525 |  |
| `readability.automated_readability_index` | 1.6075 | grade | 1525 |  |
| `readability.smog_index` | 6.849 | grade | 125 |  |
| `syntax.clause_marker_rate` | 6.9508 | markers/100 tokens | 1525 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.9016 | markers/100 tokens | 1525 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0229 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4275 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2748 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0763 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8321 | commas/sentence | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2623 | tokens/100 tokens | 1525 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XV.

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 130 | sentences | 130 |  |
| `sentence.length.mean` | 18.7846 | tokens/sentence | 130 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 130 |  |
| `sentence.length.stdev` | 14.8919 | tokens | 130 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.25, "p75": 24.75, "p90": 39.1} | tokens | 130 |  |
| `sentence.length.histogram` | {"0-5": 23, "11-15": 21, "16-20": 19, "21-25": 19, "26-30": 5, "31-40": 12, "41+": 10, "6-10": 21} | sentences | 130 |  |
| `sentence.length.cv` | 0.7928 | ratio | 130 |  |
| `paragraph.count` | 49 | paragraphs | 49 |  |
| `paragraph.sentence_count.mean` | 2.6531 | sentences/paragraph | 49 |  |
| `paragraph.word_count.mean` | 49.8367 | tokens/paragraph | 49 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5102 | ratio | 49 |  |
| `dialogue.character_ratio` | 0.2835 | ratio | 49 |  |
| `lexical.token_count` | 2442 | tokens | 2442 |  |
| `lexical.type_count` | 631 | types | 631 |  |
| `lexical.type_token_ratio` | 0.2584 | ratio | 2442 |  |
| `lexical.mattr` | 0.7624 | ratio | 2442 |  |
| `lexical.mtld` | 62.3783 | tokens/factor | 2442 |  |
| `lexical.hapax_ratio` | 0.1314 | ratio | 2442 |  |
| `repetition.repeated_content_word_types` | 217 | types | 1129 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "en"}, {"count": 20, "word": "de"}, {"count": 15, "word": "jim"}, {"count": 15, "word": "well"}, {"count": 14, "word": "fog"}, {"count": 14, "word": "got"}, {"count": 11, "word": "away"}, {"count": 11, "word": "back"}, {"count": 10, "word": "raft"}, {"count": 10, "word": "right"}, {"count": 10, "word": "see"}, {"count": 10, "word": "time"}, {"count": 10, "word": "tow-head"}, {"count": 9, "word": "come"}, {"count": 8, "word": "dream"}, {"count": 8, "word": "get"}, {"count": 8, "word": "now"}, {"count": 8, "word": "warn't"}, {"count": 8, "word": "went"}, {"count": 7, "word": "hain't"}] | word-count list | 1129 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 236 | ngram types | 2442 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the raft"}, {"count": 7, "n": 2, "ngram": "i got"}, {"count": 5, "n": 2, "ngram": "a fog"}, {"count": 5, "n": 2, "ngram": "in de"}, {"count": 5, "n": 2, "ngram": "the current"}, {"count": 4, "n": 3, "ngram": "in a fog"}, {"count": 4, "n": 2, "ngram": "i hain't"}, {"count": 4, "n": 2, "ngram": "i reckon"}, {"count": 4, "n": 2, "ngram": "well i"}, {"count": 3, "n": 3, "ngram": "all the time"}] | ngram-count list | 2442 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1267 | ratio | 1129 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.1722 | score | 2442 |  |
| `readability.flesch_kincaid_grade` | 6.1943 | grade | 2442 |  |
| `readability.coleman_liau_index` | 4.3748 | grade | 2442 |  |
| `readability.automated_readability_index` | 5.6443 | grade | 2442 |  |
| `readability.smog_index` | 7.2637 | grade | 126 |  |
| `syntax.clause_marker_rate` | 10.4832 | markers/100 tokens | 2442 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0713 | markers/100 tokens | 2442 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0385 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3308 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2308 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0231 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3923 | commas/sentence | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2867 | tokens/100 tokens | 2442 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVI.

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 222 | sentences | 222 |  |
| `sentence.length.mean` | 15.4369 | tokens/sentence | 222 |  |
| `sentence.length.median` | 13 | tokens/sentence | 222 |  |
| `sentence.length.stdev` | 12.2133 | tokens | 222 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 20.0, "p90": 32.0} | tokens | 222 |  |
| `sentence.length.histogram` | {"0-5": 45, "11-15": 33, "16-20": 43, "21-25": 15, "26-30": 9, "31-40": 19, "41+": 7, "6-10": 51} | sentences | 222 |  |
| `sentence.length.cv` | 0.7912 | ratio | 222 |  |
| `paragraph.count` | 74 | paragraphs | 74 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 74 |  |
| `paragraph.word_count.mean` | 46.3108 | tokens/paragraph | 74 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5135 | ratio | 74 |  |
| `dialogue.character_ratio` | 0.2954 | ratio | 74 |  |
| `lexical.token_count` | 3427 | tokens | 3427 |  |
| `lexical.type_count` | 813 | types | 813 |  |
| `lexical.type_token_ratio` | 0.2372 | ratio | 3427 |  |
| `lexical.mattr` | 0.7827 | ratio | 3427 |  |
| `lexical.mtld` | 73.9289 | tokens/factor | 3427 |  |
| `lexical.hapax_ratio` | 0.1316 | ratio | 3427 |  |
| `repetition.repeated_content_word_types` | 259 | types | 1542 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 28, "word": "says"}, {"count": 26, "word": "jim"}, {"count": 19, "word": "see"}, {"count": 19, "word": "warn't"}, {"count": 18, "word": "got"}, {"count": 16, "word": "raft"}, {"count": 16, "word": "went"}, {"count": 15, "word": "right"}, {"count": 14, "word": "us"}, {"count": 13, "word": "get"}, {"count": 13, "word": "go"}, {"count": 13, "word": "well"}, {"count": 12, "word": "come"}, {"count": 11, "word": "along"}, {"count": 11, "word": "cairo"}, {"count": 11, "word": "good"}, {"count": 11, "word": "now"}, {"count": 11, "word": "said"}, {"count": 10, "word": "huck"}, {"count": 10, "word": "just"}] | word-count list | 1542 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 291 | ngram types | 3427 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "the raft"}, {"count": 9, "n": 2, "ngram": "got to"}, {"count": 7, "n": 2, "ngram": "i says"}, {"count": 7, "n": 2, "ngram": "the river"}, {"count": 6, "n": 2, "ngram": "and says"}, {"count": 6, "n": 2, "ngram": "says i"}, {"count": 6, "n": 2, "ngram": "there warn't"}, {"count": 6, "n": 2, "ngram": "to go"}, {"count": 5, "n": 2, "ngram": "going to"}, {"count": 5, "n": 2, "ngram": "i went"}] | ngram-count list | 3427 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0921 | ratio | 1542 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 87.2687 | score | 3427 |  |
| `readability.flesch_kincaid_grade` | 5.1802 | grade | 3427 |  |
| `readability.coleman_liau_index` | 4.23 | grade | 3427 |  |
| `readability.automated_readability_index` | 4.2915 | grade | 3427 |  |
| `readability.smog_index` | 6.6941 | grade | 208 |  |
| `syntax.clause_marker_rate` | 10.5924 | markers/100 tokens | 3427 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2973 | markers/100 tokens | 3427 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.009 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3468 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0991 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0541 | ratio | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0901 | commas/sentence | 222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1459 | tokens/100 tokens | 3427 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVII.

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 182 | sentences | 182 |  |
| `sentence.length.mean` | 18.3846 | tokens/sentence | 182 |  |
| `sentence.length.median` | 13 | tokens/sentence | 182 |  |
| `sentence.length.stdev` | 19.2098 | tokens | 182 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 23.0, "p90": 38.8} | tokens | 182 |  |
| `sentence.length.histogram` | {"0-5": 40, "11-15": 36, "16-20": 13, "21-25": 21, "26-30": 11, "31-40": 11, "41+": 16, "6-10": 34} | sentences | 182 |  |
| `sentence.length.cv` | 1.0449 | ratio | 182 |  |
| `paragraph.count` | 70 | paragraphs | 70 |  |
| `paragraph.sentence_count.mean` | 2.6 | sentences/paragraph | 70 |  |
| `paragraph.word_count.mean` | 47.8 | tokens/paragraph | 70 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6 | ratio | 70 |  |
| `dialogue.character_ratio` | 0.2116 | ratio | 70 |  |
| `lexical.token_count` | 3346 | tokens | 3346 |  |
| `lexical.type_count` | 847 | types | 847 |  |
| `lexical.type_token_ratio` | 0.2531 | ratio | 3346 |  |
| `lexical.mattr` | 0.7738 | ratio | 3346 |  |
| `lexical.mtld` | 63.3223 | tokens/factor | 3346 |  |
| `lexical.hapax_ratio` | 0.1497 | ratio | 3346 |  |
| `repetition.repeated_content_word_types` | 246 | types | 1475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "says"}, {"count": 18, "word": "one"}, {"count": 17, "word": "got"}, {"count": 15, "word": "old"}, {"count": 15, "word": "said"}, {"count": 15, "word": "young"}, {"count": 12, "word": "come"}, {"count": 12, "word": "warn't"}, {"count": 11, "word": "little"}, {"count": 11, "word": "well"}, {"count": 10, "word": "buck"}, {"count": 10, "word": "now"}, {"count": 10, "word": "right"}, {"count": 9, "word": "just"}, {"count": 9, "word": "like"}, {"count": 9, "word": "made"}, {"count": 9, "word": "never"}, {"count": 9, "word": "see"}, {"count": 8, "word": "ain't"}, {"count": 8, "word": "big"}] | word-count list | 1475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 255 | ngram types | 3346 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "a little"}, {"count": 7, "n": 2, "ngram": "the old"}, {"count": 6, "n": 2, "ngram": "he says"}, {"count": 6, "n": 2, "ngram": "the middle"}, {"count": 5, "n": 3, "ngram": "in the middle"}, {"count": 5, "n": 3, "ngram": "stephen dowling bots"}, {"count": 5, "n": 3, "ngram": "the middle of"}, {"count": 5, "n": 2, "ngram": "dowling bots"}, {"count": 5, "n": 2, "ngram": "george jackson"}, {"count": 5, "n": 2, "ngram": "i reckon"}] | ngram-count list | 3346 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0983 | ratio | 1475 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.7661 | score | 3346 |  |
| `readability.flesch_kincaid_grade` | 6.8837 | grade | 3346 |  |
| `readability.coleman_liau_index` | 5.6467 | grade | 3346 |  |
| `readability.automated_readability_index` | 6.7951 | grade | 3346 |  |
| `readability.smog_index` | 8.3502 | grade | 170 |  |
| `syntax.clause_marker_rate` | 10.7292 | markers/100 tokens | 3346 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3772 | markers/100 tokens | 3346 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0769 | ratio | 182 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3846 | ratio | 182 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1374 | ratio | 182 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.022 | ratio | 182 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 182 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2391 | tokens/100 tokens | 3346 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVIII.

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 247 | sentences | 247 |  |
| `sentence.length.mean` | 19.3563 | tokens/sentence | 247 |  |
| `sentence.length.median` | 14 | tokens/sentence | 247 |  |
| `sentence.length.stdev` | 18.5071 | tokens | 247 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 24.5, "p90": 44.4} | tokens | 247 |  |
| `sentence.length.histogram` | {"0-5": 43, "11-15": 38, "16-20": 34, "21-25": 20, "26-30": 12, "31-40": 16, "41+": 30, "6-10": 54} | sentences | 247 |  |
| `sentence.length.cv` | 0.9561 | ratio | 247 |  |
| `paragraph.count` | 83 | paragraphs | 83 |  |
| `paragraph.sentence_count.mean` | 2.9759 | sentences/paragraph | 83 |  |
| `paragraph.word_count.mean` | 57.6024 | tokens/paragraph | 83 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5904 | ratio | 83 |  |
| `dialogue.character_ratio` | 0.3384 | ratio | 83 |  |
| `lexical.token_count` | 4781 | tokens | 4781 |  |
| `lexical.type_count` | 1056 | types | 1056 |  |
| `lexical.type_token_ratio` | 0.2209 | ratio | 4781 |  |
| `lexical.mattr` | 0.782 | ratio | 4781 |  |
| `lexical.mtld` | 73.7843 | tokens/factor | 4781 |  |
| `lexical.hapax_ratio` | 0.1196 | ratio | 4781 |  |
| `repetition.repeated_content_word_types` | 384 | types | 2295 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 36, "word": "en"}, {"count": 32, "word": "de"}, {"count": 24, "word": "buck"}, {"count": 24, "word": "got"}, {"count": 23, "word": "warn't"}, {"count": 21, "word": "come"}, {"count": 21, "word": "said"}, {"count": 20, "word": "good"}, {"count": 17, "word": "one"}, {"count": 16, "word": "men"}, {"count": 16, "word": "old"}, {"count": 15, "word": "says"}, {"count": 14, "word": "around"}, {"count": 14, "word": "know"}, {"count": 14, "word": "well"}, {"count": 13, "word": "along"}, {"count": 13, "word": "dey"}, {"count": 13, "word": "man"}, {"count": 12, "word": "two"}, {"count": 12, "word": "woods"}] | word-count list | 2295 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 478 | ngram types | 4781 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the men"}, {"count": 10, "n": 2, "ngram": "the woods"}, {"count": 9, "n": 2, "ngram": "the river"}, {"count": 8, "n": 2, "ngram": "a little"}, {"count": 8, "n": 2, "ngram": "the old"}, {"count": 7, "n": 2, "ngram": "a good"}, {"count": 7, "n": 2, "ngram": "i got"}, {"count": 7, "n": 2, "ngram": "miss sophia"}, {"count": 7, "n": 2, "ngram": "one of"}, {"count": 7, "n": 2, "ngram": "to get"}] | ngram-count list | 4781 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0919 | ratio | 2295 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.2007 | score | 4781 |  |
| `readability.flesch_kincaid_grade` | 7.0092 | grade | 4781 |  |
| `readability.coleman_liau_index` | 5.0365 | grade | 4781 |  |
| `readability.automated_readability_index` | 6.6367 | grade | 4781 |  |
| `readability.smog_index` | 8.3307 | grade | 234 |  |
| `syntax.clause_marker_rate` | 10.73 | markers/100 tokens | 4781 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8864 | markers/100 tokens | 4781 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0405 | ratio | 247 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3198 | ratio | 247 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1093 | ratio | 247 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0486 | ratio | 247 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2834 | commas/sentence | 247 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1673 | tokens/100 tokens | 4781 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIX.

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 136 | sentences | 136 |  |
| `sentence.length.mean` | 24.5368 | tokens/sentence | 136 |  |
| `sentence.length.median` | 17 | tokens/sentence | 136 |  |
| `sentence.length.stdev` | 29.3383 | tokens | 136 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.75, "p75": 31.0, "p90": 57.0} | tokens | 136 |  |
| `sentence.length.histogram` | {"0-5": 26, "11-15": 17, "16-20": 15, "21-25": 13, "26-30": 9, "31-40": 12, "41+": 23, "6-10": 21} | sentences | 136 |  |
| `sentence.length.cv` | 1.1957 | ratio | 136 |  |
| `paragraph.count` | 54 | paragraphs | 54 |  |
| `paragraph.sentence_count.mean` | 2.5185 | sentences/paragraph | 54 |  |
| `paragraph.word_count.mean` | 61.7963 | tokens/paragraph | 54 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6481 | ratio | 54 |  |
| `dialogue.character_ratio` | 0.3179 | ratio | 54 |  |
| `lexical.token_count` | 3337 | tokens | 3337 |  |
| `lexical.type_count` | 895 | types | 895 |  |
| `lexical.type_token_ratio` | 0.2682 | ratio | 3337 |  |
| `lexical.mattr` | 0.7797 | ratio | 3337 |  |
| `lexical.mtld` | 73.0419 | tokens/factor | 3337 |  |
| `lexical.hapax_ratio` | 0.1603 | ratio | 3337 |  |
| `repetition.repeated_content_word_types` | 250 | types | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "see"}, {"count": 17, "word": "says"}, {"count": 15, "word": "said"}, {"count": 14, "word": "done"}, {"count": 14, "word": "got"}, {"count": 14, "word": "time"}, {"count": 13, "word": "duke"}, {"count": 12, "word": "jim"}, {"count": 12, "word": "nothing"}, {"count": 11, "word": "ain't"}, {"count": 11, "word": "along"}, {"count": 11, "word": "good"}, {"count": 11, "word": "one"}, {"count": 11, "word": "raft"}, {"count": 11, "word": "way"}, {"count": 10, "word": "river"}, {"count": 10, "word": "us"}, {"count": 10, "word": "water"}, {"count": 9, "word": "away"}, {"count": 9, "word": "hear"}] | word-count list | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 281 | ngram types | 3337 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the water"}, {"count": 8, "n": 2, "ngram": "the river"}, {"count": 7, "n": 2, "ngram": "a raft"}, {"count": 6, "n": 2, "ngram": "done it"}, {"count": 6, "n": 2, "ngram": "kind of"}, {"count": 6, "n": 2, "ngram": "says the"}, {"count": 6, "n": 2, "ngram": "the duke"}, {"count": 5, "n": 3, "ngram": "on a raft"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 5, "n": 2, "ngram": "he said"}] | ngram-count list | 3337 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0832 | ratio | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.8498 | score | 3337 |  |
| `readability.flesch_kincaid_grade` | 9.6258 | grade | 3337 |  |
| `readability.coleman_liau_index` | 6.1512 | grade | 3337 |  |
| `readability.automated_readability_index` | 10.1935 | grade | 3337 |  |
| `readability.smog_index` | 9.5212 | grade | 127 |  |
| `syntax.clause_marker_rate` | 11.5673 | markers/100 tokens | 3337 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7869 | markers/100 tokens | 3337 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0515 | ratio | 136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4779 | ratio | 136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1397 | ratio | 136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1103 | ratio | 136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7794 | commas/sentence | 136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3296 | tokens/100 tokens | 3337 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XX.

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 139 | sentences | 139 |  |
| `sentence.length.mean` | 25.4892 | tokens/sentence | 139 |  |
| `sentence.length.median` | 20 | tokens/sentence | 139 |  |
| `sentence.length.stdev` | 25.7627 | tokens | 139 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 11.5, "p75": 31.0, "p90": 50.4} | tokens | 139 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 21, "16-20": 19, "21-25": 20, "26-30": 12, "31-40": 13, "41+": 22, "6-10": 17} | sentences | 139 |  |
| `sentence.length.cv` | 1.0107 | ratio | 139 |  |
| `paragraph.count` | 46 | paragraphs | 46 |  |
| `paragraph.sentence_count.mean` | 3.0217 | sentences/paragraph | 46 |  |
| `paragraph.word_count.mean` | 77.0217 | tokens/paragraph | 46 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3913 | ratio | 46 |  |
| `dialogue.character_ratio` | 0.2723 | ratio | 46 |  |
| `lexical.token_count` | 3543 | tokens | 3543 |  |
| `lexical.type_count` | 957 | types | 957 |  |
| `lexical.type_token_ratio` | 0.2701 | ratio | 3543 |  |
| `lexical.mattr` | 0.7798 | ratio | 3543 |  |
| `lexical.mtld` | 73.1356 | tokens/factor | 3543 |  |
| `lexical.hapax_ratio` | 0.1665 | ratio | 3543 |  |
| `repetition.repeated_content_word_types` | 271 | types | 1630 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "said"}, {"count": 20, "word": "duke"}, {"count": 19, "word": "come"}, {"count": 19, "word": "got"}, {"count": 17, "word": "jim"}, {"count": 17, "word": "king"}, {"count": 12, "word": "says"}, {"count": 11, "word": "around"}, {"count": 11, "word": "go"}, {"count": 11, "word": "little"}, {"count": 11, "word": "way"}, {"count": 10, "word": "going"}, {"count": 10, "word": "take"}, {"count": 10, "word": "two"}, {"count": 10, "word": "well"}, {"count": 9, "word": "away"}, {"count": 9, "word": "mile"}, {"count": 9, "word": "people"}, {"count": 9, "word": "pretty"}, {"count": 9, "word": "right"}] | word-count list | 1630 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 311 | ngram types | 3543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "the duke"}, {"count": 17, "n": 2, "ngram": "the king"}, {"count": 8, "n": 2, "ngram": "he said"}, {"count": 8, "n": 2, "ngram": "said he"}, {"count": 7, "n": 2, "ngram": "going to"}, {"count": 7, "n": 2, "ngram": "was going"}, {"count": 6, "n": 3, "ngram": "was going to"}, {"count": 6, "n": 2, "ngram": "the first"}, {"count": 6, "n": 2, "ngram": "to get"}, {"count": 6, "n": 2, "ngram": "we got"}] | ngram-count list | 3543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0626 | ratio | 1630 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.7198 | score | 3542 |  |
| `readability.flesch_kincaid_grade` | 10.2165 | grade | 3542 |  |
| `readability.coleman_liau_index` | 6.4278 | grade | 3542 |  |
| `readability.automated_readability_index` | 10.9671 | grade | 3542 |  |
| `readability.smog_index` | 9.6095 | grade | 129 |  |
| `syntax.clause_marker_rate` | 11.5721 | markers/100 tokens | 3543 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6531 | markers/100 tokens | 3543 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0504 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3813 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0432 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0719 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7482 | commas/sentence | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.0847 | tokens/100 tokens | 3543 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXI.

Section ID: `s024`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 171 | sentences | 171 |  |
| `sentence.length.mean` | 20.7953 | tokens/sentence | 171 |  |
| `sentence.length.median` | 15 | tokens/sentence | 171 |  |
| `sentence.length.stdev` | 19.7327 | tokens | 171 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 29.5, "p90": 46.0} | tokens | 171 |  |
| `sentence.length.histogram` | {"0-5": 30, "11-15": 24, "16-20": 14, "21-25": 13, "26-30": 12, "31-40": 18, "41+": 23, "6-10": 37} | sentences | 171 |  |
| `sentence.length.cv` | 0.9489 | ratio | 171 |  |
| `paragraph.count` | 58 | paragraphs | 58 |  |
| `paragraph.sentence_count.mean` | 2.9483 | sentences/paragraph | 58 |  |
| `paragraph.word_count.mean` | 61.3103 | tokens/paragraph | 58 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3448 | ratio | 58 |  |
| `dialogue.character_ratio` | 0.1596 | ratio | 58 |  |
| `lexical.token_count` | 3556 | tokens | 3556 |  |
| `lexical.type_count` | 1059 | types | 1059 |  |
| `lexical.type_token_ratio` | 0.2978 | ratio | 3556 |  |
| `lexical.mattr` | 0.7831 | ratio | 3556 |  |
| `lexical.mtld` | 79.4837 | tokens/factor | 3556 |  |
| `lexical.hapax_ratio` | 0.1848 | ratio | 3556 |  |
| `repetition.repeated_content_word_types` | 299 | types | 1734 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 29, "word": "one"}, {"count": 23, "word": "back"}, {"count": 17, "word": "see"}, {"count": 16, "word": "says"}, {"count": 14, "word": "boggs"}, {"count": 13, "word": "around"}, {"count": 13, "word": "got"}, {"count": 12, "word": "chaw"}, {"count": 11, "word": "come"}, {"count": 11, "word": "duke"}, {"count": 11, "word": "people"}, {"count": 11, "word": "time"}, {"count": 10, "word": "like"}, {"count": 10, "word": "old"}, {"count": 10, "word": "pretty"}, {"count": 10, "word": "sherburn"}, {"count": 10, "word": "well"}, {"count": 10, "word": "went"}, {"count": 9, "word": "give"}, {"count": 9, "word": "street"}] | word-count list | 1734 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 287 | ngram types | 3556 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the duke"}, {"count": 7, "n": 2, "ngram": "a chaw"}, {"count": 6, "n": 2, "ngram": "back and"}, {"count": 6, "n": 2, "ngram": "the street"}, {"count": 6, "n": 2, "ngram": "to see"}, {"count": 5, "n": 3, "ngram": "all the time"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 5, "n": 2, "ngram": "and says"}, {"count": 5, "n": 2, "ngram": "got it"}, {"count": 5, "n": 2, "ngram": "the time"}] | ngram-count list | 3556 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0825 | ratio | 1734 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.3398 | score | 3553 |  |
| `readability.flesch_kincaid_grade` | 8.901 | grade | 3553 |  |
| `readability.coleman_liau_index` | 7.1487 | grade | 3553 |  |
| `readability.automated_readability_index` | 9.5157 | grade | 3553 |  |
| `readability.smog_index` | 9.6556 | grade | 154 |  |
| `syntax.clause_marker_rate` | 12.1204 | markers/100 tokens | 3556 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0652 | markers/100 tokens | 3556 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0643 | ratio | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4327 | ratio | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0292 | ratio | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.152 | ratio | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6725 | commas/sentence | 171 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5343 | tokens/100 tokens | 3556 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXII.

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 82 | sentences | 82 |  |
| `sentence.length.mean` | 24.9634 | tokens/sentence | 82 |  |
| `sentence.length.median` | 22.5 | tokens/sentence | 82 |  |
| `sentence.length.stdev` | 19.0842 | tokens | 82 |  |
| `sentence.length.percentiles` | {"p10": 5.1, "p25": 11.0, "p75": 29.75, "p90": 57.5} | tokens | 82 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 10, "16-20": 7, "21-25": 14, "26-30": 12, "31-40": 7, "41+": 12, "6-10": 11} | sentences | 82 |  |
| `sentence.length.cv` | 0.7645 | ratio | 82 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 4.1 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 102.35 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.25 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.1052 | ratio | 20 |  |
| `lexical.token_count` | 2047 | tokens | 2047 |  |
| `lexical.type_count` | 647 | types | 647 |  |
| `lexical.type_token_ratio` | 0.3161 | ratio | 2047 |  |
| `lexical.mattr` | 0.7607 | ratio | 2047 |  |
| `lexical.mtld` | 62.2007 | tokens/factor | 2047 |  |
| `lexical.hapax_ratio` | 0.1925 | ratio | 2047 |  |
| `repetition.repeated_content_word_types` | 172 | types | 940 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "man"}, {"count": 13, "word": "one"}, {"count": 12, "word": "just"}, {"count": 10, "word": "ever"}, {"count": 10, "word": "every"}, {"count": 10, "word": "like"}, {"count": 10, "word": "said"}, {"count": 9, "word": "people"}, {"count": 8, "word": "back"}, {"count": 8, "word": "come"}, {"count": 7, "word": "enough"}, {"count": 7, "word": "men"}, {"count": 7, "word": "went"}, {"count": 6, "word": "around"}, {"count": 6, "word": "begun"}, {"count": 6, "word": "looking"}, {"count": 6, "word": "made"}, {"count": 6, "word": "see"}, {"count": 6, "word": "way"}, {"count": 5, "word": "along"}] | word-count list | 940 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 169 | ngram types | 2047 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "a man"}, {"count": 6, "n": 2, "ngram": "begun to"}, {"count": 5, "n": 2, "ngram": "and every"}, {"count": 5, "n": 2, "ngram": "enough to"}, {"count": 5, "n": 2, "ngram": "the people"}, {"count": 5, "n": 2, "ngram": "the ring"}, {"count": 4, "n": 2, "ngram": "said he"}, {"count": 4, "n": 2, "ngram": "the horse"}, {"count": 4, "n": 2, "ngram": "the ring-master"}, {"count": 3, "n": 3, "ngram": "in the dark"}] | ngram-count list | 2047 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0851 | ratio | 940 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.9736 | score | 2045 |  |
| `readability.flesch_kincaid_grade` | 9.7908 | grade | 2045 |  |
| `readability.coleman_liau_index` | 7.12 | grade | 2045 |  |
| `readability.automated_readability_index` | 10.7883 | grade | 2045 |  |
| `readability.smog_index` | 9.7776 | grade | 79 |  |
| `syntax.clause_marker_rate` | 13.19 | markers/100 tokens | 2047 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0288 | markers/100 tokens | 2047 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0244 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3537 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0366 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1463 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7073 | commas/sentence | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.342 | tokens/100 tokens | 2047 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIII.

Section ID: `s026`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 134 | sentences | 134 |  |
| `sentence.length.mean` | 16.8507 | tokens/sentence | 134 |  |
| `sentence.length.median` | 12 | tokens/sentence | 134 |  |
| `sentence.length.stdev` | 16.6959 | tokens | 134 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 18.75, "p90": 38.0} | tokens | 134 |  |
| `sentence.length.histogram` | {"0-5": 28, "11-15": 30, "16-20": 14, "21-25": 6, "26-30": 6, "31-40": 10, "41+": 10, "6-10": 30} | sentences | 134 |  |
| `sentence.length.cv` | 0.9908 | ratio | 134 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 3.4359 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 57.8974 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.5129 | ratio | 39 |  |
| `lexical.token_count` | 2258 | tokens | 2258 |  |
| `lexical.type_count` | 691 | types | 691 |  |
| `lexical.type_token_ratio` | 0.306 | ratio | 2258 |  |
| `lexical.mattr` | 0.7678 | ratio | 2258 |  |
| `lexical.mtld` | 66.4693 | tokens/factor | 2258 |  |
| `lexical.hapax_ratio` | 0.1891 | ratio | 2258 |  |
| `repetition.repeated_content_word_types` | 178 | types | 1097 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "en"}, {"count": 20, "word": "de"}, {"count": 17, "word": "says"}, {"count": 12, "word": "duke"}, {"count": 12, "word": "well"}, {"count": 11, "word": "time"}, {"count": 11, "word": "way"}, {"count": 10, "word": "done"}, {"count": 9, "word": "come"}, {"count": 9, "word": "jim"}, {"count": 9, "word": "kings"}, {"count": 9, "word": "never"}, {"count": 9, "word": "see"}, {"count": 8, "word": "got"}, {"count": 8, "word": "king"}, {"count": 8, "word": "people"}, {"count": 7, "word": "around"}, {"count": 7, "word": "head"}, {"count": 7, "word": "huck"}, {"count": 7, "word": "just"}] | word-count list | 1097 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 197 | ngram types | 2258 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the duke"}, {"count": 7, "n": 2, "ngram": "i says"}, {"count": 5, "n": 2, "ngram": "the king"}, {"count": 4, "n": 3, "ngram": "chop off her"}, {"count": 4, "n": 3, "ngram": "off her head"}, {"count": 4, "n": 2, "ngram": "chop off"}, {"count": 4, "n": 2, "ngram": "de chile"}, {"count": 4, "n": 2, "ngram": "done it"}, {"count": 4, "n": 2, "ngram": "he says"}, {"count": 4, "n": 2, "ngram": "her head"}] | ngram-count list | 2258 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1294 | ratio | 1097 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 83.2574 | score | 2258 |  |
| `readability.flesch_kincaid_grade` | 6.2072 | grade | 2258 |  |
| `readability.coleman_liau_index` | 4.8082 | grade | 2258 |  |
| `readability.automated_readability_index` | 5.548 | grade | 2258 |  |
| `readability.smog_index` | 8.2543 | grade | 123 |  |
| `syntax.clause_marker_rate` | 10.4074 | markers/100 tokens | 2258 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2329 | markers/100 tokens | 2258 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0448 | ratio | 134 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4104 | ratio | 134 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1119 | ratio | 134 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1194 | ratio | 134 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2761 | commas/sentence | 134 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2214 | tokens/100 tokens | 2258 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIV.

Section ID: `s027`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 122 | sentences | 122 |  |
| `sentence.length.mean` | 19.2049 | tokens/sentence | 122 |  |
| `sentence.length.median` | 14 | tokens/sentence | 122 |  |
| `sentence.length.stdev` | 16.1174 | tokens | 122 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 24.75, "p90": 40.9} | tokens | 122 |  |
| `sentence.length.histogram` | {"0-5": 20, "11-15": 29, "16-20": 12, "21-25": 12, "26-30": 7, "31-40": 9, "41+": 13, "6-10": 20} | sentences | 122 |  |
| `sentence.length.cv` | 0.8392 | ratio | 122 |  |
| `paragraph.count` | 49 | paragraphs | 49 |  |
| `paragraph.sentence_count.mean` | 2.4898 | sentences/paragraph | 49 |  |
| `paragraph.word_count.mean` | 47.8163 | tokens/paragraph | 49 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6735 | ratio | 49 |  |
| `dialogue.character_ratio` | 0.4274 | ratio | 49 |  |
| `lexical.token_count` | 2343 | tokens | 2343 |  |
| `lexical.type_count` | 681 | types | 681 |  |
| `lexical.type_token_ratio` | 0.2907 | ratio | 2343 |  |
| `lexical.mattr` | 0.81 | ratio | 2343 |  |
| `lexical.mtld` | 93.9084 | tokens/factor | 2343 |  |
| `lexical.hapax_ratio` | 0.1673 | ratio | 2343 |  |
| `repetition.repeated_content_word_types` | 195 | types | 1090 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "king"}, {"count": 15, "word": "said"}, {"count": 13, "word": "says"}, {"count": 13, "word": "see"}, {"count": 12, "word": "duke"}, {"count": 11, "word": "well"}, {"count": 10, "word": "come"}, {"count": 10, "word": "got"}, {"count": 10, "word": "like"}, {"count": 10, "word": "one"}, {"count": 9, "word": "time"}, {"count": 8, "word": "going"}, {"count": 8, "word": "old"}, {"count": 8, "word": "peter"}, {"count": 7, "word": "ever"}, {"count": 7, "word": "last"}, {"count": 7, "word": "pretty"}, {"count": 7, "word": "say"}, {"count": 7, "word": "steamboat"}, {"count": 7, "word": "told"}] | word-count list | 1090 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 186 | ngram types | 2343 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "the king"}, {"count": 12, "n": 2, "ngram": "the duke"}, {"count": 5, "n": 3, "ngram": "and the king"}, {"count": 5, "n": 2, "ngram": "and said"}, {"count": 5, "n": 2, "ngram": "said it"}, {"count": 5, "n": 2, "ngram": "to see"}, {"count": 4, "n": 3, "ngram": "a couple of"}, {"count": 4, "n": 3, "ngram": "said it was"}, {"count": 4, "n": 2, "ngram": "a couple"}, {"count": 4, "n": 2, "ngram": "all right"}] | ngram-count list | 2343 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0569 | ratio | 1090 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.6402 | score | 2343 |  |
| `readability.flesch_kincaid_grade` | 7.5344 | grade | 2343 |  |
| `readability.coleman_liau_index` | 5.6426 | grade | 2343 |  |
| `readability.automated_readability_index` | 7.4233 | grade | 2343 |  |
| `readability.smog_index` | 8.6588 | grade | 111 |  |
| `syntax.clause_marker_rate` | 11.9505 | markers/100 tokens | 2343 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5851 | markers/100 tokens | 2343 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0328 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4918 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.123 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0164 | ratio | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.459 | commas/sentence | 122 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2134 | tokens/100 tokens | 2343 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXV.

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 135 | sentences | 135 |  |
| `sentence.length.mean` | 21.0815 | tokens/sentence | 135 |  |
| `sentence.length.median` | 14 | tokens/sentence | 135 |  |
| `sentence.length.stdev` | 21.7396 | tokens | 135 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 25.0, "p90": 43.6} | tokens | 135 |  |
| `sentence.length.histogram` | {"0-5": 19, "11-15": 25, "16-20": 12, "21-25": 18, "26-30": 6, "31-40": 9, "41+": 16, "6-10": 30} | sentences | 135 |  |
| `sentence.length.cv` | 1.0312 | ratio | 135 |  |
| `paragraph.count` | 47 | paragraphs | 47 |  |
| `paragraph.sentence_count.mean` | 2.8723 | sentences/paragraph | 47 |  |
| `paragraph.word_count.mean` | 60.5532 | tokens/paragraph | 47 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4894 | ratio | 47 |  |
| `dialogue.character_ratio` | 0.3344 | ratio | 47 |  |
| `lexical.token_count` | 2846 | tokens | 2846 |  |
| `lexical.type_count` | 782 | types | 782 |  |
| `lexical.type_token_ratio` | 0.2748 | ratio | 2846 |  |
| `lexical.mattr` | 0.7732 | ratio | 2846 |  |
| `lexical.mtld` | 70.5751 | tokens/factor | 2846 |  |
| `lexical.hapax_ratio` | 0.1564 | ratio | 2846 |  |
| `repetition.repeated_content_word_types` | 247 | types | 1322 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "says"}, {"count": 22, "word": "king"}, {"count": 19, "word": "everybody"}, {"count": 15, "word": "duke"}, {"count": 13, "word": "see"}, {"count": 10, "word": "good"}, {"count": 10, "word": "got"}, {"count": 10, "word": "hands"}, {"count": 10, "word": "like"}, {"count": 10, "word": "poor"}, {"count": 9, "word": "ain't"}, {"count": 9, "word": "way"}, {"count": 8, "word": "come"}, {"count": 8, "word": "done"}, {"count": 8, "word": "man"}, {"count": 8, "word": "orgies"}, {"count": 8, "word": "right"}, {"count": 8, "word": "well"}, {"count": 7, "word": "around"}, {"count": 7, "word": "doctor"}] | word-count list | 1322 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 286 | ngram types | 2846 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 22, "n": 2, "ngram": "the king"}, {"count": 13, "n": 2, "ngram": "the duke"}, {"count": 8, "n": 3, "ngram": "the king he"}, {"count": 8, "n": 2, "ngram": "king he"}, {"count": 7, "n": 2, "ngram": "mary jane"}, {"count": 6, "n": 2, "ngram": "and says"}, {"count": 6, "n": 2, "ngram": "never see"}, {"count": 6, "n": 2, "ngram": "says the"}, {"count": 5, "n": 3, "ngram": "i never see"}, {"count": 5, "n": 2, "ngram": "friend and"}] | ngram-count list | 2846 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.09 | ratio | 1322 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.9275 | score | 2846 |  |
| `readability.flesch_kincaid_grade` | 9.1825 | grade | 2846 |  |
| `readability.coleman_liau_index` | 6.4763 | grade | 2846 |  |
| `readability.automated_readability_index` | 9.6475 | grade | 2846 |  |
| `readability.smog_index` | 9.7114 | grade | 116 |  |
| `syntax.clause_marker_rate` | 12.5088 | markers/100 tokens | 2846 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7056 | markers/100 tokens | 2846 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0296 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3852 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0741 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0963 | ratio | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7185 | commas/sentence | 135 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1757 | tokens/100 tokens | 2846 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVI.

Section ID: `s029`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 208 | sentences | 208 |  |
| `sentence.length.mean` | 14.0337 | tokens/sentence | 208 |  |
| `sentence.length.median` | 10 | tokens/sentence | 208 |  |
| `sentence.length.stdev` | 13.5875 | tokens | 208 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 18.25, "p90": 29.3} | tokens | 208 |  |
| `sentence.length.histogram` | {"0-5": 54, "11-15": 31, "16-20": 23, "21-25": 16, "26-30": 13, "31-40": 10, "41+": 8, "6-10": 53} | sentences | 208 |  |
| `sentence.length.cv` | 0.9682 | ratio | 208 |  |
| `paragraph.count` | 100 | paragraphs | 100 |  |
| `paragraph.sentence_count.mean` | 2.08 | sentences/paragraph | 100 |  |
| `paragraph.word_count.mean` | 29.19 | tokens/paragraph | 100 |  |
| `paragraph.dialogue_tagged_ratio` | 0.75 | ratio | 100 |  |
| `dialogue.character_ratio` | 0.4277 | ratio | 100 |  |
| `lexical.token_count` | 2919 | tokens | 2919 |  |
| `lexical.type_count` | 689 | types | 689 |  |
| `lexical.type_token_ratio` | 0.236 | ratio | 2919 |  |
| `lexical.mattr` | 0.7725 | ratio | 2919 |  |
| `lexical.mtld` | 67.3182 | tokens/factor | 2919 |  |
| `lexical.hapax_ratio` | 0.1261 | ratio | 2919 |  |
| `repetition.repeated_content_word_types` | 218 | types | 1244 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "says"}, {"count": 23, "word": "said"}, {"count": 21, "word": "got"}, {"count": 18, "word": "well"}, {"count": 17, "word": "king"}, {"count": 15, "word": "ain't"}, {"count": 15, "word": "get"}, {"count": 12, "word": "see"}, {"count": 11, "word": "go"}, {"count": 10, "word": "done"}, {"count": 10, "word": "money"}, {"count": 10, "word": "one"}, {"count": 9, "word": "another"}, {"count": 9, "word": "better"}, {"count": 9, "word": "church"}, {"count": 9, "word": "em"}, {"count": 9, "word": "good"}, {"count": 9, "word": "mary"}, {"count": 9, "word": "nothing"}, {"count": 9, "word": "thing"}] | word-count list | 1244 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 278 | ngram types | 2919 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "the king"}, {"count": 8, "n": 2, "ngram": "i says"}, {"count": 8, "n": 2, "ngram": "mary jane"}, {"count": 8, "n": 2, "ngram": "to get"}, {"count": 7, "n": 2, "ngram": "i see"}, {"count": 7, "n": 2, "ngram": "the sea"}, {"count": 6, "n": 2, "ngram": "go to"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 5, "n": 2, "ngram": "and said"}, {"count": 5, "n": 2, "ngram": "got to"}] | ngram-count list | 2919 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1109 | ratio | 1244 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 88.8408 | score | 2919 |  |
| `readability.flesch_kincaid_grade` | 4.6645 | grade | 2919 |  |
| `readability.coleman_liau_index` | 4.214 | grade | 2919 |  |
| `readability.automated_readability_index` | 3.7944 | grade | 2919 |  |
| `readability.smog_index` | 7.1792 | grade | 191 |  |
| `syntax.clause_marker_rate` | 11.4423 | markers/100 tokens | 2919 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6314 | markers/100 tokens | 2919 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.024 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3413 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2163 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0577 | ratio | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8846 | commas/sentence | 208 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2055 | tokens/100 tokens | 2919 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVII.

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 129 | sentences | 129 |  |
| `sentence.length.mean` | 20.5581 | tokens/sentence | 129 |  |
| `sentence.length.median` | 15 | tokens/sentence | 129 |  |
| `sentence.length.stdev` | 17.1803 | tokens | 129 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 28.0, "p90": 42.0} | tokens | 129 |  |
| `sentence.length.histogram` | {"0-5": 25, "11-15": 20, "16-20": 15, "21-25": 13, "26-30": 7, "31-40": 15, "41+": 14, "6-10": 20} | sentences | 129 |  |
| `sentence.length.cv` | 0.8357 | ratio | 129 |  |
| `paragraph.count` | 49 | paragraphs | 49 |  |
| `paragraph.sentence_count.mean` | 2.6327 | sentences/paragraph | 49 |  |
| `paragraph.word_count.mean` | 54.1224 | tokens/paragraph | 49 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5102 | ratio | 49 |  |
| `dialogue.character_ratio` | 0.1881 | ratio | 49 |  |
| `lexical.token_count` | 2652 | tokens | 2652 |  |
| `lexical.type_count` | 708 | types | 708 |  |
| `lexical.type_token_ratio` | 0.267 | ratio | 2652 |  |
| `lexical.mattr` | 0.7765 | ratio | 2652 |  |
| `lexical.mtld` | 70.3597 | tokens/factor | 2652 |  |
| `lexical.hapax_ratio` | 0.1512 | ratio | 2652 |  |
| `repetition.repeated_content_word_types` | 214 | types | 1152 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "see"}, {"count": 15, "word": "says"}, {"count": 14, "word": "around"}, {"count": 12, "word": "along"}, {"count": 11, "word": "king"}, {"count": 10, "word": "come"}, {"count": 10, "word": "ever"}, {"count": 10, "word": "niggers"}, {"count": 10, "word": "warn't"}, {"count": 9, "word": "duke"}, {"count": 9, "word": "girls"}, {"count": 9, "word": "just"}, {"count": 8, "word": "back"}, {"count": 8, "word": "got"}, {"count": 8, "word": "right"}, {"count": 8, "word": "room"}, {"count": 8, "word": "two"}, {"count": 8, "word": "way"}, {"count": 7, "word": "coffin"}, {"count": 7, "word": "day"}] | word-count list | 1152 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 236 | ngram types | 2652 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the king"}, {"count": 9, "n": 2, "ngram": "i see"}, {"count": 9, "n": 2, "ngram": "the duke"}, {"count": 8, "n": 2, "ngram": "the niggers"}, {"count": 7, "n": 2, "ngram": "the coffin"}, {"count": 7, "n": 2, "ngram": "the girls"}, {"count": 6, "n": 2, "ngram": "there warn't"}, {"count": 5, "n": 2, "ngram": "begun to"}, {"count": 5, "n": 2, "ngram": "the parlor"}, {"count": 4, "n": 2, "ngram": "a little"}] | ngram-count list | 2652 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0686 | ratio | 1152 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.3912 | score | 2652 |  |
| `readability.flesch_kincaid_grade` | 8.1876 | grade | 2652 |  |
| `readability.coleman_liau_index` | 5.8863 | grade | 2652 |  |
| `readability.automated_readability_index` | 8.2335 | grade | 2652 |  |
| `readability.smog_index` | 8.914 | grade | 118 |  |
| `syntax.clause_marker_rate` | 12.1795 | markers/100 tokens | 2652 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1297 | markers/100 tokens | 2652 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0853 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3798 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1085 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0698 | ratio | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3721 | commas/sentence | 129 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.0377 | tokens/100 tokens | 2652 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXVIII.

Section ID: `s031`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 220 | sentences | 220 |  |
| `sentence.length.mean` | 16.4136 | tokens/sentence | 220 |  |
| `sentence.length.median` | 11 | tokens/sentence | 220 |  |
| `sentence.length.stdev` | 15.8443 | tokens | 220 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 22.0, "p90": 38.0} | tokens | 220 |  |
| `sentence.length.histogram` | {"0-5": 53, "11-15": 32, "16-20": 22, "21-25": 20, "26-30": 6, "31-40": 14, "41+": 19, "6-10": 54} | sentences | 220 |  |
| `sentence.length.cv` | 0.9653 | ratio | 220 |  |
| `paragraph.count` | 95 | paragraphs | 95 |  |
| `paragraph.sentence_count.mean` | 2.3158 | sentences/paragraph | 95 |  |
| `paragraph.word_count.mean` | 38.0105 | tokens/paragraph | 95 |  |
| `paragraph.dialogue_tagged_ratio` | 0.8 | ratio | 95 |  |
| `dialogue.character_ratio` | 0.6468 | ratio | 95 |  |
| `lexical.token_count` | 3611 | tokens | 3611 |  |
| `lexical.type_count` | 762 | types | 762 |  |
| `lexical.type_token_ratio` | 0.211 | ratio | 3611 |  |
| `lexical.mattr` | 0.7767 | ratio | 3611 |  |
| `lexical.mtld` | 63.5713 | tokens/factor | 3611 |  |
| `lexical.hapax_ratio` | 0.1138 | ratio | 3611 |  |
| `repetition.repeated_content_word_types` | 240 | types | 1548 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 34, "word": "says"}, {"count": 26, "word": "well"}, {"count": 25, "word": "see"}, {"count": 24, "word": "ain't"}, {"count": 23, "word": "mary"}, {"count": 22, "word": "go"}, {"count": 22, "word": "tell"}, {"count": 19, "word": "miss"}, {"count": 19, "word": "say"}, {"count": 18, "word": "get"}, {"count": 18, "word": "jane"}, {"count": 15, "word": "come"}, {"count": 15, "word": "got"}, {"count": 15, "word": "just"}, {"count": 15, "word": "right"}, {"count": 14, "word": "going"}, {"count": 13, "word": "along"}, {"count": 13, "word": "now"}, {"count": 13, "word": "think"}, {"count": 12, "word": "kind"}] | word-count list | 1548 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 397 | ngram types | 3611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "mary jane"}, {"count": 18, "n": 2, "ngram": "miss mary"}, {"count": 17, "n": 2, "ngram": "i says"}, {"count": 14, "n": 3, "ngram": "miss mary jane"}, {"count": 11, "n": 2, "ngram": "going to"}, {"count": 10, "n": 2, "ngram": "to see"}, {"count": 8, "n": 2, "ngram": "a little"}, {"count": 8, "n": 2, "ngram": "ain't no"}, {"count": 8, "n": 2, "ngram": "she says"}, {"count": 7, "n": 2, "ngram": "kind of"}] | ngram-count list | 3611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1008 | ratio | 1548 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.6124 | score | 3611 |  |
| `readability.flesch_kincaid_grade` | 5.895 | grade | 3611 |  |
| `readability.coleman_liau_index` | 4.625 | grade | 3611 |  |
| `readability.automated_readability_index` | 5.4296 | grade | 3611 |  |
| `readability.smog_index` | 7.1892 | grade | 196 |  |
| `syntax.clause_marker_rate` | 11.105 | markers/100 tokens | 3611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2124 | markers/100 tokens | 3611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0136 | ratio | 220 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3364 | ratio | 220 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1818 | ratio | 220 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0818 | ratio | 220 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3091 | commas/sentence | 220 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1662 | tokens/100 tokens | 3611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXIX.

Section ID: `s032`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 193 | sentences | 193 |  |
| `sentence.length.mean` | 19.3161 | tokens/sentence | 193 |  |
| `sentence.length.median` | 13 | tokens/sentence | 193 |  |
| `sentence.length.stdev` | 18.1376 | tokens | 193 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 24.0, "p90": 44.0} | tokens | 193 |  |
| `sentence.length.histogram` | {"0-5": 32, "11-15": 30, "16-20": 24, "21-25": 16, "26-30": 10, "31-40": 12, "41+": 23, "6-10": 46} | sentences | 193 |  |
| `sentence.length.cv` | 0.939 | ratio | 193 |  |
| `paragraph.count` | 89 | paragraphs | 89 |  |
| `paragraph.sentence_count.mean` | 2.1685 | sentences/paragraph | 89 |  |
| `paragraph.word_count.mean` | 41.8876 | tokens/paragraph | 89 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5169 | ratio | 89 |  |
| `dialogue.character_ratio` | 0.3339 | ratio | 89 |  |
| `lexical.token_count` | 3728 | tokens | 3728 |  |
| `lexical.type_count` | 872 | types | 872 |  |
| `lexical.type_token_ratio` | 0.2339 | ratio | 3728 |  |
| `lexical.mattr` | 0.7738 | ratio | 3728 |  |
| `lexical.mtld` | 64.8351 | tokens/factor | 3728 |  |
| `lexical.hapax_ratio` | 0.1277 | ratio | 3728 |  |
| `repetition.repeated_content_word_types` | 288 | types | 1643 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 31, "word": "says"}, {"count": 27, "word": "see"}, {"count": 22, "word": "old"}, {"count": 21, "word": "king"}, {"count": 18, "word": "one"}, {"count": 17, "word": "ain't"}, {"count": 17, "word": "got"}, {"count": 17, "word": "well"}, {"count": 15, "word": "along"}, {"count": 15, "word": "come"}, {"count": 14, "word": "gentleman"}, {"count": 13, "word": "like"}, {"count": 13, "word": "right"}, {"count": 12, "word": "get"}, {"count": 12, "word": "lawyer"}, {"count": 11, "word": "just"}, {"count": 11, "word": "now"}, {"count": 11, "word": "tell"}, {"count": 10, "word": "doctor"}, {"count": 10, "word": "give"}] | word-count list | 1643 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 382 | ngram types | 3728 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 20, "n": 2, "ngram": "the king"}, {"count": 18, "n": 2, "ngram": "and says"}, {"count": 12, "n": 2, "ngram": "the lawyer"}, {"count": 11, "n": 2, "ngram": "old gentleman"}, {"count": 9, "n": 2, "ngram": "the doctor"}, {"count": 9, "n": 2, "ngram": "the duke"}, {"count": 9, "n": 2, "ngram": "the old"}, {"count": 7, "n": 2, "ngram": "begun to"}, {"count": 7, "n": 2, "ngram": "the new"}, {"count": 6, "n": 3, "ngram": "the old gentleman"}] | ngram-count list | 3728 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.084 | ratio | 1643 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.7186 | score | 3728 |  |
| `readability.flesch_kincaid_grade` | 8.1716 | grade | 3728 |  |
| `readability.coleman_liau_index` | 5.4717 | grade | 3728 |  |
| `readability.automated_readability_index` | 8.2106 | grade | 3728 |  |
| `readability.smog_index` | 8.7163 | grade | 161 |  |
| `syntax.clause_marker_rate` | 12.5268 | markers/100 tokens | 3728 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5215 | markers/100 tokens | 3728 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0259 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4041 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1036 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1347 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4611 | commas/sentence | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1878 | tokens/100 tokens | 3728 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXX.

Section ID: `s033`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 79 | sentences | 79 |  |
| `sentence.length.mean` | 15.3418 | tokens/sentence | 79 |  |
| `sentence.length.median` | 12 | tokens/sentence | 79 |  |
| `sentence.length.stdev` | 13.9174 | tokens | 79 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 6.5, "p75": 18.0, "p90": 29.6} | tokens | 79 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 17, "16-20": 7, "21-25": 7, "26-30": 4, "31-40": 4, "41+": 4, "6-10": 19} | sentences | 79 |  |
| `sentence.length.cv` | 0.9072 | ratio | 79 |  |
| `paragraph.count` | 45 | paragraphs | 45 |  |
| `paragraph.sentence_count.mean` | 1.7556 | sentences/paragraph | 45 |  |
| `paragraph.word_count.mean` | 26.9333 | tokens/paragraph | 45 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6222 | ratio | 45 |  |
| `dialogue.character_ratio` | 0.7347 | ratio | 45 |  |
| `lexical.token_count` | 1212 | tokens | 1212 |  |
| `lexical.type_count` | 401 | types | 401 |  |
| `lexical.type_token_ratio` | 0.3309 | ratio | 1212 |  |
| `lexical.mattr` | 0.7694 | ratio | 1212 |  |
| `lexical.mtld` | 63.669 | tokens/factor | 1212 |  |
| `lexical.hapax_ratio` | 0.203 | ratio | 1212 |  |
| `repetition.repeated_content_word_types` | 87 | types | 518 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "duke"}, {"count": 16, "word": "says"}, {"count": 12, "word": "got"}, {"count": 12, "word": "king"}, {"count": 8, "word": "done"}, {"count": 7, "word": "now"}, {"count": 7, "word": "said"}, {"count": 6, "word": "know"}, {"count": 6, "word": "money"}, {"count": 5, "word": "jim"}, {"count": 5, "word": "made"}, {"count": 5, "word": "never"}, {"count": 5, "word": "one"}, {"count": 5, "word": "say"}, {"count": 5, "word": "see"}, {"count": 5, "word": "us"}, {"count": 4, "word": "back"}, {"count": 4, "word": "everything"}, {"count": 4, "word": "get"}, {"count": 4, "word": "let"}] | word-count list | 518 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 72 | ngram types | 1212 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "the duke"}, {"count": 12, "n": 2, "ngram": "the king"}, {"count": 5, "n": 3, "ngram": "the duke says"}, {"count": 5, "n": 2, "ngram": "done it"}, {"count": 5, "n": 2, "ngram": "duke says"}, {"count": 4, "n": 3, "ngram": "you done it"}, {"count": 4, "n": 2, "ngram": "and says"}, {"count": 4, "n": 2, "ngram": "says the"}, {"count": 4, "n": 2, "ngram": "they got"}, {"count": 4, "n": 2, "ngram": "you done"}] | ngram-count list | 1212 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0869 | ratio | 518 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.8855 | score | 1212 |  |
| `readability.flesch_kincaid_grade` | 6.7167 | grade | 1212 |  |
| `readability.coleman_liau_index` | 4.4256 | grade | 1212 |  |
| `readability.automated_readability_index` | 6.0449 | grade | 1212 |  |
| `readability.smog_index` | 8.4474 | grade | 60 |  |
| `syntax.clause_marker_rate` | 12.6238 | markers/100 tokens | 1212 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8779 | markers/100 tokens | 1212 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0127 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5316 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1013 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2785 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3038 | commas/sentence | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 1212 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXI.

Section ID: `s034`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 188 | sentences | 188 |  |
| `sentence.length.mean` | 19.7447 | tokens/sentence | 188 |  |
| `sentence.length.median` | 13.5 | tokens/sentence | 188 |  |
| `sentence.length.stdev` | 19.4129 | tokens | 188 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 25.0, "p90": 43.0} | tokens | 188 |  |
| `sentence.length.histogram` | {"0-5": 33, "11-15": 25, "16-20": 26, "21-25": 18, "26-30": 11, "31-40": 12, "41+": 21, "6-10": 42} | sentences | 188 |  |
| `sentence.length.cv` | 0.9832 | ratio | 188 |  |
| `paragraph.count` | 56 | paragraphs | 56 |  |
| `paragraph.sentence_count.mean` | 3.3571 | sentences/paragraph | 56 |  |
| `paragraph.word_count.mean` | 66.2857 | tokens/paragraph | 56 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5714 | ratio | 56 |  |
| `dialogue.character_ratio` | 0.31 | ratio | 56 |  |
| `lexical.token_count` | 3712 | tokens | 3712 |  |
| `lexical.type_count` | 814 | types | 814 |  |
| `lexical.type_token_ratio` | 0.2193 | ratio | 3712 |  |
| `lexical.mattr` | 0.7706 | ratio | 3712 |  |
| `lexical.mtld` | 65.3162 | tokens/factor | 3712 |  |
| `lexical.hapax_ratio` | 0.1202 | ratio | 3712 |  |
| `repetition.repeated_content_word_types` | 259 | types | 1546 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 31, "word": "got"}, {"count": 23, "word": "says"}, {"count": 23, "word": "see"}, {"count": 19, "word": "nigger"}, {"count": 16, "word": "come"}, {"count": 16, "word": "jim"}, {"count": 13, "word": "get"}, {"count": 13, "word": "time"}, {"count": 13, "word": "went"}, {"count": 12, "word": "raft"}, {"count": 11, "word": "now"}, {"count": 11, "word": "right"}, {"count": 10, "word": "along"}, {"count": 10, "word": "around"}, {"count": 10, "word": "ever"}, {"count": 10, "word": "go"}, {"count": 10, "word": "good"}, {"count": 10, "word": "long"}, {"count": 9, "word": "back"}, {"count": 9, "word": "last"}] | word-count list | 1546 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 362 | ngram types | 3712 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the raft"}, {"count": 8, "n": 2, "ngram": "at last"}, {"count": 8, "n": 2, "ngram": "he says"}, {"count": 8, "n": 2, "ngram": "the river"}, {"count": 7, "n": 2, "ngram": "begun to"}, {"count": 7, "n": 2, "ngram": "come to"}, {"count": 7, "n": 2, "ngram": "got to"}, {"count": 7, "n": 2, "ngram": "i got"}, {"count": 7, "n": 2, "ngram": "i says"}, {"count": 7, "n": 2, "ngram": "i see"}] | ngram-count list | 3712 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0731 | ratio | 1546 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.345 | score | 3712 |  |
| `readability.flesch_kincaid_grade` | 7.2748 | grade | 3712 |  |
| `readability.coleman_liau_index` | 4.9006 | grade | 3712 |  |
| `readability.automated_readability_index` | 7.041 | grade | 3712 |  |
| `readability.smog_index` | 8.1715 | grade | 172 |  |
| `syntax.clause_marker_rate` | 13.6584 | markers/100 tokens | 3712 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.583 | markers/100 tokens | 3712 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0213 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3351 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0957 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0585 | ratio | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3404 | commas/sentence | 188 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1347 | tokens/100 tokens | 3712 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXII.

Section ID: `s035`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 126 | sentences | 126 |  |
| `sentence.length.mean` | 18.1667 | tokens/sentence | 126 |  |
| `sentence.length.median` | 12 | tokens/sentence | 126 |  |
| `sentence.length.stdev` | 24.0838 | tokens | 126 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.25, "p75": 20.0, "p90": 41.0} | tokens | 126 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 25, "16-20": 15, "21-25": 5, "26-30": 8, "31-40": 4, "41+": 13, "6-10": 34} | sentences | 126 |  |
| `sentence.length.cv` | 1.3257 | ratio | 126 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 2.4231 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 44.0192 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5962 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.3203 | ratio | 52 |  |
| `lexical.token_count` | 2289 | tokens | 2289 |  |
| `lexical.type_count` | 669 | types | 669 |  |
| `lexical.type_token_ratio` | 0.2923 | ratio | 2289 |  |
| `lexical.mattr` | 0.7762 | ratio | 2289 |  |
| `lexical.mtld` | 69.9076 | tokens/factor | 2289 |  |
| `lexical.hapax_ratio` | 0.1699 | ratio | 2289 |  |
| `repetition.repeated_content_word_types` | 191 | types | 1032 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "little"}, {"count": 14, "word": "says"}, {"count": 13, "word": "come"}, {"count": 10, "word": "got"}, {"count": 10, "word": "one"}, {"count": 9, "word": "back"}, {"count": 9, "word": "get"}, {"count": 9, "word": "now"}, {"count": 8, "word": "along"}, {"count": 8, "word": "boat"}, {"count": 8, "word": "like"}, {"count": 8, "word": "old"}, {"count": 8, "word": "say"}, {"count": 8, "word": "see"}, {"count": 7, "word": "around"}, {"count": 7, "word": "just"}, {"count": 7, "word": "know"}, {"count": 7, "word": "right"}, {"count": 7, "word": "time"}, {"count": 6, "word": "go"}] | word-count list | 1032 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 210 | ngram types | 2289 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "a little"}, {"count": 6, "n": 2, "ngram": "the boat"}, {"count": 6, "n": 2, "ngram": "the old"}, {"count": 5, "n": 2, "ngram": "and says"}, {"count": 5, "n": 2, "ngram": "the road"}, {"count": 4, "n": 3, "ngram": "the old gentleman"}, {"count": 4, "n": 2, "ngram": "i got"}, {"count": 4, "n": 2, "ngram": "i says"}, {"count": 4, "n": 2, "ngram": "i see"}, {"count": 4, "n": 2, "ngram": "it warn't"}] | ngram-count list | 2289 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1017 | ratio | 1032 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.7206 | score | 2289 |  |
| `readability.flesch_kincaid_grade` | 7.1722 | grade | 2289 |  |
| `readability.coleman_liau_index` | 5.4855 | grade | 2289 |  |
| `readability.automated_readability_index` | 6.919 | grade | 2289 |  |
| `readability.smog_index` | 8.5032 | grade | 113 |  |
| `syntax.clause_marker_rate` | 10.9218 | markers/100 tokens | 2289 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.3591 | markers/100 tokens | 2289 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0159 | ratio | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4683 | ratio | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.127 | ratio | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1508 | ratio | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1032 | commas/sentence | 126 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.4369 | tokens/100 tokens | 2289 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIII.

Section ID: `s036`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 162 | sentences | 162 |  |
| `sentence.length.mean` | 16.4012 | tokens/sentence | 162 |  |
| `sentence.length.median` | 10 | tokens/sentence | 162 |  |
| `sentence.length.stdev` | 19.6036 | tokens | 162 |  |
| `sentence.length.percentiles` | {"p10": 3.1, "p25": 5.0, "p75": 21.0, "p90": 34.9} | tokens | 162 |  |
| `sentence.length.histogram` | {"0-5": 42, "11-15": 21, "16-20": 11, "21-25": 9, "26-30": 8, "31-40": 13, "41+": 12, "6-10": 46} | sentences | 162 |  |
| `sentence.length.cv` | 1.1953 | ratio | 162 |  |
| `paragraph.count` | 72 | paragraphs | 72 |  |
| `paragraph.sentence_count.mean` | 2.25 | sentences/paragraph | 72 |  |
| `paragraph.word_count.mean` | 36.9028 | tokens/paragraph | 72 |  |
| `paragraph.dialogue_tagged_ratio` | 0.625 | ratio | 72 |  |
| `dialogue.character_ratio` | 0.42 | ratio | 72 |  |
| `lexical.token_count` | 2657 | tokens | 2657 |  |
| `lexical.type_count` | 685 | types | 685 |  |
| `lexical.type_token_ratio` | 0.2578 | ratio | 2657 |  |
| `lexical.mattr` | 0.7687 | ratio | 2657 |  |
| `lexical.mtld` | 64.4893 | tokens/factor | 2657 |  |
| `lexical.hapax_ratio` | 0.1521 | ratio | 2657 |  |
| `repetition.repeated_content_word_types` | 185 | types | 1119 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 33, "word": "says"}, {"count": 19, "word": "come"}, {"count": 18, "word": "like"}, {"count": 18, "word": "tom"}, {"count": 12, "word": "said"}, {"count": 12, "word": "warn't"}, {"count": 12, "word": "well"}, {"count": 11, "word": "know"}, {"count": 11, "word": "let"}, {"count": 11, "word": "see"}, {"count": 11, "word": "told"}, {"count": 9, "word": "back"}, {"count": 9, "word": "ever"}, {"count": 9, "word": "old"}, {"count": 8, "word": "ain't"}, {"count": 8, "word": "nothing"}, {"count": 8, "word": "right"}, {"count": 7, "word": "got"}, {"count": 7, "word": "one"}, {"count": 7, "word": "say"}] | word-count list | 1119 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 226 | ngram types | 2657 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "and says"}, {"count": 8, "n": 2, "ngram": "he says"}, {"count": 7, "n": 2, "ngram": "i says"}, {"count": 5, "n": 2, "ngram": "a stranger"}, {"count": 5, "n": 2, "ngram": "aunt sally"}, {"count": 5, "n": 2, "ngram": "come in"}, {"count": 5, "n": 2, "ngram": "don't know"}, {"count": 5, "n": 2, "ngram": "kind of"}, {"count": 5, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "like it"}] | ngram-count list | 2657 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0912 | ratio | 1119 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.4268 | score | 2657 |  |
| `readability.flesch_kincaid_grade` | 6.5805 | grade | 2657 |  |
| `readability.coleman_liau_index` | 4.7442 | grade | 2657 |  |
| `readability.automated_readability_index` | 5.946 | grade | 2657 |  |
| `readability.smog_index` | 8.0825 | grade | 137 |  |
| `syntax.clause_marker_rate` | 12.1942 | markers/100 tokens | 2657 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.484 | markers/100 tokens | 2657 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0185 | ratio | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3395 | ratio | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1049 | ratio | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0926 | ratio | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.358 | commas/sentence | 162 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1882 | tokens/100 tokens | 2657 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIV.

Section ID: `s037`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 148 | sentences | 148 |  |
| `sentence.length.mean` | 14.6757 | tokens/sentence | 148 |  |
| `sentence.length.median` | 11 | tokens/sentence | 148 |  |
| `sentence.length.stdev` | 13.3159 | tokens | 148 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 19.25, "p90": 31.3} | tokens | 148 |  |
| `sentence.length.histogram` | {"0-5": 39, "11-15": 27, "16-20": 12, "21-25": 9, "26-30": 9, "31-40": 10, "41+": 8, "6-10": 34} | sentences | 148 |  |
| `sentence.length.cv` | 0.9073 | ratio | 148 |  |
| `paragraph.count` | 72 | paragraphs | 72 |  |
| `paragraph.sentence_count.mean` | 2.0556 | sentences/paragraph | 72 |  |
| `paragraph.word_count.mean` | 30.1667 | tokens/paragraph | 72 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6806 | ratio | 72 |  |
| `dialogue.character_ratio` | 0.4064 | ratio | 72 |  |
| `lexical.token_count` | 2172 | tokens | 2172 |  |
| `lexical.type_count` | 598 | types | 598 |  |
| `lexical.type_token_ratio` | 0.2753 | ratio | 2172 |  |
| `lexical.mattr` | 0.7669 | ratio | 2172 |  |
| `lexical.mtld` | 62.688 | tokens/factor | 2172 |  |
| `lexical.hapax_ratio` | 0.1667 | ratio | 2172 |  |
| `repetition.repeated_content_word_types` | 149 | types | 955 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "says"}, {"count": 18, "word": "nigger"}, {"count": 15, "word": "jim"}, {"count": 15, "word": "tom"}, {"count": 13, "word": "see"}, {"count": 12, "word": "said"}, {"count": 12, "word": "way"}, {"count": 11, "word": "got"}, {"count": 11, "word": "well"}, {"count": 11, "word": "went"}, {"count": 9, "word": "just"}, {"count": 9, "word": "nothing"}, {"count": 9, "word": "plan"}, {"count": 9, "word": "time"}, {"count": 9, "word": "us"}, {"count": 8, "word": "going"}, {"count": 8, "word": "knowed"}, {"count": 8, "word": "warn't"}, {"count": 7, "word": "good"}, {"count": 7, "word": "know"}] | word-count list | 955 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 169 | ngram types | 2172 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the nigger"}, {"count": 8, "n": 2, "ngram": "and says"}, {"count": 6, "n": 2, "ngram": "going to"}, {"count": 5, "n": 2, "ngram": "i knowed"}, {"count": 5, "n": 2, "ngram": "i says"}, {"count": 5, "n": 2, "ngram": "sing out"}, {"count": 5, "n": 2, "ngram": "tom says"}, {"count": 4, "n": 2, "ngram": "a dog"}, {"count": 4, "n": 2, "ngram": "got to"}, {"count": 4, "n": 2, "ngram": "he got"}] | ngram-count list | 2172 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1236 | ratio | 955 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 87.6712 | score | 2172 |  |
| `readability.flesch_kincaid_grade` | 5.1816 | grade | 2172 |  |
| `readability.coleman_liau_index` | 4.3809 | grade | 2172 |  |
| `readability.automated_readability_index` | 4.5083 | grade | 2172 |  |
| `readability.smog_index` | 7.6385 | grade | 130 |  |
| `syntax.clause_marker_rate` | 12.2928 | markers/100 tokens | 2172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2818 | markers/100 tokens | 2172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0405 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3986 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1959 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0473 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0608 | commas/sentence | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3223 | tokens/100 tokens | 2172 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXV.

Section ID: `s038`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 176 | sentences | 176 |  |
| `sentence.length.mean` | 15.1761 | tokens/sentence | 176 |  |
| `sentence.length.median` | 11 | tokens/sentence | 176 |  |
| `sentence.length.stdev` | 13.6701 | tokens | 176 |  |
| `sentence.length.percentiles` | {"p10": 3.5, "p25": 6.75, "p75": 18.0, "p90": 30.0} | tokens | 176 |  |
| `sentence.length.histogram` | {"0-5": 33, "11-15": 33, "16-20": 17, "21-25": 11, "26-30": 10, "31-40": 6, "41+": 12, "6-10": 54} | sentences | 176 |  |
| `sentence.length.cv` | 0.9008 | ratio | 176 |  |
| `paragraph.count` | 71 | paragraphs | 71 |  |
| `paragraph.sentence_count.mean` | 2.4789 | sentences/paragraph | 71 |  |
| `paragraph.word_count.mean` | 37.6197 | tokens/paragraph | 71 |  |
| `paragraph.dialogue_tagged_ratio` | 0.8732 | ratio | 71 |  |
| `dialogue.character_ratio` | 0.7824 | ratio | 71 |  |
| `lexical.token_count` | 2671 | tokens | 2671 |  |
| `lexical.type_count` | 646 | types | 646 |  |
| `lexical.type_token_ratio` | 0.2419 | ratio | 2671 |  |
| `lexical.mattr` | 0.7755 | ratio | 2671 |  |
| `lexical.mtld` | 68.0427 | tokens/factor | 2671 |  |
| `lexical.hapax_ratio` | 0.1348 | ratio | 2671 |  |
| `repetition.repeated_content_word_types` | 192 | types | 1133 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "got"}, {"count": 23, "word": "ain't"}, {"count": 19, "word": "says"}, {"count": 15, "word": "get"}, {"count": 14, "word": "jim"}, {"count": 14, "word": "tom"}, {"count": 14, "word": "well"}, {"count": 13, "word": "want"}, {"count": 12, "word": "one"}, {"count": 11, "word": "make"}, {"count": 11, "word": "thing"}, {"count": 11, "word": "way"}, {"count": 10, "word": "ladder"}, {"count": 10, "word": "said"}, {"count": 9, "word": "dig"}, {"count": 9, "word": "ever"}, {"count": 9, "word": "just"}, {"count": 9, "word": "leg"}, {"count": 9, "word": "prisoner"}, {"count": 9, "word": "right"}] | word-count list | 1133 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 294 | ngram types | 2671 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "got to"}, {"count": 11, "n": 2, "ngram": "i says"}, {"count": 7, "n": 2, "ngram": "a prisoner"}, {"count": 7, "n": 2, "ngram": "rope ladder"}, {"count": 6, "n": 3, "ngram": "a rope ladder"}, {"count": 6, "n": 2, "ngram": "a rope"}, {"count": 6, "n": 2, "ngram": "ain't no"}, {"count": 6, "n": 2, "ngram": "it ain't"}, {"count": 6, "n": 2, "ngram": "there ain't"}, {"count": 6, "n": 2, "ngram": "to dig"}] | ngram-count list | 2671 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1147 | ratio | 1133 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.1916 | score | 2671 |  |
| `readability.flesch_kincaid_grade` | 5.3502 | grade | 2671 |  |
| `readability.coleman_liau_index` | 4.7158 | grade | 2671 |  |
| `readability.automated_readability_index` | 4.483 | grade | 2671 |  |
| `readability.smog_index` | 8.4339 | grade | 167 |  |
| `syntax.clause_marker_rate` | 10.2583 | markers/100 tokens | 2671 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7814 | markers/100 tokens | 2671 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0227 | ratio | 176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3693 | ratio | 176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1875 | ratio | 176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0114 | ratio | 176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1534 | commas/sentence | 176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2621 | tokens/100 tokens | 2671 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVI.

Section ID: `s039`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 102 | sentences | 102 |  |
| `sentence.length.mean` | 21.1569 | tokens/sentence | 102 |  |
| `sentence.length.median` | 14 | tokens/sentence | 102 |  |
| `sentence.length.stdev` | 18.6194 | tokens | 102 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 30.75, "p90": 47.8} | tokens | 102 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 10, "16-20": 8, "21-25": 8, "26-30": 7, "31-40": 10, "41+": 16, "6-10": 25} | sentences | 102 |  |
| `sentence.length.cv` | 0.8801 | ratio | 102 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 2.9143 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 61.6571 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5429 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.3692 | ratio | 35 |  |
| `lexical.token_count` | 2158 | tokens | 2158 |  |
| `lexical.type_count` | 599 | types | 599 |  |
| `lexical.type_token_ratio` | 0.2776 | ratio | 2158 |  |
| `lexical.mattr` | 0.7755 | ratio | 2158 |  |
| `lexical.mtld` | 67.3773 | tokens/factor | 2158 |  |
| `lexical.hapax_ratio` | 0.1673 | ratio | 2158 |  |
| `repetition.repeated_content_word_types` | 157 | types | 933 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "tom"}, {"count": 17, "word": "jim"}, {"count": 16, "word": "got"}, {"count": 16, "word": "said"}, {"count": 14, "word": "says"}, {"count": 14, "word": "see"}, {"count": 12, "word": "ain't"}, {"count": 12, "word": "right"}, {"count": 11, "word": "went"}, {"count": 9, "word": "just"}, {"count": 9, "word": "nigger"}, {"count": 8, "word": "better"}, {"count": 8, "word": "done"}, {"count": 8, "word": "get"}, {"count": 8, "word": "know"}, {"count": 8, "word": "way"}, {"count": 7, "word": "come"}, {"count": 7, "word": "ever"}, {"count": 6, "word": "jim's"}, {"count": 6, "word": "let"}] | word-count list | 933 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 183 | ngram types | 2158 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "it ain't"}, {"count": 5, "n": 2, "ngram": "he said"}, {"count": 5, "n": 2, "ngram": "i says"}, {"count": 5, "n": 2, "ngram": "the nigger"}, {"count": 5, "n": 2, "ngram": "told him"}, {"count": 5, "n": 2, "ngram": "we went"}, {"count": 5, "n": 2, "ngram": "went to"}, {"count": 4, "n": 2, "ngram": "ain't no"}, {"count": 4, "n": 2, "ngram": "got to"}, {"count": 4, "n": 2, "ngram": "he never"}] | ngram-count list | 2158 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0965 | ratio | 933 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.4493 | score | 2158 |  |
| `readability.flesch_kincaid_grade` | 7.881 | grade | 2158 |  |
| `readability.coleman_liau_index` | 4.9266 | grade | 2158 |  |
| `readability.automated_readability_index` | 7.6839 | grade | 2158 |  |
| `readability.smog_index` | 8.719 | grade | 94 |  |
| `syntax.clause_marker_rate` | 12.1872 | markers/100 tokens | 2158 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.873 | markers/100 tokens | 2158 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0784 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.402 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0784 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2317 | tokens/100 tokens | 2158 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVII.

Section ID: `s040`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 112 | sentences | 112 |  |
| `sentence.length.mean` | 22.9554 | tokens/sentence | 112 |  |
| `sentence.length.median` | 13.5 | tokens/sentence | 112 |  |
| `sentence.length.stdev` | 26.9611 | tokens | 112 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.0, "p75": 27.5, "p90": 48.7} | tokens | 112 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 21, "16-20": 11, "21-25": 7, "26-30": 4, "31-40": 10, "41+": 16, "6-10": 25} | sentences | 112 |  |
| `sentence.length.cv` | 1.1745 | ratio | 112 |  |
| `paragraph.count` | 50 | paragraphs | 50 |  |
| `paragraph.sentence_count.mean` | 2.24 | sentences/paragraph | 50 |  |
| `paragraph.word_count.mean` | 51.42 | tokens/paragraph | 50 |  |
| `paragraph.dialogue_tagged_ratio` | 0.62 | ratio | 50 |  |
| `dialogue.character_ratio` | 0.3227 | ratio | 50 |  |
| `lexical.token_count` | 2571 | tokens | 2571 |  |
| `lexical.type_count` | 705 | types | 705 |  |
| `lexical.type_token_ratio` | 0.2742 | ratio | 2571 |  |
| `lexical.mattr` | 0.7761 | ratio | 2571 |  |
| `lexical.mtld` | 70.1989 | tokens/factor | 2571 |  |
| `lexical.hapax_ratio` | 0.1649 | ratio | 2571 |  |
| `repetition.repeated_content_word_types` | 187 | types | 1120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "one"}, {"count": 15, "word": "got"}, {"count": 15, "word": "know"}, {"count": 15, "word": "took"}, {"count": 13, "word": "says"}, {"count": 13, "word": "spoon"}, {"count": 12, "word": "well"}, {"count": 10, "word": "come"}, {"count": 9, "word": "gone"}, {"count": 9, "word": "just"}, {"count": 9, "word": "pie"}, {"count": 9, "word": "put"}, {"count": 9, "word": "right"}, {"count": 9, "word": "tom"}, {"count": 9, "word": "went"}, {"count": 8, "word": "ain't"}, {"count": 8, "word": "count"}, {"count": 8, "word": "go"}, {"count": 8, "word": "sally"}, {"count": 8, "word": "see"}] | word-count list | 1120 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 196 | ngram types | 2571 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "i know"}, {"count": 6, "n": 2, "ngram": "i reckon"}, {"count": 6, "n": 2, "ngram": "one of"}, {"count": 6, "n": 2, "ngram": "the spoon"}, {"count": 5, "n": 2, "ngram": "spoon and"}, {"count": 5, "n": 2, "ngram": "the pie"}, {"count": 5, "n": 2, "ngram": "the rats"}, {"count": 4, "n": 3, "ngram": "one of them"}, {"count": 4, "n": 2, "ngram": "a spoon"}, {"count": 4, "n": 2, "ngram": "all right"}] | ngram-count list | 2571 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.075 | ratio | 1120 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.21 | score | 2571 |  |
| `readability.flesch_kincaid_grade` | 9.4222 | grade | 2571 |  |
| `readability.coleman_liau_index` | 5.5696 | grade | 2571 |  |
| `readability.automated_readability_index` | 9.9634 | grade | 2571 |  |
| `readability.smog_index` | 8.8715 | grade | 96 |  |
| `syntax.clause_marker_rate` | 12.9522 | markers/100 tokens | 2571 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2672 | markers/100 tokens | 2571 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0089 | ratio | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.375 | ratio | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0446 | ratio | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0893 | ratio | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.875 | commas/sentence | 112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5056 | tokens/100 tokens | 2571 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXVIII.

Section ID: `s041`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 154 | sentences | 154 |  |
| `sentence.length.mean` | 16.3182 | tokens/sentence | 154 |  |
| `sentence.length.median` | 12 | tokens/sentence | 154 |  |
| `sentence.length.stdev` | 16.754 | tokens | 154 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 19.75, "p90": 31.0} | tokens | 154 |  |
| `sentence.length.histogram` | {"0-5": 25, "11-15": 29, "16-20": 22, "21-25": 10, "26-30": 8, "31-40": 8, "41+": 9, "6-10": 43} | sentences | 154 |  |
| `sentence.length.cv` | 1.0267 | ratio | 154 |  |
| `paragraph.count` | 66 | paragraphs | 66 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 66 |  |
| `paragraph.word_count.mean` | 38.0758 | tokens/paragraph | 66 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7576 | ratio | 66 |  |
| `dialogue.character_ratio` | 0.5973 | ratio | 66 |  |
| `lexical.token_count` | 2513 | tokens | 2513 |  |
| `lexical.type_count` | 700 | types | 700 |  |
| `lexical.type_token_ratio` | 0.2786 | ratio | 2513 |  |
| `lexical.mattr` | 0.7844 | ratio | 2513 |  |
| `lexical.mtld` | 71.5574 | tokens/factor | 2513 |  |
| `lexical.hapax_ratio` | 0.1624 | ratio | 2513 |  |
| `repetition.repeated_content_word_types` | 198 | types | 1205 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 31, "word": "got"}, {"count": 31, "word": "tom"}, {"count": 23, "word": "jim"}, {"count": 15, "word": "mars"}, {"count": 15, "word": "says"}, {"count": 13, "word": "said"}, {"count": 12, "word": "en"}, {"count": 12, "word": "get"}, {"count": 12, "word": "one"}, {"count": 10, "word": "de"}, {"count": 10, "word": "ever"}, {"count": 10, "word": "want"}, {"count": 9, "word": "doan"}, {"count": 9, "word": "work"}, {"count": 8, "word": "ain't"}, {"count": 8, "word": "coat"}, {"count": 8, "word": "see"}, {"count": 8, "word": "well"}, {"count": 7, "word": "arms"}, {"count": 7, "word": "done"}] | word-count list | 1205 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 280 | ngram types | 2513 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "got to"}, {"count": 15, "n": 2, "ngram": "mars tom"}, {"count": 7, "n": 3, "ngram": "coat of arms"}, {"count": 7, "n": 2, "ngram": "coat of"}, {"count": 7, "n": 2, "ngram": "i doan"}, {"count": 7, "n": 2, "ngram": "of arms"}, {"count": 6, "n": 3, "ngram": "got to have"}, {"count": 6, "n": 2, "ngram": "he says"}, {"count": 6, "n": 2, "ngram": "tom i"}, {"count": 6, "n": 2, "ngram": "we got"}] | ngram-count list | 2513 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1037 | ratio | 1205 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.9917 | score | 2509 |  |
| `readability.flesch_kincaid_grade` | 5.6547 | grade | 2509 |  |
| `readability.coleman_liau_index` | 4.5847 | grade | 2509 |  |
| `readability.automated_readability_index` | 5.075 | grade | 2509 |  |
| `readability.smog_index` | 8.0181 | grade | 142 |  |
| `syntax.clause_marker_rate` | 8.8739 | markers/100 tokens | 2513 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.8305 | markers/100 tokens | 2513 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.026 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4286 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0974 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0325 | ratio | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4156 | commas/sentence | 154 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2786 | tokens/100 tokens | 2513 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XXXIX.

Section ID: `s042`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 101 | sentences | 101 |  |
| `sentence.length.mean` | 20.9109 | tokens/sentence | 101 |  |
| `sentence.length.median` | 14 | tokens/sentence | 101 |  |
| `sentence.length.stdev` | 20.3563 | tokens | 101 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 8.0, "p75": 26.0, "p90": 45.0} | tokens | 101 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 17, "16-20": 5, "21-25": 10, "26-30": 5, "31-40": 9, "41+": 13, "6-10": 27} | sentences | 101 |  |
| `sentence.length.cv` | 0.9735 | ratio | 101 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 3.6071 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 75.4286 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6429 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.2437 | ratio | 28 |  |
| `lexical.token_count` | 2112 | tokens | 2112 |  |
| `lexical.type_count` | 599 | types | 599 |  |
| `lexical.type_token_ratio` | 0.2836 | ratio | 2112 |  |
| `lexical.mattr` | 0.788 | ratio | 2112 |  |
| `lexical.mtld` | 73.9829 | tokens/factor | 2112 |  |
| `lexical.hapax_ratio` | 0.1723 | ratio | 2112 |  |
| `repetition.repeated_content_word_types` | 148 | types | 899 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "got"}, {"count": 16, "word": "said"}, {"count": 13, "word": "one"}, {"count": 11, "word": "see"}, {"count": 11, "word": "tom"}, {"count": 11, "word": "way"}, {"count": 10, "word": "warn't"}, {"count": 9, "word": "back"}, {"count": 9, "word": "time"}, {"count": 8, "word": "nothing"}, {"count": 8, "word": "snakes"}, {"count": 7, "word": "done"}, {"count": 7, "word": "door"}, {"count": 7, "word": "jim"}, {"count": 7, "word": "like"}, {"count": 7, "word": "never"}, {"count": 7, "word": "right"}, {"count": 7, "word": "us"}, {"count": 6, "word": "another"}, {"count": 6, "word": "aunt"}] | word-count list | 899 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 156 | ngram types | 2112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "he said"}, {"count": 6, "n": 2, "ngram": "going to"}, {"count": 6, "n": 2, "ngram": "we got"}, {"count": 5, "n": 2, "ngram": "aunt sally"}, {"count": 5, "n": 2, "ngram": "never see"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "the back"}, {"count": 5, "n": 2, "ngram": "the rats"}, {"count": 5, "n": 2, "ngram": "there warn't"}, {"count": 4, "n": 3, "ngram": "never see a"}] | ngram-count list | 2112 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0723 | ratio | 899 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.8488 | score | 2112 |  |
| `readability.flesch_kincaid_grade` | 7.7549 | grade | 2112 |  |
| `readability.coleman_liau_index` | 5.8008 | grade | 2112 |  |
| `readability.automated_readability_index` | 7.7484 | grade | 2112 |  |
| `readability.smog_index` | 9.4506 | grade | 98 |  |
| `syntax.clause_marker_rate` | 12.9261 | markers/100 tokens | 2112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4564 | markers/100 tokens | 2112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0297 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4653 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0693 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0396 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3663 | commas/sentence | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5682 | tokens/100 tokens | 2112 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: UNKNOWN FRIEND

Section ID: `s043`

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

### Section: CHAPTER XL.

Section ID: `s044`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 98 | sentences | 98 |  |
| `sentence.length.mean` | 23.5306 | tokens/sentence | 98 |  |
| `sentence.length.median` | 13 | tokens/sentence | 98 |  |
| `sentence.length.stdev` | 31.6164 | tokens | 98 |  |
| `sentence.length.percentiles` | {"p10": 3.7, "p25": 7.0, "p75": 26.0, "p90": 53.3} | tokens | 98 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 18, "16-20": 9, "21-25": 4, "26-30": 7, "31-40": 7, "41+": 13, "6-10": 22} | sentences | 98 |  |
| `sentence.length.cv` | 1.3436 | ratio | 98 |  |
| `paragraph.count` | 50 | paragraphs | 50 |  |
| `paragraph.sentence_count.mean` | 1.96 | sentences/paragraph | 50 |  |
| `paragraph.word_count.mean` | 46.12 | tokens/paragraph | 50 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6 | ratio | 50 |  |
| `dialogue.character_ratio` | 0.3617 | ratio | 50 |  |
| `lexical.token_count` | 2306 | tokens | 2306 |  |
| `lexical.type_count` | 641 | types | 641 |  |
| `lexical.type_token_ratio` | 0.278 | ratio | 2306 |  |
| `lexical.mattr` | 0.7686 | ratio | 2306 |  |
| `lexical.mtld` | 63.4991 | tokens/factor | 2306 |  |
| `lexical.hapax_ratio` | 0.1657 | ratio | 2306 |  |
| `repetition.repeated_content_word_types` | 171 | types | 975 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "says"}, {"count": 13, "word": "us"}, {"count": 12, "word": "come"}, {"count": 12, "word": "jim"}, {"count": 11, "word": "get"}, {"count": 11, "word": "now"}, {"count": 11, "word": "right"}, {"count": 10, "word": "got"}, {"count": 9, "word": "tom"}, {"count": 8, "word": "just"}, {"count": 8, "word": "see"}, {"count": 8, "word": "till"}, {"count": 7, "word": "around"}, {"count": 7, "word": "done"}, {"count": 7, "word": "go"}, {"count": 7, "word": "one"}, {"count": 7, "word": "say"}, {"count": 6, "word": "en"}, {"count": 6, "word": "heard"}, {"count": 6, "word": "let"}] | word-count list | 975 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 168 | ngram types | 2306 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "all right"}, {"count": 5, "n": 2, "ngram": "and jim"}, {"count": 5, "n": 2, "ngram": "he says"}, {"count": 5, "n": 2, "ngram": "i says"}, {"count": 5, "n": 2, "ngram": "now and"}, {"count": 5, "n": 2, "ngram": "the door"}, {"count": 5, "n": 2, "ngram": "they come"}, {"count": 4, "n": 3, "ngram": "me and jim"}, {"count": 4, "n": 3, "ngram": "the door and"}, {"count": 4, "n": 2, "ngram": "and got"}] | ngram-count list | 2306 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0728 | ratio | 975 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.3655 | score | 2306 |  |
| `readability.flesch_kincaid_grade` | 9.4547 | grade | 2306 |  |
| `readability.coleman_liau_index` | 5.0967 | grade | 2306 |  |
| `readability.automated_readability_index` | 10.2128 | grade | 2306 |  |
| `readability.smog_index` | 8.1365 | grade | 82 |  |
| `syntax.clause_marker_rate` | 14.1804 | markers/100 tokens | 2306 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0356 | markers/100 tokens | 2306 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0306 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1327 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2041 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0408 | commas/sentence | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3036 | tokens/100 tokens | 2306 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLI.

Section ID: `s045`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 22.6525 | tokens/sentence | 118 |  |
| `sentence.length.median` | 14 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 26.9744 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 27.0, "p90": 45.3} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 21, "11-15": 19, "16-20": 12, "21-25": 9, "26-30": 12, "31-40": 7, "41+": 15, "6-10": 23} | sentences | 118 |  |
| `sentence.length.cv` | 1.1908 | ratio | 118 |  |
| `paragraph.count` | 48 | paragraphs | 48 |  |
| `paragraph.sentence_count.mean` | 2.4583 | sentences/paragraph | 48 |  |
| `paragraph.word_count.mean` | 55.6875 | tokens/paragraph | 48 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6875 | ratio | 48 |  |
| `dialogue.character_ratio` | 0.5283 | ratio | 48 |  |
| `lexical.token_count` | 2673 | tokens | 2673 |  |
| `lexical.type_count` | 681 | types | 681 |  |
| `lexical.type_token_ratio` | 0.2548 | ratio | 2673 |  |
| `lexical.mattr` | 0.7697 | ratio | 2673 |  |
| `lexical.mtld` | 64.6081 | tokens/factor | 2673 |  |
| `lexical.hapax_ratio` | 0.141 | ratio | 2673 |  |
| `repetition.repeated_content_word_types` | 206 | types | 1219 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 28, "word": "says"}, {"count": 26, "word": "s'i"}, {"count": 17, "word": "n"}, {"count": 14, "word": "got"}, {"count": 14, "word": "right"}, {"count": 14, "word": "time"}, {"count": 13, "word": "come"}, {"count": 13, "word": "look"}, {"count": 13, "word": "said"}, {"count": 12, "word": "sid"}, {"count": 11, "word": "done"}, {"count": 11, "word": "get"}, {"count": 11, "word": "go"}, {"count": 11, "word": "sister"}, {"count": 11, "word": "went"}, {"count": 10, "word": "see"}, {"count": 9, "word": "o"}, {"count": 9, "word": "us"}, {"count": 9, "word": "well"}, {"count": 8, "word": "old"}] | word-count list | 1219 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 237 | ngram types | 2673 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "i says"}, {"count": 9, "n": 2, "ngram": "look at"}, {"count": 8, "n": 2, "ngram": "he says"}, {"count": 7, "n": 2, "ngram": "it s'i"}, {"count": 6, "n": 2, "ngram": "the time"}, {"count": 5, "n": 3, "ngram": "all the time"}, {"count": 4, "n": 3, "ngram": "i says to"}, {"count": 4, "n": 3, "ngram": "i was a-sayin"}, {"count": 4, "n": 3, "ngram": "was all right"}, {"count": 4, "n": 2, "ngram": "all right"}] | ngram-count list | 2673 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1313 | ratio | 1219 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.1061 | score | 2673 |  |
| `readability.flesch_kincaid_grade` | 9.2121 | grade | 2673 |  |
| `readability.coleman_liau_index` | 4.6989 | grade | 2673 |  |
| `readability.automated_readability_index` | 9.3682 | grade | 2673 |  |
| `readability.smog_index` | 8.2323 | grade | 99 |  |
| `syntax.clause_marker_rate` | 13.3558 | markers/100 tokens | 2673 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2922 | markers/100 tokens | 2673 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0339 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4068 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1441 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1356 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2034 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2245 | tokens/100 tokens | 2673 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XLII.

Section ID: `s046`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 145 | sentences | 145 |  |
| `sentence.length.mean` | 21.6276 | tokens/sentence | 145 |  |
| `sentence.length.median` | 12 | tokens/sentence | 145 |  |
| `sentence.length.stdev` | 26.7298 | tokens | 145 |  |
| `sentence.length.percentiles` | {"p10": 3.4, "p25": 7.0, "p75": 26.0, "p90": 46.6} | tokens | 145 |  |
| `sentence.length.histogram` | {"0-5": 28, "11-15": 18, "16-20": 13, "21-25": 13, "26-30": 10, "31-40": 7, "41+": 20, "6-10": 36} | sentences | 145 |  |
| `sentence.length.cv` | 1.2359 | ratio | 145 |  |
| `paragraph.count` | 72 | paragraphs | 72 |  |
| `paragraph.sentence_count.mean` | 2.0139 | sentences/paragraph | 72 |  |
| `paragraph.word_count.mean` | 43.5556 | tokens/paragraph | 72 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 72 |  |
| `dialogue.character_ratio` | 0.5019 | ratio | 72 |  |
| `lexical.token_count` | 3136 | tokens | 3136 |  |
| `lexical.type_count` | 737 | types | 737 |  |
| `lexical.type_token_ratio` | 0.235 | ratio | 3136 |  |
| `lexical.mattr` | 0.7749 | ratio | 3136 |  |
| `lexical.mtld` | 67.2916 | tokens/factor | 3136 |  |
| `lexical.hapax_ratio` | 0.1333 | ratio | 3136 |  |
| `repetition.repeated_content_word_types` | 215 | types | 1329 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 26, "word": "tom"}, {"count": 25, "word": "says"}, {"count": 19, "word": "aunt"}, {"count": 18, "word": "nigger"}, {"count": 15, "word": "come"}, {"count": 15, "word": "got"}, {"count": 14, "word": "right"}, {"count": 14, "word": "well"}, {"count": 13, "word": "never"}, {"count": 13, "word": "sally"}, {"count": 12, "word": "jim"}, {"count": 12, "word": "just"}, {"count": 12, "word": "said"}, {"count": 12, "word": "see"}, {"count": 12, "word": "set"}, {"count": 11, "word": "free"}, {"count": 11, "word": "good"}, {"count": 10, "word": "done"}, {"count": 10, "word": "get"}, {"count": 10, "word": "one"}] | word-count list | 1329 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 305 | ngram types | 3136 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "aunt sally"}, {"count": 9, "n": 2, "ngram": "and says"}, {"count": 7, "n": 2, "ngram": "i see"}, {"count": 6, "n": 2, "ngram": "a little"}, {"count": 6, "n": 2, "ngram": "aunt polly"}, {"count": 6, "n": 2, "ngram": "done it"}, {"count": 6, "n": 2, "ngram": "i got"}, {"count": 5, "n": 2, "ngram": "all right"}, {"count": 5, "n": 2, "ngram": "and said"}, {"count": 5, "n": 2, "ngram": "i never"}] | ngram-count list | 3136 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.082 | ratio | 1329 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.8868 | score | 3136 |  |
| `readability.flesch_kincaid_grade` | 8.6282 | grade | 3136 |  |
| `readability.coleman_liau_index` | 5.0177 | grade | 3136 |  |
| `readability.automated_readability_index` | 8.7344 | grade | 3136 |  |
| `readability.smog_index` | 8.3649 | grade | 125 |  |
| `syntax.clause_marker_rate` | 14.1263 | markers/100 tokens | 3136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5395 | markers/100 tokens | 3136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0414 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3724 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1379 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1931 | ratio | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0138 | commas/sentence | 145 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6696 | tokens/100 tokens | 3136 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THE LAST

Section ID: `s047`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 24 | sentences | 24 |  |
| `sentence.length.mean` | 27.4583 | tokens/sentence | 24 |  |
| `sentence.length.median` | 15.5 | tokens/sentence | 24 |  |
| `sentence.length.stdev` | 28.0713 | tokens | 24 |  |
| `sentence.length.percentiles` | {"p10": 2.6, "p25": 5.75, "p75": 38.0, "p90": 63.9} | tokens | 24 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 2, "16-20": 1, "21-25": 1, "26-30": 0, "31-40": 4, "41+": 6, "6-10": 4} | sentences | 24 |  |
| `sentence.length.cv` | 1.0223 | ratio | 24 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 1.7143 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 47.0714 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4286 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.2735 | ratio | 14 |  |
| `lexical.token_count` | 659 | tokens | 659 |  |
| `lexical.type_count` | 270 | types | 270 |  |
| `lexical.type_token_ratio` | 0.4097 | ratio | 659 |  |
| `lexical.mattr` | 0.7584 | ratio | 659 |  |
| `lexical.mtld` | 68.2406 | tokens/factor | 659 |  |
| `lexical.hapax_ratio` | 0.2549 | ratio | 659 |  |
| `repetition.repeated_content_word_types` | 53 | types | 303 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "en"}, {"count": 7, "word": "says"}, {"count": 6, "word": "got"}, {"count": 6, "word": "jim"}, {"count": 6, "word": "time"}, {"count": 5, "word": "ain't"}, {"count": 5, "word": "back"}, {"count": 5, "word": "tom"}, {"count": 4, "word": "dah"}, {"count": 4, "word": "huck"}, {"count": 4, "word": "now"}, {"count": 4, "word": "tell"}, {"count": 4, "word": "well"}, {"count": 3, "word": "aunt"}, {"count": 3, "word": "come"}, {"count": 3, "word": "de"}, {"count": 3, "word": "free"}, {"count": 3, "word": "get"}, {"count": 3, "word": "good"}, {"count": 3, "word": "rich"}] | word-count list | 303 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 659 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "i tell you"}, {"count": 3, "n": 2, "ngram": "en i"}, {"count": 3, "n": 2, "ngram": "i tell"}, {"count": 3, "n": 2, "ngram": "tell you"}, {"count": 3, "n": 2, "ngram": "time and"}, {"count": 2, "n": 3, "ngram": "back no mo"}, {"count": 2, "n": 3, "ngram": "be rich agin"}, {"count": 2, "n": 3, "ngram": "i reckon i"}, {"count": 2, "n": 3, "ngram": "i tole you"}, {"count": 2, "n": 3, "ngram": "now and got"}] | ngram-count list | 659 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1188 | ratio | 303 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.0748 | score | 659 |  |
| `readability.flesch_kincaid_grade` | 11.5315 | grade | 659 |  |
| `readability.coleman_liau_index` | 4.3769 | grade | 659 |  |
| `readability.automated_readability_index` | 11.9267 | grade | 659 |  |
| `readability.smog_index` | 8.8418 | grade | 20 | SMOG is unreliable with fewer than 30 sentences (found 20) |
| `syntax.clause_marker_rate` | 12.5948 | markers/100 tokens | 659 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5797 | markers/100 tokens | 659 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0833 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6667 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0833 | ratio | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6667 | commas/sentence | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.607 | tokens/100 tokens | 659 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
