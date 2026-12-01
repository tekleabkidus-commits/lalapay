# Identity

The offline session and step-up readers compare observations from a server-side session store and the append-only MFA event history. The expected realm, tenant, user and session reference come from the calling surface. A SaaS binding has no tenant. Session references are stored references, never cookies.

Supply the current session row for each decision. Use the decision clock and the configured freshness window for the action. Session expiry and the step-up cutoff are exclusive. Login, lifecycle checks, revocation delivery, MFA verification, recovery and authenticated routes remain integration work.

Sources: `backend/08 §§2–5`, `database/07 §§3,6`, `security/03 §5`.

`CurrentTenantStaff::activeMfaEnrollment` reads the enrollment flag only for an ACTIVE tenant user, by bound tenant and user ID. It supplies the Identity portion of an offline permission observation on the caller's snapshot. Enrollment alone does not attest a fresh challenge.

`TenantSessionRevocationReader::inspect` uses the staff identity in the current tenant binding to read one visibility row from `user_sessions`. The lookup matches the TENANT realm, staff primary key and exact stored session reference. The caller supplies an opaque, already-hashed reference from the server. The hashing profile and the production session-store reader still await integration.

`Recorded` means the matching row has a revocation marker. `NoRecordedRevocation` means the row has no marker. An expired, rotated or independently revoked server session can still have such a row. `Missing` covers any record outside the scoped query, including a row removed under retention. `ForeignBinding` identifies an incompatible supplied realm or execution binding. Ambiguous rows and failed database reads return `Unavailable`. Every protected use still requires the authoritative live server session and the applicable authorization checks. [Projection tests](../../../tests/Feature/TenantSessionRevocationReaderTest.php)

`StepUpReplayIntent` compares the accepted and retried operation, opaque idempotency key, owner-supplied canonical request hash and session binding. The surface supplies a newly validated retry and fresh server-side session evidence. The comparison reuses `StepUpObservation` for action, freshness and revocation checks. The caller owns payload canonicalization, authenticated intent storage, cancellation, permission checks and permanent operation deduplication. [Replay tests](../../../tests/Unit/StepUpReplayIntentTest.php)

For an offline keyed retry, TenantStepUpRetryReader compares the server-store session with the current tenant staff, revocation projection and append-only MFA event in one read-only primary snapshot. It requires the same successful action, session reference and fresh event before comparing the original and retry intent. The caller supplies the server-store observation and the configured freshness window. An unavailable database snapshot cannot supply evidence. No authentication middleware registers this reader.
