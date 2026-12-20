#!/usr/bin/env python3
"""Build a deterministic catalogue from Agent Skills, Agent profiles and integrations."""

from __future__ import annotations

import argparse
import json
import re
from datetime import date
import sys
from pathlib import Path
from typing import Any

import yaml

from repo_validation import load_yaml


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
    "draft", "candidate", "reviewing", "reviewed", "tested", "verified",
    "active_current_session", "rejected", "deprecated",
}
COMPATIBILITY_VALUES = {
    "agent_skills": {"supported", "partial", "unsupported", "unknown"},
    "chatgpt_native": {"native", "manual-loading", "unsupported", "unknown", "not-applicable"},
    "chatgpt_connector": {"supported", "partial", "optional", "not-applicable", "unknown"},
    "mcp_client": {"supported", "partial", "optional", "not-applicable", "unknown"},
    "external_runtime": {"supported", "partial", "optional", "not-required", "not-applicable", "unknown", "recommended"},
    "local_gui_cli": {"recommended", "optional", "not-required", "not-applicable", "unsupported", "unknown"},
}
ALLOWED_TIER = {"S", "A", "B", "C", "D", "unassessed"}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKILL_BODY_HEADINGS = (
    "Назначение",
    "Когда использовать",
    "Когда не использовать",
    "Входные данные",
    "Процесс",
    "Используемые инструменты",
    "Результат",
    "Контроль качества",
    "Ограничения и безопасность",
    "Примеры",
    "Источники",
)


class CatalogError(Exception):
    """Raised when source metadata is incomplete or inconsistent."""


def parse_front_matter(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", text, re.S)
    if not match:
        raise CatalogError(f"{path.relative_to(ROOT)}: YAML front matter is missing")
    try:
        data = load_yaml(match.group(1))
    except yaml.YAMLError as exc:
        raise CatalogError(f"{path.relative_to(ROOT)}: invalid YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise CatalogError(f"{path.relative_to(ROOT)}: front matter must be a YAML object")
    return data, text[match.end():]


def _parse_metadata_json(
    value: Any, *, field: str, rel_path: str, default: Any
) -> Any:
    if value in (None, ""):
        return default
    if not isinstance(value, str):
        raise CatalogError(f"{rel_path}: metadata.{field} must be a JSON string")
    try:
        return json.loads(value)
    except json.JSONDecodeError as exc:
        raise CatalogError(
            f"{rel_path}: metadata.{field} contains invalid JSON: {exc.msg}"
        ) from exc


def _optional_number(value: Any, *, field: str, rel_path: str) -> int | float | None:
    if value in (None, ""):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise CatalogError(f"{rel_path}: {field} must be numeric or empty") from exc
    if not 0 <= number <= 10 and field == "rating":
        raise CatalogError(f"{rel_path}: rating must be between 0 and 10")
    return int(number) if number.is_integer() else number


def _validate_evidence(evidence: Any, *, rel_path: str) -> None:
    if not isinstance(evidence, list):
        raise CatalogError(f"{rel_path}: evidence must be a list")
    for index, item in enumerate(evidence):
        if not isinstance(item, dict):
            raise CatalogError(f"{rel_path}: evidence item #{index + 1} must be an object")
        for field in ("title", "checked_on", "notes"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise CatalogError(f"{rel_path}: evidence item #{index + 1} needs non-empty {field}")
        try:
            date.fromisoformat(item["checked_on"])
        except ValueError as exc:
            raise CatalogError(f"{rel_path}: evidence checked_on must use ISO date YYYY-MM-DD") from exc
        if item.get("url") is not None and not isinstance(item.get("url"), str):
            raise CatalogError(f"{rel_path}: evidence url must be a string or null")


def _validate_checked_date(value: Any, *, field: str, rel_path: str) -> None:
    if value in (None, ""):
        return
    if not isinstance(value, str):
        raise CatalogError(f"{rel_path}: {field} must be an ISO date string")
    try:
        date.fromisoformat(value)
    except ValueError as exc:
        raise CatalogError(f"{rel_path}: {field} must use ISO date YYYY-MM-DD") from exc


def _validate_project_license_claim(value: Any, *, field: str, rel_path: str) -> None:
    """Reject the former pseudo-licence; omission means no permission is claimed."""
    if value is None:
        return
    if not isinstance(value, str):
        raise CatalogError(f"{rel_path}: {field} must be a string")
    if value.strip().casefold() == "internal":
        raise CatalogError(
            f"{rel_path}: {field}='Internal' is not a licence; omit it until rights are confirmed"
        )


def _normalize_skill(
    front_matter: dict[str, Any], body: str, rel_path: str, path: Path
) -> dict[str, Any]:
    skill_name = front_matter.get("name")
    description = front_matter.get("description")
    metadata = front_matter.get("metadata")

    if not isinstance(skill_name, str) or not skill_name:
        raise CatalogError(f"{rel_path}: Agent Skills field 'name' is required")
    if len(skill_name) > 64 or not SLUG_RE.fullmatch(skill_name) or "--" in skill_name:
        raise CatalogError(
            f"{rel_path}: name must be 1-64 lowercase letters, numbers and single hyphens"
        )
    if path.parent.name != skill_name:
        raise CatalogError(
            f"{rel_path}: Agent Skills name '{skill_name}' must match its parent folder"
        )
    if not isinstance(description, str) or not description.strip():
        raise CatalogError(f"{rel_path}: Agent Skills field 'description' is required")
    if len(description) > 1024:
        raise CatalogError(f"{rel_path}: description must not exceed 1024 characters")

    license_value = front_matter.get("license")
    _validate_project_license_claim(license_value, field="license", rel_path=rel_path)
    compatibility_text = front_matter.get("compatibility")
    if compatibility_text is not None:
        if not isinstance(compatibility_text, str):
            raise CatalogError(f"{rel_path}: compatibility must be a string")
        if len(compatibility_text) > 500:
            raise CatalogError(f"{rel_path}: compatibility must not exceed 500 characters")

    if not isinstance(metadata, dict):
        raise CatalogError(f"{rel_path}: metadata must be a string-to-string mapping")
    for key, value in metadata.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise CatalogError(
                f"{rel_path}: Agent Skills metadata values must all be strings"
            )
    _validate_project_license_claim(
        metadata.get("license"), field="metadata.license", rel_path=rel_path
    )

    required_metadata = ("id", "kind", "category", "summary", "status")
    for key in required_metadata:
        if not metadata.get(key):
            raise CatalogError(f"{rel_path}: required metadata.{key} is missing")
    if metadata["id"] != skill_name:
        raise CatalogError(
            f"{rel_path}: metadata.id '{metadata['id']}' must match Agent Skills name '{skill_name}'"
        )
    if metadata["kind"] != "skill":
        raise CatalogError(f"{rel_path}: metadata.kind must be 'skill'")
    if metadata["status"] not in ALLOWED_STATUS:
        raise CatalogError(f"{rel_path}: unsupported metadata.status '{metadata['status']}'")
    if metadata.get("tier", "unassessed") not in ALLOWED_TIER:
        raise CatalogError(
            f"{rel_path}: unsupported metadata.tier '{metadata.get('tier')}'"
        )
    rating_value = _optional_number(
        metadata.get("rating"), field="rating", rel_path=rel_path
    )
    if metadata["status"] == "verified":
        if not metadata.get("last_checked"):
            raise CatalogError(f"{rel_path}: verified Skill needs metadata.last_checked")

    for heading in SKILL_BODY_HEADINGS:
        if not re.search(rf"^##\s+{re.escape(heading)}\s*$", body, re.M | re.I):
            raise CatalogError(f"{rel_path}: required section '## {heading}' is missing")

    record = dict(metadata)
    record.update({
        "kind": "skill",
        "name": metadata.get("display_name") or skill_name,
        "skill_name": skill_name,
        "description": description.strip(),
        "license": license_value or metadata.get("license") or "unknown",
        "compatibility_text": compatibility_text or "",
        "rating": rating_value,
        "github": {
            "stars": _parse_optional_int(
                metadata.get("github_stars"), "github_stars", rel_path
            ),
            "forks": _parse_optional_int(
                metadata.get("github_forks"), "github_forks", rel_path
            ),
        },
        "compatibility": _parse_metadata_json(
            metadata.get("compatibility_matrix"),
            field="compatibility_matrix",
            rel_path=rel_path,
            default={},
        ),
        "security": {
            "review_status": metadata.get("security_review_status") or "not_reviewed",
            "risk_level": metadata.get("security_risk_level") or "unknown",
        },
        "tags": _parse_metadata_json(
            metadata.get("tags"), field="tags", rel_path=rel_path, default=[]
        ),
        "evidence": _parse_metadata_json(
            metadata.get("evidence"), field="evidence", rel_path=rel_path, default=[]
        ),
        "source_url": metadata.get("source_url") or None,
        "upstream_repository": metadata.get("upstream_repository") or None,
        "last_checked": metadata.get("last_checked") or None,
        "last_activity": metadata.get("last_activity") or None,
        "rating_rationale": metadata.get("rating_rationale") or None,
        "priority": metadata.get("priority") or "medium",
        "pricing": metadata.get("pricing") or "unknown",
    })
    for field in ("tags", "evidence"):
        if not isinstance(record[field], list):
            raise CatalogError(f"{rel_path}: metadata.{field} must encode a JSON array")
    if not isinstance(record["compatibility"], dict):
        raise CatalogError(
            f"{rel_path}: metadata.compatibility_matrix must encode a JSON object"
        )
    missing_dimensions = sorted(set(COMPATIBILITY_VALUES) - set(record["compatibility"]))
    if missing_dimensions:
        raise CatalogError(
            f"{rel_path}: compatibility_matrix is missing dimensions: {', '.join(missing_dimensions)}"
        )
    for dimension, allowed in COMPATIBILITY_VALUES.items():
        value = record["compatibility"].get(dimension)
        if value not in allowed:
            raise CatalogError(
                f"{rel_path}: compatibility.{dimension} must be one of {sorted(allowed)}, got {value!r}"
            )
    if not all(isinstance(tag, str) and tag.strip() for tag in record["tags"]):
        raise CatalogError(f"{rel_path}: metadata.tags must contain non-empty strings")
    if len(record["tags"]) != len(set(record["tags"])):
        raise CatalogError(f"{rel_path}: metadata.tags must not contain duplicates")
    _validate_evidence(record["evidence"], rel_path=rel_path)
    _validate_checked_date(record["last_checked"], field="metadata.last_checked", rel_path=rel_path)

    priority = record.get("priority")
    if priority not in {"critical", "high", "medium", "low"}:
        raise CatalogError(f"{rel_path}: metadata.priority must be critical/high/medium/low")
    if record["security"]["review_status"] not in {"not_reviewed", "partial", "reviewed", "verified", "not_applicable"}:
        raise CatalogError(f"{rel_path}: unsupported security_review_status")
    if record["security"]["risk_level"] not in {"low", "medium", "high", "critical", "unknown"}:
        raise CatalogError(f"{rel_path}: unsupported security_risk_level")

    if record["status"] in {"reviewed", "tested", "verified"}:
        if not record["evidence"]:
            raise CatalogError(f"{rel_path}: status {record['status']} requires metadata.evidence")
        if not record["last_checked"]:
            raise CatalogError(f"{rel_path}: status {record['status']} requires metadata.last_checked")
    record["path"] = rel_path
    return record


def _parse_optional_int(value: Any, field: str, rel_path: str) -> int | None:
    if value in (None, ""):
        return None
    try:
        parsed = int(value)
    except (TypeError, ValueError) as exc:
        raise CatalogError(f"{rel_path}: metadata.{field} must be an integer or empty") from exc
    if parsed < 0:
        raise CatalogError(f"{rel_path}: metadata.{field} cannot be negative")
    return parsed


def _normalize_record(
    front_matter: dict[str, Any], kind: str, rel_path: str, path: Path
) -> dict[str, Any]:
    meta = dict(front_matter)
    for key in ("id", "name", "summary", "status"):
        if not meta.get(key):
            raise CatalogError(f"{rel_path}: required field '{key}' is missing")
    if meta.get("kind") != kind:
        raise CatalogError(f"{rel_path}: kind must be '{kind}'")
    if meta["status"] not in ALLOWED_STATUS:
        raise CatalogError(f"{rel_path}: unsupported status '{meta['status']}'")
    if meta.get("tier", "unassessed") not in ALLOWED_TIER:
        raise CatalogError(f"{rel_path}: unsupported tier '{meta.get('tier')}'")

    record_id = str(meta["id"])
    if not SLUG_RE.fullmatch(record_id):
        raise CatalogError(f"{rel_path}: id must be a lowercase kebab-case slug")
    if path.parent.name != record_id:
        raise CatalogError(
            f"{rel_path}: parent folder '{path.parent.name}' must match id '{record_id}'"
        )

    rating = meta.get("rating")
    if rating is not None and (
        not isinstance(rating, (int, float)) or isinstance(rating, bool) or not 0 <= rating <= 10
    ):
        raise CatalogError(f"{rel_path}: rating must be null or a number from 0 to 10")

    if not isinstance(meta.get("name"), str) or not isinstance(meta.get("summary"), str):
        raise CatalogError(f"{rel_path}: name and summary must be strings")

    evidence = meta.get("evidence") or []
    _validate_evidence(evidence, rel_path=rel_path)
    _validate_checked_date(meta.get("last_checked"), field="last_checked", rel_path=rel_path)
    if meta["status"] in {"reviewed", "tested", "verified"}:
        if not meta.get("last_checked") or not evidence:
            raise CatalogError(f"{rel_path}: status {meta['status']} requires last_checked and evidence")

    if kind == "agent":
        for field in ("skills", "integrations", "interacts_with", "inputs", "outputs", "responsibilities", "limitations"):
            values = meta.get(field) or []
            if not isinstance(values, list) or not all(isinstance(value, str) and value.strip() for value in values):
                raise CatalogError(f"{rel_path}: {field} must be a list of non-empty strings")
    elif kind == "integration":
        compatibility = meta.get("compatibility")
        if not isinstance(compatibility, dict):
            raise CatalogError(f"{rel_path}: integration compatibility must be a mapping")
        allowed = {
            "chatgpt_native": {"native", "connector", "unsupported", "unknown", "not-applicable"},
            "chatgpt_connector": {"supported", "partial", "unknown", "not-applicable"},
            "mcp_client": {"supported", "partial", "unknown", "not-applicable"},
            "external_runtime": {"supported", "partial", "unknown", "not-required", "not-applicable"},
        }
        for dimension, values in allowed.items():
            value = compatibility.get(dimension)
            if value not in values:
                raise CatalogError(f"{rel_path}: compatibility.{dimension} has unsupported value {value!r}")
        security = meta.get("security")
        if not isinstance(security, dict):
            raise CatalogError(f"{rel_path}: security must be a mapping")
        if security.get("review_status") not in {"not_reviewed", "partial", "reviewed", "verified"}:
            raise CatalogError(f"{rel_path}: unsupported security.review_status")
        if security.get("risk_level") not in {"low", "medium", "high", "critical", "unknown"}:
            raise CatalogError(f"{rel_path}: unsupported security.risk_level")

    record = dict(meta)
    record["path"] = rel_path
    record.setdefault("tier", "unassessed")
    record.setdefault("rating", None)
    return record


def _validate_references(records: list[dict[str, Any]]) -> list[str]:
    by_kind = {
        kind: {record["id"] for record in records if record["kind"] == kind}
        for kind in SOURCES
    }
    errors: list[str] = []
    for record in records:
        if record["kind"] != "agent":
            continue
        rel_path = record["path"]
        for field, target_kind in (
            ("skills", "skill"),
            ("integrations", "integration"),
            ("interacts_with", "agent"),
        ):
            values = record.get(field) or []
            if not isinstance(values, list):
                errors.append(f"{rel_path}: '{field}' must be a list")
                continue
            unknown = sorted(set(str(value) for value in values) - by_kind[target_kind])
            if unknown:
                errors.append(
                    f"{rel_path}: unknown {target_kind} references in '{field}': {', '.join(unknown)}"
                )
    return errors


def collect_records(validate_references: bool = True) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    seen: dict[str, str] = {}

    for kind, (folder, filename) in SOURCES.items():
        for path in sorted((ROOT / folder).rglob(filename)):
            front_matter, body = parse_front_matter(path)
            rel_path = path.relative_to(ROOT).as_posix()
            if kind == "skill":
                record = _normalize_skill(front_matter, body, rel_path, path)
            else:
                record = _normalize_record(front_matter, kind, rel_path, path)

            record_id = str(record["id"])
            if record_id in seen:
                raise CatalogError(
                    f"duplicate id '{record_id}' in {seen[record_id]} and {rel_path}"
                )
            seen[record_id] = rel_path
            records.append(record)

    if validate_references:
        reference_errors = _validate_references(records)
        if reference_errors:
            raise CatalogError("\n".join(reference_errors))

    return sorted(records, key=lambda x: (
        x["kind"], str(x.get("category") or ""), str(x["name"]).casefold(), x["id"]
    ))


def md_cell(value: Any) -> str:
    if value is None or value == "":
        return "—"
    text = str(value).replace("|", r"\|").replace("\n", " ")
    return text


def render_table(records: list[dict[str, Any]], kind: str) -> list[str]:
    selected = [r for r in records if r["kind"] == kind]
    if not selected:
        return ["_Пока нет записей. Добавь файл по шаблону из templates/._", ""]

    if kind == "skill":
        headers = ["Навык", "Направление", "Статус", "Tier", "Оценка", "Источник / тип", "Проверено"]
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
        "- Agent Skills front matter использует стандартные поля name и description; расширенные поля библиотеки лежат в metadata.",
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
