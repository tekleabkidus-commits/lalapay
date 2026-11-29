# Backoffice posted ledger independent review

Local U0.03 technical review of the synthetic staff history from PR #41 at 9d94af4. Shared projection commits e81e2ea, b8f293c and b6da929 were reviewed with the tenant application.

## Source and account facts

Domains/05 §§3, 6 and 7, database/03 §§3–4, domains/31, frontend/03, frontend/08 CHG-0005, api/01 and security/13 govern this slice. Tenant staff need agents.view_ledger for their scoped history. Balance, top-up and support grants alone cannot show the rows or their notes. Staff, session, tenant, public agent alias, account, currency/scale, exact capture/revision/time and source cursor must agree. Each posted row keeps its supplied signed amount and balance_after. Active exposures and holds, cash positions, settlement and available float are outside this history.

The reviewer replayed seven supplied posted entries and all three page opening/closing boundaries offline with exact minor-unit arithmetic. A verified opening at zero and terminal captured balance of 12,500.75 ETB reconcile. The positive 75.00 adjustment and separate negative 75.00 full reversal join through reciprocal source identifiers, account scope, sequence, type, full signed magnitude and compatible original/compensating roles. The 100.00 incoming transfer has its own permitted source-provided correction FT reference. Staff can inspect the scoped actor, reason, correlation and evidence metadata, without access to raw records or posting actions. Foreign details, replacement evidence on an immutable capture, a duplicate public row, mixed identity, bad opening/closing carry, invalid reason and a regressed read were checked independently. A genuinely missing page remains distinguishable from an authorized complete empty account.

The database serializes immutable sequence under the account lock. Its transaction-start default timestamp can overlap adjacent sequence ranges. Staff admission tests use the supplied time range for page membership and account sequence for order. Exact comparisons and type/shape checks occur at display admission; complete financial equation verification belongs to the source and offline fixture verification.

The first target-size repair fixed the evidence anchor and exposed an 808px table in an 800px viewport with doubled copy. The independent bounds trace identified the final Inspect column. The final responsive presentation preserves every column at tablet width and permits native evidence and posting controls to remain fully operable.

## Independent verification

Precisely `4a363a601d1a628e8e5c6888081bc9db02a5ab7a` passed 168 repository unit cases and four isolated reviewer cases, TypeScript, app boundaries, four production builds, artifact budgets, 11 independently rerun Playwright/Chromium 156 cases and all 41 configured local workflow commands. The independent task packet covered 59 original documents, 7,830 source units and 35 U0.03 acceptance identifiers, with zero unallocated units.

The reviewer found a 22px evidence link in the expanded posting detail at 390/800/1280 pixels. The corrected opened evidence control passed the unchanged 44-pixel size check at each width, with keyboard navigation, responsive layout and targeted axe WCAG 2A/AA checks. The cash-free staff projection withheld the evidence link when the response or grant no longer supported it.

All twelve output files from the three other applications matched PR #41 exactly. The build manifests cover HTML, JS, CSS and the internal Vite manifest for each app.

| Receipt | SHA-256 |
| --- | --- |
| Source context | `8fdb3408cbdd1ac5e2a86f9370d8f170e869d4d5c83f21923d2f6d8a1885abe6` |
| Unit and build transcript | `ed4ce59a7dc780beaf24b4459925fe9ee19fb1b918e4842f0c7410f6c9ae6692` |
| Focused browser transcript | `a35653152210b3ac5519bfba6c86f9db86ee78179db7e67b15ed4235f39beabb` |
| Sixteen-file build manifest | `3a483763dcb574fe5214248fa5794f850860da5b53d5012aac88997ff163a698` |
| Exact workflow report | `b3d5bf96ee44b1a228456e2731563c559d4a13d18eedac939e1951d8eaa239c8` |

**Disposition: PASS_SCOPED** for the local synthetic read model. Live source authorization, persistence, full reconciliation, exports and stage/release acceptance remain outside this technical review.
