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

### Searching from a local checkout

Use Python with SQLite FTS5. Build once per clean commit into a new directory outside the repository. The database is a disposable derivative. The full task manifest can be generated independently and kept on disk.

```sh
python3 -B documentation-management/tools/search_index.py build /tmp/lalapay-index
python3 -B documentation-management/tools/search_index.py query /tmp/lalapay-index --task E2.07 --id SRC096-U0019 --whole-section
python3 -B documentation-management/tools/search_index.py query /tmp/lalapay-index --module FloatLedger --text '"reconciliation"' --limit 3
python3 -B documentation-management/tools/search_index.py query /tmp/lalapay-index --kind dependencies --dependency E0
python3 -B documentation-management/tools/search_index.py query /tmp/lalapay-index --kind named_races --id R58
```

Use `--source`, `--section`, or `--id` for exact source identities. A stage or substage supplied to `--task` includes its prerequisites and review sources. Modules use their registered primary stage and normative owners. Use `--show-scope` to see substage prerequisites, additional prerequisites inherited from parent-stage gates, and reverse-impact candidates. Packets and SQLite passage and acceptance queries include the additional parent-stage evidence. The package entry conditions remain those in the work-package register. Results sort by stable identity and report the full match count. Use `--offset` and `--limit` for paging. The commit, path and inclusive line ranges identify the original passage and displayed context. Register citations identify the data record number after the CSV header. An empty result requires reconciliation when a rule was expected.

Use `--reference INV-014` to retrieve occurrences of an exact hyphenated source label, including in the errata. Use `--require-hit` to reject an empty expected result.

Use `--whole-section` for definitions and local exceptions. Supply repeatable `--companion UNIT_ID` for verified cross-references, exceptions and errata outside the selected page. Reconcile applicability with the canonical specification, errata, financial flows, race register and reverse dependents. Keyword matches and structural candidates require independent semantic review.
