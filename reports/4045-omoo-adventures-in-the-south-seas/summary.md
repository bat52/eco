# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `6ff91cabee0903a72d6ac86c160740839c54e00bbd9a9a1d54dcdfe830468c35`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:22:08Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Omoo: Adventures in the South Seas

- Document ID: `doc-98ba5ec0d53b`
- Author: Herman Melville
- Source: `4045.txt`
- Sections: 3
- Paragraphs: 1785
- Tokens: 102243

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4519 | sentences | 4519 |  |
| `sentence.length.mean` | 22.6251 | tokens/sentence | 4519 |  |
| `sentence.length.median` | 21 | tokens/sentence | 4519 |  |
| `sentence.length.stdev` | 12.9532 | tokens | 4519 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 13.0, "p75": 30.0, "p90": 40.0} | tokens | 4519 |  |
| `sentence.length.histogram` | {"0-5": 315, "11-15": 573, "16-20": 740, "21-25": 715, "26-30": 548, "31-40": 691, "41+": 412, "6-10": 525} | sentences | 4519 |  |
| `sentence.length.cv` | 0.5725 | ratio | 4519 |  |
| `paragraph.count` | 1785 | paragraphs | 1785 |  |
| `paragraph.sentence_count.mean` | 2.5317 | sentences/paragraph | 1785 |  |
| `paragraph.word_count.mean` | 57.279 | tokens/paragraph | 1785 |  |
| `paragraph.dialogue_tagged_ratio` | 0.107 | ratio | 1785 |  |
| `dialogue.character_ratio` | 0.0492 | ratio | 1785 |  |
| `lexical.token_count` | 102243 | tokens | 102243 |  |
| `lexical.type_count` | 11153 | types | 11153 |  |
| `lexical.type_token_ratio` | 0.1091 | ratio | 102243 |  |
| `lexical.mattr` | 0.8281 | ratio | 102243 |  |
| `lexical.mtld` | 120.3705 | tokens/factor | 102243 |  |
| `lexical.hapax_ratio` | 0.0521 | ratio | 102243 |  |
| `repetition.repeated_content_word_types` | 5677 | types | 50889 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 446, "word": "one"}, {"count": 435, "word": "upon"}, {"count": 377, "word": "us"}, {"count": 239, "word": "now"}, {"count": 232, "word": "old"}, {"count": 213, "word": "long"}, {"count": 206, "word": "like"}, {"count": 191, "word": "time"}, {"count": 190, "word": "little"}, {"count": 182, "word": "doctor"}, {"count": 177, "word": "two"}, {"count": 171, "word": "men"}, {"count": 169, "word": "chapter"}, {"count": 154, "word": "made"}, {"count": 149, "word": "among"}, {"count": 149, "word": "came"}, {"count": 149, "word": "man"}, {"count": 147, "word": "round"}, {"count": 143, "word": "island"}, {"count": 140, "word": "captain"}] | word-count list | 50889 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 14552 | ngram types | 102243 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 132, "n": 2, "ngram": "the doctor"}, {"count": 126, "n": 2, "ngram": "upon the"}, {"count": 107, "n": 2, "ngram": "one of"}, {"count": 101, "n": 2, "ngram": "the island"}, {"count": 90, "n": 2, "ngram": "the natives"}, {"count": 89, "n": 2, "ngram": "at last"}, {"count": 83, "n": 2, "ngram": "the ship"}, {"count": 79, "n": 2, "ngram": "among the"}, {"count": 78, "n": 2, "ngram": "the first"}, {"count": 72, "n": 2, "ngram": "the rest"}] | ngram-count list | 102243 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0234 | ratio | 50889 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.848 | score | 102233 |  |
| `readability.flesch_kincaid_grade` | 10.9406 | grade | 102233 |  |
| `readability.coleman_liau_index` | 9.3823 | grade | 102233 |  |
| `readability.automated_readability_index` | 11.3386 | grade | 102233 |  |
| `readability.smog_index` | 12.5914 | grade | 4417 |  |
| `syntax.clause_marker_rate` | 8.7654 | markers/100 tokens | 102243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4574 | markers/100 tokens | 102243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.175 | ratio | 4519 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1522 | ratio | 4519 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0208 | ratio | 4519 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0467 | ratio | 4519 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1215 | commas/sentence | 4519 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4055 | tokens/100 tokens | 102243 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 84 | sentences | 84 |  |
| `sentence.length.mean` | 6.9524 | tokens/sentence | 84 |  |
| `sentence.length.median` | 7 | tokens/sentence | 84 |  |
| `sentence.length.stdev` | 2.8111 | tokens | 84 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 5.0, "p75": 9.0, "p90": 10.0} | tokens | 84 |  |
| `sentence.length.histogram` | {"0-5": 23, "11-15": 5, "16-20": 1, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 55} | sentences | 84 |  |
| `sentence.length.cv` | 0.4043 | ratio | 84 |  |
| `paragraph.count` | 6 | paragraphs | 6 |  |
| `paragraph.sentence_count.mean` | 14 | sentences/paragraph | 6 |  |
| `paragraph.word_count.mean` | 97.3333 | tokens/paragraph | 6 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 6 |  |
| `dialogue.character_ratio` | 0 | ratio | 6 |  |
| `lexical.token_count` | 584 | tokens | 584 |  |
| `lexical.type_count` | 306 | types | 306 |  |
| `lexical.type_token_ratio` | 0.524 | ratio | 584 |  |
| `lexical.mattr` | 0.7428 | ratio | 584 |  |
| `lexical.mtld` | 57.3931 | tokens/factor | 584 |  |
| `lexical.hapax_ratio` | 0.4144 | ratio | 584 |  |
| `repetition.repeated_content_word_types` | 42 | types | 402 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 82, "word": "chapter"}, {"count": 5, "word": "us"}, {"count": 4, "word": "polynesia"}, {"count": 4, "word": "tahiti"}, {"count": 4, "word": "visit"}, {"count": 3, "word": "account"}, {"count": 3, "word": "calabooza"}, {"count": 3, "word": "doctor"}, {"count": 3, "word": "happened"}, {"count": 3, "word": "reception"}, {"count": 3, "word": "taloo"}, {"count": 2, "word": "aboard"}, {"count": 2, "word": "consul"}, {"count": 2, "word": "court"}, {"count": 2, "word": "crew"}, {"count": 2, "word": "departure"}, {"count": 2, "word": "dominica"}, {"count": 2, "word": "french"}, {"count": 2, "word": "ghost"}, {"count": 2, "word": "ii"}] | word-count list | 402 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 40 | ngram types | 584 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "in polynesia"}, {"count": 3, "n": 3, "ngram": "account of the"}, {"count": 3, "n": 3, "ngram": "in polynesia chapter"}, {"count": 3, "n": 2, "ngram": "account of"}, {"count": 3, "n": 2, "ngram": "polynesia chapter"}, {"count": 3, "n": 2, "ngram": "tahiti chapter"}, {"count": 3, "n": 2, "ngram": "what happened"}, {"count": 2, "n": 3, "ngram": "la dominica chapter"}, {"count": 2, "n": 3, "ngram": "of the crew"}, {"count": 2, "n": 3, "ngram": "proceedings of the"}] | ngram-count list | 584 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.2363 | ratio | 402 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 67.5064 | score | 584 |  |
| `readability.flesch_kincaid_grade` | 5.68 | grade | 584 |  |
| `readability.coleman_liau_index` | 9.2334 | grade | 584 |  |
| `readability.automated_readability_index` | 5.5259 | grade | 584 |  |
| `readability.smog_index` | 8.271 | grade | 79 |  |
| `syntax.clause_marker_rate` | 2.226 | markers/100 tokens | 584 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0.5137 | markers/100 tokens | 584 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0238 | ratio | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5238 | ratio | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.0238 | commas/sentence | 84 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 584 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PART I

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2176 | sentences | 2176 |  |
| `sentence.length.mean` | 22.7886 | tokens/sentence | 2176 |  |
| `sentence.length.median` | 21 | tokens/sentence | 2176 |  |
| `sentence.length.stdev` | 12.4827 | tokens | 2176 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 14.0, "p75": 30.0, "p90": 40.0} | tokens | 2176 |  |
| `sentence.length.histogram` | {"0-5": 145, "11-15": 280, "16-20": 349, "21-25": 353, "26-30": 285, "31-40": 334, "41+": 201, "6-10": 229} | sentences | 2176 |  |
| `sentence.length.cv` | 0.5478 | ratio | 2176 |  |
| `paragraph.count` | 865 | paragraphs | 865 |  |
| `paragraph.sentence_count.mean` | 2.5156 | sentences/paragraph | 865 |  |
| `paragraph.word_count.mean` | 57.3272 | tokens/paragraph | 865 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1272 | ratio | 865 |  |
| `dialogue.character_ratio` | 0.0567 | ratio | 865 |  |
| `lexical.token_count` | 49588 | tokens | 49588 |  |
| `lexical.type_count` | 7074 | types | 7074 |  |
| `lexical.type_token_ratio` | 0.1427 | ratio | 49588 |  |
| `lexical.mattr` | 0.8273 | ratio | 49588 |  |
| `lexical.mtld` | 117.0549 | tokens/factor | 49588 |  |
| `lexical.hapax_ratio` | 0.0778 | ratio | 49588 |  |
| `repetition.repeated_content_word_types` | 3077 | types | 24265 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 211, "word": "one"}, {"count": 183, "word": "upon"}, {"count": 160, "word": "us"}, {"count": 129, "word": "men"}, {"count": 127, "word": "now"}, {"count": 107, "word": "little"}, {"count": 107, "word": "time"}, {"count": 104, "word": "like"}, {"count": 100, "word": "long"}, {"count": 99, "word": "old"}, {"count": 98, "word": "captain"}, {"count": 98, "word": "two"}, {"count": 96, "word": "ship"}, {"count": 86, "word": "man"}, {"count": 84, "word": "mate"}, {"count": 83, "word": "made"}, {"count": 78, "word": "came"}, {"count": 77, "word": "deck"}, {"count": 77, "word": "nothing"}, {"count": 74, "word": "among"}] | word-count list | 24265 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6004 | ngram types | 49588 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 68, "n": 2, "ngram": "the mate"}, {"count": 68, "n": 2, "ngram": "the ship"}, {"count": 61, "n": 2, "ngram": "the men"}, {"count": 54, "n": 2, "ngram": "the consul"}, {"count": 53, "n": 2, "ngram": "upon the"}, {"count": 50, "n": 2, "ngram": "one of"}, {"count": 46, "n": 2, "ngram": "the rest"}, {"count": 45, "n": 2, "ngram": "the captain"}, {"count": 43, "n": 2, "ngram": "the first"}, {"count": 42, "n": 2, "ngram": "the forecastle"}] | ngram-count list | 49588 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0223 | ratio | 24265 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.7745 | score | 49583 |  |
| `readability.flesch_kincaid_grade` | 10.7077 | grade | 49583 |  |
| `readability.coleman_liau_index` | 9.0125 | grade | 49583 |  |
| `readability.automated_readability_index` | 11.108 | grade | 49583 |  |
| `readability.smog_index` | 12.286 | grade | 2129 |  |
| `syntax.clause_marker_rate` | 9.0022 | markers/100 tokens | 49588 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6057 | markers/100 tokens | 49588 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1852 | ratio | 2176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1953 | ratio | 2176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.028 | ratio | 2176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0501 | ratio | 2176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1687 | commas/sentence | 2176 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3753 | tokens/100 tokens | 49588 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PART II

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2259 | sentences | 2259 |  |
| `sentence.length.mean` | 23.0505 | tokens/sentence | 2259 |  |
| `sentence.length.median` | 21 | tokens/sentence | 2259 |  |
| `sentence.length.stdev` | 13.2634 | tokens | 2259 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 14.0, "p75": 31.0, "p90": 40.0} | tokens | 2259 |  |
| `sentence.length.histogram` | {"0-5": 147, "11-15": 288, "16-20": 390, "21-25": 362, "26-30": 263, "31-40": 357, "41+": 211, "6-10": 241} | sentences | 2259 |  |
| `sentence.length.cv` | 0.5754 | ratio | 2259 |  |
| `paragraph.count` | 914 | paragraphs | 914 |  |
| `paragraph.sentence_count.mean` | 2.4716 | sentences/paragraph | 914 |  |
| `paragraph.word_count.mean` | 56.9705 | tokens/paragraph | 914 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0886 | ratio | 914 |  |
| `dialogue.character_ratio` | 0.0428 | ratio | 914 |  |
| `lexical.token_count` | 52071 | tokens | 52071 |  |
| `lexical.type_count` | 7954 | types | 7954 |  |
| `lexical.type_token_ratio` | 0.1528 | ratio | 52071 |  |
| `lexical.mattr` | 0.8298 | ratio | 52071 |  |
| `lexical.mtld` | 125.1199 | tokens/factor | 52071 |  |
| `lexical.hapax_ratio` | 0.0834 | ratio | 52071 |  |
| `repetition.repeated_content_word_types` | 3479 | types | 26222 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 252, "word": "upon"}, {"count": 233, "word": "one"}, {"count": 212, "word": "us"}, {"count": 131, "word": "old"}, {"count": 112, "word": "now"}, {"count": 111, "word": "long"}, {"count": 109, "word": "doctor"}, {"count": 102, "word": "like"}, {"count": 85, "word": "island"}, {"count": 84, "word": "time"}, {"count": 81, "word": "little"}, {"count": 78, "word": "two"}, {"count": 76, "word": "natives"}, {"count": 75, "word": "among"}, {"count": 74, "word": "round"}, {"count": 72, "word": "last"}, {"count": 71, "word": "came"}, {"count": 71, "word": "made"}, {"count": 68, "word": "good"}, {"count": 67, "word": "away"}] | word-count list | 26222 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6119 | ngram types | 52071 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 97, "n": 2, "ngram": "the doctor"}, {"count": 73, "n": 2, "ngram": "upon the"}, {"count": 59, "n": 2, "ngram": "the island"}, {"count": 58, "n": 2, "ngram": "at last"}, {"count": 57, "n": 2, "ngram": "the natives"}, {"count": 56, "n": 2, "ngram": "one of"}, {"count": 44, "n": 2, "ngram": "among the"}, {"count": 36, "n": 2, "ngram": "the old"}, {"count": 35, "n": 2, "ngram": "the first"}, {"count": 34, "n": 2, "ngram": "long ghost"}] | ngram-count list | 52071 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0212 | ratio | 26222 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.5251 | score | 52066 |  |
| `readability.flesch_kincaid_grade` | 11.3675 | grade | 52066 |  |
| `readability.coleman_liau_index` | 9.7356 | grade | 52066 |  |
| `readability.automated_readability_index` | 11.8106 | grade | 52066 |  |
| `readability.smog_index` | 12.9895 | grade | 2210 |  |
| `syntax.clause_marker_rate` | 8.6132 | markers/100 tokens | 52071 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3493 | markers/100 tokens | 52071 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1709 | ratio | 2259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1957 | ratio | 2259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0146 | ratio | 2259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0452 | ratio | 2259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1541 | commas/sentence | 2259 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4499 | tokens/100 tokens | 52071 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
