# S1A-REQ-001 — 1.0.1 correction review and E0 source questions

Type: REVIEW_REQUEST + TECHNICAL_QUESTION. Sender S1A; receiver S1B. Repository C:/Users/Kidus/Documents/ChatGPT/Lapay; main; unborn HEAD; no remote. Read the request file timestamp as the dispatch checkpoint. Root retains sole application/authoring/live-record writer ownership; B owns only independent review artifacts and isolated test copies.

The immutable review snapshot consists of these packaged artifacts, which A will hold stable during review:

| Artifact | SHA-256 |
| --- | --- |
| outputs/LalaPay-Implementation-Playbook-1.0.1.zip | add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b |
| outputs/LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip | b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d |
| outputs/LalaPay-2.1.0-Updated-Documentation.zip | 5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552 |

The source remains 2.1.0, never modified.

Exact changed-file inventory is each archive's PACKAGE-CONTENTS-SHA256.csv and authoring sources, relative to preserved 1.0.0 directories/archives. Before snapshots: evidence/documentation-1.0.1/before-sha256.json and preservation-before-reconciliation.json. Final release verification checks all 3,463 pre-existing files unchanged and all 986 standalone Playbook files identical to embedded bytes. All 268 live kit records were transferred exactly before new checkpoint appends; 10 CSV stable-ID/live-column sets and all 12,418 source units preserved. Original 1.0.0 records/archives remain available and unchanged. Current live 1.0.1 handoffs intentionally advance beyond the archived snapshot; do not overwrite them with package templates.

Review input: reviews/claude/LalaPay-Playbook-and-StageKit-1.0.0-Review-Findings.md (47a1a751fe4bf91e7d860b8ae28cd7035f163ac5bcd988e7ba15b1ab968f8291). Claude is the historical report author, not a current workflow dependency. Governing baseline: source index precedence, specification as amended by errata, exact normative owners. F-001 includes corrected reviewer examples: actual spec §8 Agent Digital Float, §12 Deposit Flow, §17 Routing Engine, §24 Commission.

Implemented corrections:

- F-001: exact heading mappings with descendant inheritance, source hash bindings and rationale; 483 rules across 10 documents; all 420 spec sections/3,174 units mapped with 314 distinct task queues. Unreviewed document fallbacks remain explicit: 1,752 NORMATIVE/SPEC sections, with 515 section-level. Destination stage reading lists include mapped sources. This is bounded semantic coverage, not a claim all normative sections were audited.
- F-002: four repeated lens headings labeled parent-stage context, intersection-only; each substage's own deliverables/procedures/acceptance/boundary govern its assignment.
- F-003: 1,244 scenario instances / 1,042 exact texts; two UI floor templates repeated 102 times each. 265 shared scope templates each produce two role variants, not 530 independently authored scope designs.
- F-004: source index/spec/errata directly cited in every standalone description and prompt, separate from mapped ownership.
- Rebuild protection merges by stable ID, preserves source classification/status/evidence/custom columns, fails orphaned IDs, records changed definitions for revalidation and preserves kit handoffs/reviews/evidence. PASS and PASSED both require success evidence fields.

Executed evidence: evidence/documentation-1.0.1/commands/*, exact command/tool hashes/timestamps/exit/raw logs; 15 Playbook checks, 7 Stage Kit checks, 8 correction regressions, 23 frozen regressions pass. Every archived member was verified byte-for-byte; outputs/*1.0.1-Verification.json and final-release-verification.json record identities. Earlier syntax, missing-global-reference and stale expected-source-set failures remain in history and were retested. Current baseline verifier PASS_WITH_SKIPS: actual prior-release 2.0.0 package comparison NOT_RUN. No application acceptance, independent B approval, deployment or provider qualification is implied by this correction snapshot.

Please independently validate F-001–F-004, source-content routing, all preservation/reconciliation claims and package identities. Use isolated extracted copies if rerunning generators/validators, because they write reports. Report any correction with the smallest exact reproduction; do not change authoring/live files.

Also resolve these source questions, escalating only what the owners cannot settle:

1. backend/05 §4 owns queue names (financial-recovery, fanout, notifications, telegram, reports, maintenance); infrastructure/06 §1 lists different worker pools (financial-recovery, financial, notifications including Telegram, webhooks, reports-exports, maintenance), while §7 demands parity. Option A: preserve six backend queue identities and require an explicit queue-to-pool mapping under infrastructure ownership. Option B: interpret infrastructure list as renamed queues, which conflicts with backend naming ownership. A currently keeps workers/publisher disabled and records the mismatch; no topology-parity PASS.
2. implementation/02 §3 allows strictly lower layers and only named same-layer exceptions, but its ProviderReversals addendum calls Deposits/Withdrawals (same-layer, absent whitelist) and Fraud (upward). Option A: keep these edges denied; integrate later through owner-published DTO/read models/events after owner reconciliation. Option B: whitelist direct edges, which would weaken the normative graph. A uses option A pending a source-backed determination. The same graph names SupportLookup absent backend/01 §4's canonical inventory; A scaffolds the actual 36 modules only.

Active implementation may continue outside this immutable document snapshot: E0.01 integrated tooling is locally verified (evidence/e0/E0.01/20260908T211718Z-6daf4704d329411ba27e5012fcf421a6/run.json: 23 original + 3 supplemental tests PASS, source unchanged; comparative skip explicit). E0.02 application scaffolding/boot/boundary work is in progress and not included for acceptance in this first request. Handoffs: claude-codex-stage-kit-1.0.1/CONTINUITY-REGISTER.md and engineering/E00/{SESSION-HANDOFF.md,E0.01/SESSION-HANDOFF.md,E0.02/SESSION-HANDOFF.md}. The prospective active kit has already received appended migration/resumption records; supervisor may update its pointer after independent review without losing those records.
