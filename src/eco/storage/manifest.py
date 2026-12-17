"""Hashes, dependency records, and reproducible analysis manifests."""

from __future__ import annotations

import hashlib
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from .. import SCHEMA_VERSION, __version__
from ..config import EcoConfig
from ..models.analysis import AnalysisManifest, InputRecord


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: str | Path) -> tuple[str, int]:
    file_path = Path(path)
    hasher = hashlib.sha256()
    total = 0
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
            total += len(chunk)
    return hasher.hexdigest(), total


def build_input_records(paths: Iterable[str | Path], base: Path | None = None) -> list[InputRecord]:
    records: list[InputRecord] = []
    for raw_path in paths:
        path = Path(raw_path)
        digest, size = sha256_file(path)
        if base is not None:
            try:
                label = path.resolve().relative_to(base.resolve()).as_posix()
            except ValueError:
                label = path.as_posix()
        else:
            label = path.as_posix()
        records.append(InputRecord(path=label, sha256=digest, bytes=size))
    records.sort(key=lambda item: item.path)
    return records


def combined_input_hash(records: Iterable[InputRecord]) -> str:
    payload = "\n".join(f"{item.path}:{item.sha256}" for item in records)
    return sha256_text(payload)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_manifest(
    config: EcoConfig,
    input_records: list[InputRecord],
    *,
    timestamp: str | None = None,
) -> AnalysisManifest:
    return AnalysisManifest(
        eco_version=__version__,
        schema_version=SCHEMA_VERSION,
        input_hash=combined_input_hash(input_records),
        config_hash=config.config_hash(),
        timestamp=timestamp or utc_now_iso(),
        language=config.language,
        inputs=input_records,
        enabled_analyzers=list(config.analysis.enabled_analyzers),
        excluded_metrics=list(config.analysis.excluded_metrics),
        config=config.to_dict(),
        resources={
            "sentence_splitter": config.segmentation.sentence_splitter,
            "pos_tagger": "not enabled (conservative syntax heuristics in v0.1)",
            "readability_syllables": "heuristic English counter" if config.language.lower().startswith("en") else "not provided",
        },
        dependency_versions={
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "eco": __version__,
            "runtime_dependencies": "standard library only",
        },
    )
