# Independent joined review of Agent Portal and tenant Backoffice float

Combined software `6b987a376faa3241481ff4b5664fafc453dc308c` contains standalone independent records `4c3ec60` and `3b31910`. The complete frontend tree `5dbd4bba9c7447145bde903cfe96346784a46399` equals a separate Git merge-tree of those two reviewed branches. Agent Portal and Backoffice app trees match their respective reviewed sources and the Player and SaaS app trees match PR #40. The canonical documentation tree is unchanged. The separately reviewed application tree is `1e2d0697ad51a569ee8ea3f6cbf272dacd5c17b1`.

Independent combined verification passed 162 repository units, TypeScript, import-boundary checks, all four builds and the artifact budget. All sixteen production files, including each Vite manifest, matched the expected union of the two standalone builds and the unchanged sibling builds. A clean local replay passed 41 configured workflow commands.

Seven Chromium tests on isolated production servers exercised Agent and Backoffice navigation, separately authenticated presentations, matched revision 7, revision 8 and revision-zero balances, actual row visibility, independent grant loss, fresh/stale reads, viewport sizes and native keyboard interaction. The first joined probe used exact DOM text for a responsive cell that also contains an aria-hidden mobile label. The corrected probe used the accessible cell role/name and all seven passed. No product change was required.

Through the existing local chooser on port 4350 at 390 pixels, the reviewer compared twelve served HTML, CSS and JavaScript responses across all four apps to independently built files. The Agent/Backoffice links preserved their respective original origins. Both screens displayed the same four supplied values and capture times under their own authorized view. Only staff displayed the three public deposit references. Changing to the later source removed the second reservation and the two denied states cleared their own data. Agent stale and staff missing-evidence controls remained distinct. The retained SaaS portfolio still displayed 70.25 USD, and Player checkout opened through its normal chooser. The walk observed no network writes.

| Receipt | SHA-256 |
| --- | --- |
| Sixteen-file combined manifest | `e5f747ae72849ea57e4b8d309195b40e6196d6d39be68b2b0268cf2885b54f46` |
| Unit/build transcript | `1b03f724b879d842b79f2e7f8817b720248d4c0547e186e2dfbe200360bdabb6` |
| Joined Chromium transcript | `cc26a2c2ad4a956866d3a469960377d9491a01baf2b6628087e5fec9256daa26` |
| Clean workflow receipt | `407465ac470ba5f611ad23714575505e3a482c631093efd1058232eb12b3c1e5` |
| Served chooser review | `6c5ded16ebf42ca974b94236d1a14451139424e5097cff085351abc8ed0b4d10` |

**Disposition: PASS_SCOPED** for the joined synthetic read-only float presentation and local demo. Source owners retain responsibility for production authorization, ledger postings and reconciliation. No stage or release acceptance is asserted.
