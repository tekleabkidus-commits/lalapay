# Dependency-aware retrieval

Start with root AGENTS and the compact context index. Verify actual Git HEAD and active source release. Run from the repository root:

```bash
python3 documentation-management/tools/verify_integrity.py
python3 documentation-management/tools/verify_coverage.py
python3 documentation-management/tools/build_task_context.py E6.01 --output /tmp/lalapay-E6.01.json
```

E6.01 is an example, not authorization to dispatch it. Add `--affected E3.01` (repeatable) for verified cross-module effects; add `--source-id domains/05` for additional normative owner sources. Read the compact stdout report and the complete JSON candidate manifest selectively. The packet includes direct candidates, transitive prerequisites, reverse dependent stages/tasks for impact review, source ranges, exact IDs and acceptance references. It deliberately does not truncate candidate rows or paste full source text into chat. Stage-wide fallback allocations can be large; filter the manifest for the particular work package, not the authoritative source itself.

Load mandatory authority/errata and original source sections with their surrounding definitions, tables, footnotes and exceptions. Use the exact work-package plan, source reading list, module ownership, financial-flow, race and UI registers as applicable. Inspect relevant code, schema, tests and prior independent reviews. Determine missing or incorrect dependency allocations by semantic review and add them explicitly. Transitive scheduling edges alone do not prove full cross-module coverage; reverse dependents are impact candidates, not automatic implementation scope.

If any applicable source is missing or contradictory, halt the affected work and escalate; do not guess. If context is large, create smaller work packets, persist complete candidate inventory and reviewed applicability decisions, and rejoin invariants with independent review. No arbitrary token limit may cut a required rule.
