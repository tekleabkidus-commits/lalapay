# Independent Agent Portal funding request history review

Scope is the local read-only Agent Portal history from PR #42 at 41974ac. The independent source packet covers 62 original documents, 8,001 source units and all 35 U0.03 acceptance identifiers, with zero unallocated units.

Domains/29 §§3–7, 9 and 15, domains/05 §§6.4–6.5, database/02 §5.16, database/03 §4, backend/04 Flows 17 and 18, api/04, api/05, frontend/02 §6A, frontend/03 and security/13 distinguish the nonfinancial funding request from the finance operation. A TOPUP requests more prepaid float; a CASHOUT requests a return of prepaid float. Both requested amounts are positive. A committed top-up is an ADMIN_TOPUP credit; a committed cash-out is an ADMIN_DEDUCTION debit. Neither an open request nor first approval reserves, holds, posts float or establishes a bank payout. The existing separate book/available snapshot has its own source and observation time.

The approved pending-dual state has no entry. A completed request has exactly one transaction posting with the same tenant, agent/account, request identity, currency, amount, kind/direction and supplied execution instant, using the permanent operation reference FFR- plus the public FR reference. Other terminal states keep zero entries. A closed request cannot acquire a new amount or change its released status. An expired dual approval can return APPROVED to UNDER_REVIEW without changing its snapshotted SLA deadline. Staff queue order is by the stored review_sla_at. Request status does not authorize display of a proof object or its digest, and the rejection reason/reusability are separate supplied fields.

The reviewer independently matched executed TOPUP FR-01M2QJ2WP00000000000000001 to the unchanged account-float-demo entry local-post-11, sequence 1, at 2026-09-17T12:00:00Z. The request and ADMIN_TOPUP entry are each 10,000.00 ETB, with the posted amount shown as a credit. The receipt explicitly supplies FFR-FR-01M2QJ2WP00000000000000001 and the source pointer. The later CASHOUT has a separate September 18 12:30 receipt for ADMIN_DEDUCTION −350.00 ETB, sequence 8 at revision 9. The existing seven-entry public ledger capture as of 09:00 cannot contain it. An offline exact minor-unit check reconciled 12,500.75 book less 350.00 to the independently supplied 12,150.75 book. No request UI calculated or displayed any resulting available float or bank payment.

The earlier 08:05 cut had a submitted 800.00 request. The 10:00 cut records its transition to under review. A separate 600.00 cash-out remains approved pending a distinct second approval. Both rejected samples show the supplied reason and contrasting proof-reuse decisions. The stale observation retains separate verified and observed timestamps. A separately authorized suspended session may view own history. A lost or rotated session, another tenant/account, or a nonreadable lifecycle must clear it. Disabling new entry left seven existing requests. A complete empty account remained distinguishable from an unavailable feed. The public render and bundle omitted the other agent’s requests, finance actor/proof records and private ledger correlation.

## Independent verification

Software `852ce5b7c8ca21f631b8f0c22e8d4e09784046cb` passed 177 repository unit cases and four independent reviewer cases, static boundaries, TypeScript, all four production builds and artifact budgets. A clean exact-revision checkout passed 41 configured commands. 12 Chromium cases independently exercised normal navigation, read and revoke scenarios, mounted source changes, keyboard interaction, actual 2× labels, targeted WCAG 2A/AA checks and touch target dimensions. All twelve files of the three other app builds matched PR #42 byte-for-byte, including JS, CSS, HTML and Vite manifest. The reviewer scanned emitted apps for common and staff-only identifiers with a positive control.

| Receipt | SHA-256 |
| --- | --- |
| Source packet | `fa74e4a7e6027600cbec4193917296f6d0cc975738d51258fedcb7ead086e855` |
| Units and build | `321396a895d899c78a176451bb075caec19690aafa97878f3b423e682c1aff8f` |
| Browser transcript | `0659e8569d8aa38ae81debf28f65affcad36e69431aa5fa7013dac2aff7ee499` |
| Clean replay | `49808aa3a6068b483a76fd9df18f4161818b2a48baec6cb5d4d158700a6ca203` |
| Sixteen-file app manifest | `ebd26707f96ab7bd0f16759373836a78ab3ad60d8089ef5ffdbe956fb1bb709c` |
| Compiled audience markers | `c9a674b9c4a5810aed4d342a403548d92b336496fc97243cc4e2006d4f8c35bc` |

**Disposition: PASS_SCOPED** for the local synthetic funding-history read. Production authorization, financial execution, document handling and release acceptance remain outside this review.
