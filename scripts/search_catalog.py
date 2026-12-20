#!/usr/bin/env python3
"""Search the generated Skills/Agents/Integrations catalogue without extra dependencies."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "catalog" / "index.json"


def load_records(path: Path = INDEX_PATH) -> list[dict[str, Any]]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read catalogue at {path}: {exc}") from exc
    records = payload.get("records") if isinstance(payload, dict) else None
    if not isinstance(records, list) or not all(isinstance(item, dict) for item in records):
        raise ValueError("Catalogue JSON must contain a records array of objects")
    return records


def _search_text(record: dict[str, Any]) -> str:
    values: list[str] = []
    for key in ("id", "name", "skill_name", "description", "summary", "category", "subcategory"):
        value = record.get(key)
        if isinstance(value, str):
            values.append(value)
    tags = record.get("tags")
    if isinstance(tags, list):
        values.extend(str(tag) for tag in tags)
    return " ".join(values).casefold()


def search_records(
    records: Iterable[dict[str, Any]],
    query: str = "",
    *,
    kind: str | None = None,
    category: str | None = None,
    status: str | None = None,
    tag: str | None = None,
    limit: int = 20,
) -> list[dict[str, Any]]:
    if limit < 1:
        raise ValueError("limit must be at least 1")
    needle = query.casefold().strip()
    tokens = [token for token in needle.split() if token]
    ranked: list[tuple[int, str, dict[str, Any]]] = []
    for record in records:
        if kind and record.get("kind") != kind:
            continue
        if category and str(record.get("category", "")).casefold() != category.casefold():
            continue
        if status and str(record.get("status", "")).casefold() != status.casefold():
            continue
        tags = record.get("tags") if isinstance(record.get("tags"), list) else []
        if tag and tag.casefold() not in {str(value).casefold() for value in tags}:
            continue

        haystack = _search_text(record)
        score = 0
        if needle:
            record_id = str(record.get("id", "")).casefold()
            name = str(record.get("name", "")).casefold()
            if record_id == needle:
                score = 1000
            elif name == needle:
                score = 900
            elif record_id.startswith(needle):
                score = 800
            elif needle in name:
                score = 700
            elif needle in haystack:
                score = 600
            elif tokens and all(token in haystack for token in tokens):
                score = 500 + sum(min(haystack.count(token), 5) for token in tokens)
            else:
                continue
        ranked.append((score, str(record.get("id", "")), record))

    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [item[2] for item in ranked[:limit]]


def list_categories(records: Iterable[dict[str, Any]]) -> list[str]:
    return sorted(
        {str(record.get("category")) for record in records if record.get("category")},
        key=str.casefold,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Search text in ID, name, summary, description and tags")
    parser.add_argument("--kind", choices=("skill", "agent", "integration"))
    parser.add_argument("--category")
    parser.add_argument("--status")
    parser.add_argument("--tag")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--json", action="store_true", help="Print matching records as JSON")
    parser.add_argument("--list-categories", action="store_true")
    args = parser.parse_args(argv)

    try:
        records = load_records()
        if args.list_categories:
            for category in list_categories(records):
                print(category)
            return 0
        results = search_records(
            records,
            args.query,
            kind=args.kind,
            category=args.category,
            status=args.status,
            tag=args.tag,
            limit=args.limit,
        )
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    if not results:
        print("Ничего не найдено. Попробуй другой запрос или фильтр.")
        return 0

    for record in results:
        record_id = record.get("id", "")
        name = record.get("name", "")
        kind = record.get("kind", "")
        category = record.get("category", "")
        status = record.get("status", "")
        path = record.get("path", "")
        print(f"[{kind}] {name} ({record_id}) — {category} / {status}")
        print(f"  {path}")
    print(f"\nНайдено: {len(results)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
