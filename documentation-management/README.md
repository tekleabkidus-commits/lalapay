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

The first checks compare committed HEAD against the pinned original tree and SHA-256 source manifest. Work with a clean checkout; pending changes are not verified by a committed-tree comparison. The coverage and conflict checks detect structural mismatches, not semantic conflict or business correctness. The retrieval tool produces a complete candidate manifest, not a verified specification. No tool mutates source files, marks requirements implemented, or grants approval. See the [audit](DOCUMENTATION-AUDIT.md) and [coverage report](REQUIREMENT-COVERAGE-REPORT.md).
