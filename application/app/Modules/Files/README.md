# Files

The offline evidence reader matches the tenant, referencing entity, file reference, immutable version and SHA-256 digest across the expected evidence, sealed object observation and scanner observation. Only an AVAILABLE object with a matching PASSED scan satisfies the scanned-availability check. PersistedProofReader opens the exact immutable storage version supplied by the owner adapter, verifies the byte count, and computes its SHA-256 digest before scanning. Repeated completion must match the original receipt. A scanner receives a separate copy of those bytes. A failed scan or requested rewrite quarantines that version. Retention expiry preserves the receipt and a late scan observes the expired state.

The owning workflow determines when scanned evidence is required. Current caller authorization, storage access, scan execution and sensitive-access auditing remain separate integration gates.

Sources: `backend/09 §§3–6,14`, `security/08 §2`.
