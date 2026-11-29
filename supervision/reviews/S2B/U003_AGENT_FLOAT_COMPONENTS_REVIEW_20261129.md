# Independent review of Agent float component details

Reviewed software is `c6d8b710a04cc78f34cc02dc31f6a3708bf5d4e6` on PR #43 `84d816c`. The independent U0.03 source packet covers 59 original documents, 7,849 source units and all 35 acceptance identifiers with zero unallocated units. This review covers read-only synthetic observations reached through the Agent Portal’s Float component details link.

Domains/05 §3, database/03 §§3 and 5, frontend/02 §3 and api/04 §2 distinguish an active routing exposure on an assigned deposit from an active hold on a routed or manual deposit. Each component affects available float. A component observation supplies neither a posted ledger entry nor a disposition. Domains/02 §3 and backend/08 §4 distinguish an explicitly permitted suspended read from a superseded active session. The separate staff fixture requires a tenant-scoped agent balance read. The reviewer independently read both sources and exercised the two normal applications in separate browser contexts.

| Account observation | Active routing exposures | Active holds | Available float |
| --- | --- | --- | --- |
| Revision 7, 09:00 UTC | DP-FLOAT-ASSIGNED 1,300.25 and DP-FLOAT-SECOND 500.00 | DP-FLOAT-CREDIT 700.50 | 10,000.00 ETB |
| Revision 8, 09:12 UTC | DP-FLOAT-ASSIGNED 1,300.25 | DP-FLOAT-CREDIT 700.50 | 10,500.00 ETB |
| Separate revision 0, 09:05 UTC | Complete empty set | Complete empty set | 0.00 ETB |
| Agent-only manual example, revision 2, 09:15 UTC | Complete empty set | MD-01M2SWF8J0000000000000000A 225.00 | 675.00 ETB |

The reviewer’s offline integer checks summed each known group in all supplied Agent examples against the independently supplied category total and the account total. Independent staff and agent projections matched reference, source type, exact amount, revision and capture time for the first three rows. Separate fresh reads use different realm/session authority. The book balances are 12,500.75 ETB for revisions 7 and 8, zero for the distinct empty account, and 900.00 ETB for the separate manual account. All four book/available/hold/reservation identities reconciled in the offline check. No later disposition is supplied for DP-FLOAT-SECOND.

Frontend/08 §2 reserves financial arithmetic for the source owner. Browser admission checks scope, category, completeness, explicit active state, row uniqueness, exact scale and comparison bounds, including zero/empty and a single row’s equality with its total. A multirow total is an authoritative input. Offline reconciliation certifies these shipped examples only.

Negative probes covered invalid realm, tenant, agent, account, retired session, lifecycle, revision, category, observation clocks, foreign row, missing grant, absent source, wrong source kind, signed/zero amount, contradictory subtotal and duplicate or simultaneous exposure/hold reference. A confirmed complete empty result remains distinct from a missing category. A missing hold leaves valid routing rows visible. A stale v7 capture shows its 09:00 verification time and separate 09:10 observation; fresh permitted suspended access works. Own-only rows project just public reference, source kind and amount. The independently injected extra proof, bank, staff and ledger properties were absent from the projection. Cent-level comparisons above the JavaScript integer-precision limit preserved every digit.

The first implementation duplicated React sibling keys. Both initial source checks at 320 and 1280 reproduced duplicate regions on an ordinary switch. The repaired build retained exactly one disclosure section and one posted-ledger section across repeated current/replacement selections on separate desktop and mobile browsers. Three independent doubled-copy probes at 390, 800 and 1280 px verified keyboard activation, 44 px minimum targets, viewport containment and zero targeted WCAG 2A/AA and 2.1 AA axe findings. Both read paths produced only static requests. Other coverage included delayed reads, inadequate/removed permissions, component isolation and the original Agent/staff float views.

The corrected candidate passed 188 repository units plus three independent units, all four builds, workspace type/boundary/asset checks and all 13 focused Chromium checks. All twelve untouched Backoffice, SaaS and Checkout artifacts matched PR #43 byte for byte. The three shared synthetic deposit references were found only in the Agent and staff bundles. The two staff-only subject/session markers were found only in the staff bundle.

| Independent receipt | SHA-256 |
| --- | --- |
| Source packet | `01621bdf538be9230bc218c25f4c2e6ab956f8df65b2e35445e2fb91ab6bdc2a` |
| Unit/build transcript | `6cbee44c138178479e2a6951dd7dab0bd8b355d39a6ab6e9e16c4225e6314294` |
| Independent financial and admission probes | `f7818d2897e353d9884cfd9d2d09697b80f188d47e7ff2451e7e78a1289c17a4` |
| Browser transcript | `bea95abba9fd0d8054e56c033ca2e3d5d1480a079fcb027b9c7bc35a61a6cc33` |
| Sixteen-file build manifest | `73f3c455f0dc9c86397b43f36d45457cf984dde3ad28e64b7636283bbc80a1a4` |
| Exact clean replay, 41 commands | `927642129016a989a922a4ba0e0f7d7f77ad84729f9b17065efd8884aca7da7e` |

Disposition is PASS_SCOPED for local technical integration, following developer handoff `9af7ce040a73af34385af20819a60490aadc9f4c`. Stage acceptance, live backend behavior and financial execution remain outside this evidence.
