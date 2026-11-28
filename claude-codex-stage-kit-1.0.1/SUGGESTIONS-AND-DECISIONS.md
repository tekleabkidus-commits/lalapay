# Live suggestions and decisions

Initialized 2026-09-08. Both Claude and Codex may contribute. No suggestion in this initial file is an approved product change.

| ID | Scope / proposed by | Problem / source | Options and recommendation | Benefits / risks / compatibility / test impact | Decision authority / status | Applied revision / evidence |
| --- | --- | --- | --- | --- | --- | --- |
| None recorded | — | — | — | — | UNDECIDED | NOT_APPLIED |

## Required detail

Use a stable scope/session ID. Distinguish a source-consistent implementation choice from changed business policy, API/schema contract, financial semantics, scope or release authority. Record the problem, evidence, alternatives (including keeping current behavior), tradeoffs, dependencies and migration/rollback implications where relevant.

A routine reversible implementation choice within the authorized stage can be made and explained by either agent. A source conflict, missing product/provider contract or material requirements change must retain a named decision owner and the actual authorization/decision before dependent implementation. Never invent approval or silently elevate a suggestion into a requirement.

Statuses: PROPOSED, NEEDS_SOURCE_CLARIFICATION, NEEDS_DECISION, ACCEPTED_FOR_IMPLEMENTATION, APPLIED_PENDING_VERIFICATION, VERIFIED, REJECTED_WITH_REASON, DEFERRED. Record who decided, when, under what authority, the exact version and affected source/work packages. Confirmed defects belong in the findings register and may link here when their remedy requires a decision.

## DOCS-1.0.1-20260908 — implementation choices

| ID | Choice / authority | Tradeoff and disposition |
| --- | --- | --- |
| DOCS-1.0.1-D01 | User explicitly requested the 1.0.1 corrections; Codex chose explicit heading maps plus visible fallbacks | Honest bounded semantic review; no inferred complete coverage; source owners unchanged |
| DOCS-1.0.1-D02 | F002 option (a): label parent-stage context as intersection-only | Preserves all shared controls without pretending each probe belongs to every child; per-probe tagging can be considered later |
| DOCS-1.0.1-D03 | Stable-ID merge of execution columns, preserve custom fields and classifications; fail on orphaned IDs | More careful than resetting registers; changed definitions retain evidence and request revalidation |
| DOCS-1.0.1-D04 | New 1.0.1 directories and archives; previous 1.0.0 assets remain immutable snapshots | Latest live E0 work moves to the 1.0.1 kit. Do not resume from an old packaged handoff over newer work |

These are source-consistent tooling choices, not business-policy decisions, provider capability decisions or stage acceptance. Existing source gaps, DEC025–027 and platform VERIFY items remain unresolved at their owner gates.
