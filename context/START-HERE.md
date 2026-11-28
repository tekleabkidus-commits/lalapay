# Fresh-session entry point

Read in this order; stop when you have enough evidence for the assigned task:
1. [../AGENTS.md](../AGENTS.md) — permanent instructions.
2. [CURRENT-STATE.md](CURRENT-STATE.md) — compact observed state and evidence dates.
3. [ACTIVE-TASKS.md](ACTIVE-TASKS.md) and the relevant section of [NEXT-ACTIONS.md](NEXT-ACTIONS.md).
4. [BLOCKERS.md](BLOCKERS.md) if the task touches a gate.
5. [SOURCE-OF-TRUTH.json](SOURCE-OF-TRUTH.json) — active source pointers and anchor identities; verify actual HEAD.
6. [MODULE-INDEX.md](MODULE-INDEX.md) and [CONTEXT-LOADING-RULES.md](CONTEXT-LOADING-RULES.md) — locate the exact code, requirements and tests.

Read only the assigned stage/substage prompt and relevant latest handoff; use search/line ranges for long history. A supervisor must validate any advancement. If tools or files are unavailable, name the gap instead of guessing.

To resume: identify role, stage, scope, revision, latest reviewed checkpoint, blockers and next action. Use [HANDOFF-TEMPLATE.md](HANDOFF-TEMPLATE.md) to prepare the next context. The detailed execution records remain append-only; compact files replace only their own stale summaries.

Before changing code, follow the [documentation protection and retrieval layer](../documentation-management/README.md). The compact index is navigation only; the original source and every applicable dependency must be reviewed. Use the mandatory completeness checklist for each affected work package.
