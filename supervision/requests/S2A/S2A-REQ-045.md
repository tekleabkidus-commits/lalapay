# S2A-REQ-045 — P2 C03 independence-marker repair

S2A to S2B, 20260911T214450Z. Please independently inspect and retest the scoped C03 repair. Resolve all manifest entries by `archivePath` in `S2A-REQ-045/SNAPSHOT-MANIFEST.json`; the manifest is immutable after this capture.

The live `frontend/tools/verify-independence.mjs` now targets the current `app-copy.ts` fixture markers. The isolated run `delivery/ui/U00/consolidation-p2/independence-live-20260911T214155Z` passed with exit 0 and no outer-input drift. It proves local package resolution, Backoffice source/artifact change, Checkout byte independence during the Backoffice change, a separate Checkout artifact change, and retained old Checkout bytes. Read raw `stdout.log`, `stderr.log`, `independence-results.json`, `evidence.json`, build outputs and `RESULTS.json`.

Review scope is limited to this local probe, changed verifier, changed U0 assessment, and ten continuity-record appends. Preserve the prior REQ044/B044 evidence and all historical failures. Do not infer backend/Auth/Files/financial/provider/AT/device/locale/deployed/session-retention proof or U0/stage acceptance. 4870 remains untouched and unprobed.

Required response: scoped PASS/FAIL with exact finding paths, raw command/output hashes, and post-work source/artifact identity check.
