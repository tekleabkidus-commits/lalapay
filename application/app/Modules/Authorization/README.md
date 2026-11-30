# Authorization

The offline tenant staff permission reader evaluates active assigned role grants and user overrides against the tenant boundary. Deny overrides take precedence. The supported keys cover the read comparisons and release 2.0 approval actions used here. Full catalog parity and role templates remain open.

The approval reader compares the recorded checker and maker, the approval and subject identifiers, the action, the current time and the exact owner-supplied canonical payload digest. It reads each actor's current staff grants for every comparison. The risk-recipient policy checker also needs `agents.risk_freeze`. An approval comparison is only one prerequisite. The caller still needs a current authenticated session and fresh step-up. Each subject owner must bind all prescribed intent fields, validate the resource, and re-read and consume the approval in its PostgreSQL transaction. This package exposes no command or route.

Sources: `security/03 §§2,5–6,8,14`, `security/13 §§5,12`, `database/02 §5.13`, `database/07 §§5,16–17.1`.

`CurrentTenantStaffPermissions::observe` reads the selected actors on the primary connection in one fresh read-only snapshot. The Identity owner supplies active staff MFA enrollment. The Authorization reader checks realm-qualified assignments, active roles in the bound tenant, the permission catalog's SaaS-only flag, direct overrides and global grant eligibility for the closed keys.

Permission resolution also requires the owner-provided ceiling for this tenant and binding. The specified `platform_grant_boundaries` row is unique by permission and carries no tenant association (`database/07 §4`). A missing tenant ceiling yields empty grants. No default tenant-ceiling provider or production database role is registered. PostgreSQL requires read-only repeatable-read or serializable settings and remains unqualified. Local verification uses read-only SQLite snapshots.
