# Independent tenant Backoffice funding request review

Scope is the local read-only tenant finance queue from PR #42 at 41974ac. The independent context packet covers 62 original documents, 8,001 source units, and all 35 U0.03 acceptance identifiers with zero unallocated units.

Domains/29 §§3–7, 9 and 15, domains/05 §§6.4–6.5, database/02 §5.16, database/03 §4, backend/04 Flows 17 and 18, api/04, api/05, frontend/02 §6A, frontend/03 and security/13 distinguish the nonfinancial funding request from the finance operation. A TOPUP requests more prepaid float; a CASHOUT requests a return of prepaid float. Both requested amounts are positive. A committed top-up is an ADMIN_TOPUP credit; a committed cash-out is an ADMIN_DEDUCTION debit. Neither an open request nor first approval reserves, holds, posts float or establishes a bank payout. The existing separate book/available snapshot has its own source and observation time.

The approved pending-dual state has no entry. A completed request has exactly one transaction posting with the same tenant, agent/account, request identity, currency, amount, kind/direction and supplied execution instant, using the permanent operation reference FFR- plus the public FR reference. Other terminal states keep zero entries. A closed request cannot acquire a new amount or change its released status. An expired dual approval can return APPROVED to UNDER_REVIEW without changing its snapshotted SLA deadline. Staff queue order is by the stored review_sla_at. Request status does not authorize display of a proof object or its digest, and the rejection reason/reusability are separate supplied fields.

A current tenant staff session with funding_requests.view has its own nine-request history from two supplied agents. Seven public entries match the Agent Portal account’s observations. The receipt, staff/session, tenant, account, positive amount and snapshotted deadline are independently bound. The remaining two rows have no counterpart on the first agent’s own history. Changing status, kind and agent filters acts on authorized history. Missing review metadata, permitted no-file policy, pending scan, scanned evidence and the quarantined non-reusable rejection remain distinct. A private proof file, storage path, digest, bank reference or viewer is never needed by this read-only slice.

The reviewer independently matched the executed positive 10,000.00 ETB top-up against the earlier recorded Flow 17 entry, local-post-11, sequence 1, September 17 12:00. Only a second, separately authorized agents.view_ledger observation of the correct account can show that posting's book balance, staff actor and ledger correlation. Losing that grant immediately removes the additional detail. A second source receipt records the negative 350.00 ETB Flow 18 debit at September 18 12:30. Its receipt is later than the admitted ledger capture and supplies no historical staff line in that earlier ledger. Date or amount alone cannot join records, and neither a joined top-up nor an open cash-out updates the Digital float dashboard.

The snapshot review countdown also passed exact fractional boundaries. One minute plus a nanosecond displays two minutes remaining, while exactly one minute displays one. The read order and waiting period are sourced from stored capture/deadline instants.

## Independent verification

Software `c8962725b21c85e22ddb44e5f41c923476dde643` passed 179 repository unit cases and four independent reviewer cases, static boundaries, TypeScript, all four production builds and artifact budgets. A clean exact-revision checkout passed 41 configured commands. 12 Chromium cases independently exercised normal navigation, read and revoke scenarios, mounted source changes, keyboard interaction, actual 2× labels, targeted WCAG 2A/AA checks and touch target dimensions. All twelve files of the three other app builds matched PR #42 byte-for-byte, including JS, CSS, HTML and Vite manifest. The reviewer scanned emitted apps for common and staff-only identifiers with a positive control.

| Receipt | SHA-256 |
| --- | --- |
| Source packet | `fa74e4a7e6027600cbec4193917296f6d0cc975738d51258fedcb7ead086e855` |
| Units and build | `cd6029452c42f3b4c86256bfb5bd8147df21d3b7c9faa8f8a17e0103530e7a7b` |
| Browser transcript | `ee5120a12c46fa4f6b170a8778f5e686a817abdf800724ef2e42514f7267c98f` |
| Clean replay | `9e6b0e6296db467f4f49d64663755c1ceef42519395df4925927eb19587cd433` |
| Sixteen-file app manifest | `4276f431786de161c927716ede687cc900cbe54527cbac9c128c4033ef64c4ec` |
| Compiled audience markers | `87a26babdef168fe20ae8662e1270866748ce94ee511535293ba5fc24d428896` |

**Disposition: PASS_SCOPED** for the local synthetic funding-history read. Production authorization, financial execution, document handling and release acceptance remain outside this review.
