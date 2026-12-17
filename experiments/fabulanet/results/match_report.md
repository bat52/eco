# FabulaNet ↔ ECO report-corpus match report

- Total ECO report documents scanned: 46
- Candidate-pool documents (non-excluded with title/author): 26
- Manual verification file: `experiments/fabulanet/matches/verified_matches.csv`
- Verified matches: 1
- Match rate (candidate pool): 0.038462
- Eligible for descriptive comparison: 1
- Eligible for inferential modeling: 0

Fuzzy/exact candidates are never silently accepted. Missing matches are not imputed.
Work identity and edition/text identity are reported separately.

## Status counts (candidate pool)

| Status | Count |
|---|---:|
| `unmatched` | 25 |
| `verified` | 1 |

## Verified matches

| ECO record | ECO title | FabulaNet BOOK_ID | FabulaNet title | Edition identity | Notes |
|---|---|---|---|---|---|
| `book-e99c5f0838d6` | The Velveteen Rabbit | `4647` | the velveteen rabbit | False | Work-level match verified: Project Gutenberg eBook #11757 (ECO) vs Chicago Corpus FILENAME 00004647.txt (FabulaNet). Edition/text identity not proven; word counts differ (ECO token_count=3966; FabulaNet WORDCOUNT=4682). |

## Exclusion / status reasons

| Reason/status | Count |
|---|---:|
| `missing_author` | 20 |
| `no_fabula_candidate` | 45 |

## Audit of proposed candidates

| ECO record | ECO title | Candidate BOOK_ID | Candidate title | Method | Confidence | Final status |
|---|---|---|---|---|---:|---|
| `book-e99c5f0838d6` | The Velveteen Rabbit | `4647` | the velveteen rabbit | exact_normalized_title+author_last | 1.0 | verified |

## Why the match rate is low

The committed ECO reports are mostly pre-1924 public-domain texts, short stories, plays, poems, and a small synthetic-like Wattpad reception study. FabulaNet/Chicago covers 1880-2000 US-published novels selected via WorldCat holdings. Only title/author records present in both can match, and title-level matches still require manual edition verification.
