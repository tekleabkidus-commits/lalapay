# Open gates and blockers

The owner accepted the unavailable predecessor comparison for documentation integration only. That comparison and the unresolved historical scanner inputs remain open.

| Gate | Owner / required closure |
| --- | --- |
| Repository integration and provenance | Supervisor/qualified owners: documentation integration and accessible workspaces verified at 4572fbf; signed operational provenance and target environment ownership still require evidence. |
| Environment and database | G004-A/B/C remain gated. The PostgreSQL 17.12 self-hosted candidate still requires the specified swap, hibernation and tracing evidence. The proposed service path requires equivalent isolation, scoped roles and credential custody, verified TLS, independent audit, revocation and cleanup. Neither path has qualified source adoption or bounded run authority. All 13 FX and 18 PG cases remain unexecuted. [Controls and approval responsibilities](https://github.com/tekleabkidus-commits/lalapay/blob/b3ace8bae2969cf9f036d273b9c07bc40150c10a/supervision/source-amendments/SUP-G004-SERVICE-ALTERNATIVE.md) · [Provider evidence](https://github.com/tekleabkidus-commits/lalapay/blob/b3ace8bae2969cf9f036d273b9c07bc40150c10a/supervision/source-amendments/g004-service-reviews/available-provider-metadata.md) |
| E0/E1/E2 scope | Supervisor/normative owners: explicit decision; no unauthorized E1 dispatch or security gate bypass. |
| Foundation CI/artifacts | Engineering + runner owner: actual repository/diff/history and current frontend/backend release artifacts, required security integration checks and target runtime compatibility. |
| Deployment and health | Qualified owner: authorized non-production deployment, readiness/failure behavior, rollback and N−1 evidence. |
| UI U0 | UI + owning backend streams: semantic coverage, routes/DTO/permissions, Auth/Files/MFA/provider/financial behavior, AT/device/locale, runtime and deployment qualification. |
| Source candidate | Source 2.1.0 remains authoritative. The self-hosted 3.0.0-r3 and service-backed CHG-0009 proposals await owner adoption. The security amendment requires at least two distinct qualified humans covering architecture and security. The affected database contract owner participates in that change and its grant review. |
| Repository visibility | Repository owner: decide whether the public repository is intentional, review exposed historical data and revoke/rotate exposed credentials if any. No secret audit or visibility change performed. |

Engineering evidence: [r2](../work/FOUNDATION-EXIT-ASSESSMENT-r2.md), [B051](../supervision/reviews/S1B/r51/S1B-REV-051.md). UI evidence: [B048](../supervision/reviews/S2B/review-048/S2B-U0-048.md). Control: [CONTROL.json](../supervision/CONTROL.json).
