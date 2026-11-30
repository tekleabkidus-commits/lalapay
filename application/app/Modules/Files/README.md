# Files

The offline evidence reader matches the tenant, referencing entity, file reference, immutable version and SHA-256 digest across the expected evidence, sealed object observation and scanner observation. Only an AVAILABLE object with a matching PASSED scan satisfies the scanned-availability check. The owner supplies the digest of the sealed bytes.

The owning workflow determines when scanned evidence is required. Current caller authorization, storage access, scan execution and sensitive-access auditing remain separate integration gates.

Sources: `backend/09 §§3–6,14`, `security/08 §2`.
