# Independent U0.03 Agent Portal float review

Local technical disposition for the synthetic Agent Portal overview. The checkpoint is 9c856f6. The reviewed software is 55a2b2f, including Agent implementation b082596, shared account projection 760f6d4 and production-bundle isolation repair 7c71b41.

## Contract and observed behavior

The reviewer independently traced the master specification §§11A, 12.3 and 38.5, domains/02 §3, domains/05 §3, api/04 §2, backend/08 §4 and frontend/08 CHG-0005. Agent reads use the authenticated agent’s own account. ACTIVE permits this read. A freshly authorized suspended session can view its account. A transition to SUSPENDED invalidates the former ACTIVE ticket. PENDING, BLOCKED, RISK_FROZEN, a revoked grant, another realm, an old session and an account or owner mismatch all withheld amounts in independent probes. The visible result contains only formatted values and observation metadata.

The reviewer reconciled all three static source fixtures offline with exact minor-unit integers. Revision 7 at 09:00 UTC on September 18 has a 12,500.75 ETB balance, 1,800.25 reserved for assigned deposits, 700.50 locked pending confirmation and 10,000.00 available now. At 09:12, revision 8 supplies the same balance and hold, 1,300.25 reserved and 10,500.00 available. The independent zero account is revision 0 at 09:05 with four supplied 0.00 values. The saved September 18 observation preserves its 09:00 source and 09:10 read times. Missing and unauthorized responses clear the figures. Static review and browser requests establish that this screen renders independently supplied numbers and has no posting, reservation or transfer action. No deposit references appeared.

A pre-correction production build included the fixture's synthetic account identity in Player checkout and SaaS JavaScript through an unused object spread. The reviewed shared correction eliminated that bundle side effect. All twelve compiled files belonging to the three other applications now match the prior checkpoint byte-for-byte, including JS, CSS, HTML and each Vite manifest.

Forty retained Agent/cross-app, foundation and expanded-copy scenarios passed across runs. Three whole-page axe cases initially reached their 30-second timeout during concurrent browser suites. Repeating their unchanged bodies one at a time at 390, 800 and 1280 pixels under the original 30-second limit passed all three in 31.8 seconds total, including startup.

## Independent verification

On `55a2b2f9aa7b671c0a2fe141458b47bcf23c3584`, frontend verification passed 157 repository unit cases and 4 isolated reviewer cases, TypeScript, import boundaries, four production builds and the artifact budget. A separate clean replay passed all 41 configured local workflow commands. The independent source packet covered 59 original documents and all 35 U0.03 acceptance identifiers (7,824 source units, zero unallocated). These counts establish local verification only.

9 focused Chromium 156 cases passed against the independently rebuilt Agent Portal and mounted application. Normal navigation at 320 and 1280 pixels, expanded copy and accessibility checks at 390/800/1280 pixels, 44-pixel controls, keyboard behavior and mounted authorization changes were exercised. The browser did not issue financial writes.

| Independent artifact | SHA-256 |
| --- | --- |
| Scoped original source packet | `59d7a966cab2c22eef6774a0f5cd21ffa270d2186d719d21a03d3b013ab920fb` |
| Unit and build transcript | `4bf20db971c67972caa42da9cba67f031e8d56cc0bb17ab48e7a92501953454d` |
| Compiled browser transcript | `d7e68c0c45e1c3d34798bec62b774fcc519c1f8993dd73e4f0a3a34d1553f610` |
| Clean replay receipt | `5f1c087fef4563b1de0b4bbbf8e60097ea83df82e0198bf79b091a599a1dcc04` |
| Sixteen-file build manifest | `04da29e67e1f9dd81be5f410e4a1025411c733652d244110d4f3b59c0007dfe7` |

**Disposition: PASS_SCOPED** for this synthetic, read-only presentation. Account authorization, external account reads and financial reconciliation remain source and backend responsibilities. Stage and release acceptance remain open.
