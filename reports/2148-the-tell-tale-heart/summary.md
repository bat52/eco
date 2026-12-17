# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `bc1954c96b68c9fa8fd06914f85a198acbfea4cb6f484e00d810dea2379d2f29`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:34:48Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The Tell-Tale Heart

- Document ID: `doc-bb83cd4acf73`
- Author: Edgar Allan Poe
- Source: `gutenberg-2148-the-tell-tale-heart.txt`
- Sections: 1
- Paragraphs: 19
- Tokens: 2149

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 148 | sentences | 148 |  |
| `sentence.length.mean` | 14.5203 | tokens/sentence | 148 |  |
| `sentence.length.median` | 11 | tokens/sentence | 148 |  |
| `sentence.length.stdev` | 10.7411 | tokens | 148 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 6.0, "p75": 18.25, "p90": 30.3} | tokens | 148 |  |
| `sentence.length.histogram` | {"0-5": 25, "11-15": 27, "16-20": 19, "21-25": 10, "26-30": 8, "31-40": 11, "41+": 4, "6-10": 44} | sentences | 148 |  |
| `sentence.length.cv` | 0.7397 | ratio | 148 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 7.7895 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 113.1053 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0526 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.0252 | ratio | 19 |  |
| `lexical.token_count` | 2149 | tokens | 2149 |  |
| `lexical.type_count` | 643 | types | 643 |  |
| `lexical.type_token_ratio` | 0.2992 | ratio | 2149 |  |
| `lexical.mattr` | 0.7673 | ratio | 2149 |  |
| `lexical.mtld` | 61.2263 | tokens/factor | 2149 |  |
| `lexical.hapax_ratio` | 0.1805 | ratio | 2149 |  |
| `repetition.repeated_content_word_types` | 176 | types | 977 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "old"}, {"count": 15, "word": "upon"}, {"count": 13, "word": "louder"}, {"count": 13, "word": "night"}, {"count": 11, "word": "eye"}, {"count": 11, "word": "heard"}, {"count": 9, "word": "heart"}, {"count": 9, "word": "man"}, {"count": 9, "word": "sound"}, {"count": 9, "word": "still"}, {"count": 8, "word": "head"}, {"count": 8, "word": "knew"}, {"count": 8, "word": "now"}, {"count": 7, "word": "bed"}, {"count": 7, "word": "increased"}, {"count": 7, "word": "noise"}, {"count": 6, "word": "every"}, {"count": 6, "word": "grew"}, {"count": 6, "word": "lantern"}, {"count": 6, "word": "open"}] | word-count list | 977 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 202 | ngram types | 2149 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "the old"}, {"count": 9, "n": 2, "ngram": "old man"}, {"count": 9, "n": 2, "ngram": "upon the"}, {"count": 8, "n": 3, "ngram": "the old man"}, {"count": 7, "n": 2, "ngram": "i knew"}, {"count": 6, "n": 2, "ngram": "louder louder"}, {"count": 6, "n": 2, "ngram": "my head"}, {"count": 5, "n": 3, "ngram": "the old man's"}, {"count": 5, "n": 2, "ngram": "old man's"}, {"count": 5, "n": 2, "ngram": "the lantern"}] | ngram-count list | 2149 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0778 | ratio | 977 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.8949 | score | 2149 |  |
| `readability.flesch_kincaid_grade` | 5.8869 | grade | 2149 |  |
| `readability.coleman_liau_index` | 5.8074 | grade | 2149 |  |
| `readability.automated_readability_index` | 4.8094 | grade | 2149 |  |
| `readability.smog_index` | 8.9763 | grade | 147 |  |
| `syntax.clause_marker_rate` | 9.7255 | markers/100 tokens | 2149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.49 | markers/100 tokens | 2149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0203 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3243 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0811 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1757 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.9797 | commas/sentence | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0475 | tokens/100 tokens | 2149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 148 | sentences | 148 |  |
| `sentence.length.mean` | 14.5203 | tokens/sentence | 148 |  |
| `sentence.length.median` | 11 | tokens/sentence | 148 |  |
| `sentence.length.stdev` | 10.7411 | tokens | 148 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 6.0, "p75": 18.25, "p90": 30.3} | tokens | 148 |  |
| `sentence.length.histogram` | {"0-5": 25, "11-15": 27, "16-20": 19, "21-25": 10, "26-30": 8, "31-40": 11, "41+": 4, "6-10": 44} | sentences | 148 |  |
| `sentence.length.cv` | 0.7397 | ratio | 148 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 7.7895 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 113.1053 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0526 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.0252 | ratio | 19 |  |
| `lexical.token_count` | 2149 | tokens | 2149 |  |
| `lexical.type_count` | 643 | types | 643 |  |
| `lexical.type_token_ratio` | 0.2992 | ratio | 2149 |  |
| `lexical.mattr` | 0.7673 | ratio | 2149 |  |
| `lexical.mtld` | 61.2263 | tokens/factor | 2149 |  |
| `lexical.hapax_ratio` | 0.1805 | ratio | 2149 |  |
| `repetition.repeated_content_word_types` | 176 | types | 977 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "old"}, {"count": 15, "word": "upon"}, {"count": 13, "word": "louder"}, {"count": 13, "word": "night"}, {"count": 11, "word": "eye"}, {"count": 11, "word": "heard"}, {"count": 9, "word": "heart"}, {"count": 9, "word": "man"}, {"count": 9, "word": "sound"}, {"count": 9, "word": "still"}, {"count": 8, "word": "head"}, {"count": 8, "word": "knew"}, {"count": 8, "word": "now"}, {"count": 7, "word": "bed"}, {"count": 7, "word": "increased"}, {"count": 7, "word": "noise"}, {"count": 6, "word": "every"}, {"count": 6, "word": "grew"}, {"count": 6, "word": "lantern"}, {"count": 6, "word": "open"}] | word-count list | 977 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 202 | ngram types | 2149 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "the old"}, {"count": 9, "n": 2, "ngram": "old man"}, {"count": 9, "n": 2, "ngram": "upon the"}, {"count": 8, "n": 3, "ngram": "the old man"}, {"count": 7, "n": 2, "ngram": "i knew"}, {"count": 6, "n": 2, "ngram": "louder louder"}, {"count": 6, "n": 2, "ngram": "my head"}, {"count": 5, "n": 3, "ngram": "the old man's"}, {"count": 5, "n": 2, "ngram": "old man's"}, {"count": 5, "n": 2, "ngram": "the lantern"}] | ngram-count list | 2149 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0778 | ratio | 977 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.8949 | score | 2149 |  |
| `readability.flesch_kincaid_grade` | 5.8869 | grade | 2149 |  |
| `readability.coleman_liau_index` | 5.8074 | grade | 2149 |  |
| `readability.automated_readability_index` | 4.8094 | grade | 2149 |  |
| `readability.smog_index` | 8.9763 | grade | 147 |  |
| `syntax.clause_marker_rate` | 9.7255 | markers/100 tokens | 2149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.49 | markers/100 tokens | 2149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0203 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3243 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0811 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1757 | ratio | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.9797 | commas/sentence | 148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0475 | tokens/100 tokens | 2149 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
