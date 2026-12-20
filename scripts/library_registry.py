#!/usr/bin/env python3
"""Build and validate the current personal knowledge library registry.

Repository files, catalogue objects, external references and licence evidence
are separate records. Unknown is the default; links and Git metadata do not
prove authorship, copyright ownership or permission.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "library-materials-registry.json"
SCHEMA_VERSION = 2
ORIGIN_TYPES = {"original_claimed", "third_party", "adapted", "quoted", "reference_only", "unknown"}
CATEGORIES = {
    "personal_original", "third_party_licensed", "third_party_unlicensed",
    "reference_only", "public_domain", "permission_granted", "unknown",
}
PERMISSIONS = (
    "storage_allowed", "modification_allowed", "redistribution_allowed",
    "commercial_use_allowed", "derivative_work_allowed",
)
SKIP_PARTS = {
    ".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache",
    ".ruff_cache", "node_modules",
}
URL_RE = re.compile(r"https?://[^\s<>\]\[|]+", re.IGNORECASE)
MD_LINK_RE = re.compile(r"!?\[([^\]]*)\]\((<[^>]+>|[^)]+)\)")
URL_KEYS = {"url", "source_url", "canonical_url", "license_url", "homepage", "repository_url"}

# Exact primary-source license texts / rights statements checked on 2026-12-20.
# These records describe the source scope only; they do not assert that source
# files are copied into this library, or that a licence applies beyond the scope.
RIGHTS_EVIDENCE = [
    ("agentskills-spec", "repository", "https://github.com/agentskills/agentskills", "LICENSE", "Apache-2.0", "https://github.com/agentskills/agentskills/blob/752b29a0a1a128b7baa6aad23203f6433cc0b24b/LICENSE", None, "752b29a0a1a128b7baa6aad23203f6433cc0b24b", "Root repository licence; exact source project only."),
    ("microsoft-skills", "repository", "https://github.com/microsoft/skills", "LICENSE", "MIT", "https://github.com/microsoft/skills/blob/d08b0c611440a5f78f15e677f9cbfe68303f9391/LICENSE", "Microsoft Corporation", "d08b0c611440a5f78f15e677f9cbfe68303f9391", "Repository README identifies the collection as work in progress; inspect files and contributor notices."),
    ("awesome-copilot", "repository", "https://github.com/github/awesome-copilot", "LICENSE", "MIT", "https://github.com/github/awesome-copilot/blob/db1ee1fbd1f1f177ac739d394841105989edf138/LICENSE", "GitHub, Inc.", "db1ee1fbd1f1f177ac739d394841105989edf138", "Root MIT notice checked. README says items are sourced from third-party developers; inspect each resource."),
    ("microsoftdocs-docs", "repository_path", "https://github.com/MicrosoftDocs/Agent-Skills", "documentation under LICENSE", "CC-BY-4.0", "https://github.com/MicrosoftDocs/Agent-Skills/blob/bc1bdbb8356f032232aa9f44ea4768b8e39c61df/LICENSE", None, "bc1bdbb8356f032232aa9f44ea4768b8e39c61df", "Documentation scope only; code uses a separate licence."),
    ("microsoftdocs-code", "repository_path", "https://github.com/MicrosoftDocs/Agent-Skills", "code under LICENSE-CODE", "MIT", "https://github.com/MicrosoftDocs/Agent-Skills/blob/bc1bdbb8356f032232aa9f44ea4768b8e39c61df/LICENSE-CODE", "Microsoft Corporation", "bc1bdbb8356f032232aa9f44ea4768b8e39c61df", "Code scope only; not the documentation licence."),
    ("anthropic-docx", "repository_path", "https://github.com/anthropics/skills", "skills/docx/", "Apache-2.0", "https://github.com/anthropics/skills/blob/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/docx/LICENSE.txt", None, "2c5958ecac7cee2b583967a2c4981d0f4a75c579", "Per-directory LICENSE.txt; no root-wide licence found."),
    ("anthropic-internal-comms", "repository_path", "https://github.com/anthropics/skills", "skills/internal-comms/", "Apache-2.0", "https://github.com/anthropics/skills/blob/b9e19e6f44773509fbdd7001d77ff41a49a486c1/skills/internal-comms/LICENSE.txt", None, "b9e19e6f44773509fbdd7001d77ff41a49a486c1", "Per-directory LICENSE.txt; no root-wide licence found."),
    ("anthropic-pdf", "repository_path", "https://github.com/anthropics/skills", "skills/pdf/", "Apache-2.0", "https://github.com/anthropics/skills/blob/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/pdf/LICENSE.txt", None, "2c5958ecac7cee2b583967a2c4981d0f4a75c579", "Per-directory LICENSE.txt; do not infer for other Skills."),
    ("designer-skills", "repository", "https://github.com/Owl-Listener/designer-skills", "LICENSE", "MIT", "https://github.com/Owl-Listener/designer-skills/blob/5d7f6f3d629732e515e61f08b0fa641df67a7fba/LICENSE", "MC Dean", "5d7f6f3d629732e515e61f08b0fa641df67a7fba", "Discovery reference only; no Skill text copied in this library."),
    ("office-agent-skills", "repository", "https://github.com/AlpaZZ/office-agent-skills", "LICENSE", "MIT", "https://github.com/AlpaZZ/office-agent-skills/blob/c2fa7eec14ff78e0f636a1beef74670109ebb8e5/LICENSE", "AlpaZZ", "c2fa7eec14ff78e0f636a1beef74670109ebb8e5", "Candidate reference only; no files copied."),
    ("vercel-skills-cli", "repository", "https://github.com/vercel-labs/skills", "LICENSE", "MIT", "https://github.com/vercel-labs/skills/blob/e173b8c88f2581cfdaa1b6767c6519a08155790e/LICENSE", "Vercel, Inc.", "e173b8c88f2581cfdaa1b6767c6519a08155790e", "The skills.sh CLI repository, not vercel-labs/agent-skills collection."),
    ("pyyaml", "dependency", "https://github.com/yaml/pyyaml", "LICENSE", "MIT", "https://github.com/yaml/pyyaml/blob/58d0cb7ee09954c67fabfbd714c5673b03e7a9e1/LICENSE", None, "58d0cb7ee09954c67fabfbd714c5673b03e7a9e1", "Runtime dependency only; PyYAML source is not vendored."),
    ("actions-checkout", "workflow_action", "https://github.com/actions/checkout", "LICENSE", "MIT", "https://github.com/actions/checkout/blob/bf4af63534d79cb0712d8c86d8f2404844fa5a79/LICENSE", "GitHub, Inc. and contributors", "bf4af63534d79cb0712d8c86d8f2404844fa5a79", "Workflow Action reference only; Action source is not vendored."),
    ("actions-setup-python", "workflow_action", "https://github.com/actions/setup-python", "LICENSE", "MIT", "https://github.com/actions/setup-python/blob/24b4fa76d2ebe67bab7963e3b18ab1bac1f7ebcc/LICENSE", "GitHub, Inc. and contributors", "24b4fa76d2ebe67bab7963e3b18ab1bac1f7ebcc", "Workflow Action reference only; Action source is not vendored."),
    ("paper-2507.21504", "article", "https://arxiv.org/abs/2507.21504", "arXiv v1", "CC-BY-4.0", "https://creativecommons.org/licenses/by/4.0/", None, "2507.21504v1", "arXiv record directly links the paper to CC BY 4.0; only bibliography and summary are stored."),
    ("paper-2503.16416", "article", "https://arxiv.org/abs/2503.16416", "arXiv v2, revised 2026-04-23", "CC-BY-NC-SA-4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/", None, "2503.16416v2", "arXiv record directly links this version to CC BY-NC-SA 4.0; separate publisher versions need separate review."),
    ("paper-2503.01935", "article", "https://arxiv.org/abs/2503.01935", "arXiv v2, revised 2026-11-18", "CC-BY-NC-SA-4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/", None, "2503.01935v2", "arXiv record directly links this version to CC BY-NC-SA 4.0."),
    ("paper-2603.08835", "article", "https://arxiv.org/abs/2603.08835", "arXiv v1", "CC-BY-4.0", "https://creativecommons.org/licenses/by/4.0/", None, "2603.08835v1", "Article CC BY 4.0; associated MASEval software separately states MIT."),
    ("paper-2606.05670", "article", "https://arxiv.org/abs/2606.05670", "arXiv v2, revised 2026-10-09", "arXiv non-exclusive license to distribute", "https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html", None, "2606.05670v2", "Non-exclusive distribution grant to arXiv, not a general public reuse licence."),
]

def git_output(*args: str) -> str:
    try:
        result = subprocess.run(
            ["git", *args], cwd=ROOT, check=True, capture_output=True,
            text=True, encoding="utf-8", errors="replace",
        )
        return result.stdout
    except (OSError, subprocess.CalledProcessError):
        return ""

def current_files() -> list[str]:
    output = git_output("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    names = {item.replace("\\", "/") for item in output.split("\0") if item}
    names.update(
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and not any(part in SKIP_PARTS for part in path.relative_to(ROOT).parts)
    )
    names.discard(REGISTRY.relative_to(ROOT).as_posix())
    return sorted(name for name in names if (ROOT / name).is_file())

def clean_url(raw: Any) -> str | None:
    if not isinstance(raw, str):
        return None
    value = raw.strip().strip("<>").rstrip(".,;:!?)]}>'\"\\")
    try:
        parsed = urlsplit(value)
    except ValueError:
        return None
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return None
    if any(fragment in value for fragment in ('\\"', "\\n", "\\t")):
        return None
    return value

def stable_id(prefix: str, value: str) -> str:
    return prefix + hashlib.sha256(value.encode("utf-8")).hexdigest()[:20]

def material_type(path: str) -> tuple[str, str]:
    if path.endswith("/SKILL.md"): return "agent_skill", "skill_collection"
    if path.endswith("/AGENT.md"): return "agent_profile", "role_template"
    if path.endswith("/INTEGRATION.md"): return "integration_card", "integration_reference"
    if path.startswith("research/"): return ("research_note" if path.endswith(".md") else "research_data"), "research_and_source_notes"
    if path.startswith("scripts/") or path.startswith("tests/"): return "project_code", "library_maintenance"
    if path.startswith("skills/"): return "skill_documentation", "skill_collection"
    if path.startswith("agents/"): return "agent_documentation", "role_templates"
    if path.startswith("integrations/"): return "integration_documentation", "integration_references"
    if path.startswith("rules/") or path.startswith("orchestration/"): return "governance_document", "governance_and_routing"
    if path.startswith(".github/"): return "workflow_configuration", "repository_automation"
    if path == "CATALOG.md" or path.startswith("catalog/"): return "catalogue", "generated_catalogue"
    if path == "templates/SKILL.md": return "skill_template", "template"
    return ("project_documentation" if path.endswith(".md") else "configuration_or_data"), "project_metadata"

def title_from_file(path: str, content: str) -> str:
    for line in content.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return Path(path).name

def add_source(source_map: dict[str, dict[str, Any]], url: str, file_path: str, label: str | None = None) -> None:
    entry = source_map.setdefault(url, {"title": label, "referenced_by": set()})
    if label and not entry.get("title"):
        entry["title"] = label
    entry["referenced_by"].add(file_path)

def extract_source_urls(path: str, content: str, source_map: dict[str, dict[str, Any]]) -> list[str]:
    urls: set[str] = set()
    for label, raw_target in MD_LINK_RE.findall(content):
        url = clean_url(raw_target.split()[0])
        if url:
            add_source(source_map, url, path, label.strip() or None)
            urls.add(url)

    front_match = re.match(r"\A---\s*\n(.*?)\n---", content, re.S)
    if front_match:
        try:
            from repo_validation import load_yaml
            front = load_yaml(front_match.group(1), source=path)
            metadata = front.get("metadata", {}) if isinstance(front, dict) else {}
            evidence = metadata.get("evidence", [])
            if isinstance(evidence, str):
                evidence = json.loads(evidence) if evidence else []
            if isinstance(evidence, list):
                for item in evidence:
                    if isinstance(item, dict):
                        url = clean_url(item.get("url"))
                        if url:
                            add_source(source_map, url, path, item.get("title"))
                            urls.add(url)
            for key in ("source_url", "canonical_url", "upstream_repository"):
                url = clean_url(metadata.get(key))
                if url:
                    add_source(source_map, url, path)
                    urls.add(url)
        except Exception:
            pass

    if Path(path).suffix.lower() == ".json":
        try:
            payload = json.loads(content)
            def walk(value: Any) -> None:
                if isinstance(value, dict):
                    for key, child in value.items():
                        if key.lower() in URL_KEYS and isinstance(child, str):
                            url = clean_url(child)
                            if url:
                                add_source(source_map, url, path, value.get("title"))
                                urls.add(url)
                        else:
                            walk(child)
                elif isinstance(value, list):
                    for child in value:
                        walk(child)
            walk(payload)
        except json.JSONDecodeError:
            pass

    for raw in URL_RE.findall(content):
        url = clean_url(raw)
        if url:
            add_source(source_map, url, path)
            urls.add(url)
    return sorted(urls)

def rights_records() -> list[dict[str, Any]]:
    result = []
    for (name, scope_type, scope_url, scope_path, license_name,
         license_url, holder, revision, notes) in RIGHTS_EVIDENCE:
        result.append({
            "id": "rights-" + name,
            "scope_type": scope_type,
            "scope_url": scope_url,
            "scope_path": scope_path,
            "license": license_name,
            "license_url": license_url,
            "license_verified": True,
            "copyright_holder": holder,
            "verification_date": "2026-12-20",
            "source_revision": revision,
            "evidence_url": scope_url if scope_type == "article" else license_url,
            "permission_scope": "Only the named work, path, repository, version or dependency under the stated licence/grant; not a statement that it is stored in this library.",
            "notes": notes,
        })
    return result

def make_file_records(paths: list[str], source_map: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    source_id_by_url = {url: stable_id("source-", url) for url in source_map}
    records = []
    for path in paths:
        try:
            content = (ROOT / path).read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            content = ""
        urls = extract_source_urls(path, content, source_map) if content else []
        kind, role = material_type(path)
        records.append({
            "record_id": stable_id("file-", path),
            "record_type": "repository_file",
            "path": path,
            "title": title_from_file(path, content) if content else Path(path).name,
            "material_type": kind,
            "collection_role": role,
            "origin_type": "unknown",
            "material_category": "unknown",
            "original_author": None,
            "copyright_holder": None,
            "source_url": None,
            "canonical_url": None,
            "license": None,
            "license_url": None,
            "license_verified": None,
            "attribution_required": None,
            "storage_allowed": None,
            "modification_allowed": None,
            "redistribution_allowed": None,
            "commercial_use_allowed": None,
            "derivative_work_allowed": None,
            "access_status": "present_in_local_repository",
            "verification_date": None,
            "inventory_date": "2026-12-20",
            "external_reference_refs": [source_id_by_url[url] for url in urls],
            "notes": "Repository-file inventory record. Its content origin, author, rightsholder, licence and permissions are not inferred from Git metadata, source links or local presence.",
        })
    return records

def make_source_records(source_map: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    records = []
    for url, value in sorted(source_map.items()):
        records.append({
            "record_id": stable_id("source-", url),
            "record_type": "external_reference",
            "title": value.get("title"),
            "source_url": url,
            "canonical_url": None,
            "material_type": "external_web_reference",
            "origin_type": "reference_only",
            "material_category": "reference_only",
            "original_author": None,
            "copyright_holder": None,
            "license": None,
            "license_url": None,
            "license_verified": None,
            "attribution_required": None,
            "storage_allowed": None,
            "modification_allowed": None,
            "redistribution_allowed": None,
            "commercial_use_allowed": None,
            "derivative_work_allowed": None,
            "access_status": "referenced_not_independently_fetched",
            "verification_date": None,
            "referenced_by": sorted(value["referenced_by"]),
            "notes": "Only a link/reference is recorded. The linked work is not asserted to be copied or stored; no rights or licence are inferred from the URL.",
        })
    return records

def explicit_permission(metadata: dict[str, Any], field: str) -> bool | None:
    value = metadata.get(field)
    if isinstance(value, bool):
        return value
    if isinstance(value, str) and value.casefold() in {"true", "false"}:
        return value.casefold() == "true"
    return None

def resolve_origin(metadata: dict[str, Any]) -> str:
    """Use only an explicit, valid origin_type; never infer from URL presence."""
    value = metadata.get("origin_type")
    return value if isinstance(value, str) and value in ORIGIN_TYPES else "unknown"

def make_catalogue_items(file_records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    import build_catalog
    by_path = {item["path"]: item for item in file_records}
    items = []
    for entry in build_catalog.collect_records():
        path = entry["path"]
        file_record = by_path.get(path)
        if file_record is None:
            continue
        metadata: dict[str, Any] = {}
        try:
            front, _ = build_catalog.parse_front_matter(ROOT / path)
            metadata = front.get("metadata", front) if isinstance(front, dict) else {}
        except Exception:
            metadata = {}
        category = metadata.get("material_category")
        if category not in CATEGORIES:
            category = "unknown"
        declared_license = metadata.get("license") or metadata.get("license_id")
        if isinstance(declared_license, str) and declared_license.strip().casefold() == "internal":
            declared_license = None
        def metadata_url(field: str) -> str | None:
            raw_value = metadata.get(field)
            if raw_value in (None, ""):
                return None
            cleaned = clean_url(raw_value)
            # Preserve a malformed non-empty value so validation can report it,
            # rather than silently converting a bad URL into an unknown value.
            return cleaned if cleaned is not None else str(raw_value).strip()

        items.append({
            "record_id": stable_id("item-", f"{entry['kind']}:{entry['id']}"),
            "record_type": "catalogue_item",
            "catalog_id": entry["id"],
            "item_kind": entry["kind"],
            "title": entry["name"],
            "description": entry.get("description") or entry.get("summary"),
            "material_type": entry["kind"],
            "origin_type": resolve_origin(metadata),
            "material_category": category,
            "original_author": metadata.get("original_author") or None,
            "copyright_holder": metadata.get("copyright_holder") or None,
            "source_url": metadata_url("source_url"),
            "canonical_url": metadata_url("canonical_url"),
            "upstream_repository": metadata_url("upstream_repository"),
            "license": declared_license if isinstance(declared_license, str) else None,
            "license_url": metadata_url("license_url"),
            "license_verified": explicit_permission(metadata, "license_verified"),
            "attribution_required": explicit_permission(metadata, "attribution_required"),
            "storage_allowed": explicit_permission(metadata, "storage_allowed"),
            "modification_allowed": explicit_permission(metadata, "modification_allowed"),
            "redistribution_allowed": explicit_permission(metadata, "redistribution_allowed"),
            "commercial_use_allowed": explicit_permission(metadata, "commercial_use_allowed"),
            "derivative_work_allowed": explicit_permission(metadata, "derivative_work_allowed"),
            "access_status": "catalogued_local_file",
            "verification_date": metadata.get("verification_date") or None,
            "file_path": path,
            "external_reference_refs": file_record["external_reference_refs"],
            "legacy_source_type": metadata.get("source_type") or None,
            "notes": "Catalogue object is distinct from its local file and external references. Legacy source_type is preserved for traceability only and is not evidence of authorship, provenance or permission.",
        })
    return items

def rights_review_queue() -> list[dict[str, Any]]:
    """Unresolved source-scope checks; these are not verified licence grants."""
    return [
        {
            "id": "review-springer-10.1007-s10462-026-11678-4",
            "source_url": "https://link.springer.com/article/10.1007/s10462-026-11678-4",
            "status": "needs_primary_rights_confirmation",
            "prior_evidence": "Phase 3.2 reported CC BY-NC-ND 4.0 from Rights and Permissions.",
            "current_result": "The Phase 3.3 page extraction did not expose the actual rights statement; therefore it is not counted among verified rights_evidence.",
            "next_action": "Open the publisher Rights and Permissions panel for the exact Version of Record and capture its licence URL and date before reuse.",
        },
        {
            "id": "review-anthropics-skills-per-directory",
            "source_url": "https://github.com/anthropics/skills",
            "status": "folder_scope_required",
            "prior_evidence": "Root LICENSE was not found in the checked root API endpoint; per-directory Apache-2.0 notices were verified for selected folders.",
            "current_result": "The selected per-directory licences do not establish a licence for other Skills in the repository.",
            "next_action": "For each specific Skill considered for copying, inspect that exact folder for LICENSE, NOTICE and source headers.",
        },
        {
            "id": "review-vercel-agent-skills",
            "source_url": "https://github.com/vercel-labs/agent-skills",
            "status": "unverified",
            "prior_evidence": "Phase 3.2 did not establish a root-wide licence.",
            "current_result": "No confirmed licence scope for an individual Skill was recorded in this phase; no files were copied.",
            "next_action": "Inspect the exact Skill path, its history and any folder-level licence before downloading/adapting.",
        },
        {
            "id": "review-openai-plugins",
            "source_url": "https://github.com/openai/plugins",
            "status": "unverified",
            "prior_evidence": "The root LICENSE endpoint returned 404; plugin examples may have their own manifest or conditions.",
            "current_result": "No general repository licence was confirmed; one plugin manifest observation must not be extrapolated to every plugin.",
            "next_action": "Inspect the exact plugin directory, manifest, notices and all files before reusing any material.",
        },
        {
            "id": "review-openai-skills",
            "source_url": "https://github.com/openai/skills",
            "status": "unverified",
            "prior_evidence": "The checked root listing did not expose a LICENSE; the repository README marks the collection deprecated.",
            "current_result": "No individual content is copied; no licence grant is inferred.",
            "next_action": "Prefer the current official source and check the exact file/version before any reuse.",
        },
    ]


def matching_rights_evidence(source_url: str, rights: list[dict[str, Any]]) -> list[str]:
    """Link only evidence whose exact repository/file/article scope matches the URL."""
    try:
        source = urlsplit(source_url)
    except ValueError:
        return []
    matches: list[str] = []
    for evidence in rights:
        scope_type = evidence.get("scope_type")
        scope_url = evidence.get("scope_url")
        license_url = evidence.get("license_url")
        if source_url == license_url:
            matches.append(evidence["id"])
            continue
        try:
            scope = urlsplit(scope_url or "")
        except ValueError:
            continue
        same_repository = (
            source.scheme == scope.scheme
            and source.netloc.casefold() == scope.netloc.casefold()
            and source.path.rstrip("/").startswith(scope.path.rstrip("/") + "/")
        )
        if scope_type in {"repository", "dependency", "workflow_action"}:
            if same_repository:
                matches.append(evidence["id"])
        elif scope_type == "repository_path":
            # Only machine-readable folder scopes may be propagated to a file URL.
            scope_path = evidence.get("scope_path")
            if (
                same_repository
                and isinstance(scope_path, str)
                and scope_path.startswith(("skills/", "docs/", "src/", "code/"))
                and f"/{scope_path.rstrip('/')}/" in source.path
            ):
                matches.append(evidence["id"])
        elif scope_type == "article":
            if source_url.rstrip("/") == str(scope_url).rstrip("/"):
                matches.append(evidence["id"])
    return sorted(set(matches))


def build_registry() -> dict[str, Any]:
    paths = current_files()
    source_map: dict[str, dict[str, Any]] = {}
    # Collect all URLs first, then build stable source IDs and file references.
    for path in paths:
        try:
            content = (ROOT / path).read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            content = ""
        if content:
            extract_source_urls(path, content, source_map)
    file_records = make_file_records(paths, source_map)
    source_records = make_source_records(source_map)
    catalogue_items = make_catalogue_items(file_records)
    rights = rights_records()
    rights_by_id = {item["id"]: item for item in rights}
    for source in source_records:
        source["rights_evidence_refs"] = matching_rights_evidence(source["source_url"], rights)
    pending_reviews = rights_review_queue()
    return {
        "schema_version": SCHEMA_VERSION,
        "registry_type": "personal_knowledge_library",
        "generated_on": "2026-12-20",
        "repository": {
            "name": "HotVampire/ai-skills-library",
            "branch": git_output("branch", "--show-current").strip() or None,
            "generation_base_commit": git_output("rev-parse", "HEAD").strip() or None,
            "visibility_at_check": "public",
            "visibility_checked_on": "2026-12-20",
            "visibility_evidence": "GitHub repository metadata returned private=false. Recorded for awareness only; no settings changed.",
            "root_license_present": False,
            "root_notice_present": False,
        },
        "governance": {
            "purpose": "Personal knowledge library and collection of useful Skills, instructions, role templates, articles, tools, research and references.",
            "owner_authorship_claim": False,
            "default_origin_type": "unknown",
            "default_material_category": "unknown",
            "default_copyright_holder": None,
            "default_license": None,
            "permissions_inference": "No permission is inferred from public availability, a URL, local presence, Git author metadata or missing licence metadata.",
            "cataloguing_rights": "Finding, describing, classifying and linking works does not make the curator the author or rightsholder of those works.",
            "record_model": "repository_file records identify local files; catalogue_item records identify reusable catalogue entries; external_reference records identify links; rights_evidence records document scoped primary-source licences.",
            "phase_3_2_snapshot": {
                "registry_path": "research/content-provenance-registry.json",
                "tool_path": "scripts/provenance_audit.py",
                "commit": "c57e8e4b5efbf23702e3077e3eae14a1e3ceef8b",
                "historical_note": "Preserved unchanged as a Phase 3.2 snapshot. Original/Referenced classifications were URL-based heuristics and are not proof of authorship or origin.",
            },
        },
        "category_definitions": {
            "personal_original": "Use only after original authorship and authority to make that claim are affirmatively confirmed.",
            "third_party_licensed": "Third-party work whose licence is verified for this exact work, version and file scope.",
            "third_party_unlicensed": "Third-party work for which a scoped primary-source check found no licence or permission; not a legal conclusion.",
            "reference_only": "A source link, citation or independently written short description; no full external copy is asserted.",
            "public_domain": "A work with evidence for public-domain status under applicable jurisdiction and term.",
            "permission_granted": "A work with separate written permission and exact scope/conditions recorded.",
            "unknown": "Default when material origin or rights cannot be established with evidence.",
        },
        "record_counts": {
            "files": len(file_records),
            "catalogue_items": len(catalogue_items),
            "external_references": len(source_records),
            "rights_evidence": len(rights),
            "pending_rights_checks": len(pending_reviews),
        },
        "file_records": file_records,
        "catalogue_items": catalogue_items,
        "source_records": source_records,
        "rights_evidence": rights,
        "pending_rights_checks": pending_reviews,
        "disclaimer": "Traceability and governance inventory only; not legal advice, copyright-title evidence, permission grant or legal clearance.",
    }

def valid_url(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        return False

def validate_material_record(record: dict[str, Any], errors: list[str]) -> None:
    record_id = record.get("record_id", record.get("path", "<unknown>"))
    origin = record.get("origin_type")
    category = record.get("material_category")
    if origin not in ORIGIN_TYPES:
        errors.append(f"{record_id}: invalid origin_type {origin!r}")
    if category not in CATEGORIES:
        errors.append(f"{record_id}: invalid material_category {category!r}")
    if category == "unknown":
        for field in PERMISSIONS:
            if record.get(field) is not None:
                errors.append(f"{record_id}: unknown category must leave {field}=null")
    if category == "personal_original":
        if origin != "original_claimed" or not record.get("original_author") or not record.get("copyright_holder"):
            errors.append(f"{record_id}: personal_original requires explicit author and confirmed rightsholder")
    if category == "third_party_licensed":
        if origin not in {"third_party", "adapted", "quoted"} or record.get("license_verified") is not True:
            errors.append(f"{record_id}: third_party_licensed requires third-party origin and a verified licence")
        if not record.get("license") or not valid_url(record.get("license_url")):
            errors.append(f"{record_id}: third_party_licensed requires licence name and URL")
    if category == "third_party_unlicensed":
        if origin not in {"third_party", "adapted", "quoted"}:
            errors.append(f"{record_id}: third_party_unlicensed requires third-party/adapted/quoted origin")
        if record.get("license") is not None or record.get("license_verified") is not False:
            errors.append(f"{record_id}: third_party_unlicensed requires a scoped negative licence check")
    if category == "reference_only":
        if origin != "reference_only" or not valid_url(record.get("source_url")):
            errors.append(f"{record_id}: reference_only requires origin=reference_only and valid source_url")
    if category == "public_domain" and (not record.get("public_domain_basis") or not record.get("verification_date")):
        errors.append(f"{record_id}: public_domain requires documented basis and verification date")
    if category == "permission_granted" and (
        not valid_url(record.get("permission_evidence_url")) or not record.get("permission_scope")
    ):
        errors.append(f"{record_id}: permission_granted requires evidence URL and exact scope")
    if isinstance(record.get("license"), str) and record["license"].strip().casefold() == "internal":
        errors.append(f"{record_id}: 'Internal' is a pseudo-licence, not a permission grant")
    for field in ("source_url", "canonical_url", "upstream_repository", "license_url"):
        if record.get(field) is not None and not valid_url(record.get(field)):
            errors.append(f"{record_id}: invalid {field}")
    if record.get("license_verified") is True and (
        not record.get("license") or not valid_url(record.get("license_url"))
    ):
        errors.append(f"{record_id}: license_verified=true requires licence name and URL")
    if "project_license" in record or "repository_license_applied" in record:
        errors.append(f"{record_id}: project-wide licence cannot be applied to an individual material")

def validate_registry(payload: dict[str, Any], expected_files: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    if payload.get("schema_version") != SCHEMA_VERSION or payload.get("registry_type") != "personal_knowledge_library":
        errors.append("unsupported registry schema_version or registry_type")
    for key in ("file_records", "catalogue_items", "source_records", "rights_evidence", "pending_rights_checks"):
        if not isinstance(payload.get(key), list):
            errors.append(f"{key} must be an array")
    if errors:
        return errors

    files = payload["file_records"]
    catalogue_items = payload["catalogue_items"]
    sources = payload["source_records"]
    rights = payload["rights_evidence"]
    valid_rights_ids = {x.get("id") for x in rights if isinstance(x, dict)}
    file_paths: list[str] = []
    all_records = files + catalogue_items + sources
    record_ids = [x.get("record_id") for x in all_records if isinstance(x, dict)]
    if len(record_ids) != len(set(record_ids)):
        errors.append("duplicate record_id values")
    source_ids = {x.get("record_id") for x in sources if isinstance(x, dict)}

    for record in files:
        if not isinstance(record, dict):
            errors.append("file_records must contain objects")
            continue
        file_paths.append(record.get("path"))
        validate_material_record(record, errors)
        for field in ("path", "title", "material_type", "collection_role", "inventory_date", "notes"):
            if not isinstance(record.get(field), str) or not record[field]:
                errors.append(f"{record.get('path')}: missing/empty {field}")
        refs = record.get("external_reference_refs")
        if not isinstance(refs, list) or any(ref not in source_ids for ref in refs):
            errors.append(f"{record.get('path')}: external_reference_refs contains unknown source IDs")
        if record.get("source_url") is not None and not valid_url(record.get("source_url")):
            errors.append(f"{record.get('path')}: invalid source_url")

    if len(file_paths) != len(set(file_paths)):
        errors.append("duplicate file paths")

    catalogue_keys: list[tuple[str, str]] = []
    for item in catalogue_items:
        if not isinstance(item, dict):
            errors.append("catalogue_items must contain objects")
            continue
        validate_material_record(item, errors)
        catalogue_keys.append((str(item.get("item_kind")), str(item.get("catalog_id"))))
        if item.get("record_type") != "catalogue_item":
            errors.append(f"{item.get('record_id')}: invalid catalogue item record_type")
        if item.get("file_path") not in file_paths:
            errors.append(f"{item.get('record_id')}: file_path is not registered")
        refs = item.get("external_reference_refs")
        if not isinstance(refs, list) or any(ref not in source_ids for ref in refs):
            errors.append(f"{item.get('record_id')}: external_reference_refs contains unknown source IDs")
        if item.get("legacy_source_type") == "internal" and item.get("origin_type") != "unknown":
            errors.append(f"{item.get('record_id')}: legacy source_type=internal cannot prove origin")
    if len(catalogue_keys) != len(set(catalogue_keys)):
        errors.append("duplicate catalogue item keys")
    try:
        import build_catalog
        expected_items = {(x["kind"], x["id"]) for x in build_catalog.collect_records()}
        if set(catalogue_keys) != expected_items:
            errors.append(
                f"catalogue item coverage mismatch: missing={sorted(expected_items-set(catalogue_keys))}, "
                f"extra={sorted(set(catalogue_keys)-expected_items)}"
            )
    except Exception as exc:
        errors.append(f"cannot reconcile catalogue items: {exc}")

    for source in sources:
        if not isinstance(source, dict):
            errors.append("source_records must contain objects")
            continue
        record_id = source.get("record_id")
        validate_material_record(source, errors)
        if source.get("record_type") != "external_reference":
            errors.append(f"{record_id}: invalid source record_type")
        if not valid_url(source.get("source_url")):
            errors.append(f"{record_id}: invalid source_url")
        if source.get("origin_type") != "reference_only" or source.get("material_category") != "reference_only":
            errors.append(f"{record_id}: external reference must be reference_only")
        refs = source.get("referenced_by")
        if not isinstance(refs, list) or not refs:
            errors.append(f"{record_id}: referenced_by must be a non-empty list")
        elif any(path not in file_paths for path in refs):
            errors.append(f"{record_id}: referenced_by contains an unknown file path")
        if source.get("license_verified") is not True and any(source.get(field) is not None for field in PERMISSIONS):
            errors.append(f"{record_id}: unverified reference must not assert permissions")
        linked_rights = source.get("rights_evidence_refs")
        if not isinstance(linked_rights, list) or any(ref not in valid_rights_ids for ref in linked_rights):
            errors.append(f"{record_id}: rights_evidence_refs contains unknown evidence IDs")

    rights_ids = [x.get("id") for x in rights if isinstance(x, dict)]
    if len(rights_ids) != len(set(rights_ids)):
        errors.append("duplicate rights evidence IDs")
    for item in rights:
        if not isinstance(item, dict):
            errors.append("rights_evidence must contain objects")
            continue
        rid = item.get("id")
        if item.get("license_verified") is not True or not item.get("license"):
            errors.append(f"{rid}: rights evidence needs primary-source verified licence/grant")
        if item.get("scope_type") not in {"repository", "repository_path", "dependency", "workflow_action", "article"}:
            errors.append(f"{rid}: invalid scope_type")
        for field in ("scope_url", "license_url", "evidence_url"):
            if not valid_url(item.get(field)):
                errors.append(f"{rid}: invalid {field}")
        if not item.get("permission_scope") or not item.get("notes"):
            errors.append(f"{rid}: rights scope and notes are required")

    pending = payload["pending_rights_checks"]
    pending_ids = [x.get("id") for x in pending if isinstance(x, dict)]
    if len(pending_ids) != len(set(pending_ids)):
        errors.append("duplicate pending rights check IDs")
    for item in pending:
        if not isinstance(item, dict):
            errors.append("pending_rights_checks must contain objects")
            continue
        if not item.get("id") or not valid_url(item.get("source_url")) or item.get("status") == "verified":
            errors.append(f"{item.get('id')}: invalid or incorrectly verified pending rights check")
        if not item.get("next_action"):
            errors.append(f"{item.get('id')}: pending rights check needs next_action")

    expected_counts = {
        "files": len(files),
        "catalogue_items": len(catalogue_items),
        "external_references": len(sources),
        "rights_evidence": len(rights),
        "pending_rights_checks": len(pending),
    }
    if payload.get("record_counts") != expected_counts:
        errors.append("record_counts does not reconcile with registry arrays")
    expected_paths = set(expected_files if expected_files is not None else current_files())
    if set(file_paths) != expected_paths:
        errors.append(
            f"file coverage mismatch: missing={sorted(expected_paths-set(file_paths))[:20]}, "
            f"extra={sorted(set(file_paths)-expected_paths)[:20]}"
        )
    return errors

def check_registry() -> tuple[list[str], dict[str, int]]:
    try:
        payload = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [str(exc)], {
            "files": 0, "catalogue_items": 0, "unknown_catalogue_items": 0,
            "external_references": 0, "rights_evidence": 0, "pending_rights_checks": 0, "unknown_file_rights": 0,
        }
    errors = validate_registry(payload)
    counts = payload.get("record_counts", {})
    stats = {
        "files": counts.get("files", 0),
        "catalogue_items": counts.get("catalogue_items", 0),
        "unknown_catalogue_items": sum(
            item.get("material_category") == "unknown"
            for item in payload.get("catalogue_items", []) if isinstance(item, dict)
        ),
        "external_references": counts.get("external_references", 0),
        "rights_evidence": counts.get("rights_evidence", 0),
        "pending_rights_checks": counts.get("pending_rights_checks", 0),
        "unknown_file_rights": sum(
            item.get("material_category") == "unknown"
            for item in payload.get("file_records", []) if isinstance(item, dict)
        ),
    }
    return errors, stats

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.build:
        payload = build_registry()
        REGISTRY.parent.mkdir(parents=True, exist_ok=True)
        REGISTRY.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not args.build and not args.check:
        parser.error("choose --build and/or --check")
    errors, stats = check_registry()
    if args.json:
        print(json.dumps({"ok": not errors, **stats, "errors": errors}, ensure_ascii=False, indent=2))
    else:
        for key, value in stats.items():
            print(f"{key}: {value}")
        for error in errors:
            print("FAIL: " + error)
        if not errors:
            print("PASS: personal-library registry schema, relationships and file coverage are valid")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
