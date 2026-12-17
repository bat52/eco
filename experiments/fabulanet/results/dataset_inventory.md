# FabulaNet dataset inventory

- Dataset: FabulaNet Literary Quality Dataset / Chicago Corpus, CHICAGO_MEASURES_FEB24.xlsx
- Handle: [20.500.12115/56](https://repository.clarin.dk/items/3297b2ff-39e1-4709-9011-1e7c7febe172)
- Downloaded file: `CHICAGO_MEASURES_FEB24.xlsx` (14,207,142 bytes)
- SHA-256: `73c0b960dc83198838606b03032e9f8dc097027144f8a673543e18af4dabee15`
- License: CC BY-NC-ND 4.0 (non-redistributable by default; see manifest and README)
- Rows: 9,089; columns: 153
- Missing cells: 193,286 / 1,390,617
- Columns with missing values: 55

## Identifiers and duplicates

- **BOOK_ID**: 9,086 unique keys; 3 duplicate keys / 3 excess records
  - `{'value': '20015', 'count': 2}`
  - `{'value': '20402', 'count': 2}`
  - `{'value': '21056', 'count': 2}`
- **FILENAME**: 9,086 unique keys; 3 duplicate keys / 3 excess records
  - `{'value': '00020015.txt', 'count': 2}`
  - `{'value': '00020402.txt', 'count': 2}`
  - `{'value': '00021056.txt', 'count': 2}`
- **GR_BOOK_ID**: 7,938 unique keys; 10 duplicate keys / 10 excess records
  - `{'value': '126675.The_Nine_Tailors', 'count': 2}`
  - `{'value': '1765860.The_Last_Fair_Deal_Going_Down', 'count': 2}`
  - `{'value': '21116632-the-cruise-of-the-jasper-b', 'count': 2}`
- **TITLE_AUTHOR**: 9,077 unique keys; 12 duplicate keys / 12 excess records
  - `{'title': 'alcatraz', 'author': 'frederick schiller faust', 'count': 2}`
  - `{'title': 'between planets', 'author': 'robert a heinlein', 'count': 2}`
  - `{'title': 'cry the beloved country', 'author': 'alan paton', 'count': 2}`

## Target coverage

| Variable | Target family | Non-missing | Missing | Definition |
|---|---|---:|---:|---|
| `AVG_RATING` | reader_reception | 9,067 | 22 | documented |
| `RATING_COUNT` | reader_reception | 9,067 | 22 | documented |
| `RATING_DIST_DICT` | reader_reception | 7,948 | 1,141 | documented |
| `AUDIBLE_AVG_RATING` | reader_reception | 662 | 8,427 | documented |
| `AUDIBLE_RATING_COUNT` | reader_reception | 662 | 8,427 | documented |
| `GOODREADS_PRODUCT` | reader_reception | 8,918 | 171 | unresolved |
| `GOODREADS_BEST_20TH_CENTURY` | reader_reception | 43 | 9,046 | documented |
| `LIBRARIES` | critical_recognition | 9,089 | 0 | documented |
| `PULITZER` | critical_recognition | 9,089 | 0 | documented |
| `NBA` | critical_recognition | 9,089 | 0 | documented |
| `NOBEL` | critical_recognition | 9,089 | 0 | documented |
| `TRANSLATIONES` | critical_recognition | 9,089 | 0 | documented |
| `AUTH_PageRank` | critical_recognition | 9,089 | 0 | documented |
| `HUGO` | critical_recognition | 96 | 8,993 | documented |
| `NEBULA` | critical_recognition | 92 | 8,997 | documented |
| `SCIFI_AWARDS` | critical_recognition | 9,089 | 0 | documented |
| `FANTASY_AWARDS` | critical_recognition | 9,089 | 0 | documented |
| `HORROR_AWARDS` | critical_recognition | 9,089 | 0 | documented |
| `ROMANTIC_AWARDS` | critical_recognition | 9,089 | 0 | documented |
| `PRIZES` | critical_recognition | 9,089 | 0 | documented |
| `GENRE_PR` | critical_recognition | 9,089 | 0 | documented |
| `CANON_ALL` | canonisation | 9,089 | 0 | documented |
| `CANON` | canonisation | 9,089 | 0 | documented |
| `NORTON` | canonisation | 9,089 | 0 | documented |
| `NORTON_ENGLISH` | canonisation | 9,089 | 0 | documented |
| `NORTON_AMERICAN` | canonisation | 9,089 | 0 | documented |
| `OPENSYLLABUS` | canonisation | 9,089 | 0 | documented |
| `PENGUIN_CLASSICS_SERIES_TITLEBASED` | canonisation | 9,089 | 0 | documented |
| `PENGUIN_CLASSICS_SERIES_AUTHORBASED` | canonisation | 335 | 8,754 | documented |
| `GOODREADS_CLASSICS` | canonisation | 9,089 | 0 | documented |
| `PUBLISHERS_WEEKLY_BESTSELLERS` | reader_reception | 9,089 | 0 | documented |
| `NYT_BESTSELLERS` | reader_reception | 9,089 | 0 | documented |
| `BESTSELLERS` | reader_reception | 9,089 | 0 | documented |
| `LOCUS_SCIFI` | critical_recognition | 12 | 9,077 | documented |
| `LOCUS_FANTASY` | critical_recognition | 6 | 9,083 | documented |
| `LOCUS_HORROR` | critical_recognition | 5 | 9,084 | documented |
| `BFA` | critical_recognition | 3 | 9,086 | documented |
| `EDGAR_AWARDS` | critical_recognition | 9,089 | 0 | documented |
| `WORLD_FANTASY_AWARD` | critical_recognition | 28 | 9,061 | documented |
| `MYTHOPOEIC_AWARDS` | critical_recognition | 5 | 9,084 | documented |
| `BRAM_STOKER_AWARD` | critical_recognition | 15 | 9,074 | documented |
| `PHILIP_K_DICK_AWARD` | critical_recognition | 4 | 9,085 | documented |
| `J_W_CAMPBELL_AWARD` | critical_recognition | 35 | 9,054 | documented |
| `PROMETHEUS_AWARD` | critical_recognition | 20 | 9,069 | documented |
| `NONCANON` | canonisation | 9,089 | 0 | unresolved |
| `PENGUIN_CL` | canonisation | 9,089 | 0 | unresolved |

## Columns

| # | Column | Type | Missing | Missing % | Unique | Notes |
|---:|---|---|---:|---:|---:|---|
| 1 | `BOOK_ID` | numeric | 0 | 0.0% | 9086 |  |
| 2 | `FILENAME` | text | 0 | 0.0% | 9086 |  |
| 3 | `LIBRARIES` | numeric | 0 | 0.0% | 1904 |  |
| 4 | `TITLE` | text | 0 | 0.0% | 9079 |  |
| 5 | `AUTH_LAST` | text | 0 | 0.0% | 2353 |  |
| 6 | `AUTH_FIRST` | text | 0 | 0.0% | 1845 |  |
| 7 | `AUTH_ID` | text | 0 | 0.0% | 3165 |  |
| 8 | `WRITTEN_AS` | numeric | 8,698 | 95.698% | 3 |  |
| 9 | `PUBL_CITY` | categorical | 271 | 2.982% | 127 |  |
| 10 | `PUBLISHER` | text | 17 | 0.187% | 1313 |  |
| 11 | `PUBL_DATE` | numeric | 0 | 0.0% | 121 |  |
| 12 | `SOURCE` | categorical | 0 | 0.0% | 2 |  |
| 13 | `NATIONALITY` | categorical | 0 | 0.0% | 20 |  |
| 14 | `GENRE` | categorical | 7,848 | 86.346% | 12 |  |
| 15 | `CLEAN?` | categorical | 2,169 | 23.864% | 1 | constant/<=1 unique non-missing |
| 16 | `PASC_GENRE` | categorical | 8,626 | 94.906% | 12 |  |
| 17 | `GENRE_2` | categorical | 9,023 | 99.274% | 1 | constant/<=1 unique non-missing |
| 18 | `PULITZER` | numeric | 0 | 0.0% | 2 |  |
| 19 | `NBA` | numeric | 0 | 0.0% | 2 |  |
| 20 | `AVG_RATING` | numeric | 22 | 0.242% | 217 |  |
| 21 | `RATING_COUNT` | numeric | 22 | 0.242% | 3967 |  |
| 22 | `TITLE_LENGTH` | numeric | 171 | 1.881% | 61 |  |
| 23 | `HURST` | numeric | 171 | 1.881% | 33 |  |
| 24 | `APPENT` | numeric | 171 | 1.881% | 8906 |  |
| 25 | `HUGO` | numeric | 8,993 | 98.944% | 1 | constant/<=1 unique non-missing |
| 26 | `WORDCOUNT` | numeric | 170 | 1.87% | 8655 |  |
| 27 | `SENTENCE_LENGTH` | numeric | 170 | 1.87% | 8917 |  |
| 28 | `BZIP_NEW` | numeric | 171 | 1.881% | 8749 |  |
| 29 | `MSTTR-100` | numeric | 170 | 1.87% | 8916 |  |
| 30 | `BZIP_TXT` | numeric | 170 | 1.87% | 8753 |  |
| 31 | `GOODREADS_PRODUCT` | numeric | 171 | 1.881% | 7318 |  |
| 32 | `GOODREADS_CLASSICS` | numeric | 0 | 0.0% | 2 |  |
| 33 | `OPENSYLLABUS` | numeric | 0 | 0.0% | 2 |  |
| 34 | `READABILITY_FLESCH_GRADE` | numeric | 170 | 1.87% | 130 |  |
| 35 | `READABILITY_FLESCH_EASE` | numeric | 170 | 1.87% | 558 |  |
| 36 | `READABILITY_SMOG` | numeric | 170 | 1.87% | 89 |  |
| 37 | `READABILITY_ARI` | numeric | 170 | 1.87% | 149 |  |
| 38 | `READABILITY_DALE_CHALL_NEW` | numeric | 170 | 1.87% | 228 |  |
| 39 | `NORTON_ENGLISH` | numeric | 0 | 0.0% | 2 |  |
| 40 | `NORTON_AMERICAN` | numeric | 0 | 0.0% | 2 |  |
| 41 | `AUDIBLE_CATEGORY` | categorical | 8,427 | 92.716% | 11 |  |
| 42 | `AUDIBLE_AVG_RATING` | numeric | 8,427 | 92.716% | 9 |  |
| 43 | `AUDIBLE_RATING_COUNT` | numeric | 8,427 | 92.716% | 338 |  |
| 44 | `GOODREADS_BEST_20TH_CENTURY` | numeric | 9,046 | 99.527% | 1 | constant/<=1 unique non-missing |
| 45 | `GENDER` | categorical | 0 | 0.0% | 2 |  |
| 46 | `DECADE` | numeric | 0 | 0.0% | 13 |  |
| 47 | `NOBEL` | numeric | 0 | 0.0% | 2 |  |
| 48 | `TRANSLATIONES` | numeric | 0 | 0.0% | 133 |  |
| 49 | `AUTH_PageRank` | numeric | 0 | 0.0% | 814 |  |
| 50 | `MEAN_SENT` | numeric | 15 | 0.165% | 9060 |  |
| 51 | `STD_SENT` | numeric | 15 | 0.165% | 9060 |  |
| 52 | `END_SENT` | numeric | 15 | 0.165% | 9058 |  |
| 53 | `BEGINNING_SENT` | numeric | 17 | 0.187% | 9059 |  |
| 54 | `DIFFERENCE_ENDING_TO_MEAN` | numeric | 15 | 0.165% | 9061 |  |
| 55 | `LOCUS_HORROR` | numeric | 9,084 | 99.945% | 1 | constant/<=1 unique non-missing |
| 56 | `LOCUS_SCIFI` | numeric | 9,077 | 99.868% | 1 | constant/<=1 unique non-missing |
| 57 | `LOCUS_FANTASY` | numeric | 9,083 | 99.934% | 1 | constant/<=1 unique non-missing |
| 58 | `NEBULA` | numeric | 8,997 | 98.988% | 1 | constant/<=1 unique non-missing |
| 59 | `BRAM_STOKER_AWARD` | numeric | 9,074 | 99.835% | 1 | constant/<=1 unique non-missing |
| 60 | `BFA` | numeric | 9,086 | 99.967% | 1 | constant/<=1 unique non-missing |
| 61 | `EDGAR_AWARDS` | numeric | 0 | 0.0% | 2 |  |
| 62 | `ROMANTIC_AWARDS` | numeric | 0 | 0.0% | 2 |  |
| 63 | `ARC_SEGMENTS_MEANS` | list_string | 0 | 0.0% | 9059 |  |
| 64 | `SPACY_ADJ` | numeric | 0 | 0.0% | 5797 |  |
| 65 | `SPACY_NOUN` | numeric | 0 | 0.0% | 7530 |  |
| 66 | `SPACY_VERB` | numeric | 0 | 0.0% | 7361 |  |
| 67 | `SPACY_ADV` | numeric | 0 | 0.0% | 5706 |  |
| 68 | `SPACY_PRON` | numeric | 0 | 0.0% | 7414 |  |
| 69 | `SPACY_PUNCT` | numeric | 0 | 0.0% | 7858 |  |
| 70 | `SPACY_STOPS` | numeric | 0 | 0.0% | 8571 |  |
| 71 | `SPACY_SBJ` | numeric | 0 | 0.0% | 7046 |  |
| 72 | `SPACY_PASSIVE` | numeric | 0 | 0.0% | 1500 |  |
| 73 | `SPACY_NSUBJ` | numeric | 0 | 0.0% | 7046 |  |
| 74 | `SPACY_AUX` | numeric | 0 | 0.0% | 5570 |  |
| 75 | `SPACY_RELATIVE` | numeric | 0 | 0.0% | 2168 |  |
| 76 | `SPACY_NEGATION` | numeric | 0 | 0.0% | 2574 |  |
| 77 | `WORLD_FANTASY_AWARD` | numeric | 9,061 | 99.692% | 1 | constant/<=1 unique non-missing |
| 78 | `MYTHOPOEIC_AWARDS` | numeric | 9,084 | 99.945% | 1 | constant/<=1 unique non-missing |
| 79 | `PHILIP_K_DICK_AWARD` | numeric | 9,085 | 99.956% | 1 | constant/<=1 unique non-missing |
| 80 | `J_W_CAMPBELL_AWARD` | numeric | 9,054 | 99.615% | 1 | constant/<=1 unique non-missing |
| 81 | `PROMETHEUS_AWARD` | numeric | 9,069 | 99.78% | 1 | constant/<=1 unique non-missing |
| 82 | `PENGUIN_CLASSICS_SERIES_TITLEBASED` | numeric | 0 | 0.0% | 2 |  |
| 83 | `PENGUIN_CLASSICS_SERIES_AUTHORBASED` | numeric | 8,754 | 96.314% | 1 | constant/<=1 unique non-missing |
| 84 | `SCIFI_AWARDS` | numeric | 0 | 0.0% | 2 |  |
| 85 | `FANTASY_AWARDS` | numeric | 0 | 0.0% | 2 |  |
| 86 | `HORROR_AWARDS` | numeric | 0 | 0.0% | 2 |  |
| 87 | `PUBLISHERS_WEEKLY_BESTSELLERS` | numeric | 0 | 0.0% | 2 |  |
| 88 | `BIGRAM_ENTROPY` | numeric | 0 | 0.0% | 9086 |  |
| 89 | `WORD_ENTROPY` | numeric | 0 | 0.0% | 9086 |  |
| 90 | `GR_BOOK_ID` | text | 1,141 | 12.554% | 7938 |  |
| 91 | `RATING_DIST_DICT` | dict_string | 1,141 | 12.554% | 7539 |  |
| 92 | `AVG_WORDLENGTH` | numeric | 0 | 0.0% | 9086 |  |
| 93 | `bigram_entropy` | numeric | 0 | 0.0% | 9086 |  |
| 94 | `word_entropy` | numeric | 0 | 0.0% | 9086 |  |
| 95 | `ang_slopes` | numeric | 2 | 0.022% | 8767 |  |
| 96 | `ang_skews` | numeric | 0 | 0.0% | 8768 |  |
| 97 | `ang_kurtoses` | numeric | 0 | 0.0% | 8768 |  |
| 98 | `ang_overall` | numeric | 0 | 0.0% | 8764 |  |
| 99 | `dis_slopes` | numeric | 2 | 0.022% | 8767 |  |
| 100 | `dis_skews` | numeric | 0 | 0.0% | 8768 |  |
| 101 | `dis_kurtoses` | numeric | 0 | 0.0% | 8768 |  |
| 102 | `dis_overall` | numeric | 0 | 0.0% | 8764 |  |
| 103 | `fea_slopes` | numeric | 4 | 0.044% | 8766 |  |
| 104 | `fea_skews` | numeric | 0 | 0.0% | 8767 |  |
| 105 | `fea_kurtoses` | numeric | 0 | 0.0% | 8767 |  |
| 106 | `fea_overall` | numeric | 0 | 0.0% | 8764 |  |
| 107 | `ant_slopes` | numeric | 2 | 0.022% | 8767 |  |
| 108 | `ant_skews` | numeric | 0 | 0.0% | 8768 |  |
| 109 | `ant_kurtoses` | numeric | 0 | 0.0% | 8768 |  |
| 110 | `ant_overall` | numeric | 0 | 0.0% | 8764 |  |
| 111 | `sur_slopes` | numeric | 2 | 0.022% | 8767 |  |
| 112 | `sur_skews` | numeric | 0 | 0.0% | 8768 |  |
| 113 | `sur_kurtoses` | numeric | 0 | 0.0% | 8768 |  |
| 114 | `sur_overall` | numeric | 0 | 0.0% | 8762 |  |
| 115 | `sad_slopes` | numeric | 2 | 0.022% | 8767 |  |
| 116 | `sad_skews` | numeric | 0 | 0.0% | 8768 |  |
| 117 | `sad_kurtoses` | numeric | 0 | 0.0% | 8768 |  |
| 118 | `sad_overall` | numeric | 0 | 0.0% | 8764 |  |
| 119 | `joy_slopes` | numeric | 2 | 0.022% | 8767 |  |
| 120 | `joy_skews` | numeric | 0 | 0.0% | 8767 |  |
| 121 | `joy_kurtoses` | numeric | 0 | 0.0% | 8768 |  |
| 122 | `joy_overall` | numeric | 0 | 0.0% | 8766 |  |
| 123 | `HURST_SYUZHET` | numeric | 2 | 0.022% | 37 |  |
| 124 | `TTR_VERB` | numeric | 0 | 0.0% | 9068 |  |
| 125 | `TTR_NOUN` | numeric | 0 | 0.0% | 9077 |  |
| 126 | `FREQ_OF` | numeric | 0 | 0.0% | 9084 |  |
| 127 | `FREQ_THAT` | numeric | 0 | 0.0% | 9081 |  |
| 128 | `self_model_ppl` | numeric | 0 | 0.0% | 9037 |  |
| 129 | `gpt2_ppl` | numeric | 0 | 0.0% | 8911 |  |
| 130 | `gpt2-xl_ppl` | numeric | 0 | 0.0% | 8787 |  |
| 131 | `VERB_NOUN_RATIO` | numeric | 0 | 0.0% | 9080 |  |
| 132 | `ADV_VERB_RATIO` | numeric | 0 | 0.0% | 9074 |  |
| 133 | `PERC_ACTIVE_VERBS` | numeric | 0 | 0.0% | 7384 |  |
| 134 | `PASSIVE_ACTIVE_RATIO` | numeric | 0 | 0.0% | 9054 |  |
| 135 | `NOMINAL_VERB_RATIO` | numeric | 0 | 0.0% | 9083 |  |
| 136 | `NYT_BESTSELLERS` | numeric | 0 | 0.0% | 2 |  |
| 137 | `BESTSELLERS` | numeric | 0 | 0.0% | 2 |  |
| 138 | `PRIZES` | numeric | 0 | 0.0% | 2 |  |
| 139 | `GENRE_PR` | numeric | 0 | 0.0% | 2 |  |
| 140 | `NORTON` | numeric | 0 | 0.0% | 2 |  |
| 141 | `CANON` | numeric | 0 | 0.0% | 2 |  |
| 142 | `CANON_ALL` | numeric | 0 | 0.0% | 2 |  |
| 143 | `NONCANON` | numeric | 0 | 0.0% | 2 |  |
| 144 | `PENGUIN_CL` | numeric | 0 | 0.0% | 2 |  |
| 145 | `APPENT_SYUZHET` | numeric | 0 | 0.0% | 9082 |  |
| 146 | `mean_con` | numeric | 0 | 0.0% | 9083 |  |
| 147 | `mean_val` | numeric | 0 | 0.0% | 9086 |  |
| 148 | `mean_aro` | numeric | 0 | 0.0% | 9086 |  |
| 149 | `mean_dom` | numeric | 0 | 0.0% | 9086 |  |
| 150 | `std_con` | numeric | 0 | 0.0% | 9083 |  |
| 151 | `std_val` | numeric | 0 | 0.0% | 9086 |  |
| 152 | `std_aro` | numeric | 0 | 0.0% | 9086 |  |
| 153 | `std_dom` | numeric | 0 | 0.0% | 9086 |  |

## Notes

- Dataset row-level values are not committed to the repository; this inventory contains schema and completeness metadata only.
- Some columns present in the workbook are undocumented in corpus_description.md and are marked unresolved in the crosswalk.
- Blank target cells are preserved as missing values, never converted to zero/negative labels.
- The workbook has 9,089 data rows; project narrative text mentions 'more than 9000'/'9088' novels. The exact downloaded file is the source of truth.
