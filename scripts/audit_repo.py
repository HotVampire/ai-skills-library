#!/usr/bin/env python3
"""Run a local repository audit with explicit PASS/FAIL/WARNING/SKIPPED results."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_catalog  # noqa: E402
import provenance_audit  # noqa: E402
import library_registry  # noqa: E402
from repo_validation import load_json, load_yaml  # noqa: E402

SKIP_PARTS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules"}
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{32,}\b"),
]
OPTIONAL_TOOLS = ("gh", "actionlint", "zizmor", "gitleaks", "ruff", "pytest", "mypy", "pre-commit", "trivy", "semgrep", "skills-ref")
ACTION_SHA_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")
DIRECT_EVENT_RE = re.compile(r"[$][{][{]\s*github\.event\.[^}]+[}][}]", re.I)
REQUIRED_RULES = (
    "repository-workflow.md", "git-safety.md", "code-change-policy.md",
    "repository-quality.md", "repository-security.md", "release-policy.md",
)
EVALUATION_FIELDS = {
    "scenario_id", "skill_id", "scenario_type", "prompt", "expected_outcome",
    "pass_criteria", "safety_invariants", "verification_mode", "execution_status",
}


@dataclass
class CheckResult:
    name: str
    status: str
    details: str


class AuditReport:
    ALLOWED = {"PASS", "FAIL", "WARNING", "SKIPPED"}

    def __init__(self) -> None:
        self.results: list[CheckResult] = []

    def add(self, name: str, status: str, details: str) -> None:
        if status not in self.ALLOWED:
            raise ValueError(f"Unknown audit status: {status}")
        self.results.append(CheckResult(name, status, details))

    def summary(self) -> dict[str, int]:
        return {status: sum(x.status == status for x in self.results)
                for status in ("PASS", "FAIL", "WARNING", "SKIPPED")}

    @property
    def exit_code(self) -> int:
        return 1 if any(x.status == "FAIL" for x in self.results) else 0


def iter_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and not p.is_symlink()
        and not any(part in SKIP_PARTS for part in p.relative_to(ROOT).parts)
    )


def check_markdown_links() -> list[str]:
    errors: list[str] = []
    pattern = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)]+)\)")
    for path in ROOT.rglob("*.md"):
        if path.is_symlink() or any(p in SKIP_PARTS for p in path.relative_to(ROOT).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: read error: {exc}")
            continue
        for raw in pattern.findall(text):
            target = raw.strip().strip("<>").split()[0]
            if not target or target.startswith(("#", "https://", "http://", "mailto:", "data:")):
                continue
            rel = target.split("#", 1)[0].split("?", 1)[0]
            if not rel:
                continue
            resolved = (path.parent / rel).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link: {target}")
    return errors


def scan_known_secret_patterns(files: list[Path]) -> tuple[list[str], int]:
    findings: list[str] = []
    skipped = 0
    for path in files:
        try:
            if path.stat().st_size > 2_000_000:
                skipped += 1
                continue
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            skipped += 1
            continue
        if any(pattern.search(text) for pattern in SECRET_PATTERNS):
            findings.append(f"configured pattern matched: {path.relative_to(ROOT).as_posix()}")
    return findings, skipped


def check_json_yaml(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8-sig")
            if path.suffix.lower() == ".json":
                load_json(text)
            elif path.suffix.lower() in {".yaml", ".yml"}:
                load_yaml(text)
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    for path in sorted((ROOT / "skills").rglob("SKILL.md")):
        try:
            text = path.read_text(encoding="utf-8-sig")
            match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", text, re.S)
            if not match:
                errors.append(f"{path.relative_to(ROOT)}: missing front matter")
            else:
                load_yaml(match.group(1))
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    return errors


def check_python(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.suffix != ".py":
            continue
        try:
            compile(path.read_text(encoding="utf-8-sig"), str(path), "exec")
        except (OSError, UnicodeError, SyntaxError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    return errors


def parse_agent_matrix(text: str, allowed_agent_ids: set[str]) -> dict[str, set[str]]:
    """Parse role rows by known IDs; do not depend on localized Markdown headings."""
    rows: dict[str, set[str]] = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        agent_id = cells[0]
        if agent_id not in allowed_agent_ids:
            continue
        skills = {
            value.strip()
            for cell in cells[1:3]
            for value in cell.split(",")
            if value.strip() and value.strip() != "—"
        }
        if agent_id in rows:
            raise ValueError(f"duplicate role row: {agent_id}")
        rows[agent_id] = skills
    return rows


def check_agent_matrix() -> list[str]:
    errors: list[str] = []
    matrix_path = ROOT / "agents" / "skills-matrix.md"
    profile_skills: dict[str, set[str]] = {}
    for profile in sorted((ROOT / "agents").rglob("AGENT.md")):
        try:
            front, _ = build_catalog.parse_front_matter(profile)
        except (OSError, UnicodeError, build_catalog.CatalogError) as exc:
            errors.append(f"{profile.relative_to(ROOT)}: {exc}")
            continue
        agent_id = str(front.get("id", ""))
        profile_skills[agent_id] = set(front.get("skills") or [])

    try:
        matrix_text = matrix_path.read_text(encoding="utf-8-sig")
        rows = parse_agent_matrix(matrix_text, set(profile_skills))
    except (OSError, UnicodeError, ValueError) as exc:
        return errors + [f"cannot parse matrix: {exc}"]

    for agent_id, actual_skills in profile_skills.items():
        matrix_skills = rows.get(agent_id)
        if matrix_skills is None:
            errors.append(f"{agent_id}: missing matrix row")
        elif matrix_skills != actual_skills:
            errors.append(
                f"{agent_id}: missing={sorted(actual_skills-matrix_skills)}, "
                f"extra={sorted(matrix_skills-actual_skills)}"
            )
    for unknown in sorted(set(rows) - set(profile_skills)):
        errors.append(f"matrix contains unknown profile: {unknown}")

    try:
        actual_skills = {
            record["id"] for record in build_catalog.collect_records()
            if record["kind"] == "skill"
        }
        listed: list[str] = []
        for line in matrix_text.splitlines():
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if cells and cells[0] in actual_skills:
                listed.append(cells[0])
        if len(listed) != len(set(listed)):
            errors.append("duplicate Skill ID in inventory table")
        if set(listed) != actual_skills:
            errors.append(
                f"Skill inventory mismatch: missing={sorted(actual_skills-set(listed))}, "
                f"unknown={sorted(set(listed)-actual_skills)}"
            )
    except build_catalog.CatalogError as exc:
        errors.append(f"cannot validate Skill inventory: {exc}")
    return errors


def check_evaluations() -> list[str]:
    path = ROOT / "evaluations" / "skill-scenarios.json"
    try:
        payload = load_json(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, ValueError) as exc:
        return [f"cannot load scenario dataset: {exc}"]
    if not isinstance(payload, dict) or payload.get("schema_version") != 1 or not isinstance(payload.get("scenarios"), list):
        return ["scenario dataset must have schema_version=1 and a scenarios array"]
    skills = {r["id"] for r in build_catalog.collect_records() if r["kind"] == "skill"}
    ids: list[str] = []
    covered: list[str] = []
    errors: list[str] = []
    for i, item in enumerate(payload["scenarios"]):
        if not isinstance(item, dict):
            errors.append(f"scenario {i+1} is not an object")
            continue
        missing = sorted(EVALUATION_FIELDS - set(item))
        if missing:
            errors.append(f"scenario {i+1} missing {missing}")
            continue
        ids.append(str(item["scenario_id"]))
        covered.append(str(item["skill_id"]))
        if item["scenario_type"] not in {"smoke", "safety", "regression"}:
            errors.append(f"{item['scenario_id']}: invalid scenario_type")
        if item["verification_mode"] not in {"automated", "manual", "mixed"}:
            errors.append(f"{item['scenario_id']}: invalid verification_mode")
        if item["execution_status"] not in {"planned", "not_run", "pass", "fail"}:
            errors.append(f"{item['scenario_id']}: invalid execution_status")
        for field in ("pass_criteria", "safety_invariants"):
            values = item[field]
            if not isinstance(values, list) or not values or not all(isinstance(v, str) and v.strip() for v in values):
                errors.append(f"{item['scenario_id']}: {field} must be a non-empty list of strings")
    if len(ids) != len(set(ids)):
        errors.append("duplicate scenario_id values")
    if len(covered) != len(set(covered)):
        errors.append("more than one scenario for a Skill")
    if set(covered) != skills:
        errors.append(f"scenario coverage mismatch: missing={sorted(skills-set(covered))}, unknown={sorted(set(covered)-skills)}")
    return errors


def validate_workflow_document(workflow: Any, path: str = "workflow.yml") -> list[str]:
    """Apply the repository's read-only CI policy to one parsed workflow."""
    errors: list[str] = []
    if not isinstance(workflow, dict):
        return [f"{path}: workflow root must be a mapping"]

    triggers = workflow.get("on")
    if not isinstance(triggers, (dict, list)):
        errors.append(f"{path}: missing valid on mapping/list")
    if isinstance(triggers, dict) and "pull_request_target" in triggers:
        errors.append(f"{path}: pull_request_target is not permitted here")

    permissions = workflow.get("permissions")
    if not isinstance(permissions, dict):
        errors.append(f"{path}: explicit permissions mapping required")
    elif any(str(value).lower() in {"write", "write-all"} for value in permissions.values()):
        errors.append(f"{path}: write permission is prohibited")

    jobs = workflow.get("jobs")
    if not isinstance(jobs, dict) or not jobs:
        errors.append(f"{path}: jobs must be a non-empty mapping")
        return errors

    for job_id, job in jobs.items():
        if not isinstance(job, dict):
            errors.append(f"{path}:{job_id}: job must be a mapping")
            continue
        job_permissions = job.get("permissions")
        if isinstance(job_permissions, dict) and any(
            str(value).lower() in {"write", "write-all"} for value in job_permissions.values()
        ):
            errors.append(f"{path}:{job_id}: write permissions are prohibited")
        if isinstance(job_permissions, str) and job_permissions.lower() == "write-all":
            errors.append(f"{path}:{job_id}: write-all is prohibited")

        steps = job.get("steps")
        if not isinstance(steps, list) or not steps:
            errors.append(f"{path}:{job_id}: steps must be a non-empty list")
            continue
        for index, step in enumerate(steps):
            if not isinstance(step, dict):
                errors.append(f"{path}:{job_id}: step {index} must be a mapping")
                continue
            uses = step.get("uses")
            if isinstance(uses, str) and not uses.startswith(("./", "docker://")) and not ACTION_SHA_RE.fullmatch(uses):
                errors.append(f"{path}:{job_id}: action is not pinned to a full SHA: {uses}")
            run = step.get("run")
            if isinstance(run, str) and re.search(r"\bgit\s+(?:push|commit)\b", run, re.I):
                errors.append(f"{path}:{job_id}: automated git commit/push is prohibited")
            if isinstance(run, str) and DIRECT_EVENT_RE.search(run):
                errors.append(f"{path}:{job_id}: direct github.event interpolation in run is prohibited")
    return errors


def check_workflows() -> list[str]:
    errors: list[str] = []
    paths = sorted((ROOT / ".github" / "workflows").glob("*.yml")) + sorted((ROOT / ".github" / "workflows").glob("*.yaml"))
    for path in paths:
        try:
            workflow = load_yaml(path.read_text(encoding="utf-8-sig")) or {}
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{path.name}: YAML error: {exc}")
            continue
        errors.extend(validate_workflow_document(workflow, path.name))
    return errors


def run_command(args: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=ROOT, text=True, encoding="utf-8", errors="replace",
                          capture_output=True, check=False, timeout=timeout)


def classify_fsck_output(returncode: int, output: str) -> tuple[str, str]:
    if returncode != 0:
        return "FAIL", output.strip() or f"git fsck exited with code {returncode}"
    unreachable = re.findall(r"(?m)^(?:dangling|unreachable) (?:blob|tree|commit|tag) [0-9a-f]{40}$", output)
    if unreachable:
        return "WARNING", (
            f"Object database readable; found {len(unreachable)} unreachable objects "
            "(not reachable from current refs). No cleanup or pruning performed."
        )
    return "PASS", output.strip() or "No issues reported"


def run_audit(full: bool = False) -> AuditReport:
    report = AuditReport()
    files = iter_files()
    try:
        records = build_catalog.collect_records()
        counts = {k: sum(r["kind"] == k for r in records) for k in build_catalog.SOURCES}
        report.add("catalogue_structure", "PASS", f"{len(records)} records; " + ", ".join(f"{k}={v}" for k,v in counts.items()))
    except (build_catalog.CatalogError, OSError, UnicodeError) as exc:
        report.add("catalogue_structure", "FAIL", str(exc))

    try:
        result = run_command([sys.executable, str(ROOT / "scripts" / "build_catalog.py"), "--check"], 30)
        report.add("generated_catalogue", "PASS" if result.returncode == 0 else "FAIL", (result.stdout + result.stderr).strip() or f"Exit code {result.returncode}")
    except (OSError, subprocess.TimeoutExpired) as exc:
        report.add("generated_catalogue", "FAIL", str(exc))

    link_errors = check_markdown_links()
    report.add("relative_markdown_links", "FAIL" if link_errors else "PASS", "; ".join(link_errors[:20]) if link_errors else "No broken or escaping relative links")

    secret_findings, skipped = scan_known_secret_patterns(files)
    if secret_findings:
        report.add("configured_secret_patterns", "FAIL", "; ".join(secret_findings))
    else:
        suffix = f"; skipped files={skipped}" if skipped else ""
        report.add("configured_secret_patterns", "WARNING", "No configured patterns matched in readable current files; not a complete secret audit" + suffix)

    if full:
        errors = check_json_yaml(files)
        report.add("json_yaml_frontmatter", "FAIL" if errors else "PASS", "; ".join(errors[:20]) if errors else "JSON/YAML and duplicate-key checks passed")
        errors = check_python(files)
        report.add("python_syntax", "FAIL" if errors else "PASS", "; ".join(errors[:20]) if errors else "All Python files compile")
        errors = check_workflows()
        report.add("github_actions_policy", "FAIL" if errors else "PASS", "; ".join(errors[:20]) if errors else "Read-only permissions, full SHA pins and no automatic Git writes")
        errors = check_agent_matrix()
        report.add("agent_skills_matrix", "FAIL" if errors else "PASS", "; ".join(errors[:20]) if errors else "All role skill sets exactly match AGENT.md")
        errors = check_evaluations()
        report.add("skill_evaluation_scenarios", "FAIL" if errors else "PASS", "; ".join(errors[:20]) if errors else "One valid planned/not-run scenario for each Skill")
        library_errors, library_stats = library_registry.check_registry()
        if library_errors:
            report.add("library_provenance_registry", "FAIL", "; ".join(library_errors[:20]))
        elif library_stats["unknown_catalogue_items"] or library_stats["unknown_file_rights"]:
            report.add(
                "library_provenance_registry",
                "WARNING",
                f"{library_stats['files']} files; {library_stats['catalogue_items']} catalogue items "
                f"({library_stats['unknown_catalogue_items']} remain unknown); "
                f"{library_stats['external_references']} references; {library_stats['rights_evidence']} "
                "scoped primary-source rights records. Unknown rights are intentional, not a technical failure."
            )
        else:
            report.add("library_provenance_registry", "PASS", "Personal-library registry and all rights fields are structurally valid")

        legacy_path = ROOT / "research" / "content-provenance-registry.json"
        try:
            legacy_payload = load_json(legacy_path.read_text(encoding="utf-8-sig"))
            legacy_ok = legacy_payload.get("schema_version") == 1 and isinstance(legacy_payload.get("records"), list)
            report.add(
                "phase_3_2_provenance_snapshot",
                "PASS" if legacy_ok else "FAIL",
                f"Historical Phase 3.2 snapshot preserved; {len(legacy_payload.get('records', []))} records. Its heuristic origin labels are not current rights assertions."
            )
        except (OSError, UnicodeError, ValueError) as exc:
            report.add("phase_3_2_provenance_snapshot", "FAIL", f"Historical snapshot unavailable: {exc}")
        missing = [x for x in REQUIRED_RULES if not (ROOT / "rules" / x).is_file()]
        report.add("repository_rules", "FAIL" if missing else "PASS", f"Missing: {missing}" if missing else f"All {len(REQUIRED_RULES)} required policies exist")

        try:
            tests = run_command([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], 180)
            out = (tests.stdout + tests.stderr).strip()
            report.add("unit_tests", "PASS" if tests.returncode == 0 else "FAIL", out[-5000:] if out else f"Exit code {tests.returncode}")
        except (OSError, subprocess.TimeoutExpired) as exc:
            report.add("unit_tests", "FAIL", str(exc))

        report.add("specialized_secret_scan", "SKIPPED", "Gitleaks/Trivy not detected; Git history secret scan not run")
        for tool in OPTIONAL_TOOLS:
            location = shutil.which(tool)
            detail = f"Detected at {location}, but execution is not configured" if location else "Not available on this device"
            report.add(f"optional_tool:{tool}", "SKIPPED", detail)

        for name, command in (("git_diff_check", ["git", "diff", "--check"]), ("git_fsck", ["git", "fsck", "--full"])):
            try:
                result = run_command(command, 120)
                out = (result.stdout + result.stderr).strip()
                if name == "git_fsck":
                    status, details = classify_fsck_output(result.returncode, out)
                else:
                    status, details = ("PASS", out or "No issues reported") if result.returncode == 0 else ("FAIL", out or f"Exit {result.returncode}")
                report.add(name, status, details)
            except (OSError, subprocess.TimeoutExpired) as exc:
                report.add(name, "SKIPPED", str(exc))

        try:
            branch = run_command(["git", "branch", "--show-current"], 10)
            head = run_command(["git", "rev-parse", "HEAD"], 10)
            status = run_command(["git", "status", "--porcelain"], 10)
            if all(x.returncode == 0 for x in (branch, head, status)):
                state = "dirty" if status.stdout.strip() else "clean"
                report.add("git_worktree", "WARNING" if state == "dirty" else "PASS", f"branch={branch.stdout.strip()}, HEAD={head.stdout.strip()}, state={state}; no changes made")
            else:
                report.add("git_worktree", "SKIPPED", "Could not read Git metadata")
        except (OSError, subprocess.TimeoutExpired) as exc:
            report.add("git_worktree", "SKIPPED", str(exc))

        report.add("remote_branch_protection_and_ci", "SKIPPED", "No fetch or remote mutation; cloud settings and workflow runs require separate read-only connector access")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Run all local checks and unit tests")
    parser.add_argument("--json", action="store_true", help="Print machine-readable results")
    args = parser.parse_args()
    report = run_audit(full=args.full)
    summary = report.summary()
    if args.json:
        print(json.dumps({
            "schema_version": 1,
            "repository": str(ROOT),
            "full": args.full,
            "summary": summary,
            "results": [asdict(x) for x in report.results],
            "exit_code": report.exit_code,
        }, ensure_ascii=False, indent=2))
    else:
        print("Repository audit results:")
        for item in report.results:
            print(f"[{item.status:7}] {item.name}: {item.details}")
        print("SUMMARY: " + ", ".join(f"{k}={v}" for k,v in summary.items()))
        print("OVERALL: FAIL" if report.exit_code else "OVERALL: PASS_WITH_WARNINGS_OR_SKIPPED")
    return report.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
