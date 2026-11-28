# U0 follow-up evidence 002

S2A, 2026-09-09 UTC. Current planning/Kit1.0.1, frozen2.1.0. Scope: independent files produced while S2B reviews S2A-REQ-001; no application source or existing test/checker in that immutable snapshot was changed.

## Actual new evidence

- U0.01/U0.02–04: `FOUNDATION-SOURCE-UNIT-SUPPLEMENT.csv` maps60 substantive frontend01/08/09/10 units to concrete source files, actual tests and explicit missing behavior. SHA256 in SUPPLEMENT-IDENTITY.json. These are proposed semantic dispositions awaiting S2B; they do not rewrite the967-row source queue or clear its584gap rows automatically.
- U0.03-AC01: `frontend/tools/probe-boundaries.mjs` copied sources to its own `.verification` directory, verified a clean baseline, then inserted eight independent prohibited patterns. Cross-app relative/package imports, package→app imports, raw network access, credential storage, unsafe HTML, computed import and checkout service worker each produced the expected nonzero rejection. Exact commands/output in BOUNDARY-NEGATIVE-RESULTS.json. No source was removed or modified in the reviewed application.
- U0.02-AC02/03/05: `npx playwright test foundation-followup.spec.ts --reporter=list` from frontend passed5browser tests. Drawer single-control focus wrap/Escape/invoker restoration and standard confirmation checkbox/Space/return behavior passed. All4app entries preserved visible control count and avoided horizontal overflow/serious-critical axe findings with doubled literal copy at568×360 and reduced motion. Screenshots are in this directory's screenshots/; full log BROWSER-FOLLOWUP.log. This improves copy-expansion/orientation fixture evidence but is not a translation-pack or real-device screen-reader test.

The frontend source snapshots used by the tests are still S2A-REQ-001's tested code; the new scripts/tests are a supplemental review scope. No real backend, auth/MFA, Files, provider or deployment operation ran.17primitives/composites plus AppFrame are18exports; the shell is counted separately from the primitive package inventory.

## Review and next action

S2A-REQ-001 implementation review remains pending; B's source/precheck reports are not stage acceptance. Prepare S2A-REQ-002 as a small supplemental snapshot for these files and current execution appends; B may review it alongside001 without restarting the unchanged application review. Then implement confirmed B repairs as a new exact scope with retests. Remaining source contracts/localization/primitives, screen-reader/devices, numeric budget, deployed retention and E0/E2/E5 joins retain their owners and gates.
