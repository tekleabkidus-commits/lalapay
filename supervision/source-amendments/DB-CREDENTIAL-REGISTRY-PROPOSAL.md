# Database credential registry reconciliation — reviewable proposal

Status: **DRAFT / NOT ADOPTED / NO PROVISIONING AUTHORITY**. Created 2026-09-09 UTC by the project lead. This artifact proposes an owner change; it is not an active secret registry. Original source release 2.1.0 and every frozen file remain unchanged. See [SUP-008](../SUP-008-DB-FIXTURE-SECRET-SCOPE.md) and [S1B-SRC-003](../reviews/S1B/S1B-SRC-003-db-fixture-credentials.md).

## Exact problem and proposed scope

database/01 section 12 requires database credentials in the platform store, while security/09 section 2 prohibits any class absent from its registry and omits that class. The proposed addition identifies the already-required database credential capability and narrowly defines its synthetic local/CI test lifecycle. It introduces no provider credentials, production access or general test exemption. Hosted provisioning stays disabled until its separate store and rotation contracts are reviewed and qualified.

## Proposed security/09 section 2 addition

Retain all existing rows and rules. Add the following row to the inventory, subject to owner review:

| Secret | Consumer | Rotation cadence / mechanism |
| --- | --- | --- |
| PostgreSQL connection credentials, separated by infrastructure plane and database role | The audited use-time database connector for app_rw, app_migrate and app_ro; provisioning administration is separately isolated from application traffic | Local/CI: newly generated for one isolated synthetic test run, never reused, and revoked with fixture teardown. Hosted planes: provisioning remains disabled until the store/namespace, rotation and session-impact contracts are approved and exercised; no numeric cadence is invented here. |

Add this paragraph immediately after the inventory's existing registry rule:

> The database credential row implements database/01 sections 4 and 12; it does not authorize a privileged application connection. Local/CI fixture credentials require an isolated test service, synthetic data, per-run identities and lifetime, no production or hosted-store access, and an explicitly labelled test-store adapter. That adapter is not evidence of platform-store parity. Application configuration and its cached artifact hold canonical references only; resolution occurs at connection use through the single audited SecretResolver. Secret material must not enter source, application config/cache, logs, command arguments, published evidence or client artifacts. Store access is scoped to the exact infrastructure plane and role namespace. Provisioning/teardown privileges are isolated from app_rw/app_ro and their test traffic. All existing access, audit, scan and separation requirements remain applicable. Failed or interrupted teardown retains a secret-free cleanup record and leaves the fixture disabled until cleanup is verified. Hosted provisioning remains gated on its qualified contracts and evidence.

This proposed text is deliberately not an exemption from section 1 or section 3. The exact fixture-store transport, private transient storage controls, bootstrap audit path, namespace syntax, maximum fixture lifetime and cleanup mechanism must be specified and independently reviewed before implementation activation. Unsupported or absent details fail closed; the prose is not proof that they exist.

## Database owner and change-control records

- Retain database/01's platform-store, TLS-only and role-separation requirements. Add an owner cross-reference to the accepted security/09 database row only after adoption; do not change the underlying controls.
- Classify the security-owner change as behavior-affecting/MAJOR under implementation/08 section 4 because a previously unlisted provisioning class becomes permitted. Record exact prior/new document and library versions in the candidate package; do not bump unrelated unchanged documents or rewrite historical releases.
- Add a precise CHANGELOG entry, the required consistency-matrix row and a spec-conformance/errata disposition. Produce explicit manifests and hashes against the real 2.1.0 package and run the applicable integrity, body/version, mechanical and negative checks. Any affected generated reference, stage manifest or consumer contract is updated from the adopted identity, never by extracting templates over live records.
- Required review: at least two distinct reviewers must collectively satisfy both implementation/08 section 4's MAJOR architecture-owner requirement and section 7's security-normative qualified security-engineer requirement. Record each qualified role, reviewer identity, reviewed artifact hash/version and decision. Identify the affected database owner's involvement separately; document any legitimate role overlap without reducing the minimum of two distinct reviewers. Agent review records identify themselves as agent review and do not supply a qualified owner identity or approval. No person, role qualification or sign-off is presumed.

## Implementation and evidence checklist

These are proposed closure requirements, not completed checks:

1. A registered class and reviewed exact plane/role namespace mapping exist before credentials are issued. Unknown classes, malformed references, wrong planes and wrong roles are rejected.
2. Credentials are generated for a single local/CI run; tests use synthetic data and an explicitly isolated PostgreSQL service. No hosted endpoint, production secret or real tenant/provider data is reachable by that fixture.
3. References alone enter app config and config cache. Resolve immediately before connection use. Metadata-only audit is durable enough for the reviewed fixture lifecycle; an unavailable required audit sink denies credential release. No direct store SDK path bypasses the resolver.
4. Runtime uses app_rw, migrations use app_migrate, and read-only checks use app_ro. Actual PostgreSQL tests demonstrate forbidden DDL for runtime and forbidden writes for app_ro. Test setup administration never serves application traffic.
5. Before any credential-bearing fixture connection is enabled, its authenticated connections must satisfy database/01 section 12's TLS-only contract. Absent or unverified fixture TLS keeps that connection path disabled; plaintext or trust authentication is not a substitute. After source and qualified activation gates permit the fixture, real TLS-positive and TLS-negative evidence is required against the pinned implementation/runtime, alongside authenticated connection, wrong-credential/wrong-plane, missing-secret, outage/readiness, UTC and cleanup tests. Applicable session requirements must be exercised for the actual fixture. Later hosted pool/version/parity qualification can remain a separately named open gate only where it is outside the exercised fixture; that deferral cannot waive fixture TLS or any connection requirement used by its tests.
6. Synthetic sentinel scans cover source, config cache, logs, captured command arguments, browser assets and retained evidence. Reports include counts/identities/results and no secret values. Raw credential material is never added to immutable snapshots.
7. Completion and interruption paths revoke/drop only the fixture's verified resources, retain secret-free evidence and record pending cleanup without claiming success. Windows filesystem cleanup verifies the resolved absolute fixture paths and uses one shell end to end.
8. Inventory-to-store parity, hosted identities, production-compatible connector behavior, operational rotation/break-glass and release/deployment evidence remain explicitly unqualified until their own checks run. Passing local tests cannot close those gates.

## Impact and next action

Direct owners: E0.03 and E0.04, their stage/child handoffs and secret/connection/migration fixtures. E0.05 database audit/outbox tests and E0.06 deployment rehearsal consume the accepted results; later engineering stages inherit the same credential contract. UI receives only reviewed public plane/baseURL metadata, never credentials or a claim of backend readiness. Its independent U0 work can continue.

Next: S1B performs source/security-scope agent review and returns exact findings; S1A prepares a fully reviewable implementation/change-control plan in its own files. The lead resolves ordinary technical details from evidence and presents any remaining qualified-review requirement only after that work is concrete. Provisioning remains blocked by SUP-G004 until the documented gate is actually satisfied.

## Proposal review history

2026-09-09: [S1B-AMEND-001](../reviews/S1B/amendment-001/S1B-AMEND-001.md) reviewed the original 7,535-byte proposal, SHA-256 `bdc9102dcbd5d6588f44d2e1f87943e9e5bd814c9b267dfce55a922a9ed09655`; its saved input remains immutable. S1B-AMEND-001-F01 and F02 are corrected here, pending independent textual retest: combined architecture/security quorum is explicit, and fixture TLS is a prerequisite distinct from later hosted parity. No application code or runtime test changed. This revision remains a proposal and grants no provisioning authority. The complete source package, exact fixture activation contract and qualified approvals remain outstanding.

2026-09-09, subsequent independent retest: [S1B-AMEND-RETEST-001](../reviews/S1B/amendment-retest-001/S1B-AMEND-RETEST-001.md) closes F01/F02 against the exact 9,207-byte proposal in SUP-008-REQ-001, SHA-256 `8e92c5a6bf3dae855cb2cc4b0e5886d1fc3c75f33b2f8ef20ea9de53012a7e72`. The supervisor accepted those textual closures. That frozen snapshot and both earlier reports remain unchanged; this paragraph appends the closure history after the reviewed bytes. No qualified approval, source adoption, credential issuance or runtime/stage acceptance follows. S1A is authoring the complete candidate source package and exact fixture contract under the remaining SUP-G004 prerequisites.
