# Identity

The offline session and step-up readers compare observations from a server-side session store and the append-only MFA event history. The expected realm, tenant, user and session reference come from the calling surface. A SaaS binding has no tenant. Session references are stored references, never cookies.

Supply the current session row for each decision. Use the decision clock and the configured freshness window for the action. Session expiry and the step-up cutoff are exclusive. Login, lifecycle checks, revocation delivery, MFA verification, recovery and authenticated routes remain integration work.

Sources: `backend/08 §§2–5`, `database/07 §§3,6`, `security/03 §5`.

`CurrentTenantStaff::activeMfaEnrollment` reads the enrollment flag only for an ACTIVE tenant user, by bound tenant and user ID. It supplies the Identity portion of an offline permission observation on the caller's snapshot. Enrollment alone does not attest a fresh challenge.
