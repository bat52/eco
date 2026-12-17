"""Deterministic grouped train/validation/test splits without author/work leakage."""

from __future__ import annotations

import hashlib
from collections import defaultdict
from typing import Any, Iterable


class _DisjointSet:
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}

    def add(self, item: str) -> None:
        self.parent.setdefault(item, item)

    def find(self, item: str) -> str:
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != item:
            parent = self.parent[item]
            self.parent[item] = root
            item = parent
        return root

    def union(self, first: str, second: str) -> None:
        root_a, root_b = self.find(first), self.find(second)
        if root_a != root_b:
            if root_a < root_b:
                self.parent[root_b] = root_a
            else:
                self.parent[root_a] = root_b


def _record_group_keys(record: dict[str, Any], index: int) -> list[str]:
    keys: list[str] = []
    author = record.get("author")
    if isinstance(author, str) and author.strip():
        keys.append("author:" + " ".join(author.casefold().split()))
    work = record.get("work") or record.get("work_id")
    if isinstance(work, str) and work.strip():
        keys.append("work:" + " ".join(work.casefold().split()))
    if not keys:
        keys.append("record:" + str(record.get("id", index)))
    return keys


def group_records(records: list[dict[str, Any]]) -> list[list[int]]:
    """Return record-index groups connected by shared author or work identifiers."""
    dsu = _DisjointSet()
    record_keys: list[list[str]] = []
    for index, record in enumerate(records):
        keys = _record_group_keys(record, index)
        record_keys.append(keys)
        for key in keys:
            dsu.add(key)
        for key in keys[1:]:
            dsu.union(keys[0], key)
    grouped: dict[str, list[int]] = defaultdict(list)
    for index, keys in enumerate(record_keys):
        grouped[dsu.find(keys[0])].append(index)
    return [groups for groups in grouped.values()]


def make_splits(
    records: list[dict[str, Any]],
    *,
    ratios: tuple[float, float, float] = (0.6, 0.2, 0.2),
    seed: int = 42,
    split_names: tuple[str, str, str] = ("train", "validation", "test"),
) -> dict[str, list[dict[str, Any]]]:
    if len(ratios) != len(split_names):
        raise ValueError("ratios and split_names must have the same length")
    if any(ratio < 0 for ratio in ratios) or sum(ratios) <= 0:
        raise ValueError("ratios must be non-negative and sum to a positive number")
    normalized = [ratio / sum(ratios) for ratio in ratios]
    total = len(records)
    targets = [ratio * total for ratio in normalized]
    groups = group_records(records)
    group_keys: list[tuple[str, list[int]]] = []
    for group in groups:
        representative = min(
            key
            for index in group
            for key in _record_group_keys(records[index], index)
        )
        digest = hashlib.sha256(f"{seed}:{representative}".encode("utf-8")).hexdigest()
        group_keys.append((digest, group))
    group_keys.sort(key=lambda item: (item[0], min(item[1])))

    assigned = [0] * len(split_names)
    split_indices: list[list[int]] = [[] for _ in split_names]
    for _, group in group_keys:
        size = len(group)
        remaining = [targets[i] - assigned[i] for i in range(len(split_names))]
        best = max(range(len(split_names)), key=lambda i: (remaining[i], -i))
        split_indices[best].extend(group)
        assigned[best] += size

    result = {name: [] for name in split_names}
    for split_index, name in enumerate(split_names):
        for record_index in sorted(split_indices[split_index]):
            result[name].append(records[record_index])
    return result


def check_no_leakage(splits: dict[str, list[dict[str, Any]]]) -> list[str]:
    """Return a list of leakage findings (empty when no author/work crosses splits)."""
    problems: list[str] = []
    for field in ("author", "work", "work_id"):
        seen: dict[str, str] = {}
        for split_name, records in splits.items():
            for record in records:
                value = record.get(field)
                if not isinstance(value, str) or not value.strip():
                    continue
                normalized = " ".join(value.casefold().split())
                previous = seen.get(normalized)
                if previous is not None and previous != split_name:
                    problems.append(f"{field} {value!r} appears in both {previous} and {split_name}")
                seen[normalized] = split_name
    return problems
