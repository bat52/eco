# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `aec1d16dbe2fa546ad989d34b315ed4462599de2985f931653eab27f540cc586`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:21:38Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Moby Dick; Or, The Whale

- Document ID: `doc-485228cc7620`
- Author: Herman Melville
- Source: `2489.txt`
- Sections: 171
- Paragraphs: 2657
- Tokens: 213269

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8887 | sentences | 8887 |  |
| `sentence.length.mean` | 23.9979 | tokens/sentence | 8887 |  |
| `sentence.length.median` | 19 | tokens/sentence | 8887 |  |
| `sentence.length.stdev` | 20.8466 | tokens | 8887 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 9.0, "p75": 32.0, "p90": 50.0} | tokens | 8887 |  |
| `sentence.length.histogram` | {"0-5": 1211, "11-15": 1166, "16-20": 1053, "21-25": 926, "26-30": 794, "31-40": 994, "41+": 1447, "6-10": 1296} | sentences | 8887 |  |
| `sentence.length.cv` | 0.8687 | ratio | 8887 |  |
| `paragraph.count` | 2657 | paragraphs | 2657 |  |
| `paragraph.sentence_count.mean` | 3.3447 | sentences/paragraph | 2657 |  |
| `paragraph.word_count.mean` | 80.2668 | tokens/paragraph | 2657 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3801 | ratio | 2657 |  |
| `dialogue.character_ratio` | 0.1605 | ratio | 2657 |  |
| `lexical.token_count` | 213269 | tokens | 213269 |  |
| `lexical.type_count` | 18709 | types | 18709 |  |
| `lexical.type_token_ratio` | 0.0877 | ratio | 213269 |  |
| `lexical.mattr` | 0.821 | ratio | 213269 |  |
| `lexical.mtld` | 106.9343 | tokens/factor | 213269 |  |
| `lexical.hapax_ratio` | 0.0419 | ratio | 213269 |  |
| `repetition.repeated_content_word_types` | 9600 | types | 108543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 967, "word": "whale"}, {"count": 904, "word": "one"}, {"count": 784, "word": "now"}, {"count": 582, "word": "like"}, {"count": 564, "word": "upon"}, {"count": 448, "word": "man"}, {"count": 442, "word": "old"}, {"count": 436, "word": "ahab"}, {"count": 429, "word": "ye"}, {"count": 391, "word": "will"}, {"count": 388, "word": "ship"}, {"count": 383, "word": "sea"}, {"count": 383, "word": "though"}, {"count": 344, "word": "yet"}, {"count": 325, "word": "time"}, {"count": 318, "word": "long"}, {"count": 312, "word": "still"}, {"count": 306, "word": "said"}, {"count": 304, "word": "captain"}, {"count": 303, "word": "great"}] | word-count list | 108543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 28097 | ngram types | 213269 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 308, "n": 2, "ngram": "the whale"}, {"count": 220, "n": 2, "ngram": "upon the"}, {"count": 214, "n": 2, "ngram": "the sea"}, {"count": 195, "n": 2, "ngram": "the ship"}, {"count": 162, "n": 2, "ngram": "like a"}, {"count": 153, "n": 2, "ngram": "one of"}, {"count": 144, "n": 2, "ngram": "at last"}, {"count": 144, "n": 2, "ngram": "sperm whale"}, {"count": 134, "n": 2, "ngram": "the white"}, {"count": 126, "n": 2, "ngram": "sort of"}] | ngram-count list | 213269 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0582 | ratio | 108543 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.326 | score | 213166 |  |
| `readability.flesch_kincaid_grade` | 11.1067 | grade | 213166 |  |
| `readability.coleman_liau_index` | 9.2078 | grade | 213166 |  |
| `readability.automated_readability_index` | 11.8856 | grade | 213166 |  |
| `readability.smog_index` | 12.314 | grade | 8650 |  |
| `syntax.clause_marker_rate` | 9.7 | markers/100 tokens | 213269 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0156 | markers/100 tokens | 213269 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1326 | ratio | 8887 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1416 | ratio | 8887 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1024 | ratio | 8887 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1492 | ratio | 8887 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1528 | commas/sentence | 8887 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4573 | tokens/100 tokens | 213269 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 2 | tokens/sentence | 2 |  |
| `sentence.length.median` | 2 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 1 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 1.2, "p25": 1.5, "p75": 2.5, "p90": 2.8} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.5 | ratio | 2 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 2 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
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
| `readability.flesch_reading_ease` | 12.425 | score | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 12.52 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 12.08 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.83 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 4 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 1

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 100 | sentences | 100 |  |
| `sentence.length.mean` | 22.19 | tokens/sentence | 100 |  |
| `sentence.length.median` | 17.5 | tokens/sentence | 100 |  |
| `sentence.length.stdev` | 18.7156 | tokens | 100 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 29.5, "p90": 40.3} | tokens | 100 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 12, "16-20": 11, "21-25": 17, "26-30": 4, "31-40": 15, "41+": 10, "6-10": 17} | sentences | 100 |  |
| `sentence.length.cv` | 0.8434 | ratio | 100 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 6.25 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 138.6875 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0625 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.006 | ratio | 16 |  |
| `lexical.token_count` | 2219 | tokens | 2219 |  |
| `lexical.type_count` | 850 | types | 850 |  |
| `lexical.type_token_ratio` | 0.3831 | ratio | 2219 |  |
| `lexical.mattr` | 0.8125 | ratio | 2219 |  |
| `lexical.mtld` | 99.6232 | tokens/factor | 2219 |  |
| `lexical.hapax_ratio` | 0.274 | ratio | 2219 |  |
| `repetition.repeated_content_word_types` | 149 | types | 1061 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "go"}, {"count": 10, "word": "one"}, {"count": 10, "word": "sea"}, {"count": 9, "word": "upon"}, {"count": 7, "word": "part"}, {"count": 7, "word": "though"}, {"count": 7, "word": "water"}, {"count": 6, "word": "get"}, {"count": 6, "word": "land"}, {"count": 6, "word": "like"}, {"count": 6, "word": "old"}, {"count": 6, "word": "see"}, {"count": 6, "word": "take"}, {"count": 6, "word": "time"}, {"count": 6, "word": "voyage"}, {"count": 6, "word": "way"}, {"count": 6, "word": "will"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "never"}, {"count": 5, "word": "now"}] | word-count list | 1061 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 108 | ngram types | 2219 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "to sea"}, {"count": 6, "n": 3, "ngram": "go to sea"}, {"count": 6, "n": 2, "ngram": "go to"}, {"count": 6, "n": 2, "ngram": "sea as"}, {"count": 5, "n": 3, "ngram": "sea as a"}, {"count": 5, "n": 3, "ngram": "to sea as"}, {"count": 5, "n": 2, "ngram": "whaling voyage"}, {"count": 4, "n": 3, "ngram": "as a passenger"}, {"count": 4, "n": 2, "ngram": "a passenger"}, {"count": 4, "n": 2, "ngram": "part of"}] | ngram-count list | 2219 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0481 | ratio | 1061 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.3091 | score | 2219 |  |
| `readability.flesch_kincaid_grade` | 10.1936 | grade | 2219 |  |
| `readability.coleman_liau_index` | 8.4293 | grade | 2219 |  |
| `readability.automated_readability_index` | 10.3467 | grade | 2219 |  |
| `readability.smog_index` | 11.8427 | grade | 98 |  |
| `syntax.clause_marker_rate` | 10.32 | markers/100 tokens | 2219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7769 | markers/100 tokens | 2219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.09 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.59 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.18 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.05 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4421 | tokens/100 tokens | 2219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 2

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 56 | sentences | 56 |  |
| `sentence.length.mean` | 25.6786 | tokens/sentence | 56 |  |
| `sentence.length.median` | 22 | tokens/sentence | 56 |  |
| `sentence.length.stdev` | 17.3402 | tokens | 56 |  |
| `sentence.length.percentiles` | {"p10": 8.5, "p25": 15.75, "p75": 31.25, "p90": 46.5} | tokens | 56 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 5, "16-20": 9, "21-25": 14, "26-30": 3, "31-40": 8, "41+": 8, "6-10": 5} | sentences | 56 |  |
| `sentence.length.cv` | 0.6753 | ratio | 56 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 4.3077 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 110.6154 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0272 | ratio | 13 |  |
| `lexical.token_count` | 1438 | tokens | 1438 |  |
| `lexical.type_count` | 616 | types | 616 |  |
| `lexical.type_token_ratio` | 0.4284 | ratio | 1438 |  |
| `lexical.mattr` | 0.816 | ratio | 1438 |  |
| `lexical.mtld` | 105.8762 | tokens/factor | 1438 |  |
| `lexical.hapax_ratio` | 0.3011 | ratio | 1438 |  |
| `repetition.repeated_content_word_types` | 107 | types | 707 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "old"}, {"count": 7, "word": "nantucket"}, {"count": 7, "word": "night"}, {"count": 7, "word": "one"}, {"count": 6, "word": "now"}, {"count": 6, "word": "place"}, {"count": 5, "word": "door"}, {"count": 5, "word": "euroclydon"}, {"count": 5, "word": "sign"}, {"count": 5, "word": "thought"}, {"count": 4, "word": "bedford"}, {"count": 4, "word": "first"}, {"count": 4, "word": "frost"}, {"count": 4, "word": "house"}, {"count": 4, "word": "ishmael"}, {"count": 4, "word": "lazarus"}, {"count": 4, "word": "little"}, {"count": 4, "word": "looked"}, {"count": 4, "word": "new"}, {"count": 4, "word": "rather"}] | word-count list | 707 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 65 | ngram types | 1438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "new bedford"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "the door"}, {"count": 4, "n": 2, "ngram": "thought i"}, {"count": 3, "n": 3, "ngram": "sign of the"}, {"count": 3, "n": 3, "ngram": "the sign of"}, {"count": 3, "n": 2, "ngram": "sign of"}, {"count": 3, "n": 2, "ngram": "the place"}, {"count": 3, "n": 2, "ngram": "the sign"}, {"count": 2, "n": 3, "ngram": "before the door"}] | ngram-count list | 1438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0509 | ratio | 707 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.3398 | score | 1438 |  |
| `readability.flesch_kincaid_grade` | 11.0594 | grade | 1438 |  |
| `readability.coleman_liau_index` | 8.5629 | grade | 1438 |  |
| `readability.automated_readability_index` | 12.0647 | grade | 1438 |  |
| `readability.smog_index` | 11.7414 | grade | 55 |  |
| `syntax.clause_marker_rate` | 9.9444 | markers/100 tokens | 1438 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8943 | markers/100 tokens | 1438 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0893 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6071 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1786 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1071 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3571 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8345 | tokens/100 tokens | 1438 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 3

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 249 | sentences | 249 |  |
| `sentence.length.mean` | 23.498 | tokens/sentence | 249 |  |
| `sentence.length.median` | 22 | tokens/sentence | 249 |  |
| `sentence.length.stdev` | 14.0479 | tokens | 249 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 13.0, "p75": 31.0, "p90": 42.0} | tokens | 249 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 35, "16-20": 39, "21-25": 32, "26-30": 37, "31-40": 36, "41+": 27, "6-10": 26} | sentences | 249 |  |
| `sentence.length.cv` | 0.5978 | ratio | 249 |  |
| `paragraph.count` | 75 | paragraphs | 75 |  |
| `paragraph.sentence_count.mean` | 3.32 | sentences/paragraph | 75 |  |
| `paragraph.word_count.mean` | 78.0133 | tokens/paragraph | 75 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4533 | ratio | 75 |  |
| `dialogue.character_ratio` | 0.1771 | ratio | 75 |  |
| `lexical.token_count` | 5851 | tokens | 5851 |  |
| `lexical.type_count` | 1641 | types | 1641 |  |
| `lexical.type_token_ratio` | 0.2805 | ratio | 5851 |  |
| `lexical.mattr` | 0.8281 | ratio | 5851 |  |
| `lexical.mtld` | 106.0115 | tokens/factor | 5851 |  |
| `lexical.hapax_ratio` | 0.1856 | ratio | 5851 |  |
| `repetition.repeated_content_word_types` | 438 | types | 2798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 32, "word": "harpooneer"}, {"count": 30, "word": "bed"}, {"count": 27, "word": "landlord"}, {"count": 27, "word": "one"}, {"count": 24, "word": "now"}, {"count": 19, "word": "room"}, {"count": 18, "word": "said"}, {"count": 18, "word": "thought"}, {"count": 17, "word": "little"}, {"count": 15, "word": "head"}, {"count": 15, "word": "like"}, {"count": 15, "word": "man"}, {"count": 15, "word": "upon"}, {"count": 14, "word": "good"}, {"count": 14, "word": "old"}, {"count": 13, "word": "night"}, {"count": 13, "word": "sleep"}, {"count": 12, "word": "light"}, {"count": 11, "word": "heads"}, {"count": 11, "word": "just"}] | word-count list | 2798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 429 | ngram types | 5851 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "the landlord"}, {"count": 13, "n": 2, "ngram": "the room"}, {"count": 10, "n": 2, "ngram": "at last"}, {"count": 10, "n": 2, "ngram": "i thought"}, {"count": 10, "n": 2, "ngram": "sort of"}, {"count": 8, "n": 2, "ngram": "a little"}, {"count": 8, "n": 2, "ngram": "like a"}, {"count": 7, "n": 2, "ngram": "a good"}, {"count": 7, "n": 2, "ngram": "harpooneer is"}, {"count": 7, "n": 2, "ngram": "his head"}] | ngram-count list | 5851 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0432 | ratio | 2798 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.8343 | score | 5851 |  |
| `readability.flesch_kincaid_grade` | 10.1011 | grade | 5851 |  |
| `readability.coleman_liau_index` | 8.005 | grade | 5851 |  |
| `readability.automated_readability_index` | 10.4834 | grade | 5851 |  |
| `readability.smog_index` | 11.3861 | grade | 247 |  |
| `syntax.clause_marker_rate` | 8.8703 | markers/100 tokens | 5851 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2131 | markers/100 tokens | 5851 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0843 | ratio | 249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4297 | ratio | 249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0924 | ratio | 249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0602 | ratio | 249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9478 | commas/sentence | 249 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0596 | tokens/100 tokens | 5851 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 4

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 54 | sentences | 54 |  |
| `sentence.length.mean` | 30.7593 | tokens/sentence | 54 |  |
| `sentence.length.median` | 26.5 | tokens/sentence | 54 |  |
| `sentence.length.stdev` | 22.4812 | tokens | 54 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 14.25, "p75": 40.0, "p90": 61.4} | tokens | 54 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 5, "16-20": 8, "21-25": 3, "26-30": 6, "31-40": 9, "41+": 13, "6-10": 5} | sentences | 54 |  |
| `sentence.length.cv` | 0.7309 | ratio | 54 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 6.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 207.625 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0076 | ratio | 8 |  |
| `lexical.token_count` | 1661 | tokens | 1661 |  |
| `lexical.type_count` | 655 | types | 655 |  |
| `lexical.type_token_ratio` | 0.3943 | ratio | 1661 |  |
| `lexical.mattr` | 0.817 | ratio | 1661 |  |
| `lexical.mtld` | 95.8666 | tokens/factor | 1661 |  |
| `lexical.hapax_ratio` | 0.2781 | ratio | 1661 |  |
| `repetition.repeated_content_word_types` | 121 | types | 781 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "queequeg"}, {"count": 9, "word": "arm"}, {"count": 8, "word": "bed"}, {"count": 6, "word": "boots"}, {"count": 6, "word": "lay"}, {"count": 6, "word": "room"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "last"}, {"count": 5, "word": "little"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "though"}, {"count": 5, "word": "time"}, {"count": 4, "word": "counterpane"}, {"count": 4, "word": "felt"}, {"count": 4, "word": "great"}, {"count": 4, "word": "hat"}, {"count": 4, "word": "like"}, {"count": 4, "word": "made"}] | word-count list | 781 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1661 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "at last"}, {"count": 5, "n": 2, "ngram": "i lay"}, {"count": 4, "n": 2, "ngram": "the bed"}, {"count": 4, "n": 2, "ngram": "the counterpane"}, {"count": 3, "n": 3, "ngram": "i lay there"}, {"count": 3, "n": 2, "ngram": "his arm"}, {"count": 3, "n": 2, "ngram": "i felt"}, {"count": 3, "n": 2, "ngram": "lay there"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "the room"}] | ngram-count list | 1661 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.032 | ratio | 781 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.1609 | score | 1661 |  |
| `readability.flesch_kincaid_grade` | 13.4906 | grade | 1661 |  |
| `readability.coleman_liau_index` | 8.7331 | grade | 1661 |  |
| `readability.automated_readability_index` | 14.6479 | grade | 1661 |  |
| `readability.smog_index` | 13.0859 | grade | 53 |  |
| `syntax.clause_marker_rate` | 9.9338 | markers/100 tokens | 1661 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6725 | markers/100 tokens | 1661 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0556 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5185 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0741 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7037 | commas/sentence | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7459 | tokens/100 tokens | 1661 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 5

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 28 | sentences | 28 |  |
| `sentence.length.mean` | 26.5357 | tokens/sentence | 28 |  |
| `sentence.length.median` | 24 | tokens/sentence | 28 |  |
| `sentence.length.stdev` | 15.5941 | tokens | 28 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 15.75, "p75": 32.75, "p90": 42.5} | tokens | 28 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 4, "21-25": 5, "26-30": 4, "31-40": 3, "41+": 5, "6-10": 3} | sentences | 28 |  |
| `sentence.length.cv` | 0.5877 | ratio | 28 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 2.8 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 74.3 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0029 | ratio | 10 |  |
| `lexical.token_count` | 743 | tokens | 743 |  |
| `lexical.type_count` | 378 | types | 378 |  |
| `lexical.type_token_ratio` | 0.5087 | ratio | 743 |  |
| `lexical.mattr` | 0.8372 | ratio | 743 |  |
| `lexical.mtld` | 133.3058 | tokens/factor | 743 |  |
| `lexical.hapax_ratio` | 0.3674 | ratio | 743 |  |
| `repetition.repeated_content_word_types` | 47 | types | 374 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "good"}, {"count": 5, "word": "breakfast"}, {"count": 5, "word": "man"}, {"count": 5, "word": "one"}, {"count": 4, "word": "like"}, {"count": 4, "word": "say"}, {"count": 4, "word": "table"}, {"count": 3, "word": "mates"}, {"count": 3, "word": "queequeg"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "thing"}, {"count": 3, "word": "though"}, {"count": 3, "word": "without"}, {"count": 2, "word": "among"}, {"count": 2, "word": "anything"}, {"count": 2, "word": "ashore"}, {"count": 2, "word": "bar-room"}, {"count": 2, "word": "beefsteaks"}, {"count": 2, "word": "cheek"}, {"count": 2, "word": "company"}] | word-count list | 374 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 743 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "a good"}, {"count": 3, "n": 2, "ngram": "and sea"}, {"count": 3, "n": 2, "ngram": "mates and"}, {"count": 3, "n": 2, "ngram": "the table"}, {"count": 2, "n": 2, "ngram": "be sure"}, {"count": 2, "n": 2, "ngram": "good thing"}, {"count": 2, "n": 2, "ngram": "let him"}, {"count": 2, "n": 2, "ngram": "like the"}, {"count": 2, "n": 2, "ngram": "that man"}, {"count": 2, "n": 2, "ngram": "the bar-room"}] | ngram-count list | 743 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0508 | ratio | 374 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.6647 | score | 743 |  |
| `readability.flesch_kincaid_grade` | 11.9132 | grade | 743 |  |
| `readability.coleman_liau_index` | 9.3034 | grade | 743 |  |
| `readability.automated_readability_index` | 13.2992 | grade | 743 |  |
| `readability.smog_index` | 11.7859 | grade | 27 | SMOG is unreliable with fewer than 30 sentences (found 27) |
| `syntax.clause_marker_rate` | 10.6326 | markers/100 tokens | 743 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4415 | markers/100 tokens | 743 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0357 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7857 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0357 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0714 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3571 | commas/sentence | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0188 | tokens/100 tokens | 743 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 6

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 42 | sentences | 42 |  |
| `sentence.length.mean` | 19.381 | tokens/sentence | 42 |  |
| `sentence.length.median` | 18 | tokens/sentence | 42 |  |
| `sentence.length.stdev` | 9.793 | tokens | 42 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 13.0, "p75": 23.75, "p90": 33.8} | tokens | 42 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 9, "16-20": 9, "21-25": 7, "26-30": 3, "31-40": 5, "41+": 2, "6-10": 4} | sentences | 42 |  |
| `sentence.length.cv` | 0.5053 | ratio | 42 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 4.2 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 81.4 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0 | ratio | 10 |  |
| `lexical.token_count` | 814 | tokens | 814 |  |
| `lexical.type_count` | 435 | types | 435 |  |
| `lexical.type_token_ratio` | 0.5344 | ratio | 814 |  |
| `lexical.mattr` | 0.8307 | ratio | 814 |  |
| `lexical.mtld` | 128.4588 | tokens/factor | 814 |  |
| `lexical.hapax_ratio` | 0.4189 | ratio | 814 |  |
| `repetition.repeated_content_word_types` | 50 | types | 458 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "new"}, {"count": 9, "word": "bedford"}, {"count": 8, "word": "will"}, {"count": 5, "word": "green"}, {"count": 5, "word": "see"}, {"count": 5, "word": "town"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "like"}, {"count": 4, "word": "street"}, {"count": 4, "word": "streets"}, {"count": 3, "word": "bloom"}, {"count": 3, "word": "came"}, {"count": 3, "word": "country"}, {"count": 3, "word": "dandy"}, {"count": 3, "word": "first"}, {"count": 3, "word": "land"}, {"count": 3, "word": "many"}, {"count": 3, "word": "one"}, {"count": 3, "word": "straps"}, {"count": 2, "word": "art"}] | word-count list | 458 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 17 | ngram types | 814 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "new bedford"}, {"count": 3, "n": 3, "ngram": "in new bedford"}, {"count": 3, "n": 3, "ngram": "of new bedford"}, {"count": 3, "n": 2, "ngram": "in new"}, {"count": 3, "n": 2, "ngram": "of new"}, {"count": 3, "n": 2, "ngram": "the streets"}, {"count": 2, "n": 2, "ngram": "a country"}, {"count": 2, "n": 2, "ngram": "a land"}, {"count": 2, "n": 2, "ngram": "besides the"}, {"count": 2, "n": 2, "ngram": "in summer"}] | ngram-count list | 814 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0546 | ratio | 458 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.5504 | score | 814 |  |
| `readability.flesch_kincaid_grade` | 9.6065 | grade | 814 |  |
| `readability.coleman_liau_index` | 10.4549 | grade | 814 |  |
| `readability.automated_readability_index` | 10.7218 | grade | 814 |  |
| `readability.smog_index` | 11.4028 | grade | 41 |  |
| `syntax.clause_marker_rate` | 8.9681 | markers/100 tokens | 814 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0713 | markers/100 tokens | 814 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0714 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0476 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0476 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5238 | commas/sentence | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.86 | tokens/100 tokens | 814 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 7

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 41 | sentences | 41 |  |
| `sentence.length.mean` | 23.0488 | tokens/sentence | 41 |  |
| `sentence.length.median` | 15 | tokens/sentence | 41 |  |
| `sentence.length.stdev` | 24.5088 | tokens | 41 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 11.0, "p75": 28.0, "p90": 34.0} | tokens | 41 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 11, "16-20": 4, "21-25": 3, "26-30": 4, "31-40": 5, "41+": 4, "6-10": 8} | sentences | 41 |  |
| `sentence.length.cv` | 1.0633 | ratio | 41 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 3.7273 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 85.9091 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 11 |  |
| `dialogue.character_ratio` | 0 | ratio | 11 |  |
| `lexical.token_count` | 945 | tokens | 945 |  |
| `lexical.type_count` | 482 | types | 482 |  |
| `lexical.type_token_ratio` | 0.5101 | ratio | 945 |  |
| `lexical.mattr` | 0.8368 | ratio | 945 |  |
| `lexical.mtld` | 124.1372 | tokens/factor | 945 |  |
| `lexical.hapax_ratio` | 0.3852 | ratio | 945 |  |
| `repetition.repeated_content_word_types` | 60 | types | 482 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "memory"}, {"count": 4, "word": "dead"}, {"count": 4, "word": "like"}, {"count": 4, "word": "methinks"}, {"count": 4, "word": "tablets"}, {"count": 4, "word": "will"}, {"count": 3, "word": "among"}, {"count": 3, "word": "boat"}, {"count": 3, "word": "body"}, {"count": 3, "word": "living"}, {"count": 3, "word": "marble"}, {"count": 3, "word": "near"}, {"count": 3, "word": "sacred"}, {"count": 3, "word": "silent"}, {"count": 3, "word": "stove"}, {"count": 3, "word": "upon"}, {"count": 3, "word": "whose"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "chapel"}, {"count": 2, "word": "congregation"}] | word-count list | 482 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 34 | ngram types | 945 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "sacred to the"}, {"count": 3, "n": 3, "ngram": "the memory of"}, {"count": 3, "n": 3, "ngram": "to the memory"}, {"count": 3, "n": 2, "ngram": "memory of"}, {"count": 3, "n": 2, "ngram": "sacred to"}, {"count": 3, "n": 2, "ngram": "the memory"}, {"count": 2, "n": 3, "ngram": "a stove boat"}, {"count": 2, "n": 3, "ngram": "erected to his"}, {"count": 2, "n": 3, "ngram": "his memory by"}, {"count": 2, "n": 3, "ngram": "is erected to"}] | ngram-count list | 945 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0436 | ratio | 482 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.766 | score | 942 |  |
| `readability.flesch_kincaid_grade` | 11.3421 | grade | 942 |  |
| `readability.coleman_liau_index` | 9.5157 | grade | 942 |  |
| `readability.automated_readability_index` | 11.9069 | grade | 942 |  |
| `readability.smog_index` | 12.8962 | grade | 39 |  |
| `syntax.clause_marker_rate` | 9.3122 | markers/100 tokens | 945 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3386 | markers/100 tokens | 945 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1707 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5854 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0244 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0976 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8049 | commas/sentence | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.164 | tokens/100 tokens | 945 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 8

Section ID: `s009`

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
| `dialogue.character_ratio` | 0.0311 | ratio | 8 |  |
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
| `readability.flesch_reading_ease` | 47.183 | score | 949 |  |
| `readability.flesch_kincaid_grade` | 15.0982 | grade | 949 |  |
| `readability.coleman_liau_index` | 9.9323 | grade | 949 |  |
| `readability.automated_readability_index` | 16.8281 | grade | 949 |  |
| `readability.smog_index` | 14.4521 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 7.9031 | markers/100 tokens | 949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8451 | markers/100 tokens | 949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1034 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6897 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.069 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0345 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7931 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4752 | tokens/100 tokens | 949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 9

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 157 | sentences | 157 |  |
| `sentence.length.mean` | 22.9108 | tokens/sentence | 157 |  |
| `sentence.length.median` | 20 | tokens/sentence | 157 |  |
| `sentence.length.stdev` | 16.4933 | tokens | 157 |  |
| `sentence.length.percentiles` | {"p10": 6.6, "p25": 11.0, "p75": 30.0, "p90": 44.4} | tokens | 157 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 30, "16-20": 16, "21-25": 17, "26-30": 22, "31-40": 18, "41+": 19, "6-10": 20} | sentences | 157 |  |
| `sentence.length.cv` | 0.7199 | ratio | 157 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 5.6071 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 128.4643 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4286 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.3265 | ratio | 28 |  |
| `lexical.token_count` | 3597 | tokens | 3597 |  |
| `lexical.type_count` | 1188 | types | 1188 |  |
| `lexical.type_token_ratio` | 0.3303 | ratio | 3597 |  |
| `lexical.mattr` | 0.8029 | ratio | 3597 |  |
| `lexical.mtld` | 87.9527 | tokens/factor | 3597 |  |
| `lexical.hapax_ratio` | 0.2269 | ratio | 3597 |  |
| `repetition.repeated_content_word_types` | 275 | types | 1794 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 49, "word": "jonah"}, {"count": 33, "word": "god"}, {"count": 18, "word": "shipmates"}, {"count": 17, "word": "upon"}, {"count": 16, "word": "ship"}, {"count": 15, "word": "now"}, {"count": 14, "word": "sea"}, {"count": 13, "word": "still"}, {"count": 12, "word": "woe"}, {"count": 10, "word": "captain"}, {"count": 10, "word": "delight"}, {"count": 10, "word": "lesson"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "jonah's"}, {"count": 9, "word": "last"}, {"count": 9, "word": "one"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "like"}, {"count": 8, "word": "us"}, {"count": 7, "word": "lord"}] | word-count list | 1794 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 228 | ngram types | 3597 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the sea"}, {"count": 8, "n": 2, "ngram": "the ship"}, {"count": 8, "n": 2, "ngram": "the whale"}, {"count": 8, "n": 2, "ngram": "woe to"}, {"count": 7, "n": 3, "ngram": "woe to him"}, {"count": 6, "n": 2, "ngram": "at last"}, {"count": 6, "n": 2, "ngram": "the captain"}, {"count": 6, "n": 2, "ngram": "the lord"}, {"count": 6, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 3, "ngram": "delight is to"}] | ngram-count list | 3597 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0736 | ratio | 1794 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.5879 | score | 3597 |  |
| `readability.flesch_kincaid_grade` | 9.7742 | grade | 3597 |  |
| `readability.coleman_liau_index` | 8.1544 | grade | 3597 |  |
| `readability.automated_readability_index` | 10.4517 | grade | 3597 |  |
| `readability.smog_index` | 10.4514 | grade | 154 |  |
| `syntax.clause_marker_rate` | 10.7034 | markers/100 tokens | 3597 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4204 | markers/100 tokens | 3597 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0637 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4204 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0955 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.172 | ratio | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9745 | commas/sentence | 157 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0564 | tokens/100 tokens | 3597 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 10

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 65 | sentences | 65 |  |
| `sentence.length.mean` | 24.0154 | tokens/sentence | 65 |  |
| `sentence.length.median` | 19 | tokens/sentence | 65 |  |
| `sentence.length.stdev` | 15.6692 | tokens | 65 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 14.0, "p75": 30.0, "p90": 48.4} | tokens | 65 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 13, "16-20": 14, "21-25": 5, "26-30": 8, "31-40": 6, "41+": 10, "6-10": 5} | sentences | 65 |  |
| `sentence.length.cv` | 0.6525 | ratio | 65 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 5.9091 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 141.9091 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.0028 | ratio | 11 |  |
| `lexical.token_count` | 1561 | tokens | 1561 |  |
| `lexical.type_count` | 620 | types | 620 |  |
| `lexical.type_token_ratio` | 0.3972 | ratio | 1561 |  |
| `lexical.mattr` | 0.834 | ratio | 1561 |  |
| `lexical.mtld` | 96.4783 | tokens/factor | 1561 |  |
| `lexical.hapax_ratio` | 0.271 | ratio | 1561 |  |
| `repetition.repeated_content_word_types` | 118 | types | 733 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "man"}, {"count": 7, "word": "queequeg"}, {"count": 6, "word": "little"}, {"count": 6, "word": "never"}, {"count": 6, "word": "thought"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "soon"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "god"}, {"count": 4, "word": "head"}, {"count": 4, "word": "like"}, {"count": 4, "word": "looked"}, {"count": 4, "word": "made"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "one"}, {"count": 4, "word": "sat"}, {"count": 4, "word": "smoke"}, {"count": 4, "word": "strange"}, {"count": 4, "word": "though"}] | word-count list | 733 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "i thought"}, {"count": 3, "n": 3, "ngram": "my fellow man"}, {"count": 3, "n": 3, "ngram": "the will of"}, {"count": 3, "n": 3, "ngram": "will of god"}, {"count": 3, "n": 2, "ngram": "a man"}, {"count": 3, "n": 2, "ngram": "fellow man"}, {"count": 3, "n": 2, "ngram": "he made"}, {"count": 3, "n": 2, "ngram": "he seemed"}, {"count": 3, "n": 2, "ngram": "is worship"}, {"count": 3, "n": 2, "ngram": "my fellow"}] | ngram-count list | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0409 | ratio | 733 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.0535 | score | 1561 |  |
| `readability.flesch_kincaid_grade` | 11.0819 | grade | 1561 |  |
| `readability.coleman_liau_index` | 8.9624 | grade | 1561 |  |
| `readability.automated_readability_index` | 11.5726 | grade | 1561 |  |
| `readability.smog_index` | 12.274 | grade | 64 |  |
| `syntax.clause_marker_rate` | 9.2249 | markers/100 tokens | 1561 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5874 | markers/100 tokens | 1561 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0923 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0769 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0154 | ratio | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6154 | commas/sentence | 65 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7297 | tokens/100 tokens | 1561 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 11

Section ID: `s012`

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
| `lexical.type_count` | 349 | types | 349 |  |
| `lexical.type_token_ratio` | 0.4834 | ratio | 722 |  |
| `lexical.mattr` | 0.8284 | ratio | 722 |  |
| `lexical.mtld` | 105.4525 | tokens/factor | 722 |  |
| `lexical.hapax_ratio` | 0.3546 | ratio | 722 |  |
| `repetition.repeated_content_word_types` | 38 | types | 327 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "bed"}, {"count": 5, "word": "felt"}, {"count": 5, "word": "now"}, {"count": 4, "word": "eyes"}, {"count": 4, "word": "queequeg"}, {"count": 4, "word": "though"}, {"count": 3, "word": "indeed"}, {"count": 3, "word": "like"}, {"count": 3, "word": "little"}, {"count": 3, "word": "nothing"}, {"count": 3, "word": "one"}, {"count": 3, "word": "time"}, {"count": 3, "word": "us"}, {"count": 3, "word": "whether"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "awake"}, {"count": 2, "word": "cold"}, {"count": 2, "word": "comfortable"}, {"count": 2, "word": "darkness"}, {"count": 2, "word": "drawn"}] | word-count list | 327 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 722 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "in bed"}, {"count": 3, "n": 2, "ngram": "my eyes"}, {"count": 2, "n": 3, "ngram": "in bed because"}, {"count": 2, "n": 3, "ngram": "in the bed"}, {"count": 2, "n": 3, "ngram": "the bed the"}, {"count": 2, "n": 2, "ngram": "a strong"}, {"count": 2, "n": 2, "ngram": "bed because"}, {"count": 2, "n": 2, "ngram": "bed the"}, {"count": 2, "n": 2, "ngram": "seeing that"}, {"count": 2, "n": 2, "ngram": "the bed"}] | ngram-count list | 722 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0275 | ratio | 327 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.3035 | score | 722 |  |
| `readability.flesch_kincaid_grade` | 13.9775 | grade | 722 |  |
| `readability.coleman_liau_index` | 8.7075 | grade | 722 |  |
| `readability.automated_readability_index` | 15.3326 | grade | 722 |  |
| `readability.smog_index` | 13.1727 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 11.0803 | markers/100 tokens | 722 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1551 | markers/100 tokens | 722 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7826 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2174 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.662 | tokens/100 tokens | 722 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 12

Section ID: `s013`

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
| `lexical.mattr` | 0.8372 | ratio | 881 |  |
| `lexical.mtld` | 120.3314 | tokens/factor | 881 |  |
| `lexical.hapax_ratio` | 0.3439 | ratio | 881 |  |
| `repetition.repeated_content_word_types` | 56 | types | 431 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "queequeg"}, {"count": 5, "word": "ship"}, {"count": 4, "word": "among"}, {"count": 4, "word": "christians"}, {"count": 4, "word": "last"}, {"count": 4, "word": "might"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "though"}, {"count": 3, "word": "canoe"}, {"count": 3, "word": "desire"}, {"count": 3, "word": "father's"}, {"count": 3, "word": "island"}, {"count": 3, "word": "king"}, {"count": 3, "word": "like"}, {"count": 3, "word": "one"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "side"}, {"count": 3, "word": "soon"}, {"count": 3, "word": "still"}] | word-count list | 431 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 27 | ngram types | 881 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "desire to"}, {"count": 3, "n": 2, "ngram": "he might"}, {"count": 3, "n": 2, "ngram": "his canoe"}, {"count": 3, "n": 2, "ngram": "his father's"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "i asked him"}, {"count": 2, "n": 2, "ngram": "a high"}, {"count": 2, "n": 2, "ngram": "a king"}, {"count": 2, "n": 2, "ngram": "among the"}, {"count": 2, "n": 2, "ngram": "among these"}] | ngram-count list | 881 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0209 | ratio | 431 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.7598 | score | 881 |  |
| `readability.flesch_kincaid_grade` | 11.4168 | grade | 881 |  |
| `readability.coleman_liau_index` | 8.707 | grade | 881 |  |
| `readability.automated_readability_index` | 12.4372 | grade | 881 |  |
| `readability.smog_index` | 12.1343 | grade | 33 |  |
| `syntax.clause_marker_rate` | 9.0806 | markers/100 tokens | 881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2917 | markers/100 tokens | 881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0588 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7059 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3529 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.681 | tokens/100 tokens | 881 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 13

Section ID: `s014`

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
| `dialogue.character_ratio` | 0.0753 | ratio | 16 |  |
| `lexical.token_count` | 1697 | tokens | 1697 |  |
| `lexical.type_count` | 715 | types | 715 |  |
| `lexical.type_token_ratio` | 0.4213 | ratio | 1697 |  |
| `lexical.mattr` | 0.8219 | ratio | 1697 |  |
| `lexical.mtld` | 123.2528 | tokens/factor | 1697 |  |
| `lexical.hapax_ratio` | 0.2929 | ratio | 1697 |  |
| `repetition.repeated_content_word_types` | 141 | types | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "queequeg"}, {"count": 9, "word": "one"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "like"}, {"count": 7, "word": "now"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "said"}, {"count": 6, "word": "seemed"}, {"count": 6, "word": "side"}, {"count": 5, "word": "boom"}, {"count": 5, "word": "kill-e"}, {"count": 5, "word": "people"}, {"count": 5, "word": "though"}, {"count": 5, "word": "water"}, {"count": 4, "word": "barrow"}, {"count": 4, "word": "capting"}, {"count": 4, "word": "fellow"}, {"count": 4, "word": "hands"}, {"count": 4, "word": "harpoon"}, {"count": 4, "word": "high"}] | word-count list | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 76 | ngram types | 1697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "the captain"}, {"count": 4, "n": 2, "ngram": "the barrow"}, {"count": 4, "n": 2, "ngram": "the boom"}, {"count": 3, "n": 2, "ngram": "the people"}, {"count": 3, "n": 2, "ngram": "told me"}, {"count": 2, "n": 3, "ngram": "as well as"}, {"count": 2, "n": 3, "ngram": "bows as a"}, {"count": 2, "n": 3, "ngram": "ended only begins"}, {"count": 2, "n": 3, "ngram": "he told me"}] | ngram-count list | 1697 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.058 | ratio | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.3901 | score | 1697 |  |
| `readability.flesch_kincaid_grade` | 11.322 | grade | 1697 |  |
| `readability.coleman_liau_index` | 9.5314 | grade | 1697 |  |
| `readability.automated_readability_index` | 12.823 | grade | 1697 |  |
| `readability.smog_index` | 10.8588 | grade | 65 |  |
| `syntax.clause_marker_rate` | 9.3105 | markers/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7124 | markers/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1061 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6818 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0909 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0606 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4545 | commas/sentence | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1786 | tokens/100 tokens | 1697 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 14

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 27 | sentences | 27 |  |
| `sentence.length.mean` | 27.963 | tokens/sentence | 27 |  |
| `sentence.length.median` | 22 | tokens/sentence | 27 |  |
| `sentence.length.stdev` | 27.5392 | tokens | 27 |  |
| `sentence.length.percentiles` | {"p10": 6.4, "p25": 15.5, "p75": 30.5, "p90": 46.4} | tokens | 27 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 1, "16-20": 5, "21-25": 5, "26-30": 3, "31-40": 2, "41+": 5, "6-10": 3} | sentences | 27 |  |
| `sentence.length.cv` | 0.9848 | ratio | 27 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 4.5 | sentences/paragraph | 6 |  |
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
| `syntax.passive_sentence_ratio` | 0.1481 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7778 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1481 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0741 | commas/sentence | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3974 | tokens/100 tokens | 755 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 15

Section ID: `s016`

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
| `dialogue.character_ratio` | 0.0995 | ratio | 17 |  |
| `lexical.token_count` | 1183 | tokens | 1183 |  |
| `lexical.type_count` | 514 | types | 514 |  |
| `lexical.type_token_ratio` | 0.4345 | ratio | 1183 |  |
| `lexical.mattr` | 0.8281 | ratio | 1183 |  |
| `lexical.mtld` | 118.8622 | tokens/factor | 1183 |  |
| `lexical.hapax_ratio` | 0.3094 | ratio | 1183 |  |
| `repetition.repeated_content_word_types` | 88 | types | 612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "hussey"}, {"count": 10, "word": "us"}, {"count": 9, "word": "clam"}, {"count": 9, "word": "mrs"}, {"count": 9, "word": "queequeg"}, {"count": 7, "word": "chowder"}, {"count": 6, "word": "little"}, {"count": 6, "word": "pots"}, {"count": 6, "word": "said"}, {"count": 6, "word": "supper"}, {"count": 5, "word": "cod"}, {"count": 5, "word": "first"}, {"count": 5, "word": "harpoon"}, {"count": 5, "word": "one"}, {"count": 5, "word": "till"}, {"count": 5, "word": "try"}, {"count": 4, "word": "came"}, {"count": 4, "word": "hosea"}, {"count": 4, "word": "man"}, {"count": 4, "word": "old"}] | word-count list | 612 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 63 | ngram types | 1183 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "mrs hussey"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "said i"}, {"count": 3, "n": 3, "ngram": "clam or cod"}, {"count": 3, "n": 3, "ngram": "the try pots"}, {"count": 3, "n": 2, "ngram": "a supper"}, {"count": 3, "n": 2, "ngram": "chowder for"}, {"count": 3, "n": 2, "ngram": "clam or"}, {"count": 3, "n": 2, "ngram": "his harpoon"}, {"count": 3, "n": 2, "ngram": "hosea hussey"}] | ngram-count list | 1183 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0784 | ratio | 612 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.3685 | score | 1183 |  |
| `readability.flesch_kincaid_grade` | 11.2305 | grade | 1183 |  |
| `readability.coleman_liau_index` | 8.5524 | grade | 1183 |  |
| `readability.automated_readability_index` | 12.1231 | grade | 1183 |  |
| `readability.smog_index` | 11.6025 | grade | 45 |  |
| `syntax.clause_marker_rate` | 9.9746 | markers/100 tokens | 1183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2967 | markers/100 tokens | 1183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1304 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7391 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2609 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.087 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1739 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9298 | tokens/100 tokens | 1183 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 16

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 235 | sentences | 235 |  |
| `sentence.length.mean` | 23.3106 | tokens/sentence | 235 |  |
| `sentence.length.median` | 17 | tokens/sentence | 235 |  |
| `sentence.length.stdev` | 20.7597 | tokens | 235 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 30.0, "p90": 48.0} | tokens | 235 |  |
| `sentence.length.histogram` | {"0-5": 29, "11-15": 38, "16-20": 28, "21-25": 25, "26-30": 17, "31-40": 26, "41+": 32, "6-10": 40} | sentences | 235 |  |
| `sentence.length.cv` | 0.8906 | ratio | 235 |  |
| `paragraph.count` | 83 | paragraphs | 83 |  |
| `paragraph.sentence_count.mean` | 2.8313 | sentences/paragraph | 83 |  |
| `paragraph.word_count.mean` | 66 | tokens/paragraph | 83 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6386 | ratio | 83 |  |
| `dialogue.character_ratio` | 0.295 | ratio | 83 |  |
| `lexical.token_count` | 5478 | tokens | 5478 |  |
| `lexical.type_count` | 1534 | types | 1534 |  |
| `lexical.type_token_ratio` | 0.28 | ratio | 5478 |  |
| `lexical.mattr` | 0.8184 | ratio | 5478 |  |
| `lexical.mtld` | 95.3766 | tokens/factor | 5478 |  |
| `lexical.hapax_ratio` | 0.1844 | ratio | 5478 |  |
| `repetition.repeated_content_word_types` | 413 | types | 2795 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 49, "word": "captain"}, {"count": 42, "word": "bildad"}, {"count": 38, "word": "peleg"}, {"count": 32, "word": "ye"}, {"count": 30, "word": "thou"}, {"count": 27, "word": "old"}, {"count": 26, "word": "man"}, {"count": 23, "word": "one"}, {"count": 22, "word": "now"}, {"count": 22, "word": "said"}, {"count": 20, "word": "like"}, {"count": 19, "word": "ship"}, {"count": 17, "word": "ahab"}, {"count": 17, "word": "see"}, {"count": 17, "word": "well"}, {"count": 16, "word": "know"}, {"count": 16, "word": "lay"}, {"count": 15, "word": "little"}, {"count": 14, "word": "good"}, {"count": 14, "word": "never"}] | word-count list | 2795 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 408 | ngram types | 5478 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "captain peleg"}, {"count": 12, "n": 2, "ngram": "a little"}, {"count": 12, "n": 2, "ngram": "captain ahab"}, {"count": 11, "n": 2, "ngram": "the pequod"}, {"count": 10, "n": 2, "ngram": "young man"}, {"count": 8, "n": 2, "ngram": "captain bildad"}, {"count": 8, "n": 2, "ngram": "i thought"}, {"count": 8, "n": 2, "ngram": "the captain"}, {"count": 7, "n": 3, "ngram": "seven hundred and"}, {"count": 7, "n": 2, "ngram": "hundred and"}] | ngram-count list | 5478 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0927 | ratio | 2795 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.5363 | score | 5478 |  |
| `readability.flesch_kincaid_grade` | 10.5932 | grade | 5478 |  |
| `readability.coleman_liau_index` | 8.4233 | grade | 5478 |  |
| `readability.automated_readability_index` | 10.8775 | grade | 5478 |  |
| `readability.smog_index` | 11.7189 | grade | 230 |  |
| `syntax.clause_marker_rate` | 10.0402 | markers/100 tokens | 5478 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1256 | markers/100 tokens | 5478 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0936 | ratio | 235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4596 | ratio | 235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1489 | ratio | 235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0851 | ratio | 235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2809 | commas/sentence | 235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4604 | tokens/100 tokens | 5478 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 17

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 100 | sentences | 100 |  |
| `sentence.length.mean` | 22.81 | tokens/sentence | 100 |  |
| `sentence.length.median` | 18 | tokens/sentence | 100 |  |
| `sentence.length.stdev` | 19.1925 | tokens | 100 |  |
| `sentence.length.percentiles` | {"p10": 4.9, "p25": 7.75, "p75": 33.25, "p90": 47.1} | tokens | 100 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 12, "16-20": 14, "21-25": 9, "26-30": 6, "31-40": 15, "41+": 13, "6-10": 16} | sentences | 100 |  |
| `sentence.length.cv` | 0.8414 | ratio | 100 |  |
| `paragraph.count` | 31 | paragraphs | 31 |  |
| `paragraph.sentence_count.mean` | 3.2258 | sentences/paragraph | 31 |  |
| `paragraph.word_count.mean` | 73.5806 | tokens/paragraph | 31 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3871 | ratio | 31 |  |
| `dialogue.character_ratio` | 0.1544 | ratio | 31 |  |
| `lexical.token_count` | 2281 | tokens | 2281 |  |
| `lexical.type_count` | 812 | types | 812 |  |
| `lexical.type_token_ratio` | 0.356 | ratio | 2281 |  |
| `lexical.mattr` | 0.8272 | ratio | 2281 |  |
| `lexical.mtld` | 114.7917 | tokens/factor | 2281 |  |
| `lexical.hapax_ratio` | 0.2411 | ratio | 2281 |  |
| `repetition.repeated_content_word_types` | 165 | types | 1055 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 23, "word": "queequeg"}, {"count": 12, "word": "one"}, {"count": 12, "word": "said"}, {"count": 10, "word": "ramadan"}, {"count": 9, "word": "thought"}, {"count": 8, "word": "door"}, {"count": 8, "word": "open"}, {"count": 7, "word": "must"}, {"count": 7, "word": "time"}, {"count": 6, "word": "get"}, {"count": 6, "word": "great"}, {"count": 6, "word": "just"}, {"count": 6, "word": "landlady"}, {"count": 5, "word": "bed"}, {"count": 5, "word": "matter"}, {"count": 5, "word": "now"}, {"count": 5, "word": "room"}, {"count": 5, "word": "towards"}, {"count": 5, "word": "upon"}, {"count": 5, "word": "way"}] | word-count list | 1055 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 124 | ngram types | 2281 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the door"}, {"count": 7, "n": 2, "ngram": "said i"}, {"count": 6, "n": 2, "ngram": "his ramadan"}, {"count": 6, "n": 2, "ngram": "the landlady"}, {"count": 5, "n": 3, "ngram": "queequeg said i"}, {"count": 5, "n": 2, "ngram": "a great"}, {"count": 5, "n": 2, "ngram": "queequeg said"}, {"count": 5, "n": 2, "ngram": "the matter"}, {"count": 4, "n": 3, "ngram": "matter with you"}, {"count": 4, "n": 3, "ngram": "the matter with"}] | ngram-count list | 2281 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0455 | ratio | 1055 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.9482 | score | 2281 |  |
| `readability.flesch_kincaid_grade` | 10.0637 | grade | 2281 |  |
| `readability.coleman_liau_index` | 8.1985 | grade | 2281 |  |
| `readability.automated_readability_index` | 10.3426 | grade | 2281 |  |
| `readability.smog_index` | 11.3296 | grade | 99 |  |
| `syntax.clause_marker_rate` | 10.5655 | markers/100 tokens | 2281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6826 | markers/100 tokens | 2281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.06 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.46 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.13 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.19 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.95 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3591 | tokens/100 tokens | 2281 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 18

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 61 | sentences | 61 |  |
| `sentence.length.mean` | 22.1803 | tokens/sentence | 61 |  |
| `sentence.length.median` | 18 | tokens/sentence | 61 |  |
| `sentence.length.stdev` | 19.303 | tokens | 61 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 25.0, "p90": 41.0} | tokens | 61 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 9, "16-20": 7, "21-25": 13, "26-30": 5, "31-40": 3, "41+": 7, "6-10": 12} | sentences | 61 |  |
| `sentence.length.cv` | 0.8703 | ratio | 61 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 2.3462 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 52.0385 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6538 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.5041 | ratio | 26 |  |
| `lexical.token_count` | 1353 | tokens | 1353 |  |
| `lexical.type_count` | 550 | types | 550 |  |
| `lexical.type_token_ratio` | 0.4065 | ratio | 1353 |  |
| `lexical.mattr` | 0.8388 | ratio | 1353 |  |
| `lexical.mtld` | 124.3633 | tokens/factor | 1353 |  |
| `lexical.hapax_ratio` | 0.2653 | ratio | 1353 |  |
| `repetition.repeated_content_word_types` | 124 | types | 741 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "said"}, {"count": 13, "word": "peleg"}, {"count": 12, "word": "thou"}, {"count": 11, "word": "queequeg"}, {"count": 10, "word": "bildad"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "quohog"}, {"count": 6, "word": "church"}, {"count": 6, "word": "cried"}, {"count": 6, "word": "hands"}, {"count": 6, "word": "now"}, {"count": 5, "word": "deacon"}, {"count": 5, "word": "death"}, {"count": 5, "word": "mean"}, {"count": 5, "word": "never"}, {"count": 5, "word": "say"}, {"count": 5, "word": "us"}, {"count": 5, "word": "young"}, {"count": 4, "word": "come"}, {"count": 4, "word": "every"}] | word-count list | 741 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 94 | ngram types | 1353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "i say"}, {"count": 4, "n": 2, "ngram": "said i"}, {"count": 3, "n": 3, "ngram": "and the judgment"}, {"count": 3, "n": 3, "ngram": "death and the"}, {"count": 3, "n": 3, "ngram": "first congregational church"}, {"count": 3, "n": 3, "ngram": "the judgment then"}, {"count": 3, "n": 2, "ngram": "captain peleg"}, {"count": 3, "n": 2, "ngram": "congregational church"}, {"count": 3, "n": 2, "ngram": "cried peleg"}, {"count": 3, "n": 2, "ngram": "deacon deuteronomy"}] | ngram-count list | 1353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0918 | ratio | 741 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.2568 | score | 1353 |  |
| `readability.flesch_kincaid_grade` | 9.7148 | grade | 1353 |  |
| `readability.coleman_liau_index` | 8.6978 | grade | 1353 |  |
| `readability.automated_readability_index` | 10.6933 | grade | 1353 |  |
| `readability.smog_index` | 10.4541 | grade | 59 |  |
| `syntax.clause_marker_rate` | 7.9823 | markers/100 tokens | 1353 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8086 | markers/100 tokens | 1353 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.082 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7213 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2623 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1639 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5902 | commas/sentence | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0347 | tokens/100 tokens | 1353 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 19

Section ID: `s020`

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
| `dialogue.character_ratio` | 0.5662 | ratio | 36 |  |
| `lexical.token_count` | 1210 | tokens | 1210 |  |
| `lexical.type_count` | 422 | types | 422 |  |
| `lexical.type_token_ratio` | 0.3488 | ratio | 1210 |  |
| `lexical.mattr` | 0.8086 | ratio | 1210 |  |
| `lexical.mtld` | 88.2839 | tokens/factor | 1210 |  |
| `lexical.hapax_ratio` | 0.2041 | ratio | 1210 |  |
| `repetition.repeated_content_word_types` | 99 | types | 566 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "ye"}, {"count": 16, "word": "said"}, {"count": 11, "word": "us"}, {"count": 8, "word": "captain"}, {"count": 7, "word": "morning"}, {"count": 7, "word": "nothing"}, {"count": 7, "word": "pequod"}, {"count": 7, "word": "tell"}, {"count": 6, "word": "know"}, {"count": 6, "word": "ship"}, {"count": 6, "word": "stranger"}, {"count": 5, "word": "ahab"}, {"count": 5, "word": "elijah"}, {"count": 5, "word": "hav'n't"}, {"count": 5, "word": "leg"}, {"count": 5, "word": "queequeg"}, {"count": 4, "word": "em"}, {"count": 4, "word": "heard"}, {"count": 4, "word": "left"}, {"count": 4, "word": "look"}] | word-count list | 566 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 86 | ngram types | 1210 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "said i"}, {"count": 6, "n": 2, "ngram": "the pequod"}, {"count": 5, "n": 2, "ngram": "captain ahab"}, {"count": 5, "n": 2, "ngram": "have ye"}, {"count": 5, "n": 2, "ngram": "nothing about"}, {"count": 4, "n": 2, "ngram": "all right"}, {"count": 4, "n": 2, "ngram": "the stranger"}, {"count": 3, "n": 3, "ngram": "morning to ye"}, {"count": 3, "n": 3, "ngram": "nothing about that"}, {"count": 3, "n": 3, "ngram": "to ye shipmates"}] | ngram-count list | 1210 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1078 | ratio | 566 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 76.3289 | score | 1210 |  |
| `readability.flesch_kincaid_grade` | 6.9695 | grade | 1210 |  |
| `readability.coleman_liau_index` | 6.4889 | grade | 1210 |  |
| `readability.automated_readability_index` | 6.544 | grade | 1210 |  |
| `readability.smog_index` | 9.2418 | grade | 69 |  |
| `syntax.clause_marker_rate` | 10.5785 | markers/100 tokens | 1210 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6281 | markers/100 tokens | 1210 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0704 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6197 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2817 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1127 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7746 | commas/sentence | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6612 | tokens/100 tokens | 1210 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 20

Section ID: `s021`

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
| `lexical.mattr` | 0.81 | ratio | 921 |  |
| `lexical.mtld` | 88.0703 | tokens/factor | 921 |  |
| `lexical.hapax_ratio` | 0.3094 | ratio | 921 |  |
| `repetition.repeated_content_word_types` | 65 | types | 449 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "board"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "bildad"}, {"count": 5, "word": "captain"}, {"count": 5, "word": "day"}, {"count": 5, "word": "long"}, {"count": 5, "word": "spare"}, {"count": 5, "word": "time"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "charity"}, {"count": 4, "word": "every"}, {"count": 4, "word": "peleg"}, {"count": 4, "word": "pequod"}, {"count": 4, "word": "things"}, {"count": 4, "word": "voyage"}, {"count": 4, "word": "whaling"}, {"count": 3, "word": "articles"}, {"count": 3, "word": "better"}, {"count": 3, "word": "last"}, {"count": 3, "word": "nothing"}] | word-count list | 449 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 921 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "on board"}, {"count": 4, "n": 2, "ngram": "the pequod"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "queequeg and i"}, {"count": 3, "n": 2, "ngram": "queequeg and"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "come on board"}, {"count": 2, "n": 3, "ngram": "coming on board"}, {"count": 2, "n": 3, "ngram": "fetching and carrying"}, {"count": 2, "n": 3, "ngram": "no telling how"}] | ngram-count list | 921 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0557 | ratio | 449 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.4133 | score | 921 |  |
| `readability.flesch_kincaid_grade` | 13.436 | grade | 921 |  |
| `readability.coleman_liau_index` | 9.2777 | grade | 921 |  |
| `readability.automated_readability_index` | 14.78 | grade | 921 |  |
| `readability.smog_index` | 13.0239 | grade | 30 |  |
| `syntax.clause_marker_rate` | 12.4864 | markers/100 tokens | 921 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2345 | markers/100 tokens | 921 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2581 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6774 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8065 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.76 | tokens/100 tokens | 921 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 21

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 74 | sentences | 74 |  |
| `sentence.length.mean` | 14.4865 | tokens/sentence | 74 |  |
| `sentence.length.median` | 11.5 | tokens/sentence | 74 |  |
| `sentence.length.stdev` | 13.0749 | tokens | 74 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 18.75, "p90": 30.7} | tokens | 74 |  |
| `sentence.length.histogram` | {"0-5": 21, "11-15": 10, "16-20": 10, "21-25": 4, "26-30": 6, "31-40": 4, "41+": 4, "6-10": 15} | sentences | 74 |  |
| `sentence.length.cv` | 0.9026 | ratio | 74 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 1.8974 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 27.4872 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7179 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.3107 | ratio | 39 |  |
| `lexical.token_count` | 1072 | tokens | 1072 |  |
| `lexical.type_count` | 483 | types | 483 |  |
| `lexical.type_token_ratio` | 0.4506 | ratio | 1072 |  |
| `lexical.mattr` | 0.8408 | ratio | 1072 |  |
| `lexical.mtld` | 111.4919 | tokens/factor | 1072 |  |
| `lexical.hapax_ratio` | 0.32 | ratio | 1072 |  |
| `repetition.repeated_content_word_types` | 75 | types | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "queequeg"}, {"count": 16, "word": "said"}, {"count": 13, "word": "ye"}, {"count": 10, "word": "going"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "elijah"}, {"count": 5, "word": "face"}, {"count": 5, "word": "now"}, {"count": 5, "word": "see"}, {"count": 5, "word": "us"}, {"count": 4, "word": "aboard"}, {"count": 4, "word": "last"}, {"count": 4, "word": "morning"}, {"count": 4, "word": "sleeper"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "board"}, {"count": 3, "word": "came"}, {"count": 3, "word": "captain"}, {"count": 3, "word": "come"}, {"count": 3, "word": "dim"}] | word-count list | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 1072 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "said i"}, {"count": 4, "n": 2, "ngram": "the sleeper"}, {"count": 4, "n": 2, "ngram": "to ye"}, {"count": 3, "n": 3, "ngram": "morning to ye"}, {"count": 3, "n": 2, "ngram": "be ye"}, {"count": 3, "n": 2, "ngram": "come on"}, {"count": 3, "n": 2, "ngram": "going aboard"}, {"count": 3, "n": 2, "ngram": "going to"}, {"count": 3, "n": 2, "ngram": "morning to"}, {"count": 3, "n": 2, "ngram": "never mind"}] | ngram-count list | 1072 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1067 | ratio | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.239 | score | 1072 |  |
| `readability.flesch_kincaid_grade` | 7.0738 | grade | 1072 |  |
| `readability.coleman_liau_index` | 7.8987 | grade | 1072 |  |
| `readability.automated_readability_index` | 6.6728 | grade | 1072 |  |
| `readability.smog_index` | 9.7372 | grade | 71 |  |
| `syntax.clause_marker_rate` | 7.556 | markers/100 tokens | 1072 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2649 | markers/100 tokens | 1072 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0676 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6757 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2432 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1622 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6622 | commas/sentence | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7724 | tokens/100 tokens | 1072 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 22

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 72 | sentences | 72 |  |
| `sentence.length.mean` | 22.75 | tokens/sentence | 72 |  |
| `sentence.length.median` | 15 | tokens/sentence | 72 |  |
| `sentence.length.stdev` | 26.7466 | tokens | 72 |  |
| `sentence.length.percentiles` | {"p10": 4.1, "p25": 8.0, "p75": 26.75, "p90": 43.0} | tokens | 72 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 14, "16-20": 8, "21-25": 6, "26-30": 5, "31-40": 5, "41+": 10, "6-10": 13} | sentences | 72 |  |
| `sentence.length.cv` | 1.1757 | ratio | 72 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 3.1304 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 71.2174 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3913 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.2577 | ratio | 23 |  |
| `lexical.token_count` | 1638 | tokens | 1638 |  |
| `lexical.type_count` | 662 | types | 662 |  |
| `lexical.type_token_ratio` | 0.4042 | ratio | 1638 |  |
| `lexical.mattr` | 0.8136 | ratio | 1638 |  |
| `lexical.mtld` | 109.4153 | tokens/factor | 1638 |  |
| `lexical.hapax_ratio` | 0.2729 | ratio | 1638 |  |
| `repetition.repeated_content_word_types` | 138 | types | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "bildad"}, {"count": 17, "word": "ye"}, {"count": 14, "word": "captain"}, {"count": 14, "word": "peleg"}, {"count": 10, "word": "spring"}, {"count": 9, "word": "now"}, {"count": 9, "word": "ship"}, {"count": 8, "word": "mr"}, {"count": 8, "word": "old"}, {"count": 7, "word": "starbuck"}, {"count": 6, "word": "come"}, {"count": 6, "word": "good"}, {"count": 6, "word": "last"}, {"count": 6, "word": "looked"}, {"count": 6, "word": "say"}, {"count": 5, "word": "anchor"}, {"count": 5, "word": "cabin"}, {"count": 5, "word": "pilot"}, {"count": 4, "word": "ahab"}, {"count": 4, "word": "almost"}] | word-count list | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 105 | ngram types | 1638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "captain peleg"}, {"count": 5, "n": 2, "ngram": "the cabin"}, {"count": 5, "n": 2, "ngram": "the ship"}, {"count": 4, "n": 3, "ngram": "luck to ye"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "captain bildad"}, {"count": 4, "n": 2, "ngram": "luck to"}, {"count": 4, "n": 2, "ngram": "mr starbuck"}, {"count": 4, "n": 2, "ngram": "the anchor"}] | ngram-count list | 1638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0773 | ratio | 880 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 64.6788 | score | 1638 |  |
| `readability.flesch_kincaid_grade` | 10.2221 | grade | 1638 |  |
| `readability.coleman_liau_index` | 8.4835 | grade | 1638 |  |
| `readability.automated_readability_index` | 11.05 | grade | 1638 |  |
| `readability.smog_index` | 10.5905 | grade | 68 |  |
| `syntax.clause_marker_rate` | 9.0354 | markers/100 tokens | 1638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1136 | markers/100 tokens | 1638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7222 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0417 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2361 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5556 | commas/sentence | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0379 | tokens/100 tokens | 1638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 23

Section ID: `s024`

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
| `readability.flesch_reading_ease` | 58.49 | score | 365 |  |
| `readability.flesch_kincaid_grade` | 10.435 | grade | 365 |  |
| `readability.coleman_liau_index` | 10.5299 | grade | 365 |  |
| `readability.automated_readability_index` | 11.5004 | grade | 365 |  |
| `readability.smog_index` | 13.1204 | grade | 17 | SMOG is unreliable with fewer than 30 sentences (found 17) |
| `syntax.clause_marker_rate` | 9.589 | markers/100 tokens | 365 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4795 | markers/100 tokens | 365 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1111 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8333 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4444 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8889 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6438 | tokens/100 tokens | 365 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 24

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 72 | sentences | 72 |  |
| `sentence.length.mean` | 23.0833 | tokens/sentence | 72 |  |
| `sentence.length.median` | 17.5 | tokens/sentence | 72 |  |
| `sentence.length.stdev` | 19.4299 | tokens | 72 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 38.0, "p90": 44.9} | tokens | 72 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 10, "16-20": 6, "21-25": 7, "26-30": 2, "31-40": 11, "41+": 12, "6-10": 12} | sentences | 72 |  |
| `sentence.length.cv` | 0.8417 | ratio | 72 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 69.25 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0016 | ratio | 24 |  |
| `lexical.token_count` | 1662 | tokens | 1662 |  |
| `lexical.type_count` | 700 | types | 700 |  |
| `lexical.type_token_ratio` | 0.4212 | ratio | 1662 |  |
| `lexical.mattr` | 0.804 | ratio | 1662 |  |
| `lexical.mtld` | 98.7448 | tokens/factor | 1662 |  |
| `lexical.hapax_ratio` | 0.3069 | ratio | 1662 |  |
| `repetition.repeated_content_word_types` | 116 | types | 830 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "whaling"}, {"count": 10, "word": "whale-ship"}, {"count": 10, "word": "world"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "first"}, {"count": 8, "word": "whalemen"}, {"count": 7, "word": "one"}, {"count": 6, "word": "business"}, {"count": 6, "word": "many"}, {"count": 6, "word": "way"}, {"count": 5, "word": "will"}, {"count": 4, "word": "famous"}, {"count": 4, "word": "great"}, {"count": 4, "word": "man"}, {"count": 4, "word": "mighty"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "say"}, {"count": 4, "word": "true"}, {"count": 4, "word": "upon"}] | word-count list | 830 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 84 | ngram types | 1662 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale-ship"}, {"count": 7, "n": 2, "ngram": "the world"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 4, "n": 3, "ngram": "business of whaling"}, {"count": 4, "n": 2, "ngram": "business of"}, {"count": 4, "n": 2, "ngram": "no famous"}, {"count": 4, "n": 2, "ngram": "of whaling"}, {"count": 4, "n": 2, "ngram": "the first"}, {"count": 3, "n": 3, "ngram": "upon the whole"}, {"count": 3, "n": 2, "ngram": "honor and"}] | ngram-count list | 1662 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0699 | ratio | 830 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.5975 | score | 1648 |  |
| `readability.flesch_kincaid_grade` | 12.0507 | grade | 1648 |  |
| `readability.coleman_liau_index` | 10.548 | grade | 1648 |  |
| `readability.automated_readability_index` | 12.4538 | grade | 1648 |  |
| `readability.smog_index` | 14.1812 | grade | 70 |  |
| `syntax.clause_marker_rate` | 10.1685 | markers/100 tokens | 1662 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6931 | markers/100 tokens | 1662 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4861 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1944 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1667 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8889 | commas/sentence | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6847 | tokens/100 tokens | 1662 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 25

Section ID: `s026`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 15 | sentences | 15 |  |
| `sentence.length.mean` | 18.8 | tokens/sentence | 15 |  |
| `sentence.length.median` | 20 | tokens/sentence | 15 |  |
| `sentence.length.stdev` | 8.1666 | tokens | 15 |  |
| `sentence.length.percentiles` | {"p10": 9.6, "p25": 15.5, "p75": 21.0, "p90": 29.2} | tokens | 15 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 5, "21-25": 3, "26-30": 2, "31-40": 1, "41+": 0, "6-10": 1} | sentences | 15 |  |
| `sentence.length.cv` | 0.4344 | ratio | 15 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 56.4 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 282 | tokens | 282 |  |
| `lexical.type_count` | 165 | types | 165 |  |
| `lexical.type_token_ratio` | 0.5851 | ratio | 282 |  |
| `lexical.mattr` | 0.8127 | ratio | 282 |  |
| `lexical.mtld` | 85.8671 | tokens/factor | 282 |  |
| `lexical.hapax_ratio` | 0.4184 | ratio | 282 |  |
| `repetition.repeated_content_word_types` | 17 | types | 140 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "oil"}, {"count": 3, "word": "coronation"}, {"count": 3, "word": "state"}, {"count": 2, "word": "advocate"}, {"count": 2, "word": "anoint"}, {"count": 2, "word": "certain"}, {"count": 2, "word": "dignity"}, {"count": 2, "word": "even"}, {"count": 2, "word": "facts"}, {"count": 2, "word": "head"}, {"count": 2, "word": "kings"}, {"count": 2, "word": "man"}, {"count": 2, "word": "might"}, {"count": 2, "word": "much"}, {"count": 2, "word": "process"}, {"count": 2, "word": "queens"}, {"count": 2, "word": "well"}] | word-count list | 140 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8 | ngram types | 282 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "oil nor"}, {"count": 2, "n": 3, "ngram": "kings and queens"}, {"count": 2, "n": 2, "ngram": "an advocate"}, {"count": 2, "n": 2, "ngram": "and queens"}, {"count": 2, "n": 2, "ngram": "dignity of"}, {"count": 2, "n": 2, "ngram": "kings and"}, {"count": 2, "n": 2, "ngram": "of state"}, {"count": 2, "n": 2, "ngram": "they anoint"}] | ngram-count list | 282 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0929 | ratio | 140 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.69 | score | 282 |  |
| `readability.flesch_kincaid_grade` | 10.2168 | grade | 282 |  |
| `readability.coleman_liau_index` | 9.2322 | grade | 282 |  |
| `readability.automated_readability_index` | 9.8698 | grade | 282 |  |
| `readability.smog_index` | 12.6639 | grade | 14 | SMOG is unreliable with fewer than 30 sentences (found 14) |
| `syntax.clause_marker_rate` | 12.4113 | markers/100 tokens | 282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.383 | markers/100 tokens | 282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0667 | commas/sentence | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.9007 | tokens/100 tokens | 282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 26

Section ID: `s027`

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
| `readability.flesch_reading_ease` | 49.1764 | score | 1219 |  |
| `readability.flesch_kincaid_grade` | 13.971 | grade | 1219 |  |
| `readability.coleman_liau_index` | 10.1494 | grade | 1219 |  |
| `readability.automated_readability_index` | 15.3715 | grade | 1219 |  |
| `readability.smog_index` | 14.7317 | grade | 40 |  |
| `syntax.clause_marker_rate` | 11.5669 | markers/100 tokens | 1219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9221 | markers/100 tokens | 1219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0732 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7317 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0488 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1707 | ratio | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 41 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4766 | tokens/100 tokens | 1219 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 27

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 56 | sentences | 56 |  |
| `sentence.length.mean` | 29.8214 | tokens/sentence | 56 |  |
| `sentence.length.median` | 25 | tokens/sentence | 56 |  |
| `sentence.length.stdev` | 20.4617 | tokens | 56 |  |
| `sentence.length.percentiles` | {"p10": 9.5, "p25": 15.0, "p75": 42.0, "p90": 58.5} | tokens | 56 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 10, "16-20": 6, "21-25": 6, "26-30": 6, "31-40": 4, "41+": 17, "6-10": 3} | sentences | 56 |  |
| `sentence.length.cv` | 0.6861 | ratio | 56 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 5.6 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 167 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0 | ratio | 10 |  |
| `lexical.token_count` | 1670 | tokens | 1670 |  |
| `lexical.type_count` | 731 | types | 731 |  |
| `lexical.type_token_ratio` | 0.4377 | ratio | 1670 |  |
| `lexical.mattr` | 0.8127 | ratio | 1670 |  |
| `lexical.mtld` | 100.1633 | tokens/factor | 1670 |  |
| `lexical.hapax_ratio` | 0.3299 | ratio | 1670 |  |
| `repetition.repeated_content_word_types` | 111 | types | 837 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "one"}, {"count": 6, "word": "like"}, {"count": 6, "word": "little"}, {"count": 6, "word": "long"}, {"count": 6, "word": "many"}, {"count": 6, "word": "stubb"}, {"count": 5, "word": "american"}, {"count": 5, "word": "fishery"}, {"count": 5, "word": "men"}, {"count": 4, "word": "called"}, {"count": 4, "word": "daggoo"}, {"count": 4, "word": "flask"}, {"count": 4, "word": "great"}, {"count": 4, "word": "harpooneers"}, {"count": 4, "word": "mate"}, {"count": 4, "word": "native"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "pequod's"}, {"count": 4, "word": "pipe"}] | word-count list | 837 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1670 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the american"}, {"count": 4, "n": 2, "ngram": "the great"}, {"count": 3, "n": 3, "ngram": "a sort of"}, {"count": 3, "n": 2, "ngram": "a sort"}, {"count": 3, "n": 2, "ngram": "his pipe"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "sort of"}, {"count": 3, "n": 2, "ngram": "the pequod"}, {"count": 3, "n": 2, "ngram": "the pequod's"}, {"count": 2, "n": 3, "ngram": "a native of"}] | ngram-count list | 1670 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0358 | ratio | 837 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.9264 | score | 1670 |  |
| `readability.flesch_kincaid_grade` | 13.8388 | grade | 1670 |  |
| `readability.coleman_liau_index` | 9.8647 | grade | 1670 |  |
| `readability.automated_readability_index` | 15.0907 | grade | 1670 |  |
| `readability.smog_index` | 14.3184 | grade | 55 |  |
| `syntax.clause_marker_rate` | 8.8623 | markers/100 tokens | 1670 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1317 | markers/100 tokens | 1670 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0893 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7321 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0714 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5536 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.497 | tokens/100 tokens | 1670 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 28

Section ID: `s029`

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
| `dialogue.character_ratio` | 0.0176 | ratio | 8 |  |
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
| `readability.flesch_reading_ease` | 43.5032 | score | 1400 |  |
| `readability.flesch_kincaid_grade` | 15.4724 | grade | 1400 |  |
| `readability.coleman_liau_index` | 10.3432 | grade | 1400 |  |
| `readability.automated_readability_index` | 16.8892 | grade | 1400 |  |
| `readability.smog_index` | 15.1187 | grade | 42 |  |
| `syntax.clause_marker_rate` | 10.7143 | markers/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8571 | markers/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1395 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6512 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.1163 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.7143 | tokens/100 tokens | 1400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 29

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 54 | sentences | 54 |  |
| `sentence.length.mean` | 22.1852 | tokens/sentence | 54 |  |
| `sentence.length.median` | 19 | tokens/sentence | 54 |  |
| `sentence.length.stdev` | 18.4532 | tokens | 54 |  |
| `sentence.length.percentiles` | {"p10": 5.3, "p25": 12.0, "p75": 26.5, "p90": 38.4} | tokens | 54 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 9, "16-20": 11, "21-25": 8, "26-30": 5, "31-40": 4, "41+": 5, "6-10": 6} | sentences | 54 |  |
| `sentence.length.cv` | 0.8318 | ratio | 54 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 4.9091 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 108.9091 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4545 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.4736 | ratio | 11 |  |
| `lexical.token_count` | 1198 | tokens | 1198 |  |
| `lexical.type_count` | 529 | types | 529 |  |
| `lexical.type_token_ratio` | 0.4416 | ratio | 1198 |  |
| `lexical.mattr` | 0.8379 | ratio | 1198 |  |
| `lexical.mtld` | 119.1248 | tokens/factor | 1198 |  |
| `lexical.hapax_ratio` | 0.3155 | ratio | 1198 |  |
| `repetition.repeated_content_word_types` | 76 | types | 577 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "old"}, {"count": 10, "word": "stubb"}, {"count": 8, "word": "like"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "man"}, {"count": 7, "word": "queer"}, {"count": 6, "word": "now"}, {"count": 4, "word": "goes"}, {"count": 4, "word": "know"}, {"count": 4, "word": "said"}, {"count": 4, "word": "sir"}, {"count": 4, "word": "sort"}, {"count": 4, "word": "well"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "called"}, {"count": 3, "word": "clear"}, {"count": 3, "word": "days"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "dog"}, {"count": 3, "word": "go"}] | word-count list | 577 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 33 | ngram types | 1198 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "old man"}, {"count": 5, "n": 2, "ngram": "the old"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 3, "n": 3, "ngram": "a sort of"}, {"count": 3, "n": 2, "ngram": "a sort"}, {"count": 3, "n": 2, "ngram": "here goes"}, {"count": 2, "n": 3, "ngram": "a donkey and"}, {"count": 2, "n": 3, "ngram": "old man stubb"}, {"count": 2, "n": 3, "ngram": "so here goes"}, {"count": 2, "n": 3, "ngram": "ten times a"}] | ngram-count list | 1198 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0433 | ratio | 577 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.1384 | score | 1198 |  |
| `readability.flesch_kincaid_grade` | 9.2313 | grade | 1198 |  |
| `readability.coleman_liau_index` | 7.7161 | grade | 1198 |  |
| `readability.automated_readability_index` | 9.7577 | grade | 1198 |  |
| `readability.smog_index` | 10.6965 | grade | 53 |  |
| `syntax.clause_marker_rate` | 10.4341 | markers/100 tokens | 1198 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5075 | markers/100 tokens | 1198 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0926 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7222 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1481 | ratio | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2407 | commas/sentence | 54 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.419 | tokens/100 tokens | 1198 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 30

Section ID: `s031`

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
| `readability.flesch_reading_ease` | 70.8707 | score | 290 |  |
| `readability.flesch_kincaid_grade` | 8.5203 | grade | 290 |  |
| `readability.coleman_liau_index` | 7.9131 | grade | 290 |  |
| `readability.automated_readability_index` | 9.0665 | grade | 290 |  |
| `readability.smog_index` | 9.7842 | grade | 14 | SMOG is unreliable with fewer than 30 sentences (found 14) |
| `syntax.clause_marker_rate` | 8.6207 | markers/100 tokens | 290 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7931 | markers/100 tokens | 290 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0625 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6875 | commas/sentence | 16 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0345 | tokens/100 tokens | 290 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 31

Section ID: `s032`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 64 | sentences | 64 |  |
| `sentence.length.mean` | 13.4219 | tokens/sentence | 64 |  |
| `sentence.length.median` | 9 | tokens/sentence | 64 |  |
| `sentence.length.stdev` | 11.3452 | tokens | 64 |  |
| `sentence.length.percentiles` | {"p10": 3.3, "p25": 6.0, "p75": 17.5, "p90": 27.8} | tokens | 64 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 10, "16-20": 5, "21-25": 6, "26-30": 1, "31-40": 3, "41+": 3, "6-10": 21} | sentences | 64 |  |
| `sentence.length.cv` | 0.8453 | ratio | 64 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 8 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 107.375 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0.625 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.962 | ratio | 8 |  |
| `lexical.token_count` | 859 | tokens | 859 |  |
| `lexical.type_count` | 313 | types | 313 |  |
| `lexical.type_token_ratio` | 0.3644 | ratio | 859 |  |
| `lexical.mattr` | 0.7913 | ratio | 859 |  |
| `lexical.mtld` | 81.6368 | tokens/factor | 859 |  |
| `lexical.hapax_ratio` | 0.2165 | ratio | 859 |  |
| `repetition.repeated_content_word_types` | 67 | types | 399 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "flask"}, {"count": 10, "word": "says"}, {"count": 10, "word": "stubb"}, {"count": 9, "word": "man"}, {"count": 9, "word": "wise"}, {"count": 8, "word": "kicked"}, {"count": 7, "word": "kick"}, {"count": 7, "word": "leg"}, {"count": 7, "word": "old"}, {"count": 7, "word": "ye"}, {"count": 6, "word": "ahab"}, {"count": 5, "word": "insult"}, {"count": 5, "word": "now"}, {"count": 5, "word": "pyramid"}, {"count": 4, "word": "know"}, {"count": 4, "word": "look"}, {"count": 4, "word": "sort"}, {"count": 4, "word": "think"}, {"count": 4, "word": "thinks"}, {"count": 4, "word": "well"}] | word-count list | 399 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 63 | ngram types | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "wise stubb"}, {"count": 5, "n": 2, "ngram": "says i"}, {"count": 4, "n": 2, "ngram": "says he"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "thinks i"}, {"count": 3, "n": 3, "ngram": "a sort of"}, {"count": 3, "n": 3, "ngram": "do you think"}, {"count": 3, "n": 2, "ngram": "a sort"}, {"count": 3, "n": 2, "ngram": "ivory leg"}, {"count": 3, "n": 2, "ngram": "kicked by"}] | ngram-count list | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1203 | ratio | 399 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 87.2209 | score | 859 |  |
| `readability.flesch_kincaid_grade` | 4.4811 | grade | 859 |  |
| `readability.coleman_liau_index` | 4.4676 | grade | 859 |  |
| `readability.automated_readability_index` | 3.3611 | grade | 859 |  |
| `readability.smog_index` | 7.3871 | grade | 63 |  |
| `syntax.clause_marker_rate` | 6.9849 | markers/100 tokens | 859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.376 | markers/100 tokens | 859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0781 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6875 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2656 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1875 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6875 | commas/sentence | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1164 | tokens/100 tokens | 859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 32

Section ID: `s033`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 248 | sentences | 248 |  |
| `sentence.length.mean` | 20.7218 | tokens/sentence | 248 |  |
| `sentence.length.median` | 18 | tokens/sentence | 248 |  |
| `sentence.length.stdev` | 14.4621 | tokens | 248 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 28.0, "p90": 36.0} | tokens | 248 |  |
| `sentence.length.histogram` | {"0-5": 21, "11-15": 35, "16-20": 45, "21-25": 36, "26-30": 24, "31-40": 24, "41+": 20, "6-10": 43} | sentences | 248 |  |
| `sentence.length.cv` | 0.6979 | ratio | 248 |  |
| `paragraph.count` | 47 | paragraphs | 47 |  |
| `paragraph.sentence_count.mean` | 5.2766 | sentences/paragraph | 47 |  |
| `paragraph.word_count.mean` | 109.3404 | tokens/paragraph | 47 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0638 | ratio | 47 |  |
| `dialogue.character_ratio` | 0.033 | ratio | 47 |  |
| `lexical.token_count` | 5139 | tokens | 5139 |  |
| `lexical.type_count` | 1509 | types | 1509 |  |
| `lexical.type_token_ratio` | 0.2936 | ratio | 5139 |  |
| `lexical.mattr` | 0.8091 | ratio | 5139 |  |
| `lexical.mtld` | 83.9729 | tokens/factor | 5139 |  |
| `lexical.hapax_ratio` | 0.1956 | ratio | 5139 |  |
| `repetition.repeated_content_word_types` | 410 | types | 2644 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 99, "word": "whale"}, {"count": 41, "word": "whales"}, {"count": 21, "word": "fish"}, {"count": 20, "word": "book"}, {"count": 17, "word": "great"}, {"count": 17, "word": "porpoise"}, {"count": 16, "word": "sperm"}, {"count": 16, "word": "upon"}, {"count": 14, "word": "among"}, {"count": 14, "word": "chapter"}, {"count": 14, "word": "folio"}, {"count": 14, "word": "ii"}, {"count": 14, "word": "one"}, {"count": 13, "word": "back"}, {"count": 13, "word": "greenland"}, {"count": 13, "word": "known"}, {"count": 13, "word": "may"}, {"count": 12, "word": "octavo"}, {"count": 12, "word": "though"}, {"count": 12, "word": "will"}] | word-count list | 2644 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 386 | ngram types | 5139 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "whale the"}, {"count": 16, "n": 2, "ngram": "sperm whale"}, {"count": 15, "n": 2, "ngram": "the whale"}, {"count": 13, "n": 2, "ngram": "the greenland"}, {"count": 11, "n": 2, "ngram": "the great"}, {"count": 10, "n": 3, "ngram": "the greenland whale"}, {"count": 10, "n": 2, "ngram": "greenland whale"}, {"count": 10, "n": 2, "ngram": "the whales"}, {"count": 9, "n": 3, "ngram": "the sperm whale"}, {"count": 9, "n": 2, "ngram": "right whale"}] | ngram-count list | 5139 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0707 | ratio | 2644 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.7932 | score | 5134 |  |
| `readability.flesch_kincaid_grade` | 10.8226 | grade | 5134 |  |
| `readability.coleman_liau_index` | 9.8419 | grade | 5134 |  |
| `readability.automated_readability_index` | 10.7187 | grade | 5134 |  |
| `readability.smog_index` | 12.8198 | grade | 245 |  |
| `syntax.clause_marker_rate` | 8.3285 | markers/100 tokens | 5139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3275 | markers/100 tokens | 5139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1613 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.375 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0202 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0242 | ratio | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5645 | commas/sentence | 248 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6929 | tokens/100 tokens | 5139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 33

Section ID: `s034`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 23 | sentences | 23 |  |
| `sentence.length.mean` | 41.913 | tokens/sentence | 23 |  |
| `sentence.length.median` | 33 | tokens/sentence | 23 |  |
| `sentence.length.stdev` | 27.9206 | tokens | 23 |  |
| `sentence.length.percentiles` | {"p10": 20.0, "p25": 26.0, "p75": 48.5, "p90": 86.2} | tokens | 23 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 2, "21-25": 2, "26-30": 4, "31-40": 5, "41+": 8, "6-10": 0} | sentences | 23 |  |
| `sentence.length.cv` | 0.6662 | ratio | 23 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 2.875 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 120.5 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0 | ratio | 8 |  |
| `lexical.token_count` | 964 | tokens | 964 |  |
| `lexical.type_count` | 468 | types | 468 |  |
| `lexical.type_token_ratio` | 0.4855 | ratio | 964 |  |
| `lexical.mattr` | 0.8296 | ratio | 964 |  |
| `lexical.mtld` | 105.851 | tokens/factor | 964 |  |
| `lexical.hapax_ratio` | 0.3506 | ratio | 964 |  |
| `repetition.repeated_content_word_types` | 71 | types | 496 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "though"}, {"count": 5, "word": "captain"}, {"count": 4, "word": "ever"}, {"count": 4, "word": "harpooneer"}, {"count": 4, "word": "men"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "upon"}, {"count": 4, "word": "will"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "captain's"}, {"count": 3, "word": "fishery"}, {"count": 3, "word": "forms"}, {"count": 3, "word": "good"}, {"count": 3, "word": "grand"}, {"count": 3, "word": "man"}, {"count": 3, "word": "officer"}, {"count": 3, "word": "quarter-deck"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "specksynder"}] | word-count list | 496 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 30 | ngram types | 964 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "and though"}, {"count": 3, "n": 2, "ngram": "the captain's"}, {"count": 3, "n": 2, "ngram": "the specksynder"}, {"count": 2, "n": 3, "ngram": "forms and usages"}, {"count": 2, "n": 3, "ngram": "lodged in the"}, {"count": 2, "n": 3, "ngram": "of the sea"}, {"count": 2, "n": 3, "ngram": "the command of"}, {"count": 2, "n": 2, "ngram": "a place"}, {"count": 2, "n": 2, "ngram": "a whaling"}, {"count": 2, "n": 2, "ngram": "and usages"}] | ngram-count list | 964 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0262 | ratio | 496 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 25.1917 | score | 964 |  |
| `readability.flesch_kincaid_grade` | 20.6312 | grade | 964 |  |
| `readability.coleman_liau_index` | 12.0766 | grade | 964 |  |
| `readability.automated_readability_index` | 23.35 | grade | 964 |  |
| `readability.smog_index` | 19.3787 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 10.6846 | markers/100 tokens | 964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7718 | markers/100 tokens | 964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3478 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7826 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0435 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.8696 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.556 | tokens/100 tokens | 964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 34

Section ID: `s035`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 79 | sentences | 79 |  |
| `sentence.length.mean` | 27.7595 | tokens/sentence | 79 |  |
| `sentence.length.median` | 24 | tokens/sentence | 79 |  |
| `sentence.length.stdev` | 19.1458 | tokens | 79 |  |
| `sentence.length.percentiles` | {"p10": 8.6, "p25": 15.0, "p75": 39.0, "p90": 56.2} | tokens | 79 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 13, "16-20": 12, "21-25": 7, "26-30": 9, "31-40": 13, "41+": 16, "6-10": 1} | sentences | 79 |  |
| `sentence.length.cv` | 0.6897 | ratio | 79 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 6.5833 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 182.75 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.0054 | ratio | 12 |  |
| `lexical.token_count` | 2193 | tokens | 2193 |  |
| `lexical.type_count` | 880 | types | 880 |  |
| `lexical.type_token_ratio` | 0.4013 | ratio | 2193 |  |
| `lexical.mattr` | 0.8267 | ratio | 2193 |  |
| `lexical.mtld` | 103.7789 | tokens/factor | 2193 |  |
| `lexical.hapax_ratio` | 0.3014 | ratio | 2193 |  |
| `repetition.repeated_content_word_types` | 138 | types | 1079 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "flask"}, {"count": 13, "word": "ahab"}, {"count": 12, "word": "cabin"}, {"count": 8, "word": "dinner"}, {"count": 7, "word": "little"}, {"count": 6, "word": "harpooneers"}, {"count": 6, "word": "table"}, {"count": 5, "word": "dough-boy"}, {"count": 5, "word": "head"}, {"count": 5, "word": "like"}, {"count": 5, "word": "lived"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "stubb"}, {"count": 5, "word": "tashtego"}, {"count": 5, "word": "three"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "air"}, {"count": 4, "word": "beef"}] | word-count list | 1079 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 66 | ngram types | 2193 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the cabin"}, {"count": 4, "n": 2, "ngram": "the deck"}, {"count": 4, "n": 2, "ngram": "the first"}, {"count": 4, "n": 2, "ngram": "the harpooneers"}, {"count": 3, "n": 2, "ngram": "ahab and"}, {"count": 3, "n": 2, "ngram": "and yet"}, {"count": 3, "n": 2, "ngram": "dinner mr"}, {"count": 3, "n": 2, "ngram": "so much"}, {"count": 3, "n": 2, "ngram": "the last"}, {"count": 3, "n": 2, "ngram": "to say"}] | ngram-count list | 2193 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0343 | ratio | 1079 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.0314 | score | 2193 |  |
| `readability.flesch_kincaid_grade` | 13.1261 | grade | 2193 |  |
| `readability.coleman_liau_index` | 10.1502 | grade | 2193 |  |
| `readability.automated_readability_index` | 14.2576 | grade | 2193 |  |
| `readability.smog_index` | 13.6191 | grade | 78 |  |
| `syntax.clause_marker_rate` | 9.8495 | markers/100 tokens | 2193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0584 | markers/100 tokens | 2193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1139 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5696 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0253 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0886 | ratio | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7848 | commas/sentence | 79 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5048 | tokens/100 tokens | 2193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 35

Section ID: `s036`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 64 | sentences | 64 |  |
| `sentence.length.mean` | 39.6562 | tokens/sentence | 64 |  |
| `sentence.length.median` | 32 | tokens/sentence | 64 |  |
| `sentence.length.stdev` | 29.5768 | tokens | 64 |  |
| `sentence.length.percentiles` | {"p10": 9.6, "p25": 20.0, "p75": 53.0, "p90": 78.7} | tokens | 64 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 7, "21-25": 6, "26-30": 8, "31-40": 10, "41+": 23, "6-10": 4} | sentences | 64 |  |
| `sentence.length.cv` | 0.7458 | ratio | 64 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 4.5714 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 181.2857 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1429 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.0403 | ratio | 14 |  |
| `lexical.token_count` | 2538 | tokens | 2538 |  |
| `lexical.type_count` | 1028 | types | 1028 |  |
| `lexical.type_token_ratio` | 0.405 | ratio | 2538 |  |
| `lexical.mattr` | 0.8301 | ratio | 2538 |  |
| `lexical.mtld` | 117.5732 | tokens/factor | 2538 |  |
| `lexical.hapax_ratio` | 0.292 | ratio | 2538 |  |
| `repetition.repeated_content_word_types` | 198 | types | 1307 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "one"}, {"count": 11, "word": "mast-head"}, {"count": 11, "word": "upon"}, {"count": 9, "word": "sea"}, {"count": 8, "word": "captain"}, {"count": 7, "word": "even"}, {"count": 7, "word": "mast-heads"}, {"count": 7, "word": "though"}, {"count": 6, "word": "crow's-nest"}, {"count": 6, "word": "may"}, {"count": 6, "word": "now"}, {"count": 6, "word": "ship"}, {"count": 6, "word": "sleet"}, {"count": 6, "word": "three"}, {"count": 6, "word": "weather"}, {"count": 6, "word": "whale"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "every"}, {"count": 5, "word": "last"}, {"count": 5, "word": "life"}] | word-count list | 1307 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 124 | ngram types | 2538 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 2, "ngram": "captain sleet"}, {"count": 5, "n": 2, "ngram": "the mast-head"}, {"count": 4, "n": 2, "ngram": "mast-heads are"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "of the sea"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "mast-head in"}, {"count": 3, "n": 2, "ngram": "must be"}, {"count": 3, "n": 2, "ngram": "one of"}] | ngram-count list | 2538 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0329 | ratio | 1307 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.0188 | score | 2538 |  |
| `readability.flesch_kincaid_grade` | 18.126 | grade | 2538 |  |
| `readability.coleman_liau_index` | 10.5879 | grade | 2538 |  |
| `readability.automated_readability_index` | 20.7542 | grade | 2538 |  |
| `readability.smog_index` | 15.9649 | grade | 62 |  |
| `syntax.clause_marker_rate` | 9.3381 | markers/100 tokens | 2538 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8219 | markers/100 tokens | 2538 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.25 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5781 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0156 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.3906 | commas/sentence | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4972 | tokens/100 tokens | 2538 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 36

Section ID: `s037`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 170 | sentences | 170 |  |
| `sentence.length.mean` | 16.4471 | tokens/sentence | 170 |  |
| `sentence.length.median` | 12 | tokens/sentence | 170 |  |
| `sentence.length.stdev` | 14.5748 | tokens | 170 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 6.0, "p75": 22.0, "p90": 37.2} | tokens | 170 |  |
| `sentence.length.histogram` | {"0-5": 37, "11-15": 30, "16-20": 14, "21-25": 12, "26-30": 12, "31-40": 11, "41+": 13, "6-10": 41} | sentences | 170 |  |
| `sentence.length.cv` | 0.8862 | ratio | 170 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 3.2692 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 53.7692 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6923 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.4724 | ratio | 52 |  |
| `lexical.token_count` | 2796 | tokens | 2796 |  |
| `lexical.type_count` | 988 | types | 988 |  |
| `lexical.type_token_ratio` | 0.3534 | ratio | 2796 |  |
| `lexical.mattr` | 0.8211 | ratio | 2796 |  |
| `lexical.mtld` | 100.2964 | tokens/factor | 2796 |  |
| `lexical.hapax_ratio` | 0.2357 | ratio | 2796 |  |
| `repetition.repeated_content_word_types` | 242 | types | 1549 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 48, "word": "ye"}, {"count": 26, "word": "ahab"}, {"count": 19, "word": "whale"}, {"count": 18, "word": "now"}, {"count": 17, "word": "starbuck"}, {"count": 16, "word": "white"}, {"count": 15, "word": "aye"}, {"count": 15, "word": "men"}, {"count": 13, "word": "dick"}, {"count": 13, "word": "moby"}, {"count": 13, "word": "three"}, {"count": 12, "word": "one"}, {"count": 12, "word": "round"}, {"count": 12, "word": "see"}, {"count": 10, "word": "cried"}, {"count": 10, "word": "man"}, {"count": 10, "word": "thee"}, {"count": 9, "word": "will"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "hand"}] | word-count list | 1549 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 157 | ngram types | 2796 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "white whale"}, {"count": 13, "n": 2, "ngram": "moby dick"}, {"count": 7, "n": 3, "ngram": "the white whale"}, {"count": 7, "n": 2, "ngram": "captain ahab"}, {"count": 7, "n": 2, "ngram": "the white"}, {"count": 5, "n": 2, "ngram": "aye aye"}, {"count": 5, "n": 2, "ngram": "cried ahab"}, {"count": 4, "n": 2, "ngram": "and round"}, {"count": 4, "n": 2, "ngram": "the crew"}, {"count": 4, "n": 2, "ngram": "the sun"}] | ngram-count list | 2796 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1072 | ratio | 1549 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.2377 | score | 2796 |  |
| `readability.flesch_kincaid_grade` | 7.5328 | grade | 2796 |  |
| `readability.coleman_liau_index` | 8.2234 | grade | 2796 |  |
| `readability.automated_readability_index` | 7.6852 | grade | 2796 |  |
| `readability.smog_index` | 10.0903 | grade | 165 |  |
| `syntax.clause_marker_rate` | 9.6209 | markers/100 tokens | 2796 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0415 | markers/100 tokens | 2796 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0412 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5882 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1529 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3471 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6647 | commas/sentence | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2876 | tokens/100 tokens | 2796 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 37

Section ID: `s038`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 40 | sentences | 40 |  |
| `sentence.length.mean` | 12.725 | tokens/sentence | 40 |  |
| `sentence.length.median` | 12.5 | tokens/sentence | 40 |  |
| `sentence.length.stdev` | 6.8884 | tokens | 40 |  |
| `sentence.length.percentiles` | {"p10": 4.9, "p25": 8.75, "p75": 16.0, "p90": 19.4} | tokens | 40 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 13, "16-20": 7, "21-25": 2, "26-30": 1, "31-40": 1, "41+": 0, "6-10": 11} | sentences | 40 |  |
| `sentence.length.cv` | 0.5413 | ratio | 40 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 6.6667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 84.8333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1667 | ratio | 6 |  |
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
| `readability.flesch_reading_ease` | 82.3946 | score | 509 |  |
| `readability.flesch_kincaid_grade` | 5.0092 | grade | 509 |  |
| `readability.coleman_liau_index` | 6.2838 | grade | 509 |  |
| `readability.automated_readability_index` | 4.6019 | grade | 509 |  |
| `readability.smog_index` | 7.8824 | grade | 39 |  |
| `syntax.clause_marker_rate` | 8.2515 | markers/100 tokens | 509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5363 | markers/100 tokens | 509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.05 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.175 | commas/sentence | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3752 | tokens/100 tokens | 509 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 38

Section ID: `s039`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 31 | sentences | 31 |  |
| `sentence.length.mean` | 12.6774 | tokens/sentence | 31 |  |
| `sentence.length.median` | 11 | tokens/sentence | 31 |  |
| `sentence.length.stdev` | 10.1007 | tokens | 31 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 18.0, "p90": 23.0} | tokens | 31 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 5, "16-20": 6, "21-25": 3, "26-30": 0, "31-40": 0, "41+": 2, "6-10": 8} | sentences | 31 |  |
| `sentence.length.cv` | 0.7968 | ratio | 31 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 6.2 | sentences/paragraph | 5 |  |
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
| `readability.flesch_reading_ease` | 81.3563 | score | 393 |  |
| `readability.flesch_kincaid_grade` | 5.2784 | grade | 393 |  |
| `readability.coleman_liau_index` | 5.7602 | grade | 393 |  |
| `readability.automated_readability_index` | 4.3656 | grade | 393 |  |
| `readability.smog_index` | 8.5383 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 6.8702 | markers/100 tokens | 393 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5445 | markers/100 tokens | 393 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0323 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7419 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4839 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1613 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.2545 | tokens/100 tokens | 393 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 39

Section ID: `s040`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 21 | sentences | 21 |  |
| `sentence.length.mean` | 12.7143 | tokens/sentence | 21 |  |
| `sentence.length.median` | 9 | tokens/sentence | 21 |  |
| `sentence.length.stdev` | 9.8326 | tokens | 21 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 23.0, "p90": 26.0} | tokens | 21 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 1, "16-20": 1, "21-25": 3, "26-30": 4, "31-40": 0, "41+": 0, "6-10": 5} | sentences | 21 |  |
| `sentence.length.cv` | 0.7734 | ratio | 21 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 4.2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 53.4 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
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
| `readability.flesch_reading_ease` | 83.8907 | score | 267 |  |
| `readability.flesch_kincaid_grade` | 5.0493 | grade | 267 |  |
| `readability.coleman_liau_index` | 5.3934 | grade | 267 |  |
| `readability.automated_readability_index` | 4.2599 | grade | 267 |  |
| `readability.smog_index` | 7.8545 | grade | 19 | SMOG is unreliable with fewer than 30 sentences (found 19) |
| `syntax.clause_marker_rate` | 10.4869 | markers/100 tokens | 267 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.367 | markers/100 tokens | 267 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8571 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2857 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1905 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.619 | commas/sentence | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.3745 | tokens/100 tokens | 267 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 40

Section ID: `s041`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 2 | tokens/sentence | 1 |  |
| `sentence.length.median` | 2 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 2.0, "p75": 2.0, "p90": 2.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 2 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 2 | tokens | 2 |  |
| `lexical.type_count` | 2 | types | 2 |  |
| `lexical.type_token_ratio` | 1 | ratio | 2 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 2 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 2 | tokens/factor | 2 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 2 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | -48.995 | score | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 20.59 | grade | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 22.32 | grade | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.automated_readability_index` | 21.96 | grade | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 2 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: HARPOONEERS AND SAILORS

Section ID: `s042`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 9 | tokens/sentence | 4 |  |
| `sentence.length.median` | 7.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 5.5227 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 4.2, "p25": 6.0, "p75": 10.5, "p90": 15.0} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 4 |  |
| `sentence.length.cv` | 0.6136 | ratio | 4 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 18 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 36 | tokens | 36 |  |
| `lexical.type_count` | 27 | types | 27 |  |
| `lexical.type_token_ratio` | 0.75 | ratio | 36 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.75 | ratio | 36 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 31.082 | tokens/factor | 36 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.5556 | ratio | 36 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "adieu"}, {"count": 2, "word": "farewell"}, {"count": 2, "word": "ladies"}] | word-count list | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6 | ngram types | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "adieu to you"}, {"count": 2, "n": 3, "ngram": "and adieu to"}, {"count": 2, "n": 3, "ngram": "farewell and adieu"}, {"count": 2, "n": 2, "ngram": "adieu to"}, {"count": 2, "n": 2, "ngram": "and adieu"}, {"count": 2, "n": 2, "ngram": "farewell and"}] | ngram-count list | 36 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1364 | ratio | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52 | score | 36 |  |
| `readability.flesch_kincaid_grade` | 8.2422 | grade | 36 |  |
| `readability.coleman_liau_index` | 11.6178 | grade | 36 |  |
| `readability.automated_readability_index` | 7.6667 | grade | 36 |  |
| `readability.smog_index` | 10.1258 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 11.1111 | markers/100 tokens | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: 1ST NANTUCKET SAILOR

Section ID: `s043`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 16.8 | tokens/sentence | 5 |  |
| `sentence.length.median` | 10 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 9.368 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 8.8, "p25": 10.0, "p75": 25.0, "p90": 28.6} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 1, "41+": 0, "6-10": 3} | sentences | 5 |  |
| `sentence.length.cv` | 0.5576 | ratio | 5 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 5 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 84 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 84 | tokens | 84 |  |
| `lexical.type_count` | 62 | types | 62 |  |
| `lexical.type_token_ratio` | 0.7381 | ratio | 84 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.792 | ratio | 84 |  |
| `lexical.mtld` | 89.8036 | tokens/factor | 84 |  |
| `lexical.hapax_ratio` | 0.5714 | ratio | 84 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 5 | types | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "boys"}, {"count": 3, "word": "hand"}, {"count": 2, "word": "follow"}, {"count": 2, "word": "oh"}, {"count": 2, "word": "whales"}] | word-count list | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 84 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 84 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.9973 | score | 84 |  |
| `readability.flesch_kincaid_grade` | 6.4144 | grade | 84 |  |
| `readability.coleman_liau_index` | 6.5181 | grade | 84 |  |
| `readability.automated_readability_index` | 6.2586 | grade | 84 |  |
| `readability.smog_index` | 8.2387 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 8.3333 | markers/100 tokens | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.381 | markers/100 tokens | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MATE'S VOICE FROM THE QUARTER-DECK

Section ID: `s044`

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
| `readability.flesch_reading_ease` | 97.025 | score | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 0.72 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 9.14 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.automated_readability_index` | 6.475 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 1 | short sample: 4 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: 2ND NANTUCKET SAILOR

Section ID: `s045`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 7 | tokens/sentence | 7 |  |
| `sentence.length.median` | 6 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 4.1057 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 2.6, "p25": 3.5, "p75": 10.0, "p90": 11.6} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 3} | sentences | 7 |  |
| `sentence.length.cv` | 0.5865 | ratio | 7 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 7 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 49 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 49 | tokens | 49 |  |
| `lexical.type_count` | 37 | types | 37 |  |
| `lexical.type_token_ratio` | 0.7551 | ratio | 49 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7551 | ratio | 49 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 56.0233 | tokens/factor | 49 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6122 | ratio | 49 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 4 | types | 29 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "eight"}, {"count": 2, "word": "bells"}, {"count": 2, "word": "mouth"}, {"count": 2, "word": "thou"}] | word-count list | 29 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3 | ngram types | 49 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "eight bells there"}, {"count": 2, "n": 2, "ngram": "bells there"}, {"count": 2, "n": 2, "ngram": "eight bells"}] | ngram-count list | 49 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1034 | ratio | 29 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 96.1382 | score | 49 |  |
| `readability.flesch_kincaid_grade` | 1.589 | grade | 49 |  |
| `readability.coleman_liau_index` | 5.8914 | grade | 49 |  |
| `readability.automated_readability_index` | 2.8324 | grade | 49 |  |
| `readability.smog_index` | 5.2883 | grade | 7 | SMOG is unreliable with fewer than 30 sentences (found 7) |
| `syntax.clause_marker_rate` | 10.2041 | markers/100 tokens | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.0408 | markers/100 tokens | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8571 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.8571 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8571 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DUTCH SAILOR

Section ID: `s046`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8 | sentences | 8 |  |
| `sentence.length.mean` | 10.5 | tokens/sentence | 8 |  |
| `sentence.length.median` | 10 | tokens/sentence | 8 |  |
| `sentence.length.stdev` | 4.272 | tokens | 8 |  |
| `sentence.length.percentiles` | {"p10": 6.5, "p25": 8.0, "p75": 13.25, "p90": 15.2} | tokens | 8 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 3, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 3} | sentences | 8 |  |
| `sentence.length.cv` | 0.4069 | ratio | 8 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 8 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 84 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 84 | tokens | 84 |  |
| `lexical.type_count` | 67 | types | 67 |  |
| `lexical.type_token_ratio` | 0.7976 | ratio | 84 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8086 | ratio | 84 |  |
| `lexical.mtld` | 116.2165 | tokens/factor | 84 |  |
| `lexical.hapax_ratio` | 0.6429 | ratio | 84 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 47 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "em"}, {"count": 2, "word": "tell"}] | word-count list | 47 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 84 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "tell em"}] | ngram-count list | 84 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0851 | ratio | 47 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 86.3989 | score | 84 |  |
| `readability.flesch_kincaid_grade` | 3.8169 | grade | 84 |  |
| `readability.coleman_liau_index` | 7.211 | grade | 84 |  |
| `readability.automated_readability_index` | 4.5104 | grade | 84 |  |
| `readability.smog_index` | 7.6454 | grade | 8 | SMOG is unreliable with fewer than 30 sentences (found 8) |
| `syntax.clause_marker_rate` | 7.1429 | markers/100 tokens | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5714 | markers/100 tokens | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.875 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.125 | ratio | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.75 | commas/sentence | 8 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRENCH SAILOR

Section ID: `s047`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7 | sentences | 7 |  |
| `sentence.length.mean` | 6.2857 | tokens/sentence | 7 |  |
| `sentence.length.median` | 5 | tokens/sentence | 7 |  |
| `sentence.length.stdev` | 4.1305 | tokens | 7 |  |
| `sentence.length.percentiles` | {"p10": 3.6, "p25": 4.0, "p75": 6.0, "p90": 10.6} | tokens | 7 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 7 |  |
| `sentence.length.cv` | 0.6571 | ratio | 7 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 14.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 44 | tokens | 44 |  |
| `lexical.type_count` | 42 | types | 42 |  |
| `lexical.type_token_ratio` | 0.9545 | ratio | 44 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9545 | ratio | 44 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 271.04 | tokens/factor | 44 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.9318 | ratio | 44 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "pip"}] | word-count list | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 44 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.087 | ratio | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 93.6417 | score | 44 |  |
| `readability.flesch_kincaid_grade` | 2.02 | grade | 44 |  |
| `readability.coleman_liau_index` | 3.2827 | grade | 44 |  |
| `readability.automated_readability_index` | 0.7555 | grade | 44 |  |
| `readability.smog_index` | 5.4613 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 9.0909 | markers/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5455 | markers/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8571 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1429 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4286 | ratio | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.1429 | commas/sentence | 7 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRENCH SAILOR

Section ID: `s048`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 5.6667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 6.5 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 2.8674 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 2.75, "p75": 8.0, "p90": 8.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 3} | sentences | 6 |  |
| `sentence.length.cv` | 0.506 | ratio | 6 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 6 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 34 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 34 | tokens | 34 |  |
| `lexical.type_count` | 30 | types | 30 |  |
| `lexical.type_token_ratio` | 0.8824 | ratio | 34 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8824 | ratio | 34 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 53.1958 | tokens/factor | 34 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7647 | ratio | 34 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "legs"}, {"count": 2, "word": "thy"}] | word-count list | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 34 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 34 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 84.1363 | score | 34 |  |
| `readability.flesch_kincaid_grade` | 2.9318 | grade | 34 |  |
| `readability.coleman_liau_index` | 4.3988 | grade | 34 |  |
| `readability.automated_readability_index` | 1.7672 | grade | 34 |  |
| `readability.smog_index` | 7.1686 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 5.8824 | markers/100 tokens | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.9412 | tokens/100 tokens | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ICELAND SAILOR

Section ID: `s049`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 9.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 12 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 3.7712 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 8.0, "p75": 12.0, "p90": 12.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.4041 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 28 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 28 | tokens | 28 |  |
| `lexical.type_count` | 25 | types | 25 |  |
| `lexical.type_token_ratio` | 0.8929 | ratio | 28 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8929 | ratio | 28 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 73.1733 | tokens/factor | 28 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8214 | ratio | 28 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 28 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 28 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 85.5688 | score | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 3.6429 | grade | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 3.4986 | grade | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.automated_readability_index` | 1.2356 | grade | 28 | short sample: 28 words is below configured min_words=30 |
| `readability.smog_index` | 6.4274 | grade | 3 | short sample: 28 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 3.5714 | markers/100 tokens | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6667 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MALTESE SAILOR

Section ID: `s050`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 7.25 | tokens/sentence | 4 |  |
| `sentence.length.median` | 4.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 6.9417 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 1.9, "p25": 3.25, "p75": 8.5, "p90": 14.8} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 4 |  |
| `sentence.length.cv` | 0.9575 | ratio | 4 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 4 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 29 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 29 | tokens | 29 |  |
| `lexical.type_count` | 27 | types | 27 |  |
| `lexical.type_token_ratio` | 0.931 | ratio | 29 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.931 | ratio | 29 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 117.74 | tokens/factor | 29 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8621 | ratio | 29 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "partners"}] | word-count list | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 29 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 29 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 11 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 103.2073 | score | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 0.6651 | grade | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 2.2179 | grade | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.automated_readability_index` | -0.1019 | grade | 29 | short sample: 29 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 4 | short sample: 29 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 10.3448 | markers/100 tokens | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4483 | markers/100 tokens | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.5 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SICILIAN SAILOR

Section ID: `s051`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 13 | tokens/sentence | 1 |  |
| `sentence.length.median` | 13 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 13.0, "p25": 13.0, "p75": 13.0, "p90": 13.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 13 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 13 | tokens | 13 |  |
| `lexical.type_count` | 13 | types | 13 |  |
| `lexical.type_token_ratio` | 1 | ratio | 13 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 13 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 13 | tokens/factor | 13 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 13 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 96.0246 | score | 13 | short sample: 13 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 3.0954 | grade | 13 | short sample: 13 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 4.9908 | grade | 13 | short sample: 13 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.5477 | grade | 13 | short sample: 13 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 13 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 7.6923 | markers/100 tokens | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: LONG-ISLAND SAILOR

Section ID: `s052`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 13 | sentences | 13 |  |
| `sentence.length.mean` | 7.5385 | tokens/sentence | 13 |  |
| `sentence.length.median` | 8 | tokens/sentence | 13 |  |
| `sentence.length.stdev` | 5.0932 | tokens | 13 |  |
| `sentence.length.percentiles` | {"p10": 2.2, "p25": 3.0, "p75": 10.0, "p90": 12.6} | tokens | 13 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 2, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 4} | sentences | 13 |  |
| `sentence.length.cv` | 0.6756 | ratio | 13 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 2.1667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 16.3333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 98 | tokens | 98 |  |
| `lexical.type_count` | 66 | types | 66 |  |
| `lexical.type_token_ratio` | 0.6735 | ratio | 98 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7518 | ratio | 98 |  |
| `lexical.mtld` | 39.4569 | tokens/factor | 98 |  |
| `lexical.hapax_ratio` | 0.4898 | ratio | 98 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 8 | types | 56 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "go"}, {"count": 2, "word": "azore"}, {"count": 2, "word": "bell-boy"}, {"count": 2, "word": "now"}, {"count": 2, "word": "pip"}, {"count": 2, "word": "sailor"}, {"count": 2, "word": "tambourine"}, {"count": 2, "word": "well"}] | word-count list | 56 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3 | ngram types | 98 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "azore sailor"}, {"count": 2, "n": 2, "ngram": "it bell-boy"}, {"count": 2, "n": 2, "ngram": "the tambourine"}] | ngram-count list | 98 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0893 | ratio | 56 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.5678 | score | 98 |  |
| `readability.flesch_kincaid_grade` | 3.5376 | grade | 98 |  |
| `readability.coleman_liau_index` | 5.1776 | grade | 98 |  |
| `readability.automated_readability_index` | 2.4893 | grade | 98 |  |
| `readability.smog_index` | 7.3482 | grade | 11 | SMOG is unreliable with fewer than 30 sentences (found 11) |
| `syntax.clause_marker_rate` | 5.102 | markers/100 tokens | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.0204 | markers/100 tokens | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9231 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5385 | ratio | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PIP

Section ID: `s053`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 12 | tokens/sentence | 1 |  |
| `sentence.length.median` | 12 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 12.0, "p75": 12.0, "p90": 12.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 12 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 12 | tokens | 12 |  |
| `lexical.type_count` | 12 | types | 12 |  |
| `lexical.type_token_ratio` | 1 | ratio | 12 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 12 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 12 | tokens/factor | 12 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 12 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 81.855 | score | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 4.8233 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.2333 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.automated_readability_index` | 4.195 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 12 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 8.3333 | markers/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHINA SAILOR

Section ID: `s054`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 12 | tokens/sentence | 1 |  |
| `sentence.length.median` | 12 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 12.0, "p75": 12.0, "p90": 12.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 12 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 12 | tokens | 12 |  |
| `lexical.type_count` | 12 | types | 12 |  |
| `lexical.type_token_ratio` | 1 | ratio | 12 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 12 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 12 | tokens/factor | 12 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 12 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 74.805 | score | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 5.8067 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.2333 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.automated_readability_index` | 4.195 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 12 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 8.3333 | markers/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRENCH SAILOR

Section ID: `s055`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 5.1667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 4 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 3.2361 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.25, "p75": 7.75, "p90": 9.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 6 |  |
| `sentence.length.cv` | 0.6263 | ratio | 6 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 15.5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 31 | tokens | 31 |  |
| `lexical.type_count` | 30 | types | 30 |  |
| `lexical.type_token_ratio` | 0.9677 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9677 | ratio | 31 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 269.08 | tokens/factor | 31 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.9355 | ratio | 31 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 31 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 31 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 95.1586 | score | 31 |  |
| `readability.flesch_kincaid_grade` | 1.2702 | grade | 31 |  |
| `readability.coleman_liau_index` | 3.5084 | grade | 31 |  |
| `readability.automated_readability_index` | 1.2088 | grade | 31 |  |
| `readability.smog_index` | 7.1686 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 3.2258 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2258 | markers/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.6667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3333 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.2258 | tokens/100 tokens | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: OLD MANX SAILOR

Section ID: `s056`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 15.2 | tokens/sentence | 5 |  |
| `sentence.length.median` | 14 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 5.2688 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 9.6, "p25": 12.0, "p75": 19.0, "p90": 21.4} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 2, "16-20": 1, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 5 |  |
| `sentence.length.cv` | 0.3466 | ratio | 5 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 5 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 76 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 76 | tokens | 76 |  |
| `lexical.type_count` | 60 | types | 60 |  |
| `lexical.type_token_ratio` | 0.7895 | ratio | 76 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8348 | ratio | 76 |  |
| `lexical.mtld` | 101.08 | tokens/factor | 76 |  |
| `lexical.hapax_ratio` | 0.6447 | ratio | 76 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "dance"}, {"count": 2, "word": "lads"}, {"count": 2, "word": "well"}] | word-count list | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 76 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 76 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0263 | ratio | 38 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 84.5438 | score | 76 |  |
| `readability.flesch_kincaid_grade` | 5.2433 | grade | 76 |  |
| `readability.coleman_liau_index` | 7.3974 | grade | 76 |  |
| `readability.automated_readability_index` | 6.3114 | grade | 76 |  |
| `readability.smog_index` | 7.5542 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 6.5789 | markers/100 tokens | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6316 | markers/100 tokens | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.2 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3158 | tokens/100 tokens | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: 3D NANTUCKET SAILOR

Section ID: `s057`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 10.6667 | tokens/sentence | 3 |  |
| `sentence.length.median` | 7 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 5.1854 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 7.0, "p75": 12.5, "p90": 15.8} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 3 |  |
| `sentence.length.cv` | 0.4861 | ratio | 3 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1.5 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 16 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
| `lexical.token_count` | 32 | tokens | 32 |  |
| `lexical.type_count` | 29 | types | 29 |  |
| `lexical.type_token_ratio` | 0.9062 | ratio | 32 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9062 | ratio | 32 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 95.5733 | tokens/factor | 32 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8125 | ratio | 32 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [] | word-count list | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 32 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 32 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0 | ratio | 20 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.2013 | score | 32 |  |
| `readability.flesch_kincaid_grade` | 5.7688 | grade | 32 |  |
| `readability.coleman_liau_index` | 7.1562 | grade | 32 |  |
| `readability.automated_readability_index` | 6.4403 | grade | 32 |  |
| `readability.smog_index` | 3.1291 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 6.25 | markers/100 tokens | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.125 | markers/100 tokens | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: LASCAR SAILOR

Section ID: `s058`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 21 | sentences | 21 |  |
| `sentence.length.mean` | 11.3333 | tokens/sentence | 21 |  |
| `sentence.length.median` | 9 | tokens/sentence | 21 |  |
| `sentence.length.stdev` | 7.9722 | tokens | 21 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 6.0, "p75": 13.0, "p90": 24.0} | tokens | 21 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 2, "16-20": 1, "21-25": 2, "26-30": 1, "31-40": 1, "41+": 0, "6-10": 10} | sentences | 21 |  |
| `sentence.length.cv` | 0.7034 | ratio | 21 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 34 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 238 | tokens | 238 |  |
| `lexical.type_count` | 171 | types | 171 |  |
| `lexical.type_token_ratio` | 0.7185 | ratio | 238 |  |
| `lexical.mattr` | 0.8903 | ratio | 238 |  |
| `lexical.mtld` | 238 | tokens/factor | 238 |  |
| `lexical.hapax_ratio` | 0.5966 | ratio | 238 |  |
| `repetition.repeated_content_word_types` | 13 | types | 147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "mat"}, {"count": 3, "word": "now"}, {"count": 3, "word": "reclining"}, {"count": 3, "word": "sailor"}, {"count": 3, "word": "ye"}, {"count": 2, "word": "ah"}, {"count": 2, "word": "blast"}, {"count": 2, "word": "drown"}, {"count": 2, "word": "go"}, {"count": 2, "word": "soon"}, {"count": 2, "word": "thou"}, {"count": 2, "word": "thy"}, {"count": 2, "word": "waves"}] | word-count list | 147 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 3 | ngram types | 238 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "sailor reclining"}, {"count": 2, "n": 2, "ngram": "the blast"}, {"count": 2, "n": 2, "ngram": "the waves"}] | ngram-count list | 238 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0408 | ratio | 147 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 83.2212 | score | 238 |  |
| `readability.flesch_kincaid_grade` | 4.9364 | grade | 238 |  |
| `readability.coleman_liau_index` | 7.0131 | grade | 238 |  |
| `readability.automated_readability_index` | 5.2481 | grade | 238 |  |
| `readability.smog_index` | 8.6809 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 5.8824 | markers/100 tokens | 238 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.6807 | markers/100 tokens | 238 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0952 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9048 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1429 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.6667 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 238 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PORTUGUESE SAILOR

Section ID: `s059`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 12 | tokens/sentence | 2 |  |
| `sentence.length.median` | 12 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 4 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 8.8, "p25": 10.0, "p75": 14.0, "p90": 15.2} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 2 |  |
| `sentence.length.cv` | 0.3333 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 24 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 24 | tokens | 24 |  |
| `lexical.type_count` | 22 | types | 22 |  |
| `lexical.type_token_ratio` | 0.9167 | ratio | 24 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9167 | ratio | 24 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 80.64 | tokens/factor | 24 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.875 | ratio | 24 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 24 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 24 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 81.855 | score | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 4.8233 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 11.3783 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.3163 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.smog_index` | 7.1686 | grade | 2 | short sample: 24 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 4.1667 | markers/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 4.1667 | tokens/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DANISH SAILOR

Section ID: `s060`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 11.25 | tokens/sentence | 4 |  |
| `sentence.length.median` | 9.5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 8.0429 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 6.5, "p75": 14.25, "p90": 20.1} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 0, "21-25": 1, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 4 |  |
| `sentence.length.cv` | 0.7149 | ratio | 4 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 4 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 45 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 45 | tokens | 45 |  |
| `lexical.type_count` | 38 | types | 38 |  |
| `lexical.type_token_ratio` | 0.8444 | ratio | 45 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8444 | ratio | 45 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 55.5166 | tokens/factor | 45 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7333 | ratio | 45 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 26 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "crack"}, {"count": 2, "word": "thou"}] | word-count list | 26 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 45 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 45 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0769 | ratio | 26 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 88.2563 | score | 45 |  |
| `readability.flesch_kincaid_grade` | 3.7442 | grade | 45 |  |
| `readability.coleman_liau_index` | 6.5262 | grade | 45 |  |
| `readability.automated_readability_index` | 4.1863 | grade | 45 |  |
| `readability.smog_index` | 7.1686 | grade | 4 | SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 6.6667 | markers/100 tokens | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4444 | markers/100 tokens | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.25 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2222 | tokens/100 tokens | 45 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: 4TH NANTUCKET SAILOR

Section ID: `s061`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 17 | tokens/sentence | 2 |  |
| `sentence.length.median` | 17 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 10 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 12.0, "p75": 22.0, "p90": 25.0} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 1, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 2 |  |
| `sentence.length.cv` | 0.5882 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 34 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 34 | tokens | 34 |  |
| `lexical.type_count` | 31 | types | 31 |  |
| `lexical.type_token_ratio` | 0.9118 | ratio | 34 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9118 | ratio | 34 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 107.8933 | tokens/factor | 34 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8529 | ratio | 34 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 18 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 18 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 34 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 34 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 18 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 82.5859 | score | 34 |  |
| `readability.flesch_kincaid_grade` | 5.9635 | grade | 34 |  |
| `readability.coleman_liau_index` | 5.2871 | grade | 34 |  |
| `readability.automated_readability_index` | 5.3559 | grade | 34 |  |
| `readability.smog_index` | 8.8418 | grade | 2 | SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 5.8824 | markers/100 tokens | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.8824 | markers/100 tokens | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ENGLISH SAILOR

Section ID: `s062`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 9.5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 9.5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 0.5 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 9.1, "p25": 9.25, "p75": 9.75, "p90": 9.9} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 2 |  |
| `sentence.length.cv` | 0.0526 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 19 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 19 | tokens | 19 |  |
| `lexical.type_count` | 18 | types | 18 |  |
| `lexical.type_token_ratio` | 0.9474 | ratio | 19 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9474 | ratio | 19 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 101.08 | tokens/factor | 19 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8947 | ratio | 19 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "old"}] | word-count list | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 19 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 19 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.1111 | ratio | 9 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 108.1399 | score | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 0.5361 | grade | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 0.5811 | grade | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.automated_readability_index` | -1.0626 | grade | 19 | short sample: 19 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 2 | short sample: 19 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 10.5263 | markers/100 tokens | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2632 | markers/100 tokens | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ALL

Section ID: `s063`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 2 | tokens/sentence | 1 |  |
| `sentence.length.median` | 2 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 2.0, "p75": 2.0, "p90": 2.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 2 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 2 | tokens | 2 |  |
| `lexical.type_count` | 1 | types | 1 |  |
| `lexical.type_token_ratio` | 0.5 | ratio | 2 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.5 | ratio | 2 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 2 | tokens/factor | 2 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0 | ratio | 2 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "aye"}] | word-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.5 | ratio | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 120.205 | score | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | -3.01 | grade | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.coleman_liau_index` | -12.96 | grade | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.automated_readability_index` | -6.3 | grade | 2 | short sample: 2 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 1 | short sample: 2 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: OLD MANX SAILOR

Section ID: `s064`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5 | sentences | 5 |  |
| `sentence.length.mean` | 14 | tokens/sentence | 5 |  |
| `sentence.length.median` | 17 | tokens/sentence | 5 |  |
| `sentence.length.stdev` | 8.4853 | tokens | 5 |  |
| `sentence.length.percentiles` | {"p10": 3.8, "p25": 5.0, "p75": 21.0, "p90": 22.8} | tokens | 5 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 1, "21-25": 2, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 5 |  |
| `sentence.length.cv` | 0.6061 | ratio | 5 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 5 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 70 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 70 | tokens | 70 |  |
| `lexical.type_count` | 58 | types | 58 |  |
| `lexical.type_token_ratio` | 0.8286 | ratio | 70 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8581 | ratio | 70 |  |
| `lexical.mtld` | 114.3333 | tokens/factor | 70 |  |
| `lexical.hapax_ratio` | 0.7 | ratio | 70 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 3 | types | 41 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "pines"}, {"count": 2, "word": "sort"}, {"count": 2, "word": "steady"}] | word-count list | 41 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1 | ngram types | 70 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "sort of"}] | ngram-count list | 70 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0732 | ratio | 41 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 83.8536 | score | 70 |  |
| `readability.flesch_kincaid_grade` | 5.0414 | grade | 70 |  |
| `readability.coleman_liau_index` | 7.2857 | grade | 70 |  |
| `readability.automated_readability_index` | 5.7557 | grade | 70 |  |
| `readability.smog_index` | 5.6839 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 7.1429 | markers/100 tokens | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8571 | markers/100 tokens | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4 | ratio | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4 | commas/sentence | 5 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DAGGOO

Section ID: `s065`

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
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 15 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 15 | tokens | 15 |  |
| `lexical.type_count` | 11 | types | 11 |  |
| `lexical.type_token_ratio` | 0.7333 | ratio | 15 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7333 | ratio | 15 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 15 | tokens/factor | 15 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6 | ratio | 15 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "afraid"}] | word-count list | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 1 | ngram types | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "afraid of"}] | ngram-count list | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.25 | ratio | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 100.24 | score | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 0.52 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.coleman_liau_index` | -0.16 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.automated_readability_index` | -1.66 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 3 | short sample: 15 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 6.6667 | markers/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 6.6667 | markers/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.6667 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SPANISH SAILOR

Section ID: `s066`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 5.5 | tokens/sentence | 6 |  |
| `sentence.length.median` | 2 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 5.7373 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.25, "p75": 9.5, "p90": 13.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 2, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 6 |  |
| `sentence.length.cv` | 1.0431 | ratio | 6 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 11 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 33 | tokens | 33 |  |
| `lexical.type_count` | 31 | types | 31 |  |
| `lexical.type_token_ratio` | 0.9394 | ratio | 33 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9394 | ratio | 33 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 152.46 | tokens/factor | 33 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8788 | ratio | 33 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "dark"}] | word-count list | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 33 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 33 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0435 | ratio | 23 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.9542 | score | 33 |  |
| `readability.flesch_kincaid_grade` | 4.8628 | grade | 33 |  |
| `readability.coleman_liau_index` | 6.4424 | grade | 33 |  |
| `readability.automated_readability_index` | 3.2791 | grade | 33 |  |
| `readability.smog_index` | 8.2387 | grade | 5 | SMOG is unreliable with fewer than 30 sentences (found 5) |
| `syntax.clause_marker_rate` | 3.0303 | markers/100 tokens | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0303 | markers/100 tokens | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1667 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.0303 | tokens/100 tokens | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ST. JAGO'S SAILOR

Section ID: `s067`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 12 | tokens/sentence | 2 |  |
| `sentence.length.median` | 12 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 7 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 6.4, "p25": 8.5, "p75": 15.5, "p90": 17.6} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.5833 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 24 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 24 | tokens | 24 |  |
| `lexical.type_count` | 21 | types | 21 |  |
| `lexical.type_token_ratio` | 0.875 | ratio | 24 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.875 | ratio | 24 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 53.76 | tokens/factor | 24 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.75 | ratio | 24 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 24 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 24 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 81.855 | score | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 4.8233 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.2333 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.automated_readability_index` | 4.195 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 2 | short sample: 24 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 20.8333 | markers/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 8.3333 | markers/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: 5TH NANTUCKET SAILOR

Section ID: `s068`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 3 | tokens/sentence | 2 |  |
| `sentence.length.median` | 3 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 2 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 1.4, "p25": 2.0, "p75": 4.0, "p90": 4.6} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 2 |  |
| `sentence.length.cv` | 0.6667 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 6 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 6 | tokens | 6 |  |
| `lexical.type_count` | 6 | types | 6 |  |
| `lexical.type_token_ratio` | 1 | ratio | 6 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 6 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 6 | tokens/factor | 6 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 6 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 105.09 | score | 6 | short sample: 6 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | -0.6533 | grade | 6 | short sample: 6 words is below configured min_words=30 |
| `readability.coleman_liau_index` | -1.1667 | grade | 6 | short sample: 6 words is below configured min_words=30 |
| `readability.automated_readability_index` | -0.305 | grade | 6 | short sample: 6 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 2 | short sample: 6 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 16.6667 | markers/100 tokens | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 16.6667 | markers/100 tokens | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.5 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SPANISH SAILOR

Section ID: `s069`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 4.1667 | tokens/sentence | 6 |  |
| `sentence.length.median` | 4 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 1.5723 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 2.5, "p25": 3.25, "p75": 4.75, "p90": 6.0} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 6 |  |
| `sentence.length.cv` | 0.3774 | ratio | 6 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 1.2 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 5 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 25 | tokens | 25 |  |
| `lexical.type_count` | 23 | types | 23 |  |
| `lexical.type_token_ratio` | 0.92 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.92 | ratio | 25 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 87.5 | tokens/factor | 25 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.84 | ratio | 25 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "daggoo"}, {"count": 2, "word": "white"}] | word-count list | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 25 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 22 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.5153 | score | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 5.2555 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 11.4512 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.automated_readability_index` | 7.3174 | grade | 25 | short sample: 25 words is below configured min_words=30 |
| `readability.smog_index` | 7.1686 | grade | 4 | short sample: 25 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 4) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.5 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 4 | tokens/100 tokens | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ALL

Section ID: `s070`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4 | sentences | 4 |  |
| `sentence.length.mean` | 5.75 | tokens/sentence | 4 |  |
| `sentence.length.median` | 5 | tokens/sentence | 4 |  |
| `sentence.length.stdev` | 4.0234 | tokens | 4 |  |
| `sentence.length.percentiles` | {"p10": 1.9, "p25": 3.25, "p75": 7.5, "p90": 10.2} | tokens | 4 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 4 |  |
| `sentence.length.cv` | 0.6997 | ratio | 4 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1.3333 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 7.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 23 | tokens | 23 |  |
| `lexical.type_count` | 13 | types | 13 |  |
| `lexical.type_token_ratio` | 0.5652 | ratio | 23 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.5652 | ratio | 23 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 9.5833 | tokens/factor | 23 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.4348 | ratio | 23 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 5, "word": "row"}] | word-count list | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 4 | ngram types | 23 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "a row"}, {"count": 2, "n": 3, "ngram": "a row a"}, {"count": 2, "n": 3, "ngram": "row a row"}, {"count": 2, "n": 2, "ngram": "row a"}] | ngram-count list | 23 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.3077 | ratio | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 96.062 | score | 23 | short sample: 23 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 1.7652 | grade | 23 | short sample: 23 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 0.0243 | grade | 23 | short sample: 23 words is below configured min_words=30 |
| `readability.automated_readability_index` | -1.8284 | grade | 23 | short sample: 23 words is below configured min_words=30 |
| `readability.smog_index` | 6.4274 | grade | 3 | short sample: 23 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 8.6957 | markers/100 tokens | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.75 | ratio | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.25 | commas/sentence | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: BELFAST SAILOR

Section ID: `s071`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 5 | tokens/sentence | 3 |  |
| `sentence.length.median` | 5 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 0.8165 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 4.2, "p25": 4.5, "p75": 5.5, "p90": 5.8} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 3 |  |
| `sentence.length.cv` | 0.1633 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 15 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 15 | tokens | 15 |  |
| `lexical.type_count` | 11 | types | 11 |  |
| `lexical.type_token_ratio` | 0.7333 | ratio | 15 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.7333 | ratio | 15 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 15.375 | tokens/factor | 15 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6 | ratio | 15 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 3, "word": "row"}] | word-count list | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 1 | ngram types | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "a row"}] | ngram-count list | 15 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.25 | ratio | 8 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 100.24 | score | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 0.52 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.coleman_liau_index` | -2.512 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.automated_readability_index` | -3.544 | grade | 15 | short sample: 15 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 3 | short sample: 15 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ENGLISH SAILOR

Section ID: `s072`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 3.3333 | tokens/sentence | 3 |  |
| `sentence.length.median` | 4 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 0.9428 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 2.4, "p25": 3.0, "p75": 4.0, "p90": 4.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 3 |  |
| `sentence.length.cv` | 0.2828 | ratio | 3 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 10 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 10 | tokens | 10 |  |
| `lexical.type_count` | 8 | types | 8 |  |
| `lexical.type_token_ratio` | 0.8 | ratio | 10 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8 | ratio | 10 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 12 | tokens/factor | 10 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.6 | ratio | 10 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "ring"}] | word-count list | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 1 | ngram types | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "a ring"}] | ngram-count list | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.1429 | ratio | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 110.3917 | score | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | -1.31 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.coleman_liau_index` | -0.572 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.automated_readability_index` | -0.4523 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.smog_index` | 3.1291 | grade | 3 | short sample: 10 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 3) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3333 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: OLD MANX SAILOR

Section ID: `s073`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6 | sentences | 6 |  |
| `sentence.length.mean` | 4 | tokens/sentence | 6 |  |
| `sentence.length.median` | 4 | tokens/sentence | 6 |  |
| `sentence.length.stdev` | 2.0817 | tokens | 6 |  |
| `sentence.length.percentiles` | {"p10": 1.5, "p25": 2.5, "p75": 5.5, "p90": 6.5} | tokens | 6 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 6 |  |
| `sentence.length.cv` | 0.5204 | ratio | 6 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 6 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 24 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 24 | tokens | 24 |  |
| `lexical.type_count` | 21 | types | 21 |  |
| `lexical.type_token_ratio` | 0.875 | ratio | 24 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.875 | ratio | 24 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 53.76 | tokens/factor | 24 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.75 | ratio | 24 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 2 | types | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [{"count": 2, "word": "ring"}, {"count": 2, "word": "work"}] | word-count list | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 24 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 24 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0.125 | ratio | 16 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 97.025 | score | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 0.72 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 1.79 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.automated_readability_index` | 0.5875 | grade | 24 | short sample: 24 words is below configured min_words=30 |
| `readability.smog_index` | 5.4613 | grade | 6 | short sample: 24 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 4.1667 | markers/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1667 | markers/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3333 | ratio | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 6 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 24 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: MATE'S VOICE FROM THE QUARTER-DECK

Section ID: `s074`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 6 | tokens/sentence | 2 |  |
| `sentence.length.median` | 6 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 1 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 5.2, "p25": 5.5, "p75": 6.5, "p90": 6.8} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 2 |  |
| `sentence.length.cv` | 0.1667 | ratio | 2 |  |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 2 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 12 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 12 | tokens | 12 |  |
| `lexical.type_count` | 11 | types | 11 |  |
| `lexical.type_token_ratio` | 0.9167 | ratio | 12 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.9167 | ratio | 12 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 40.32 | tokens/factor | 12 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.8333 | ratio | 12 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 12 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 7 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 87.945 | score | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 2.4833 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 6.7067 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.automated_readability_index` | 3.55 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.smog_index` | 7.1686 | grade | 2 | short sample: 12 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 2) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ALL

Section ID: `s075`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 9.8333 | tokens/sentence | 18 |  |
| `sentence.length.median` | 6 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 10.8179 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 4.0, "p75": 10.0, "p90": 19.4} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 2, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 1, "41+": 1, "6-10": 7} | sentences | 18 |  |
| `sentence.length.cv` | 1.1001 | ratio | 18 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 6 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 59 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 177 | tokens | 177 |  |
| `lexical.type_count` | 116 | types | 116 |  |
| `lexical.type_token_ratio` | 0.6554 | ratio | 177 |  |
| `lexical.mattr` | 0.825 | ratio | 177 |  |
| `lexical.mtld` | 83.8391 | tokens/factor | 177 |  |
| `lexical.hapax_ratio` | 0.4859 | ratio | 177 |  |
| `repetition.repeated_content_word_types` | 12 | types | 95 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "white"}, {"count": 4, "word": "shirr"}, {"count": 3, "word": "jollies"}, {"count": 3, "word": "squall"}, {"count": 2, "word": "em"}, {"count": 2, "word": "go"}, {"count": 2, "word": "god"}, {"count": 2, "word": "now"}, {"count": 2, "word": "pip"}, {"count": 2, "word": "squalls"}, {"count": 2, "word": "whale"}, {"count": 2, "word": "worse"}] | word-count list | 95 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 177 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "whale shirr shirr"}, {"count": 2, "n": 3, "ngram": "white whale shirr"}, {"count": 2, "n": 2, "ngram": "shirr shirr"}, {"count": 2, "n": 2, "ngram": "the squall"}, {"count": 2, "n": 2, "ngram": "whale shirr"}, {"count": 2, "n": 2, "ngram": "white squalls"}, {"count": 2, "n": 2, "ngram": "white whale"}] | ngram-count list | 177 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1368 | ratio | 95 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 92.0704 | score | 177 |  |
| `readability.flesch_kincaid_grade` | 3.0039 | grade | 177 |  |
| `readability.coleman_liau_index` | 6.2391 | grade | 177 |  |
| `readability.automated_readability_index` | 3.7069 | grade | 177 |  |
| `readability.smog_index` | 6.2273 | grade | 17 | SMOG is unreliable with fewer than 30 sentences (found 17) |
| `syntax.clause_marker_rate` | 5.6497 | markers/100 tokens | 177 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.6949 | markers/100 tokens | 177 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9444 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1667 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.6667 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 177 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 41

Section ID: `s076`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 96 | sentences | 96 |  |
| `sentence.length.mean` | 39.3125 | tokens/sentence | 96 |  |
| `sentence.length.median` | 35 | tokens/sentence | 96 |  |
| `sentence.length.stdev` | 24.5388 | tokens | 96 |  |
| `sentence.length.percentiles` | {"p10": 11.5, "p25": 18.5, "p75": 56.0, "p90": 73.5} | tokens | 96 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 8, "16-20": 8, "21-25": 9, "26-30": 9, "31-40": 11, "41+": 42, "6-10": 7} | sentences | 96 |  |
| `sentence.length.cv` | 0.6242 | ratio | 96 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 4 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 157.25 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0079 | ratio | 24 |  |
| `lexical.token_count` | 3774 | tokens | 3774 |  |
| `lexical.type_count` | 1315 | types | 1315 |  |
| `lexical.type_token_ratio` | 0.3484 | ratio | 3774 |  |
| `lexical.mattr` | 0.8352 | ratio | 3774 |  |
| `lexical.mtld` | 119.9683 | tokens/factor | 3774 |  |
| `lexical.hapax_ratio` | 0.2467 | ratio | 3774 |  |
| `repetition.repeated_content_word_types` | 290 | types | 1874 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 39, "word": "whale"}, {"count": 17, "word": "one"}, {"count": 17, "word": "white"}, {"count": 14, "word": "sperm"}, {"count": 14, "word": "yet"}, {"count": 12, "word": "dick"}, {"count": 12, "word": "moby"}, {"count": 11, "word": "even"}, {"count": 10, "word": "ahab"}, {"count": 10, "word": "time"}, {"count": 9, "word": "still"}, {"count": 8, "word": "great"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "far"}, {"count": 7, "word": "now"}, {"count": 7, "word": "rumors"}, {"count": 7, "word": "whalemen"}, {"count": 6, "word": "encounter"}, {"count": 6, "word": "fishery"}, {"count": 6, "word": "long"}] | word-count list | 1874 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 154 | ngram types | 3774 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "sperm whale"}, {"count": 13, "n": 2, "ngram": "the white"}, {"count": 13, "n": 2, "ngram": "white whale"}, {"count": 12, "n": 2, "ngram": "moby dick"}, {"count": 11, "n": 3, "ngram": "the sperm whale"}, {"count": 11, "n": 3, "ngram": "the white whale"}, {"count": 11, "n": 2, "ngram": "the sperm"}, {"count": 9, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 3, "ngram": "of the white"}, {"count": 5, "n": 3, "ngram": "of the sperm"}] | ngram-count list | 3774 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0251 | ratio | 1874 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.4881 | score | 3774 |  |
| `readability.flesch_kincaid_grade` | 18.1786 | grade | 3774 |  |
| `readability.coleman_liau_index` | 10.8653 | grade | 3774 |  |
| `readability.automated_readability_index` | 20.3894 | grade | 3774 |  |
| `readability.smog_index` | 16.7492 | grade | 95 |  |
| `syntax.clause_marker_rate` | 10.9433 | markers/100 tokens | 3774 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8755 | markers/100 tokens | 3774 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2604 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0312 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0417 | ratio | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.6979 | commas/sentence | 96 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9078 | tokens/100 tokens | 3774 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 42

Section ID: `s077`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 97 | sentences | 97 |  |
| `sentence.length.mean` | 37.3402 | tokens/sentence | 97 |  |
| `sentence.length.median` | 27 | tokens/sentence | 97 |  |
| `sentence.length.stdev` | 50.6785 | tokens | 97 |  |
| `sentence.length.percentiles` | {"p10": 9.8, "p25": 16.0, "p75": 43.0, "p90": 64.4} | tokens | 97 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 10, "16-20": 12, "21-25": 13, "26-30": 13, "31-40": 12, "41+": 27, "6-10": 6} | sentences | 97 |  |
| `sentence.length.cv` | 1.3572 | ratio | 97 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 3.0312 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 113.1875 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.0087 | ratio | 32 |  |
| `lexical.token_count` | 3622 | tokens | 3622 |  |
| `lexical.type_count` | 1353 | types | 1353 |  |
| `lexical.type_token_ratio` | 0.3736 | ratio | 3622 |  |
| `lexical.mattr` | 0.8122 | ratio | 3622 |  |
| `lexical.mtld` | 99.5213 | tokens/factor | 3622 |  |
| `lexical.hapax_ratio` | 0.2764 | ratio | 3622 |  |
| `repetition.repeated_content_word_types` | 263 | types | 1830 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 37, "word": "white"}, {"count": 27, "word": "whiteness"}, {"count": 20, "word": "though"}, {"count": 14, "word": "yet"}, {"count": 11, "word": "even"}, {"count": 10, "word": "things"}, {"count": 10, "word": "upon"}, {"count": 9, "word": "us"}, {"count": 8, "word": "like"}, {"count": 8, "word": "man"}, {"count": 7, "word": "name"}, {"count": 7, "word": "soul"}, {"count": 7, "word": "thing"}, {"count": 6, "word": "great"}, {"count": 6, "word": "hue"}, {"count": 6, "word": "made"}, {"count": 6, "word": "one"}, {"count": 6, "word": "time"}, {"count": 5, "word": "albatross"}, {"count": 5, "word": "aspect"}] | word-count list | 1830 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 137 | ngram types | 3622 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 21, "n": 2, "ngram": "the white"}, {"count": 8, "n": 2, "ngram": "and though"}, {"count": 5, "n": 2, "ngram": "and yet"}, {"count": 5, "n": 2, "ngram": "the soul"}, {"count": 5, "n": 2, "ngram": "this whiteness"}, {"count": 5, "n": 2, "ngram": "though in"}, {"count": 4, "n": 3, "ngram": "of the white"}, {"count": 4, "n": 2, "ngram": "a white"}, {"count": 4, "n": 2, "ngram": "of whiteness"}, {"count": 4, "n": 2, "ngram": "the name"}] | ngram-count list | 3622 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0377 | ratio | 1830 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.4937 | score | 3622 |  |
| `readability.flesch_kincaid_grade` | 17.3231 | grade | 3622 |  |
| `readability.coleman_liau_index` | 10.9422 | grade | 3622 |  |
| `readability.automated_readability_index` | 19.8723 | grade | 3622 |  |
| `readability.smog_index` | 16.0518 | grade | 94 |  |
| `syntax.clause_marker_rate` | 10.7123 | markers/100 tokens | 3622 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0525 | markers/100 tokens | 3622 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1443 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4948 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1856 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0515 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.0515 | commas/sentence | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2148 | tokens/100 tokens | 3622 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 43

Section ID: `s078`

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
| `dialogue.character_ratio` | 0.5675 | ratio | 14 |  |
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

### Section: CHAPTER 44

Section ID: `s079`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 53 | sentences | 53 |  |
| `sentence.length.mean` | 38.2453 | tokens/sentence | 53 |  |
| `sentence.length.median` | 35 | tokens/sentence | 53 |  |
| `sentence.length.stdev` | 24.9792 | tokens | 53 |  |
| `sentence.length.percentiles` | {"p10": 13.2, "p25": 19.0, "p75": 58.0, "p90": 68.6} | tokens | 53 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 6, "21-25": 6, "26-30": 3, "31-40": 10, "41+": 19, "6-10": 2} | sentences | 53 |  |
| `sentence.length.cv` | 0.6531 | ratio | 53 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 4.0769 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 155.9231 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0367 | ratio | 13 |  |
| `lexical.token_count` | 2027 | tokens | 2027 |  |
| `lexical.type_count` | 809 | types | 809 |  |
| `lexical.type_token_ratio` | 0.3991 | ratio | 2027 |  |
| `lexical.mattr` | 0.8292 | ratio | 2027 |  |
| `lexical.mtld` | 103.0994 | tokens/factor | 2027 |  |
| `lexical.hapax_ratio` | 0.2861 | ratio | 2027 |  |
| `repetition.repeated_content_word_types` | 149 | types | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "ahab"}, {"count": 13, "word": "one"}, {"count": 9, "word": "sperm"}, {"count": 9, "word": "whale"}, {"count": 7, "word": "time"}, {"count": 6, "word": "charts"}, {"count": 6, "word": "particular"}, {"count": 6, "word": "though"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "whales"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "chart"}, {"count": 5, "word": "lines"}, {"count": 5, "word": "night"}, {"count": 5, "word": "place"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "seen"}, {"count": 5, "word": "times"}, {"count": 4, "word": "almost"}, {"count": 4, "word": "dick"}] | word-count list | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 97 | ngram types | 2027 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the sperm"}, {"count": 4, "n": 3, "ngram": "of the sperm"}, {"count": 4, "n": 2, "ngram": "moby dick"}, {"count": 4, "n": 2, "ngram": "sperm whales"}, {"count": 3, "n": 3, "ngram": "for the time"}, {"count": 3, "n": 3, "ngram": "the white whale"}, {"count": 3, "n": 2, "ngram": "any one"}, {"count": 3, "n": 2, "ngram": "degrees of"}, {"count": 3, "n": 2, "ngram": "lines and"}, {"count": 3, "n": 2, "ngram": "the time"}] | ngram-count list | 2027 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0487 | ratio | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 37.1917 | score | 2026 |  |
| `readability.flesch_kincaid_grade` | 17.9407 | grade | 2026 |  |
| `readability.coleman_liau_index` | 11.2993 | grade | 2026 |  |
| `readability.automated_readability_index` | 20.7367 | grade | 2026 |  |
| `readability.smog_index` | 15.9532 | grade | 51 |  |
| `syntax.clause_marker_rate` | 11.1001 | markers/100 tokens | 2027 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7854 | markers/100 tokens | 2027 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3396 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5849 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0377 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0566 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.4528 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.48 | tokens/100 tokens | 2027 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 45

Section ID: `s080`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 102 | sentences | 102 |  |
| `sentence.length.mean` | 32.1765 | tokens/sentence | 102 |  |
| `sentence.length.median` | 27 | tokens/sentence | 102 |  |
| `sentence.length.stdev` | 20.1866 | tokens | 102 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 17.25, "p75": 43.0, "p90": 58.8} | tokens | 102 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 8, "16-20": 10, "21-25": 14, "26-30": 11, "31-40": 15, "41+": 30, "6-10": 11} | sentences | 102 |  |
| `sentence.length.cv` | 0.6274 | ratio | 102 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 4.4348 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 142.6957 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0435 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.106 | ratio | 23 |  |
| `lexical.token_count` | 3282 | tokens | 3282 |  |
| `lexical.type_count` | 1111 | types | 1111 |  |
| `lexical.type_token_ratio` | 0.3385 | ratio | 3282 |  |
| `lexical.mattr` | 0.8265 | ratio | 3282 |  |
| `lexical.mtld` | 106.7689 | tokens/factor | 3282 |  |
| `lexical.hapax_ratio` | 0.2349 | ratio | 3282 |  |
| `repetition.repeated_content_word_types` | 240 | types | 1592 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 35, "word": "whale"}, {"count": 23, "word": "one"}, {"count": 19, "word": "ship"}, {"count": 17, "word": "sperm"}, {"count": 16, "word": "upon"}, {"count": 11, "word": "will"}, {"count": 9, "word": "three"}, {"count": 9, "word": "two"}, {"count": 8, "word": "captain"}, {"count": 8, "word": "found"}, {"count": 8, "word": "great"}, {"count": 8, "word": "known"}, {"count": 8, "word": "whales"}, {"count": 7, "word": "instances"}, {"count": 7, "word": "may"}, {"count": 7, "word": "new"}, {"count": 7, "word": "now"}, {"count": 7, "word": "time"}, {"count": 7, "word": "times"}, {"count": 7, "word": "way"}] | word-count list | 1592 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 165 | ngram types | 3282 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "sperm whale"}, {"count": 11, "n": 2, "ngram": "the ship"}, {"count": 9, "n": 3, "ngram": "the sperm whale"}, {"count": 9, "n": 2, "ngram": "the sperm"}, {"count": 6, "n": 2, "ngram": "a whale"}, {"count": 5, "n": 2, "ngram": "the shock"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 3, "ngram": "a sperm whale"}, {"count": 4, "n": 3, "ngram": "not so o"}, {"count": 4, "n": 2, "ngram": "a sperm"}] | ngram-count list | 3282 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0421 | ratio | 1592 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.2578 | score | 3281 |  |
| `readability.flesch_kincaid_grade` | 15.0405 | grade | 3281 |  |
| `readability.coleman_liau_index` | 9.8161 | grade | 3281 |  |
| `readability.automated_readability_index` | 16.3752 | grade | 3281 |  |
| `readability.smog_index` | 15.0764 | grade | 99 |  |
| `syntax.clause_marker_rate` | 9.7806 | markers/100 tokens | 3282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.936 | markers/100 tokens | 3282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2255 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4608 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0588 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0686 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5686 | commas/sentence | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7063 | tokens/100 tokens | 3282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 46

Section ID: `s081`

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
| `readability.flesch_reading_ease` | 32.4495 | score | 994 |  |
| `readability.flesch_kincaid_grade` | 18.2309 | grade | 994 |  |
| `readability.coleman_liau_index` | 12.1455 | grade | 994 |  |
| `readability.automated_readability_index` | 20.6905 | grade | 994 |  |
| `readability.smog_index` | 17.4329 | grade | 26 | SMOG is unreliable with fewer than 30 sentences (found 26) |
| `syntax.clause_marker_rate` | 10.7646 | markers/100 tokens | 994 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8229 | markers/100 tokens | 994 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1852 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8519 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5556 | commas/sentence | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3139 | tokens/100 tokens | 994 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 47

Section ID: `s082`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 27.1471 | tokens/sentence | 34 |  |
| `sentence.length.median` | 20.5 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 24.4109 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 12.25, "p75": 33.75, "p90": 66.1} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 6, "16-20": 4, "21-25": 6, "26-30": 1, "31-40": 3, "41+": 7, "6-10": 2} | sentences | 34 |  |
| `sentence.length.cv` | 0.8992 | ratio | 34 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 2.2667 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 61.5333 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0353 | ratio | 15 |  |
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
| `readability.flesch_reading_ease` | 52.0499 | score | 923 |  |
| `readability.flesch_kincaid_grade` | 12.9479 | grade | 923 |  |
| `readability.coleman_liau_index` | 10.2738 | grade | 923 |  |
| `readability.automated_readability_index` | 14.2882 | grade | 923 |  |
| `readability.smog_index` | 13.7935 | grade | 33 |  |
| `syntax.clause_marker_rate` | 10.0758 | markers/100 tokens | 923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6836 | markers/100 tokens | 923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1471 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7647 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1471 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0588 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.6002 | tokens/100 tokens | 923 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 48

Section ID: `s083`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 186 | sentences | 186 |  |
| `sentence.length.mean` | 21.1989 | tokens/sentence | 186 |  |
| `sentence.length.median` | 17 | tokens/sentence | 186 |  |
| `sentence.length.stdev` | 18.6357 | tokens | 186 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 7.0, "p75": 28.0, "p90": 44.0} | tokens | 186 |  |
| `sentence.length.histogram` | {"0-5": 28, "11-15": 15, "16-20": 24, "21-25": 19, "26-30": 13, "31-40": 17, "41+": 27, "6-10": 43} | sentences | 186 |  |
| `sentence.length.cv` | 0.8791 | ratio | 186 |  |
| `paragraph.count` | 51 | paragraphs | 51 |  |
| `paragraph.sentence_count.mean` | 3.6471 | sentences/paragraph | 51 |  |
| `paragraph.word_count.mean` | 77.3137 | tokens/paragraph | 51 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4118 | ratio | 51 |  |
| `dialogue.character_ratio` | 0.1773 | ratio | 51 |  |
| `lexical.token_count` | 3943 | tokens | 3943 |  |
| `lexical.type_count` | 1320 | types | 1320 |  |
| `lexical.type_token_ratio` | 0.3348 | ratio | 3943 |  |
| `lexical.mattr` | 0.8172 | ratio | 3943 |  |
| `lexical.mtld` | 105.3107 | tokens/factor | 3943 |  |
| `lexical.hapax_ratio` | 0.2242 | ratio | 3943 |  |
| `repetition.repeated_content_word_types` | 338 | types | 2108 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 26, "word": "boat"}, {"count": 24, "word": "pull"}, {"count": 18, "word": "boats"}, {"count": 18, "word": "like"}, {"count": 17, "word": "upon"}, {"count": 17, "word": "ye"}, {"count": 15, "word": "crew"}, {"count": 15, "word": "now"}, {"count": 14, "word": "one"}, {"count": 13, "word": "starbuck"}, {"count": 13, "word": "white"}, {"count": 11, "word": "ahab"}, {"count": 11, "word": "give"}, {"count": 11, "word": "sea"}, {"count": 11, "word": "seemed"}, {"count": 11, "word": "still"}, {"count": 11, "word": "stubb"}, {"count": 11, "word": "water"}, {"count": 11, "word": "way"}, {"count": 10, "word": "boys"}] | word-count list | 2108 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 211 | ngram types | 3943 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "the boat"}, {"count": 9, "n": 3, "ngram": "of the boat"}, {"count": 9, "n": 2, "ngram": "his crew"}, {"count": 9, "n": 2, "ngram": "like a"}, {"count": 9, "n": 2, "ngram": "the sea"}, {"count": 9, "n": 2, "ngram": "upon the"}, {"count": 7, "n": 2, "ngram": "give way"}, {"count": 6, "n": 2, "ngram": "pull my"}, {"count": 5, "n": 3, "ngram": "the other boats"}, {"count": 5, "n": 3, "ngram": "to his crew"}] | ngram-count list | 3943 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.065 | ratio | 2108 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.3071 | score | 3943 |  |
| `readability.flesch_kincaid_grade` | 9.4452 | grade | 3943 |  |
| `readability.coleman_liau_index` | 9.0781 | grade | 3943 |  |
| `readability.automated_readability_index` | 10.2671 | grade | 3943 |  |
| `readability.smog_index` | 11.2299 | grade | 185 |  |
| `syntax.clause_marker_rate` | 8.2425 | markers/100 tokens | 3943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0434 | markers/100 tokens | 3943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1075 | ratio | 186 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5484 | ratio | 186 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0806 | ratio | 186 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2258 | ratio | 186 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.914 | commas/sentence | 186 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8514 | tokens/100 tokens | 3943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 49

Section ID: `s084`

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
| `dialogue.character_ratio` | 0.2026 | ratio | 10 |  |
| `lexical.token_count` | 833 | tokens | 833 |  |
| `lexical.type_count` | 411 | types | 411 |  |
| `lexical.type_token_ratio` | 0.4934 | ratio | 833 |  |
| `lexical.mattr` | 0.8211 | ratio | 833 |  |
| `lexical.mtld` | 111.5098 | tokens/factor | 833 |  |
| `lexical.hapax_ratio` | 0.3601 | ratio | 833 |  |
| `repetition.repeated_content_word_types` | 55 | types | 419 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "whale"}, {"count": 6, "word": "considering"}, {"count": 5, "word": "life"}, {"count": 5, "word": "mr"}, {"count": 5, "word": "now"}, {"count": 5, "word": "said"}, {"count": 4, "word": "like"}, {"count": 4, "word": "things"}, {"count": 3, "word": "boat"}, {"count": 3, "word": "death"}, {"count": 3, "word": "flask"}, {"count": 3, "word": "joke"}, {"count": 3, "word": "man"}, {"count": 3, "word": "nothing"}, {"count": 3, "word": "queequeg"}, {"count": 3, "word": "sort"}, {"count": 3, "word": "thing"}, {"count": 3, "word": "water"}, {"count": 2, "word": "case"}, {"count": 2, "word": "certain"}] | word-count list | 419 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 22 | ngram types | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "considering that"}, {"count": 4, "n": 2, "ngram": "said i"}, {"count": 3, "n": 2, "ngram": "sort of"}, {"count": 2, "n": 3, "ngram": "i turning to"}, {"count": 2, "n": 3, "ngram": "queequeg said i"}, {"count": 2, "n": 3, "ngram": "said i turning"}, {"count": 2, "n": 2, "ngram": "a man"}, {"count": 2, "n": 2, "ngram": "death and"}, {"count": 2, "n": 2, "ngram": "i turning"}, {"count": 2, "n": 2, "ngram": "mr flask"}] | ngram-count list | 833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0501 | ratio | 419 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.5785 | score | 833 |  |
| `readability.flesch_kincaid_grade` | 12.898 | grade | 833 |  |
| `readability.coleman_liau_index` | 9.1109 | grade | 833 |  |
| `readability.automated_readability_index` | 14.1961 | grade | 833 |  |
| `readability.smog_index` | 13.199 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 9.7239 | markers/100 tokens | 833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4418 | markers/100 tokens | 833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1379 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7931 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1379 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0345 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5172 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2005 | tokens/100 tokens | 833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 50

Section ID: `s085`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 25 | sentences | 25 |  |
| `sentence.length.mean` | 40.28 | tokens/sentence | 25 |  |
| `sentence.length.median` | 22 | tokens/sentence | 25 |  |
| `sentence.length.stdev` | 49.0131 | tokens | 25 |  |
| `sentence.length.percentiles` | {"p10": 7.2, "p25": 13.0, "p75": 42.0, "p90": 92.8} | tokens | 25 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 2, "21-25": 2, "26-30": 1, "31-40": 3, "41+": 7, "6-10": 3} | sentences | 25 |  |
| `sentence.length.cv` | 1.2168 | ratio | 25 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 2.7778 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 111.8889 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.0774 | ratio | 9 |  |
| `lexical.token_count` | 1007 | tokens | 1007 |  |
| `lexical.type_count` | 464 | types | 464 |  |
| `lexical.type_token_ratio` | 0.4608 | ratio | 1007 |  |
| `lexical.mattr` | 0.8287 | ratio | 1007 |  |
| `lexical.mtld` | 113.1905 | tokens/factor | 1007 |  |
| `lexical.hapax_ratio` | 0.3366 | ratio | 1007 |  |
| `repetition.repeated_content_word_types` | 64 | types | 489 | repetition may be rhetorical or thematic; review evidence before editing |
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
| `syntax.passive_sentence_ratio` | 0.28 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.04 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.08 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.68 | commas/sentence | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.993 | tokens/100 tokens | 1007 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 51

Section ID: `s086`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 48 | sentences | 48 |  |
| `sentence.length.mean` | 31.3125 | tokens/sentence | 48 |  |
| `sentence.length.median` | 28 | tokens/sentence | 48 |  |
| `sentence.length.stdev` | 19.1204 | tokens | 48 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 18.0, "p75": 47.75, "p90": 59.0} | tokens | 48 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 2, "16-20": 5, "21-25": 6, "26-30": 7, "31-40": 5, "41+": 15, "6-10": 5} | sentences | 48 |  |
| `sentence.length.cv` | 0.6106 | ratio | 48 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 3.6923 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 115.6154 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0022 | ratio | 13 |  |
| `lexical.token_count` | 1503 | tokens | 1503 |  |
| `lexical.type_count` | 668 | types | 668 |  |
| `lexical.type_token_ratio` | 0.4444 | ratio | 1503 |  |
| `lexical.mattr` | 0.8454 | ratio | 1503 |  |
| `lexical.mtld` | 137.418 | tokens/factor | 1503 |  |
| `lexical.hapax_ratio` | 0.3247 | ratio | 1503 |  |
| `repetition.repeated_content_word_types` | 109 | types | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "one"}, {"count": 10, "word": "still"}, {"count": 9, "word": "every"}, {"count": 9, "word": "night"}, {"count": 9, "word": "us"}, {"count": 7, "word": "seemed"}, {"count": 7, "word": "though"}, {"count": 6, "word": "jet"}, {"count": 6, "word": "like"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "days"}, {"count": 5, "word": "time"}, {"count": 4, "word": "ahab"}, {"count": 4, "word": "along"}, {"count": 4, "word": "cape"}, {"count": 4, "word": "day"}, {"count": 4, "word": "deck"}, {"count": 4, "word": "descried"}, {"count": 4, "word": "long"}, {"count": 4, "word": "man"}] | word-count list | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 39 | ngram types | 1503 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the ship"}, {"count": 3, "n": 2, "ngram": "us on"}, {"count": 2, "n": 3, "ngram": "beckoning us on"}, {"count": 2, "n": 3, "ngram": "of the ship"}, {"count": 2, "n": 3, "ngram": "silvery jet was"}, {"count": 2, "n": 3, "ngram": "to the blast"}, {"count": 2, "n": 2, "ngram": "a lowering"}, {"count": 2, "n": 2, "ngram": "a silvery"}, {"count": 2, "n": 2, "ngram": "along the"}, {"count": 2, "n": 2, "ngram": "and every"}] | ngram-count list | 1503 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0376 | ratio | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.6003 | score | 1503 |  |
| `readability.flesch_kincaid_grade` | 14.5977 | grade | 1503 |  |
| `readability.coleman_liau_index` | 10.3272 | grade | 1503 |  |
| `readability.automated_readability_index` | 16.561 | grade | 1503 |  |
| `readability.smog_index` | 14.3352 | grade | 46 |  |
| `syntax.clause_marker_rate` | 12.2422 | markers/100 tokens | 1503 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5888 | markers/100 tokens | 1503 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2083 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7083 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0208 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8542 | commas/sentence | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5303 | tokens/100 tokens | 1503 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 52

Section ID: `s087`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 28 | sentences | 28 |  |
| `sentence.length.mean` | 25.5714 | tokens/sentence | 28 |  |
| `sentence.length.median` | 24 | tokens/sentence | 28 |  |
| `sentence.length.stdev` | 19.0571 | tokens | 28 |  |
| `sentence.length.percentiles` | {"p10": 5.1, "p25": 9.5, "p75": 34.5, "p90": 49.2} | tokens | 28 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 2, "16-20": 2, "21-25": 4, "26-30": 3, "31-40": 4, "41+": 5, "6-10": 5} | sentences | 28 |  |
| `sentence.length.cv` | 0.7453 | ratio | 28 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.1111 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 79.5556 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2222 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.075 | ratio | 9 |  |
| `lexical.token_count` | 716 | tokens | 716 |  |
| `lexical.type_count` | 375 | types | 375 |  |
| `lexical.type_token_ratio` | 0.5237 | ratio | 716 |  |
| `lexical.mattr` | 0.8397 | ratio | 716 |  |
| `lexical.mtld` | 125.3906 | tokens/factor | 716 |  |
| `lexical.hapax_ratio` | 0.3897 | ratio | 716 |  |
| `repetition.repeated_content_word_types` | 46 | types | 363 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "ship"}, {"count": 5, "word": "us"}, {"count": 4, "word": "round"}, {"count": 4, "word": "seemed"}, {"count": 4, "word": "world"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "far"}, {"count": 3, "word": "home"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "sight"}, {"count": 3, "word": "though"}, {"count": 3, "word": "time"}, {"count": 3, "word": "wind"}, {"count": 2, "word": "address"}, {"count": 2, "word": "ahoy"}, {"count": 2, "word": "albatross"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "away"}, {"count": 2, "word": "bound"}, {"count": 2, "word": "cruising"}] | word-count list | 363 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 16 | ngram types | 716 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 3, "ngram": "round the world"}, {"count": 3, "n": 2, "ngram": "round the"}, {"count": 3, "n": 2, "ngram": "sea and"}, {"count": 3, "n": 2, "ngram": "the world"}, {"count": 2, "n": 3, "ngram": "tell them to"}, {"count": 2, "n": 3, "ngram": "them to address"}, {"count": 2, "n": 2, "ngram": "a good"}, {"count": 2, "n": 2, "ngram": "his trumpet"}, {"count": 2, "n": 2, "ngram": "like the"}, {"count": 2, "n": 2, "ngram": "tell them"}] | ngram-count list | 716 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0358 | ratio | 363 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.6089 | score | 716 |  |
| `readability.flesch_kincaid_grade` | 11.6469 | grade | 716 |  |
| `readability.coleman_liau_index` | 9.4373 | grade | 716 |  |
| `readability.automated_readability_index` | 13.4158 | grade | 716 |  |
| `readability.smog_index` | 11.2855 | grade | 26 | SMOG is unreliable with fewer than 30 sentences (found 26) |
| `syntax.clause_marker_rate` | 9.4972 | markers/100 tokens | 716 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6089 | markers/100 tokens | 716 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1071 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7857 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1071 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.25 | ratio | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9643 | commas/sentence | 28 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3966 | tokens/100 tokens | 716 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 53

Section ID: `s088`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 51 | sentences | 51 |  |
| `sentence.length.mean` | 31.6078 | tokens/sentence | 51 |  |
| `sentence.length.median` | 29 | tokens/sentence | 51 |  |
| `sentence.length.stdev` | 20.6085 | tokens | 51 |  |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 19.0, "p75": 43.0, "p90": 49.0} | tokens | 51 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 7, "16-20": 4, "21-25": 5, "26-30": 7, "31-40": 9, "41+": 15, "6-10": 1} | sentences | 51 |  |
| `sentence.length.cv` | 0.652 | ratio | 51 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 5.1 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 161.2 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0087 | ratio | 10 |  |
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
| `readability.flesch_reading_ease` | 46.5291 | score | 1612 |  |
| `readability.flesch_kincaid_grade` | 14.7788 | grade | 1612 |  |
| `readability.coleman_liau_index` | 10.4349 | grade | 1612 |  |
| `readability.automated_readability_index` | 16.4401 | grade | 1612 |  |
| `readability.smog_index` | 14.4109 | grade | 50 |  |
| `syntax.clause_marker_rate` | 10.732 | markers/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1563 | markers/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1569 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5882 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0588 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0196 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.9804 | commas/sentence | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.737 | tokens/100 tokens | 1612 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 54

Section ID: `s089`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 303 | sentences | 303 |  |
| `sentence.length.mean` | 26.2574 | tokens/sentence | 303 |  |
| `sentence.length.median` | 21 | tokens/sentence | 303 |  |
| `sentence.length.stdev` | 22.4271 | tokens | 303 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 35.5, "p90": 54.8} | tokens | 303 |  |
| `sentence.length.histogram` | {"0-5": 33, "11-15": 32, "16-20": 35, "21-25": 30, "26-30": 22, "31-40": 46, "41+": 57, "6-10": 48} | sentences | 303 |  |
| `sentence.length.cv` | 0.8541 | ratio | 303 |  |
| `paragraph.count` | 113 | paragraphs | 113 |  |
| `paragraph.sentence_count.mean` | 2.6814 | sentences/paragraph | 113 |  |
| `paragraph.word_count.mean` | 70.4071 | tokens/paragraph | 113 |  |
| `paragraph.dialogue_tagged_ratio` | 0.9292 | ratio | 113 |  |
| `dialogue.character_ratio` | 0.016 | ratio | 113 |  |
| `lexical.token_count` | 7956 | tokens | 7956 |  |
| `lexical.type_count` | 2190 | types | 2190 |  |
| `lexical.type_token_ratio` | 0.2753 | ratio | 7956 |  |
| `lexical.mattr` | 0.8256 | ratio | 7956 |  |
| `lexical.mtld` | 113.2584 | tokens/factor | 7956 |  |
| `lexical.hapax_ratio` | 0.1838 | ratio | 7956 |  |
| `repetition.repeated_content_word_types` | 615 | types | 3900 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 37, "word": "steelkilt"}, {"count": 36, "word": "captain"}, {"count": 30, "word": "gentlemen"}, {"count": 29, "word": "now"}, {"count": 25, "word": "one"}, {"count": 24, "word": "upon"}, {"count": 23, "word": "ye"}, {"count": 22, "word": "lakeman"}, {"count": 21, "word": "radney"}, {"count": 19, "word": "man"}, {"count": 19, "word": "men"}, {"count": 19, "word": "ship"}, {"count": 19, "word": "two"}, {"count": 18, "word": "don"}, {"count": 18, "word": "like"}, {"count": 17, "word": "mate"}, {"count": 17, "word": "said"}, {"count": 16, "word": "still"}, {"count": 15, "word": "three"}, {"count": 14, "word": "deck"}] | word-count list | 3900 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 503 | ngram types | 7956 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 27, "n": 2, "ngram": "the captain"}, {"count": 16, "n": 2, "ngram": "the lakeman"}, {"count": 15, "n": 2, "ngram": "the ship"}, {"count": 14, "n": 2, "ngram": "the mate"}, {"count": 10, "n": 2, "ngram": "one of"}, {"count": 10, "n": 2, "ngram": "upon the"}, {"count": 9, "n": 2, "ngram": "the deck"}, {"count": 9, "n": 2, "ngram": "the forecastle"}, {"count": 9, "n": 2, "ngram": "the pumps"}, {"count": 9, "n": 2, "ngram": "turn to"}] | ngram-count list | 7956 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0382 | ratio | 3900 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.1057 | score | 7956 |  |
| `readability.flesch_kincaid_grade` | 11.7651 | grade | 7956 |  |
| `readability.coleman_liau_index` | 9.1012 | grade | 7956 |  |
| `readability.automated_readability_index` | 12.7118 | grade | 7956 |  |
| `readability.smog_index` | 12.7838 | grade | 299 |  |
| `syntax.clause_marker_rate` | 9.6405 | markers/100 tokens | 7956 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9216 | markers/100 tokens | 7956 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1584 | ratio | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4356 | ratio | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.099 | ratio | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1287 | ratio | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3465 | commas/sentence | 303 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4832 | tokens/100 tokens | 7956 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 55

Section ID: `s090`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 70 | sentences | 70 |  |
| `sentence.length.mean` | 26.9429 | tokens/sentence | 70 |  |
| `sentence.length.median` | 24 | tokens/sentence | 70 |  |
| `sentence.length.stdev` | 14.0121 | tokens | 70 |  |
| `sentence.length.percentiles` | {"p10": 13.0, "p25": 18.0, "p75": 34.75, "p90": 44.2} | tokens | 70 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 6, "16-20": 16, "21-25": 13, "26-30": 9, "31-40": 10, "41+": 11, "6-10": 3} | sentences | 70 |  |
| `sentence.length.cv` | 0.5201 | ratio | 70 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 4.6667 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 125.7333 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0523 | ratio | 15 |  |
| `lexical.token_count` | 1886 | tokens | 1886 |  |
| `lexical.type_count` | 757 | types | 757 |  |
| `lexical.type_token_ratio` | 0.4014 | ratio | 1886 |  |
| `lexical.mattr` | 0.8185 | ratio | 1886 |  |
| `lexical.mtld` | 110.7319 | tokens/factor | 1886 |  |
| `lexical.hapax_ratio` | 0.2863 | ratio | 1886 |  |
| `repetition.repeated_content_word_types` | 140 | types | 951 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 32, "word": "whale"}, {"count": 16, "word": "one"}, {"count": 10, "word": "like"}, {"count": 9, "word": "leviathan"}, {"count": 9, "word": "whales"}, {"count": 8, "word": "old"}, {"count": 7, "word": "may"}, {"count": 7, "word": "picture"}, {"count": 6, "word": "scientific"}, {"count": 5, "word": "even"}, {"count": 5, "word": "great"}, {"count": 5, "word": "pictures"}, {"count": 5, "word": "us"}, {"count": 4, "word": "book"}, {"count": 4, "word": "captain"}, {"count": 4, "word": "curious"}, {"count": 4, "word": "eye"}, {"count": 4, "word": "living"}, {"count": 4, "word": "man"}, {"count": 4, "word": "portrait"}] | word-count list | 951 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 97 | ngram types | 1886 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "pictures of"}, {"count": 4, "n": 3, "ngram": "of the whale"}, {"count": 4, "n": 2, "ngram": "may be"}, {"count": 4, "n": 2, "ngram": "picture of"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 3, "n": 3, "ngram": "it may be"}, {"count": 3, "n": 3, "ngram": "pictures of the"}, {"count": 3, "n": 3, "ngram": "purporting to be"}] | ngram-count list | 1886 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0463 | ratio | 951 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.1049 | score | 1881 |  |
| `readability.flesch_kincaid_grade` | 13.322 | grade | 1881 |  |
| `readability.coleman_liau_index` | 10.326 | grade | 1881 |  |
| `readability.automated_readability_index` | 13.9976 | grade | 1881 |  |
| `readability.smog_index` | 14.6576 | grade | 69 |  |
| `syntax.clause_marker_rate` | 8.6957 | markers/100 tokens | 1886 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8706 | markers/100 tokens | 1886 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4429 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0571 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0286 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1429 | commas/sentence | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7497 | tokens/100 tokens | 1886 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 56

Section ID: `s091`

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
| `lexical.mattr` | 0.7923 | ratio | 1304 |  |
| `lexical.mtld` | 82.5225 | tokens/factor | 1304 |  |
| `lexical.hapax_ratio` | 0.3298 | ratio | 1304 |  |
| `repetition.repeated_content_word_types` | 90 | types | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "whale"}, {"count": 8, "word": "one"}, {"count": 8, "word": "sea"}, {"count": 7, "word": "like"}, {"count": 6, "word": "boat"}, {"count": 6, "word": "right"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "whales"}, {"count": 5, "word": "engravings"}, {"count": 5, "word": "french"}, {"count": 5, "word": "pictures"}, {"count": 5, "word": "ship"}, {"count": 5, "word": "sperm"}, {"count": 4, "word": "black"}, {"count": 4, "word": "garnery"}, {"count": 4, "word": "great"}, {"count": 4, "word": "scenes"}, {"count": 4, "word": "though"}, {"count": 4, "word": "whaling"}, {"count": 3, "word": "act"}] | word-count list | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 56 | ngram types | 1304 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "right whale"}, {"count": 4, "n": 2, "ngram": "like a"}, {"count": 4, "n": 2, "ngram": "the ship"}, {"count": 4, "n": 2, "ngram": "the whale"}, {"count": 4, "n": 2, "ngram": "whaling scenes"}, {"count": 3, "n": 3, "ngram": "in the act"}, {"count": 3, "n": 3, "ngram": "of the whale"}, {"count": 3, "n": 3, "ngram": "the act of"}, {"count": 3, "n": 2, "ngram": "act of"}, {"count": 3, "n": 2, "ngram": "of whales"}] | ngram-count list | 1304 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0429 | ratio | 676 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.8566 | score | 1304 |  |
| `readability.flesch_kincaid_grade` | 15.4486 | grade | 1304 |  |
| `readability.coleman_liau_index` | 10.6179 | grade | 1304 |  |
| `readability.automated_readability_index` | 17.1584 | grade | 1304 |  |
| `readability.smog_index` | 15.3679 | grade | 39 |  |
| `syntax.clause_marker_rate` | 8.2055 | markers/100 tokens | 1304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0675 | markers/100 tokens | 1304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.625 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.025 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.55 | commas/sentence | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4571 | tokens/100 tokens | 1304 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 57

Section ID: `s092`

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
| `dialogue.character_ratio` | 0.0024 | ratio | 12 |  |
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
| `syntax.comma_per_sentence` | 2.1935 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1665 | tokens/100 tokens | 943 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 58

Section ID: `s093`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 30 | sentences | 30 |  |
| `sentence.length.mean` | 33.5333 | tokens/sentence | 30 |  |
| `sentence.length.median` | 25 | tokens/sentence | 30 |  |
| `sentence.length.stdev` | 28.3804 | tokens | 30 |  |
| `sentence.length.percentiles` | {"p10": 9.9, "p25": 19.0, "p75": 43.75, "p90": 56.1} | tokens | 30 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 5, "21-25": 5, "26-30": 3, "31-40": 3, "41+": 9, "6-10": 2} | sentences | 30 |  |
| `sentence.length.cv` | 0.8463 | ratio | 30 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 2.3077 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 77.3846 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.0027 | ratio | 13 |  |
| `lexical.token_count` | 1006 | tokens | 1006 |  |
| `lexical.type_count` | 480 | types | 480 |  |
| `lexical.type_token_ratio` | 0.4771 | ratio | 1006 |  |
| `lexical.mattr` | 0.8046 | ratio | 1006 |  |
| `lexical.mtld` | 96.1551 | tokens/factor | 1006 |  |
| `lexical.hapax_ratio` | 0.3598 | ratio | 1006 |  |
| `repetition.repeated_content_word_types` | 58 | types | 519 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "sea"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "ocean"}, {"count": 6, "word": "though"}, {"count": 5, "word": "brit"}, {"count": 5, "word": "consider"}, {"count": 5, "word": "creatures"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "one"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "even"}, {"count": 4, "word": "land"}, {"count": 4, "word": "like"}, {"count": 4, "word": "man"}, {"count": 4, "word": "side"}, {"count": 4, "word": "vast"}, {"count": 3, "word": "may"}, {"count": 3, "word": "right"}, {"count": 3, "word": "ships"}, {"count": 3, "word": "will"}] | word-count list | 519 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 39 | ngram types | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 3, "ngram": "of the sea"}, {"count": 4, "n": 3, "ngram": "the sea and"}, {"count": 4, "n": 2, "ngram": "sea and"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 2, "ngram": "for ever"}, {"count": 3, "n": 2, "ngram": "the land"}, {"count": 2, "n": 3, "ngram": "a miracle upon"}, {"count": 2, "n": 3, "ngram": "and the land"}, {"count": 2, "n": 3, "ngram": "creatures of the"}] | ngram-count list | 1006 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0655 | ratio | 519 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.7381 | score | 1006 |  |
| `readability.flesch_kincaid_grade` | 15.8054 | grade | 1006 |  |
| `readability.coleman_liau_index` | 10.2628 | grade | 1006 |  |
| `readability.automated_readability_index` | 18.0711 | grade | 1006 |  |
| `readability.smog_index` | 14.6055 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 12.0278 | markers/100 tokens | 1006 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.666 | markers/100 tokens | 1006 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6667 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0667 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5 | commas/sentence | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4911 | tokens/100 tokens | 1006 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 59

Section ID: `s094`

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
| `readability.flesch_reading_ease` | 48.7164 | score | 920 |  |
| `readability.flesch_kincaid_grade` | 14.0828 | grade | 920 |  |
| `readability.coleman_liau_index` | 10.3978 | grade | 920 |  |
| `readability.automated_readability_index` | 15.6615 | grade | 920 |  |
| `readability.smog_index` | 14.1672 | grade | 30 |  |
| `syntax.clause_marker_rate` | 9.0217 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1304 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1935 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8387 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0645 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.129 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5484 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3913 | tokens/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 60

Section ID: `s095`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 42.9706 | tokens/sentence | 34 |  |
| `sentence.length.median` | 36 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 28.7243 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 20.0, "p75": 67.25, "p90": 80.7} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 4, "16-20": 3, "21-25": 0, "26-30": 1, "31-40": 10, "41+": 13, "6-10": 1} | sentences | 34 |  |
| `sentence.length.cv` | 0.6685 | ratio | 34 |  |
| `paragraph.count` | 11 | paragraphs | 11 |  |
| `paragraph.sentence_count.mean` | 3.0909 | sentences/paragraph | 11 |  |
| `paragraph.word_count.mean` | 132.8182 | tokens/paragraph | 11 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.0027 | ratio | 11 |  |
| `lexical.token_count` | 1461 | tokens | 1461 |  |
| `lexical.type_count` | 607 | types | 607 |  |
| `lexical.type_token_ratio` | 0.4155 | ratio | 1461 |  |
| `lexical.mattr` | 0.8036 | ratio | 1461 |  |
| `lexical.mtld` | 89.1269 | tokens/factor | 1461 |  |
| `lexical.hapax_ratio` | 0.2998 | ratio | 1461 |  |
| `repetition.repeated_content_word_types` | 99 | types | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "boat"}, {"count": 14, "word": "line"}, {"count": 8, "word": "like"}, {"count": 8, "word": "one"}, {"count": 7, "word": "will"}, {"count": 6, "word": "hemp"}, {"count": 6, "word": "tub"}, {"count": 5, "word": "end"}, {"count": 5, "word": "much"}, {"count": 5, "word": "though"}, {"count": 5, "word": "whale-line"}, {"count": 4, "word": "almost"}, {"count": 4, "word": "common"}, {"count": 4, "word": "entire"}, {"count": 4, "word": "every"}, {"count": 4, "word": "first"}, {"count": 4, "word": "harpoon"}, {"count": 4, "word": "rope"}, {"count": 4, "word": "seated"}, {"count": 4, "word": "two"}] | word-count list | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 63 | ngram types | 1461 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the boat"}, {"count": 11, "n": 2, "ngram": "the line"}, {"count": 4, "n": 3, "ngram": "of the boat"}, {"count": 4, "n": 3, "ngram": "of the line"}, {"count": 4, "n": 2, "ngram": "the tub"}, {"count": 3, "n": 3, "ngram": "attached to the"}, {"count": 3, "n": 3, "ngram": "the lower end"}, {"count": 3, "n": 2, "ngram": "attached to"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "lower end"}] | ngram-count list | 1461 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.046 | ratio | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 37.6329 | score | 1461 |  |
| `readability.flesch_kincaid_grade` | 19.0089 | grade | 1461 |  |
| `readability.coleman_liau_index` | 9.764 | grade | 1461 |  |
| `readability.automated_readability_index` | 21.7192 | grade | 1461 |  |
| `readability.smog_index` | 15.5499 | grade | 33 |  |
| `syntax.clause_marker_rate` | 10.6776 | markers/100 tokens | 1461 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3121 | markers/100 tokens | 1461 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.5 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8235 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0588 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2353 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6427 | tokens/100 tokens | 1461 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 61

Section ID: `s096`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 80 | sentences | 80 |  |
| `sentence.length.mean` | 24.5625 | tokens/sentence | 80 |  |
| `sentence.length.median` | 21 | tokens/sentence | 80 |  |
| `sentence.length.stdev` | 16.7323 | tokens | 80 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 11.0, "p75": 35.0, "p90": 48.2} | tokens | 80 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 10, "16-20": 9, "21-25": 10, "26-30": 7, "31-40": 10, "41+": 16, "6-10": 7} | sentences | 80 |  |
| `sentence.length.cv` | 0.6812 | ratio | 80 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 3.2 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 78.6 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0.44 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.0757 | ratio | 25 |  |
| `lexical.token_count` | 1965 | tokens | 1965 |  |
| `lexical.type_count` | 816 | types | 816 |  |
| `lexical.type_token_ratio` | 0.4153 | ratio | 1965 |  |
| `lexical.mattr` | 0.8203 | ratio | 1965 |  |
| `lexical.mtld` | 110.33 | tokens/factor | 1965 |  |
| `lexical.hapax_ratio` | 0.2936 | ratio | 1965 |  |
| `repetition.repeated_content_word_types` | 163 | types | 1025 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "whale"}, {"count": 14, "word": "like"}, {"count": 14, "word": "stubb"}, {"count": 11, "word": "now"}, {"count": 10, "word": "boat"}, {"count": 9, "word": "start"}, {"count": 8, "word": "line"}, {"count": 7, "word": "air"}, {"count": 7, "word": "sea"}, {"count": 6, "word": "every"}, {"count": 6, "word": "part"}, {"count": 6, "word": "water"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "fish"}, {"count": 5, "word": "pipe"}, {"count": 4, "word": "back"}, {"count": 4, "word": "head"}, {"count": 4, "word": "last"}, {"count": 4, "word": "red"}, {"count": 4, "word": "round"}] | word-count list | 1025 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 74 | ngram types | 1965 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the whale"}, {"count": 9, "n": 2, "ngram": "start her"}, {"count": 7, "n": 2, "ngram": "the boat"}, {"count": 6, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "the line"}, {"count": 4, "n": 2, "ngram": "his pipe"}, {"count": 4, "n": 2, "ngram": "the air"}, {"count": 3, "n": 3, "ngram": "part of the"}, {"count": 3, "n": 2, "ngram": "air and"}] | ngram-count list | 1965 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0498 | ratio | 1025 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.7275 | score | 1965 |  |
| `readability.flesch_kincaid_grade` | 11.1288 | grade | 1965 |  |
| `readability.coleman_liau_index` | 9.1874 | grade | 1965 |  |
| `readability.automated_readability_index` | 12.2743 | grade | 1965 |  |
| `readability.smog_index` | 11.7167 | grade | 77 |  |
| `syntax.clause_marker_rate` | 8.6005 | markers/100 tokens | 1965 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.715 | markers/100 tokens | 1965 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.125 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5875 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2625 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.075 | commas/sentence | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9847 | tokens/100 tokens | 1965 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 62

Section ID: `s097`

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
| `readability.flesch_reading_ease` | 44.117 | score | 568 |  |
| `readability.flesch_kincaid_grade` | 17.185 | grade | 568 |  |
| `readability.coleman_liau_index` | 9.2265 | grade | 568 |  |
| `readability.automated_readability_index` | 19.4868 | grade | 568 |  |
| `readability.smog_index` | 15.9941 | grade | 14 | SMOG is unreliable with fewer than 30 sentences (found 14) |
| `syntax.clause_marker_rate` | 10.0352 | markers/100 tokens | 568 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8732 | markers/100 tokens | 568 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8667 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1333 | ratio | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8 | commas/sentence | 15 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7042 | tokens/100 tokens | 568 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 63

Section ID: `s098`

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
| `lexical.type_count` | 250 | types | 250 |  |
| `lexical.type_token_ratio` | 0.5274 | ratio | 474 |  |
| `lexical.mattr` | 0.8188 | ratio | 474 |  |
| `lexical.mtld` | 91.2352 | tokens/factor | 474 |  |
| `lexical.hapax_ratio` | 0.3903 | ratio | 474 |  |
| `repetition.repeated_content_word_types` | 26 | types | 237 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "line"}, {"count": 5, "word": "second"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "harpoons"}, {"count": 4, "word": "iron"}, {"count": 4, "word": "one"}, {"count": 3, "word": "boat"}, {"count": 3, "word": "crotch"}, {"count": 3, "word": "first"}, {"count": 3, "word": "must"}, {"count": 3, "word": "two"}, {"count": 2, "word": "becomes"}, {"count": 2, "word": "connected"}, {"count": 2, "word": "dangling"}, {"count": 2, "word": "grow"}, {"count": 2, "word": "however"}, {"count": 2, "word": "instantly"}, {"count": 2, "word": "irons"}, {"count": 2, "word": "making"}, {"count": 2, "word": "may"}] | word-count list | 237 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 15 | ngram types | 474 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the line"}, {"count": 3, "n": 3, "ngram": "the second iron"}, {"count": 3, "n": 2, "ngram": "second iron"}, {"count": 3, "n": 2, "ngram": "the crotch"}, {"count": 3, "n": 2, "ngram": "the first"}, {"count": 3, "n": 2, "ngram": "the second"}, {"count": 2, "n": 3, "ngram": "connected with the"}, {"count": 2, "n": 3, "ngram": "second iron is"}, {"count": 2, "n": 3, "ngram": "with the line"}, {"count": 2, "n": 2, "ngram": "connected with"}] | ngram-count list | 474 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0464 | ratio | 237 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.6028 | score | 474 |  |
| `readability.flesch_kincaid_grade` | 14.1044 | grade | 474 |  |
| `readability.coleman_liau_index` | 11.1986 | grade | 474 |  |
| `readability.automated_readability_index` | 14.988 | grade | 474 |  |
| `readability.smog_index` | 15.752 | grade | 17 | SMOG is unreliable with fewer than 30 sentences (found 17) |
| `syntax.clause_marker_rate` | 8.2278 | markers/100 tokens | 474 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0084 | markers/100 tokens | 474 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2778 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7222 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7778 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.1646 | tokens/100 tokens | 474 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 64

Section ID: `s099`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 139 | sentences | 139 |  |
| `sentence.length.mean` | 21.4676 | tokens/sentence | 139 |  |
| `sentence.length.median` | 14 | tokens/sentence | 139 |  |
| `sentence.length.stdev` | 26.1917 | tokens | 139 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 26.0, "p90": 41.4} | tokens | 139 |  |
| `sentence.length.histogram` | {"0-5": 23, "11-15": 23, "16-20": 18, "21-25": 12, "26-30": 12, "31-40": 8, "41+": 16, "6-10": 27} | sentences | 139 |  |
| `sentence.length.cv` | 1.2201 | ratio | 139 |  |
| `paragraph.count` | 59 | paragraphs | 59 |  |
| `paragraph.sentence_count.mean` | 2.3559 | sentences/paragraph | 59 |  |
| `paragraph.word_count.mean` | 50.5763 | tokens/paragraph | 59 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6949 | ratio | 59 |  |
| `dialogue.character_ratio` | 0.3807 | ratio | 59 |  |
| `lexical.token_count` | 2984 | tokens | 2984 |  |
| `lexical.type_count` | 997 | types | 997 |  |
| `lexical.type_token_ratio` | 0.3341 | ratio | 2984 |  |
| `lexical.mattr` | 0.8188 | ratio | 2984 |  |
| `lexical.mtld` | 101.8469 | tokens/factor | 2984 |  |
| `lexical.hapax_ratio` | 0.2195 | ratio | 2984 |  |
| `repetition.repeated_content_word_types` | 237 | types | 1573 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 40, "word": "cook"}, {"count": 23, "word": "de"}, {"count": 20, "word": "dat"}, {"count": 19, "word": "now"}, {"count": 19, "word": "stubb"}, {"count": 18, "word": "go"}, {"count": 18, "word": "one"}, {"count": 18, "word": "whale"}, {"count": 15, "word": "old"}, {"count": 14, "word": "said"}, {"count": 11, "word": "fleece"}, {"count": 11, "word": "sharks"}, {"count": 10, "word": "hear"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "dam"}, {"count": 9, "word": "say"}, {"count": 9, "word": "steak"}, {"count": 8, "word": "dead"}, {"count": 8, "word": "get"}, {"count": 8, "word": "though"}] | word-count list | 1573 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 186 | ngram types | 2984 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the old"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 2, "ngram": "you cook"}, {"count": 5, "n": 2, "ngram": "and though"}, {"count": 5, "n": 2, "ngram": "said stubb"}, {"count": 4, "n": 2, "ngram": "cook and"}, {"count": 4, "n": 2, "ngram": "cook you"}, {"count": 4, "n": 2, "ngram": "dat dam"}, {"count": 4, "n": 2, "ngram": "dat whale"}, {"count": 4, "n": 2, "ngram": "his tongs"}] | ngram-count list | 2984 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1004 | ratio | 1573 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 69.2655 | score | 2984 |  |
| `readability.flesch_kincaid_grade` | 9.0894 | grade | 2984 |  |
| `readability.coleman_liau_index` | 7.8725 | grade | 2984 |  |
| `readability.automated_readability_index` | 9.6567 | grade | 2984 |  |
| `readability.smog_index` | 10.4878 | grade | 135 |  |
| `syntax.clause_marker_rate` | 9.5509 | markers/100 tokens | 2984 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1555 | markers/100 tokens | 2984 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0863 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5827 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.223 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1583 | ratio | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3237 | commas/sentence | 139 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4075 | tokens/100 tokens | 2984 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 65

Section ID: `s100`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 38 | sentences | 38 |  |
| `sentence.length.mean` | 26.0263 | tokens/sentence | 38 |  |
| `sentence.length.median` | 21 | tokens/sentence | 38 |  |
| `sentence.length.stdev` | 18.4697 | tokens | 38 |  |
| `sentence.length.percentiles` | {"p10": 8.7, "p25": 14.25, "p75": 33.75, "p90": 45.6} | tokens | 38 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 6, "16-20": 5, "21-25": 4, "26-30": 6, "31-40": 3, "41+": 7, "6-10": 6} | sentences | 38 |  |
| `sentence.length.cv` | 0.7097 | ratio | 38 |  |
| `paragraph.count` | 8 | paragraphs | 8 |  |
| `paragraph.sentence_count.mean` | 4.75 | sentences/paragraph | 8 |  |
| `paragraph.word_count.mean` | 123.625 | tokens/paragraph | 8 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.0049 | ratio | 8 |  |
| `lexical.token_count` | 989 | tokens | 989 |  |
| `lexical.type_count` | 447 | types | 447 |  |
| `lexical.type_token_ratio` | 0.452 | ratio | 989 |  |
| `lexical.mattr` | 0.8262 | ratio | 989 |  |
| `lexical.mtld` | 110.802 | tokens/factor | 989 |  |
| `lexical.hapax_ratio` | 0.3124 | ratio | 989 |  |
| `repetition.repeated_content_word_types` | 70 | types | 476 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "whale"}, {"count": 6, "word": "dish"}, {"count": 5, "word": "one"}, {"count": 4, "word": "among"}, {"count": 4, "word": "eating"}, {"count": 4, "word": "head"}, {"count": 4, "word": "like"}, {"count": 4, "word": "long"}, {"count": 4, "word": "old"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "balls"}, {"count": 3, "word": "brains"}, {"count": 3, "word": "civilized"}, {"count": 3, "word": "eat"}, {"count": 3, "word": "fat"}, {"count": 3, "word": "fine"}, {"count": 3, "word": "great"}, {"count": 3, "word": "indeed"}, {"count": 3, "word": "light"}, {"count": 3, "word": "look"}] | word-count list | 476 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 989 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the whale"}, {"count": 3, "n": 2, "ngram": "own light"}, {"count": 2, "n": 3, "ngram": "and enlightened gourmand"}, {"count": 2, "n": 3, "ngram": "be more tolerable"}, {"count": 2, "n": 3, "ngram": "civilized and enlightened"}, {"count": 2, "n": 3, "ngram": "it will be"}, {"count": 2, "n": 3, "ngram": "its own light"}, {"count": 2, "n": 3, "ngram": "more tolerable for"}, {"count": 2, "n": 3, "ngram": "of the sea"}, {"count": 2, "n": 3, "ngram": "the whale as"}] | ngram-count list | 989 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0525 | ratio | 476 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.0651 | score | 989 |  |
| `readability.flesch_kincaid_grade` | 11.8008 | grade | 989 |  |
| `readability.coleman_liau_index` | 8.8065 | grade | 989 |  |
| `readability.automated_readability_index` | 12.5322 | grade | 989 |  |
| `readability.smog_index` | 13.1567 | grade | 37 |  |
| `syntax.clause_marker_rate` | 10.9201 | markers/100 tokens | 989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.3589 | markers/100 tokens | 989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2368 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5789 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1579 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0263 | ratio | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8684 | commas/sentence | 38 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6178 | tokens/100 tokens | 989 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 66

Section ID: `s101`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 34.8889 | tokens/sentence | 18 |  |
| `sentence.length.median` | 34.5 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 20.0469 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 10.3, "p25": 20.25, "p75": 49.0, "p90": 53.0} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 1, "16-20": 2, "21-25": 1, "26-30": 1, "31-40": 4, "41+": 7, "6-10": 0} | sentences | 18 |  |
| `sentence.length.cv` | 0.5746 | ratio | 18 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 3 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 104.6667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1667 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.0353 | ratio | 6 |  |
| `lexical.token_count` | 628 | tokens | 628 |  |
| `lexical.type_count` | 343 | types | 343 |  |
| `lexical.type_token_ratio` | 0.5462 | ratio | 628 |  |
| `lexical.mattr` | 0.8477 | ratio | 628 |  |
| `lexical.mtld` | 137.3757 | tokens/factor | 628 |  |
| `lexical.hapax_ratio` | 0.4156 | ratio | 628 |  |
| `repetition.repeated_content_word_types` | 32 | types | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "sharks"}, {"count": 5, "word": "one"}, {"count": 4, "word": "god"}, {"count": 4, "word": "long"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "hand"}, {"count": 3, "word": "kept"}, {"count": 3, "word": "made"}, {"count": 3, "word": "round"}, {"count": 3, "word": "shark"}, {"count": 3, "word": "two"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "always"}, {"count": 2, "word": "brought"}, {"count": 2, "word": "business"}, {"count": 2, "word": "considerably"}, {"count": 2, "word": "cutting"}, {"count": 2, "word": "general"}, {"count": 2, "word": "hosts"}, {"count": 2, "word": "like"}] | word-count list | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2 | ngram types | 628 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "on deck"}, {"count": 2, "n": 2, "ngram": "the sharks"}] | ngram-count list | 628 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0283 | ratio | 318 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.6351 | score | 628 |  |
| `readability.flesch_kincaid_grade` | 17.3423 | grade | 628 |  |
| `readability.coleman_liau_index` | 10.2897 | grade | 628 |  |
| `readability.automated_readability_index` | 19.6975 | grade | 628 |  |
| `readability.smog_index` | 15.6614 | grade | 16 | SMOG is unreliable with fewer than 30 sentences (found 16) |
| `syntax.clause_marker_rate` | 9.8726 | markers/100 tokens | 628 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9809 | markers/100 tokens | 628 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7778 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2222 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2293 | tokens/100 tokens | 628 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 67

Section ID: `s102`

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
| `readability.flesch_reading_ease` | 40.3936 | score | 730 |  |
| `readability.flesch_kincaid_grade` | 17.7004 | grade | 730 |  |
| `readability.coleman_liau_index` | 10.4618 | grade | 730 |  |
| `readability.automated_readability_index` | 20.4686 | grade | 730 |  |
| `readability.smog_index` | 14.314 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 8.3562 | markers/100 tokens | 730 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8767 | markers/100 tokens | 730 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4211 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7895 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0526 | ratio | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.1579 | commas/sentence | 19 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0548 | tokens/100 tokens | 730 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 68

Section ID: `s103`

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
| `readability.flesch_reading_ease` | 55.3134 | score | 1196 |  |
| `readability.flesch_kincaid_grade` | 12.0033 | grade | 1196 |  |
| `readability.coleman_liau_index` | 9.438 | grade | 1196 |  |
| `readability.automated_readability_index` | 12.6981 | grade | 1196 |  |
| `readability.smog_index` | 13.4107 | grade | 46 |  |
| `syntax.clause_marker_rate` | 10.2007 | markers/100 tokens | 1196 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5184 | markers/100 tokens | 1196 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1702 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.617 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0426 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1064 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4043 | commas/sentence | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8361 | tokens/100 tokens | 1196 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 69

Section ID: `s104`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 22 | sentences | 22 |  |
| `sentence.length.mean` | 19.6818 | tokens/sentence | 22 |  |
| `sentence.length.median` | 14 | tokens/sentence | 22 |  |
| `sentence.length.stdev` | 17.887 | tokens | 22 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 5.75, "p75": 30.0, "p90": 33.9} | tokens | 22 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 4, "16-20": 1, "21-25": 1, "26-30": 2, "31-40": 3, "41+": 2, "6-10": 3} | sentences | 22 |  |
| `sentence.length.cv` | 0.9088 | ratio | 22 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 3.1429 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 61.8571 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 433 | tokens | 433 |  |
| `lexical.type_count` | 255 | types | 255 |  |
| `lexical.type_token_ratio` | 0.5889 | ratio | 433 |  |
| `lexical.mattr` | 0.8047 | ratio | 433 |  |
| `lexical.mtld` | 110.4128 | tokens/factor | 433 |  |
| `lexical.hapax_ratio` | 0.4527 | ratio | 433 |  |
| `repetition.repeated_content_word_types` | 25 | types | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "floats"}, {"count": 4, "word": "whale"}, {"count": 4, "word": "white"}, {"count": 3, "word": "body"}, {"count": 3, "word": "fowls"}, {"count": 3, "word": "funeral"}, {"count": 2, "word": "air"}, {"count": 2, "word": "death"}, {"count": 2, "word": "earth"}, {"count": 2, "word": "ghost"}, {"count": 2, "word": "ghosts"}, {"count": 2, "word": "great"}, {"count": 2, "word": "hours"}, {"count": 2, "word": "life"}, {"count": 2, "word": "like"}, {"count": 2, "word": "lost"}, {"count": 2, "word": "mass"}, {"count": 2, "word": "now"}, {"count": 2, "word": "roods"}, {"count": 2, "word": "sharks"}] | word-count list | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 433 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 2, "ngram": "roods of"}, {"count": 2, "n": 2, "ngram": "sharks and"}, {"count": 2, "n": 2, "ngram": "the air"}, {"count": 2, "n": 2, "ngram": "the vast"}, {"count": 2, "n": 2, "ngram": "the whale"}, {"count": 2, "n": 2, "ngram": "the white"}, {"count": 2, "n": 2, "ngram": "upon the"}] | ngram-count list | 433 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0217 | ratio | 230 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.6212 | score | 433 |  |
| `readability.flesch_kincaid_grade` | 9.6473 | grade | 433 |  |
| `readability.coleman_liau_index` | 9.8016 | grade | 433 |  |
| `readability.automated_readability_index` | 10.5368 | grade | 433 |  |
| `readability.smog_index` | 11.4917 | grade | 21 | SMOG is unreliable with fewer than 30 sentences (found 21) |
| `syntax.clause_marker_rate` | 9.0069 | markers/100 tokens | 433 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2333 | markers/100 tokens | 433 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0455 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7727 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0455 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3182 | ratio | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3636 | commas/sentence | 22 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1547 | tokens/100 tokens | 433 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 70

Section ID: `s105`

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
| `dialogue.character_ratio` | 0.3455 | ratio | 12 |  |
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
| `readability.flesch_reading_ease` | 55.7042 | score | 870 |  |
| `readability.flesch_kincaid_grade` | 12.0392 | grade | 870 |  |
| `readability.coleman_liau_index` | 10.0441 | grade | 870 |  |
| `readability.automated_readability_index` | 13.3529 | grade | 870 |  |
| `readability.smog_index` | 12.5108 | grade | 33 |  |
| `syntax.clause_marker_rate` | 10.5747 | markers/100 tokens | 870 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0575 | markers/100 tokens | 870 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2059 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7647 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0882 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1471 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0294 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4943 | tokens/100 tokens | 870 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 71

Section ID: `s106`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 91 | sentences | 91 |  |
| `sentence.length.mean` | 24.7582 | tokens/sentence | 91 |  |
| `sentence.length.median` | 24 | tokens/sentence | 91 |  |
| `sentence.length.stdev` | 16.5266 | tokens | 91 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.5, "p75": 32.0, "p90": 46.0} | tokens | 91 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 9, "16-20": 3, "21-25": 16, "26-30": 12, "31-40": 15, "41+": 13, "6-10": 13} | sentences | 91 |  |
| `sentence.length.cv` | 0.6675 | ratio | 91 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 3.0333 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 75.1 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.0837 | ratio | 30 |  |
| `lexical.token_count` | 2253 | tokens | 2253 |  |
| `lexical.type_count` | 870 | types | 870 |  |
| `lexical.type_token_ratio` | 0.3862 | ratio | 2253 |  |
| `lexical.mattr` | 0.8241 | ratio | 2253 |  |
| `lexical.mtld` | 108.8383 | tokens/factor | 2253 |  |
| `lexical.hapax_ratio` | 0.2681 | ratio | 2253 |  |
| `repetition.repeated_content_word_types` | 184 | types | 1155 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "gabriel"}, {"count": 15, "word": "captain"}, {"count": 14, "word": "ship"}, {"count": 13, "word": "boat"}, {"count": 11, "word": "man"}, {"count": 9, "word": "ahab"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "hand"}, {"count": 8, "word": "mayhew"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "one"}, {"count": 7, "word": "pequod"}, {"count": 6, "word": "jeroboam"}, {"count": 6, "word": "macey"}, {"count": 6, "word": "sea"}, {"count": 6, "word": "soon"}, {"count": 6, "word": "think"}, {"count": 6, "word": "way"}, {"count": 5, "word": "archangel"}] | word-count list | 1155 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 106 | ngram types | 2253 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the ship"}, {"count": 8, "n": 2, "ngram": "the boat"}, {"count": 7, "n": 2, "ngram": "the pequod"}, {"count": 6, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 2, "ngram": "the captain"}, {"count": 5, "n": 2, "ngram": "the jeroboam"}, {"count": 4, "n": 3, "ngram": "the white whale"}, {"count": 4, "n": 2, "ngram": "captain mayhew"}, {"count": 4, "n": 2, "ngram": "the archangel"}, {"count": 4, "n": 2, "ngram": "the jeroboam's"}] | ngram-count list | 2253 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0407 | ratio | 1155 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.382 | score | 2253 |  |
| `readability.flesch_kincaid_grade` | 12.242 | grade | 2253 |  |
| `readability.coleman_liau_index` | 10.228 | grade | 2253 |  |
| `readability.automated_readability_index` | 13.0129 | grade | 2253 |  |
| `readability.smog_index` | 13.3878 | grade | 89 |  |
| `syntax.clause_marker_rate` | 8.7883 | markers/100 tokens | 2253 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8171 | markers/100 tokens | 2253 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2637 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6154 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.033 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1429 | ratio | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3626 | commas/sentence | 91 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2428 | tokens/100 tokens | 2253 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 72

Section ID: `s107`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 71 | sentences | 71 |  |
| `sentence.length.mean` | 23.0845 | tokens/sentence | 71 |  |
| `sentence.length.median` | 22 | tokens/sentence | 71 |  |
| `sentence.length.stdev` | 12.6522 | tokens | 71 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 12.5, "p75": 30.0, "p90": 39.0} | tokens | 71 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 12, "16-20": 9, "21-25": 12, "26-30": 10, "31-40": 11, "41+": 6, "6-10": 8} | sentences | 71 |  |
| `sentence.length.cv` | 0.5481 | ratio | 71 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 3.381 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 78.0476 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4286 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.1893 | ratio | 21 |  |
| `lexical.token_count` | 1639 | tokens | 1639 |  |
| `lexical.type_count` | 659 | types | 659 |  |
| `lexical.type_token_ratio` | 0.4021 | ratio | 1639 |  |
| `lexical.mattr` | 0.8221 | ratio | 1639 |  |
| `lexical.mtld` | 105.5387 | tokens/factor | 1639 |  |
| `lexical.hapax_ratio` | 0.2825 | ratio | 1639 |  |
| `repetition.repeated_content_word_types` | 113 | types | 797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "ginger"}, {"count": 13, "word": "queequeg"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "one"}, {"count": 9, "word": "poor"}, {"count": 8, "word": "now"}, {"count": 7, "word": "monkey-rope"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "hands"}, {"count": 6, "word": "harpooneer"}, {"count": 6, "word": "sharks"}, {"count": 5, "word": "sort"}, {"count": 5, "word": "starbuck"}, {"count": 5, "word": "steward"}, {"count": 5, "word": "will"}, {"count": 4, "word": "back"}, {"count": 4, "word": "get"}, {"count": 4, "word": "life"}, {"count": 4, "word": "may"}, {"count": 4, "word": "spades"}] | word-count list | 797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 75 | ngram types | 1639 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "poor queequeg"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "the monkey-rope"}, {"count": 3, "n": 3, "ngram": "the whale and"}, {"count": 3, "n": 2, "ngram": "a whale"}, {"count": 3, "n": 2, "ngram": "hands him"}, {"count": 3, "n": 2, "ngram": "is ginger"}, {"count": 3, "n": 2, "ngram": "the steward"}, {"count": 3, "n": 2, "ngram": "upon the"}] | ngram-count list | 1639 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0602 | ratio | 797 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.232 | score | 1639 |  |
| `readability.flesch_kincaid_grade` | 11.125 | grade | 1639 |  |
| `readability.coleman_liau_index` | 9.2292 | grade | 1639 |  |
| `readability.automated_readability_index` | 11.6541 | grade | 1639 |  |
| `readability.smog_index` | 12.6279 | grade | 68 |  |
| `syntax.clause_marker_rate` | 10.3722 | markers/100 tokens | 1639 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4539 | markers/100 tokens | 1639 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1831 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6338 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1972 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0704 | ratio | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9296 | commas/sentence | 71 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5253 | tokens/100 tokens | 1639 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 73

Section ID: `s108`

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
| `dialogue.character_ratio` | 0.4704 | ratio | 43 |  |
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
| `readability.flesch_reading_ease` | 74.1392 | score | 2170 |  |
| `readability.flesch_kincaid_grade` | 8.3637 | grade | 2170 |  |
| `readability.coleman_liau_index` | 7.0064 | grade | 2170 |  |
| `readability.automated_readability_index` | 8.8797 | grade | 2170 |  |
| `readability.smog_index` | 9.6502 | grade | 99 |  |
| `syntax.clause_marker_rate` | 11.0138 | markers/100 tokens | 2170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7926 | markers/100 tokens | 2170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.08 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.54 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.33 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.07 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.92 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8295 | tokens/100 tokens | 2170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 74

Section ID: `s109`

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
| `lexical.mattr` | 0.8252 | ratio | 1635 |  |
| `lexical.mtld` | 101.9944 | tokens/factor | 1635 |  |
| `lexical.hapax_ratio` | 0.2557 | ratio | 1635 |  |
| `repetition.repeated_content_word_types` | 112 | types | 774 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "two"}, {"count": 12, "word": "whale"}, {"count": 11, "word": "one"}, {"count": 10, "word": "whale's"}, {"count": 9, "word": "eyes"}, {"count": 9, "word": "side"}, {"count": 8, "word": "head"}, {"count": 8, "word": "jaw"}, {"count": 8, "word": "now"}, {"count": 7, "word": "must"}, {"count": 7, "word": "see"}, {"count": 6, "word": "eye"}, {"count": 6, "word": "sperm"}, {"count": 5, "word": "distinct"}, {"count": 5, "word": "ears"}, {"count": 5, "word": "heads"}, {"count": 5, "word": "like"}, {"count": 5, "word": "may"}, {"count": 5, "word": "teeth"}, {"count": 5, "word": "us"}] | word-count list | 774 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 70 | ngram types | 1635 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 4, "n": 3, "ngram": "of the whale's"}, {"count": 4, "n": 3, "ngram": "the sperm whale's"}, {"count": 4, "n": 3, "ngram": "the whale's eyes"}, {"count": 4, "n": 2, "ngram": "let us"}, {"count": 4, "n": 2, "ngram": "sperm whale's"}, {"count": 4, "n": 2, "ngram": "the whale's"}, {"count": 4, "n": 2, "ngram": "whale's eyes"}, {"count": 3, "n": 3, "ngram": "position of the"}] | ngram-count list | 1635 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0504 | ratio | 774 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.7033 | score | 1635 |  |
| `readability.flesch_kincaid_grade` | 13.0144 | grade | 1635 |  |
| `readability.coleman_liau_index` | 8.9612 | grade | 1635 |  |
| `readability.automated_readability_index` | 14.0655 | grade | 1635 |  |
| `readability.smog_index` | 13.4063 | grade | 55 |  |
| `syntax.clause_marker_rate` | 10.0306 | markers/100 tokens | 1635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6483 | markers/100 tokens | 1635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2143 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5536 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.125 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0357 | ratio | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5536 | commas/sentence | 56 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2018 | tokens/100 tokens | 1635 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 75

Section ID: `s110`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 47 | sentences | 47 |  |
| `sentence.length.mean` | 26.1064 | tokens/sentence | 47 |  |
| `sentence.length.median` | 21 | tokens/sentence | 47 |  |
| `sentence.length.stdev` | 15.8157 | tokens | 47 |  |
| `sentence.length.percentiles` | {"p10": 10.6, "p25": 16.5, "p75": 32.0, "p90": 45.6} | tokens | 47 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 6, "16-20": 12, "21-25": 5, "26-30": 6, "31-40": 6, "41+": 7, "6-10": 5} | sentences | 47 |  |
| `sentence.length.cv` | 0.6058 | ratio | 47 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 3.9167 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 102.25 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0.0364 | ratio | 12 |  |
| `lexical.token_count` | 1227 | tokens | 1227 |  |
| `lexical.type_count` | 513 | types | 513 |  |
| `lexical.type_token_ratio` | 0.4181 | ratio | 1227 |  |
| `lexical.mattr` | 0.8245 | ratio | 1227 |  |
| `lexical.mtld` | 110.5573 | tokens/factor | 1227 |  |
| `lexical.hapax_ratio` | 0.2958 | ratio | 1227 |  |
| `repetition.repeated_content_word_types` | 86 | types | 624 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "whale"}, {"count": 12, "word": "right"}, {"count": 9, "word": "head"}, {"count": 9, "word": "whale's"}, {"count": 8, "word": "sperm"}, {"count": 7, "word": "now"}, {"count": 7, "word": "will"}, {"count": 6, "word": "blinds"}, {"count": 6, "word": "bone"}, {"count": 5, "word": "great"}, {"count": 5, "word": "long"}, {"count": 5, "word": "look"}, {"count": 5, "word": "lower"}, {"count": 5, "word": "mouth"}, {"count": 5, "word": "take"}, {"count": 4, "word": "crown"}, {"count": 4, "word": "lip"}, {"count": 4, "word": "old"}, {"count": 4, "word": "one"}, {"count": 4, "word": "seem"}] | word-count list | 624 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 61 | ngram types | 1227 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the right"}, {"count": 7, "n": 2, "ngram": "right whale"}, {"count": 6, "n": 3, "ngram": "the right whale"}, {"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 3, "ngram": "the right whale's"}, {"count": 5, "n": 2, "ngram": "right whale's"}, {"count": 4, "n": 3, "ngram": "the sperm whale"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "whale's head"}, {"count": 3, "n": 3, "ngram": "right whale's head"}] | ngram-count list | 1227 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0625 | ratio | 624 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.9414 | score | 1226 |  |
| `readability.flesch_kincaid_grade` | 11.667 | grade | 1226 |  |
| `readability.coleman_liau_index` | 8.7438 | grade | 1226 |  |
| `readability.automated_readability_index` | 12.7226 | grade | 1226 |  |
| `readability.smog_index` | 12.458 | grade | 45 |  |
| `syntax.clause_marker_rate` | 7.9055 | markers/100 tokens | 1227 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.075 | markers/100 tokens | 1227 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1489 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6596 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0851 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0426 | ratio | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1489 | commas/sentence | 47 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.141 | tokens/100 tokens | 1227 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 76

Section ID: `s111`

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
| `lexical.type_count` | 405 | types | 405 |  |
| `lexical.type_token_ratio` | 0.4661 | ratio | 869 |  |
| `lexical.mattr` | 0.8129 | ratio | 869 |  |
| `lexical.mtld` | 94.4019 | tokens/factor | 869 |  |
| `lexical.hapax_ratio` | 0.3567 | ratio | 869 |  |
| `repetition.repeated_content_word_types` | 43 | types | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "head"}, {"count": 7, "word": "whale"}, {"count": 6, "word": "front"}, {"count": 6, "word": "now"}, {"count": 6, "word": "sperm"}, {"count": 5, "word": "observe"}, {"count": 5, "word": "one"}, {"count": 5, "word": "though"}, {"count": 3, "word": "considering"}, {"count": 3, "word": "lower"}, {"count": 3, "word": "thing"}, {"count": 3, "word": "will"}, {"count": 2, "word": "battering-ram"}, {"count": 2, "word": "boneless"}, {"count": 2, "word": "contraction"}, {"count": 2, "word": "dead"}, {"count": 2, "word": "distension"}, {"count": 2, "word": "entirely"}, {"count": 2, "word": "envelope"}, {"count": 2, "word": "forehead"}] | word-count list | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 44 | ngram types | 869 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 3, "ngram": "you observe that"}, {"count": 5, "n": 2, "ngram": "his head"}, {"count": 5, "n": 2, "ngram": "observe that"}, {"count": 5, "n": 2, "ngram": "you observe"}, {"count": 4, "n": 3, "ngram": "of his head"}, {"count": 4, "n": 3, "ngram": "the sperm whale"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "the front"}, {"count": 4, "n": 2, "ngram": "the head"}] | ngram-count list | 869 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0504 | ratio | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.2962 | score | 869 |  |
| `readability.flesch_kincaid_grade` | 14.791 | grade | 869 |  |
| `readability.coleman_liau_index` | 10.6569 | grade | 869 |  |
| `readability.automated_readability_index` | 16.0444 | grade | 869 |  |
| `readability.smog_index` | 15.2957 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 10.702 | markers/100 tokens | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.6387 | markers/100 tokens | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1724 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8621 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1034 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2069 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3015 | tokens/100 tokens | 869 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 77

Section ID: `s112`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 21 | sentences | 21 |  |
| `sentence.length.mean` | 30.381 | tokens/sentence | 21 |  |
| `sentence.length.median` | 31 | tokens/sentence | 21 |  |
| `sentence.length.stdev` | 19.2044 | tokens | 21 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 14.0, "p75": 43.0, "p90": 48.0} | tokens | 21 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 1, "16-20": 2, "21-25": 0, "26-30": 2, "31-40": 5, "41+": 6, "6-10": 4} | sentences | 21 |  |
| `sentence.length.cv` | 0.6321 | ratio | 21 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 70.8889 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 638 | tokens | 638 |  |
| `lexical.type_count` | 332 | types | 332 |  |
| `lexical.type_token_ratio` | 0.5204 | ratio | 638 |  |
| `lexical.mattr` | 0.8144 | ratio | 638 |  |
| `lexical.mtld` | 103.6582 | tokens/factor | 638 |  |
| `lexical.hapax_ratio` | 0.395 | ratio | 638 |  |
| `repetition.repeated_content_word_types` | 41 | types | 353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "tun"}, {"count": 6, "word": "heidelburgh"}, {"count": 6, "word": "sperm"}, {"count": 6, "word": "whale"}, {"count": 5, "word": "whale's"}, {"count": 4, "word": "case"}, {"count": 4, "word": "forming"}, {"count": 4, "word": "great"}, {"count": 4, "word": "head"}, {"count": 4, "word": "one"}, {"count": 3, "word": "end"}, {"count": 3, "word": "forehead"}, {"count": 3, "word": "know"}, {"count": 3, "word": "length"}, {"count": 3, "word": "part"}, {"count": 3, "word": "quoin"}, {"count": 3, "word": "side"}, {"count": 3, "word": "upper"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "creature"}] | word-count list | 353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "heidelburgh tun"}, {"count": 5, "n": 2, "ngram": "the sperm"}, {"count": 3, "n": 3, "ngram": "great heidelburgh tun"}, {"count": 3, "n": 3, "ngram": "of the sperm"}, {"count": 3, "n": 3, "ngram": "the sperm whale's"}, {"count": 3, "n": 3, "ngram": "tun of the"}, {"count": 3, "n": 2, "ngram": "forming the"}, {"count": 3, "n": 2, "ngram": "great heidelburgh"}, {"count": 3, "n": 2, "ngram": "sperm whale's"}, {"count": 3, "n": 2, "ngram": "the head"}] | ngram-count list | 638 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.051 | ratio | 353 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.9571 | score | 638 |  |
| `readability.flesch_kincaid_grade` | 16.1675 | grade | 638 |  |
| `readability.coleman_liau_index` | 11.4651 | grade | 638 |  |
| `readability.automated_readability_index` | 17.9055 | grade | 638 |  |
| `readability.smog_index` | 16.1033 | grade | 19 | SMOG is unreliable with fewer than 30 sentences (found 19) |
| `syntax.clause_marker_rate` | 8.3072 | markers/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7022 | markers/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4286 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7143 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5714 | commas/sentence | 21 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.3511 | tokens/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 78

Section ID: `s113`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 51 | sentences | 51 |  |
| `sentence.length.mean` | 32.3137 | tokens/sentence | 51 |  |
| `sentence.length.median` | 30 | tokens/sentence | 51 |  |
| `sentence.length.stdev` | 22.2451 | tokens | 51 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 15.0, "p75": 44.5, "p90": 62.0} | tokens | 51 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 8, "16-20": 2, "21-25": 6, "26-30": 3, "31-40": 9, "41+": 16, "6-10": 4} | sentences | 51 |  |
| `sentence.length.cv` | 0.6884 | ratio | 51 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 3.1875 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 103 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.375 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0327 | ratio | 16 |  |
| `lexical.token_count` | 1648 | tokens | 1648 |  |
| `lexical.type_count` | 674 | types | 674 |  |
| `lexical.type_token_ratio` | 0.409 | ratio | 1648 |  |
| `lexical.mattr` | 0.825 | ratio | 1648 |  |
| `lexical.mtld` | 110.5948 | tokens/factor | 1648 |  |
| `lexical.hapax_ratio` | 0.2919 | ratio | 1648 |  |
| `repetition.repeated_content_word_types` | 117 | types | 834 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "head"}, {"count": 11, "word": "now"}, {"count": 11, "word": "one"}, {"count": 10, "word": "bucket"}, {"count": 10, "word": "tashtego"}, {"count": 7, "word": "like"}, {"count": 6, "word": "daggoo"}, {"count": 6, "word": "great"}, {"count": 6, "word": "indian"}, {"count": 6, "word": "queequeg"}, {"count": 6, "word": "well"}, {"count": 5, "word": "cried"}, {"count": 5, "word": "end"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "long"}, {"count": 5, "word": "moment"}, {"count": 5, "word": "poor"}, {"count": 5, "word": "tun"}, {"count": 5, "word": "whip"}, {"count": 4, "word": "far"}] | word-count list | 834 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 69 | ngram types | 1648 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the head"}, {"count": 6, "n": 2, "ngram": "the bucket"}, {"count": 5, "n": 3, "ngram": "of the head"}, {"count": 4, "n": 2, "ngram": "the indian"}, {"count": 4, "n": 2, "ngram": "the sea"}, {"count": 4, "n": 2, "ngram": "the whip"}, {"count": 3, "n": 3, "ngram": "into the tun"}, {"count": 3, "n": 2, "ngram": "cried daggoo"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "tashtego was"}] | ngram-count list | 1648 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0408 | ratio | 834 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.4088 | score | 1648 |  |
| `readability.flesch_kincaid_grade` | 14.277 | grade | 1648 |  |
| `readability.coleman_liau_index` | 9.505 | grade | 1648 |  |
| `readability.automated_readability_index` | 16.0392 | grade | 1648 |  |
| `readability.smog_index` | 13.4753 | grade | 50 |  |
| `syntax.clause_marker_rate` | 8.8592 | markers/100 tokens | 1648 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9442 | markers/100 tokens | 1648 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2549 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8039 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.098 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1961 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8824 | commas/sentence | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7597 | tokens/100 tokens | 1648 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 79

Section ID: `s114`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 44 | sentences | 44 |  |
| `sentence.length.mean` | 21.1818 | tokens/sentence | 44 |  |
| `sentence.length.median` | 20 | tokens/sentence | 44 |  |
| `sentence.length.stdev` | 14.7406 | tokens | 44 |  |
| `sentence.length.percentiles` | {"p10": 5.3, "p25": 9.0, "p75": 32.25, "p90": 44.2} | tokens | 44 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 6, "16-20": 5, "21-25": 5, "26-30": 2, "31-40": 7, "41+": 5, "6-10": 9} | sentences | 44 |  |
| `sentence.length.cv` | 0.6959 | ratio | 44 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 6.2857 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 133.1429 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.0059 | ratio | 7 |  |
| `lexical.token_count` | 932 | tokens | 932 |  |
| `lexical.type_count` | 442 | types | 442 |  |
| `lexical.type_token_ratio` | 0.4742 | ratio | 932 |  |
| `lexical.mattr` | 0.815 | ratio | 932 |  |
| `lexical.mtld` | 89.2759 | tokens/factor | 932 |  |
| `lexical.hapax_ratio` | 0.353 | ratio | 932 |  |
| `repetition.repeated_content_word_types` | 56 | types | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "whale"}, {"count": 9, "word": "brow"}, {"count": 9, "word": "sperm"}, {"count": 7, "word": "nose"}, {"count": 5, "word": "face"}, {"count": 5, "word": "great"}, {"count": 4, "word": "read"}, {"count": 4, "word": "seem"}, {"count": 3, "word": "every"}, {"count": 3, "word": "genius"}, {"count": 3, "word": "head"}, {"count": 3, "word": "high"}, {"count": 3, "word": "human"}, {"count": 3, "word": "like"}, {"count": 3, "word": "man"}, {"count": 3, "word": "one"}, {"count": 3, "word": "upon"}, {"count": 2, "word": "almost"}, {"count": 2, "word": "beholding"}, {"count": 2, "word": "champollion"}] | word-count list | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 39 | ngram types | 932 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "sperm whale"}, {"count": 6, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 3, "ngram": "the sperm whale"}, {"count": 5, "n": 2, "ngram": "brow is"}, {"count": 3, "n": 3, "ngram": "great sperm whale"}, {"count": 3, "n": 3, "ngram": "the great sperm"}, {"count": 3, "n": 2, "ngram": "great sperm"}, {"count": 3, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "the nose"}, {"count": 3, "n": 2, "ngram": "the whale"}] | ngram-count list | 932 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0665 | ratio | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.4831 | score | 932 |  |
| `readability.flesch_kincaid_grade` | 10.7656 | grade | 932 |  |
| `readability.coleman_liau_index` | 9.8306 | grade | 932 |  |
| `readability.automated_readability_index` | 11.0318 | grade | 932 |  |
| `readability.smog_index` | 13.1761 | grade | 43 |  |
| `syntax.clause_marker_rate` | 10.3004 | markers/100 tokens | 932 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3991 | markers/100 tokens | 932 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1136 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7045 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0909 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0227 | ratio | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7045 | commas/sentence | 44 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5021 | tokens/100 tokens | 932 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 80

Section ID: `s115`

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
| `repetition.top_content_words` | [{"count": 10, "word": "brain"}, {"count": 8, "word": "skull"}, {"count": 7, "word": "sperm"}, {"count": 7, "word": "spinal"}, {"count": 6, "word": "will"}, {"count": 5, "word": "spine"}, {"count": 5, "word": "vertebrae"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "canal"}, {"count": 4, "word": "resemblance"}, {"count": 4, "word": "view"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "cavity"}, {"count": 3, "word": "comparative"}, {"count": 3, "word": "cord"}, {"count": 3, "word": "end"}, {"count": 3, "word": "feet"}, {"count": 3, "word": "high"}, {"count": 3, "word": "hump"}, {"count": 3, "word": "like"}] | word-count list | 438 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 51 | ngram types | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the sperm"}, {"count": 5, "n": 2, "ngram": "the spinal"}, {"count": 4, "n": 3, "ngram": "the sperm whale"}, {"count": 4, "n": 2, "ngram": "sperm whale"}, {"count": 4, "n": 2, "ngram": "the brain"}, {"count": 3, "n": 2, "ngram": "part of"}, {"count": 3, "n": 2, "ngram": "spinal cord"}, {"count": 3, "n": 2, "ngram": "the skull"}, {"count": 3, "n": 2, "ngram": "view of"}, {"count": 3, "n": 2, "ngram": "will be"}] | ngram-count list | 902 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0753 | ratio | 438 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.4335 | score | 902 |  |
| `readability.flesch_kincaid_grade` | 12.0693 | grade | 902 |  |
| `readability.coleman_liau_index` | 9.9221 | grade | 902 |  |
| `readability.automated_readability_index` | 12.9797 | grade | 902 |  |
| `readability.smog_index` | 13.3484 | grade | 35 |  |
| `syntax.clause_marker_rate` | 8.3149 | markers/100 tokens | 902 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.102 | markers/100 tokens | 902 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1389 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5833 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0278 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7222 | commas/sentence | 36 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4412 | tokens/100 tokens | 902 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 81

Section ID: `s116`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 173 | sentences | 173 |  |
| `sentence.length.mean` | 25 | tokens/sentence | 173 |  |
| `sentence.length.median` | 21 | tokens/sentence | 173 |  |
| `sentence.length.stdev` | 19.5962 | tokens | 173 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 37.0, "p90": 51.8} | tokens | 173 |  |
| `sentence.length.histogram` | {"0-5": 22, "11-15": 17, "16-20": 16, "21-25": 16, "26-30": 17, "31-40": 17, "41+": 38, "6-10": 30} | sentences | 173 |  |
| `sentence.length.cv` | 0.7838 | ratio | 173 |  |
| `paragraph.count` | 49 | paragraphs | 49 |  |
| `paragraph.sentence_count.mean` | 3.5306 | sentences/paragraph | 49 |  |
| `paragraph.word_count.mean` | 88.2653 | tokens/paragraph | 49 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3673 | ratio | 49 |  |
| `dialogue.character_ratio` | 0.1348 | ratio | 49 |  |
| `lexical.token_count` | 4325 | tokens | 4325 |  |
| `lexical.type_count` | 1441 | types | 1441 |  |
| `lexical.type_token_ratio` | 0.3332 | ratio | 4325 |  |
| `lexical.mattr` | 0.8286 | ratio | 4325 |  |
| `lexical.mtld` | 123.8056 | tokens/factor | 4325 |  |
| `lexical.hapax_ratio` | 0.2291 | ratio | 4325 |  |
| `repetition.repeated_content_word_types` | 352 | types | 2189 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 29, "word": "whale"}, {"count": 21, "word": "now"}, {"count": 18, "word": "boats"}, {"count": 18, "word": "three"}, {"count": 16, "word": "cried"}, {"count": 15, "word": "one"}, {"count": 12, "word": "ye"}, {"count": 10, "word": "derick"}, {"count": 10, "word": "like"}, {"count": 10, "word": "oh"}, {"count": 10, "word": "starbuck"}, {"count": 9, "word": "great"}, {"count": 9, "word": "last"}, {"count": 9, "word": "men"}, {"count": 9, "word": "must"}, {"count": 9, "word": "ship"}, {"count": 9, "word": "upon"}, {"count": 9, "word": "water"}, {"count": 8, "word": "long"}, {"count": 8, "word": "old"}] | word-count list | 2189 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 214 | ngram types | 4325 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the three"}, {"count": 10, "n": 2, "ngram": "the whale"}, {"count": 7, "n": 2, "ngram": "the ship"}, {"count": 6, "n": 2, "ngram": "cried starbuck"}, {"count": 6, "n": 2, "ngram": "the body"}, {"count": 6, "n": 2, "ngram": "the pequod's"}, {"count": 6, "n": 2, "ngram": "the sea"}, {"count": 5, "n": 2, "ngram": "sperm whale"}, {"count": 5, "n": 2, "ngram": "the boats"}, {"count": 5, "n": 2, "ngram": "the bows"}] | ngram-count list | 4325 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0466 | ratio | 2189 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.6597 | score | 4324 |  |
| `readability.flesch_kincaid_grade` | 11.0439 | grade | 4324 |  |
| `readability.coleman_liau_index` | 9.1168 | grade | 4324 |  |
| `readability.automated_readability_index` | 12.0418 | grade | 4324 |  |
| `readability.smog_index` | 11.9492 | grade | 172 |  |
| `syntax.clause_marker_rate` | 8.948 | markers/100 tokens | 4325 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8613 | markers/100 tokens | 4325 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1734 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.474 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1156 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1908 | ratio | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.185 | commas/sentence | 173 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7803 | tokens/100 tokens | 4325 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 82

Section ID: `s117`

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
| `readability.flesch_reading_ease` | 41.2501 | score | 1151 |  |
| `readability.flesch_kincaid_grade` | 17.0371 | grade | 1151 |  |
| `readability.coleman_liau_index` | 9.7123 | grade | 1151 |  |
| `readability.automated_readability_index` | 18.8072 | grade | 1151 |  |
| `readability.smog_index` | 15.514 | grade | 30 |  |
| `syntax.clause_marker_rate` | 10.5995 | markers/100 tokens | 1151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5178 | markers/100 tokens | 1151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4194 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8065 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0968 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0323 | ratio | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2581 | commas/sentence | 31 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3901 | tokens/100 tokens | 1151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 83

Section ID: `s118`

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
| `dialogue.character_ratio` | 0.0157 | ratio | 6 |  |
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
| `readability.flesch_reading_ease` | 46.8744 | score | 775 |  |
| `readability.flesch_kincaid_grade` | 13.5974 | grade | 775 |  |
| `readability.coleman_liau_index` | 10.5655 | grade | 775 |  |
| `readability.automated_readability_index` | 14.3852 | grade | 775 |  |
| `readability.smog_index` | 14.4521 | grade | 28 | SMOG is unreliable with fewer than 30 sentences (found 28) |
| `syntax.clause_marker_rate` | 9.8065 | markers/100 tokens | 775 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6129 | markers/100 tokens | 775 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1379 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5862 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.069 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 29 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5484 | tokens/100 tokens | 775 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 84

Section ID: `s119`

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
| `dialogue.character_ratio` | 0.0887 | ratio | 9 |  |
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
| `readability.flesch_reading_ease` | 55.4164 | score | 804 |  |
| `readability.flesch_kincaid_grade` | 11.5825 | grade | 804 |  |
| `readability.coleman_liau_index` | 10.2349 | grade | 804 |  |
| `readability.automated_readability_index` | 12.5795 | grade | 804 |  |
| `readability.smog_index` | 12.9738 | grade | 33 |  |
| `syntax.clause_marker_rate` | 9.3284 | markers/100 tokens | 804 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1045 | markers/100 tokens | 804 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2647 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7941 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1176 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0882 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2388 | tokens/100 tokens | 804 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 85

Section ID: `s120`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 72 | sentences | 72 |  |
| `sentence.length.mean` | 28.7222 | tokens/sentence | 72 |  |
| `sentence.length.median` | 24 | tokens/sentence | 72 |  |
| `sentence.length.stdev` | 20.6238 | tokens | 72 |  |
| `sentence.length.percentiles` | {"p10": 9.1, "p25": 13.75, "p75": 36.0, "p90": 55.9} | tokens | 72 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 10, "16-20": 11, "21-25": 6, "26-30": 9, "31-40": 10, "41+": 16, "6-10": 6} | sentences | 72 |  |
| `sentence.length.cv` | 0.718 | ratio | 72 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 5.5385 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 159.0769 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0 | ratio | 13 |  |
| `lexical.token_count` | 2068 | tokens | 2068 |  |
| `lexical.type_count` | 718 | types | 718 |  |
| `lexical.type_token_ratio` | 0.3472 | ratio | 2068 |  |
| `lexical.mattr` | 0.8138 | ratio | 2068 |  |
| `lexical.mtld` | 89.0467 | tokens/factor | 2068 |  |
| `lexical.hapax_ratio` | 0.2311 | ratio | 2068 |  |
| `repetition.repeated_content_word_types` | 155 | types | 953 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "whale"}, {"count": 13, "word": "spout"}, {"count": 12, "word": "will"}, {"count": 11, "word": "one"}, {"count": 11, "word": "water"}, {"count": 10, "word": "air"}, {"count": 8, "word": "head"}, {"count": 8, "word": "sperm"}, {"count": 8, "word": "whether"}, {"count": 7, "word": "vapor"}, {"count": 6, "word": "canal"}, {"count": 6, "word": "say"}, {"count": 6, "word": "surface"}, {"count": 5, "word": "breath"}, {"count": 5, "word": "even"}, {"count": 5, "word": "mouth"}, {"count": 5, "word": "sea"}, {"count": 5, "word": "thing"}, {"count": 4, "word": "always"}, {"count": 4, "word": "beneath"}] | word-count list | 953 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 125 | ngram types | 2068 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the whale"}, {"count": 8, "n": 2, "ngram": "the sperm"}, {"count": 7, "n": 2, "ngram": "the spout"}, {"count": 6, "n": 3, "ngram": "the sperm whale"}, {"count": 6, "n": 2, "ngram": "sperm whale"}, {"count": 5, "n": 2, "ngram": "of air"}, {"count": 5, "n": 2, "ngram": "the surface"}, {"count": 4, "n": 2, "ngram": "beneath the"}, {"count": 3, "n": 3, "ngram": "contact with the"}, {"count": 3, "n": 3, "ngram": "of the sperm"}] | ngram-count list | 2068 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0661 | ratio | 953 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.6395 | score | 2067 |  |
| `readability.flesch_kincaid_grade` | 13.0101 | grade | 2067 |  |
| `readability.coleman_liau_index` | 8.9961 | grade | 2067 |  |
| `readability.automated_readability_index` | 13.8029 | grade | 2067 |  |
| `readability.smog_index` | 13.2535 | grade | 71 |  |
| `syntax.clause_marker_rate` | 11.2669 | markers/100 tokens | 2068 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.029 | markers/100 tokens | 2068 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2083 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5278 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0972 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0417 | ratio | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3194 | commas/sentence | 72 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5474 | tokens/100 tokens | 2068 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 86

Section ID: `s121`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 69 | sentences | 69 |  |
| `sentence.length.mean` | 26.7391 | tokens/sentence | 69 |  |
| `sentence.length.median` | 24 | tokens/sentence | 69 |  |
| `sentence.length.stdev` | 16.0169 | tokens | 69 |  |
| `sentence.length.percentiles` | {"p10": 8.8, "p25": 15.0, "p75": 34.0, "p90": 50.4} | tokens | 69 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 8, "16-20": 7, "21-25": 12, "26-30": 12, "31-40": 8, "41+": 12, "6-10": 8} | sentences | 69 |  |
| `sentence.length.cv` | 0.599 | ratio | 69 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 4.3125 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 115.3125 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 16 |  |
| `dialogue.character_ratio` | 0 | ratio | 16 |  |
| `lexical.token_count` | 1845 | tokens | 1845 |  |
| `lexical.type_count` | 739 | types | 739 |  |
| `lexical.type_token_ratio` | 0.4005 | ratio | 1845 |  |
| `lexical.mattr` | 0.8041 | ratio | 1845 |  |
| `lexical.mtld` | 89.0465 | tokens/factor | 1845 |  |
| `lexical.hapax_ratio` | 0.2927 | ratio | 1845 |  |
| `repetition.repeated_content_word_types` | 124 | types | 893 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "tail"}, {"count": 16, "word": "whale"}, {"count": 12, "word": "flukes"}, {"count": 9, "word": "elephant"}, {"count": 7, "word": "much"}, {"count": 7, "word": "one"}, {"count": 7, "word": "trunk"}, {"count": 6, "word": "man"}, {"count": 6, "word": "power"}, {"count": 6, "word": "will"}, {"count": 5, "word": "face"}, {"count": 5, "word": "never"}, {"count": 5, "word": "seems"}, {"count": 5, "word": "side"}, {"count": 4, "word": "air"}, {"count": 4, "word": "body"}, {"count": 4, "word": "middle"}, {"count": 4, "word": "motions"}, {"count": 4, "word": "often"}, {"count": 4, "word": "sperm"}] | word-count list | 893 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1845 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the whale"}, {"count": 7, "n": 2, "ngram": "the tail"}, {"count": 5, "n": 2, "ngram": "the elephant"}, {"count": 4, "n": 2, "ngram": "his tail"}, {"count": 3, "n": 2, "ngram": "his trunk"}, {"count": 3, "n": 2, "ngram": "the air"}, {"count": 3, "n": 2, "ngram": "the middle"}, {"count": 3, "n": 2, "ngram": "the surface"}, {"count": 2, "n": 3, "ngram": "and the elephant"}, {"count": 2, "n": 3, "ngram": "between the whale"}] | ngram-count list | 1845 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0426 | ratio | 893 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.7871 | score | 1845 |  |
| `readability.flesch_kincaid_grade` | 12.7376 | grade | 1845 |  |
| `readability.coleman_liau_index` | 9.5771 | grade | 1845 |  |
| `readability.automated_readability_index` | 13.5273 | grade | 1845 |  |
| `readability.smog_index` | 13.6212 | grade | 67 |  |
| `syntax.clause_marker_rate` | 8.7805 | markers/100 tokens | 1845 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.065 | markers/100 tokens | 1845 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2174 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6377 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0145 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.029 | ratio | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0725 | commas/sentence | 69 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.626 | tokens/100 tokens | 1845 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 87

Section ID: `s122`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 153 | sentences | 153 |  |
| `sentence.length.mean` | 31.8824 | tokens/sentence | 153 |  |
| `sentence.length.median` | 28 | tokens/sentence | 153 |  |
| `sentence.length.stdev` | 21.6731 | tokens | 153 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 16.0, "p75": 44.0, "p90": 63.0} | tokens | 153 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 15, "16-20": 12, "21-25": 18, "26-30": 20, "31-40": 24, "41+": 41, "6-10": 17} | sentences | 153 |  |
| `sentence.length.cv` | 0.6798 | ratio | 153 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 3.9231 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 125.0769 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1026 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.02 | ratio | 39 |  |
| `lexical.token_count` | 4878 | tokens | 4878 |  |
| `lexical.type_count` | 1645 | types | 1645 |  |
| `lexical.type_token_ratio` | 0.3372 | ratio | 4878 |  |
| `lexical.mattr` | 0.8253 | ratio | 4878 |  |
| `lexical.mtld` | 124.7708 | tokens/factor | 4878 |  |
| `lexical.hapax_ratio` | 0.2292 | ratio | 4878 |  |
| `repetition.repeated_content_word_types` | 422 | types | 2539 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 33, "word": "whales"}, {"count": 28, "word": "now"}, {"count": 26, "word": "one"}, {"count": 23, "word": "whale"}, {"count": 20, "word": "like"}, {"count": 19, "word": "seemed"}, {"count": 18, "word": "us"}, {"count": 15, "word": "time"}, {"count": 14, "word": "still"}, {"count": 14, "word": "upon"}, {"count": 12, "word": "straits"}, {"count": 12, "word": "though"}, {"count": 11, "word": "two"}, {"count": 10, "word": "line"}, {"count": 10, "word": "long"}, {"count": 10, "word": "sea"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "almost"}, {"count": 9, "word": "away"}, {"count": 9, "word": "herd"}] | word-count list | 2539 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 250 | ngram types | 4878 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the whales"}, {"count": 8, "n": 2, "ngram": "at last"}, {"count": 8, "n": 2, "ngram": "the sea"}, {"count": 8, "n": 2, "ngram": "the straits"}, {"count": 8, "n": 2, "ngram": "upon the"}, {"count": 7, "n": 2, "ngram": "one of"}, {"count": 7, "n": 2, "ngram": "the herd"}, {"count": 6, "n": 3, "ngram": "straits of sunda"}, {"count": 6, "n": 2, "ngram": "like the"}, {"count": 6, "n": 2, "ngram": "of sunda"}] | ngram-count list | 4878 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0402 | ratio | 2539 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 46.2547 | score | 4878 |  |
| `readability.flesch_kincaid_grade` | 14.9408 | grade | 4878 |  |
| `readability.coleman_liau_index` | 10.7612 | grade | 4878 |  |
| `readability.automated_readability_index` | 16.9394 | grade | 4878 |  |
| `readability.smog_index` | 14.6405 | grade | 149 |  |
| `syntax.clause_marker_rate` | 9.7376 | markers/100 tokens | 4878 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.264 | markers/100 tokens | 4878 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2222 | ratio | 153 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5033 | ratio | 153 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0196 | ratio | 153 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.085 | ratio | 153 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7124 | commas/sentence | 153 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.132 | tokens/100 tokens | 4878 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 88

Section ID: `s123`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 40 | sentences | 40 |  |
| `sentence.length.mean` | 29.675 | tokens/sentence | 40 |  |
| `sentence.length.median` | 27 | tokens/sentence | 40 |  |
| `sentence.length.stdev` | 15.8956 | tokens | 40 |  |
| `sentence.length.percentiles` | {"p10": 13.8, "p25": 18.75, "p75": 38.0, "p90": 44.0} | tokens | 40 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 4, "16-20": 4, "21-25": 4, "26-30": 9, "31-40": 10, "41+": 6, "6-10": 2} | sentences | 40 |  |
| `sentence.length.cv` | 0.5357 | ratio | 40 |  |
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 3.3333 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 98.9167 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0 | ratio | 12 |  |
| `lexical.token_count` | 1187 | tokens | 1187 |  |
| `lexical.type_count` | 559 | types | 559 |  |
| `lexical.type_token_ratio` | 0.4709 | ratio | 1187 |  |
| `lexical.mattr` | 0.8343 | ratio | 1187 |  |
| `lexical.mtld` | 136.8437 | tokens/factor | 1187 |  |
| `lexical.hapax_ratio` | 0.3446 | ratio | 1187 |  |
| `repetition.repeated_content_word_types` | 84 | types | 623 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "harem"}, {"count": 8, "word": "like"}, {"count": 8, "word": "young"}, {"count": 7, "word": "schools"}, {"count": 7, "word": "whales"}, {"count": 6, "word": "lord"}, {"count": 5, "word": "one"}, {"count": 5, "word": "school"}, {"count": 5, "word": "upon"}, {"count": 5, "word": "whale"}, {"count": 4, "word": "among"}, {"count": 4, "word": "full"}, {"count": 4, "word": "ladies"}, {"count": 4, "word": "ottoman"}, {"count": 4, "word": "sometimes"}, {"count": 4, "word": "though"}, {"count": 4, "word": "will"}, {"count": 3, "word": "grown"}, {"count": 3, "word": "leviathan"}, {"count": 3, "word": "love"}] | word-count list | 623 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 41 | ngram types | 1187 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the harem"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 2, "ngram": "one of"}, {"count": 3, "n": 2, "ngram": "the ladies"}, {"count": 2, "n": 3, "ngram": "my lord whale"}, {"count": 2, "n": 3, "ngram": "none but young"}, {"count": 2, "n": 3, "ngram": "of domestic bliss"}, {"count": 2, "n": 3, "ngram": "of the harem"}, {"count": 2, "n": 3, "ngram": "one of these"}, {"count": 2, "n": 3, "ngram": "the harem schools"}] | ngram-count list | 1187 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0417 | ratio | 623 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.5946 | score | 1187 |  |
| `readability.flesch_kincaid_grade` | 15.0188 | grade | 1187 |  |
| `readability.coleman_liau_index` | 11.5476 | grade | 1187 |  |
| `readability.automated_readability_index` | 16.4729 | grade | 1187 |  |
| `readability.smog_index` | 15.8704 | grade | 39 |  |
| `syntax.clause_marker_rate` | 9.8568 | markers/100 tokens | 1187 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4541 | markers/100 tokens | 1187 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.225 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.075 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8 | commas/sentence | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1061 | tokens/100 tokens | 1187 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 89

Section ID: `s124`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 57 | sentences | 57 |  |
| `sentence.length.mean` | 24.5965 | tokens/sentence | 57 |  |
| `sentence.length.median` | 17 | tokens/sentence | 57 |  |
| `sentence.length.stdev` | 21.7053 | tokens | 57 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 10.0, "p75": 28.0, "p90": 52.4} | tokens | 57 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 13, "16-20": 4, "21-25": 5, "26-30": 6, "31-40": 3, "41+": 11, "6-10": 9} | sentences | 57 |  |
| `sentence.length.cv` | 0.8825 | ratio | 57 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 3.1667 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 77.8889 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 18 |  |
| `dialogue.character_ratio` | 0 | ratio | 18 |  |
| `lexical.token_count` | 1402 | tokens | 1402 |  |
| `lexical.type_count` | 557 | types | 557 |  |
| `lexical.type_token_ratio` | 0.3973 | ratio | 1402 |  |
| `lexical.mattr` | 0.7628 | ratio | 1402 |  |
| `lexical.mtld` | 57.5725 | tokens/factor | 1402 |  |
| `lexical.hapax_ratio` | 0.286 | ratio | 1402 |  |
| `repetition.repeated_content_word_types` | 96 | types | 666 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "fast-fish"}, {"count": 14, "word": "loose-fish"}, {"count": 11, "word": "whale"}, {"count": 8, "word": "possession"}, {"count": 7, "word": "fish"}, {"count": 7, "word": "law"}, {"count": 6, "word": "last"}, {"count": 6, "word": "plaintiffs"}, {"count": 5, "word": "boat"}, {"count": 5, "word": "defendants"}, {"count": 5, "word": "line"}, {"count": 4, "word": "case"}, {"count": 4, "word": "erskine"}, {"count": 4, "word": "fast"}, {"count": 4, "word": "harpoons"}, {"count": 4, "word": "laws"}, {"count": 4, "word": "now"}, {"count": 4, "word": "one"}, {"count": 4, "word": "party"}, {"count": 3, "word": "abandoned"}] | word-count list | 666 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 109 | ngram types | 1402 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "a fast-fish"}, {"count": 7, "n": 2, "ngram": "a loose-fish"}, {"count": 6, "n": 3, "ngram": "but a fast-fish"}, {"count": 6, "n": 2, "ngram": "fast-fish what"}, {"count": 6, "n": 2, "ngram": "the plaintiffs"}, {"count": 5, "n": 3, "ngram": "a fast-fish what"}, {"count": 5, "n": 3, "ngram": "of the law"}, {"count": 5, "n": 2, "ngram": "the fish"}, {"count": 5, "n": 2, "ngram": "the law"}, {"count": 5, "n": 2, "ngram": "the whale"}] | ngram-count list | 1402 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0811 | ratio | 666 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.5722 | score | 1396 |  |
| `readability.flesch_kincaid_grade` | 12.3985 | grade | 1396 |  |
| `readability.coleman_liau_index` | 10.3613 | grade | 1396 |  |
| `readability.automated_readability_index` | 12.9412 | grade | 1396 |  |
| `readability.smog_index` | 14.3227 | grade | 56 |  |
| `syntax.clause_marker_rate` | 10.7703 | markers/100 tokens | 1402 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.495 | markers/100 tokens | 1402 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1228 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5088 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3684 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8772 | commas/sentence | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4265 | tokens/100 tokens | 1402 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 90

Section ID: `s125`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 50 | sentences | 50 |  |
| `sentence.length.mean` | 20.96 | tokens/sentence | 50 |  |
| `sentence.length.median` | 16 | tokens/sentence | 50 |  |
| `sentence.length.stdev` | 18.906 | tokens | 50 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 7.25, "p75": 25.0, "p90": 45.3} | tokens | 50 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 6, "16-20": 8, "21-25": 8, "26-30": 0, "31-40": 6, "41+": 6, "6-10": 7} | sentences | 50 |  |
| `sentence.length.cv` | 0.902 | ratio | 50 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.2727 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 47.6364 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5909 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.1434 | ratio | 22 |  |
| `lexical.token_count` | 1048 | tokens | 1048 |  |
| `lexical.type_count` | 461 | types | 461 |  |
| `lexical.type_token_ratio` | 0.4399 | ratio | 1048 |  |
| `lexical.mattr` | 0.7995 | ratio | 1048 |  |
| `lexical.mtld` | 82.9305 | tokens/factor | 1048 |  |
| `lexical.hapax_ratio` | 0.3206 | ratio | 1048 |  |
| `repetition.repeated_content_word_types` | 70 | types | 511 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "whale"}, {"count": 7, "word": "duke"}, {"count": 6, "word": "law"}, {"count": 5, "word": "fish"}, {"count": 5, "word": "head"}, {"count": 5, "word": "lord"}, {"count": 5, "word": "one"}, {"count": 5, "word": "tail"}, {"count": 5, "word": "ye"}, {"count": 4, "word": "gentleman"}, {"count": 4, "word": "king"}, {"count": 4, "word": "mariners"}, {"count": 4, "word": "now"}, {"count": 4, "word": "queen"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "bone"}, {"count": 3, "word": "case"}, {"count": 3, "word": "cinque"}, {"count": 3, "word": "english"}, {"count": 3, "word": "hard"}] | word-count list | 511 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 49 | ngram types | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 2, "ngram": "the duke"}, {"count": 4, "n": 2, "ngram": "the king"}, {"count": 3, "n": 2, "ngram": "lord warden"}, {"count": 3, "n": 2, "ngram": "the cinque"}, {"count": 3, "n": 2, "ngram": "the head"}, {"count": 3, "n": 2, "ngram": "the lord"}, {"count": 3, "n": 2, "ngram": "the queen"}, {"count": 3, "n": 2, "ngram": "the tail"}, {"count": 3, "n": 2, "ngram": "whale was"}] | ngram-count list | 1048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0568 | ratio | 511 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.6831 | score | 1045 |  |
| `readability.flesch_kincaid_grade` | 10.0643 | grade | 1045 |  |
| `readability.coleman_liau_index` | 8.8868 | grade | 1045 |  |
| `readability.automated_readability_index` | 10.3191 | grade | 1045 |  |
| `readability.smog_index` | 12.0481 | grade | 48 |  |
| `syntax.clause_marker_rate` | 9.1603 | markers/100 tokens | 1048 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7214 | markers/100 tokens | 1048 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.26 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.52 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.16 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.04 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.48 | commas/sentence | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0038 | tokens/100 tokens | 1048 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 91

Section ID: `s126`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 107 | sentences | 107 |  |
| `sentence.length.mean` | 23.2897 | tokens/sentence | 107 |  |
| `sentence.length.median` | 20 | tokens/sentence | 107 |  |
| `sentence.length.stdev` | 16.1864 | tokens | 107 |  |
| `sentence.length.percentiles` | {"p10": 5.6, "p25": 12.0, "p75": 32.0, "p90": 43.4} | tokens | 107 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 14, "16-20": 16, "21-25": 12, "26-30": 11, "31-40": 16, "41+": 14, "6-10": 13} | sentences | 107 |  |
| `sentence.length.cv` | 0.695 | ratio | 107 |  |
| `paragraph.count` | 51 | paragraphs | 51 |  |
| `paragraph.sentence_count.mean` | 2.098 | sentences/paragraph | 51 |  |
| `paragraph.word_count.mean` | 48.8627 | tokens/paragraph | 51 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5882 | ratio | 51 |  |
| `dialogue.character_ratio` | 0.3077 | ratio | 51 |  |
| `lexical.token_count` | 2492 | tokens | 2492 |  |
| `lexical.type_count` | 899 | types | 899 |  |
| `lexical.type_token_ratio` | 0.3608 | ratio | 2492 |  |
| `lexical.mattr` | 0.8366 | ratio | 2492 |  |
| `lexical.mtld` | 116.5288 | tokens/factor | 2492 |  |
| `lexical.hapax_ratio` | 0.2408 | ratio | 2492 |  |
| `repetition.repeated_content_word_types` | 205 | types | 1227 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "whale"}, {"count": 23, "word": "stubb"}, {"count": 16, "word": "now"}, {"count": 11, "word": "guernsey-man"}, {"count": 10, "word": "captain"}, {"count": 9, "word": "one"}, {"count": 9, "word": "whales"}, {"count": 8, "word": "oil"}, {"count": 8, "word": "said"}, {"count": 8, "word": "well"}, {"count": 7, "word": "get"}, {"count": 7, "word": "monsieur"}, {"count": 7, "word": "nose"}, {"count": 7, "word": "ship"}, {"count": 7, "word": "tell"}, {"count": 7, "word": "will"}, {"count": 6, "word": "pequod"}, {"count": 6, "word": "yes"}, {"count": 5, "word": "alongside"}, {"count": 5, "word": "blasted"}] | word-count list | 1227 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 134 | ngram types | 2492 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the guernsey-man"}, {"count": 7, "n": 2, "ngram": "the captain"}, {"count": 6, "n": 2, "ngram": "tell him"}, {"count": 6, "n": 2, "ngram": "the pequod"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "his nose"}, {"count": 4, "n": 2, "ngram": "said the"}, {"count": 4, "n": 2, "ngram": "sort of"}, {"count": 4, "n": 2, "ngram": "stubb was"}, {"count": 4, "n": 2, "ngram": "the sea"}] | ngram-count list | 2492 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0513 | ratio | 1227 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.3204 | score | 2492 |  |
| `readability.flesch_kincaid_grade` | 10.3801 | grade | 2492 |  |
| `readability.coleman_liau_index` | 8.8301 | grade | 2492 |  |
| `readability.automated_readability_index` | 11.2695 | grade | 2492 |  |
| `readability.smog_index` | 11.6062 | grade | 104 |  |
| `syntax.clause_marker_rate` | 9.4302 | markers/100 tokens | 2492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9326 | markers/100 tokens | 2492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0654 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5701 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1495 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1028 | ratio | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1402 | commas/sentence | 107 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1637 | tokens/100 tokens | 2492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 92

Section ID: `s127`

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
| `lexical.mattr` | 0.8311 | ratio | 967 |  |
| `lexical.mtld` | 119.7259 | tokens/factor | 967 |  |
| `lexical.hapax_ratio` | 0.3692 | ratio | 967 |  |
| `repetition.repeated_content_word_types` | 58 | types | 484 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "ambergris"}, {"count": 6, "word": "whale"}, {"count": 5, "word": "found"}, {"count": 4, "word": "also"}, {"count": 4, "word": "amber"}, {"count": 4, "word": "now"}, {"count": 4, "word": "oil"}, {"count": 3, "word": "always"}, {"count": 3, "word": "fragrant"}, {"count": 3, "word": "greenland"}, {"count": 3, "word": "hard"}, {"count": 3, "word": "say"}, {"count": 3, "word": "sea"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "though"}, {"count": 3, "word": "two"}, {"count": 3, "word": "used"}, {"count": 3, "word": "whalemen"}, {"count": 3, "word": "whales"}, {"count": 2, "word": "blubber"}] | word-count list | 484 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 18 | ngram types | 967 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "ambergris is"}, {"count": 3, "n": 2, "ngram": "found in"}, {"count": 2, "n": 3, "ngram": "found in the"}, {"count": 2, "n": 3, "ngram": "in that manner"}, {"count": 2, "n": 3, "ngram": "on that subject"}, {"count": 2, "n": 3, "ngram": "that saying of"}, {"count": 2, "n": 2, "ngram": "carry it"}, {"count": 2, "n": 2, "ngram": "might be"}, {"count": 2, "n": 2, "ngram": "say that"}, {"count": 2, "n": 2, "ngram": "saying of"}] | ngram-count list | 967 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0372 | ratio | 484 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.712 | score | 966 |  |
| `readability.flesch_kincaid_grade` | 13.3187 | grade | 966 |  |
| `readability.coleman_liau_index` | 9.7766 | grade | 966 |  |
| `readability.automated_readability_index` | 14.5038 | grade | 966 |  |
| `readability.smog_index` | 13.7935 | grade | 33 |  |
| `syntax.clause_marker_rate` | 11.0651 | markers/100 tokens | 967 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.7911 | markers/100 tokens | 967 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3529 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7059 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1176 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8529 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.241 | tokens/100 tokens | 967 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 93

Section ID: `s128`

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
| `dialogue.character_ratio` | 0.0287 | ratio | 15 |  |
| `lexical.token_count` | 1600 | tokens | 1600 |  |
| `lexical.type_count` | 716 | types | 716 |  |
| `lexical.type_token_ratio` | 0.4475 | ratio | 1600 |  |
| `lexical.mattr` | 0.837 | ratio | 1600 |  |
| `lexical.mtld` | 125.4898 | tokens/factor | 1600 |  |
| `lexical.hapax_ratio` | 0.3331 | ratio | 1600 |  |
| `repetition.repeated_content_word_types` | 113 | types | 845 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "pip"}, {"count": 11, "word": "stubb"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "though"}, {"count": 8, "word": "boat"}, {"count": 6, "word": "like"}, {"count": 6, "word": "poor"}, {"count": 6, "word": "sea"}, {"count": 5, "word": "boats"}, {"count": 5, "word": "line"}, {"count": 5, "word": "little"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "advice"}, {"count": 4, "word": "jump"}, {"count": 4, "word": "last"}, {"count": 4, "word": "negro"}, {"count": 4, "word": "pip's"}, {"count": 4, "word": "ship"}] | word-count list | 845 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 51 | ngram types | 1600 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the whale"}, {"count": 6, "n": 2, "ngram": "the boat"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "little negro"}, {"count": 4, "n": 2, "ngram": "the line"}, {"count": 3, "n": 2, "ngram": "like a"}, {"count": 3, "n": 2, "ngram": "now in"}, {"count": 3, "n": 2, "ngram": "pip was"}, {"count": 3, "n": 2, "ngram": "poor pip"}, {"count": 3, "n": 2, "ngram": "the boats"}] | ngram-count list | 1600 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0462 | ratio | 845 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.4242 | score | 1600 |  |
| `readability.flesch_kincaid_grade` | 12.2188 | grade | 1600 |  |
| `readability.coleman_liau_index` | 9.8879 | grade | 1600 |  |
| `readability.automated_readability_index` | 12.9685 | grade | 1600 |  |
| `readability.smog_index` | 13.2604 | grade | 62 |  |
| `syntax.clause_marker_rate` | 11 | markers/100 tokens | 1600 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6875 | markers/100 tokens | 1600 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1587 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5556 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0476 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.127 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.619 | commas/sentence | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.125 | tokens/100 tokens | 1600 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 94

Section ID: `s129`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 52 | sentences | 52 |  |
| `sentence.length.mean` | 24.3269 | tokens/sentence | 52 |  |
| `sentence.length.median` | 19.5 | tokens/sentence | 52 |  |
| `sentence.length.stdev` | 17.8463 | tokens | 52 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 11.75, "p75": 29.25, "p90": 48.5} | tokens | 52 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 9, "16-20": 6, "21-25": 6, "26-30": 7, "31-40": 5, "41+": 7, "6-10": 9} | sentences | 52 |  |
| `sentence.length.cv` | 0.7336 | ratio | 52 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 3.7143 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 90.3571 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 14 |  |
| `dialogue.character_ratio` | 0 | ratio | 14 |  |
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
| `readability.flesch_reading_ease` | 52.2511 | score | 1265 |  |
| `readability.flesch_kincaid_grade` | 12.1333 | grade | 1265 |  |
| `readability.coleman_liau_index` | 9.9338 | grade | 1265 |  |
| `readability.automated_readability_index` | 12.5412 | grade | 1265 |  |
| `readability.smog_index` | 13.7717 | grade | 51 |  |
| `syntax.clause_marker_rate` | 9.4862 | markers/100 tokens | 1265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5059 | markers/100 tokens | 1265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1346 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6346 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0192 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0962 | ratio | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1346 | commas/sentence | 52 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.4506 | tokens/100 tokens | 1265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 95

Section ID: `s130`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 17 | sentences | 17 |  |
| `sentence.length.mean` | 29.2353 | tokens/sentence | 17 |  |
| `sentence.length.median` | 27 | tokens/sentence | 17 |  |
| `sentence.length.stdev` | 19.462 | tokens | 17 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 14.0, "p75": 46.0, "p90": 54.8} | tokens | 17 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 0, "21-25": 2, "26-30": 1, "31-40": 2, "41+": 6, "6-10": 0} | sentences | 17 |  |
| `sentence.length.cv` | 0.6657 | ratio | 17 |  |
| `paragraph.count` | 5 | paragraphs | 5 |  |
| `paragraph.sentence_count.mean` | 3.4 | sentences/paragraph | 5 |  |
| `paragraph.word_count.mean` | 99.4 | tokens/paragraph | 5 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 5 |  |
| `dialogue.character_ratio` | 0 | ratio | 5 |  |
| `lexical.token_count` | 497 | tokens | 497 |  |
| `lexical.type_count` | 286 | types | 286 |  |
| `lexical.type_token_ratio` | 0.5755 | ratio | 497 |  |
| `lexical.mattr` | 0.7987 | ratio | 497 |  |
| `lexical.mtld` | 98.1335 | tokens/factor | 497 |  |
| `lexical.hapax_ratio` | 0.4829 | ratio | 497 |  |
| `repetition.repeated_content_word_types` | 12 | types | 246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "idol"}, {"count": 4, "word": "mincer"}, {"count": 3, "word": "bible"}, {"count": 3, "word": "leaves"}, {"count": 3, "word": "now"}, {"count": 3, "word": "pelt"}, {"count": 2, "word": "along"}, {"count": 2, "word": "diameter"}, {"count": 2, "word": "lengthwise"}, {"count": 2, "word": "nigh"}, {"count": 2, "word": "office"}, {"count": 2, "word": "two"}] | word-count list | 246 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "bible leaves"}, {"count": 3, "n": 2, "ngram": "the mincer"}, {"count": 2, "n": 2, "ngram": "an idol"}, {"count": 2, "n": 2, "ngram": "the pelt"}] | ngram-count list | 497 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0447 | ratio | 246 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.7089 | score | 497 |  |
| `readability.flesch_kincaid_grade` | 15.1151 | grade | 497 |  |
| `readability.coleman_liau_index` | 9.5951 | grade | 497 |  |
| `readability.automated_readability_index` | 16.1943 | grade | 497 |  |
| `readability.smog_index` | 14.1672 | grade | 15 | SMOG is unreliable with fewer than 30 sentences (found 15) |
| `syntax.clause_marker_rate` | 9.6579 | markers/100 tokens | 497 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0302 | markers/100 tokens | 497 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1176 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8235 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1765 | ratio | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.8235 | commas/sentence | 17 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2072 | tokens/100 tokens | 497 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 96

Section ID: `s131`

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
| `readability.flesch_reading_ease` | 62.2488 | score | 1815 |  |
| `readability.flesch_kincaid_grade` | 10.1435 | grade | 1815 |  |
| `readability.coleman_liau_index` | 9.156 | grade | 1815 |  |
| `readability.automated_readability_index` | 10.8221 | grade | 1815 |  |
| `readability.smog_index` | 11.7393 | grade | 81 |  |
| `syntax.clause_marker_rate` | 9.146 | markers/100 tokens | 1815 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6915 | markers/100 tokens | 1815 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2073 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.561 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0244 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0732 | ratio | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9024 | commas/sentence | 82 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4325 | tokens/100 tokens | 1815 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 97

Section ID: `s132`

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
| `lexical.type_count` | 153 | types | 153 |  |
| `lexical.type_token_ratio` | 0.6322 | ratio | 242 |  |
| `lexical.mattr` | 0.8044 | ratio | 242 |  |
| `lexical.mtld` | 85.2012 | tokens/factor | 242 |  |
| `lexical.hapax_ratio` | 0.5165 | ratio | 242 |  |
| `repetition.repeated_content_word_types` | 8 | types | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 3, "word": "oil"}, {"count": 2, "word": "dark"}, {"count": 2, "word": "hunts"}, {"count": 2, "word": "lamp"}, {"count": 2, "word": "lamps"}, {"count": 2, "word": "light"}, {"count": 2, "word": "pequod's"}, {"count": 2, "word": "whaleman"}] | word-count list | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "in the dark"}, {"count": 2, "n": 3, "ngram": "the dark and"}, {"count": 2, "n": 2, "ngram": "dark and"}, {"count": 2, "n": 2, "ngram": "of lamps"}, {"count": 2, "n": 2, "ngram": "the dark"}, {"count": 2, "n": 2, "ngram": "the pequod's"}, {"count": 2, "n": 2, "ngram": "the whaleman"}] | ngram-count list | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0342 | ratio | 117 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.4125 | score | 242 |  |
| `readability.flesch_kincaid_grade` | 10.4265 | grade | 242 |  |
| `readability.coleman_liau_index` | 8.5621 | grade | 242 |  |
| `readability.automated_readability_index` | 11.1643 | grade | 242 |  |
| `readability.smog_index` | 11.4077 | grade | 10 | SMOG is unreliable with fewer than 30 sentences (found 10) |
| `syntax.clause_marker_rate` | 10.7438 | markers/100 tokens | 242 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3058 | markers/100 tokens | 242 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8182 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0909 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 242 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 98

Section ID: `s133`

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
| `lexical.mattr` | 0.8073 | ratio | 1020 |  |
| `lexical.mtld` | 104.5802 | tokens/factor | 1020 |  |
| `lexical.hapax_ratio` | 0.3706 | ratio | 1020 |  |
| `repetition.repeated_content_word_types` | 63 | types | 521 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "oil"}, {"count": 6, "word": "go"}, {"count": 6, "word": "great"}, {"count": 5, "word": "casks"}, {"count": 5, "word": "last"}, {"count": 5, "word": "ship"}, {"count": 4, "word": "away"}, {"count": 4, "word": "deck"}, {"count": 4, "word": "like"}, {"count": 4, "word": "many"}, {"count": 4, "word": "try-works"}, {"count": 3, "word": "along"}, {"count": 3, "word": "day"}, {"count": 3, "word": "leviathan"}, {"count": 3, "word": "now"}, {"count": 3, "word": "oh"}, {"count": 3, "word": "old"}, {"count": 3, "word": "one"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "time"}] | word-count list | 521 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 37 | ngram types | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "and go through"}, {"count": 2, "n": 3, "ngram": "by the combined"}, {"count": 2, "n": 3, "ngram": "is the time"}, {"count": 2, "n": 3, "ngram": "many is the"}, {"count": 2, "n": 3, "ngram": "of the whale"}, {"count": 2, "n": 3, "ngram": "oil and bone"}, {"count": 2, "n": 3, "ngram": "there she blows"}, {"count": 2, "n": 2, "ngram": "along the"}] | ngram-count list | 1020 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0269 | ratio | 521 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.8434 | score | 1020 |  |
| `readability.flesch_kincaid_grade` | 16.7506 | grade | 1020 |  |
| `readability.coleman_liau_index` | 9.9343 | grade | 1020 |  |
| `readability.automated_readability_index` | 19.4035 | grade | 1020 |  |
| `readability.smog_index` | 15.0387 | grade | 26 | SMOG is unreliable with fewer than 30 sentences (found 26) |
| `syntax.clause_marker_rate` | 10.2941 | markers/100 tokens | 1020 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1373 | markers/100 tokens | 1020 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3333 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7778 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2963 | ratio | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.7407 | commas/sentence | 27 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6667 | tokens/100 tokens | 1020 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 99

Section ID: `s134`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 131 | sentences | 131 |  |
| `sentence.length.mean` | 18.5496 | tokens/sentence | 131 |  |
| `sentence.length.median` | 13 | tokens/sentence | 131 |  |
| `sentence.length.stdev` | 18.0128 | tokens | 131 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 26.0, "p90": 36.0} | tokens | 131 |  |
| `sentence.length.histogram` | {"0-5": 24, "11-15": 17, "16-20": 17, "21-25": 11, "26-30": 14, "31-40": 8, "41+": 12, "6-10": 28} | sentences | 131 |  |
| `sentence.length.cv` | 0.9711 | ratio | 131 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 5.6957 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 105.6522 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6957 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.7316 | ratio | 23 |  |
| `lexical.token_count` | 2430 | tokens | 2430 |  |
| `lexical.type_count` | 905 | types | 905 |  |
| `lexical.type_token_ratio` | 0.3724 | ratio | 2430 |  |
| `lexical.mattr` | 0.8071 | ratio | 2430 |  |
| `lexical.mtld` | 82.6351 | tokens/factor | 2430 |  |
| `lexical.hapax_ratio` | 0.256 | ratio | 2430 |  |
| `repetition.repeated_content_word_types` | 185 | types | 1226 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "look"}, {"count": 20, "word": "now"}, {"count": 18, "word": "old"}, {"count": 13, "word": "sun"}, {"count": 12, "word": "doubloon"}, {"count": 11, "word": "comes"}, {"count": 11, "word": "gold"}, {"count": 10, "word": "round"}, {"count": 9, "word": "one"}, {"count": 8, "word": "sign"}, {"count": 8, "word": "signs"}, {"count": 8, "word": "us"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "coin"}, {"count": 6, "word": "caw"}, {"count": 6, "word": "doubloons"}, {"count": 6, "word": "goes"}, {"count": 6, "word": "like"}, {"count": 6, "word": "things"}, {"count": 6, "word": "ye"}] | word-count list | 1226 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 146 | ngram types | 2430 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the sun"}, {"count": 6, "n": 2, "ngram": "the doubloon"}, {"count": 5, "n": 3, "ngram": "your doubloons of"}, {"count": 5, "n": 2, "ngram": "caw caw"}, {"count": 5, "n": 2, "ngram": "doubloons of"}, {"count": 5, "n": 2, "ngram": "signs and"}, {"count": 5, "n": 2, "ngram": "the old"}, {"count": 5, "n": 2, "ngram": "your doubloons"}, {"count": 4, "n": 3, "ngram": "caw caw caw"}, {"count": 4, "n": 2, "ngram": "here comes"}] | ngram-count list | 2430 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0946 | ratio | 1226 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.6349 | score | 2430 |  |
| `readability.flesch_kincaid_grade` | 7.6324 | grade | 2430 |  |
| `readability.coleman_liau_index` | 7.4238 | grade | 2430 |  |
| `readability.automated_readability_index` | 7.7873 | grade | 2430 |  |
| `readability.smog_index` | 9.7002 | grade | 130 |  |
| `syntax.clause_marker_rate` | 10.823 | markers/100 tokens | 2430 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4568 | markers/100 tokens | 2430 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0382 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5802 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0992 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2824 | ratio | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0229 | commas/sentence | 131 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.823 | tokens/100 tokens | 2430 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 100

Section ID: `s135`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 108 | sentences | 108 |  |
| `sentence.length.mean` | 25.0463 | tokens/sentence | 108 |  |
| `sentence.length.median` | 17 | tokens/sentence | 108 |  |
| `sentence.length.stdev` | 21.3292 | tokens | 108 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 35.25, "p90": 58.3} | tokens | 108 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 12, "16-20": 16, "21-25": 8, "26-30": 7, "31-40": 9, "41+": 23, "6-10": 20} | sentences | 108 |  |
| `sentence.length.cv` | 0.8516 | ratio | 108 |  |
| `paragraph.count` | 43 | paragraphs | 43 |  |
| `paragraph.sentence_count.mean` | 2.5116 | sentences/paragraph | 43 |  |
| `paragraph.word_count.mean` | 62.907 | tokens/paragraph | 43 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7907 | ratio | 43 |  |
| `dialogue.character_ratio` | 0.5542 | ratio | 43 |  |
| `lexical.token_count` | 2705 | tokens | 2705 |  |
| `lexical.type_count` | 936 | types | 936 |  |
| `lexical.type_token_ratio` | 0.346 | ratio | 2705 |  |
| `lexical.mattr` | 0.8223 | ratio | 2705 |  |
| `lexical.mtld` | 103.0847 | tokens/factor | 2705 |  |
| `lexical.hapax_ratio` | 0.2318 | ratio | 2705 |  |
| `repetition.repeated_content_word_types` | 218 | types | 1361 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "captain"}, {"count": 20, "word": "arm"}, {"count": 19, "word": "ahab"}, {"count": 13, "word": "bunger"}, {"count": 13, "word": "whale"}, {"count": 12, "word": "like"}, {"count": 12, "word": "one"}, {"count": 11, "word": "cried"}, {"count": 11, "word": "see"}, {"count": 11, "word": "white"}, {"count": 9, "word": "know"}, {"count": 9, "word": "leg"}, {"count": 8, "word": "boat"}, {"count": 8, "word": "ivory"}, {"count": 8, "word": "line"}, {"count": 8, "word": "man"}, {"count": 8, "word": "way"}, {"count": 7, "word": "now"}, {"count": 7, "word": "old"}, {"count": 7, "word": "said"}] | word-count list | 1361 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 187 | ngram types | 2705 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the white"}, {"count": 7, "n": 2, "ngram": "like a"}, {"count": 6, "n": 3, "ngram": "the white whale"}, {"count": 6, "n": 2, "ngram": "said the"}, {"count": 6, "n": 2, "ngram": "the line"}, {"count": 6, "n": 2, "ngram": "white whale"}, {"count": 5, "n": 2, "ngram": "cried ahab"}, {"count": 5, "n": 2, "ngram": "the captain"}, {"count": 4, "n": 3, "ngram": "on the line"}, {"count": 4, "n": 2, "ngram": "his ivory"}] | ngram-count list | 2705 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.061 | ratio | 1361 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.5529 | score | 2705 |  |
| `readability.flesch_kincaid_grade` | 10.9192 | grade | 2705 |  |
| `readability.coleman_liau_index` | 7.9145 | grade | 2705 |  |
| `readability.automated_readability_index` | 11.5997 | grade | 2705 |  |
| `readability.smog_index` | 11.2473 | grade | 103 |  |
| `syntax.clause_marker_rate` | 8.3919 | markers/100 tokens | 2705 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1423 | markers/100 tokens | 2705 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1019 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4907 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1944 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1852 | ratio | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6574 | commas/sentence | 108 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5896 | tokens/100 tokens | 2705 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 101

Section ID: `s136`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 66 | sentences | 66 |  |
| `sentence.length.mean` | 26.9091 | tokens/sentence | 66 |  |
| `sentence.length.median` | 21 | tokens/sentence | 66 |  |
| `sentence.length.stdev` | 21.9281 | tokens | 66 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.25, "p75": 41.75, "p90": 55.0} | tokens | 66 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 4, "16-20": 8, "21-25": 6, "26-30": 5, "31-40": 5, "41+": 18, "6-10": 8} | sentences | 66 |  |
| `sentence.length.cv` | 0.8149 | ratio | 66 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 4.7143 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 126.8571 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.011 | ratio | 14 |  |
| `lexical.token_count` | 1776 | tokens | 1776 |  |
| `lexical.type_count` | 707 | types | 707 |  |
| `lexical.type_token_ratio` | 0.3981 | ratio | 1776 |  |
| `lexical.mattr` | 0.8121 | ratio | 1776 |  |
| `lexical.mtld` | 98.3925 | tokens/factor | 1776 |  |
| `lexical.hapax_ratio` | 0.2782 | ratio | 1776 |  |
| `repetition.repeated_content_word_types` | 130 | types | 865 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "english"}, {"count": 9, "word": "good"}, {"count": 9, "word": "ship"}, {"count": 9, "word": "whale"}, {"count": 8, "word": "dutch"}, {"count": 7, "word": "beer"}, {"count": 7, "word": "lbs"}, {"count": 6, "word": "fishery"}, {"count": 6, "word": "house"}, {"count": 6, "word": "whaling"}, {"count": 5, "word": "beef"}, {"count": 5, "word": "bread"}, {"count": 5, "word": "fine"}, {"count": 5, "word": "first"}, {"count": 5, "word": "flip"}, {"count": 5, "word": "great"}, {"count": 5, "word": "long"}, {"count": 5, "word": "must"}, {"count": 5, "word": "samuel"}, {"count": 5, "word": "say"}] | word-count list | 865 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 82 | ngram types | 1776 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "000 lbs"}, {"count": 6, "n": 2, "ngram": "the english"}, {"count": 5, "n": 3, "ngram": "000 lbs of"}, {"count": 5, "n": 2, "ngram": "lbs of"}, {"count": 4, "n": 2, "ngram": "low dutch"}, {"count": 4, "n": 2, "ngram": "the first"}, {"count": 4, "n": 2, "ngram": "the great"}, {"count": 3, "n": 2, "ngram": "dr snodhead"}, {"count": 3, "n": 2, "ngram": "english whalers"}, {"count": 3, "n": 2, "ngram": "fitted out"}] | ngram-count list | 1776 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0578 | ratio | 865 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.4667 | score | 1744 |  |
| `readability.flesch_kincaid_grade` | 12.0135 | grade | 1744 |  |
| `readability.coleman_liau_index` | 9.1119 | grade | 1744 |  |
| `readability.automated_readability_index` | 13.02 | grade | 1744 |  |
| `readability.smog_index` | 12.9463 | grade | 64 |  |
| `syntax.clause_marker_rate` | 10.7545 | markers/100 tokens | 1776 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6599 | markers/100 tokens | 1776 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1818 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5606 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0455 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7576 | commas/sentence | 66 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9009 | tokens/100 tokens | 1776 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 102

Section ID: `s137`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 58 | sentences | 58 |  |
| `sentence.length.mean` | 26.6724 | tokens/sentence | 58 |  |
| `sentence.length.median` | 23.5 | tokens/sentence | 58 |  |
| `sentence.length.stdev` | 16.4813 | tokens | 58 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 13.75, "p75": 37.75, "p90": 50.3} | tokens | 58 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 4, "16-20": 8, "21-25": 7, "26-30": 6, "31-40": 9, "41+": 13, "6-10": 3} | sentences | 58 |  |
| `sentence.length.cv` | 0.6179 | ratio | 58 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 3.8667 | sentences/paragraph | 15 |  |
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
| `readability.flesch_reading_ease` | 50.993 | score | 1547 |  |
| `readability.flesch_kincaid_grade` | 12.8892 | grade | 1547 |  |
| `readability.coleman_liau_index` | 10.5253 | grade | 1547 |  |
| `readability.automated_readability_index` | 14.1009 | grade | 1547 |  |
| `readability.smog_index` | 13.8033 | grade | 57 |  |
| `syntax.clause_marker_rate` | 8.8559 | markers/100 tokens | 1547 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.426 | markers/100 tokens | 1547 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2241 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7241 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1207 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0862 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4483 | commas/sentence | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.905 | tokens/100 tokens | 1547 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 103

Section ID: `s138`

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
| `paragraph.count` | 12 | paragraphs | 12 |  |
| `paragraph.sentence_count.mean` | 2.9167 | sentences/paragraph | 12 |  |
| `paragraph.word_count.mean` | 76.6667 | tokens/paragraph | 12 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 12 |  |
| `dialogue.character_ratio` | 0 | ratio | 12 |  |
| `lexical.token_count` | 920 | tokens | 920 |  |
| `lexical.type_count` | 410 | types | 410 |  |
| `lexical.type_token_ratio` | 0.4457 | ratio | 920 |  |
| `lexical.mattr` | 0.8275 | ratio | 920 |  |
| `lexical.mtld` | 114.4554 | tokens/factor | 920 |  |
| `lexical.hapax_ratio` | 0.2978 | ratio | 920 |  |
| `repetition.repeated_content_word_types` | 78 | types | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "feet"}, {"count": 8, "word": "skeleton"}, {"count": 8, "word": "whale"}, {"count": 7, "word": "ribs"}, {"count": 6, "word": "length"}, {"count": 6, "word": "one"}, {"count": 5, "word": "spine"}, {"count": 4, "word": "invested"}, {"count": 4, "word": "largest"}, {"count": 4, "word": "like"}, {"count": 4, "word": "living"}, {"count": 4, "word": "long"}, {"count": 4, "word": "middle"}, {"count": 4, "word": "now"}, {"count": 4, "word": "part"}, {"count": 4, "word": "something"}, {"count": 3, "word": "bulk"}, {"count": 3, "word": "depth"}, {"count": 3, "word": "general"}, {"count": 3, "word": "inches"}] | word-count list | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 58 | ngram types | 920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "in length"}, {"count": 4, "n": 2, "ngram": "the largest"}, {"count": 4, "n": 2, "ngram": "the skeleton"}, {"count": 3, "n": 3, "ngram": "something less than"}, {"count": 3, "n": 2, "ngram": "feet and"}, {"count": 3, "n": 2, "ngram": "feet in"}, {"count": 3, "n": 2, "ngram": "less than"}, {"count": 3, "n": 2, "ngram": "something less"}, {"count": 3, "n": 2, "ngram": "that part"}, {"count": 3, "n": 2, "ngram": "the living"}] | ngram-count list | 920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0674 | ratio | 475 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.2405 | score | 920 |  |
| `readability.flesch_kincaid_grade` | 12.1371 | grade | 920 |  |
| `readability.coleman_liau_index` | 9.3488 | grade | 920 |  |
| `readability.automated_readability_index` | 13.1203 | grade | 920 |  |
| `readability.smog_index` | 13.3107 | grade | 34 |  |
| `syntax.clause_marker_rate` | 8.3696 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3696 | markers/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1143 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6571 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0286 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0286 | ratio | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6857 | commas/sentence | 35 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5217 | tokens/100 tokens | 920 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 104

Section ID: `s139`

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
| `lexical.type_count` | 655 | types | 655 |  |
| `lexical.type_token_ratio` | 0.4622 | ratio | 1417 |  |
| `lexical.mattr` | 0.8117 | ratio | 1417 |  |
| `lexical.mtld` | 105.3717 | tokens/factor | 1417 |  |
| `lexical.hapax_ratio` | 0.3543 | ratio | 1417 |  |
| `repetition.repeated_content_word_types` | 85 | types | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 11, "word": "upon"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "leviathan"}, {"count": 7, "word": "temple"}, {"count": 7, "word": "time"}, {"count": 6, "word": "whales"}, {"count": 5, "word": "great"}, {"count": 5, "word": "one"}, {"count": 5, "word": "present"}, {"count": 4, "word": "almost"}, {"count": 4, "word": "bones"}, {"count": 4, "word": "mighty"}, {"count": 4, "word": "said"}, {"count": 4, "word": "though"}, {"count": 3, "word": "alabama"}, {"count": 3, "word": "among"}, {"count": 3, "word": "bulk"}, {"count": 3, "word": "discovered"}, {"count": 3, "word": "fossil"}, {"count": 3, "word": "fossils"}] | word-count list | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 36 | ngram types | 1417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 3, "ngram": "of the whale"}, {"count": 4, "n": 2, "ngram": "this leviathan"}, {"count": 3, "n": 3, "ngram": "said to have"}, {"count": 3, "n": 2, "ngram": "said to"}, {"count": 3, "n": 2, "ngram": "the temple"}, {"count": 3, "n": 2, "ngram": "the whole"}, {"count": 2, "n": 3, "ngram": "at the base"}, {"count": 2, "n": 3, "ngram": "base of the"}] | ngram-count list | 1417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0307 | ratio | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.4811 | score | 1413 |  |
| `readability.flesch_kincaid_grade` | 13.8057 | grade | 1413 |  |
| `readability.coleman_liau_index` | 10.996 | grade | 1413 |  |
| `readability.automated_readability_index` | 14.4932 | grade | 1413 |  |
| `readability.smog_index` | 15.0123 | grade | 52 |  |
| `syntax.clause_marker_rate` | 8.398 | markers/100 tokens | 1417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7403 | markers/100 tokens | 1417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2264 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7736 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0377 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0755 | ratio | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.434 | commas/sentence | 53 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0586 | tokens/100 tokens | 1417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 105

Section ID: `s140`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 40 | sentences | 40 |  |
| `sentence.length.mean` | 38.85 | tokens/sentence | 40 |  |
| `sentence.length.median` | 33 | tokens/sentence | 40 |  |
| `sentence.length.stdev` | 25.6628 | tokens | 40 |  |
| `sentence.length.percentiles` | {"p10": 9.7, "p25": 20.75, "p75": 54.5, "p90": 73.6} | tokens | 40 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 3, "16-20": 2, "21-25": 5, "26-30": 2, "31-40": 8, "41+": 15, "6-10": 2} | sentences | 40 |  |
| `sentence.length.cv` | 0.6606 | ratio | 40 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 97.125 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 16 |  |
| `dialogue.character_ratio` | 0 | ratio | 16 |  |
| `lexical.token_count` | 1554 | tokens | 1554 |  |
| `lexical.type_count` | 658 | types | 658 |  |
| `lexical.type_token_ratio` | 0.4234 | ratio | 1554 |  |
| `lexical.mattr` | 0.8154 | ratio | 1554 |  |
| `lexical.mtld` | 109.209 | tokens/factor | 1554 |  |
| `lexical.hapax_ratio` | 0.3089 | ratio | 1554 |  |
| `repetition.repeated_content_word_types` | 109 | types | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "whales"}, {"count": 10, "word": "one"}, {"count": 10, "word": "whale"}, {"count": 9, "word": "last"}, {"count": 7, "word": "now"}, {"count": 6, "word": "feet"}, {"count": 6, "word": "hundred"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "will"}, {"count": 6, "word": "years"}, {"count": 5, "word": "forty"}, {"count": 5, "word": "may"}, {"count": 5, "word": "present"}, {"count": 5, "word": "time"}, {"count": 4, "word": "even"}, {"count": 4, "word": "far"}, {"count": 4, "word": "magnitude"}, {"count": 4, "word": "man"}, {"count": 4, "word": "men"}, {"count": 4, "word": "much"}] | word-count list | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1554 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "of whales"}, {"count": 4, "n": 2, "ngram": "the last"}, {"count": 4, "n": 2, "ngram": "the present"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "at one"}, {"count": 3, "n": 2, "ngram": "hundred and"}, {"count": 3, "n": 2, "ngram": "in magnitude"}, {"count": 3, "n": 2, "ngram": "number of"}, {"count": 3, "n": 2, "ngram": "the whale"}, {"count": 3, "n": 2, "ngram": "the whales"}] | ngram-count list | 1554 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0514 | ratio | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 36.3371 | score | 1548 |  |
| `readability.flesch_kincaid_grade` | 17.8052 | grade | 1548 |  |
| `readability.coleman_liau_index` | 10.9055 | grade | 1548 |  |
| `readability.automated_readability_index` | 19.9243 | grade | 1548 |  |
| `readability.smog_index` | 16.7382 | grade | 40 |  |
| `syntax.clause_marker_rate` | 11.5187 | markers/100 tokens | 1554 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.0837 | markers/100 tokens | 1554 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.25 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.575 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.05 | ratio | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.575 | commas/sentence | 40 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9009 | tokens/100 tokens | 1554 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 106

Section ID: `s141`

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
| `readability.flesch_reading_ease` | 30.1485 | score | 922 |  |
| `readability.flesch_kincaid_grade` | 19.4656 | grade | 922 |  |
| `readability.coleman_liau_index` | 11.2292 | grade | 922 |  |
| `readability.automated_readability_index` | 21.7412 | grade | 922 |  |
| `readability.smog_index` | 17.8961 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 11.9306 | markers/100 tokens | 922 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5315 | markers/100 tokens | 922 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2609 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6957 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 4.3478 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1692 | tokens/100 tokens | 922 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 107

Section ID: `s142`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 32 | sentences | 32 |  |
| `sentence.length.mean` | 32.4062 | tokens/sentence | 32 |  |
| `sentence.length.median` | 30 | tokens/sentence | 32 |  |
| `sentence.length.stdev` | 17.8253 | tokens | 32 |  |
| `sentence.length.percentiles` | {"p10": 14.2, "p25": 17.75, "p75": 43.75, "p90": 59.0} | tokens | 32 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 2, "16-20": 6, "21-25": 5, "26-30": 2, "31-40": 5, "41+": 10, "6-10": 0} | sentences | 32 |  |
| `sentence.length.cv` | 0.5501 | ratio | 32 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 4.5714 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 148.1429 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0 | ratio | 7 |  |
| `lexical.token_count` | 1037 | tokens | 1037 |  |
| `lexical.type_count` | 517 | types | 517 |  |
| `lexical.type_token_ratio` | 0.4986 | ratio | 1037 |  |
| `lexical.mattr` | 0.8376 | ratio | 1037 |  |
| `lexical.mtld` | 113.3271 | tokens/factor | 1037 |  |
| `lexical.hapax_ratio` | 0.3992 | ratio | 1037 |  |
| `repetition.repeated_content_word_types` | 47 | types | 518 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "carpenter"}, {"count": 6, "word": "one"}, {"count": 4, "word": "now"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "certain"}, {"count": 3, "word": "like"}, {"count": 3, "word": "might"}, {"count": 3, "word": "numerous"}, {"count": 3, "word": "part"}, {"count": 3, "word": "seem"}, {"count": 3, "word": "stolidity"}, {"count": 3, "word": "take"}, {"count": 3, "word": "though"}, {"count": 3, "word": "time"}, {"count": 3, "word": "wood"}, {"count": 3, "word": "yet"}, {"count": 2, "word": "alike"}, {"count": 2, "word": "also"}, {"count": 2, "word": "bench"}, {"count": 2, "word": "common"}] | word-count list | 518 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 13 | ngram types | 1037 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the carpenter"}, {"count": 3, "n": 2, "ngram": "a certain"}, {"count": 3, "n": 2, "ngram": "carpenter was"}, {"count": 3, "n": 2, "ngram": "the time"}, {"count": 2, "n": 2, "ngram": "a common"}, {"count": 2, "n": 2, "ngram": "might have"}, {"count": 2, "n": 2, "ngram": "numerous trades"}, {"count": 2, "n": 2, "ngram": "of wood"}, {"count": 2, "n": 2, "ngram": "one of"}, {"count": 2, "n": 2, "ngram": "part of"}] | ngram-count list | 1037 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.027 | ratio | 518 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 37.13 | score | 1037 |  |
| `readability.flesch_kincaid_grade` | 16.3907 | grade | 1037 |  |
| `readability.coleman_liau_index` | 11.5187 | grade | 1037 |  |
| `readability.automated_readability_index` | 17.8875 | grade | 1037 |  |
| `readability.smog_index` | 16.8182 | grade | 31 |  |
| `syntax.clause_marker_rate` | 10.704 | markers/100 tokens | 1037 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0858 | markers/100 tokens | 1037 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1875 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.625 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0312 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.125 | commas/sentence | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2179 | tokens/100 tokens | 1037 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 108

Section ID: `s143`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 119 | sentences | 119 |  |
| `sentence.length.mean` | 13.2269 | tokens/sentence | 119 |  |
| `sentence.length.median` | 10 | tokens/sentence | 119 |  |
| `sentence.length.stdev` | 11.6059 | tokens | 119 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.5, "p75": 17.0, "p90": 29.2} | tokens | 119 |  |
| `sentence.length.histogram` | {"0-5": 35, "11-15": 21, "16-20": 11, "21-25": 6, "26-30": 8, "31-40": 5, "41+": 5, "6-10": 28} | sentences | 119 |  |
| `sentence.length.cv` | 0.8774 | ratio | 119 |  |
| `paragraph.count` | 38 | paragraphs | 38 |  |
| `paragraph.sentence_count.mean` | 3.1316 | sentences/paragraph | 38 |  |
| `paragraph.word_count.mean` | 41.4211 | tokens/paragraph | 38 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0263 | ratio | 38 |  |
| `dialogue.character_ratio` | 0 | ratio | 38 |  |
| `lexical.token_count` | 1574 | tokens | 1574 |  |
| `lexical.type_count` | 591 | types | 591 |  |
| `lexical.type_token_ratio` | 0.3755 | ratio | 1574 |  |
| `lexical.mattr` | 0.8221 | ratio | 1574 |  |
| `lexical.mtld` | 96.6811 | tokens/factor | 1574 |  |
| `lexical.hapax_ratio` | 0.2402 | ratio | 1574 |  |
| `repetition.repeated_content_word_types` | 134 | types | 842 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "sir"}, {"count": 18, "word": "now"}, {"count": 17, "word": "leg"}, {"count": 14, "word": "thou"}, {"count": 12, "word": "carpenter"}, {"count": 12, "word": "old"}, {"count": 11, "word": "one"}, {"count": 10, "word": "queer"}, {"count": 9, "word": "must"}, {"count": 8, "word": "sneezes"}, {"count": 8, "word": "standing"}, {"count": 7, "word": "legs"}, {"count": 7, "word": "like"}, {"count": 7, "word": "well"}, {"count": 7, "word": "will"}, {"count": 6, "word": "bone"}, {"count": 6, "word": "oh"}, {"count": 6, "word": "time"}, {"count": 5, "word": "feel"}, {"count": 5, "word": "good"}] | word-count list | 842 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1574 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "let me"}, {"count": 3, "n": 2, "ngram": "a leg"}, {"count": 3, "n": 2, "ngram": "he must"}, {"count": 3, "n": 2, "ngram": "he's queer"}, {"count": 3, "n": 2, "ngram": "i must"}, {"count": 3, "n": 2, "ngram": "like to"}, {"count": 3, "n": 2, "ngram": "must be"}, {"count": 3, "n": 2, "ngram": "queer queer"}, {"count": 2, "n": 3, "ngram": "bear a hand"}, {"count": 2, "n": 3, "ngram": "he's queer says"}] | ngram-count list | 1574 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1223 | ratio | 842 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.857 | score | 1574 |  |
| `readability.flesch_kincaid_grade` | 5.2128 | grade | 1574 |  |
| `readability.coleman_liau_index` | 6.196 | grade | 1574 |  |
| `readability.automated_readability_index` | 4.7211 | grade | 1574 |  |
| `readability.smog_index` | 8.5901 | grade | 116 |  |
| `syntax.clause_marker_rate` | 9.8475 | markers/100 tokens | 1574 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8119 | markers/100 tokens | 1574 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0252 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5882 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1681 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2185 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4958 | commas/sentence | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1436 | tokens/100 tokens | 1574 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 109

Section ID: `s144`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 18.551 | tokens/sentence | 49 |  |
| `sentence.length.median` | 14 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 15.9963 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 6.0, "p75": 30.0, "p90": 42.0} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 10, "16-20": 5, "21-25": 1, "26-30": 4, "31-40": 5, "41+": 6, "6-10": 8} | sentences | 49 |  |
| `sentence.length.cv` | 0.8623 | ratio | 49 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 43.2857 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6667 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.4404 | ratio | 21 |  |
| `lexical.token_count` | 909 | tokens | 909 |  |
| `lexical.type_count` | 419 | types | 419 |  |
| `lexical.type_token_ratio` | 0.4609 | ratio | 909 |  |
| `lexical.mattr` | 0.8008 | ratio | 909 |  |
| `lexical.mtld` | 84.4697 | tokens/factor | 909 |  |
| `lexical.hapax_ratio` | 0.3355 | ratio | 909 |  |
| `repetition.repeated_content_word_types` | 61 | types | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "ahab"}, {"count": 10, "word": "starbuck"}, {"count": 8, "word": "sir"}, {"count": 6, "word": "cabin"}, {"count": 6, "word": "owners"}, {"count": 5, "word": "burtons"}, {"count": 5, "word": "captain"}, {"count": 5, "word": "casks"}, {"count": 5, "word": "deck"}, {"count": 5, "word": "man"}, {"count": 5, "word": "oil"}, {"count": 5, "word": "one"}, {"count": 5, "word": "thou"}, {"count": 4, "word": "beware"}, {"count": 4, "word": "old"}, {"count": 4, "word": "said"}, {"count": 3, "word": "break"}, {"count": 3, "word": "hold"}, {"count": 3, "word": "leak"}, {"count": 3, "word": "leaky"}] | word-count list | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 909 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "beware of"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "on deck"}, {"count": 4, "n": 2, "ngram": "the cabin"}, {"count": 3, "n": 3, "ngram": "ahab beware of"}, {"count": 3, "n": 3, "ngram": "and break out"}, {"count": 3, "n": 3, "ngram": "burtons and break"}, {"count": 3, "n": 3, "ngram": "up burtons and"}, {"count": 3, "n": 2, "ngram": "ahab beware"}, {"count": 3, "n": 2, "ngram": "and break"}] | ngram-count list | 909 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0858 | ratio | 466 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 66.0282 | score | 909 |  |
| `readability.flesch_kincaid_grade` | 8.8544 | grade | 909 |  |
| `readability.coleman_liau_index` | 8.1689 | grade | 909 |  |
| `readability.automated_readability_index` | 8.6658 | grade | 909 |  |
| `readability.smog_index` | 10.5823 | grade | 47 |  |
| `syntax.clause_marker_rate` | 9.2409 | markers/100 tokens | 909 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7503 | markers/100 tokens | 909 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0408 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7551 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1837 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2857 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.449 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5402 | tokens/100 tokens | 909 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 110

Section ID: `s145`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 75 | sentences | 75 |  |
| `sentence.length.mean` | 29.88 | tokens/sentence | 75 |  |
| `sentence.length.median` | 24 | tokens/sentence | 75 |  |
| `sentence.length.stdev` | 25.012 | tokens | 75 |  |
| `sentence.length.percentiles` | {"p10": 6.4, "p25": 13.0, "p75": 38.0, "p90": 59.6} | tokens | 75 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 11, "16-20": 8, "21-25": 9, "26-30": 6, "31-40": 12, "41+": 16, "6-10": 6} | sentences | 75 |  |
| `sentence.length.cv` | 0.8371 | ratio | 75 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.75 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 112.05 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.1429 | ratio | 20 |  |
| `lexical.token_count` | 2241 | tokens | 2241 |  |
| `lexical.type_count` | 846 | types | 846 |  |
| `lexical.type_token_ratio` | 0.3775 | ratio | 2241 |  |
| `lexical.mattr` | 0.8219 | ratio | 2241 |  |
| `lexical.mtld` | 104.8774 | tokens/factor | 2241 |  |
| `lexical.hapax_ratio` | 0.2682 | ratio | 2241 |  |
| `repetition.repeated_content_word_types` | 168 | types | 1114 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "queequeg"}, {"count": 14, "word": "now"}, {"count": 11, "word": "coffin"}, {"count": 10, "word": "poor"}, {"count": 10, "word": "ye"}, {"count": 9, "word": "like"}, {"count": 9, "word": "little"}, {"count": 9, "word": "pip"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "game"}, {"count": 7, "word": "last"}, {"count": 7, "word": "one"}, {"count": 6, "word": "away"}, {"count": 6, "word": "hammock"}, {"count": 6, "word": "lay"}, {"count": 6, "word": "seemed"}, {"count": 5, "word": "called"}, {"count": 5, "word": "die"}, {"count": 5, "word": "dying"}, {"count": 5, "word": "go"}] | word-count list | 1114 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 88 | ngram types | 2241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the coffin"}, {"count": 5, "n": 3, "ngram": "in his hammock"}, {"count": 5, "n": 2, "ngram": "his hammock"}, {"count": 4, "n": 2, "ngram": "a coward"}, {"count": 4, "n": 2, "ngram": "his coffin"}, {"count": 4, "n": 2, "ngram": "poor queequeg"}, {"count": 3, "n": 3, "ngram": "queequeg dies game"}, {"count": 3, "n": 3, "ngram": "queequeg in his"}, {"count": 3, "n": 2, "ngram": "a whale-boat"}, {"count": 3, "n": 2, "ngram": "at last"}] | ngram-count list | 2241 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0628 | ratio | 1114 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.0488 | score | 2241 |  |
| `readability.flesch_kincaid_grade` | 12.965 | grade | 2241 |  |
| `readability.coleman_liau_index` | 9.0962 | grade | 2241 |  |
| `readability.automated_readability_index` | 14.4372 | grade | 2241 |  |
| `readability.smog_index` | 12.4027 | grade | 74 |  |
| `syntax.clause_marker_rate` | 11.245 | markers/100 tokens | 2241 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5962 | markers/100 tokens | 2241 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2133 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6667 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0667 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2267 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.9867 | commas/sentence | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2941 | tokens/100 tokens | 2241 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 111

Section ID: `s146`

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
| `lexical.type_count` | 272 | types | 272 |  |
| `lexical.type_token_ratio` | 0.6523 | ratio | 417 |  |
| `lexical.mattr` | 0.8634 | ratio | 417 |  |
| `lexical.mtld` | 223.1934 | tokens/factor | 417 |  |
| `lexical.hapax_ratio` | 0.5324 | ratio | 417 |  |
| `repetition.repeated_content_word_types` | 22 | types | 245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "like"}, {"count": 5, "word": "sea"}, {"count": 4, "word": "must"}, {"count": 4, "word": "pacific"}, {"count": 3, "word": "isles"}, {"count": 3, "word": "one"}, {"count": 3, "word": "waves"}, {"count": 2, "word": "bashee"}, {"count": 2, "word": "dreaming"}, {"count": 2, "word": "gliding"}, {"count": 2, "word": "lips"}, {"count": 2, "word": "ocean"}, {"count": 2, "word": "pan"}, {"count": 2, "word": "seems"}, {"count": 2, "word": "serene"}, {"count": 2, "word": "still"}, {"count": 2, "word": "sweet"}, {"count": 2, "word": "upon"}, {"count": 2, "word": "waters"}, {"count": 2, "word": "whale"}] | word-count list | 245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 4 | ngram types | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the bashee isles"}, {"count": 2, "n": 2, "ngram": "bashee isles"}, {"count": 2, "n": 2, "ngram": "the bashee"}, {"count": 2, "n": 2, "ngram": "white whale"}] | ngram-count list | 417 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0286 | ratio | 245 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.5443 | score | 417 |  |
| `readability.flesch_kincaid_grade` | 17.0219 | grade | 417 |  |
| `readability.coleman_liau_index` | 11.5501 | grade | 417 |  |
| `readability.automated_readability_index` | 20.058 | grade | 417 |  |
| `readability.smog_index` | 14.9377 | grade | 11 | SMOG is unreliable with fewer than 30 sentences (found 11) |
| `syntax.clause_marker_rate` | 7.9137 | markers/100 tokens | 417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6379 | markers/100 tokens | 417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0833 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.9167 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0833 | ratio | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.9167 | commas/sentence | 12 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9592 | tokens/100 tokens | 417 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 112

Section ID: `s147`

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
| `dialogue.character_ratio` | 0.0696 | ratio | 9 |  |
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
| `readability.flesch_reading_ease` | 42.1347 | score | 926 |  |
| `readability.flesch_kincaid_grade` | 15.3149 | grade | 926 |  |
| `readability.coleman_liau_index` | 11.3078 | grade | 926 |  |
| `readability.automated_readability_index` | 16.9919 | grade | 926 |  |
| `readability.smog_index` | 15.2244 | grade | 29 | SMOG is unreliable with fewer than 30 sentences (found 29) |
| `syntax.clause_marker_rate` | 8.5313 | markers/100 tokens | 926 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.7279 | markers/100 tokens | 926 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0667 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2333 | ratio | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.5333 | commas/sentence | 30 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1598 | tokens/100 tokens | 926 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 113

Section ID: `s148`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 68 | sentences | 68 |  |
| `sentence.length.mean` | 17.9706 | tokens/sentence | 68 |  |
| `sentence.length.median` | 16 | tokens/sentence | 68 |  |
| `sentence.length.stdev` | 14.5238 | tokens | 68 |  |
| `sentence.length.percentiles` | {"p10": 3.7, "p25": 6.75, "p75": 25.25, "p90": 38.3} | tokens | 68 |  |
| `sentence.length.histogram` | {"0-5": 15, "11-15": 8, "16-20": 12, "21-25": 6, "26-30": 7, "31-40": 4, "41+": 6, "6-10": 10} | sentences | 68 |  |
| `sentence.length.cv` | 0.8082 | ratio | 68 |  |
| `paragraph.count` | 29 | paragraphs | 29 |  |
| `paragraph.sentence_count.mean` | 2.3448 | sentences/paragraph | 29 |  |
| `paragraph.word_count.mean` | 42.1379 | tokens/paragraph | 29 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6897 | ratio | 29 |  |
| `dialogue.character_ratio` | 0.4694 | ratio | 29 |  |
| `lexical.token_count` | 1222 | tokens | 1222 |  |
| `lexical.type_count` | 522 | types | 522 |  |
| `lexical.type_token_ratio` | 0.4272 | ratio | 1222 |  |
| `lexical.mattr` | 0.8123 | ratio | 1222 |  |
| `lexical.mtld` | 86.4458 | tokens/factor | 1222 |  |
| `lexical.hapax_ratio` | 0.3011 | ratio | 1222 |  |
| `repetition.repeated_content_word_types` | 94 | types | 681 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "thou"}, {"count": 15, "word": "ahab"}, {"count": 15, "word": "one"}, {"count": 11, "word": "perth"}, {"count": 9, "word": "blacksmith"}, {"count": 8, "word": "like"}, {"count": 8, "word": "thy"}, {"count": 7, "word": "iron"}, {"count": 7, "word": "ye"}, {"count": 6, "word": "can'st"}, {"count": 6, "word": "forge"}, {"count": 5, "word": "anvil"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "last"}, {"count": 5, "word": "look"}, {"count": 5, "word": "mad"}, {"count": 5, "word": "sir"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "barbs"}, {"count": 4, "word": "captain"}] | word-count list | 681 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 73 | ngram types | 1222 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 3, "ngram": "seams and dents"}, {"count": 4, "n": 2, "ngram": "and dents"}, {"count": 4, "n": 2, "ngram": "at last"}, {"count": 4, "n": 2, "ngram": "can'st thou"}, {"count": 4, "n": 2, "ngram": "captain ahab"}, {"count": 4, "n": 2, "ngram": "look ye"}, {"count": 4, "n": 2, "ngram": "seams and"}, {"count": 3, "n": 3, "ngram": "for a moment"}, {"count": 3, "n": 3, "ngram": "look ye here"}, {"count": 3, "n": 2, "ngram": "a moment"}] | ngram-count list | 1222 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0969 | ratio | 681 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.5072 | score | 1222 |  |
| `readability.flesch_kincaid_grade` | 7.3981 | grade | 1222 |  |
| `readability.coleman_liau_index` | 7.8438 | grade | 1222 |  |
| `readability.automated_readability_index` | 7.9285 | grade | 1222 |  |
| `readability.smog_index` | 9.2533 | grade | 67 |  |
| `syntax.clause_marker_rate` | 8.5106 | markers/100 tokens | 1222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7823 | markers/100 tokens | 1222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0588 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1912 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2353 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1324 | commas/sentence | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0638 | tokens/100 tokens | 1222 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 114

Section ID: `s149`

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
| `dialogue.character_ratio` | 0.0854 | ratio | 11 |  |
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
| `readability.flesch_reading_ease` | 52.3302 | score | 638 |  |
| `readability.flesch_kincaid_grade` | 13.8852 | grade | 638 |  |
| `readability.coleman_liau_index` | 10.6722 | grade | 638 |  |
| `readability.automated_readability_index` | 16.468 | grade | 638 |  |
| `readability.smog_index` | 12.8576 | grade | 20 | SMOG is unreliable with fewer than 30 sentences (found 20) |
| `syntax.clause_marker_rate` | 11.5987 | markers/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7022 | markers/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7391 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1304 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7826 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5674 | tokens/100 tokens | 638 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 115

Section ID: `s150`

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
| `dialogue.character_ratio` | 0.1207 | ratio | 15 |  |
| `lexical.token_count` | 875 | tokens | 875 |  |
| `lexical.type_count` | 441 | types | 441 |  |
| `lexical.type_token_ratio` | 0.504 | ratio | 875 |  |
| `lexical.mattr` | 0.8181 | ratio | 875 |  |
| `lexical.mtld` | 111.8316 | tokens/factor | 875 |  |
| `lexical.hapax_ratio` | 0.3851 | ratio | 875 |  |
| `repetition.repeated_content_word_types` | 59 | types | 463 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "come"}, {"count": 7, "word": "ship"}, {"count": 6, "word": "filled"}, {"count": 6, "word": "two"}, {"count": 4, "word": "aboard"}, {"count": 4, "word": "ahab"}, {"count": 4, "word": "bachelor"}, {"count": 4, "word": "men"}, {"count": 3, "word": "along"}, {"count": 3, "word": "black"}, {"count": 3, "word": "full"}, {"count": 3, "word": "long"}, {"count": 3, "word": "pequod"}, {"count": 3, "word": "quarter-deck"}, {"count": 3, "word": "seen"}, {"count": 3, "word": "ships"}, {"count": 3, "word": "sperm"}, {"count": 3, "word": "thou"}, {"count": 3, "word": "three"}, {"count": 3, "word": "vial"}] | word-count list | 463 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 29 | ngram types | 875 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "and filled"}, {"count": 4, "n": 2, "ngram": "come aboard"}, {"count": 3, "n": 2, "ngram": "ship and"}, {"count": 3, "n": 2, "ngram": "the bachelor"}, {"count": 2, "n": 3, "ngram": "a full ship"}, {"count": 2, "n": 3, "ngram": "and filled it"}, {"count": 2, "n": 3, "ngram": "and filled them"}, {"count": 2, "n": 3, "ngram": "filled it that"}, {"count": 2, "n": 3, "ngram": "full ship and"}, {"count": 2, "n": 3, "ngram": "was filled with"}] | ngram-count list | 875 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0518 | ratio | 463 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.1712 | score | 875 |  |
| `readability.flesch_kincaid_grade` | 12.8551 | grade | 875 |  |
| `readability.coleman_liau_index` | 10.5555 | grade | 875 |  |
| `readability.automated_readability_index` | 14.6342 | grade | 875 |  |
| `readability.smog_index` | 13.3381 | grade | 31 |  |
| `syntax.clause_marker_rate` | 9.3714 | markers/100 tokens | 875 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2 | markers/100 tokens | 875 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2812 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7188 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0625 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1562 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2812 | commas/sentence | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4857 | tokens/100 tokens | 875 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 116

Section ID: `s151`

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
| `dialogue.character_ratio` | 0.0686 | ratio | 8 |  |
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

### Section: CHAPTER 117

Section ID: `s152`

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
| `dialogue.character_ratio` | 0.4476 | ratio | 16 |  |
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
| `readability.flesch_reading_ease` | 78.7932 | score | 472 |  |
| `readability.flesch_kincaid_grade` | 7.155 | grade | 472 |  |
| `readability.coleman_liau_index` | 6.7132 | grade | 472 |  |
| `readability.automated_readability_index` | 7.6425 | grade | 472 |  |
| `readability.smog_index` | 8.3441 | grade | 24 | SMOG is unreliable with fewer than 30 sentences (found 24) |
| `syntax.clause_marker_rate` | 9.9576 | markers/100 tokens | 472 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4492 | markers/100 tokens | 472 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.16 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.72 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.16 | ratio | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6 | commas/sentence | 25 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6356 | tokens/100 tokens | 472 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 118

Section ID: `s153`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 34 | sentences | 34 |  |
| `sentence.length.mean` | 26.1471 | tokens/sentence | 34 |  |
| `sentence.length.median` | 26 | tokens/sentence | 34 |  |
| `sentence.length.stdev` | 17.424 | tokens | 34 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 14.25, "p75": 37.0, "p90": 43.4} | tokens | 34 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 3, "16-20": 4, "21-25": 3, "26-30": 4, "31-40": 6, "41+": 7, "6-10": 2} | sentences | 34 |  |
| `sentence.length.cv` | 0.6664 | ratio | 34 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 3.7778 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 98.7778 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2222 | ratio | 9 |  |
| `dialogue.character_ratio` | 0.4341 | ratio | 9 |  |
| `lexical.token_count` | 889 | tokens | 889 |  |
| `lexical.type_count` | 426 | types | 426 |  |
| `lexical.type_token_ratio` | 0.4792 | ratio | 889 |  |
| `lexical.mattr` | 0.8008 | ratio | 889 |  |
| `lexical.mtld` | 96.5161 | tokens/factor | 889 |  |
| `lexical.hapax_ratio` | 0.3476 | ratio | 889 |  |
| `repetition.repeated_content_word_types` | 65 | types | 495 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "thou"}, {"count": 8, "word": "sun"}, {"count": 8, "word": "thee"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "eyes"}, {"count": 7, "word": "one"}, {"count": 5, "word": "deck"}, {"count": 4, "word": "canst"}, {"count": 4, "word": "instant"}, {"count": 4, "word": "now"}, {"count": 4, "word": "old"}, {"count": 4, "word": "quadrant"}, {"count": 4, "word": "thus"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "ahab's"}, {"count": 3, "word": "aye"}, {"count": 3, "word": "cast"}, {"count": 3, "word": "even"}, {"count": 3, "word": "eye"}, {"count": 3, "word": "face"}] | word-count list | 495 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 889 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the deck"}, {"count": 4, "n": 2, "ngram": "the sun"}, {"count": 4, "n": 2, "ngram": "thee thou"}, {"count": 3, "n": 2, "ngram": "at length"}, {"count": 3, "n": 2, "ngram": "canst thou"}, {"count": 3, "n": 2, "ngram": "even now"}, {"count": 2, "n": 3, "ngram": "curse thee thou"}, {"count": 2, "n": 3, "ngram": "eye that is"}, {"count": 2, "n": 3, "ngram": "is even now"}, {"count": 2, "n": 3, "ngram": "seemed meant for"}] | ngram-count list | 889 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0848 | ratio | 495 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.5376 | score | 889 |  |
| `readability.flesch_kincaid_grade` | 11.508 | grade | 889 |  |
| `readability.coleman_liau_index` | 9.2603 | grade | 889 |  |
| `readability.automated_readability_index` | 12.9936 | grade | 889 |  |
| `readability.smog_index` | 11.7986 | grade | 33 |  |
| `syntax.clause_marker_rate` | 10.3487 | markers/100 tokens | 889 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4994 | markers/100 tokens | 889 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1471 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7647 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0882 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3824 | ratio | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2059 | commas/sentence | 34 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3498 | tokens/100 tokens | 889 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 119

Section ID: `s154`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 21.3983 | tokens/sentence | 118 |  |
| `sentence.length.median` | 18 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 16.1833 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 27.75, "p90": 39.6} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 13, "11-15": 17, "16-20": 17, "21-25": 18, "26-30": 14, "31-40": 9, "41+": 12, "6-10": 18} | sentences | 118 |  |
| `sentence.length.cv` | 0.7563 | ratio | 118 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 3.0256 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 64.7436 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5385 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.4137 | ratio | 39 |  |
| `lexical.token_count` | 2525 | tokens | 2525 |  |
| `lexical.type_count` | 923 | types | 923 |  |
| `lexical.type_token_ratio` | 0.3655 | ratio | 2525 |  |
| `lexical.mattr` | 0.8182 | ratio | 2525 |  |
| `lexical.mtld` | 111.886 | tokens/factor | 2525 |  |
| `lexical.hapax_ratio` | 0.2467 | ratio | 2525 |  |
| `repetition.repeated_content_word_types` | 210 | types | 1366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 27, "word": "thou"}, {"count": 15, "word": "starbuck"}, {"count": 15, "word": "thy"}, {"count": 14, "word": "thee"}, {"count": 12, "word": "now"}, {"count": 12, "word": "oh"}, {"count": 11, "word": "cried"}, {"count": 11, "word": "like"}, {"count": 11, "word": "will"}, {"count": 10, "word": "ahab"}, {"count": 9, "word": "fire"}, {"count": 9, "word": "man"}, {"count": 9, "word": "see"}, {"count": 8, "word": "eyes"}, {"count": 8, "word": "lightning"}, {"count": 8, "word": "sea"}, {"count": 8, "word": "stubb"}, {"count": 7, "word": "flames"}, {"count": 7, "word": "look"}, {"count": 7, "word": "one"}] | word-count list | 1366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 156 | ngram types | 2525 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "like a"}, {"count": 5, "n": 2, "ngram": "cried starbuck"}, {"count": 5, "n": 2, "ngram": "oh thou"}, {"count": 5, "n": 2, "ngram": "the corpusants"}, {"count": 5, "n": 2, "ngram": "the lightning"}, {"count": 4, "n": 3, "ngram": "have mercy on"}, {"count": 4, "n": 3, "ngram": "thou clear spirit"}, {"count": 4, "n": 2, "ngram": "clear spirit"}, {"count": 4, "n": 2, "ngram": "have mercy"}, {"count": 4, "n": 2, "ngram": "mercy on"}] | ngram-count list | 2525 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0915 | ratio | 1366 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.2302 | score | 2525 |  |
| `readability.flesch_kincaid_grade` | 8.9182 | grade | 2525 |  |
| `readability.coleman_liau_index` | 8.0532 | grade | 2525 |  |
| `readability.automated_readability_index` | 9.735 | grade | 2525 |  |
| `readability.smog_index` | 10.1156 | grade | 115 |  |
| `syntax.clause_marker_rate` | 9.1485 | markers/100 tokens | 2525 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.604 | markers/100 tokens | 2525 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0847 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5169 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0763 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2966 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9831 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8317 | tokens/100 tokens | 2525 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 120

Section ID: `s155`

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
| `paragraph.dialogue_tagged_ratio` | 0.625 | ratio | 8 |  |
| `dialogue.character_ratio` | 0.7686 | ratio | 8 |  |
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
| `readability.flesch_reading_ease` | 89.4905 | score | 180 |  |
| `readability.flesch_kincaid_grade` | 2.8098 | grade | 180 |  |
| `readability.coleman_liau_index` | 5.6376 | grade | 180 |  |
| `readability.automated_readability_index` | 2.7307 | grade | 180 |  |
| `readability.smog_index` | 6.9806 | grade | 22 | SMOG is unreliable with fewer than 30 sentences (found 22) |
| `syntax.clause_marker_rate` | 8.3333 | markers/100 tokens | 180 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.6667 | markers/100 tokens | 180 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6957 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1739 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2609 | ratio | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5652 | commas/sentence | 23 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 180 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 121

Section ID: `s156`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 14.3953 | tokens/sentence | 43 |  |
| `sentence.length.median` | 12 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 9.314 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 4.2, "p25": 6.0, "p75": 20.0, "p90": 25.8} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 9, "16-20": 5, "21-25": 5, "26-30": 2, "31-40": 3, "41+": 0, "6-10": 13} | sentences | 43 |  |
| `sentence.length.cv` | 0.647 | ratio | 43 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 7.1667 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 103.1667 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 6 |  |
| `dialogue.character_ratio` | 0.8396 | ratio | 6 |  |
| `lexical.token_count` | 619 | tokens | 619 |  |
| `lexical.type_count` | 315 | types | 315 |  |
| `lexical.type_token_ratio` | 0.5089 | ratio | 619 |  |
| `lexical.mattr` | 0.8522 | ratio | 619 |  |
| `lexical.mtld` | 118.0266 | tokens/factor | 619 |  |
| `lexical.hapax_ratio` | 0.3457 | ratio | 619 |  |
| `repetition.repeated_content_word_types` | 47 | types | 305 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "flask"}, {"count": 6, "word": "now"}, {"count": 5, "word": "ye"}, {"count": 4, "word": "man"}, {"count": 4, "word": "sensible"}, {"count": 3, "word": "anchors"}, {"count": 3, "word": "extra"}, {"count": 3, "word": "just"}, {"count": 3, "word": "lightning-rod"}, {"count": 3, "word": "like"}, {"count": 3, "word": "lucifers"}, {"count": 3, "word": "never"}, {"count": 3, "word": "say"}, {"count": 3, "word": "see"}, {"count": 3, "word": "seems"}, {"count": 3, "word": "ship"}, {"count": 3, "word": "stubb"}, {"count": 3, "word": "though"}, {"count": 2, "word": "afire"}, {"count": 2, "word": "aft"}] | word-count list | 305 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 23 | ngram types | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "be sensible"}, {"count": 2, "n": 3, "ngram": "barrels aft and"}, {"count": 2, "n": 3, "ngram": "don't you see"}, {"count": 2, "n": 3, "ngram": "loaded with powder"}, {"count": 2, "n": 3, "ngram": "powder barrels aft"}, {"count": 2, "n": 3, "ngram": "seems to me"}, {"count": 2, "n": 3, "ngram": "to be sensible"}, {"count": 2, "n": 3, "ngram": "why don't ye"}, {"count": 2, "n": 3, "ngram": "with powder barrels"}, {"count": 2, "n": 2, "ngram": "aft and"}] | ngram-count list | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0787 | ratio | 305 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.3514 | score | 619 |  |
| `readability.flesch_kincaid_grade` | 5.7133 | grade | 619 |  |
| `readability.coleman_liau_index` | 7.1935 | grade | 619 |  |
| `readability.automated_readability_index` | 5.9661 | grade | 619 |  |
| `readability.smog_index` | 9.1077 | grade | 42 |  |
| `syntax.clause_marker_rate` | 8.7237 | markers/100 tokens | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0388 | markers/100 tokens | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.093 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7674 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.3023 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0698 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5814 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1616 | tokens/100 tokens | 619 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 122

Section ID: `s157`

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
| `dialogue.character_ratio` | 0.6104 | ratio | 3 |  |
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
| `readability.flesch_reading_ease` | 88.8193 | score | 50 |  |
| `readability.flesch_kincaid_grade` | 2.4235 | grade | 50 |  |
| `readability.coleman_liau_index` | 3.6896 | grade | 50 |  |
| `readability.automated_readability_index` | 1.1002 | grade | 50 |  |
| `readability.smog_index` | 5.9855 | grade | 8 | SMOG is unreliable with fewer than 30 sentences (found 8) |
| `syntax.clause_marker_rate` | 4 | markers/100 tokens | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2 | markers/100 tokens | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7778 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1111 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2222 | ratio | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.6667 | commas/sentence | 9 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 123

Section ID: `s158`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 57 | sentences | 57 |  |
| `sentence.length.mean` | 21.5965 | tokens/sentence | 57 |  |
| `sentence.length.median` | 15 | tokens/sentence | 57 |  |
| `sentence.length.stdev` | 17.4143 | tokens | 57 |  |
| `sentence.length.percentiles` | {"p10": 3.6, "p25": 7.0, "p75": 34.0, "p90": 48.4} | tokens | 57 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 12, "16-20": 4, "21-25": 1, "26-30": 5, "31-40": 6, "41+": 10, "6-10": 9} | sentences | 57 |  |
| `sentence.length.cv` | 0.8063 | ratio | 57 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 4.0714 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 87.9286 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2857 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.4883 | ratio | 14 |  |
| `lexical.token_count` | 1231 | tokens | 1231 |  |
| `lexical.type_count` | 541 | types | 541 |  |
| `lexical.type_token_ratio` | 0.4395 | ratio | 1231 |  |
| `lexical.mattr` | 0.819 | ratio | 1231 |  |
| `lexical.mtld` | 100.4771 | tokens/factor | 1231 |  |
| `lexical.hapax_ratio` | 0.3038 | ratio | 1231 |  |
| `repetition.repeated_content_word_types` | 96 | types | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "aye"}, {"count": 8, "word": "fair"}, {"count": 6, "word": "old"}, {"count": 6, "word": "one"}, {"count": 6, "word": "thou"}, {"count": 6, "word": "way"}, {"count": 5, "word": "man"}, {"count": 5, "word": "now"}, {"count": 5, "word": "ship"}, {"count": 5, "word": "starbuck"}, {"count": 5, "word": "wind"}, {"count": 4, "word": "murderer"}, {"count": 4, "word": "musket"}, {"count": 4, "word": "round"}, {"count": 3, "word": "boy"}, {"count": 3, "word": "cabin"}, {"count": 3, "word": "come"}, {"count": 3, "word": "course"}, {"count": 3, "word": "crew"}, {"count": 3, "word": "deadly"}] | word-count list | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 56 | ngram types | 1231 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "aye and"}, {"count": 3, "n": 2, "ngram": "come to"}, {"count": 3, "n": 2, "ngram": "fair for"}, {"count": 3, "n": 2, "ngram": "fair wind"}, {"count": 3, "n": 2, "ngram": "old man"}, {"count": 3, "n": 2, "ngram": "old man's"}, {"count": 3, "n": 2, "ngram": "the deck"}, {"count": 3, "n": 2, "ngram": "the ship"}, {"count": 2, "n": 3, "ngram": "a fair wind"}, {"count": 2, "n": 3, "ngram": "he placed the"}] | ngram-count list | 1231 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0549 | ratio | 619 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.8596 | score | 1231 |  |
| `readability.flesch_kincaid_grade` | 9.1158 | grade | 1231 |  |
| `readability.coleman_liau_index` | 8.1121 | grade | 1231 |  |
| `readability.automated_readability_index` | 9.7938 | grade | 1231 |  |
| `readability.smog_index` | 10.4115 | grade | 56 |  |
| `syntax.clause_marker_rate` | 9.0171 | markers/100 tokens | 1231 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5743 | markers/100 tokens | 1231 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1579 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7018 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2456 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.193 | ratio | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.614 | commas/sentence | 57 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8684 | tokens/100 tokens | 1231 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 124

Section ID: `s159`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 50 | sentences | 50 |  |
| `sentence.length.mean` | 24.04 | tokens/sentence | 50 |  |
| `sentence.length.median` | 21 | tokens/sentence | 50 |  |
| `sentence.length.stdev` | 15.8619 | tokens | 50 |  |
| `sentence.length.percentiles` | {"p10": 5.8, "p25": 12.0, "p75": 31.5, "p90": 48.0} | tokens | 50 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 7, "16-20": 7, "21-25": 6, "26-30": 7, "31-40": 5, "41+": 8, "6-10": 5} | sentences | 50 |  |
| `sentence.length.cv` | 0.6598 | ratio | 50 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 2.2727 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 54.6364 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2727 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.1527 | ratio | 22 |  |
| `lexical.token_count` | 1202 | tokens | 1202 |  |
| `lexical.type_count` | 546 | types | 546 |  |
| `lexical.type_token_ratio` | 0.4542 | ratio | 1202 |  |
| `lexical.mattr` | 0.8382 | ratio | 1202 |  |
| `lexical.mtld` | 133.7327 | tokens/factor | 1202 |  |
| `lexical.hapax_ratio` | 0.322 | ratio | 1202 |  |
| `repetition.repeated_content_word_types` | 99 | types | 641 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "ahab"}, {"count": 10, "word": "one"}, {"count": 7, "word": "compasses"}, {"count": 6, "word": "needle"}, {"count": 6, "word": "old"}, {"count": 6, "word": "said"}, {"count": 6, "word": "sun"}, {"count": 5, "word": "binnacle"}, {"count": 5, "word": "needles"}, {"count": 5, "word": "starbuck"}, {"count": 5, "word": "steel"}, {"count": 4, "word": "crew"}, {"count": 4, "word": "man"}, {"count": 4, "word": "mate"}, {"count": 4, "word": "now"}, {"count": 4, "word": "ship"}, {"count": 4, "word": "thou"}, {"count": 4, "word": "turned"}, {"count": 3, "word": "deck"}, {"count": 3, "word": "east"}] | word-count list | 641 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 46 | ngram types | 1202 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the binnacle"}, {"count": 5, "n": 2, "ngram": "the sun"}, {"count": 4, "n": 3, "ngram": "the old man"}, {"count": 4, "n": 2, "ngram": "old man"}, {"count": 4, "n": 2, "ngram": "the old"}, {"count": 3, "n": 2, "ngram": "the crew"}, {"count": 3, "n": 2, "ngram": "the deck"}, {"count": 3, "n": 2, "ngram": "the mate"}, {"count": 3, "n": 2, "ngram": "the needle"}, {"count": 3, "n": 2, "ngram": "the steel"}] | ngram-count list | 1202 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0468 | ratio | 641 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.796 | score | 1202 |  |
| `readability.flesch_kincaid_grade` | 11.4315 | grade | 1202 |  |
| `readability.coleman_liau_index` | 9.9425 | grade | 1202 |  |
| `readability.automated_readability_index` | 12.4222 | grade | 1202 |  |
| `readability.smog_index` | 12.7162 | grade | 49 |  |
| `syntax.clause_marker_rate` | 9.9002 | markers/100 tokens | 1202 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4093 | markers/100 tokens | 1202 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.14 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.68 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.02 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.18 | commas/sentence | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1631 | tokens/100 tokens | 1202 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 125

Section ID: `s160`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 101 | sentences | 101 |  |
| `sentence.length.mean` | 10.901 | tokens/sentence | 101 |  |
| `sentence.length.median` | 8 | tokens/sentence | 101 |  |
| `sentence.length.stdev` | 10.3785 | tokens | 101 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 14.0, "p90": 23.0} | tokens | 101 |  |
| `sentence.length.histogram` | {"0-5": 37, "11-15": 17, "16-20": 9, "21-25": 4, "26-30": 3, "31-40": 2, "41+": 3, "6-10": 26} | sentences | 101 |  |
| `sentence.length.cv` | 0.9521 | ratio | 101 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 3.3667 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 36.7 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7333 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.6137 | ratio | 30 |  |
| `lexical.token_count` | 1101 | tokens | 1101 |  |
| `lexical.type_count` | 501 | types | 501 |  |
| `lexical.type_token_ratio` | 0.455 | ratio | 1101 |  |
| `lexical.mattr` | 0.8187 | ratio | 1101 |  |
| `lexical.mtld` | 107.3078 | tokens/factor | 1101 |  |
| `lexical.hapax_ratio` | 0.3206 | ratio | 1101 |  |
| `repetition.repeated_content_word_types` | 85 | types | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "pip"}, {"count": 11, "word": "line"}, {"count": 11, "word": "log"}, {"count": 11, "word": "man"}, {"count": 10, "word": "sir"}, {"count": 10, "word": "thou"}, {"count": 9, "word": "now"}, {"count": 8, "word": "ye"}, {"count": 7, "word": "ahab"}, {"count": 7, "word": "reel"}, {"count": 6, "word": "boy"}, {"count": 6, "word": "come"}, {"count": 6, "word": "long"}, {"count": 6, "word": "manxman"}, {"count": 5, "word": "haul"}, {"count": 5, "word": "hold"}, {"count": 5, "word": "old"}, {"count": 5, "word": "one"}, {"count": 5, "word": "see"}, {"count": 5, "word": "thee"}] | word-count list | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 57 | ngram types | 1101 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the log"}, {"count": 5, "n": 2, "ngram": "haul in"}, {"count": 5, "n": 2, "ngram": "the reel"}, {"count": 4, "n": 2, "ngram": "log and"}, {"count": 3, "n": 3, "ngram": "log and line"}, {"count": 3, "n": 2, "ngram": "a thing"}, {"count": 3, "n": 2, "ngram": "and line"}, {"count": 3, "n": 2, "ngram": "of man"}, {"count": 3, "n": 2, "ngram": "pip pip"}, {"count": 3, "n": 2, "ngram": "the old"}] | ngram-count list | 1101 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1125 | ratio | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.1683 | score | 1101 |  |
| `readability.flesch_kincaid_grade` | 4.5337 | grade | 1101 |  |
| `readability.coleman_liau_index` | 6.4575 | grade | 1101 |  |
| `readability.automated_readability_index` | 4.0572 | grade | 1101 |  |
| `readability.smog_index` | 8.4269 | grade | 100 |  |
| `syntax.clause_marker_rate` | 8.0836 | markers/100 tokens | 1101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.1789 | markers/100 tokens | 1101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0198 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.604 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1287 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2772 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.1683 | commas/sentence | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3624 | tokens/100 tokens | 1101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 126

Section ID: `s161`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 68 | sentences | 68 |  |
| `sentence.length.mean` | 20.1176 | tokens/sentence | 68 |  |
| `sentence.length.median` | 13.5 | tokens/sentence | 68 |  |
| `sentence.length.stdev` | 21.9415 | tokens | 68 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 25.5, "p90": 42.0} | tokens | 68 |  |
| `sentence.length.histogram` | {"0-5": 14, "11-15": 8, "16-20": 10, "21-25": 2, "26-30": 4, "31-40": 6, "41+": 7, "6-10": 17} | sentences | 68 |  |
| `sentence.length.cv` | 1.0907 | ratio | 68 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.4 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 68.4 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.3814 | ratio | 20 |  |
| `lexical.token_count` | 1368 | tokens | 1368 |  |
| `lexical.type_count` | 570 | types | 570 |  |
| `lexical.type_token_ratio` | 0.4167 | ratio | 1368 |  |
| `lexical.mattr` | 0.7962 | ratio | 1368 |  |
| `lexical.mtld` | 89.3818 | tokens/factor | 1368 |  |
| `lexical.hapax_ratio` | 0.2851 | ratio | 1368 |  |
| `repetition.repeated_content_word_types` | 106 | types | 656 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "coffin"}, {"count": 9, "word": "now"}, {"count": 8, "word": "like"}, {"count": 8, "word": "old"}, {"count": 6, "word": "life-buoy"}, {"count": 6, "word": "long"}, {"count": 6, "word": "make"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "one"}, {"count": 5, "word": "said"}, {"count": 4, "word": "cask"}, {"count": 4, "word": "cry"}, {"count": 4, "word": "end"}, {"count": 4, "word": "flask"}, {"count": 4, "word": "job"}, {"count": 4, "word": "man"}, {"count": 4, "word": "sea"}, {"count": 4, "word": "seals"}, {"count": 4, "word": "wild"}, {"count": 3, "word": "cobbling"}] | word-count list | 656 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 80 | ngram types | 1368 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "make a"}, {"count": 3, "n": 3, "ngram": "a life-buoy of"}, {"count": 3, "n": 3, "ngram": "and shall i"}, {"count": 3, "n": 3, "ngram": "hand as with"}, {"count": 3, "n": 3, "ngram": "his hand as"}, {"count": 3, "n": 3, "ngram": "i don't like"}, {"count": 3, "n": 3, "ngram": "moving his hand"}, {"count": 3, "n": 3, "ngram": "sir moving his"}, {"count": 3, "n": 2, "ngram": "a coffin"}, {"count": 3, "n": 2, "ngram": "a cry"}] | ngram-count list | 1368 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0777 | ratio | 656 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.1569 | score | 1368 |  |
| `readability.flesch_kincaid_grade` | 8.5462 | grade | 1368 |  |
| `readability.coleman_liau_index` | 7.7704 | grade | 1368 |  |
| `readability.automated_readability_index` | 8.8206 | grade | 1368 |  |
| `readability.smog_index` | 10.8379 | grade | 67 |  |
| `syntax.clause_marker_rate` | 10.0146 | markers/100 tokens | 1368 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8012 | markers/100 tokens | 1368 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1176 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6029 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1176 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1324 | ratio | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5294 | commas/sentence | 68 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0234 | tokens/100 tokens | 1368 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 127

Section ID: `s162`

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
| `paragraph.dialogue_tagged_ratio` | 0.8333 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.7949 | ratio | 24 |  |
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
| `readability.flesch_reading_ease` | 81.5597 | score | 701 |  |
| `readability.flesch_kincaid_grade` | 4.3362 | grade | 701 |  |
| `readability.coleman_liau_index` | 5.9131 | grade | 701 |  |
| `readability.automated_readability_index` | 3.3007 | grade | 701 |  |
| `readability.smog_index` | 8.1112 | grade | 71 |  |
| `syntax.clause_marker_rate` | 7.9886 | markers/100 tokens | 701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.281 | markers/100 tokens | 701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0263 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6579 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2632 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.2632 | ratio | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8947 | commas/sentence | 76 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.5706 | tokens/100 tokens | 701 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 128

Section ID: `s163`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 50 | sentences | 50 |  |
| `sentence.length.mean` | 28.06 | tokens/sentence | 50 |  |
| `sentence.length.median` | 23 | tokens/sentence | 50 |  |
| `sentence.length.stdev` | 23.9511 | tokens | 50 |  |
| `sentence.length.percentiles` | {"p10": 5.9, "p25": 10.25, "p75": 35.75, "p90": 62.0} | tokens | 50 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 6, "16-20": 3, "21-25": 7, "26-30": 4, "31-40": 6, "41+": 11, "6-10": 8} | sentences | 50 |  |
| `sentence.length.cv` | 0.8536 | ratio | 50 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 2.5 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 70.15 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.2159 | ratio | 20 |  |
| `lexical.token_count` | 1403 | tokens | 1403 |  |
| `lexical.type_count` | 587 | types | 587 |  |
| `lexical.type_token_ratio` | 0.4184 | ratio | 1403 |  |
| `lexical.mattr` | 0.8269 | ratio | 1403 |  |
| `lexical.mtld` | 118.3122 | tokens/factor | 1403 |  |
| `lexical.hapax_ratio` | 0.2872 | ratio | 1403 |  |
| `repetition.repeated_content_word_types` | 113 | types | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "ship"}, {"count": 9, "word": "ahab"}, {"count": 8, "word": "boat"}, {"count": 7, "word": "captain"}, {"count": 7, "word": "now"}, {"count": 7, "word": "stranger"}, {"count": 6, "word": "boats"}, {"count": 6, "word": "missing"}, {"count": 6, "word": "must"}, {"count": 6, "word": "one"}, {"count": 6, "word": "seen"}, {"count": 5, "word": "boy"}, {"count": 5, "word": "still"}, {"count": 5, "word": "three"}, {"count": 5, "word": "time"}, {"count": 5, "word": "will"}, {"count": 4, "word": "among"}, {"count": 4, "word": "every"}, {"count": 4, "word": "heard"}, {"count": 4, "word": "old"}] | word-count list | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1403 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the stranger"}, {"count": 4, "n": 2, "ngram": "i will"}, {"count": 4, "n": 2, "ngram": "the pequod"}, {"count": 4, "n": 2, "ngram": "the ship"}, {"count": 3, "n": 3, "ngram": "the stranger captain"}, {"count": 3, "n": 2, "ngram": "among the"}, {"count": 3, "n": 2, "ngram": "had thus"}, {"count": 3, "n": 2, "ngram": "stranger captain"}, {"count": 3, "n": 2, "ngram": "the missing"}, {"count": 2, "n": 3, "ngram": "among the number"}] | ngram-count list | 1403 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0571 | ratio | 718 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.3174 | score | 1403 |  |
| `readability.flesch_kincaid_grade` | 12.3866 | grade | 1403 |  |
| `readability.coleman_liau_index` | 8.9411 | grade | 1403 |  |
| `readability.automated_readability_index` | 13.8139 | grade | 1403 |  |
| `readability.smog_index` | 12.274 | grade | 48 |  |
| `syntax.clause_marker_rate` | 10.335 | markers/100 tokens | 1403 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4191 | markers/100 tokens | 1403 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.24 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.76 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.12 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.04 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.34 | commas/sentence | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8532 | tokens/100 tokens | 1403 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 129

Section ID: `s164`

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
| `paragraph.dialogue_tagged_ratio` | 0.6364 | ratio | 11 |  |
| `dialogue.character_ratio` | 0.7955 | ratio | 11 |  |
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
| `readability.flesch_reading_ease` | 87.4413 | score | 582 |  |
| `readability.flesch_kincaid_grade` | 4.349 | grade | 582 |  |
| `readability.coleman_liau_index` | 4.7245 | grade | 582 |  |
| `readability.automated_readability_index` | 3.4167 | grade | 582 |  |
| `readability.smog_index` | 7.2594 | grade | 44 |  |
| `syntax.clause_marker_rate` | 9.4502 | markers/100 tokens | 582 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0928 | markers/100 tokens | 582 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0435 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.7391 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1087 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3261 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3913 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.1718 | tokens/100 tokens | 582 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 130

Section ID: `s165`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 43 | sentences | 43 |  |
| `sentence.length.mean` | 39.3721 | tokens/sentence | 43 |  |
| `sentence.length.median` | 34 | tokens/sentence | 43 |  |
| `sentence.length.stdev` | 29.5564 | tokens | 43 |  |
| `sentence.length.percentiles` | {"p10": 12.2, "p25": 20.0, "p75": 51.5, "p90": 62.8} | tokens | 43 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 5, "16-20": 3, "21-25": 6, "26-30": 3, "31-40": 5, "41+": 18, "6-10": 1} | sentences | 43 |  |
| `sentence.length.cv` | 0.7507 | ratio | 43 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 2.6875 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 105.8125 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0.125 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.0784 | ratio | 16 |  |
| `lexical.token_count` | 1693 | tokens | 1693 |  |
| `lexical.type_count` | 695 | types | 695 |  |
| `lexical.type_token_ratio` | 0.4105 | ratio | 1693 |  |
| `lexical.mattr` | 0.8351 | ratio | 1693 |  |
| `lexical.mtld` | 121.6716 | tokens/factor | 1693 |  |
| `lexical.hapax_ratio` | 0.2888 | ratio | 1693 |  |
| `repetition.repeated_content_word_types` | 131 | types | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "one"}, {"count": 14, "word": "seemed"}, {"count": 13, "word": "ahab"}, {"count": 12, "word": "upon"}, {"count": 11, "word": "now"}, {"count": 7, "word": "deck"}, {"count": 7, "word": "hat"}, {"count": 7, "word": "night"}, {"count": 6, "word": "day"}, {"count": 6, "word": "eyes"}, {"count": 6, "word": "man"}, {"count": 6, "word": "never"}, {"count": 6, "word": "round"}, {"count": 6, "word": "though"}, {"count": 5, "word": "ahab's"}, {"count": 5, "word": "head"}, {"count": 5, "word": "parsee"}, {"count": 5, "word": "still"}, {"count": 5, "word": "stood"}, {"count": 5, "word": "two"}] | word-count list | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1693 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "seemed to"}, {"count": 5, "n": 2, "ngram": "the deck"}, {"count": 4, "n": 2, "ngram": "now that"}, {"count": 4, "n": 2, "ngram": "the parsee"}, {"count": 3, "n": 3, "ngram": "the old man's"}, {"count": 3, "n": 3, "ngram": "upon the deck"}, {"count": 3, "n": 2, "ngram": "a single"}, {"count": 3, "n": 2, "ngram": "at times"}, {"count": 3, "n": 2, "ngram": "by night"}] | ngram-count list | 1693 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0642 | ratio | 903 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.9429 | score | 1693 |  |
| `readability.flesch_kincaid_grade` | 17.1442 | grade | 1693 |  |
| `readability.coleman_liau_index` | 9.8441 | grade | 1693 |  |
| `readability.automated_readability_index` | 19.8544 | grade | 1693 |  |
| `readability.smog_index` | 14.3487 | grade | 42 |  |
| `syntax.clause_marker_rate` | 10.6911 | markers/100 tokens | 1693 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5481 | markers/100 tokens | 1693 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.186 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6744 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0233 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.093 | ratio | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.4186 | commas/sentence | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9492 | tokens/100 tokens | 1693 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 131

Section ID: `s166`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 20 | sentences | 20 |  |
| `sentence.length.mean` | 21.4 | tokens/sentence | 20 |  |
| `sentence.length.median` | 20.5 | tokens/sentence | 20 |  |
| `sentence.length.stdev` | 13.1316 | tokens | 20 |  |
| `sentence.length.percentiles` | {"p10": 4.8, "p25": 11.25, "p75": 31.5, "p90": 38.6} | tokens | 20 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 2, "16-20": 3, "21-25": 2, "26-30": 2, "31-40": 4, "41+": 2, "6-10": 1} | sentences | 20 |  |
| `sentence.length.cv` | 0.6136 | ratio | 20 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 1.5385 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 32.9231 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6154 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.356 | ratio | 13 |  |
| `lexical.token_count` | 428 | tokens | 428 |  |
| `lexical.type_count` | 260 | types | 260 |  |
| `lexical.type_token_ratio` | 0.6075 | ratio | 428 |  |
| `lexical.mattr` | 0.8441 | ratio | 428 |  |
| `lexical.mtld` | 130.0025 | tokens/factor | 428 |  |
| `lexical.hapax_ratio` | 0.4626 | ratio | 428 |  |
| `repetition.repeated_content_word_types` | 29 | types | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 5, "word": "ye"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "ahab"}, {"count": 3, "word": "delight"}, {"count": 3, "word": "hammock"}, {"count": 3, "word": "look"}, {"count": 3, "word": "men"}, {"count": 3, "word": "pequod"}, {"count": 3, "word": "white"}, {"count": 2, "word": "bury"}, {"count": 2, "word": "cried"}, {"count": 2, "word": "forged"}, {"count": 2, "word": "god"}, {"count": 2, "word": "hast"}, {"count": 2, "word": "life"}, {"count": 2, "word": "lightning"}, {"count": 2, "word": "now"}, {"count": 2, "word": "oh"}, {"count": 2, "word": "one"}, {"count": 2, "word": "place"}] | word-count list | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7 | ngram types | 428 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 2, "n": 3, "ngram": "the white whale"}, {"count": 2, "n": 2, "ngram": "i bury"}, {"count": 2, "n": 2, "ngram": "the delight"}, {"count": 2, "n": 2, "ngram": "the hammock"}, {"count": 2, "n": 2, "ngram": "the white"}, {"count": 2, "n": 2, "ngram": "us your"}, {"count": 2, "n": 2, "ngram": "white whale"}] | ngram-count list | 428 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0579 | ratio | 242 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.6837 | score | 428 |  |
| `readability.flesch_kincaid_grade` | 10.0048 | grade | 428 |  |
| `readability.coleman_liau_index` | 9.3602 | grade | 428 |  |
| `readability.automated_readability_index` | 11.6099 | grade | 428 |  |
| `readability.smog_index` | 10.8642 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 8.8785 | markers/100 tokens | 428 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.972 | markers/100 tokens | 428 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.15 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.75 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.15 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4 | ratio | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7 | commas/sentence | 20 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6355 | tokens/100 tokens | 428 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 132

Section ID: `s167`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 74 | sentences | 74 |  |
| `sentence.length.mean` | 21.7703 | tokens/sentence | 74 |  |
| `sentence.length.median` | 15 | tokens/sentence | 74 |  |
| `sentence.length.stdev` | 18.9463 | tokens | 74 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 10.0, "p75": 29.75, "p90": 46.4} | tokens | 74 |  |
| `sentence.length.histogram` | {"0-5": 12, "11-15": 18, "16-20": 6, "21-25": 8, "26-30": 5, "31-40": 7, "41+": 10, "6-10": 8} | sentences | 74 |  |
| `sentence.length.cv` | 0.8703 | ratio | 74 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.7 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 80.55 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.35 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.6281 | ratio | 20 |  |
| `lexical.token_count` | 1611 | tokens | 1611 |  |
| `lexical.type_count` | 673 | types | 673 |  |
| `lexical.type_token_ratio` | 0.4178 | ratio | 1611 |  |
| `lexical.mattr` | 0.7988 | ratio | 1611 |  |
| `lexical.mtld` | 82.962 | tokens/factor | 1611 |  |
| `lexical.hapax_ratio` | 0.2967 | ratio | 1611 |  |
| `repetition.repeated_content_word_types` | 119 | types | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "old"}, {"count": 12, "word": "ahab"}, {"count": 11, "word": "forty"}, {"count": 10, "word": "starbuck"}, {"count": 9, "word": "away"}, {"count": 9, "word": "one"}, {"count": 9, "word": "years"}, {"count": 8, "word": "sea"}, {"count": 7, "word": "air"}, {"count": 7, "word": "mild"}, {"count": 6, "word": "aye"}, {"count": 6, "word": "god"}, {"count": 6, "word": "heart"}, {"count": 6, "word": "let"}, {"count": 6, "word": "see"}, {"count": 6, "word": "sky"}, {"count": 6, "word": "wife"}, {"count": 5, "word": "last"}, {"count": 5, "word": "man"}, {"count": 5, "word": "oh"}] | word-count list | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 80 | ngram types | 1611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "forty years"}, {"count": 4, "n": 2, "ngram": "a mild"}, {"count": 4, "n": 2, "ngram": "let us"}, {"count": 4, "n": 2, "ngram": "my captain"}, {"count": 4, "n": 2, "ngram": "wife and"}, {"count": 3, "n": 3, "ngram": "for forty years"}, {"count": 3, "n": 3, "ngram": "wife and child"}, {"count": 3, "n": 2, "ngram": "and child"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "even as"}] | ngram-count list | 1611 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0909 | ratio | 858 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 70.0601 | score | 1611 |  |
| `readability.flesch_kincaid_grade` | 8.9698 | grade | 1611 |  |
| `readability.coleman_liau_index` | 7.5686 | grade | 1611 |  |
| `readability.automated_readability_index` | 9.3974 | grade | 1611 |  |
| `readability.smog_index` | 10.1735 | grade | 73 |  |
| `syntax.clause_marker_rate` | 10.4283 | markers/100 tokens | 1611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9106 | markers/100 tokens | 1611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0811 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6486 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1622 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.4595 | ratio | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2297 | commas/sentence | 74 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4277 | tokens/100 tokens | 1611 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 133

Section ID: `s168`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 143 | sentences | 143 |  |
| `sentence.length.mean` | 24.7692 | tokens/sentence | 143 |  |
| `sentence.length.median` | 18 | tokens/sentence | 143 |  |
| `sentence.length.stdev` | 21.8794 | tokens | 143 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 8.0, "p75": 34.0, "p90": 53.8} | tokens | 143 |  |
| `sentence.length.histogram` | {"0-5": 24, "11-15": 16, "16-20": 17, "21-25": 13, "26-30": 10, "31-40": 14, "41+": 28, "6-10": 21} | sentences | 143 |  |
| `sentence.length.cv` | 0.8833 | ratio | 143 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 2.75 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 68.1154 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4423 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.1643 | ratio | 52 |  |
| `lexical.token_count` | 3542 | tokens | 3542 |  |
| `lexical.type_count` | 1232 | types | 1232 |  |
| `lexical.type_token_ratio` | 0.3478 | ratio | 3542 |  |
| `lexical.mattr` | 0.8284 | ratio | 3542 |  |
| `lexical.mtld` | 119.837 | tokens/factor | 3542 |  |
| `lexical.hapax_ratio` | 0.2357 | ratio | 3542 |  |
| `repetition.repeated_content_word_types` | 308 | types | 1920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "now"}, {"count": 18, "word": "ahab"}, {"count": 18, "word": "whale"}, {"count": 17, "word": "boat"}, {"count": 16, "word": "white"}, {"count": 14, "word": "one"}, {"count": 13, "word": "sea"}, {"count": 13, "word": "still"}, {"count": 12, "word": "head"}, {"count": 11, "word": "like"}, {"count": 11, "word": "sir"}, {"count": 10, "word": "boats"}, {"count": 10, "word": "long"}, {"count": 9, "word": "moby"}, {"count": 9, "word": "seemed"}, {"count": 9, "word": "whale's"}, {"count": 8, "word": "air"}, {"count": 8, "word": "man"}, {"count": 8, "word": "men"}, {"count": 8, "word": "see"}] | word-count list | 1920 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 179 | ngram types | 3542 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the sea"}, {"count": 10, "n": 2, "ngram": "the white"}, {"count": 8, "n": 2, "ngram": "the boat"}, {"count": 7, "n": 2, "ngram": "moby dick"}, {"count": 7, "n": 2, "ngram": "the whale"}, {"count": 7, "n": 2, "ngram": "the whale's"}, {"count": 6, "n": 3, "ngram": "there she blows"}, {"count": 6, "n": 2, "ngram": "she blows"}, {"count": 6, "n": 2, "ngram": "the air"}, {"count": 5, "n": 3, "ngram": "she blows there"}] | ngram-count list | 3542 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0474 | ratio | 1920 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.7401 | score | 3542 |  |
| `readability.flesch_kincaid_grade` | 11.1674 | grade | 3542 |  |
| `readability.coleman_liau_index` | 9.5863 | grade | 3542 |  |
| `readability.automated_readability_index` | 12.4091 | grade | 3542 |  |
| `readability.smog_index` | 12.091 | grade | 141 |  |
| `syntax.clause_marker_rate` | 8.978 | markers/100 tokens | 3542 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5291 | markers/100 tokens | 3542 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1119 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5455 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0839 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3077 | ratio | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2867 | commas/sentence | 143 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1457 | tokens/100 tokens | 3542 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 134

Section ID: `s169`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 125 | sentences | 125 |  |
| `sentence.length.mean` | 26.568 | tokens/sentence | 125 |  |
| `sentence.length.median` | 19 | tokens/sentence | 125 |  |
| `sentence.length.stdev` | 25.2379 | tokens | 125 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 10.0, "p75": 36.0, "p90": 54.0} | tokens | 125 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 20, "16-20": 14, "21-25": 10, "26-30": 5, "31-40": 15, "41+": 26, "6-10": 18} | sentences | 125 |  |
| `sentence.length.cv` | 0.9499 | ratio | 125 |  |
| `paragraph.count` | 48 | paragraphs | 48 |  |
| `paragraph.sentence_count.mean` | 2.6042 | sentences/paragraph | 48 |  |
| `paragraph.word_count.mean` | 69.1875 | tokens/paragraph | 48 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5833 | ratio | 48 |  |
| `dialogue.character_ratio` | 0.2681 | ratio | 48 |  |
| `lexical.token_count` | 3321 | tokens | 3321 |  |
| `lexical.type_count` | 1201 | types | 1201 |  |
| `lexical.type_token_ratio` | 0.3616 | ratio | 3321 |  |
| `lexical.mattr` | 0.8266 | ratio | 3321 |  |
| `lexical.mtld` | 119.5759 | tokens/factor | 3321 |  |
| `lexical.hapax_ratio` | 0.252 | ratio | 3321 |  |
| `repetition.repeated_content_word_types` | 273 | types | 1750 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "ahab"}, {"count": 18, "word": "one"}, {"count": 18, "word": "whale"}, {"count": 15, "word": "men"}, {"count": 12, "word": "boats"}, {"count": 12, "word": "now"}, {"count": 11, "word": "like"}, {"count": 10, "word": "sea"}, {"count": 10, "word": "stubb"}, {"count": 10, "word": "will"}, {"count": 10, "word": "ye"}, {"count": 9, "word": "aye"}, {"count": 9, "word": "cried"}, {"count": 9, "word": "gone"}, {"count": 9, "word": "old"}, {"count": 8, "word": "line"}, {"count": 8, "word": "man"}, {"count": 8, "word": "white"}, {"count": 7, "word": "ahab's"}, {"count": 7, "word": "boat"}] | word-count list | 1750 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 158 | ngram types | 3321 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the sea"}, {"count": 7, "n": 2, "ngram": "the white"}, {"count": 7, "n": 2, "ngram": "white whale"}, {"count": 6, "n": 3, "ngram": "the white whale"}, {"count": 6, "n": 2, "ngram": "the boats"}, {"count": 6, "n": 2, "ngram": "the whale"}, {"count": 5, "n": 2, "ngram": "moby dick"}, {"count": 5, "n": 2, "ngram": "the men"}, {"count": 5, "n": 2, "ngram": "the parsee"}, {"count": 4, "n": 2, "ngram": "among the"}] | ngram-count list | 3321 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0469 | ratio | 1750 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.8663 | score | 3321 |  |
| `readability.flesch_kincaid_grade` | 11.3378 | grade | 3321 |  |
| `readability.coleman_liau_index` | 8.7625 | grade | 3321 |  |
| `readability.automated_readability_index` | 12.6232 | grade | 3321 |  |
| `readability.smog_index` | 11.4508 | grade | 123 |  |
| `syntax.clause_marker_rate` | 10.4185 | markers/100 tokens | 3321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3662 | markers/100 tokens | 3321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.136 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.552 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.128 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.28 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.384 | commas/sentence | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2948 | tokens/100 tokens | 3321 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER 135

Section ID: `s170`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 243 | sentences | 243 |  |
| `sentence.length.mean` | 19.7243 | tokens/sentence | 243 |  |
| `sentence.length.median` | 13 | tokens/sentence | 243 |  |
| `sentence.length.stdev` | 18.887 | tokens | 243 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 27.5, "p90": 43.6} | tokens | 243 |  |
| `sentence.length.histogram` | {"0-5": 47, "11-15": 43, "16-20": 24, "21-25": 11, "26-30": 15, "31-40": 20, "41+": 32, "6-10": 51} | sentences | 243 |  |
| `sentence.length.cv` | 0.9576 | ratio | 243 |  |
| `paragraph.count` | 67 | paragraphs | 67 |  |
| `paragraph.sentence_count.mean` | 3.6269 | sentences/paragraph | 67 |  |
| `paragraph.word_count.mean` | 71.5373 | tokens/paragraph | 67 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5224 | ratio | 67 |  |
| `dialogue.character_ratio` | 0.4292 | ratio | 67 |  |
| `lexical.token_count` | 4793 | tokens | 4793 |  |
| `lexical.type_count` | 1460 | types | 1460 |  |
| `lexical.type_token_ratio` | 0.3046 | ratio | 4793 |  |
| `lexical.mattr` | 0.8205 | ratio | 4793 |  |
| `lexical.mtld` | 113.3262 | tokens/factor | 4793 |  |
| `lexical.hapax_ratio` | 0.1959 | ratio | 4793 |  |
| `repetition.repeated_content_word_types` | 415 | types | 2597 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 31, "word": "ahab"}, {"count": 31, "word": "now"}, {"count": 27, "word": "whale"}, {"count": 21, "word": "boat"}, {"count": 20, "word": "ship"}, {"count": 19, "word": "one"}, {"count": 19, "word": "upon"}, {"count": 18, "word": "oh"}, {"count": 18, "word": "ye"}, {"count": 17, "word": "aye"}, {"count": 17, "word": "last"}, {"count": 17, "word": "thou"}, {"count": 16, "word": "yet"}, {"count": 14, "word": "round"}, {"count": 13, "word": "sea"}, {"count": 13, "word": "thee"}, {"count": 12, "word": "starbuck"}, {"count": 11, "word": "like"}, {"count": 11, "word": "sharks"}, {"count": 10, "word": "day"}] | word-count list | 2597 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 242 | ngram types | 4793 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "the whale"}, {"count": 11, "n": 2, "ngram": "the sea"}, {"count": 10, "n": 2, "ngram": "the boat"}, {"count": 10, "n": 2, "ngram": "the ship"}, {"count": 7, "n": 2, "ngram": "the last"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "and now"}, {"count": 6, "n": 2, "ngram": "and yet"}, {"count": 6, "n": 2, "ngram": "the white"}, {"count": 6, "n": 2, "ngram": "the wind"}] | ngram-count list | 4793 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0735 | ratio | 2597 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.9366 | score | 4793 |  |
| `readability.flesch_kincaid_grade` | 8.1663 | grade | 4793 |  |
| `readability.coleman_liau_index` | 7.9676 | grade | 4793 |  |
| `readability.automated_readability_index` | 8.7445 | grade | 4793 |  |
| `readability.smog_index` | 9.6499 | grade | 241 |  |
| `syntax.clause_marker_rate` | 10.1398 | markers/100 tokens | 4793 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9224 | markers/100 tokens | 4793 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.07 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5226 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1152 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.3663 | ratio | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8313 | commas/sentence | 243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0641 | tokens/100 tokens | 4793 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: ETYMOLOGY

Section ID: `s171`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 265 | sentences | 265 |  |
| `sentence.length.mean` | 13.6075 | tokens/sentence | 265 |  |
| `sentence.length.median` | 8 | tokens/sentence | 265 |  |
| `sentence.length.stdev` | 14.6812 | tokens | 265 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 20.0, "p90": 35.0} | tokens | 265 |  |
| `sentence.length.histogram` | {"0-5": 112, "11-15": 24, "16-20": 23, "21-25": 17, "26-30": 16, "31-40": 18, "41+": 14, "6-10": 41} | sentences | 265 |  |
| `sentence.length.cv` | 1.0789 | ratio | 265 |  |
| `paragraph.count` | 91 | paragraphs | 91 |  |
| `paragraph.sentence_count.mean` | 2.9121 | sentences/paragraph | 91 |  |
| `paragraph.word_count.mean` | 39.6264 | tokens/paragraph | 91 |  |
| `paragraph.dialogue_tagged_ratio` | 0.9121 | ratio | 91 |  |
| `dialogue.character_ratio` | 0.7058 | ratio | 91 |  |
| `lexical.token_count` | 3606 | tokens | 3606 |  |
| `lexical.type_count` | 1406 | types | 1406 |  |
| `lexical.type_token_ratio` | 0.3899 | ratio | 3606 |  |
| `lexical.mattr` | 0.8199 | ratio | 3606 |  |
| `lexical.mtld` | 118.2035 | tokens/factor | 3606 |  |
| `lexical.hapax_ratio` | 0.2801 | ratio | 3606 |  |
| `repetition.repeated_content_word_types` | 303 | types | 1958 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 63, "word": "whale"}, {"count": 21, "word": "whales"}, {"count": 17, "word": "sea"}, {"count": 14, "word": "great"}, {"count": 14, "word": "one"}, {"count": 13, "word": "leviathan"}, {"count": 11, "word": "saw"}, {"count": 10, "word": "ocean"}, {"count": 9, "word": "sir"}, {"count": 9, "word": "will"}, {"count": 8, "word": "like"}, {"count": 8, "word": "nantucket"}, {"count": 7, "word": "every"}, {"count": 7, "word": "sperm"}, {"count": 7, "word": "take"}, {"count": 7, "word": "voyage"}, {"count": 7, "word": "water"}, {"count": 6, "word": "head"}, {"count": 6, "word": "king"}, {"count": 6, "word": "near"}] | word-count list | 1958 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 165 | ngram types | 3606 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 20, "n": 2, "ngram": "the whale"}, {"count": 13, "n": 2, "ngram": "a whale"}, {"count": 9, "n": 2, "ngram": "the sea"}, {"count": 8, "n": 3, "ngram": "of the whale"}, {"count": 7, "n": 2, "ngram": "whale is"}, {"count": 6, "n": 2, "ngram": "sperm whale"}, {"count": 6, "n": 2, "ngram": "whale in"}, {"count": 5, "n": 3, "ngram": "of a whale"}, {"count": 5, "n": 3, "ngram": "the whale is"}, {"count": 5, "n": 2, "ngram": "a d"}] | ngram-count list | 3606 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0516 | ratio | 1958 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.6418 | score | 3587 |  |
| `readability.flesch_kincaid_grade` | 7.1391 | grade | 3587 |  |
| `readability.coleman_liau_index` | 8.622 | grade | 3587 |  |
| `readability.automated_readability_index` | 6.7894 | grade | 3587 |  |
| `readability.smog_index` | 10.0895 | grade | 258 |  |
| `syntax.clause_marker_rate` | 8.264 | markers/100 tokens | 3606 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3278 | markers/100 tokens | 3606 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0755 | ratio | 265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6604 | ratio | 265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0189 | ratio | 265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.083 | ratio | 265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0642 | commas/sentence | 265 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8874 | tokens/100 tokens | 3606 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
