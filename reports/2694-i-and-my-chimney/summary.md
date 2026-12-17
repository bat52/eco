# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `c0fff0f9792da67c5a2cfbf941447481015cfec7ed604bd00f675bf4df9105fe`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:21:38Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## I and My Chimney

- Document ID: `doc-5454617e38fe`
- Author: Herman Melville
- Source: `2694.txt`
- Sections: 1
- Paragraphs: 167
- Tokens: 11425

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 498 | sentences | 498 |  |
| `sentence.length.mean` | 22.9418 | tokens/sentence | 498 |  |
| `sentence.length.median` | 17 | tokens/sentence | 498 |  |
| `sentence.length.stdev` | 21.592 | tokens | 498 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 29.0, "p90": 45.3} | tokens | 498 |  |
| `sentence.length.histogram` | {"0-5": 42, "11-15": 87, "16-20": 73, "21-25": 54, "26-30": 30, "31-40": 56, "41+": 65, "6-10": 91} | sentences | 498 |  |
| `sentence.length.cv` | 0.9412 | ratio | 498 |  |
| `paragraph.count` | 167 | paragraphs | 167 |  |
| `paragraph.sentence_count.mean` | 2.982 | sentences/paragraph | 167 |  |
| `paragraph.word_count.mean` | 68.4132 | tokens/paragraph | 167 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4072 | ratio | 167 |  |
| `dialogue.character_ratio` | 0.1417 | ratio | 167 |  |
| `lexical.token_count` | 11425 | tokens | 11425 |  |
| `lexical.type_count` | 2718 | types | 2718 |  |
| `lexical.type_token_ratio` | 0.2379 | ratio | 11425 |  |
| `lexical.mattr` | 0.8137 | ratio | 11425 |  |
| `lexical.mtld` | 93.7783 | tokens/factor | 11425 |  |
| `lexical.hapax_ratio` | 0.1551 | ratio | 11425 |  |
| `repetition.repeated_content_word_types` | 825 | types | 5510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 153, "word": "chimney"}, {"count": 68, "word": "old"}, {"count": 64, "word": "wife"}, {"count": 51, "word": "one"}, {"count": 35, "word": "mr"}, {"count": 35, "word": "upon"}, {"count": 34, "word": "house"}, {"count": 33, "word": "said"}, {"count": 33, "word": "scribe"}, {"count": 33, "word": "secret"}, {"count": 30, "word": "will"}, {"count": 29, "word": "like"}, {"count": 26, "word": "sir"}, {"count": 25, "word": "closet"}, {"count": 24, "word": "now"}, {"count": 24, "word": "say"}, {"count": 24, "word": "way"}, {"count": 23, "word": "feet"}, {"count": 23, "word": "little"}, {"count": 19, "word": "must"}] | word-count list | 5510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 846 | ngram types | 11425 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 59, "n": 2, "ngram": "my chimney"}, {"count": 52, "n": 2, "ngram": "the chimney"}, {"count": 36, "n": 2, "ngram": "my wife"}, {"count": 32, "n": 2, "ngram": "mr scribe"}, {"count": 22, "n": 2, "ngram": "secret closet"}, {"count": 21, "n": 3, "ngram": "and my chimney"}, {"count": 20, "n": 2, "ngram": "said i"}, {"count": 18, "n": 2, "ngram": "the house"}, {"count": 16, "n": 2, "ngram": "sort of"}, {"count": 14, "n": 2, "ngram": "chimney is"}] | ngram-count list | 11425 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0726 | ratio | 5510 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.8975 | score | 11424 |  |
| `readability.flesch_kincaid_grade` | 10.7444 | grade | 11424 |  |
| `readability.coleman_liau_index` | 8.8207 | grade | 11424 |  |
| `readability.automated_readability_index` | 11.0534 | grade | 11424 |  |
| `readability.smog_index` | 12.3494 | grade | 486 |  |
| `syntax.clause_marker_rate` | 9.6543 | markers/100 tokens | 11425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.105 | markers/100 tokens | 11425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1104 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3193 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1104 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0361 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7048 | commas/sentence | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3829 | tokens/100 tokens | 11425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 498 | sentences | 498 |  |
| `sentence.length.mean` | 22.9418 | tokens/sentence | 498 |  |
| `sentence.length.median` | 17 | tokens/sentence | 498 |  |
| `sentence.length.stdev` | 21.592 | tokens | 498 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 29.0, "p90": 45.3} | tokens | 498 |  |
| `sentence.length.histogram` | {"0-5": 42, "11-15": 87, "16-20": 73, "21-25": 54, "26-30": 30, "31-40": 56, "41+": 65, "6-10": 91} | sentences | 498 |  |
| `sentence.length.cv` | 0.9412 | ratio | 498 |  |
| `paragraph.count` | 167 | paragraphs | 167 |  |
| `paragraph.sentence_count.mean` | 2.982 | sentences/paragraph | 167 |  |
| `paragraph.word_count.mean` | 68.4132 | tokens/paragraph | 167 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4072 | ratio | 167 |  |
| `dialogue.character_ratio` | 0.1417 | ratio | 167 |  |
| `lexical.token_count` | 11425 | tokens | 11425 |  |
| `lexical.type_count` | 2718 | types | 2718 |  |
| `lexical.type_token_ratio` | 0.2379 | ratio | 11425 |  |
| `lexical.mattr` | 0.8137 | ratio | 11425 |  |
| `lexical.mtld` | 93.7783 | tokens/factor | 11425 |  |
| `lexical.hapax_ratio` | 0.1551 | ratio | 11425 |  |
| `repetition.repeated_content_word_types` | 825 | types | 5510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 153, "word": "chimney"}, {"count": 68, "word": "old"}, {"count": 64, "word": "wife"}, {"count": 51, "word": "one"}, {"count": 35, "word": "mr"}, {"count": 35, "word": "upon"}, {"count": 34, "word": "house"}, {"count": 33, "word": "said"}, {"count": 33, "word": "scribe"}, {"count": 33, "word": "secret"}, {"count": 30, "word": "will"}, {"count": 29, "word": "like"}, {"count": 26, "word": "sir"}, {"count": 25, "word": "closet"}, {"count": 24, "word": "now"}, {"count": 24, "word": "say"}, {"count": 24, "word": "way"}, {"count": 23, "word": "feet"}, {"count": 23, "word": "little"}, {"count": 19, "word": "must"}] | word-count list | 5510 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 846 | ngram types | 11425 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 59, "n": 2, "ngram": "my chimney"}, {"count": 52, "n": 2, "ngram": "the chimney"}, {"count": 36, "n": 2, "ngram": "my wife"}, {"count": 32, "n": 2, "ngram": "mr scribe"}, {"count": 22, "n": 2, "ngram": "secret closet"}, {"count": 21, "n": 3, "ngram": "and my chimney"}, {"count": 20, "n": 2, "ngram": "said i"}, {"count": 18, "n": 2, "ngram": "the house"}, {"count": 16, "n": 2, "ngram": "sort of"}, {"count": 14, "n": 2, "ngram": "chimney is"}] | ngram-count list | 11425 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0726 | ratio | 5510 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.8975 | score | 11424 |  |
| `readability.flesch_kincaid_grade` | 10.7444 | grade | 11424 |  |
| `readability.coleman_liau_index` | 8.8207 | grade | 11424 |  |
| `readability.automated_readability_index` | 11.0534 | grade | 11424 |  |
| `readability.smog_index` | 12.3494 | grade | 486 |  |
| `syntax.clause_marker_rate` | 9.6543 | markers/100 tokens | 11425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.105 | markers/100 tokens | 11425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1104 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3193 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1104 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0361 | ratio | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7048 | commas/sentence | 498 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3829 | tokens/100 tokens | 11425 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
