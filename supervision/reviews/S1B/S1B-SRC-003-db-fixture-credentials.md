# S1B-SRC-003 — DB credential registry versus local/CI fixture scope

Status: **SOURCE_SCOPE_DECISION_REQUESTED**, E0.03. This is not a new application defect and does not block retesting the five pending repairs. Raised directly by S1A after REQ-007; reviewer task 01a082e3-caf3-73c0-a346-faeba32c9d67. Frozen source 2.1.0 remains unchanged.

## Exact source conflict and attempted resolution

- database/01 section 12, line 110: DB credential secrets live in the platform secret store, referencing security/09. Its section 4 also separates app_rw, app_migrate and app_ro and excludes a DDL-capable runtime role.
- security/09 section 2, line 34: a secret class absent from the inventory cannot be provisioned; store namespace policy mirrors that table. Its eight rows omit DB credentials. Section 1 requires refs-only config and audited use-time SecretResolver access; section 3 requires per-environment separation. security/08 section 1, line 25 classifies credentials as C4 and delegates exclusively to security/09, with no local/CI carve-out in that classification.
- infrastructure/02 section 1, lines 22–23: local uses synthetic seeds/FakeProvider, CI is ephemeral per run/FakeProvider; section 3 retains refs/config discipline. This permits isolated synthetic work but states no express exemption from the unconditional credential inventory rule.
- qa/03's integration test posture requires the real PostgreSQL engine and bounded per-test data ownership. Those tests still need their credential handling and role boundaries to be qualified independently.

The first three source identities were already verified against live and frozen bytes in req-006/source-audit.json: database/01 f7eb608231b9956df77d083993faad2c77dbdccbe2dbd54683b16e5660cc684f; security/09 cfdc47ffca1d828732283db5a1c4c5b01ca9467d606d3dea537ac62c8d934f33; infrastructure/02 913588a9613623aba2dec17272c7d011d94546aae8b156c42c6bfea2224f6cde. B read the exact original registry and environment sections again for this question. No DB-specific exemption or approved namespace row was found there; none is invented by this report.

Existing unbound synthetic in-memory library fixtures do not establish a hosted namespace and can continue. Actual PostgreSQL credential issuance/injection for an isolated service crosses from a value-only contract fixture into an operational credential path, even if the data is synthetic. The text alone does not conclusively establish whether that bounded path is covered by the inventory prohibition. B therefore requests the supervisor's precise implementation-scope decision instead of silently construing local/CI as a blanket secrets exemption.

## Decision requested and recommendation

May A generate and inject fresh synthetic, per-run credentials into isolated local/CI PostgreSQL fixtures, solely to test source-required role/connection/readiness behavior, while the hosted inventory-to-namespace reconciliation remains an explicit unresolved gate?

Recommended bounded direction: permit that test-only work under the existing local/CI synthetic model, with no reused real credentials, no hosted store namespace provisioning, no production/provider/data access and no claim of production store parity. Keep refs-only application config/cache, use-time resolution, metadata-only audit, role separation, redacted outputs, private short-lived fixture material and concrete cleanup/evidence as test requirements. Do not add a frozen inventory row or activate a deployment adapter. The supervisor must state the scope distinction explicitly because it is an interpretation of the combined sources, not an express security/09 exception.

Alternative: hold actual DB credential issuance until registry reconciliation, while continuing pure adapter/contract work, the pending five repair retests and other dependency-ready E0 work. Practical impact is limited to the actual authenticated local/CI PostgreSQL integration fixture; E0.02/config validation review need not wait. Hosted provisioning, real namespace parity/ACLs and the inventory owner reconciliation remain gated under either alternative. A owns derived implementation records; the supervisor owns the source decision/gate; B independently checks the resulting fixture and evidence.

## Subsequent disposition — SUP-008

SUP-008 declines the suggested inferred exception because the combined source does not authorize it. The question is answered: authenticated local/CI DB credential issuance remains gated by SUP-G004 pending a source amendment and the required qualified reviews. Existing unbound value/contract work and independent review continue. The supervisor supplied a concrete draft; B reviewed its exact bytes in amendment-001/S1B-AMEND-001.md. That agent review grants no provisioning authority or qualified approval. REQ-008's five application repairs passed independently in r8/S1B-REV-008.md and do not use the gated credential path. This addendum preserves the earlier recommendation and makes the controlling decision explicit.
