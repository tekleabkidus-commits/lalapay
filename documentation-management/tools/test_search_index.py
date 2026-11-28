"""Integration tests against the actual frozen registers and Git source."""
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from guard import ROOT, build_packet, load_registers, read_commit
from search_index import KEYS, digest

SCRIPT = Path(__file__).with_name("search_index.py")


class SearchIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.index = Path(cls.tmp.name) / "index"
        subprocess.run([sys.executable, "-B", SCRIPT, "build", cls.index], check=True, stdout=subprocess.PIPE)
        cls.data = load_registers()

    def call(self, *args, success=True):
        result = subprocess.run([sys.executable, SCRIPT, "query", self.index, *args],
                                capture_output=True, text=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertNotEqual(result.returncode, 0)
        return result.stderr

    def test_scope_matches_complete_manifest(self):
        for node in ("E2.07", "U8.06", "E3"):
            expected = build_packet(self.data, node)
            got = self.call("--task", node, "--limit", "1", "--show-scope")
            self.assertEqual(got["total_candidates"], len(expected["units"]))
            self.assertEqual(got["dependency_scope"], expected["scope"])
        self.assertIn("unknown stage", self.call("--task", "NO-TASK", success=False))

    def test_new_owner_cross_reference_and_surrounding_source(self):
        result = self.call("--task", "E2.07", "--id", "SRC096-U0019", "--whole-section",
                           "--companion", "SRC068-U0038")
        for hit in [*result["results"], *result["reviewer_selected_companions"]]:
            row = hit["value"]
            start, end = row["displayed_lines"]
            source = read_commit(row["path"], result["commit"]).decode("utf-8-sig").splitlines()
            self.assertEqual(row["text"], "\n".join(source[start-1:end]))
        self.assertEqual(result["total_candidates"], 1)
        self.assertIn("UNRESOLVED", result["applicability"])

    def test_all_registers_evidence_and_search(self):
        for kind in (*KEYS, "dependencies", "evidence"):
            self.assertGreater(self.call("--kind", kind, "--limit", "1")["total_candidates"], 0)
        for args in (("--module", "FloatLedger"), ("--text", '"reconciliation"'),
                     ("--kind", "dependencies", "--dependency", "E0"),
                     ("--kind", "acceptance_scenarios", "--task", "E3.02")):
            self.assertGreater(self.call(*args)["total_candidates"], 0)
        rule = self.call("--source", "spec/ERRATA-V4.4", "--reference", "INV-014", "--require-hit")
        for label, count in (("D-50.1.1", 16), ("D-50", 5), ("D-L1", 4), ("D-L2", 3)):
            self.assertEqual(self.call("--reference", label)["total_candidates"], count)
        self.assertIn("INV-014", rule["results"][0]["value"]["text"])
        self.assertIn("absent", self.call("--id", "MISSING-UNIT", "--require-hit", success=False))

    def test_modified_index_and_stale_revision(self):
        file = self.index / "index.sqlite"
        stamp = self.index / "sha256"
        original = file.read_bytes()
        try:
            with sqlite3.connect(file) as db:
                db.execute("UPDATE meta SET head='obsolete'")
            self.assertIn("digest mismatch", self.call("--id", "SRC068-U0038", success=False))
            stamp.write_text(digest(file))
            self.assertIn("stale index", self.call("--id", "SRC068-U0038", success=False))
        finally:
            file.write_bytes(original)
            stamp.write_text(hashlib.sha256(original).hexdigest())


if __name__ == "__main__":
    unittest.main()
