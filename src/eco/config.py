"""Typed ECO configuration and canonical hashing."""

from __future__ import annotations

import hashlib
import json
import tomllib
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

ALL_ANALYZERS = ("sentence", "paragraph", "lexical", "repetition", "readability", "syntax", "lamp")
READABILITY_FORMULAS = (
    "flesch_reading_ease",
    "flesch_kincaid_grade",
    "coleman_liau_index",
    "automated_readability_index",
    "smog_index",
)


class ConfigError(ValueError):
    """Raised when configuration is missing or invalid."""


@dataclass(frozen=True)
class SegmentationConfig:
    sentence_splitter: str = "rule_based"
    split_chapters: bool = True


@dataclass(frozen=True)
class AnalysisConfig:
    enabled_analyzers: tuple[str, ...] = ALL_ANALYZERS
    excluded_metrics: tuple[str, ...] = ()


@dataclass(frozen=True)
class LexicalConfig:
    mattr_window: int = 50
    mtld_threshold: float = 0.72
    top_content_words: int = 20


@dataclass(frozen=True)
class RepetitionConfig:
    ngram_min: int = 2
    ngram_max: int = 3
    ngram_min_count: int = 2
    window_tokens: int = 30
    max_examples: int = 10


@dataclass(frozen=True)
class ReadabilityConfig:
    formulas: tuple[str, ...] = READABILITY_FORMULAS
    min_words: int = 30


@dataclass(frozen=True)
class ReportConfig:
    include_section_results: bool = True
    include_paragraph_results: bool = False


@dataclass(frozen=True)
class CompareConfig:
    protected_metrics: tuple[str, ...] = ()
    relative_tolerance: float = 0.05
    absolute_tolerance: float = 0.0


@dataclass(frozen=True)
class ProjectConfig:
    name: str = "untitled"
    title: str | None = None
    language: str | None = None


@dataclass(frozen=True)
class EcoConfig:
    project: ProjectConfig
    segmentation: SegmentationConfig = field(default_factory=SegmentationConfig)
    analysis: AnalysisConfig = field(default_factory=AnalysisConfig)
    lexical: LexicalConfig = field(default_factory=LexicalConfig)
    repetition: RepetitionConfig = field(default_factory=RepetitionConfig)
    readability: ReadabilityConfig = field(default_factory=ReadabilityConfig)
    report: ReportConfig = field(default_factory=ReportConfig)
    compare: CompareConfig = field(default_factory=CompareConfig)

    @property
    def language(self) -> str:
        if not self.project.language:
            raise ConfigError("project.language must be declared explicitly")
        return self.project.language

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        for section in ("segmentation", "analysis", "lexical", "repetition", "readability", "report", "compare"):
            for key, value in list(data[section].items()):
                if isinstance(value, tuple):
                    data[section][key] = list(value)
        return data

    def canonical_json(self) -> str:
        return json.dumps(self.to_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=False)

    def config_hash(self) -> str:
        return hashlib.sha256(self.canonical_json().encode("utf-8")).hexdigest()


def _as_tuple(value: Any, name: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, (list, tuple)) or not all(isinstance(v, str) for v in value):
        raise ConfigError(f"{name} must be a list of strings")
    return tuple(value)


def _section_int(section: dict[str, Any], key: str, default: int, minimum: int = 0) -> int:
    value = section.get(key, default)
    if not isinstance(value, int) or isinstance(value, bool) or value < minimum:
        raise ConfigError(f"expected integer >= {minimum} for {key}")
    return value


def _section_float(section: dict[str, Any], key: str, default: float) -> float:
    value = section.get(key, default)
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise ConfigError(f"expected number for {key}")
    return float(value)


def _section_bool(section: dict[str, Any], key: str, default: bool) -> bool:
    value = section.get(key, default)
    if not isinstance(value, bool):
        raise ConfigError(f"expected boolean for {key}")
    return value


def _unknown_keys(section: dict[str, Any], allowed: set[str], section_name: str) -> None:
    unknown = sorted(set(section) - allowed)
    if unknown:
        raise ConfigError(f"unknown key(s) in [{section_name}]: {', '.join(unknown)}")


def default_config(language: str, name: str = "untitled", title: str | None = None) -> EcoConfig:
    if not language:
        raise ConfigError("language must be declared explicitly")
    return EcoConfig(project=ProjectConfig(name=name, title=title, language=language))


def config_from_dict(data: dict[str, Any]) -> EcoConfig:
    if not isinstance(data, dict):
        raise ConfigError("configuration root must be a table")

    allowed_sections = {
        "project",
        "segmentation",
        "analysis",
        "lexical",
        "repetition",
        "readability",
        "report",
        "compare",
    }
    unknown_sections = sorted(set(data) - allowed_sections)
    if unknown_sections:
        raise ConfigError(f"unknown configuration section(s): {', '.join(unknown_sections)}")

    project_data = data.get("project", {})
    if not isinstance(project_data, dict):
        raise ConfigError("[project] must be a table")
    _unknown_keys(project_data, {"name", "title", "language"}, "project")
    if "language" not in project_data or not isinstance(project_data["language"], str) or not project_data["language"].strip():
        raise ConfigError("[project].language must be declared explicitly")
    project = ProjectConfig(
        name=str(project_data.get("name", "untitled")),
        title=project_data.get("title"),
        language=project_data["language"].strip(),
    )

    seg_data = data.get("segmentation", {})
    if not isinstance(seg_data, dict):
        raise ConfigError("[segmentation] must be a table")
    _unknown_keys(seg_data, {"sentence_splitter", "split_chapters"}, "segmentation")
    splitter = seg_data.get("sentence_splitter", "rule_based")
    if splitter != "rule_based":
        raise ConfigError("segmentation.sentence_splitter must be 'rule_based' in ECO v0.1")
    segmentation = SegmentationConfig(
        sentence_splitter=splitter,
        split_chapters=_section_bool(seg_data, "split_chapters", True),
    )

    analysis_data = data.get("analysis", {})
    if not isinstance(analysis_data, dict):
        raise ConfigError("[analysis] must be a table")
    _unknown_keys(analysis_data, {"enabled_analyzers", "excluded_metrics"}, "analysis")
    enabled = _as_tuple(analysis_data.get("enabled_analyzers", list(ALL_ANALYZERS)), "analysis.enabled_analyzers")
    if not enabled:
        raise ConfigError("analysis.enabled_analyzers must not be empty")
    unknown_analyzers = sorted(set(enabled) - set(ALL_ANALYZERS))
    if unknown_analyzers:
        raise ConfigError(f"unknown analyzer(s): {', '.join(unknown_analyzers)}")
    excluded = _as_tuple(analysis_data.get("excluded_metrics", []), "analysis.excluded_metrics")
    analysis = AnalysisConfig(enabled_analyzers=enabled, excluded_metrics=excluded)

    lexical_data = data.get("lexical", {})
    if not isinstance(lexical_data, dict):
        raise ConfigError("[lexical] must be a table")
    _unknown_keys(lexical_data, {"mattr_window", "mtld_threshold", "top_content_words"}, "lexical")
    threshold = _section_float(lexical_data, "mtld_threshold", 0.72)
    if not 0.0 < threshold < 1.0:
        raise ConfigError("lexical.mtld_threshold must be between 0 and 1")
    lexical = LexicalConfig(
        mattr_window=_section_int(lexical_data, "mattr_window", 50, minimum=2),
        mtld_threshold=threshold,
        top_content_words=_section_int(lexical_data, "top_content_words", 20, minimum=1),
    )

    rep_data = data.get("repetition", {})
    if not isinstance(rep_data, dict):
        raise ConfigError("[repetition] must be a table")
    _unknown_keys(
        rep_data,
        {"ngram_min", "ngram_max", "ngram_min_count", "window_tokens", "max_examples"},
        "repetition",
    )
    ngram_min = _section_int(rep_data, "ngram_min", 2, minimum=2)
    ngram_max = _section_int(rep_data, "ngram_max", 3, minimum=ngram_min)
    repetition = RepetitionConfig(
        ngram_min=ngram_min,
        ngram_max=ngram_max,
        ngram_min_count=_section_int(rep_data, "ngram_min_count", 2, minimum=2),
        window_tokens=_section_int(rep_data, "window_tokens", 30, minimum=1),
        max_examples=_section_int(rep_data, "max_examples", 10, minimum=1),
    )

    read_data = data.get("readability", {})
    if not isinstance(read_data, dict):
        raise ConfigError("[readability] must be a table")
    _unknown_keys(read_data, {"formulas", "min_words"}, "readability")
    formulas = _as_tuple(read_data.get("formulas", list(READABILITY_FORMULAS)), "readability.formulas")
    unknown_formulas = sorted(set(formulas) - set(READABILITY_FORMULAS))
    if unknown_formulas:
        raise ConfigError(f"unknown readability formula(s): {', '.join(unknown_formulas)}")
    readability = ReadabilityConfig(
        formulas=formulas,
        min_words=_section_int(read_data, "min_words", 30, minimum=1),
    )

    report_data = data.get("report", {})
    if not isinstance(report_data, dict):
        raise ConfigError("[report] must be a table")
    _unknown_keys(report_data, {"include_section_results", "include_paragraph_results"}, "report")
    report = ReportConfig(
        include_section_results=_section_bool(report_data, "include_section_results", True),
        include_paragraph_results=_section_bool(report_data, "include_paragraph_results", False),
    )

    compare_data = data.get("compare", {})
    if not isinstance(compare_data, dict):
        raise ConfigError("[compare] must be a table")
    _unknown_keys(compare_data, {"protected_metrics", "relative_tolerance", "absolute_tolerance"}, "compare")
    compare = CompareConfig(
        protected_metrics=_as_tuple(compare_data.get("protected_metrics", []), "compare.protected_metrics"),
        relative_tolerance=_section_float(compare_data, "relative_tolerance", 0.05),
        absolute_tolerance=_section_float(compare_data, "absolute_tolerance", 0.0),
    )
    if compare.relative_tolerance < 0 or compare.absolute_tolerance < 0:
        raise ConfigError("compare tolerances must be non-negative")

    return EcoConfig(
        project=project,
        segmentation=segmentation,
        analysis=analysis,
        lexical=lexical,
        repetition=repetition,
        readability=readability,
        report=report,
        compare=compare,
    )


def load_config(path: str | Path) -> EcoConfig:
    config_path = Path(path)
    if not config_path.exists():
        raise ConfigError(f"configuration file not found: {config_path}")
    try:
        data = tomllib.loads(config_path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        raise ConfigError(f"invalid TOML in {config_path}: {exc}") from exc
    return config_from_dict(data)


def render_toml(language: str = "en", name: str = "untitled", title: str | None = None) -> str:
    """Render a documented starter configuration file."""
    title_line = f'title = {json.dumps(title)}\n' if title else ""
    return f'''# ECO project configuration
[project]
name = {json.dumps(name)}
{title_line}language = {json.dumps(language)}

[segmentation]
sentence_splitter = "rule_based"
split_chapters = true

[analysis]
enabled_analyzers = {json.dumps(list(ALL_ANALYZERS))}
excluded_metrics = []

[lexical]
mattr_window = 50
mtld_threshold = 0.72
top_content_words = 20

[repetition]
ngram_min = 2
ngram_max = 3
ngram_min_count = 2
window_tokens = 30
max_examples = 10

[readability]
formulas = {json.dumps(list(READABILITY_FORMULAS))}
min_words = 30

[report]
include_section_results = true
include_paragraph_results = false

[compare]
protected_metrics = []
relative_tolerance = 0.05
absolute_tolerance = 0.0
'''
