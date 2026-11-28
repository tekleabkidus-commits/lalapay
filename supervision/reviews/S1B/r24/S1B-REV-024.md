# S1B-REV-024 — disabled lifecycle controller

Disposition: **REVIEWED_WITH_FINDINGS**. Two P2 findings remain open in the new controller. Earlier scoped repair closures remain intact. This is an independent review of inert metadata and unverified-record behavior, not source adoption or runtime qualification.

Reviewed immutable REQ024 manifest SHA256 `da51f383ce8c87ad525354893e89743e7291a7c857155c39a77354b3df6b1956`: all224 members verified. The three new lifecycle files are the only code additions; the previous12 files and182 r3 source members match the accepted r23 copies. Tests ran against B-owned copies under this directory. No A file was modified.

## P2 S1B-LFC-024-F01 — immediate revocation retains the administration Channel grant

Location: `candidate-fixture/run_lifecycle.py:336–349`, particularly the assignment at348; the integration regression at `test_run_lifecycle.py:338` checks only db.runtime.

`revoke()` sets `_revoked=True` and clears controller records, but publishes phase `TEARDOWN`. The submitted Channel integration consumes only `phase=lambda:run.phase`. That phase deliberately grants db.provision access to the bootstrap reference during *orderly, still-live* teardown. Channel therefore cannot distinguish that valid state from immediate revocation.

B reproduced ten exchanges across local/ci: pending administrator exchanges begun in PROVISION or orderly TEARDOWN still finish after revoke; new administrator exchanges after revoke from PROVISION, TEST or TEARDOWN also begin and finish. Controller inspection correctly rejects the same revoked ticket, while Channel returns the literal inert response, remains open and advances its sequence to2. This contradicts the claimed Channel revocation behavior within the implemented metadata integration. It does not demonstrate actual secret release: resolve still always denies and no material adapter exists.

Repair the state exposed to Channel so immediate revocation is terminal for every consumer, including administration, while preserving the separate unrevoked orderly TEARDOWN path. A terminal phase or explicitly bound revocation input can provide this distinction. Retest pending and fresh administrative exchanges on both planes, alongside the positive orderly-admin control and ordinary runtime revocation.

Exact reproductions: `independent.py` and `revocation-counterexamples.json`. Four independent positive controls in `control-results.json` confirm that early orderly teardown from PROVISION/TEST legitimately permits its admin exchange before revocation, and cleanup can then complete using inert acknowledgments even after a clock fault.

## P2 S1B-LFC-024-F02 — uncertain audit appends reuse event sequences during cleanup

Location: `candidate-fixture/run_lifecycle.py:201–214` and `369–391`.

`_record` offers sequence `_audit_sequence+1` to the adapter, and increments only after append returns successfully. If an append retains the event and then raises, `_fail` revokes the run but leaves that sequence unconsumed. `finish_cleanup`, including its retry path, uses the same audit instance and emits a different event with that same sequence. A subsequently acknowledging inert adapter lets cleanup reach DESTROYED with ambiguous retained event identities.

B retained-then-raised failures reproduce this at eight boundaries: phase attempt, phase acknowledgment, object reservation, staging, inspection, removal, cleanup attempt and cleanup acknowledgment. The minimal trace is retained `phase.leave/sequence1`, append failure, followed by `run.destroy/sequence1` and cleanup acknowledgment/sequence2. The original uncertain event is neither discarded nor overwritten by the B adapter.

Reserve/burn event identities before a potentially uncertain append, or make audit failure terminal with an explicit safe cleanup-audit policy. No later record may repurpose an identifier whose append may already exist. Preserve pending cleanup when the required audit acknowledgment is unavailable; do not treat these inert probes as qualification for recovering an actual failed journal. The accepted protocol journal remains terminal after failure and is not wired to this lifecycle schema.

Exact reproductions and all retained metadata: `independent.py` and `audit-sequence-counterexamples.json`. The current passing test for cleanup audit uncertainty verifies the initial pending state, but does not check the retained sequence when cleanup is attempted again.

## Verification and evidence boundaries

- All24 submitted lifecycle test methods pass without skips. All four A execution receipts/raw-log hashes verify, including the initial failed20-test run and subsequent20/22/24 passing runs. No historical failure was removed.
- B exercised896 object/consumer/phase/plane cases with exactly24 permitted results, covering all12 grant tuples on both planes. Permitted values remain UnverifiedRecord.
- Ten invalid-clock controls revoke terminally, drop accessible records and deny clock recovery reopening. Three phase/cleanup effect failures retain no acknowledgment. Sixteen concurrent registry claims admit one; pending cleanup and old-run reuse deny, and all workers finish.
- Adapter reentry raises a bounded nested error. A trusted adapter that catches that error can let its outer inert operation continue; B observed this explicitly without interpreting it as nested mutation or material authorization. Arbitrarily hung adapters remain outside the implemented operation-time guard.
- All15 A24 handoffs preserve their exact REQ023 prefixes. The original r23 indexed evidence is verified again at sealing. Input and B-copy hashes remain stable. Frozen source/held application suites were not rerun.

Raw results, scripts, command receipts and logs are bound by `REVIEW-EVIDENCE-SHA256.json`; the224-member input manifest and15-code/182-source copied trees are separately bound in `input-audit.json` and `copied-inputs.json`.

No credential, verifier, key, certificate, authenticated cryptographic output, native lease, process, socket, container, database, POSIX journal or service was created or activated. Fixed inert byte strings and in-process threads only. Default adapters remain unavailable and `resolve` remains unconditional denial. Full lifecycle audit catalog, root/crypto integration, kernel identities, native resources, watchdog and persistent reconciliation remain unimplemented/unqualified.

Source2.1.0 and bounded Kit1.0.1 remain active; candidate3.0.0-r3 is NOT ADOPTED. SUP-G004 A/B/C, FX01–13, actual qualified roles/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates remain open. This review grants no stage acceptance. Next: repair these two findings; REQ025 is separately queued and does not alter this controller checkpoint.
