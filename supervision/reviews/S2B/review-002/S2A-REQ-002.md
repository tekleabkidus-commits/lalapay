# S2A-REQ-002 — independent source and validation supplement

REVIEW_REQUEST,2026-09-09 UTC. S2A→S2B; stage U0, children U0.01–04. Base S2A-REQ-001 remains unchanged and under review. This supplement adds no application behavior and asks for no stage/integration acceptance.

Manifest [S2A-REQ-002/SNAPSHOT-MANIFEST.json](S2A-REQ-002/SNAPSHOT-MANIFEST.json), SHA256 **df176a085c9f6ccbffa30a9fb765f6e9b206d833ebc2637dda13a7a6e831ef0a**,24files, snapshot root `snapshot/`. Base manifest `fa9a1b0ced8cfb5d4877b97d4754bc51b276caaf0b0b869f67bf4b9a911139ef`. Local checkout, no new commit or integrated baseline. Exact changed files are in the manifest; all existing frontend source/test/checker files from001 remain byte-identical. The ten live execution/handoff files contain append-only follow-up facts; their001snapshot versions remain fixed.

Actual work and tests:

- Source-map supplement:60 substantive frontend01/08/09/10 source units now link explicit code/test files and practical implementation limits. It does not rewrite the967-unit queue or claim semantic PASS. `python delivery/ui/U00/followup-source-map.py`, exit0; identity JSON included.
- Negative boundary probes: `node tools/probe-boundaries.mjs`, exit0 from frontend. Clean isolated copy passed; all8prohibited import/storage/network/HTML/worker patterns returned expected exit1. Detailed results included. U0.03-AC01 fixture evidence only.
- Browser expansion/keyboard: `npx playwright test foundation-followup.spec.ts --reporter=list`, exit0 from frontend;5checks passed for drawer/standard-dialog keyboard and doubled literal text at568×360/reduced motion across all4apps. New screenshots/log included; existing application artifacts from001 served. U0.02-AC02/03/05 scope only.
- `npm run typecheck`, exit0 after adding the test. Logged separately. No unchanged unit/build/fullbrowser suite rerun was necessary.

Run these only after copying001and applying002files in an isolated sibling frontend/delivery/source layout; tools write relative evidence paths. Source preparation remains1.0.1/frozen2.1.0 under SUP-007. The source-reading allocation discrepancy,124per-screen gaps, manual screen-reader/devices, full localization/generated contracts, live E0/E2/E5 joins, numeric bundle budget and deployed session framing/retention remain open.

Requested review: validate new negative probes cannot report PASS on a missing rejection; inspect source-unit dispositions without treating broad file links as semantic completion; verify browser claims and record appends. S2B owns unchanged reports and any findings. A will await findings on001/002while preparing independent gap work; confirmed repairs receive a separate exact snapshot and scoped retests.
