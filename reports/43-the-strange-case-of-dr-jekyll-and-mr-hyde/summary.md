# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `8606977479f5dd29aba45073757fde3532a83dda406e1e9ef3c1194c9d71ed93`
- Configuration hash: `1c4699c93b308905727effbfdc11648acb5b26b5285ab26fa3ecc3bdb9f0d67e`
- Timestamp (UTC): `2026-12-17T21:35:06Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## The strange case of Dr. Jekyll and Mr. Hyde

- Document ID: `doc-ad45aa90edc9`
- Author: Robert Louis Stevenson
- Source: `43.txt`
- Sections: 17
- Paragraphs: 346
- Tokens: 25643

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 1117 | sentences | 1117 |  |
| `sentence.length.mean` | 22.957 | tokens/sentence | 1117 |  |
| `sentence.length.median` | 18 | tokens/sentence | 1117 |  |
| `sentence.length.stdev` | 17.0733 | tokens | 1117 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 10.0, "p75": 32.0, "p90": 47.0} | tokens | 1117 |  |
| `sentence.length.histogram` | {"0-5": 109, "11-15": 177, "16-20": 138, "21-25": 104, "26-30": 96, "31-40": 134, "41+": 170, "6-10": 189} | sentences | 1117 |  |
| `sentence.length.cv` | 0.7437 | ratio | 1117 |  |
| `paragraph.count` | 346 | paragraphs | 346 |  |
| `paragraph.sentence_count.mean` | 3.2283 | sentences/paragraph | 346 |  |
| `paragraph.word_count.mean` | 74.1127 | tokens/paragraph | 346 |  |
| `paragraph.dialogue_tagged_ratio` | 0.578 | ratio | 346 |  |
| `dialogue.character_ratio` | 0.251 | ratio | 346 |  |
| `lexical.token_count` | 25643 | tokens | 25643 |  |
| `lexical.type_count` | 4004 | types | 4004 |  |
| `lexical.type_token_ratio` | 0.1561 | ratio | 25643 |  |
| `lexical.mattr` | 0.8006 | ratio | 25643 |  |
| `lexical.mtld` | 85.5324 | tokens/factor | 25643 |  |
| `lexical.hapax_ratio` | 0.0884 | ratio | 25643 |  |
| `repetition.repeated_content_word_types` | 1608 | types | 11911 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 130, "word": "said"}, {"count": 128, "word": "utterson"}, {"count": 122, "word": "mr"}, {"count": 96, "word": "hyde"}, {"count": 83, "word": "jekyll"}, {"count": 79, "word": "one"}, {"count": 77, "word": "man"}, {"count": 67, "word": "lawyer"}, {"count": 65, "word": "will"}, {"count": 64, "word": "now"}, {"count": 61, "word": "poole"}, {"count": 60, "word": "upon"}, {"count": 59, "word": "sir"}, {"count": 56, "word": "like"}, {"count": 51, "word": "door"}, {"count": 49, "word": "well"}, {"count": 48, "word": "life"}, {"count": 47, "word": "see"}, {"count": 46, "word": "even"}, {"count": 45, "word": "hand"}] | word-count list | 11911 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 2962 | ngram types | 25643 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 71, "n": 2, "ngram": "mr utterson"}, {"count": 65, "n": 2, "ngram": "the lawyer"}, {"count": 35, "n": 2, "ngram": "said the"}, {"count": 31, "n": 2, "ngram": "the door"}, {"count": 30, "n": 2, "ngram": "mr hyde"}, {"count": 27, "n": 2, "ngram": "a man"}, {"count": 26, "n": 2, "ngram": "henry jekyll"}, {"count": 25, "n": 2, "ngram": "edward hyde"}, {"count": 23, "n": 2, "ngram": "the doctor"}, {"count": 22, "n": 2, "ngram": "began to"}] | ngram-count list | 25643 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0426 | ratio | 11911 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.9825 | score | 25637 |  |
| `readability.flesch_kincaid_grade` | 9.8355 | grade | 25637 |  |
| `readability.coleman_liau_index` | 7.5123 | grade | 25637 |  |
| `readability.automated_readability_index` | 9.8949 | grade | 25637 |  |
| `readability.smog_index` | 11.4839 | grade | 1102 |  |
| `syntax.clause_marker_rate` | 9.913 | markers/100 tokens | 25643 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.0245 | markers/100 tokens | 25643 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1307 | ratio | 1117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1782 | ratio | 1117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0931 | ratio | 1117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.043 | ratio | 1117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.8362 | commas/sentence | 1117 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1738 | tokens/100 tokens | 25643 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3 | sentences | 3 |  |
| `sentence.length.mean` | 4.6667 | tokens/sentence | 3 |  |
| `sentence.length.median` | 4 | tokens/sentence | 3 |  |
| `sentence.length.stdev` | 3.2998 | tokens | 3 |  |
| `sentence.length.percentiles` | {"p10": 1.6, "p25": 2.5, "p75": 6.5, "p90": 8.0} | tokens | 3 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 3 |  |
| `sentence.length.cv` | 0.7071 | ratio | 3 |  |
| `paragraph.count` | 3 | paragraphs | 3 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 3 |  |
| `paragraph.word_count.mean` | 4.6667 | tokens/paragraph | 3 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 3 |  |
| `dialogue.character_ratio` | 0 | ratio | 3 |  |
| `lexical.token_count` | 14 | tokens | 14 |  |
| `lexical.type_count` | 14 | types | 14 |  |
| `lexical.type_token_ratio` | 1 | ratio | 14 | TTR is length-sensitive; compare texts of similar length |
| `lexical.mattr` | 1 | ratio | 14 | text has fewer than 50 tokens; MATTR falls back to full-text TTR |
| `lexical.mtld` | 14 | tokens/factor | 14 | MTLD is unstable on short texts |
| `lexical.hapax_ratio` | 1 | ratio | 14 | TTR is length-sensitive; compare texts of similar length |
| `repetition.repeated_content_word_types` | 0 | types | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_content_words` | [] | word-count list | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.repeated_ngram_types` | 0 | ngram types | 14 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.top_ngrams` | [] | ngram-count list | 14 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `repetition.local_content_token_ratio` | 0 | ratio | 10 | repetition may be rhetorical or thematic; review evidence before editing; very short text; repetition diagnostics are unstable |
| `readability.flesch_reading_ease` | 77.8107 | score | 14 | short sample: 14 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 5.8843 | grade | 14 | short sample: 14 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 8.5457 | grade | 14 | short sample: 14 words is below configured min_words=30 |
| `readability.automated_readability_index` | 6.765 | grade | 14 | short sample: 14 words is below configured min_words=30 |
| `readability.smog_index` | 8.8418 | grade | 1 | short sample: 14 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 7.1429 | markers/100 tokens | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 3 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 14 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: STORY OF THE DOOR

Section ID: `s002`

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

### Section: SEARCH FOR MR. HYDE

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

### Section: DR. JEKYLL WAS QUITE AT EASE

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

### Section: THE CAREW MURDER CASE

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

### Section: INCIDENT OF THE LETTER

Section ID: `s006`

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

### Section: INCIDENT OF DR. LANYON

Section ID: `s007`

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

### Section: INCIDENT AT THE WINDOW

Section ID: `s008`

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

### Section: THE LAST NIGHT

Section ID: `s009`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 2 | sentences | 2 |  |
| `sentence.length.mean` | 5 | tokens/sentence | 2 |  |
| `sentence.length.median` | 5 | tokens/sentence | 2 |  |
| `sentence.length.stdev` | 2 | tokens | 2 |  |
| `sentence.length.percentiles` | {"p10": 3.4, "p25": 4.0, "p75": 6.0, "p90": 6.6} | tokens | 2 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 0, "16-20": 0, "21-25": 0, "26-30": 0, "31-40": 0, "41+": 0, "6-10": 1} | sentences | 2 |  |
| `sentence.length.cv` | 0.4 | ratio | 2 |  |
| `paragraph.count` | 2 | paragraphs | 2 |  |
| `paragraph.sentence_count.mean` | 1 | sentences/paragraph | 2 |  |
| `paragraph.word_count.mean` | 5 | tokens/paragraph | 2 |  |
| `paragraph.dialogue_tagged_ratio` | 0 | ratio | 2 |  |
| `dialogue.character_ratio` | 0 | ratio | 2 |  |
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
| `readability.flesch_reading_ease` | 52.865 | score | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.flesch_kincaid_grade` | 8.37 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.coleman_liau_index` | 11.816 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.automated_readability_index` | 8.062 | grade | 10 | short sample: 10 words is below configured min_words=30 |
| `readability.smog_index` | 11.2081 | grade | 1 | short sample: 10 words is below configured min_words=30; SMOG is unreliable with fewer than 30 sentences (found 1) |
| `syntax.clause_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 0 | markers/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 1 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0 | commas/sentence | 2 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0 | tokens/100 tokens | 10 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: STORY OF THE DOOR

Section ID: `s010`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 114 | sentences | 114 |  |
| `sentence.length.mean` | 21.0526 | tokens/sentence | 114 |  |
| `sentence.length.median` | 17 | tokens/sentence | 114 |  |
| `sentence.length.stdev` | 14.1451 | tokens | 114 |  |
| `sentence.length.percentiles` | {"p10": 7.0, "p25": 10.25, "p75": 28.75, "p90": 41.4} | tokens | 114 |  |
| `sentence.length.histogram` | {"0-5": 7, "11-15": 26, "16-20": 10, "21-25": 14, "26-30": 13, "31-40": 10, "41+": 12, "6-10": 22} | sentences | 114 |  |
| `sentence.length.cv` | 0.6719 | ratio | 114 |  |
| `paragraph.count` | 28 | paragraphs | 28 |  |
| `paragraph.sentence_count.mean` | 4.0714 | sentences/paragraph | 28 |  |
| `paragraph.word_count.mean` | 85.7143 | tokens/paragraph | 28 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6786 | ratio | 28 |  |
| `dialogue.character_ratio` | 0.6082 | ratio | 28 |  |
| `lexical.token_count` | 2400 | tokens | 2400 |  |
| `lexical.type_count` | 808 | types | 808 |  |
| `lexical.type_token_ratio` | 0.3367 | ratio | 2400 |  |
| `lexical.mattr` | 0.8015 | ratio | 2400 |  |
| `lexical.mtld` | 87.9324 | tokens/factor | 2400 |  |
| `lexical.hapax_ratio` | 0.2288 | ratio | 2400 |  |
| `repetition.repeated_content_word_types` | 168 | types | 1098 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 19, "word": "man"}, {"count": 17, "word": "mr"}, {"count": 15, "word": "said"}, {"count": 14, "word": "one"}, {"count": 11, "word": "utterson"}, {"count": 10, "word": "enfield"}, {"count": 10, "word": "like"}, {"count": 9, "word": "name"}, {"count": 9, "word": "street"}, {"count": 8, "word": "door"}, {"count": 8, "word": "never"}, {"count": 8, "word": "see"}, {"count": 8, "word": "way"}, {"count": 8, "word": "well"}, {"count": 7, "word": "cheque"}, {"count": 7, "word": "sir"}, {"count": 6, "word": "good"}, {"count": 6, "word": "know"}, {"count": 6, "word": "last"}, {"count": 6, "word": "make"}] | word-count list | 1098 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 124 | ngram types | 2400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 10, "n": 2, "ngram": "mr utterson"}, {"count": 7, "n": 2, "ngram": "a man"}, {"count": 7, "n": 2, "ngram": "said mr"}, {"count": 6, "n": 2, "ngram": "mr enfield"}, {"count": 5, "n": 3, "ngram": "said mr utterson"}, {"count": 5, "n": 2, "ngram": "the cheque"}, {"count": 5, "n": 2, "ngram": "the lawyer"}, {"count": 4, "n": 2, "ngram": "and yet"}, {"count": 4, "n": 2, "ngram": "the child's"}, {"count": 4, "n": 2, "ngram": "the door"}] | ngram-count list | 2400 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0446 | ratio | 1098 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.9616 | score | 2400 |  |
| `readability.flesch_kincaid_grade` | 8.4522 | grade | 2400 |  |
| `readability.coleman_liau_index` | 6.804 | grade | 2400 |  |
| `readability.automated_readability_index` | 8.3288 | grade | 2400 |  |
| `readability.smog_index` | 10.3868 | grade | 114 |  |
| `syntax.clause_marker_rate` | 10.2083 | markers/100 tokens | 2400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6667 | markers/100 tokens | 2400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0965 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.3772 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0702 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0088 | ratio | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.4474 | commas/sentence | 114 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2083 | tokens/100 tokens | 2400 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: SEARCH FOR MR. HYDE

Section ID: `s011`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 138 | sentences | 138 |  |
| `sentence.length.mean` | 21.3333 | tokens/sentence | 138 |  |
| `sentence.length.median` | 18 | tokens/sentence | 138 |  |
| `sentence.length.stdev` | 17.7145 | tokens | 138 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 29.5, "p90": 42.3} | tokens | 138 |  |
| `sentence.length.histogram` | {"0-5": 19, "11-15": 19, "16-20": 18, "21-25": 13, "26-30": 9, "31-40": 18, "41+": 16, "6-10": 26} | sentences | 138 |  |
| `sentence.length.cv` | 0.8304 | ratio | 138 |  |
| `paragraph.count` | 50 | paragraphs | 50 |  |
| `paragraph.sentence_count.mean` | 2.76 | sentences/paragraph | 50 |  |
| `paragraph.word_count.mean` | 58.88 | tokens/paragraph | 50 |  |
| `paragraph.dialogue_tagged_ratio` | 0.66 | ratio | 50 |  |
| `dialogue.character_ratio` | 0.2498 | ratio | 50 |  |
| `lexical.token_count` | 2944 | tokens | 2944 |  |
| `lexical.type_count` | 955 | types | 955 |  |
| `lexical.type_token_ratio` | 0.3244 | ratio | 2944 |  |
| `lexical.mattr` | 0.8086 | ratio | 2944 |  |
| `lexical.mtld` | 86.9511 | tokens/factor | 2944 |  |
| `lexical.hapax_ratio` | 0.2188 | ratio | 2944 |  |
| `repetition.repeated_content_word_types` | 220 | types | 1441 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 36, "word": "mr"}, {"count": 22, "word": "hyde"}, {"count": 21, "word": "utterson"}, {"count": 16, "word": "lawyer"}, {"count": 16, "word": "said"}, {"count": 14, "word": "will"}, {"count": 12, "word": "jekyll"}, {"count": 11, "word": "dr"}, {"count": 11, "word": "thought"}, {"count": 10, "word": "face"}, {"count": 10, "word": "now"}, {"count": 10, "word": "see"}, {"count": 9, "word": "man"}, {"count": 9, "word": "old"}, {"count": 8, "word": "door"}, {"count": 7, "word": "friend"}, {"count": 7, "word": "house"}, {"count": 7, "word": "little"}, {"count": 7, "word": "mind"}, {"count": 7, "word": "must"}] | word-count list | 1441 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 183 | ngram types | 2944 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 18, "n": 2, "ngram": "mr utterson"}, {"count": 15, "n": 2, "ngram": "mr hyde"}, {"count": 15, "n": 2, "ngram": "the lawyer"}, {"count": 7, "n": 2, "ngram": "the door"}, {"count": 5, "n": 2, "ngram": "his friend"}, {"count": 5, "n": 2, "ngram": "the will"}, {"count": 4, "n": 3, "ngram": "of the will"}, {"count": 4, "n": 3, "ngram": "said mr utterson"}, {"count": 4, "n": 2, "ngram": "a man"}, {"count": 4, "n": 2, "ngram": "began to"}] | ngram-count list | 2944 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.059 | ratio | 1441 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 68.9107 | score | 2943 |  |
| `readability.flesch_kincaid_grade` | 8.9457 | grade | 2943 |  |
| `readability.coleman_liau_index` | 7.4429 | grade | 2943 |  |
| `readability.automated_readability_index` | 8.9629 | grade | 2943 |  |
| `readability.smog_index` | 10.8947 | grade | 138 |  |
| `syntax.clause_marker_rate` | 9.341 | markers/100 tokens | 2944 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9062 | markers/100 tokens | 2944 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0797 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4348 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1449 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0435 | ratio | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7536 | commas/sentence | 138 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1889 | tokens/100 tokens | 2944 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: DR. JEKYLL WAS QUITE AT EASE

Section ID: `s012`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 42 | sentences | 42 |  |
| `sentence.length.mean` | 19 | tokens/sentence | 42 |  |
| `sentence.length.median` | 13.5 | tokens/sentence | 42 |  |
| `sentence.length.stdev` | 14.7487 | tokens | 42 |  |
| `sentence.length.percentiles` | {"p10": 5.1, "p25": 9.0, "p75": 25.5, "p90": 44.5} | tokens | 42 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 11, "16-20": 4, "21-25": 2, "26-30": 3, "31-40": 3, "41+": 5, "6-10": 9} | sentences | 42 |  |
| `sentence.length.cv` | 0.7762 | ratio | 42 |  |
| `paragraph.count` | 17 | paragraphs | 17 |  |
| `paragraph.sentence_count.mean` | 2.4706 | sentences/paragraph | 17 |  |
| `paragraph.word_count.mean` | 46.9412 | tokens/paragraph | 17 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7059 | ratio | 17 |  |
| `dialogue.character_ratio` | 0.5885 | ratio | 17 |  |
| `lexical.token_count` | 798 | tokens | 798 |  |
| `lexical.type_count` | 330 | types | 330 |  |
| `lexical.type_token_ratio` | 0.4135 | ratio | 798 |  |
| `lexical.mattr` | 0.7985 | ratio | 798 |  |
| `lexical.mtld` | 74.2374 | tokens/factor | 798 |  |
| `lexical.hapax_ratio` | 0.2794 | ratio | 798 |  |
| `repetition.repeated_content_word_types` | 51 | types | 365 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 13, "word": "utterson"}, {"count": 9, "word": "said"}, {"count": 8, "word": "good"}, {"count": 6, "word": "doctor"}, {"count": 6, "word": "know"}, {"count": 6, "word": "man"}, {"count": 6, "word": "one"}, {"count": 6, "word": "will"}, {"count": 5, "word": "jekyll"}, {"count": 4, "word": "make"}, {"count": 4, "word": "well"}, {"count": 3, "word": "ask"}, {"count": 3, "word": "great"}, {"count": 3, "word": "hyde"}, {"count": 3, "word": "lawyer"}, {"count": 3, "word": "liked"}, {"count": 3, "word": "mr"}, {"count": 3, "word": "never"}, {"count": 3, "word": "pedant"}, {"count": 3, "word": "promise"}] | word-count list | 365 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 45 | ngram types | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "the doctor"}, {"count": 3, "n": 2, "ngram": "i know"}, {"count": 3, "n": 2, "ngram": "said he"}, {"count": 3, "n": 2, "ngram": "said the"}, {"count": 3, "n": 2, "ngram": "you know"}, {"count": 2, "n": 3, "ngram": "a very great"}, {"count": 2, "n": 3, "ngram": "a very strange"}, {"count": 2, "n": 3, "ngram": "good of you"}, {"count": 2, "n": 3, "ngram": "great interest in"}, {"count": 2, "n": 3, "ngram": "i only ask"}] | ngram-count list | 798 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0685 | ratio | 365 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 72.2056 | score | 798 |  |
| `readability.flesch_kincaid_grade` | 7.9082 | grade | 798 |  |
| `readability.coleman_liau_index` | 6.3021 | grade | 798 |  |
| `readability.automated_readability_index` | 7.0221 | grade | 798 |  |
| `readability.smog_index` | 10.6606 | grade | 42 |  |
| `syntax.clause_marker_rate` | 9.3985 | markers/100 tokens | 798 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2607 | markers/100 tokens | 798 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.119 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4286 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0476 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0 | ratio | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.619 | commas/sentence | 42 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1278 | tokens/100 tokens | 798 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE CAREW MURDER CASE

Section ID: `s013`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 63 | sentences | 63 |  |
| `sentence.length.mean` | 26.4286 | tokens/sentence | 63 |  |
| `sentence.length.median` | 21 | tokens/sentence | 63 |  |
| `sentence.length.stdev` | 19.3659 | tokens | 63 |  |
| `sentence.length.percentiles` | {"p10": 7.2, "p25": 11.0, "p75": 34.0, "p90": 50.4} | tokens | 63 |  |
| `sentence.length.histogram` | {"0-5": 1, "11-15": 8, "16-20": 7, "21-25": 5, "26-30": 5, "31-40": 11, "41+": 12, "6-10": 14} | sentences | 63 |  |
| `sentence.length.cv` | 0.7328 | ratio | 63 |  |
| `paragraph.count` | 18 | paragraphs | 18 |  |
| `paragraph.sentence_count.mean` | 3.5 | sentences/paragraph | 18 |  |
| `paragraph.word_count.mean` | 92.5 | tokens/paragraph | 18 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3333 | ratio | 18 |  |
| `dialogue.character_ratio` | 0.1167 | ratio | 18 |  |
| `lexical.token_count` | 1665 | tokens | 1665 |  |
| `lexical.type_count` | 663 | types | 663 |  |
| `lexical.type_token_ratio` | 0.3982 | ratio | 1665 |  |
| `lexical.mattr` | 0.8029 | ratio | 1665 |  |
| `lexical.mtld` | 91.8397 | tokens/factor | 1665 |  |
| `lexical.hapax_ratio` | 0.2859 | ratio | 1665 |  |
| `repetition.repeated_content_word_types` | 115 | types | 785 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 12, "word": "mr"}, {"count": 8, "word": "said"}, {"count": 7, "word": "upon"}, {"count": 7, "word": "utterson"}, {"count": 6, "word": "hyde"}, {"count": 6, "word": "maid"}, {"count": 6, "word": "many"}, {"count": 6, "word": "never"}, {"count": 6, "word": "seen"}, {"count": 5, "word": "fog"}, {"count": 5, "word": "moment"}, {"count": 5, "word": "stick"}, {"count": 4, "word": "broken"}, {"count": 4, "word": "gentleman"}, {"count": 4, "word": "good"}, {"count": 4, "word": "house"}, {"count": 4, "word": "like"}, {"count": 4, "word": "man"}, {"count": 4, "word": "next"}, {"count": 4, "word": "one"}] | word-count list | 785 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 65 | ngram types | 1665 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 6, "n": 2, "ngram": "mr utterson"}, {"count": 5, "n": 2, "ngram": "mr hyde"}, {"count": 4, "n": 2, "ngram": "the maid"}, {"count": 4, "n": 2, "ngram": "the stick"}, {"count": 4, "n": 2, "ngram": "upon the"}, {"count": 3, "n": 2, "ngram": "next moment"}, {"count": 3, "n": 2, "ngram": "the body"}, {"count": 3, "n": 2, "ngram": "the fog"}, {"count": 3, "n": 2, "ngram": "the lane"}, {"count": 3, "n": 2, "ngram": "the next"}] | ngram-count list | 1665 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0255 | ratio | 785 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 60.6506 | score | 1664 |  |
| `readability.flesch_kincaid_grade` | 11.3614 | grade | 1664 |  |
| `readability.coleman_liau_index` | 8.2637 | grade | 1664 |  |
| `readability.automated_readability_index` | 11.9495 | grade | 1664 |  |
| `readability.smog_index` | 12.1474 | grade | 63 |  |
| `syntax.clause_marker_rate` | 10.1502 | markers/100 tokens | 1665 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.964 | markers/100 tokens | 1665 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2063 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4921 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0476 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0159 | ratio | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0794 | commas/sentence | 63 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1411 | tokens/100 tokens | 1665 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INCIDENT OF THE LETTER

Section ID: `s014`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 97 | sentences | 97 |  |
| `sentence.length.mean` | 16.8454 | tokens/sentence | 97 |  |
| `sentence.length.median` | 11 | tokens/sentence | 97 |  |
| `sentence.length.stdev` | 14.6564 | tokens | 97 |  |
| `sentence.length.percentiles` | {"p10": 4.6, "p25": 6.0, "p75": 21.0, "p90": 34.4} | tokens | 97 |  |
| `sentence.length.histogram` | {"0-5": 18, "11-15": 20, "16-20": 12, "21-25": 5, "26-30": 6, "31-40": 7, "41+": 7, "6-10": 22} | sentences | 97 |  |
| `sentence.length.cv` | 0.8701 | ratio | 97 |  |
| `paragraph.count` | 38 | paragraphs | 38 |  |
| `paragraph.sentence_count.mean` | 2.5526 | sentences/paragraph | 38 |  |
| `paragraph.word_count.mean` | 43 | tokens/paragraph | 38 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6579 | ratio | 38 |  |
| `dialogue.character_ratio` | 0.3394 | ratio | 38 |  |
| `lexical.token_count` | 1634 | tokens | 1634 |  |
| `lexical.type_count` | 605 | types | 605 |  |
| `lexical.type_token_ratio` | 0.3703 | ratio | 1634 |  |
| `lexical.mattr` | 0.802 | ratio | 1634 |  |
| `lexical.mtld` | 92.7706 | tokens/factor | 1634 |  |
| `lexical.hapax_ratio` | 0.2564 | ratio | 1634 |  |
| `repetition.repeated_content_word_types` | 114 | types | 762 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "utterson"}, {"count": 14, "word": "said"}, {"count": 10, "word": "mr"}, {"count": 9, "word": "lawyer"}, {"count": 8, "word": "sir"}, {"count": 7, "word": "guest"}, {"count": 7, "word": "letter"}, {"count": 7, "word": "one"}, {"count": 6, "word": "clerk"}, {"count": 6, "word": "jekyll"}, {"count": 5, "word": "business"}, {"count": 5, "word": "doctor"}, {"count": 5, "word": "like"}, {"count": 5, "word": "might"}, {"count": 5, "word": "poole"}, {"count": 5, "word": "rather"}, {"count": 5, "word": "returned"}, {"count": 5, "word": "sure"}, {"count": 5, "word": "well"}, {"count": 4, "word": "dr"}] | word-count list | 762 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 82 | ngram types | 1634 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 9, "n": 2, "ngram": "the lawyer"}, {"count": 7, "n": 2, "ngram": "mr utterson"}, {"count": 5, "n": 2, "ngram": "the clerk"}, {"count": 5, "n": 2, "ngram": "the doctor"}, {"count": 4, "n": 2, "ngram": "he said"}, {"count": 4, "n": 2, "ngram": "said the"}, {"count": 3, "n": 2, "ngram": "a letter"}, {"count": 3, "n": 2, "ngram": "and now"}, {"count": 3, "n": 2, "ngram": "at last"}, {"count": 3, "n": 2, "ngram": "dr jekyll"}] | ngram-count list | 1634 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0367 | ratio | 762 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 73.5543 | score | 1634 |  |
| `readability.flesch_kincaid_grade` | 7.1848 | grade | 1634 |  |
| `readability.coleman_liau_index` | 6.92 | grade | 1634 |  |
| `readability.automated_readability_index` | 6.5994 | grade | 1634 |  |
| `readability.smog_index` | 10.3038 | grade | 97 |  |
| `syntax.clause_marker_rate` | 8.2619 | markers/100 tokens | 1634 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3048 | markers/100 tokens | 1634 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0825 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4021 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.134 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0309 | ratio | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.3196 | commas/sentence | 97 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.224 | tokens/100 tokens | 1634 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INCIDENT OF DR. LANYON

Section ID: `s015`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 62 | sentences | 62 |  |
| `sentence.length.mean` | 24.0645 | tokens/sentence | 62 |  |
| `sentence.length.median` | 19 | tokens/sentence | 62 |  |
| `sentence.length.stdev` | 15.0117 | tokens | 62 |  |
| `sentence.length.percentiles` | {"p10": 8.0, "p25": 12.25, "p75": 35.0, "p90": 46.0} | tokens | 62 |  |
| `sentence.length.histogram` | {"0-5": 2, "11-15": 13, "16-20": 7, "21-25": 5, "26-30": 4, "31-40": 9, "41+": 11, "6-10": 11} | sentences | 62 |  |
| `sentence.length.cv` | 0.6238 | ratio | 62 |  |
| `paragraph.count` | 13 | paragraphs | 13 |  |
| `paragraph.sentence_count.mean` | 4.7692 | sentences/paragraph | 13 |  |
| `paragraph.word_count.mean` | 114.7692 | tokens/paragraph | 13 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4615 | ratio | 13 |  |
| `dialogue.character_ratio` | 0.2449 | ratio | 13 |  |
| `lexical.token_count` | 1492 | tokens | 1492 |  |
| `lexical.type_count` | 548 | types | 548 |  |
| `lexical.type_token_ratio` | 0.3673 | ratio | 1492 |  |
| `lexical.mattr` | 0.7989 | ratio | 1492 |  |
| `lexical.mtld` | 88.5693 | tokens/factor | 1492 |  |
| `lexical.hapax_ratio` | 0.2453 | ratio | 1492 |  |
| `repetition.repeated_content_word_types` | 115 | types | 680 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 15, "word": "utterson"}, {"count": 8, "word": "lanyon"}, {"count": 7, "word": "jekyll"}, {"count": 6, "word": "doctor"}, {"count": 6, "word": "friend"}, {"count": 6, "word": "must"}, {"count": 6, "word": "one"}, {"count": 5, "word": "dead"}, {"count": 5, "word": "dr"}, {"count": 5, "word": "life"}, {"count": 5, "word": "now"}, {"count": 5, "word": "said"}, {"count": 4, "word": "came"}, {"count": 4, "word": "death"}, {"count": 4, "word": "disappearance"}, {"count": 4, "word": "face"}, {"count": 4, "word": "house"}, {"count": 4, "word": "hyde"}, {"count": 4, "word": "mr"}, {"count": 4, "word": "old"}] | word-count list | 680 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 64 | ngram types | 1492 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "the doctor"}, {"count": 3, "n": 2, "ngram": "and yet"}, {"count": 3, "n": 2, "ngram": "he thought"}, {"count": 3, "n": 2, "ngram": "seemed to"}, {"count": 3, "n": 2, "ngram": "the death"}, {"count": 3, "n": 2, "ngram": "the house"}, {"count": 3, "n": 2, "ngram": "the lawyer"}, {"count": 2, "n": 3, "ngram": "am the chief"}, {"count": 2, "n": 3, "ngram": "by the hand"}, {"count": 2, "n": 3, "ngram": "came out of"}] | ngram-count list | 1492 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0279 | ratio | 680 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.2623 | score | 1492 |  |
| `readability.flesch_kincaid_grade` | 10.1348 | grade | 1492 |  |
| `readability.coleman_liau_index` | 7.4003 | grade | 1492 |  |
| `readability.automated_readability_index` | 10.1715 | grade | 1492 |  |
| `readability.smog_index` | 11.8655 | grade | 62 |  |
| `syntax.clause_marker_rate` | 10.4558 | markers/100 tokens | 1492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6863 | markers/100 tokens | 1492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.2581 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.4839 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0645 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0161 | ratio | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.7742 | commas/sentence | 62 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.8043 | tokens/100 tokens | 1492 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: INCIDENT AT THE WINDOW

Section ID: `s016`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 33 | sentences | 33 |  |
| `sentence.length.mean` | 16.7576 | tokens/sentence | 33 |  |
| `sentence.length.median` | 15 | tokens/sentence | 33 |  |
| `sentence.length.stdev` | 11.0646 | tokens | 33 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 25.0, "p90": 31.8} | tokens | 33 |  |
| `sentence.length.histogram` | {"0-5": 5, "11-15": 5, "16-20": 5, "21-25": 4, "26-30": 2, "31-40": 4, "41+": 1, "6-10": 7} | sentences | 33 |  |
| `sentence.length.cv` | 0.6603 | ratio | 33 |  |
| `paragraph.count` | 14 | paragraphs | 14 |  |
| `paragraph.sentence_count.mean` | 2.3571 | sentences/paragraph | 14 |  |
| `paragraph.word_count.mean` | 39.5 | tokens/paragraph | 14 |  |
| `paragraph.dialogue_tagged_ratio` | 0.7857 | ratio | 14 |  |
| `dialogue.character_ratio` | 0.4734 | ratio | 14 |  |
| `lexical.token_count` | 553 | tokens | 553 |  |
| `lexical.type_count` | 249 | types | 249 |  |
| `lexical.type_token_ratio` | 0.4503 | ratio | 553 |  |
| `lexical.mattr` | 0.8057 | ratio | 553 |  |
| `lexical.mtld` | 89.801 | tokens/factor | 553 |  |
| `lexical.hapax_ratio` | 0.2785 | ratio | 553 |  |
| `repetition.repeated_content_word_types` | 39 | types | 247 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 9, "word": "mr"}, {"count": 8, "word": "utterson"}, {"count": 7, "word": "enfield"}, {"count": 6, "word": "said"}, {"count": 5, "word": "jekyll"}, {"count": 3, "word": "court"}, {"count": 3, "word": "dr"}, {"count": 3, "word": "even"}, {"count": 3, "word": "god"}, {"count": 3, "word": "like"}, {"count": 3, "word": "saw"}, {"count": 3, "word": "us"}, {"count": 3, "word": "way"}, {"count": 2, "word": "by-street"}, {"count": 2, "word": "come"}, {"count": 2, "word": "doctor"}, {"count": 2, "word": "forgive"}, {"count": 2, "word": "found"}, {"count": 2, "word": "glimpse"}, {"count": 2, "word": "good"}] | word-count list | 247 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 27 | ngram types | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 5, "n": 2, "ngram": "mr enfield"}, {"count": 3, "n": 2, "ngram": "mr utterson"}, {"count": 3, "n": 2, "ngram": "the court"}, {"count": 2, "n": 3, "ngram": "and take a"}, {"count": 2, "n": 3, "ngram": "found it out"}, {"count": 2, "n": 3, "ngram": "god forgive us"}, {"count": 2, "n": 3, "ngram": "said the lawyer"}, {"count": 2, "n": 3, "ngram": "the by-street and"}, {"count": 2, "n": 2, "ngram": "and take"}, {"count": 2, "n": 2, "ngram": "by-street and"}] | ngram-count list | 553 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.081 | ratio | 247 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 78.4539 | score | 553 |  |
| `readability.flesch_kincaid_grade` | 6.4796 | grade | 553 |  |
| `readability.coleman_liau_index` | 6.0812 | grade | 553 |  |
| `readability.automated_readability_index` | 5.891 | grade | 553 |  |
| `readability.smog_index` | 8.9278 | grade | 33 |  |
| `syntax.clause_marker_rate` | 9.7649 | markers/100 tokens | 553 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.9783 | markers/100 tokens | 553 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0303 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.5758 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0606 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.1212 | ratio | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.5152 | commas/sentence | 33 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4467 | tokens/100 tokens | 553 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: THE LAST NIGHT

Section ID: `s017`

#### Measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 563 | sentences | 563 |  |
| `sentence.length.mean` | 25.103 | tokens/sentence | 563 |  |
| `sentence.length.median` | 21 | tokens/sentence | 563 |  |
| `sentence.length.stdev` | 17.7025 | tokens | 563 |  |
| `sentence.length.percentiles` | {"p10": 6.0, "p25": 11.0, "p75": 35.0, "p90": 49.0} | tokens | 563 |  |
| `sentence.length.histogram` | {"0-5": 49, "11-15": 75, "16-20": 75, "21-25": 56, "26-30": 54, "31-40": 72, "41+": 106, "6-10": 76} | sentences | 563 |  |
| `sentence.length.cv` | 0.7052 | ratio | 563 |  |
| `paragraph.count` | 163 | paragraphs | 163 |  |
| `paragraph.sentence_count.mean` | 3.454 | sentences/paragraph | 163 |  |
| `paragraph.word_count.mean` | 86.7055 | tokens/paragraph | 163 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5399 | ratio | 163 |  |
| `dialogue.character_ratio` | 0.1717 | ratio | 163 |  |
| `lexical.token_count` | 14133 | tokens | 14133 |  |
| `lexical.type_count` | 2822 | types | 2822 |  |
| `lexical.type_token_ratio` | 0.1997 | ratio | 14133 |  |
| `lexical.mattr` | 0.7978 | ratio | 14133 |  |
| `lexical.mtld` | 83.2339 | tokens/factor | 14133 |  |
| `lexical.hapax_ratio` | 0.1192 | ratio | 14133 |  |
| `repetition.repeated_content_word_types` | 1019 | types | 6515 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 57, "word": "said"}, {"count": 55, "word": "hyde"}, {"count": 46, "word": "poole"}, {"count": 45, "word": "jekyll"}, {"count": 43, "word": "now"}, {"count": 38, "word": "utterson"}, {"count": 37, "word": "upon"}, {"count": 35, "word": "life"}, {"count": 35, "word": "one"}, {"count": 34, "word": "sir"}, {"count": 33, "word": "man"}, {"count": 33, "word": "will"}, {"count": 31, "word": "hand"}, {"count": 30, "word": "mr"}, {"count": 29, "word": "even"}, {"count": 27, "word": "lawyer"}, {"count": 27, "word": "like"}, {"count": 26, "word": "door"}, {"count": 26, "word": "well"}, {"count": 25, "word": "back"}] | word-count list | 6515 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 1399 | ngram types | 14133 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 27, "n": 2, "ngram": "the lawyer"}, {"count": 23, "n": 2, "ngram": "mr utterson"}, {"count": 22, "n": 2, "ngram": "edward hyde"}, {"count": 18, "n": 2, "ngram": "henry jekyll"}, {"count": 17, "n": 2, "ngram": "said the"}, {"count": 15, "n": 3, "ngram": "of edward hyde"}, {"count": 15, "n": 2, "ngram": "of edward"}, {"count": 15, "n": 2, "ngram": "the cabinet"}, {"count": 15, "n": 2, "ngram": "the door"}, {"count": 14, "n": 2, "ngram": "began to"}] | ngram-count list | 14133 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0388 | ratio | 6515 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 62.6273 | score | 14129 |  |
| `readability.flesch_kincaid_grade` | 10.8713 | grade | 14129 |  |
| `readability.coleman_liau_index` | 7.755 | grade | 14129 |  |
| `readability.automated_readability_index` | 11.1409 | grade | 14129 |  |
| `readability.smog_index` | 12.0649 | grade | 553 |  |
| `syntax.clause_marker_rate` | 10.1323 | markers/100 tokens | 14133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.2312 | markers/100 tokens | 14133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1439 | ratio | 563 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2593 | ratio | 563 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0924 | ratio | 563 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0568 | ratio | 563 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 2.0551 | commas/sentence | 563 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1958 | tokens/100 tokens | 14133 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
