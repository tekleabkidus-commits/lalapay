# Agent Portal posted ledger independent review

Local U0.03 technical review of the read-only Agent Portal history from PR #41 at 9d94af4. The shared contract and data came from e81e2ea, b8f293c and b6da929. Check the receipts below for the exact software revision.

## Source and account facts

Domains/05 §§3, 6 and 7, database/03 §§3–4, domains/31, frontend/02, frontend/08 CHG-0005, api/01 and api/04 govern this slice. The displayed signed amount, stored book balance after posting, public counterpart reference and safe attribution are projections of posted entries. Only the independently authorized session for this agent and account can read them. REVERSAL is a compensating entry. WITHDRAWAL_EXCEPTION_CREDIT stays separate from provider-finalized withdrawal credit. Transfer references are public FT references, and a parent-originated transfer can omit the staff/system label. The statement includes neither active exposure nor holds, and cannot be used to derive available float.

The reviewer replayed all seven entries against the opening zero balance with exact minor-unit integers outside the browser. Signed activity comprised +10,000.00 staff top-up, +3,200.00 withdrawal credit, −500.00 routed deposit, −299.25 manual deposit, +100.00 transfer in, +75.00 adjustment and −75.00 reversal. The resulting supplied balance is 12,500.75 ETB at the September 18, 09:00 UTC capture. Positive credits could not exceed post-balance and the initial credit had to match post-balance. Separate exact comparisons tested one-cent distinctions above the IEEE-754 safe-integer boundary. Browser code reads the independently supplied amounts and performs no monetary addition.

Pages follow the supplied descending account sequence. The unfiltered complete capture has gapless sequence 7 through 1 across three pages. A UTC-day selection may omit intervening sequences. Database/03 serializes sequence under the account lock while created_at defaults to transaction time, so sequence is the ordering authority even when concurrent timestamps overlap. Independent tests covered midnight/subsecond boundaries, empty selected day versus absent response, tied and interleaved transaction clocks, mixed snapshot/session, duplicate cursor and row, cursor jumps, stale and fresh suspended reads, revocation, opposite-sign carry and the origin. A mounted view received a contradictory replacement for a previously visible public FT reference. The replacement did not appear. Public observations preserve only own posted data, with opaque internal keys kept out of rendered output.

## Independent verification

Precisely `5da99718557caf4132750da3513bcffa810fd72b` passed 167 repository unit cases and four isolated reviewer cases, TypeScript, app boundaries, four production builds, artifact budgets, 12 independently rerun Playwright/Chromium 156 cases and all 41 configured local workflow commands. The independent task packet covered 59 original documents, 7,830 source units and 35 U0.03 acceptance identifiers, with zero unallocated units.

The initial developer browser spec used exact DOM text for responsive cells with aria-hidden mobile column labels. The reviewed assertions use the actual accessible cell name at 320px and 1280px. Adjacent amount comparisons now reject an impossible debit greater than the prior balance. Expanded real-App 390/800/1280 views passed targeted WCAG 2A/AA and 44-pixel keyboard target checks.

All twelve output files from the three other applications matched PR #41 exactly. The build manifests cover HTML, JS, CSS and the internal Vite manifest for each app.

| Receipt | SHA-256 |
| --- | --- |
| Source context | `8fdb3408cbdd1ac5e2a86f9370d8f170e869d4d5c83f21923d2f6d8a1885abe6` |
| Unit and build transcript | `e2d39c3d6011e4134445f1e2b535413b2937eb611305d1d514a581c5e5b71f2a` |
| Focused browser transcript | `caff2c998e575000920bda3e1925b54af81c0712010834546c09f88bd87d9c1f` |
| Sixteen-file build manifest | `2f7bfe7d50fdd7b3d51b97e23a3b195ddfcfd454e40bdd546279610cf84eced8` |
| Exact workflow report | `1d8578e74933a8114d12b2d6186b7d8c44ec7d7b742799b7ab970467725e6b6b` |

**Disposition: PASS_SCOPED** for the local synthetic read model. Live source authorization, persistence, full reconciliation, exports and stage/release acceptance remain outside this technical review.
