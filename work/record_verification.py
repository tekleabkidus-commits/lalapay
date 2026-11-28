from pathlib import Path
from datetime import datetime, timezone
import contextlib
import hashlib
import io
import json
import platform
import sys
import unittest

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "documentation"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
suite = unittest.defaultTestLoader.discover(str(ROOT / "scripts"), pattern="test_verify_documentation.py")
stream = io.StringIO()
with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
(BASE / "work/verifier-regression-results.txt").write_text(stream.getvalue(), encoding="utf-8")
assert result.wasSuccessful(), stream.getvalue()
focused = json.loads((BASE / "work/verified-package-first-pass.json").read_text(encoding="utf-8"))
historical = json.loads((BASE / "work/historical-header-verification.json").read_text(encoding="utf-8"))
record = {
    "release": "2.1.0",
    "change_ref": "CHG-0008",
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Documentation, fixture contracts, verifier regressions and package integrity only",
    "baseline": {
        "supplied_release": "2.0.0",
        "live_manifest_hashes_checked": 160,
        "matching_supplied_zip_entries": 160,
        "full_original_1_5_1_diff_rerun": False,
        "original_2_0_0_zip_sha256": hashlib.sha256(Path("D:/LalaPay/fINAL/LalaPay-2.0.0-Updated-Documentation.zip").read_bytes()).hexdigest()
    },
    "current": {
        "live_document_count": 160,
        "changed_live_files": 48,
        "new_live_documents": 0,
        "new_verification_companions": 4,
        "package_file_count_including_hash_inventory": 172,
        "classification_labels_aligned": 23,
        "metadata_only_patch_updates": 21,
        "public_wire_shapes_unchanged": True,
        "exact_statement_fixture_bytes_unchanged": True,
        "archived_and_frozen_file_bytes_unchanged": True
    },
    "focused_verifier_authoring_run": focused,
    "verifier_regression_suite": {
        "status": "PASS",
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "skipped": len(result.skipped),
        "command": "python -B -m unittest discover -s scripts -p test_verify_documentation.py -v",
        "python_version": platform.python_version(),
        "scope": "Tests of the documentation verifier, not application tests"
    },
    "RW003_limited_historical_reconstruction": historical,
    "review_findings": {
        "RW001": "Documented bounded complete scopes, coverage/corrections/cutoffs, size accounting, proposed admission/hold/cancellation targets, cooldown fairness, alerts and future runtime qualification. Timestamp-only delta remedy not adopted.",
        "RW002": "Root manifest explicitly canonical; historical archive path and bytes retained.",
        "RW003": "All four metadata-only changes independently confirmed by exact archived-hash reconstruction; historical rationale unknown and recorded.",
        "RW004": "Repeatable fixture schema, independent Decimal totals, RFC8785 digest and embedded-example checks added, with regression tests.",
        "RW005": "Canonical approval vocabulary and active linked contexts checked; no application state renamed.",
        "additional_metadata_consistency": "23 metadata labels aligned with existing body classifications; 21 otherwise unchanged documents have explained PATCH updates."
    },
    "remaining_implementation_evidence": [
        "Every original broad docs-lint obligation outside the focused verifier",
        "Full OpenAPI specification validator beyond YAML, local references and component/fixture JSON Schema checks",
        "Complete original 1.5.1 tree comparison",
        "Application implementation and executable migration validation",
        "Real PostgreSQL admission/cancellation, financial concurrency, crash/failover and load tests",
        "Measured per-tier capture row/byte limits and approved capacity defaults",
        "Provider/bank integration certification",
        "Browser E2E, security testing and human architecture/security/business sign-off",
        "Production deployment"
    ],
    "packaging_note": "This report is a package companion. Regenerate PACKAGE-CONTENTS-SHA256.csv after writing it. Final no-skip verification and ZIP round-trip evidence are delivered beside the ZIP, avoiding a self-referential ZIP digest."
}
(ROOT / "VERIFICATION-RESULTS.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"verifier_regression_tests": result.testsRun, "failures": len(result.failures), "errors": len(result.errors), "result": "PASS"}))
