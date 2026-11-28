# LalaPay documentation protection and retrieval

This is an additive navigation and verification layer. No original document or evidence is replaced. Read [protection policy](DOCUMENTATION-PROTECTION-POLICY.md), [zero-loss objective](ZERO-REQUIREMENT-LOSS-POLICY.md), [guardian roles](DOCUMENTATION-GUARDIAN.md), [retrieval rules](CONTEXT-RETRIEVAL-RULES.md) and the [completeness checklist](CONTEXT-COMPLETENESS-CHECKLIST.md). The original requirement registers and canonical manifest are reused directly.

Run from repository root in a full Git checkout:
```bash
python3 documentation-management/tools/verify_integrity.py
python3 documentation-management/tools/verify_coverage.py
python3 documentation-management/tools/detect_conflicts.py
python3 documentation-management/tools/test_guard.py
python3 documentation-management/tools/resolve_dependencies.py E6.01
python3 documentation-management/tools/build_task_context.py E6.01 --output /tmp/lalapay-context.json
```

The integrity check compares committed HEAD against the pinned Git tree and SHA-256 manifest. It also rejects staged and unstaged frozen-file changes, unexpected files in frozen directories, and local deletions of retained paths. Coverage checks compare source-unit text against the specified canonical line ranges and reconcile task prerequisites against the edge register. The retrieval tool produces a complete candidate manifest, not a verified specification. Packets include stage-specific review sources for the audited financial and security stages and point to the supporting registers for manual review. Keep the full JSON on disk and use targeted queries to load source excerpts and relevant IDs into a session. See the [audit](DOCUMENTATION-AUDIT.md) and [coverage report](REQUIREMENT-COVERAGE-REPORT.md).
