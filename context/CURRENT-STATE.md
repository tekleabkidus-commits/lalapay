# Current observed state

Index prepared 2026-11-29 from development candidate `c0df53a` recorded in [SOURCE-OF-TRUTH.json](SOURCE-OF-TRUTH.json). GitHub main was `22c59c6`. The preceding Foundation and withdrawal checkpoint is on [draft PR #29](https://github.com/tekleabkidus-commits/lalapay/pull/29).

U0.03 adds a tenant deposit worklist with separately authorized ordinary and customized history. Completed examples distinguish exact, downward and upward confirmations, retaining requested and confirmed amounts. The agent and staff samples reconcile amounts and deadlines for two pending deposits. U0.04 withholds player deposit status on invalid observations. E0.05 closes HTTP diagnostic correlation on normal termination and escaped response sends. The existing port 4350 demo serves the four compiled applications. [Staff deposit handoff](../delivery/ui/U00/U0.03/EXECUTION.md) · [Player observation](../delivery/ui/U00/U0.04/EXECUTION.md) · [HTTP correlation review](../supervision/reviews/S1B/e005-http-correlation-20261129/REVIEW.md).

The E0.05 terminal failure callback binds the reconstructed job's tenant. Laravel can delete a manually failed job before its callback is denied inside an active tenant handler. E0.06 validates Git receipts for unsigned backend scans. U0.03 and U0.04 reconcile synthetic staff claims and player processing observations across applications. U0.02 repairs the browser checks for the Review topic listbox. All four built applications remain available through the local demo chooser.

The combined Foundation run, browser results, scan coverage, evidence hashes, open gates and next action are in the [integration checkpoint](../supervision/monitoring/FOUNDATION-WITHDRAWAL-FOLLOWUP-20261129.md). E0 and U0 remain in progress.

| Area | Observed state |
| --- | --- |
| Source | 2.1.0 frozen library; V4.4 + errata; candidate 3.0.0-r3 not adopted. |
| Planning | Playbook and stage kit 1.0.1, SUP-007 bounded reference adoption. |
| Repository | Owner authorized PR #1 at 59e05d9. Main merge 4572fbf has exactly the approved tree. All three main and PR workflows succeeded. Eight existing workspaces retained their prior state and adopted AGENTS.md and the integrated context tools. Seven distinct synchronized revisions passed all 41 workflow commands in two environments. SQLite retrieval was rebuilt and checked per working revision. The missing predecessor archive remains a documentation evidence gap. |
| Engineering E0 | IN_PROGRESS, not accepted; A63/r2 exit assessment, B051 PASS within bounded review scope. |
| UI U0 | IN_PROGRESS, not accepted; REQ048/B048 PASS_SCOPED for structural inventory handoff. |
| Later stages | No dispatch or acceptance inferred from folder presence. |
| Deployment | No qualified deployment, live money, provider certification or production acceptance established. |

## Latest reconciled evidence
- Engineering: [r2 exit assessment](../work/FOUNDATION-EXIT-ASSESSMENT-r2.md) and [B051 review](../supervision/reviews/S1B/r51/S1B-REV-051.md). The September r2 assessment recorded blocked Foundation qualification. The later fixed runner on 999b083 returned FAIL/1 in two environments: five lanes passed, the dependency and secret lanes failed, and PostgreSQL, tenant/security and nonproduction rehearsal were blocked. The 18 actual PostgreSQL cases were NOT_RUN/BLOCKED. No claim of stage acceptance. Full [E0 history](../delivery/engineering/E00/EXECUTION.md).
- UI: [B048 review](../supervision/reviews/S2B/review-048/S2B-U0-048.md) and [review status](../supervision/reviews/S2B/STATUS.md). 172 screen records and 20 journey occurrences structurally verified; semantic/runtime, backend contracts, actual accessibility/device/locale and deployment gates remain open. Full [U0 history](../delivery/ui/U00/EXECUTION.md).
- [Live control](../supervision/CONTROL.json) retains both workstreams in progress and records the integration prerequisite. [Older progress summary](../supervision/PROGRESS.md) is not sufficient to resume by itself.

This is a non-normative compact reconciliation, not a supervisor acceptance record. When a new checkpoint changes any anchored record, update the affected compact files with the actual disposition, evidence and date; keep historical records intact.

## Development checkpoints on separate branches

- The repaired 102-package Composer lock returned zero advisories, ignored groups and abandoned packages in two live full JSON audits on separate hosted runners at f0180ba9. The original lock returned 17 findings across seven packages. Mandatory frozen039 and release scopes remain open. [Hosted reproduction](https://github.com/tekleabkidus-commits/lalapay/actions/runs/46184309100/attempts/2)
- PostgreSQL 17.12 was selected for isolated development. The exact application-profile owner delta, proposed role and revocation boundaries, observable host controls and missing qualified signatures are recorded separately. The inspection saw 16 GiB, unlimited swap and unlimited PIDs against a requested 256 MiB, zero swap and 32 PIDs. The 184-file candidate is available for qualified review. Its full scan returned the same 14 findings as r3. The delivery delta scanned clean. All 13 live fixture and 18 actual database cases remain unexecuted. [Qualification decision](https://github.com/tekleabkidus-commits/lalapay/blob/fa6dca343b1abc84e0a26edfedd393442a51dc52/supervision/source-amendments/SUP-G004-A-QUALIFICATION-DECISION-DRAFT.md)
- After the original four browser repairs, U0.04 corrected invalid statement periods, revision-mismatched pages and unsafe deposit/approval cutoff rendering. On f0f4756, two independent environments each passed 273 Chromium cases, zero skipped or flaky, and 80 unit tests. Real backend, AT/device, locale and deployed flows remain open. [U0.04 handoff](https://github.com/tekleabkidus-commits/lalapay/blob/49a73d0affe02109d844c9e9793a00760955cb9c/supervision/requests/S2A/S2A-REQ-050.md)
- Nineteen of 182 original B050 contents are accounted for, including one recovered from a contemporaneously sealed file. The other 163 remain unresolved. Historical paths and newly generated evidence retain distinct provenance. Reopen recovery only on a new lead. [Recovery checkpoint](https://github.com/tekleabkidus-commits/lalapay/blob/52054dbb08621fda26a5fb0adb4fd4b80d32bcff/supervision/requests/S1A/FOUNDATION-QUALIFICATION-20261128.md)

The 2026-11-29 [E0.05 handoff](../delivery/engineering/E00/E0.05/EXECUTION.md#2026-11-29--request-correlation-at-the-use-time-encryption-audit) adds local HTTP and secret-access audit continuity evidence. The database transaction and durable audit/outbox requirements remain open.

The [E0.05 missing-resource handoff](../delivery/engineering/E00/E0.05/EXECUTION.md#2026-11-29--uniform-http-response-for-missing-route-and-query-resources) records native HTTP and query-builder classification coverage. Database and timing qualification remain open.

The [E0.05 model reload handoff](../delivery/engineering/E00/E0.05/EXECUTION.md#2026-11-29--tenant-scoped-model-reloads-and-locking-reads) records tenant-bound reload and locking-query contracts. Database row-lock behavior remains unqualified.

The [HTTP tenant lifetime handoff](../delivery/engineering/E00/E0.05/EXECUTION.md#2026-11-29--http-tenant-context-lifetime) records retention through request diagnostics and cleanup at completion or failure. Credential-derived surface bindings remain gated.

The [E0.05 aggregate projection handoff](../delivery/engineering/E00/E0.05/EXECUTION.md#2026-11-29--tenant-scoped-relationship-aggregate-projections) records owned model and collection reads. PostgreSQL and financial qualification remain open.
