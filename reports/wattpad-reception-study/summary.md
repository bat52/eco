# ECO analysis summary

- ECO version: `0.1.0`
- Schema version: `0.1`
- Language: `en`
- Input hash: `36e15ce771c3147e58a3fe4f1fdf4b38063f68775dca67417c7eb798b3ad23e9`
- Configuration hash: `7044cea34de066bd1e90047773c3d4a38236ad5e1222383da5734dad60cbce1f`
- Timestamp (UTC): `2026-12-17T22:19:07Z`
- Enabled analyzers: sentence, paragraph, lexical, repetition, readability, syntax
- Measurements are deterministic diagnostics, not a composite literary-quality score.

## high-01-347026415-the-hate-we-loved

- Document ID: `doc-80b3e6c9e167`
- Author: unknown
- Source: `high-01-347026415-the-hate-we-loved.txt`
- Sections: 11
- Paragraphs: 2338
- Tokens: 71682

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8275 | sentences | 8275 |  |
| `sentence.length.mean` | 8.6625 | tokens/sentence | 8275 |  |
| `sentence.length.median` | 7 | tokens/sentence | 8275 |  |
| `sentence.length.stdev` | 7.1056 | tokens | 8275 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 12.0, "p90": 17.0} | tokens | 8275 |  |
| `sentence.length.histogram` | {"0-5": 3105, "11-15": 1352, "16-20": 588, "21-25": 254, "26-30": 139, "31-40": 81, "41+": 29, "6-10": 2727} | sentences | 8275 |  |
| `sentence.length.cv` | 0.8203 | ratio | 8275 |  |
| `paragraph.count` | 2338 | paragraphs | 2338 |  |
| `paragraph.sentence_count.mean` | 3.5393 | sentences/paragraph | 2338 |  |
| `paragraph.word_count.mean` | 30.6595 | tokens/paragraph | 2338 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6745 | ratio | 2338 |  |
| `dialogue.character_ratio` | 0.2183 | ratio | 2338 |  |
| `lexical.token_count` | 71682 | tokens | 71682 |  |
| `lexical.type_count` | 5810 | types | 5810 |  |
| `lexical.type_token_ratio` | 0.0811 | ratio | 71682 |  |
| `lexical.mattr` | 0.8106 | ratio | 71682 |  |
| `lexical.mtld` | 90.1608 | tokens/factor | 71682 |  |
| `lexical.hapax_ratio` | 0.035 | ratio | 71682 |  |
| `repetition.repeated_content_word_types` | 3128 | types | 35444 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 482, "word": "said"}, {"count": 372, "word": "nishit"}, {"count": 366, "word": "looked"}, {"count": 251, "word": "eyes"}, {"count": 228, "word": "asked"}, {"count": 227, "word": "like"}, {"count": 217, "word": "back"}, {"count": 199, "word": "face"}, {"count": 189, "word": "now"}, {"count": 185, "word": "one"}, {"count": 183, "word": "hand"}, {"count": 183, "word": "will"}, {"count": 182, "word": "just"}, {"count": 156, "word": "ahaan"}, {"count": 154, "word": "guys"}, {"count": 146, "word": "head"}, {"count": 141, "word": "roy"}, {"count": 140, "word": "lips"}, {"count": 139, "word": "voice"}, {"count": 137, "word": "room"}] | word-count list | 35444 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11627 | ngram types | 71682 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 243, "n": 2, "ngram": "looked at"}, {"count": 169, "n": 2, "ngram": "i said"}, {"count": 155, "n": 2, "ngram": "he said"}, {"count": 146, "n": 2, "ngram": "i looked"}, {"count": 132, "n": 2, "ngram": "my eyes"}, {"count": 114, "n": 2, "ngram": "said and"}, {"count": 103, "n": 3, "ngram": "i looked at"}, {"count": 94, "n": 2, "ngram": "i asked"}, {"count": 84, "n": 3, "ngram": "looked at me"}, {"count": 75, "n": 2, "ngram": "my lips"}] | ngram-count list | 71682 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0804 | ratio | 35444 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.8594 | score | 71209 |  |
| `readability.flesch_kincaid_grade` | 3.8969 | grade | 71209 |  |
| `readability.coleman_liau_index` | 4.8897 | grade | 71209 |  |
| `readability.automated_readability_index` | 2.244 | grade | 71209 |  |
| `readability.smog_index` | 7.5395 | grade | 8060 |  |
| `syntax.clause_marker_rate` | 7.2975 | markers/100 tokens | 71682 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9087 | markers/100 tokens | 71682 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0205 | ratio | 8275 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0895 | ratio | 8275 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0997 | ratio | 8275 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0835 | ratio | 8275 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.2512 | commas/sentence | 8275 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4439 | tokens/100 tokens | 71682 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: ये कम्बख्त खिड़की पे चाँद किसकी दुआओं से उतर आया।

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: दिल तो बच्चा है जी

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: ' ROY '

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: THE PRESENT

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: ✿ SPECIAL SCENE ✿

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: ✿ 3 YEARS LATER ✿

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: ✿ THE MARRIAGE DAY ✿

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: ✿ IN MANDAP ✿

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: ✿ AHUJA MANSION ✿

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: THE 'HATE' WE LOVED

Section ID: `s011`

_Section metrics were disabled or unavailable._

## high-02-416093138-he-is-not-my-friend

- Document ID: `doc-3db4c8720869`
- Author: unknown
- Source: `high-02-416093138-he-is-not-my-friend.txt`
- Sections: 2
- Paragraphs: 7979
- Tokens: 64016

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 9148 | sentences | 9148 |  |
| `sentence.length.mean` | 6.9978 | tokens/sentence | 9148 |  |
| `sentence.length.median` | 6 | tokens/sentence | 9148 |  |
| `sentence.length.stdev` | 5.0357 | tokens | 9148 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 9.0, "p90": 14.0} | tokens | 9148 |  |
| `sentence.length.histogram` | {"0-5": 4428, "11-15": 1136, "16-20": 417, "21-25": 167, "26-30": 46, "31-40": 9, "41+": 3, "6-10": 2942} | sentences | 9148 |  |
| `sentence.length.cv` | 0.7196 | ratio | 9148 |  |
| `paragraph.count` | 7979 | paragraphs | 7979 |  |
| `paragraph.sentence_count.mean` | 1.1465 | sentences/paragraph | 7979 |  |
| `paragraph.word_count.mean` | 8.0231 | tokens/paragraph | 7979 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3014 | ratio | 7979 |  |
| `dialogue.character_ratio` | 0.2477 | ratio | 7979 |  |
| `lexical.token_count` | 64016 | tokens | 64016 |  |
| `lexical.type_count` | 3308 | types | 3308 |  |
| `lexical.type_token_ratio` | 0.0517 | ratio | 64016 |  |
| `lexical.mattr` | 0.8283 | ratio | 64016 |  |
| `lexical.mtld` | 102.2081 | tokens/factor | 64016 |  |
| `lexical.hapax_ratio` | 0.0165 | ratio | 64016 |  |
| `repetition.repeated_content_word_types` | 2095 | types | 33940 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 1139, "word": "esha"}, {"count": 1131, "word": "abhi"}, {"count": 509, "word": "looked"}, {"count": 366, "word": "aditi"}, {"count": 325, "word": "vicky"}, {"count": 282, "word": "toward"}, {"count": 222, "word": "eyes"}, {"count": 199, "word": "something"}, {"count": 195, "word": "immediately"}, {"count": 193, "word": "even"}, {"count": 187, "word": "geeta"}, {"count": 184, "word": "mahesh"}, {"count": 183, "word": "away"}, {"count": 176, "word": "one"}, {"count": 175, "word": "still"}, {"count": 172, "word": "moment"}, {"count": 170, "word": "know"}, {"count": 163, "word": "just"}, {"count": 157, "word": "around"}, {"count": 157, "word": "smile"}] | word-count list | 33940 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 10813 | ngram types | 64016 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 238, "n": 2, "ngram": "looked at"}, {"count": 111, "n": 2, "ngram": "toward the"}, {"count": 103, "n": 2, "ngram": "stared at"}, {"count": 94, "n": 2, "ngram": "her eyes"}, {"count": 94, "n": 2, "ngram": "wanted to"}, {"count": 88, "n": 2, "ngram": "a moment"}, {"count": 80, "n": 3, "ngram": "for a moment"}, {"count": 77, "n": 3, "ngram": "looked at her"}, {"count": 75, "n": 2, "ngram": "she looked"}, {"count": 71, "n": 3, "ngram": "looked at him"}] | ngram-count list | 64016 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.09 | ratio | 33940 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.6879 | score | 64015 |  |
| `readability.flesch_kincaid_grade` | 5.0238 | grade | 64015 |  |
| `readability.coleman_liau_index` | 6.6362 | grade | 64015 |  |
| `readability.automated_readability_index` | 3.4313 | grade | 64015 |  |
| `readability.smog_index` | 8.0126 | grade | 9018 |  |
| `syntax.clause_marker_rate` | 6.7952 | markers/100 tokens | 64016 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.9633 | markers/100 tokens | 64016 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0178 | ratio | 9148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0448 | ratio | 9148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0812 | ratio | 9148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0284 | ratio | 9148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3086 | commas/sentence | 9148 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.9586 | tokens/100 tokens | 64016 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: **SPLASH!**

Section ID: `s002`

_Section metrics were disabled or unavailable._

## high-03-125159419-hitched-completed

- Document ID: `doc-05712555cb41`
- Author: unknown
- Source: `high-03-125159419-hitched-completed.txt`
- Sections: 12
- Paragraphs: 3538
- Tokens: 83609

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 9317 | sentences | 9317 |  |
| `sentence.length.mean` | 8.9738 | tokens/sentence | 9317 |  |
| `sentence.length.median` | 8 | tokens/sentence | 9317 |  |
| `sentence.length.stdev` | 6.1403 | tokens | 9317 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 12.0, "p90": 17.0} | tokens | 9317 |  |
| `sentence.length.histogram` | {"0-5": 3074, "11-15": 2019, "16-20": 834, "21-25": 295, "26-30": 87, "31-40": 39, "41+": 9, "6-10": 2960} | sentences | 9317 |  |
| `sentence.length.cv` | 0.6842 | ratio | 9317 |  |
| `paragraph.count` | 3538 | paragraphs | 3538 |  |
| `paragraph.sentence_count.mean` | 2.6334 | sentences/paragraph | 3538 |  |
| `paragraph.word_count.mean` | 23.6317 | tokens/paragraph | 3538 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3338 | ratio | 3538 |  |
| `dialogue.character_ratio` | 0.0006 | ratio | 3538 |  |
| `lexical.token_count` | 83609 | tokens | 83609 |  |
| `lexical.type_count` | 5485 | types | 5485 |  |
| `lexical.type_token_ratio` | 0.0656 | ratio | 83609 |  |
| `lexical.mattr` | 0.8049 | ratio | 83609 |  |
| `lexical.mtld` | 86.7746 | tokens/factor | 83609 |  |
| `lexical.hapax_ratio` | 0.0255 | ratio | 83609 |  |
| `repetition.repeated_content_word_types` | 3209 | types | 44607 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2104, "word": "raabia"}, {"count": 1642, "word": "saad"}, {"count": 619, "word": "looked"}, {"count": 364, "word": "eyes"}, {"count": 351, "word": "smiled"}, {"count": 307, "word": "head"}, {"count": 300, "word": "will"}, {"count": 277, "word": "felt"}, {"count": 248, "word": "back"}, {"count": 217, "word": "face"}, {"count": 215, "word": "around"}, {"count": 192, "word": "said"}, {"count": 188, "word": "held"}, {"count": 186, "word": "room"}, {"count": 184, "word": "hand"}, {"count": 181, "word": "one"}, {"count": 171, "word": "guys"}, {"count": 169, "word": "away"}, {"count": 166, "word": "time"}, {"count": 160, "word": "mr"}] | word-count list | 44607 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 16339 | ngram types | 83609 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 227, "n": 2, "ngram": "looked at"}, {"count": 182, "n": 2, "ngram": "her head"}, {"count": 181, "n": 2, "ngram": "her eyes"}, {"count": 131, "n": 2, "ngram": "she looked"}, {"count": 113, "n": 2, "ngram": "her father"}, {"count": 111, "n": 2, "ngram": "his head"}, {"count": 110, "n": 2, "ngram": "raabia felt"}, {"count": 109, "n": 2, "ngram": "raabia looked"}, {"count": 108, "n": 2, "ngram": "held her"}, {"count": 108, "n": 2, "ngram": "the room"}] | ngram-count list | 83609 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1106 | ratio | 44607 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 77.8765 | score | 83563 |  |
| `readability.flesch_kincaid_grade` | 4.8314 | grade | 83563 |  |
| `readability.coleman_liau_index` | 6.8926 | grade | 83563 |  |
| `readability.automated_readability_index` | 4.0663 | grade | 83563 |  |
| `readability.smog_index` | 7.8602 | grade | 8528 |  |
| `syntax.clause_marker_rate` | 7.6726 | markers/100 tokens | 83609 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.3442 | markers/100 tokens | 83609 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0364 | ratio | 9317 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0724 | ratio | 9317 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0705 | ratio | 9317 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0206 | ratio | 9317 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3366 | commas/sentence | 9317 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.873 | tokens/100 tokens | 83609 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: 'B****** SAAD!'

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: BEEP, BEEP

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: 'WOOHOOOOOOOOO!'

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: 'B****** SAAD!'

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: KNOCK, KNOCK

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: KNOCK, KNOCK

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: 'HEENA!'

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: 'HEENA!'

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: 'MORE!'

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: 'GET NEW BOTTLE, I WANT MORE.'

Section ID: `s011`

_Section metrics were disabled or unavailable._

### Section: 'RAABIA.'

Section ID: `s012`

_Section metrics were disabled or unavailable._

## high-04-267420278-am-i-falling-for-him

- Document ID: `doc-e230ead29468`
- Author: unknown
- Source: `high-04-267420278-am-i-falling-for-him.txt`
- Sections: 1
- Paragraphs: 2262
- Tokens: 72839

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6205 | sentences | 6205 |  |
| `sentence.length.mean` | 11.7388 | tokens/sentence | 6205 |  |
| `sentence.length.median` | 11 | tokens/sentence | 6205 |  |
| `sentence.length.stdev` | 7.6138 | tokens | 6205 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 16.0, "p90": 22.0} | tokens | 6205 |  |
| `sentence.length.histogram` | {"0-5": 1413, "11-15": 1621, "16-20": 910, "21-25": 462, "26-30": 181, "31-40": 93, "41+": 19, "6-10": 1506} | sentences | 6205 |  |
| `sentence.length.cv` | 0.6486 | ratio | 6205 |  |
| `paragraph.count` | 2262 | paragraphs | 2262 |  |
| `paragraph.sentence_count.mean` | 2.7431 | sentences/paragraph | 2262 |  |
| `paragraph.word_count.mean` | 32.2011 | tokens/paragraph | 2262 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3656 | ratio | 2262 |  |
| `dialogue.character_ratio` | 0.3129 | ratio | 2262 |  |
| `lexical.token_count` | 72839 | tokens | 72839 |  |
| `lexical.type_count` | 3598 | types | 3598 |  |
| `lexical.type_token_ratio` | 0.0494 | ratio | 72839 |  |
| `lexical.mattr` | 0.8019 | ratio | 72839 |  |
| `lexical.mtld` | 81.6769 | tokens/factor | 72839 |  |
| `lexical.hapax_ratio` | 0.0171 | ratio | 72839 |  |
| `repetition.repeated_content_word_types` | 2215 | types | 36004 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 1228, "word": "ramya"}, {"count": 1104, "word": "abhi"}, {"count": 834, "word": "said"}, {"count": 568, "word": "asked"}, {"count": 551, "word": "will"}, {"count": 338, "word": "looked"}, {"count": 255, "word": "like"}, {"count": 249, "word": "felt"}, {"count": 225, "word": "face"}, {"count": 217, "word": "now"}, {"count": 213, "word": "know"}, {"count": 189, "word": "get"}, {"count": 185, "word": "see"}, {"count": 185, "word": "went"}, {"count": 172, "word": "time"}, {"count": 170, "word": "eyes"}, {"count": 169, "word": "happy"}, {"count": 156, "word": "mother"}, {"count": 155, "word": "marriage"}, {"count": 153, "word": "akash"}] | word-count list | 36004 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 13588 | ngram types | 72839 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 185, "n": 2, "ngram": "ramya was"}, {"count": 160, "n": 2, "ngram": "said ramya"}, {"count": 151, "n": 2, "ngram": "and asked"}, {"count": 150, "n": 2, "ngram": "looked at"}, {"count": 145, "n": 2, "ngram": "asked her"}, {"count": 144, "n": 2, "ngram": "and said"}, {"count": 144, "n": 2, "ngram": "said abhi"}, {"count": 141, "n": 2, "ngram": "i will"}, {"count": 122, "n": 2, "ngram": "she felt"}, {"count": 116, "n": 2, "ngram": "to see"}] | ngram-count list | 72839 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1058 | ratio | 36004 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 74.9068 | score | 72813 |  |
| `readability.flesch_kincaid_grade` | 5.987 | grade | 72813 |  |
| `readability.coleman_liau_index` | 6.9829 | grade | 72813 |  |
| `readability.automated_readability_index` | 5.0659 | grade | 72813 |  |
| `readability.smog_index` | 8.8202 | grade | 5696 |  |
| `syntax.clause_marker_rate` | 8.1261 | markers/100 tokens | 72839 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.6565 | markers/100 tokens | 72839 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.1054 | ratio | 6205 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0612 | ratio | 6205 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1563 | ratio | 6205 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0116 | ratio | 6205 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5686 | commas/sentence | 6205 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8191 | tokens/100 tokens | 72839 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

## high-05-177150627-love-me-true-love-me-book-2

- Document ID: `doc-2f13aa140544`
- Author: unknown
- Source: `high-05-177150627-love-me-true-love-me-book-2.txt`
- Sections: 1
- Paragraphs: 1712
- Tokens: 57833

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3687 | sentences | 3687 |  |
| `sentence.length.mean` | 15.6857 | tokens/sentence | 3687 |  |
| `sentence.length.median` | 14 | tokens/sentence | 3687 |  |
| `sentence.length.stdev` | 9.8823 | tokens | 3687 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 8.0, "p75": 21.0, "p90": 29.0} | tokens | 3687 |  |
| `sentence.length.histogram` | {"0-5": 472, "11-15": 815, "16-20": 624, "21-25": 424, "26-30": 235, "31-40": 225, "41+": 85, "6-10": 807} | sentences | 3687 |  |
| `sentence.length.cv` | 0.63 | ratio | 3687 |  |
| `paragraph.count` | 1712 | paragraphs | 1712 |  |
| `paragraph.sentence_count.mean` | 2.1536 | sentences/paragraph | 1712 |  |
| `paragraph.word_count.mean` | 33.781 | tokens/paragraph | 1712 |  |
| `paragraph.dialogue_tagged_ratio` | 0.5461 | ratio | 1712 |  |
| `dialogue.character_ratio` | 0.2837 | ratio | 1712 |  |
| `lexical.token_count` | 57833 | tokens | 57833 |  |
| `lexical.type_count` | 4198 | types | 4198 |  |
| `lexical.type_token_ratio` | 0.0726 | ratio | 57833 |  |
| `lexical.mattr` | 0.8052 | ratio | 57833 |  |
| `lexical.mtld` | 84.2382 | tokens/factor | 57833 |  |
| `lexical.hapax_ratio` | 0.032 | ratio | 57833 |  |
| `repetition.repeated_content_word_types` | 2192 | types | 25655 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 830, "word": "faye"}, {"count": 312, "word": "said"}, {"count": 302, "word": "silas"}, {"count": 260, "word": "chloe"}, {"count": 257, "word": "asked"}, {"count": 188, "word": "lia"}, {"count": 169, "word": "looked"}, {"count": 166, "word": "back"}, {"count": 155, "word": "like"}, {"count": 146, "word": "one"}, {"count": 140, "word": "eyes"}, {"count": 121, "word": "thought"}, {"count": 116, "word": "know"}, {"count": 116, "word": "time"}, {"count": 112, "word": "door"}, {"count": 110, "word": "dr"}, {"count": 109, "word": "man"}, {"count": 108, "word": "andrea"}, {"count": 107, "word": "look"}, {"count": 106, "word": "house"}] | word-count list | 25655 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 9329 | ngram types | 57833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 82, "n": 2, "ngram": "she said"}, {"count": 76, "n": 2, "ngram": "he asked"}, {"count": 76, "n": 2, "ngram": "the door"}, {"count": 71, "n": 2, "ngram": "and faye"}, {"count": 66, "n": 2, "ngram": "dr degraff"}, {"count": 66, "n": 2, "ngram": "he said"}, {"count": 66, "n": 2, "ngram": "she asked"}, {"count": 65, "n": 2, "ngram": "the house"}, {"count": 61, "n": 2, "ngram": "going to"}, {"count": 61, "n": 2, "ngram": "her eyes"}] | ngram-count list | 57833 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0693 | ratio | 25655 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.9231 | score | 57828 |  |
| `readability.flesch_kincaid_grade` | 6.0541 | grade | 57828 |  |
| `readability.coleman_liau_index` | 6.2216 | grade | 57828 |  |
| `readability.automated_readability_index` | 5.6386 | grade | 57828 |  |
| `readability.smog_index` | 8.5515 | grade | 3644 |  |
| `syntax.clause_marker_rate` | 9.6502 | markers/100 tokens | 57833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 4.5562 | markers/100 tokens | 57833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0575 | ratio | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0841 | ratio | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1231 | ratio | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0252 | ratio | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.8967 | commas/sentence | 3687 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0202 | tokens/100 tokens | 57833 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

## high-06-366834263-wicked-little-minx-brazen-bluestockings-2

- Document ID: `doc-94ff7254b805`
- Author: unknown
- Source: `high-06-366834263-wicked-little-minx-brazen-bluestockings-2.txt`
- Sections: 3
- Paragraphs: 2607
- Tokens: 85397

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7964 | sentences | 7964 |  |
| `sentence.length.mean` | 10.7229 | tokens/sentence | 7964 |  |
| `sentence.length.median` | 9 | tokens/sentence | 7964 |  |
| `sentence.length.stdev` | 7.3488 | tokens | 7964 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 15.0, "p90": 21.0} | tokens | 7964 |  |
| `sentence.length.histogram` | {"0-5": 2207, "11-15": 1596, "16-20": 1005, "21-25": 513, "26-30": 207, "31-40": 105, "41+": 18, "6-10": 2313} | sentences | 7964 |  |
| `sentence.length.cv` | 0.6853 | ratio | 7964 |  |
| `paragraph.count` | 2607 | paragraphs | 2607 |  |
| `paragraph.sentence_count.mean` | 3.0549 | sentences/paragraph | 2607 |  |
| `paragraph.word_count.mean` | 32.7568 | tokens/paragraph | 2607 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3824 | ratio | 2607 |  |
| `dialogue.character_ratio` | 0.2257 | ratio | 2607 |  |
| `lexical.token_count` | 85397 | tokens | 85397 |  |
| `lexical.type_count` | 5899 | types | 5899 |  |
| `lexical.type_token_ratio` | 0.0691 | ratio | 85397 |  |
| `lexical.mattr` | 0.8286 | ratio | 85397 |  |
| `lexical.mtld` | 109.6223 | tokens/factor | 85397 |  |
| `lexical.hapax_ratio` | 0.0273 | ratio | 85397 |  |
| `repetition.repeated_content_word_types` | 3405 | types | 40561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 314, "word": "adrian"}, {"count": 279, "word": "eyes"}, {"count": 261, "word": "back"}, {"count": 233, "word": "like"}, {"count": 231, "word": "made"}, {"count": 223, "word": "olivia"}, {"count": 215, "word": "captain"}, {"count": 204, "word": "way"}, {"count": 199, "word": "just"}, {"count": 199, "word": "one"}, {"count": 189, "word": "even"}, {"count": 180, "word": "dash"}, {"count": 179, "word": "still"}, {"count": 178, "word": "voice"}, {"count": 169, "word": "now"}, {"count": 169, "word": "said"}, {"count": 164, "word": "away"}, {"count": 160, "word": "time"}, {"count": 152, "word": "man"}, {"count": 149, "word": "hand"}] | word-count list | 40561 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 15149 | ngram types | 85397 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 124, "n": 2, "ngram": "made her"}, {"count": 115, "n": 2, "ngram": "his eyes"}, {"count": 111, "n": 2, "ngram": "the way"}, {"count": 90, "n": 2, "ngram": "her eyes"}, {"count": 80, "n": 2, "ngram": "her heart"}, {"count": 80, "n": 2, "ngram": "his voice"}, {"count": 77, "n": 2, "ngram": "a moment"}, {"count": 75, "n": 2, "ngram": "the captain"}, {"count": 71, "n": 2, "ngram": "his head"}, {"count": 69, "n": 2, "ngram": "he said"}] | ngram-count list | 85397 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0353 | ratio | 40561 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.1622 | score | 85395 |  |
| `readability.flesch_kincaid_grade` | 4.9279 | grade | 85395 |  |
| `readability.coleman_liau_index` | 6.8061 | grade | 85395 |  |
| `readability.automated_readability_index` | 4.3058 | grade | 85395 |  |
| `readability.smog_index` | 8.461 | grade | 7828 |  |
| `syntax.clause_marker_rate` | 7.0916 | markers/100 tokens | 85397 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3865 | markers/100 tokens | 85397 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.023 | ratio | 7964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0918 | ratio | 7964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1141 | ratio | 7964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0119 | ratio | 7964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.61 | commas/sentence | 7964 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4825 | tokens/100 tokens | 85397 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: THE END

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: BLURB:

Section ID: `s003`

_Section metrics were disabled or unavailable._

## high-07-413868426-paro-meri-chaudharain

- Document ID: `doc-b1653f7bea97`
- Author: unknown
- Source: `high-07-413868426-paro-meri-chaudharain.txt`
- Sections: 40
- Paragraphs: 7779
- Tokens: 44562

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8031 | sentences | 8031 |  |
| `sentence.length.mean` | 5.5487 | tokens/sentence | 8031 |  |
| `sentence.length.median` | 5 | tokens/sentence | 8031 |  |
| `sentence.length.stdev` | 3.5345 | tokens | 8031 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 7.0, "p90": 10.0} | tokens | 8031 |  |
| `sentence.length.histogram` | {"0-5": 4627, "11-15": 539, "16-20": 101, "21-25": 25, "26-30": 8, "31-40": 2, "41+": 0, "6-10": 2729} | sentences | 8031 |  |
| `sentence.length.cv` | 0.637 | ratio | 8031 |  |
| `paragraph.count` | 7779 | paragraphs | 7779 |  |
| `paragraph.sentence_count.mean` | 1.0324 | sentences/paragraph | 7779 |  |
| `paragraph.word_count.mean` | 5.7285 | tokens/paragraph | 7779 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2788 | ratio | 7779 |  |
| `dialogue.character_ratio` | 0.3367 | ratio | 7779 |  |
| `lexical.token_count` | 44562 | tokens | 44562 |  |
| `lexical.type_count` | 3517 | types | 3517 |  |
| `lexical.type_token_ratio` | 0.0789 | ratio | 44562 |  |
| `lexical.mattr` | 0.8537 | ratio | 44562 |  |
| `lexical.mtld` | 132.324 | tokens/factor | 44562 |  |
| `lexical.hapax_ratio` | 0.0297 | ratio | 44562 |  |
| `repetition.repeated_content_word_types` | 2054 | types | 31543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 819, "word": "paro"}, {"count": 768, "word": "veer"}, {"count": 449, "word": "ji"}, {"count": 437, "word": "looked"}, {"count": 422, "word": "hai"}, {"count": 393, "word": "smiled"}, {"count": 258, "word": "nahi"}, {"count": 251, "word": "eyes"}, {"count": 242, "word": "vishal"}, {"count": 209, "word": "vikram"}, {"count": 204, "word": "main"}, {"count": 202, "word": "ram"}, {"count": 200, "word": "bhi"}, {"count": 192, "word": "mohini"}, {"count": 191, "word": "ki"}, {"count": 191, "word": "smile"}, {"count": 187, "word": "face"}, {"count": 176, "word": "towards"}, {"count": 169, "word": "chaudhrain"}, {"count": 165, "word": "toh"}] | word-count list | 31543 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7471 | ngram types | 44562 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 298, "n": 2, "ngram": "looked at"}, {"count": 108, "n": 2, "ngram": "dada ji"}, {"count": 105, "n": 2, "ngram": "pati ji"}, {"count": 94, "n": 2, "ngram": "her eyes"}, {"count": 86, "n": 2, "ngram": "paro smiled"}, {"count": 80, "n": 2, "ngram": "appeared on"}, {"count": 77, "n": 2, "ngram": "sarpanch ji"}, {"count": 75, "n": 3, "ngram": "looked at him"}, {"count": 70, "n": 3, "ngram": "smile appeared on"}, {"count": 70, "n": 2, "ngram": "paro looked"}] | ngram-count list | 44562 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1331 | ratio | 31543 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 71.6084 | score | 44551 |  |
| `readability.flesch_kincaid_grade` | 4.8309 | grade | 44551 |  |
| `readability.coleman_liau_index` | 6.2718 | grade | 44551 |  |
| `readability.automated_readability_index` | 3.1658 | grade | 44551 |  |
| `readability.smog_index` | 7.4366 | grade | 7097 |  |
| `syntax.clause_marker_rate` | 4.2862 | markers/100 tokens | 44562 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.7324 | markers/100 tokens | 44562 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0078 | ratio | 8031 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0852 | ratio | 8031 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0523 | ratio | 8031 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0186 | ratio | 8031 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.169 | commas/sentence | 8031 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 3.1035 | tokens/100 tokens | 44562 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: VEER CHAUDHARY

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: PARO

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s011`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s012`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s013`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s014`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s015`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s016`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s017`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s018`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s019`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s020`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s021`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s022`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s023`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s024`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s025`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s026`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s027`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s028`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s029`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s030`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s031`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s032`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s033`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s034`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s035`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s036`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s037`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s038`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s039`

_Section metrics were disabled or unavailable._

### Section: TOO CONTINUED

Section ID: `s040`

_Section metrics were disabled or unavailable._

## high-08-389160724-warm-hands

- Document ID: `doc-dd114bca2d02`
- Author: unknown
- Source: `high-08-389160724-warm-hands.txt`
- Sections: 43
- Paragraphs: 1671
- Tokens: 52238

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4347 | sentences | 4347 |  |
| `sentence.length.mean` | 12.017 | tokens/sentence | 4347 |  |
| `sentence.length.median` | 9 | tokens/sentence | 4347 |  |
| `sentence.length.stdev` | 9.5749 | tokens | 4347 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 18.0, "p90": 26.0} | tokens | 4347 |  |
| `sentence.length.histogram` | {"0-5": 1387, "11-15": 613, "16-20": 478, "21-25": 334, "26-30": 230, "31-40": 215, "41+": 41, "6-10": 1049} | sentences | 4347 |  |
| `sentence.length.cv` | 0.7968 | ratio | 4347 |  |
| `paragraph.count` | 1671 | paragraphs | 1671 |  |
| `paragraph.sentence_count.mean` | 2.6014 | sentences/paragraph | 1671 |  |
| `paragraph.word_count.mean` | 31.2615 | tokens/paragraph | 1671 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3094 | ratio | 1671 |  |
| `dialogue.character_ratio` | 0.2407 | ratio | 1671 |  |
| `lexical.token_count` | 52238 | tokens | 52238 |  |
| `lexical.type_count` | 5509 | types | 5509 |  |
| `lexical.type_token_ratio` | 0.1055 | ratio | 52238 |  |
| `lexical.mattr` | 0.8298 | ratio | 52238 |  |
| `lexical.mtld` | 110.0495 | tokens/factor | 52238 |  |
| `lexical.hapax_ratio` | 0.0503 | ratio | 52238 |  |
| `repetition.repeated_content_word_types` | 2722 | types | 23975 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 322, "word": "like"}, {"count": 281, "word": "know"}, {"count": 253, "word": "matt"}, {"count": 201, "word": "people"}, {"count": 184, "word": "even"}, {"count": 178, "word": "just"}, {"count": 154, "word": "one"}, {"count": 141, "word": "think"}, {"count": 136, "word": "get"}, {"count": 136, "word": "want"}, {"count": 115, "word": "time"}, {"count": 109, "word": "something"}, {"count": 107, "word": "us"}, {"count": 102, "word": "way"}, {"count": 99, "word": "look"}, {"count": 98, "word": "back"}, {"count": 98, "word": "will"}, {"count": 95, "word": "make"}, {"count": 91, "word": "now"}, {"count": 90, "word": "good"}] | word-count list | 23975 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7230 | ngram types | 52238 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 109, "n": 2, "ngram": "i know"}, {"count": 92, "n": 2, "ngram": "want to"}, {"count": 58, "n": 2, "ngram": "don't know"}, {"count": 51, "n": 3, "ngram": "i don't know"}, {"count": 45, "n": 2, "ngram": "i want"}, {"count": 43, "n": 2, "ngram": "i think"}, {"count": 43, "n": 2, "ngram": "to get"}, {"count": 43, "n": 2, "ngram": "to make"}, {"count": 41, "n": 2, "ngram": "like a"}, {"count": 41, "n": 2, "ngram": "my life"}] | ngram-count list | 52238 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0543 | ratio | 23975 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 79.1409 | score | 52226 |  |
| `readability.flesch_kincaid_grade` | 5.3165 | grade | 52226 |  |
| `readability.coleman_liau_index` | 6.1443 | grade | 52226 |  |
| `readability.automated_readability_index` | 4.2812 | grade | 52226 |  |
| `readability.smog_index` | 8.7255 | grade | 4191 |  |
| `syntax.clause_marker_rate` | 7.9176 | markers/100 tokens | 52238 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0878 | markers/100 tokens | 52238 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0446 | ratio | 4347 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1159 | ratio | 4347 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0637 | ratio | 4347 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.009 | ratio | 4347 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7775 | commas/sentence | 4347 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.2768 | tokens/100 tokens | 52238 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s011`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s012`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s013`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s014`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s015`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s016`

_Section metrics were disabled or unavailable._

### Section: EVERYONE SAY HI TO BRIEEEE

Section ID: `s017`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s018`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s019`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s020`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s021`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s022`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s023`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s024`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s025`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s026`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s027`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s028`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s029`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s030`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s031`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s032`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s033`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s034`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s035`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s036`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s037`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s038`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s039`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s040`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s041`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s042`

_Section metrics were disabled or unavailable._

### Section: ˗ˏˋ★‿︵‧ ˚ ₊⊹

Section ID: `s043`

_Section metrics were disabled or unavailable._

## high-09-384952411-hope-of-it-all

- Document ID: `doc-a00e16da834f`
- Author: unknown
- Source: `high-09-384952411-hope-of-it-all.txt`
- Sections: 4
- Paragraphs: 3134
- Tokens: 46999

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5735 | sentences | 5735 |  |
| `sentence.length.mean` | 8.1951 | tokens/sentence | 5735 |  |
| `sentence.length.median` | 7 | tokens/sentence | 5735 |  |
| `sentence.length.stdev` | 5.8349 | tokens | 5735 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 11.0, "p90": 16.0} | tokens | 5735 |  |
| `sentence.length.histogram` | {"0-5": 2167, "11-15": 1095, "16-20": 386, "21-25": 143, "26-30": 34, "31-40": 13, "41+": 5, "6-10": 1892} | sentences | 5735 |  |
| `sentence.length.cv` | 0.712 | ratio | 5735 |  |
| `paragraph.count` | 3134 | paragraphs | 3134 |  |
| `paragraph.sentence_count.mean` | 1.8299 | sentences/paragraph | 3134 |  |
| `paragraph.word_count.mean` | 14.9965 | tokens/paragraph | 3134 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3392 | ratio | 3134 |  |
| `dialogue.character_ratio` | 0.2731 | ratio | 3134 |  |
| `lexical.token_count` | 46999 | tokens | 46999 |  |
| `lexical.type_count` | 5032 | types | 5032 |  |
| `lexical.type_token_ratio` | 0.1071 | ratio | 46999 |  |
| `lexical.mattr` | 0.824 | ratio | 46999 |  |
| `lexical.mtld` | 106.834 | tokens/factor | 46999 |  |
| `lexical.hapax_ratio` | 0.0503 | ratio | 46999 |  |
| `repetition.repeated_content_word_types` | 2484 | types | 23368 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 247, "word": "like"}, {"count": 244, "word": "aarav"}, {"count": 210, "word": "just"}, {"count": 182, "word": "says"}, {"count": 156, "word": "say"}, {"count": 150, "word": "eyes"}, {"count": 143, "word": "know"}, {"count": 138, "word": "aastha"}, {"count": 130, "word": "back"}, {"count": 121, "word": "look"}, {"count": 103, "word": "smile"}, {"count": 101, "word": "love"}, {"count": 99, "word": "khushi"}, {"count": 96, "word": "go"}, {"count": 96, "word": "will"}, {"count": 90, "word": "now"}, {"count": 90, "word": "one"}, {"count": 85, "word": "looks"}, {"count": 84, "word": "thank"}, {"count": 82, "word": "get"}] | word-count list | 23368 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 6734 | ngram types | 46999 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 114, "n": 2, "ngram": "i say"}, {"count": 84, "n": 2, "ngram": "he says"}, {"count": 75, "n": 2, "ngram": "thank you"}, {"count": 58, "n": 2, "ngram": "she says"}, {"count": 56, "n": 2, "ngram": "i know"}, {"count": 50, "n": 2, "ngram": "my eyes"}, {"count": 46, "n": 2, "ngram": "going to"}, {"count": 46, "n": 2, "ngram": "i ask"}, {"count": 46, "n": 2, "ngram": "want to"}, {"count": 45, "n": 2, "ngram": "a little"}] | ngram-count list | 46999 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0665 | ratio | 23368 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 84.2985 | score | 46862 |  |
| `readability.flesch_kincaid_grade` | 3.7716 | grade | 46862 |  |
| `readability.coleman_liau_index` | 4.9491 | grade | 46862 |  |
| `readability.automated_readability_index` | 2.3542 | grade | 46862 |  |
| `readability.smog_index` | 7.4825 | grade | 5128 |  |
| `syntax.clause_marker_rate` | 7.5172 | markers/100 tokens | 46999 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.5745 | markers/100 tokens | 46999 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0207 | ratio | 5735 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1128 | ratio | 5735 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.098 | ratio | 5735 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.049 | ratio | 5735 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.3679 | commas/sentence | 5735 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.5873 | tokens/100 tokens | 46999 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: FLASHBACK

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: FLASHBACK ENDS

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: ˖ . ݁𝜗𝜚. ݁₊

Section ID: `s004`

_Section metrics were disabled or unavailable._

## high-10-168533278-serendipitous

- Document ID: `doc-f4a649b8868c`
- Author: unknown
- Source: `high-10-168533278-serendipitous.txt`
- Sections: 9
- Paragraphs: 2957
- Tokens: 72669

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5371 | sentences | 5371 |  |
| `sentence.length.mean` | 13.5299 | tokens/sentence | 5371 |  |
| `sentence.length.median` | 11 | tokens/sentence | 5371 |  |
| `sentence.length.stdev` | 9.8692 | tokens | 5371 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 6.0, "p75": 19.0, "p90": 26.0} | tokens | 5371 |  |
| `sentence.length.histogram` | {"0-5": 1189, "11-15": 1037, "16-20": 772, "21-25": 500, "26-30": 288, "31-40": 216, "41+": 99, "6-10": 1270} | sentences | 5371 |  |
| `sentence.length.cv` | 0.7294 | ratio | 5371 |  |
| `paragraph.count` | 2957 | paragraphs | 2957 |  |
| `paragraph.sentence_count.mean` | 1.8164 | sentences/paragraph | 2957 |  |
| `paragraph.word_count.mean` | 24.5752 | tokens/paragraph | 2957 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3145 | ratio | 2957 |  |
| `dialogue.character_ratio` | 0.1855 | ratio | 2957 |  |
| `lexical.token_count` | 72669 | tokens | 72669 |  |
| `lexical.type_count` | 5169 | types | 5169 |  |
| `lexical.type_token_ratio` | 0.0711 | ratio | 72669 |  |
| `lexical.mattr` | 0.8021 | ratio | 72669 |  |
| `lexical.mtld` | 83.164 | tokens/factor | 72669 |  |
| `lexical.hapax_ratio` | 0.0306 | ratio | 72669 |  |
| `repetition.repeated_content_word_types` | 2783 | types | 35464 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 1058, "word": "radha"}, {"count": 630, "word": "krishn"}, {"count": 519, "word": "just"}, {"count": 362, "word": "eyes"}, {"count": 266, "word": "said"}, {"count": 241, "word": "like"}, {"count": 221, "word": "back"}, {"count": 214, "word": "face"}, {"count": 213, "word": "hand"}, {"count": 198, "word": "know"}, {"count": 185, "word": "radha's"}, {"count": 178, "word": "time"}, {"count": 175, "word": "head"}, {"count": 173, "word": "asked"}, {"count": 163, "word": "abhi"}, {"count": 161, "word": "even"}, {"count": 157, "word": "smile"}, {"count": 153, "word": "one"}, {"count": 142, "word": "front"}, {"count": 140, "word": "voice"}] | word-count list | 35464 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 12064 | ngram types | 72669 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 162, "n": 2, "ngram": "her eyes"}, {"count": 125, "n": 2, "ngram": "front of"}, {"count": 123, "n": 2, "ngram": "in front"}, {"count": 118, "n": 3, "ngram": "in front of"}, {"count": 102, "n": 2, "ngram": "her head"}, {"count": 94, "n": 2, "ngram": "his eyes"}, {"count": 90, "n": 2, "ngram": "wanted to"}, {"count": 89, "n": 2, "ngram": "and radha"}, {"count": 83, "n": 2, "ngram": "mr rathore"}, {"count": 81, "n": 2, "ngram": "her face"}] | ngram-count list | 72669 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0901 | ratio | 35464 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 75.7306 | score | 72636 |  |
| `readability.flesch_kincaid_grade` | 6.1854 | grade | 72636 |  |
| `readability.coleman_liau_index` | 7.42 | grade | 72636 |  |
| `readability.automated_readability_index` | 5.88 | grade | 72636 |  |
| `readability.smog_index` | 9.0073 | grade | 5172 |  |
| `syntax.clause_marker_rate` | 8.3158 | markers/100 tokens | 72669 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.5159 | markers/100 tokens | 72669 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0384 | ratio | 5371 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0907 | ratio | 5371 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1028 | ratio | 5371 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0218 | ratio | 5371 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7572 | commas/sentence | 5371 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 2.0628 | tokens/100 tokens | 72669 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: SERENDIPITOUS

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: S H W E T A

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: K R I S H N

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: D A N C E

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: D O N K E Y

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: M A H I

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: A S H O K

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: R A D H E

Section ID: `s009`

_Section metrics were disabled or unavailable._

## low-01-57210583-the-naive-secretary-and-the-harsh-boss

- Document ID: `doc-1c935f8f89e7`
- Author: unknown
- Source: `low-01-57210583-the-naive-secretary-and-the-harsh-boss.txt`
- Sections: 103
- Paragraphs: 4180
- Tokens: 72511

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 8698 | sentences | 8698 |  |
| `sentence.length.mean` | 8.3365 | tokens/sentence | 8698 |  |
| `sentence.length.median` | 7 | tokens/sentence | 8698 |  |
| `sentence.length.stdev` | 5.9796 | tokens | 8698 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 11.0, "p90": 16.0} | tokens | 8698 |  |
| `sentence.length.histogram` | {"0-5": 3304, "11-15": 1473, "16-20": 662, "21-25": 245, "26-30": 88, "31-40": 43, "41+": 5, "6-10": 2878} | sentences | 8698 |  |
| `sentence.length.cv` | 0.7173 | ratio | 8698 |  |
| `paragraph.count` | 4180 | paragraphs | 4180 |  |
| `paragraph.sentence_count.mean` | 2.0809 | sentences/paragraph | 4180 |  |
| `paragraph.word_count.mean` | 17.3471 | tokens/paragraph | 4180 |  |
| `paragraph.dialogue_tagged_ratio` | 0.59 | ratio | 4180 |  |
| `dialogue.character_ratio` | 0.4267 | ratio | 4180 |  |
| `lexical.token_count` | 72511 | tokens | 72511 |  |
| `lexical.type_count` | 3763 | types | 3763 |  |
| `lexical.type_token_ratio` | 0.0519 | ratio | 72511 |  |
| `lexical.mattr` | 0.8058 | ratio | 72511 |  |
| `lexical.mtld` | 86.0755 | tokens/factor | 72511 |  |
| `lexical.hapax_ratio` | 0.0202 | ratio | 72511 |  |
| `repetition.repeated_content_word_types` | 2142 | types | 35048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 898, "word": "said"}, {"count": 537, "word": "vince"}, {"count": 420, "word": "back"}, {"count": 406, "word": "chelsea"}, {"count": 355, "word": "went"}, {"count": 331, "word": "havens"}, {"count": 318, "word": "mr"}, {"count": 258, "word": "got"}, {"count": 241, "word": "go"}, {"count": 236, "word": "okay"}, {"count": 222, "word": "looked"}, {"count": 222, "word": "walked"}, {"count": 220, "word": "asked"}, {"count": 218, "word": "going"}, {"count": 218, "word": "just"}, {"count": 213, "word": "like"}, {"count": 208, "word": "know"}, {"count": 203, "word": "us"}, {"count": 196, "word": "look"}, {"count": 193, "word": "hey"}] | word-count list | 35048 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 12513 | ngram types | 72511 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 323, "n": 2, "ngram": "i said"}, {"count": 292, "n": 2, "ngram": "mr havens"}, {"count": 161, "n": 2, "ngram": "going to"}, {"count": 122, "n": 2, "ngram": "back to"}, {"count": 116, "n": 2, "ngram": "to go"}, {"count": 114, "n": 2, "ngram": "i went"}, {"count": 113, "n": 2, "ngram": "said to"}, {"count": 97, "n": 2, "ngram": "the door"}, {"count": 95, "n": 2, "ngram": "vince said"}, {"count": 93, "n": 2, "ngram": "he said"}] | ngram-count list | 72511 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1136 | ratio | 35048 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.5565 | score | 72468 |  |
| `readability.flesch_kincaid_grade` | 3.456 | grade | 72468 |  |
| `readability.coleman_liau_index` | 4.2029 | grade | 72468 |  |
| `readability.automated_readability_index` | 1.6451 | grade | 72468 |  |
| `readability.smog_index` | 7.3068 | grade | 8452 |  |
| `syntax.clause_marker_rate` | 7.7037 | markers/100 tokens | 72511 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.2961 | markers/100 tokens | 72511 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0164 | ratio | 8698 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0494 | ratio | 8698 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1037 | ratio | 8698 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0347 | ratio | 8698 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7118 | commas/sentence | 8698 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1709 | tokens/100 tokens | 72511 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s011`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s012`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s013`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s014`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s015`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s016`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s017`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s018`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s019`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s020`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s021`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s022`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s023`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s024`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s025`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s026`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s027`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s028`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s029`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s030`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s031`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s032`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s033`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s034`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s035`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s036`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s037`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s038`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s039`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s040`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s041`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s042`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s043`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s044`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s045`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s046`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s047`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s048`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s049`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s050`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s051`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s052`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s053`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s054`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s055`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s056`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s057`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s058`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s059`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s060`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s061`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s062`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s063`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s064`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s065`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s066`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s067`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s068`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s069`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s070`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s071`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s072`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s073`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s074`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s075`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s076`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s077`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s078`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s079`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s080`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s081`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s082`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s083`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s084`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s085`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s086`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s087`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s088`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s089`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s090`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s091`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s092`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s093`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s094`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s095`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s096`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s097`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s098`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s099`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s100`

_Section metrics were disabled or unavailable._

### Section: READ

Section ID: `s101`

_Section metrics were disabled or unavailable._

### Section: VOTE

Section ID: `s102`

_Section metrics were disabled or unavailable._

### Section: COMMENT

Section ID: `s103`

_Section metrics were disabled or unavailable._

## low-02-95814825-wild-love-teacher-student

- Document ID: `doc-92229b36dce2`
- Author: unknown
- Source: `low-02-95814825-wild-love-teacher-student.txt`
- Sections: 1
- Paragraphs: 3588
- Tokens: 71797

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7982 | sentences | 7982 |  |
| `sentence.length.mean` | 8.9949 | tokens/sentence | 7982 |  |
| `sentence.length.median` | 8 | tokens/sentence | 7982 |  |
| `sentence.length.stdev` | 6.6962 | tokens | 7982 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 12.0, "p90": 18.0} | tokens | 7982 |  |
| `sentence.length.histogram` | {"0-5": 2894, "11-15": 1473, "16-20": 681, "21-25": 295, "26-30": 137, "31-40": 67, "41+": 12, "6-10": 2423} | sentences | 7982 |  |
| `sentence.length.cv` | 0.7445 | ratio | 7982 |  |
| `paragraph.count` | 3588 | paragraphs | 3588 |  |
| `paragraph.sentence_count.mean` | 2.2246 | sentences/paragraph | 3588 |  |
| `paragraph.word_count.mean` | 20.0103 | tokens/paragraph | 3588 |  |
| `paragraph.dialogue_tagged_ratio` | 0.8172 | ratio | 3588 |  |
| `dialogue.character_ratio` | 0.3715 | ratio | 3588 |  |
| `lexical.token_count` | 71797 | tokens | 71797 |  |
| `lexical.type_count` | 3667 | types | 3667 |  |
| `lexical.type_token_ratio` | 0.0511 | ratio | 71797 |  |
| `lexical.mattr` | 0.8019 | ratio | 71797 |  |
| `lexical.mtld` | 82.5467 | tokens/factor | 71797 |  |
| `lexical.hapax_ratio` | 0.0202 | ratio | 71797 |  |
| `repetition.repeated_content_word_types` | 2059 | types | 33661 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 576, "word": "flynn"}, {"count": 449, "word": "said"}, {"count": 355, "word": "asked"}, {"count": 334, "word": "back"}, {"count": 313, "word": "jake"}, {"count": 289, "word": "like"}, {"count": 278, "word": "room"}, {"count": 273, "word": "savannah"}, {"count": 266, "word": "go"}, {"count": 258, "word": "get"}, {"count": 256, "word": "just"}, {"count": 237, "word": "one"}, {"count": 227, "word": "got"}, {"count": 227, "word": "us"}, {"count": 216, "word": "carter"}, {"count": 215, "word": "going"}, {"count": 214, "word": "see"}, {"count": 213, "word": "know"}, {"count": 211, "word": "told"}, {"count": 210, "word": "paul"}] | word-count list | 33661 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 11651 | ngram types | 71797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 133, "n": 2, "ngram": "going to"}, {"count": 133, "n": 2, "ngram": "the room"}, {"count": 128, "n": 2, "ngram": "flynn and"}, {"count": 118, "n": 2, "ngram": "i asked"}, {"count": 118, "n": 2, "ngram": "mr wolff"}, {"count": 113, "n": 2, "ngram": "the door"}, {"count": 99, "n": 2, "ngram": "to get"}, {"count": 96, "n": 2, "ngram": "i said"}, {"count": 95, "n": 3, "ngram": "flynn and i"}, {"count": 95, "n": 2, "ngram": "i told"}] | ngram-count list | 71797 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1085 | ratio | 33661 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 89.1785 | score | 71790 |  |
| `readability.flesch_kincaid_grade` | 3.3791 | grade | 71790 |  |
| `readability.coleman_liau_index` | 4.1639 | grade | 71790 |  |
| `readability.automated_readability_index` | 2.013 | grade | 71790 |  |
| `readability.smog_index` | 6.8855 | grade | 6971 |  |
| `syntax.clause_marker_rate` | 7.6062 | markers/100 tokens | 71797 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0503 | markers/100 tokens | 71797 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.021 | ratio | 7982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0836 | ratio | 7982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1148 | ratio | 7982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0297 | ratio | 7982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.2091 | commas/sentence | 7982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6588 | tokens/100 tokens | 71797 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

## low-03-418103911-his-unwanted-wife

- Document ID: `doc-430ce52261b0`
- Author: unknown
- Source: `low-03-418103911-his-unwanted-wife.txt`
- Sections: 181
- Paragraphs: 14249
- Tokens: 84340

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 15374 | sentences | 15374 |  |
| `sentence.length.mean` | 5.4859 | tokens/sentence | 15374 |  |
| `sentence.length.median` | 4 | tokens/sentence | 15374 |  |
| `sentence.length.stdev` | 4.1922 | tokens | 15374 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 7.0, "p90": 11.0} | tokens | 15374 |  |
| `sentence.length.histogram` | {"0-5": 9746, "11-15": 1188, "16-20": 375, "21-25": 115, "26-30": 23, "31-40": 13, "41+": 1, "6-10": 3913} | sentences | 15374 |  |
| `sentence.length.cv` | 0.7642 | ratio | 15374 |  |
| `paragraph.count` | 14249 | paragraphs | 14249 |  |
| `paragraph.sentence_count.mean` | 1.079 | sentences/paragraph | 14249 |  |
| `paragraph.word_count.mean` | 5.919 | tokens/paragraph | 14249 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3899 | ratio | 14249 |  |
| `dialogue.character_ratio` | 0.3423 | ratio | 14249 |  |
| `lexical.token_count` | 84340 | tokens | 84340 |  |
| `lexical.type_count` | 3879 | types | 3879 |  |
| `lexical.type_token_ratio` | 0.046 | ratio | 84340 |  |
| `lexical.mattr` | 0.8289 | ratio | 84340 |  |
| `lexical.mtld` | 108.7049 | tokens/factor | 84340 |  |
| `lexical.hapax_ratio` | 0.0151 | ratio | 84340 |  |
| `repetition.repeated_content_word_types` | 2442 | types | 42334 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 1054, "word": "damon"}, {"count": 343, "word": "look"}, {"count": 316, "word": "something"}, {"count": 292, "word": "hand"}, {"count": 288, "word": "eyes"}, {"count": 285, "word": "nils"}, {"count": 278, "word": "looks"}, {"count": 268, "word": "like"}, {"count": 254, "word": "know"}, {"count": 253, "word": "looked"}, {"count": 239, "word": "toward"}, {"count": 235, "word": "one"}, {"count": 232, "word": "mia"}, {"count": 230, "word": "smile"}, {"count": 225, "word": "black"}, {"count": 216, "word": "want"}, {"count": 210, "word": "back"}, {"count": 200, "word": "expression"}, {"count": 197, "word": "phone"}, {"count": 189, "word": "us"}] | word-count list | 42334 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 13568 | ngram types | 84340 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 170, "n": 2, "ngram": "i look"}, {"count": 154, "n": 2, "ngram": "he looks"}, {"count": 134, "n": 2, "ngram": "look at"}, {"count": 131, "n": 2, "ngram": "his expression"}, {"count": 126, "n": 2, "ngram": "looks at"}, {"count": 124, "n": 2, "ngram": "his eyes"}, {"count": 118, "n": 2, "ngram": "my eyes"}, {"count": 112, "n": 2, "ngram": "a moment"}, {"count": 111, "n": 2, "ngram": "looked at"}, {"count": 111, "n": 2, "ngram": "my hand"}] | ngram-count list | 84340 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0608 | ratio | 42334 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.741 | score | 84327 |  |
| `readability.flesch_kincaid_grade` | 3.2392 | grade | 84327 |  |
| `readability.coleman_liau_index` | 4.0198 | grade | 84327 |  |
| `readability.automated_readability_index` | 1.4907 | grade | 84327 |  |
| `readability.smog_index` | 7.0096 | grade | 15169 |  |
| `syntax.clause_marker_rate` | 5.6142 | markers/100 tokens | 84340 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 2.7567 | markers/100 tokens | 84340 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0133 | ratio | 15374 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0433 | ratio | 15374 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1038 | ratio | 15374 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0093 | ratio | 15374 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.1863 | commas/sentence | 15374 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.7536 | tokens/100 tokens | 84340 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: HIS UNWANTED WIFE

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: 𓆩♡𓆪 A LITTLE INTRODUCTION BEFORE YOU BEGIN

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: BEFORE YOU START... 💌

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER ONE

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: CHAPTER TWO · THE FIRST WARNING

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER TWO

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THREE - THE PRICE OF HER YES

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: 3:07 A.M. - THE BLACK ESTATE

Section ID: `s011`

_Section metrics were disabled or unavailable._

### Section: 4:12 A.M. - THE ANDERSON FAMILY CALL

Section ID: `s012`

_Section metrics were disabled or unavailable._

### Section: 5:31 A.M. - THE MAN WHO NEVER SLEPT

Section ID: `s013`

_Section metrics were disabled or unavailable._

### Section: ### 6:02 A.M. - THE FIRST RULE

Section ID: `s014`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THREE

Section ID: `s015`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s016`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FOUR - THE WIFE HE NEVER WANTED

Section ID: `s017`

_Section metrics were disabled or unavailable._

### Section: 8:15 A.M. - THE BLACK ESTATE

Section ID: `s018`

_Section metrics were disabled or unavailable._

### Section: 8:47 A.M. - BREAKFAST WITH MY BROTHER

Section ID: `s019`

_Section metrics were disabled or unavailable._

### Section: 9:12 A.M. - THE WEDDING DRESS

Section ID: `s020`

_Section metrics were disabled or unavailable._

### Section: 10:03 A.M. - AN UNEXPECTED VISITOR

Section ID: `s021`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FOUR

Section ID: `s022`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s023`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FIVE - DON'T LIE TO ME, PRINCESS

Section ID: `s024`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FIVE

Section ID: `s025`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s026`

_Section metrics were disabled or unavailable._

### Section: Chapter Six - THE GUEST HE DIDN'T EXPECT

Section ID: `s027`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s028`

_Section metrics were disabled or unavailable._

### Section: Chapter Seven - THE DAY I BECAME HIS

Section ID: `s029`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s030`

_Section metrics were disabled or unavailable._

### Section: Chapter Eight - MY HUSBAND'S FIRST REQUEST

Section ID: `s031`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s032`

_Section metrics were disabled or unavailable._

### Section: Chapter Nine - THE WAY HE TOUCHES ME

Section ID: `s033`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s034`

_Section metrics were disabled or unavailable._

### Section: Chapter Ten - THE WORLD BEHIND HIS NAME

Section ID: `s035`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE 🖤

Section ID: `s036`

_Section metrics were disabled or unavailable._

### Section: Chapter Eleven - THE JEALOUSY HE DENIES

Section ID: `s037`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s038`

_Section metrics were disabled or unavailable._

### Section: Chapter Twelve - DON'T DECIDE FOR ME

Section ID: `s039`

_Section metrics were disabled or unavailable._

### Section: CHAPTER 14

Section ID: `s040`

_Section metrics were disabled or unavailable._

### Section: THE THINGS HE DOESN'T SAY

Section ID: `s041`

_Section metrics were disabled or unavailable._

### Section: MIA ANDERSON

Section ID: `s042`

_Section metrics were disabled or unavailable._

### Section: CHAPTER 15

Section ID: `s043`

_Section metrics were disabled or unavailable._

### Section: THE PLACE BESIDE HIM

Section ID: `s044`

_Section metrics were disabled or unavailable._

### Section: MIA ANDERSON

Section ID: `s045`

_Section metrics were disabled or unavailable._

### Section: CHAPTER 16

Section ID: `s046`

_Section metrics were disabled or unavailable._

### Section: A DANGEROUS INVITATION

Section ID: `s047`

_Section metrics were disabled or unavailable._

### Section: MIA ANDERSON

Section ID: `s048`

_Section metrics were disabled or unavailable._

### Section: CHAPTER 17

Section ID: `s049`

_Section metrics were disabled or unavailable._

### Section: THE GIRL AT THE GATES

Section ID: `s050`

_Section metrics were disabled or unavailable._

### Section: MIA ANDERSON

Section ID: `s051`

_Section metrics were disabled or unavailable._

### Section: CHAPTER 18

Section ID: `s052`

_Section metrics were disabled or unavailable._

### Section: THE DEVIL'S FAVOURITE DISTRACTION

Section ID: `s053`

_Section metrics were disabled or unavailable._

### Section: MIA ANDERSON

Section ID: `s054`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s055`

_Section metrics were disabled or unavailable._

### Section: Chapter 19 - THE MISTAKE HE WON'T FORGIVE

Section ID: `s056`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s057`

_Section metrics were disabled or unavailable._

### Section: Chapter 20 - TOUCH HER AND YOU DIE

Section ID: `s058`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s059`

_Section metrics were disabled or unavailable._

### Section: Chapter 21 - THE MAN IN THE HOUSE

Section ID: `s060`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s061`

_Section metrics were disabled or unavailable._

### Section: Chapter 22 - THE HOUSE IS NO LONGER SAFE

Section ID: `s062`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s063`

_Section metrics were disabled or unavailable._

### Section: Chapter 23 - YOU'RE NOT GOING ANYWHERE

Section ID: `s064`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s065`

_Section metrics were disabled or unavailable._

### Section: Chapter 24 - THE ONE MAN HE TRUSTED

Section ID: `s066`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s067`

_Section metrics were disabled or unavailable._

### Section: Chapter 25 - HIS FAVORITE WEAKNESS

Section ID: `s068`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s069`

_Section metrics were disabled or unavailable._

### Section: Chapter 26 - THE LAST INVITATION

Section ID: `s070`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s071`

_Section metrics were disabled or unavailable._

### Section: Chapter 27 - THE SIGNATURE THAT DESTROYED EVERYTHING

Section ID: `s072`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s073`

_Section metrics were disabled or unavailable._

### Section: Chapter 28 - A HUSBAND'S DAY OFF

Section ID: `s074`

_Section metrics were disabled or unavailable._

### Section: BLACKTHORN INTERNATIONAL ACADEMY - STUDENT ANNOUNCEMENT

Section ID: `s075`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s076`

_Section metrics were disabled or unavailable._

### Section: Chapter 29 - YOU HAVE MY ATTENTION

Section ID: `s077`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s078`

_Section metrics were disabled or unavailable._

### Section: Chapter 30 - THE LAST NORMAL DAY

Section ID: `s079`

_Section metrics were disabled or unavailable._

### Section: ◇DAMON ◇

Section ID: `s080`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY

Section ID: `s081`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s082`

_Section metrics were disabled or unavailable._

### Section: Chapter 31 - THE MAN WHO LOST EVERYTHING

Section ID: `s083`

_Section metrics were disabled or unavailable._

### Section: DAMON

Section ID: `s084`

_Section metrics were disabled or unavailable._

### Section: DAY THREE

Section ID: `s085`

_Section metrics were disabled or unavailable._

### Section: DAY SEVEN

Section ID: `s086`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s087`

_Section metrics were disabled or unavailable._

### Section: Chapter 32 - THE GIRL HE COULDN'T FIND

Section ID: `s088`

_Section metrics were disabled or unavailable._

### Section: DAMON

Section ID: `s089`

_Section metrics were disabled or unavailable._

### Section: MIA

Section ID: `s090`

_Section metrics were disabled or unavailable._

### Section: DAMON

Section ID: `s091`

_Section metrics were disabled or unavailable._

### Section: MIA

Section ID: `s092`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-TWO

Section ID: `s093`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s094`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-THREE - THE STRANGER WHO KNEW MY NAME

Section ID: `s095`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s096`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-THREE

Section ID: `s097`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s098`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-FOUR - THE ROOM THAT WAS MINE

Section ID: `s099`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s100`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-FOUR

Section ID: `s101`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s102`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-FIVE - WHAT HE NEVER TOLD ME

Section ID: `s103`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s104`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-FIVE

Section ID: `s105`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s106`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-SIX - TOO CLOSE FOR COMFORT

Section ID: `s107`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s108`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-SIX

Section ID: `s109`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s110`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-SEVEN - THE WAY YOU USED TO LOOK AT ME

Section ID: `s111`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s112`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-SEVEN

Section ID: `s113`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s114`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-EIGHT - THE PLACE I NEVER FORGOT

Section ID: `s115`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s116`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-EIGHT

Section ID: `s117`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s118`

_Section metrics were disabled or unavailable._

### Section: CHAPTER THIRTY-NINE - I REMEMBER YOU

Section ID: `s119`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s120`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER THIRTY-NINE

Section ID: `s121`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s122`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY

Section ID: `s123`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s124`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-ONE

Section ID: `s125`

_Section metrics were disabled or unavailable._

### Section: A HUSBAND WITH ATTITUDE

Section ID: `s126`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s127`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-ONE

Section ID: `s128`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-TWO

Section ID: `s129`

_Section metrics were disabled or unavailable._

### Section: MAKE ME JEALOUS AGAIN

Section ID: `s130`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s131`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-TWO

Section ID: `s132`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s133`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-THREE

Section ID: `s134`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-FOUR

Section ID: `s135`

_Section metrics were disabled or unavailable._

### Section: FOUR DAYS IN PARADISE

Section ID: `s136`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s137`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-FOUR

Section ID: `s138`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-FIVE

Section ID: `s139`

_Section metrics were disabled or unavailable._

### Section: THE QUESTION I NEVER EXPECTED

Section ID: `s140`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s141`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-FIVE

Section ID: `s142`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-SIX

Section ID: `s143`

_Section metrics were disabled or unavailable._

### Section: THE WEDDING OF MY DREAMS

Section ID: `s144`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s145`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-SIX

Section ID: `s146`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-SEVEN

Section ID: `s147`

_Section metrics were disabled or unavailable._

### Section: THE DRESS

Section ID: `s148`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s149`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-SEVEN

Section ID: `s150`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FORTY-EIGHT

Section ID: `s151`

_Section metrics were disabled or unavailable._

### Section: THE WEDDING WE CHOSE

Section ID: `s152`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s153`

_Section metrics were disabled or unavailable._

### Section: DAMON'S POV

Section ID: `s154`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s155`

_Section metrics were disabled or unavailable._

### Section: DAMON'S POV

Section ID: `s156`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s157`

_Section metrics were disabled or unavailable._

### Section: THE FIRST DANCE

Section ID: `s158`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-EIGHT

Section ID: `s159`

_Section metrics were disabled or unavailable._

### Section: C.HAPTER FORTY-NINE

Section ID: `s160`

_Section metrics were disabled or unavailable._

### Section: JUST THE TWO OF US

Section ID: `s161`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s162`

_Section metrics were disabled or unavailable._

### Section: DAMON'S POV

Section ID: `s163`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s164`

_Section metrics were disabled or unavailable._

### Section: LATER THAT EVENING

Section ID: `s165`

_Section metrics were disabled or unavailable._

### Section: DAMON'S POV

Section ID: `s166`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s167`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FORTY-NINE

Section ID: `s168`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s169`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FIFTY

Section ID: `s170`

_Section metrics were disabled or unavailable._

### Section: THE LITTLE SECRET

Section ID: `s171`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s172`

_Section metrics were disabled or unavailable._

### Section: END OF CHAPTER FIFTY

Section ID: `s173`

_Section metrics were disabled or unavailable._

### Section: HIS UNWANTED WIFE

Section ID: `s174`

_Section metrics were disabled or unavailable._

### Section: CHAPTER FIFTY-ONE

Section ID: `s175`

_Section metrics were disabled or unavailable._

### Section: THE BEGINNING OF FOREVER

Section ID: `s176`

_Section metrics were disabled or unavailable._

### Section: MIA'S POV

Section ID: `s177`

_Section metrics were disabled or unavailable._

### Section: THREE MONTHS LATER

Section ID: `s178`

_Section metrics were disabled or unavailable._

### Section: SIX MONTHS LATER

Section ID: `s179`

_Section metrics were disabled or unavailable._

### Section: ONE YEAR LATER

Section ID: `s180`

_Section metrics were disabled or unavailable._

### Section: THE END.🖤

Section ID: `s181`

_Section metrics were disabled or unavailable._

## low-04-410020119-just-a-trace-of-limerence-completed

- Document ID: `doc-5cec97695964`
- Author: unknown
- Source: `low-04-410020119-just-a-trace-of-limerence-completed.txt`
- Sections: 5
- Paragraphs: 2612
- Tokens: 72266

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5631 | sentences | 5631 |  |
| `sentence.length.mean` | 12.8336 | tokens/sentence | 5631 |  |
| `sentence.length.median` | 12 | tokens/sentence | 5631 |  |
| `sentence.length.stdev` | 7.7141 | tokens | 5631 |  |
| `sentence.length.percentiles` | {"p10": 4.0, "p25": 7.0, "p75": 17.0, "p90": 23.0} | tokens | 5631 |  |
| `sentence.length.histogram` | {"0-5": 944, "11-15": 1359, "16-20": 953, "21-25": 482, "26-30": 213, "31-40": 123, "41+": 25, "6-10": 1532} | sentences | 5631 |  |
| `sentence.length.cv` | 0.6011 | ratio | 5631 |  |
| `paragraph.count` | 2612 | paragraphs | 2612 |  |
| `paragraph.sentence_count.mean` | 2.1558 | sentences/paragraph | 2612 |  |
| `paragraph.word_count.mean` | 27.6669 | tokens/paragraph | 2612 |  |
| `paragraph.dialogue_tagged_ratio` | 0.245 | ratio | 2612 |  |
| `dialogue.character_ratio` | 0.107 | ratio | 2612 |  |
| `lexical.token_count` | 72266 | tokens | 72266 |  |
| `lexical.type_count` | 7272 | types | 7272 |  |
| `lexical.type_token_ratio` | 0.1006 | ratio | 72266 |  |
| `lexical.mattr` | 0.8333 | ratio | 72266 |  |
| `lexical.mtld` | 109.7056 | tokens/factor | 72266 |  |
| `lexical.hapax_ratio` | 0.0513 | ratio | 72266 |  |
| `repetition.repeated_content_word_types` | 3413 | types | 56443 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 2447, "word": "ko"}, {"count": 2263, "word": "sa"}, {"count": 2121, "word": "na"}, {"count": 2118, "word": "ang"}, {"count": 1371, "word": "ako"}, {"count": 1084, "word": "ng"}, {"count": 990, "word": "niya"}, {"count": 927, "word": "lang"}, {"count": 726, "word": "hindi"}, {"count": 685, "word": "nang"}, {"count": 657, "word": "siya"}, {"count": 604, "word": "pa"}, {"count": 580, "word": "naman"}, {"count": 497, "word": "kung"}, {"count": 446, "word": "kaya"}, {"count": 429, "word": "akong"}, {"count": 405, "word": "kong"}, {"count": 395, "word": "pero"}, {"count": 344, "word": "para"}, {"count": 330, "word": "mga"}] | word-count list | 56443 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 12162 | ngram types | 72266 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 379, "n": 2, "ngram": "na lang"}, {"count": 317, "n": 2, "ngram": "sa akin"}, {"count": 264, "n": 2, "ngram": "hindi ko"}, {"count": 260, "n": 2, "ngram": "sa kaniya"}, {"count": 240, "n": 2, "ngram": "ako sa"}, {"count": 233, "n": 2, "ngram": "ko na"}, {"count": 224, "n": 2, "ngram": "ko ang"}, {"count": 180, "n": 2, "ngram": "lang ako"}, {"count": 128, "n": 2, "ngram": "ko sa"}, {"count": 128, "n": 2, "ngram": "siya sa"}] | ngram-count list | 72266 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1981 | ratio | 56443 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 55.7572 | score | 72236 |  |
| `readability.flesch_kincaid_grade` | 8.6863 | grade | 72236 |  |
| `readability.coleman_liau_index` | 7.8696 | grade | 72236 |  |
| `readability.automated_readability_index` | 5.8167 | grade | 72236 |  |
| `readability.smog_index` | 11.366 | grade | 5601 |  |
| `syntax.clause_marker_rate` | 3.8856 | markers/100 tokens | 72266 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 1.9677 | markers/100 tokens | 72266 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0167 | ratio | 5631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.2016 | ratio | 5631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.2055 | ratio | 5631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0096 | ratio | 5631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.5658 | commas/sentence | 5631 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 0.6116 | tokens/100 tokens | 72266 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: ෆෆෆ

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: FLS 2026-2027

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: OFFICIAL STATEMENT

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: ෆෆෆ

Section ID: `s005`

_Section metrics were disabled or unavailable._

## low-05-358647171-the-billionaire-s-regret-regret-series-1

- Document ID: `doc-915ccc2baecd`
- Author: unknown
- Source: `low-05-358647171-the-billionaire-s-regret-regret-series-1.txt`
- Sections: 88
- Paragraphs: 1222
- Tokens: 51997

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 3548 | sentences | 3548 |  |
| `sentence.length.mean` | 14.6553 | tokens/sentence | 3548 |  |
| `sentence.length.median` | 14 | tokens/sentence | 3548 |  |
| `sentence.length.stdev` | 7.4852 | tokens | 3548 |  |
| `sentence.length.percentiles` | {"p10": 5.0, "p25": 9.0, "p75": 19.0, "p90": 24.0} | tokens | 3548 |  |
| `sentence.length.histogram` | {"0-5": 368, "11-15": 992, "16-20": 813, "21-25": 389, "26-30": 184, "31-40": 81, "41+": 20, "6-10": 701} | sentences | 3548 |  |
| `sentence.length.cv` | 0.5107 | ratio | 3548 |  |
| `paragraph.count` | 1222 | paragraphs | 1222 |  |
| `paragraph.sentence_count.mean` | 2.9034 | sentences/paragraph | 1222 |  |
| `paragraph.word_count.mean` | 42.5507 | tokens/paragraph | 1222 |  |
| `paragraph.dialogue_tagged_ratio` | 0.1743 | ratio | 1222 |  |
| `dialogue.character_ratio` | 0.1615 | ratio | 1222 |  |
| `lexical.token_count` | 51997 | tokens | 51997 |  |
| `lexical.type_count` | 4952 | types | 4952 |  |
| `lexical.type_token_ratio` | 0.0952 | ratio | 51997 |  |
| `lexical.mattr` | 0.8329 | ratio | 51997 |  |
| `lexical.mtld` | 109.7285 | tokens/factor | 51997 |  |
| `lexical.hapax_ratio` | 0.04 | ratio | 51997 |  |
| `repetition.repeated_content_word_types` | 2717 | types | 27475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 730, "word": "charles"}, {"count": 651, "word": "kathleen"}, {"count": 448, "word": "lana"}, {"count": 263, "word": "voice"}, {"count": 240, "word": "kathleen's"}, {"count": 236, "word": "eyes"}, {"count": 184, "word": "heart"}, {"count": 181, "word": "david"}, {"count": 142, "word": "face"}, {"count": 134, "word": "lana's"}, {"count": 126, "word": "room"}, {"count": 122, "word": "back"}, {"count": 122, "word": "just"}, {"count": 119, "word": "charles's"}, {"count": 117, "word": "now"}, {"count": 113, "word": "filled"}, {"count": 112, "word": "like"}, {"count": 104, "word": "words"}, {"count": 103, "word": "love"}, {"count": 102, "word": "daughter"}] | word-count list | 27475 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 10038 | ngram types | 51997 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 118, "n": 2, "ngram": "her voice"}, {"count": 95, "n": 2, "ngram": "his voice"}, {"count": 87, "n": 2, "ngram": "filled with"}, {"count": 74, "n": 2, "ngram": "her eyes"}, {"count": 63, "n": 2, "ngram": "sense of"}, {"count": 63, "n": 2, "ngram": "the room"}, {"count": 62, "n": 2, "ngram": "the air"}, {"count": 61, "n": 2, "ngram": "weight of"}, {"count": 59, "n": 3, "ngram": "the weight of"}, {"count": 59, "n": 2, "ngram": "the weight"}] | ngram-count list | 51997 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0533 | ratio | 27475 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 65.7321 | score | 51976 |  |
| `readability.flesch_kincaid_grade` | 7.7593 | grade | 51976 |  |
| `readability.coleman_liau_index` | 9.5669 | grade | 51976 |  |
| `readability.automated_readability_index` | 7.8781 | grade | 51976 |  |
| `readability.smog_index` | 10.272 | grade | 3520 |  |
| `syntax.clause_marker_rate` | 7.5831 | markers/100 tokens | 51997 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3925 | markers/100 tokens | 51997 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0403 | ratio | 3548 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1099 | ratio | 3548 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0747 | ratio | 3548 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0116 | ratio | 3548 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 1.0747 | commas/sentence | 3548 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.4462 | tokens/100 tokens | 51997 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: {THE BEGINNING}

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: THE UNWANTED ENCOUNTER

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: THE REVELATION

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: VISITING KATHLEEN'S BAKERY

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: CHARLES'S PLEA

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: LANA'S NOT YOUR DAUGHTER CHARLES

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: REGRET

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: THEIR FIRST INTERACTION

Section ID: `s009`

_Section metrics were disabled or unavailable._

### Section: (FLASHBACK)

Section ID: `s010`

_Section metrics were disabled or unavailable._

### Section: MEETING LANA

Section ID: `s011`

_Section metrics were disabled or unavailable._

### Section: SPENDING SOME HOURS WITH LANA

Section ID: `s012`

_Section metrics were disabled or unavailable._

### Section: OUR LITTLE SECRET

Section ID: `s013`

_Section metrics were disabled or unavailable._

### Section: KATHLEEN SNAPPED

Section ID: `s014`

_Section metrics were disabled or unavailable._

### Section: SHE'S YOUR DAUGHTER

Section ID: `s015`

_Section metrics were disabled or unavailable._

### Section: THIS DOESN'T CHANGE ANYTHING BETWEEN US

Section ID: `s016`

_Section metrics were disabled or unavailable._

### Section: TIME TO TAKE ACTION

Section ID: `s017`

_Section metrics were disabled or unavailable._

### Section: TIME FOR YOU TO MEET LANA

Section ID: `s018`

_Section metrics were disabled or unavailable._

### Section: I NEED A DRINK

Section ID: `s019`

_Section metrics were disabled or unavailable._

### Section: {VICKY'S REVENGE}

Section ID: `s020`

_Section metrics were disabled or unavailable._

### Section: {VICKY'S DOWNFALL}

Section ID: `s021`

_Section metrics were disabled or unavailable._

### Section: {A TRIP TO DADDY'S OFFICE}

Section ID: `s022`

_Section metrics were disabled or unavailable._

### Section: VICKY'S SINISTER PLAN

Section ID: `s023`

_Section metrics were disabled or unavailable._

### Section: LANA'S KIDNAPPING

Section ID: `s024`

_Section metrics were disabled or unavailable._

### Section: THEY TOOK HER CHARLES

Section ID: `s025`

_Section metrics were disabled or unavailable._

### Section: VICKY'S END

Section ID: `s026`

_Section metrics were disabled or unavailable._

### Section: MOMMY'S HERE

Section ID: `s027`

_Section metrics were disabled or unavailable._

### Section: I NEED YOU TO TAKE RESPONSIBILITY FOR ME

Section ID: `s028`

_Section metrics were disabled or unavailable._

### Section: I BEG OF YOU, DON'T FIRE ME

Section ID: `s029`

_Section metrics were disabled or unavailable._

### Section: HAPPY MOTHER'S DAY MOMMY, I LOVE YOU

Section ID: `s030`

_Section metrics were disabled or unavailable._

### Section: PLEASE, LET ME EXPLAIN

Section ID: `s031`

_Section metrics were disabled or unavailable._

### Section: CALL FROM THE PARENTS

Section ID: `s032`

_Section metrics were disabled or unavailable._

### Section: FOR US, AND FOR LANA

Section ID: `s033`

_Section metrics were disabled or unavailable._

### Section: LOST THE ONLY PERSON WHO COULD MAKE HIM TRULY HAPPY

Section ID: `s034`

_Section metrics were disabled or unavailable._

### Section: I CAN'T SUBJECT HER TO THAT ANYMORE

Section ID: `s035`

_Section metrics were disabled or unavailable._

### Section: HAVE TO MAKE DIFFICULT DECISIONS

Section ID: `s036`

_Section metrics were disabled or unavailable._

### Section: LANA'S SICK

Section ID: `s037`

_Section metrics were disabled or unavailable._

### Section: EVERYTHING WILL BE OKAY, KATHLEEN

Section ID: `s038`

_Section metrics were disabled or unavailable._

### Section: YOU'RE THE ONLY ONE I HAVE IN THIS WORLD

Section ID: `s039`

_Section metrics were disabled or unavailable._

### Section: PLAIN PORRIDGE

Section ID: `s040`

_Section metrics were disabled or unavailable._

### Section: I'LL GO WITH MY MOMMY

Section ID: `s041`

_Section metrics were disabled or unavailable._

### Section: I'LL SPEND A WEEK WITH MOMMY, THEN THE NEXT WEEK WITH DADDY

Section ID: `s042`

_Section metrics were disabled or unavailable._

### Section: SHE DESERVES A STABLE HOME

Section ID: `s043`

_Section metrics were disabled or unavailable._

### Section: YOU KEEP PUSHING ME AWAY

Section ID: `s044`

_Section metrics were disabled or unavailable._

### Section: IT'S FINE. I'M NOT SCARED

Section ID: `s045`

_Section metrics were disabled or unavailable._

### Section: SEIZE THAT HAPPINESS WITH BOTH HANDS

Section ID: `s046`

_Section metrics were disabled or unavailable._

### Section: I'M SO SORRY

Section ID: `s047`

_Section metrics were disabled or unavailable._

### Section: WE'RE FRIENDS AFTER ALL

Section ID: `s048`

_Section metrics were disabled or unavailable._

### Section: WITH EVERY FIBRE OF MY BEING, I LOVE YOU

Section ID: `s049`

_Section metrics were disabled or unavailable._

### Section: PLEASE LOVE ME AGAIN

Section ID: `s050`

_Section metrics were disabled or unavailable._

### Section: I PROPOSE YOU TRAVEL OVERSEAS

Section ID: `s051`

_Section metrics were disabled or unavailable._

### Section: YOU'LL BE STAYING WITH YOUR MOMMY

Section ID: `s052`

_Section metrics were disabled or unavailable._

### Section: PLANE CRASH

Section ID: `s053`

_Section metrics were disabled or unavailable._

### Section: {YOU CAN'T LOSE HOPE KATHLEEN}

Section ID: `s054`

_Section metrics were disabled or unavailable._

### Section: {I DON'T CARE. JUST DO WHATEVER IT TAKES}

Section ID: `s055`

_Section metrics were disabled or unavailable._

### Section: {WE DID EVERYTHING WE COULD}

Section ID: `s056`

_Section metrics were disabled or unavailable._

### Section: {HOW COULD HE BE GONE?}

Section ID: `s057`

_Section metrics were disabled or unavailable._

### Section: {CHARLES, PLEASE WAKE UP}

Section ID: `s058`

_Section metrics were disabled or unavailable._

### Section: {I LOVE YOU, CHARLES}

Section ID: `s059`

_Section metrics were disabled or unavailable._

### Section: {DOCTOR, DOCTOR, DOCTOR, PLEASE HELP!}

Section ID: `s060`

_Section metrics were disabled or unavailable._

### Section: {WHO...WHO ARE YOU?}

Section ID: `s061`

_Section metrics were disabled or unavailable._

### Section: {HOW ARE YOU FEELING TODAY?}

Section ID: `s062`

_Section metrics were disabled or unavailable._

### Section: {I WOULD LOVE TO BE YOUR FRIEND}

Section ID: `s063`

_Section metrics were disabled or unavailable._

### Section: {HAVE I MET LANA BEFORE}

Section ID: `s064`

_Section metrics were disabled or unavailable._

### Section: {SOMETHING STIRRED IN MY HEART}

Section ID: `s065`

_Section metrics were disabled or unavailable._

### Section: {IT'S HARD TO DESCRIBE}

Section ID: `s066`

_Section metrics were disabled or unavailable._

### Section: {SPEND SOME TIME TOGETHER}

Section ID: `s067`

_Section metrics were disabled or unavailable._

### Section: {BACK TO RUNNING THE BAKERY}

Section ID: `s068`

_Section metrics were disabled or unavailable._

### Section: {EXERCISE}

Section ID: `s069`

_Section metrics were disabled or unavailable._

### Section: {I'M FINE, THANK YOU}

Section ID: `s070`

_Section metrics were disabled or unavailable._

### Section: {KATHLEEN, I'M SO GLAD YOU'RE HERE}

Section ID: `s071`

_Section metrics were disabled or unavailable._

### Section: {WHY IS CHARLES ON A WHEELCHAIR?}

Section ID: `s072`

_Section metrics were disabled or unavailable._

### Section: {WHY DID YOU ACT LIKE THAT?}

Section ID: `s073`

_Section metrics were disabled or unavailable._

### Section: {SLAP IN THE FACE}

Section ID: `s074`

_Section metrics were disabled or unavailable._

### Section: {THERAPY EXERCISES}

Section ID: `s075`

_Section metrics were disabled or unavailable._

### Section: {THERE'S SOMETHING I HAVEN'T TOLD YOU}

Section ID: `s076`

_Section metrics were disabled or unavailable._

### Section: {MATTHEW??!}

Section ID: `s077`

_Section metrics were disabled or unavailable._

### Section: {SO, WHAT BRINGS YOU HERE?}

Section ID: `s078`

_Section metrics were disabled or unavailable._

### Section: {ARE YOU AND MR WALKER BACK TOGETHER?}

Section ID: `s079`

_Section metrics were disabled or unavailable._

### Section: {THANK YOU, MATTHEW}

Section ID: `s080`

_Section metrics were disabled or unavailable._

### Section: {MATTHEW DEVIOUS PLAN}

Section ID: `s081`

_Section metrics were disabled or unavailable._

### Section: {THE TENSION BETWEEN CHARLES AND MATTHEW}

Section ID: `s082`

_Section metrics were disabled or unavailable._

### Section: {HIMSELF AND HIS REPUTATION }

Section ID: `s083`

_Section metrics were disabled or unavailable._

### Section: {NAVIGATE TREACHEROUS WATERS}

Section ID: `s084`

_Section metrics were disabled or unavailable._

### Section: {BOSS}

Section ID: `s085`

_Section metrics were disabled or unavailable._

### Section: {END TRULY THE END}

Section ID: `s086`

_Section metrics were disabled or unavailable._

### Section: END OF PART ONE ❤️

Section ID: `s087`

_Section metrics were disabled or unavailable._

### Section: PROLOGUE

Section ID: `s088`

_Section metrics were disabled or unavailable._

## low-06-191352999-living-with-the-bad-boy-complete-version-one

- Document ID: `doc-1ee8f1c163b3`
- Author: unknown
- Source: `low-06-191352999-living-with-the-bad-boy-complete-version-one.txt`
- Sections: 9
- Paragraphs: 2538
- Tokens: 88747

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 7361 | sentences | 7361 |  |
| `sentence.length.mean` | 12.0564 | tokens/sentence | 7361 |  |
| `sentence.length.median` | 9 | tokens/sentence | 7361 |  |
| `sentence.length.stdev` | 10.8442 | tokens | 7361 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 4.0, "p75": 17.0, "p90": 26.0} | tokens | 7361 |  |
| `sentence.length.histogram` | {"0-5": 2358, "11-15": 1143, "16-20": 715, "21-25": 535, "26-30": 308, "31-40": 306, "41+": 171, "6-10": 1825} | sentences | 7361 |  |
| `sentence.length.cv` | 0.8995 | ratio | 7361 |  |
| `paragraph.count` | 2538 | paragraphs | 2538 |  |
| `paragraph.sentence_count.mean` | 2.9003 | sentences/paragraph | 2538 |  |
| `paragraph.word_count.mean` | 34.9673 | tokens/paragraph | 2538 |  |
| `paragraph.dialogue_tagged_ratio` | 0.3589 | ratio | 2538 |  |
| `dialogue.character_ratio` | 0.2351 | ratio | 2538 |  |
| `lexical.token_count` | 88747 | tokens | 88747 |  |
| `lexical.type_count` | 6607 | types | 6607 |  |
| `lexical.type_token_ratio` | 0.0744 | ratio | 88747 |  |
| `lexical.mattr` | 0.8368 | ratio | 88747 |  |
| `lexical.mtld` | 112.5463 | tokens/factor | 88747 |  |
| `lexical.hapax_ratio` | 0.036 | ratio | 88747 |  |
| `repetition.repeated_content_word_types` | 3223 | types | 42630 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 702, "word": "just"}, {"count": 695, "word": "jase"}, {"count": 565, "word": "like"}, {"count": 317, "word": "know"}, {"count": 288, "word": "back"}, {"count": 288, "word": "say"}, {"count": 278, "word": "even"}, {"count": 264, "word": "get"}, {"count": 258, "word": "think"}, {"count": 256, "word": "eyes"}, {"count": 255, "word": "want"}, {"count": 243, "word": "one"}, {"count": 239, "word": "going"}, {"count": 239, "word": "now"}, {"count": 237, "word": "says"}, {"count": 234, "word": "really"}, {"count": 207, "word": "chrissa"}, {"count": 200, "word": "look"}, {"count": 200, "word": "time"}, {"count": 193, "word": "way"}] | word-count list | 42630 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 14022 | ngram types | 88747 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 177, "n": 2, "ngram": "going to"}, {"count": 176, "n": 2, "ngram": "want to"}, {"count": 163, "n": 2, "ngram": "i say"}, {"count": 127, "n": 2, "ngram": "i just"}, {"count": 109, "n": 2, "ngram": "i think"}, {"count": 96, "n": 2, "ngram": "the way"}, {"count": 93, "n": 2, "ngram": "i know"}, {"count": 91, "n": 2, "ngram": "to get"}, {"count": 84, "n": 2, "ngram": "i feel"}, {"count": 82, "n": 2, "ngram": "my eyes"}] | ngram-count list | 88747 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0605 | ratio | 42630 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 82.4222 | score | 88584 |  |
| `readability.flesch_kincaid_grade` | 4.8784 | grade | 88584 |  |
| `readability.coleman_liau_index` | 5.6796 | grade | 88584 |  |
| `readability.automated_readability_index` | 3.9364 | grade | 88584 |  |
| `readability.smog_index` | 8.1896 | grade | 7064 |  |
| `syntax.clause_marker_rate` | 8.5445 | markers/100 tokens | 88747 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.6756 | markers/100 tokens | 88747 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0273 | ratio | 7361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0965 | ratio | 7361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1353 | ratio | 7361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0484 | ratio | 7361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.7898 | commas/sentence | 7361 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.8502 | tokens/100 tokens | 88747 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: A/N:

Section ID: `s002`

_Section metrics were disabled or unavailable._

### Section: MISSED CALL

Section ID: `s003`

_Section metrics were disabled or unavailable._

### Section: MISSED CALL (2)

Section ID: `s004`

_Section metrics were disabled or unavailable._

### Section: A/N:

Section ID: `s005`

_Section metrics were disabled or unavailable._

### Section: -LZ

Section ID: `s006`

_Section metrics were disabled or unavailable._

### Section: LZ🍋

Section ID: `s007`

_Section metrics were disabled or unavailable._

### Section: -LZZZ

Section ID: `s008`

_Section metrics were disabled or unavailable._

### Section: A/N:

Section ID: `s009`

_Section metrics were disabled or unavailable._

## low-07-402640660-my-nemesis-my-roommate

- Document ID: `doc-648951966dba`
- Author: unknown
- Source: `low-07-402640660-my-nemesis-my-roommate.txt`
- Sections: 1
- Paragraphs: 4075
- Tokens: 46786

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 6982 | sentences | 6982 |  |
| `sentence.length.mean` | 6.7009 | tokens/sentence | 6982 |  |
| `sentence.length.median` | 5 | tokens/sentence | 6982 |  |
| `sentence.length.stdev` | 5.2469 | tokens | 6982 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 3.0, "p75": 9.0, "p90": 14.0} | tokens | 6982 |  |
| `sentence.length.histogram` | {"0-5": 3688, "11-15": 818, "16-20": 340, "21-25": 134, "26-30": 30, "31-40": 15, "41+": 0, "6-10": 1957} | sentences | 6982 |  |
| `sentence.length.cv` | 0.783 | ratio | 6982 |  |
| `paragraph.count` | 4075 | paragraphs | 4075 |  |
| `paragraph.sentence_count.mean` | 1.7134 | sentences/paragraph | 4075 |  |
| `paragraph.word_count.mean` | 11.4812 | tokens/paragraph | 4075 |  |
| `paragraph.dialogue_tagged_ratio` | 0.2898 | ratio | 4075 |  |
| `dialogue.character_ratio` | 0.2643 | ratio | 4075 |  |
| `lexical.token_count` | 46786 | tokens | 46786 |  |
| `lexical.type_count` | 4006 | types | 4006 |  |
| `lexical.type_token_ratio` | 0.0856 | ratio | 46786 |  |
| `lexical.mattr` | 0.8438 | ratio | 46786 |  |
| `lexical.mtld` | 126.8496 | tokens/factor | 46786 |  |
| `lexical.hapax_ratio` | 0.0348 | ratio | 46786 |  |
| `repetition.repeated_content_word_types` | 2214 | types | 24366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 415, "word": "said"}, {"count": 405, "word": "like"}, {"count": 313, "word": "just"}, {"count": 209, "word": "damian"}, {"count": 201, "word": "something"}, {"count": 168, "word": "back"}, {"count": 166, "word": "looked"}, {"count": 164, "word": "eyes"}, {"count": 139, "word": "still"}, {"count": 137, "word": "one"}, {"count": 126, "word": "time"}, {"count": 126, "word": "us"}, {"count": 124, "word": "felt"}, {"count": 114, "word": "room"}, {"count": 111, "word": "quiet"}, {"count": 107, "word": "voice"}, {"count": 105, "word": "kind"}, {"count": 105, "word": "know"}, {"count": 103, "word": "way"}, {"count": 102, "word": "look"}] | word-count list | 24366 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 7024 | ngram types | 46786 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 183, "n": 2, "ngram": "he said"}, {"count": 141, "n": 2, "ngram": "i said"}, {"count": 70, "n": 2, "ngram": "the kind"}, {"count": 64, "n": 2, "ngram": "the room"}, {"count": 60, "n": 2, "ngram": "he looked"}, {"count": 58, "n": 2, "ngram": "the air"}, {"count": 57, "n": 2, "ngram": "he smiled"}, {"count": 56, "n": 2, "ngram": "kind of"}, {"count": 52, "n": 2, "ngram": "the way"}, {"count": 46, "n": 2, "ngram": "his eyes"}] | ngram-count list | 46786 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0476 | ratio | 24366 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 80.6262 | score | 46724 |  |
| `readability.flesch_kincaid_grade` | 3.6946 | grade | 46724 |  |
| `readability.coleman_liau_index` | 5.5369 | grade | 46724 |  |
| `readability.automated_readability_index` | 2.5486 | grade | 46724 |  |
| `readability.smog_index` | 7.3976 | grade | 6905 |  |
| `syntax.clause_marker_rate` | 6.4229 | markers/100 tokens | 46786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3151 | markers/100 tokens | 46786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0122 | ratio | 6982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1027 | ratio | 6982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0554 | ratio | 6982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0027 | ratio | 6982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.4417 | commas/sentence | 6982 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.9172 | tokens/100 tokens | 46786 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

## low-08-348009655-the-mafia-s-attorney

- Document ID: `doc-aab3fad45c8f`
- Author: unknown
- Source: `low-08-348009655-the-mafia-s-attorney.txt`
- Sections: 2
- Paragraphs: 1791
- Tokens: 53791

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 5052 | sentences | 5052 |  |
| `sentence.length.mean` | 10.6475 | tokens/sentence | 5052 |  |
| `sentence.length.median` | 10 | tokens/sentence | 5052 |  |
| `sentence.length.stdev` | 6.9513 | tokens | 5052 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 5.0, "p75": 15.0, "p90": 20.0} | tokens | 5052 |  |
| `sentence.length.histogram` | {"0-5": 1298, "11-15": 1158, "16-20": 647, "21-25": 289, "26-30": 99, "31-40": 55, "41+": 7, "6-10": 1499} | sentences | 5052 |  |
| `sentence.length.cv` | 0.6529 | ratio | 5052 |  |
| `paragraph.count` | 1791 | paragraphs | 1791 |  |
| `paragraph.sentence_count.mean` | 2.8208 | sentences/paragraph | 1791 |  |
| `paragraph.word_count.mean` | 30.0341 | tokens/paragraph | 1791 |  |
| `paragraph.dialogue_tagged_ratio` | 0.4221 | ratio | 1791 |  |
| `dialogue.character_ratio` | 0.2423 | ratio | 1791 |  |
| `lexical.token_count` | 53791 | tokens | 53791 |  |
| `lexical.type_count` | 5071 | types | 5071 |  |
| `lexical.type_token_ratio` | 0.0943 | ratio | 53791 |  |
| `lexical.mattr` | 0.8087 | ratio | 53791 |  |
| `lexical.mtld` | 90.0668 | tokens/factor | 53791 |  |
| `lexical.hapax_ratio` | 0.0439 | ratio | 53791 |  |
| `repetition.repeated_content_word_types` | 2540 | types | 25521 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 257, "word": "said"}, {"count": 239, "word": "romeo"}, {"count": 235, "word": "like"}, {"count": 199, "word": "freyja"}, {"count": 180, "word": "asked"}, {"count": 175, "word": "looked"}, {"count": 171, "word": "zane"}, {"count": 160, "word": "know"}, {"count": 156, "word": "just"}, {"count": 155, "word": "eyes"}, {"count": 140, "word": "one"}, {"count": 134, "word": "june"}, {"count": 118, "word": "face"}, {"count": 114, "word": "back"}, {"count": 101, "word": "man"}, {"count": 99, "word": "time"}, {"count": 99, "word": "vincent"}, {"count": 98, "word": "now"}, {"count": 95, "word": "right"}, {"count": 94, "word": "took"}] | word-count list | 25521 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8269 | ngram types | 53791 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 93, "n": 2, "ngram": "i said"}, {"count": 79, "n": 2, "ngram": "i asked"}, {"count": 67, "n": 2, "ngram": "i looked"}, {"count": 62, "n": 2, "ngram": "he said"}, {"count": 57, "n": 2, "ngram": "looked at"}, {"count": 48, "n": 2, "ngram": "my eyes"}, {"count": 48, "n": 2, "ngram": "the room"}, {"count": 47, "n": 2, "ngram": "going to"}, {"count": 43, "n": 2, "ngram": "trying to"}, {"count": 41, "n": 2, "ngram": "my parents"}] | ngram-count list | 53791 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0716 | ratio | 25521 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 81.5134 | score | 53746 |  |
| `readability.flesch_kincaid_grade` | 4.6203 | grade | 53746 |  |
| `readability.coleman_liau_index` | 5.4773 | grade | 53746 |  |
| `readability.automated_readability_index` | 3.2663 | grade | 53746 |  |
| `readability.smog_index` | 8.1205 | grade | 4890 |  |
| `syntax.clause_marker_rate` | 7.544 | markers/100 tokens | 53791 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.0619 | markers/100 tokens | 53791 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.0374 | ratio | 5052 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.1198 | ratio | 5052 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.115 | ratio | 5052 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.018 | ratio | 5052 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.597 | commas/sentence | 5052 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0039 | tokens/100 tokens | 53791 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

### Section: PRESENT

Section ID: `s002`

_Section metrics were disabled or unavailable._

## low-09-313933877-hire-a-maid

- Document ID: `doc-3476bebfb71b`
- Author: unknown
- Source: `low-09-313933877-hire-a-maid.txt`
- Sections: 1
- Paragraphs: 1876
- Tokens: 49791

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 4455 | sentences | 4455 |  |
| `sentence.length.mean` | 11.1764 | tokens/sentence | 4455 |  |
| `sentence.length.median` | 9 | tokens/sentence | 4455 |  |
| `sentence.length.stdev` | 8.5584 | tokens | 4455 |  |
| `sentence.length.percentiles` | {"p10": 3.0, "p25": 5.0, "p75": 15.0, "p90": 21.0} | tokens | 4455 |  |
| `sentence.length.histogram` | {"0-5": 1195, "11-15": 886, "16-20": 517, "21-25": 243, "26-30": 147, "31-40": 84, "41+": 42, "6-10": 1341} | sentences | 4455 |  |
| `sentence.length.cv` | 0.7658 | ratio | 4455 |  |
| `paragraph.count` | 1876 | paragraphs | 1876 |  |
| `paragraph.sentence_count.mean` | 2.3747 | sentences/paragraph | 1876 |  |
| `paragraph.word_count.mean` | 26.541 | tokens/paragraph | 1876 |  |
| `paragraph.dialogue_tagged_ratio` | 0.6226 | ratio | 1876 |  |
| `dialogue.character_ratio` | 0.3313 | ratio | 1876 |  |
| `lexical.token_count` | 49791 | tokens | 49791 |  |
| `lexical.type_count` | 3584 | types | 3584 |  |
| `lexical.type_token_ratio` | 0.072 | ratio | 49791 |  |
| `lexical.mattr` | 0.7673 | ratio | 49791 |  |
| `lexical.mtld` | 64.3846 | tokens/factor | 49791 |  |
| `lexical.hapax_ratio` | 0.0303 | ratio | 49791 |  |
| `repetition.repeated_content_word_types` | 1935 | types | 21777 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 466, "word": "said"}, {"count": 296, "word": "will"}, {"count": 291, "word": "know"}, {"count": 169, "word": "asked"}, {"count": 168, "word": "like"}, {"count": 166, "word": "room"}, {"count": 161, "word": "now"}, {"count": 161, "word": "went"}, {"count": 150, "word": "dave"}, {"count": 149, "word": "angelina"}, {"count": 142, "word": "just"}, {"count": 132, "word": "want"}, {"count": 130, "word": "mr"}, {"count": 130, "word": "told"}, {"count": 128, "word": "go"}, {"count": 126, "word": "house"}, {"count": 117, "word": "back"}, {"count": 115, "word": "please"}, {"count": 109, "word": "see"}, {"count": 104, "word": "love"}] | word-count list | 21777 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 8157 | ngram types | 49791 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 171, "n": 2, "ngram": "he said"}, {"count": 140, "n": 2, "ngram": "i said"}, {"count": 129, "n": 2, "ngram": "i will"}, {"count": 112, "n": 2, "ngram": "i know"}, {"count": 95, "n": 2, "ngram": "i went"}, {"count": 88, "n": 2, "ngram": "i told"}, {"count": 81, "n": 2, "ngram": "mr martins"}, {"count": 74, "n": 2, "ngram": "you know"}, {"count": 71, "n": 2, "ngram": "i asked"}, {"count": 67, "n": 2, "ngram": "said as"}] | ngram-count list | 49791 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.1097 | ratio | 21777 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 85.4141 | score | 49762 |  |
| `readability.flesch_kincaid_grade` | 4.3847 | grade | 49762 |  |
| `readability.coleman_liau_index` | 4.2294 | grade | 49762 |  |
| `readability.automated_readability_index` | 2.6686 | grade | 49762 |  |
| `readability.smog_index` | 7.809 | grade | 4068 |  |
| `syntax.clause_marker_rate` | 7.9613 | markers/100 tokens | 49791 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.4484 | markers/100 tokens | 49791 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.037 | ratio | 4455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0792 | ratio | 4455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.1172 | ratio | 4455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0146 | ratio | 4455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.4442 | commas/sentence | 4455 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.0685 | tokens/100 tokens | 49791 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._

## low-10-190841573-what-i-want

- Document ID: `doc-e473145c130f`
- Author: unknown
- Source: `low-10-190841573-what-i-want.txt`
- Sections: 1
- Paragraphs: 4173
- Tokens: 78353

### Document measurements

| Metric | Value | Unit | n | Warnings |
|---|---:|---|---:|---|
| `sentence.count` | 9422 | sentences | 9422 |  |
| `sentence.length.mean` | 8.316 | tokens/sentence | 9422 |  |
| `sentence.length.median` | 7 | tokens/sentence | 9422 |  |
| `sentence.length.stdev` | 5.1746 | tokens | 9422 |  |
| `sentence.length.percentiles` | {"p10": 2.0, "p25": 5.0, "p75": 11.0, "p90": 15.0} | tokens | 9422 |  |
| `sentence.length.histogram` | {"0-5": 3181, "11-15": 1791, "16-20": 638, "21-25": 170, "26-30": 51, "31-40": 21, "41+": 0, "6-10": 3570} | sentences | 9422 |  |
| `sentence.length.cv` | 0.6222 | ratio | 9422 |  |
| `paragraph.count` | 4173 | paragraphs | 4173 |  |
| `paragraph.sentence_count.mean` | 2.2578 | sentences/paragraph | 4173 |  |
| `paragraph.word_count.mean` | 18.7762 | tokens/paragraph | 4173 |  |
| `paragraph.dialogue_tagged_ratio` | 0.665 | ratio | 4173 |  |
| `dialogue.character_ratio` | 0.4375 | ratio | 4173 |  |
| `lexical.token_count` | 78353 | tokens | 78353 |  |
| `lexical.type_count` | 4723 | types | 4723 |  |
| `lexical.type_token_ratio` | 0.0603 | ratio | 78353 |  |
| `lexical.mattr` | 0.8021 | ratio | 78353 |  |
| `lexical.mtld` | 84.7271 | tokens/factor | 78353 |  |
| `lexical.hapax_ratio` | 0.0258 | ratio | 78353 |  |
| `repetition.repeated_content_word_types` | 2528 | types | 34998 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_content_words` | [{"count": 588, "word": "aubrey"}, {"count": 447, "word": "haden"}, {"count": 341, "word": "vincent"}, {"count": 330, "word": "just"}, {"count": 294, "word": "know"}, {"count": 234, "word": "like"}, {"count": 212, "word": "want"}, {"count": 208, "word": "ivory"}, {"count": 194, "word": "eyes"}, {"count": 191, "word": "now"}, {"count": 188, "word": "love"}, {"count": 181, "word": "back"}, {"count": 179, "word": "get"}, {"count": 175, "word": "time"}, {"count": 175, "word": "will"}, {"count": 161, "word": "go"}, {"count": 160, "word": "said"}, {"count": 156, "word": "smiled"}, {"count": 152, "word": "think"}, {"count": 144, "word": "see"}] | word-count list | 34998 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.repeated_ngram_types` | 13592 | ngram types | 78353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.top_ngrams` | [{"count": 114, "n": 2, "ngram": "i know"}, {"count": 89, "n": 2, "ngram": "want to"}, {"count": 87, "n": 2, "ngram": "i just"}, {"count": 77, "n": 2, "ngram": "i felt"}, {"count": 77, "n": 2, "ngram": "i want"}, {"count": 75, "n": 2, "ngram": "my eyes"}, {"count": 73, "n": 2, "ngram": "i'm sorry"}, {"count": 71, "n": 2, "ngram": "aubrey i"}, {"count": 70, "n": 2, "ngram": "the door"}, {"count": 68, "n": 2, "ngram": "the car"}] | ngram-count list | 78353 | repetition may be rhetorical or thematic; review evidence before editing |
| `repetition.local_content_token_ratio` | 0.0722 | ratio | 34998 | repetition may be rhetorical or thematic; review evidence before editing |
| `readability.flesch_reading_ease` | 86.2716 | score | 78268 |  |
| `readability.flesch_kincaid_grade` | 3.3156 | grade | 78268 |  |
| `readability.coleman_liau_index` | 3.951 | grade | 78268 |  |
| `readability.automated_readability_index` | 1.4153 | grade | 78268 |  |
| `readability.smog_index` | 7.3136 | grade | 9306 |  |
| `syntax.clause_marker_rate` | 8.4477 | markers/100 tokens | 78353 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.subordinate_marker_rate` | 3.3068 | markers/100 tokens | 78353 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.passive_sentence_ratio` | 0.031 | ratio | 9422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.sentence_opener_diversity` | 0.0613 | ratio | 9422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.question_sentence_ratio` | 0.0977 | ratio | 9422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.exclamation_sentence_ratio` | 0.0144 | ratio | 9422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.comma_per_sentence` | 0.2964 | commas/sentence | 9422 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |
| `syntax.adverb_rate` | 1.1397 | tokens/100 tokens | 78353 | heuristic syntax diagnostic, not parser-accurate; treat as a review prompt |

### Section: (untitled section)

Section ID: `s001`

_Section metrics were disabled or unavailable._
