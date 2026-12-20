from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import audit_repo  # noqa: E402
import build_catalog  # noqa: E402
import search_catalog  # noqa: E402
from repo_validation import DuplicateKeyError, load_json, load_yaml  # noqa: E402


class RepositoryStructureTests(unittest.TestCase):
    def test_catalog_records_are_unique_and_references_resolve(self):
        records = build_catalog.collect_records()
        ids = [record["id"] for record in records]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(build_catalog._validate_references(records), [])

    def test_catalog_and_scenario_counts_reconcile(self):
        records = build_catalog.collect_records()
        counts = {
            kind: sum(record["kind"] == kind for record in records)
            for kind in build_catalog.SOURCES
        }
        payload = load_json((ROOT / "catalog" / "index.json").read_text(encoding="utf-8"))
        scenarios = load_json((ROOT / "evaluations" / "skill-scenarios.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(counts.values()), len(records))
        self.assertEqual(counts, payload["counts"])
        self.assertEqual(counts["skill"], len(scenarios["scenarios"]))
        self.assertEqual(scenarios["counts"]["skills"], counts["skill"])

    def test_integration_compatibility_does_not_overclaim_mcp(self):
        records = build_catalog.collect_records()
        integrations = [record for record in records if record["kind"] == "integration"]
        self.assertEqual(len(integrations), 3)
        expected = {
            "desktop-commander": "partial",
            "github-connector": "not-applicable",
            "tinyfish-browser": "not-applicable",
        }
        for record in integrations:
            with self.subTest(integration=record["id"]):
                self.assertEqual(record["compatibility"]["mcp_client"], expected[record["id"]])

    def test_agent_skills_frontmatter_uses_open_standard(self):
        skill_files = sorted((ROOT / "skills").rglob("SKILL.md"))
        self.assertTrue(skill_files)
        for path in skill_files:
            front_matter, body = build_catalog.parse_front_matter(path)
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                self.assertRegex(front_matter.get("name", ""), r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertEqual(front_matter["name"], path.parent.name)
                self.assertGreater(len(front_matter.get("description", "").strip()), 0)
                self.assertLessEqual(len(front_matter["description"]), 1024)
                metadata = front_matter.get("metadata")
                self.assertIsInstance(metadata, dict)
                self.assertTrue(all(isinstance(k, str) and isinstance(v, str) for k, v in metadata.items()))
                for heading in build_catalog.SKILL_BODY_HEADINGS:
                    self.assertRegex(body, rf"(?m)^##\s+{re.escape(heading)}\s*$")

    def test_skill_compatibility_has_all_dimensions_and_valid_values(self):
        records = build_catalog.collect_records()
        expected = set(build_catalog.COMPATIBILITY_VALUES)
        for record in records:
            if record["kind"] != "skill":
                continue
            with self.subTest(skill=record["id"]):
                self.assertEqual(set(record["compatibility"]), expected)
                for dimension, allowed in build_catalog.COMPATIBILITY_VALUES.items():
                    self.assertIn(record["compatibility"][dimension], allowed)

    def test_skills_matrix_matches_exact_agent_skill_sets(self):
        self.assertEqual(audit_repo.check_agent_matrix(), [])

    def test_each_skill_has_one_well_formed_evaluation_scenario(self):
        self.assertEqual(audit_repo.check_evaluations(), [])
        payload = load_json((ROOT / "evaluations" / "skill-scenarios.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["counts"]["skills"], 25)
        self.assertEqual(payload["counts"]["not_run"], 25)
        self.assertTrue(all(item["execution_status"] == "not_run" for item in payload["scenarios"]))

    def test_github_actions_yaml_preserves_on_key(self):
        workflow = load_yaml((ROOT / ".github" / "workflows" / "catalog-check.yml").read_text(encoding="utf-8"))
        self.assertIn("on", workflow)
        self.assertIn("pull_request", workflow["on"])
        self.assertTrue(workflow["jobs"])

    def test_duplicate_yaml_keys_are_rejected(self):
        with self.assertRaises(yaml.YAMLError):
            load_yaml("permissions:\n  contents: read\n  contents: write\n")

    def test_yaml_12_boolean_resolution_keeps_on_and_yes_strings(self):
        parsed = load_yaml("on: workflow_dispatch\nyes: no\nflag: true\n")
        self.assertIn("on", parsed)
        self.assertIn("yes", parsed)
        self.assertEqual(parsed["yes"], "no")
        self.assertIs(parsed["flag"], True)

    def test_duplicate_json_keys_are_rejected(self):
        with self.assertRaises(DuplicateKeyError):
            load_json('{"skill":"one","skill":"two"}')

    def test_workflow_policy_accepts_local_read_only_workflow(self):
        workflow = load_yaml((ROOT / ".github" / "workflows" / "catalog-check.yml").read_text(encoding="utf-8"))
        self.assertEqual(audit_repo.validate_workflow_document(workflow, "catalog-check.yml"), [])

    def test_workflow_policy_rejects_write_permissions(self):
        workflow = {
            "on": {"workflow_dispatch": {}},
            "permissions": {"contents": "write"},
            "jobs": {"check": {"steps": [{"run": "echo test"}]}},
        }
        errors = audit_repo.validate_workflow_document(workflow, "unsafe.yml")
        self.assertTrue(any("write permission" in error for error in errors))

    def test_workflow_policy_rejects_floating_actions(self):
        workflow = {
            "on": {"pull_request": {}},
            "permissions": {"contents": "read"},
            "jobs": {"check": {"steps": [{"uses": "actions/checkout@v7"}]}},
        }
        errors = audit_repo.validate_workflow_document(workflow, "floating.yml")
        self.assertTrue(any("full SHA" in error for error in errors))

    def test_workflow_policy_rejects_automatic_git_push(self):
        workflow = {
            "on": {"workflow_dispatch": {}},
            "permissions": {"contents": "read"},
            "jobs": {"check": {"steps": [{"run": "git push origin main"}]}},
        }
        errors = audit_repo.validate_workflow_document(workflow, "push.yml")
        self.assertTrue(any("commit/push" in error for error in errors))

    def test_workflow_policy_rejects_unsafe_event_interpolation(self):
        interpolation = "$" + "{{ github.event.pull_request.title }}"
        workflow = {
            "on": {"pull_request": {}},
            "permissions": {"contents": "read"},
            "jobs": {"check": {"steps": [{"run": "echo " + interpolation}]}},
        }
        errors = audit_repo.validate_workflow_document(workflow, "injection.yml")
        self.assertTrue(any("interpolation" in error for error in errors))

    def test_catalog_search_finds_exact_skill_and_filters(self):
        records = build_catalog.collect_records()
        results = search_catalog.search_records(records, "github-actions-engineering", kind="skill")
        self.assertEqual([item["id"] for item in results], ["github-actions-engineering"])
        filtered = search_catalog.search_records(records, "github", kind="skill", category="devops")
        self.assertTrue(filtered)
        self.assertTrue(all(item["kind"] == "skill" and item["category"] == "devops" for item in filtered))

    def test_catalog_search_limit_and_empty_results(self):
        records = build_catalog.collect_records()
        with self.assertRaises(ValueError):
            search_catalog.search_records(records, "git", limit=0)
        self.assertEqual(search_catalog.search_records(records, "no-such-skill-id"), [])

    def test_audit_report_tracks_statuses_independently(self):
        report = audit_repo.AuditReport()
        report.add("strict_json", "PASS", "valid")
        report.add("gitleaks", "SKIPPED", "not installed")
        report.add("local_secret_patterns", "WARNING", "limited scanner")
        report.add("unexpected_workflow_write", "FAIL", "write permission")
        self.assertEqual(report.summary(), {"PASS": 1, "FAIL": 1, "WARNING": 1, "SKIPPED": 1})
        self.assertEqual(report.exit_code, 1)

    def test_all_generated_catalogues_are_current(self):
        records = build_catalog.collect_records()
        expected_markdown = build_catalog.render_markdown(records)
        payload = {
            "schema_version": 1,
            "description": "Machine-readable catalogue generated from Markdown front matter.",
            "counts": {
                kind: sum(record["kind"] == kind for record in records)
                for kind in build_catalog.SOURCES
            },
            "records": records,
        }
        self.assertEqual((ROOT / "CATALOG.md").read_text(encoding="utf-8"), expected_markdown)
        self.assertEqual(
            load_json((ROOT / "catalog" / "index.json").read_text(encoding="utf-8")),
            payload,
        )

    def test_repository_rules_are_present(self):
        expected = (
            "repository-workflow.md", "git-safety.md", "code-change-policy.md",
            "repository-quality.md", "repository-security.md", "release-policy.md",
        )
        for name in expected:
            with self.subTest(rule=name):
                self.assertTrue((ROOT / "rules" / name).is_file())

    def test_repository_skills_are_runtime_portable(self):
        skill_ids = (
            "git-version-control", "github-repository-management",
            "repository-quality-audit", "github-actions-engineering",
            "repository-security-audit",
        )
        forbidden = ("pydantic-ai", "langgraph", "crewai", "openai-agents-sdk")
        for skill_id in skill_ids:
            path = next((ROOT / "skills").rglob(f"{skill_id}/SKILL.md"))
            content = path.read_text(encoding="utf-8").lower()
            with self.subTest(skill=skill_id):
                for framework in forbidden:
                    self.assertNotIn(framework, content)

    def test_no_skill_is_promoted_without_evidence(self):
        for record in build_catalog.collect_records():
            if record["kind"] == "skill" and record["status"] in {"reviewed", "tested", "verified"}:
                with self.subTest(skill=record["id"]):
                    self.assertTrue(record.get("last_checked"))
                    self.assertTrue(record.get("evidence"))


if __name__ == "__main__":
    unittest.main()
