# S1B-ESC-001 — precise engineering source decisions

Sent directly to supervisor task 01a07d2f-8f2e-7002-b753-61f935482c54; related S1A-REQ-001. Stage E0. No stage acceptance requested.

1. Queue names resolve to backend/05 §4; both source owners expressly agree on naming precedence. Infrastructure/06's unmatched `financial`/`webhooks` workload descriptions and two-financial-pool reserved headroom still need an explicit mapping. Alternatives: approve an evidenced derived mapping preserving canonical six classes and all isolation/headroom obligations, or retain activation gate pending a source correction. Recommendation: canonical names/config checks now, workers/publishers disabled until the mapping and actual evidence exist. See S1B-SRC-001-queue-owners.md for exact source sections and immutable snapshot.
2. ProviderReversals' addendum says it depends on Deposits/Withdrawals/Fraud while implementation/02 §3 forbids those direct edges. Alternatives: interpret those dependencies as event/capability relationships under the existing graph, or revise placement/explicit DAG through a source change. Recommend the first, preserving direct-deny E0 boundaries and backend/04 Flow21 atomicity; later integration design and evidence remain required. See module-sources/S1B-SRC-002.md and its 12-file hash snapshot.
3. SupportLookup is required by domains/22 but absent the backend canonical+explicit-added inventory. Keep 36 E0 scaffolds; retain the capability and decide placement before E14. Do not label the source inventory synchronized.

A received the source-backed portions directly. Independent E0 health, docs, environment, migration/secret/dependency checks can continue. No source bytes, application files, authoring files or live handoffs edited by B. No worker/provider/financial action requested.

Resolved direction: supervisor SUP-006, `supervision/SUP-006-E0-SOURCE-DECISIONS.md`, approves canonical disabled queue config/timeout validation, direct-deny imports with bounded event/capability direction, 36 explicit modules and owner transaction invariants. It does not approve workload allocation or completed integration. Retained gates: SUP-G001 workload/pool/activation evidence; SUP-G002 actual reversal integration; SUP-G003 Support Lookup placement before E14.

Next action: verify SUP-006 in the actual application/fixture snapshot and required stage/child execution documentation. Keep all three gates visibly unrun until their evidence exists. No remaining unresolved supervisor question on the E0 architectural direction; do not resend the answered escalation.
