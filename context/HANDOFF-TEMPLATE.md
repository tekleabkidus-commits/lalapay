# Compact handoff template

Use this as a short summary to update the existing stage/substage execution and session-handoff records; it does not replace required review/evidence documentation. Prefer under 1,000 tokens. Do not copy sensitive raw output.

- Date/time (UTC), role, stage/substage, work package / requirement IDs:
- Actual branch, HEAD and dirty snapshot identity (or unavailable):
- Active source release and exact relevant owner sections:
- Scope and file ownership:
- Verified changes and affected files:
- Exact tests/checks, results and evidence paths (include FAIL, BLOCKED, NOT_RUN):
- Independent reviewer disposition, finding IDs, repair/retest status:
- Built / partial / missing / unverified; integration and enablement status:
- Remaining gates and owners:
- Next concrete action, prerequisites and minimal files/sections to read:
- Safe checkpoint/commit link and whether supervisor/reviewer notified (actual capability only):

Before compaction or a new session, persist the existing handoff/evidence. The supervisor or delegated maintainer updates the compact state, tasks, next actions and blockers as needed, reconciles the source pointers/anchor hashes, and runs the context integrity check. Do not rewrite reviewer results or accept a stage in this summary.
