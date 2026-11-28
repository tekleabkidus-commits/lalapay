# LalaPay agent instructions — start here

These repository-level instructions add a compact navigation and handoff layer. They do not change product rules, prior review dispositions, source authority or the supervisor's ownership.

## Starting a task
1. Inspect the actual branch, HEAD, working tree and assigned scope. Never assume a local checkout, access to another session, deployment, or an accepted baseline.
2. Read [context/START-HERE.md](context/START-HERE.md), then the compact current state and the assigned workstream. Check the source pointers; if stale, reconcile only the affected evidence before proceeding.
3. Identify the exact stage/substage, requirement IDs, owner, relevant source and files. Load only relevant sections of the normative specification, errata, owner documents, stage prompt and latest handoff; avoid full archive scans or huge append-only logs.
4. Follow [supervision/IMPLEMENTER-INSTRUCTIONS.md](supervision/IMPLEMENTER-INSTRUCTIONS.md) or [supervision/REVIEWER-INSTRUCTIONS.md](supervision/REVIEWER-INSTRUCTIONS.md) as appropriate, and the [documentation policy](supervision/DOCUMENTATION-POLICY.md). The supervisor owns scope, cross-stream decisions and acceptance.

## Non-negotiable safeguards
- Frozen V4.4 specification as amended by errata controls; normative owners resolve secondary document conflicts. Source release 2.1.0 and planning/kit 1.0.1 are the observed baseline; verify the live pointer, not a hardcoded assumption. Candidate packages do not establish adoption.
- Do not use the rejected interactive demo as a source of requirements. Do not modify frozen packages, historical evidence, independent reviewer reports, other writers' files or unrelated modules.
- Never invent payment rules, permissions, financial states, provider behavior or completion evidence. Maintain tenant boundaries, ledger integrity, idempotency, exact-money and authorization constraints as specified. Keep live money, credentials, external services and deployment disabled unless separately authorized and qualified.
- Use small, dependency-ready work packages. Review code and tests against the source. Preserve actual failures, blocked gates and unrun checks. A scoped review PASS is not stage or production acceptance.
- Never expose secrets, customer data, raw sensitive logs, local identifiers or credentials in new public records. Redact and minimize evidence. Do not copy secrets into prompts or commits.
- Before a task/context boundary, write the existing stage/substage handoff and evidence; send the reviewer/supervisor the checkpoint via available approved channels. The supervisor or delegated maintainer updates the compact index, not independent review history. See [context/HANDOFF-TEMPLATE.md](context/HANDOFF-TEMPLATE.md).
- Check `git status`, verify the affected files and run only appropriate tests. Record exact commands, outputs and limitations. Use a scoped branch and independent review before integration; never force push or claim a successful merge without verification.

## Context budget
Initial shared navigation should be under about 8,000 tokens, ideally much smaller. Read the compact files first. Search or use line ranges for large records, load only task-specific code and evidence, and save a checkpoint before compaction or a fresh session. See [context/CONTEXT-LOADING-RULES.md](context/CONTEXT-LOADING-RULES.md).

Run `python3 context/check_context.py` from the repository root to verify the compact index. This checks navigation and freshness, not product acceptance or security.

## Documentation completeness overrides context budget
Read [documentation protection](documentation-management/DOCUMENTATION-PROTECTION-POLICY.md) and [zero-loss objective](documentation-management/ZERO-REQUIREMENT-LOSS-POLICY.md). Use dependency-aware candidate retrieval and the [mandatory completeness checklist](documentation-management/CONTEXT-COMPLETENESS-CHECKLIST.md) before affected implementation or stage acceptance. Do not omit required material to meet a token target: split dependency-ready work and retain the entire source/coverage manifest. Original source, IDs and history remain authoritative. Structural checks do not establish semantic completeness.
