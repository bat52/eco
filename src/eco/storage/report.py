"""Analysis report assembly and immutable report bundles."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .. import SCHEMA_VERSION
from ..analyzer import analyze_document
from ..config import EcoConfig
from ..models.analysis import AnalysisReport, DocumentAnalysis, InputRecord, MetricResult
from ..models.document import Document
from .json import read_json, write_csv, write_json, write_text
from .manifest import build_manifest

CSV_FIELDS = [
    "document_id",
    "document_title",
    "scope",
    "scope_id",
    "metric_id",
    "version",
    "construct",
    "value",
    "unit",
    "sample_size",
    "warnings",
    "evidence_count",
]


def build_analysis_report(
    documents: list[Document],
    config: EcoConfig,
    input_records: list[InputRecord],
    *,
    timestamp: str | None = None,
) -> AnalysisReport:
    analyses: list[DocumentAnalysis] = []
    warnings: list[str] = []
    for document in documents:
        analysis, document_warnings = analyze_document(document, config)
        analyses.append(analysis)
        for warning in document_warnings:
            message = f"{document.id}: {warning}"
            if message not in warnings:
                warnings.append(message)
    manifest = build_manifest(config, input_records, timestamp=timestamp)
    return AnalysisReport(
        schema_version=SCHEMA_VERSION,
        manifest=manifest,
        documents=analyses,
        warnings=warnings,
    )


def _format_value(value: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, float):
        return f"{value:.4f}".rstrip("0").rstrip(".")
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return str(value)


def _metric_table(metrics: list[MetricResult], heading: str) -> list[str]:
    lines = [heading, "", "| Metric | Value | Unit | n | Warnings |", "|---|---:|---|---:|---|"]
    for item in metrics:
        warnings = "; ".join(item.warnings)
        lines.append(
            f"| `{item.metric_id}` | {_format_value(item.value)} | {item.unit} | "
            f"{item.sample_size} | {warnings} |"
        )
    lines.append("")
    return lines


def render_summary(report: AnalysisReport) -> str:
    manifest = report.manifest
    lines = [
        "# ECO analysis summary",
        "",
        f"- ECO version: `{manifest.eco_version}`",
        f"- Schema version: `{report.schema_version}`",
        f"- Language: `{manifest.language}`",
        f"- Input hash: `{manifest.input_hash}`",
        f"- Configuration hash: `{manifest.config_hash}`",
        f"- Timestamp (UTC): `{manifest.timestamp}`",
        f"- Enabled analyzers: {', '.join(manifest.enabled_analyzers)}",
        "- Measurements are deterministic diagnostics, not a composite literary-quality score.",
        "",
    ]
    if report.warnings:
        lines.extend(["## Warnings", ""])
        lines.extend(f"- {warning}" for warning in report.warnings)
        lines.append("")

    for document in report.documents:
        summary = document.document
        lines.extend(
            [
                f"## {summary.get('title') or summary.get('id')}",
                "",
                f"- Document ID: `{summary.get('id')}`",
                f"- Author: {summary.get('author') or 'unknown'}",
                f"- Source: `{summary.get('source')}`",
                f"- Sections: {summary.get('section_count')}",
                f"- Paragraphs: {summary.get('paragraph_count')}",
                f"- Tokens: {summary.get('token_count')}",
                "",
            ]
        )
        lines.extend(_metric_table(document.metrics, "### Document measurements"))

        for section in document.sections:
            label = section.heading or "(untitled section)"
            lines.extend([f"### Section: {label}", "", f"Section ID: `{section.id}`", ""])
            if section.metrics:
                lines.extend(_metric_table(section.metrics, "#### Measurements"))
            else:
                lines.extend(["_Section metrics were disabled or unavailable._", ""])
            if section.paragraphs:
                for paragraph in section.paragraphs:
                    if paragraph.metrics:
                        lines.extend(
                            _metric_table(
                                paragraph.metrics,
                                f"#### Paragraph `{paragraph.id}` measurements",
                            )
                        )
    return "\n".join(lines).rstrip() + "\n"


def metric_rows(report: AnalysisReport) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for document in report.documents:
        doc_summary = document.document
        doc_id = doc_summary.get("id", "")
        title = doc_summary.get("title", "")

        def add(metrics: list[MetricResult], scope: str, scope_id: str) -> None:
            for item in metrics:
                rows.append(
                    {
                        "document_id": doc_id,
                        "document_title": title,
                        "scope": scope,
                        "scope_id": scope_id,
                        "metric_id": item.metric_id,
                        "version": item.version,
                        "construct": item.construct,
                        "value": json.dumps(item.value, ensure_ascii=False, sort_keys=True)
                        if isinstance(item.value, (dict, list))
                        else item.value,
                        "unit": item.unit,
                        "sample_size": item.sample_size,
                        "warnings": "; ".join(item.warnings),
                        "evidence_count": len(item.evidence),
                    }
                )

        add(document.metrics, "document", doc_id)
        for section in document.sections:
            add(section.metrics, "section", section.id)
            for paragraph in section.paragraphs:
                add(paragraph.metrics, "paragraph", paragraph.id)
    return rows


def write_report_bundle(report: AnalysisReport, output_dir: str | Path, *, overwrite: bool = False) -> Path:
    target = Path(output_dir)
    if target.exists() and not overwrite:
        raise FileExistsError(f"refusing to overwrite existing report directory: {target}")
    target.mkdir(parents=True, exist_ok=True)
    write_json(target / "report.json", report.to_dict(), overwrite=overwrite)
    write_text(target / "summary.md", render_summary(report), overwrite=overwrite)
    write_csv(
        target / "metrics.csv",
        metric_rows(report),
        CSV_FIELDS,
        overwrite=overwrite,
    )
    return target


def load_report(path: str | Path) -> AnalysisReport:
    target = Path(path)
    if target.is_dir():
        target = target / "report.json"
    if not target.exists():
        raise FileNotFoundError(f"report not found: {target}")
    data = read_json(target)
    return AnalysisReport.from_dict(data)
