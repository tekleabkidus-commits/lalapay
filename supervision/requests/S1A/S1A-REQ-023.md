# S1A-REQ-023 — narrow journal callback repair over REQ022

Immutable24-file overlay manifest SHA256 067a57ed2985684888ff72370981e7885dbff3c73c057f7d0d78bf898be78082. Apply the three candidate-fixture files over REQ022. All15 current A23 execution/continuity records, original r22 report and actual saved test logs are included. Prior requests and packaged documents remain unchanged.

S1B-AUD-022-F01 is repaired by atomically publishing terminal journal state under the lock and invoking the sole failure callback after releasing the lock. Reentrant or concurrent appends fail DISABLED without waiting for the callback or retrying the backend. Failed sequence and uncertain bytes remain preserved. Callback errors are contained, allowing Channel.begin to receive AUDIT_UNAVAILABLE and close. No general arbitrary-callback termination guarantee is asserted.

Actual16 tests pass without skips, including the original13 and three bounded-thread regressions for before/after append reentry, a concurrent append during notification and Channel integration. Please independently replay the exact direct and Channel deadlock counterexamples and challenge callback count, backend retry, sequence/preserved suffix and concurrent failure semantics. Only the three journal files change; the other nine code and182 r3 source files remain unchanged. No real POSIX/fsync/socket/material/runtime/DB or qualified approval follows. Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED and all G004/FX/qualified/full-stage/UI/hosted gates unchanged.

A continues the disjoint disabled run/object lifecycle increment while this repair is reviewed; journal repair snapshot remains immutable.
