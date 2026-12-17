"""A small YAML subset parser for experiment manifests (no third-party dependencies).

Supports nested mappings, scalar lists, inline lists, and scalar values. It is
deliberately strict: unsupported YAML constructs raise YAMLParseError rather
than being silently misread.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


class YAMLParseError(ValueError):
    pass


def _strip_comment(line: str) -> str:
    quote: str | None = None
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
            continue
        if char == "\\" and quote == '"':
            escaped = True
            continue
        if quote:
            if char == quote:
                quote = None
            continue
        if char in "\"'":
            quote = char
        elif char == "#" and (index == 0 or line[index - 1].isspace()):
            return line[:index]
    return line


def _split_flow_items(text: str) -> list[str]:
    items: list[str] = []
    quote: str | None = None
    depth = 0
    start = 0
    for index, char in enumerate(text):
        if quote:
            if char == quote:
                quote = None
            continue
        if char in "\"'":
            quote = char
        elif char in "[{":
            depth += 1
        elif char in "]}":
            depth -= 1
        elif char == "," and depth == 0:
            items.append(text[start:index].strip())
            start = index + 1
    tail = text[start:].strip()
    if tail:
        items.append(tail)
    return items


def _split_key_value(text: str) -> tuple[str, str]:
    quote: str | None = None
    for index, char in enumerate(text):
        if quote:
            if char == quote:
                quote = None
            continue
        if char in "\"'":
            quote = char
        elif char == ":":
            return text[:index].strip(), text[index + 1 :].strip()
    raise YAMLParseError(f"expected 'key: value', got: {text!r}")


def _parse_scalar(text: str) -> Any:
    value = text.strip()
    if not value:
        return None
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(item) for item in _split_flow_items(inner)]
    if value.startswith("{") and value.endswith("}"):
        inner = value[1:-1].strip()
        if not inner:
            return {}
        result: dict[str, Any] = {}
        for item in _split_flow_items(inner):
            key, item_value = _split_key_value(item)
            result[str(_parse_scalar(key))] = _parse_scalar(item_value)
        return result
    if value.startswith('"') and value.endswith('"'):
        try:
            return json.loads(value)
        except json.JSONDecodeError as exc:
            raise YAMLParseError(f"invalid double-quoted string: {value}") from exc
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    lowered = value.lower()
    if lowered in {"null", "~", "none"}:
        return None
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if re.fullmatch(r"-?(?:\d+\.\d*|\.\d+)(?:[eE][+-]?\d+)?", value):
        return float(value)
    return value


def loads(text: str) -> Any:
    raw_lines: list[tuple[int, str, int]] = []
    for line_number, raw in enumerate(text.splitlines(), start=1):
        cleaned = _strip_comment(raw).rstrip()
        if not cleaned.strip():
            continue
        leading = cleaned[: len(cleaned) - len(cleaned.lstrip())]
        if "\t" in leading:
            raise YAMLParseError(f"tabs are not supported for indentation (line {line_number})")
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        raw_lines.append((indent, cleaned.strip(), line_number))
    if not raw_lines:
        return {}
    if raw_lines[0][0] != 0:
        raise YAMLParseError("top-level YAML must not be indented")

    def parse_block(index: int, indent: int) -> tuple[Any, int]:
        if index >= len(raw_lines):
            return {}, index
        current_indent, content, _ = raw_lines[index]
        if current_indent != indent:
            raise YAMLParseError("inconsistent indentation")
        if content.startswith("- ") or content == "-":
            result_list: list[Any] = []
            while index < len(raw_lines):
                line_indent, line_content, line_number = raw_lines[index]
                if line_indent < indent:
                    break
                if line_indent > indent:
                    raise YAMLParseError(f"unexpected indentation on line {line_number}")
                if not (line_content.startswith("- ") or line_content == "-"):
                    break
                item_text = line_content[1:].strip()
                index += 1
                if item_text:
                    result_list.append(_parse_scalar(item_text))
                else:
                    if index >= len(raw_lines) or raw_lines[index][0] <= indent:
                        result_list.append(None)
                    else:
                        nested, index = parse_block(index, raw_lines[index][0])
                        result_list.append(nested)
            return result_list, index

        result_map: dict[str, Any] = {}
        while index < len(raw_lines):
            line_indent, line_content, line_number = raw_lines[index]
            if line_indent < indent:
                break
            if line_indent > indent:
                raise YAMLParseError(f"unexpected indentation on line {line_number}")
            if line_content.startswith("- ") or line_content == "-":
                break
            key, rest = _split_key_value(line_content)
            if not key:
                raise YAMLParseError(f"empty key on line {line_number}")
            index += 1
            if rest:
                result_map[str(_parse_scalar(key))] = _parse_scalar(rest)
            else:
                if index < len(raw_lines) and raw_lines[index][0] > indent:
                    nested, index = parse_block(index, raw_lines[index][0])
                    result_map[str(_parse_scalar(key))] = nested
                else:
                    result_map[str(_parse_scalar(key))] = {}
        return result_map, index

    parsed, final_index = parse_block(0, 0)
    if final_index != len(raw_lines):
        raise YAMLParseError(f"could not parse line {raw_lines[final_index][2]}")
    return parsed


def load_yaml(path: str | Path) -> Any:
    file_path = Path(path)
    text = file_path.read_text(encoding="utf-8")
    if file_path.suffix.lower() == ".json":
        return json.loads(text)
    return loads(text)
