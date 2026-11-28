import hashlib
import unittest
from guard import build_packet, dependency_scope, preservation_errors, reach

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

if __name__ == "__main__":
    unittest.main()
