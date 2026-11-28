# Corrected Playbook and Stage Kit 1.0.1

The corrected planning documents are independently reviewed and adopted under SUP-007. Original source release2.1.0, original1.0.0 artifacts and their historical records remain unchanged. Planning corrections do not amend product requirements or accept the application.

| Artifact | SHA256 |
|---|---|
| LalaPay-Implementation-Playbook-1.0.1.zip | add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b |
| LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip | b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d |
| Original LalaPay-2.1.0-Updated-Documentation.zip | 5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552 |

Each ZIP has a matching `.sha256` and verification JSON companion. Playbook has986 members; Stage Kit has2,412. The embedded Playbook matches the standalone version. The later timestamped Live-Handoffs-and-Validation ZIPs are additive captures of progress after those fixed releases. Their own JSON receipts identify the capture, exact members, preserved live histories and SHA256; use the latest applicable capture after inspecting its actual cutoff.

## Findings and source-content corrections

F-001 now has explicit content-reviewed section mappings for the complete specification and selected normative owners, source hashes/rationales, section-to-unit propagation and fallback diagnostics. Unmapped sections remain visibly unreviewed document-level fallbacks;1,752 NORMATIVE/SPEC sections still require scoped semantic review. Source-unit IDs and text are retained. A mapping queue is not proof that a requirement is implemented or tested.

Claude's example section numbers were checked against the actual specification: §8 is Agent Digital Float, §12 Deposit Flow, §17 Routing Engine and §24 Commission. The suggested §24 float/ledger allocation was not adopted. The section map records actual headings and contents.

F-002 labels inherited guidance as parent-stage context that applies only where it intersects the assigned substage. That substage's own scope, deliverables, procedures and acceptance IDs govern its work.

F-003 distinguishes1,244 scenario instances from1,042 distinct texts. Two UI acceptance templates account for204 instances across102 substages; each stable acceptance ID still needs its own applicable screen evidence. The530 Claude/Codex prompt files are paired role variants of265 shared scope templates.

F-004 puts the source index, V4.4 specification and errata into all265 descriptions and265 Playbook prompts, with the Stage Kit's global reading requirements retained.

## Preservation and execution

Ten live planning CSVs are reconciled by stable IDs, retaining progress, evidence, assignments, classifications and custom columns. The Kit's265 handoffs and three shared live registers are preserved; prior findings, failed/unrun checks and evidence stay chronological. Regeneration now preserves live state instead of replacing it with initial templates. Retained historical status is a claim at its recorded checkpoint, not a current acceptance certificate.

Extract releases and live companions into separate review directories. Never overwrite newer live handoffs with packaged templates or an older capture. Compare hashes and reconcile by stable ID, appending status/evidence transitions. The current workspace execution and review records remain authoritative for work after a package cutoff.

E0 resumed with independently reviewed baseline/architecture/secrets and migration-linter repairs. Current local application execution passed311 tests with2,744 assertions; the migration linter has30 scoped tests. The new E0.06 local runner has12 orchestration tests and records the real empty-migration failure plus five blocked lanes, so its overall result remains FAIL. Its independent review and the separate source candidate's review are tracked in REQ016 and REQ015. Actual PostgreSQL, credentials/stores, security-scan integration, hosting and deployment acceptance remain incomplete.

The separately named3.0.0/security09 2.0.0 fixture proposal is NOT ADOPTED and never substitutes for2.1.0. Qualified source/runtime approvals and actual material-bearing tests remain pending. Consult the latest dated E0 execution append and independent review for subsequent repairs or closure; this guide records the A15 delivery checkpoint.


## Later E0 checkpoint A22 — 2026-09-09 UTC

Independent reviews now close the local runner cache repair (r18), candidate protocol audit/clock repairs (r20) and accept object-format/AAD/allocator preparation (r21). The source r3 proposal and disabled precheck have scoped r15/r17 review. The new metadata journal is pending r22 review. These are separate bounded scopes; actual PostgreSQL, cryptographic/root, durable Linux audit, native profiles, hosting and qualified authority remain incomplete. All historical A15 states above remain the original guide checkpoint. Latest live/execution entries and the timestamped companion receipt identify later progress without replacing earlier releases.
