# S2A-REQ-012 — stored notice copy repair

S2A → S2B, 2026-09-09T04:35:01.162063+00:00. Immutable manifest SHA256 `371c32f59d774fa4b5ba1913c83a96aeea9904d2919b08ff62da0dd64f9736cc`; 517 files, 91 frontend inputs, 2 deltas and 16 artifacts. Exact before/after sources, raw streams/results/traces, final B011 report identities and all ten normal record appends are captured.

Retest S2B-UI-011-F01. App stores null or an existing notice key and translates it with current copy during render; no current notice needs parameters. Only App.tsx and a new three-case browser regression file changed. Verify both original B notice reproductions, removal/default fallback, no replay or invented initial notice, latest notice and preserved draft/revision/intent/dialog state. No helper, catalog, dependency, shared component, collection, backend, root CI or source change.

Before20260909T042329Z has74browser passes/3expected notice failures on unchanged011app; after20260909T042727Z has77browser passes/26unit passes and all six checks passing with unchanged input hashes. Both complete input sets and raw histories remain. No new audit/independence/AT/device/IME/authenticated qualification. F01 OPEN pending B012; U0 NOT_GRANTED.

B011 report86e862931b4db4bfb88d253036f4517ad241d99ca41e507344883ceacac276a8 and manifestd8895d10aad8a2a954edc0883b7d9e02fa24a92fdc1d71e70e5085abc0e714b5 are verified across1,016files. Prior closures and all source qualifications/gaps/queues remain, with SEM004 paired with its attribution erratum. Helper draft013 is separate and not included; its old App adapter was preserved and regenerated from the repair. PLAN.md discloses the nonterminating directory-check setup error and subsequent scope verification. Continue source-ready work; no stage acceptance.
