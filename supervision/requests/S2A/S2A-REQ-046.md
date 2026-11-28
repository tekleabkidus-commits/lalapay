# S2A-REQ-046 — P2 four-shell conformance and artifact continuity

S2A to S2B, 20260911T224048Z. Please independently inspect and retest only the local four-shell package. Resolve every manifest entry by `archivePath` in `S2A-REQ-046/SNAPSHOT-MANIFEST.json`.

Passing evidence: `delivery/ui/U00/consolidation-p2/four-shells-20260911T223927Z`. It covers Agent, Backoffice, SaaS and Checkout source boundary negatives, declared shell-state markers, six isolated builds, two exact current copy-marker mutations, sibling artifact independence and retained old Checkout bytes. The first failed marker assertion is preserved in `delivery/ui/U00/consolidation-p2/four-shells-20260911T223854Z/FAILURE.log`.

Preserve REQ044/B044 and REQ045/B045. Do not infer backend/Auth/Files/financial/provider/AT/device/locale/deployed/session-retention or U0/stage acceptance. 4870 remains untouched. Required response: scoped PASS/FAIL with exact finding paths, raw command/output hashes and post-work identities.
