#!/usr/bin/env python3
"""Build a deterministic catalogue from Skill, Agent and Integration Markdown files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = {
    "markdown": ROOT / "CATALOG.md",
    "json": ROOT / "catalog" / "index.json",
}
SOURCES = {
    "skill": ("skills", "SKILL.md"),
    "agent": ("agents", "AGENT.md"),
    "integration": ("integrations", "INTEGRATION.md"),
}
ALLOWED_STATUS = {
    "draft", "candidate", "reviewing", "verified",
    "active_current_session", "rejected", "deprecated",
}
ALLOWED_TIER = {"S", "A", "B", "C", "D", "unassessed"}
REQUIRED = ("id", "name", "summary", "status")


class CatalogError(Exception):
    """Raised when source metadata is incomplete or inconsistent."""


def parse_front_matter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", text, re.S)
    if not match:
        raise CatalogError(f"{path.relative_to(ROOT)}: YAML front matter is missing")
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise CatalogError(f"{path.relative_to(ROOT)}: invalid YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise CatalogError(f"{path.relative_to(ROOT)}: front matter must be a YAML object")
    return data


def collect_records() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    seen: dict[str, str] = {}

    for kind, (folder, filename) in SOURCES.items():
        for path in sorted((ROOT / folder).rglob(filename)):
            meta = parse_front_matter(path)
            rel_path = path.relative_to(ROOT).as_posix()

            for key in REQUIRED:
                if not meta.get(key):
                    raise CatalogError(f"{rel_path}: required field '{key}' is missing")
            if meta.get("kind") != kind:
                raise CatalogError(f"{rel_path}: kind must be '{kind}'")
            if meta["status"] not in ALLOWED_STATUS:
                raise CatalogError(f"{rel_path}: unsupported status '{meta['status']}'")
            if meta.get("tier", "unassessed") not in ALLOWED_TIER:
                raise CatalogError(f"{rel_path}: unsupported tier '{meta.get('tier')}'")

            record_id = str(meta["id"])
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", record_id):
                raise CatalogError(f"{rel_path}: id must be a lowercase kebab-case slug")
            if path.parent.name != record_id:
                raise CatalogError(
                    f"{rel_path}: parent folder '{path.parent.name}' must match id '{record_id}'"
                )
            if record_id in seen:
                raise CatalogError(
                    f"duplicate id '{record_id}' in {seen[record_id]} and {rel_path}"
                )
            seen[record_id] = rel_path

            rating = meta.get("rating")
            if rating is not None and (not isinstance(rating, (int, float)) or not 0 <= rating <= 10):
                raise CatalogError(f"{rel_path}: rating must be null or a number from 0 to 10")

            if meta["status"] == "verified":
                if not meta.get("last_checked"):
                    raise CatalogError(f"{rel_path}: verified record needs last_checked")
                evidence = meta.get("evidence") or []
                if not evidence:
                    raise CatalogError(f"{rel_path}: verified record needs evidence")

            record = dict(meta)
            record["path"] = rel_path
            record.setdefault("tier", "unassessed")
            record.setdefault("rating", None)
            records.append(record)

    return sorted(records, key=lambda x: (
        x["kind"], str(x.get("category") or ""), str(x["name"]).casefold(), x["id"]
    ))


def md_cell(value: Any) -> str:
    if value is None:
        return "—"
    text = str(value).replace("|", r"\|").replace("\n", " ")
    return text


def render_table(records: list[dict[str, Any]], kind: str) -> list[str]:
    selected = [r for r in records if r["kind"] == kind]
    if not selected:
        return ["_Пока нет записей. Добавь файл по шаблону из templates/._", ""]

    if kind == "skill":
        headers = ["Название", "Направление", "Статус", "Tier", "Оценка", "Источник / тип", "Проверено"]
    elif kind == "agent":
        headers = ["Роль", "Направление", "Статус", "Основные Skills"]
    else:
        headers = ["Интеграция", "Тип", "Статус", "Совместимость", "Проверено"]

    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join("---" for _ in headers) + " |"]
    for item in selected:
        link = f"[{md_cell(item['name'])}]({item['path']})"
        if kind == "skill":
            source = item.get("source_url") or item.get("source_type") or "unknown"
            row = [link, item.get("category"), item.get("status"), item.get("tier"),
                   item.get("rating"), source, item.get("last_checked")]
        elif kind == "agent":
            row = [link, item.get("category"), item.get("status"),
                   ", ".join(item.get("skills") or [])]
        else:
            compatibility = item.get("compatibility") or {}
            chatgpt = compatibility.get("chatgpt_native", "unknown")
            mcp = compatibility.get("mcp_client", "unknown")
            row = [link, item.get("integration_type"), item.get("status"),
                   f"ChatGPT: {chatgpt}; MCP: {mcp}", item.get("last_checked")]
        lines.append("| " + " | ".join(md_cell(v) for v in row) + " |")
    lines.append("")
    return lines


def render_markdown(records: list[dict[str, Any]]) -> str:
    counts = {kind: sum(r["kind"] == kind for r in records) for kind in SOURCES}
    lines = [
        "# Каталог AI Skills Library",
        "",
        "> Автоматически сгенерированный индекс. Не редактируй вручную; обнови исходную карточку и запусти scripts/build_catalog.py.",
        "",
        f"**Записей:** {len(records)} · Skills: {counts['skill']} · Агенты: {counts['agent']} · Интеграции: {counts['integration']}",
        "",
        "## Skills",
        "",
    ]
    lines.extend(render_table(records, "skill"))
    lines.extend(["## Профили агентов", ""])
    lines.extend(render_table(records, "agent"))
    lines.extend(["## MCP, приложения, API и плагины", ""])
    lines.extend(render_table(records, "integration"))
    lines.extend([
        "## Условные обозначения",
        "",
        "- S — обязательный компонент ядра; A — сильная рекомендация; B — специализированное решение; C — эксперимент; D — не рекомендуется.",
        "- unassessed означает, что оценка ещё не проводилась.",
        "- candidate / draft / reviewing не следует считать готовой рекомендацией.",
        "- Совместимость указывается раздельно для ChatGPT, MCP и внешнего runtime.",
        "",
        "## Структура и правила",
        "",
        "- Добавление и изменение записей: CONTRIBUTING.md.",
        "- Архитектура: docs/architecture.md.",
        "- Методика исследований: docs/research-methodology.md.",
        "- Критерии оценки: docs/evaluation.md.",
        "- Совместимость: docs/compatibility.md.",
        "- Безопасность: SECURITY.md.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="fail if generated files differ from committed outputs")
    args = parser.parse_args()

    try:
        records = collect_records()
        payload = {
            "schema_version": 1,
            "description": "Machine-readable catalogue generated from Markdown front matter.",
            "counts": {kind: sum(r["kind"] == kind for r in records) for kind in SOURCES},
            "records": records,
        }
        generated = {
            OUTPUTS["markdown"]: render_markdown(records),
            OUTPUTS["json"]: json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        }

        stale: list[str] = []
        for path, content in generated.items():
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8") != content:
                    stale.append(path.relative_to(ROOT).as_posix())
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")

        if stale:
            print("Generated catalogue is out of date:")
            for name in stale:
                print(f"  - {name}")
            print("Run: py scripts/build_catalog.py")
            return 1

        action = "Checked" if args.check else "Generated"
        print(f"{action} catalogue: {len(records)} records")
        for kind, count in payload["counts"].items():
            print(f"  {kind}: {count}")
        return 0
    except (CatalogError, OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
