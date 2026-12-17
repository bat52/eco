"""ECO command-line interface."""

from __future__ import annotations

import argparse
import dataclasses
import sys
from pathlib import Path
from typing import Any

from .analyzer import all_definitions
from .benchmark import BenchmarkError, build_book_dataset, evaluate_book_quality, run_benchmark
from .compare import compare_reports, evaluate_gate, render_comparison_summary
from .config import ConfigError, default_config, load_config, render_toml
from .fetch import FetchError, resolve_gutenberg_text
from .ingest import IngestError, ingest_file, ingest_path, inspect_corpus, make_document_id
from .locate import TextResolutionError, language_code_hint, resolve_text, slugify
from .storage import (
    build_analysis_report,
    build_input_records,
    dumps_json,
    load_report,
    write_json,
    write_report_bundle,
    write_text,
)


def _cmd_init(args: argparse.Namespace) -> int:
    target = Path(args.path)
    target.mkdir(parents=True, exist_ok=True)
    config_path = target / "eco.toml"
    if config_path.exists() and not args.force:
        raise FileExistsError(f"configuration already exists: {config_path} (use --force to overwrite)")
    config_text = render_toml(language=args.language, name=args.name or target.resolve().name, title=args.title)
    config_path.write_text(config_text, encoding="utf-8")

    manuscript = target / "manuscript"
    manuscript.mkdir(exist_ok=True)
    (target / "reports").mkdir(exist_ok=True)
    (target / "experiments").mkdir(exist_ok=True)
    if not any(p.suffix.lower() in {".md", ".markdown", ".txt"} for p in manuscript.iterdir() if p.is_file()):
        sample = manuscript / "chapter-01.md"
        sample.write_text(
            "# Chapter 1\n\n"
            "The room was quiet. Outside, rain tapped the window, steady and unhurried.\n\n"
            "\"Did you hear that?\" Mara asked.\n\n"
            "Jonah listened. Nothing answered except the rain.\n",
            encoding="utf-8",
        )
    print(f"Initialized ECO project at {target}")
    print(f"  config:     {config_path}")
    print(f"  manuscript: {manuscript}")
    print(f"Analyze with: eco analyze {target} --config {config_path} --output {target / 'reports' / 'baseline'}")
    return 0


def _find_config(input_path: Path, config_arg: str | None) -> Path:
    if config_arg:
        return Path(config_arg)
    candidates = []
    if input_path.is_dir():
        candidates.append(input_path / "eco.toml")
    elif input_path.parent.is_dir():
        candidates.append(input_path.parent / "eco.toml")
    candidates.append(Path.cwd() / "eco.toml")
    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise ConfigError("no configuration specified and no eco.toml found; run `eco init` or pass --config")


def _cmd_analyze(args: argparse.Namespace) -> int:
    input_path = Path(args.input)
    config_path = _find_config(input_path, args.config)
    config = load_config(config_path)
    if args.include_paragraphs:
        config = dataclasses.replace(
            config,
            report=dataclasses.replace(config.report, include_paragraph_results=True),
        )
    if args.include_sections:
        config = dataclasses.replace(
            config,
            report=dataclasses.replace(config.report, include_section_results=True),
        )

    documents, files = ingest_path(
        input_path,
        config.language,
        split_chapters=config.segmentation.split_chapters,
    )
    if input_path.is_dir():
        base = input_path.resolve()
    else:
        base = input_path.resolve().parent
    input_records = build_input_records(files, base=base)
    report = build_analysis_report(documents, config, input_records)
    output_dir = Path(args.output) if args.output else Path("reports") / "baseline"
    write_report_bundle(report, output_dir, overwrite=args.force)
    print(f"Wrote ECO analysis report to {output_dir}")
    print(f"  documents: {len(report.documents)}")
    print(f"  input hash: {report.manifest.input_hash}")
    print(f"  config hash: {report.manifest.config_hash}")
    print(f"  warnings: {len(report.warnings)}")
    return 0


def _cmd_lookup(args: argparse.Namespace) -> int:
    if args.search:
        search_roots = [Path(value) for value in args.search]
        strict_roots = True
    else:
        search_roots = [Path("data") / "raw", Path("corpora") / "gutenberg"]
        strict_roots = False
    try:
        candidate = resolve_text(
            args.title,
            args.author,
            search_roots,
            strict_roots=strict_roots,
        )
    except TextResolutionError as local_error:
        if args.offline or args.search:
            raise
        try:
            candidate = resolve_gutenberg_text(
                args.title,
                args.author,
                language=args.language,
                cache_dir=Path("data") / "cache",
                output_dir=Path("data") / "raw",
            )
        except FetchError as fetch_error:
            raise TextResolutionError(
                f"{local_error}; Project Gutenberg lookup failed: {fetch_error}"
            ) from fetch_error
    slug = slugify(candidate.title)

    if args.config:
        config = load_config(args.config)
        if args.language:
            config = dataclasses.replace(
                config,
                project=dataclasses.replace(config.project, language=args.language.strip()),
            )
    else:
        language = args.language.strip() if args.language else ""
        if not language:
            hint = language_code_hint(candidate.language)
            if not hint:
                detail = (
                    f"source language metadata: {candidate.language!r}"
                    if candidate.language
                    else "no source language metadata"
                )
                raise ConfigError(
                    f"language must be declared explicitly ({detail}); pass --language CODE"
                )
            language = hint
        config = default_config(language, name=slug, title=candidate.title)

    if args.include_paragraphs:
        config = dataclasses.replace(
            config,
            report=dataclasses.replace(config.report, include_paragraph_results=True),
        )
    if args.include_sections:
        config = dataclasses.replace(
            config,
            report=dataclasses.replace(config.report, include_section_results=True),
        )

    source_label = candidate.path.name
    metadata: dict[str, Any] = {}
    if args.author and not candidate.metadata.get("author"):
        metadata["author"] = args.author
    document = ingest_file(
        candidate.path,
        config.language,
        split_chapters=config.segmentation.split_chapters,
        source=source_label,
        document_id=make_document_id(source_label),
        metadata=metadata or None,
    )
    input_records = build_input_records([candidate.path], base=candidate.path.resolve().parent)
    report = build_analysis_report([document], config, input_records)
    output_dir = Path(args.output) if args.output else Path("reports") / slug
    write_report_bundle(report, output_dir, overwrite=args.force)
    print(f"Resolved text: {candidate.path}")
    print(f"Wrote ECO analysis report to {output_dir}")
    print(f"  documents: {len(report.documents)}")
    print(f"  input hash: {report.manifest.input_hash}")
    print(f"  config hash: {report.manifest.config_hash}")
    print(f"  warnings: {len(report.warnings)}")
    return 0


def _parse_protected(values: list[str] | None) -> list[str] | None:
    if values is None:
        return None
    result: list[str] = []
    for value in values:
        result.extend(item.strip() for item in value.split(",") if item.strip())
    return result


def _cmd_compare(args: argparse.Namespace) -> int:
    baseline = load_report(args.baseline)
    revision = load_report(args.revision)
    result = compare_reports(baseline, revision)

    protected = _parse_protected(args.protected)
    relative_tolerance = args.relative_tolerance
    absolute_tolerance = args.absolute_tolerance
    if args.config:
        config = load_config(args.config)
        if protected is None:
            protected = list(config.compare.protected_metrics)
        if relative_tolerance is None:
            relative_tolerance = config.compare.relative_tolerance
        if absolute_tolerance is None:
            absolute_tolerance = config.compare.absolute_tolerance
    protected = protected or []
    relative_tolerance = 0.05 if relative_tolerance is None else relative_tolerance
    absolute_tolerance = 0.0 if absolute_tolerance is None else absolute_tolerance
    gate = evaluate_gate(
        result.comparisons,
        protected,
        relative_tolerance=relative_tolerance,
        absolute_tolerance=absolute_tolerance,
    )
    summary = render_comparison_summary(result, gate)
    if args.output:
        output_dir = Path(args.output)
        if output_dir.exists() and not args.force:
            raise FileExistsError(f"refusing to overwrite existing output directory: {output_dir} (use --force)")
        output_dir.mkdir(parents=True, exist_ok=True)
        write_json(
            output_dir / "comparison.json",
            {"comparison": result.to_dict(), "gate": gate.to_dict()},
            overwrite=args.force,
        )
        write_text(output_dir / "summary.md", summary, overwrite=args.force)
        print(f"Wrote comparison to {output_dir}")
    sys.stdout.write(summary)
    if args.fail_on_review and gate.requires_review:
        return 3
    return 0


def _cmd_corpus_inspect(args: argparse.Namespace) -> int:
    info = inspect_corpus(args.path)
    if args.json:
        sys.stdout.write(dumps_json(info))
    else:
        print(f"Corpus path: {info['path']}")
        print(f"Status: {info['status']}")
        print(f"Text files: {info['txt_files']}")
        print(f"Files with metadata: {info['files_with_metadata']}")
        if info["languages"]:
            print("Languages: " + ", ".join(f"{k} ({v})" for k, v in info["languages"].items()))
        if info["top_authors"]:
            print("Top authors: " + ", ".join(f"{a['author']} ({a['count']})" for a in info["top_authors"]))
        if info["message"]:
            print(info["message"])
    return 0 if info["status"] == "initialized" else 2


def _cmd_benchmark_run(args: argparse.Namespace) -> int:
    output_dir = Path(args.output) if args.output else Path("reports") / f"benchmark-{Path(args.manifest).stem}"
    result = run_benchmark(args.manifest, output_dir, overwrite=args.force)
    print(f"Wrote benchmark report to {output_dir}")
    print(f"  passages: {result['passage_count']}")
    print(f"  leakage problems: {len(result['leakage_problems'])}")
    print(f"  warnings: {len(result['warnings'])}")
    return 0


def _cmd_dataset_build(args: argparse.Namespace) -> int:
    result = build_book_dataset(
        args.reports,
        args.output,
        labels_path=args.labels,
        overwrite=args.force,
    )
    manifest = result["manifest"]
    print(f"Wrote book-level feature dataset to {args.output}")
    print(f"  reports scanned: {manifest['counts']['reports_scanned']}")
    print(f"  records: {manifest['counts']['records']} (included: {manifest['counts']['included_records']}, excluded: {manifest['counts']['excluded_records']})")
    print(f"  features: {manifest['counts']['features']}")
    print(f"  warnings: {len(manifest['warnings'])}")
    return 0


def _cmd_dataset_evaluate(args: argparse.Namespace) -> int:
    result = evaluate_book_quality(
        args.dataset,
        args.output,
        targets=args.target,
        seed=args.seed,
        ratios=args.ratios,
        ridge_alpha=args.ridge_alpha,
        bootstrap_resamples=args.bootstrap_resamples,
        overwrite=args.force,
    )
    print(f"Wrote book-level quality baseline evaluation to {args.output}")
    print(f"  targets: {', '.join(result['targets'])}")
    print(f"  warnings: {len(result['warnings'])}")
    return 0


def _cmd_metrics(args: argparse.Namespace) -> int:
    definitions = all_definitions()
    if args.json:
        sys.stdout.write(dumps_json([dataclasses.asdict(d) for d in definitions]))
        return 0
    print("| Metric | Version | Construct | Scope | Unit | Heuristic | Length-sensitive |")
    print("|---|---|---|---|---|---|---|")
    for definition in definitions:
        print(
            f"| `{definition.id}` | {definition.version} | {definition.construct} | "
            f"{definition.scope} | {definition.unit} | "
            f"{'yes' if definition.heuristic else 'no'} | "
            f"{'yes' if definition.length_sensitive else 'no'} |"
        )
    print("\nLimitations: see docs/metrics.md and the JSON output for full definitions.")
    return 0


def build_lookup_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="eco",
        description=(
            "Resolve a local text by title and author and run ECO analysis. "
            "Searches data/raw and corpora/gutenberg by default."
        ),
        allow_abbrev=False,
    )
    parser.add_argument("-title", "--title", default=None, help="work title (exact or close match)")
    parser.add_argument("-author", "--author", default=None, help="author name")
    parser.add_argument("-language", "--language", default=None, help="declared language code")
    parser.add_argument(
        "-offline",
        "--offline",
        action="store_true",
        help="do not fall back to Project Gutenberg when no local text matches",
    )
    parser.add_argument(
        "-search",
        "--search",
        action="append",
        default=None,
        metavar="PATH",
        help="file or directory to search (repeatable; replaces default search paths)",
    )
    parser.add_argument("-config", "--config", default=None, help="ECO configuration file")
    parser.add_argument(
        "-output",
        "--output",
        default=None,
        help="report directory (default: reports/<title-slug>)",
    )
    parser.add_argument(
        "-include-paragraphs",
        "--include-paragraphs",
        action="store_true",
        help="include paragraph-level results",
    )
    parser.add_argument(
        "-include-sections",
        "--include-sections",
        action="store_true",
        help="force section-level results even if disabled in config",
    )
    parser.add_argument("-force", "--force", action="store_true", help="overwrite an existing report directory")
    parser.set_defaults(func=_cmd_lookup)
    return parser


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="eco",
        description="ECO deterministic literary analysis tools",
        epilog=(
            "Shortcut: `eco -title \"Title\" -author \"Author\"` resolves a local text "
            "under data/raw or corpora/gutenberg and analyzes it."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="initialize a manuscript project")
    init_parser.add_argument("path")
    init_parser.add_argument("--language", default="en", help="declared document language (default: en)")
    init_parser.add_argument("--name", default=None)
    init_parser.add_argument("--title", default=None)
    init_parser.add_argument("--force", action="store_true", help="overwrite existing eco.toml")
    init_parser.set_defaults(func=_cmd_init)

    analyze_parser = subparsers.add_parser("analyze", help="ingest and analyze manuscript files")
    analyze_parser.add_argument("input")
    analyze_parser.add_argument("--config", default=None)
    analyze_parser.add_argument(
        "--output",
        default=None,
        help="report directory (default: reports/baseline in the working directory)",
    )
    analyze_parser.add_argument("--include-paragraphs", action="store_true", help="include paragraph-level results")
    analyze_parser.add_argument(
        "--include-sections",
        action="store_true",
        help="force section-level results even if disabled in config",
    )
    analyze_parser.add_argument("--force", action="store_true", help="overwrite an existing report directory")
    analyze_parser.set_defaults(func=_cmd_analyze)

    compare_parser = subparsers.add_parser("compare", help="compare two analysis reports")
    compare_parser.add_argument("baseline")
    compare_parser.add_argument("revision")
    compare_parser.add_argument("--output", default=None)
    compare_parser.add_argument("--config", default=None)
    compare_parser.add_argument("--protected", action="append", default=None, help="protected metric id/pattern(s)")
    compare_parser.add_argument("--relative-tolerance", type=float, default=None)
    compare_parser.add_argument("--absolute-tolerance", type=float, default=None)
    compare_parser.add_argument("--force", action="store_true")
    compare_parser.add_argument("--fail-on-review", action="store_true")
    compare_parser.set_defaults(func=_cmd_compare)

    corpus_parser = subparsers.add_parser("corpus", help="inspect corpora")
    corpus_sub = corpus_parser.add_subparsers(dest="corpus_command", required=True)
    inspect_parser = corpus_sub.add_parser("inspect", help="inspect a local Project Gutenberg checkout")
    inspect_parser.add_argument("path")
    inspect_parser.add_argument("--json", action="store_true")
    inspect_parser.set_defaults(func=_cmd_corpus_inspect)

    benchmark_parser = subparsers.add_parser("benchmark", help="run benchmark experiments")
    benchmark_sub = benchmark_parser.add_subparsers(dest="benchmark_command", required=True)
    run_parser = benchmark_sub.add_parser("run", help="run a benchmark manifest")
    run_parser.add_argument("manifest")
    run_parser.add_argument(
        "--output",
        default=None,
        help="report directory (default: reports/benchmark-<manifest-name> in the working directory)",
    )
    run_parser.add_argument("--force", action="store_true")
    run_parser.set_defaults(func=_cmd_benchmark_run)

    dataset_parser = subparsers.add_parser(
        "dataset",
        help="build book-level feature tables and evaluate simple quality baselines",
    )
    dataset_sub = dataset_parser.add_subparsers(dest="dataset_command", required=True)
    dataset_build = dataset_sub.add_parser(
        "build",
        help="import ECO reports and book labels into a reproducible feature table",
    )
    dataset_build.add_argument("reports", nargs="?", default="reports", help="reports directory or report.json")
    dataset_build.add_argument("--labels", default=None, help="book metadata/labels JSON")
    dataset_build.add_argument(
        "--output",
        default="data/processed/book-dataset",
        help="output dataset directory (default: data/processed/book-dataset)",
    )
    dataset_build.add_argument("--force", action="store_true")
    dataset_build.set_defaults(func=_cmd_dataset_build)

    dataset_evaluate = dataset_sub.add_parser(
        "evaluate",
        help="evaluate dimension-specific baselines on author-held-out books",
    )
    dataset_evaluate.add_argument(
        "dataset",
        nargs="?",
        default="data/processed/book-dataset",
        help="dataset directory or feature_table.json",
    )
    dataset_evaluate.add_argument(
        "--target",
        action="append",
        default=None,
        help="target to evaluate (repeatable; default: all three separate targets)",
    )
    dataset_evaluate.add_argument("--seed", type=int, default=42)
    dataset_evaluate.add_argument("--ratios", default="0.6,0.2,0.2", help="train,validation,test ratios")
    dataset_evaluate.add_argument("--ridge-alpha", type=float, default=1.0)
    dataset_evaluate.add_argument("--bootstrap-resamples", type=int, default=100)
    dataset_evaluate.add_argument(
        "--output",
        default="reports/quality-evaluation",
        help="output evaluation directory (default: reports/quality-evaluation)",
    )
    dataset_evaluate.add_argument("--force", action="store_true")
    dataset_evaluate.set_defaults(func=_cmd_dataset_evaluate)

    metrics_parser = subparsers.add_parser("metrics", help="list metric definitions and constructs")
    metrics_parser.add_argument("--json", action="store_true")
    metrics_parser.set_defaults(func=_cmd_metrics)

    return parser


SUBCOMMANDS = {"init", "analyze", "compare", "corpus", "benchmark", "dataset", "metrics"}


def main(argv: list[str] | None = None) -> int:
    raw_args = list(sys.argv[1:] if argv is None else argv)
    if raw_args and raw_args[0] not in SUBCOMMANDS and raw_args[0] not in {"-h", "--help"}:
        parser = build_lookup_parser()
    else:
        parser = build_parser()
    args = parser.parse_args(raw_args)
    try:
        return int(args.func(args))
    except (ConfigError, IngestError, BenchmarkError, FileExistsError, FileNotFoundError, ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
