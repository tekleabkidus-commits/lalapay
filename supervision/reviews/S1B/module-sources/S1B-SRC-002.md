# S1B-SRC-002 — E0 module dependency source determination

Status: source analysis complete; application review NOT_RUN. Parent: S1B. Related request: S1A-REQ-001 question 2. Stage: E0/E0.02 foundation boundaries; future ProviderReversals and Support Lookup integration gates remain open. Confidence: high on text contradictions and source precedence; no claim that an eventual integration design has been implemented or proved.

**Recommendation:** preserve S1A option A for E0: deny direct ProviderReversals imports/calls to Deposits, Withdrawals and Fraud; do not add exceptions to make the graph green. The required reversal behavior can use the documented event/owner-command discipline, but its exact integration design still needs a bounded review. Keep the 36 names supplied by the backend inventory plus its explicit normative additions. Preserve Support Lookup's mandatory capability and clarify its eventual implementation placement before E14; its absence from E0's canonical scaffold list is not evidence the capability may be dropped.

## Reviewed snapshot and authority

Snapshot `S1B-SRC-002-SNAPSHOT-1`, captured 2026-09-08T21:23:40.3419114Z, contains 12 copied source documents from `implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering`. All 12 frozen originals were unchanged before/after copy and byte-identical to `documentation/docs-engineering`. Exact SHA-256 identities, byte lengths and roots are in [the manifest](S1B-SRC-002-SNAPSHOT-1.json). Relative source paths and lines below refer to these exact copied bytes under `snapshot/docs-engineering`; identical source lines exist at both original roots.

- `00-README-DOCUMENTATION-INDEX.md` §3 and lines 13–16, 66: specification as amended by errata wins; otherwise the normative owner wins. Line 98 assigns provider reversal events/cases/dispositions to `domains/25`. Lines 70–72 assign financial transaction patterns, lock order and flows to `backend/04`.
- `backend/01` line 13: owns inventory, ownership boundaries, dependency rules and layering. §5 lines 78–81 forbids core→feature imports, permits direct synchronous calls only along declared map edges, and prohibits foreign table access. §6 line 85 requires one financial use case's commit to remain whole and puts nonfinancial multi-module effects on the outbox.
- `implementation/02` lines 13–21: §3 is normative; the document owns the graph. §9 line 93 says backend/01 wins if graph/inventory disagree. It is therefore incorrect to dismiss all of this document as merely explanatory.
- `spec/ERRATA-V4.4.md` entry 6 line 21 adds the `domains/25` behavior to the frozen prose. No later amendment in this snapshot authorizes a relaxed dependency whitelist or arbitrary upward imports. Frozen spec §29.3 lines 3124–3167 is a recommended conceptual tree, not a replacement canonical folder list.

## S1B-SRC-002-A — ProviderReversals graph contradiction

Type: confirmed source conflict. Severity: P1 integration blocker / P2 E0 contract ambiguity. Expected: one acyclic, explicit, CI-enforced graph preserving owner APIs and the reversal behaviors. Actual: the map simultaneously declares dependencies and forbids them.

Exact evidence:

| Source | Rule / observed text |
| --- | --- |
| `implementation/02` §2 lines 29–34 | Fraud is Layer 4; Deposits and Withdrawals are Layer 3. |
| `implementation/02` §3.1–3.2 lines 55–56 | Strictly lower dependencies only; Layer 3 whitelist is Deposits→Routing, Withdrawals→Routing, CustomizedDeposits→Deposits. No other same-layer edges. |
| `implementation/02` CHG-0005 addendum line 98 | ProviderReversals is Layer 3 and depends on ProviderIntegrations inbox, Deposits/Withdrawals dispositions, FloatLedger and Fraud cases; the same paragraph says §3 rules are unchanged. |
| `backend/01` §5.2 and §6 lines 79, 85 | Cross-feature communication prefers outbox events; synchronous calls only along declared graph edges; nonfinancial multi-module effects ride the outbox. |

Reproduction from the source: assign the stated layers and apply §3.1–3.2. ProviderReversals→Deposits and →Withdrawals are 3→3 without an exception; →Fraud is 3→4. All three are rejected, while the same addendum names them. A contract/DTO under the foreign module namespace is still an import dependency; moving it into a generic Shared area cannot quietly confer new domain authority or evade §3.9.

Required behavior does not depend on inventing an unrestricted upward call:

- `domains/25` §4.2 line 43 requires CAS to REPORTED, a risk case, and an event, with zero ledger effect. Its §4.5 line 60 and `domains/15` §§2–3 lines 26–29 and signal S20 line 61 support event-triggered Fraud processing and flag→case behavior. These are nonfinancial cross-module effects suitable for backend/01's outbox discipline.
- `domains/25` §5 lines 64–74 requires the exact withdrawal state dispositions and existing Flows 10/13/24. Keep these in Withdrawals-owned handlers, entered through source-consistent transport/commands. An async consumer must retain CAS, inbox dedup and the source state table, not mutate another owner's Eloquent models.
- `domains/25` §4.3 lines 49–52 and `backend/04` Flow21 line 618 require a dual-approved full re-credit and deposit/manual REPORTED→RESOLVED_AGENT_RECREDITED in the **same** closure. This cannot be replaced by two sequential transactions or a delayed status event. The owning use-case handler must use FloatLedger's sanctioned API inside the same transaction. `backend/01` line 50 assigns ledger ownership to FloatLedger; `domains/25` line 91 requires zero automatic ledger writes from either inbound event class.
- Fraud lifecycle effects remain permissioned Agents API calls to BLOCKED/RISK_FROZEN only (`implementation/02` line 59; `backend/01` line 60); the signal must not invent an automatic money or suspension path.

Smallest current action: document direct-deny behavior in E0's graph decision, encode rejection fixtures for the three disputed edges, and retain an explicit future integration gate. Do not claim the published graph is internally consistent. The source's event preference is a source-backed implementation direction; it does not by itself prove the completed ProviderReversals integration.

Precise remaining engineering question: should the addendum's “depends on” describe event/capability relationships rather than permitted direct imports, with deposit/withdrawal handlers owning their commands and Fraud consuming events, or should the normative graph be revised with a different placement and explicit edges? Recommend the first interpretation because it preserves the existing strict rules and owner boundaries. The second needs a complete revised DAG and cannot silently make Fraud an upward callable dependency. Full financial commits still cannot be split under either option. The supervisor may record this engineering interpretation now; frozen source bytes remain unchanged, and source correction belongs in a versioned change record.

Verification gate: independently review the actual namespace boundary config and positive/negative fixtures at an A-provided stable application snapshot. Later verify `domains/25` event-content/replay/before-finality cases, every §5 state row, Flow21 atomic status+ledger and dual-approval behavior, and R7/R13 races. These are NOT_RUN here.

## S1B-SRC-002-B — SupportLookup and amendment inventory

Type: confirmed inventory inconsistency with a source-backed E0 handling recommendation. Severity: P2; no confirmed application defect. Expected: one canonical module inventory and no loss of required support capability. Actual: backend/01 §4 lines 42–74 contains 30 module rows and omits SupportLookup; implementation/02 lines 29, 60–61 treats SupportLookup as a Layer-4 module with read-only financial access.

`backend/02` line 129 explicitly adds six names under normative structure/naming authority: FeatureToggles, FundingRequests, ReconciliationFeed, FloatControl, ProviderReversals and Limits. The corresponding amendments and owner capabilities exist; these are additions to, not renames of, the matrix's 30 rows. AgentDebtWriteOffs and FloatTransfers are already in those 30 rows (backend/01 lines 62–63), so do not double-count them. The 36 explicitly named modules are therefore a defensible E0 scaffold scope; “backend/01 is canonical” must not be used to erase the six normative additions.

SupportLookup has no explicit backend/02 addition. The map's own §9 precedence rule supports not inventing a 37th mandatory E0 module solely from its graph. However `domains/22` line 13 owns the capability; §§2–5 lines 24–38 require tenant-scoped search, immutable timeline, field-sensitive permission gates, audited reveals and append-only case notes. `implementation/01` E14 lines 186–191 expressly includes it. This is a placement question, never a deferral/deletion of the support feature.

Smallest action: retain the 36-name E0 scaffold and record “Support Lookup capability required; module placement to reconcile before E14 implementation.” An eventual Reporting-contained capability or an explicitly approved SupportLookup module could both preserve the read-only financial boundary, but neither placement is fully settled by the reviewed source. Do not label the whole source inventory synchronized. Verification: compare exact scaffold names and module boundary behavior at a stable A snapshot; later prove domains/22 acceptance. NOT_RUN here.

## S1B-SRC-002-C — Closure whitelist must defer to financial owners

Type: adjacent source inconsistency/caution for E0 lint scope. Severity: P2. `implementation/02` §3.3 line 57 literally permits financial closures to invoke only FloatLedger, Idempotency, Audit, outbox writes and own tables. The same map's addendum line 98 places Limits arithmetic in consuming closures. `domains/24` §3 line 42 requires resolution inside the deciding transaction, and §6 lines 121–124 requires cap queries under the governing locks. `backend/04` Flow1 lines 191–197, 210 requires lifecycle, approved-account and limit/capacity guards under the account lock. Flow21 line 618 requires dual approval and owning deposit mutation in one commit.

Source-backed resolution: implement the financial owner contracts, sanctioned module APIs and pure-DB boundary; do not turn the older literal whitelist into a lint that makes required in-transaction guards impossible or moves financial validation before locking. `00-README` lines 70–72, 94 and `backend/01` line 85 settle the applicable ownership. This does not permit provider HTTP, Redis, direct notification/Telegram calls, foreign Eloquent writes, or unlisted direct graph edges. Keep closure-purity checking separate from graph import checking and carry the source wording mismatch as such.

## Actual checks and limits

Executed: read-only source inspection; line extraction; before/copy/after SHA-256 comparison for all 12 frozen documents; equality to the current source tree; canonical backend/01 matrix extraction (30 names, no SupportLookup). Re-runnable [verify-snapshot.ps1](verify-snapshot.ps1) verifies the saved manifest against copied, frozen and original files and repeats the matrix extraction. Its exact output is saved in `S1B-SRC-002-CHECK-1.json` after execution.

Not executed: A's application tests, dependency lint, runtime queues, generators, migrations, provider calls, database writes or application acceptance. The named edge rejection reproduction is a source-rule evaluation, not an application test. No changing application files were reviewed as stable, and no A-owned or frozen files were edited. The S1A request was read only to identify the question; its package/preservation claims are outside this bounded analysis.

Next action: root S1B sends the E0 direct-deny and 36-module recommendation to A, and records/escalates the exact event/capability graph interpretation if a supervisory architecture decision is needed. When A supplies a stable E0.02 application snapshot, inspect boundary config and actual positive/negative fixtures; do not infer PASS from this source report.
