# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `236a8bbc3edddd2062979f7ae3c62d3c35d44dd1494567dcc6bd136341421946`
- Configuration hash: `3a4b1724ee68ac64025b8477ba1f8c8602d40b3d8232f727fe4e6b9c17ebd04e`
- Timestamp (UTC): `2026-12-17T20:31:04Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Irene Iddesleigh

- Document ID: `doc-8e8135e30a09`
- Author: Amanda McKittrick Ros
- Source: `irene-iddesleigh.txt`
- Sections: 20
- Paragraphs: 519
- Tokens: 33935

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1102 | sentences | 1102 |  |
| `sentence.length.mean` | 30.794 | tokens/sentence | 1102 |  |
| `sentence.length.median` | 27 | tokens/sentence | 1102 |  |
| `sentence.length.stdev` | 22.8521 | tokens | 1102 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 16.0, "p75": 43.0, "p90": 59.0} | tokens | 1102 |  |
| `sentence.length.histogram` | {"0-5": 131, "11-15": 83, "16-20": 119, "21-25": 130, "26-30": 100, "31-40": 179, "41+": 307, "6-10": 53} | sentences | 1102 |  |
| `sentence.length.cv` | 0.7421 | ratio | 1102 |  |
| `paragraph.count` | 519 | paragraphs | 519 |  |
| `paragraph.sentence_count.mean` | 2.1233 | sentences/paragraph | 519 |  |
| `paragraph.word_count.mean` | 65.3854 | tokens/paragraph | 519 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2119 | ratio | 519 |  |
| `dialogue.character_ratio` | 0.0672 | ratio | 519 |  |
| `lexical.token_count` | 33935 | tokens | 33935 |  |
| `lexical.type_count` | 5441 | types | 5441 |  |
| `lexical.type_token_ratio` | 0.1603 | ratio | 33935 |  |
| `lexical.mattr` | 0.8353 | ratio | 33935 |  |
| `lexical.mtld` | 128.4809 | tokens/factor | 33935 |  |
| `lexical.hapax_ratio` | 0.0785 | ratio | 33935 |  |
| `repetition.repeated_content_word_types` | 2660 | types | 17601 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 158, "word": "sir"}, {"count": 140, "word": "john"}, {"count": 135, "word": "dunfern"}, {"count": 127, "word": "lady"}, {"count": 93, "word": "now"}, {"count": 91, "word": "never"}, {"count": 82, "word": "dilworth"}, {"count": 77, "word": "time"}, {"count": 72, "word": "one"}, {"count": 64, "word": "oscar"}, {"count": 63, "word": "irene"}, {"count": 60, "word": "great"}, {"count": 56, "word": "ever"}, {"count": 54, "word": "whose"}, {"count": 52, "word": "room"}, {"count": 51, "word": "day"}, {"count": 51, "word": "within"}, {"count": 50, "word": "must"}, {"count": 50, "word": "rachel"}, {"count": 49, "word": "wife"}] | word-count list | 17601 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4486 | ngram types | 33935 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 140, "n": 2, "ngram": "sir john"}, {"count": 65, "n": 2, "ngram": "lady dunfern"}, {"count": 40, "n": 2, "ngram": "lady dilworth"}, {"count": 31, "n": 2, "ngram": "dunfern mansion"}, {"count": 30, "n": 2, "ngram": "dilworth castle"}, {"count": 30, "n": 2, "ngram": "oscar otwell"}, {"count": 26, "n": 2, "ngram": "for ever"}, {"count": 26, "n": 2, "ngram": "the door"}, {"count": 25, "n": 3, "ngram": "sir john dunfern"}, {"count": 25, "n": 2, "ngram": "john dunfern"}] | ngram-count list | 33935 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0223 | ratio | 17601 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.6843 | score | 33902 |  |
| `readability.flesch_kincaid_grade` | 15.359 | grade | 33902 |  |
| `readability.coleman_liau_index` | 10.7559 | grade | 33902 |  |
| `readability.automated_readability_index` | 17.0501 | grade | 33902 |  |
| `readability.smog_index` | 15.0602 | grade | 1028 |  |
| `syntax.clause_marker_rate` | 9.3561 | markers/100 tokens | 33935 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4438 | markers/100 tokens | 33935 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2514 | ratio | 1102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3022 | ratio | 1102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.059 | ratio | 1102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0998 | ratio | 1102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3058 | commas/sentence | 1102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2867 | tokens/100 tokens | 33935 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 2.3469 | tokens/sentence | 49 |  |
| `sentence.length.median` | 2 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 3.3415 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 2.0, "p90": 3.0} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 46, "11-15": 2, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 49 |  |
| `sentence.length.cv` | 1.4238 | ratio | 49 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 1.5312 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 3.5938 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 32 |  |
| `dialogue.character_ratio` | 0 | ratio | 32 |  |
| `lexical.token_count` | 115 | tokens | 115 |  |
| `lexical.type_count` | 86 | types | 86 |  |
| `lexical.type_token_ratio` | 0.7478 | ratio | 115 |  |
| `lexical.mattr` | 0.773 | ratio | 115 |  |
| `lexical.mtld` | 84.8774 | tokens/factor | 115 |  |
| `lexical.hapax_ratio` | 0.687 | ratio | 115 |  |
| `repetition.repeated_content_word_types` | 3 | types | 77 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "chapter"}, {"count": 2, "word": "iddesleigh"}, {"count": 2, "word": "irene"}] | word-count list | 77 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 115 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "irene iddesleigh"}] | ngram-count list | 115 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.2597 | ratio | 77 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.1917 | score | 94 |  |
| `readability.flesch_kincaid_grade` | 4.86 | grade | 94 |  |
| `readability.coleman_liau_index` | 6.4868 | grade | 94 |  |
| `readability.automated_readability_index` | 3.9572 | grade | 94 |  |
| `readability.smog_index` | 7.0713 | grade | 21 | SMOG is unreliable with fewer than 30 sentences (found 21) |
| `syntax.clause_marker_rate` | 3.4783 | markers/100 tokens | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0204 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.551 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.0612 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER I.

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 16 | sentences | 16 |  |
| `sentence.length.mean` | 33.875 | tokens/sentence | 16 |  |
| `sentence.length.median` | 25.5 | tokens/sentence | 16 |  |
| `sentence.length.stdev` | 25.0796 | tokens | 16 |  |
| `sentence.length.percentiles` | {"p10": 7.5, "p25": 18.75, "p75": 42.5, "p90": 70.0} | tokens | 16 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 2, "21-25": 3, "26-30": 1, "31-40": 3, "41+": 4, "6-10": 0} | sentences | 16 |  |
| `sentence.length.cv` | 0.7404 | ratio | 16 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 1.7778 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 60.2222 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.0066 | ratio | 9 |  |
| `lexical.token_count` | 542 | tokens | 542 |  |
| `lexical.type_count` | 316 | types | 316 |  |
| `lexical.type_token_ratio` | 0.583 | ratio | 542 |  |
| `lexical.mattr` | 0.8383 | ratio | 542 |  |
| `lexical.mtld` | 147.1118 | tokens/factor | 542 |  |
| `lexical.hapax_ratio` | 0.4631 | ratio | 542 |  |
| `repetition.repeated_content_word_types` | 27 | types | 297 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "dunfern"}, {"count": 6, "word": "within"}, {"count": 5, "word": "mansion"}, {"count": 3, "word": "since"}, {"count": 3, "word": "walls"}, {"count": 2, "word": "allow"}, {"count": 2, "word": "always"}, {"count": 2, "word": "beautiful"}, {"count": 2, "word": "conceive"}, {"count": 2, "word": "dilworth"}, {"count": 2, "word": "ever"}, {"count": 2, "word": "every"}, {"count": 2, "word": "eye"}, {"count": 2, "word": "finest"}, {"count": 2, "word": "gaze"}, {"count": 2, "word": "irene"}, {"count": 2, "word": "magnificent"}, {"count": 2, "word": "may"}, {"count": 2, "word": "owner"}, {"count": 2, "word": "present"}] | word-count list | 297 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 18 | ngram types | 542 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "within the"}, {"count": 2, "n": 3, "ngram": "eye of the"}, {"count": 2, "n": 3, "ngram": "present owner is"}, {"count": 2, "n": 3, "ngram": "rarely if ever"}, {"count": 2, "n": 3, "ngram": "the present owner"}, {"count": 2, "n": 2, "ngram": "conceive or"}, {"count": 2, "n": 2, "ngram": "dunfern mansion"}, {"count": 2, "n": 2, "ngram": "eye of"}, {"count": 2, "n": 2, "ngram": "if ever"}, {"count": 2, "n": 2, "ngram": "of dunfern"}] | ngram-count list | 542 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0236 | ratio | 297 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.8417 | score | 541 |  |
| `readability.flesch_kincaid_grade` | 16.6601 | grade | 541 |  |
| `readability.coleman_liau_index` | 12.1485 | grade | 541 |  |
| `readability.automated_readability_index` | 18.5648 | grade | 541 |  |
| `readability.smog_index` | 15.7425 | grade | 16 | SMOG is unreliable with fewer than 30 sentences (found 16) |
| `syntax.clause_marker_rate` | 7.7491 | markers/100 tokens | 542 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.321 | markers/100 tokens | 542 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3125 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8125 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.125 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.0625 | commas/sentence | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.583 | tokens/100 tokens | 542 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 31 | sentences | 31 |  |
| `sentence.length.mean` | 41.2903 | tokens/sentence | 31 |  |
| `sentence.length.median` | 38 | tokens/sentence | 31 |  |
| `sentence.length.stdev` | 17.4156 | tokens | 31 |  |
| `sentence.length.percentiles` | {"p10": 24.0, "p25": 31.0, "p75": 48.5, "p90": 59.0} | tokens | 31 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 0, "21-25": 3, "26-30": 2, "31-40": 10, "41+": 14, "6-10": 0} | sentences | 31 |  |
| `sentence.length.cv` | 0.4218 | ratio | 31 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 1.8235 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 75.2941 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.0043 | ratio | 17 |  |
| `lexical.token_count` | 1280 | tokens | 1280 |  |
| `lexical.type_count` | 614 | types | 614 |  |
| `lexical.type_token_ratio` | 0.4797 | ratio | 1280 |  |
| `lexical.mattr` | 0.8385 | ratio | 1280 |  |
| `lexical.mtld` | 139.3558 | tokens/factor | 1280 |  |
| `lexical.hapax_ratio` | 0.3617 | ratio | 1280 |  |
| `repetition.repeated_content_word_types` | 92 | types | 690 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "john"}, {"count": 12, "word": "sir"}, {"count": 8, "word": "dilworth"}, {"count": 7, "word": "dunfern"}, {"count": 5, "word": "castle"}, {"count": 5, "word": "evening"}, {"count": 5, "word": "lord"}, {"count": 4, "word": "beauty"}, {"count": 4, "word": "irene"}, {"count": 4, "word": "lady"}, {"count": 4, "word": "mansion"}, {"count": 3, "word": "apartment"}, {"count": 3, "word": "began"}, {"count": 3, "word": "bright"}, {"count": 3, "word": "great"}, {"count": 3, "word": "guests"}, {"count": 3, "word": "honour"}, {"count": 3, "word": "huge"}, {"count": 3, "word": "invitation"}, {"count": 3, "word": "never"}] | word-count list | 690 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 58 | ngram types | 1280 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "sir john"}, {"count": 4, "n": 2, "ngram": "dunfern mansion"}, {"count": 4, "n": 2, "ngram": "lady dilworth"}, {"count": 3, "n": 2, "ngram": "began to"}, {"count": 3, "n": 2, "ngram": "dilworth castle"}, {"count": 3, "n": 2, "ngram": "within the"}, {"count": 2, "n": 3, "ngram": "a lengthened period"}, {"count": 2, "n": 3, "ngram": "and around canterbury"}, {"count": 2, "n": 3, "ngram": "and lady dilworth"}, {"count": 2, "n": 3, "ngram": "as to render"}] | ngram-count list | 1280 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0159 | ratio | 690 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 31.3499 | score | 1280 |  |
| `readability.flesch_kincaid_grade` | 19.1443 | grade | 1280 |  |
| `readability.coleman_liau_index` | 11.8312 | grade | 1280 |  |
| `readability.automated_readability_index` | 21.9225 | grade | 1280 |  |
| `readability.smog_index` | 17.1974 | grade | 31 |  |
| `syntax.clause_marker_rate` | 8.75 | markers/100 tokens | 1280 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9844 | markers/100 tokens | 1280 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2581 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7097 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0645 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.129 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.875 | tokens/100 tokens | 1280 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 21 | sentences | 21 |  |
| `sentence.length.mean` | 44.4762 | tokens/sentence | 21 |  |
| `sentence.length.median` | 38 | tokens/sentence | 21 |  |
| `sentence.length.stdev` | 20.5116 | tokens | 21 |  |
| `sentence.length.percentiles` | {"p10": 18.0, "p25": 30.0, "p75": 60.0, "p90": 70.0} | tokens | 21 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 3, "21-25": 1, "26-30": 3, "31-40": 4, "41+": 10, "6-10": 0} | sentences | 21 |  |
| `sentence.length.cv` | 0.4612 | ratio | 21 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 2.625 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 116.75 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0 | ratio | 8 |  |
| `lexical.token_count` | 934 | tokens | 934 |  |
| `lexical.type_count` | 492 | types | 492 |  |
| `lexical.type_token_ratio` | 0.5268 | ratio | 934 |  |
| `lexical.mattr` | 0.8536 | ratio | 934 |  |
| `lexical.mtld` | 160.5298 | tokens/factor | 934 |  |
| `lexical.hapax_ratio` | 0.4176 | ratio | 934 |  |
| `repetition.repeated_content_word_types` | 51 | types | 500 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "john"}, {"count": 6, "word": "sir"}, {"count": 5, "word": "dilworth"}, {"count": 5, "word": "irene"}, {"count": 5, "word": "thought"}, {"count": 4, "word": "lady"}, {"count": 3, "word": "affection"}, {"count": 3, "word": "another"}, {"count": 3, "word": "dunfern"}, {"count": 3, "word": "ever"}, {"count": 3, "word": "felt"}, {"count": 3, "word": "formerly"}, {"count": 3, "word": "future"}, {"count": 3, "word": "happy"}, {"count": 3, "word": "home"}, {"count": 3, "word": "lonely"}, {"count": 3, "word": "part"}, {"count": 3, "word": "time"}, {"count": 3, "word": "whose"}, {"count": 2, "word": "along"}] | word-count list | 500 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 23 | ngram types | 934 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "sir john"}, {"count": 4, "n": 2, "ngram": "lady dilworth"}, {"count": 3, "n": 2, "ngram": "for ever"}, {"count": 2, "n": 3, "ngram": "of the dull"}, {"count": 2, "n": 3, "ngram": "the dull past"}, {"count": 2, "n": 3, "ngram": "them for ever"}, {"count": 2, "n": 2, "ngram": "and heal"}, {"count": 2, "n": 2, "ngram": "bring his"}, {"count": 2, "n": 2, "ngram": "dull past"}, {"count": 2, "n": 2, "ngram": "entered the"}] | ngram-count list | 934 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.006 | ratio | 500 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 29.357 | score | 934 |  |
| `readability.flesch_kincaid_grade` | 20.2137 | grade | 934 |  |
| `readability.coleman_liau_index` | 11.6439 | grade | 934 |  |
| `readability.automated_readability_index` | 23.3243 | grade | 934 |  |
| `readability.smog_index` | 17.3974 | grade | 21 | SMOG is unreliable with fewer than 30 sentences (found 21) |
| `syntax.clause_marker_rate` | 9.1006 | markers/100 tokens | 934 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8544 | markers/100 tokens | 934 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1429 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8095 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1429 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4286 | commas/sentence | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.5332 | tokens/100 tokens | 934 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 29 | sentences | 29 |  |
| `sentence.length.mean` | 39.069 | tokens/sentence | 29 |  |
| `sentence.length.median` | 38 | tokens/sentence | 29 |  |
| `sentence.length.stdev` | 15.6842 | tokens | 29 |  |
| `sentence.length.percentiles` | {"p10": 19.6, "p25": 32.0, "p75": 48.0, "p90": 56.8} | tokens | 29 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 2, "21-25": 2, "26-30": 1, "31-40": 9, "41+": 13, "6-10": 1} | sentences | 29 |  |
| `sentence.length.cv` | 0.4014 | ratio | 29 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 1.7059 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 66.6471 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1176 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.0484 | ratio | 17 |  |
| `lexical.token_count` | 1133 | tokens | 1133 |  |
| `lexical.type_count` | 574 | types | 574 |  |
| `lexical.type_token_ratio` | 0.5066 | ratio | 1133 |  |
| `lexical.mattr` | 0.8332 | ratio | 1133 |  |
| `lexical.mtld` | 129.4383 | tokens/factor | 1133 |  |
| `lexical.hapax_ratio` | 0.3919 | ratio | 1133 |  |
| `repetition.repeated_content_word_types` | 75 | types | 609 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "sir"}, {"count": 8, "word": "john"}, {"count": 7, "word": "irene"}, {"count": 6, "word": "dilworth"}, {"count": 5, "word": "many"}, {"count": 4, "word": "castle"}, {"count": 3, "word": "announcement"}, {"count": 3, "word": "breast"}, {"count": 3, "word": "dunfern"}, {"count": 3, "word": "failed"}, {"count": 3, "word": "jealousy"}, {"count": 3, "word": "notice"}, {"count": 3, "word": "now"}, {"count": 3, "word": "one"}, {"count": 3, "word": "seemed"}, {"count": 3, "word": "share"}, {"count": 3, "word": "visits"}, {"count": 3, "word": "whilst"}, {"count": 3, "word": "whose"}, {"count": 3, "word": "years"}] | word-count list | 609 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 39 | ngram types | 1133 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "sir john"}, {"count": 4, "n": 2, "ngram": "dilworth castle"}, {"count": 3, "n": 2, "ngram": "breast of"}, {"count": 3, "n": 2, "ngram": "failed to"}, {"count": 3, "n": 2, "ngram": "of jealousy"}, {"count": 2, "n": 3, "ngram": "and lady dilworth"}, {"count": 2, "n": 3, "ngram": "at dilworth castle"}, {"count": 2, "n": 3, "ngram": "failed to notice"}, {"count": 2, "n": 3, "ngram": "lord and lady"}, {"count": 2, "n": 3, "ngram": "on the eve"}] | ngram-count list | 1133 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0131 | ratio | 609 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 30.9862 | score | 1133 |  |
| `readability.flesch_kincaid_grade` | 18.9898 | grade | 1133 |  |
| `readability.coleman_liau_index` | 11.9966 | grade | 1133 |  |
| `readability.automated_readability_index` | 21.6537 | grade | 1133 |  |
| `readability.smog_index` | 17.288 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 9.0909 | markers/100 tokens | 1133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3248 | markers/100 tokens | 1133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2069 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7931 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0345 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.069 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3793 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7652 | tokens/100 tokens | 1133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 38 | sentences | 38 |  |
| `sentence.length.mean` | 39.8421 | tokens/sentence | 38 |  |
| `sentence.length.median` | 36 | tokens/sentence | 38 |  |
| `sentence.length.stdev` | 21.2622 | tokens | 38 |  |
| `sentence.length.percentiles` | {"p10": 18.7, "p25": 21.25, "p75": 51.5, "p90": 68.9} | tokens | 38 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 6, "21-25": 6, "26-30": 1, "31-40": 6, "41+": 17, "6-10": 0} | sentences | 38 |  |
| `sentence.length.cv` | 0.5337 | ratio | 38 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 2.7143 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 108.1429 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3571 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.2051 | ratio | 14 |  |
| `lexical.token_count` | 1514 | tokens | 1514 |  |
| `lexical.type_count` | 695 | types | 695 |  |
| `lexical.type_token_ratio` | 0.459 | ratio | 1514 |  |
| `lexical.mattr` | 0.8502 | ratio | 1514 |  |
| `lexical.mtld` | 134.4546 | tokens/factor | 1514 |  |
| `lexical.hapax_ratio` | 0.3461 | ratio | 1514 |  |
| `repetition.repeated_content_word_types` | 101 | types | 768 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "john"}, {"count": 9, "word": "sir"}, {"count": 7, "word": "irene"}, {"count": 6, "word": "now"}, {"count": 5, "word": "never"}, {"count": 5, "word": "place"}, {"count": 5, "word": "time"}, {"count": 4, "word": "every"}, {"count": 4, "word": "last"}, {"count": 4, "word": "little"}, {"count": 4, "word": "may"}, {"count": 4, "word": "one"}, {"count": 4, "word": "words"}, {"count": 3, "word": "answer"}, {"count": 3, "word": "assure"}, {"count": 3, "word": "began"}, {"count": 3, "word": "ever"}, {"count": 3, "word": "future"}, {"count": 3, "word": "honour"}, {"count": 3, "word": "hope"}] | word-count list | 768 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 47 | ngram types | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "sir john"}, {"count": 3, "n": 3, "ngram": "i assure you"}, {"count": 3, "n": 2, "ngram": "an honour"}, {"count": 3, "n": 2, "ngram": "assure you"}, {"count": 3, "n": 2, "ngram": "i assure"}, {"count": 3, "n": 2, "ngram": "last night"}, {"count": 2, "n": 3, "ngram": "a hope which"}, {"count": 2, "n": 3, "ngram": "assure you your"}, {"count": 2, "n": 3, "ngram": "at the castle"}, {"count": 2, "n": 3, "ngram": "moving towards the"}] | ngram-count list | 1514 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0182 | ratio | 768 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 32.6468 | score | 1514 |  |
| `readability.flesch_kincaid_grade` | 18.8712 | grade | 1514 |  |
| `readability.coleman_liau_index` | 10.8105 | grade | 1514 |  |
| `readability.automated_readability_index` | 20.9244 | grade | 1514 |  |
| `readability.smog_index` | 17.1539 | grade | 37 |  |
| `syntax.clause_marker_rate` | 9.9736 | markers/100 tokens | 1514 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9538 | markers/100 tokens | 1514 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3421 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5526 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1053 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.0263 | commas/sentence | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.8309 | tokens/100 tokens | 1514 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 45 | sentences | 45 |  |
| `sentence.length.mean` | 37.7111 | tokens/sentence | 45 |  |
| `sentence.length.median` | 34 | tokens/sentence | 45 |  |
| `sentence.length.stdev` | 24.92 | tokens | 45 |  |
| `sentence.length.percentiles` | {"p10": 11.8, "p25": 21.0, "p75": 44.0, "p90": 74.2} | tokens | 45 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 4, "16-20": 4, "21-25": 5, "26-30": 2, "31-40": 9, "41+": 18, "6-10": 1} | sentences | 45 |  |
| `sentence.length.cv` | 0.6608 | ratio | 45 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 2.3684 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 89.3158 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2105 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.0808 | ratio | 19 |  |
| `lexical.token_count` | 1697 | tokens | 1697 |  |
| `lexical.type_count` | 756 | types | 756 |  |
| `lexical.type_token_ratio` | 0.4455 | ratio | 1697 |  |
| `lexical.mattr` | 0.8274 | ratio | 1697 |  |
| `lexical.mtld` | 123.2435 | tokens/factor | 1697 |  |
| `lexical.hapax_ratio` | 0.3371 | ratio | 1697 |  |
| `repetition.repeated_content_word_types` | 109 | types | 898 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "dilworth"}, {"count": 17, "word": "irene"}, {"count": 16, "word": "lady"}, {"count": 7, "word": "never"}, {"count": 7, "word": "sir"}, {"count": 7, "word": "time"}, {"count": 6, "word": "castle"}, {"count": 6, "word": "day"}, {"count": 6, "word": "john"}, {"count": 6, "word": "present"}, {"count": 6, "word": "seven"}, {"count": 6, "word": "shall"}, {"count": 5, "word": "days"}, {"count": 5, "word": "great"}, {"count": 4, "word": "ever"}, {"count": 4, "word": "every"}, {"count": 4, "word": "first"}, {"count": 4, "word": "last"}, {"count": 4, "word": "lord"}, {"count": 3, "word": "another"}] | word-count list | 898 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 70 | ngram types | 1697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "lady dilworth"}, {"count": 6, "n": 2, "ngram": "sir john"}, {"count": 5, "n": 2, "ngram": "and lady"}, {"count": 5, "n": 2, "ngram": "dilworth castle"}, {"count": 5, "n": 2, "ngram": "seven days"}, {"count": 4, "n": 3, "ngram": "and lady dilworth"}, {"count": 4, "n": 3, "ngram": "lord and lady"}, {"count": 4, "n": 2, "ngram": "lord and"}, {"count": 3, "n": 3, "ngram": "seven days and"}, {"count": 3, "n": 2, "ngram": "days and"}] | ngram-count list | 1697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0412 | ratio | 898 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 36.4486 | score | 1697 |  |
| `readability.flesch_kincaid_grade` | 17.544 | grade | 1697 |  |
| `readability.coleman_liau_index` | 11.5053 | grade | 1697 |  |
| `readability.automated_readability_index` | 19.9264 | grade | 1697 |  |
| `readability.smog_index` | 15.9598 | grade | 45 |  |
| `syntax.clause_marker_rate` | 9.8998 | markers/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6553 | markers/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2889 | ratio | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7556 | ratio | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1111 | ratio | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2444 | ratio | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6444 | commas/sentence | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.416 | tokens/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 56 | sentences | 56 |  |
| `sentence.length.mean` | 35.0536 | tokens/sentence | 56 |  |
| `sentence.length.median` | 33 | tokens/sentence | 56 |  |
| `sentence.length.stdev` | 18.8759 | tokens | 56 |  |
| `sentence.length.percentiles` | {"p10": 12.5, "p25": 21.75, "p75": 44.25, "p90": 61.0} | tokens | 56 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 6, "21-25": 6, "26-30": 6, "31-40": 10, "41+": 21, "6-10": 4} | sentences | 56 |  |
| `sentence.length.cv` | 0.5385 | ratio | 56 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 2.1538 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 75.5 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1538 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.04 | ratio | 26 |  |
| `lexical.token_count` | 1963 | tokens | 1963 |  |
| `lexical.type_count` | 868 | types | 868 |  |
| `lexical.type_token_ratio` | 0.4422 | ratio | 1963 |  |
| `lexical.mattr` | 0.8386 | ratio | 1963 |  |
| `lexical.mtld` | 133.7451 | tokens/factor | 1963 |  |
| `lexical.hapax_ratio` | 0.3357 | ratio | 1963 |  |
| `repetition.repeated_content_word_types` | 135 | types | 1039 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "dilworth"}, {"count": 16, "word": "lady"}, {"count": 13, "word": "sir"}, {"count": 10, "word": "john"}, {"count": 10, "word": "now"}, {"count": 8, "word": "dunfern"}, {"count": 8, "word": "lord"}, {"count": 6, "word": "castle"}, {"count": 5, "word": "may"}, {"count": 5, "word": "numerous"}, {"count": 5, "word": "often"}, {"count": 5, "word": "one"}, {"count": 5, "word": "time"}, {"count": 4, "word": "around"}, {"count": 4, "word": "day"}, {"count": 4, "word": "estate"}, {"count": 4, "word": "future"}, {"count": 4, "word": "great"}, {"count": 4, "word": "husband"}, {"count": 4, "word": "many"}] | word-count list | 1039 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 71 | ngram types | 1963 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "sir john"}, {"count": 9, "n": 2, "ngram": "lady dilworth"}, {"count": 7, "n": 2, "ngram": "and lady"}, {"count": 7, "n": 2, "ngram": "lady dunfern"}, {"count": 5, "n": 3, "ngram": "and lady dilworth"}, {"count": 5, "n": 3, "ngram": "lord and lady"}, {"count": 5, "n": 2, "ngram": "lord and"}, {"count": 5, "n": 2, "ngram": "so often"}, {"count": 3, "n": 3, "ngram": "sir john and"}, {"count": 3, "n": 3, "ngram": "who so often"}] | ngram-count list | 1963 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0173 | ratio | 1039 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.8607 | score | 1963 |  |
| `readability.flesch_kincaid_grade` | 16.5473 | grade | 1963 |  |
| `readability.coleman_liau_index` | 11.4406 | grade | 1963 |  |
| `readability.automated_readability_index` | 18.5935 | grade | 1963 |  |
| `readability.smog_index` | 15.5093 | grade | 56 |  |
| `syntax.clause_marker_rate` | 10.647 | markers/100 tokens | 1963 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2792 | markers/100 tokens | 1963 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3214 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6786 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.125 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4286 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3943 | tokens/100 tokens | 1963 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VIII.

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 83 | sentences | 83 |  |
| `sentence.length.mean` | 29.5422 | tokens/sentence | 83 |  |
| `sentence.length.median` | 26 | tokens/sentence | 83 |  |
| `sentence.length.stdev` | 19.6759 | tokens | 83 |  |
| `sentence.length.percentiles` | {"p10": 8.2, "p25": 16.0, "p75": 42.0, "p90": 49.6} | tokens | 83 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 9, "16-20": 7, "21-25": 13, "26-30": 12, "31-40": 7, "41+": 23, "6-10": 6} | sentences | 83 |  |
| `sentence.length.cv` | 0.666 | ratio | 83 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 2.3714 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 70.0571 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5143 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.0454 | ratio | 35 |  |
| `lexical.token_count` | 2452 | tokens | 2452 |  |
| `lexical.type_count` | 939 | types | 939 |  |
| `lexical.type_token_ratio` | 0.383 | ratio | 2452 |  |
| `lexical.mattr` | 0.8447 | ratio | 2452 |  |
| `lexical.mtld` | 125.6069 | tokens/factor | 2452 |  |
| `lexical.hapax_ratio` | 0.2684 | ratio | 2452 |  |
| `repetition.repeated_content_word_types` | 189 | types | 1203 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "dunfern"}, {"count": 13, "word": "lady"}, {"count": 13, "word": "now"}, {"count": 12, "word": "sir"}, {"count": 9, "word": "john"}, {"count": 9, "word": "never"}, {"count": 8, "word": "husband"}, {"count": 8, "word": "may"}, {"count": 7, "word": "fully"}, {"count": 7, "word": "great"}, {"count": 7, "word": "months"}, {"count": 7, "word": "within"}, {"count": 6, "word": "matters"}, {"count": 6, "word": "often"}, {"count": 6, "word": "since"}, {"count": 5, "word": "aware"}, {"count": 5, "word": "might"}, {"count": 5, "word": "much"}, {"count": 5, "word": "still"}, {"count": 5, "word": "well"}] | word-count list | 1203 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 100 | ngram types | 2452 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "lady dunfern"}, {"count": 9, "n": 2, "ngram": "sir john"}, {"count": 5, "n": 2, "ngram": "her husband"}, {"count": 4, "n": 2, "ngram": "it may"}, {"count": 3, "n": 3, "ngram": "it may be"}, {"count": 3, "n": 3, "ngram": "sir john and"}, {"count": 3, "n": 3, "ngram": "the hand of"}, {"count": 3, "n": 2, "ngram": "cloud of"}, {"count": 3, "n": 2, "ngram": "could never"}, {"count": 3, "n": 2, "ngram": "dunfern mansion"}] | ngram-count list | 2452 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0158 | ratio | 1203 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.2724 | score | 2452 |  |
| `readability.flesch_kincaid_grade` | 14.0944 | grade | 2452 |  |
| `readability.coleman_liau_index` | 10.1593 | grade | 2452 |  |
| `readability.automated_readability_index` | 15.1081 | grade | 2452 |  |
| `readability.smog_index` | 14.5372 | grade | 82 |  |
| `syntax.clause_marker_rate` | 10.8891 | markers/100 tokens | 2452 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.1794 | markers/100 tokens | 2452 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3012 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6145 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1566 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1325 | ratio | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2289 | commas/sentence | 83 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.7732 | tokens/100 tokens | 2452 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IX.

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 46 | sentences | 46 |  |
| `sentence.length.mean` | 26.6522 | tokens/sentence | 46 |  |
| `sentence.length.median` | 23.5 | tokens/sentence | 46 |  |
| `sentence.length.stdev` | 20.0306 | tokens | 46 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 14.25, "p75": 36.0, "p90": 48.0} | tokens | 46 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 3, "16-20": 6, "21-25": 7, "26-30": 2, "31-40": 9, "41+": 9, "6-10": 1} | sentences | 46 |  |
| `sentence.length.cv` | 0.7516 | ratio | 46 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 53.3043 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4348 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.1495 | ratio | 23 |  |
| `lexical.token_count` | 1226 | tokens | 1226 |  |
| `lexical.type_count` | 561 | types | 561 |  |
| `lexical.type_token_ratio` | 0.4576 | ratio | 1226 |  |
| `lexical.mattr` | 0.8463 | ratio | 1226 |  |
| `lexical.mtld` | 129.1289 | tokens/factor | 1226 |  |
| `lexical.hapax_ratio` | 0.3263 | ratio | 1226 |  |
| `repetition.repeated_content_word_types` | 89 | types | 604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "ever"}, {"count": 6, "word": "remarks"}, {"count": 5, "word": "husband"}, {"count": 5, "word": "lady"}, {"count": 5, "word": "sir"}, {"count": 5, "word": "time"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "john"}, {"count": 4, "word": "never"}, {"count": 4, "word": "now"}, {"count": 4, "word": "oscar"}, {"count": 4, "word": "wife's"}, {"count": 3, "word": "beloved"}, {"count": 3, "word": "day"}, {"count": 3, "word": "dilworth"}, {"count": 3, "word": "instant"}, {"count": 3, "word": "irene"}, {"count": 3, "word": "partly"}, {"count": 3, "word": "period"}, {"count": 3, "word": "sat"}] | word-count list | 604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 33 | ngram types | 1226 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "his wife's"}, {"count": 4, "n": 2, "ngram": "sir john"}, {"count": 3, "n": 2, "ngram": "an instant"}, {"count": 3, "n": 2, "ngram": "for ever"}, {"count": 3, "n": 2, "ngram": "her husband"}, {"count": 3, "n": 2, "ngram": "his wife"}, {"count": 2, "n": 3, "ngram": "by his wife"}, {"count": 2, "n": 3, "ngram": "course of her"}, {"count": 2, "n": 3, "ngram": "her husband she"}, {"count": 2, "n": 3, "ngram": "in an instant"}] | ngram-count list | 1226 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0083 | ratio | 604 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.1689 | score | 1226 |  |
| `readability.flesch_kincaid_grade` | 14.1088 | grade | 1226 |  |
| `readability.coleman_liau_index` | 10.1114 | grade | 1226 |  |
| `readability.automated_readability_index` | 15.0697 | grade | 1226 |  |
| `readability.smog_index` | 14.1648 | grade | 41 |  |
| `syntax.clause_marker_rate` | 10.2773 | markers/100 tokens | 1226 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7308 | markers/100 tokens | 1226 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2609 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6304 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2609 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9565 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2838 | tokens/100 tokens | 1226 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER X.

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 89 | sentences | 89 |  |
| `sentence.length.mean` | 27.4944 | tokens/sentence | 89 |  |
| `sentence.length.median` | 24 | tokens/sentence | 89 |  |
| `sentence.length.stdev` | 15.7844 | tokens | 89 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 18.0, "p75": 35.0, "p90": 50.2} | tokens | 89 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 13, "16-20": 13, "21-25": 16, "26-30": 8, "31-40": 12, "41+": 19, "6-10": 1} | sentences | 89 |  |
| `sentence.length.cv` | 0.5741 | ratio | 89 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 2.2821 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 62.7436 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2564 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.1779 | ratio | 39 |  |
| `lexical.token_count` | 2447 | tokens | 2447 |  |
| `lexical.type_count` | 968 | types | 968 |  |
| `lexical.type_token_ratio` | 0.3956 | ratio | 2447 |  |
| `lexical.mattr` | 0.8395 | ratio | 2447 |  |
| `lexical.mtld` | 127.0094 | tokens/factor | 2447 |  |
| `lexical.hapax_ratio` | 0.282 | ratio | 2447 |  |
| `repetition.repeated_content_word_types` | 194 | types | 1245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "sir"}, {"count": 15, "word": "john"}, {"count": 9, "word": "now"}, {"count": 9, "word": "one"}, {"count": 9, "word": "rachel"}, {"count": 8, "word": "great"}, {"count": 8, "word": "lady"}, {"count": 8, "word": "wife"}, {"count": 7, "word": "dunfern"}, {"count": 7, "word": "room"}, {"count": 7, "word": "within"}, {"count": 6, "word": "felt"}, {"count": 6, "word": "hand"}, {"count": 6, "word": "husband"}, {"count": 6, "word": "lay"}, {"count": 6, "word": "never"}, {"count": 5, "word": "day"}, {"count": 5, "word": "first"}, {"count": 5, "word": "long"}, {"count": 5, "word": "thought"}] | word-count list | 1245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 98 | ngram types | 2447 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "sir john"}, {"count": 6, "n": 2, "ngram": "lady dunfern"}, {"count": 5, "n": 2, "ngram": "his wife's"}, {"count": 4, "n": 2, "ngram": "the room"}, {"count": 3, "n": 3, "ngram": "so far as"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "far as"}, {"count": 3, "n": 2, "ngram": "her husband"}, {"count": 3, "n": 2, "ngram": "not alone"}, {"count": 3, "n": 2, "ngram": "recovery he"}] | ngram-count list | 2447 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0273 | ratio | 1245 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.3481 | score | 2447 |  |
| `readability.flesch_kincaid_grade` | 13.0053 | grade | 2447 |  |
| `readability.coleman_liau_index` | 10.296 | grade | 2447 |  |
| `readability.automated_readability_index` | 14.2295 | grade | 2447 |  |
| `readability.smog_index` | 14.0908 | grade | 88 |  |
| `syntax.clause_marker_rate` | 9.6445 | markers/100 tokens | 2447 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7814 | markers/100 tokens | 2447 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2809 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5506 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1124 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1124 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0674 | commas/sentence | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7981 | tokens/100 tokens | 2447 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XI.

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 72 | sentences | 72 |  |
| `sentence.length.mean` | 25.75 | tokens/sentence | 72 |  |
| `sentence.length.median` | 22 | tokens/sentence | 72 |  |
| `sentence.length.stdev` | 16.9654 | tokens | 72 |  |
| `sentence.length.percentiles` | {"p10": 5.1, "p25": 13.0, "p75": 37.0, "p90": 47.8} | tokens | 72 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 8, "16-20": 12, "21-25": 4, "26-30": 6, "31-40": 14, "41+": 13, "6-10": 7} | sentences | 72 |  |
| `sentence.length.cv` | 0.6589 | ratio | 72 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 3.1304 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 80.6087 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3043 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.006 | ratio | 23 |  |
| `lexical.token_count` | 1854 | tokens | 1854 |  |
| `lexical.type_count` | 738 | types | 738 |  |
| `lexical.type_token_ratio` | 0.3981 | ratio | 1854 |  |
| `lexical.mattr` | 0.8214 | ratio | 1854 |  |
| `lexical.mtld` | 108.1352 | tokens/factor | 1854 |  |
| `lexical.hapax_ratio` | 0.2821 | ratio | 1854 |  |
| `repetition.repeated_content_word_types` | 147 | types | 932 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "marjory"}, {"count": 11, "word": "lady"}, {"count": 10, "word": "dunfern"}, {"count": 8, "word": "maid"}, {"count": 7, "word": "hour"}, {"count": 7, "word": "means"}, {"count": 7, "word": "window"}, {"count": 6, "word": "felt"}, {"count": 6, "word": "might"}, {"count": 6, "word": "must"}, {"count": 6, "word": "note"}, {"count": 6, "word": "one"}, {"count": 6, "word": "time"}, {"count": 5, "word": "confidence"}, {"count": 5, "word": "object"}, {"count": 5, "word": "since"}, {"count": 4, "word": "believe"}, {"count": 4, "word": "day"}, {"count": 4, "word": "every"}, {"count": 4, "word": "first"}] | word-count list | 932 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 90 | ngram types | 1854 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "lady dunfern"}, {"count": 5, "n": 2, "ngram": "object of"}, {"count": 5, "n": 2, "ngram": "the window"}, {"count": 4, "n": 3, "ngram": "the same hour"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "same hour"}, {"count": 3, "n": 3, "ngram": "the object of"}, {"count": 3, "n": 2, "ngram": "her hand"}, {"count": 3, "n": 2, "ngram": "her husband"}, {"count": 3, "n": 2, "ngram": "her ladyship"}] | ngram-count list | 1854 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0182 | ratio | 932 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.4665 | score | 1853 |  |
| `readability.flesch_kincaid_grade` | 13.2304 | grade | 1853 |  |
| `readability.coleman_liau_index` | 10.6766 | grade | 1853 |  |
| `readability.automated_readability_index` | 14.4639 | grade | 1853 |  |
| `readability.smog_index` | 14.7449 | grade | 67 |  |
| `syntax.clause_marker_rate` | 8.5761 | markers/100 tokens | 1854 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8296 | markers/100 tokens | 1854 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1667 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5556 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0556 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9861 | commas/sentence | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.8587 | tokens/100 tokens | 1854 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XII.

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 80 | sentences | 80 |  |
| `sentence.length.mean` | 33.85 | tokens/sentence | 80 |  |
| `sentence.length.median` | 32.5 | tokens/sentence | 80 |  |
| `sentence.length.stdev` | 19.9944 | tokens | 80 |  |
| `sentence.length.percentiles` | {"p10": 12.6, "p25": 17.0, "p75": 45.0, "p90": 61.1} | tokens | 80 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 5, "16-20": 12, "21-25": 6, "26-30": 7, "31-40": 15, "41+": 27, "6-10": 2} | sentences | 80 |  |
| `sentence.length.cv` | 0.5907 | ratio | 80 |  |
| `paragraph.count` | 40 | paragraphs | 40 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 40 |  |
| `paragraph.word_count.mean` | 67.7 | tokens/paragraph | 40 |  |
| `paragraph.dialogue_tagged_ratio` | 0.15 | ratio | 40 |  |
| `dialogue.character_ratio` | 0.0032 | ratio | 40 |  |
| `lexical.token_count` | 2708 | tokens | 2708 |  |
| `lexical.type_count` | 1043 | types | 1043 |  |
| `lexical.type_token_ratio` | 0.3852 | ratio | 2708 |  |
| `lexical.mattr` | 0.8403 | ratio | 2708 |  |
| `lexical.mtld` | 133.6354 | tokens/factor | 2708 |  |
| `lexical.hapax_ratio` | 0.2707 | ratio | 2708 |  |
| `repetition.repeated_content_word_types` | 226 | types | 1431 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "lady"}, {"count": 17, "word": "dunfern"}, {"count": 16, "word": "marjory"}, {"count": 14, "word": "door"}, {"count": 13, "word": "oscar"}, {"count": 13, "word": "rachel"}, {"count": 12, "word": "room"}, {"count": 11, "word": "time"}, {"count": 10, "word": "marjory's"}, {"count": 8, "word": "fully"}, {"count": 7, "word": "great"}, {"count": 7, "word": "many"}, {"count": 7, "word": "might"}, {"count": 7, "word": "never"}, {"count": 7, "word": "soon"}, {"count": 6, "word": "hour"}, {"count": 6, "word": "key"}, {"count": 6, "word": "night"}, {"count": 6, "word": "steps"}, {"count": 6, "word": "within"}] | word-count list | 1431 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 123 | ngram types | 2708 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "lady dunfern"}, {"count": 7, "n": 2, "ngram": "the door"}, {"count": 5, "n": 2, "ngram": "the key"}, {"count": 4, "n": 2, "ngram": "along the"}, {"count": 4, "n": 2, "ngram": "her mistress"}, {"count": 4, "n": 2, "ngram": "lady dunfern's"}, {"count": 4, "n": 2, "ngram": "might be"}, {"count": 4, "n": 2, "ngram": "so soon"}, {"count": 3, "n": 3, "ngram": "her own room"}, {"count": 3, "n": 3, "ngram": "who so soon"}] | ngram-count list | 2708 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0182 | ratio | 1431 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.145 | score | 2708 |  |
| `readability.flesch_kincaid_grade` | 16.5118 | grade | 2708 |  |
| `readability.coleman_liau_index` | 11.0887 | grade | 2708 |  |
| `readability.automated_readability_index` | 18.5896 | grade | 2708 |  |
| `readability.smog_index` | 15.6657 | grade | 76 |  |
| `syntax.clause_marker_rate` | 8.7888 | markers/100 tokens | 2708 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5052 | markers/100 tokens | 2708 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2875 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6375 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.05 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4125 | commas/sentence | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.2496 | tokens/100 tokens | 2708 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIII.

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 89 | sentences | 89 |  |
| `sentence.length.mean` | 21.9213 | tokens/sentence | 89 |  |
| `sentence.length.median` | 20 | tokens/sentence | 89 |  |
| `sentence.length.stdev` | 15.2088 | tokens | 89 |  |
| `sentence.length.percentiles` | {"p10": 4.8, "p25": 11.0, "p75": 29.0, "p90": 45.4} | tokens | 89 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 16, "16-20": 7, "21-25": 15, "26-30": 8, "31-40": 10, "41+": 11, "6-10": 12} | sentences | 89 |  |
| `sentence.length.cv` | 0.6938 | ratio | 89 |  |
| `paragraph.count` | 29 | paragraphs | 29 |  |
| `paragraph.sentence_count.mean` | 3.069 | sentences/paragraph | 29 |  |
| `paragraph.word_count.mean` | 67.2759 | tokens/paragraph | 29 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2759 | ratio | 29 |  |
| `dialogue.character_ratio` | 0.104 | ratio | 29 |  |
| `lexical.token_count` | 1951 | tokens | 1951 |  |
| `lexical.type_count` | 771 | types | 771 |  |
| `lexical.type_token_ratio` | 0.3952 | ratio | 1951 |  |
| `lexical.mattr` | 0.8298 | ratio | 1951 |  |
| `lexical.mtld` | 103.8882 | tokens/factor | 1951 |  |
| `lexical.hapax_ratio` | 0.2742 | ratio | 1951 |  |
| `repetition.repeated_content_word_types` | 153 | types | 983 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "sir"}, {"count": 16, "word": "john"}, {"count": 16, "word": "rachel"}, {"count": 12, "word": "room"}, {"count": 8, "word": "door"}, {"count": 8, "word": "dunfern"}, {"count": 8, "word": "lady"}, {"count": 7, "word": "never"}, {"count": 6, "word": "one"}, {"count": 5, "word": "footman"}, {"count": 5, "word": "marjory's"}, {"count": 4, "word": "bed"}, {"count": 4, "word": "drawer"}, {"count": 4, "word": "escape"}, {"count": 4, "word": "found"}, {"count": 4, "word": "hour"}, {"count": 4, "word": "key"}, {"count": 4, "word": "longer"}, {"count": 4, "word": "master"}, {"count": 4, "word": "might"}] | word-count list | 983 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 80 | ngram types | 1951 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "sir john"}, {"count": 6, "n": 2, "ngram": "lady dunfern"}, {"count": 4, "n": 2, "ngram": "oscar otwell"}, {"count": 4, "n": 2, "ngram": "the door"}, {"count": 4, "n": 2, "ngram": "the key"}, {"count": 3, "n": 2, "ngram": "door and"}, {"count": 3, "n": 2, "ngram": "her room"}, {"count": 3, "n": 2, "ngram": "marjory mason"}, {"count": 3, "n": 2, "ngram": "the footman"}, {"count": 3, "n": 2, "ngram": "the previous"}] | ngram-count list | 1951 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0346 | ratio | 983 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.1513 | score | 1951 |  |
| `readability.flesch_kincaid_grade` | 11.1986 | grade | 1951 |  |
| `readability.coleman_liau_index` | 9.4204 | grade | 1951 |  |
| `readability.automated_readability_index` | 11.665 | grade | 1951 |  |
| `readability.smog_index` | 12.6759 | grade | 82 |  |
| `syntax.clause_marker_rate` | 8.3034 | markers/100 tokens | 1951 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8954 | markers/100 tokens | 1951 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1798 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6404 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0787 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1236 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.809 | commas/sentence | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9477 | tokens/100 tokens | 1951 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIV.

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 60 | sentences | 60 |  |
| `sentence.length.mean` | 36.95 | tokens/sentence | 60 |  |
| `sentence.length.median` | 29.5 | tokens/sentence | 60 |  |
| `sentence.length.stdev` | 24.3833 | tokens | 60 |  |
| `sentence.length.percentiles` | {"p10": 16.9, "p25": 22.75, "p75": 44.0, "p90": 66.1} | tokens | 60 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 9, "21-25": 8, "26-30": 11, "31-40": 9, "41+": 19, "6-10": 3} | sentences | 60 |  |
| `sentence.length.cv` | 0.6599 | ratio | 60 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 2.3077 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 85.2692 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0385 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.0165 | ratio | 26 |  |
| `lexical.token_count` | 2217 | tokens | 2217 |  |
| `lexical.type_count` | 898 | types | 898 |  |
| `lexical.type_token_ratio` | 0.4051 | ratio | 2217 |  |
| `lexical.mattr` | 0.8228 | ratio | 2217 |  |
| `lexical.mtld` | 110.891 | tokens/factor | 2217 |  |
| `lexical.hapax_ratio` | 0.2927 | ratio | 2217 |  |
| `repetition.repeated_content_word_types` | 174 | types | 1132 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "oscar"}, {"count": 12, "word": "dunfern"}, {"count": 11, "word": "lady"}, {"count": 9, "word": "now"}, {"count": 7, "word": "audley"}, {"count": 7, "word": "free"}, {"count": 7, "word": "hall"}, {"count": 6, "word": "home"}, {"count": 6, "word": "never"}, {"count": 5, "word": "face"}, {"count": 5, "word": "iddesleigh"}, {"count": 5, "word": "last"}, {"count": 5, "word": "major"}, {"count": 5, "word": "must"}, {"count": 5, "word": "one"}, {"count": 5, "word": "otwell"}, {"count": 5, "word": "thought"}, {"count": 5, "word": "whose"}, {"count": 4, "word": "conduct"}, {"count": 4, "word": "height"}] | word-count list | 1132 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 98 | ngram types | 2217 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "lady dunfern"}, {"count": 7, "n": 2, "ngram": "audley hall"}, {"count": 5, "n": 2, "ngram": "at last"}, {"count": 5, "n": 2, "ngram": "free from"}, {"count": 5, "n": 2, "ngram": "oscar otwell"}, {"count": 4, "n": 3, "ngram": "free from the"}, {"count": 4, "n": 2, "ngram": "major iddesleigh"}, {"count": 3, "n": 3, "ngram": "of audley hall"}, {"count": 3, "n": 2, "ngram": "door of"}, {"count": 3, "n": 2, "ngram": "her marriage"}] | ngram-count list | 2217 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0186 | ratio | 1132 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.0379 | score | 2217 |  |
| `readability.flesch_kincaid_grade` | 16.7148 | grade | 2217 |  |
| `readability.coleman_liau_index` | 10.5551 | grade | 2217 |  |
| `readability.automated_readability_index` | 18.7977 | grade | 2217 |  |
| `readability.smog_index` | 15.3594 | grade | 60 |  |
| `syntax.clause_marker_rate` | 9.8782 | markers/100 tokens | 2217 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9166 | markers/100 tokens | 2217 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2833 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0667 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0333 | ratio | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3167 | commas/sentence | 60 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8945 | tokens/100 tokens | 2217 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XV.

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 57 | sentences | 57 |  |
| `sentence.length.mean` | 39.2281 | tokens/sentence | 57 |  |
| `sentence.length.median` | 37 | tokens/sentence | 57 |  |
| `sentence.length.stdev` | 18.5813 | tokens | 57 |  |
| `sentence.length.percentiles` | {"p10": 20.6, "p25": 28.0, "p75": 48.0, "p90": 62.4} | tokens | 57 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 3, "21-25": 8, "26-30": 5, "31-40": 16, "41+": 22, "6-10": 1} | sentences | 57 |  |
| `sentence.length.cv` | 0.4737 | ratio | 57 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 2.375 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 93.1667 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0 | ratio | 24 |  |
| `lexical.token_count` | 2236 | tokens | 2236 |  |
| `lexical.type_count` | 913 | types | 913 |  |
| `lexical.type_token_ratio` | 0.4083 | ratio | 2236 |  |
| `lexical.mattr` | 0.8449 | ratio | 2236 |  |
| `lexical.mtld` | 133.9271 | tokens/factor | 2236 |  |
| `lexical.hapax_ratio` | 0.3001 | ratio | 2236 |  |
| `repetition.repeated_content_word_types` | 173 | types | 1169 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "john"}, {"count": 20, "word": "sir"}, {"count": 9, "word": "dunfern"}, {"count": 9, "word": "son"}, {"count": 8, "word": "now"}, {"count": 8, "word": "whose"}, {"count": 7, "word": "much"}, {"count": 6, "word": "day"}, {"count": 6, "word": "hugh"}, {"count": 6, "word": "time"}, {"count": 5, "word": "face"}, {"count": 5, "word": "father"}, {"count": 5, "word": "last"}, {"count": 5, "word": "many"}, {"count": 5, "word": "never"}, {"count": 5, "word": "one"}, {"count": 5, "word": "professor"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "years"}, {"count": 4, "word": "always"}] | word-count list | 1169 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 96 | ngram types | 2236 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 20, "n": 2, "ngram": "sir john"}, {"count": 4, "n": 2, "ngram": "day of"}, {"count": 4, "n": 2, "ngram": "dunfern mansion"}, {"count": 4, "n": 2, "ngram": "his son"}, {"count": 3, "n": 3, "ngram": "sir john dunfern"}, {"count": 3, "n": 3, "ngram": "sir john was"}, {"count": 3, "n": 3, "ngram": "the mind of"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "five years"}, {"count": 3, "n": 2, "ngram": "john dunfern"}] | ngram-count list | 2236 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.012 | ratio | 1169 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.8699 | score | 2236 |  |
| `readability.flesch_kincaid_grade` | 17.5831 | grade | 2236 |  |
| `readability.coleman_liau_index` | 10.8574 | grade | 2236 |  |
| `readability.automated_readability_index` | 20.1416 | grade | 2236 |  |
| `readability.smog_index` | 16.037 | grade | 57 |  |
| `syntax.clause_marker_rate` | 9.9732 | markers/100 tokens | 2236 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9642 | markers/100 tokens | 2236 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.386 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6491 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0175 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0877 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.0175 | commas/sentence | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7889 | tokens/100 tokens | 2236 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVI.

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 78 | sentences | 78 |  |
| `sentence.length.mean` | 32.3077 | tokens/sentence | 78 |  |
| `sentence.length.median` | 30.5 | tokens/sentence | 78 |  |
| `sentence.length.stdev` | 22.6112 | tokens | 78 |  |
| `sentence.length.percentiles` | {"p10": 3.7, "p25": 16.25, "p75": 46.75, "p90": 65.3} | tokens | 78 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 3, "16-20": 8, "21-25": 8, "26-30": 5, "31-40": 15, "41+": 24, "6-10": 4} | sentences | 78 |  |
| `sentence.length.cv` | 0.6999 | ratio | 78 |  |
| `paragraph.count` | 46 | paragraphs | 46 |  |
| `paragraph.sentence_count.mean` | 1.6957 | sentences/paragraph | 46 |  |
| `paragraph.word_count.mean` | 54.7826 | tokens/paragraph | 46 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3043 | ratio | 46 |  |
| `dialogue.character_ratio` | 0.0278 | ratio | 46 |  |
| `lexical.token_count` | 2520 | tokens | 2520 |  |
| `lexical.type_count` | 1045 | types | 1045 |  |
| `lexical.type_token_ratio` | 0.4147 | ratio | 2520 |  |
| `lexical.mattr` | 0.8357 | ratio | 2520 |  |
| `lexical.mtld` | 124.1627 | tokens/factor | 2520 |  |
| `lexical.hapax_ratio` | 0.3052 | ratio | 2520 |  |
| `repetition.repeated_content_word_types` | 193 | types | 1319 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "otwell"}, {"count": 14, "word": "oscar"}, {"count": 13, "word": "mrs"}, {"count": 10, "word": "wife"}, {"count": 8, "word": "hall"}, {"count": 7, "word": "time"}, {"count": 6, "word": "death"}, {"count": 6, "word": "dunraven"}, {"count": 6, "word": "ever"}, {"count": 6, "word": "found"}, {"count": 6, "word": "lake"}, {"count": 6, "word": "must"}, {"count": 6, "word": "never"}, {"count": 6, "word": "now"}, {"count": 6, "word": "soon"}, {"count": 6, "word": "whose"}, {"count": 5, "word": "afton"}, {"count": 5, "word": "cottage"}, {"count": 5, "word": "left"}, {"count": 5, "word": "upon"}] | word-count list | 1319 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 84 | ngram types | 2520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "mrs otwell"}, {"count": 9, "n": 2, "ngram": "oscar otwell"}, {"count": 6, "n": 2, "ngram": "dunraven hall"}, {"count": 5, "n": 2, "ngram": "afton lake"}, {"count": 4, "n": 2, "ngram": "shandon cottage"}, {"count": 3, "n": 3, "ngram": "of oscar otwell"}, {"count": 3, "n": 2, "ngram": "for ever"}, {"count": 3, "n": 2, "ngram": "his wife"}, {"count": 3, "n": 2, "ngram": "in securing"}, {"count": 3, "n": 2, "ngram": "of oscar"}] | ngram-count list | 2520 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0174 | ratio | 1319 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.4065 | score | 2517 |  |
| `readability.flesch_kincaid_grade` | 16.4304 | grade | 2517 |  |
| `readability.coleman_liau_index` | 10.8377 | grade | 2517 |  |
| `readability.automated_readability_index` | 18.3015 | grade | 2517 |  |
| `readability.smog_index` | 15.5751 | grade | 71 |  |
| `syntax.clause_marker_rate` | 8.9683 | markers/100 tokens | 2520 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2857 | markers/100 tokens | 2520 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2436 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7564 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0256 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0385 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5385 | commas/sentence | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9841 | tokens/100 tokens | 2520 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVII.

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 53 | sentences | 53 |  |
| `sentence.length.mean` | 38.3774 | tokens/sentence | 53 |  |
| `sentence.length.median` | 33 | tokens/sentence | 53 |  |
| `sentence.length.stdev` | 20.1093 | tokens | 53 |  |
| `sentence.length.percentiles` | {"p10": 16.0, "p25": 21.0, "p75": 54.0, "p90": 64.8} | tokens | 53 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 5, "16-20": 7, "21-25": 5, "26-30": 6, "31-40": 10, "41+": 20, "6-10": 0} | sentences | 53 |  |
| `sentence.length.cv` | 0.524 | ratio | 53 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 1.6562 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 63.5625 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4688 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.0305 | ratio | 32 |  |
| `lexical.token_count` | 2034 | tokens | 2034 |  |
| `lexical.type_count` | 825 | types | 825 |  |
| `lexical.type_token_ratio` | 0.4056 | ratio | 2034 |  |
| `lexical.mattr` | 0.8284 | ratio | 2034 |  |
| `lexical.mtld` | 115.5197 | tokens/factor | 2034 |  |
| `lexical.hapax_ratio` | 0.2876 | ratio | 2034 |  |
| `repetition.repeated_content_word_types` | 162 | types | 1021 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "never"}, {"count": 8, "word": "father"}, {"count": 8, "word": "now"}, {"count": 7, "word": "great"}, {"count": 7, "word": "john"}, {"count": 7, "word": "life"}, {"count": 7, "word": "sir"}, {"count": 7, "word": "time"}, {"count": 6, "word": "dunfern"}, {"count": 6, "word": "hugh"}, {"count": 6, "word": "son"}, {"count": 6, "word": "years"}, {"count": 5, "word": "college"}, {"count": 5, "word": "face"}, {"count": 5, "word": "long"}, {"count": 5, "word": "mother"}, {"count": 5, "word": "shall"}, {"count": 5, "word": "since"}, {"count": 5, "word": "son's"}, {"count": 5, "word": "speech"}] | word-count list | 1021 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 97 | ngram types | 2034 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "sir john"}, {"count": 4, "n": 2, "ngram": "chitworth college"}, {"count": 4, "n": 2, "ngram": "his father"}, {"count": 4, "n": 2, "ngram": "his son's"}, {"count": 3, "n": 3, "ngram": "sir john dunfern"}, {"count": 3, "n": 3, "ngram": "the same time"}, {"count": 3, "n": 2, "ngram": "his father's"}, {"count": 3, "n": 2, "ngram": "john dunfern"}, {"count": 3, "n": 2, "ngram": "mother of"}, {"count": 3, "n": 2, "ngram": "never more"}] | ngram-count list | 2034 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0235 | ratio | 1021 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.1484 | score | 2033 |  |
| `readability.flesch_kincaid_grade` | 17.372 | grade | 2033 |  |
| `readability.coleman_liau_index` | 10.0634 | grade | 2033 |  |
| `readability.automated_readability_index` | 19.4417 | grade | 2033 |  |
| `readability.smog_index` | 15.7051 | grade | 52 |  |
| `syntax.clause_marker_rate` | 9.4395 | markers/100 tokens | 2034 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6214 | markers/100 tokens | 2034 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.283 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5849 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1321 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.5849 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8682 | tokens/100 tokens | 2034 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XVIII.

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 75 | sentences | 75 |  |
| `sentence.length.mean` | 27.2667 | tokens/sentence | 75 |  |
| `sentence.length.median` | 25 | tokens/sentence | 75 |  |
| `sentence.length.stdev` | 21.4161 | tokens | 75 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 12.5, "p75": 39.0, "p90": 50.8} | tokens | 75 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 5, "16-20": 5, "21-25": 12, "26-30": 12, "31-40": 7, "41+": 17, "6-10": 4} | sentences | 75 |  |
| `sentence.length.cv` | 0.7854 | ratio | 75 |  |
| `paragraph.count` | 40 | paragraphs | 40 |  |
| `paragraph.sentence_count.mean` | 1.875 | sentences/paragraph | 40 |  |
| `paragraph.word_count.mean` | 51.125 | tokens/paragraph | 40 |  |
| `paragraph.dialogue_tagged_ratio` | 0.15 | ratio | 40 |  |
| `dialogue.character_ratio` | 0.2097 | ratio | 40 |  |
| `lexical.token_count` | 2045 | tokens | 2045 |  |
| `lexical.type_count` | 905 | types | 905 |  |
| `lexical.type_token_ratio` | 0.4425 | ratio | 2045 |  |
| `lexical.mattr` | 0.8322 | ratio | 2045 |  |
| `lexical.mtld` | 133.1976 | tokens/factor | 2045 |  |
| `lexical.hapax_ratio` | 0.3213 | ratio | 2045 |  |
| `repetition.repeated_content_word_types` | 165 | types | 1099 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "dunfern"}, {"count": 8, "word": "never"}, {"count": 8, "word": "one"}, {"count": 8, "word": "sir"}, {"count": 8, "word": "woman"}, {"count": 7, "word": "door"}, {"count": 7, "word": "face"}, {"count": 7, "word": "widow"}, {"count": 6, "word": "death"}, {"count": 6, "word": "home"}, {"count": 6, "word": "upon"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "john"}, {"count": 5, "word": "last"}, {"count": 5, "word": "mansion"}, {"count": 5, "word": "whose"}, {"count": 5, "word": "years"}, {"count": 4, "word": "asking"}, {"count": 4, "word": "durand"}, {"count": 4, "word": "good"}] | word-count list | 1099 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 2045 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the door"}, {"count": 5, "n": 3, "ngram": "sir john dunfern"}, {"count": 5, "n": 2, "ngram": "john dunfern"}, {"count": 5, "n": 2, "ngram": "sir john"}, {"count": 4, "n": 2, "ngram": "dunfern mansion"}, {"count": 4, "n": 2, "ngram": "for ever"}, {"count": 4, "n": 2, "ngram": "mrs durand"}, {"count": 3, "n": 3, "ngram": "an interview with"}, {"count": 3, "n": 3, "ngram": "sir hugh dunfern"}, {"count": 3, "n": 2, "ngram": "an interview"}] | ngram-count list | 2045 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0182 | ratio | 1099 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.3756 | score | 2045 |  |
| `readability.flesch_kincaid_grade` | 13.1094 | grade | 2045 |  |
| `readability.coleman_liau_index` | 10.1887 | grade | 2045 |  |
| `readability.automated_readability_index` | 14.6121 | grade | 2045 |  |
| `readability.smog_index` | 13.0239 | grade | 71 |  |
| `syntax.clause_marker_rate` | 8.8998 | markers/100 tokens | 2045 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3521 | markers/100 tokens | 2045 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1867 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7067 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1333 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.16 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9733 | commas/sentence | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.956 | tokens/100 tokens | 2045 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER XIX.

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 35 | sentences | 35 |  |
| `sentence.length.mean` | 30.4857 | tokens/sentence | 35 |  |
| `sentence.length.median` | 16 | tokens/sentence | 35 |  |
| `sentence.length.stdev` | 53.4327 | tokens | 35 |  |
| `sentence.length.percentiles` | {"p10": 3.4, "p25": 6.0, "p75": 31.5, "p90": 46.6} | tokens | 35 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 1, "16-20": 6, "21-25": 2, "26-30": 2, "31-40": 4, "41+": 6, "6-10": 6} | sentences | 35 |  |
| `sentence.length.cv` | 1.7527 | ratio | 35 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 1.75 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 53.35 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.1389 | ratio | 20 |  |
| `lexical.token_count` | 1067 | tokens | 1067 |  |
| `lexical.type_count` | 522 | types | 522 |  |
| `lexical.type_token_ratio` | 0.4892 | ratio | 1067 |  |
| `lexical.mattr` | 0.821 | ratio | 1067 |  |
| `lexical.mtld` | 118.5556 | tokens/factor | 1067 |  |
| `lexical.hapax_ratio` | 0.3618 | ratio | 1067 |  |
| `repetition.repeated_content_word_types` | 85 | types | 585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "text"}, {"count": 8, "word": "unchanged"}, {"count": 7, "word": "author"}, {"count": 6, "word": "dunfern"}, {"count": 5, "word": "corrected"}, {"count": 5, "word": "dilworth"}, {"count": 5, "word": "iddesleigh"}, {"count": 4, "word": "castle"}, {"count": 4, "word": "irene"}, {"count": 4, "word": "little"}, {"count": 4, "word": "missing"}, {"count": 4, "word": "name"}, {"count": 4, "word": "sir"}, {"count": 3, "word": "best"}, {"count": 3, "word": "book"}, {"count": 3, "word": "end"}, {"count": 3, "word": "errors"}, {"count": 3, "word": "extended"}, {"count": 3, "word": "grounds"}, {"count": 3, "word": "john"}] | word-count list | 585 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 1067 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "by author"}, {"count": 6, "n": 2, "ngram": "text unchanged"}, {"count": 5, "n": 3, "ngram": "by author from"}, {"count": 5, "n": 3, "ngram": "corrected by author"}, {"count": 5, "n": 2, "ngram": "author from"}, {"count": 5, "n": 2, "ngram": "corrected by"}, {"count": 4, "n": 2, "ngram": "dilworth castle"}, {"count": 4, "n": 2, "ngram": "irene iddesleigh"}, {"count": 4, "n": 2, "ngram": "the little"}, {"count": 3, "n": 3, "ngram": "as best she"}] | ngram-count list | 1067 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0581 | ratio | 585 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.7036 | score | 1061 |  |
| `readability.flesch_kincaid_grade` | 18.0417 | grade | 1061 |  |
| `readability.coleman_liau_index` | 11.8104 | grade | 1061 |  |
| `readability.automated_readability_index` | 20.938 | grade | 1061 |  |
| `readability.smog_index` | 16.5041 | grade | 27 | SMOG is unreliable with fewer than 30 sentences (found 27) |
| `syntax.clause_marker_rate` | 6.6542 | markers/100 tokens | 1067 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1865 | markers/100 tokens | 1067 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2857 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7429 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0286 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0571 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9372 | tokens/100 tokens | 1067 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
