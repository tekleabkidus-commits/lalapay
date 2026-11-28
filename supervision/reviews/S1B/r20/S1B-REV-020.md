# S1B-REV-020 — protocol audit/clock repair retest

Disposition: **PASS. S1B-FXP-019-F01 and S1B-FXP-019-F02 CLOSED.** Failed inert exchanges no longer retain a completion assertion, and nonrepresentable clocks take the terminal fixed-error path. No new finding was identified in the narrow repair.

Exact inputs: REQ020's23-member overlay, manifest SHA256 `15dbd7ce6b2ade5f4e7cfabd572f190dda899770acd07975e4077f0a899d9e07`, over REQ019's212 members, manifest SHA256 `f9d80723980b1d5e444b80af3e0182ae54547e45041f92ffad9b7f9763ee7170`. Only protocol.py, test_protocol.py and PROTOCOL.md change. The three PRECHECK files and182 r3 source files are unchanged. The code diff adds guarded finite-time validation in launch/state checks and replaces the pre-final-check audit outcome with `INERT_RESPONSE_VALIDATED_PENDING_FINAL_CHECKS_NO_ISSUANCE`.

Independent B verification:

- All21 original methods pass using inert inputs and simulated state/audit observations.
- B reused the exact helper definitions from its original r19 counterexample, with recorded source/helper hashes. The same four retaining-spy faults—exchange deadline, run deadline, sealed phase and append-then-error—return no value, leave sequence1, close once and retain only the accurate pending-validation event. No event claims completion.
- The original10**400 clock fault now raises the fixed RUN_EXPIRED_OR_CLOCK_INVALID error in begin and pending finish. Sixteen controls across those entry points cover positive/negative huge integers, positive/negative infinity, NaN, boolean, absent and reversed clocks. Each closes, clears pending state, calls failure once and stays closed after clock recovery. Seven invalid launch-bound controls return INVALID_LAUNCH without raw numeric exceptions.
-139 successful inert exchanges cover64 sequential runtime exchanges in both planes, four provisioning reads plus permitted teardown read in both planes, and a response just below the five-second boundary. These prove only executable state/codec behavior; no actual connection or material resolution occurs.
- The recorded A21-method output matches its raw hash and exit0. All15 A19 execution/Kit records preserve exact REQ019 prefixes. All212 base,23 overlay,6 reconstructed code/document and182 candidate-source files remain stable. Original r19 report and indexed evidence are preserved.

The audit event deliberately does not claim actual transport delivery, final completion or durable fsync. The eventual transport/custodian implementation must still record sent/uncertain/rejected outcomes honestly and implement the actual audit/cleanup guarantees. These closures do not qualify a kernel adapter, store, cryptographic provider, broker, native process or database.

All currently reported repair findings have scoped closures. Earlier r15 source-proposal, r17 metadata-precheck and r18 cache outcomes remain unchanged. Source2.1.0 and bounded planning/Kit1.0.1 remain active; candidate3.0.0-r3 stays NOT ADOPTED. G004-A/B/C, FX01–13, qualified roles and exact implementation/runtime/run authority, SUP-G001–003, incomplete E0/UI/hosted requirements remain open. No socket, key, certificate, credential, verifier, crypto output, service, Docker or DB operation was executed.

Next: independently review newly supplied REQ021 object-format/nonce primitives as a separate frozen increment. No unchanged full application, source or runtime suite needs repetition for this closure.
