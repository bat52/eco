"""Machine-readable metric definitions. Every result metric maps to one of these constructs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MetricDefinition:
    id: str
    version: str
    construct: str
    description: str
    procedure: str
    interpretation: str
    limitations: str
    scope: str
    unit: str
    confounders: tuple[str, ...] = ()
    length_sensitive: bool = False
    heuristic: bool = False


_DEFS: list[MetricDefinition] = [
    # Length and rhythm
    MetricDefinition(
        "sentence.count", "0.1", "text_length_and_rhythm",
        "Number of sentences detected by the rule-based splitter.",
        "Split paragraph text on sentence terminators, respecting common abbreviations and initials.",
        "Describes sample size and structural scale; not a quality judgement.",
        "Rule-based splitting can mis-handle unusual punctuation, fragments, or language-specific conventions.",
        "document|section|paragraph", "sentences", ("segmentation_rules",),
    ),
    MetricDefinition(
        "sentence.length.mean", "0.1", "text_length_and_rhythm",
        "Mean sentence length in tokens.",
        "Count tokens per sentence and take the arithmetic mean.",
        "Shows central tendency of sentence length; long or short sentences are not inherently better.",
        "Averages hide distribution shape and are affected by tokenization and dialogue conventions.",
        "document|section|paragraph", "tokens/sentence", ("segmentation_rules", "genre"),
    ),
    MetricDefinition(
        "sentence.length.median", "0.1", "text_length_and_rhythm",
        "Median sentence length in tokens.",
        "Take the 50th percentile of sentence token counts.",
        "Less sensitive to outliers than the mean; still a distribution summary, not quality.",
        "May hide multimodal distributions.",
        "document|section|paragraph", "tokens/sentence", ("segmentation_rules",),
    ),
    MetricDefinition(
        "sentence.length.stdev", "0.1", "text_length_and_rhythm",
        "Population standard deviation of sentence length in tokens.",
        "Compute the population standard deviation of sentence token counts.",
        "Indicates sentence-length spread at this scope; variation is descriptive, not intrinsically good.",
        "Unstable for very short samples; population vs sample convention affects values.",
        "document|section|paragraph", "tokens", ("short_samples",),
    ),
    MetricDefinition(
        "sentence.length.percentiles", "0.1", "text_length_and_rhythm",
        "Sentence-length distribution percentiles (p10, p25, p75, p90) in tokens.",
        "Use linear interpolation between ordered sentence token counts.",
        "Shows spread and tails without collapsing the distribution to one number.",
        "Small samples make percentiles jumpy.",
        "document|section|paragraph", "tokens", ("sample_size",),
    ),
    MetricDefinition(
        "sentence.length.histogram", "0.1", "text_length_and_rhythm",
        "Histogram of sentence lengths in token bins.",
        "Count sentences in bins: 0-5, 6-10, 11-15, 16-20, 21-25, 26-30, 31-40, 41+ tokens.",
        "Shows distribution shape and rhythm patterns rather than a single score.",
        "Fixed bins are coarse and segmentation-dependent.",
        "document|section|paragraph", "sentences", ("bin_choice", "segmentation_rules"),
    ),
    MetricDefinition(
        "sentence.length.cv", "0.1", "text_length_and_rhythm",
        "Coefficient of variation of sentence length (stddev / mean).",
        "Divide population standard deviation by mean sentence length.",
        "Relative variability descriptor; variation may be stylistic or accidental.",
        "Undefined or unstable when mean is zero or sample is tiny.",
        "document|section|paragraph", "ratio", ("short_samples", "outliers"),
    ),
    # Paragraph structure
    MetricDefinition(
        "paragraph.count", "0.1", "paragraph_structure",
        "Number of paragraphs in the scope.",
        "Count non-empty normalized paragraphs.",
        "Structural descriptor useful for interpreting other metrics.",
        "Formatting choices and dialogue conventions strongly affect paragraph counts.",
        "document|section|paragraph", "paragraphs", ("formatting",),
    ),
    MetricDefinition(
        "paragraph.sentence_count.mean", "0.1", "paragraph_structure",
        "Mean number of sentences per paragraph.",
        "Split each paragraph into sentences and average the counts.",
        "Describes paragraph-level pacing and grouping.",
        "Depends on segmentation and paragraph formatting.",
        "document|section|paragraph", "sentences/paragraph", ("segmentation_rules", "formatting"),
    ),
    MetricDefinition(
        "paragraph.word_count.mean", "0.1", "paragraph_structure",
        "Mean number of word tokens per paragraph.",
        "Tokenize each paragraph and average token counts.",
        "Describes paragraph length and visual density.",
        "Depends on tokenization, formatting, and genre conventions.",
        "document|section|paragraph", "tokens/paragraph", ("formatting", "genre"),
    ),
    MetricDefinition(
        "paragraph.dialogue_tagged_ratio", "0.1", "paragraph_structure",
        "Proportion of paragraphs beginning with a dialogue marker.",
        "Count paragraphs starting with quote marks or a dialogue dash, divided by paragraph count.",
        "Helps distinguish dialogue-heavy from narration-heavy formatting.",
        "Misses inline dialogue and relies on typographic conventions that vary by edition/language.",
        "document|section|paragraph", "ratio", ("typography", "language"),
    ),
    MetricDefinition(
        "dialogue.character_ratio", "0.1", "paragraph_structure",
        "Proportion of non-whitespace characters inside quoted spans.",
        "Measure characters matched by paired straight or curly quotes divided by non-whitespace characters.",
        "Approximates the balance of quoted speech and narration.",
        "Does not reliably capture single-quote dialogue, dashes, or unquoted speech.",
        "document|section|paragraph", "ratio", ("typography", "language"),
    ),
    # Lexical profile
    MetricDefinition(
        "lexical.token_count", "0.1", "lexical_variety",
        "Number of word tokens.",
        "Match Unicode word tokens, joining internal apostrophes and hyphens.",
        "Sample-size context for all lexical measures.",
        "Tokenization choices affect contractions, hyphenated compounds, and numbers.",
        "document|section|paragraph", "tokens", ("tokenization",),
    ),
    MetricDefinition(
        "lexical.type_count", "0.1", "lexical_variety",
        "Number of distinct word types (case-insensitive).",
        "Lowercase tokens and count unique forms.",
        "Basic vocabulary size descriptor.",
        "Sensitive to tokenization, spelling normalization, and text length.",
        "document|section|paragraph", "types", ("tokenization", "text_length"),
    ),
    MetricDefinition(
        "lexical.type_token_ratio", "0.1", "lexical_variety",
        "Type-token ratio (distinct types / total tokens).",
        "Divide type count by token count.",
        "Simple lexical diversity indicator, strongly confounded by length.",
        "Decreases mechanically as text length grows; not comparable across very different lengths.",
        "document|section|paragraph", "ratio", ("text_length",), length_sensitive=True,
    ),
    MetricDefinition(
        "lexical.mattr", "0.1", "lexical_variety",
        "Moving-average type-token ratio over a fixed token window.",
        "Average TTR across all sliding windows of mattr_window tokens; fall back to TTR with a warning if shorter.",
        "Length-controlled lexical diversity indicator within the configured window.",
        "Window size changes values; still sensitive to morphology and tokenization.",
        "document|section|paragraph", "ratio", ("window_size", "tokenization",), length_sensitive=False,
    ),
    MetricDefinition(
        "lexical.mtld", "0.1", "lexical_variety",
        "Measure of textual lexical diversity using a threshold TTR.",
        "Compute mean segmental TTR forward and backward at mtld_threshold and average the factors.",
        "Length-robust lexical diversity estimate, useful alongside MATTR.",
        "Unstable on short texts; sensitive to threshold, tokenization, and morphology.",
        "document|section|paragraph", "tokens/factor", ("text_length", "threshold", "tokenization"), length_sensitive=False,
    ),
    MetricDefinition(
        "lexical.hapax_ratio", "0.1", "lexical_variety",
        "Proportion of tokens that occur exactly once (hapax legomena / tokens).",
        "Count case-insensitive types occurring once and divide by total tokens.",
        "Evidence of vocabulary breadth and singleton use.",
        "Mechanically tied to length and vocabulary morphology; not a quality label.",
        "document|section|paragraph", "ratio", ("text_length", "tokenization"), length_sensitive=True, heuristic=False,
    ),
    # Repetition
    MetricDefinition(
        "repetition.repeated_content_word_types", "0.1", "repetition",
        "Number of distinct content-word types repeated at least twice.",
        "Remove stopwords (English list when language is English) and count types with frequency >= 2.",
        "Flags vocabulary recurrence for review; repetition may be rhetorical or thematic.",
        "Stopword coverage is incomplete outside English; does not distinguish intentional repetition.",
        "document|section|paragraph", "types", ("language", "stopword_list"),
    ),
    MetricDefinition(
        "repetition.top_content_words", "0.1", "repetition",
        "Most frequent repeated content words with counts and evidence.",
        "Sort repeated content-word frequencies by count then word; return the configured top list.",
        "Supports inspection of recurring motifs or accidental repetition.",
        "Frequency lists ignore context and can highlight character names or necessary terms.",
        "document|section|paragraph", "word-count list", ("language", "stopword_list", "names"),
    ),
    MetricDefinition(
        "repetition.repeated_ngram_types", "0.1", "repetition",
        "Number of repeated n-gram types (2 to 3 tokens by default) containing at least one content word.",
        "Count within-paragraph token n-grams across configured sizes; retain n-grams occurring at least ngram_min_count times.",
        "Candidate measure of phrase-level repetition for human review.",
        "Does not distinguish intentional refrain, dialogue tics, or genre convention; cross-paragraph repeats are included in counts.",
        "document|section|paragraph", "ngram types", ("ngram_size", "language", "stopword_list"),
    ),
    MetricDefinition(
        "repetition.top_ngrams", "0.1", "repetition",
        "Most frequent repeated n-grams with counts and evidence spans.",
        "Rank qualifying n-grams by descending count and return examples with first-occurrence evidence.",
        "Provides inspectable examples rather than an opaque repetition score.",
        "Frequency alone cannot judge whether repetition is purposeful.",
        "document|section|paragraph", "ngram-count list", ("ngram_size", "context"),
    ),
    MetricDefinition(
        "repetition.local_content_token_ratio", "0.1", "repetition",
        "Proportion of content tokens repeating within a local token window.",
        "Scan tokens left-to-right; a content token counts as locally repeated if the same type appeared within window_tokens positions.",
        "Local repetition diagnostic for accidental echo or deliberate anaphora.",
        "Window size and stopword coverage affect values; short texts produce noisy ratios.",
        "document|section|paragraph", "ratio", ("window_size", "language", "short_samples"),
    ),
    # Readability
    MetricDefinition(
        "readability.flesch_reading_ease", "0.1", "readability",
        "Flesch Reading Ease score (English heuristic).",
        "206.835 - 1.015*(words/sentences) - 84.6*(syllables/words), using a heuristic syllable counter.",
        "Approximate reading ease for English prose at the selected scope.",
        "Language-specific; syllable counter is heuristic; not a literary-quality measure; unstable on short texts.",
        "document|section|paragraph", "score", ("language", "syllable_heuristic", "sample_size"), heuristic=True,
    ),
    MetricDefinition(
        "readability.flesch_kincaid_grade", "0.1", "readability",
        "Flesch-Kincaid Grade Level (English heuristic).",
        "0.39*(words/sentences) + 11.8*(syllables/words) - 15.59.",
        "Approximate US school-grade readability estimate for comparison.",
        "Language-specific and syllable-heuristic dependent; not a quality judgement.",
        "document|section|paragraph", "grade", ("language", "syllable_heuristic", "sample_size"), heuristic=True,
    ),
    MetricDefinition(
        "readability.coleman_liau_index", "0.1", "readability",
        "Coleman-Liau Index based on characters per 100 words and sentences per 100 words.",
        "0.0588*L - 0.296*S - 15.8 where L is letters per 100 words and S is sentences per 100 words.",
        "Approximate grade-level readability indicator using character counts.",
        "English-calibrated; punctuation and tokenization conventions affect character counts; not quality.",
        "document|section|paragraph", "grade", ("language", "tokenization", "sample_size"), heuristic=True,
    ),
    MetricDefinition(
        "readability.automated_readability_index", "0.1", "readability",
        "Automated Readability Index (ARI).",
        "4.71*(characters/words) + 0.5*(words/sentences) - 21.43.",
        "Approximate grade-level readability indicator.",
        "English-calibrated; character counting choices matter; not a literary-quality measure.",
        "document|section|paragraph", "grade", ("language", "tokenization", "sample_size"), heuristic=True,
    ),
    MetricDefinition(
        "readability.smog_index", "0.1", "readability",
        "SMOG index (English heuristic).",
        "1.0430*sqrt(polysyllables*(30/sentences)) + 3.1291, using heuristic syllable counts.",
        "Approximate readability grade emphasizing polysyllabic words.",
        "Calibrated for longer passages (traditionally 30 sentences); unreliable on short texts; language-specific.",
        "document|section|paragraph", "grade", ("language", "syllable_heuristic", "sample_size"), heuristic=True,
    ),
    # Syntax heuristics
    MetricDefinition(
        "syntax.clause_marker_rate", "0.1", "syntactic_variety",
        "Clause-marker words per 100 tokens (English heuristic).",
        "Count coordinating and subordinating conjunction tokens from a fixed English list and divide by token count*100.",
        "Proxy for clause linkage density; not a parser-accurate clause count.",
        "Keyword list misses implicit clauses and non-English markers; heuristic diagnostic only.",
        "document|section|paragraph", "markers/100 tokens", ("language", "keyword_list"), heuristic=True,
    ),
    MetricDefinition(
        "syntax.subordinate_marker_rate", "0.1", "syntactic_variety",
        "Subordinating-marker words per 100 tokens (English heuristic).",
        "Count a fixed English subordinating-marker list per 100 tokens.",
        "Proxy for subordination density.",
        "Keyword matching cannot distinguish function or relative-clause use; heuristic only.",
        "document|section|paragraph", "markers/100 tokens", ("language", "keyword_list"), heuristic=True,
    ),
    MetricDefinition(
        "syntax.passive_sentence_ratio", "0.1", "syntactic_variety",
        "Proportion of sentences matching an English passive-like pattern.",
        "Count sentences matching a 'be/get + optional adverb + past-participle-like -ed/-en word' pattern and divide by sentence count.",
        "Screening diagnostic for passive-like constructions requiring human review.",
        "High false-positive and false-negative rate without a morphosyntactic parser; English-only.",
        "document|section|paragraph", "ratio", ("language", "heuristic", "parser_absence"), heuristic=True,
    ),
    MetricDefinition(
        "syntax.adverb_rate", "0.1", "syntactic_variety",
        "Adverb-like '-ly' words per 100 tokens (English heuristic).",
        "Count tokens longer than four letters ending in 'ly', excluding a small exception list, per 100 tokens.",
        "Screening proxy for adverb density.",
        "Suffix heuristic misclassifies adjectives/nouns and misses irregular adverbs; English-only.",
        "document|section|paragraph", "tokens/100 tokens", ("language", "heuristic"), heuristic=True,
    ),
    MetricDefinition(
        "syntax.sentence_opener_diversity", "0.1", "syntactic_variety",
        "Distinct sentence-opening word types divided by sentence count.",
        "Lowercase the first token of each sentence and compute unique openers / sentences.",
        "Descriptive indicator of opening-word variety, not a direct measure of syntax quality.",
        "Confounded by sentence count, names, and dialogue particles; heuristic only.",
        "document|section|paragraph", "ratio", ("sample_size", "segmentation_rules"), heuristic=True,
    ),
    MetricDefinition(
        "syntax.question_sentence_ratio", "0.1", "syntactic_variety",
        "Proportion of sentences that are questions.",
        "Count sentences whose terminal punctuation contains '?' divided by sentence count.",
        "Captures interrogative sentence mixture.",
        "Rhetorical questions and quoted questions may be attributed differently by segmentation.",
        "document|section|paragraph", "ratio", ("segmentation_rules",), heuristic=True,
    ),
    MetricDefinition(
        "syntax.exclamation_sentence_ratio", "0.1", "syntactic_variety",
        "Proportion of sentences with exclamation punctuation.",
        "Count sentences whose terminal punctuation contains '!' divided by sentence count.",
        "Captures exclamatory sentence mixture.",
        "Typographic convention and genre dependent; not a quality label.",
        "document|section|paragraph", "ratio", ("segmentation_rules", "genre"), heuristic=True,
    ),
    MetricDefinition(
        "syntax.comma_per_sentence", "0.1", "syntactic_variety",
        "Mean comma count per sentence.",
        "Count comma characters in the scope and divide by sentence count.",
        "Coarse punctuation-density proxy for sentence complexity.",
        "Punctuation conventions vary by language, dialogue style, and edition.",
        "document|section|paragraph", "commas/sentence", ("language", "edition", "segmentation_rules"), heuristic=True,
    ),

    # LAMP-inspired editorial diagnostics. These are candidate flags, not corrections.
    MetricDefinition("lamp.cliche_candidates", "0.1", "editorial_defects",
        "Sentences containing a phrase from ECO's conservative English cliche lexicon.",
        "Case-insensitive phrase matching against a versioned list; return sentence-level evidence.",
        "Candidate conventional phrasing for review; a familiar phrase may be deliberate or effective.",
        "Lexicon coverage is incomplete and culturally biased; matching does not establish poor writing.",
        "document|section|paragraph", "candidate sentences", ("language", "genre", "lexicon"), heuristic=True),
    MetricDefinition("lamp.redundancy_candidates", "0.1", "editorial_defects",
        "Adjacent sentence pairs with unusually high lexical overlap.",
        "Compare content-word sets for adjacent sentences in each paragraph using Jaccard similarity.",
        "Candidate repeated exposition or restatement; repetition can also create emphasis or rhythm.",
        "Lexical overlap misses semantic paraphrase and can flag intentional refrains and technical terms.",
        "document|section|paragraph", "candidate sentence pairs", ("language", "genre"), heuristic=True),
    MetricDefinition("lamp.purple_prose_candidates", "0.1", "editorial_defects",
        "Sentences containing dense modifier or intensifier clusters.",
        "Flag consecutive adjective/adverb-like modifiers or multiple intensifiers near modifiers.",
        "Candidate over-modification for review, not a judgement against vivid or ornate prose.",
        "POS is approximated with suffixes and a small lexicon; style and language affect false positives.",
        "document|section|paragraph", "candidate sentences", ("language", "genre", "heuristic_pos"), heuristic=True),
    MetricDefinition("lamp.sentence_structure_candidates", "0.1", "editorial_defects",
        "Unusually long sentences and likely fragments.",
        "Flag sentences over a fixed token threshold; preserve sentence-level evidence.",
        "Prompts review of sentence length and completeness; long sentences and fragments can be intentional.",
        "Thresholds are genre-sensitive and segmentation cannot reliably identify deliberate fragments.",
        "document|section|paragraph", "candidate sentences", ("genre", "segmentation_rules"), heuristic=True),
    MetricDefinition("lamp.vagueness_candidates", "0.1", "editorial_defects",
        "Sentences containing generic or low-specificity expressions.",
        "Match a conservative English list of vague placeholders and generic evaluative terms.",
        "Candidate opportunities for concrete detail; general language is sometimes appropriate.",
        "Specificity is contextual and cannot be inferred from a word list; dialogue may intentionally be vague.",
        "document|section|paragraph", "candidate sentences", ("language", "genre", "lexicon"), heuristic=True),
    MetricDefinition("lamp.awkward_phrasing_candidates", "0.1", "editorial_defects",
        "Sentences matching commonly non-idiomatic English constructions.",
        "Case-insensitive matching of explicit phrase patterns such as 'despite of'.",
        "Potential usage or collocation issues for review; patterns are not automatic corrections.",
        "English-only; dialect, quotation, historical usage, and context can make a match acceptable.",
        "document|section|paragraph", "candidate sentences", ("language", "dialect", "lexicon"), heuristic=True),
    MetricDefinition("lamp.tense_shift_candidates", "0.1", "editorial_defects",
        "Paragraphs with mixed simple-past and present-tense verb-form cues.",
        "Compare a small set of common English past/present verb cues within each paragraph.",
        "Prompts a manual continuity check; tense shifts can be grammatical and purposeful.",
        "No parser is used; dialogue, quotations, irregular verbs, and historical present create false positives.",
        "document|section|paragraph", "candidate paragraphs", ("language", "narrative_mode"), heuristic=True),
]

METRIC_DEFINITIONS: dict[str, MetricDefinition] = {definition.id: definition for definition in _DEFS}


def get_definition(metric_id: str) -> MetricDefinition:
    try:
        return METRIC_DEFINITIONS[metric_id]
    except KeyError as exc:
        raise KeyError(f"unknown metric id: {metric_id}") from exc


def all_definitions() -> list[MetricDefinition]:
    return list(_DEFS)
