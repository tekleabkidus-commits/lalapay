# S1B-REV-031 — disabled composition owner

Disposition: **REVIEWED_WITH_FINDING**. One P2 construction/dispatch race remains open: **S1B-OWN-031-F01**. Earlier repair findings retain their scoped closures. No source adoption, runtime authority or complete cleanup qualification is granted.

All241 inputs match immutable manifest SHA256 `e7076a40904c9b945aa9423747256719e518accdf554d39a25616630927859b7`. Exactly three owner files are added; the prior28 candidate files and182 r3 source members match accepted REQ030. All15 A32 handoffs preserve exact REQ030 prefixes. Both saved author executions and raw-log hashes verify. The initial36-method discovery, including17 unchanged profile tests, remains retained; B independently ran the final22 focused owner methods successfully without skips.

## P2 S1B-OWN-031-F01 — queued teardown captures a success no-op before construction finishes

Location: `candidate-fixture/composition_owner.py:285–286`, before the lock acquisition in `_dispatch` at211.

`begin_teardown()` evaluates `self._run.begin_teardown if self._run else lambda: None` before entering the owner lock. A concurrent constructor can hold that lock while `_run` is still None. The teardown thread selects the no-op, then waits. Once construction succeeds, `_dispatch` sees INERT_GRAPH_CREATED and a healthy clock/latch, executes the previously selected no-op and returns normally. The run remains active in PRECHECK instead of performing or rejecting the requested teardown.

B reproduced this deterministically on local and CI by pausing create at its first injected clock call. A passive `_dispatch` entry observer confirms that the teardown operation was already selected while `_run` was None and construction was busy. The observer forwards the same operation unchanged into the candidate's original dispatcher and lock. Both threads complete: create returns, begin_teardown returns None, phase stays PRECHECK, failed remains false, all channels remain open, and no audit record exists. The same teardown call made after construction correctly rejects PRECHECK and revokes the graph. This is a real inconsistency in the advertised serialized public operation contract, not a timeout or a material-release demonstration.

Resolve the run controller and invoke its teardown method inside the locked dispatched operation. Remove the success no-op fallback. Retest a teardown queued during successful and failed construction, normal pre-construction/unavailable calls, and genuine orderly teardown from PROVISION/TEST. Accepted concurrent operations must execute against the state guarded by the lock or explicitly reject; they must not silently become no-ops because component selection happened earlier.

Exact reproduction and controls: `construction_race.py`, `construction-race-counterexamples.json`, `race-command.json` and its raw log. All workers finished. S1A confirmed the finding and is preparing a narrow immutable repair; no repair is included in this review snapshot.

## Passing integration controls and limits

Four independent positive paths cover PROVISION/TEST orderly teardown on both planes. Admin exchanges succeed while the orderly grant is live; explicit revoke closes all channels and leaves the lifecycle/registry pending. Native cleanup acknowledges exactly its nine IDs. Public finish_cleanup and the private bound lifecycle cleanup both deny whole-run completion even with the supplied inert no-op effect. A second create cannot replace graph/journal/registry/channel/sink identities.

Ten guarded synchronous reentry controls pass: clock, wall, UTC, backend, phase effects and native adapter during ordinary operations; clock, UTC, backend and native adapter during cleanup after an existing latch. Dependencies swallow the nested error, but the fault counter still makes the outer operation fail, revokes the graph and prevents a subset-completion event.

Four partial-construction probes fail at each Channel constructor position. Every previously created channel closes, the run registry remains active/pending, and replacement is denied. A runtime client also completes64 inert exchanges before request65 fails; that failure denies another client's already-pending response and revokes the whole graph without appending the invalid request. The journal remains healthy for permitted inert subset evidence, not for renewed ordinary access.

These controls do not qualify asynchronous external callbacks, hung dependencies, a host watchdog or persistent cross-process exclusivity. Trusted Python dependencies and private attributes are not a sandbox. The profile's14 metadata resources and native nine-resource acknowledgment still do not prove actual broker/client/session/FD/trust/namespace/host cleanup. No operational adapter may be inferred from the passing model.

The separate frozen preparation note was reviewed for the intended contract: stable per-owner graph, callbacks that latch rather than revoke under producer locks, target-phase checks, immediate graph revocation, preserved sink identity and unavailable whole-run cleanup. The implementation carries those boundaries except for the specific race above. It preserves original producer event meanings and attempt/request/global identities; it does not synthesize actual crypto, native process or delivery evidence.

## Preservation and evidence

B verified all3,463 protected original files against the previously pinned baseline manifest SHA256 `883725c415b0511d2b11c6f86910a90c726505f95c5e011d13564c7e65cd252d`. Both1.0.1 ZIPs and the040010 companion retain their exact held hashes. These are read-only preservation checks; companion contents were not re-reviewed or claimed to contain later handoffs. No archive or unchanged full application/source suite was run.

At sealing,241 inputs/31 copied code files/182 copied source files and original r30 indexed evidence remain stable. REVIEW-EVIDENCE-SHA256.json binds B scripts, raw logs, receipts, results and preservation proof; copied trees are separately bound in input-audit.json/copied-inputs.json. No A file was modified, and no B test setup correction or failed B attempt occurred. The counterexample script succeeds by asserting the observed defect.

No real material, cryptography, filesystem audit/fsync, lease, native process/service, socket, container, database or resource deletion occurred. Source2.1.0/bounded Kit1.0.1 remain active; candidate3.0.0-r3 NOT ADOPTED. G004-A/B/C, FX01–13, actual qualified reviewers/implementation/runtime/run authority, SUP-G001–003 and incomplete E0/UI/hosted gates remain OPEN. Next: exact narrow F01 repair retest; keep complete operational resource/recovery work separate.
