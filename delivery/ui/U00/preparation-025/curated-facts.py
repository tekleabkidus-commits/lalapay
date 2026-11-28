"""Individually authored SaaS inventory facts anchored to frozen frontend04."""
FACTS={}
def unit(identity,rows):FACTS[identity]=[dict(zip(('facet','anchor','requirement'),row.split('|',2))) for row in rows.strip().splitlines()]
unit('SRC073-U0004','''
classification|NORMATIVE for page inventory and SaaS-scope action gating|Frontend04 governs this SaaS page inventory and action gating; a named page is not implemented coverage.
inheritance|Inherits `frontend/01`, `frontend/06/08`|The separate SaaS app inherits shared architecture, reconciliation and state/intent standards without merging trust boundaries.
permission|SaaS realm permissions: `security/03 §3`|Use the canonical SaaS permission catalog; do not turn a compact permission group into invented action strings.
capability|cross-tenant reads only via SaaSContext capabilities|Cross-tenant reads require the named actor-held capability and audited SaaSContext; normal tenant repositories do not become unscoped.
''')
unit('SRC073-U0007','''
scope|strictly separated from tenant operations|Platform tenant/catalog/integration/boundary/health administration and aggregate risk are separate from tenant daily operations.
exception|explicit, audited impersonation|Tenant daily work may be reached only through explicit audited impersonation into the backoffice; it does not become a SaaS financial command.
''')
unit('SRC073-U0009','''
navigation|extend the existing platform dashboard|Operational and commercial performance extend the existing Dashboard while preserving platform alerts and infrastructure health.
permission|`saas.business_metrics.view` + `cross_tenant.health`|Operational business reads require both the named SaaS permission and health capability.
permission|`saas.commercial_metrics.view` + `cross_tenant.business_metrics`|Commercial reads require both their separate SaaS permission and business-metrics capability.
audit|no implicit tenant transaction-detail access|Both views execute under audited SaaSContext; their aggregate capability grants no implicit raw tenant transaction or evidence detail.
''')
unit('SRC073-U0010','''
field|status, currency, created, activity summary|The tenant registry displays supplied status, currency, creation and activity summary.
onboarding|identity, currency, timezone|Onboarding gathers the named identity/currency/timezone fields; exact DTO validation remains with the API owner.
seeding|seed protected reasons + defaults verification checklist|Onboarding verifies seeded protected reasons and default artifacts; include the domain11 added reasons rather than truncate to the legacy five-row wording.
lifecycle|suspend/reactivate|Tenant lifecycle actions include suspend and reactivate under the canonical saas.tenants.* group; concrete action permission/DTO joins require the owner catalog.
offboarding|outstanding obligations disposition, data retention confirmation|Offboarding requires disposition and retention checks. Domains06 section13 preserves unresolved obligations when approved recourse policy is absent; it authorizes no debt erasure or invented loss allocation.
framing|dangerous-framed|Lifecycle actions use the dangerous frame and their owner MFA/approval requirements; a local frame is not authorization.
detail|profile/settings snapshot (read), grant boundary editor|Tenant Detail has read-only profile/settings, grant boundary rows with tenant lock preview under saas.grant_boundaries.manage, iframe config, integrations, health and audit tabs; grant edits are full-set replacement with diff audit under api03.
''')
unit('SRC073-U0011','''
permission|`saas.iframe.configure`|Per-tenant technical iframe configuration requires its dedicated SaaS permission.
field|allowed origins list, session parameters, method exposure|Display/edit the owner-supplied origins, session parameters and exposed methods; exact DTOs and origin policy remain contract inputs.
audit|changes audited + version-displayed|Configuration changes have audit and a visible public revision, with api03 version conflict/refetch handling required.
ownership|tenant staff explicitly cannot edit|State SaaS ownership and deny tenant-side editing of the technical iframe configuration.
privacy|page states this ownership|The ownership explanation is product copy, not an exemption from the app's separate auth/cache/deployment boundary.
''')
unit('SRC073-U0012','''
permission|`saas.methods.catalog`|The platform payment-method catalog uses the canonical catalog permission, not tenant adoption permissions.
identity|stable codes (immutable note)|Show stable method codes as immutable; api03 rejects attempts to change an existing code.
field|display defaults, validation regexes, enable flags|Catalog rows expose supplied display defaults, validation expressions and enable flags; this inventory does not invent field schemas or execute expressions.
navigation|tenant adoption view|Provide an authorized adoption view identifying which tenants enabled each method.
''')
unit('SRC073-U0013','''
catalog|adapter catalog + versions with certification status badges|List adapter definitions and versions with supplied certification status and authorized evidence links.
permission|`saas.providers.configure`|Frontend04/api03 name providers.configure for integration and capability edits; security03 also lists capabilities.configure. Preserve this owner mapping join pending generated per-action resolution, without inventing an AND/OR rule.
configuration|environment, credential KMS refs|Integration setup uses supplied environment and KMS pointers only; it never displays or accepts raw secret material as a substitute.
capability|typed fields per `domains/19 §5`|The capability editor uses domain19 typed declarations; missing capability fails closed and cannot be inferred from an adapter name.
certification|enablement blocked on mismatch|Capability declarations must match versioned certification evidence; api03 specifies422 with failing capability rows on mismatch, and production enablement requires the sandbox certification battery.
health|circuit states + operation health per integration|Show each integration's supplied circuit state and operation health distinctly from feature and emergency gates.
provider|uncertified/fail-closed status explicitly|Paydrom remains an explicit uncertified fail-closed stub until confirmed documentation and certification; no assumed provider behavior belongs in fixtures.
''')
unit('SRC073-U0014','''
permission|`saas.protected_reasons.manage`|SaaS template defaults and seeding-status administration require the protected-reasons permission.
source-join|the five rows|Preserve frontend04's five-row wording as historical source text; domain11 adds HOLD_HORIZON_SYSTEM, PLAYER_CANCELLED_SYSTEM and PROVIDER_HOLD_REVOKED_SYSTEM to form eight protected reasons. Never truncate the current inventory to five.
seeding|per-tenant seeding status verification|Verify each tenant's complete protected set and display template defaults; file existence or a source row is not proof that seeding executed.
lock|action fields rendered permanently locked|Protected action fields remain locked with rationale and absent from the SaaS writable schema. Three unsafe destination reasons are CANCEL; AGENT_UNAVAILABLE_SYSTEM remains REDIRECT; the other system/player additions remain their locked CANCEL actions.
ownership|text-template defaults|SaaS template ownership does not remove domain11's authorized tenant display/translation/description edits; tenant action changes, delete/deactivate and forbidden actor selection stay prohibited. Carry the frontend separation wording join explicitly.
''')
unit('SRC073-U0015','''
realm|SaaS realm identity admin|SaaS users/roles use their own guard/table and realm permissions, without sharing agent/tenant identities; exact org permission/action schema is an owner gap.
mfa|WebAuthn enrollment status surfaced|Show supplied WebAuthn enrollment status; backend08 makes WebAuthn/security-key default-required in the SaaS realm, with actual enrollment/session assurance still separate.
''')
unit('SRC073-U0016','''
permission|`cross_tenant.fraud_analytics`|Risk analytics require the fraud-analytics capability under audited SaaSContext and dedicated cross-tenant read paths.
field|duplicate external-reference clusters across tenants|Show duplicate-reference clusters as flags only, with account-token reuse and pattern views; no automatic financial or enforcement action follows a flag.
audit|every view logs its SaaSContext execution|Every cross-tenant view requires a real server audit event; api03 returns the audit_ref receipt in metadata, not a client-manufactured audit success.
copy|cross-tenant access is audited|Display the audited-access banner without exposing sensitive evidence or private operational identifiers.
drilldown|impersonation or that tenant's cooperation|Tenant drill-down requires explicit impersonation or an owner-authorized cooperation flow; cooperation is not an invented bypass or silent data-browsing permission.
''')
unit('SRC073-U0017','''
permission|`saas.impersonate`|Impersonation requires its canonical SaaS dangerous permission and an explicitly selected target tenant.
input|reason mandatory|A nonempty reason is required for session start, with its exact validation owned by the session API.
duration|time-bounded|The server exchanges a scoped time-bounded session using target/reason/TTL; a browser countdown is not session authority.
visibility|banner-marked in the impersonated backoffice|The impersonated backoffice visibly identifies that session throughout the journey and provides the owned exit path.
audit|entry/exit events surfaced in both audit streams|Entry and exit carry a complete audit trail in both realms; include TTL expiry in the required session journey tests.
''')
unit('SRC073-U0018','''
permission|`saas.health.view`|Platform Health reads use health.view and the named cross-tenant health context; alert configuration needs its separately ratified config permission, not inferred read authority.
field|DB/Redis/queue/outbox/realtime metrics|Display supplied infrastructure and aggregate Health Center measures without inventing a composite numeric health score.
navigation|per-tenant health heatmap|Provide the authorized per-tenant aggregate health heatmap; aggregate visibility does not grant tenant transaction detail.
operations|alert routing config; links to runbooks|Alert routing and linked operations runbooks remain separate owned contracts; a link or fixture does not perform an operational action.
''')
unit('SRC073-U0019','''
permission|`saas.emergency.platform`|Platform incident controls require the SaaS platform-emergency permission and owner-defined dangerous governance.
scope|provider-wide, platform-wide pauses|Expose the actual supplied provider-wide and platform-wide scopes with their reason, actor and optional expiry; never infer a tenant lifecycle change.
rail|`payment_methods_catalog` code across all tenants|A rail control addresses one stable platform method code across all tenants; show the affected tenant adoption list as blast-radius context.
threshold|platform-level **threshold** bounds|Payment thresholds use owner-supplied money strings at request creation only, not in-flight custom confirmation or internal float-transfer limits.
dual|dual-framing on the widest scopes incl. rail|Platform-wide, provider-wide and rail controls require distinct independent approval and the severe confirmation frame, with audit and current guards.
exemption|frozen-exemption notice|Display the absolute existing-frozen resolution exemption. Ordinary entry stops preserve in-flight state machines; configured cancellation incidents follow domain23's narrower held/assigned cancellation and PROCESSING-to-FROZEN rule, never mass-cancel processing/frozen rows.
''')
unit('SRC073-U0020','''
permission|`saas.feature_boundaries.manage`|Per-tenant platform feature-boundary editing uses its dedicated dangerous SaaS permission and Layer0 ownership.
field|catalog keys with enableable/excised state|Show source catalog keys and whether the tenant may enable each, with absent boundary membership meaning not enableable.
display|tenant's current setting shown read-only|Show the tenant's own current setting alongside its effective result, without providing tenant-setting mutation in the SaaS editor.
consequence|effectively OFF, tenant row preserved|Excision makes an ON tenant setting ineffective immediately while preserving the tenant row, roles and history; unmet dependencies also affect the supplied result.
audit|dangerous-framed, audited, version-displayed|Boundary changes display consequences, audit notice and public revision and follow versioned owner projection/realtime invalidation; generated DTO and route-prefix ratification remain open.
entry|page never edits the tenant's own setting|Boundary control cannot silently rewrite tenant configuration. Feature OFF blocks new uses while in-flight work completes; it is distinct from emergency stops and circuit breakers.
''')
unit('SRC073-U0021','''
navigation|SaaS-scope audit browser|Provide a SaaS audit browser under the canonical category-specific SaaS audit permissions, not tenant audit authority.
field|SaaSContext executions per capability/actor|Expose the authorized SaaSContext execution review by capability and actor; actual event persistence, filtering and retention require backend/operations evidence.
''')
unit('SRC073-U0023','''
read-boundary|outside capability-gated analytics or impersonation|Tenant detail requires an exact authorized analytics projection or explicit impersonation; a generic aggregate capability does not grant raw records or full player evidence.
mutation-boundary|no tenant-operational mutation exists in this app|SaaS routes never dispatch tenant freezes, resolutions or ledger commands, including transfer/write-off/correction commands.
impersonation|as* the backoffice with the banner|Impersonation reaches authorized tenant work through the banner-marked backoffice, not through a new SaaS financial command surface.
ownership|catalogs/boundaries/iframe/providers/protected-reasons|Platform catalog/boundary/technical iframe/provider/protected-template mutations are SaaS owned; preserve separately authorized tenant adoption/settings and domain11 protected text edits rather than erase them under this compact exclusivity wording.
required-test|generated route-audit test in both apps|Generate and execute bidirectional UI route and server financial-dispatch exclusivity audits; this fact is a required test, not evidence it passed.
''')
unit('SRC073-U0025','''
required-test|SaaS permission × page/action|Generate the SaaS permission-by-page/action render matrix and test allowed/denied cases from the canonical catalog.
required-test|every cross-tenant view|Assert server SaaSContext audit emission and an audit receipt for every cross-tenant view.
required-test|impersonation journey (banner, bounds, exit, dual audit trails)|Exercise impersonation banner, time/scope bounds, exit/expiry and both audit streams.
required-test|capability-editor certification gate|Test capability declarations against certification evidence and verify mismatches cannot enable an integration.
required-test|protected set present post-create|Run onboarding and verify the full protected reason set plus required defaults, including later protected additions.
required-test|exclusivity route audits green in both apps|Require both application route audits to pass alongside their server dispatch restriction; local static examples do not satisfy this integration outcome.
''')
unit('SRC073-U0027','''
ownership|`api/05-adjacent SaaS endpoints (api/03 internal)`|Use api03 as the SaaS endpoint owner; api05 adjacency does not bind a backoffice command into SaaS. Compact catalog rows still need exact route/DTO/error/pagination ratification.
dependencies|`frontend/01/06/08/09/10`|Architecture/reconciliation/state/security/accessibility and domain/security owners remain dependencies; source reading does not close authenticated E2, Files or deployed integration gates.
''')
unit('SRC073-U0036','''
example|100,000 birr but has no billing source|Retain the source example of operational100,000 alongside commercial Not configured when billing is absent; never infer fees from payment volume.
example|collected 0 only if the receipt source is complete|For a3,000 invoice with no payment, show billed3,000 and outstanding3,000 while collected0 requires a complete receipt source; missing receipts are unavailable, not zero.
example|MRR 1,000|The monthly1,000 recurring contract and500 one-time setup example has MRR1,000 with separately sourced invoice/collection values; no frontend MRR calculation is introduced.
example|without claiming a lost subscription|Stopped tenant activity is a review cue without inferred churn, contract cancellation, suspension or automatic tenant message.
''')
unit('SRC073-U0037','''
required-test|canonical source fixture|Reconcile each business card to its canonical source fixture and retained source/basis metadata.
required-test|lifecycle-vs-activity difference|Prove onboarding history and interval request activity differ; include current inactive tenants and missing first-ACTIVE history.
required-test|creation-vs-finality difference|Prove demand creation and terminal finality can belong to different windows and keep provider-unfinalized amounts distinct.
required-test|no-billing, true-zero, stale/failed source cases|Verify all four availability classes with null versus proven zero, last verified stale value/time and safe failure diagnostics.
required-test|recurring/one-time separation|Verify recurring MRR excludes one-time/usage/tax inputs and preserves separate billing/receipt dates and approved policy dependencies.
required-test|cross-currency grouping|Verify currency-separated groups, mixed SANDBOX/PRODUCTION exclusion and missing classification/history coverage using domains20; do not synthesize FX totals.
required-test|permission denial and SaaSContext audit|Test both required permission/capability pairs and audited execution/receipts, including denied tenant filters.
required-test|no tenant operational mutations|Verify dashboard and drill-down routes cannot perform tenant financial mutations or introduce billing import/invoicing/collection actions.
acceptance|Implementation and commercial activation remain separately evidenced gates|Keep implemented UI, independent validation, trusted commercial sources/pricing approval and commercial enablement separate; DEC-027 remains an owner decision, not a dashboard-created policy.
''')
