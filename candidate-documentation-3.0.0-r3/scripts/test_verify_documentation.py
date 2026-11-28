"""Regression tests for the documentation verifier, never for LalaPay application code."""
from __future__ import annotations

import copy
import hashlib
import json
import os
import shutil
import sys
import unittest
import uuid
from pathlib import Path

sys.dont_write_bytecode = True
import verify_documentation as vd


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def markdown(doc_id, body, doc_version="1.0.0", change_ref="CHG-0007", supersedes=None):
    header = (f"---\ndoc_id: {doc_id}\ndoc_version: {doc_version}\nstatus: NORMATIVE\n"
              f"changed_on: 2026-09-06\nchange_ref: {change_ref}\n")
    if supersedes:
        header += f"supersedes: {supersedes}\n"
    return header + "---\n\n" + body


def refresh_manifest(root):
    rows = []
    for relative in sorted(vd.canonical_inventory(root)):
        metadata, _ = vd.split_metadata(vd.read_text(root / relative))
        rows.append({"path": relative, **metadata, "sha256": vd.sha256(root / relative)})
    write_json(root / vd.MANIFEST, {"library_release": "2.0.0", "count": len(rows), "documents": rows})


def miniature(root):
    (root / "docs-engineering/archive").mkdir(parents=True)
    (root / "scripts").mkdir()
    (root / "docs-external").mkdir()
    (root / "CHANGELOG.md").write_text(markdown("CHANGELOG", "## CHG-0007\n\nOriginal content.\n"), encoding="utf-8")
    (root / vd.INDEX).write_text(markdown("00-README", "**Library release: 2.0.0**\n\n"
                               "**Library inventory: 3 live files**\n"), encoding="utf-8")
    (root / "docs-engineering/subject.md").write_text(markdown("subject", "# Subject\n\nOriginal rule.\n"), encoding="utf-8")
    (root / "docs-engineering/archive/old.md").write_text("Historical, excluded.\n", encoding="utf-8")
    (root / "scripts/tool.py").write_text("# Tool, not a live document.\n", encoding="utf-8")
    (root / "START-HERE.md").write_text("Packaging companion.\n", encoding="utf-8")
    refresh_manifest(root)


def write_package(root):
    with (root / vd.PACKAGE).open("w", encoding="utf-8", newline="") as stream:
        writer = vd.csv.writer(stream)
        writer.writerow(["path", "bytes", "sha256"])
        for path in sorted(root.rglob("*")):
            if path.is_file() and path.name != vd.PACKAGE:
                writer.writerow([path.relative_to(root).as_posix(), path.stat().st_size, vd.sha256(path)])


class FixtureChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ.get("LALAPAY_DOCS_ROOT", Path(__file__).resolve().parents[1]))
        cls.api = vd.load_openapi(cls.root)
        cls.validator = vd.statement_validator(cls.api)
        cls.fixtures = [vd.read_json(path) for path in sorted((cls.root / vd.FIXTURES).glob("*.json"))]
        if len(cls.fixtures) < 3:
            raise AssertionError("Expected the supplied three response fixtures")
        cls.nonempty = next(item for item in cls.fixtures if len(item["rows"]) >= 5)

    def test_supplied_fixtures_schema_totals_digest_and_embedded_parity(self):
        for fixture in self.fixtures:
            with self.subTest(row_count=fixture["row_count"]):
                vd.assert_schema(fixture, self.validator)
                vd.validate_totals(fixture)
                vd.validate_digest(fixture)
                vd.example_parity(fixture, vd.statement_content(self.api)["examples"])

    def test_wrong_total_detected_after_digest_recomputed(self):
        item = copy.deepcopy(self.nonempty)
        item["totals"]["withdrawals"]["requested_amount"] = "10001.00"
        item["digest"] = vd.canonical_digest(item)
        vd.validate_digest(item)
        with self.assertRaisesRegex(ValueError, "row-derived totals mismatch"):
            vd.validate_totals(item)

    def test_mutated_row_stale_totals_even_with_fresh_digest(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"][0]["requested_amount"]["amount"] = "2037.41"
        item["digest"] = vd.canonical_digest(item)
        vd.validate_digest(item)
        with self.assertRaisesRegex(ValueError, "row-derived totals mismatch"):
            vd.validate_totals(item)

    def test_totals_are_derived_for_new_amounts_not_known_fixture_constants(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"][0]["requested_amount"]["amount"] = "2037.41"
        item["totals"] = vd.derive_totals(item)
        self.assertEqual(item["totals"]["withdrawals"]["requested_amount"], "10037.41")
        self.assertEqual(item["totals"]["withdrawals"]["confirmed_amount"], "8037.41")
        item["digest"] = vd.canonical_digest(item)
        vd.validate_totals(item)
        vd.validate_digest(item)

    def test_wrong_digest_rejected(self):
        item = copy.deepcopy(self.nonempty)
        item["digest"] = "sha256:" + "0" * 64
        with self.assertRaisesRegex(ValueError, "RFC8785 digest mismatch"):
            vd.validate_digest(item)

    def test_row_order_rejected_even_with_recomputed_digest(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"].reverse()
        item["digest"] = vd.canonical_digest(item)
        vd.validate_digest(item)
        with self.assertRaisesRegex(ValueError, "ascending finality/direction"):
            vd.validate_totals(item)

        item = copy.deepcopy(next(f for f in self.fixtures if any(r["direction"] == "DEPOSIT" for r in f["rows"])))
        timestamp = item["rows"][0]["finalized_at"]
        for row in item["rows"]:
            row["finalized_at"] = timestamp
        item["rows"].sort(key=lambda row: 0 if row["direction"] == "DEPOSIT" else 1)
        vd.validate_totals(item)
        item["rows"].reverse()
        item["digest"] = vd.canonical_digest(item)
        with self.assertRaisesRegex(ValueError, "ascending finality/direction"):
            vd.validate_totals(item)

    def test_replacement_revision_requires_matching_notice(self):
        item = copy.deepcopy(self.nonempty)
        item["revision"] = 2
        item["digest"] = vd.canonical_digest(item)
        with self.assertRaisesRegex(ValueError, "predecessor and correction notice"):
            vd.validate_totals(item)
        item["supersedes_revision"] = 1
        item["digest"] = vd.canonical_digest(item)
        item["correction_notice"] = {
            "notice_id": "33333333-3333-4333-8333-333333333333",
            "day": item["day"], "revision": 2, "supersedes_revision": 1,
            "digest": item["digest"], "published_at": item["generated_at"],
            "reason": "Confirmed later provider evidence"
        }
        vd.assert_schema(item, self.validator)
        vd.validate_totals(item)
        vd.validate_digest(item)
        for field, bad in (("day", "2026-08-01"), ("revision", 3), ("supersedes_revision", 0),
                           ("digest", "sha256:" + "0" * 64)):
            broken = copy.deepcopy(item)
            broken["correction_notice"][field] = bad
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "correction notice"):
                vd.validate_totals(broken)

    def test_included_field_mutation_invalidates_digest(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"][0]["resource_version"] += 1
        with self.assertRaisesRegex(ValueError, "RFC8785 digest mismatch"):
            vd.validate_digest(item)

    def test_excluded_envelope_fields_do_not_change_digest(self):
        item = copy.deepcopy(self.nonempty)
        item["generated_at"] = "2026-09-05T00:00:00.000000Z"
        item["meta"]["snapshot_id"] = "22222222-2222-4222-8222-222222222222"
        vd.validate_digest(item)

    def test_final_null_totals_and_invalid_state_rejected_by_schema(self):
        for field, bad in (("totals", None), ("closed", False), ("state", "MAYBE")):
            item = copy.deepcopy(self.nonempty)
            item[field] = bad
            with self.subTest(field=field), self.assertRaises(ValueError):
                vd.assert_schema(item, self.validator)

    def test_forbidden_canonical_field_is_rejected(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"][0]["provider_reversal_status"] = "REPORTED"
        with self.assertRaisesRegex(ValueError, "Forbidden canonical row field"):
            vd.validate_totals(item)

    def test_finality_window_not_creation_day(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"][0]["created_at"] = "2026-08-01T00:00:00.000000Z"
        vd.validate_totals(item)
        item["rows"][0]["finalized_at"] = item["window"]["to"]
        with self.assertRaisesRegex(ValueError, "outside statement window"):
            vd.validate_totals(item)

    def test_duplicate_and_paged_artifacts_cannot_prove_totals(self):
        item = copy.deepcopy(self.nonempty)
        item["rows"][1]["public_ref"] = item["rows"][0]["public_ref"]
        with self.assertRaisesRegex(ValueError, "Duplicate public_ref"):
            vd.validate_totals(item)
        item = copy.deepcopy(self.nonempty)
        item["meta"]["has_more"] = True
        with self.assertRaisesRegex(ValueError, "all artifact rows"):
            vd.validate_totals(item)

    def test_rfc8785_unicode_and_number_conformance_vectors(self):
        # RFC 8785 section 3.2.3: property order follows UTF-16 code units.
        values = {"\u20ac": 1, "\r": 2, "\ufb33": 3, "1": 4, "\U0001f600": 5, "\u0080": 6, "\u00f6": 7}
        expected = '{"\\r":2,"1":4,"\u0080":6,"\u00f6":7,"\u20ac":1,"\U0001f600":5,"\ufb33":3}'.encode("utf-8")
        self.assertEqual(vd.rfc8785.dumps(values), expected)
        numbers = [333333333.33333329, 1e30, 4.50, 2e-3, 1e-27]
        self.assertEqual(vd.rfc8785.dumps(numbers), b"[333333333.3333333,1e+30,4.5,0.002,1e-27]")
        item = copy.deepcopy(self.nonempty)
        item["rows"][0]["return_context"] = {"unicode": values, "numbers": numbers}
        payload = {field: item[field] for field in vd.DIGEST_FIELDS}
        wrong = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        item["digest"] = "sha256:" + hashlib.sha256(wrong).hexdigest()
        with self.assertRaisesRegex(ValueError, "RFC8785 digest mismatch"):
            vd.validate_digest(item)
        item["digest"] = vd.canonical_digest(item)
        vd.validate_digest(item)


class InventoryAndBaselineChecks(unittest.TestCase):
    def setUp(self):
        self.work = Path(os.environ.get("LALAPAY_VERIFY_WORKDIR", Path(__file__).resolve().parents[2] / "work")).resolve()
        self.work.mkdir(parents=True, exist_ok=True)
        self.temp = self.work / ("lalapay-doc-verifier-" + uuid.uuid4().hex)
        self.root = self.temp / "current"
        self.root.mkdir(parents=True)
        miniature(self.root)

    def tearDown(self):
        # Only remove this suite's newly-created temporary subtree, after proving
        # the resolved path remains inside the explicitly selected work directory.
        if self.temp.resolve().parent != self.work or not self.temp.name.startswith("lalapay-doc-verifier-"):
            raise AssertionError("Refusing cleanup outside the verifier work directory")
        shutil.rmtree(self.temp)

    def test_valid_inventory_and_missing_package_companion(self):
        vd.manifest_checks(self.root)
        write_package(self.root)
        vd.package_checks(self.root)
        package = vd.read_text(self.root / vd.PACKAGE)
        (self.root / vd.PACKAGE).write_text("\n".join(line for line in package.splitlines()
                                                       if not line.startswith("START-HERE.md,")) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Package inventory mismatch"):
            vd.package_checks(self.root)

    def test_tools_and_archive_are_not_live_documents(self):
        for relative in ("scripts/tool.py", "docs-engineering/archive/old.md"):
            manifest = vd.read_json(self.root / vd.MANIFEST)
            manifest["documents"].append({"path": relative, "doc_id": "extra"})
            manifest["count"] += 1
            write_json(self.root / vd.MANIFEST, manifest)
            with self.subTest(relative=relative), self.assertRaisesRegex(ValueError, "inventory mismatch"):
                vd.manifest_checks(self.root)
            refresh_manifest(self.root)

    def test_wrong_historical_root_manifest_and_duplicate_doc_ids(self):
        manifest = vd.read_json(self.root / vd.MANIFEST)
        old = copy.deepcopy(manifest)
        old["documents"].pop()
        old["count"] -= 1
        write_json(self.root / "docs-engineering/archive/docs-manifest.json", old)
        write_json(self.root / vd.MANIFEST, old)
        with self.assertRaisesRegex(ValueError, "inventory mismatch"):
            vd.manifest_checks(self.root)
        manifest["documents"][1]["doc_id"] = manifest["documents"][0]["doc_id"]
        write_json(self.root / vd.MANIFEST, manifest)
        with self.assertRaisesRegex(ValueError, "Duplicate path or doc_id"):
            vd.manifest_checks(self.root)

    def test_changed_hash_and_skip_mode_are_distinct(self):
        path = self.root / "docs-engineering/subject.md"
        path.write_text(vd.read_text(path) + "New rule.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            vd.manifest_checks(self.root)
        self.assertEqual(vd.manifest_checks(self.root, skip_hashes=True)["hashes"], "SKIPPED")

    def baseline_pair(self):
        baseline = self.temp / "baseline"
        shutil.copytree(self.root, baseline)
        changelog = markdown("CHANGELOG", "## CHG-0008 — Review corrections\n\nChanged subject.\n\n"
                             "## CHG-0007\n\nOriginal content.\n", "1.1.0", "CHG-0008", "1.0.0")
        (self.root / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
        return baseline

    def test_unbumped_changed_content_fails_baseline(self):
        baseline = self.baseline_pair()
        path = self.root / "docs-engineering/subject.md"
        path.write_text(vd.read_text(path) + "New behavior.\n", encoding="utf-8")
        refresh_manifest(self.root)
        with self.assertRaisesRegex(ValueError, "without a higher doc_version"):
            vd.baseline_checks(self.root, baseline)

    def test_unexplained_metadata_only_bump_and_explanation(self):
        baseline = self.baseline_pair()
        path = self.root / "docs-engineering/subject.md"
        path.write_text(markdown("subject", "# Subject\n\nOriginal rule.\n", "1.0.1", "CHG-0008", "1.0.0"), encoding="utf-8")
        refresh_manifest(self.root)
        with self.assertRaisesRegex(ValueError, "Unexplained metadata-only"):
            vd.baseline_checks(self.root, baseline)
        changelog = self.root / "CHANGELOG.md"
        text = vd.read_text(changelog).replace("Changed subject.", "`subject` 1.0.0 → 1.0.1, metadata-only; "
                                             "rationale: correct the publication metadata after verification.")
        changelog.write_text(text, encoding="utf-8")
        refresh_manifest(self.root)
        result = vd.baseline_checks(self.root, baseline)
        self.assertEqual(result["explained_metadata_only_changes"], ["docs-engineering/subject.md"])


class ApprovalChecks(unittest.TestCase):
    DDL = ("CREATE TABLE dual_approval_requests (\n status TEXT NOT NULL DEFAULT 'PENDING'\n"
           " CHECK (status IN ('PENDING','APPROVED','REJECTED','EXPIRED','EXECUTED'))\n);\n")

    def test_actual_table_enum_and_cancelled_mutation(self):
        self.assertEqual(vd.validate_approval_enum(self.DDL), vd.APPROVAL_STATES)
        bad = self.DDL.replace("'EXPIRED'", "'CANCELLED'")
        with self.assertRaisesRegex(ValueError, "RW005: actual dual_approval_requests"):
            vd.validate_approval_enum(bad)

    def test_invalid_linked_transition_is_detected(self):
        for text in (
            "The linked approval row moves PENDING → CANCELLED after withdrawal.",
            "Set dual_approval_requests status = 'CANCELLED' when the request ends.",
            "The approval-table states are PENDING/APPROVED/CANCELLED.",
            "The linked approval row status is PENDING_APPROVAL.",
        ):
            with self.subTest(text=text):
                self.assertTrue(vd.approval_context_issues(text))

    def test_valid_subject_states_and_explicit_prohibitions_are_allowed(self):
        for text in (
            "A withdrawal becomes CANCELLED after provider release.",
            "Payment account PENDING_APPROVAL → ACTIVE requires approval.",
            "The debt case moves OPEN → APPROVAL_PENDING after evidence review.",
            "The linked approval PENDING → REJECTED uses reason REQUEST_WITHDRAWN.",
            "There is no PENDING_APPROVAL or CANCELLED approval-table value.",
            "The linked approval never uses CANCELLED.",
            "Funding request APPROVED → WITHDRAWN; its linked approval PENDING → REJECTED.",
        ):
            with self.subTest(text=text):
                self.assertFalse(vd.approval_context_issues(text))


if __name__ == "__main__":
    unittest.main()
