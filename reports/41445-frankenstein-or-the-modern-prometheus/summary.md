# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `697acbaa8a5488487c56c963ffaa8587a445c89f9ccc65cc1e698e22b9a11367`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:34:45Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## Frankenstein; or, The modern Prometheus

- Document ID: `doc-da297fffd743`
- Author: Mary Wollstonecraft Shelley
- Source: `41445.txt`
- Sections: 31
- Paragraphs: 825
- Tokens: 72625

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3156 | sentences | 3156 |  |
| `sentence.length.mean` | 23.0117 | tokens/sentence | 3156 |  |
| `sentence.length.median` | 21 | tokens/sentence | 3156 |  |
| `sentence.length.stdev` | 13.8622 | tokens | 3156 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 14.0, "p75": 30.0, "p90": 41.0} | tokens | 3156 |  |
| `sentence.length.histogram` | {"0-5": 234, "11-15": 446, "16-20": 549, "21-25": 481, "26-30": 385, "31-40": 443, "41+": 319, "6-10": 299} | sentences | 3156 |  |
| `sentence.length.cv` | 0.6024 | ratio | 3156 |  |
| `paragraph.count` | 825 | paragraphs | 825 |  |
| `paragraph.sentence_count.mean` | 3.8255 | sentences/paragraph | 825 |  |
| `paragraph.word_count.mean` | 88.0303 | tokens/paragraph | 825 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3867 | ratio | 825 |  |
| `dialogue.character_ratio` | 0.1753 | ratio | 825 |  |
| `lexical.token_count` | 72625 | tokens | 72625 |  |
| `lexical.type_count` | 6843 | types | 6843 |  |
| `lexical.type_token_ratio` | 0.0942 | ratio | 72625 |  |
| `lexical.mattr` | 0.8037 | ratio | 72625 |  |
| `lexical.mtld` | 90.2915 | tokens/factor | 72625 |  |
| `lexical.hapax_ratio` | 0.0414 | ratio | 72625 |  |
| `repetition.repeated_content_word_types` | 3712 | types | 33360 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 196, "word": "one"}, {"count": 187, "word": "will"}, {"count": 163, "word": "now"}, {"count": 160, "word": "yet"}, {"count": 129, "word": "man"}, {"count": 128, "word": "father"}, {"count": 123, "word": "upon"}, {"count": 118, "word": "every"}, {"count": 111, "word": "might"}, {"count": 111, "word": "time"}, {"count": 110, "word": "life"}, {"count": 107, "word": "said"}, {"count": 106, "word": "may"}, {"count": 105, "word": "shall"}, {"count": 101, "word": "first"}, {"count": 99, "word": "eyes"}, {"count": 94, "word": "saw"}, {"count": 91, "word": "towards"}, {"count": 89, "word": "elizabeth"}, {"count": 87, "word": "mind"}] | word-count list | 33360 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 10912 | ngram types | 72625 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 89, "n": 2, "ngram": "my father"}, {"count": 49, "n": 2, "ngram": "my heart"}, {"count": 47, "n": 2, "ngram": "i shall"}, {"count": 47, "n": 2, "ngram": "i will"}, {"count": 46, "n": 2, "ngram": "i felt"}, {"count": 46, "n": 2, "ngram": "i saw"}, {"count": 44, "n": 2, "ngram": "my eyes"}, {"count": 41, "n": 2, "ngram": "the cottage"}, {"count": 41, "n": 2, "ngram": "the sun"}, {"count": 41, "n": 2, "ngram": "you will"}] | ngram-count list | 72625 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0243 | ratio | 33360 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.9694 | score | 72610 |  |
| `readability.flesch_kincaid_grade` | 11.1832 | grade | 72610 |  |
| `readability.coleman_liau_index` | 8.9652 | grade | 72610 |  |
| `readability.automated_readability_index` | 11.2251 | grade | 72610 |  |
| `readability.smog_index` | 13.2499 | grade | 3073 |  |
| `syntax.clause_marker_rate` | 11.0981 | markers/100 tokens | 72625 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.7353 | markers/100 tokens | 72625 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1885 | ratio | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1065 | ratio | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0637 | ratio | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0551 | ratio | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.84 | commas/sentence | 3156 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2406 | tokens/100 tokens | 72625 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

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
| `repetition.repeated_content_word_types` | 0 | types | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 13 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 6 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 46.605 | score | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 9.74 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 13.0933 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.automated_readability_index` | 9.69 | grade | 12 | short sample: 12 words is below configured min_words=30 |
| `readability.smog_index` | 14.5546 | grade | 1 | short sample: 12 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 1 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 13 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRANKENSTEIN;

Section ID: `s002`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 32 | sentences | 32 |  |
| `sentence.length.mean` | 19.7812 | tokens/sentence | 32 |  |
| `sentence.length.median` | 11.5 | tokens/sentence | 32 |  |
| `sentence.length.stdev` | 19.6782 | tokens | 32 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 2.75, "p75": 33.25, "p90": 46.5} | tokens | 32 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 4, "16-20": 1, "21-25": 3, "26-30": 1, "31-40": 3, "41+": 6, "6-10": 4} | sentences | 32 |  |
| `sentence.length.cv` | 0.9948 | ratio | 32 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 1.8824 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 37.2353 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 17 |  |
| `dialogue.character_ratio` | 0 | ratio | 17 |  |
| `lexical.token_count` | 633 | tokens | 633 |  |
| `lexical.type_count` | 332 | types | 332 |  |
| `lexical.type_token_ratio` | 0.5245 | ratio | 633 |  |
| `lexical.mattr` | 0.7987 | ratio | 633 |  |
| `lexical.mtld` | 93.5425 | tokens/factor | 633 |  |
| `lexical.hapax_ratio` | 0.4076 | ratio | 633 |  |
| `repetition.repeated_content_word_types` | 34 | types | 308 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 4, "word": "story"}, {"count": 3, "word": "author"}, {"count": 3, "word": "human"}, {"count": 3, "word": "lost"}, {"count": 3, "word": "tale"}, {"count": 2, "word": "amusement"}, {"count": 2, "word": "combinations"}, {"count": 2, "word": "event"}, {"count": 2, "word": "existing"}, {"count": 2, "word": "fiction"}, {"count": 2, "word": "following"}, {"count": 2, "word": "founded"}, {"count": 2, "word": "friends"}, {"count": 2, "word": "however"}, {"count": 2, "word": "imagination"}, {"count": 2, "word": "impossible"}, {"count": 2, "word": "interest"}, {"count": 2, "word": "means"}, {"count": 2, "word": "occurrence"}, {"count": 2, "word": "one"}] | word-count list | 308 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11 | ngram types | 633 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 3, "n": 2, "ngram": "of human"}, {"count": 2, "n": 3, "ngram": "by no means"}, {"count": 2, "n": 3, "ngram": "event on which"}, {"count": 2, "n": 3, "ngram": "the event on"}, {"count": 2, "n": 2, "ngram": "event on"}, {"count": 2, "n": 2, "ngram": "no means"}, {"count": 2, "n": 2, "ngram": "paradise lost"}, {"count": 2, "n": 2, "ngram": "partly as"}, {"count": 2, "n": 2, "ngram": "the author"}, {"count": 2, "n": 2, "ngram": "the event"}] | ngram-count list | 633 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0195 | ratio | 308 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 39.9087 | score | 631 |  |
| `readability.flesch_kincaid_grade` | 14.2244 | grade | 631 |  |
| `readability.coleman_liau_index` | 11.1323 | grade | 631 |  |
| `readability.automated_readability_index` | 14.191 | grade | 631 |  |
| `readability.smog_index` | 15.7425 | grade | 24 | SMOG is unreliable with fewer than 30 sentences (found 24) |
| `syntax.clause_marker_rate` | 8.8468 | markers/100 tokens | 633 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2654 | markers/100 tokens | 633 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3125 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0625 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4688 | commas/sentence | 32 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7378 | tokens/100 tokens | 633 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRANKENSTEIN;

Section ID: `s003`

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

### Section: OR, THE

Section ID: `s004`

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

### Section: _MODERN PROMETHEUS._

Section ID: `s005`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 223 | sentences | 223 |  |
| `sentence.length.mean` | 21.7803 | tokens/sentence | 223 |  |
| `sentence.length.median` | 20 | tokens/sentence | 223 |  |
| `sentence.length.stdev` | 13.603 | tokens | 223 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 12.0, "p75": 29.0, "p90": 41.0} | tokens | 223 |  |
| `sentence.length.histogram` | {"0-5": 30, "11-15": 29, "16-20": 43, "21-25": 37, "26-30": 24, "31-40": 22, "41+": 25, "6-10": 13} | sentences | 223 |  |
| `sentence.length.cv` | 0.6246 | ratio | 223 |  |
| `paragraph.count` | 76 | paragraphs | 76 |  |
| `paragraph.sentence_count.mean` | 2.9342 | sentences/paragraph | 76 |  |
| `paragraph.word_count.mean` | 63.9079 | tokens/paragraph | 76 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0921 | ratio | 76 |  |
| `dialogue.character_ratio` | 0.0972 | ratio | 76 |  |
| `lexical.token_count` | 4857 | tokens | 4857 |  |
| `lexical.type_count` | 1428 | types | 1428 |  |
| `lexical.type_token_ratio` | 0.294 | ratio | 4857 |  |
| `lexical.mattr` | 0.8191 | ratio | 4857 |  |
| `lexical.mtld` | 102.6672 | tokens/factor | 4857 |  |
| `lexical.hapax_ratio` | 0.1946 | ratio | 4857 |  |
| `repetition.repeated_content_word_types` | 383 | types | 2215 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 25, "word": "will"}, {"count": 21, "word": "may"}, {"count": 16, "word": "one"}, {"count": 16, "word": "yet"}, {"count": 15, "word": "shall"}, {"count": 12, "word": "day"}, {"count": 12, "word": "friend"}, {"count": 12, "word": "ice"}, {"count": 12, "word": "man"}, {"count": 11, "word": "never"}, {"count": 9, "word": "every"}, {"count": 9, "word": "life"}, {"count": 8, "word": "dear"}, {"count": 8, "word": "many"}, {"count": 8, "word": "now"}, {"count": 8, "word": "towards"}, {"count": 8, "word": "vessel"}, {"count": 8, "word": "voyage"}, {"count": 8, "word": "well"}, {"count": 7, "word": "letter"}] | word-count list | 2215 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 265 | ngram types | 4857 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 11, "n": 2, "ngram": "i shall"}, {"count": 8, "n": 2, "ngram": "a man"}, {"count": 8, "n": 2, "ngram": "you will"}, {"count": 7, "n": 2, "ngram": "the ice"}, {"count": 6, "n": 2, "ngram": "i may"}, {"count": 6, "n": 2, "ngram": "my dear"}, {"count": 6, "n": 2, "ngram": "the stranger"}, {"count": 5, "n": 2, "ngram": "a friend"}, {"count": 5, "n": 2, "ngram": "a little"}, {"count": 5, "n": 2, "ngram": "the greatest"}] | ngram-count list | 4857 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0176 | ratio | 2215 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.567 | score | 4851 |  |
| `readability.flesch_kincaid_grade` | 11.1081 | grade | 4851 |  |
| `readability.coleman_liau_index` | 8.8641 | grade | 4851 |  |
| `readability.automated_readability_index` | 10.9028 | grade | 4851 |  |
| `readability.smog_index` | 13.2797 | grade | 210 |  |
| `syntax.clause_marker_rate` | 11.2827 | markers/100 tokens | 4857 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4149 | markers/100 tokens | 4857 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1794 | ratio | 223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3408 | ratio | 223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0493 | ratio | 223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0224 | ratio | 223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6951 | commas/sentence | 223 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.503 | tokens/100 tokens | 4857 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRANKENSTEIN;

Section ID: `s006`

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
| `repetition.repeated_content_word_types` | 0 | types | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 4 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 2 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 54.725 | score | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 6.62 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 7.67 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.automated_readability_index` | 5.2975 | grade | 4 | short sample: 4 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 4 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 25 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 4 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER I.

Section ID: `s007`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 118 | sentences | 118 |  |
| `sentence.length.mean` | 24.9915 | tokens/sentence | 118 |  |
| `sentence.length.median` | 22 | tokens/sentence | 118 |  |
| `sentence.length.stdev` | 14.2088 | tokens | 118 |  |
| `sentence.length.percentiles` | {"p10": 10.7, "p25": 15.0, "p75": 32.0, "p90": 44.0} | tokens | 118 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 19, "16-20": 21, "21-25": 21, "26-30": 11, "31-40": 21, "41+": 13, "6-10": 10} | sentences | 118 |  |
| `sentence.length.cv` | 0.5685 | ratio | 118 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 4.2143 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 105.3214 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.0251 | ratio | 28 |  |
| `lexical.token_count` | 2949 | tokens | 2949 |  |
| `lexical.type_count` | 1042 | types | 1042 |  |
| `lexical.type_token_ratio` | 0.3533 | ratio | 2949 |  |
| `lexical.mattr` | 0.8089 | ratio | 2949 |  |
| `lexical.mtld` | 97.724 | tokens/factor | 2949 |  |
| `lexical.hapax_ratio` | 0.2486 | ratio | 2949 |  |
| `repetition.repeated_content_word_types` | 222 | types | 1377 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 21, "word": "father"}, {"count": 9, "word": "years"}, {"count": 8, "word": "elizabeth"}, {"count": 8, "word": "time"}, {"count": 7, "word": "became"}, {"count": 7, "word": "favourite"}, {"count": 7, "word": "house"}, {"count": 7, "word": "mind"}, {"count": 7, "word": "never"}, {"count": 7, "word": "one"}, {"count": 7, "word": "us"}, {"count": 6, "word": "agrippa"}, {"count": 6, "word": "read"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "although"}, {"count": 5, "word": "application"}, {"count": 5, "word": "beaufort"}, {"count": 5, "word": "entirely"}, {"count": 5, "word": "little"}] | word-count list | 1377 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 113 | ngram types | 2949 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "my father"}, {"count": 5, "n": 3, "ngram": "my father had"}, {"count": 5, "n": 2, "ngram": "father had"}, {"count": 4, "n": 3, "ngram": "with the greatest"}, {"count": 4, "n": 2, "ngram": "one of"}, {"count": 4, "n": 2, "ngram": "our house"}, {"count": 4, "n": 2, "ngram": "the greatest"}, {"count": 4, "n": 2, "ngram": "the world"}, {"count": 3, "n": 2, "ngram": "albertus magnus"}, {"count": 3, "n": 2, "ngram": "cornelius agrippa"}] | ngram-count list | 2949 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0203 | ratio | 1377 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 47.9274 | score | 2949 |  |
| `readability.flesch_kincaid_grade` | 12.783 | grade | 2949 |  |
| `readability.coleman_liau_index` | 10.5373 | grade | 2949 |  |
| `readability.automated_readability_index` | 13.1112 | grade | 2949 |  |
| `readability.smog_index` | 14.7704 | grade | 118 |  |
| `syntax.clause_marker_rate` | 10.7494 | markers/100 tokens | 2949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3065 | markers/100 tokens | 2949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1525 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3898 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0254 | ratio | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6271 | commas/sentence | 118 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.492 | tokens/100 tokens | 2949 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s008`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 94 | sentences | 94 |  |
| `sentence.length.mean` | 23.5957 | tokens/sentence | 94 |  |
| `sentence.length.median` | 21 | tokens/sentence | 94 |  |
| `sentence.length.stdev` | 12.0516 | tokens | 94 |  |
| `sentence.length.percentiles` | {"p10": 10.3, "p25": 15.25, "p75": 30.5, "p90": 38.7} | tokens | 94 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 14, "16-20": 21, "21-25": 13, "26-30": 12, "31-40": 17, "41+": 7, "6-10": 8} | sentences | 94 |  |
| `sentence.length.cv` | 0.5108 | ratio | 94 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 4.9474 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 116.7368 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1053 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.2307 | ratio | 19 |  |
| `lexical.token_count` | 2218 | tokens | 2218 |  |
| `lexical.type_count` | 817 | types | 817 |  |
| `lexical.type_token_ratio` | 0.3683 | ratio | 2218 |  |
| `lexical.mattr` | 0.8067 | ratio | 2218 |  |
| `lexical.mtld` | 97.1001 | tokens/factor | 2218 |  |
| `lexical.hapax_ratio` | 0.2547 | ratio | 2218 |  |
| `repetition.repeated_content_word_types` | 169 | types | 1046 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "m"}, {"count": 9, "word": "upon"}, {"count": 8, "word": "little"}, {"count": 8, "word": "science"}, {"count": 7, "word": "natural"}, {"count": 7, "word": "philosophy"}, {"count": 6, "word": "elizabeth"}, {"count": 6, "word": "made"}, {"count": 6, "word": "said"}, {"count": 6, "word": "time"}, {"count": 5, "word": "books"}, {"count": 5, "word": "day"}, {"count": 5, "word": "ever"}, {"count": 5, "word": "krempe"}, {"count": 5, "word": "lecture"}, {"count": 5, "word": "modern"}, {"count": 5, "word": "must"}, {"count": 5, "word": "now"}, {"count": 5, "word": "professor"}, {"count": 5, "word": "reflections"}] | word-count list | 1046 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 106 | ngram types | 2218 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "natural philosophy"}, {"count": 5, "n": 2, "ngram": "m krempe"}, {"count": 4, "n": 3, "ngram": "of natural philosophy"}, {"count": 4, "n": 2, "ngram": "his lecture"}, {"count": 4, "n": 2, "ngram": "m waldman"}, {"count": 4, "n": 2, "ngram": "of natural"}, {"count": 4, "n": 2, "ngram": "the greatest"}, {"count": 3, "n": 2, "ngram": "a man"}, {"count": 3, "n": 2, "ngram": "at length"}, {"count": 3, "n": 2, "ngram": "had ever"}] | ngram-count list | 2218 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0191 | ratio | 1046 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 49.3199 | score | 2218 |  |
| `readability.flesch_kincaid_grade` | 12.3051 | grade | 2218 |  |
| `readability.coleman_liau_index` | 10.307 | grade | 2218 |  |
| `readability.automated_readability_index` | 12.4011 | grade | 2218 |  |
| `readability.smog_index` | 14.4311 | grade | 93 |  |
| `syntax.clause_marker_rate` | 9.9639 | markers/100 tokens | 2218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4184 | markers/100 tokens | 2218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2021 | ratio | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4043 | ratio | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0426 | ratio | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0213 | ratio | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.766 | commas/sentence | 94 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4878 | tokens/100 tokens | 2218 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 86 | sentences | 86 |  |
| `sentence.length.mean` | 29.6628 | tokens/sentence | 86 |  |
| `sentence.length.median` | 26 | tokens/sentence | 86 |  |
| `sentence.length.stdev` | 13.9664 | tokens | 86 |  |
| `sentence.length.percentiles` | {"p10": 15.0, "p25": 20.0, "p75": 36.0, "p90": 47.5} | tokens | 86 |  |
| `sentence.length.histogram` | {"0-5": 0, "11-15": 9, "16-20": 12, "21-25": 16, "26-30": 12, "31-40": 20, "41+": 15, "6-10": 2} | sentences | 86 |  |
| `sentence.length.cv` | 0.4708 | ratio | 86 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 6.1429 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 182.2143 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.0175 | ratio | 14 |  |
| `lexical.token_count` | 2551 | tokens | 2551 |  |
| `lexical.type_count` | 898 | types | 898 |  |
| `lexical.type_token_ratio` | 0.352 | ratio | 2551 |  |
| `lexical.mattr` | 0.8107 | ratio | 2551 |  |
| `lexical.mtld` | 96.0733 | tokens/factor | 2551 |  |
| `lexical.hapax_ratio` | 0.2446 | ratio | 2551 |  |
| `repetition.repeated_content_word_types` | 192 | types | 1184 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "life"}, {"count": 11, "word": "one"}, {"count": 9, "word": "first"}, {"count": 8, "word": "human"}, {"count": 8, "word": "now"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "nature"}, {"count": 7, "word": "pursuit"}, {"count": 7, "word": "science"}, {"count": 7, "word": "study"}, {"count": 7, "word": "yet"}, {"count": 6, "word": "became"}, {"count": 6, "word": "death"}, {"count": 6, "word": "every"}, {"count": 6, "word": "feelings"}, {"count": 6, "word": "great"}, {"count": 6, "word": "mind"}, {"count": 5, "word": "creation"}, {"count": 5, "word": "father"}, {"count": 5, "word": "found"}] | word-count list | 1184 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 153 | ngram types | 2551 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the human"}, {"count": 4, "n": 3, "ngram": "of the human"}, {"count": 4, "n": 2, "ngram": "i became"}, {"count": 4, "n": 2, "ngram": "my father"}, {"count": 4, "n": 2, "ngram": "natural philosophy"}, {"count": 4, "n": 2, "ngram": "of life"}, {"count": 3, "n": 3, "ngram": "of natural philosophy"}, {"count": 3, "n": 3, "ngram": "the creation of"}, {"count": 3, "n": 2, "ngram": "at first"}, {"count": 3, "n": 2, "ngram": "creation of"}] | ngram-count list | 2551 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0177 | ratio | 1184 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 45.0351 | score | 2551 |  |
| `readability.flesch_kincaid_grade` | 14.3469 | grade | 2551 |  |
| `readability.coleman_liau_index` | 10.1012 | grade | 2551 |  |
| `readability.automated_readability_index` | 14.9481 | grade | 2551 |  |
| `readability.smog_index` | 15.3568 | grade | 86 |  |
| `syntax.clause_marker_rate` | 11.5641 | markers/100 tokens | 2551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.2528 | markers/100 tokens | 2551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2674 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4651 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0349 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9884 | commas/sentence | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4112 | tokens/100 tokens | 2551 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 95 | sentences | 95 |  |
| `sentence.length.mean` | 24.8 | tokens/sentence | 95 |  |
| `sentence.length.median` | 22 | tokens/sentence | 95 |  |
| `sentence.length.stdev` | 14.5643 | tokens | 95 |  |
| `sentence.length.percentiles` | {"p10": 8.4, "p25": 14.5, "p75": 32.5, "p90": 44.6} | tokens | 95 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 13, "16-20": 16, "21-25": 12, "26-30": 12, "31-40": 15, "41+": 13, "6-10": 10} | sentences | 95 |  |
| `sentence.length.cv` | 0.5873 | ratio | 95 |  |
| `paragraph.count` | 27 | paragraphs | 27 |  |
| `paragraph.sentence_count.mean` | 3.5185 | sentences/paragraph | 27 |  |
| `paragraph.word_count.mean` | 87.2593 | tokens/paragraph | 27 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3704 | ratio | 27 |  |
| `dialogue.character_ratio` | 0.2043 | ratio | 27 |  |
| `lexical.token_count` | 2356 | tokens | 2356 |  |
| `lexical.type_count` | 837 | types | 837 |  |
| `lexical.type_token_ratio` | 0.3553 | ratio | 2356 |  |
| `lexical.mattr` | 0.8055 | ratio | 2356 |  |
| `lexical.mtld` | 90.3683 | tokens/factor | 2356 |  |
| `lexical.hapax_ratio` | 0.2415 | ratio | 2356 |  |
| `repetition.repeated_content_word_types` | 180 | types | 1050 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 8, "word": "clerval"}, {"count": 8, "word": "eyes"}, {"count": 8, "word": "time"}, {"count": 7, "word": "dear"}, {"count": 7, "word": "felt"}, {"count": 6, "word": "became"}, {"count": 6, "word": "first"}, {"count": 6, "word": "joy"}, {"count": 6, "word": "long"}, {"count": 6, "word": "one"}, {"count": 5, "word": "henry"}, {"count": 5, "word": "horror"}, {"count": 5, "word": "length"}, {"count": 5, "word": "life"}, {"count": 5, "word": "night"}, {"count": 5, "word": "room"}, {"count": 5, "word": "saw"}, {"count": 5, "word": "see"}, {"count": 5, "word": "thought"}, {"count": 5, "word": "towards"}] | word-count list | 1050 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 115 | ngram types | 2356 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "at length"}, {"count": 5, "n": 2, "ngram": "i felt"}, {"count": 4, "n": 2, "ngram": "i saw"}, {"count": 4, "n": 2, "ngram": "my dear"}, {"count": 4, "n": 2, "ngram": "my eyes"}, {"count": 4, "n": 2, "ngram": "my friend"}, {"count": 4, "n": 2, "ngram": "unable to"}, {"count": 3, "n": 3, "ngram": "i saw the"}, {"count": 3, "n": 2, "ngram": "i became"}, {"count": 3, "n": 2, "ngram": "i thought"}] | ngram-count list | 2356 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0276 | ratio | 1050 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.3428 | score | 2356 |  |
| `readability.flesch_kincaid_grade` | 11.2087 | grade | 2356 |  |
| `readability.coleman_liau_index` | 8.4807 | grade | 2356 |  |
| `readability.automated_readability_index` | 11.4973 | grade | 2356 |  |
| `readability.smog_index` | 12.918 | grade | 94 |  |
| `syntax.clause_marker_rate` | 11.2903 | markers/100 tokens | 2356 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8387 | markers/100 tokens | 2356 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0947 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4526 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0947 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0842 | ratio | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9158 | commas/sentence | 95 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5705 | tokens/100 tokens | 2356 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 117 | sentences | 117 |  |
| `sentence.length.mean` | 22.8547 | tokens/sentence | 117 |  |
| `sentence.length.median` | 21 | tokens/sentence | 117 |  |
| `sentence.length.stdev` | 13.0228 | tokens | 117 |  |
| `sentence.length.percentiles` | {"p10": 8.6, "p25": 15.0, "p75": 30.0, "p90": 40.4} | tokens | 117 |  |
| `sentence.length.histogram` | {"0-5": 10, "11-15": 14, "16-20": 22, "21-25": 26, "26-30": 8, "31-40": 17, "41+": 12, "6-10": 8} | sentences | 117 |  |
| `sentence.length.cv` | 0.5698 | ratio | 117 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 4.5 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 102.8462 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5385 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.0666 | ratio | 26 |  |
| `lexical.token_count` | 2674 | tokens | 2674 |  |
| `lexical.type_count` | 951 | types | 951 |  |
| `lexical.type_token_ratio` | 0.3556 | ratio | 2674 |  |
| `lexical.mattr` | 0.8146 | ratio | 2674 |  |
| `lexical.mtld` | 94.1718 | tokens/factor | 2674 |  |
| `lexical.hapax_ratio` | 0.2494 | ratio | 2674 |  |
| `repetition.repeated_content_word_types` | 197 | types | 1271 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "clerval"}, {"count": 12, "word": "justine"}, {"count": 11, "word": "now"}, {"count": 10, "word": "one"}, {"count": 9, "word": "dear"}, {"count": 9, "word": "m"}, {"count": 8, "word": "favourite"}, {"count": 8, "word": "little"}, {"count": 7, "word": "health"}, {"count": 7, "word": "much"}, {"count": 6, "word": "already"}, {"count": 6, "word": "aunt"}, {"count": 6, "word": "geneva"}, {"count": 6, "word": "happy"}, {"count": 6, "word": "ill"}, {"count": 6, "word": "mother"}, {"count": 6, "word": "years"}, {"count": 5, "word": "always"}, {"count": 5, "word": "conversation"}, {"count": 5, "word": "country"}] | word-count list | 1271 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 148 | ngram types | 2674 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "justine was"}, {"count": 4, "n": 2, "ngram": "her mother"}, {"count": 4, "n": 2, "ngram": "i felt"}, {"count": 4, "n": 2, "ngram": "is now"}, {"count": 4, "n": 2, "ngram": "my aunt"}, {"count": 4, "n": 2, "ngram": "my uncle"}, {"count": 4, "n": 2, "ngram": "the conversation"}, {"count": 3, "n": 3, "ngram": "the death of"}, {"count": 3, "n": 2, "ngram": "a servant"}, {"count": 3, "n": 2, "ngram": "and now"}] | ngram-count list | 2674 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0299 | ratio | 1271 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 52.815 | score | 2673 |  |
| `readability.flesch_kincaid_grade` | 11.8217 | grade | 2673 |  |
| `readability.coleman_liau_index` | 9.6936 | grade | 2673 |  |
| `readability.automated_readability_index` | 11.9174 | grade | 2673 |  |
| `readability.smog_index` | 13.7757 | grade | 112 |  |
| `syntax.clause_marker_rate` | 10.1346 | markers/100 tokens | 2674 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3007 | markers/100 tokens | 2674 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1197 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.453 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0171 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0342 | ratio | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.735 | commas/sentence | 117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4959 | tokens/100 tokens | 2674 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 193 | sentences | 193 |  |
| `sentence.length.mean` | 18.4093 | tokens/sentence | 193 |  |
| `sentence.length.median` | 17 | tokens/sentence | 193 |  |
| `sentence.length.stdev` | 11.6647 | tokens | 193 |  |
| `sentence.length.percentiles` | {"p10": 4.2, "p25": 10.0, "p75": 25.0, "p90": 33.8} | tokens | 193 |  |
| `sentence.length.histogram` | {"0-5": 24, "11-15": 34, "16-20": 35, "21-25": 27, "26-30": 16, "31-40": 22, "41+": 8, "6-10": 27} | sentences | 193 |  |
| `sentence.length.cv` | 0.6336 | ratio | 193 |  |
| `paragraph.count` | 54 | paragraphs | 54 |  |
| `paragraph.sentence_count.mean` | 3.5741 | sentences/paragraph | 54 |  |
| `paragraph.word_count.mean` | 65.7963 | tokens/paragraph | 54 |  |
| `paragraph.dialogue_tagged_ratio` | 0.537 | ratio | 54 |  |
| `dialogue.character_ratio` | 0.2317 | ratio | 54 |  |
| `lexical.token_count` | 3553 | tokens | 3553 |  |
| `lexical.type_count` | 1082 | types | 1082 |  |
| `lexical.type_token_ratio` | 0.3045 | ratio | 3553 |  |
| `lexical.mattr` | 0.8126 | ratio | 3553 |  |
| `lexical.mtld` | 95.8202 | tokens/factor | 3553 |  |
| `lexical.hapax_ratio` | 0.1852 | ratio | 3553 |  |
| `repetition.repeated_content_word_types` | 327 | types | 1674 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "one"}, {"count": 14, "word": "will"}, {"count": 12, "word": "now"}, {"count": 12, "word": "poor"}, {"count": 12, "word": "william"}, {"count": 11, "word": "discovered"}, {"count": 10, "word": "dear"}, {"count": 10, "word": "father"}, {"count": 10, "word": "said"}, {"count": 9, "word": "elizabeth"}, {"count": 9, "word": "first"}, {"count": 9, "word": "justine"}, {"count": 9, "word": "lake"}, {"count": 9, "word": "murderer"}, {"count": 8, "word": "every"}, {"count": 8, "word": "night"}, {"count": 8, "word": "victor"}, {"count": 7, "word": "mind"}, {"count": 7, "word": "welcome"}, {"count": 6, "word": "also"}] | word-count list | 1674 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 247 | ngram types | 3553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the murderer"}, {"count": 6, "n": 2, "ngram": "at first"}, {"count": 6, "n": 2, "ngram": "my father"}, {"count": 6, "n": 2, "ngram": "the lake"}, {"count": 6, "n": 2, "ngram": "will not"}, {"count": 5, "n": 2, "ngram": "my dear"}, {"count": 5, "n": 2, "ngram": "the night"}, {"count": 4, "n": 2, "ngram": "death of"}, {"count": 4, "n": 2, "ngram": "every one"}, {"count": 4, "n": 2, "ngram": "my father's"}] | ngram-count list | 3553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0293 | ratio | 1674 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 63.1955 | score | 3552 |  |
| `readability.flesch_kincaid_grade` | 9.189 | grade | 3552 |  |
| `readability.coleman_liau_index` | 8.3303 | grade | 3552 |  |
| `readability.automated_readability_index` | 8.6888 | grade | 3552 |  |
| `readability.smog_index` | 11.9355 | grade | 186 |  |
| `syntax.clause_marker_rate` | 10.3012 | markers/100 tokens | 3553 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5595 | markers/100 tokens | 3553 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.171 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3575 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.114 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.114 | ratio | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4819 | commas/sentence | 193 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5761 | tokens/100 tokens | 3553 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 151 | sentences | 151 |  |
| `sentence.length.mean` | 20.053 | tokens/sentence | 151 |  |
| `sentence.length.median` | 17 | tokens/sentence | 151 |  |
| `sentence.length.stdev` | 12.7647 | tokens | 151 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 28.0, "p90": 38.0} | tokens | 151 |  |
| `sentence.length.histogram` | {"0-5": 17, "11-15": 19, "16-20": 28, "21-25": 15, "26-30": 21, "31-40": 14, "41+": 13, "6-10": 24} | sentences | 151 |  |
| `sentence.length.cv` | 0.6365 | ratio | 151 |  |
| `paragraph.count` | 35 | paragraphs | 35 |  |
| `paragraph.sentence_count.mean` | 4.3143 | sentences/paragraph | 35 |  |
| `paragraph.word_count.mean` | 86.5143 | tokens/paragraph | 35 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3714 | ratio | 35 |  |
| `dialogue.character_ratio` | 0.4402 | ratio | 35 |  |
| `lexical.token_count` | 3028 | tokens | 3028 |  |
| `lexical.type_count` | 886 | types | 886 |  |
| `lexical.type_token_ratio` | 0.2926 | ratio | 3028 |  |
| `lexical.mattr` | 0.8131 | ratio | 3028 |  |
| `lexical.mtld` | 92.0751 | tokens/factor | 3028 |  |
| `lexical.hapax_ratio` | 0.18 | ratio | 3028 |  |
| `repetition.repeated_content_word_types` | 248 | types | 1343 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "justine"}, {"count": 17, "word": "elizabeth"}, {"count": 17, "word": "innocence"}, {"count": 12, "word": "said"}, {"count": 10, "word": "dear"}, {"count": 10, "word": "yet"}, {"count": 9, "word": "one"}, {"count": 8, "word": "also"}, {"count": 8, "word": "believe"}, {"count": 8, "word": "now"}, {"count": 7, "word": "child"}, {"count": 7, "word": "ever"}, {"count": 7, "word": "poor"}, {"count": 7, "word": "several"}, {"count": 6, "word": "although"}, {"count": 6, "word": "confessed"}, {"count": 6, "word": "court"}, {"count": 6, "word": "cousin"}, {"count": 6, "word": "guilty"}, {"count": 6, "word": "horror"}] | word-count list | 1343 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 186 | ngram types | 3028 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the court"}, {"count": 4, "n": 2, "ngram": "believe that"}, {"count": 4, "n": 2, "ngram": "i know"}, {"count": 4, "n": 2, "ngram": "innocence and"}, {"count": 4, "n": 2, "ngram": "of innocence"}, {"count": 4, "n": 2, "ngram": "the child"}, {"count": 4, "n": 2, "ngram": "the night"}, {"count": 3, "n": 3, "ngram": "believe that i"}, {"count": 3, "n": 3, "ngram": "of the night"}, {"count": 3, "n": 3, "ngram": "she had passed"}] | ngram-count list | 3028 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0194 | ratio | 1343 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.144 | score | 3028 |  |
| `readability.flesch_kincaid_grade` | 9.8854 | grade | 3028 |  |
| `readability.coleman_liau_index` | 8.6053 | grade | 3028 |  |
| `readability.automated_readability_index` | 9.387 | grade | 3028 |  |
| `readability.smog_index` | 12.8352 | grade | 150 |  |
| `syntax.clause_marker_rate` | 11.6248 | markers/100 tokens | 3028 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5482 | markers/100 tokens | 3028 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2914 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3775 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0596 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0861 | ratio | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6689 | commas/sentence | 151 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8917 | tokens/100 tokens | 3028 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRANKENSTEIN;

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 3.9091 | tokens/sentence | 11 |  |
| `sentence.length.median` | 2 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 3.8953 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 6.0, "p90": 9.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 11 |  |
| `sentence.length.cv` | 0.9965 | ratio | 11 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 1.2222 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 4.7778 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 43 | tokens | 43 |  |
| `lexical.type_count` | 37 | types | 37 |  |
| `lexical.type_token_ratio` | 0.8605 | ratio | 43 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8605 | ratio | 43 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 86.2867 | tokens/factor | 43 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7209 | ratio | 43 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "thee"}] | word-count list | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 43 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 43 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.037 | ratio | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.8014 | score | 42 |  |
| `readability.flesch_kincaid_grade` | 5.4019 | grade | 42 |  |
| `readability.coleman_liau_index` | 7.2714 | grade | 42 |  |
| `readability.automated_readability_index` | 3.9379 | grade | 42 |  |
| `readability.smog_index` | 8.8418 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 4.6512 | markers/100 tokens | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8182 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1818 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7273 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER I.

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 87 | sentences | 87 |  |
| `sentence.length.mean` | 23.6207 | tokens/sentence | 87 |  |
| `sentence.length.median` | 23 | tokens/sentence | 87 |  |
| `sentence.length.stdev` | 13.2172 | tokens | 87 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 15.0, "p75": 30.5, "p90": 38.8} | tokens | 87 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 8, "16-20": 14, "21-25": 15, "26-30": 13, "31-40": 14, "41+": 8, "6-10": 9} | sentences | 87 |  |
| `sentence.length.cv` | 0.5596 | ratio | 87 |  |
| `paragraph.count` | 15 | paragraphs | 15 |  |
| `paragraph.sentence_count.mean` | 5.8 | sentences/paragraph | 15 |  |
| `paragraph.word_count.mean` | 137 | tokens/paragraph | 15 |  |
| `paragraph.dialogue_tagged_ratio` | 0.0667 | ratio | 15 |  |
| `dialogue.character_ratio` | 0.211 | ratio | 15 |  |
| `lexical.token_count` | 2055 | tokens | 2055 |  |
| `lexical.type_count` | 768 | types | 768 |  |
| `lexical.type_token_ratio` | 0.3737 | ratio | 2055 |  |
| `lexical.mattr` | 0.8028 | ratio | 2055 |  |
| `lexical.mtld` | 92.4816 | tokens/factor | 2055 |  |
| `lexical.hapax_ratio` | 0.2535 | ratio | 2055 |  |
| `repetition.repeated_content_word_types` | 165 | types | 935 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 6, "word": "elizabeth"}, {"count": 6, "word": "father"}, {"count": 6, "word": "might"}, {"count": 6, "word": "often"}, {"count": 6, "word": "thought"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "valley"}, {"count": 5, "word": "justine"}, {"count": 5, "word": "now"}, {"count": 5, "word": "sometimes"}, {"count": 4, "word": "despair"}, {"count": 4, "word": "every"}, {"count": 4, "word": "grief"}, {"count": 4, "word": "heard"}, {"count": 4, "word": "human"}, {"count": 4, "word": "lake"}, {"count": 4, "word": "life"}, {"count": 4, "word": "mountains"}, {"count": 4, "word": "remorse"}, {"count": 4, "word": "said"}] | word-count list | 935 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 92 | ngram types | 2055 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "my father"}, {"count": 5, "n": 2, "ngram": "the valley"}, {"count": 4, "n": 2, "ngram": "i might"}, {"count": 4, "n": 2, "ngram": "the world"}, {"count": 3, "n": 3, "ngram": "of despair and"}, {"count": 3, "n": 3, "ngram": "that i might"}, {"count": 3, "n": 2, "ngram": "death of"}, {"count": 3, "n": 2, "ngram": "despair and"}, {"count": 3, "n": 2, "ngram": "i thought"}, {"count": 3, "n": 2, "ngram": "mont blânc"}] | ngram-count list | 2055 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0139 | ratio | 935 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.1745 | score | 2055 |  |
| `readability.flesch_kincaid_grade` | 11.1527 | grade | 2055 |  |
| `readability.coleman_liau_index` | 9.1594 | grade | 2055 |  |
| `readability.automated_readability_index` | 11.3771 | grade | 2055 |  |
| `readability.smog_index` | 12.9095 | grade | 87 |  |
| `syntax.clause_marker_rate` | 11.9221 | markers/100 tokens | 2055 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.3041 | markers/100 tokens | 2055 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1724 | ratio | 87 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4598 | ratio | 87 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0575 | ratio | 87 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.023 | ratio | 87 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8736 | commas/sentence | 87 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2652 | tokens/100 tokens | 2055 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 119 | sentences | 119 |  |
| `sentence.length.mean` | 18.9412 | tokens/sentence | 119 |  |
| `sentence.length.median` | 19 | tokens/sentence | 119 |  |
| `sentence.length.stdev` | 10.6679 | tokens | 119 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 10.5, "p75": 26.0, "p90": 33.0} | tokens | 119 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 21, "16-20": 19, "21-25": 18, "26-30": 15, "31-40": 12, "41+": 4, "6-10": 22} | sentences | 119 |  |
| `sentence.length.cv` | 0.5632 | ratio | 119 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 7 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 132.5882 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4706 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.4377 | ratio | 17 |  |
| `lexical.token_count` | 2254 | tokens | 2254 |  |
| `lexical.type_count` | 829 | types | 829 |  |
| `lexical.type_token_ratio` | 0.3678 | ratio | 2254 |  |
| `lexical.mattr` | 0.8025 | ratio | 2254 |  |
| `lexical.mtld` | 90.0308 | tokens/factor | 2254 |  |
| `lexical.hapax_ratio` | 0.2578 | ratio | 2254 |  |
| `repetition.repeated_content_word_types` | 169 | types | 1063 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "will"}, {"count": 11, "word": "thy"}, {"count": 9, "word": "upon"}, {"count": 8, "word": "may"}, {"count": 7, "word": "ice"}, {"count": 7, "word": "thou"}, {"count": 6, "word": "alone"}, {"count": 6, "word": "creature"}, {"count": 6, "word": "listen"}, {"count": 6, "word": "man"}, {"count": 6, "word": "miserable"}, {"count": 6, "word": "mountains"}, {"count": 6, "word": "one"}, {"count": 6, "word": "said"}, {"count": 5, "word": "life"}, {"count": 5, "word": "rain"}, {"count": 5, "word": "scene"}, {"count": 5, "word": "shall"}, {"count": 5, "word": "thee"}, {"count": 5, "word": "yet"}] | word-count list | 1063 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 99 | ngram types | 2254 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "i will"}, {"count": 5, "n": 2, "ngram": "listen to"}, {"count": 5, "n": 2, "ngram": "upon the"}, {"count": 4, "n": 2, "ngram": "of ice"}, {"count": 4, "n": 2, "ngram": "the path"}, {"count": 4, "n": 2, "ngram": "thy creature"}, {"count": 3, "n": 3, "ngram": "and i will"}, {"count": 3, "n": 3, "ngram": "listen to me"}, {"count": 3, "n": 2, "ngram": "made me"}, {"count": 3, "n": 2, "ngram": "my creator"}] | ngram-count list | 2254 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0339 | ratio | 1063 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.0508 | score | 2254 |  |
| `readability.flesch_kincaid_grade` | 8.9314 | grade | 2254 |  |
| `readability.coleman_liau_index` | 8.0017 | grade | 2254 |  |
| `readability.automated_readability_index` | 8.4278 | grade | 2254 |  |
| `readability.smog_index` | 11.609 | grade | 118 |  |
| `syntax.clause_marker_rate` | 10.7808 | markers/100 tokens | 2254 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5253 | markers/100 tokens | 2254 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1261 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4034 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0756 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1261 | ratio | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6303 | commas/sentence | 119 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1535 | tokens/100 tokens | 2254 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 110 | sentences | 110 |  |
| `sentence.length.mean` | 26.3727 | tokens/sentence | 110 |  |
| `sentence.length.median` | 24 | tokens/sentence | 110 |  |
| `sentence.length.stdev` | 12.3832 | tokens | 110 |  |
| `sentence.length.percentiles` | {"p10": 13.9, "p25": 17.0, "p75": 30.75, "p90": 45.2} | tokens | 110 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 15, "16-20": 21, "21-25": 20, "26-30": 21, "31-40": 13, "41+": 15, "6-10": 3} | sentences | 110 |  |
| `sentence.length.cv` | 0.4695 | ratio | 110 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 5.7895 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 152.6842 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 1 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.0084 | ratio | 19 |  |
| `lexical.token_count` | 2901 | tokens | 2901 |  |
| `lexical.type_count` | 874 | types | 874 |  |
| `lexical.type_token_ratio` | 0.3013 | ratio | 2901 |  |
| `lexical.mattr` | 0.7841 | ratio | 2901 |  |
| `lexical.mtld` | 78.2259 | tokens/factor | 2901 |  |
| `lexical.hapax_ratio` | 0.1896 | ratio | 2901 |  |
| `repetition.repeated_content_word_types` | 247 | types | 1344 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 20, "word": "found"}, {"count": 14, "word": "cottage"}, {"count": 14, "word": "man"}, {"count": 13, "word": "fire"}, {"count": 12, "word": "one"}, {"count": 11, "word": "light"}, {"count": 10, "word": "old"}, {"count": 10, "word": "wood"}, {"count": 10, "word": "young"}, {"count": 9, "word": "night"}, {"count": 7, "word": "eyes"}, {"count": 7, "word": "ground"}, {"count": 7, "word": "placed"}, {"count": 7, "word": "sat"}, {"count": 7, "word": "sounds"}, {"count": 6, "word": "appearance"}, {"count": 6, "word": "cold"}, {"count": 6, "word": "felt"}, {"count": 6, "word": "girl"}, {"count": 6, "word": "however"}] | word-count list | 1344 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 215 | ngram types | 2901 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "i found"}, {"count": 12, "n": 2, "ngram": "the cottage"}, {"count": 8, "n": 2, "ngram": "old man"}, {"count": 7, "n": 2, "ngram": "the fire"}, {"count": 7, "n": 2, "ngram": "the old"}, {"count": 7, "n": 2, "ngram": "the young"}, {"count": 6, "n": 3, "ngram": "the old man"}, {"count": 6, "n": 2, "ngram": "found that"}, {"count": 5, "n": 2, "ngram": "a small"}, {"count": 5, "n": 2, "ngram": "cottage and"}] | ngram-count list | 2901 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0357 | ratio | 1344 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 58.9846 | score | 2901 |  |
| `readability.flesch_kincaid_grade` | 11.5839 | grade | 2901 |  |
| `readability.coleman_liau_index` | 8.5637 | grade | 2901 |  |
| `readability.automated_readability_index` | 12.1712 | grade | 2901 |  |
| `readability.smog_index` | 13.0089 | grade | 110 |  |
| `syntax.clause_marker_rate` | 11.0651 | markers/100 tokens | 2901 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3089 | markers/100 tokens | 2901 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2364 | ratio | 110 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3455 | ratio | 110 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 110 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0273 | ratio | 110 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.6364 | commas/sentence | 110 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3099 | tokens/100 tokens | 2901 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s018`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 88 | sentences | 88 |  |
| `sentence.length.mean` | 23.5114 | tokens/sentence | 88 |  |
| `sentence.length.median` | 21.5 | tokens/sentence | 88 |  |
| `sentence.length.stdev` | 13.3595 | tokens | 88 |  |
| `sentence.length.percentiles` | {"p10": 8.7, "p25": 15.0, "p75": 30.25, "p90": 41.3} | tokens | 88 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 11, "16-20": 17, "21-25": 15, "26-30": 9, "31-40": 12, "41+": 10, "6-10": 10} | sentences | 88 |  |
| `sentence.length.cv` | 0.5682 | ratio | 88 |  |
| `paragraph.count` | 19 | paragraphs | 19 |  |
| `paragraph.sentence_count.mean` | 4.6316 | sentences/paragraph | 19 |  |
| `paragraph.word_count.mean` | 108.8947 | tokens/paragraph | 19 |  |
| `paragraph.dialogue_tagged_ratio` | 1 | ratio | 19 |  |
| `dialogue.character_ratio` | 0.052 | ratio | 19 |  |
| `lexical.token_count` | 2069 | tokens | 2069 |  |
| `lexical.type_count` | 720 | types | 720 |  |
| `lexical.type_token_ratio` | 0.348 | ratio | 2069 |  |
| `lexical.mattr` | 0.8059 | ratio | 2069 |  |
| `lexical.mtld` | 92.1106 | tokens/factor | 2069 |  |
| `lexical.hapax_ratio` | 0.2291 | ratio | 2069 |  |
| `repetition.repeated_content_word_types` | 172 | types | 975 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "cottagers"}, {"count": 10, "word": "found"}, {"count": 9, "word": "day"}, {"count": 9, "word": "first"}, {"count": 9, "word": "man"}, {"count": 8, "word": "words"}, {"count": 7, "word": "felix"}, {"count": 7, "word": "old"}, {"count": 6, "word": "gentle"}, {"count": 6, "word": "often"}, {"count": 6, "word": "several"}, {"count": 6, "word": "wood"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "agatha"}, {"count": 5, "word": "also"}, {"count": 5, "word": "although"}, {"count": 5, "word": "discovered"}, {"count": 5, "word": "food"}, {"count": 5, "word": "one"}, {"count": 5, "word": "youth"}] | word-count list | 975 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 128 | ngram types | 2069 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 3, "ngram": "the old man"}, {"count": 7, "n": 2, "ngram": "old man"}, {"count": 7, "n": 2, "ngram": "the old"}, {"count": 6, "n": 2, "ngram": "found that"}, {"count": 6, "n": 2, "ngram": "the cottagers"}, {"count": 5, "n": 2, "ngram": "i found"}, {"count": 5, "n": 2, "ngram": "the youth"}, {"count": 4, "n": 3, "ngram": "i found that"}, {"count": 4, "n": 2, "ngram": "at first"}, {"count": 4, "n": 2, "ngram": "i discovered"}] | ngram-count list | 2069 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0215 | ratio | 975 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.3109 | score | 2069 |  |
| `readability.flesch_kincaid_grade` | 11.6644 | grade | 2069 |  |
| `readability.coleman_liau_index` | 10.1243 | grade | 2069 |  |
| `readability.automated_readability_index` | 12.1 | grade | 2069 |  |
| `readability.smog_index` | 14.0058 | grade | 88 |  |
| `syntax.clause_marker_rate` | 11.8415 | markers/100 tokens | 2069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.5099 | markers/100 tokens | 2069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2045 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3409 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0455 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0455 | ratio | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2 | commas/sentence | 88 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7883 | tokens/100 tokens | 2069 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s019`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 80 | sentences | 80 |  |
| `sentence.length.mean` | 25.45 | tokens/sentence | 80 |  |
| `sentence.length.median` | 20 | tokens/sentence | 80 |  |
| `sentence.length.stdev` | 16.6365 | tokens | 80 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 14.75, "p75": 33.0, "p90": 46.2} | tokens | 80 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 12, "16-20": 18, "21-25": 10, "26-30": 5, "31-40": 11, "41+": 13, "6-10": 8} | sentences | 80 |  |
| `sentence.length.cv` | 0.6537 | ratio | 80 |  |
| `paragraph.count` | 22 | paragraphs | 22 |  |
| `paragraph.sentence_count.mean` | 3.6364 | sentences/paragraph | 22 |  |
| `paragraph.word_count.mean` | 92.5455 | tokens/paragraph | 22 |  |
| `paragraph.dialogue_tagged_ratio` | 1 | ratio | 22 |  |
| `dialogue.character_ratio` | 0.0314 | ratio | 22 |  |
| `lexical.token_count` | 2036 | tokens | 2036 |  |
| `lexical.type_count` | 748 | types | 748 |  |
| `lexical.type_token_ratio` | 0.3674 | ratio | 2036 |  |
| `lexical.mattr` | 0.7926 | ratio | 2036 |  |
| `lexical.mtld` | 81.4775 | tokens/factor | 2036 |  |
| `lexical.hapax_ratio` | 0.2544 | ratio | 2036 |  |
| `repetition.repeated_content_word_types` | 161 | types | 961 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "felix"}, {"count": 10, "word": "man"}, {"count": 10, "word": "stranger"}, {"count": 9, "word": "one"}, {"count": 8, "word": "agatha"}, {"count": 8, "word": "appeared"}, {"count": 7, "word": "arabian"}, {"count": 7, "word": "delight"}, {"count": 6, "word": "feelings"}, {"count": 6, "word": "heard"}, {"count": 6, "word": "now"}, {"count": 6, "word": "old"}, {"count": 5, "word": "cottagers"}, {"count": 5, "word": "eyes"}, {"count": 5, "word": "father"}, {"count": 5, "word": "knowledge"}, {"count": 5, "word": "safie"}, {"count": 5, "word": "sorrow"}, {"count": 5, "word": "sweet"}, {"count": 5, "word": "understood"}] | word-count list | 961 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 96 | ngram types | 2036 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the stranger"}, {"count": 6, "n": 2, "ngram": "the old"}, {"count": 5, "n": 3, "ngram": "the old man"}, {"count": 5, "n": 2, "ngram": "heard of"}, {"count": 5, "n": 2, "ngram": "i heard"}, {"count": 5, "n": 2, "ngram": "old man"}, {"count": 4, "n": 3, "ngram": "heard of the"}, {"count": 4, "n": 3, "ngram": "i heard of"}, {"count": 4, "n": 2, "ngram": "the arabian"}, {"count": 3, "n": 2, "ngram": "appeared to"}] | ngram-count list | 2036 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0198 | ratio | 961 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 53.5631 | score | 2036 |  |
| `readability.flesch_kincaid_grade` | 12.1108 | grade | 2036 |  |
| `readability.coleman_liau_index` | 9.6587 | grade | 2036 |  |
| `readability.automated_readability_index` | 12.6195 | grade | 2036 |  |
| `readability.smog_index` | 13.9683 | grade | 80 |  |
| `syntax.clause_marker_rate` | 11.7878 | markers/100 tokens | 2036 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.9116 | markers/100 tokens | 2036 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.15 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4375 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0625 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0375 | ratio | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1625 | commas/sentence | 80 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5717 | tokens/100 tokens | 2036 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s020`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 64 | sentences | 64 |  |
| `sentence.length.mean` | 29.0469 | tokens/sentence | 64 |  |
| `sentence.length.median` | 27 | tokens/sentence | 64 |  |
| `sentence.length.stdev` | 15.2771 | tokens | 64 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 17.75, "p75": 35.5, "p90": 52.7} | tokens | 64 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 8, "16-20": 7, "21-25": 8, "26-30": 9, "31-40": 15, "41+": 12, "6-10": 4} | sentences | 64 |  |
| `sentence.length.cv` | 0.5259 | ratio | 64 |  |
| `paragraph.count` | 20 | paragraphs | 20 |  |
| `paragraph.sentence_count.mean` | 3.2 | sentences/paragraph | 20 |  |
| `paragraph.word_count.mean` | 92.95 | tokens/paragraph | 20 |  |
| `paragraph.dialogue_tagged_ratio` | 1 | ratio | 20 |  |
| `dialogue.character_ratio` | 0.0552 | ratio | 20 |  |
| `lexical.token_count` | 1859 | tokens | 1859 |  |
| `lexical.type_count` | 632 | types | 632 |  |
| `lexical.type_token_ratio` | 0.34 | ratio | 1859 |  |
| `lexical.mattr` | 0.7774 | ratio | 1859 |  |
| `lexical.mtld` | 76.1882 | tokens/factor | 1859 |  |
| `lexical.hapax_ratio` | 0.2205 | ratio | 1859 |  |
| `repetition.repeated_content_word_types` | 154 | types | 838 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 18, "word": "felix"}, {"count": 14, "word": "safie"}, {"count": 9, "word": "turk"}, {"count": 8, "word": "daughter"}, {"count": 8, "word": "father"}, {"count": 7, "word": "paris"}, {"count": 6, "word": "country"}, {"count": 6, "word": "leghorn"}, {"count": 6, "word": "time"}, {"count": 5, "word": "deliverer"}, {"count": 4, "word": "agatha"}, {"count": 4, "word": "allowed"}, {"count": 4, "word": "arabian"}, {"count": 4, "word": "arrived"}, {"count": 4, "word": "de"}, {"count": 4, "word": "found"}, {"count": 4, "word": "heart"}, {"count": 4, "word": "lacey"}, {"count": 4, "word": "lover"}, {"count": 4, "word": "made"}] | word-count list | 838 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 151 | ngram types | 1859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the turk"}, {"count": 7, "n": 2, "ngram": "his daughter"}, {"count": 6, "n": 2, "ngram": "of felix"}, {"count": 5, "n": 2, "ngram": "his deliverer"}, {"count": 4, "n": 3, "ngram": "of her lover"}, {"count": 4, "n": 3, "ngram": "the name of"}, {"count": 4, "n": 2, "ngram": "de lacey"}, {"count": 4, "n": 2, "ngram": "felix was"}, {"count": 4, "n": 2, "ngram": "her father"}, {"count": 4, "n": 2, "ngram": "her lover"}] | ngram-count list | 1859 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0119 | ratio | 838 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 48.7004 | score | 1859 |  |
| `readability.flesch_kincaid_grade` | 13.6827 | grade | 1859 |  |
| `readability.coleman_liau_index` | 9.6837 | grade | 1859 |  |
| `readability.automated_readability_index` | 14.3226 | grade | 1859 |  |
| `readability.smog_index` | 14.6213 | grade | 64 |  |
| `syntax.clause_marker_rate` | 10.3281 | markers/100 tokens | 1859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8951 | markers/100 tokens | 1859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.3281 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2969 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.2812 | commas/sentence | 64 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.3448 | tokens/100 tokens | 1859 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s021`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 147 | sentences | 147 |  |
| `sentence.length.mean` | 20.4694 | tokens/sentence | 147 |  |
| `sentence.length.median` | 19 | tokens/sentence | 147 |  |
| `sentence.length.stdev` | 12.4339 | tokens | 147 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 11.0, "p75": 27.5, "p90": 39.0} | tokens | 147 |  |
| `sentence.length.histogram` | {"0-5": 19, "11-15": 25, "16-20": 17, "21-25": 25, "26-30": 17, "31-40": 14, "41+": 14, "6-10": 16} | sentences | 147 |  |
| `sentence.length.cv` | 0.6074 | ratio | 147 |  |
| `paragraph.count` | 38 | paragraphs | 38 |  |
| `paragraph.sentence_count.mean` | 3.8684 | sentences/paragraph | 38 |  |
| `paragraph.word_count.mean` | 79.1842 | tokens/paragraph | 38 |  |
| `paragraph.dialogue_tagged_ratio` | 1 | ratio | 38 |  |
| `dialogue.character_ratio` | 0.2594 | ratio | 38 |  |
| `lexical.token_count` | 3009 | tokens | 3009 |  |
| `lexical.type_count` | 1032 | types | 1032 |  |
| `lexical.type_token_ratio` | 0.343 | ratio | 3009 |  |
| `lexical.mattr` | 0.8026 | ratio | 3009 |  |
| `lexical.mtld` | 91.5732 | tokens/factor | 3009 |  |
| `lexical.hapax_ratio` | 0.236 | ratio | 3009 |  |
| `repetition.repeated_content_word_types` | 244 | types | 1386 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "cottage"}, {"count": 9, "word": "man"}, {"count": 8, "word": "every"}, {"count": 8, "word": "friends"}, {"count": 8, "word": "many"}, {"count": 8, "word": "old"}, {"count": 8, "word": "protectors"}, {"count": 7, "word": "ever"}, {"count": 7, "word": "feelings"}, {"count": 7, "word": "read"}, {"count": 6, "word": "first"}, {"count": 6, "word": "towards"}, {"count": 6, "word": "upon"}, {"count": 6, "word": "yet"}, {"count": 5, "word": "alone"}, {"count": 5, "word": "amiable"}, {"count": 5, "word": "found"}, {"count": 5, "word": "kindness"}, {"count": 5, "word": "months"}, {"count": 5, "word": "time"}] | word-count list | 1386 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 155 | ngram types | 3009 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the cottage"}, {"count": 7, "n": 2, "ngram": "old man"}, {"count": 7, "n": 2, "ngram": "the old"}, {"count": 6, "n": 3, "ngram": "the old man"}, {"count": 6, "n": 2, "ngram": "i read"}, {"count": 6, "n": 2, "ngram": "my protectors"}, {"count": 4, "n": 3, "ngram": "of my protectors"}, {"count": 4, "n": 2, "ngram": "for ever"}, {"count": 4, "n": 2, "ngram": "i found"}, {"count": 4, "n": 2, "ngram": "my heart"}] | ngram-count list | 3009 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0209 | ratio | 1386 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 57.8214 | score | 3009 |  |
| `readability.flesch_kincaid_grade` | 10.3144 | grade | 3009 |  |
| `readability.coleman_liau_index` | 9.2248 | grade | 3009 |  |
| `readability.automated_readability_index` | 10.0706 | grade | 3009 |  |
| `readability.smog_index` | 12.9899 | grade | 146 |  |
| `syntax.clause_marker_rate` | 11.1333 | markers/100 tokens | 3009 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2539 | markers/100 tokens | 3009 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1701 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3946 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1156 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0476 | ratio | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.6463 | commas/sentence | 147 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0967 | tokens/100 tokens | 3009 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VIII.

Section ID: `s022`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 130 | sentences | 130 |  |
| `sentence.length.mean` | 23.6231 | tokens/sentence | 130 |  |
| `sentence.length.median` | 23 | tokens/sentence | 130 |  |
| `sentence.length.stdev` | 11.5773 | tokens | 130 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 15.0, "p75": 30.0, "p90": 37.1} | tokens | 130 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 17, "16-20": 23, "21-25": 19, "26-30": 22, "31-40": 25, "41+": 7, "6-10": 11} | sentences | 130 |  |
| `sentence.length.cv` | 0.4901 | ratio | 130 |  |
| `paragraph.count` | 36 | paragraphs | 36 |  |
| `paragraph.sentence_count.mean` | 3.6111 | sentences/paragraph | 36 |  |
| `paragraph.word_count.mean` | 85.3056 | tokens/paragraph | 36 |  |
| `paragraph.dialogue_tagged_ratio` | 1 | ratio | 36 |  |
| `dialogue.character_ratio` | 0.1009 | ratio | 36 |  |
| `lexical.token_count` | 3071 | tokens | 3071 |  |
| `lexical.type_count` | 999 | types | 999 |  |
| `lexical.type_token_ratio` | 0.3253 | ratio | 3071 |  |
| `lexical.mattr` | 0.7902 | ratio | 3071 |  |
| `lexical.mtld` | 76.9315 | tokens/factor | 3071 |  |
| `lexical.hapax_ratio` | 0.2104 | ratio | 3071 |  |
| `repetition.repeated_content_word_types` | 265 | types | 1376 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "towards"}, {"count": 12, "word": "cottage"}, {"count": 9, "word": "sun"}, {"count": 7, "word": "eyes"}, {"count": 7, "word": "night"}, {"count": 7, "word": "now"}, {"count": 7, "word": "one"}, {"count": 7, "word": "will"}, {"count": 6, "word": "day"}, {"count": 6, "word": "despair"}, {"count": 6, "word": "feelings"}, {"count": 6, "word": "felix"}, {"count": 6, "word": "man"}, {"count": 6, "word": "rage"}, {"count": 6, "word": "revenge"}, {"count": 6, "word": "wood"}, {"count": 5, "word": "among"}, {"count": 5, "word": "around"}, {"count": 5, "word": "earth"}, {"count": 5, "word": "horror"}] | word-count list | 1376 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 201 | ngram types | 3071 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "the cottage"}, {"count": 7, "n": 2, "ngram": "the sun"}, {"count": 5, "n": 2, "ngram": "the wood"}, {"count": 4, "n": 2, "ngram": "among the"}, {"count": 4, "n": 2, "ngram": "horror of"}, {"count": 4, "n": 2, "ngram": "let me"}, {"count": 4, "n": 2, "ngram": "resolved to"}, {"count": 4, "n": 2, "ngram": "towards the"}, {"count": 3, "n": 3, "ngram": "i resolved to"}, {"count": 3, "n": 3, "ngram": "let me go"}] | ngram-count list | 3071 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0233 | ratio | 1376 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.9658 | score | 3071 |  |
| `readability.flesch_kincaid_grade` | 10.7639 | grade | 3071 |  |
| `readability.coleman_liau_index` | 8.3855 | grade | 3071 |  |
| `readability.automated_readability_index` | 10.7583 | grade | 3071 |  |
| `readability.smog_index` | 12.7928 | grade | 130 |  |
| `syntax.clause_marker_rate` | 10.7457 | markers/100 tokens | 3071 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.3634 | markers/100 tokens | 3071 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1692 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3923 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0692 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0615 | ratio | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8846 | commas/sentence | 130 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2048 | tokens/100 tokens | 3071 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IX.

Section ID: `s023`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 86 | sentences | 86 |  |
| `sentence.length.mean` | 23.4186 | tokens/sentence | 86 |  |
| `sentence.length.median` | 24.5 | tokens/sentence | 86 |  |
| `sentence.length.stdev` | 11.3655 | tokens | 86 |  |
| `sentence.length.percentiles` | {"p10": 7.5, "p25": 16.0, "p75": 29.0, "p90": 39.5} | tokens | 86 |  |
| `sentence.length.histogram` | {"0-5": 6, "11-15": 8, "16-20": 16, "21-25": 12, "26-30": 18, "31-40": 11, "41+": 8, "6-10": 7} | sentences | 86 |  |
| `sentence.length.cv` | 0.4853 | ratio | 86 |  |
| `paragraph.count` | 25 | paragraphs | 25 |  |
| `paragraph.sentence_count.mean` | 3.44 | sentences/paragraph | 25 |  |
| `paragraph.word_count.mean` | 80.56 | tokens/paragraph | 25 |  |
| `paragraph.dialogue_tagged_ratio` | 0.44 | ratio | 25 |  |
| `dialogue.character_ratio` | 0.5377 | ratio | 25 |  |
| `lexical.token_count` | 2014 | tokens | 2014 |  |
| `lexical.type_count` | 680 | types | 680 |  |
| `lexical.type_token_ratio` | 0.3376 | ratio | 2014 |  |
| `lexical.mattr` | 0.7882 | ratio | 2014 |  |
| `lexical.mtld` | 82.5033 | tokens/factor | 2014 |  |
| `lexical.hapax_ratio` | 0.2219 | ratio | 2014 |  |
| `repetition.repeated_content_word_types` | 152 | types | 886 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 24, "word": "will"}, {"count": 18, "word": "shall"}, {"count": 8, "word": "man"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "consent"}, {"count": 6, "word": "towards"}, {"count": 5, "word": "bestow"}, {"count": 5, "word": "every"}, {"count": 5, "word": "let"}, {"count": 5, "word": "life"}, {"count": 5, "word": "make"}, {"count": 5, "word": "may"}, {"count": 5, "word": "now"}, {"count": 5, "word": "one"}, {"count": 5, "word": "thought"}, {"count": 4, "word": "among"}, {"count": 4, "word": "another"}, {"count": 4, "word": "cause"}, {"count": 4, "word": "feel"}, {"count": 4, "word": "feelings"}] | word-count list | 886 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 108 | ngram types | 2014 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 7, "n": 2, "ngram": "i shall"}, {"count": 6, "n": 2, "ngram": "i will"}, {"count": 6, "n": 2, "ngram": "will be"}, {"count": 5, "n": 2, "ngram": "of man"}, {"count": 4, "n": 2, "ngram": "among the"}, {"count": 4, "n": 2, "ngram": "i thought"}, {"count": 4, "n": 2, "ngram": "let me"}, {"count": 3, "n": 2, "ngram": "a creature"}, {"count": 3, "n": 2, "ngram": "his tale"}, {"count": 3, "n": 2, "ngram": "i now"}] | ngram-count list | 2014 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.035 | ratio | 886 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.3065 | score | 2014 |  |
| `readability.flesch_kincaid_grade` | 10.8099 | grade | 2014 |  |
| `readability.coleman_liau_index` | 7.8228 | grade | 2014 |  |
| `readability.automated_readability_index` | 10.7382 | grade | 2014 |  |
| `readability.smog_index` | 12.4224 | grade | 82 |  |
| `syntax.clause_marker_rate` | 10.7746 | markers/100 tokens | 2014 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.6673 | markers/100 tokens | 2014 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1047 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4186 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1163 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0698 | ratio | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7442 | commas/sentence | 86 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.7944 | tokens/100 tokens | 2014 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: FRANKENSTEIN;

Section ID: `s024`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 11 | sentences | 11 |  |
| `sentence.length.mean` | 3.9091 | tokens/sentence | 11 |  |
| `sentence.length.median` | 2 | tokens/sentence | 11 |  |
| `sentence.length.stdev` | 3.8953 | tokens | 11 |  |
| `sentence.length.percentiles` | {"p10": 1.0, "p25": 1.0, "p75": 6.0, "p90": 9.0} | tokens | 11 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 1, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 2} | sentences | 11 |  |
| `sentence.length.cv` | 0.9965 | ratio | 11 |  |
| `paragraph.count` | 9 | paragraphs | 9 |  |
| `paragraph.sentence_count.mean` | 1.2222 | sentences/paragraph | 9 |  |
| `paragraph.word_count.mean` | 4.7778 | tokens/paragraph | 9 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 9 |  |
| `dialogue.character_ratio` | 0 | ratio | 9 |  |
| `lexical.token_count` | 43 | tokens | 43 |  |
| `lexical.type_count` | 37 | types | 37 |  |
| `lexical.type_token_ratio` | 0.8605 | ratio | 43 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 0.8605 | ratio | 43 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 86.2867 | tokens/factor | 43 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 0.7209 | ratio | 43 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 1 | types | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2, "word": "thee"}] | word-count list | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 0 | ngram types | 43 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [] | ngram-count list | 43 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.037 | ratio | 27 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.8014 | score | 42 |  |
| `readability.flesch_kincaid_grade` | 5.4019 | grade | 42 |  |
| `readability.coleman_liau_index` | 7.4114 | grade | 42 |  |
| `readability.automated_readability_index` | 4.05 | grade | 42 |  |
| `readability.smog_index` | 8.8418 | grade | 6 | SMOG is unreliable with fewer than 30 sentences (found 6) |
| `syntax.clause_marker_rate` | 4.6512 | markers/100 tokens | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.8182 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1818 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7273 | commas/sentence | 11 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 43 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER I.

Section ID: `s025`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 114 | sentences | 114 |  |
| `sentence.length.mean` | 23.5263 | tokens/sentence | 114 |  |
| `sentence.length.median` | 19.5 | tokens/sentence | 114 |  |
| `sentence.length.stdev` | 17.684 | tokens | 114 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 15.0, "p75": 26.75, "p90": 38.4} | tokens | 114 |  |
| `sentence.length.histogram` | {"0-5": 3, "11-15": 18, "16-20": 27, "21-25": 21, "26-30": 14, "31-40": 10, "41+": 11, "6-10": 10} | sentences | 114 |  |
| `sentence.length.cv` | 0.7517 | ratio | 114 |  |
| `paragraph.count` | 26 | paragraphs | 26 |  |
| `paragraph.sentence_count.mean` | 4.3846 | sentences/paragraph | 26 |  |
| `paragraph.word_count.mean` | 103.1538 | tokens/paragraph | 26 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2308 | ratio | 26 |  |
| `dialogue.character_ratio` | 0.3133 | ratio | 26 |  |
| `lexical.token_count` | 2682 | tokens | 2682 |  |
| `lexical.type_count` | 963 | types | 963 |  |
| `lexical.type_token_ratio` | 0.3591 | ratio | 2682 |  |
| `lexical.mattr` | 0.8094 | ratio | 2682 |  |
| `lexical.mtld` | 91.4665 | tokens/factor | 2682 |  |
| `lexical.hapax_ratio` | 0.2472 | ratio | 2682 |  |
| `repetition.repeated_content_word_types` | 218 | types | 1255 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "saw"}, {"count": 9, "word": "father"}, {"count": 9, "word": "might"}, {"count": 8, "word": "now"}, {"count": 8, "word": "return"}, {"count": 6, "word": "england"}, {"count": 6, "word": "may"}, {"count": 6, "word": "mind"}, {"count": 6, "word": "time"}, {"count": 6, "word": "us"}, {"count": 5, "word": "beautiful"}, {"count": 5, "word": "country"}, {"count": 5, "word": "days"}, {"count": 5, "word": "even"}, {"count": 5, "word": "every"}, {"count": 5, "word": "idea"}, {"count": 5, "word": "one"}, {"count": 5, "word": "rhine"}, {"count": 5, "word": "two"}, {"count": 5, "word": "years"}] | word-count list | 1255 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 132 | ngram types | 2682 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "my father"}, {"count": 4, "n": 2, "ngram": "idea of"}, {"count": 4, "n": 2, "ngram": "my dear"}, {"count": 4, "n": 2, "ngram": "my return"}, {"count": 4, "n": 2, "ngram": "saw the"}, {"count": 4, "n": 2, "ngram": "the rhine"}, {"count": 3, "n": 3, "ngram": "for some time"}, {"count": 3, "n": 3, "ngram": "i have seen"}, {"count": 3, "n": 3, "ngram": "on my return"}, {"count": 3, "n": 3, "ngram": "the idea of"}] | ngram-count list | 2682 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0263 | ratio | 1255 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 54.1802 | score | 2682 |  |
| `readability.flesch_kincaid_grade` | 11.7048 | grade | 2682 |  |
| `readability.coleman_liau_index` | 9.4634 | grade | 2682 |  |
| `readability.automated_readability_index` | 11.8689 | grade | 2682 |  |
| `readability.smog_index` | 13.4315 | grade | 111 |  |
| `syntax.clause_marker_rate` | 10.6264 | markers/100 tokens | 2682 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9523 | markers/100 tokens | 2682 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1579 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3684 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0702 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0439 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9737 | commas/sentence | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0813 | tokens/100 tokens | 2682 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER II.

Section ID: `s026`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 101 | sentences | 101 |  |
| `sentence.length.mean` | 25.1782 | tokens/sentence | 101 |  |
| `sentence.length.median` | 23 | tokens/sentence | 101 |  |
| `sentence.length.stdev` | 12.1022 | tokens | 101 |  |
| `sentence.length.percentiles` | {"p10": 11.0, "p25": 16.0, "p75": 35.0, "p90": 42.0} | tokens | 101 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 14, "16-20": 21, "21-25": 12, "26-30": 11, "31-40": 22, "41+": 12, "6-10": 8} | sentences | 101 |  |
| `sentence.length.cv` | 0.4807 | ratio | 101 |  |
| `paragraph.count` | 23 | paragraphs | 23 |  |
| `paragraph.sentence_count.mean` | 4.3913 | sentences/paragraph | 23 |  |
| `paragraph.word_count.mean` | 110.5652 | tokens/paragraph | 23 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 23 |  |
| `dialogue.character_ratio` | 0.0426 | ratio | 23 |  |
| `lexical.token_count` | 2543 | tokens | 2543 |  |
| `lexical.type_count` | 928 | types | 928 |  |
| `lexical.type_token_ratio` | 0.3649 | ratio | 2543 |  |
| `lexical.mattr` | 0.8052 | ratio | 2543 |  |
| `lexical.mtld` | 96.5363 | tokens/factor | 2543 |  |
| `lexical.hapax_ratio` | 0.256 | ratio | 2543 |  |
| `repetition.repeated_content_word_types` | 198 | types | 1178 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "might"}, {"count": 8, "word": "every"}, {"count": 8, "word": "miserable"}, {"count": 7, "word": "city"}, {"count": 7, "word": "scene"}, {"count": 6, "word": "clerval"}, {"count": 6, "word": "heart"}, {"count": 6, "word": "visited"}, {"count": 5, "word": "days"}, {"count": 5, "word": "mind"}, {"count": 5, "word": "mountains"}, {"count": 5, "word": "new"}, {"count": 5, "word": "now"}, {"count": 5, "word": "oxford"}, {"count": 5, "word": "us"}, {"count": 5, "word": "yet"}, {"count": 4, "word": "alone"}, {"count": 4, "word": "among"}, {"count": 4, "word": "arrived"}, {"count": 4, "word": "edinburgh"}] | word-count list | 1178 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 118 | ngram types | 2543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "my heart"}, {"count": 3, "n": 2, "ngram": "determined to"}, {"count": 3, "n": 2, "ngram": "fixed on"}, {"count": 3, "n": 2, "ngram": "i feared"}, {"count": 3, "n": 2, "ngram": "i might"}, {"count": 3, "n": 2, "ngram": "i saw"}, {"count": 3, "n": 2, "ngram": "months in"}, {"count": 3, "n": 2, "ngram": "my labour"}, {"count": 3, "n": 2, "ngram": "my mind"}, {"count": 3, "n": 2, "ngram": "my soul"}] | ngram-count list | 2543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0178 | ratio | 1178 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 51.3351 | score | 2543 |  |
| `readability.flesch_kincaid_grade` | 12.3541 | grade | 2543 |  |
| `readability.coleman_liau_index` | 9.7792 | grade | 2543 |  |
| `readability.automated_readability_index` | 12.5903 | grade | 2543 |  |
| `readability.smog_index` | 14.2391 | grade | 101 |  |
| `syntax.clause_marker_rate` | 11.2072 | markers/100 tokens | 2543 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0897 | markers/100 tokens | 2543 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2079 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3069 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8119 | commas/sentence | 101 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8651 | tokens/100 tokens | 2543 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER III.

Section ID: `s027`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 141 | sentences | 141 |  |
| `sentence.length.mean` | 24.5035 | tokens/sentence | 141 |  |
| `sentence.length.median` | 22 | tokens/sentence | 141 |  |
| `sentence.length.stdev` | 14.5215 | tokens | 141 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 15.0, "p75": 30.0, "p90": 43.0} | tokens | 141 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 22, "16-20": 22, "21-25": 22, "26-30": 21, "31-40": 17, "41+": 18, "6-10": 14} | sentences | 141 |  |
| `sentence.length.cv` | 0.5926 | ratio | 141 |  |
| `paragraph.count` | 37 | paragraphs | 37 |  |
| `paragraph.sentence_count.mean` | 3.8108 | sentences/paragraph | 37 |  |
| `paragraph.word_count.mean` | 93.3784 | tokens/paragraph | 37 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2703 | ratio | 37 |  |
| `dialogue.character_ratio` | 0.1741 | ratio | 37 |  |
| `lexical.token_count` | 3455 | tokens | 3455 |  |
| `lexical.type_count` | 1077 | types | 1077 |  |
| `lexical.type_token_ratio` | 0.3117 | ratio | 3455 |  |
| `lexical.mattr` | 0.7886 | ratio | 3455 |  |
| `lexical.mtld` | 79.656 | tokens/factor | 3455 |  |
| `lexical.hapax_ratio` | 0.2012 | ratio | 3455 |  |
| `repetition.repeated_content_word_types` | 289 | types | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 14, "word": "might"}, {"count": 12, "word": "one"}, {"count": 11, "word": "will"}, {"count": 10, "word": "felt"}, {"count": 10, "word": "man"}, {"count": 9, "word": "saw"}, {"count": 8, "word": "like"}, {"count": 8, "word": "must"}, {"count": 8, "word": "now"}, {"count": 8, "word": "sun"}, {"count": 7, "word": "promise"}, {"count": 7, "word": "sea"}, {"count": 7, "word": "time"}, {"count": 7, "word": "towards"}, {"count": 7, "word": "upon"}, {"count": 6, "word": "another"}, {"count": 6, "word": "first"}, {"count": 6, "word": "land"}, {"count": 6, "word": "may"}, {"count": 6, "word": "misery"}] | word-count list | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 262 | ngram types | 3455 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 8, "n": 2, "ngram": "the sun"}, {"count": 7, "n": 2, "ngram": "the sea"}, {"count": 6, "n": 2, "ngram": "towards the"}, {"count": 5, "n": 2, "ngram": "i felt"}, {"count": 5, "n": 2, "ngram": "i saw"}, {"count": 5, "n": 2, "ngram": "i thought"}, {"count": 5, "n": 2, "ngram": "my promise"}, {"count": 5, "n": 2, "ngram": "one of"}, {"count": 5, "n": 2, "ngram": "the moon"}, {"count": 5, "n": 2, "ngram": "the wind"}] | ngram-count list | 3455 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0295 | ratio | 1561 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 61.2159 | score | 3455 |  |
| `readability.flesch_kincaid_grade` | 10.8518 | grade | 3455 |  |
| `readability.coleman_liau_index` | 7.928 | grade | 3455 |  |
| `readability.automated_readability_index` | 10.8767 | grade | 3455 |  |
| `readability.smog_index` | 12.6026 | grade | 140 |  |
| `syntax.clause_marker_rate` | 10.767 | markers/100 tokens | 3455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.4573 | markers/100 tokens | 3455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1702 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3901 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0922 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0567 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8865 | commas/sentence | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0709 | tokens/100 tokens | 3455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER IV.

Section ID: `s028`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 141 | sentences | 141 |  |
| `sentence.length.mean` | 26.1064 | tokens/sentence | 141 |  |
| `sentence.length.median` | 24 | tokens/sentence | 141 |  |
| `sentence.length.stdev` | 14.4809 | tokens | 141 |  |
| `sentence.length.percentiles` | {"p10": 9.0, "p25": 17.0, "p75": 33.0, "p90": 47.0} | tokens | 141 |  |
| `sentence.length.histogram` | {"0-5": 8, "11-15": 13, "16-20": 31, "21-25": 23, "26-30": 15, "31-40": 26, "41+": 18, "6-10": 7} | sentences | 141 |  |
| `sentence.length.cv` | 0.5547 | ratio | 141 |  |
| `paragraph.count` | 50 | paragraphs | 50 |  |
| `paragraph.sentence_count.mean` | 2.82 | sentences/paragraph | 50 |  |
| `paragraph.word_count.mean` | 73.62 | tokens/paragraph | 50 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3 | ratio | 50 |  |
| `dialogue.character_ratio` | 0.1718 | ratio | 50 |  |
| `lexical.token_count` | 3681 | tokens | 3681 |  |
| `lexical.type_count` | 1074 | types | 1074 |  |
| `lexical.type_token_ratio` | 0.2918 | ratio | 3681 |  |
| `lexical.mattr` | 0.7995 | ratio | 3681 |  |
| `lexical.mtld` | 82.2987 | tokens/factor | 3681 |  |
| `lexical.hapax_ratio` | 0.1812 | ratio | 3681 |  |
| `repetition.repeated_content_word_types` | 315 | types | 1651 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "father"}, {"count": 14, "word": "death"}, {"count": 13, "word": "one"}, {"count": 11, "word": "body"}, {"count": 11, "word": "kirwin"}, {"count": 11, "word": "mr"}, {"count": 9, "word": "felt"}, {"count": 9, "word": "life"}, {"count": 9, "word": "soon"}, {"count": 8, "word": "clerval"}, {"count": 8, "word": "first"}, {"count": 7, "word": "came"}, {"count": 7, "word": "every"}, {"count": 7, "word": "eyes"}, {"count": 7, "word": "found"}, {"count": 7, "word": "man"}, {"count": 7, "word": "now"}, {"count": 7, "word": "prison"}, {"count": 7, "word": "room"}, {"count": 7, "word": "thought"}] | word-count list | 1651 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 225 | ngram types | 3681 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "my father"}, {"count": 11, "n": 2, "ngram": "mr kirwin"}, {"count": 10, "n": 2, "ngram": "the body"}, {"count": 6, "n": 2, "ngram": "the magistrate"}, {"count": 6, "n": 2, "ngram": "the room"}, {"count": 5, "n": 2, "ngram": "i felt"}, {"count": 5, "n": 2, "ngram": "upon me"}, {"count": 4, "n": 2, "ngram": "a chair"}, {"count": 4, "n": 2, "ngram": "of death"}, {"count": 4, "n": 2, "ngram": "old woman"}] | ngram-count list | 3681 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0188 | ratio | 1651 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 56.0146 | score | 3681 |  |
| `readability.flesch_kincaid_grade` | 12.3221 | grade | 3681 |  |
| `readability.coleman_liau_index` | 8.4044 | grade | 3681 |  |
| `readability.automated_readability_index` | 12.6533 | grade | 3681 |  |
| `readability.smog_index` | 13.6489 | grade | 133 |  |
| `syntax.clause_marker_rate` | 10.8123 | markers/100 tokens | 3681 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8085 | markers/100 tokens | 3681 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2482 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3759 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0922 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0638 | ratio | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.1064 | commas/sentence | 141 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2225 | tokens/100 tokens | 3681 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER V.

Section ID: `s029`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 133 | sentences | 133 |  |
| `sentence.length.mean` | 24.8947 | tokens/sentence | 133 |  |
| `sentence.length.median` | 23 | tokens/sentence | 133 |  |
| `sentence.length.stdev` | 16.1768 | tokens | 133 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 13.0, "p75": 33.0, "p90": 43.8} | tokens | 133 |  |
| `sentence.length.histogram` | {"0-5": 11, "11-15": 18, "16-20": 16, "21-25": 14, "26-30": 19, "31-40": 25, "41+": 17, "6-10": 13} | sentences | 133 |  |
| `sentence.length.cv` | 0.6498 | ratio | 133 |  |
| `paragraph.count` | 44 | paragraphs | 44 |  |
| `paragraph.sentence_count.mean` | 3.0227 | sentences/paragraph | 44 |  |
| `paragraph.word_count.mean` | 75.25 | tokens/paragraph | 44 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3636 | ratio | 44 |  |
| `dialogue.character_ratio` | 0.1733 | ratio | 44 |  |
| `lexical.token_count` | 3311 | tokens | 3311 |  |
| `lexical.type_count` | 1032 | types | 1032 |  |
| `lexical.type_token_ratio` | 0.3117 | ratio | 3311 |  |
| `lexical.mattr` | 0.8184 | ratio | 3311 |  |
| `lexical.mtld` | 95.6691 | tokens/factor | 3311 |  |
| `lexical.hapax_ratio` | 0.2042 | ratio | 3311 |  |
| `repetition.repeated_content_word_types` | 263 | types | 1506 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 16, "word": "elizabeth"}, {"count": 14, "word": "father"}, {"count": 13, "word": "yet"}, {"count": 12, "word": "will"}, {"count": 11, "word": "day"}, {"count": 11, "word": "happiness"}, {"count": 10, "word": "cousin"}, {"count": 10, "word": "may"}, {"count": 10, "word": "one"}, {"count": 10, "word": "sometimes"}, {"count": 8, "word": "love"}, {"count": 8, "word": "us"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "marriage"}, {"count": 7, "word": "might"}, {"count": 7, "word": "victor"}, {"count": 6, "word": "death"}, {"count": 6, "word": "ever"}, {"count": 6, "word": "heart"}, {"count": 6, "word": "peace"}] | word-count list | 1506 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 191 | ngram types | 3311 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 14, "n": 2, "ngram": "my father"}, {"count": 6, "n": 2, "ngram": "my cousin"}, {"count": 5, "n": 2, "ngram": "the day"}, {"count": 5, "n": 2, "ngram": "to see"}, {"count": 4, "n": 2, "ngram": "i felt"}, {"count": 4, "n": 2, "ngram": "i will"}, {"count": 4, "n": 2, "ngram": "my heart"}, {"count": 4, "n": 2, "ngram": "take place"}, {"count": 4, "n": 2, "ngram": "the sun"}, {"count": 4, "n": 2, "ngram": "you may"}] | ngram-count list | 3311 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0252 | ratio | 1506 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.528 | score | 3310 |  |
| `readability.flesch_kincaid_grade` | 11.9385 | grade | 3310 |  |
| `readability.coleman_liau_index` | 8.8936 | grade | 3310 |  |
| `readability.automated_readability_index` | 12.1967 | grade | 3310 |  |
| `readability.smog_index` | 13.5998 | grade | 128 |  |
| `syntax.clause_marker_rate` | 11.7487 | markers/100 tokens | 3311 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 5.4364 | markers/100 tokens | 3311 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1805 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4286 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0451 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0827 | ratio | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0376 | commas/sentence | 133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9967 | tokens/100 tokens | 3311 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VI.

Section ID: `s030`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 102 | sentences | 102 |  |
| `sentence.length.mean` | 24.7353 | tokens/sentence | 102 |  |
| `sentence.length.median` | 23 | tokens/sentence | 102 |  |
| `sentence.length.stdev` | 12.5697 | tokens | 102 |  |
| `sentence.length.percentiles` | {"p10": 10.0, "p25": 16.0, "p75": 30.75, "p90": 40.0} | tokens | 102 |  |
| `sentence.length.histogram` | {"0-5": 4, "11-15": 11, "16-20": 14, "21-25": 23, "26-30": 15, "31-40": 18, "41+": 8, "6-10": 9} | sentences | 102 |  |
| `sentence.length.cv` | 0.5082 | ratio | 102 |  |
| `paragraph.count` | 30 | paragraphs | 30 |  |
| `paragraph.sentence_count.mean` | 3.4 | sentences/paragraph | 30 |  |
| `paragraph.word_count.mean` | 84.1 | tokens/paragraph | 30 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1667 | ratio | 30 |  |
| `dialogue.character_ratio` | 0.1855 | ratio | 30 |  |
| `lexical.token_count` | 2523 | tokens | 2523 |  |
| `lexical.type_count` | 873 | types | 873 |  |
| `lexical.type_token_ratio` | 0.346 | ratio | 2523 |  |
| `lexical.mattr` | 0.7937 | ratio | 2523 |  |
| `lexical.mtld` | 86.0527 | tokens/factor | 2523 |  |
| `lexical.hapax_ratio` | 0.2338 | ratio | 2523 |  |
| `repetition.repeated_content_word_types` | 199 | types | 1118 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 10, "word": "now"}, {"count": 8, "word": "every"}, {"count": 8, "word": "might"}, {"count": 8, "word": "upon"}, {"count": 7, "word": "mind"}, {"count": 6, "word": "elizabeth"}, {"count": 6, "word": "eyes"}, {"count": 6, "word": "life"}, {"count": 6, "word": "man"}, {"count": 6, "word": "room"}, {"count": 6, "word": "said"}, {"count": 6, "word": "time"}, {"count": 5, "word": "magistrate"}, {"count": 5, "word": "will"}, {"count": 4, "word": "arms"}, {"count": 4, "word": "brought"}, {"count": 4, "word": "dreadful"}, {"count": 4, "word": "great"}, {"count": 4, "word": "head"}, {"count": 4, "word": "hope"}] | word-count list | 1118 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 137 | ngram types | 2523 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the room"}, {"count": 5, "n": 2, "ngram": "my eyes"}, {"count": 4, "n": 2, "ngram": "i must"}, {"count": 4, "n": 2, "ngram": "i saw"}, {"count": 4, "n": 2, "ngram": "my wife"}, {"count": 3, "n": 3, "ngram": "the execution of"}, {"count": 3, "n": 2, "ngram": "a tale"}, {"count": 3, "n": 2, "ngram": "beginning to"}, {"count": 3, "n": 2, "ngram": "execution of"}, {"count": 3, "n": 2, "ngram": "had ceased"}] | ngram-count list | 2523 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0242 | ratio | 1118 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 59.2381 | score | 2523 |  |
| `readability.flesch_kincaid_grade` | 11.1417 | grade | 2523 |  |
| `readability.coleman_liau_index` | 8.0638 | grade | 2523 |  |
| `readability.automated_readability_index` | 11.0116 | grade | 2523 |  |
| `readability.smog_index` | 12.9752 | grade | 102 |  |
| `syntax.clause_marker_rate` | 11.6132 | markers/100 tokens | 2523 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.8751 | markers/100 tokens | 2523 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2353 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4118 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.049 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0588 | ratio | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.9216 | commas/sentence | 102 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.9909 | tokens/100 tokens | 2523 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: CHAPTER VII.

Section ID: `s031`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 379 | sentences | 379 |  |
| `sentence.length.mean` | 21.7414 | tokens/sentence | 379 |  |
| `sentence.length.median` | 19 | tokens/sentence | 379 |  |
| `sentence.length.stdev` | 13.2662 | tokens | 379 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 12.0, "p75": 29.0, "p90": 38.0} | tokens | 379 |  |
| `sentence.length.histogram` | {"0-5": 30, "11-15": 67, "16-20": 67, "21-25": 54, "26-30": 44, "31-40": 47, "41+": 32, "6-10": 38} | sentences | 379 |  |
| `sentence.length.cv` | 0.6102 | ratio | 379 |  |
| `paragraph.count` | 87 | paragraphs | 87 |  |
| `paragraph.sentence_count.mean` | 4.3563 | sentences/paragraph | 87 |  |
| `paragraph.word_count.mean` | 94.7126 | tokens/paragraph | 87 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2069 | ratio | 87 |  |
| `dialogue.character_ratio` | 0.2174 | ratio | 87 |  |
| `lexical.token_count` | 8240 | tokens | 8240 |  |
| `lexical.type_count` | 1965 | types | 1965 |  |
| `lexical.type_token_ratio` | 0.2385 | ratio | 8240 |  |
| `lexical.mattr` | 0.8054 | ratio | 8240 |  |
| `lexical.mtld` | 92.3795 | tokens/factor | 8240 |  |
| `lexical.hapax_ratio` | 0.1393 | ratio | 8240 |  |
| `repetition.repeated_content_word_types` | 713 | types | 3797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 40, "word": "will"}, {"count": 40, "word": "yet"}, {"count": 28, "word": "now"}, {"count": 23, "word": "shall"}, {"count": 22, "word": "still"}, {"count": 20, "word": "may"}, {"count": 17, "word": "death"}, {"count": 17, "word": "one"}, {"count": 16, "word": "even"}, {"count": 16, "word": "feel"}, {"count": 15, "word": "ice"}, {"count": 15, "word": "towards"}, {"count": 14, "word": "ever"}, {"count": 14, "word": "eyes"}, {"count": 14, "word": "friend"}, {"count": 14, "word": "said"}, {"count": 13, "word": "die"}, {"count": 13, "word": "first"}, {"count": 13, "word": "heart"}, {"count": 13, "word": "life"}] | word-count list | 3797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 623 | ngram types | 8240 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 13, "n": 2, "ngram": "i shall"}, {"count": 9, "n": 2, "ngram": "you will"}, {"count": 8, "n": 2, "ngram": "my friend"}, {"count": 8, "n": 2, "ngram": "my heart"}, {"count": 7, "n": 2, "ngram": "my enemy"}, {"count": 7, "n": 2, "ngram": "towards the"}, {"count": 7, "n": 2, "ngram": "will be"}, {"count": 6, "n": 2, "ngram": "for ever"}, {"count": 6, "n": 2, "ngram": "his eyes"}, {"count": 6, "n": 2, "ngram": "i will"}] | ngram-count list | 8240 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.029 | ratio | 3797 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.6861 | score | 8239 |  |
| `readability.flesch_kincaid_grade` | 10.3719 | grade | 8239 |  |
| `readability.coleman_liau_index` | 8.6082 | grade | 8239 |  |
| `readability.automated_readability_index` | 10.4024 | grade | 8239 |  |
| `readability.smog_index` | 12.6249 | grade | 367 |  |
| `syntax.clause_marker_rate` | 11.8083 | markers/100 tokens | 8240 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.733 | markers/100 tokens | 8240 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1979 | ratio | 379 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2823 | ratio | 379 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0818 | ratio | 379 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0792 | ratio | 379 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8364 | commas/sentence | 379 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0073 | tokens/100 tokens | 8240 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
