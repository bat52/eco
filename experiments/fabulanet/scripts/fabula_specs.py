#!/usr/bin/env python3
"""Target dictionary and feature crosswalk specifications for FabulaNet Phase 5B."""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from eco.analyzer.registry import all_definitions  # noqa: E402


TARGET_SPECS: list[dict[str, Any]] = [
    {
        "variable": "AVG_RATING", "target_family": "reader_reception", "construct": "Goodreads mean rating",
        "definition": "Average Goodreads star rating for the title.",
        "operationalization": "Mean Goodreads rating retrieved December 2022; interpret only with RATING_COUNT support.",
        "unit": "stars", "variable_type": "continuous", "support_field": "RATING_COUNT",
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Audience-dependent crowd reception, not literary merit; 22 missing values; ratings with few votes are unstable.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "RATING_COUNT", "target_family": "reader_reception", "construct": "Goodreads rating support",
        "definition": "Number of Goodreads ratings recorded for the title.",
        "operationalization": "Count of ratings retrieved December 2022.",
        "unit": "ratings", "variable_type": "count", "support_field": "RATING_COUNT",
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Popularity/support rather than quality; right-skewed and temporally uneven.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "RATING_DIST_DICT", "target_family": "reader_reception", "construct": "Goodreads rating distribution",
        "definition": "Distribution of 1-5 star ratings per title on Goodreads.",
        "operationalization": "Dictionary keyed by star value to rating counts, retrieved November 2023.",
        "unit": "rating counts by star", "variable_type": "distribution", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "1,141 missing values; stored as dictionary text in the spreadsheet; not flattened into a scalar here.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "AUDIBLE_AVG_RATING", "target_family": "reader_reception", "construct": "Audible mean rating",
        "definition": "Average rating from the linked Audible dataset.",
        "operationalization": "Average Audible rating where a linked record exists.",
        "unit": "stars", "variable_type": "continuous", "support_field": "AUDIBLE_RATING_COUNT",
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Available for only 663 Chicago titles; audiobook audience and edition differ from print/Goodreads.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "AUDIBLE_RATING_COUNT", "target_family": "reader_reception", "construct": "Audible rating support",
        "definition": "Number of ratings in the linked Audible dataset.",
        "operationalization": "Count of Audible ratings where a linked record exists.",
        "unit": "ratings", "variable_type": "count", "support_field": "AUDIBLE_RATING_COUNT",
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Sparse coverage (663 titles); missing is not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "GOODREADS_PRODUCT", "target_family": "reader_reception", "construct": "Undocumented Goodreads-derived field",
        "definition": "Not documented in corpus_description.md; definition unresolved.",
        "operationalization": "Unresolved; not used in primary analyses or downstream modeling.",
        "unit": "unresolved", "variable_type": "unknown", "support_field": None,
        "author_or_title_level": "unknown", "definition_status": "unresolved",
        "caveats": "Do not infer meaning from the column name; excluded from primary analysis until documented.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "GOODREADS_BEST_20TH_CENTURY", "target_family": "reader_reception", "construct": "Goodreads 20th-century list membership",
        "definition": "Marked 1 if the author appears on the Goodreads Best Books of the 20th Century list.",
        "operationalization": "Author-based binary list membership from Goodreads.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Crowd-curated popularity list, not an institutional canon; author-level membership applied to titles.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "LIBRARIES", "target_family": "critical_recognition", "construct": "WorldCat library holdings",
        "definition": "Number of library holdings listed in WorldCat.",
        "operationalization": "Count of library holdings for the title; also used in corpus selection.",
        "unit": "holdings", "variable_type": "count", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Reflects availability, age, language, and collection policy as well as reputation; selection is conditioned on holdings.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "PULITZER", "target_family": "critical_recognition", "construct": "Pulitzer Prize recognition",
        "definition": "Pulitzer Prize winner/finalist/longlist indicator.",
        "operationalization": "Dataset encodes 0/1 (54 positives); original documentation describes W/F marks for winners/finalists.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Selective institutional award signal; historical eligibility and genre coverage vary.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "NBA", "target_family": "critical_recognition", "construct": "National Book Award recognition",
        "definition": "National Book Award winner/finalist/longlist indicator.",
        "operationalization": "Dataset encodes 0/1 (107 positives); original documentation describes W/F marks for winners/finalists.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Selective institutional award signal with period/genre constraints.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "NOBEL", "target_family": "critical_recognition", "construct": "Nobel Prize author recognition",
        "definition": "Marked 1 for works by Nobel-prize-winning authors.",
        "operationalization": "Author-based binary indicator (85 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level recognition, not title-level assessment; awards are institutional and selective.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "TRANSLATIONES", "target_family": "critical_recognition", "construct": "Index Translationum translations",
        "definition": "Number of translations for the title listed in Index Translationum.",
        "operationalization": "Count of translations in Index Translationum 1979-2019; 5,082 records > 0.",
        "unit": "translations", "variable_type": "count", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Combines institutional selection, market uptake, and cross-language reception; time window is partial.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "AUTH_PageRank", "target_family": "critical_recognition", "construct": "Wikipedia author PageRank",
        "definition": "Author's PageRank Complete based on Wikipedia links.",
        "operationalization": "Author-level PageRank score; 3,558 records > 0.",
        "unit": "score", "variable_type": "continuous", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level online attention, not a literary assessment; many zeros and author-level leakage risk.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "HUGO", "target_family": "critical_recognition", "construct": "Hugo Award recognition",
        "definition": "Hugo Award winner/finalist indicator (1953-2022).",
        "operationalization": "Title-based binary/blank indicator; 96 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank cells are missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "NEBULA", "target_family": "critical_recognition", "construct": "Nebula Award recognition",
        "definition": "Nebula Award longlist indicator (1966-2022).",
        "operationalization": "Title-based binary/blank indicator; 92 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank cells are missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "SCIFI_AWARDS", "target_family": "critical_recognition", "construct": "Science-fiction award umbrella",
        "definition": "Combination of NEBULA, LOCUS_SCIFI, HUGO, PHILIP_K_DICK_AWARD, J_W_CAMPBELL_AWARD, PROMETHEUS_AWARD.",
        "operationalization": "Dataset-provided binary umbrella indicator (163 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific aggregate of awards, not a general quality score.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "FANTASY_AWARDS", "target_family": "critical_recognition", "construct": "Fantasy award umbrella",
        "definition": "Combination of LOCUS_FANTASY, BFA, WORLD_FANTASY_AWARD, MYTHOPOEIC_AWARDS.",
        "operationalization": "Dataset-provided binary umbrella indicator (40 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific aggregate of awards, not a general quality score.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "HORROR_AWARDS", "target_family": "critical_recognition", "construct": "Horror award umbrella",
        "definition": "Combination of BRAM_STOKER_AWARD and LOCUS_HORROR.",
        "operationalization": "Dataset-provided binary umbrella indicator (19 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific aggregate of awards, not a general quality score.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "ROMANTIC_AWARDS", "target_family": "critical_recognition", "construct": "Romance award umbrella",
        "definition": "Combination of RITA_AWARDS_AUTH or RONA_AWARDS_AUTH (author-based).",
        "operationalization": "Author-based binary umbrella indicator (54 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level genre award; not a general quality score.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "PRIZES", "target_family": "critical_recognition", "construct": "Literary prize umbrella",
        "definition": "All literary prizes (Pulitzer and NBA).",
        "operationalization": "Dataset-provided binary aggregate (144 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Aggregates only two prizes; keep component outcomes separate in primary analyses.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "GENRE_PR", "target_family": "critical_recognition", "construct": "Genre prize umbrella",
        "definition": "All genre prizes taken together.",
        "operationalization": "Dataset-provided binary aggregate (277 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title/author mix", "definition_status": "documented",
        "caveats": "Mixes title- and author-based genre awards; not a general quality score.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "CANON_ALL", "target_family": "canonisation", "construct": "Combined canon/anthology presence",
        "definition": "Marked 1 if listed in Norton (English or American), OpenSyllabus, or Penguin Classics title-based lists.",
        "operationalization": "Dataset-provided binary canon indicator; 1,134 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title/author mix", "definition_status": "documented",
        "caveats": "Selective institutional canon proxy; author-based Norton indicators propagate to titles.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "CANON", "target_family": "canonisation", "construct": "Canon list presence",
        "definition": "Consists of Norton (English and American), OpenSyllabus, and Penguin Classics title-based lists.",
        "operationalization": "Dataset-provided binary indicator (618 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title/author mix", "definition_status": "documented",
        "caveats": "Institutional canon proxy with author/title mixing; related to CANON_ALL but not identical.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "NORTON", "target_family": "canonisation", "construct": "Norton anthology author presence",
        "definition": "Norton English and Norton American combined (author-based).",
        "operationalization": "Binary author-based indicator (400 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level anthology presence, not a title-level quality judgement.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "NORTON_ENGLISH", "target_family": "canonisation", "construct": "Norton English anthology presence",
        "definition": "Author mentioned in the 10th edition of the Norton Anthology of English Literature.",
        "operationalization": "Author-based binary indicator (339 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level and Anglophone anthology-specific canon signal.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "NORTON_AMERICAN", "target_family": "canonisation", "construct": "Norton American anthology presence",
        "definition": "Author mentioned in the 10th edition of the Norton Anthology of American Literature.",
        "operationalization": "Author-based binary indicator (62 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level and US-specific anthology canon signal.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "OPENSYLLABUS", "target_family": "canonisation", "construct": "OpenSyllabus English literature presence",
        "definition": "Works appearing in the top 1000 titles on the OpenSyllabus English Literature list.",
        "operationalization": "Author-based binary indicator (477 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Course-syllabus canon proxy; author-based membership applied to titles.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "PENGUIN_CLASSICS_SERIES_TITLEBASED", "target_family": "canonisation", "construct": "Penguin Classics series (title-based)",
        "definition": "Titles published in the Penguin Classics series.",
        "operationalization": "Title-based binary indicator (77 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Publisher-series canon signal shaped by publisher access and edition availability.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "PENGUIN_CLASSICS_SERIES_AUTHORBASED", "target_family": "canonisation", "construct": "Penguin Classics series (author-based)",
        "definition": "Authors published in the Penguin Classics series.",
        "operationalization": "Author-based binary indicator (335 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Author-level publisher-series canon proxy, not title-level.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "GOODREADS_CLASSICS", "target_family": "canonisation", "construct": "Goodreads classics list presence",
        "definition": "Authors mentioned on the Goodreads classics list.",
        "operationalization": "Author-based binary indicator (62 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "author", "definition_status": "documented",
        "caveats": "Crowd-curated list membership; author-level and platform-dependent.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "PUBLISHERS_WEEKLY_BESTSELLERS", "target_family": "reader_reception", "construct": "Publishers Weekly bestseller",
        "definition": "Titles in the database of 20th-century American bestsellers via Publishers Weekly (1900-1999).",
        "operationalization": "Title-based binary indicator (139 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Market popularity, not literary merit; US and 20th-century coverage only.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "NYT_BESTSELLERS", "target_family": "reader_reception", "construct": "New York Times bestseller",
        "definition": "Titles in the New York Times Bestsellers list (1931-2024).",
        "operationalization": "Title-based binary indicator (154 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Market popularity and list-construction effects; not literary merit.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "BESTSELLERS", "target_family": "reader_reception", "construct": "Combined bestseller status",
        "definition": "Merged from Publishers Weekly and New York Times bestseller indicators.",
        "operationalization": "Dataset-provided binary aggregate (228 positives).",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Market popularity; aggregate of two lists.",
        "primary_analysis_candidate": True,
    },
    {
        "variable": "LOCUS_SCIFI", "target_family": "critical_recognition", "construct": "Locus science-fiction award",
        "definition": "Locus award shortlist for best science-fiction novel (1980-2022).",
        "operationalization": "Title-based binary/blank indicator; 12 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank cells are missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "LOCUS_FANTASY", "target_family": "critical_recognition", "construct": "Locus fantasy award",
        "definition": "Locus award shortlist for fantasy works.",
        "operationalization": "Title-based binary/blank indicator; 6 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank cells are missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "LOCUS_HORROR", "target_family": "critical_recognition", "construct": "Locus horror award",
        "definition": "Locus award shortlist for horror fiction/dark fantasy (1989-2022).",
        "operationalization": "Title-based binary/blank indicator; 5 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank cells are missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "BFA", "target_family": "critical_recognition", "construct": "British Fantasy Award",
        "definition": "British Fantasy Awards (August Derleth Fantasy Award) shortlist (1972-2022).",
        "operationalization": "Title-based binary/blank indicator; 3 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award with very sparse coverage; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "EDGAR_AWARDS", "target_family": "critical_recognition", "construct": "Edgar Award",
        "definition": "Mystery/crime shortlist for the Edgar Awards.",
        "operationalization": "Title-based binary indicator; 10 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; selective institutional signal.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "WORLD_FANTASY_AWARD", "target_family": "critical_recognition", "construct": "World Fantasy Award",
        "definition": "World Fantasy Award longlist (1975-2022).",
        "operationalization": "Title-based binary/blank indicator; 28 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "MYTHOPOEIC_AWARDS", "target_family": "critical_recognition", "construct": "Mythopoeic Award",
        "definition": "Mythopoeic fantasy award longlist (1971-2022).",
        "operationalization": "Title-based binary/blank indicator; 5 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award with sparse coverage; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "BRAM_STOKER_AWARD", "target_family": "critical_recognition", "construct": "Bram Stoker Award",
        "definition": "Bram Stoker Award for dark/horror fiction (1987-2022).",
        "operationalization": "Title-based binary/blank indicator; 15 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "PHILIP_K_DICK_AWARD", "target_family": "critical_recognition", "construct": "Philip K. Dick Award",
        "definition": "US science-fiction award longlist (1982-2022).",
        "operationalization": "Title-based binary/blank indicator; 4 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award with sparse coverage; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "J_W_CAMPBELL_AWARD", "target_family": "critical_recognition", "construct": "John W. Campbell Award",
        "definition": "Science-fiction award longlist (1973-2022).",
        "operationalization": "Title-based binary/blank indicator; 35 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "PROMETHEUS_AWARD", "target_family": "critical_recognition", "construct": "Prometheus Award",
        "definition": "Libertarian science-fiction award longlist (1979-2022).",
        "operationalization": "Title-based binary/blank indicator; 20 positives.",
        "unit": "binary", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "title", "definition_status": "documented",
        "caveats": "Genre-specific award; blank is missing, not zero.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "NONCANON", "target_family": "canonisation", "construct": "Non-canon indicator",
        "definition": "Field name suggests complement of a canon indicator, but definition is not documented in corpus_description.md.",
        "operationalization": "Unresolved; not used in primary analyses.",
        "unit": "binary (unresolved)", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "unknown", "definition_status": "unresolved",
        "caveats": "Do not infer definition from column name; retained as unresolved.",
        "primary_analysis_candidate": False,
    },
    {
        "variable": "PENGUIN_CL", "target_family": "canonisation", "construct": "Penguin Classics indicator (abbreviated)",
        "definition": "Abbreviated Penguin Classics field; exact relationship to title/author-based Penguin indicators not documented in corpus_description.md.",
        "operationalization": "Unresolved; not used in primary analyses.",
        "unit": "binary (unresolved)", "variable_type": "binary", "support_field": None,
        "author_or_title_level": "unknown", "definition_status": "unresolved",
        "caveats": "Definition unresolved; do not substitute for documented Penguin indicators.",
        "primary_analysis_candidate": False,
    },
]


def target_spec_map() -> dict[str, dict[str, Any]]:
    return {spec["variable"]: spec for spec in TARGET_SPECS}


def _spec(
    *,
    role: str,
    family: str,
    definition: str,
    unit: str,
    scope: str = "document",
    language_dependence: str = "language-independent",
    implementation: str = "FabulaNet published aggregate (see corpus_description.md)",
    confounders: str = "",
    definition_status: str = "documented",
    eco_equivalent: str = "",
    mapping_status: str = "not_comparable",
    notes: str = "",
) -> dict[str, Any]:
    return {
        "role": role,
        "family": family,
        "definition": definition,
        "unit": unit,
        "scope": scope,
        "language_dependence": language_dependence,
        "implementation": implementation,
        "known_confounders": confounders,
        "definition_status": definition_status,
        "eco_equivalent": eco_equivalent,
        "mapping_status": mapping_status,
        "comparable_for_analysis": mapping_status in {
            "directly_comparable", "conceptually_related_not_equivalent"
        } and bool(eco_equivalent),
        "notes": notes,
    }


def fabula_feature_specs() -> dict[str, dict[str, Any]]:
    """Document every FabulaNet column; undocumented columns are marked unresolved."""
    specs: dict[str, dict[str, Any]] = {}
    targets = target_spec_map()

    for name, spec in targets.items():
        specs[name] = _spec(
            role="target",
            family=f"target:{spec['target_family']}",
            definition=spec["definition"],
            unit=spec["unit"],
            language_dependence="n/a (outcome label)",
            implementation=spec["operationalization"],
            confounders=spec["caveats"],
            definition_status=spec["definition_status"],
            notes="Target outcome; never used as a predictor or collapsed into a composite quality label.",
        )

    metadata_defs = {
        "BOOK_ID": ("Unique record/book identifier in the corpus spreadsheet", "identifier", "document", "documented"),
        "FILENAME": ("Source text filename in the Chicago corpus", "filename", "document", "documented"),
        "TITLE": ("Work title as recorded in the corpus", "text", "document", "documented"),
        "AUTH_LAST": ("Author last name as recorded in the corpus", "text", "document", "documented"),
        "AUTH_FIRST": ("Author first/other names as recorded in the corpus", "text", "document", "documented"),
        "AUTH_ID": ("Corpus author identifier", "identifier", "document", "documented"),
        "WRITTEN_AS": ("Author name variant or pseudonym; definition not documented in corpus_description.md", "text", "document", "unresolved"),
        "PUBL_CITY": ("Publication city", "text", "document", "documented"),
        "PUBLISHER": ("Publisher", "text", "document", "documented"),
        "PUBL_DATE": ("Publication year", "year", "document", "documented"),
        "SOURCE": ("Source code recorded in the corpus; meaning not documented in corpus_description.md", "code", "document", "unresolved"),
        "NATIONALITY": ("Author nationality as recorded in the corpus", "text", "document", "documented"),
        "GENRE": ("Genre code recorded in the corpus; code definitions not documented in corpus_description.md", "code", "document", "unresolved"),
        "CLEAN?": ("Quality-control flag in the spreadsheet; meaning not documented in corpus_description.md", "code", "document", "unresolved"),
        "PASC_GENRE": ("Genre label attributed to Pascale/genre coding; coding scheme not fully documented in corpus_description.md", "category", "document", "unresolved"),
        "GENRE_2": ("Secondary genre code; meaning not documented in corpus_description.md", "code", "document", "unresolved"),
        "GENDER": ("Author gender collected using genderize", "category", "document", "documented"),
        "DECADE": ("Publication decade derived from publication date", "decade", "document", "documented"),
        "GR_BOOK_ID": ("Goodreads book identifier retrieved November 2023", "identifier", "document", "documented"),
        "AUDIBLE_CATEGORY": ("Category/genre assigned by Audible where a linked record exists", "category", "document", "documented"),
        "TITLE_LENGTH": ("Title length field; unit and procedure not documented in corpus_description.md", "unresolved", "document", "unresolved"),
        "ARC_SEGMENTS_MEANS": ("Mean sentiment valence in each of 20 text segments", "valence mean per segment", "document", "documented"),
    }
    for name, (definition, unit, scope, status) in metadata_defs.items():
        is_feature = name in {"ARC_SEGMENTS_MEANS"}
        specs[name] = _spec(
            role="feature" if is_feature else "metadata",
            family="sentiment_arc" if is_feature else "metadata",
            definition=definition,
            unit=unit,
            scope=scope,
            language_dependence="English lexicon" if is_feature else "n/a (metadata)",
            implementation="FabulaNet VADER sentiment arc" if is_feature else "FabulaNet corpus metadata",
            confounders=(
                "Lexicon, sentence segmentation, segment size" if is_feature
                else ("Catalogue/edition metadata; meaning unresolved" if status == "unresolved" else "Catalogue/edition variation")
            ),
            definition_status=status,
            notes="" if is_feature else "Catalogue metadata, not a linguistic feature.",
        )

    specs["HURST"] = _spec(
        role="feature", family="sentiment_arc",
        definition="Hurst exponent of VADER sentiment arcs using adaptive filtering for detrending.",
        unit="exponent", language_dependence="English lexicon (VADER)",
        implementation="VADER sentence valence arc + adaptive-filter detrending (FabulaNet)",
        confounders="Sentiment lexicon, sentence segmentation, series length",
    )
    specs["APPENT"] = _spec(
        role="feature", family="sentiment_arc",
        definition="Approximate entropy of VADER sentence sentiment arcs per 2 sentences.",
        unit="entropy", language_dependence="English lexicon (VADER)",
        implementation="NeuroKit2 entropy_approximate(dimension=2, tolerance='sd') (FabulaNet)",
        confounders="Arc length, lexicon coverage, segment definitions",
    )
    specs["WORDCOUNT"] = _spec(
        role="feature", family="lexical_profile",
        definition="Number of words in the text.",
        unit="words", scope="document",
        implementation="FabulaNet NLTK tokenization word count",
        confounders="Tokenization, edition/paratext inclusion",
        eco_equivalent="lexical.token_count",
        mapping_status="conceptually_related_not_equivalent",
        notes="Similar construct but different tokenizer/token-count convention; not numerically interchangeable.",
    )
    specs["SENTENCE_LENGTH"] = _spec(
        role="feature", family="stylistic_control_and_rhythm",
        definition="Length of sentences measured in characters.",
        unit="characters/sentence", scope="document",
        implementation="FabulaNet NLTK sentence splitting and character-length average",
        confounders="Sentence segmentation, dialogue formatting, edition",
        eco_equivalent="sentence.length.mean",
        mapping_status="conceptually_related_not_equivalent",
        notes="Unit mismatch: FabulaNet uses characters; ECO uses word tokens.",
    )
    specs["BZIP_NEW"] = _spec(
        role="feature", family="compression_complexity",
        definition="Compressibility of sentiment arcs using bzip2 compression ratio.",
        unit="ratio", language_dependence="English lexicon (VADER)",
        implementation="bz2 compresslevel=9 over serialized sentiment arcs",
        confounders="Arc serialization, text length, sentence count",
    )
    specs["BZIP_TXT"] = _spec(
        role="feature", family="compression_complexity",
        definition="Compressibility ratio of the first 1500 sentences of the text using bzip2.",
        unit="ratio", implementation="bz2 compresslevel=9 on sentence text",
        confounders="Text length, encoding, tokenization, edition",
    )
    specs["MSTTR-100"] = _spec(
        role="feature", family="lexical_profile",
        definition="Mean Segmental Type-Token Ratio over 100-word segments.",
        unit="ratio", implementation="FabulaNet word tokenization and 100-word segment TTR",
        confounders="Tokenization, morphology, segment size",
        eco_equivalent="lexical.mattr",
        mapping_status="conceptually_related_not_equivalent",
        notes="Conceptually similar MATTR but window/tokenization and segmentation procedure differ (ECO default window is configurable).",
    )
    specs["AVG_WORDLENGTH"] = _spec(
        role="feature", family="lexical_profile",
        definition="Average word length in characters.",
        unit="characters/word", implementation="FabulaNet tokenization",
        confounders="Tokenization, punctuation handling, language",
    )
    specs["TTR_VERB"] = _spec(
        role="feature", family="lexical_profile",
        definition="Type-token ratio of verbs in the first 60,000 tokens.",
        unit="ratio", language_dependence="English POS tagging",
        implementation="spaCy small model POS tagging; first 60,000 tokens",
        confounders="POS model, token cap, morphology",
    )
    specs["TTR_NOUN"] = _spec(
        role="feature", family="lexical_profile",
        definition="Type-token ratio of nouns in the first 60,000 tokens.",
        unit="ratio", language_dependence="English POS tagging",
        implementation="spaCy small model POS tagging; first 60,000 tokens",
        confounders="POS model, token cap, morphology",
    )
    for col in ("BIGRAM_ENTROPY", "WORD_ENTROPY"):
        specs[col] = _spec(
            role="feature", family="lexical_profile",
            definition="Entropy of word or bigram distributions across the text (stopwords retained).",
            unit="bits", definition_status="documented",
            implementation="Stanford Literary Lab entropy procedure adapted by FabulaNet",
            confounders="Text length, tokenization, vocabulary/edition, spelling normalization",
            notes="Uppercase and lowercase entropy columns both exist; exact distinction between pairs is unresolved.",
        )
    for col in ("bigram_entropy", "word_entropy"):
        specs[col] = _spec(
            role="feature", family="lexical_profile",
            definition="Entropy of word or bigram distributions (lowercase column).",
            unit="bits", definition_status="unresolved",
            implementation="FabulaNet entropy output; relationship to uppercase pair not documented",
            confounders="Text length, tokenization, vocabulary/edition",
            notes="Duplicate-like naming with uppercase BIGRAM_ENTROPY/WORD_ENTROPY; distinction unresolved, so not used as interchangeable features.",
        )
    for col in ("FREQ_OF", "FREQ_THAT"):
        specs[col] = _spec(
            role="feature", family="lexical_profile",
            definition="Frequency-of-word feature; exact definition and denominator are not documented in corpus_description.md.",
            unit="unresolved", definition_status="unresolved",
            implementation="Unresolved FabulaNet output",
            confounders="Unresolved",
            notes="Explicitly unresolved; excluded from downstream comparisons.",
        )

    readability_docs = {
        "READABILITY_FLESCH_EASE": (
            "Flesch Reading Ease formula using average sentence length and syllable/word length.",
            "score", "readability.flesch_reading_ease",
        ),
        "READABILITY_FLESCH_GRADE": (
            "Flesch-Kincaid grade-level formula using sentence length and syllables per word.",
            "grade", "readability.flesch_kincaid_grade",
        ),
        "READABILITY_SMOG": (
            "SMOG index based on sentence count and polysyllabic words (3+ syllables).",
            "grade", "readability.smog_index",
        ),
        "READABILITY_ARI": (
            "Automated Readability Index based on characters/word and words/sentence.",
            "grade", "readability.automated_readability_index",
        ),
        "READABILITY_DALE_CHALL_NEW": (
            "1995 revised Dale-Chall score using average sentence length and difficult-word percentage.",
            "grade", "",
        ),
    }
    for col, (definition, unit, eco_equiv) in readability_docs.items():
        specs[col] = _spec(
            role="feature", family="readability",
            definition=definition, unit=unit, scope="document",
            language_dependence="English-only",
            implementation="FabulaNet readability implementation (NLTK/token heuristics)",
            confounders="Formula validity, syllable/word-list implementation, tokenization, short text, edition",
            eco_equivalent=eco_equiv,
            mapping_status="directly_comparable" if eco_equiv else "not_comparable",
            notes=(
                "Standard formula with same document scope; still compare implemented tokenization/syllable counts before treating values as identical."
                if eco_equiv else "No ECO v0.1 metric with this definition (ECO has no Dale-Chall metric)."
            ),
        )

    spacy_cols = [
        "SPACY_ADJ", "SPACY_NOUN", "SPACY_VERB", "SPACY_ADV", "SPACY_PRON", "SPACY_PUNCT",
        "SPACY_STOPS", "SPACY_SBJ", "SPACY_PASSIVE", "SPACY_NSUBJ", "SPACY_AUX",
        "SPACY_RELATIVE", "SPACY_NEGATION",
    ]
    spacy_label = {
        "SPACY_ADJ": "adjective", "SPACY_NOUN": "noun", "SPACY_VERB": "verb", "SPACY_ADV": "adverb",
        "SPACY_PRON": "pronoun", "SPACY_PUNCT": "punctuation mark", "SPACY_STOPS": "stopword",
        "SPACY_SBJ": "nominal subject", "SPACY_PASSIVE": "passive auxiliary", "SPACY_NSUBJ": "nominal subject",
        "SPACY_AUX": "auxiliary", "SPACY_RELATIVE": "relative-clause modifier", "SPACY_NEGATION": "negation modifier",
    }
    for col in spacy_cols:
        is_passive = col == "SPACY_PASSIVE"
        specs[col] = _spec(
            role="feature", family="syntax",
            definition=f"Raw frequency of spaCy {spacy_label[col]} tags in the text (not normalized by word count).",
            unit="count", scope="document", language_dependence="English spaCy model (en_core_web_sm)",
            implementation="spaCy small English model tag counts",
            confounders="Word count, parser/model version, genre, edition",
            eco_equivalent="syntax.passive_sentence_ratio" if is_passive else "",
            mapping_status="conceptually_related_not_equivalent" if is_passive else "not_comparable",
            notes=(
                "Raw auxiliary count vs ECO heuristic passive sentence ratio; different representation and unit."
                if is_passive else
                "ECO v0.1 has heuristic syntax rates, not parser POS tag counts; not interchangeable."
            ),
        )
    syntax_ratios = {
        "VERB_NOUN_RATIO": "Number of verbs divided by number of nouns.",
        "ADV_VERB_RATIO": "Number of adverbs divided by number of verbs.",
        "PERC_ACTIVE_VERBS": "Number of active verbs minus number of passive verbs.",
        "PASSIVE_ACTIVE_RATIO": "Number of passive verbs divided by number of active verbs.",
        "NOMINAL_VERB_RATIO": "Number of adjectives plus nouns divided by number of verbs.",
    }
    for col, definition in syntax_ratios.items():
        is_passive_ratio = col == "PASSIVE_ACTIVE_RATIO"
        specs[col] = _spec(
            role="feature", family="syntax",
            definition=definition, unit="ratio or count", scope="document",
            language_dependence="English spaCy model",
            implementation="spaCy small English model tag counts (FabulaNet)",
            confounders="Parser/model version, token count, genre",
            eco_equivalent="syntax.passive_sentence_ratio" if is_passive_ratio else "",
            mapping_status="conceptually_related_not_equivalent" if is_passive_ratio else "not_comparable",
            notes=(
                "Passive/active verb-tag ratio vs ECO heuristic passive sentence ratio; not equivalent."
                if is_passive_ratio else
                "No directly equivalent ECO v0.1 metric (ECO syntax family uses surface marker heuristics)."
            ),
        )

    sentiment_defs = {
        "MEAN_SENT": ("Mean VADER sentence sentiment across the text.", "valence mean"),
        "STD_SENT": ("Standard deviation of sentence sentiment across the text.", "valence sd"),
        "END_SENT": ("Mean sentiment of the final 10% of the text.", "valence mean"),
        "BEGINNING_SENT": ("Mean sentiment of the first 10% of the text.", "valence mean"),
        "DIFFERENCE_ENDING_TO_MEAN": ("Difference in mean sentiment between the main text and the last 10%.", "valence difference"),
        "HURST_SYUZHET": ("Hurst exponent of Syuzhet sentiment arcs.", "exponent"),
        "APPENT_SYUZHET": ("Approximate entropy of Syuzhet sentiment arcs.", "entropy"),
    }
    for col, (definition, unit) in sentiment_defs.items():
        specs[col] = _spec(
            role="feature", family="sentiment_arc",
            definition=definition, unit=unit, scope="document",
            language_dependence="English sentiment lexicon (VADER or Syuzhet)",
            implementation="Sentence sentiment arc + FabulaNet summary statistic",
            confounders="Lexicon coverage, sentence segmentation, arc length, edition",
            notes="FabulaNet sentiment/emotion construct absent from ECO v0.1 deterministic metrics.",
        )

    for col in ("self_model_ppl", "gpt2_ppl", "gpt2-xl_ppl"):
        specs[col] = _spec(
            role="feature", family="perplexity",
            definition=(
                "Perplexity from a self-trained small language model with controlled training corpus."
                if col == "self_model_ppl" else
                f"Language-model perplexity from {col.replace('_ppl', '').replace('-', ' ').upper()}."
            ),
            unit="perplexity", scope="document",
            implementation="FabulaNet language-model scoring (see corpus_description.md)",
            confounders="Model family/size, tokenization, text length, training-data leakage",
            notes="Model-based predictability measure; ECO v0.1 has no language-model features.",
        )

    for prefix in ["ang", "dis", "fea", "ant", "sur", "sad", "joy"]:
        for suffix in ("slopes", "skews", "kurtoses", "overall"):
            col = f"{prefix}_{suffix}"
            specs[col] = _spec(
                role="feature", family="emotion_arc",
                definition=(
                    f"Emotion-arc {prefix}/{suffix} summary from the linked FabulaNet EmotionArcs work; "
                    "exact formula is not defined in corpus_description.md."
                ),
                unit="unresolved", scope="document",
                language_dependence="English NRC emotion lexicon + embeddings",
                implementation="EmotionArcs pipeline (linked repository); formula unresolved here",
                confounders="Lexicon/embedding model, arc construction, segment size",
                definition_status="unresolved",
                notes="Explicitly unresolved definition; not used downstream.",
            )

    for col in ("mean_con", "std_con", "mean_val", "std_val", "mean_aro", "std_aro", "mean_dom", "std_dom"):
        specs[col] = _spec(
            role="feature", family="semantic_affect",
            definition=(
                f"Concreteness/VAD affect summary ({col}); not documented in corpus_description.md "
                "(dashboard code references concreteness and NRC-VAD lexicons, but paper wording is unresolved)."
            ),
            unit="unresolved", scope="document",
            language_dependence="English lexicon",
            implementation="Unresolved in corpus documentation; likely lexicon-based",
            confounders="Lexicon coverage, lemmatization, sentence segmentation",
            definition_status="unresolved",
            notes="Explicitly unresolved definition; not used downstream.",
        )
    return specs


def build_crosswalk_rows(dataset_columns: list[str]) -> list[dict[str, Any]]:
    fabula_specs = fabula_feature_specs()
    eco_defs = all_definitions()
    eco_to_fabula: dict[str, list[str]] = defaultdict(list)
    for fab_col, spec in fabula_specs.items():
        if spec.get("eco_equivalent"):
            eco_to_fabula[spec["eco_equivalent"]].append(fab_col)

    rows: list[dict[str, Any]] = []
    for col in dataset_columns:
        spec = fabula_specs.get(col)
        if spec is None:
            spec = _spec(
                role="feature", family="other",
                definition="Column present in the downloaded dataset but not documented in corpus_description.md.",
                unit="unresolved", definition_status="unresolved",
                implementation="Unresolved FabulaNet output",
                confounders="Unresolved",
                notes="Explicitly unresolved; do not infer from column name or use downstream.",
            )
        mapped = spec.get("eco_equivalent") or ""
        rows.append({
            "crosswalk_id": f"fabula:{col}",
            "system": "fabulanet",
            "feature_name": col,
            "role": spec["role"],
            "family": spec["family"],
            "definition": spec["definition"],
            "definition_status": spec["definition_status"],
            "unit": spec["unit"],
            "scope": spec["scope"],
            "language_dependence": spec["language_dependence"],
            "implementation": spec["implementation"],
            "known_confounders": spec["known_confounders"],
            "mapped_feature": mapped,
            "mapping_status": spec["mapping_status"] if spec["role"] == "feature" else "not_comparable",
            "comparable_for_analysis": bool(spec["comparable_for_analysis"] and spec["role"] == "feature"),
            "notes": spec["notes"] or (
                "Target/metadata field, not a linguistic feature." if spec["role"] != "feature" else ""
            ),
        })

    for definition in eco_defs:
        mapped_fabula = sorted(eco_to_fabula.get(definition.id, []))
        statuses = {
            fabula_specs[col]["mapping_status"]
            for col in mapped_fabula if col in fabula_specs
        }
        if "conceptually_related_not_equivalent" in statuses:
            status = "conceptually_related_not_equivalent"
        elif "directly_comparable" in statuses:
            status = "directly_comparable"
        else:
            status = "not_comparable"
        language = "language-independent"
        if definition.id.startswith("readability.") or definition.id.startswith("syntax."):
            language = "English-only (v0.1)"
        elif definition.id.startswith("repetition."):
            language = "English stopword list; partial for other languages"
        rows.append({
            "crosswalk_id": f"eco:{definition.id}",
            "system": "eco",
            "feature_name": definition.id,
            "role": "feature",
            "family": definition.construct,
            "definition": definition.description,
            "definition_status": "documented",
            "unit": definition.unit,
            "scope": definition.scope,
            "language_dependence": language,
            "implementation": f"ECO v0.1 deterministic analyzer: {definition.procedure}",
            "known_confounders": ", ".join(definition.confounders),
            "mapped_feature": ", ".join(mapped_fabula),
            "mapping_status": status,
            "comparable_for_analysis": status != "not_comparable" and bool(mapped_fabula),
            "notes": (
                f"FabulaNet counterpart(s): {', '.join(mapped_fabula)}. {definition.interpretation}"
                if mapped_fabula else
                "No FabulaNet equivalent documented in the published feature description; ECO-only construct."
            ),
        })
    return rows


CROSSWALK_FIELDS = [
    "crosswalk_id", "system", "feature_name", "role", "family", "definition",
    "definition_status", "unit", "scope", "language_dependence", "implementation",
    "known_confounders", "mapped_feature", "mapping_status", "comparable_for_analysis", "notes",
]
