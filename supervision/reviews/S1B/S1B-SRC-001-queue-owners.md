# S1B-SRC-001 — E0 queue ownership and remaining pool contract

Date: 2026-09-09 local. Type: SOURCE_CONFLICT / TECHNICAL_ANSWER. Scope: E0.03 configuration prerequisites, E0.06 deploy readiness, future E5 worker enablement. Severity: material before worker enablement; confidence high. Outcome: REVIEWED_WITH_FINDINGS on source scope only.

Exact snapshot: source-snapshot/MANIFEST.json, SHA-256 `63b7734c7176e6ed2616221a62b9437e1892662e49392eb76c9d09755befe0c6`. Source release 2.1.0; backend/05 and infrastructure/06 version 2.0.0. The five copied files equal the documentation tree before/after capture and the frozen Playbook 1.0.0 baseline. This identifies source evidence, not an application checkpoint.

## Source-resolved part

The authority index (`00-README-DOCUMENTATION-INDEX.md`, line 17) gives precedence to the specification as amended by errata, then the normative owner. Its registry does not expressly list queue naming, but both relevant documents agree on the owner: backend/05 line 13 declares ownership of queue topology/naming; infrastructure/06 line 13 explicitly delegates naming and queue semantics to backend/05. Infrastructure/06 lines 18–20 require one independent pool per backend/05 queue class, and §7 requires parity.

Therefore backend/05 §4 is the source-backed canonical queue list: `financial-recovery`, `fanout`, `notifications`, `telegram`, `reports`, `maintenance` (with the displayed `queue:` notation preserved when resolving actual configuration syntax). Backend/05 §4 also requires provider-recovery and Telegram isolation. Infrastructure/06's table cannot authorize merging Telegram into notifications or substituting `financial`, `webhooks` and `reports-exports` as new canonical queue names. The source specification §29.6 contains general queue duties, not a competing queue-name catalog; the errata does not replace this catalog.

Expected: configuration uses backend/05 names and preserves infrastructure/06's compatible timeout/process-isolation obligations. Actual: the source infrastructure table names conflicting pools/classes and groups Telegram into notifications. Reproduction: compare backend/05 §4 to infrastructure/06 §1; their explicit parity requirement fails. This is a confirmed source contradiction, not yet a reproduced application defect.

## Remaining bounded question

Infrastructure/06 lines 24–31 require reserved capacity for two financial pools, with one named `financial` carrying outbox-fed financial/hold/expiry-adjacent work; backend/05 has no queue named `financial`, and its `fanout` class includes both freeze fan-out and notification builders. The old `webhooks` class likewise has no exact named counterpart. Queue-owner precedence resolves names but does not itself specify the replacement reserved-capacity allocation or an exact mapping of those workloads. Do not silently assert `financial = fanout` or fold all webhook work into a guessed destination.

Recommendation for A: proceed with the canonical six-name configuration contract and source-consistent inequality checks (`HTTP timeout < job timeout < worker timeout < retry_after`, with margins), while keeping actual publishers/workers disabled until the explicit pool/workload and reserved-capacity mapping is reviewed. Preserve this as a narrow integration gate; it need not prevent the health slice, module guard work, documentation checks, or other independent E0 work. Never call unavailable hosting/worker verification complete.

Supervisor decision requested: choose whether to approve a derived six-pool mapping with explicitly documented reserved headroom/workload allocation after A proposes it, or retain the activation gate pending source-owner correction. Recommend the derived mapping only where it preserves all isolation and financial pickup requirements and has independent load/isolation evidence; otherwise retain the gate. No paid infrastructure or actual worker activation is requested by this report.

## Checks and limits

Actually executed: read-only PowerShell/rg inspection of the authority index, backend/05, infrastructure/06, specification queue sections and errata; SHA-256 comparison/copy of five governing files against the frozen baseline. All five before/after/snapshot/frozen comparisons matched. No application runtime, pool-parity implementation test, timeout test, worker saturation, deployment, Laravel Cloud verification or rollback test was run. No application, authoring, source or live handoff file was changed.

Fix verification at a later stable checkpoint: canonical queue registry equals backend/05 §4; every enabled queue has a separate process pool with accepted workload/headroom mapping; Telegram saturation cannot affect financial pools; reports saturation cannot consume financial capacity; timeout inequalities reject deliberate bad values. Provider behavior and financial correctness need their own source-required evidence.
