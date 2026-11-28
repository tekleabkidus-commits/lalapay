# LalaPay — Claude and Codex stage-session kit 1.0.1

**Prepared 2026-09-08 · source baseline 2.1.0 · companion to implementation playbook 1.0.1.**

This kit gives every engineering/UI stage and substage a dedicated Claude review-and-fix prompt, a Codex implementation-and-fix prompt, an explicit context checklist and a detailed live Markdown handoff. The **38 stages and 227 substages** have **265 prompts per agent and 265 live handoffs**. The UI content is derived exclusively from source requirements; the rejected demo was excluded.

## How to start a new Claude chat

1. Select the stage below and copy its **Claude** prompt into the new chat. If working on only one substage, use that substage's dedicated prompt from the stage directory.
2. Provide its current **SESSION-HANDOFF.md**, [project continuity](CONTINUITY-REGISTER.md), [findings](FINDINGS-REGISTER.md), [suggestions/decisions](SUGGESTIONS-AND-DECISIONS.md) and files listed in its CONTEXT-CHECKLIST.md. A local link does not upload a file; chat-only sessions need actual attachments or pasted source content.
3. Provide actual code/revision and test/browser evidence for the chosen scope. When a new stage begins, include the relevant predecessor handoffs. Claude must verify prior claims before relying on them.
4. Claude reviews and may apply scoped, reversible, source-consistent fixes when editing tools and repository access are available. Without them, it produces clearly labeled patches and updated Markdown for you to save; it must not claim the code changed or tests ran.
5. Save the updated handoffs and evidence at the end. Use the matching **Codex** prompt and the same current records to implement ready work, investigate suggestions, repair verified findings and rerun relevant checks. Keep one writer per checkout or isolate changes.

For a first session, start with [E0 Claude review](engineering/E00/CLAUDE-REVIEW-PROMPT.md) or [E0 Codex implementation](engineering/E00/CODEX-IMPLEMENTATION-PROMPT.md); [U0 UI foundations](ui/U00/CLAUDE-REVIEW-PROMPT.md) can begin requirements/design review alongside verified dependency readiness.

## What the handoffs currently say

The planning documents and source package exist. **Application implementation has not been audited by this kit.** New scopes start UNKNOWN / NOT_REVIEWED / NOT_RUN / NOT_ASSESSED, with separate fields for verified built, partial, confirmed missing and unverified work. Missing evidence is not mislabeled as missing code. A completed document is not a completed application feature.

## Stage directory

| Stage | Scope | Substages | Claude prompt | Codex prompt | Progress |
| --- | --- | --- | --- | --- | --- |
| E0 | Foundation, documentation baseline and delivery pipeline | 6 | [Claude](engineering/E00/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E00/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E00/SESSION-HANDOFF.md) |
| E1 | Tenancy, historical settings and feature-gate infrastructure | 6 | [Claude](engineering/E01/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E01/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E01/SESSION-HANDOFF.md) |
| E2 | Identity, permissions, approvals and secure evidence | 7 | [Claude](engineering/E02/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E02/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E02/SESSION-HANDOFF.md) |
| E3 | Exact Money, immutable float ledger and financial safety primitives | 9 | [Claude](engineering/E03/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E03/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E03/SESSION-HANDOFF.md) |
| E4 | Agents, hierarchy and versioned payment accounts | 6 | [Claude](engineering/E04/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E04/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E04/SESSION-HANDOFF.md) |
| E5 | Provider abstraction, FakeProvider, idempotency and durable messaging | 7 | [Claude](engineering/E05/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E05/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E05/SESSION-HANDOFF.md) |
| E6 | Routed deposits, customization, recovery and staff resolution | 8 | [Claude](engineering/E06/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E06/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E06/SESSION-HANDOFF.md) |
| E7 | Withdrawals, reason engine, payout protection and exceptions | 10 | [Claude](engineering/E07/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E07/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E07/SESSION-HANDOFF.md) |
| E8 | Manual deposits, funding requests and direct-child float transfers | 9 | [Claude](engineering/E08/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E08/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E08/SESSION-HANDOFF.md) |
| E9 | Secure checkout sessions, iframe APIs and player journeys | 6 | [Claude](engineering/E09/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E09/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E09/SESSION-HANDOFF.md) |
| E10 | Live routing, presence and operational eligibility | 6 | [Claude](engineering/E10/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E10/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E10/SESSION-HANDOFF.md) |
| E11 | Realtime synchronization, notifications and tenant Telegram | 7 | [Claude](engineering/E11/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E11/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E11/SESSION-HANDOFF.md) |
| E12 | Ranking, confidence, overrides and routing weight | 6 | [Claude](engineering/E12/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E12/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E12/SESSION-HANDOFF.md) |
| E13 | Fraud, risk and governed debt resolution | 5 | [Claude](engineering/E13/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E13/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E13/SESSION-HANDOFF.md) |
| E14 | Reports, statements, closing and support | 7 | [Claude](engineering/E14/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E14/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E14/SESSION-HANDOFF.md) |
| E15 | Reconciliation, health and operational control | 5 | [Claude](engineering/E15/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E15/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E15/SESSION-HANDOFF.md) |
| E16 | Security, concurrency, resilience and capacity qualification | 6 | [Claude](engineering/E16/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E16/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E16/SESSION-HANDOFF.md) |
| E17 | Evidence-based provider integration and certification | 4 | [Claude](engineering/E17/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E17/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E17/SESSION-HANDOFF.md) |
| E18 | Production readiness, cutover and operating handover | 5 | [Claude](engineering/E18/CLAUDE-REVIEW-PROMPT.md) | [Codex](engineering/E18/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](engineering/E18/SESSION-HANDOFF.md) |
| U0 | UI foundations and four application architecture | 4 | [Claude](ui/U00/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U00/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U00/SESSION-HANDOFF.md) |
| U1 | Tenant context, branding and settings | 5 | [Claude](ui/U01/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U01/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U01/SESSION-HANDOFF.md) |
| U2 | Authentication, authorization and approvals | 5 | [Claude](ui/U02/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U02/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U02/SESSION-HANDOFF.md) |
| U3 | Float, ledger and obligations | 5 | [Claude](ui/U03/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U03/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U03/SESSION-HANDOFF.md) |
| U4 | Agents, hierarchy and payment accounts | 5 | [Claude](ui/U04/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U04/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U04/SESSION-HANDOFF.md) |
| U5 | Provider configuration and integration diagnostics | 4 | [Claude](ui/U05/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U05/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U05/SESSION-HANDOFF.md) |
| U6 | Deposits and customization | 5 | [Claude](ui/U06/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U06/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U06/SESSION-HANDOFF.md) |
| U7 | Withdrawals, reasons, frozen review and cancellation | 6 | [Claude](ui/U07/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U07/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U07/SESSION-HANDOFF.md) |
| U8 | Manual deposits, funding and parent transfers | 7 | [Claude](ui/U08/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U08/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U08/SESSION-HANDOFF.md) |
| U9 | Complete embedded checkout journeys | 7 | [Claude](ui/U09/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U09/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U09/SESSION-HANDOFF.md) |
| U10 | Routing, presence and operational availability | 3 | [Claude](ui/U10/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U10/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U10/SESSION-HANDOFF.md) |
| U11 | Realtime, Manual Refresh, notifications and Telegram | 5 | [Claude](ui/U11/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U11/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U11/SESSION-HANDOFF.md) |
| U12 | Ranking and performance UI | 4 | [Claude](ui/U12/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U12/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U12/SESSION-HANDOFF.md) |
| U13 | Fraud, provider reversal and debt-resolution workspaces | 6 | [Claude](ui/U13/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U13/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U13/SESSION-HANDOFF.md) |
| U14 | Reporting, statements, support and SaaS business performance | 13 | [Claude](ui/U14/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U14/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U14/SESSION-HANDOFF.md) |
| U15 | Health, reconciliation and emergency controls | 5 | [Claude](ui/U15/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U15/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U15/SESSION-HANDOFF.md) |
| U16 | UI hardening and full-surface acceptance | 5 | [Claude](ui/U16/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U16/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U16/SESSION-HANDOFF.md) |
| U17 | Provider certification and integration UX | 3 | [Claude](ui/U17/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U17/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U17/SESSION-HANDOFF.md) |
| U18 | Onboarding, training and production UI readiness | 5 | [Claude](ui/U18/CLAUDE-REVIEW-PROMPT.md) | [Codex](ui/U18/CODEX-IMPLEMENTATION-PROMPT.md) | [Live handoff](ui/U18/SESSION-HANDOFF.md) |

## Shared controls and included reference

- [Strict session contract](SESSION-CONTRACT.md)
- [Review, fixes, suggestions and handoff workflow](REVIEW-AND-FIX-WORKFLOW.md)
- [Live project continuity register](CONTINUITY-REGISTER.md)
- [Live findings register](FINDINGS-REGISTER.md)
- [Live suggestions and decisions](SUGGESTIONS-AND-DECISIONS.md)
- [Live-record vocabulary and maintenance](LIVE-RECORDS-GUIDE.md)
- [Included implementation playbook](playbook/README.md), including the original 160-document source baseline, all detailed work specifications and the 1,244 planned acceptance scenarios.
- [Structural validation report](VALIDATION-REPORT.md)
- [Authoring and verification tools](authoring/README.md)

## Important operating limits

The prompts define senior-level rigor and evidence requirements; a persona or model agreement cannot guarantee completeness. Neither model may invent business/provider contracts, bypass controls, fabricate approvals, silently change source requirements or erase failed/unrun checks. Source conflicts and missing contracts remain explicit decisions. Both may suggest improvements and repair confirmed defects; the actual source, tests and accountable decisions determine the outcome.

The playbook copy is a pinned reference. Keep real execution progress in this kit's live records and evidence in the actual application repository/tracker. Playbook 1.0.1 preserves execution columns by stable ID and records definition changes for reconciliation. Older 1.0.0 generators reset planning registers and must not be used over live records. The kit builder preserves existing live handoffs and registers, including when static prompts are regenerated.

## Template reuse and evidence granularity

The 265 Claude files and 265 Codex files are paired role variants of 265 shared scope templates. Their title, target name and mode paragraph differ; the source controls and scope content are shared. Counts measure files, not 530 independently authored implementations.

There are 1,244 scenario instances and 1,042 exact distinct texts. Two UI acceptance floors are repeated across 102 substages (204 instances). Every stable test ID still needs separate evidence for its own substage and screen contracts. Shared text or a passing sibling never proves that instance.
