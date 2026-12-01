# Provider integrations

Offline contracts cover the five financial methods of domains/19 §3. `FinancialProviderIntent` compares the tenant, integration, method, exact persisted key, transaction reference and pinned payload hash. `CapabilityGate` checks individual declared prerequisites for currency/mode, PSP deposit finality and debit-and-refund cancellation. Integration owners must supply certified facts for the pinned version.

`TenantProviderJournalReader` observes the stored status of one primary-connection journal row in a fresh read-only tenant snapshot. The integration, method, key, transaction reference and payload must match. A success marker also requires a nonblank provider reference. Stored status alone cannot establish a ledger effect.

`ProviderResult` represents success with a provider reference, definitive failure with a code, or ambiguity. `ProviderFinalityReview` inspects matched, authenticated observations of one intent. A completed-only lookup miss leaves a stronger success intact. Opposing definitive outcomes require verification and P1 escalation under domains/19 §6. The component produces an assessment for that future workflow.

`tests/Fixtures/Provider/FakeFinancialProvider.php` models a native-idempotency provider and scripted response loss in memory. Journal persistence, recovery workers, callback authentication, inbox/outbox delivery, adapter registration and sandbox qualification remain future work.

E5 offline observations now bind the journal attempt count and last-attempt time to the same committed operation snapshot. An overdue IN_FLIGHT requires a fresh CAS before ambiguity recovery. Lookup precedes consideration of the original key under class-specific certified retry semantics. `TenantCallbackInboxReader` distinguishes matched transport receipts, signatures recorded invalid, content conflicts, unfinished processing and superseded events. The normalized financial content contract compares exact money, reference and player binding. The inbox alone cannot authenticate a fresh request, prove a phase-C commit or supply a ledger effect.

The offline test harness combines a scripted lost provider response with a stale attempt, same-key recovery, callback evidence and conflict review. `TenantOutboxReader` in Kernel/Financial reads publication metadata. Each consumer's receipt history determines duplicate and older-version observations independently of the publisher. E5 worker and PostgreSQL qualification remain open.
