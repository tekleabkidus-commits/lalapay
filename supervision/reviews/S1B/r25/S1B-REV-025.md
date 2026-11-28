# S1B-REV-025 — native metadata controller

Disposition: **REVIEWED_WITH_FINDINGS**. Two P2 findings in the new native module remain open. REQ024 controller findings remain separate, with REQ026 repair queued for exact retest. No source adoption, stage acceptance or operational qualification is granted.

Immutable REQ025 manifest SHA256 `ba278daf9f456170226a0e2e566c0a90ddc050c33721683e39e7ebc474a0f113` verifies all222 inputs. Only three new native files are added; previous15 candidate files and182 r3 source members match REQ024. All15 A25 histories preserve their exact A24 prefixes. Both A25/28-method test receipts and raw logs verify. B tested copied files only.

## P2 S1B-NAT-025-F01 — native audit IDs are reused after uncertain appends

Location: `candidate-fixture/native_metadata.py`, `_event` (increment after `append_and_sync`) and `cleanup` retry.

The native controller has the same commit-after-ack sequence issue independently found in REQ024. An audit adapter may retain an event and then raise. `_sequence` remains unchanged; cleanup or its retry offers the same ID again. Retained events can therefore share a sequence, including distinct operations. The controller can subsequently report INERT_NATIVE_CLEANUP_ACKNOWLEDGED with that ambiguous audit history.

B reproduced fourteen cases: local/ci at publication before/after adapter, launch before/after adapter, retirement removal before/after acknowledgment, and final cleanup acknowledgment. Every case stays pending on the original exception, then reuses the retained ID when the inert sink acknowledges cleanup. The final-cleanup case reissues the same ID even though the nine completed resource acknowledgments are correctly preserved.

Reserve/burn producer event IDs before offering an uncertain append, or provide a terminal audit-failure policy that never reuses possibly retained IDs. Keep cleanup pending whenever its required audit cannot be acknowledged. Preserve uncertainty and before-retention gaps rather than rewriting old events. This is a producer-metadata finding: the accepted protocol journal itself remains terminal after append failure and is not integrated with this module.

Evidence: `independent.py`, `audit-sequence-counterexamples.json` (all fourteen retained records and first subsequent cleanup records), and captured command/log receipt.

## P2 S1B-NAT-025-F02 — nested resource identities bypass observation validation through custom equality

Location: `candidate-fixture/native_metadata.py`, `_lease`, the ProcessObservation family comparison in `launch`, and `_remove`.

These boundaries require the outer carrier to be exactly ResourceIdentity, then compare the carrier with the sealed resource using dataclass equality. They do not validate the carrier's nested scalar types before that comparison. Python dataclass equality invokes those fields' equality methods. A string subclass holding a foreign value can return true for equality and false for inequality, so the supposedly exact resource comparison accepts it.

B supplied `B-FOREIGN-<field>` string-subclass values in each of resource_id, kind, run_id, owner_uid and path. All fifteen combinations were accepted across LeaseObservation.resource, ProcessObservation.family and RemovalObservation.resource. Publication reaches LEASE_STAGED; launch reaches RUNNING; nine such foreign removal observations let cleanup reach INERT_NATIVE_CLEANUP_ACKNOWLEDGED. In contrast, all fifteen matching controls with plain wrong strings reject and stay CLEANUP_PENDING. The submitted custom-equality test covers replacing the entire outer carrier; it does not cover fields inside an exact carrier.

Validate every observed ResourceIdentity field's exact builtin type, format and closed invariants before value equality, consistently at lease publication/re-observation, process identity and removal receipts. Return fixed safe failures for malformed carriers and require no acknowledgment/progress for them. Preserve acceptance of legitimate, independently constructed but structurally exact observations.

This is a concrete gap in the implemented metadata validator, not proof of actual kernel impersonation or resource deletion. Inert observations remain unqualified, and the module contains no real resource adapter.

Evidence: `nested-identity-counterexamples.json` records the registered and supplied field values, their custom type and accepted state for every case; `identity-negative-controls.json` records all fifteen plain-value denials. The B test subclass and exact construction are in `independent.py`.

## Passing controls and limits

All28 submitted test methods pass without skips. Two independent full metadata paths, one per plane, stage/launch all three native slots, retire issuer/initdb before advancing, retire the server in TEARDOWN, and remove exactly nine registered resources. Cleanup works after a clock fault and remains distinct from whole-run DESTROYED. Normal audit sequences are consecutive. Material publication always denies. Twelve simultaneous duplicate publications yield one adapter attempt/one staged result and eleven denials, with terminal pending state and no live workers. The uint64 exhaustion guard rejects before audit or adapter invocation.

The current model has fixed lexical path shapes, exact one-use launch token identity and explicit pending outcomes. It has no sole-run-registry integration, actual path or kernel identity, material/crypto publication, durable lifecycle/native audit integration, independent watchdog, full client/broker teardown or persistent restart reconciliation. These are acknowledged future work, not counted as new defects in this increment. No source, full application suite or runtime qualification was repeated.

All222 inputs/18 copied code files/182 copied source files and original r24 indexed evidence remain stable at sealing. Evidence scripts, raw logs, receipts and results are bound by `REVIEW-EVIDENCE-SHA256.json`; input trees are separately bound in `input-audit.json` and `copied-inputs.json`.

No material, lease file, native process, socket, crypto operation, database, container, service or filesystem deletion was performed. Inert observations and in-process threads only. Source2.1.0 and bounded Kit1.0.1 remain active; candidate3.0.0-r3 NOT ADOPTED. G004-A/B/C, FX01–13, actual qualified reviewers/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates remain open. Next: exact REQ026 controller retest, then frozen native repair of these findings.
