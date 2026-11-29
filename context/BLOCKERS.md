# Open gates and blockers

The owner accepted the unavailable predecessor comparison for documentation integration only. That comparison and the unresolved historical scanner inputs remain open.

| Gate | Owner / required closure |
| --- | --- |
| Repository integration and provenance | Supervisor/qualified owners: documentation integration and accessible workspaces verified at 4572fbf; signed operational provenance and target environment ownership still require evidence. |
| Environment and database | PostgreSQL 17.12 is selected for isolated development. Signed G004-A authorities and an attested Debian host are unavailable. The private host decision package consolidates the physical/KVM alternatives, independent audit custody and exact pre-material checks. FX01–13 and all PG01–18 remain unrun. |
| E0/E1/E2 scope | Supervisor/normative owners: explicit decision; no unauthorized E1 dispatch or security gate bypass. |
| Foundation CI/artifacts | Engineering + runner owner: actual repository/diff/history and current frontend/backend release artifacts, required security integration checks and target runtime compatibility. |
| Deployment and health | Qualified owner: authorized non-production deployment, readiness/failure behavior, rollback and N−1 evidence. |
| UI U0 | UI + owning backend streams: semantic coverage, routes/DTO/permissions, Auth/Files/MFA/provider/financial behavior, AT/device/locale, runtime and deployment qualification. |
| Source candidate | Supervisor/source owner: 3.0.0-r3 remains not adopted; keep 2.1.0 authoritative. |
| Repository visibility | Repository owner: decide whether the public repository is intentional, review exposed historical data and revoke/rotate exposed credentials if any. No secret audit or visibility change performed. |

Engineering evidence: [r2](../work/FOUNDATION-EXIT-ASSESSMENT-r2.md), [B051](../supervision/reviews/S1B/r51/S1B-REV-051.md). UI evidence: [B048](../supervision/reviews/S2B/review-048/S2B-U0-048.md). Control: [CONTROL.json](../supervision/CONTROL.json).
