#!/usr/bin/env python3
"""Build and validate a file-level copyright/provenance registry.

This tool records traceability evidence. It does not determine legal ownership,
grant permissions, or certify that any material is legally safe to redistribute.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "research" / "content-provenance-registry.json"
SCHEMA_VERSION = 1
ORIGIN_TYPES = {"Original", "Adapted", "Referenced", "Third-party", "Unknown / Unverified"}
URL_RE = re.compile(r"https?://[^\s<>\]\[|]+", re.IGNORECASE)

PAPER_LICENSES: dict[str, dict[str, Any]] = {
    "https://arxiv.org/abs/2507.21504": {
        "title": "Evaluation and Benchmarking of LLM Agents: A Survey",
        "authors": ["Mahmoud Mohammadi", "Yipeng Li", "Jane Lo", "Wendy Yip"],
        "published": "2025-07-29",
        "license": "CC-BY-4.0 (secondary metadata; exact version rights page not confirmed from primary source)",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "notes": "Secondary indexes report this licence for the open/published version; the exact rights statement for the arXiv version was not established from the primary page. Do not treat this as permission to reuse paper text or figures.",
    },
    "https://arxiv.org/abs/2503.16416": {
        "title": "Survey on Evaluation of LLM-based Agents",
        "authors": ["Asaf Yehudai", "Lilach Eden", "Alan Li", "Guy Uziel", "Yilun Zhao", "Roy Bar-Haim", "Arman Cohan", "Michal Shmueli-Scheuer"],
        "published": "2025-03-20",
        "license": "CC-BY-NC-SA-4.0 (secondary evidence; exact version not primary-confirmed)",
        "license_url": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
        "notes": "Treat public reuse permissions as unverified until the exact version's arXiv licence is confirmed from the source record. Later ACL 2026 publication is a distinct version and must be assessed separately.",
    },
    "https://arxiv.org/abs/2503.01935": {
        "title": "MultiAgentBench: Evaluating the Collaboration and Competition of LLM agents",
        "authors": ["Kunlun Zhu", "Hongyi Du", "Zhaochen Hong", "Xiaocheng Yang", "Shuyi Guo", "Zhe Wang", "Zhenhailong Wang", "Cheng Qian", "Xiangru Tang", "Heng Ji", "Jiaxuan You"],
        "published": "2025-03-03",
        "license": "CC-BY-NC-SA-4.0",
        "license_url": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
        "notes": "arXiv record shows v2 revised 2026-11-18. Non-commercial and share-alike conditions apply to licensed adaptations; no full text or figures were detected in this repository.",
    },
    "https://arxiv.org/abs/2603.08835": {
        "title": "MASEval: Extending Multi-Agent Evaluation from Models to Systems",
        "authors": ["Cornelius Emde", "Alexander Rubinstein", "Anmol Goel", "Ahmed Heakl", "Sangdoo Yun", "Seong Joon Oh", "Martin Gubri"],
        "published": "2026-03-09",
        "license": "CC-BY-4.0 (paper); MIT (separate MASEval software repository)",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "notes": "Do not conflate the article licence with the associated library's MIT licence. The repository contains a factual summary and citation, not the paper or library source code.",
    },
    "https://link.springer.com/article/10.1007/s10462-026-11678-4": {
        "title": "Large language model agent evaluation and benchmarking: a systematic survey, meta-taxonomy, and critical research roadmap",
        "authors": ["Vinoth Nageshwaran", "Soundararajan Ezekiel", "Tin T. Tran", "V. Lakshmi Narasimhan"],
        "published": "2026-09-15",
        "license": "CC-BY-NC-ND-4.0",
        "license_url": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
        "notes": "Springer Rights and permissions section explicitly states CC BY-NC-ND 4.0 and prohibits sharing adapted material derived from the article. The repository has an abstract-level summary, not copied article text or figures; do not reproduce/translate/adapt article content under this licence.",
    },
    "https://arxiv.org/abs/2606.05670": {
        "title": "Do More Agents Help? Evaluating Accuracy and Cost in LLM Multi-Agent Workflows",
        "authors": ["Yuhang Fu", "Ruishan Fang", "Jiaqi Shao", "Huiyu Zheng", "Zhengtao Zhu", "Bing Luo", "Zhenyu Wen", "Tao Lin"],
        "published": "2026-06-04",
        "license": "arXiv non-exclusive license to distribute (public reuse licence not established)",
        "license_url": "https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html",
        "notes": "arXiv's non-exclusive licence grants arXiv permission to distribute; it is not a blanket public permission to redistribute or adapt. The record has v2 dated 2026-10-09. No full text or figures copied.",
    },
}

SOURCE_LICENSES: dict[str, dict[str, str]] = {
    "https://github.com/agentskills/agentskills": {
        "license": "Apache-2.0 (code/specification); CC-BY-4.0 (documentation)",
        "license_url": "https://github.com/agentskills/agentskills/blob/main/LICENSE",
    },
    "https://github.com/MicrosoftDocs/Agent-Skills": {
        "license": "CC-BY-4.0 (documentation); MIT (LICENSE-CODE)",
        "license_url": "https://github.com/MicrosoftDocs/Agent-Skills/blob/main/LICENSE",
    },
    "https://github.com/MicrosoftDocs/Agent-Skills": {
        "license": "CC-BY-4.0 (documentation); MIT (LICENSE-CODE)",
        "license_url": "https://github.com/MicrosoftDocs/Agent-Skills/blob/main/LICENSE",
    },
    "https://github.com/AlpaZZ/office-agent-skills": {
        "license": "MIT",
        "license_url": "https://github.com/AlpaZZ/office-agent-skills/blob/main/LICENSE",
    },
    "https://github.com/Owl-Listener/designer-skills": {
        "license": "MIT",
        "license_url": "https://github.com/Owl-Listener/designer-skills/blob/main/LICENSE",
    },
    "https://github.com/yaml/pyyaml": {
        "license": "MIT",
        "license_url": "https://github.com/yaml/pyyaml/blob/main/LICENSE",
    },
    "https://github.com/anthropics/skills": {
        "license": "Mixed / per-directory; root LICENSE not found in checked repository view",
        "license_url": "https://github.com/anthropics/skills",
    },
    "https://github.com/modelcontextprotocol/registry": {
        "license": "Transitional: new code/specification Apache-2.0; documentation CC-BY-4.0; some older contributions remain MIT",
        "license_url": "https://github.com/modelcontextprotocol/registry/blob/main/LICENSE",
    },
    "https://github.com/modelcontextprotocol/servers": {
        "license": "Transitional: new code/specification Apache-2.0; documentation CC-BY-4.0; some older contributions remain MIT",
        "license_url": "https://github.com/modelcontextprotocol/servers/blob/main/LICENSE",
    },
    "https://github.com/github/awesome-copilot": {
        "license": "MIT",
        "license_url": "https://github.com/github/awesome-copilot/blob/main/LICENSE",
    },
    "https://github.com/microsoft/skills": {
        "license": "MIT",
        "license_url": "https://github.com/microsoft/skills/blob/main/LICENSE",
    },
    "https://github.com/github/awesome-copilot": {
        "license": "MIT",
        "license_url": "https://github.com/github/awesome-copilot/blob/main/LICENSE",
    },
    "https://github.com/microsoft/skills": {
        "license": "MIT",
        "license_url": "https://github.com/microsoft/skills/blob/main/LICENSE",
    },
    "https://github.com/anthropics/skills": {
        "license": "Mixed/per-directory; no root-wide licence confirmed",
        "license_url": "https://github.com/anthropics/skills",
    },
    "https://github.com/vercel-labs/agent-skills": {
        "license": "Unknown; root LICENSE not found in checked repository view",
        "license_url": "https://github.com/vercel-labs/agent-skills",
    },
    "https://github.com/openai/skills": {
        "license": "Unknown; root LICENSE not found in checked repository view",
        "license_url": "https://github.com/openai/skills",
    },
    "https://github.com/openai/plugins": {
        "license": "Unknown at repository root; individual plugin licence may differ",
        "license_url": "https://github.com/openai/plugins",
    },
    "https://github.com/actions/checkout": {
        "license": "MIT",
        "license_url": "https://github.com/actions/checkout/blob/main/LICENSE",
    },
    "https://github.com/actions/setup-python": {
        "license": "MIT",
        "license_url": "https://github.com/actions/setup-python/blob/main/LICENSE",
    },
    "https://pypi.org/project/PyYAML/": {
        "license": "MIT (PyYAML 6.0.5 release metadata, checked 2026-12-20)",
        "license_url": "https://github.com/yaml/pyyaml/blob/main/LICENSE",
    },
}

def git_text(*args: str) -> str:
    try:
        result = subprocess.run(
            ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True,
            encoding="utf-8", errors="replace",
        )
        return result.stdout
    except (OSError, subprocess.CalledProcessError):
        return ""

def discover_files() -> list[str]:
    output = git_text("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    paths = {item.replace("\\", "/") for item in output.split("\0") if item}
    return sorted(path for path in paths if (ROOT / path).is_file())

def extract_urls(text: str) -> list[str]:
    result: list[str] = []
    for raw in URL_RE.findall(text):
        url = raw.rstrip(".,;:!?)]}>\\\"'")
        if url.startswith(("https://", "http://")) and url not in result:
            try:
                parsed = urlsplit(url)
                if parsed.scheme in {"http", "https"} and parsed.netloc:
                    result.append(url)
            except ValueError:
                continue
    return result

def file_title(path: str, text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return Path(path).name

def get_skill_evidence(path: str, text: str) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    if not path.endswith("SKILL.md") and not path.endswith("INTEGRATION.md"):
        return result
    try:
        from repo_validation import load_yaml
        match = re.match(r"\A---\s*\n(.*?)\n---", text, re.S)
        if match:
            front = load_yaml(match.group(1))
            metadata = front.get("metadata", {}) if isinstance(front, dict) else {}
            raw = metadata.get("evidence", "[]")
            if isinstance(raw, str):
                raw = json.loads(raw) if raw else []
            if isinstance(raw, list):
                for item in raw:
                    if isinstance(item, dict):
                        result.append({
                            "title": item.get("title"),
                            "url": item.get("url"),
                            "checked_on": item.get("checked_on"),
                            "notes": item.get("notes"),
                        })
    except Exception:
        pass
    return result

def classify(path: str, text: str, urls: list[str]) -> tuple[str, str, str]:
    if path == "requirements.txt":
        return "Referenced", "PyYAML dependency is declared, not vendored.", "dependency_reference_only; project_rights_unverified"
    if path.startswith(".github/workflows/"):
        return "Referenced", "Workflows reference external GitHub Actions; action source is not vendored.", "upstream_action_licences_checked; no_action_source_copied"
    if path.startswith("integrations/") and path.endswith("INTEGRATION.md"):
        return "Referenced", "Original integration card summarising vendor/product facts with official links.", "official_product_sources_linked; project_rights_unverified"
    if path.startswith("research/") and urls:
        return "Referenced", "Original research notes/summaries with linked external sources; no wholesale external source file detected.", "references_catalogued; no_full_source_reproduction_observed"
    if path.startswith("skills/") and path.endswith("SKILL.md") and urls:
        return "Referenced", "Project-authored workflow/instructions informed by listed primary documentation; no complete upstream Skill copy identified in manual review.", "references_catalogued; no_upstream_skill_copy_identified_in_manual_review"
    if path.startswith("docs/") and urls:
        return "Referenced", "Project-authored documentation with external standards or documentation references.", "references_catalogued; project_rights_unverified"
    if urls and path.endswith((".md", ".py", ".yml", ".yaml", ".json")):
        return "Referenced", "Project-authored material with external references or tool/action dependencies.", "references_catalogued; project_rights_unverified"
    return "Original", "Project-specific material; available Git history shows project commits, but does not prove legal authorship or ownership.", "git_metadata_only; copyright_holder_and_grant_unverified"

def make_source(url: str, evidence_by_url: dict[str, dict[str, Any]]) -> dict[str, Any]:
    evidence = evidence_by_url.get(url, {})
    extra = PAPER_LICENSES.get(url) or SOURCE_LICENSES.get(url) or {}
    return {
        "title": evidence.get("title") or extra.get("title") or "URL referenced in this file (title not normalised)",
        "url": url,
        "checked_on": evidence.get("checked_on") or "2026-12-20",
        "author": extra.get("authors"),
        "published": extra.get("published"),
        "license": extra.get("license"),
        "license_url": extra.get("license_url"),
        "notes": evidence.get("notes") or extra.get("notes") or "Reference link recorded; material was not copied into this repository based on the file-level review.",
    }

def build_record(path: str) -> dict[str, Any]:
    full = ROOT / path
    try:
        raw = full.read_bytes()
        text = raw.decode("utf-8-sig")
        binary = "\0" in text
    except (OSError, UnicodeDecodeError):
        text = ""
        binary = True
    urls = extract_urls(text) if text else []
    evidence_items = get_skill_evidence(path, text) if text else []
    evidence_by_url = {
        str(item.get("url")): item for item in evidence_items if item.get("url")
    }
    sources = [make_source(url, evidence_by_url) for url in urls]
    origin, modifications, verification = classify(path, text, urls)
    file_author = git_text("log", "-1", "--format=%an <%ae>", "--", path).strip() or None
    if binary:
        origin = "Unknown / Unverified"
        modifications = "Binary or non-UTF-8 content; manual visual/source inspection required."
        verification = "file_content_not_reviewed"
    content_type = (
        "agent-skill" if path.startswith("skills/") and path.endswith("SKILL.md")
        else "agent-profile" if path.startswith("agents/") and path.endswith("AGENT.md")
        else "integration-description" if path.startswith("integrations/") and path.endswith("INTEGRATION.md")
        else "python-source" if path.endswith(".py")
        else "workflow-configuration" if path.startswith(".github/workflows/")
        else "json-data" if path.endswith(".json")
        else "yaml-configuration" if path.endswith((".yml", ".yaml"))
        else "dependency-manifest" if path in {"requirements.txt", "pyproject.toml", "package.json"}
        else "research-document" if path.startswith("research/")
        else "documentation" if path.endswith(".md")
        else "configuration-or-metadata"
    )
    title = file_title(path, text) if text else Path(path).name
    return {
        "path": path,
        "title": title,
        "content_type": content_type,
        "origin_type": origin,
        "author": file_author,
        "copyright_holder": None,
        "source_url": sources[0]["url"] if sources else None,
        "primary_sources": sources,
        "license": None,
        "license_url": None,
        "attribution_required": bool(sources),
        "modifications": modifications,
        "verification_status": verification,
        "evidence": [
            {
                "type": "git-history",
                "detail": "Git commit author/committer metadata is recorded, but is not proof of legal authorship, assignment, or ownership.",
            },
            {
                "type": "file-review",
                "detail": "Text file included in the 2026-12-20 file-level inventory; licence assessment is limited to surfaced links and manual source review.",
            },
        ],
        "notes": (
            "No root project LICENSE/NOTICE was present at audit time. A public repository without a licence does not grant general permission to reuse, copy, adapt, or redistribute its copyrighted content. "
            "This record does not grant rights. Copyright holder and project-wide licence remain unverified."
        ),
    }

def build_registry() -> dict[str, Any]:
    files = discover_files()
    records = [build_record(path) for path in files]
    counts = Counter(item["origin_type"] for item in records)
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_on": "2026-12-20",
        "repository": "HotVampire/ai-skills-library",
        "branch_snapshot": "main",
        "snapshot_commit": git_text("rev-parse", "HEAD").strip() or None,
        "disclaimer": "Provenance and reference inventory only; not a legal opinion, ownership proof, licence grant, or certification of safe redistribution.",
        "record_count": len(records),
        "origin_type_counts": {key: counts.get(key, 0) for key in sorted(ORIGIN_TYPES)},
        "records": records,
    }

def validate_registry(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if payload.get("schema_version") != SCHEMA_VERSION:
        errors.append("unsupported schema_version")
    records = payload.get("records")
    if not isinstance(records, list):
        return errors + ["records must be an array"]
    paths: list[str] = []
    required = (
        "path", "title", "content_type", "origin_type", "author",
        "copyright_holder", "source_url", "primary_sources", "license",
        "license_url", "attribution_required", "modifications",
        "verification_status", "evidence", "notes",
    )
    for index, item in enumerate(records):
        if not isinstance(item, dict):
            errors.append(f"records[{index}] must be an object")
            continue
        missing = [key for key in required if key not in item]
        if missing:
            errors.append(f"records[{index}] missing: {', '.join(missing)}")
            continue
        path = item["path"]
        if not isinstance(path, str) or not path:
            errors.append(f"records[{index}].path must be non-empty")
            continue
        paths.append(path)
        if item["origin_type"] not in ORIGIN_TYPES:
            errors.append(f"{path}: unsupported origin_type {item['origin_type']!r}")
        if not isinstance(item["primary_sources"], list):
            errors.append(f"{path}: primary_sources must be an array")
        else:
            for source in item["primary_sources"]:
                if not isinstance(source, dict) or not isinstance(source.get("url"), str):
                    errors.append(f"{path}: each primary source needs a URL")
                    continue
                parsed = urlsplit(source["url"])
                if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                    errors.append(f"{path}: invalid source URL {source['url']!r}")
        if isinstance(item["license"], str) and item["license"].casefold() == "internal":
            errors.append(f"{path}: 'Internal' is not a recognised licence")
        if not isinstance(item["evidence"], list):
            errors.append(f"{path}: evidence must be an array")
    if len(paths) != len(set(paths)):
        errors.append("duplicate file paths in provenance registry")
    if payload.get("record_count") != len(records):
        errors.append("record_count does not match records length")
    actual = set(discover_files())
    registered = set(paths)
    missing_files = sorted(actual - registered)
    extra_files = sorted(registered - actual)
    if missing_files:
        errors.append(f"files missing provenance records: {missing_files[:20]}")
    if extra_files:
        errors.append(f"registry contains paths not in repository: {extra_files[:20]}")
    return errors

def check_registry() -> tuple[list[str], dict[str, int]]:
    try:
        payload = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        errors = validate_registry(payload)
    except (OSError, json.JSONDecodeError) as exc:
        return [str(exc)], {"records": 0, "unknown_licences": 0, "unknown_rightsholders": 0}
    records = payload.get("records", [])
    stats = {
        "records": len(records),
        "unknown_licences": sum(item.get("license") is None for item in records if isinstance(item, dict)),
        "unknown_rightsholders": sum(item.get("copyright_holder") is None for item in records if isinstance(item, dict)),
    }
    return errors, stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Regenerate the provenance registry")
    parser.add_argument("--check", action="store_true", help="Validate registry against repository files")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable result")
    args = parser.parse_args()
    if args.build or args.check:
        parser.error(
            "This is the frozen Phase 3.2 heuristic registry tool. "
            "Do not rebuild or use it for current provenance decisions; "
            "use scripts/library_registry.py instead."
        )
    if args.build:
        payload = build_registry()
        REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
        REGISTRY_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not args.build and not args.check:
        parser.error("choose --build and/or --check")
    try:
        payload = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        errors = validate_registry(payload)
    except (OSError, json.JSONDecodeError) as exc:
        errors = [str(exc)]
        payload = {}
    if args.json:
        print(json.dumps({"ok": not errors, "record_count": payload.get("record_count"), "origin_type_counts": payload.get("origin_type_counts"), "errors": errors}, ensure_ascii=False, indent=2))
    else:
        print(f"Provenance registry: {payload.get('record_count', 0)} records")
        for kind, count in (payload.get("origin_type_counts") or {}).items():
            print(f"  {kind}: {count}")
        for error in errors:
            print(f"FAIL: {error}")
        if not errors:
            print("PASS: registry schema, unique paths, URLs and repository coverage")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
