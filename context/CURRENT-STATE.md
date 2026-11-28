# Current observed state

Index prepared 2026-11-28 from the branch snapshot recorded in [SOURCE-OF-TRUTH.json](SOURCE-OF-TRUTH.json). The underlying engineering and UI records are dated 2026-09-11/12; do not treat them as new test results. No live local environment or production was inspected.

| Area | Observed state |
| --- | --- |
| Source | 2.1.0 frozen library; V4.4 + errata; candidate 3.0.0-r3 not adopted. |
| Planning | Playbook and stage kit 1.0.1, SUP-007 bounded reference adoption. |
| Repository | GitHub main now contains committed files. Historical references to unborn HEAD/no remote reflect the old local workspace. Actual local sync, baseline integration, signed provenance and runner/owner gates are still unverified. |
| Engineering E0 | IN_PROGRESS, not accepted; A63/r2 exit assessment, B051 PASS within bounded review scope. |
| UI U0 | IN_PROGRESS, not accepted; REQ048/B048 PASS_SCOPED for structural inventory handoff. |
| Later stages | No dispatch or acceptance inferred from folder presence. |
| Deployment | No qualified deployment, live money, provider certification or production acceptance established. |

## Latest reconciled evidence
- Engineering: [r2 exit assessment](../work/FOUNDATION-EXIT-ASSESSMENT-r2.md) and [B051 review](../supervision/reviews/S1B/r51/S1B-REV-051.md). Scoped logging, tenant mutation and scanner repairs accepted; integrated Foundation remained BLOCKED/nonzero. The 18 actual PostgreSQL cases were NOT_RUN/BLOCKED. No claim of stage acceptance. Full [E0 history](../delivery/engineering/E00/EXECUTION.md).
- UI: [B048 review](../supervision/reviews/S2B/review-048/S2B-U0-048.md) and [review status](../supervision/reviews/S2B/STATUS.md). 172 screen records and 20 journey occurrences structurally verified; semantic/runtime, backend contracts, actual accessibility/device/locale and deployment gates remain open. Full [U0 history](../delivery/ui/U00/EXECUTION.md).
- [Live control](../supervision/CONTROL.json) retains both workstreams in progress and records the integration prerequisite. [Older progress summary](../supervision/PROGRESS.md) is not sufficient to resume by itself.

This is a non-normative compact reconciliation, not a supervisor acceptance record. When a new checkpoint changes any anchored record, update the affected compact files with the actual disposition, evidence and date; keep historical records intact.

## Integrated worktree checkpoint

This branch includes approved main merge 4572fbf848b22715c2ecae764a19a7ad8e0cb467. PR #1 documents the accepted documentation-only historical comparison limitation. The predecessor archive remains outstanding. Independent Foundation runs on 54912b0 returned 1. Five lanes passed, two failed and three were blocked. The owner selected the PostgreSQL 17.12 design for preparation. Qualified adoption and run approvals remain open. [Branch evidence](../supervision/requests/S1A/FOUNDATION-QUALIFICATION-20261128.md)

The latest fixed Foundation replay at 999b083 returned exit 1 in both environments, with five lanes passed, two failed and three blocked. Separate live hosted Composer attempts passed for the exact repaired lock. The integrated PostgreSQL precheck found three unenforced process/cgroup limits. [Stage history](../delivery/engineering/E00/EXECUTION.md) and [qualified review request](../supervision/source-amendments/SUP-G004-A-QUALIFICATION-DECISION-DRAFT.md).
