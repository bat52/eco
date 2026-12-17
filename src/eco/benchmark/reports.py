"""Benchmark execution: grouped splits, rank correlation, pairwise accuracy, and error analysis."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .. import SCHEMA_VERSION, __version__
from ..analyzer import analyze_document
from ..config import EcoConfig, config_from_dict, load_config
from ..models.document import Document, Paragraph, Section
from ..storage.json import read_json, write_csv, write_json, write_text
from ..storage.manifest import sha256_file, utc_now_iso
from ..text.normalize import normalize_inline
from .metrics import pairwise_ranking_accuracy, spearman_rank_correlation
from .splits import check_no_leakage, make_splits
from ..util.simple_yaml import YAMLParseError, load_yaml


class BenchmarkError(ValueError):
    pass


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _rating_value(value: Any) -> float | int | None:
    if _is_number(value):
        return value
    if isinstance(value, dict) and _is_number(value.get("score")):
        return value["score"]
    return None


def _load_experiment_config(manifest: dict[str, Any], manifest_dir: Path) -> EcoConfig:
    if isinstance(manifest.get("config"), str):
        config_path = Path(manifest["config"])
        if not config_path.is_absolute():
            config_path = manifest_dir / config_path
        return load_config(config_path)
    language = manifest.get("language")
    if not isinstance(language, str) or not language.strip():
        raise BenchmarkError("benchmark manifest must declare language or reference a config file")
    data: dict[str, Any] = {
        "project": {"name": str(manifest.get("name", "benchmark")), "language": language.strip()}
    }
    for section in ("segmentation", "analysis", "lexical", "repetition", "readability", "report", "compare"):
        value = manifest.get(section)
        if isinstance(value, dict):
            data[section] = value
    try:
        return config_from_dict(data)
    except ValueError as exc:
        raise BenchmarkError(f"invalid benchmark configuration: {exc}") from exc


def _load_annotations(path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if not path.exists():
        raise BenchmarkError(f"annotation file not found: {path}")
    try:
        data = read_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        raise BenchmarkError(f"cannot read annotation file {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise BenchmarkError("annotation file root must be an object")
    passages = data.get("passages", [])
    preferences = data.get("preferences", [])
    if not isinstance(passages, list) or not isinstance(preferences, list):
        raise BenchmarkError("annotations must contain passages and preferences lists")
    seen: set[str] = set()
    validated: list[dict[str, Any]] = []
    for passage in passages:
        if not isinstance(passage, dict):
            raise BenchmarkError("each passage must be an object")
        passage_id = passage.get("id")
        if not isinstance(passage_id, str) or not passage_id:
            raise BenchmarkError("each passage requires a non-empty string id")
        if passage_id in seen:
            raise BenchmarkError(f"duplicate passage id: {passage_id}")
        seen.add(passage_id)
        if not isinstance(passage.get("text"), str):
            raise BenchmarkError(f"passage {passage_id} requires string text")
        validated.append(passage)
    for preference in preferences:
        if not isinstance(preference, dict):
            raise BenchmarkError("each preference must be an object")
        if preference.get("a") not in seen or preference.get("b") not in seen:
            raise BenchmarkError(f"preference references unknown passage: {preference}")
        if preference.get("preferred") not in {"a", "b", "tie"}:
            raise BenchmarkError(f"preference preferred must be 'a', 'b', or 'tie': {preference}")
    return validated, preferences


def _passage_document(passage: dict[str, Any], language: str) -> Document:
    paragraph = Paragraph(id="p0001", order=1, text=normalize_inline(passage["text"]))
    section = Section(id="s001", heading="", order=1, paragraphs=(paragraph,))
    return Document(
        id=passage["id"],
        title=str(passage.get("title") or passage["id"]),
        author=passage.get("author"),
        language=language,
        source=f"annotation:{passage['id']}",
        edition=None,
        license=None,
        provenance="benchmark annotation passage",
        sections=(section,),
        metadata={"genre": passage.get("genre"), "period": passage.get("period"), "variant": passage.get("variant")},
    )


def _analyze_passages(
    passages: list[dict[str, Any]],
    config: EcoConfig,
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    values: dict[str, dict[str, Any]] = {}
    warnings: list[str] = []
    for passage in passages:
        document = _passage_document(passage, config.language)
        analysis, analysis_warnings = analyze_document(document, config)
        values[passage["id"]] = {item.metric_id: item.value for item in analysis.metrics}
        for warning in analysis_warnings:
            message = f"{passage['id']}: {warning}"
            if message not in warnings:
                warnings.append(message)
    return values, warnings


def _correlations_for_subset(
    passages: list[dict[str, Any]],
    metric_values: dict[str, dict[str, Any]],
    metric_ids: list[str],
    targets: list[str],
) -> dict[str, dict[str, dict[str, Any]]]:
    result: dict[str, dict[str, dict[str, Any]]] = {}
    for target in targets:
        result[target] = {}
        for metric_id in metric_ids:
            xs: list[float] = []
            ys: list[float] = []
            for passage in passages:
                rating = _rating_value(passage.get("ratings", {}).get(target)) if isinstance(passage.get("ratings"), dict) else None
                value = metric_values.get(passage["id"], {}).get(metric_id)
                if rating is not None and _is_number(value):
                    xs.append(float(value))
                    ys.append(float(rating))
            entry: dict[str, Any] = {"n": len(xs), "rho": None}
            if len(xs) < 3:
                entry["warning"] = "fewer than 3 paired observations; correlation not reported"
            else:
                rho = spearman_rank_correlation(xs, ys)
                entry["rho"] = None if rho is None else round(rho, 6)
                if rho is None:
                    entry["warning"] = "constant values; correlation undefined"
            result[target][metric_id] = entry
    return result


def _subgroup_label(passage: dict[str, Any], field: str, metric_values: dict[str, dict[str, Any]]) -> str:
    if field == "length":
        token_count = metric_values.get(passage["id"], {}).get("lexical.token_count")
        if not _is_number(token_count):
            token_count = len(passage["text"].split())
        if token_count < 100:
            return "short (<100 tokens)"
        if token_count < 300:
            return "medium (100-299 tokens)"
        return "long (300+ tokens)"
    value = passage.get(field)
    if value is None and isinstance(passage.get("metadata"), dict):
        value = passage["metadata"].get(field)
    return str(value) if value not in (None, "") else "unknown"


def _metric_union(metric_values: dict[str, dict[str, Any]], requested: list[str] | None) -> list[str]:
    if requested:
        return list(requested)
    found: set[str] = set()
    for values in metric_values.values():
        found.update(values)
    return sorted(found)


def run_benchmark(manifest_path: str | Path, output_dir: str | Path, *, overwrite: bool = False) -> dict[str, Any]:
    manifest_file = Path(manifest_path)
    if not manifest_file.exists():
        raise BenchmarkError(f"benchmark manifest not found: {manifest_file}")
    try:
        manifest = load_yaml(manifest_file)
    except (YAMLParseError, OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise BenchmarkError(f"cannot parse benchmark manifest: {exc}") from exc
    if not isinstance(manifest, dict):
        raise BenchmarkError("benchmark manifest root must be a mapping")

    manifest_dir = manifest_file.parent
    config = _load_experiment_config(manifest, manifest_dir)
    annotations_ref = manifest.get("annotations")
    if not isinstance(annotations_ref, str) or not annotations_ref:
        raise BenchmarkError("benchmark manifest must specify annotations path")
    annotations_path = Path(annotations_ref)
    if not annotations_path.is_absolute():
        annotations_path = manifest_dir / annotations_path
    passages, preferences = _load_annotations(annotations_path)
    if not passages:
        raise BenchmarkError("benchmark annotations contain no passages")

    splits_config = manifest.get("splits") if isinstance(manifest.get("splits"), dict) else {}
    seed = splits_config.get("seed", 42)
    ratios = splits_config.get("ratios", [0.6, 0.2, 0.2])
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise BenchmarkError("splits.seed must be an integer")
    if not isinstance(ratios, list) or len(ratios) != 3 or not all(_is_number(r) and r >= 0 for r in ratios):
        raise BenchmarkError("splits.ratios must be a list of three non-negative numbers")
    if sum(ratios) <= 0:
        raise BenchmarkError("splits.ratios must have a positive sum")
    splits = make_splits(passages, ratios=tuple(float(r) for r in ratios), seed=seed)
    leakage_problems = check_no_leakage(splits)

    metric_values, analysis_warnings = _analyze_passages(passages, config)
    requested_metrics = manifest.get("metrics")
    if requested_metrics is not None and (
        not isinstance(requested_metrics, list) or not all(isinstance(m, str) for m in requested_metrics)
    ):
        raise BenchmarkError("metrics must be a list of metric ids")
    metric_ids = _metric_union(metric_values, requested_metrics)

    targets = manifest.get("targets")
    if targets is None:
        target_set: set[str] = set()
        for passage in passages:
            if isinstance(passage.get("ratings"), dict):
                target_set.update(passage["ratings"])
        targets = sorted(target_set)
    elif not isinstance(targets, list) or not all(isinstance(t, str) for t in targets):
        raise BenchmarkError("targets must be a list of dimension names")

    directions = manifest.get("metric_directions", {})
    if not isinstance(directions, dict):
        raise BenchmarkError("metric_directions must be a mapping")
    for metric_id, direction in directions.items():
        if direction not in {"higher", "lower"}:
            raise BenchmarkError(f"metric_directions[{metric_id!r}] must be 'higher' or 'lower'")

    warnings: list[str] = list(analysis_warnings)
    warnings.extend(f"leakage check: {problem}" for problem in leakage_problems)
    if len(passages) < 10:
        warnings.append(f"pilot sample is small ({len(passages)} passages); correlations are exploratory")
    if not preferences:
        warnings.append("no pairwise preferences supplied; pairwise comparison not evaluated")

    overall = _correlations_for_subset(passages, metric_values, metric_ids, targets)
    by_split = {
        split_name: _correlations_for_subset(split_passages, metric_values, metric_ids, targets)
        for split_name, split_passages in splits.items()
        if split_passages
    }

    pairwise: dict[str, dict[str, Any]] = {}
    missing_metrics: set[str] = set()
    for metric_id in metric_ids:
        all_pairs: list[tuple[float, float, str]] = []
        dim_pairs: dict[str, list[tuple[float, float, str]]] = {}
        for preference in preferences:
            a_values = metric_values.get(preference["a"], {})
            b_values = metric_values.get(preference["b"], {})
            if metric_id not in a_values or metric_id not in b_values:
                missing_metrics.add(metric_id)
                continue
            score_a, score_b = a_values[metric_id], b_values[metric_id]
            if not (_is_number(score_a) and _is_number(score_b)):
                continue
            direction = directions.get(metric_id, "higher")
            pair = (float(score_a), float(score_b), preference["preferred"])
            all_pairs.append(pair)
            dimension = str(preference.get("dimension", "overall"))
            dim_pairs.setdefault(dimension, []).append(pair)
        higher = directions.get(metric_id, "higher") != "lower"
        entry = pairwise_ranking_accuracy(all_pairs, higher_is_better=higher)
        entry["by_dimension"] = {
            dimension: pairwise_ranking_accuracy(pairs, higher_is_better=higher)
            for dimension, pairs in sorted(dim_pairs.items())
        }
        entry["direction"] = directions.get(metric_id, "higher")
        pairwise[metric_id] = entry
    for metric_id in sorted(missing_metrics):
        warnings.append(f"metric {metric_id} was unavailable for some preference passages")

    subgroup_fields = manifest.get("subgroups", ["genre", "period", "variant", "length"])
    if not isinstance(subgroup_fields, list) or not all(isinstance(field, str) for field in subgroup_fields):
        raise BenchmarkError("subgroups must be a list of passage metadata fields")
    subgroup_analysis: dict[str, Any] = {}
    for field in subgroup_fields:
        grouped: dict[str, list[dict[str, Any]]] = {}
        for passage in passages:
            label = _subgroup_label(passage, field, metric_values)
            grouped.setdefault(label, []).append(passage)
        subgroup_analysis[field] = {
            label: _correlations_for_subset(group, metric_values, metric_ids, targets)
            for label, group in sorted(grouped.items())
        }

    manifest_digest, _ = sha256_file(manifest_file)
    annotations_digest, _ = sha256_file(annotations_path)
    result: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "manifest": {
            "name": str(manifest.get("name", manifest_file.stem)),
            "description": str(manifest.get("description", "")),
            "eco_version": __version__,
            "generated_at": utc_now_iso(),
            "manifest_path": str(manifest_file),
            "manifest_hash": manifest_digest,
            "annotations_path": str(annotations_path),
            "annotations_hash": annotations_digest,
            "language": config.language,
            "config_hash": config.config_hash(),
            "split_seed": seed,
            "split_ratios": [float(r) for r in ratios],
        },
        "passage_count": len(passages),
        "split_sizes": {name: len(records) for name, records in splits.items()},
        "split_ids": {name: [record["id"] for record in records] for name, records in splits.items()},
        "leakage_problems": leakage_problems,
        "metric_ids": metric_ids,
        "targets": targets,
        "correlations": {"overall": overall, "by_split": by_split},
        "pairwise": pairwise,
        "subgroup_analysis": subgroup_analysis,
        "warnings": warnings,
        "notes": [
            "Correlations describe association with human labels on this pilot; they are not validation of literary quality.",
            "Deterministic metrics require an explicit score mapping before probability calibration; calibration helpers are provided in eco.benchmark.metrics.",
            "Goodreads or other popularity signals must be treated as reception data, not literary-quality ground truth.",
        ],
    }
    _write_benchmark_bundle(result, Path(output_dir), overwrite=overwrite)
    return result


def _format_number(value: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:.3f}"
    return str(value)


def render_benchmark_summary(result: dict[str, Any]) -> str:
    manifest = result["manifest"]
    lines = [
        "# ECO benchmark report",
        "",
        f"- Name: {manifest.get('name')}",
        f"- Generated (UTC): `{manifest.get('generated_at')}`",
        f"- ECO version: `{manifest.get('eco_version')}`",
        f"- Passages: {result['passage_count']}",
        f"- Annotation hash: `{manifest.get('annotations_hash')}`",
        f"- Manifest hash: `{manifest.get('manifest_hash')}`",
        f"- Configuration hash: `{manifest.get('config_hash')}`",
        f"- Split sizes: {json.dumps(result['split_sizes'], ensure_ascii=False, sort_keys=True)}",
        f"- Leakage problems: {len(result['leakage_problems'])}",
        "",
        "This report is diagnostic. It does not define a composite literary-quality score.",
        "",
    ]
    if result["warnings"]:
        lines.extend(["## Warnings", ""])
        lines.extend(f"- {warning}" for warning in result["warnings"])
        lines.append("")

    lines.extend(["## Rank correlations vs human ratings (overall)", ""])
    lines.extend(["| Dimension | Metric | n | Spearman rho | Note |", "|---|---|---:|---:|---|"])
    for target, metrics in result["correlations"]["overall"].items():
        for metric_id, entry in metrics.items():
            lines.append(
                f"| {target} | `{metric_id}` | {entry['n']} | {_format_number(entry.get('rho'))} | {entry.get('warning', '')} |"
            )
    lines.append("")

    lines.extend(["## Pairwise preference accuracy", ""])
    lines.extend(["| Metric | Direction | n | Accuracy |", "|---|---|---:|---:|"])
    for metric_id, entry in result["pairwise"].items():
        lines.append(
            f"| `{metric_id}` | {entry['direction']} | {entry['n']} | {_format_number(entry.get('accuracy'))} |"
        )
    lines.append("")

    lines.extend(["## Subgroup analysis", ""])
    for field, groups in result["subgroup_analysis"].items():
        lines.append(f"### {field}")
        lines.append("")
        lines.append(f"- Groups: {', '.join(groups) if groups else '(none)'}")
        lines.append("")
    lines.extend(["See `benchmark_report.json` for full split-level and subgroup correlations.", ""])
    return "\n".join(lines).rstrip() + "\n"


def _correlation_rows(result: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []

    def add_block(block: dict[str, Any], scope: str, split: str, subgroup_field: str, subgroup: str) -> None:
        for target, metrics in block.items():
            for metric_id, entry in metrics.items():
                rows.append(
                    {
                        "scope": scope,
                        "split": split,
                        "subgroup_field": subgroup_field,
                        "subgroup": subgroup,
                        "target": target,
                        "metric_id": metric_id,
                        "n": entry.get("n"),
                        "rho": entry.get("rho"),
                        "warning": entry.get("warning", ""),
                    }
                )

    add_block(result["correlations"]["overall"], "overall", "", "", "")
    for split_name, block in result["correlations"]["by_split"].items():
        add_block(block, "split", split_name, "", "")
    for field, groups in result["subgroup_analysis"].items():
        for label, block in groups.items():
            add_block(block, "subgroup", "", field, label)
    return rows


def _write_benchmark_bundle(result: dict[str, Any], output_dir: Path, *, overwrite: bool) -> None:
    if output_dir.exists() and not overwrite:
        raise FileExistsError(f"refusing to overwrite existing benchmark report directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json(output_dir / "benchmark_report.json", result, overwrite=overwrite)
    write_text(output_dir / "summary.md", render_benchmark_summary(result), overwrite=overwrite)
    write_csv(
        output_dir / "correlations.csv",
        _correlation_rows(result),
        ["scope", "split", "subgroup_field", "subgroup", "target", "metric_id", "n", "rho", "warning"],
        overwrite=overwrite,
    )
