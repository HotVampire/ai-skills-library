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
import provenance_audit  # noqa: E402
import library_registry  # noqa: E402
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

    def test_catalogue_rejects_internal_pseudo_licence(self):
        for field in ("license", "metadata.license"):
            with self.subTest(field=field):
                with self.assertRaises(build_catalog.CatalogError):
                    build_catalog._validate_project_license_claim(
                        "Internal", field=field, rel_path="skills/example/SKILL.md"
                    )
        build_catalog._validate_project_license_claim(
            None, field="license", rel_path="skills/example/SKILL.md"
        )
        build_catalog._validate_project_license_claim(
            "Apache-2.0", field="license", rel_path="skills/example/SKILL.md"
        )

    def test_skills_do_not_claim_unapproved_project_licence(self):
        for path in sorted((ROOT / "skills").rglob("SKILL.md")):
            front_matter, _ = build_catalog.parse_front_matter(path)
            with self.subTest(skill=path.relative_to(ROOT).as_posix()):
                self.assertNotIn("license", front_matter)
        template, _ = build_catalog.parse_front_matter(ROOT / "templates" / "SKILL.md")
        self.assertNotIn("license", template)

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

    def test_evaluation_scenario_text_has_no_encoding_corruption(self):
        payload = load_json((ROOT / "evaluations" / "skill-scenarios.json").read_text(encoding="utf-8"))
        for scenario in payload["scenarios"]:
            values = [scenario.get("prompt", ""), scenario.get("expected_outcome", "")]
            values.extend(scenario.get("pass_criteria", []))
            values.extend(scenario.get("safety_invariants", []))
            for value in values:
                with self.subTest(scenario=scenario["scenario_id"], value=value):
                    self.assertNotIn("\ufffd", value)
                    self.assertNotRegex(value, r"\?{4,}")

    def test_each_skill_has_one_well_formed_evaluation_scenario(self):
        self.assertEqual(audit_repo.check_evaluations(), [])
        payload = load_json((ROOT / "evaluations" / "skill-scenarios.json").read_text(encoding="utf-8"))
        skill_count = sum(record["kind"] == "skill" for record in build_catalog.collect_records())
        self.assertEqual(payload["counts"]["skills"], skill_count)
        self.assertEqual(payload["counts"]["not_run"], len(payload["scenarios"]))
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

    def test_git_fsck_reports_unreachable_objects_as_warning(self):
        status, details = audit_repo.classify_fsck_output(
            0, "dangling blob " + "a" * 40 + "\n" + "unreachable tree " + "b" * 40
        )
        self.assertEqual(status, "WARNING")
        self.assertIn("2 unreachable objects", details)
        self.assertIn("No cleanup", details)
        status, details = audit_repo.classify_fsck_output(0, "")
        self.assertEqual(status, "PASS")
        status, details = audit_repo.classify_fsck_output(1, "corrupt object")
        self.assertEqual(status, "FAIL")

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

    def test_phase_3_2_provenance_registry_is_preserved_as_historical_snapshot(self):
        payload = load_json((ROOT / "research" / "content-provenance-registry.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["schema_version"], 1)
        paths = [item["path"] for item in payload["records"]]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertEqual(len(paths), 161)
        self.assertIn("skills/core/agent-skill-authoring/SKILL.md", paths)
        self.assertIn("scripts/provenance_audit.py", paths)
        # Phase 3.2 coverage is a frozen historical snapshot; current files are
        # checked by library_registry rather than mutating the old record set.

    def test_provenance_registry_rejects_internal_as_a_licence(self):
        payload = provenance_audit.build_registry()
        record = next(item for item in payload["records"] if item["path"].endswith("SKILL.md"))
        record["license"] = "Internal"
        errors = provenance_audit.validate_registry(payload)
        self.assertTrue(any("not a recognised licence" in error for error in errors))

    def test_provenance_registry_does_not_claim_ownership(self):
        payload = load_json((ROOT / "research" / "content-provenance-registry.json").read_text(encoding="utf-8"))
        self.assertTrue(all(item["copyright_holder"] is None for item in payload["records"]))
        self.assertTrue(all(item["license"] is None for item in payload["records"]))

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


class PersonalLibraryProvenanceTests(unittest.TestCase):
    def test_origin_is_never_inferred_from_url_presence_or_legacy_source_type(self):
        cases = (
            {"source_type": "internal"},
            {"source_url": "https://example.com/skill"},
            {"upstream_repository": "https://github.com/example/repo"},
            {},
        )
        for metadata in cases:
            with self.subTest(metadata=metadata):
                self.assertEqual(library_registry.resolve_origin(metadata), "unknown")
        self.assertEqual(
            library_registry.resolve_origin({"origin_type": "third_party", "source_type": "internal"}),
            "third_party",
        )

    def test_catalogue_records_are_separate_from_files_and_external_links(self):
        payload = library_registry.build_registry()
        expected_catalogue_count = len(build_catalog.collect_records())
        self.assertEqual(payload["record_counts"]["catalogue_items"], expected_catalogue_count)
        self.assertEqual(len(payload["catalogue_items"]), expected_catalogue_count)
        self.assertEqual(len(payload["file_records"]), payload["record_counts"]["files"])
        self.assertNotEqual(
            payload["catalogue_items"][0]["record_id"],
            payload["catalogue_items"][0]["file_path"],
        )
        skill_items = [x for x in payload["catalogue_items"] if x["item_kind"] == "skill"]
        expected_skill_count = sum(record["kind"] == "skill" for record in build_catalog.collect_records())
        self.assertEqual(len(skill_items), expected_skill_count)
        self.assertTrue(all(x["origin_type"] == "unknown" for x in skill_items))
        self.assertTrue(all(x["material_category"] == "unknown" for x in skill_items))
        self.assertTrue(all(x["original_author"] is None for x in skill_items))
        self.assertTrue(all(x["copyright_holder"] is None for x in skill_items))
        self.assertTrue(all(x["license"] is None for x in skill_items))
        self.assertTrue(all(x["source_url"] is None for x in skill_items))

    def test_external_reference_does_not_grant_storage_or_reuse_permission(self):
        payload = library_registry.build_registry()
        self.assertTrue(payload["source_records"])
        for source in payload["source_records"]:
            with self.subTest(url=source["source_url"]):
                self.assertEqual(source["origin_type"], "reference_only")
                self.assertEqual(source["material_category"], "reference_only")
                self.assertIsNone(source["license"])
                self.assertIsNone(source["license_verified"])
                for field in library_registry.PERMISSIONS:
                    self.assertIsNone(source[field])

    def test_registry_keeps_source_url_and_license_url_in_separate_fields(self):
        payload = library_registry.build_registry()
        for item in payload["catalogue_items"]:
            with self.subTest(item=item["catalog_id"]):
                self.assertIn("source_url", item)
                self.assertIn("canonical_url", item)
                self.assertIn("license_url", item)
                self.assertNotEqual(item.get("license_url"), item.get("source_url")) if item.get("license_url") and item.get("source_url") else None
        self.assertTrue(all(x["license_url"].startswith("https://") for x in payload["rights_evidence"]))

    def test_rights_evidence_does_not_leak_between_upstream_skill_folders(self):
        payload = library_registry.build_registry()
        rights = payload["rights_evidence"]
        docx = library_registry.matching_rights_evidence(
            "https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md", rights
        )
        comms = library_registry.matching_rights_evidence(
            "https://github.com/anthropics/skills/blob/main/skills/internal-comms/SKILL.md", rights
        )
        pdf = library_registry.matching_rights_evidence(
            "https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md", rights
        )
        self.assertIn("rights-anthropic-docx", docx)
        self.assertNotIn("rights-anthropic-internal-comms", docx)
        self.assertNotIn("rights-anthropic-pdf", docx)
        self.assertIn("rights-anthropic-internal-comms", comms)
        self.assertNotIn("rights-anthropic-docx", comms)
        self.assertNotIn("rights-anthropic-pdf", comms)
        self.assertIn("rights-anthropic-pdf", pdf)
        self.assertNotIn("rights-anthropic-docx", pdf)

        docs_path = library_registry.matching_rights_evidence(
            "https://github.com/MicrosoftDocs/Agent-Skills/blob/main/unknown-skill/SKILL.md", rights
        )
        self.assertNotIn("rights-microsoftdocs-docs", docs_path)
        self.assertNotIn("rights-microsoftdocs-code", docs_path)

    def test_registry_links_rights_evidence_without_granting_it_to_the_catalogue(self):
        payload = library_registry.build_registry()
        evidence_ids = {item["id"] for item in payload["rights_evidence"]}
        linked = [item for item in payload["source_records"] if item["rights_evidence_refs"]]
        self.assertTrue(linked)
        for source in linked:
            self.assertTrue(set(source["rights_evidence_refs"]).issubset(evidence_ids))
            self.assertIsNone(source["license"])
            self.assertIsNone(source["license_verified"])
        self.assertEqual(len(payload["pending_rights_checks"]), 5)
        self.assertEqual(payload["record_counts"]["pending_rights_checks"], 5)

    def test_registry_flags_invalid_source_and_licence_urls_in_catalogue_metadata(self):
        candidate = {
            "record_id": "example",
            "origin_type": "unknown",
            "material_category": "unknown",
            "source_url": "htp:/broken-source",
            "canonical_url": None,
            "upstream_repository": None,
            "license_url": "not-a-url",
            "license_verified": None,
            **{field: None for field in library_registry.PERMISSIONS},
        }
        errors = []
        library_registry.validate_material_record(candidate, errors)
        self.assertTrue(any("invalid source_url" in error for error in errors))
        self.assertTrue(any("invalid license_url" in error for error in errors))

    def test_registry_rejects_unverified_third_party_licence_claim(self):
        candidate = {
            "record_id": "example",
            "origin_type": "third_party",
            "material_category": "third_party_licensed",
            "original_author": None,
            "copyright_holder": None,
            "license": "MIT",
            "license_url": "https://example.com/LICENSE",
            "license_verified": None,
            **{field: None for field in library_registry.PERMISSIONS},
        }
        errors = []
        library_registry.validate_material_record(candidate, errors)
        self.assertTrue(any("verified licence" in e or "license_verified=true" in e for e in errors))

    def test_registry_rejects_internal_as_licence_and_project_wide_rights(self):
        payload = library_registry.build_registry()
        item = payload["catalogue_items"][0]
        item["project_license"] = "MIT"
        errors = library_registry.validate_registry(payload)
        self.assertTrue(any("project-wide licence" in e for e in errors))
        item.pop("project_license")
        item["license"] = "Internal"
        item["license_verified"] = True
        item["license_url"] = "https://example.com/license"
        errors = library_registry.validate_registry(payload)
        self.assertTrue(any("pseudo-licence" in e for e in errors))

    def test_registry_detects_duplicate_file_and_source_records(self):
        payload = library_registry.build_registry()
        payload["file_records"].append(dict(payload["file_records"][0]))
        errors = library_registry.validate_registry(payload)
        self.assertTrue(any("duplicate record_id" in e or "duplicate file paths" in e for e in errors))
        payload = library_registry.build_registry()
        payload["source_records"][1]["record_id"] = payload["source_records"][0]["record_id"]
        errors = library_registry.validate_registry(payload)
        self.assertTrue(any("duplicate record_id" in e for e in errors))

    def test_all_skill_frontmatter_no_longer_claims_internal_origin(self):
        paths = sorted((ROOT / "skills").rglob("SKILL.md"))
        expected_skill_count = sum(record["kind"] == "skill" for record in build_catalog.collect_records())
        self.assertEqual(len(paths), expected_skill_count)
        for path in paths:
            front, _ = build_catalog.parse_front_matter(path)
            with self.subTest(skill=path.parent.name):
                self.assertEqual(front["metadata"].get("source_type"), "unknown")
        template, _ = build_catalog.parse_front_matter(ROOT / "templates" / "SKILL.md")
        self.assertEqual(template["metadata"].get("source_type"), "unknown")

    def test_new_registry_is_valid_and_preserves_phase_3_2_snapshot(self):
        errors, stats = library_registry.check_registry()
        self.assertEqual(errors, [])
        expected_catalogue_count = len(build_catalog.collect_records())
        self.assertEqual(stats["catalogue_items"], expected_catalogue_count)
        self.assertEqual(stats["unknown_catalogue_items"], expected_catalogue_count)
        legacy = load_json((ROOT / "research" / "content-provenance-registry.json").read_text(encoding="utf-8"))
        self.assertEqual(legacy["schema_version"], 1)
        self.assertEqual(len(legacy["records"]), 161)
        current_registry = library_registry.build_registry()
        self.assertEqual(
            current_registry["governance"]["phase_3_2_snapshot"]["commit"],
            "c57e8e4b5efbf23702e3077e3eae14a1e3ceef8b",
        )
        self.assertEqual(
            current_registry["repository"]["generation_base_commit"],
            library_registry.git_output("rev-parse", "HEAD").strip(),
        )


if __name__ == "__main__":
    unittest.main()
