# Independent U0.03 tenant Backoffice float review

Local technical disposition for the synthetic staff inspection. The checkpoint is 9c856f6. The reviewed software is 71705e4, including the staff implementation e2cfbfa, target-size tests 88e6d99, shared account projection 760f6d4 and bundle isolation correction 7c71b41.

## Contract and observed behavior

The reviewer traced the master specification §§11A and 38.5, domains/05 §3, domains/07 §4, security/13, database/03, api/01 and frontend/08 CHG-0005. Tenant staff need agents.view_balance, a current bound staff session and the matching selected tenant, agent, account, currency/scale, observation time and revision. Ledger, deposit and support rights alone gave no access. Staff authorization is independent of the Agent Portal session. Account and row projections omit arbitrary private input fields.

The reviewer reconciled all three captured account equations and both components’ complete supplied lists offline using exact minor-unit integers. Revision 7 at 09:00 UTC on September 18 displays 12,500.75 ETB balance, 1,800.25 reserved, 700.50 held and 10,000.00 available. Staff can inspect two active routed reservations of 1,300.25 and 500.00 and one 700.50 hold. Revision 8 at 09:12 has 1,300.25 reserved, 700.50 held and 10,500.00 available. The later snapshot omits the second reservation. Its absence proves no financial event. The separate revision-zero account has four supplied zeroes and complete empty component lists.

Independent probes covered ACTIVE routed exposures, routed and manual holds, wrong kinds, released rows, zero or malformed row amounts, duplicates, other sessions, old captures and a simultaneous active exposure/hold on the same routed deposit. Incomplete detail stays unavailable while independently verified summary figures and the other valid component remain visible. Revocation clears open rows. Only supplied public reference, deposit type and amount enter the inspector. No transfer, release, posting, export, or ledger/transaction drilldown is present. The browser performs no monetary addition. The reporting source remains responsible for complete reconciliations of future data.

A pre-correction build exposed an unused synthetic account identity inside two unrelated app bundles. The common fixture isolation correction restored all twelve files belonging to the three other applications byte-for-byte against the checkpoint.

Of 51 retained application and statement browser cases, 50 completed on the first pass. The 800px SaaS expanded-copy check lost its browser context during a Vite development reload; its original assertions passed when repeated on the settled checkout.

## Independent verification

On `71705e423497ef74864e1e21dcb0ee6dc8ef9bb8`, frontend verification passed 158 repository unit cases and 5 isolated reviewer cases, TypeScript, import boundaries, four production builds and the artifact budget. A separate clean replay passed all 41 configured local workflow commands. The independent source packet covered 59 original documents and all 35 U0.03 acceptance identifiers (7,824 source units, zero unallocated). These counts establish local verification only.

8 focused Chromium 156 cases passed against the independently rebuilt tenant Backoffice and mounted application. Normal navigation at 320 and 1280 pixels, expanded copy and accessibility checks at 390/800/1280 pixels, 44-pixel controls, keyboard behavior and mounted authorization changes were exercised. The browser did not issue financial writes.

| Independent artifact | SHA-256 |
| --- | --- |
| Scoped original source packet | `59d7a966cab2c22eef6774a0f5cd21ffa270d2186d719d21a03d3b013ab920fb` |
| Unit and build transcript | `21091c06ccd44089869e015ea2e242ba71772918c9ce01e908bca3cf37e7a389` |
| Compiled browser transcript | `d0f00d7717746d6bc9f33ce4372e3fadd97d76cac4c2cafb8d402cfcf0ad844f` |
| Clean replay receipt | `42093eda8bb272697f7d3ced8a38b0962e8684719fec09e89df31f73690344d3` |
| Sixteen-file build manifest | `0b0f7efa55e035b6c3cd0332b4edad9b97e2f14c639e649d2d797deb86e7cc4f` |

**Disposition: PASS_SCOPED** for this synthetic, read-only presentation. Account authorization, external account reads and financial reconciliation remain source and backend responsibilities. Stage and release acceptance remain open.
