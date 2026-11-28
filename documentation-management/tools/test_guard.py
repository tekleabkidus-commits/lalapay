import hashlib
import unittest
from guard import build_packet, coverage, dependency_scope, load_registers, preservation_errors, reach

class GuardTests(unittest.TestCase):
    def test_protection(self):
        policy = {"immutable_prefixes": ["docs/"], "retained_prefixes": ["history/"], "retain_other_markdown": True}
        old = {"docs/a": ("100644", "blob", "a"), "history/b": ("100644", "blob", "b"), "app/README.md": ("100644", "blob", "c")}
        changed = {"docs/a": ("100644", "blob", "x"), "docs/new": ("100644", "blob", "z")}
        self.assertEqual(len(preservation_errors(old, changed, policy)), 4)
        self.assertEqual(preservation_errors(old, old, policy), [])

    def test_cycle_safe_reach(self):
        self.assertEqual(reach({"a": {"b"}, "b": {"a", "c"}}, {"a"}), {"a", "b", "c"})

    def fixture(self):
        def doc(d):
            return {"doc_id": d, "source_path": d + ".md", "sha256": "a" * 64}
        def unit(u, d, task):
            return {"unit_id": u, "doc_id": d, "section_id": d + "-s", "start_line": "1", "end_line": "2",
                    "text_sha256": hashlib.sha256(b"fixture").hexdigest(), "mapping_basis": "fallback",
                    "review_status": "SOURCE_REVIEW_REQUIRED", "requirement_classification": "UNCLASSIFIED_SOURCE_UNIT",
                    "candidate_work_packages": task}
        return {"source_documents": [doc(d) for d in ("authority", "ledger", "deposit", "impact")],
                "source_sections": [{"section_id": d + "-s"} for d in ("authority", "ledger", "deposit", "impact")],
                "source_units": [unit("a", "authority", ""), unit("b", "ledger", "E0.01"), unit("c", "deposit", "E1.01"), unit("d", "impact", "U1.01")],
                "work_packages": [{"task_id": t, "stage_id": t.split(".")[0], "source_ids": d} for t, d in (("E0.01", "ledger"), ("E1.01", "deposit"), ("U1.01", "impact"))],
                "acceptance_scenarios": [{"test_id": "AC1", "task_id": "E1.01", "status": "NOT_RUN"}],
                "edges": [{"node": "E1.01", "depends_on": "E0"}, {"node": "U1.01", "depends_on": "E1"}],
                "graph": {"mandatory_source_ids": ["authority"]}}

    def test_dependencies_and_impact(self):
        scope = dependency_scope(self.fixture(), "E1.01")
        self.assertEqual(scope["prerequisites"], ["E0", "E0.01"])
        self.assertIn("U1.01", scope["reverse_impact_candidates"])
        with self.assertRaises(ValueError):
            dependency_scope(self.fixture(), "UNKNOWN")

    def test_packet_preserves_unclassified_and_manual_additions(self):
        packet = build_packet(self.fixture(), "E1.01", extra_sources=["impact"])
        self.assertEqual({u["unit_id"] for u in packet["units"]}, {"a", "b", "c", "d"})
        self.assertTrue(all(u["applicability"] == "REVIEW_REQUIRED" for u in packet["units"]))
        self.assertEqual(packet["unallocated_unit_ids"], ["a"])
        self.assertTrue(packet["review_required"])
        self.assertEqual(packet["acceptance_scenarios"][0]["register_status"], "NOT_RUN")

class RegisterRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_registers()

    def test_parent_gate_evidence_in_substage_packet(self):
        packet = build_packet(self.data, "E14.01")
        scope = packet["scope"]
        self.assertNotIn("E11", scope["prerequisites"])
        self.assertIn("E11", scope["additional_parent_stage_prerequisites"])
        children = {t["task_id"] for t in self.data["work_packages"] if t["stage_id"] == "E11"}
        self.assertTrue(children <= set(scope["additional_parent_stage_prerequisites"]))
        self.assertTrue(children <= {row["task_id"] for row in packet["acceptance_scenarios"]})

    def test_full_register_joins(self):
        errors, _ = coverage(self.data)
        self.assertEqual(errors, [])

    def test_source_omission_and_forged_text(self):
        unit, *remaining = self.data["source_units"]
        errors, _ = coverage(dict(self.data, source_units=remaining))
        self.assertTrue(any("source_units: expected" in error for error in errors))
        forged = dict(unit, text="Rehashed text that differs from the source line range")
        forged["text_sha256"] = hashlib.sha256(forged["text"].encode()).hexdigest()
        errors, _ = coverage(dict(self.data, source_units=[forged, *remaining]))
        self.assertIn(f"unit differs from canonical source lines: {unit['unit_id']}", errors)

    def test_duplicated_range_does_not_hide_a_missing_requirement(self):
        units = self.data["source_units"]
        by_section = {}
        for row in units:
            previous = by_section.get(row["section_id"])
            if previous is not None:
                break
            by_section[row["section_id"]] = row
        duplicate = dict(previous, unit_id=row["unit_id"])
        changed = [duplicate if unit is row else unit for unit in units]
        errors, _ = coverage(dict(self.data, source_units=changed))
        self.assertTrue(any("uncovered nonblank source lines" in error for error in errors))

    def test_changed_prerequisite_with_valid_endpoints(self):
        first, *remaining = self.data["edges"]
        changed = dict(first, depends_on="E0")
        errors, _ = coverage(dict(self.data, edges=[changed, *remaining]))
        self.assertIn(f"work package/edge prerequisite mismatch: {first['node']}", errors)

    def test_audited_review_sources_include_original_line_ranges(self):
        cases = {
            "E6.01": {"domains/08", "domains/09"},
            "E7.01": {"domains/27", "operations/09"},
            "E3.02": {"domains/26", "qa/06", "security/05"},
            "E1.06": {"qa/07", "security/04", "security/02"},
            "E2.06": {"security/06", "security/11", "operations/11"},
        }
        for task, sources in cases.items():
            with self.subTest(task=task):
                packet = build_packet(self.data, task)
                actual = {u["doc_id"] for u in packet["units"]}
                self.assertFalse(sources - actual)
                self.assertIn("named_races", packet["supporting_registers"])


if __name__ == "__main__":
    unittest.main()
