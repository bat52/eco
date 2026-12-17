# Wattpad reception-group comparison (low vs high approval proxy)

## Headline

No robust systematic differences in ECO deterministic metrics were found between 10 low-approval and 10 high-approval length-matched completed Wattpad Romance novels. The two groups were separated by construction on the reception proxy (`voteCount / readCount`), and none of the 36 ECO text metrics survives multiple-testing correction. The only non-proxy nominal result is `syntax.adverb_rate` (paired sign-flip p = 0.0449, Benjamini-Hochberg q = 0.988, Holm p = 1.0); across 44 comparisons (36 ECO features plus 8 platform/length features) this is consistent with chance.

**Important:** Wattpad does not expose reader star ratings via the public API. “Low-rated” and “highly rated” here mean lower vs higher `voteCount / readCount` (votes per read), a platform engagement/approval proxy, not literary quality or a rating. This is reception data only.

## Selection and matching

- Source: Wattpad public API v3 and `apiv2/storytext`; retrieved 2026-12-17. Texts are cached locally under gitignored `data/raw/wattpad/` and are not redistributed.
- Pool: English, completed, non-paywalled, non-mature, primary category **Romance**, length 250,000–500,000 Wattpad characters, at least 5,000 reads, excluding obvious fanfiction/reader-insert, explicit-content markers, and non-Latin-script titles (78 remaining candidates).
- Approval proxy quartiles in the candidate pool: Q1 = 0.0262, Q3 = 0.0514. Low group = ≤ Q1; high group = ≥ Q3.
- Matched into 10 pairs by nearest Wattpad length (no reused story/author, ≤15% length difference). Median relative Wattpad-length difference: 0.005; max: 0.016.
- The pairing matches length, not popularity/reads. Low group median reads = 118,780 vs high = 169,031 (not a matched variable; paired p = 0.76).

### Selected stories

| Pair | Group | Title | Author | Approval (votes/read) | Reads | Wattpad chars | Parts |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | low | The Naive Secretary And The Harsh Boss | electric_forest | 0.0247 | 844,031 | 393,220 | 41 |
| 1 | high | The 'hate' we loved | pixiewrites12 | 0.0543 | 86,159 | 393,665 | 57 |
| 2 | low | Wild Love (Teacher/Student) | BlueEyesXoxo | 0.0253 | 331,258 | 373,661 | 46 |
| 2 | high | HE IS NOT MY FRIEND | CREATIONMAC1 | 0.0619 | 13,755 | 373,053 | 43 |
| 3 | low | His Unwanted Wife | alw_yas338 | 0.0163 | 355,893 | 485,041 | 53 |
| 3 | high | HITCHED ✔️ (COMPLETED) | crazywriter1116 | 0.0539 | 665,891 | 485,881 | 88 |
| 4 | low | Just a Trace of Limerence (Completed) | caeora | 0.0141 | 132,789 | 406,171 | 49 |
| 4 | high | Am I Falling For Him??? | Meenajothi | 0.0523 | 384,006 | 406,961 | 52 |
| 5 | low | The Billionaire's Regret { Regret Series #1} | Stephaaney_x | 0.0187 | 86,820 | 307,353 | 114 |
| 5 | high | Love Me True (Love Me Book 2) | Sarahbeth552002 | 0.0531 | 993,856 | 306,164 | 37 |
| 6 | low | Living With The Bad Boy [COMPLETE][VERSION ONE] | lemonzest13 | 0.0162 | 95,175 | 477,936 | 45 |
| 6 | high | Wicked Little Minx (Brazen Bluestockings #2) | EmilyMorgans | 0.0568 | 195,702 | 474,676 | 38 |
| 7 | low | My Nemesis, My Roommate | seleneseo | 0.0205 | 47,343 | 268,090 | 39 |
| 7 | high | Paro-Meri Chaudharain  | prishawrtts | 0.0549 | 507,253 | 270,190 | 44 |
| 8 | low | The Mafia's Attorney | PinkDDoctrine | 0.0150 | 15,851 | 287,133 | 36 |
| 8 | high | Warm Hands | violadavis | 0.0610 | 48,796 | 283,600 | 24 |
| 9 | low | Hire A Maid | Iknowonlystory | 0.0262 | 104,770 | 251,632 | 40 |
| 9 | high | Hope of it all | hiya_verse13 | 0.0711 | 30,654 | 255,492 | 41 |
| 10 | low | What I Want ✔ | AbiaGeorge | 0.0226 | 1,899,829 | 410,698 | 41 |
| 10 | high | \|SERENDIPITOUS\|✓ | Radhika_Sethi | 0.0816 | 142,360 | 404,064 | 38 |

## Group summaries (median [Q1–Q3])

| Variable | Low approval (n=10) | High approval (n=10) |
|---|---:|---:|
| Votes/read proxy | 0.0196 [0.0162–0.0242] | 0.0559 [0.0540–0.0617] |
| Votes | 2,308 [1,562–7,732] | 11,370 [3,403–25,907] |
| Reads | 118,780 [88,909–349,734] | 169,031 [58,137–476,441] |
| Wattpad chars | 383,440 [292,188–409,566] | 383,359 [289,241–406,237] |
| ECO tokens | 72,032 [52,446–76,892] | 67,849 [53,637–72,796] |

ECO token counts were similar between groups (median difference paired p = 0.146), confirming approximate length matching.

## Metric comparisons

All 44 numeric features in `feature_table.csv` (36 ECO text features plus platform/length metadata) were tested with an exact paired sign-flip permutation test over the 10 pairs (2^10 = 1,024 sign flips, two-sided). Benjamini-Hochberg q and Holm-adjusted p control multiple comparisons across all 44 features. Unpaired Mann-Whitney U and rank-biserial correlation are descriptive effect sizes.

Top comparisons by paired p-value:

| Metric | Low median | High median | Median diff (low−high) | Paired p | BH q | Holms p | Unpaired rank-biserial |
|---|---:|---:|---:|---:|---:|---:|---:|
| `approval_votes_per_read` | 0.0196 | 0.0559 | -0.0379 | 0.0020 | 0.086 | 0.086 | -1.00 |
| `syntax.adverb_rate` | 1.16 | 1.70 | -0.3959 | 0.0449 | 0.988 | 1.000 | -0.52 |
| `syntax.question_sentence_ratio` | 0.1093 | 0.0988 | 0.0202 | 0.1133 | 1.000 | 1.000 | +0.30 |
| `ecoTokens` | 72,032 | 67,849 | 1,888 | 0.1465 | 1.000 | 1.000 | +0.06 |
| `lexical.token_count` | 72,032 | 67,849 | 1,888 | 0.1465 | 1.000 | 1.000 | +0.06 |
| `readability.coleman_liau_index` | 4.85 | 6.45 | -0.7273 | 0.1934 | 1.000 | 1.000 | -0.48 |
| `syntax.passive_sentence_ratio` | 0.0242 | 0.0297 | -0.0056 | 0.2090 | 1.000 | 1.000 | -0.26 |
| `readability.automated_readability_index` | 2.61 | 4.17 | -0.6081 | 0.2207 | 1.000 | 1.000 | -0.40 |
| `syntax.exclamation_sentence_ratio` | 0.0145 | 0.0212 | -0.0094 | 0.2617 | 1.000 | 1.000 | -0.27 |
| `wattpad_voteCount` | 2,308 | 11,370 | -6,161 | 0.3047 | 1.000 | 1.000 | -0.40 |
| `dialogue.character_ratio` | 0.2978 | 0.2442 | 0.0338 | 0.3066 | 1.000 | 1.000 | +0.32 |
| `paragraph.dialogue_tagged_ratio` | 0.4060 | 0.3365 | 0.0336 | 0.4043 | 1.000 | 1.000 | +0.20 |

The fastest-moving text metrics descriptively point toward slightly simpler/lighter prose in the low-approval group (e.g. lower adverb rate, lower Coleman-Liau/Flesch-Kincaid/ARI grades, higher Flesch reading ease), but none of these is statistically robust after correction, and the pattern could reflect genre/subgenre, author style, readership size, or chance.

## Caveats

- Wattpad has no public star rating in this API; votes/reads is an engagement proxy, not reader evaluation quality.
- Selection is a quota sample from a public hotlist, not a random sample; only 10 pairs and one genre (primary Romance).
- Reads and votes are not matched; vote/read ratio can vary with readership scale, fandom, chapter count, and platform dynamics.
- Only chapter body text was analyzed (part titles omitted; embedded author notes remain); text is Wattpad-native and unedited.
- ECO metrics are deterministic text properties with known heuristics and confounds, not validated literary-quality judgements. No model was trained and no composite score was created.

## Files

- `reports/wattpad-reception-study/report.json` — immutable ECO analysis report for all 20 stories.
- `reports/wattpad-reception-comparison/feature_table.csv` — per-story metadata and all ECO document metrics.
- `reports/wattpad-reception-comparison/comparison.json` — complete tests, group summaries, and protocol metadata.
- `reports/wattpad-reception-comparison/selection.json` — selection protocol and story metadata (no full text).
