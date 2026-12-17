# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `73771119243e4856efe9ababee946ab60b3bc5e3b4888d77f0eca1dc5a8c3698`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:20:56Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Bartleby, the Scrivener: A Story of Wall-Street

- Document ID: `doc-f8a99e078e71`
- Author: Herman Melville
- Source: `11231.txt`
- Sections: 1
- Paragraphs: 254
- Tokens: 14466

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 786 | sentences | 786 |  |
| `sentence.length.mean` | 18.4046 | tokens/sentence | 786 |  |
| `sentence.length.median` | 14 | tokens/sentence | 786 |  |
| `sentence.length.stdev` | 15.5746 | tokens | 786 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 24.0, "p90": 35.5} | tokens | 786 |  |
| `sentence.length.histogram` | {"0-5": 116, "11-15": 124, "16-20": 106, "21-25": 83, "26-30": 55, "31-40": 63, "41+": 61, "6-10": 178} | sentences | 786 |  |
| `sentence.length.cv` | 0.8462 | ratio | 786 |  |
| `paragraph.count` | 254 | paragraphs | 254 |  |
| `paragraph.sentence_count.mean` | 3.0945 | sentences/paragraph | 254 |  |
| `paragraph.word_count.mean` | 56.9528 | tokens/paragraph | 254 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5039 | ratio | 254 |  |
| `dialogue.character_ratio` | 0.1468 | ratio | 254 |  |
| `lexical.token_count` | 14466 | tokens | 14466 |  |
| `lexical.type_count` | 3046 | types | 3046 |  |
| `lexical.type_token_ratio` | 0.2106 | ratio | 14466 |  |
| `lexical.mattr` | 0.8222 | ratio | 14466 |  |
| `lexical.mtld` | 102.4626 | tokens/factor | 14466 |  |
| `lexical.hapax_ratio` | 0.1298 | ratio | 14466 |  |
| `repetition.repeated_content_word_types` | 1048 | types | 6811 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 119, "word": "bartleby"}, {"count": 66, "word": "upon"}, {"count": 58, "word": "said"}, {"count": 53, "word": "one"}, {"count": 47, "word": "will"}, {"count": 41, "word": "now"}, {"count": 39, "word": "prefer"}, {"count": 38, "word": "turkey"}, {"count": 37, "word": "man"}, {"count": 37, "word": "office"}, {"count": 35, "word": "nippers"}, {"count": 30, "word": "thought"}, {"count": 28, "word": "must"}, {"count": 27, "word": "nothing"}, {"count": 27, "word": "time"}, {"count": 25, "word": "business"}, {"count": 25, "word": "sir"}, {"count": 24, "word": "like"}, {"count": 24, "word": "might"}, {"count": 24, "word": "morning"}] | word-count list | 6811 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1288 | ngram types | 14466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 27, "n": 2, "ngram": "said i"}, {"count": 25, "n": 2, "ngram": "prefer not"}, {"count": 22, "n": 2, "ngram": "would prefer"}, {"count": 21, "n": 3, "ngram": "prefer not to"}, {"count": 18, "n": 3, "ngram": "i would prefer"}, {"count": 18, "n": 3, "ngram": "would prefer not"}, {"count": 18, "n": 2, "ngram": "upon the"}, {"count": 16, "n": 2, "ngram": "my office"}, {"count": 14, "n": 2, "ngram": "i thought"}, {"count": 13, "n": 2, "ngram": "of bartleby"}] | ngram-count list | 14466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0507 | ratio | 6811 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.0003 | score | 14465 |  |
| `readability.flesch_kincaid_grade` | 9.3818 | grade | 14465 |  |
| `readability.coleman_liau_index` | 8.6938 | grade | 14465 |  |
| `readability.automated_readability_index` | 8.7822 | grade | 14465 |  |
| `readability.smog_index` | 12.1664 | grade | 776 |  |
| `syntax.clause_marker_rate` | 8.8483 | markers/100 tokens | 14466 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7536 | markers/100 tokens | 14466 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0967 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2417 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1209 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0344 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.598 | commas/sentence | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0047 | tokens/100 tokens | 14466 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 786 | sentences | 786 |  |
| `sentence.length.mean` | 18.4046 | tokens/sentence | 786 |  |
| `sentence.length.median` | 14 | tokens/sentence | 786 |  |
| `sentence.length.stdev` | 15.5746 | tokens | 786 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 24.0, "p90": 35.5} | tokens | 786 |  |
| `sentence.length.histogram` | {"0-5": 116, "11-15": 124, "16-20": 106, "21-25": 83, "26-30": 55, "31-40": 63, "41+": 61, "6-10": 178} | sentences | 786 |  |
| `sentence.length.cv` | 0.8462 | ratio | 786 |  |
| `paragraph.count` | 254 | paragraphs | 254 |  |
| `paragraph.sentence_count.mean` | 3.0945 | sentences/paragraph | 254 |  |
| `paragraph.word_count.mean` | 56.9528 | tokens/paragraph | 254 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5039 | ratio | 254 |  |
| `dialogue.character_ratio` | 0.1468 | ratio | 254 |  |
| `lexical.token_count` | 14466 | tokens | 14466 |  |
| `lexical.type_count` | 3046 | types | 3046 |  |
| `lexical.type_token_ratio` | 0.2106 | ratio | 14466 |  |
| `lexical.mattr` | 0.8222 | ratio | 14466 |  |
| `lexical.mtld` | 102.4626 | tokens/factor | 14466 |  |
| `lexical.hapax_ratio` | 0.1298 | ratio | 14466 |  |
| `repetition.repeated_content_word_types` | 1048 | types | 6811 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 119, "word": "bartleby"}, {"count": 66, "word": "upon"}, {"count": 58, "word": "said"}, {"count": 53, "word": "one"}, {"count": 47, "word": "will"}, {"count": 41, "word": "now"}, {"count": 39, "word": "prefer"}, {"count": 38, "word": "turkey"}, {"count": 37, "word": "man"}, {"count": 37, "word": "office"}, {"count": 35, "word": "nippers"}, {"count": 30, "word": "thought"}, {"count": 28, "word": "must"}, {"count": 27, "word": "nothing"}, {"count": 27, "word": "time"}, {"count": 25, "word": "business"}, {"count": 25, "word": "sir"}, {"count": 24, "word": "like"}, {"count": 24, "word": "might"}, {"count": 24, "word": "morning"}] | word-count list | 6811 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1288 | ngram types | 14466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 27, "n": 2, "ngram": "said i"}, {"count": 25, "n": 2, "ngram": "prefer not"}, {"count": 22, "n": 2, "ngram": "would prefer"}, {"count": 21, "n": 3, "ngram": "prefer not to"}, {"count": 18, "n": 3, "ngram": "i would prefer"}, {"count": 18, "n": 3, "ngram": "would prefer not"}, {"count": 18, "n": 2, "ngram": "upon the"}, {"count": 16, "n": 2, "ngram": "my office"}, {"count": 14, "n": 2, "ngram": "i thought"}, {"count": 13, "n": 2, "ngram": "of bartleby"}] | ngram-count list | 14466 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0507 | ratio | 6811 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.0003 | score | 14465 |  |
| `readability.flesch_kincaid_grade` | 9.3818 | grade | 14465 |  |
| `readability.coleman_liau_index` | 8.6938 | grade | 14465 |  |
| `readability.automated_readability_index` | 8.7822 | grade | 14465 |  |
| `readability.smog_index` | 12.1664 | grade | 776 |  |
| `syntax.clause_marker_rate` | 8.8483 | markers/100 tokens | 14466 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7536 | markers/100 tokens | 14466 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0967 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2417 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1209 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0344 | ratio | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.598 | commas/sentence | 786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0047 | tokens/100 tokens | 14466 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
