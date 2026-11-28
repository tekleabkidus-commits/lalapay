# Security, operations and release readiness

## Continuous controls

Security, tenant isolation, audit, migration discipline, evidence retention and observability are built inside the creating stage. They are not deferred until E16. Every new endpoint/query/job/scheduler/CLI path binds tenant or explicitly audited SaaS authority; every dangerous action revalidates current permissions/MFA/approval/evidence at execution. Secret/PII access is scoped, logged safely and reviewed under the owner security documents.

Source infrastructure topology is Laravel Cloud with web/worker roles, PostgreSQL, Redis and private object storage. Implementers must verify current service support and the full VERIFY register, pin versions/configuration and use only source-defined reviewed fallbacks. This document makes no new claim about current platform capabilities.

## Environment separation

Local and CI use synthetic data and FakeProvider. Staging uses production-shaped synthetic data and certified/suitable provider sandboxes. Production uses its own databases, Redis, buckets, secrets, bot/configuration and callbacks. Application tenanting does not replace environment separation. Ordinary staging cannot be a destination for restored production data; production-controlled DR rehearsal follows infrastructure/09.

Separate financial recovery queue capacity from noncritical notification/export work. Committed outbox and permanent operation/effect identity survive queue loss and redelivery. Redis/presence failure blocks unsafe new routing while preserving authoritative in-flight money behavior. Telegram/realtime outage cannot change financial state.

## Operational readiness by feature

Each feature supplies its metrics/alerts, mismatch detector, failure/runbook, operator role and safe recovery evidence. Watch unprocessed provider ambiguity, frozen work, outstanding debt, outbox/recovery backlog, capture contention/cancellation and stale commercial sources. Missing monitors and stale detectors are explicit failures; they do not display green from an old result.

Reconciliation classifies M1–M5 and investigates through read-only financial roles. It does not repair money. Integrity incidents contain scope and use governed owner workflows; uncertain outcome requires positive database/provider evidence. Do not retry unknown external operations with new identities or use broad SQL edits to clear operational queues.

## Preserved evidence and recovery

Back up and restore the complete source inventory: database financial/state/journal/approval/case history, private proof objects and hashes, relevant key/configuration material, immutable captures/revisions/notices and historical source bases. Missing published bytes are not a complete statement. Restore forward using provider truth and permanent identities, reconcile checkpoint/revision history before publication, and measure actual RPO/RTO.

## Release gates

Use every item in source implementation/06 before implementation/07. Financial integrity, state/permission/tenant correctness, independent security review, tested migrations/rollback, measured load/capture/restore, provider certification, role/limit/configuration readiness, source/decision hygiene and operational staffing must have evidence for the candidate. Source-specific BLOCKER labels remain blockers.

Track enablement separately for ordinary payments, each real provider capability, write-off, later recovery, transfers, statement tiers and commercial metrics. A safely disabled feature is not a reason to claim the full original scope completed; record implementation state and activation dependency distinctly. Conversely an unresolved commercial source need not block a verified operational dashboard.

Prepare cutover and external communications as reviewable drafts. Actual publication, third-party contact, production deployment and live-money actions require the user's/organization's applicable authorization and the source-defined release gates. The planning package does not grant those approvals. Hypercare and ongoing support transfer require the source clean-day/ownership evidence rather than document delivery or elapsed time alone.
