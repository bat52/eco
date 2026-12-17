"""Book-level baseline evaluation with author-held-out validation (Phase 5A).

The evaluator fits only simple, interpretable baselines (train mean, metadata-only
ridge regression, metadata plus single feature families, and all ECO features)
and reports each target separately. It never creates a composite literary-quality
score and never substitutes reader reception for literary merit.
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from typing import Any, Callable

from .. import SCHEMA_VERSION, __version__
from ..storage.json import write_csv, write_json, write_text
from ..storage.manifest import utc_now_iso
from .dataset import TARGETS, DatasetError, _is_number, load_book_dataset
from .metrics import mean_absolute_error, spearman_rank_correlation
from .splits import check_no_leakage, make_splits

TARGET_TAXONOMY = {
    "literary_merit": "Independent human assessments under a documented rubric; never inferred from ratings or popularity.",
    "reader_reception": "Reader ratings/review-derived signals; noisy, audience-dependent reception data, not intrinsic merit.",
    "critical_recognition": "Curated critical assessment, scholarly reception, and awards with recorded provenance; not identical to intrinsic quality.",
}

MODEL_COMPARISON_FIELDS = [
    "target",
    "model",
    "split",
    "n",
    "spearman_rho",
    "rho_ci_lower",
    "rho_ci_upper",
    "mae",
    "mae_ci_lower",
    "mae_ci_upper",
    "pairwise_accuracy",
    "pairwise_ci_lower",
    "pairwise_ci_upper",
    "mean_residual",
    "n_features",
    "warning",
]

SUBGROUP_GROUP_FIELDS = [
    "genre",
    "period",
    "language",
    "translation",
    "length",
    "author",
]

SUBGROUP_FIELDS = [
    "target",
    "field",
    "subgroup",
    "n",
    "spearman_rho",
    "mae",
    "pairwise_accuracy",
    "warning",
]

PREDICTION_FIELDS = [
    "target",
    "model",
    "split",
    "record_id",
    "work_id",
    "edition_id",
    "title",
    "author",
    "genre",
    "period",
    "language",
    "y_true",
    "y_pred",
    "residual",
    "abs_error",
    "label_source",
    "label_collection_date",
]


class QualityEvaluationError(ValueError):
    pass


def _round(value: Any, digits: int = 6) -> Any:
    if isinstance(value, float):
        if math.isnan(value) or math.isinf(value):
            return None
        return round(value, digits)
    if isinstance(value, dict):
        return {key: _round(item, digits) for key, item in value.items()}
    if isinstance(value, list):
        return [_round(item, digits) for item in value]
    return value


def _feature_group(feature_name: str) -> str:
    name = feature_name
    if name.startswith("section."):
        name = name[len("section."):]
    if name.startswith("sentence."):
        return "stylistic_control_and_rhythm"
    if name.startswith(("paragraph.", "dialogue.")):
        return "paragraph_structure"
    if name.startswith("lexical."):
        return "lexical_profile"
    if name.startswith("repetition."):
        return "concision_and_redundancy"
    if name.startswith("readability."):
        return "readability"
    if name.startswith("syntax."):
        return "syntax"
    return "other"


def _metadata_features(record: dict[str, Any]) -> dict[str, float]:
    features: dict[str, float] = {}
    publication_year = record.get("publication_year")
    if _is_number(publication_year):
        features["meta.publication_year"] = float(publication_year)
    flags = record.get("flags") if isinstance(record.get("flags"), dict) else {}
    translated = bool(flags.get("translation")) or bool(record.get("translator")) or (
        "translation" in (record.get("comparability_flags") or [])
    )
    features["meta.is_translation"] = 1.0 if translated else 0.0
    for field_name in ("genre", "period", "language"):
        value = record.get(field_name)
        if isinstance(value, str) and value.strip():
            slug = " ".join(value.casefold().split()).replace(" ", "_")
            features[f"meta.{field_name}={slug}"] = 1.0
    return features


def _record_feature_dict(record: dict[str, Any]) -> dict[str, float]:
    combined: dict[str, float] = {}
    raw = record.get("features") if isinstance(record.get("features"), dict) else {}
    for feature, value in raw.items():
        if _is_number(value):
            combined[feature] = float(value)
    combined.update(_metadata_features(record))
    return combined


def _target_value(record: dict[str, Any], target: str) -> tuple[float | None, dict[str, Any]]:
    labels = record.get("labels") if isinstance(record.get("labels"), dict) else {}
    label = labels.get(target)
    if not isinstance(label, dict):
        return None, {}
    value = label.get("value")
    if not _is_number(value):
        return None, label
    if label.get("usable") is False:
        return None, label
    return float(value), label


def regression_pairwise_accuracy(y_true: list[float], y_pred: list[float]) -> float | None:
    pairs = 0
    score = 0.0
    for index_a in range(len(y_true)):
        for index_b in range(index_a + 1, len(y_true)):
            diff_true = y_true[index_a] - y_true[index_b]
            if diff_true == 0:
                continue
            pairs += 1
            diff_pred = y_pred[index_a] - y_pred[index_b]
            if diff_pred == 0:
                score += 0.5
            elif (diff_pred > 0) == (diff_true > 0):
                score += 1.0
    return (score / pairs) if pairs else None


def _regression_metrics(y_true: list[float], y_pred: list[float]) -> dict[str, Any]:
    n = len(y_true)
    if n == 0:
        return {
            "n": 0,
            "spearman_rho": None,
            "mae": None,
            "pairwise_accuracy": None,
            "mean_residual": None,
        }
    rho = spearman_rank_correlation(y_true, y_pred) if n >= 2 else None
    mae = mean_absolute_error(y_pred, y_true)
    mean_residual = sum(pred - true for pred, true in zip(y_pred, y_true)) / n
    return {
        "n": n,
        "spearman_rho": rho,
        "mae": mae,
        "pairwise_accuracy": regression_pairwise_accuracy(y_true, y_pred),
        "mean_residual": mean_residual,
    }


def _percentile(values: list[float], fraction: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    position = fraction * (len(ordered) - 1)
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    if lower == upper:
        return ordered[lower]
    weight = position - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def _bootstrap_cis(
    y_true: list[float],
    y_pred: list[float],
    *,
    seed: int,
    resamples: int,
) -> dict[str, Any]:
    n = len(y_true)
    if n < 2 or resamples <= 0:
        return {"resamples": 0, "valid_resamples": 0}
    rng = random.Random(seed)
    rho_values: list[float] = []
    mae_values: list[float] = []
    pair_values: list[float] = []
    for _ in range(resamples):
        indices = [rng.randrange(n) for _ in range(n)]
        sample_true = [y_true[index] for index in indices]
        sample_pred = [y_pred[index] for index in indices]
        rho = spearman_rank_correlation(sample_true, sample_pred)
        if rho is not None:
            rho_values.append(rho)
        mae = mean_absolute_error(sample_pred, sample_true)
        if mae is not None:
            mae_values.append(mae)
        pair = regression_pairwise_accuracy(sample_true, sample_pred)
        if pair is not None:
            pair_values.append(pair)
    return {
        "resamples": resamples,
        "valid_resamples": len(rho_values),
        "spearman_rho_ci": [_percentile(rho_values, 0.025), _percentile(rho_values, 0.975)]
        if rho_values else [None, None],
        "mae_ci": [_percentile(mae_values, 0.025), _percentile(mae_values, 0.975)]
        if mae_values else [None, None],
        "pairwise_accuracy_ci": [_percentile(pair_values, 0.025), _percentile(pair_values, 0.975)]
        if pair_values else [None, None],
    }


def _solve_linear_system(matrix: list[list[float]], vector: list[float]) -> list[float] | None:
    size = len(vector)
    if size == 0:
        return []
    augmented = [row[:] + [vector[index]] for index, row in enumerate(matrix)]
    for column in range(size):
        pivot_row = max(range(column, size), key=lambda row: abs(augmented[row][column]))
        if abs(augmented[pivot_row][column]) < 1e-12:
            return None
        if pivot_row != column:
            augmented[column], augmented[pivot_row] = augmented[pivot_row], augmented[column]
        pivot = augmented[column][column]
        for row in range(column + 1, size):
            factor = augmented[row][column] / pivot
            if factor == 0:
                continue
            for item in range(column, size + 1):
                augmented[row][item] -= factor * augmented[column][item]
    solution = [0.0] * size
    for row in range(size - 1, -1, -1):
        total = augmented[row][size]
        for column in range(row + 1, size):
            total -= augmented[row][column] * solution[column]
        solution[row] = total / augmented[row][row]
    return solution


def _raw_feature_value(row: dict[str, float], column: str) -> float | None:
    if column in row:
        return row[column]
    # Absent metadata category indicators are true zeros, not missing values.
    if column.startswith("meta.") and "=" in column:
        return 0.0
    return None


class RidgeModel:
    def __init__(self, alpha: float = 1.0) -> None:
        self.alpha = alpha
        self.columns: list[str] = []
        self.means: dict[str, float] = {}
        self.stds: dict[str, float] = {}
        self.weights: list[float] = []
        self.intercept = 0.0

    def fit(self, feature_rows: list[dict[str, float]], targets: list[float]) -> None:
        if not targets:
            raise QualityEvaluationError("cannot fit a model without training targets")
        self.intercept = sum(targets) / len(targets)
        candidate_columns = sorted({key for row in feature_rows for key in row})
        means: dict[str, float] = {}
        stds: dict[str, float] = {}
        active: list[str] = []
        for column in candidate_columns:
            values = [_raw_feature_value(row, column) for row in feature_rows]
            present = [value for value in values if value is not None]
            if not present:
                continue
            mean = sum(present) / len(present)
            variance = sum((value - mean) ** 2 for value in present) / len(present)
            std = variance ** 0.5
            if std <= 1e-12:
                continue
            active.append(column)
            means[column] = mean
            stds[column] = std
        self.columns = active
        self.means = means
        self.stds = stds
        if not active:
            self.weights = []
            return
        n_rows = len(feature_rows)
        n_cols = len(active)
        design: list[list[float]] = []
        for row in feature_rows:
            design_row: list[float] = []
            for column in active:
                raw_value = _raw_feature_value(row, column)
                if raw_value is None:
                    design_row.append(0.0)
                else:
                    design_row.append((raw_value - means[column]) / stds[column])
            design.append(design_row)
        centered_y = [target - self.intercept for target in targets]
        gram = [[0.0] * n_cols for _ in range(n_cols)]
        rhs = [0.0] * n_cols
        for row_index in range(n_rows):
            row = design[row_index]
            y_value = centered_y[row_index]
            for col_a in range(n_cols):
                value_a = row[col_a]
                if value_a == 0.0:
                    continue
                rhs[col_a] += value_a * y_value
                for col_b in range(col_a, n_cols):
                    gram[col_a][col_b] += value_a * row[col_b]
        for col_a in range(n_cols):
            for col_b in range(col_a):
                gram[col_a][col_b] = gram[col_b][col_a]
            gram[col_a][col_a] += self.alpha
        solution = _solve_linear_system(gram, rhs)
        if solution is None:
            # Increase regularization once for degenerate small-sample designs.
            for col_a in range(n_cols):
                gram[col_a][col_a] += self.alpha + 1e-6
            solution = _solve_linear_system(gram, rhs)
        if solution is None:
            raise QualityEvaluationError("ridge regression failed due to a singular design matrix")
        self.weights = solution

    def predict(self, feature_rows: list[dict[str, float]]) -> list[float]:
        predictions: list[float] = []
        for row in feature_rows:
            value = self.intercept
            for column, weight in zip(self.columns, self.weights):
                raw_value = _raw_feature_value(row, column)
                if raw_value is not None:
                    value += weight * ((raw_value - self.means[column]) / self.stds[column])
            predictions.append(value)
        return predictions


def _select_feature(
    name: str,
    model_kind: str,
    family: str | None,
) -> bool:
    is_meta = name.startswith("meta.")
    if model_kind == "metadata_only":
        return is_meta
    if model_kind == "eco_features_only":
        return not is_meta
    if model_kind == "metadata_plus_eco":
        return True
    if model_kind == "metadata_plus_family":
        return is_meta or (not is_meta and _feature_group(name) == family)
    return False


def _rows_for_model(
    records: list[dict[str, Any]],
    model_kind: str,
    family: str | None,
) -> list[dict[str, float]]:
    rows: list[dict[str, float]] = []
    for record in records:
        combined = _record_feature_dict(record)
        rows.append({
            key: value for key, value in combined.items()
            if _select_feature(key, model_kind, family)
        })
    return rows


def _model_specs(groups: list[str]) -> list[dict[str, Any]]:
    specs: list[dict[str, Any]] = [
        {"name": "naive_mean", "kind": "naive_mean", "family": None, "description": "Training mean target."},
        {
            "name": "metadata_only",
            "kind": "metadata_only",
            "family": None,
            "description": "Ridge fit on catalogue metadata only (year, period, genre, language, translation).",
        },
    ]
    for group in groups:
        specs.append({
            "name": f"metadata_plus_{group}",
            "kind": "metadata_plus_family",
            "family": group,
            "description": f"Ridge fit on metadata plus the {group} ECO feature family.",
        })
    specs.extend([
        {
            "name": "eco_features_only",
            "kind": "eco_features_only",
            "family": None,
            "description": "Ridge fit on deterministic ECO features only.",
        },
        {
            "name": "metadata_plus_eco",
            "kind": "metadata_plus_eco",
            "family": None,
            "description": "Ridge fit on metadata plus all ECO features.",
        },
    ])
    return specs


def _evaluate_model_on_split(
    train_records: list[dict[str, Any]],
    split_records: list[dict[str, Any]],
    target: str,
    spec: dict[str, Any],
    alpha: float,
    *,
    seed: int,
    bootstrap_resamples: int,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    train_rows = _rows_for_model(train_records, spec["kind"], spec["family"])
    train_targets = [value for value in (_target_value(record, target)[0] for record in train_records) if value is not None]
    split_rows = _rows_for_model(split_records, spec["kind"], spec["family"])
    split_targets = [value for value in (_target_value(record, target)[0] for record in split_records) if value is not None]
    if not train_targets:
        return {
            "n": len(split_targets),
            "spearman_rho": None,
            "mae": None,
            "pairwise_accuracy": None,
            "mean_residual": None,
            "n_features": 0,
            "warning": "no labeled training records",
        }, []
    if spec["kind"] == "naive_mean":
        mean_target = sum(train_targets) / len(train_targets)
        predictions = [mean_target for _ in split_targets]
        feature_columns: list[str] = []
    else:
        model = RidgeModel(alpha=alpha)
        model.fit(train_rows, train_targets)
        predictions = model.predict(split_rows)
        feature_columns = list(model.columns)
    metrics = _regression_metrics(split_targets, predictions)
    metrics["n_features"] = len(feature_columns)
    if len(feature_columns) > len(train_records):
        metrics["warning"] = (
            f"{len(feature_columns)} features exceed {len(train_records)} training records; "
            "ridge regularization used and results are exploratory"
        )
    elif len(split_targets) < 5:
        metrics["warning"] = f"small evaluation split ({len(split_targets)} records)"
    else:
        metrics["warning"] = ""
    metrics["feature_columns"] = feature_columns
    cis = _bootstrap_cis(split_targets, predictions, seed=seed, resamples=bootstrap_resamples)
    metrics["bootstrap"] = cis
    metrics["spearman_rho_ci"] = cis.get("spearman_rho_ci", [None, None])
    metrics["mae_ci"] = cis.get("mae_ci", [None, None])
    metrics["pairwise_accuracy_ci"] = cis.get("pairwise_accuracy_ci", [None, None])
    predictions_by_record: list[dict[str, Any]] = []
    for record, y_true, y_pred in zip(split_records, split_targets, predictions):
        label = _target_value(record, target)[1]
        predictions_by_record.append({
            "record": record,
            "y_true": y_true,
            "y_pred": y_pred,
            "label": label,
        })
    return metrics, predictions_by_record


def _summary_metric_rows(
    target: str,
    split_name: str,
    model_name: str,
    metrics: dict[str, Any] | None,
) -> dict[str, Any]:
    if not metrics:
        return {
            "target": target,
            "model": model_name,
            "split": split_name,
            "n": 0,
            "warning": "split unavailable",
        }
    rho_ci = metrics.get("spearman_rho_ci") or [None, None]
    mae_ci = metrics.get("mae_ci") or [None, None]
    pair_ci = metrics.get("pairwise_accuracy_ci") or [None, None]
    return {
        "target": target,
        "model": model_name,
        "split": split_name,
        "n": metrics.get("n", 0),
        "spearman_rho": metrics.get("spearman_rho"),
        "rho_ci_lower": rho_ci[0] if len(rho_ci) > 0 else None,
        "rho_ci_upper": rho_ci[1] if len(rho_ci) > 1 else None,
        "mae": metrics.get("mae"),
        "mae_ci_lower": mae_ci[0] if len(mae_ci) > 0 else None,
        "mae_ci_upper": mae_ci[1] if len(mae_ci) > 1 else None,
        "pairwise_accuracy": metrics.get("pairwise_accuracy"),
        "pairwise_ci_lower": pair_ci[0] if len(pair_ci) > 0 else None,
        "pairwise_ci_upper": pair_ci[1] if len(pair_ci) > 1 else None,
        "mean_residual": metrics.get("mean_residual"),
        "n_features": metrics.get("n_features", 0),
        "warning": metrics.get("warning", ""),
    }


def _subgroup_key(record: dict[str, Any], field_name: str) -> str:
    if field_name == "translation":
        flags = record.get("flags") if isinstance(record.get("flags"), dict) else {}
        if flags.get("translation") or record.get("translator") or "translation" in (record.get("comparability_flags") or []):
            return "translation"
        return "non_translation"
    if field_name == "length":
        word_count = record.get("word_count")
        if not _is_number(word_count):
            return "unknown"
        if word_count < 3000:
            return "short (<3000)"
        if word_count < 15000:
            return "medium (3000-14999)"
        return "long (15000+)"
    value = record.get(field_name)
    return str(value) if value not in (None, "") else "unknown"


def _subgroup_analysis(
    target: str,
    predictions: list[dict[str, Any]],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    analysis: dict[str, Any] = {}
    rows: list[dict[str, Any]] = []
    for field_name in SUBGROUP_GROUP_FIELDS:
        groups: dict[str, list[dict[str, Any]]] = {}
        for item in predictions:
            key = _subgroup_key(item["record"], field_name)
            groups.setdefault(key, []).append(item)
        analysis[field_name] = {}
        for key in sorted(groups):
            items = groups[key]
            metrics = _regression_metrics(
                [item["y_true"] for item in items],
                [item["y_pred"] for item in items],
            )
            entry = _round({
                "n": metrics["n"],
                "spearman_rho": metrics["spearman_rho"],
                "mae": metrics["mae"],
                "pairwise_accuracy": metrics["pairwise_accuracy"],
                "warning": "fewer than 3 records; subgroup metrics are descriptive only"
                if metrics["n"] < 3 else "",
            })
            analysis[field_name][key] = entry
            rows.append({
                "target": target,
                "field": field_name,
                "subgroup": key,
                **entry,
            })
    return analysis, rows


def _label_summary(records: list[dict[str, Any]], target: str) -> dict[str, Any]:
    sources: dict[str, int] = {}
    collection_dates: set[str] = set()
    labeled = 0
    usable = 0
    confidences: list[float] = []
    for record in records:
        if record.get("excluded"):
            continue
        label = (record.get("labels") or {}).get(target)
        if not isinstance(label, dict) or not _is_number(label.get("value")):
            continue
        labeled += 1
        if label.get("usable") is False:
            continue
        usable += 1
        source = str(label.get("source") or "unknown")
        sources[source] = sources.get(source, 0) + 1
        if isinstance(label.get("collection_date"), str):
            collection_dates.add(label["collection_date"])
        if _is_number(label.get("confidence")):
            confidences.append(float(label["confidence"]))
    return {
        "labeled_records": labeled,
        "usable_labeled_records": usable,
        "sources": dict(sorted(sources.items())),
        "collection_dates": sorted(collection_dates),
        "mean_confidence": (sum(confidences) / len(confidences)) if confidences else None,
    }


def _evaluate_target(
    records: list[dict[str, Any]],
    target: str,
    *,
    seed: int,
    ratios: tuple[float, float, float],
    alpha: float,
    bootstrap_resamples: int,
    groups: list[str],
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    warnings: list[str] = []
    label_summary = _label_summary(records, target)
    eligible = [
        record for record in records
        if not record.get("excluded") and _target_value(record, target)[0] is not None
    ]
    if label_summary["labeled_records"] != label_summary["usable_labeled_records"]:
        warnings.append(
            f"{label_summary['labeled_records'] - label_summary['usable_labeled_records']} "
            "labeled record(s) marked unusable or lacking usable provenance were skipped"
        )
    if not eligible:
        warnings.append(f"no usable numeric labels for target {target}; no models fitted")
        return {
            "label_summary": _round(label_summary),
            "split": {"sizes": {}, "ids": {}, "authors": {}, "leakage_problems": []},
            "models": {},
            "comparison_to_metadata_only": {},
            "comparison_to_naive_mean": {},
            "primary_model": None,
            "subgroup_analysis": {},
            "failure_cases": [],
            "warnings": warnings,
        }, [], [], []
    if len(eligible) < 10:
        warnings.append(
            f"small labeled sample ({len(eligible)} records); baseline metrics are exploratory"
        )
    splits = make_splits(eligible, ratios=ratios, seed=seed)
    leakage_problems = check_no_leakage(splits)
    for problem in leakage_problems:
        warnings.append(f"leakage check: {problem}")
    split_summary = {
        "sizes": {name: len(items) for name, items in splits.items()},
        "ids": {name: [record["record_id"] for record in items] for name, items in splits.items()},
        "authors": {
            name: sorted({str(record.get("author")) for record in items if record.get("author")})
            for name, items in splits.items()
        },
        "leakage_problems": leakage_problems,
    }
    train_records = splits.get("train", [])
    validation_records = splits.get("validation", [])
    test_records = splits.get("test", [])
    if not train_records:
        warnings.append("training split is empty; models cannot be fitted")
    if not test_records:
        warnings.append("test split is empty; held-out metrics cannot be reported")
    if test_records and len(test_records) < 5:
        warnings.append(f"held-out test split has only {len(test_records)} record(s)")

    model_reports: dict[str, Any] = {}
    primary_predictions: list[dict[str, Any]] = []
    primary_model_name: str | None = None
    prediction_rows: list[dict[str, Any]] = []
    comparison_rows: list[dict[str, Any]] = []

    specs = _model_specs(groups)
    for spec in specs:
        entry: dict[str, Any] = {
            "description": spec["description"],
            "kind": spec["kind"],
            "n_train": len(train_records),
        }
        validation_metrics = None
        test_metrics = None
        test_predictions: list[dict[str, Any]] = []
        if train_records:
            if validation_records:
                validation_metrics, _ = _evaluate_model_on_split(
                    train_records, validation_records, target, spec, alpha,
                    seed=seed, bootstrap_resamples=bootstrap_resamples,
                )
            if test_records:
                test_metrics, test_predictions = _evaluate_model_on_split(
                    train_records, test_records, target, spec, alpha,
                    seed=seed, bootstrap_resamples=bootstrap_resamples,
                )
        entry["validation"] = _round(validation_metrics) if validation_metrics else None
        entry["test"] = _round(test_metrics) if test_metrics else None
        model_reports[spec["name"]] = entry

    # Primary held-out model: metadata + all ECO features when available, else metadata only.
    preferred = model_reports.get("metadata_plus_eco")
    if preferred and preferred.get("test") and preferred["test"].get("n_features", 0) > 0:
        primary_model_name = "metadata_plus_eco"
    elif model_reports.get("metadata_only", {}).get("test"):
        primary_model_name = "metadata_only"

    comparison_rows = []
    for model_name, entry in model_reports.items():
        for split_name in ("validation", "test"):
            comparison_rows.append(
                _summary_metric_rows(target, split_name, model_name, entry.get(split_name))
            )

    if primary_model_name:
        spec = next(item for item in specs if item["name"] == primary_model_name)
        if test_records:
            _, primary_predictions = _evaluate_model_on_split(
                train_records, test_records, target, spec, alpha,
                seed=seed, bootstrap_resamples=0,
            )
        for item in primary_predictions:
            record = item["record"]
            residual = item["y_pred"] - item["y_true"]
            prediction_rows.append({
                "target": target,
                "model": primary_model_name,
                "split": "test",
                "record_id": record.get("record_id"),
                "work_id": record.get("work_id"),
                "edition_id": record.get("edition_id"),
                "title": record.get("title"),
                "author": record.get("author"),
                "genre": record.get("genre"),
                "period": record.get("period"),
                "language": record.get("language"),
                "y_true": _round(item["y_true"]),
                "y_pred": _round(item["y_pred"]),
                "residual": _round(residual),
                "abs_error": _round(abs(residual)),
                "label_source": item["label"].get("source"),
                "label_collection_date": item["label"].get("collection_date"),
            })

    comparison_to_metadata: dict[str, Any] = {}
    comparison_to_naive: dict[str, Any] = {}
    metadata_test = (model_reports.get("metadata_only") or {}).get("test") or {}
    naive_test = (model_reports.get("naive_mean") or {}).get("test") or {}
    for model_name, entry in model_reports.items():
        test_metrics = entry.get("test") or {}
        if test_metrics.get("spearman_rho") is not None and metadata_test.get("spearman_rho") is not None:
            comparison_to_metadata[model_name] = {
                "delta_spearman_rho": _round(test_metrics["spearman_rho"] - metadata_test["spearman_rho"])
            }
            if test_metrics.get("mae") is not None and metadata_test.get("mae") is not None:
                comparison_to_metadata[model_name]["delta_mae"] = _round(
                    test_metrics["mae"] - metadata_test["mae"]
                )
        if test_metrics.get("spearman_rho") is not None and naive_test.get("spearman_rho") is not None:
            comparison_to_naive[model_name] = {
                "delta_spearman_rho": _round(test_metrics["spearman_rho"] - naive_test["spearman_rho"])
            }
            if test_metrics.get("mae") is not None and naive_test.get("mae") is not None:
                comparison_to_naive[model_name]["delta_mae"] = _round(
                    test_metrics["mae"] - naive_test["mae"]
                )

    subgroup_summary, subgroup_rows = _subgroup_analysis(target, primary_predictions)
    failure_cases = sorted(
        prediction_rows,
        key=lambda row: (-(row.get("abs_error") or 0.0), str(row.get("record_id"))),
    )[:10]
    result = {
        "label_summary": _round(label_summary),
        "split": split_summary,
        "models": _round(model_reports),
        "primary_model": primary_model_name,
        "comparison_to_metadata_only": comparison_to_metadata,
        "comparison_to_naive_mean": comparison_to_naive,
        "subgroup_analysis": _round(subgroup_summary),
        "failure_cases": failure_cases,
        "warnings": warnings,
    }
    return result, comparison_rows, subgroup_rows, prediction_rows


def render_evaluation_summary(result: dict[str, Any]) -> str:
    manifest = result["manifest"]
    lines = [
        "# ECO book-level quality baseline evaluation",
        "",
        f"- Generated (UTC): `{manifest['generated_at']}`",
        f"- ECO version: `{manifest['eco_version']}`",
        f"- Dataset feature table: `{manifest['dataset_path']}`",
        f"- Dataset hash: `{manifest['dataset_sha256']}`",
        f"- Split seed: {manifest['split_seed']}",
        f"- Split ratios (train/validation/test): {manifest['split_ratios']}",
        f"- Ridge alpha: {manifest['ridge_alpha']}",
        f"- Targets: {', '.join(result['targets'].keys())}",
        "",
        "These are exploratory, dimension-specific baselines. This report does not define a "
        "composite literary-quality score, and reader reception is not substituted for literary merit.",
        "",
    ]
    if result.get("warnings"):
        lines.extend(["## Warnings", ""])
        lines.extend(f"- {warning}" for warning in result["warnings"])
        lines.append("")
    for target, block in result["targets"].items():
        lines.extend([f"## Target: {target}", "", TARGET_TAXONOMY[target], ""])
        label_summary = block["label_summary"]
        lines.append(
            f"- Labeled/usable records: {label_summary['labeled_records']}/"
            f"{label_summary['usable_labeled_records']}"
        )
        split_sizes = block.get("split", {}).get("sizes", {})
        if split_sizes:
            lines.append(f"- Split sizes: {split_sizes}")
        lines.append(f"- Leakage problems: {len(block.get('split', {}).get('leakage_problems', []))}")
        lines.append(f"- Primary model: `{block.get('primary_model')}`")
        if block.get("warnings"):
            lines.extend(["", "Warnings:"])
            lines.extend(f"- {warning}" for warning in block["warnings"])
        lines.append("")
        lines.extend(["### Held-out model comparison", ""])
        lines.extend(
            [
                "| Model | Split | n | Features | Spearman rho (95% CI) | MAE (95% CI) | Pairwise acc. |",
                "|---|---|---:|---:|---|---|---|",
            ]
        )
        for model_name, entry in block.get("models", {}).items():
            for split_name in ("validation", "test"):
                metrics = entry.get(split_name)
                if not metrics:
                    continue
                rho = _format_metric(metrics.get("spearman_rho"), metrics.get("spearman_rho_ci"))
                mae = _format_metric(metrics.get("mae"), metrics.get("mae_ci"))
                pair = _format_metric(metrics.get("pairwise_accuracy"), metrics.get("pairwise_accuracy_ci"))
                lines.append(
                    f"| `{model_name}` | {split_name} | {metrics.get('n', 0)} | "
                    f"{metrics.get('n_features', 0)} | {rho} | {mae} | {pair} |"
                )
        lines.append("")
        if block.get("failure_cases"):
            lines.extend(["### Largest held-out errors", ""])
            lines.extend(["| Work | Author | True | Predicted | Abs error |", "|---|---|---:|---:|---:|"])
            for row in block["failure_cases"][:5]:
                lines.append(
                    f"| {row.get('title') or row.get('work_id')} | {row.get('author') or 'unknown'} | "
                    f"{row.get('y_true')} | {row.get('y_pred')} | {row.get('abs_error')} |"
                )
            lines.append("")
        lines.extend(["### Subgroup limitations", ""])
        for field_name, groups in block.get("subgroup_analysis", {}).items():
            names = ", ".join(f"{key} (n={value['n']})" for key, value in groups.items())
            lines.append(f"- **{field_name}**: {names or '(none)'}")
        lines.append("")
    lines.extend(
        [
            "## Outputs",
            "",
            "- `evaluation_report.json` — complete target-specific baselines, CIs, subgroups, and failure cases.",
            "- `model_comparison.csv` — flat validation/test model metrics.",
            "- `subgroup_metrics.csv` — primary-model error analysis by subgroup.",
            "- `predictions.csv` — kept-out test predictions for the primary model.",
            "- `summary.md` — this summary.",
            "",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"


def _format_metric(value: Any, interval: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, float):
        point = f"{value:.3f}"
    else:
        point = str(value)
    if isinstance(interval, list) and len(interval) == 2 and interval[0] is not None and interval[1] is not None:
        return f"{point} [{interval[0]:.3f}, {interval[1]:.3f}]"
    return point


def _parse_ratios(ratios: Any) -> tuple[float, float, float]:
    if isinstance(ratios, str):
        parts = [item.strip() for item in ratios.split(",") if item.strip()]
        try:
            values = [float(item) for item in parts]
        except ValueError as exc:
            raise QualityEvaluationError("split ratios must be numeric") from exc
    elif isinstance(ratios, (list, tuple)):
        values = [float(item) for item in ratios]
    else:
        raise QualityEvaluationError("split ratios must be three numbers")
    if len(values) != 3 or any(value < 0 for value in values) or sum(values) <= 0:
        raise QualityEvaluationError("split ratios must be three non-negative numbers with positive sum")
    return values[0], values[1], values[2]


def evaluate_book_quality(
    dataset_path: str | Path,
    output_dir: str | Path,
    *,
    targets: list[str] | None = None,
    seed: int = 42,
    ratios: Any = (0.6, 0.2, 0.2),
    ridge_alpha: float = 1.0,
    bootstrap_resamples: int = 100,
    overwrite: bool = False,
) -> dict[str, Any]:
    output = Path(output_dir)
    if output.exists() and not overwrite:
        raise FileExistsError(
            f"refusing to overwrite existing evaluation directory: {output} (use --force)"
        )
    if not _is_number(ridge_alpha) or ridge_alpha < 0:
        raise QualityEvaluationError("ridge_alpha must be a non-negative number")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise QualityEvaluationError("seed must be an integer")
    if not isinstance(bootstrap_resamples, int) or isinstance(bootstrap_resamples, bool) or bootstrap_resamples < 0:
        raise QualityEvaluationError("bootstrap_resamples must be a non-negative integer")
    ratio_tuple = _parse_ratios(ratios)
    if targets is None:
        target_names = list(TARGETS)
    else:
        target_names = list(targets)
        if not target_names:
            raise QualityEvaluationError("at least one target is required")
        unknown = sorted(set(target_names) - set(TARGETS))
        if unknown:
            raise QualityEvaluationError(
                f"unknown target(s): {', '.join(unknown)}; allowed targets are {', '.join(TARGETS)}"
            )
        duplicates = sorted({name for name in target_names if target_names.count(name) > 1})
        if duplicates:
            raise QualityEvaluationError(f"duplicate target(s): {', '.join(duplicates)}")
    try:
        table, dataset_manifest, dataset_digest, table_path = load_book_dataset(dataset_path)
    except DatasetError as exc:
        raise QualityEvaluationError(str(exc)) from exc
    records = table.get("records", [])
    if not isinstance(records, list):
        raise QualityEvaluationError("feature table records must be a list")
    groups_from_manifest = dataset_manifest.get("feature_groups") if isinstance(dataset_manifest.get("feature_groups"), dict) else {}
    groups = sorted(groups_from_manifest) if groups_from_manifest else sorted({
        _feature_group(feature)
        for record in records
        for feature in (record.get("features") or {})
        if not str(feature).startswith("meta.")
    })
    # "other" only appears when an unexpected metric prefix is present; still ablate it.
    report_targets: dict[str, Any] = {}
    model_rows: list[dict[str, Any]] = []
    subgroup_rows: list[dict[str, Any]] = []
    prediction_rows: list[dict[str, Any]] = []
    overall_warnings: list[str] = []
    for target in target_names:
        target_result, target_model_rows, target_subgroup_rows, target_predictions = _evaluate_target(
            records,
            target,
            seed=seed,
            ratios=ratio_tuple,
            alpha=float(ridge_alpha),
            bootstrap_resamples=bootstrap_resamples,
            groups=groups,
        )
        report_targets[target] = target_result
        model_rows.extend(target_model_rows)
        subgroup_rows.extend(target_subgroup_rows)
        prediction_rows.extend(target_predictions)
        for warning in target_result.get("warnings", []):
            message = f"{target}: {warning}"
            if message not in overall_warnings:
                overall_warnings.append(message)
    if dataset_manifest.get("warnings"):
        for warning in dataset_manifest["warnings"]:
            message = f"dataset: {warning}"
            if message not in overall_warnings:
                overall_warnings.append(message)
    result: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "manifest": {
            "eco_version": __version__,
            "generated_at": utc_now_iso(),
            "dataset_path": str(dataset_path),
            "dataset_table_path": str(table_path),
            "dataset_sha256": dataset_digest,
            "dataset_generated_at": dataset_manifest.get("generated_at"),
            "split_seed": seed,
            "split_ratios": list(ratio_tuple),
            "ridge_alpha": float(ridge_alpha),
            "bootstrap_resamples": int(bootstrap_resamples),
            "targets": target_names,
            "feature_groups": groups,
        },
        "target_taxonomy": TARGET_TAXONOMY,
        "targets": report_targets,
        "warnings": overall_warnings,
        "notes": [
            "Baselines are fit separately for each target; no composite literary-quality score is produced.",
            "Primary generalization check holds out authors and works via grouped splits.",
            "Bootstrap intervals are exploratory and may be unstable on small samples.",
            "Goodreads or other reader ratings belong only to reader_reception, not literary_merit.",
        ],
    }
    result = _round(result)
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "evaluation_report.json", result, overwrite=overwrite)
    write_text(output / "summary.md", render_evaluation_summary(result), overwrite=overwrite)
    write_csv(output / "model_comparison.csv", model_rows, MODEL_COMPARISON_FIELDS, overwrite=overwrite)
    write_csv(output / "subgroup_metrics.csv", subgroup_rows, SUBGROUP_FIELDS, overwrite=overwrite)
    write_csv(output / "predictions.csv", prediction_rows, PREDICTION_FIELDS, overwrite=overwrite)
    return result
