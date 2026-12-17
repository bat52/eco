# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `59705eda8a6ef4081129091d2988073f19be0bfec3cd6a94090fb2a03a442583`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:21:24Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Typee: A Romance of the South Seas

- Document ID: `doc-ad204c788ee7`
- Author: Herman Melville
- Source: `1900.txt`
- Sections: 44
- Paragraphs: 1129
- Tokens: 113769

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3668 | sentences | 3668 |  |
| `sentence.length.mean` | 31.0166 | tokens/sentence | 3668 |  |
| `sentence.length.median` | 28 | tokens/sentence | 3668 |  |
| `sentence.length.stdev` | 16.9374 | tokens | 3668 |  |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 19.0, "p75": 40.0, "p90": 53.0} | tokens | 3668 |  |
| `sentence.length.histogram` | {"0-5": 86, "11-15": 300, "16-20": 479, "21-25": 523, "26-30": 482, "31-40": 734, "41+": 875, "6-10": 189} | sentences | 3668 |  |
| `sentence.length.cv` | 0.5461 | ratio | 3668 |  |
| `paragraph.count` | 1129 | paragraphs | 1129 |  |
| `paragraph.sentence_count.mean` | 3.2489 | sentences/paragraph | 1129 |  |
| `paragraph.word_count.mean` | 100.7697 | tokens/paragraph | 1129 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0797 | ratio | 1129 |  |
| `dialogue.character_ratio` | 0.0324 | ratio | 1129 |  |
| `lexical.token_count` | 113769 | tokens | 113769 |  |
| `lexical.type_count` | 11018 | types | 11018 |  |
| `lexical.type_token_ratio` | 0.0968 | ratio | 113769 |  |
| `lexical.mattr` | 0.8167 | ratio | 113769 |  |
| `lexical.mtld` | 106.8917 | tokens/factor | 113769 |  |
| `lexical.hapax_ratio` | 0.0442 | ratio | 113769 |  |
| `repetition.repeated_content_word_types` | 5838 | types | 54797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 474, "word": "one"}, {"count": 433, "word": "upon"}, {"count": 264, "word": "valley"}, {"count": 245, "word": "us"}, {"count": 223, "word": "little"}, {"count": 191, "word": "now"}, {"count": 188, "word": "toby"}, {"count": 184, "word": "time"}, {"count": 174, "word": "natives"}, {"count": 173, "word": "every"}, {"count": 163, "word": "might"}, {"count": 155, "word": "two"}, {"count": 140, "word": "many"}, {"count": 139, "word": "will"}, {"count": 138, "word": "like"}, {"count": 137, "word": "among"}, {"count": 134, "word": "never"}, {"count": 134, "word": "typee"}, {"count": 132, "word": "soon"}, {"count": 129, "word": "however"}] | word-count list | 54797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 16938 | ngram types | 113769 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 209, "n": 2, "ngram": "the valley"}, {"count": 159, "n": 2, "ngram": "upon the"}, {"count": 147, "n": 2, "ngram": "the natives"}, {"count": 125, "n": 2, "ngram": "one of"}, {"count": 100, "n": 2, "ngram": "a little"}, {"count": 87, "n": 2, "ngram": "the house"}, {"count": 82, "n": 2, "ngram": "the islanders"}, {"count": 75, "n": 3, "ngram": "of the valley"}, {"count": 69, "n": 2, "ngram": "among the"}, {"count": 67, "n": 2, "ngram": "the whole"}] | ngram-count list | 113769 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0188 | ratio | 54797 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.9818 | score | 113701 |  |
| `readability.flesch_kincaid_grade` | 14.9536 | grade | 113701 |  |
| `readability.coleman_liau_index` | 10.3817 | grade | 113701 |  |
| `readability.automated_readability_index` | 16.0512 | grade | 113701 |  |
| `readability.smog_index` | 15.4798 | grade | 3608 |  |
| `syntax.clause_marker_rate` | 8.9225 | markers/100 tokens | 113769 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2542 | markers/100 tokens | 113769 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2639 | ratio | 3668 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1284 | ratio | 3668 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0322 | ratio | 3668 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0412 | ratio | 3668 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2865 | commas/sentence | 3668 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6331 | tokens/100 tokens | 113769 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TYPEE

Section ID: `s001`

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

### Section: A ROMANCE OF THE SOUTH SEAS

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1 | sentences | 1 |  |
| `sentence.length.mean` | 3 | tokens/sentence | 1 |  |
| `sentence.length.median` | 3 | tokens/sentence | 1 |  |
| `sentence.length.stdev` | 0 | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 3.0, "p75": 3.0, "p90": 3.0} | tokens | 1 | fewer than 2 sentences; variability is unstable |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 0} | sentences | 1 |  |
| `sentence.length.cv` | 0 | ratio | 1 | fewer than 2 sentences; variability is unstable |
| `paragraph.count` | 1 | paragraphs | 1 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 1 |  |
| `paragraph.word_count.mean` | 3 | tokens/paragraph | 1 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 1 |  |
| `dialogue.character_ratio` | 0 | ratio | 1 |  |
| `lexical.token_count` | 3 | tokens | 3 |  |
| `lexical.type_count` | 3 | types | 3 |  |
| `lexical.type_token_ratio` | 1 | ratio | 3 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 3 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 3 | tokens/factor | 3 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 3 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 3 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 34.59 | score | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 9.18 | grade | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 5.6933 | grade | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.automated_readability_index` | 5.19 | grade | 3 | short sample: 3 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 3 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: PREFACE

Section ID: `s003`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 18 | sentences | 18 |  |
| `sentence.length.mean` | 35.0556 | tokens/sentence | 18 |  |
| `sentence.length.median` | 38.5 | tokens/sentence | 18 |  |
| `sentence.length.stdev` | 12.5631 | tokens | 18 |  |
| `sentence.length.percentiles` | {"p10": 20.9, "p25": 28.0, "p75": 44.0, "p90": 49.0} | tokens | 18 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 1, "21-25": 2, "26-30": 2, "31-40": 5, "41+": 7, "6-10": 0} | sentences | 18 |  |
| `sentence.length.cv` | 0.3584 | ratio | 18 |  |
| `paragraph.count` | 7 | paragraphs | 7 |  |
| `paragraph.sentence_count.mean` | 2.5714 | sentences/paragraph | 7 |  |
| `paragraph.word_count.mean` | 90.1429 | tokens/paragraph | 7 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 7 |  |
| `dialogue.character_ratio` | 0.0044 | ratio | 7 |  |
| `lexical.token_count` | 631 | tokens | 631 |  |
| `lexical.type_count` | 320 | types | 320 |  |
| `lexical.type_token_ratio` | 0.5071 | ratio | 631 |  |
| `lexical.mattr` | 0.8229 | ratio | 631 |  |
| `lexical.mtld` | 113.9059 | tokens/factor | 631 |  |
| `lexical.hapax_ratio` | 0.3772 | ratio | 631 |  |
| `repetition.repeated_content_word_types` | 35 | types | 301 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 7, "word": "will"}, {"count": 5, "word": "author"}, {"count": 5, "word": "many"}, {"count": 3, "word": "adventure"}, {"count": 3, "word": "appear"}, {"count": 3, "word": "reader"}, {"count": 3, "word": "upon"}, {"count": 2, "word": "account"}, {"count": 2, "word": "among"}, {"count": 2, "word": "cases"}, {"count": 2, "word": "chiefly"}, {"count": 2, "word": "concerning"}, {"count": 2, "word": "events"}, {"count": 2, "word": "facts"}, {"count": 2, "word": "form"}, {"count": 2, "word": "generally"}, {"count": 2, "word": "interest"}, {"count": 2, "word": "islands"}, {"count": 2, "word": "lost"}, {"count": 2, "word": "may"}] | word-count list | 301 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 15 | ngram types | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the author"}, {"count": 4, "n": 2, "ngram": "will be"}, {"count": 3, "n": 2, "ngram": "the reader"}, {"count": 2, "n": 3, "ngram": "in this volume"}, {"count": 2, "n": 3, "ngram": "occurrence of the"}, {"count": 2, "n": 3, "ngram": "the occurrence of"}, {"count": 2, "n": 2, "ngram": "account of"}, {"count": 2, "n": 2, "ngram": "and many"}, {"count": 2, "n": 2, "ngram": "appear strange"}, {"count": 2, "n": 2, "ngram": "may be"}] | ngram-count list | 631 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0133 | ratio | 301 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 33.13 | score | 630 |  |
| `readability.flesch_kincaid_grade` | 17.3333 | grade | 630 |  |
| `readability.coleman_liau_index` | 12.0823 | grade | 630 |  |
| `readability.automated_readability_index` | 19.0817 | grade | 630 |  |
| `readability.smog_index` | 17.7559 | grade | 18 | SMOG is unreliable with fewer than 30 sentences (found 18) |
| `syntax.clause_marker_rate` | 8.0824 | markers/100 tokens | 631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5959 | markers/100 tokens | 631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4444 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6111 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2222 | commas/sentence | 18 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9017 | tokens/100 tokens | 631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INTRODUCTION TO THE EDITION OF 1892

Section ID: `s004`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 239 | sentences | 239 |  |
| `sentence.length.mean` | 24.8787 | tokens/sentence | 239 |  |
| `sentence.length.median` | 23 | tokens/sentence | 239 |  |
| `sentence.length.stdev` | 12.9675 | tokens | 239 |  |
| `sentence.length.percentiles` | {"p10": 11.8, "p25": 16.0, "p75": 31.0, "p90": 40.4} | tokens | 239 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 34, "16-20": 46, "21-25": 39, "26-30": 33, "31-40": 40, "41+": 24, "6-10": 17} | sentences | 239 |  |
| `sentence.length.cv` | 0.5212 | ratio | 239 |  |
| `paragraph.count` | 52 | paragraphs | 52 |  |
| `paragraph.sentence_count.mean` | 4.5962 | sentences/paragraph | 52 |  |
| `paragraph.word_count.mean` | 114.3462 | tokens/paragraph | 52 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2115 | ratio | 52 |  |
| `dialogue.character_ratio` | 0.1161 | ratio | 52 |  |
| `lexical.token_count` | 5946 | tokens | 5946 |  |
| `lexical.type_count` | 1816 | types | 1816 |  |
| `lexical.type_token_ratio` | 0.3054 | ratio | 5946 |  |
| `lexical.mattr` | 0.8288 | ratio | 5946 |  |
| `lexical.mtld` | 119.3047 | tokens/factor | 5946 |  |
| `lexical.hapax_ratio` | 0.2005 | ratio | 5946 |  |
| `repetition.repeated_content_word_types` | 511 | types | 3046 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 51, "word": "melville"}, {"count": 40, "word": "mr"}, {"count": 23, "word": "melville's"}, {"count": 22, "word": "typee"}, {"count": 21, "word": "new"}, {"count": 16, "word": "life"}, {"count": 16, "word": "york"}, {"count": 15, "word": "books"}, {"count": 15, "word": "one"}, {"count": 15, "word": "time"}, {"count": 15, "word": "years"}, {"count": 13, "word": "literary"}, {"count": 12, "word": "american"}, {"count": 12, "word": "author's"}, {"count": 11, "word": "book"}, {"count": 11, "word": "dick"}, {"count": 11, "word": "first"}, {"count": 11, "word": "many"}, {"count": 11, "word": "moby"}, {"count": 10, "word": "pittsfield"}] | word-count list | 3046 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 439 | ngram types | 5946 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "new york"}, {"count": 15, "n": 2, "ngram": "mr melville"}, {"count": 11, "n": 2, "ngram": "moby dick"}, {"count": 8, "n": 2, "ngram": "the author's"}, {"count": 7, "n": 2, "ngram": "mr melville's"}, {"count": 7, "n": 2, "ngram": "of typee"}, {"count": 7, "n": 2, "ngram": "the south"}, {"count": 6, "n": 3, "ngram": "in new york"}, {"count": 6, "n": 3, "ngram": "the south seas"}, {"count": 6, "n": 2, "ngram": "at pittsfield"}] | ngram-count list | 5946 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0263 | ratio | 3046 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.4392 | score | 5896 |  |
| `readability.flesch_kincaid_grade` | 12.956 | grade | 5896 |  |
| `readability.coleman_liau_index` | 10.6731 | grade | 5896 |  |
| `readability.automated_readability_index` | 13.4153 | grade | 5896 |  |
| `readability.smog_index` | 14.6466 | grade | 232 |  |
| `syntax.clause_marker_rate` | 8.4595 | markers/100 tokens | 5946 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4645 | markers/100 tokens | 5946 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2636 | ratio | 239 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3766 | ratio | 239 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0042 | ratio | 239 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0084 | ratio | 239 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0293 | commas/sentence | 239 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2277 | tokens/100 tokens | 5946 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: TYPEE

Section ID: `s005`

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

### Section: CHAPTER ONE

Section ID: `s006`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 90 | sentences | 90 |  |
| `sentence.length.mean` | 27.0778 | tokens/sentence | 90 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 90 |  |
| `sentence.length.stdev` | 17.1025 | tokens | 90 |  |
| `sentence.length.percentiles` | {"p10": 8.9, "p25": 16.0, "p75": 34.0, "p90": 44.2} | tokens | 90 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 5, "16-20": 11, "21-25": 14, "26-30": 15, "31-40": 16, "41+": 13, "6-10": 9} | sentences | 90 |  |
| `sentence.length.cv` | 0.6316 | ratio | 90 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 3.913 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 105.9565 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0.087 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.0192 | ratio | 23 |  |
| `lexical.token_count` | 2437 | tokens | 2437 |  |
| `lexical.type_count` | 1054 | types | 1054 |  |
| `lexical.type_token_ratio` | 0.4325 | ratio | 2437 |  |
| `lexical.mattr` | 0.8309 | ratio | 2437 |  |
| `lexical.mtld` | 119.5375 | tokens/factor | 2437 |  |
| `lexical.hapax_ratio` | 0.3246 | ratio | 2437 |  |
| `repetition.repeated_content_word_types` | 177 | types | 1248 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "one"}, {"count": 9, "word": "upon"}, {"count": 7, "word": "islands"}, {"count": 7, "word": "land"}, {"count": 7, "word": "will"}, {"count": 6, "word": "french"}, {"count": 6, "word": "old"}, {"count": 5, "word": "among"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "long"}, {"count": 5, "word": "marquesas"}, {"count": 5, "word": "nothing"}, {"count": 5, "word": "sea"}, {"count": 5, "word": "see"}, {"count": 5, "word": "ship"}, {"count": 5, "word": "time"}, {"count": 4, "word": "captain"}, {"count": 4, "word": "every"}, {"count": 4, "word": "interesting"}, {"count": 4, "word": "little"}] | word-count list | 1248 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 89 | ngram types | 2437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the french"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "the marquesas"}, {"count": 4, "n": 2, "ngram": "six months"}, {"count": 3, "n": 2, "ngram": "among the"}, {"count": 3, "n": 2, "ngram": "i wish"}, {"count": 3, "n": 2, "ngram": "of nukuheva"}, {"count": 3, "n": 2, "ngram": "old ship"}, {"count": 3, "n": 2, "ngram": "the captain"}, {"count": 3, "n": 2, "ngram": "the king"}] | ngram-count list | 2437 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0224 | ratio | 1248 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.5458 | score | 2436 |  |
| `readability.flesch_kincaid_grade` | 13.2256 | grade | 2436 |  |
| `readability.coleman_liau_index` | 10.5321 | grade | 2436 |  |
| `readability.automated_readability_index` | 14.36 | grade | 2436 |  |
| `readability.smog_index` | 14.4732 | grade | 88 |  |
| `syntax.clause_marker_rate` | 8.9454 | markers/100 tokens | 2437 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3648 | markers/100 tokens | 2437 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2333 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5556 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0444 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1556 | ratio | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1889 | commas/sentence | 90 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2721 | tokens/100 tokens | 2437 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWO

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 88 | sentences | 88 |  |
| `sentence.length.mean` | 33.3182 | tokens/sentence | 88 |  |
| `sentence.length.median` | 28 | tokens/sentence | 88 |  |
| `sentence.length.stdev` | 17.8048 | tokens | 88 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 21.0, "p75": 43.25, "p90": 61.3} | tokens | 88 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 7, "16-20": 10, "21-25": 13, "26-30": 14, "31-40": 15, "41+": 25, "6-10": 2} | sentences | 88 |  |
| `sentence.length.cv` | 0.5344 | ratio | 88 |  |
| `paragraph.count` | 21 | paragraphs | 21 |  |
| `paragraph.sentence_count.mean` | 4.1905 | sentences/paragraph | 21 |  |
| `paragraph.word_count.mean` | 139.619 | tokens/paragraph | 21 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 21 |  |
| `dialogue.character_ratio` | 0.0035 | ratio | 21 |  |
| `lexical.token_count` | 2932 | tokens | 2932 |  |
| `lexical.type_count` | 1124 | types | 1124 |  |
| `lexical.type_token_ratio` | 0.3834 | ratio | 2932 |  |
| `lexical.mattr` | 0.8164 | ratio | 2932 |  |
| `lexical.mtld` | 118.0035 | tokens/factor | 2932 |  |
| `lexical.hapax_ratio` | 0.2722 | ratio | 2932 |  |
| `repetition.repeated_content_word_types` | 235 | types | 1462 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "one"}, {"count": 12, "word": "us"}, {"count": 10, "word": "bay"}, {"count": 9, "word": "islands"}, {"count": 8, "word": "nukuheva"}, {"count": 8, "word": "upon"}, {"count": 8, "word": "water"}, {"count": 6, "word": "canoes"}, {"count": 6, "word": "every"}, {"count": 6, "word": "island"}, {"count": 6, "word": "many"}, {"count": 6, "word": "never"}, {"count": 6, "word": "nothing"}, {"count": 6, "word": "seen"}, {"count": 6, "word": "ship"}, {"count": 5, "word": "along"}, {"count": 5, "word": "among"}, {"count": 5, "word": "beauty"}, {"count": 5, "word": "captain"}, {"count": 5, "word": "cocoanuts"}] | word-count list | 1462 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 136 | ngram types | 2932 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the bay"}, {"count": 7, "n": 2, "ngram": "one of"}, {"count": 6, "n": 2, "ngram": "the water"}, {"count": 6, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 3, "ngram": "one of the"}, {"count": 5, "n": 2, "ngram": "among the"}, {"count": 4, "n": 2, "ngram": "be seen"}, {"count": 4, "n": 2, "ngram": "of nukuheva"}, {"count": 4, "n": 2, "ngram": "one another"}, {"count": 4, "n": 2, "ngram": "the dolly"}] | ngram-count list | 2932 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0157 | ratio | 1462 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.201 | score | 2923 |  |
| `readability.flesch_kincaid_grade` | 15.7197 | grade | 2923 |  |
| `readability.coleman_liau_index` | 10.9669 | grade | 2923 |  |
| `readability.automated_readability_index` | 17.5154 | grade | 2923 |  |
| `readability.smog_index` | 15.47 | grade | 87 |  |
| `syntax.clause_marker_rate` | 8.4584 | markers/100 tokens | 2932 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6153 | markers/100 tokens | 2932 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2386 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6023 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0341 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0568 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5227 | commas/sentence | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9441 | tokens/100 tokens | 2932 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THREE

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 46 | sentences | 46 |  |
| `sentence.length.mean` | 30.913 | tokens/sentence | 46 |  |
| `sentence.length.median` | 28 | tokens/sentence | 46 |  |
| `sentence.length.stdev` | 13.3821 | tokens | 46 |  |
| `sentence.length.percentiles` | {"p10": 16.5, "p25": 23.25, "p75": 37.75, "p90": 52.0} | tokens | 46 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 6, "21-25": 10, "26-30": 7, "31-40": 10, "41+": 10, "6-10": 2} | sentences | 46 |  |
| `sentence.length.cv` | 0.4329 | ratio | 46 |  |
| `paragraph.count` | 10 | paragraphs | 10 |  |
| `paragraph.sentence_count.mean` | 4.6 | sentences/paragraph | 10 |  |
| `paragraph.word_count.mean` | 142.2 | tokens/paragraph | 10 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 10 |  |
| `dialogue.character_ratio` | 0.0356 | ratio | 10 |  |
| `lexical.token_count` | 1422 | tokens | 1422 |  |
| `lexical.type_count` | 662 | types | 662 |  |
| `lexical.type_token_ratio` | 0.4655 | ratio | 1422 |  |
| `lexical.mattr` | 0.8027 | ratio | 1422 |  |
| `lexical.mtld` | 101.5714 | tokens/factor | 1422 |  |
| `lexical.hapax_ratio` | 0.3594 | ratio | 1422 |  |
| `repetition.repeated_content_word_types` | 85 | types | 709 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "one"}, {"count": 6, "word": "french"}, {"count": 5, "word": "flag"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "admiral"}, {"count": 4, "word": "island"}, {"count": 4, "word": "islanders"}, {"count": 4, "word": "lady"}, {"count": 4, "word": "looked"}, {"count": 4, "word": "natives"}, {"count": 4, "word": "set"}, {"count": 3, "word": "arrival"}, {"count": 3, "word": "beach"}, {"count": 3, "word": "come"}, {"count": 3, "word": "conduct"}, {"count": 3, "word": "day"}, {"count": 3, "word": "du"}, {"count": 3, "word": "frigate"}, {"count": 3, "word": "hauled"}, {"count": 3, "word": "made"}] | word-count list | 709 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 67 | ngram types | 1422 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the french"}, {"count": 4, "n": 2, "ngram": "the islanders"}, {"count": 3, "n": 3, "ngram": "du petit thouars"}, {"count": 3, "n": 3, "ngram": "of the french"}, {"count": 3, "n": 2, "ngram": "du petit"}, {"count": 3, "n": 2, "ngram": "one of"}, {"count": 3, "n": 2, "ngram": "petit thouars"}, {"count": 3, "n": 2, "ngram": "possession of"}, {"count": 3, "n": 2, "ngram": "the admiral"}, {"count": 3, "n": 2, "ngram": "the flag"}] | ngram-count list | 1422 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0099 | ratio | 709 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.0419 | score | 1420 |  |
| `readability.flesch_kincaid_grade` | 15.5136 | grade | 1420 |  |
| `readability.coleman_liau_index` | 11.4032 | grade | 1420 |  |
| `readability.automated_readability_index` | 16.8894 | grade | 1420 |  |
| `readability.smog_index` | 16.184 | grade | 45 |  |
| `syntax.clause_marker_rate` | 7.0323 | markers/100 tokens | 1422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.8833 | markers/100 tokens | 1422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3478 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6087 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0217 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0652 | ratio | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1522 | commas/sentence | 46 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1252 | tokens/100 tokens | 1422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER FOUR

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 138 | sentences | 138 |  |
| `sentence.length.mean` | 31.7826 | tokens/sentence | 138 |  |
| `sentence.length.median` | 27 | tokens/sentence | 138 |  |
| `sentence.length.stdev` | 19.2097 | tokens | 138 |  |
| `sentence.length.percentiles` | {"p10": 10.7, "p25": 17.0, "p75": 42.0, "p90": 55.3} | tokens | 138 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 17, "16-20": 12, "21-25": 19, "26-30": 14, "31-40": 22, "41+": 40, "6-10": 11} | sentences | 138 |  |
| `sentence.length.cv` | 0.6044 | ratio | 138 |  |
| `paragraph.count` | 43 | paragraphs | 43 |  |
| `paragraph.sentence_count.mean` | 3.2093 | sentences/paragraph | 43 |  |
| `paragraph.word_count.mean` | 102 | tokens/paragraph | 43 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 43 |  |
| `dialogue.character_ratio` | 0.0099 | ratio | 43 |  |
| `lexical.token_count` | 4386 | tokens | 4386 |  |
| `lexical.type_count` | 1545 | types | 1545 |  |
| `lexical.type_token_ratio` | 0.3523 | ratio | 4386 |  |
| `lexical.mattr` | 0.8165 | ratio | 4386 |  |
| `lexical.mtld` | 112.1918 | tokens/factor | 4386 |  |
| `lexical.hapax_ratio` | 0.2544 | ratio | 4386 |  |
| `repetition.repeated_content_word_types` | 328 | types | 2141 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "one"}, {"count": 15, "word": "upon"}, {"count": 12, "word": "bay"}, {"count": 12, "word": "nukuheva"}, {"count": 11, "word": "little"}, {"count": 11, "word": "two"}, {"count": 11, "word": "valley"}, {"count": 10, "word": "island"}, {"count": 9, "word": "typees"}, {"count": 8, "word": "every"}, {"count": 8, "word": "never"}, {"count": 8, "word": "savages"}, {"count": 8, "word": "vessel"}, {"count": 8, "word": "whose"}, {"count": 8, "word": "will"}, {"count": 7, "word": "along"}, {"count": 7, "word": "may"}, {"count": 7, "word": "natives"}, {"count": 7, "word": "sea"}, {"count": 7, "word": "ship"}] | word-count list | 2141 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 238 | ngram types | 4386 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the bay"}, {"count": 7, "n": 2, "ngram": "the sea"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "of nukuheva"}, {"count": 6, "n": 2, "ngram": "the island"}, {"count": 5, "n": 3, "ngram": "the bay of"}, {"count": 5, "n": 2, "ngram": "bay of"}, {"count": 5, "n": 2, "ngram": "on board"}, {"count": 5, "n": 2, "ngram": "the natives"}, {"count": 5, "n": 2, "ngram": "the typees"}] | ngram-count list | 4386 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0131 | ratio | 2141 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.9008 | score | 4385 |  |
| `readability.flesch_kincaid_grade` | 15.3665 | grade | 4385 |  |
| `readability.coleman_liau_index` | 10.7362 | grade | 4385 |  |
| `readability.automated_readability_index` | 16.5705 | grade | 4385 |  |
| `readability.smog_index` | 15.8565 | grade | 137 |  |
| `syntax.clause_marker_rate` | 8.5043 | markers/100 tokens | 4386 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0812 | markers/100 tokens | 4386 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2609 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.413 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0507 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0507 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0942 | commas/sentence | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5504 | tokens/100 tokens | 4386 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER FIVE

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 51 | sentences | 51 |  |
| `sentence.length.mean` | 32.2353 | tokens/sentence | 51 |  |
| `sentence.length.median` | 32 | tokens/sentence | 51 |  |
| `sentence.length.stdev` | 18.5553 | tokens | 51 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 20.0, "p75": 39.5, "p90": 53.0} | tokens | 51 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 5, "16-20": 5, "21-25": 4, "26-30": 4, "31-40": 16, "41+": 12, "6-10": 4} | sentences | 51 |  |
| `sentence.length.cv` | 0.5756 | ratio | 51 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 2.8333 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 91.3333 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 18 |  |
| `dialogue.character_ratio` | 0 | ratio | 18 |  |
| `lexical.token_count` | 1644 | tokens | 1644 |  |
| `lexical.type_count` | 691 | types | 691 |  |
| `lexical.type_token_ratio` | 0.4203 | ratio | 1644 |  |
| `lexical.mattr` | 0.8262 | ratio | 1644 |  |
| `lexical.mtld` | 115.1098 | tokens/factor | 1644 |  |
| `lexical.hapax_ratio` | 0.3163 | ratio | 1644 |  |
| `repetition.repeated_content_word_types` | 93 | types | 759 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "one"}, {"count": 11, "word": "upon"}, {"count": 8, "word": "toby"}, {"count": 7, "word": "ship"}, {"count": 6, "word": "might"}, {"count": 6, "word": "us"}, {"count": 5, "word": "determined"}, {"count": 5, "word": "escape"}, {"count": 5, "word": "mind"}, {"count": 5, "word": "way"}, {"count": 4, "word": "among"}, {"count": 4, "word": "event"}, {"count": 4, "word": "many"}, {"count": 4, "word": "vessel"}, {"count": 3, "word": "certain"}, {"count": 3, "word": "chance"}, {"count": 3, "word": "crew"}, {"count": 3, "word": "elude"}, {"count": 3, "word": "encounter"}, {"count": 3, "word": "even"}] | word-count list | 759 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 59 | ngram types | 1644 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the ship"}, {"count": 6, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "to think of"}, {"count": 3, "n": 2, "ngram": "an event"}, {"count": 3, "n": 2, "ngram": "my mind"}, {"count": 3, "n": 2, "ngram": "of escape"}, {"count": 3, "n": 2, "ngram": "the mountains"}, {"count": 3, "n": 2, "ngram": "the vessel"}, {"count": 3, "n": 2, "ngram": "think of"}] | ngram-count list | 1644 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0132 | ratio | 759 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.7538 | score | 1644 |  |
| `readability.flesch_kincaid_grade` | 15.4643 | grade | 1644 |  |
| `readability.coleman_liau_index` | 10.0459 | grade | 1644 |  |
| `readability.automated_readability_index` | 16.4342 | grade | 1644 |  |
| `readability.smog_index` | 15.5404 | grade | 50 |  |
| `syntax.clause_marker_rate` | 9.1849 | markers/100 tokens | 1644 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7445 | markers/100 tokens | 1644 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1765 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.549 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0392 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0196 | ratio | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2941 | commas/sentence | 51 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1898 | tokens/100 tokens | 1644 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER SIX

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 70 | sentences | 70 |  |
| `sentence.length.mean` | 41.0286 | tokens/sentence | 70 |  |
| `sentence.length.median` | 37 | tokens/sentence | 70 |  |
| `sentence.length.stdev` | 19.8832 | tokens | 70 |  |
| `sentence.length.percentiles` | {"p10": 18.0, "p25": 26.0, "p75": 50.75, "p90": 71.3} | tokens | 70 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 3, "16-20": 8, "21-25": 5, "26-30": 12, "31-40": 10, "41+": 32, "6-10": 0} | sentences | 70 |  |
| `sentence.length.cv` | 0.4846 | ratio | 70 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 2.3333 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 95.7333 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0667 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.017 | ratio | 30 |  |
| `lexical.token_count` | 2872 | tokens | 2872 |  |
| `lexical.type_count` | 1040 | types | 1040 |  |
| `lexical.type_token_ratio` | 0.3621 | ratio | 2872 |  |
| `lexical.mattr` | 0.8216 | ratio | 2872 |  |
| `lexical.mtld` | 109.5725 | tokens/factor | 2872 |  |
| `lexical.hapax_ratio` | 0.2556 | ratio | 2872 |  |
| `repetition.repeated_content_word_types` | 218 | types | 1362 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "us"}, {"count": 11, "word": "toby"}, {"count": 9, "word": "one"}, {"count": 9, "word": "upon"}, {"count": 8, "word": "go"}, {"count": 8, "word": "ridge"}, {"count": 7, "word": "might"}, {"count": 7, "word": "soon"}, {"count": 7, "word": "will"}, {"count": 6, "word": "along"}, {"count": 6, "word": "ashore"}, {"count": 6, "word": "canes"}, {"count": 6, "word": "however"}, {"count": 6, "word": "little"}, {"count": 6, "word": "never"}, {"count": 6, "word": "now"}, {"count": 6, "word": "time"}, {"count": 6, "word": "watch"}, {"count": 6, "word": "way"}, {"count": 5, "word": "among"}] | word-count list | 1362 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 140 | ngram types | 2872 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the ridge"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 3, "ngram": "of the ridge"}, {"count": 5, "n": 2, "ngram": "the mountains"}, {"count": 5, "n": 2, "ngram": "the natives"}, {"count": 4, "n": 3, "ngram": "to the mountains"}, {"count": 4, "n": 2, "ngram": "the canes"}, {"count": 4, "n": 2, "ngram": "the rest"}, {"count": 4, "n": 2, "ngram": "view of"}, {"count": 3, "n": 3, "ngram": "of the natives"}] | ngram-count list | 2872 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0191 | ratio | 1362 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.4832 | score | 2872 |  |
| `readability.flesch_kincaid_grade` | 18.1052 | grade | 2872 |  |
| `readability.coleman_liau_index` | 9.4248 | grade | 2872 |  |
| `readability.automated_readability_index` | 20.4546 | grade | 2872 |  |
| `readability.smog_index` | 15.6757 | grade | 68 |  |
| `syntax.clause_marker_rate` | 10.2368 | markers/100 tokens | 2872 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5265 | markers/100 tokens | 2872 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1857 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5714 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0286 | ratio | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.2 | commas/sentence | 70 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3579 | tokens/100 tokens | 2872 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER SEVEN

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 117 | sentences | 117 |  |
| `sentence.length.mean` | 34.1111 | tokens/sentence | 117 |  |
| `sentence.length.median` | 32 | tokens/sentence | 117 |  |
| `sentence.length.stdev` | 17.2655 | tokens | 117 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 21.0, "p75": 45.0, "p90": 55.4} | tokens | 117 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 7, "16-20": 14, "21-25": 9, "26-30": 16, "31-40": 31, "41+": 33, "6-10": 5} | sentences | 117 |  |
| `sentence.length.cv` | 0.5062 | ratio | 117 |  |
| `paragraph.count` | 47 | paragraphs | 47 |  |
| `paragraph.sentence_count.mean` | 2.4894 | sentences/paragraph | 47 |  |
| `paragraph.word_count.mean` | 84.9149 | tokens/paragraph | 47 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2128 | ratio | 47 |  |
| `dialogue.character_ratio` | 0.0658 | ratio | 47 |  |
| `lexical.token_count` | 3991 | tokens | 3991 |  |
| `lexical.type_count` | 1306 | types | 1306 |  |
| `lexical.type_token_ratio` | 0.3272 | ratio | 3991 |  |
| `lexical.mattr` | 0.8303 | ratio | 3991 |  |
| `lexical.mtld` | 110.2216 | tokens/factor | 3991 |  |
| `lexical.hapax_ratio` | 0.224 | ratio | 3991 |  |
| `repetition.repeated_content_word_types` | 312 | types | 1861 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 28, "word": "us"}, {"count": 16, "word": "toby"}, {"count": 15, "word": "one"}, {"count": 14, "word": "now"}, {"count": 12, "word": "upon"}, {"count": 10, "word": "might"}, {"count": 10, "word": "night"}, {"count": 9, "word": "brought"}, {"count": 9, "word": "side"}, {"count": 9, "word": "will"}, {"count": 8, "word": "companion"}, {"count": 8, "word": "lay"}, {"count": 8, "word": "little"}, {"count": 8, "word": "place"}, {"count": 7, "word": "long"}, {"count": 7, "word": "two"}, {"count": 7, "word": "view"}, {"count": 6, "word": "bosom"}, {"count": 6, "word": "first"}, {"count": 6, "word": "food"}] | word-count list | 1861 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 251 | ngram types | 3991 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "my companion"}, {"count": 6, "n": 2, "ngram": "us to"}, {"count": 5, "n": 3, "ngram": "side of the"}, {"count": 5, "n": 2, "ngram": "side of"}, {"count": 5, "n": 2, "ngram": "the mountain"}, {"count": 4, "n": 3, "ngram": "as soon as"}, {"count": 4, "n": 2, "ngram": "as soon"}, {"count": 4, "n": 2, "ngram": "soon as"}, {"count": 4, "n": 2, "ngram": "the bottom"}, {"count": 4, "n": 2, "ngram": "the morning"}] | ngram-count list | 3991 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0156 | ratio | 1861 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.1939 | score | 3991 |  |
| `readability.flesch_kincaid_grade` | 15.5029 | grade | 3991 |  |
| `readability.coleman_liau_index` | 9.7886 | grade | 3991 |  |
| `readability.automated_readability_index` | 16.9587 | grade | 3991 |  |
| `readability.smog_index` | 15.4548 | grade | 116 |  |
| `syntax.clause_marker_rate` | 9.2207 | markers/100 tokens | 3991 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6855 | markers/100 tokens | 3991 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2393 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4872 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0427 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0342 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2906 | commas/sentence | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2528 | tokens/100 tokens | 3991 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER EIGHT

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 95 | sentences | 95 |  |
| `sentence.length.mean` | 34.0211 | tokens/sentence | 95 |  |
| `sentence.length.median` | 28 | tokens/sentence | 95 |  |
| `sentence.length.stdev` | 17.3247 | tokens | 95 |  |
| `sentence.length.percentiles` | {"p10": 17.0, "p25": 21.5, "p75": 46.0, "p90": 58.6} | tokens | 95 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 2, "16-20": 14, "21-25": 21, "26-30": 9, "31-40": 13, "41+": 31, "6-10": 4} | sentences | 95 |  |
| `sentence.length.cv` | 0.5092 | ratio | 95 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 2.4359 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 82.8718 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3077 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.1162 | ratio | 39 |  |
| `lexical.token_count` | 3232 | tokens | 3232 |  |
| `lexical.type_count` | 1095 | types | 1095 |  |
| `lexical.type_token_ratio` | 0.3388 | ratio | 3232 |  |
| `lexical.mattr` | 0.8255 | ratio | 3232 |  |
| `lexical.mtld` | 107.6598 | tokens/factor | 3232 |  |
| `lexical.hapax_ratio` | 0.233 | ratio | 3232 |  |
| `repetition.repeated_content_word_types` | 244 | types | 1487 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 29, "word": "us"}, {"count": 20, "word": "upon"}, {"count": 15, "word": "valley"}, {"count": 14, "word": "toby"}, {"count": 13, "word": "one"}, {"count": 9, "word": "now"}, {"count": 8, "word": "reach"}, {"count": 7, "word": "happar"}, {"count": 7, "word": "side"}, {"count": 6, "word": "every"}, {"count": 6, "word": "feet"}, {"count": 6, "word": "little"}, {"count": 6, "word": "must"}, {"count": 6, "word": "place"}, {"count": 6, "word": "stream"}, {"count": 5, "word": "descend"}, {"count": 5, "word": "distance"}, {"count": 5, "word": "long"}, {"count": 5, "word": "ravine"}, {"count": 5, "word": "steep"}] | word-count list | 1487 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 182 | ngram types | 3232 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "us to"}, {"count": 10, "n": 2, "ngram": "the valley"}, {"count": 10, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 3, "ngram": "into the valley"}, {"count": 6, "n": 2, "ngram": "side of"}, {"count": 5, "n": 3, "ngram": "for us to"}, {"count": 5, "n": 2, "ngram": "for us"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 4, "n": 3, "ngram": "side of the"}, {"count": 4, "n": 2, "ngram": "my companion"}] | ngram-count list | 3232 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0168 | ratio | 1487 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.1201 | score | 3232 |  |
| `readability.flesch_kincaid_grade` | 15.6471 | grade | 3232 |  |
| `readability.coleman_liau_index` | 9.6827 | grade | 3232 |  |
| `readability.automated_readability_index` | 16.8632 | grade | 3232 |  |
| `readability.smog_index` | 15.5867 | grade | 94 |  |
| `syntax.clause_marker_rate` | 9.8082 | markers/100 tokens | 3232 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.1052 | markers/100 tokens | 3232 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1684 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0632 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0526 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2737 | commas/sentence | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4851 | tokens/100 tokens | 3232 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER NINE

Section ID: `s014`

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

### Section: PERILOUS PASSAGE OF THE RAVINE--DESCENT INTO THE VALLEY

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 98 | sentences | 98 |  |
| `sentence.length.mean` | 33.0102 | tokens/sentence | 98 |  |
| `sentence.length.median` | 28.5 | tokens/sentence | 98 |  |
| `sentence.length.stdev` | 19.1181 | tokens | 98 |  |
| `sentence.length.percentiles` | {"p10": 13.0, "p25": 19.0, "p75": 43.5, "p90": 62.0} | tokens | 98 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 14, "16-20": 9, "21-25": 10, "26-30": 12, "31-40": 17, "41+": 30, "6-10": 5} | sentences | 98 |  |
| `sentence.length.cv` | 0.5792 | ratio | 98 |  |
| `paragraph.count` | 44 | paragraphs | 44 |  |
| `paragraph.sentence_count.mean` | 2.2273 | sentences/paragraph | 44 |  |
| `paragraph.word_count.mean` | 73.5227 | tokens/paragraph | 44 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3636 | ratio | 44 |  |
| `dialogue.character_ratio` | 0.0929 | ratio | 44 |  |
| `lexical.token_count` | 3235 | tokens | 3235 |  |
| `lexical.type_count` | 1057 | types | 1057 |  |
| `lexical.type_token_ratio` | 0.3267 | ratio | 3235 |  |
| `lexical.mattr` | 0.817 | ratio | 3235 |  |
| `lexical.mtld` | 103.8855 | tokens/factor | 3235 |  |
| `lexical.hapax_ratio` | 0.2148 | ratio | 3235 |  |
| `repetition.repeated_content_word_types` | 264 | types | 1527 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "one"}, {"count": 14, "word": "us"}, {"count": 13, "word": "toby"}, {"count": 12, "word": "along"}, {"count": 12, "word": "roots"}, {"count": 11, "word": "side"}, {"count": 11, "word": "upon"}, {"count": 10, "word": "fall"}, {"count": 10, "word": "now"}, {"count": 9, "word": "companion"}, {"count": 9, "word": "rock"}, {"count": 8, "word": "feet"}, {"count": 8, "word": "tree"}, {"count": 7, "word": "way"}, {"count": 6, "word": "another"}, {"count": 6, "word": "beneath"}, {"count": 6, "word": "cataract"}, {"count": 6, "word": "descent"}, {"count": 6, "word": "like"}, {"count": 6, "word": "moment"}] | word-count list | 1527 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 217 | ngram types | 3235 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "side of"}, {"count": 8, "n": 3, "ngram": "side of the"}, {"count": 7, "n": 2, "ngram": "my companion"}, {"count": 6, "n": 2, "ngram": "of rock"}, {"count": 6, "n": 2, "ngram": "the fall"}, {"count": 5, "n": 3, "ngram": "of the fall"}, {"count": 5, "n": 3, "ngram": "the side of"}, {"count": 5, "n": 2, "ngram": "along the"}, {"count": 5, "n": 2, "ngram": "the cataract"}, {"count": 5, "n": 2, "ngram": "the ravine"}] | ngram-count list | 3235 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0242 | ratio | 1527 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.4491 | score | 3234 |  |
| `readability.flesch_kincaid_grade` | 14.7843 | grade | 3234 |  |
| `readability.coleman_liau_index` | 9.3358 | grade | 3234 |  |
| `readability.automated_readability_index` | 16.0856 | grade | 3234 |  |
| `readability.smog_index` | 14.1346 | grade | 97 |  |
| `syntax.clause_marker_rate` | 9.119 | markers/100 tokens | 3235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2968 | markers/100 tokens | 3235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1224 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5612 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0612 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0102 | ratio | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.551 | commas/sentence | 98 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8238 | tokens/100 tokens | 3235 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TEN

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 138 | sentences | 138 |  |
| `sentence.length.mean` | 30.7609 | tokens/sentence | 138 |  |
| `sentence.length.median` | 28 | tokens/sentence | 138 |  |
| `sentence.length.stdev` | 19.4532 | tokens | 138 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 18.0, "p75": 40.0, "p90": 51.9} | tokens | 138 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 11, "16-20": 24, "21-25": 12, "26-30": 15, "31-40": 33, "41+": 30, "6-10": 6} | sentences | 138 |  |
| `sentence.length.cv` | 0.6324 | ratio | 138 |  |
| `paragraph.count` | 45 | paragraphs | 45 |  |
| `paragraph.sentence_count.mean` | 3.0667 | sentences/paragraph | 45 |  |
| `paragraph.word_count.mean` | 94.3333 | tokens/paragraph | 45 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0667 | ratio | 45 |  |
| `dialogue.character_ratio` | 0.0128 | ratio | 45 |  |
| `lexical.token_count` | 4245 | tokens | 4245 |  |
| `lexical.type_count` | 1328 | types | 1328 |  |
| `lexical.type_token_ratio` | 0.3128 | ratio | 4245 |  |
| `lexical.mattr` | 0.8199 | ratio | 4245 |  |
| `lexical.mtld` | 105.1085 | tokens/factor | 4245 |  |
| `lexical.hapax_ratio` | 0.2064 | ratio | 4245 |  |
| `repetition.repeated_content_word_types` | 355 | types | 2018 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 42, "word": "us"}, {"count": 16, "word": "one"}, {"count": 14, "word": "natives"}, {"count": 14, "word": "toby"}, {"count": 13, "word": "appeared"}, {"count": 11, "word": "now"}, {"count": 11, "word": "upon"}, {"count": 11, "word": "valley"}, {"count": 10, "word": "hand"}, {"count": 10, "word": "little"}, {"count": 10, "word": "might"}, {"count": 9, "word": "every"}, {"count": 9, "word": "moment"}, {"count": 9, "word": "two"}, {"count": 8, "word": "soon"}, {"count": 8, "word": "understand"}, {"count": 7, "word": "fruit"}, {"count": 7, "word": "happar"}, {"count": 7, "word": "open"}, {"count": 7, "word": "typee"}] | word-count list | 2018 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 267 | ngram types | 4245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "the natives"}, {"count": 10, "n": 2, "ngram": "appeared to"}, {"count": 8, "n": 2, "ngram": "the valley"}, {"count": 7, "n": 2, "ngram": "one of"}, {"count": 7, "n": 2, "ngram": "us with"}, {"count": 6, "n": 3, "ngram": "appeared to be"}, {"count": 6, "n": 2, "ngram": "a little"}, {"count": 6, "n": 2, "ngram": "might be"}, {"count": 6, "n": 2, "ngram": "my companion"}, {"count": 5, "n": 3, "ngram": "of the natives"}] | ngram-count list | 4245 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0253 | ratio | 2018 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.9189 | score | 4245 |  |
| `readability.flesch_kincaid_grade` | 14.8878 | grade | 4245 |  |
| `readability.coleman_liau_index` | 10.5532 | grade | 4245 |  |
| `readability.automated_readability_index` | 16.0457 | grade | 4245 |  |
| `readability.smog_index` | 15.7994 | grade | 136 |  |
| `syntax.clause_marker_rate` | 9.0459 | markers/100 tokens | 4245 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6879 | markers/100 tokens | 4245 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1739 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4058 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.058 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.029 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0797 | commas/sentence | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0259 | tokens/100 tokens | 4245 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER ELEVEN

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 159 | sentences | 159 |  |
| `sentence.length.mean` | 32.8176 | tokens/sentence | 159 |  |
| `sentence.length.median` | 31 | tokens/sentence | 159 |  |
| `sentence.length.stdev` | 16.5464 | tokens | 159 |  |
| `sentence.length.percentiles` | {"p10": 15.8, "p25": 22.0, "p75": 41.0, "p90": 53.2} | tokens | 159 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 7, "16-20": 19, "21-25": 25, "26-30": 19, "31-40": 39, "41+": 41, "6-10": 4} | sentences | 159 |  |
| `sentence.length.cv` | 0.5042 | ratio | 159 |  |
| `paragraph.count` | 51 | paragraphs | 51 |  |
| `paragraph.sentence_count.mean` | 3.1176 | sentences/paragraph | 51 |  |
| `paragraph.word_count.mean` | 102.3137 | tokens/paragraph | 51 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 51 |  |
| `dialogue.character_ratio` | 0.0035 | ratio | 51 |  |
| `lexical.token_count` | 5218 | tokens | 5218 |  |
| `lexical.type_count` | 1782 | types | 1782 |  |
| `lexical.type_token_ratio` | 0.3415 | ratio | 5218 |  |
| `lexical.mattr` | 0.8157 | ratio | 5218 |  |
| `lexical.mtld` | 105.6304 | tokens/factor | 5218 |  |
| `lexical.hapax_ratio` | 0.2405 | ratio | 5218 |  |
| `repetition.repeated_content_word_types` | 429 | types | 2592 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 30, "word": "upon"}, {"count": 25, "word": "little"}, {"count": 16, "word": "house"}, {"count": 15, "word": "one"}, {"count": 13, "word": "like"}, {"count": 13, "word": "valley"}, {"count": 12, "word": "time"}, {"count": 10, "word": "young"}, {"count": 9, "word": "long"}, {"count": 9, "word": "natives"}, {"count": 9, "word": "now"}, {"count": 9, "word": "old"}, {"count": 9, "word": "tappa"}, {"count": 9, "word": "two"}, {"count": 9, "word": "us"}, {"count": 9, "word": "will"}, {"count": 8, "word": "fayaway"}, {"count": 8, "word": "manner"}, {"count": 8, "word": "might"}, {"count": 8, "word": "part"}] | word-count list | 2592 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 295 | ngram types | 5218 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 16, "n": 2, "ngram": "a little"}, {"count": 14, "n": 2, "ngram": "the house"}, {"count": 12, "n": 2, "ngram": "the valley"}, {"count": 9, "n": 2, "ngram": "upon the"}, {"count": 8, "n": 2, "ngram": "the natives"}, {"count": 7, "n": 3, "ngram": "of the valley"}, {"count": 6, "n": 3, "ngram": "of the house"}, {"count": 5, "n": 2, "ngram": "part of"}, {"count": 5, "n": 2, "ngram": "the chief"}, {"count": 5, "n": 2, "ngram": "the greater"}] | ngram-count list | 5218 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0089 | ratio | 2592 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.6158 | score | 5218 |  |
| `readability.flesch_kincaid_grade` | 16.0776 | grade | 5218 |  |
| `readability.coleman_liau_index` | 11.3188 | grade | 5218 |  |
| `readability.automated_readability_index` | 17.5233 | grade | 5218 |  |
| `readability.smog_index` | 16.4339 | grade | 158 |  |
| `syntax.clause_marker_rate` | 8.7965 | markers/100 tokens | 5218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.967 | markers/100 tokens | 5218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2893 | ratio | 159 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4277 | ratio | 159 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0314 | ratio | 159 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0252 | ratio | 159 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2327 | commas/sentence | 159 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0314 | tokens/100 tokens | 5218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWELVE

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 115 | sentences | 115 |  |
| `sentence.length.mean` | 32.0609 | tokens/sentence | 115 |  |
| `sentence.length.median` | 29 | tokens/sentence | 115 |  |
| `sentence.length.stdev` | 17.285 | tokens | 115 |  |
| `sentence.length.percentiles` | {"p10": 11.2, "p25": 21.0, "p75": 40.0, "p90": 54.2} | tokens | 115 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 3, "16-20": 10, "21-25": 20, "26-30": 18, "31-40": 24, "41+": 28, "6-10": 8} | sentences | 115 |  |
| `sentence.length.cv` | 0.5391 | ratio | 115 |  |
| `paragraph.count` | 45 | paragraphs | 45 |  |
| `paragraph.sentence_count.mean` | 2.5556 | sentences/paragraph | 45 |  |
| `paragraph.word_count.mean` | 81.9333 | tokens/paragraph | 45 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2 | ratio | 45 |  |
| `dialogue.character_ratio` | 0.0852 | ratio | 45 |  |
| `lexical.token_count` | 3687 | tokens | 3687 |  |
| `lexical.type_count` | 1327 | types | 1327 |  |
| `lexical.type_token_ratio` | 0.3599 | ratio | 3687 |  |
| `lexical.mattr` | 0.8216 | ratio | 3687 |  |
| `lexical.mtld` | 117.3051 | tokens/factor | 3687 |  |
| `lexical.hapax_ratio` | 0.2501 | ratio | 3687 |  |
| `repetition.repeated_content_word_types` | 310 | types | 1853 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "us"}, {"count": 19, "word": "upon"}, {"count": 15, "word": "kory-kory"}, {"count": 14, "word": "mehevi"}, {"count": 14, "word": "one"}, {"count": 12, "word": "toby"}, {"count": 9, "word": "like"}, {"count": 7, "word": "another"}, {"count": 7, "word": "feet"}, {"count": 7, "word": "ground"}, {"count": 7, "word": "house"}, {"count": 7, "word": "old"}, {"count": 7, "word": "place"}, {"count": 7, "word": "seemed"}, {"count": 6, "word": "along"}, {"count": 6, "word": "appeared"}, {"count": 6, "word": "chief"}, {"count": 6, "word": "lay"}, {"count": 6, "word": "natives"}, {"count": 6, "word": "pi-pi"}] | word-count list | 1853 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 228 | ngram types | 3687 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the house"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "the natives"}, {"count": 6, "n": 2, "ngram": "the place"}, {"count": 6, "n": 2, "ngram": "us to"}, {"count": 5, "n": 2, "ngram": "of mehevi"}, {"count": 5, "n": 2, "ngram": "the chief"}, {"count": 4, "n": 3, "ngram": "as soon as"}, {"count": 4, "n": 3, "ngram": "of the natives"}, {"count": 4, "n": 2, "ngram": "as soon"}] | ngram-count list | 3687 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0248 | ratio | 1853 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.5301 | score | 3687 |  |
| `readability.flesch_kincaid_grade` | 15.3619 | grade | 3687 |  |
| `readability.coleman_liau_index` | 10.4919 | grade | 3687 |  |
| `readability.automated_readability_index` | 16.5345 | grade | 3687 |  |
| `readability.smog_index` | 15.5394 | grade | 114 |  |
| `syntax.clause_marker_rate` | 7.8926 | markers/100 tokens | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9327 | markers/100 tokens | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2435 | ratio | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5217 | ratio | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1043 | ratio | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1391 | ratio | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7652 | commas/sentence | 115 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2205 | tokens/100 tokens | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THIRTEEN

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 104 | sentences | 104 |  |
| `sentence.length.mean` | 26.9712 | tokens/sentence | 104 |  |
| `sentence.length.median` | 22.5 | tokens/sentence | 104 |  |
| `sentence.length.stdev` | 16.2679 | tokens | 104 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 16.75, "p75": 36.25, "p90": 45.7} | tokens | 104 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 13, "16-20": 18, "21-25": 14, "26-30": 13, "31-40": 18, "41+": 16, "6-10": 8} | sentences | 104 |  |
| `sentence.length.cv` | 0.6032 | ratio | 104 |  |
| `paragraph.count` | 33 | paragraphs | 33 |  |
| `paragraph.sentence_count.mean` | 3.1515 | sentences/paragraph | 33 |  |
| `paragraph.word_count.mean` | 85 | tokens/paragraph | 33 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2424 | ratio | 33 |  |
| `dialogue.character_ratio` | 0.0753 | ratio | 33 |  |
| `lexical.token_count` | 2805 | tokens | 2805 |  |
| `lexical.type_count` | 987 | types | 987 |  |
| `lexical.type_token_ratio` | 0.3519 | ratio | 2805 |  |
| `lexical.mattr` | 0.816 | ratio | 2805 |  |
| `lexical.mtld` | 94.2779 | tokens/factor | 2805 |  |
| `lexical.hapax_ratio` | 0.2417 | ratio | 2805 |  |
| `repetition.repeated_content_word_types` | 222 | types | 1339 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "nuee"}, {"count": 14, "word": "toby"}, {"count": 14, "word": "us"}, {"count": 12, "word": "valley"}, {"count": 10, "word": "upon"}, {"count": 8, "word": "ah"}, {"count": 8, "word": "soon"}, {"count": 7, "word": "might"}, {"count": 7, "word": "natives"}, {"count": 7, "word": "nukuheva"}, {"count": 7, "word": "one"}, {"count": 6, "word": "house"}, {"count": 6, "word": "kory-kory"}, {"count": 6, "word": "little"}, {"count": 6, "word": "part"}, {"count": 6, "word": "typee"}, {"count": 6, "word": "water"}, {"count": 6, "word": "wound"}, {"count": 5, "word": "almost"}, {"count": 5, "word": "companion"}] | word-count list | 1339 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 174 | ngram types | 2805 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "nuee nuee"}, {"count": 7, "n": 2, "ngram": "the natives"}, {"count": 6, "n": 2, "ngram": "the house"}, {"count": 6, "n": 2, "ngram": "the valley"}, {"count": 5, "n": 2, "ngram": "my companion"}, {"count": 5, "n": 2, "ngram": "part of"}, {"count": 5, "n": 2, "ngram": "valley and"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "of water"}, {"count": 4, "n": 2, "ngram": "plenty of"}] | ngram-count list | 2805 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0344 | ratio | 1339 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.8006 | score | 2805 |  |
| `readability.flesch_kincaid_grade` | 12.9391 | grade | 2805 |  |
| `readability.coleman_liau_index` | 9.6391 | grade | 2805 |  |
| `readability.automated_readability_index` | 13.4344 | grade | 2805 |  |
| `readability.smog_index` | 14.2454 | grade | 103 |  |
| `syntax.clause_marker_rate` | 8.6988 | markers/100 tokens | 2805 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0285 | markers/100 tokens | 2805 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1827 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5288 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0288 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0769 | ratio | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1827 | commas/sentence | 104 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8182 | tokens/100 tokens | 2805 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER FOURTEEN

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 106 | sentences | 106 |  |
| `sentence.length.mean` | 35.0943 | tokens/sentence | 106 |  |
| `sentence.length.median` | 30 | tokens/sentence | 106 |  |
| `sentence.length.stdev` | 20.0563 | tokens | 106 |  |
| `sentence.length.percentiles` | {"p10": 13.5, "p25": 22.0, "p75": 44.5, "p90": 63.5} | tokens | 106 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 6, "16-20": 11, "21-25": 11, "26-30": 19, "31-40": 21, "41+": 31, "6-10": 6} | sentences | 106 |  |
| `sentence.length.cv` | 0.5715 | ratio | 106 |  |
| `paragraph.count` | 39 | paragraphs | 39 |  |
| `paragraph.sentence_count.mean` | 2.7179 | sentences/paragraph | 39 |  |
| `paragraph.word_count.mean` | 95.3846 | tokens/paragraph | 39 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0256 | ratio | 39 |  |
| `dialogue.character_ratio` | 0.0307 | ratio | 39 |  |
| `lexical.token_count` | 3720 | tokens | 3720 |  |
| `lexical.type_count` | 1251 | types | 1251 |  |
| `lexical.type_token_ratio` | 0.3363 | ratio | 3720 |  |
| `lexical.mattr` | 0.8195 | ratio | 3720 |  |
| `lexical.mtld` | 109.0195 | tokens/factor | 3720 |  |
| `lexical.hapax_ratio` | 0.2296 | ratio | 3720 |  |
| `repetition.repeated_content_word_types` | 300 | types | 1760 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "upon"}, {"count": 16, "word": "one"}, {"count": 12, "word": "might"}, {"count": 12, "word": "toby"}, {"count": 11, "word": "natives"}, {"count": 11, "word": "time"}, {"count": 10, "word": "appeared"}, {"count": 10, "word": "kory-kory"}, {"count": 10, "word": "now"}, {"count": 9, "word": "every"}, {"count": 8, "word": "house"}, {"count": 8, "word": "islanders"}, {"count": 8, "word": "return"}, {"count": 8, "word": "valley"}, {"count": 8, "word": "will"}, {"count": 7, "word": "companion"}, {"count": 7, "word": "day"}, {"count": 7, "word": "operation"}, {"count": 7, "word": "soon"}, {"count": 6, "word": "another"}] | word-count list | 1760 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 211 | ngram types | 3720 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the natives"}, {"count": 9, "n": 2, "ngram": "upon the"}, {"count": 8, "n": 2, "ngram": "the islanders"}, {"count": 7, "n": 2, "ngram": "my companion"}, {"count": 7, "n": 2, "ngram": "the house"}, {"count": 7, "n": 2, "ngram": "the valley"}, {"count": 6, "n": 3, "ngram": "part of the"}, {"count": 6, "n": 2, "ngram": "appeared to"}, {"count": 6, "n": 2, "ngram": "part of"}, {"count": 5, "n": 2, "ngram": "a little"}] | ngram-count list | 3720 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0193 | ratio | 1760 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.5176 | score | 3720 |  |
| `readability.flesch_kincaid_grade` | 16.5489 | grade | 3720 |  |
| `readability.coleman_liau_index` | 10.4789 | grade | 3720 |  |
| `readability.automated_readability_index` | 18.0035 | grade | 3720 |  |
| `readability.smog_index` | 16.4277 | grade | 105 |  |
| `syntax.clause_marker_rate` | 8.9247 | markers/100 tokens | 3720 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6505 | markers/100 tokens | 3720 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2547 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5189 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0377 | ratio | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.5566 | commas/sentence | 106 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0161 | tokens/100 tokens | 3720 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER FIFTEEN

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 58 | sentences | 58 |  |
| `sentence.length.mean` | 31.3793 | tokens/sentence | 58 |  |
| `sentence.length.median` | 29.5 | tokens/sentence | 58 |  |
| `sentence.length.stdev` | 14.8554 | tokens | 58 |  |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 20.25, "p75": 41.0, "p90": 52.3} | tokens | 58 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 7, "16-20": 5, "21-25": 9, "26-30": 8, "31-40": 10, "41+": 16, "6-10": 2} | sentences | 58 |  |
| `sentence.length.cv` | 0.4734 | ratio | 58 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 2.4167 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 75.8333 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0062 | ratio | 24 |  |
| `lexical.token_count` | 1820 | tokens | 1820 |  |
| `lexical.type_count` | 743 | types | 743 |  |
| `lexical.type_token_ratio` | 0.4082 | ratio | 1820 |  |
| `lexical.mattr` | 0.7878 | ratio | 1820 |  |
| `lexical.mtld` | 85.2101 | tokens/factor | 1820 |  |
| `lexical.hapax_ratio` | 0.2989 | ratio | 1820 |  |
| `repetition.repeated_content_word_types` | 136 | types | 907 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "one"}, {"count": 11, "word": "fruit"}, {"count": 9, "word": "bread-fruit"}, {"count": 8, "word": "tree"}, {"count": 6, "word": "great"}, {"count": 6, "word": "leaves"}, {"count": 6, "word": "upon"}, {"count": 5, "word": "cocoanut"}, {"count": 5, "word": "fire"}, {"count": 5, "word": "natives"}, {"count": 5, "word": "rind"}, {"count": 5, "word": "sometimes"}, {"count": 5, "word": "soon"}, {"count": 5, "word": "tutao"}, {"count": 4, "word": "amar"}, {"count": 4, "word": "eaten"}, {"count": 4, "word": "marheyo"}, {"count": 4, "word": "part"}, {"count": 4, "word": "preparation"}, {"count": 4, "word": "surface"}] | word-count list | 907 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 99 | ngram types | 1820 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the bread-fruit"}, {"count": 7, "n": 2, "ngram": "the fruit"}, {"count": 4, "n": 2, "ngram": "of leaves"}, {"count": 4, "n": 2, "ngram": "the natives"}, {"count": 4, "n": 2, "ngram": "the valley"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "as soon as"}, {"count": 3, "n": 3, "ngram": "of the bread-fruit"}, {"count": 3, "n": 3, "ngram": "of the valley"}, {"count": 3, "n": 3, "ngram": "the bread-fruit tree"}] | ngram-count list | 1820 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0265 | ratio | 907 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.3189 | score | 1820 |  |
| `readability.flesch_kincaid_grade` | 15.01 | grade | 1820 |  |
| `readability.coleman_liau_index` | 10.4114 | grade | 1820 |  |
| `readability.automated_readability_index` | 16.2734 | grade | 1820 |  |
| `readability.smog_index` | 15.283 | grade | 57 |  |
| `syntax.clause_marker_rate` | 7.6923 | markers/100 tokens | 1820 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4615 | markers/100 tokens | 1820 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.4483 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.431 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2931 | commas/sentence | 58 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8132 | tokens/100 tokens | 1820 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER SIXTEEN

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 61 | sentences | 61 |  |
| `sentence.length.mean` | 34.0164 | tokens/sentence | 61 |  |
| `sentence.length.median` | 30 | tokens/sentence | 61 |  |
| `sentence.length.stdev` | 16.9469 | tokens | 61 |  |
| `sentence.length.percentiles` | {"p10": 17.0, "p25": 22.0, "p75": 41.0, "p90": 57.0} | tokens | 61 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 3, "16-20": 10, "21-25": 9, "26-30": 8, "31-40": 13, "41+": 17, "6-10": 1} | sentences | 61 |  |
| `sentence.length.cv` | 0.4982 | ratio | 61 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 3.5882 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 122.0588 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.0026 | ratio | 17 |  |
| `lexical.token_count` | 2075 | tokens | 2075 |  |
| `lexical.type_count` | 815 | types | 815 |  |
| `lexical.type_token_ratio` | 0.3928 | ratio | 2075 |  |
| `lexical.mattr` | 0.8093 | ratio | 2075 |  |
| `lexical.mtld` | 98.1191 | tokens/factor | 2075 |  |
| `lexical.hapax_ratio` | 0.2896 | ratio | 2075 |  |
| `repetition.repeated_content_word_types` | 132 | types | 949 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "upon"}, {"count": 8, "word": "natives"}, {"count": 7, "word": "one"}, {"count": 6, "word": "house"}, {"count": 6, "word": "ti"}, {"count": 6, "word": "valley"}, {"count": 5, "word": "great"}, {"count": 5, "word": "never"}, {"count": 5, "word": "still"}, {"count": 4, "word": "beach"}, {"count": 4, "word": "calico"}, {"count": 4, "word": "chief"}, {"count": 4, "word": "day"}, {"count": 4, "word": "head"}, {"count": 4, "word": "little"}, {"count": 4, "word": "marheyo"}, {"count": 4, "word": "mehevi"}, {"count": 4, "word": "morning"}, {"count": 4, "word": "much"}, {"count": 4, "word": "narmonee"}] | word-count list | 949 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 2075 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the natives"}, {"count": 6, "n": 2, "ngram": "the house"}, {"count": 6, "n": 2, "ngram": "the ti"}, {"count": 6, "n": 2, "ngram": "the valley"}, {"count": 4, "n": 3, "ngram": "of the house"}, {"count": 4, "n": 2, "ngram": "a great"}, {"count": 4, "n": 2, "ngram": "the beach"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 2, "ngram": "a little"}, {"count": 3, "n": 2, "ngram": "his head"}] | ngram-count list | 2075 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0126 | ratio | 949 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.6346 | score | 2075 |  |
| `readability.flesch_kincaid_grade` | 16.3226 | grade | 2075 |  |
| `readability.coleman_liau_index` | 10.0209 | grade | 2075 |  |
| `readability.automated_readability_index` | 17.2303 | grade | 2075 |  |
| `readability.smog_index` | 16.8079 | grade | 60 |  |
| `syntax.clause_marker_rate` | 9.6386 | markers/100 tokens | 2075 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2048 | markers/100 tokens | 2075 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2951 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4918 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4098 | commas/sentence | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0723 | tokens/100 tokens | 2075 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER SEVENTEEN

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 92 | sentences | 92 |  |
| `sentence.length.mean` | 35.8804 | tokens/sentence | 92 |  |
| `sentence.length.median` | 33.5 | tokens/sentence | 92 |  |
| `sentence.length.stdev` | 20.1973 | tokens | 92 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 20.0, "p75": 44.0, "p90": 56.9} | tokens | 92 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 10, "16-20": 11, "21-25": 9, "26-30": 6, "31-40": 21, "41+": 32, "6-10": 3} | sentences | 92 |  |
| `sentence.length.cv` | 0.5629 | ratio | 92 |  |
| `paragraph.count` | 34 | paragraphs | 34 |  |
| `paragraph.sentence_count.mean` | 2.7059 | sentences/paragraph | 34 |  |
| `paragraph.word_count.mean` | 97.0882 | tokens/paragraph | 34 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 34 |  |
| `dialogue.character_ratio` | 0.014 | ratio | 34 |  |
| `lexical.token_count` | 3301 | tokens | 3301 |  |
| `lexical.type_count` | 1248 | types | 1248 |  |
| `lexical.type_token_ratio` | 0.3781 | ratio | 3301 |  |
| `lexical.mattr` | 0.8165 | ratio | 3301 |  |
| `lexical.mtld` | 108.8747 | tokens/factor | 3301 |  |
| `lexical.hapax_ratio` | 0.2726 | ratio | 3301 |  |
| `repetition.repeated_content_word_types` | 252 | types | 1604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "one"}, {"count": 11, "word": "happar"}, {"count": 11, "word": "upon"}, {"count": 10, "word": "valley"}, {"count": 9, "word": "among"}, {"count": 9, "word": "every"}, {"count": 6, "word": "civilized"}, {"count": 6, "word": "far"}, {"count": 6, "word": "heard"}, {"count": 6, "word": "islanders"}, {"count": 6, "word": "mind"}, {"count": 6, "word": "vale"}, {"count": 6, "word": "went"}, {"count": 5, "word": "almost"}, {"count": 5, "word": "appeared"}, {"count": 5, "word": "away"}, {"count": 5, "word": "indeed"}, {"count": 5, "word": "little"}, {"count": 5, "word": "made"}, {"count": 5, "word": "many"}] | word-count list | 1604 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 145 | ngram types | 3301 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the valley"}, {"count": 5, "n": 3, "ngram": "in the valley"}, {"count": 5, "n": 2, "ngram": "the islanders"}, {"count": 5, "n": 2, "ngram": "to think"}, {"count": 4, "n": 3, "ngram": "i began to"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "among the"}, {"count": 4, "n": 2, "ngram": "appeared to"}, {"count": 4, "n": 2, "ngram": "began to"}, {"count": 4, "n": 2, "ngram": "far as"}] | ngram-count list | 3301 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0175 | ratio | 1604 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 34.1077 | score | 3301 |  |
| `readability.flesch_kincaid_grade` | 17.5136 | grade | 3301 |  |
| `readability.coleman_liau_index` | 11.4855 | grade | 3301 |  |
| `readability.automated_readability_index` | 19.2172 | grade | 3301 |  |
| `readability.smog_index` | 17.4015 | grade | 91 |  |
| `syntax.clause_marker_rate` | 9.5123 | markers/100 tokens | 3301 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.635 | markers/100 tokens | 3301 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3152 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4783 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0543 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0435 | ratio | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6196 | commas/sentence | 92 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3935 | tokens/100 tokens | 3301 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER EIGHTEEN

Section ID: `s024`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 170 | sentences | 170 |  |
| `sentence.length.mean` | 31.0706 | tokens/sentence | 170 |  |
| `sentence.length.median` | 29 | tokens/sentence | 170 |  |
| `sentence.length.stdev` | 15.4682 | tokens | 170 |  |
| `sentence.length.percentiles` | {"p10": 12.9, "p25": 20.0, "p75": 40.0, "p90": 51.0} | tokens | 170 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 14, "16-20": 19, "21-25": 24, "26-30": 20, "31-40": 39, "41+": 41, "6-10": 10} | sentences | 170 |  |
| `sentence.length.cv` | 0.4978 | ratio | 170 |  |
| `paragraph.count` | 51 | paragraphs | 51 |  |
| `paragraph.sentence_count.mean` | 3.3333 | sentences/paragraph | 51 |  |
| `paragraph.word_count.mean` | 103.5686 | tokens/paragraph | 51 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0196 | ratio | 51 |  |
| `dialogue.character_ratio` | 0.0171 | ratio | 51 |  |
| `lexical.token_count` | 5282 | tokens | 5282 |  |
| `lexical.type_count` | 1646 | types | 1646 |  |
| `lexical.type_token_ratio` | 0.3116 | ratio | 5282 |  |
| `lexical.mattr` | 0.8165 | ratio | 5282 |  |
| `lexical.mtld` | 102.5728 | tokens/factor | 5282 |  |
| `lexical.hapax_ratio` | 0.213 | ratio | 5282 |  |
| `repetition.repeated_content_word_types` | 420 | types | 2469 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "marnoo"}, {"count": 19, "word": "one"}, {"count": 14, "word": "little"}, {"count": 14, "word": "valley"}, {"count": 12, "word": "every"}, {"count": 12, "word": "fayaway"}, {"count": 12, "word": "upon"}, {"count": 11, "word": "canoe"}, {"count": 11, "word": "might"}, {"count": 11, "word": "moment"}, {"count": 11, "word": "taboo"}, {"count": 10, "word": "now"}, {"count": 10, "word": "water"}, {"count": 9, "word": "appeared"}, {"count": 9, "word": "stranger"}, {"count": 9, "word": "time"}, {"count": 8, "word": "among"}, {"count": 8, "word": "house"}, {"count": 8, "word": "indeed"}, {"count": 8, "word": "lake"}] | word-count list | 2469 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 340 | ngram types | 5282 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 12, "n": 2, "ngram": "the valley"}, {"count": 8, "n": 2, "ngram": "the house"}, {"count": 7, "n": 3, "ngram": "as soon as"}, {"count": 7, "n": 2, "ngram": "as soon"}, {"count": 7, "n": 2, "ngram": "soon as"}, {"count": 7, "n": 2, "ngram": "the canoe"}, {"count": 7, "n": 2, "ngram": "the lake"}, {"count": 7, "n": 2, "ngram": "the stranger"}, {"count": 7, "n": 2, "ngram": "the water"}, {"count": 6, "n": 2, "ngram": "a little"}] | ngram-count list | 5282 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0138 | ratio | 2469 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.5648 | score | 5282 |  |
| `readability.flesch_kincaid_grade` | 15.2263 | grade | 5282 |  |
| `readability.coleman_liau_index` | 10.8306 | grade | 5282 |  |
| `readability.automated_readability_index` | 16.2875 | grade | 5282 |  |
| `readability.smog_index` | 15.8198 | grade | 169 |  |
| `syntax.clause_marker_rate` | 8.9739 | markers/100 tokens | 5282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4112 | markers/100 tokens | 5282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2294 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4118 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0412 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0294 | ratio | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4706 | commas/sentence | 170 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9311 | tokens/100 tokens | 5282 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER NINETEEN

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 78 | sentences | 78 |  |
| `sentence.length.mean` | 30.2436 | tokens/sentence | 78 |  |
| `sentence.length.median` | 28 | tokens/sentence | 78 |  |
| `sentence.length.stdev` | 13.5913 | tokens | 78 |  |
| `sentence.length.percentiles` | {"p10": 13.7, "p25": 20.25, "p75": 40.5, "p90": 47.3} | tokens | 78 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 6, "16-20": 10, "21-25": 12, "26-30": 12, "31-40": 14, "41+": 20, "6-10": 3} | sentences | 78 |  |
| `sentence.length.cv` | 0.4494 | ratio | 78 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 3.25 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 98.2917 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0006 | ratio | 24 |  |
| `lexical.token_count` | 2359 | tokens | 2359 |  |
| `lexical.type_count` | 962 | types | 962 |  |
| `lexical.type_token_ratio` | 0.4078 | ratio | 2359 |  |
| `lexical.mattr` | 0.819 | ratio | 2359 |  |
| `lexical.mtld` | 108.2993 | tokens/factor | 2359 |  |
| `lexical.hapax_ratio` | 0.3018 | ratio | 2359 |  |
| `repetition.repeated_content_word_types` | 163 | types | 1161 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "one"}, {"count": 8, "word": "little"}, {"count": 8, "word": "pop"}, {"count": 8, "word": "tappa"}, {"count": 7, "word": "every"}, {"count": 7, "word": "might"}, {"count": 7, "word": "upon"}, {"count": 7, "word": "valley"}, {"count": 6, "word": "made"}, {"count": 6, "word": "old"}, {"count": 5, "word": "manufacture"}, {"count": 5, "word": "natives"}, {"count": 5, "word": "operation"}, {"count": 5, "word": "state"}, {"count": 4, "word": "away"}, {"count": 4, "word": "cloth"}, {"count": 4, "word": "degree"}, {"count": 4, "word": "different"}, {"count": 4, "word": "house"}, {"count": 4, "word": "however"}] | word-count list | 1161 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 93 | ngram types | 2359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "the valley"}, {"count": 6, "n": 2, "ngram": "pop pop"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 5, "n": 2, "ngram": "the natives"}, {"count": 4, "n": 3, "ngram": "pop pop pop"}, {"count": 4, "n": 2, "ngram": "the manufacture"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "manufacture of the"}, {"count": 3, "n": 3, "ngram": "of the valley"}, {"count": 3, "n": 3, "ngram": "the manufacture of"}] | ngram-count list | 2359 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0181 | ratio | 1161 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.7521 | score | 2359 |  |
| `readability.flesch_kincaid_grade` | 15.1862 | grade | 2359 |  |
| `readability.coleman_liau_index` | 10.9962 | grade | 2359 |  |
| `readability.automated_readability_index` | 16.1264 | grade | 2359 |  |
| `readability.smog_index` | 16.2146 | grade | 77 |  |
| `syntax.clause_marker_rate` | 8.351 | markers/100 tokens | 2359 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7304 | markers/100 tokens | 2359 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3974 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4872 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0128 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0256 | ratio | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.7564 | commas/sentence | 78 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7804 | tokens/100 tokens | 2359 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY

Section ID: `s026`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 50 | sentences | 50 |  |
| `sentence.length.mean` | 32.94 | tokens/sentence | 50 |  |
| `sentence.length.median` | 32 | tokens/sentence | 50 |  |
| `sentence.length.stdev` | 18.7589 | tokens | 50 |  |
| `sentence.length.percentiles` | {"p10": 12.7, "p25": 16.5, "p75": 46.25, "p90": 54.1} | tokens | 50 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 4, "16-20": 6, "21-25": 5, "26-30": 1, "31-40": 12, "41+": 17, "6-10": 4} | sentences | 50 |  |
| `sentence.length.cv` | 0.5695 | ratio | 50 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 3.3333 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 109.8 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.0018 | ratio | 15 |  |
| `lexical.token_count` | 1647 | tokens | 1647 |  |
| `lexical.type_count` | 689 | types | 689 |  |
| `lexical.type_token_ratio` | 0.4183 | ratio | 1647 |  |
| `lexical.mattr` | 0.8149 | ratio | 1647 |  |
| `lexical.mtld` | 110.0473 | tokens/factor | 1647 |  |
| `lexical.hapax_ratio` | 0.289 | ratio | 1647 |  |
| `repetition.repeated_content_word_types` | 137 | types | 826 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "day"}, {"count": 6, "word": "one"}, {"count": 6, "word": "young"}, {"count": 5, "word": "cocoanut"}, {"count": 5, "word": "girls"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "house"}, {"count": 5, "word": "little"}, {"count": 5, "word": "mats"}, {"count": 5, "word": "meal"}, {"count": 5, "word": "time"}, {"count": 5, "word": "two"}, {"count": 5, "word": "upon"}, {"count": 4, "word": "always"}, {"count": 4, "word": "dance"}, {"count": 4, "word": "fayaway"}, {"count": 4, "word": "life"}, {"count": 4, "word": "like"}, {"count": 4, "word": "morning"}, {"count": 4, "word": "night"}] | word-count list | 826 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 84 | ngram types | 1647 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "the stream"}, {"count": 3, "n": 3, "ngram": "history of a"}, {"count": 3, "n": 3, "ngram": "of the day"}, {"count": 3, "n": 2, "ngram": "fayaway and"}, {"count": 3, "n": 2, "ngram": "history of"}, {"count": 3, "n": 2, "ngram": "one of"}, {"count": 3, "n": 2, "ngram": "the day"}, {"count": 3, "n": 2, "ngram": "the islanders"}, {"count": 3, "n": 2, "ngram": "the ti"}, {"count": 3, "n": 2, "ngram": "the valley"}] | ngram-count list | 1647 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0206 | ratio | 826 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.7142 | score | 1647 |  |
| `readability.flesch_kincaid_grade` | 15.3728 | grade | 1647 |  |
| `readability.coleman_liau_index` | 10.181 | grade | 1647 |  |
| `readability.automated_readability_index` | 16.8928 | grade | 1647 |  |
| `readability.smog_index` | 15.2064 | grade | 49 |  |
| `syntax.clause_marker_rate` | 10.1396 | markers/100 tokens | 1647 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.8251 | markers/100 tokens | 1647 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.64 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 3.18 | commas/sentence | 50 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5179 | tokens/100 tokens | 1647 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-ONE

Section ID: `s027`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 49 | sentences | 49 |  |
| `sentence.length.mean` | 29.8571 | tokens/sentence | 49 |  |
| `sentence.length.median` | 29 | tokens/sentence | 49 |  |
| `sentence.length.stdev` | 15.4471 | tokens | 49 |  |
| `sentence.length.percentiles` | {"p10": 12.8, "p25": 17.0, "p75": 39.0, "p90": 54.2} | tokens | 49 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 7, "16-20": 7, "21-25": 6, "26-30": 5, "31-40": 10, "41+": 11, "6-10": 3} | sentences | 49 |  |
| `sentence.length.cv` | 0.5174 | ratio | 49 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 2.8824 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 86.0588 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.0039 | ratio | 17 |  |
| `lexical.token_count` | 1463 | tokens | 1463 |  |
| `lexical.type_count` | 630 | types | 630 |  |
| `lexical.type_token_ratio` | 0.4306 | ratio | 1463 |  |
| `lexical.mattr` | 0.808 | ratio | 1463 |  |
| `lexical.mtld` | 103.6964 | tokens/factor | 1463 |  |
| `lexical.hapax_ratio` | 0.311 | ratio | 1463 |  |
| `repetition.repeated_content_word_types` | 111 | types | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "one"}, {"count": 9, "word": "great"}, {"count": 9, "word": "upon"}, {"count": 7, "word": "many"}, {"count": 6, "word": "water"}, {"count": 5, "word": "pi-pis"}, {"count": 5, "word": "stones"}, {"count": 4, "word": "every"}, {"count": 4, "word": "feet"}, {"count": 4, "word": "hoolah"}, {"count": 4, "word": "island"}, {"count": 4, "word": "stone"}, {"count": 4, "word": "valley"}, {"count": 3, "word": "almost"}, {"count": 3, "word": "arva"}, {"count": 3, "word": "builders"}, {"count": 3, "word": "built"}, {"count": 3, "word": "last"}, {"count": 3, "word": "like"}, {"count": 3, "word": "medicinal"}] | word-count list | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 79 | ngram types | 1463 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "a great"}, {"count": 5, "n": 2, "ngram": "the water"}, {"count": 4, "n": 3, "ngram": "of the stones"}, {"count": 4, "n": 2, "ngram": "the stones"}, {"count": 3, "n": 3, "ngram": "of the island"}, {"count": 3, "n": 2, "ngram": "the builders"}, {"count": 3, "n": 2, "ngram": "the island"}, {"count": 3, "n": 2, "ngram": "the mountain"}, {"count": 3, "n": 2, "ngram": "the valley"}, {"count": 2, "n": 3, "ngram": "a great many"}] | ngram-count list | 1463 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0195 | ratio | 717 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.3045 | score | 1463 |  |
| `readability.flesch_kincaid_grade` | 14.6732 | grade | 1463 |  |
| `readability.coleman_liau_index` | 10.3059 | grade | 1463 |  |
| `readability.automated_readability_index` | 15.8069 | grade | 1463 |  |
| `readability.smog_index` | 15.3191 | grade | 47 |  |
| `syntax.clause_marker_rate` | 8.339 | markers/100 tokens | 1463 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7594 | markers/100 tokens | 1463 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2041 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6122 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0204 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0204 | ratio | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7959 | commas/sentence | 49 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9569 | tokens/100 tokens | 1463 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-TWO

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 67 | sentences | 67 |  |
| `sentence.length.mean` | 33.0746 | tokens/sentence | 67 |  |
| `sentence.length.median` | 30 | tokens/sentence | 67 |  |
| `sentence.length.stdev` | 16.1276 | tokens | 67 |  |
| `sentence.length.percentiles` | {"p10": 14.6, "p25": 22.0, "p75": 42.5, "p90": 53.8} | tokens | 67 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 7, "16-20": 6, "21-25": 12, "26-30": 8, "31-40": 13, "41+": 20, "6-10": 1} | sentences | 67 |  |
| `sentence.length.cv` | 0.4876 | ratio | 67 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 3.0455 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 100.7273 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.006 | ratio | 22 |  |
| `lexical.token_count` | 2216 | tokens | 2216 |  |
| `lexical.type_count` | 925 | types | 925 |  |
| `lexical.type_token_ratio` | 0.4174 | ratio | 2216 |  |
| `lexical.mattr` | 0.8214 | ratio | 2216 |  |
| `lexical.mtld` | 123.5408 | tokens/factor | 2216 |  |
| `lexical.hapax_ratio` | 0.3073 | ratio | 2216 |  |
| `repetition.repeated_content_word_types` | 166 | types | 1098 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "one"}, {"count": 8, "word": "ti"}, {"count": 8, "word": "upon"}, {"count": 6, "word": "groves"}, {"count": 6, "word": "little"}, {"count": 6, "word": "mehevi"}, {"count": 6, "word": "whole"}, {"count": 5, "word": "like"}, {"count": 4, "word": "engaged"}, {"count": 4, "word": "festival"}, {"count": 4, "word": "kory-kory"}, {"count": 4, "word": "large"}, {"count": 4, "word": "might"}, {"count": 4, "word": "particular"}, {"count": 4, "word": "poee-poee"}, {"count": 4, "word": "savages"}, {"count": 4, "word": "taboo"}, {"count": 3, "word": "among"}, {"count": 3, "word": "approaching"}, {"count": 3, "word": "beside"}] | word-count list | 1098 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 86 | ngram types | 2216 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the ti"}, {"count": 6, "n": 2, "ngram": "upon the"}, {"count": 5, "n": 2, "ngram": "the whole"}, {"count": 4, "n": 2, "ngram": "a little"}, {"count": 4, "n": 2, "ngram": "engaged in"}, {"count": 4, "n": 2, "ngram": "the taboo"}, {"count": 3, "n": 3, "ngram": "the taboo groves"}, {"count": 3, "n": 2, "ngram": "a moment"}, {"count": 3, "n": 2, "ngram": "in particular"}, {"count": 3, "n": 2, "ngram": "like a"}] | ngram-count list | 2216 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.01 | ratio | 1098 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 38.2202 | score | 2216 |  |
| `readability.flesch_kincaid_grade` | 16.2695 | grade | 2216 |  |
| `readability.coleman_liau_index` | 11.0972 | grade | 2216 |  |
| `readability.automated_readability_index` | 17.6092 | grade | 2216 |  |
| `readability.smog_index` | 16.4897 | grade | 66 |  |
| `syntax.clause_marker_rate` | 8.3935 | markers/100 tokens | 2216 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.1516 | markers/100 tokens | 2216 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2985 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6567 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0149 | ratio | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.4776 | commas/sentence | 67 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8502 | tokens/100 tokens | 2216 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-THREE

Section ID: `s029`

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

### Section: THE FEAST OF CALABASHES

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 75 | sentences | 75 |  |
| `sentence.length.mean` | 31.1733 | tokens/sentence | 75 |  |
| `sentence.length.median` | 29 | tokens/sentence | 75 |  |
| `sentence.length.stdev` | 14.0545 | tokens | 75 |  |
| `sentence.length.percentiles` | {"p10": 15.4, "p25": 20.5, "p75": 39.5, "p90": 52.2} | tokens | 75 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 6, "16-20": 11, "21-25": 10, "26-30": 14, "31-40": 14, "41+": 18, "6-10": 1} | sentences | 75 |  |
| `sentence.length.cv` | 0.4509 | ratio | 75 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.75 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 116.9 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 0.05 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.0042 | ratio | 20 |  |
| `lexical.token_count` | 2338 | tokens | 2338 |  |
| `lexical.type_count` | 926 | types | 926 |  |
| `lexical.type_token_ratio` | 0.3961 | ratio | 2338 |  |
| `lexical.mattr` | 0.8214 | ratio | 2338 |  |
| `lexical.mtld` | 112.9237 | tokens/factor | 2338 |  |
| `lexical.hapax_ratio` | 0.272 | ratio | 2338 |  |
| `repetition.repeated_content_word_types` | 210 | types | 1171 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "whole"}, {"count": 7, "word": "arva"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "large"}, {"count": 6, "word": "little"}, {"count": 6, "word": "ti"}, {"count": 6, "word": "trees"}, {"count": 6, "word": "valley"}, {"count": 5, "word": "cocoanut"}, {"count": 5, "word": "kory-kory"}, {"count": 5, "word": "leaves"}, {"count": 5, "word": "one"}, {"count": 5, "word": "seemed"}, {"count": 5, "word": "small"}, {"count": 5, "word": "soon"}, {"count": 4, "word": "around"}, {"count": 4, "word": "bread-fruit"}, {"count": 4, "word": "crowd"}, {"count": 4, "word": "gave"}, {"count": 4, "word": "immense"}] | word-count list | 1171 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 129 | ngram types | 2338 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the whole"}, {"count": 6, "n": 2, "ngram": "the ti"}, {"count": 5, "n": 2, "ngram": "seemed to"}, {"count": 5, "n": 2, "ngram": "the valley"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 3, "ngram": "seemed to be"}, {"count": 4, "n": 2, "ngram": "the arva"}, {"count": 3, "n": 3, "ngram": "of the valley"}, {"count": 3, "n": 2, "ngram": "a single"}, {"count": 3, "n": 2, "ngram": "one of"}] | ngram-count list | 2338 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.012 | ratio | 1171 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 40.3696 | score | 2338 |  |
| `readability.flesch_kincaid_grade` | 15.3729 | grade | 2338 |  |
| `readability.coleman_liau_index` | 11.486 | grade | 2338 |  |
| `readability.automated_readability_index` | 16.7739 | grade | 2338 |  |
| `readability.smog_index` | 16.0387 | grade | 75 |  |
| `syntax.clause_marker_rate` | 8.5971 | markers/100 tokens | 2338 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0205 | markers/100 tokens | 2338 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.5333 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.56 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0133 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0133 | ratio | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1333 | commas/sentence | 75 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.2241 | tokens/100 tokens | 2338 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-FOUR

Section ID: `s031`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 151 | sentences | 151 |  |
| `sentence.length.mean` | 31.6424 | tokens/sentence | 151 |  |
| `sentence.length.median` | 30 | tokens/sentence | 151 |  |
| `sentence.length.stdev` | 17.106 | tokens | 151 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 18.0, "p75": 42.0, "p90": 52.0} | tokens | 151 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 14, "16-20": 17, "21-25": 13, "26-30": 20, "31-40": 32, "41+": 42, "6-10": 10} | sentences | 151 |  |
| `sentence.length.cv` | 0.5406 | ratio | 151 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 4.3143 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 136.5143 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.0171 | ratio | 35 |  |
| `lexical.token_count` | 4778 | tokens | 4778 |  |
| `lexical.type_count` | 1570 | types | 1570 |  |
| `lexical.type_token_ratio` | 0.3286 | ratio | 4778 |  |
| `lexical.mattr` | 0.8122 | ratio | 4778 |  |
| `lexical.mtld` | 100.7702 | tokens/factor | 4778 |  |
| `lexical.hapax_ratio` | 0.2306 | ratio | 4778 |  |
| `repetition.repeated_content_word_types` | 365 | types | 2296 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "one"}, {"count": 17, "word": "little"}, {"count": 17, "word": "upon"}, {"count": 16, "word": "artua"}, {"count": 15, "word": "moa"}, {"count": 14, "word": "kolory"}, {"count": 12, "word": "god"}, {"count": 11, "word": "kory-kory"}, {"count": 11, "word": "religious"}, {"count": 11, "word": "valley"}, {"count": 10, "word": "seemed"}, {"count": 9, "word": "head"}, {"count": 9, "word": "much"}, {"count": 9, "word": "never"}, {"count": 8, "word": "part"}, {"count": 7, "word": "canoe"}, {"count": 7, "word": "however"}, {"count": 7, "word": "image"}, {"count": 7, "word": "like"}, {"count": 7, "word": "man"}] | word-count list | 2296 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 315 | ngram types | 4778 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 15, "n": 2, "ngram": "moa artua"}, {"count": 11, "n": 2, "ngram": "the valley"}, {"count": 8, "n": 2, "ngram": "one of"}, {"count": 8, "n": 2, "ngram": "upon the"}, {"count": 7, "n": 2, "ngram": "seemed to"}, {"count": 7, "n": 2, "ngram": "the god"}, {"count": 6, "n": 3, "ngram": "of the valley"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 5, "n": 2, "ngram": "the head"}, {"count": 5, "n": 2, "ngram": "the whole"}] | ngram-count list | 4778 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0148 | ratio | 2296 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 42.5634 | score | 4778 |  |
| `readability.flesch_kincaid_grade` | 15.3428 | grade | 4778 |  |
| `readability.coleman_liau_index` | 10.2502 | grade | 4778 |  |
| `readability.automated_readability_index` | 16.313 | grade | 4778 |  |
| `readability.smog_index` | 15.5265 | grade | 148 |  |
| `syntax.clause_marker_rate` | 8.3926 | markers/100 tokens | 4778 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7254 | markers/100 tokens | 4778 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2781 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3974 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0199 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0132 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0795 | commas/sentence | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.6953 | tokens/100 tokens | 4778 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-FIVE

Section ID: `s032`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 100 | sentences | 100 |  |
| `sentence.length.mean` | 32.94 | tokens/sentence | 100 |  |
| `sentence.length.median` | 29 | tokens/sentence | 100 |  |
| `sentence.length.stdev` | 16.6864 | tokens | 100 |  |
| `sentence.length.percentiles` | {"p10": 15.9, "p25": 22.0, "p75": 40.0, "p90": 50.0} | tokens | 100 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 5, "16-20": 11, "21-25": 15, "26-30": 16, "31-40": 24, "41+": 24, "6-10": 5} | sentences | 100 |  |
| `sentence.length.cv` | 0.5066 | ratio | 100 |  |
| `paragraph.count` | 24 | paragraphs | 24 |  |
| `paragraph.sentence_count.mean` | 4.1667 | sentences/paragraph | 24 |  |
| `paragraph.word_count.mean` | 137.25 | tokens/paragraph | 24 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 24 |  |
| `dialogue.character_ratio` | 0.0369 | ratio | 24 |  |
| `lexical.token_count` | 3294 | tokens | 3294 |  |
| `lexical.type_count` | 1150 | types | 1150 |  |
| `lexical.type_token_ratio` | 0.3491 | ratio | 3294 |  |
| `lexical.mattr` | 0.8069 | ratio | 3294 |  |
| `lexical.mtld` | 101.6643 | tokens/factor | 3294 |  |
| `lexical.hapax_ratio` | 0.242 | ratio | 3294 |  |
| `repetition.repeated_content_word_types` | 264 | types | 1591 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "valley"}, {"count": 13, "word": "one"}, {"count": 11, "word": "among"}, {"count": 11, "word": "mehevi"}, {"count": 11, "word": "seen"}, {"count": 9, "word": "great"}, {"count": 9, "word": "islanders"}, {"count": 8, "word": "ever"}, {"count": 8, "word": "however"}, {"count": 8, "word": "typee"}, {"count": 7, "word": "festival"}, {"count": 7, "word": "inhabitants"}, {"count": 7, "word": "natives"}, {"count": 7, "word": "nearly"}, {"count": 6, "word": "beautiful"}, {"count": 6, "word": "beauty"}, {"count": 6, "word": "chiefs"}, {"count": 6, "word": "complexion"}, {"count": 6, "word": "islands"}, {"count": 6, "word": "might"}] | word-count list | 1591 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 235 | ngram types | 3294 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the valley"}, {"count": 7, "n": 2, "ngram": "one of"}, {"count": 6, "n": 2, "ngram": "the festival"}, {"count": 5, "n": 3, "ngram": "of the valley"}, {"count": 5, "n": 2, "ngram": "among the"}, {"count": 5, "n": 2, "ngram": "the natives"}, {"count": 5, "n": 2, "ngram": "the typee"}, {"count": 4, "n": 3, "ngram": "inhabitants of the"}, {"count": 4, "n": 3, "ngram": "one of the"}, {"count": 4, "n": 3, "ngram": "the typee valley"}] | ngram-count list | 3294 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0151 | ratio | 1591 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 35.5911 | score | 3293 |  |
| `readability.flesch_kincaid_grade` | 16.6428 | grade | 3293 |  |
| `readability.coleman_liau_index` | 11.3049 | grade | 3293 |  |
| `readability.automated_readability_index` | 17.7882 | grade | 3293 |  |
| `readability.smog_index` | 17.1936 | grade | 98 |  |
| `syntax.clause_marker_rate` | 8.5003 | markers/100 tokens | 3294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4627 | markers/100 tokens | 3294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.34 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.55 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.01 | ratio | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.25 | commas/sentence | 100 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.034 | tokens/100 tokens | 3294 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-SIX

Section ID: `s033`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 146 | sentences | 146 |  |
| `sentence.length.mean` | 31.0068 | tokens/sentence | 146 |  |
| `sentence.length.median` | 29 | tokens/sentence | 146 |  |
| `sentence.length.stdev` | 16.6341 | tokens | 146 |  |
| `sentence.length.percentiles` | {"p10": 13.0, "p25": 21.0, "p75": 39.0, "p90": 54.0} | tokens | 146 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 11, "16-20": 15, "21-25": 28, "26-30": 20, "31-40": 30, "41+": 32, "6-10": 6} | sentences | 146 |  |
| `sentence.length.cv` | 0.5365 | ratio | 146 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 4.1714 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 129.3429 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.0095 | ratio | 35 |  |
| `lexical.token_count` | 4527 | tokens | 4527 |  |
| `lexical.type_count` | 1538 | types | 1538 |  |
| `lexical.type_token_ratio` | 0.3397 | ratio | 4527 |  |
| `lexical.mattr` | 0.8085 | ratio | 4527 |  |
| `lexical.mtld` | 103.4806 | tokens/factor | 4527 |  |
| `lexical.hapax_ratio` | 0.235 | ratio | 4527 |  |
| `repetition.repeated_content_word_types` | 374 | types | 2222 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "islands"}, {"count": 16, "word": "one"}, {"count": 15, "word": "valley"}, {"count": 14, "word": "will"}, {"count": 13, "word": "however"}, {"count": 12, "word": "among"}, {"count": 11, "word": "may"}, {"count": 11, "word": "upon"}, {"count": 10, "word": "little"}, {"count": 10, "word": "mehevi"}, {"count": 10, "word": "two"}, {"count": 9, "word": "people"}, {"count": 9, "word": "typee"}, {"count": 8, "word": "many"}, {"count": 8, "word": "never"}, {"count": 8, "word": "sandwich"}, {"count": 8, "word": "time"}, {"count": 7, "word": "man"}, {"count": 7, "word": "number"}, {"count": 7, "word": "old"}] | word-count list | 2222 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 277 | ngram types | 4527 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "the valley"}, {"count": 8, "n": 3, "ngram": "in the valley"}, {"count": 8, "n": 3, "ngram": "the sandwich islands"}, {"count": 8, "n": 2, "ngram": "sandwich islands"}, {"count": 8, "n": 2, "ngram": "the sandwich"}, {"count": 5, "n": 3, "ngram": "of the sandwich"}, {"count": 5, "n": 2, "ngram": "part of"}, {"count": 4, "n": 3, "ngram": "the valley of"}, {"count": 4, "n": 3, "ngram": "valley of typee"}, {"count": 4, "n": 2, "ngram": "among the"}] | ngram-count list | 4527 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.023 | ratio | 2222 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 37.8658 | score | 4526 |  |
| `readability.flesch_kincaid_grade` | 15.8406 | grade | 4526 |  |
| `readability.coleman_liau_index` | 11.5163 | grade | 4526 |  |
| `readability.automated_readability_index` | 17.0252 | grade | 4526 |  |
| `readability.smog_index` | 16.5224 | grade | 143 |  |
| `syntax.clause_marker_rate` | 8.7254 | markers/100 tokens | 4527 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.7994 | markers/100 tokens | 4527 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3356 | ratio | 146 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.411 | ratio | 146 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0616 | ratio | 146 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1096 | ratio | 146 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0822 | commas/sentence | 146 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.723 | tokens/100 tokens | 4527 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-SEVEN

Section ID: `s034`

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

### Section: THE SOCIAL CONDITION AND GENERAL CHARACTER OF THE TYPEES

Section ID: `s035`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 89 | sentences | 89 |  |
| `sentence.length.mean` | 29.618 | tokens/sentence | 89 |  |
| `sentence.length.median` | 28 | tokens/sentence | 89 |  |
| `sentence.length.stdev` | 15.0344 | tokens | 89 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 19.0, "p75": 39.0, "p90": 50.0} | tokens | 89 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 7, "16-20": 13, "21-25": 13, "26-30": 9, "31-40": 22, "41+": 18, "6-10": 6} | sentences | 89 |  |
| `sentence.length.cv` | 0.5076 | ratio | 89 |  |
| `paragraph.count` | 16 | paragraphs | 16 |  |
| `paragraph.sentence_count.mean` | 5.5625 | sentences/paragraph | 16 |  |
| `paragraph.word_count.mean` | 164.75 | tokens/paragraph | 16 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 16 |  |
| `dialogue.character_ratio` | 0.028 | ratio | 16 |  |
| `lexical.token_count` | 2636 | tokens | 2636 |  |
| `lexical.type_count` | 1021 | types | 1021 |  |
| `lexical.type_token_ratio` | 0.3873 | ratio | 2636 |  |
| `lexical.mattr` | 0.8176 | ratio | 2636 |  |
| `lexical.mtld` | 112.5298 | tokens/factor | 2636 |  |
| `lexical.hapax_ratio` | 0.2815 | ratio | 2636 |  |
| `repetition.repeated_content_word_types` | 192 | types | 1270 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 17, "word": "one"}, {"count": 12, "word": "valley"}, {"count": 11, "word": "upon"}, {"count": 10, "word": "people"}, {"count": 10, "word": "will"}, {"count": 9, "word": "many"}, {"count": 7, "word": "among"}, {"count": 7, "word": "every"}, {"count": 7, "word": "far"}, {"count": 6, "word": "may"}, {"count": 6, "word": "property"}, {"count": 5, "word": "even"}, {"count": 5, "word": "long"}, {"count": 5, "word": "never"}, {"count": 5, "word": "typee"}, {"count": 5, "word": "typees"}, {"count": 4, "word": "anything"}, {"count": 4, "word": "character"}, {"count": 4, "word": "degree"}, {"count": 4, "word": "grove"}] | word-count list | 1270 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 111 | ngram types | 2636 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the valley"}, {"count": 5, "n": 3, "ngram": "in the valley"}, {"count": 5, "n": 2, "ngram": "the typees"}, {"count": 4, "n": 3, "ngram": "of the valley"}, {"count": 4, "n": 2, "ngram": "a single"}, {"count": 4, "n": 2, "ngram": "i will"}, {"count": 4, "n": 2, "ngram": "is far"}, {"count": 4, "n": 2, "ngram": "may be"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 3, "ngram": "in their intercourse"}] | ngram-count list | 2636 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0213 | ratio | 1270 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 44.2035 | score | 2636 |  |
| `readability.flesch_kincaid_grade` | 14.5354 | grade | 2636 |  |
| `readability.coleman_liau_index` | 10.6556 | grade | 2636 |  |
| `readability.automated_readability_index` | 15.5303 | grade | 2636 |  |
| `readability.smog_index` | 15.4148 | grade | 88 |  |
| `syntax.clause_marker_rate` | 9.9014 | markers/100 tokens | 2636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2868 | markers/100 tokens | 2636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.236 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5056 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0449 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0449 | ratio | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9888 | commas/sentence | 89 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.214 | tokens/100 tokens | 2636 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-EIGHT

Section ID: `s036`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 48 | sentences | 48 |  |
| `sentence.length.mean` | 28.0833 | tokens/sentence | 48 |  |
| `sentence.length.median` | 23.5 | tokens/sentence | 48 |  |
| `sentence.length.stdev` | 16.4035 | tokens | 48 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 17.0, "p75": 36.5, "p90": 50.3} | tokens | 48 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 4, "16-20": 9, "21-25": 10, "26-30": 5, "31-40": 6, "41+": 10, "6-10": 2} | sentences | 48 |  |
| `sentence.length.cv` | 0.5841 | ratio | 48 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 3.6923 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 103.6923 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.006 | ratio | 13 |  |
| `lexical.token_count` | 1348 | tokens | 1348 |  |
| `lexical.type_count` | 578 | types | 578 |  |
| `lexical.type_token_ratio` | 0.4288 | ratio | 1348 |  |
| `lexical.mattr` | 0.8077 | ratio | 1348 |  |
| `lexical.mtld` | 97.8938 | tokens/factor | 1348 |  |
| `lexical.hapax_ratio` | 0.3145 | ratio | 1348 |  |
| `repetition.repeated_content_word_types` | 87 | types | 648 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "fish"}, {"count": 8, "word": "one"}, {"count": 5, "word": "held"}, {"count": 5, "word": "time"}, {"count": 5, "word": "valley"}, {"count": 4, "word": "however"}, {"count": 4, "word": "raw"}, {"count": 4, "word": "small"}, {"count": 4, "word": "tapers"}, {"count": 4, "word": "ti"}, {"count": 4, "word": "upon"}, {"count": 3, "word": "along"}, {"count": 3, "word": "arrived"}, {"count": 3, "word": "cocoanut"}, {"count": 3, "word": "eat"}, {"count": 3, "word": "ever"}, {"count": 3, "word": "every"}, {"count": 3, "word": "fayaway"}, {"count": 3, "word": "first"}, {"count": 3, "word": "fishing"}] | word-count list | 648 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 47 | ngram types | 1348 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the fish"}, {"count": 5, "n": 2, "ngram": "the valley"}, {"count": 4, "n": 2, "ngram": "the ti"}, {"count": 3, "n": 3, "ngram": "of the valley"}, {"count": 3, "n": 2, "ngram": "fishing parties"}, {"count": 3, "n": 2, "ngram": "held in"}, {"count": 3, "n": 2, "ngram": "raw fish"}, {"count": 3, "n": 2, "ngram": "the inhabitants"}, {"count": 3, "n": 2, "ngram": "the typees"}, {"count": 3, "n": 2, "ngram": "towards the"}] | ngram-count list | 1348 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0278 | ratio | 648 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.4391 | score | 1348 |  |
| `readability.flesch_kincaid_grade` | 13.6282 | grade | 1348 |  |
| `readability.coleman_liau_index` | 9.8897 | grade | 1348 |  |
| `readability.automated_readability_index` | 14.3151 | grade | 1348 |  |
| `readability.smog_index` | 14.7055 | grade | 47 |  |
| `syntax.clause_marker_rate` | 7.5668 | markers/100 tokens | 1348 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3383 | markers/100 tokens | 1348 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.375 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.625 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0208 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0625 | ratio | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.75 | commas/sentence | 48 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8546 | tokens/100 tokens | 1348 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER TWENTY-NINE

Section ID: `s037`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 86 | sentences | 86 |  |
| `sentence.length.mean` | 31.2093 | tokens/sentence | 86 |  |
| `sentence.length.median` | 29.5 | tokens/sentence | 86 |  |
| `sentence.length.stdev` | 17.9554 | tokens | 86 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 19.0, "p75": 40.75, "p90": 53.5} | tokens | 86 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 7, "16-20": 17, "21-25": 10, "26-30": 7, "31-40": 17, "41+": 22, "6-10": 4} | sentences | 86 |  |
| `sentence.length.cv` | 0.5753 | ratio | 86 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 3.9091 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 122 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0455 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.0033 | ratio | 22 |  |
| `lexical.token_count` | 2684 | tokens | 2684 |  |
| `lexical.type_count` | 1034 | types | 1034 |  |
| `lexical.type_token_ratio` | 0.3852 | ratio | 2684 |  |
| `lexical.mattr` | 0.818 | ratio | 2684 |  |
| `lexical.mtld` | 99.6054 | tokens/factor | 2684 |  |
| `lexical.hapax_ratio` | 0.2802 | ratio | 2684 |  |
| `repetition.repeated_content_word_types` | 192 | types | 1313 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 22, "word": "one"}, {"count": 12, "word": "tree"}, {"count": 12, "word": "upon"}, {"count": 11, "word": "valley"}, {"count": 10, "word": "little"}, {"count": 8, "word": "birds"}, {"count": 7, "word": "among"}, {"count": 7, "word": "day"}, {"count": 7, "word": "feet"}, {"count": 7, "word": "fruit"}, {"count": 7, "word": "ground"}, {"count": 6, "word": "almost"}, {"count": 6, "word": "cocoanut"}, {"count": 6, "word": "looking"}, {"count": 6, "word": "natives"}, {"count": 6, "word": "young"}, {"count": 5, "word": "always"}, {"count": 5, "word": "less"}, {"count": 5, "word": "never"}, {"count": 5, "word": "time"}] | word-count list | 1313 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 132 | ngram types | 2684 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the valley"}, {"count": 7, "n": 2, "ngram": "one of"}, {"count": 7, "n": 2, "ngram": "the ground"}, {"count": 6, "n": 3, "ngram": "of the valley"}, {"count": 5, "n": 2, "ngram": "among the"}, {"count": 5, "n": 2, "ngram": "the birds"}, {"count": 5, "n": 2, "ngram": "the cocoanut"}, {"count": 5, "n": 2, "ngram": "the tree"}, {"count": 4, "n": 3, "ngram": "from the ground"}, {"count": 4, "n": 3, "ngram": "in the valley"}] | ngram-count list | 2684 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.019 | ratio | 1313 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.7697 | score | 2684 |  |
| `readability.flesch_kincaid_grade` | 14.8132 | grade | 2684 |  |
| `readability.coleman_liau_index` | 10.2747 | grade | 2684 |  |
| `readability.automated_readability_index` | 16.1746 | grade | 2684 |  |
| `readability.smog_index` | 14.9227 | grade | 84 |  |
| `syntax.clause_marker_rate` | 7.6751 | markers/100 tokens | 2684 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2787 | markers/100 tokens | 2684 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1395 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4767 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0349 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0465 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1744 | commas/sentence | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7511 | tokens/100 tokens | 2684 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THIRTY

Section ID: `s038`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 119 | sentences | 119 |  |
| `sentence.length.mean` | 29.8403 | tokens/sentence | 119 |  |
| `sentence.length.median` | 28 | tokens/sentence | 119 |  |
| `sentence.length.stdev` | 13.9205 | tokens | 119 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 21.0, "p75": 38.0, "p90": 49.0} | tokens | 119 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 7, "16-20": 13, "21-25": 21, "26-30": 22, "31-40": 20, "41+": 27, "6-10": 8} | sentences | 119 |  |
| `sentence.length.cv` | 0.4665 | ratio | 119 |  |
| `paragraph.count` | 34 | paragraphs | 34 |  |
| `paragraph.sentence_count.mean` | 3.5 | sentences/paragraph | 34 |  |
| `paragraph.word_count.mean` | 104.4412 | tokens/paragraph | 34 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 34 |  |
| `dialogue.character_ratio` | 0.0083 | ratio | 34 |  |
| `lexical.token_count` | 3551 | tokens | 3551 |  |
| `lexical.type_count` | 1284 | types | 1284 |  |
| `lexical.type_token_ratio` | 0.3616 | ratio | 3551 |  |
| `lexical.mattr` | 0.8151 | ratio | 3551 |  |
| `lexical.mtld` | 98.9732 | tokens/factor | 3551 |  |
| `lexical.hapax_ratio` | 0.265 | ratio | 3551 |  |
| `repetition.repeated_content_word_types` | 259 | types | 1695 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 26, "word": "upon"}, {"count": 17, "word": "one"}, {"count": 17, "word": "taboo"}, {"count": 9, "word": "valley"}, {"count": 8, "word": "face"}, {"count": 8, "word": "like"}, {"count": 8, "word": "operation"}, {"count": 7, "word": "countenance"}, {"count": 7, "word": "tattooing"}, {"count": 6, "word": "away"}, {"count": 6, "word": "king"}, {"count": 6, "word": "little"}, {"count": 6, "word": "natives"}, {"count": 5, "word": "artist"}, {"count": 5, "word": "employed"}, {"count": 5, "word": "every"}, {"count": 5, "word": "first"}, {"count": 5, "word": "hand"}, {"count": 5, "word": "last"}, {"count": 5, "word": "now"}] | word-count list | 1695 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 167 | ngram types | 3551 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the valley"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "my face"}, {"count": 6, "n": 2, "ngram": "the operation"}, {"count": 6, "n": 2, "ngram": "the taboo"}, {"count": 5, "n": 3, "ngram": "of the taboo"}, {"count": 5, "n": 2, "ngram": "at last"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "the king"}, {"count": 5, "n": 2, "ngram": "the natives"}] | ngram-count list | 3551 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0201 | ratio | 1695 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.1601 | score | 3551 |  |
| `readability.flesch_kincaid_grade` | 15.0582 | grade | 3551 |  |
| `readability.coleman_liau_index` | 10.7453 | grade | 3551 |  |
| `readability.automated_readability_index` | 15.7898 | grade | 3551 |  |
| `readability.smog_index` | 15.8813 | grade | 117 |  |
| `syntax.clause_marker_rate` | 8.4765 | markers/100 tokens | 3551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.365 | markers/100 tokens | 3551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3529 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4706 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0336 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2353 | commas/sentence | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4081 | tokens/100 tokens | 3551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THIRTY-ONE

Section ID: `s039`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 61 | sentences | 61 |  |
| `sentence.length.mean` | 28.9344 | tokens/sentence | 61 |  |
| `sentence.length.median` | 25 | tokens/sentence | 61 |  |
| `sentence.length.stdev` | 18.1658 | tokens | 61 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 16.0, "p75": 40.0, "p90": 57.0} | tokens | 61 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 7, "16-20": 9, "21-25": 8, "26-30": 7, "31-40": 8, "41+": 15, "6-10": 2} | sentences | 61 |  |
| `sentence.length.cv` | 0.6278 | ratio | 61 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 2.6522 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 76.7391 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.0035 | ratio | 23 |  |
| `lexical.token_count` | 1765 | tokens | 1765 |  |
| `lexical.type_count` | 754 | types | 754 |  |
| `lexical.type_token_ratio` | 0.4272 | ratio | 1765 |  |
| `lexical.mattr` | 0.8142 | ratio | 1765 |  |
| `lexical.mtld` | 104.5828 | tokens/factor | 1765 |  |
| `lexical.hapax_ratio` | 0.3167 | ratio | 1765 |  |
| `repetition.repeated_content_word_types` | 123 | types | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "upon"}, {"count": 8, "word": "one"}, {"count": 5, "word": "every"}, {"count": 5, "word": "little"}, {"count": 5, "word": "whether"}, {"count": 4, "word": "end"}, {"count": 4, "word": "hair"}, {"count": 4, "word": "like"}, {"count": 4, "word": "never"}, {"count": 4, "word": "nothing"}, {"count": 4, "word": "oil"}, {"count": 4, "word": "savages"}, {"count": 4, "word": "sometimes"}, {"count": 4, "word": "water"}, {"count": 3, "word": "among"}, {"count": 3, "word": "beautiful"}, {"count": 3, "word": "custom"}, {"count": 3, "word": "day"}, {"count": 3, "word": "first"}, {"count": 3, "word": "girls"}] | word-count list | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 73 | ngram types | 1765 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 4, "n": 2, "ngram": "whether it"}, {"count": 3, "n": 2, "ngram": "produced by"}, {"count": 3, "n": 2, "ngram": "the hair"}, {"count": 3, "n": 2, "ngram": "the king"}, {"count": 3, "n": 2, "ngram": "the stream"}, {"count": 3, "n": 2, "ngram": "the typee"}, {"count": 3, "n": 2, "ngram": "upon the"}, {"count": 2, "n": 3, "ngram": "a sort of"}, {"count": 2, "n": 3, "ngram": "for the hair"}, {"count": 2, "n": 3, "ngram": "in the act"}] | ngram-count list | 1765 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0175 | ratio | 859 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 41.8465 | score | 1765 |  |
| `readability.flesch_kincaid_grade` | 15.5425 | grade | 1765 |  |
| `readability.coleman_liau_index` | 10.2624 | grade | 1765 |  |
| `readability.automated_readability_index` | 16.5145 | grade | 1765 |  |
| `readability.smog_index` | 16.1608 | grade | 54 |  |
| `syntax.clause_marker_rate` | 8.4986 | markers/100 tokens | 1765 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.796 | markers/100 tokens | 1765 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3443 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5574 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0164 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8689 | commas/sentence | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5297 | tokens/100 tokens | 1765 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THIRTY-TWO

Section ID: `s040`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 116 | sentences | 116 |  |
| `sentence.length.mean` | 31.4224 | tokens/sentence | 116 |  |
| `sentence.length.median` | 28 | tokens/sentence | 116 |  |
| `sentence.length.stdev` | 15.1214 | tokens | 116 |  |
| `sentence.length.percentiles` | {"p10": 14.0, "p25": 20.75, "p75": 39.0, "p90": 53.0} | tokens | 116 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 8, "16-20": 15, "21-25": 13, "26-30": 24, "31-40": 24, "41+": 26, "6-10": 5} | sentences | 116 |  |
| `sentence.length.cv` | 0.4812 | ratio | 116 |  |
| `paragraph.count` | 36 | paragraphs | 36 |  |
| `paragraph.sentence_count.mean` | 3.2222 | sentences/paragraph | 36 |  |
| `paragraph.word_count.mean` | 101.25 | tokens/paragraph | 36 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 36 |  |
| `dialogue.character_ratio` | 0.0042 | ratio | 36 |  |
| `lexical.token_count` | 3645 | tokens | 3645 |  |
| `lexical.type_count` | 1220 | types | 1220 |  |
| `lexical.type_token_ratio` | 0.3347 | ratio | 3645 |  |
| `lexical.mattr` | 0.8089 | ratio | 3645 |  |
| `lexical.mtld` | 104.8566 | tokens/factor | 3645 |  |
| `lexical.hapax_ratio` | 0.231 | ratio | 3645 |  |
| `repetition.repeated_content_word_types` | 287 | types | 1692 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "upon"}, {"count": 12, "word": "kory-kory"}, {"count": 12, "word": "one"}, {"count": 11, "word": "still"}, {"count": 11, "word": "ti"}, {"count": 11, "word": "time"}, {"count": 10, "word": "three"}, {"count": 8, "word": "although"}, {"count": 8, "word": "now"}, {"count": 8, "word": "savages"}, {"count": 7, "word": "day"}, {"count": 7, "word": "packages"}, {"count": 7, "word": "valley"}, {"count": 6, "word": "ever"}, {"count": 6, "word": "head"}, {"count": 6, "word": "house"}, {"count": 6, "word": "islanders"}, {"count": 6, "word": "just"}, {"count": 6, "word": "might"}, {"count": 6, "word": "seemed"}] | word-count list | 1692 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 210 | ngram types | 3645 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "the ti"}, {"count": 6, "n": 2, "ngram": "the savages"}, {"count": 5, "n": 2, "ngram": "the natives"}, {"count": 5, "n": 2, "ngram": "the valley"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 2, "ngram": "one of"}, {"count": 4, "n": 2, "ngram": "seemed to"}, {"count": 4, "n": 2, "ngram": "the ground"}, {"count": 4, "n": 2, "ngram": "the pi-pi"}, {"count": 3, "n": 3, "ngram": "of the natives"}] | ngram-count list | 3645 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0142 | ratio | 1692 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 43.296 | score | 3645 |  |
| `readability.flesch_kincaid_grade` | 15.0945 | grade | 3645 |  |
| `readability.coleman_liau_index` | 10.4851 | grade | 3645 |  |
| `readability.automated_readability_index` | 16.2208 | grade | 3645 |  |
| `readability.smog_index` | 15.9143 | grade | 115 |  |
| `syntax.clause_marker_rate` | 9.5473 | markers/100 tokens | 3645 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4321 | markers/100 tokens | 3645 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3707 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4224 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.069 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0517 | ratio | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.319 | commas/sentence | 116 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5364 | tokens/100 tokens | 3645 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THIRTY-THREE

Section ID: `s041`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 61 | sentences | 61 |  |
| `sentence.length.mean` | 30.8525 | tokens/sentence | 61 |  |
| `sentence.length.median` | 26 | tokens/sentence | 61 |  |
| `sentence.length.stdev` | 20.3404 | tokens | 61 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 17.0, "p75": 40.0, "p90": 54.0} | tokens | 61 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 7, "16-20": 8, "21-25": 6, "26-30": 5, "31-40": 12, "41+": 15, "6-10": 6} | sentences | 61 |  |
| `sentence.length.cv` | 0.6593 | ratio | 61 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 3.3889 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 104.5556 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0556 | ratio | 18 |  |
| `dialogue.character_ratio` | 0.0878 | ratio | 18 |  |
| `lexical.token_count` | 1882 | tokens | 1882 |  |
| `lexical.type_count` | 710 | types | 710 |  |
| `lexical.type_token_ratio` | 0.3773 | ratio | 1882 |  |
| `lexical.mattr` | 0.8014 | ratio | 1882 |  |
| `lexical.mtld` | 87.9449 | tokens/factor | 1882 |  |
| `lexical.hapax_ratio` | 0.2593 | ratio | 1882 |  |
| `repetition.repeated_content_word_types` | 147 | types | 866 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "house"}, {"count": 7, "word": "upon"}, {"count": 7, "word": "valley"}, {"count": 6, "word": "now"}, {"count": 5, "word": "ah"}, {"count": 5, "word": "attempt"}, {"count": 5, "word": "come"}, {"count": 5, "word": "kanaka"}, {"count": 5, "word": "might"}, {"count": 5, "word": "night"}, {"count": 4, "word": "always"}, {"count": 4, "word": "day"}, {"count": 4, "word": "escape"}, {"count": 4, "word": "even"}, {"count": 4, "word": "go"}, {"count": 4, "word": "hours"}, {"count": 4, "word": "islanders"}, {"count": 4, "word": "just"}, {"count": 4, "word": "like"}, {"count": 4, "word": "marnoo"}] | word-count list | 866 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 76 | ngram types | 1882 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the house"}, {"count": 5, "n": 2, "ngram": "the valley"}, {"count": 4, "n": 2, "ngram": "ah then"}, {"count": 4, "n": 2, "ngram": "the islanders"}, {"count": 4, "n": 2, "ngram": "you see"}, {"count": 3, "n": 2, "ngram": "my mat"}, {"count": 3, "n": 2, "ngram": "my side"}, {"count": 3, "n": 2, "ngram": "obliged to"}, {"count": 3, "n": 2, "ngram": "the attempt"}, {"count": 3, "n": 2, "ngram": "the natives"}] | ngram-count list | 1882 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0358 | ratio | 866 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.3786 | score | 1882 |  |
| `readability.flesch_kincaid_grade` | 14.4433 | grade | 1882 |  |
| `readability.coleman_liau_index` | 9.4351 | grade | 1882 |  |
| `readability.automated_readability_index` | 15.2231 | grade | 1882 |  |
| `readability.smog_index` | 15.0211 | grade | 60 |  |
| `syntax.clause_marker_rate` | 9.0329 | markers/100 tokens | 1882 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7821 | markers/100 tokens | 1882 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1967 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.6557 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1148 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0984 | ratio | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3279 | commas/sentence | 61 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.1785 | tokens/100 tokens | 1882 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER THIRTY-FOUR

Section ID: `s042`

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

### Section: THE ESCAPE

Section ID: `s043`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 125 | sentences | 125 |  |
| `sentence.length.mean` | 29.4 | tokens/sentence | 125 |  |
| `sentence.length.median` | 26 | tokens/sentence | 125 |  |
| `sentence.length.stdev` | 16.2323 | tokens | 125 |  |
| `sentence.length.percentiles` | {"p10": 12.0, "p25": 18.0, "p75": 37.0, "p90": 49.0} | tokens | 125 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 10, "16-20": 21, "21-25": 21, "26-30": 11, "31-40": 29, "41+": 23, "6-10": 8} | sentences | 125 |  |
| `sentence.length.cv` | 0.5521 | ratio | 125 |  |
| `paragraph.count` | 32 | paragraphs | 32 |  |
| `paragraph.sentence_count.mean` | 3.9062 | sentences/paragraph | 32 |  |
| `paragraph.word_count.mean` | 114.8438 | tokens/paragraph | 32 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 32 |  |
| `dialogue.character_ratio` | 0.0066 | ratio | 32 |  |
| `lexical.token_count` | 3675 | tokens | 3675 |  |
| `lexical.type_count` | 1070 | types | 1070 |  |
| `lexical.type_token_ratio` | 0.2912 | ratio | 3675 |  |
| `lexical.mattr` | 0.8113 | ratio | 3675 |  |
| `lexical.mtld` | 98.8122 | tokens/factor | 3675 |  |
| `lexical.hapax_ratio` | 0.1818 | ratio | 3675 |  |
| `repetition.repeated_content_word_types` | 311 | types | 1662 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "upon"}, {"count": 12, "word": "boat"}, {"count": 12, "word": "now"}, {"count": 12, "word": "savages"}, {"count": 11, "word": "kory-kory"}, {"count": 11, "word": "one"}, {"count": 11, "word": "still"}, {"count": 10, "word": "every"}, {"count": 10, "word": "karakoee"}, {"count": 10, "word": "natives"}, {"count": 10, "word": "sea"}, {"count": 10, "word": "towards"}, {"count": 9, "word": "moment"}, {"count": 9, "word": "several"}, {"count": 9, "word": "us"}, {"count": 8, "word": "mow-mow"}, {"count": 8, "word": "toby"}, {"count": 7, "word": "appeared"}, {"count": 7, "word": "arrived"}, {"count": 7, "word": "bay"}] | word-count list | 1662 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 326 | ngram types | 3675 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the sea"}, {"count": 9, "n": 2, "ngram": "the boat"}, {"count": 8, "n": 2, "ngram": "the savages"}, {"count": 7, "n": 2, "ngram": "i saw"}, {"count": 7, "n": 2, "ngram": "several of"}, {"count": 7, "n": 2, "ngram": "the natives"}, {"count": 7, "n": 2, "ngram": "the water"}, {"count": 7, "n": 2, "ngram": "upon the"}, {"count": 6, "n": 2, "ngram": "the kanaka"}, {"count": 6, "n": 2, "ngram": "the shore"}] | ngram-count list | 3675 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0126 | ratio | 1662 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 50.9008 | score | 3675 |  |
| `readability.flesch_kincaid_grade` | 13.5224 | grade | 3675 |  |
| `readability.coleman_liau_index` | 9.1437 | grade | 3675 |  |
| `readability.automated_readability_index` | 14.1689 | grade | 3675 |  |
| `readability.smog_index` | 14.3805 | grade | 124 |  |
| `syntax.clause_marker_rate` | 9.9864 | markers/100 tokens | 3675 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.1701 | markers/100 tokens | 3675 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.256 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.496 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.056 | ratio | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.056 | commas/sentence | 125 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3333 | tokens/100 tokens | 3675 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE STORY OF TOBY

Section ID: `s044`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 193 | sentences | 193 |  |
| `sentence.length.mean` | 26.3057 | tokens/sentence | 193 |  |
| `sentence.length.median` | 25 | tokens/sentence | 193 |  |
| `sentence.length.stdev` | 12.5922 | tokens | 193 |  |
| `sentence.length.percentiles` | {"p10": 12.2, "p25": 19.0, "p75": 33.0, "p90": 43.8} | tokens | 193 |  |
| `sentence.length.histogram` | {"0-5": 9, "11-15": 15, "16-20": 28, "21-25": 41, "26-30": 32, "31-40": 34, "41+": 26, "6-10": 8} | sentences | 193 |  |
| `sentence.length.cv` | 0.4787 | ratio | 193 |  |
| `paragraph.count` | 69 | paragraphs | 69 |  |
| `paragraph.sentence_count.mean` | 2.7971 | sentences/paragraph | 69 |  |
| `paragraph.word_count.mean` | 73.5797 | tokens/paragraph | 69 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1739 | ratio | 69 |  |
| `dialogue.character_ratio` | 0.0821 | ratio | 69 |  |
| `lexical.token_count` | 5077 | tokens | 5077 |  |
| `lexical.type_count` | 1249 | types | 1249 |  |
| `lexical.type_token_ratio` | 0.246 | ratio | 5077 |  |
| `lexical.mattr` | 0.8225 | ratio | 5077 |  |
| `lexical.mtld` | 99.4988 | tokens/factor | 5077 |  |
| `lexical.hapax_ratio` | 0.158 | ratio | 5077 |  |
| `repetition.repeated_content_word_types` | 350 | types | 2314 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 46, "word": "toby"}, {"count": 32, "word": "jimmy"}, {"count": 27, "word": "now"}, {"count": 26, "word": "valley"}, {"count": 22, "word": "old"}, {"count": 21, "word": "said"}, {"count": 19, "word": "upon"}, {"count": 17, "word": "nukuheva"}, {"count": 17, "word": "will"}, {"count": 16, "word": "came"}, {"count": 16, "word": "sailor"}, {"count": 15, "word": "natives"}, {"count": 14, "word": "one"}, {"count": 14, "word": "time"}, {"count": 13, "word": "going"}, {"count": 12, "word": "beach"}, {"count": 12, "word": "comrade"}, {"count": 12, "word": "go"}, {"count": 12, "word": "two"}, {"count": 11, "word": "back"}] | word-count list | 2314 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 432 | ngram types | 5077 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 20, "n": 2, "ngram": "the valley"}, {"count": 13, "n": 2, "ngram": "the natives"}, {"count": 12, "n": 2, "ngram": "the beach"}, {"count": 11, "n": 2, "ngram": "the old"}, {"count": 10, "n": 2, "ngram": "my comrade"}, {"count": 10, "n": 2, "ngram": "the sailor"}, {"count": 8, "n": 2, "ngram": "at last"}, {"count": 8, "n": 2, "ngram": "the bay"}, {"count": 8, "n": 2, "ngram": "the rest"}, {"count": 7, "n": 2, "ngram": "the mountain"}] | ngram-count list | 5077 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0216 | ratio | 2314 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.9771 | score | 5076 |  |
| `readability.flesch_kincaid_grade` | 11.0775 | grade | 5076 |  |
| `readability.coleman_liau_index` | 7.658 | grade | 5076 |  |
| `readability.automated_readability_index` | 11.5405 | grade | 5076 |  |
| `readability.smog_index` | 11.386 | grade | 191 |  |
| `syntax.clause_marker_rate` | 10.6559 | markers/100 tokens | 5077 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2984 | markers/100 tokens | 5077 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1658 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3782 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0259 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0155 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.3523 | commas/sentence | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0833 | tokens/100 tokens | 5077 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
