# Sampling and selection-bias note

The FabulaNet Literary Quality Dataset distributes measurements and reception/recognition proxies
derived from the Chicago Corpus; it does **not** distribute the underlying novel texts. The corpus
was assembled from US-published novels (1880-2000) selected using WorldCat library holdings,
favouring titles with more holdings. That selection mechanism is not neutral: library holdings
reflect availability, age, language, cataloguing, and collection policy as well as reputation.

In the downloaded workbook (9,089 rows):

- Publication years span 1880–2000.
- Distinct author name keys: 3,149 (many authors contribute multiple titles; analyses should group by author).
- Decade counts: 1880=113, 1890=190, 1900=372, 1910=423, 1920=471, 1930=655, 1940=679, 1950=487, 1960=494, 1970=835, 1980=1554, 1990=2465, 2000=351
- `GENRE` is blank for 7,848 rows; genre metadata is incomplete and coded, so it cannot be treated as a complete confounder.

## Bias and interpretation risks

1. **Library-holdings selection:** books with few holdings are less likely to enter the corpus; high-holding books may reflect popularity, institutional access, or age rather than literary merit.
2. **Geographic/linguistic scope:** the corpus targets 19th/20th-century US-published English-language novels; conclusions do not automatically transfer to other languages, periods, or forms (short stories, plays, poetry).
3. **Survivorship and award coverage:** awards and canonical lists are selective institutional signals and their coverage varies by period and genre. Missing award cells are not negatives.
4. **Edition/paratext variation:** word counts and linguistic features depend on the source edition and preprocessing; title-level matching does not prove the same edition as an ECO report.
5. **Target non-independence:** ratings, bestseller lists, library holdings, awards, and canon lists are correlated but measure different things. They must not be collapsed into one 'quality' label.
6. **Author-level clustering:** many titles share authors; any resampling or uncertainty estimate must respect author groups instead of treating all rows as independent.
7. **No human literary-merit labels:** the dataset contains reception/recognition proxies, not independent human rubric assessments of literary merit.

The dataset is released under CC BY-NC-ND 4.0. Raw files and bulk derived tables are not committed
to ECO; scripts download or accept a local user-supplied copy and keep outputs reproducible.
