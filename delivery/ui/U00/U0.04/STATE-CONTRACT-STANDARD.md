# U0.04 state, error and intent preparation standard

Recorded 2026-09-08T21:59Z (2026-09-09 Africa/Addis_Ababa). Active planning references: Playbook and Kit 1.0.0; frozen product source 2.1.0. Owner: S2A helper `/root/state_contracts`, reporting to S2A task `01a082f0-3a43-7b03-8cdd-bda7bacbb1ae`. This is source-ready preparation. Independent S2B review and supervisor acceptance remain pending. The root S2A task owns EXECUTION/handoffs/checkpoints and gallery integration.

## Actual implementation and its limits

`frontend/packages/api-client/src` contains an in-memory authority store, intent controller, catalog-derived safe errors, immutable statement cache, and explicitly labeled developer state fixtures. `frontend/packages/realtime-client/src/index.ts` contains an invalidation buffer and a source-backed event subset. There is no network call, endpoint binding, real authentication, upload, socket, worker, financial calculation, provider response or production enablement in this package. These local interfaces are not generated API DTOs. No rejected demo material was inspected or used.

Design/interaction model: implemented for the bounded pure-state scope. Contract status: provisional local interfaces; owning wire adapters still required. Implementation status: bounded helpers implemented. Integration status: NOT_INTEGRATED. Unit/type verification: PASSED as recorded below. Browser/screen reader verification: NOT_RUN by this helper; root records its actual gallery checks separately. Enablement: DISABLED. E0 build acceptance, E2 identity/Files/permission joins, applicable E5 worker joins and subsequent integration gates remain open.

## Ownership and exports

| File | Behavior |
| --- | --- |
| `frontend/packages/api-client/src/authority.ts` | `AuthorityStore`, app surface, immutable JSON values, version-bearing resources, exact money string type and in-memory drafts |
| `frontend/packages/api-client/src/intent.ts` | `IntentController`, branded mandatory `IntentKey`, required-key `ContractMutation`, per-dispatch `Submission`, safe UI snapshot |
| `frontend/packages/api-client/src/errors.ts` | All 34 named api/09 entries; HTTP/state/internal/informational/alert classification; `mapProblem` |
| `frontend/packages/api-client/src/statements.ts` | `ImmutableStatementCache`, exact scope/revision/cursor keys and independent latest notices |
| `frontend/packages/api-client/src/fixtures.ts` | U0.04-FX01–FX08 developer states, unavailable metric with null preserved |
| `frontend/packages/api-client/src/index.ts` | Coherent public exports |
| `frontend/packages/realtime-client/src/index.ts` | Envelope shape, connection labels, 12-entry fixture registry, bounded generation-bound dedupe/coalescing |
| `frontend/tests/state-contracts.test.ts` | 21 failure-oriented tests and compile-time mandatory-key/string-money checks |

## State classes and retention

| Class / source | Implemented ownership | Remaining integration requirement |
| --- | --- | --- |
| Server state, frontend/08 §2–4 | One normalized read-only entry per app/store/resource; deep owned immutable copies, versions/fetchedAt/stale; LRU capacity 100 by default | Ratify canonical resource keys and query adapter; list projections must refer to this single entry; focus refresh/TTL not implemented |
| Local UI, frontend/08 §2 | Root gallery owns controls; helpers own only interaction state | No local UI preference may become a financial projection |
| Session, frontend/08 §7; backend/08 §2/4 | Store identity uses noncredential labels; every switch rotates a unique generation and purges resources, drafts and subscribed intent/statement stores | E2 supplies real auth event adapter; permissions are render hints only |
| Realtime, frontend/06 §2–3 | Separate bounded invalidations; dedupe by event_id; reject older/equal cached versions and unknown types; event payload never supplies decisions | Root/app must reset on every authority change; source registry parity and reconnect/sync/transport remain unimplemented |
| References, frontend/08 §2/4 | Version-bearing resource entries can hold references | Per-family TTL and ratified reason/feature DTOs remain required |
| Drafts, frontend/08 §2/7 | Deep immutable copies in bounded memory; draft matching submitted resource removed at submit, all drafts purged on authority reset | Owning form must remove its draft on expiry/cancel; no persistent adapter exists |
| FINAL artifacts, frontend/08 §10; api/02 §8 | Cache by tenant, lineage, day, reportKind, positive integer revision, opaque cursor; never replace an existing revision page | Actual statement schema validation, canonical bytes/digest verification, complete paging, TTL/retention and entitlement proof remain required |

Default capacities (100 resource/draft/artifact entries; 200 realtime IDs/pending invalidations) are implementation choices for the fixture, not approved production sizing. Realtime overflow requires authoritative reconciliation. No cross-tab/shared-worker mechanism exists. Each app constructs its own stores; there is no shared runtime singleton. External references retained by callers cannot be erased by JavaScript; root adapters/components must discard old render/submission references on authority reset, and must never persist them.

## Intent state/action matrix — U0.04-SC01

| State / trigger | Permitted transition and key behavior | Evidence / source |
| --- | --- | --- |
| Idle → begin final confirmation | Mint UUID v4 once, own immutable input; financial submission still requires fresh authority | frontend/08 §5–6; api/08 §3 |
| Confirming, same input | Keep key; JSON object property ordering alone does not create an intent | U0.04-AC01 test |
| Confirming, changed input | Retire previous key and create new intent; amount strings remain unchanged | frontend/08 §5/§10 |
| Submit | Read versions from current cache now; reject stale/missing/unreachable authority; lock duplicate submit | frontend/08 §4/6 |
| In-flight | No duplicate submit or local cancel/new begin | U0.04-AC01 |
| Lost/uncertain response | `checking-result`, no success; explicit user retry preserves exact request object including key, payload and versions | frontend/08 §5; api/08 §4 |
| PROCESSING_IN_PROGRESS | `checking-result` with processing recovery; preserve original key; do not treat this 409 as a stale-state conflict | api/09 §3.1; B warning relayed by root |
| MFA_REAUTH_REQUIRED | Preserve key/payload/versions for continuation; method itself does not perform MFA | security/03 §5; api/09 §3.3 |
| Stale-state conflict | Invalidate resource, retire attempt key; no automatic replay; refetch alone does not change conflict state; explicit confirmation mints new key | frontend/08 §4; U0.04-AC02 |
| Definitive guard rejection | Retire attempt key; preserve caller's permanent transfer/case/reference in a subsequent explicit intent | api/08 §12.1; U0.04-AC01 |
| Confirmed server final | Only explicit server-final evidence can select success; invalidate affected resources; no optimistic patch or balance delta | frontend/08 §3/6/10 |
| Cancel/edit after confirmation | End intent and remove its key; in-flight cancel is blocked | frontend/08 §5 |
| Logout/expiry/tenant/user/session change | Synchronously purge key/payload and caches; reject late responses using captured generation and exact submission identity | frontend/08 §7; Kit U0 failure probe 1 |

Interpretation requiring integration review: the first submit attaches the latest versions. A retry of an unchanged uncertain/MFA intent preserves the original versions as part of the request hash. Refreshing these versions during retry would violate api/08's same-key/same-payload rule. A later conflict must instead retire the attempt and require reconfirmation. `canonicalJson` is solely local equality; it is explicitly not the server hash or an RFC8785 implementation. Permanent financial identity/dedup remains entirely server owned.

`retryUnchanged` and `continueMfa` are explicit commands in a contract fixture. The real adapter must honor Retry-After, server rate limits and verified step-up, and must never call them from a read refresh, automatic reconnect or background retry loop. `confirmServerSuccess` is a typed boundary, not proof: only a ratified DTO adapter may supply it after establishing the domain's final server state. A 2xx by itself is insufficient (api/09 NO_AGENT_AVAILABLE is a successful creation with a distinct state). Cancelling an uncertain UI intent cannot undo a committed command; the domain integration must recover its permanent resource before allowing a financially duplicate new intent.

## Error/state matrix — U0.04-SC02

The executable `ERROR_CATALOG` is the complete matrix for all named api/09 §3 entries. Tests extract exact uppercase code literals from that source section and compare them with the exported catalog. HTTP codes select local safe guidance using code only. Response status, message, detail and retryable do not override the map. Unknown codes, internal `ROUTING_EXHAUSTED`/`PROVIDER_AMBIGUOUS`, informational `SOD_CONFLICT`, state `NO_AGENT_AVAILABLE` and alert `OUTBOX_DEAD` become safe UNKNOWN when passed incorrectly to the HTTP mapper; they are never surfaced raw as errors. Reconciliation mismatch classes are not named machine codes in api/09 and no invented code is added.

| Recovery family | Code handling / adapter obligation |
| --- | --- |
| Stale/concurrency | INVALID_STATE_TRANSITION, STALE_ASSIGNMENT_VERSION, REASON_CONFIGURATION_CHANGED, STALE_RESOURCE_VERSION → invalidate/refetch then explicit confirmation |
| Still processing / throttled | PROCESSING_IN_PROGRESS, RATE_LIMITED → honor Retry-After and retain unchanged intent; timer parsing is not implemented |
| Input/guard/approval | Local safe guidance; no automatic financial replay; guard rejection retires its attempt; permanent business references stay with the owning workflow |
| Auth/session | UNAUTHENTICATED / SESSION_INVALID / TENANT_MISMATCH request authority purge; MFA preserves unchanged intent |
| Hidden/unavailable resource | FORBIDDEN / RESOURCE_NOT_FOUND / TENANT_NOT_FOUND request removal of cached resource detail; uniform not-found copy reveals no foreign facts |
| Feature unavailable | FEATURE_DISABLED requests effective-feature invalidation/refetch; no local grant or toggle override |
| Validation | Only owning form's explicit allowlisted field names receive generic inline errors; upstream field detail is discarded |
| Internal/unknown failure | Generic non-replaying guidance; only bounded correlation label allowed in support detail |

`mapProblem` returns cache-effect/recovery instructions; it does not perform I/O or purge by itself. The owning adapter must execute the indicated purge/invalidation and route conflict/MFA/processing/definitive outcomes to the correct intent method. Telemetry must contain correlation ID only, never the raw problem, DTO, payload, keys, versions, private references or financial fields. Copy is local English source-consistent wording; production keyed localization remains a shared-utils integration obligation. The support ID filter is format validation, not proof that a backend producer redacted it.

## Field/action/projection worksheet and owned gaps

| Screen fields/actions | Current provenance/interface | Gap, owner and disabled behavior |
| --- | --- | --- |
| Intent status; confirm/retry/cancel/edit | `IntentSnapshot` / methods, local interaction state | U004-G01: api/03–06 + frontend owners must ratify each real action, DTO, exact permission, feature/policy and final-state discriminator; all live mutations disabled |
| Internal resource/assignment/reason versions | `ResourceEntry.versions`, captured by `submit` | U004-G02: E2/API owner must ratify exact per-action field names and where assignment/reason/resource versions apply; generic VersionSet is not a real DTO |
| Catalog error and correlation support detail | api/09 complete map; safe problem object | U004-G03: E2/API owners supply generated constants/envelope validation, Retry-After parsing, per-form fields, exact cache invalidation scope and permission-removal wiring; no live response consumed |
| Last successful fetch; loading/empty/stale/offline | `fetchedAt`, stale/reachable flags, FX01–FX08 | U004-G04: frontend/API owners supply read adapters, TTL/monotonic age, initial bootstrap and explicit authoritative recovery; gallery timestamps are fixtures |
| Effective-feature projection | frontend/08 CHG-0005 says server bootstrap/sync state owns it | U004-G05: E2/API/domain28 owners supply exact projection and feature_changed resource envelope; no guessed keys, switches or local authorization |
| Immutable artifact revision/cursor | api/02 §8 integer revision, lineage-scoped opaque cursor; cache key model | U004-G06: reporting/API owners ratify actual per-app statement DTO, day/kind/lineage visibility, page completeness, digest tool and notice chain; no authenticated statement read/download |
| Continue MFA | Intent controller continuation only | U004-G07: E2 identity owner supplies actual session-bound successful step-up evidence, response schema and revocation behavior; no simulated authentication success |
| Realtime invalidation and state labels | frontend/06 + domains/17 subset | U004-G08: E5/domain17 owns complete event registry/schema/permission parity; sync route/DTO/scopes and actual transport remain gated; iframe has no broadcast integration |
| Role visibility for both galleries | Audience is frontend teams; no product permission inferred | U004-G09: frontend/02–05 + security/03/13 must close per-action actor/permission mapping in root inventory before reuse in a live screen |

U0.04 is not backend integration-ready merely because these contracts compile. No assumption in this worksheet closes a source allocation in the root exhaustive screen inventory.

## Acceptance evidence and execution history

| Scenario | Actual result | Remaining work |
| --- | --- | --- |
| U0.04-AC01 | PASS bounded unit fixture: current versions at first submit, unchanged retry/MFA key, duplicate lock, changed input, guard key retirement vs permanent reference | Network header and real MFA/backend verification NOT_RUN |
| U0.04-AC02 | PASS bounded unit fixture: conflict invalidates, blocks replay, requires fresh authority and explicit new confirmation | Actual automatic read/refetch adapter and backend conflict NOT_RUN |
| U0.04-AC03 | PASS bounded unit fixture: null preserved, pinned pages cannot be patched, separate revision/cursor/lineage, latest notice cannot downgrade | Real statements, digest/paging/revision correction ingestion NOT_RUN |
| U0.04-AC04 | PARTIAL: 4 authority-reset cases, old read/submission rejection, per-app ticket rejection, bounded copies and all-code mapping pass | Every named screen's initial/empty/error/permission/API-loss/recovery journey and browser storage scan remain root/integration work |
| U0.04-AC05 | NOT_RUN by helper | Root browser/keyboard evidence and actual screen-reader/mobile/tablet/desktop/copy-expansion matrix must be linked separately |

Actual commands in `C:/Users/Kidus/Documents/ChatGPT/Lapay/frontend`, Windows PowerShell, shared local checkout without accepted HEAD baseline:

- Initial `npm test -- --run tests/state-contracts.test.ts`: 21 passed, exit 0, 2026-09-09 00:51 local; early helper snapshot, superseded by final run.
- Initial `npm run typecheck`: exit 0; early snapshot, superseded by final run.
- Final `npm test -- --run tests/state-contracts.test.ts`: 21 passed, 1 file, exit 0, 2026-09-09 00:58:52 local, 369ms; `STATE-CONTRACT-TESTS.log`.
- Final `npm run typecheck`: exit 0; `STATE-CONTRACT-TYPECHECK.log`. Root runtime uses Vitest 5.0.0 and TypeScript 5.9.3. Full app build/browser evidence belongs to root and is not claimed by these logs.

No failed helper unit/type check occurred. An initial broad file search used an unsupported wildcard path and produced an rg error/truncation; discovery was narrowed to accepted baseline paths. Large combined source reads were truncated; focused owner reads were repeated. Source review in this helper is scoped to the sections above, not an assertion that every full spec, Kit governance file or root U0 source allocation was inspected.

| Change ID | Trigger / before → after | Tests / review |
| --- | --- | --- |
| S2A-U004-C01 | Delegated source preparation; absent helper package → authority/intent/error/statement/realtime pure fixtures and 21 tests | Initial unit tests and typecheck passed; no B review yet |
| S2A-U004-C02 | Root relayed B's proactive warning; explicitly tested PROCESSING_IN_PROGRESS separately from stale conflicts and permanent identity separately from request key | Both branches covered in initial 21 tests; warning is not independent acceptance |
| S2A-U004-C03 | Self-inspection of api/02 §8 positive integer revisions and no downgrade rule; opaque revision labels → numeric positive revisions, latest-notice downgrade protection, disposal guard; realtime reset clears overflow marker | Final 21 tests/typecheck passed; not a B finding |

No independent review report has been received in this helper. Root must include exact snapshot plus this document in its S2A review request; B retains sole ownership of its report. Next action: root consumes the exports in the two developer galleries, checks rendering/keyboard behavior, creates immutable request/hash snapshot, and sends S2B the bounded package with all U004-G01–G09 gaps open. After any confirmed finding, append repair/retest history rather than rewriting the prior record.

## Frozen source identities

Paths below are relative to `implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/` unless marked planning. Hashes are SHA-256 of actual bytes inspected on 2026-09-08T21:58Z. Hashing a file does not claim whole-file semantic coverage.

| Source | SHA-256 |
| --- | --- |
| 00-README-DOCUMENTATION-INDEX.md | bf5702bedc80050efea8d5389b91cc3f76fa4bda9b0650ec0b5d974281d6d364 |
| spec/agent_payment_platform_authoritative_v4_4_Final.md | 8e0fb04cf37f82dd162fec7af227d3d42d266353ed4eca4024839c40e36f9a54 |
| spec/ERRATA-V4.4.md | 91c22d6165415c17a5fae8c2a7af5b5536b0fb8fa19c7093e6b71a9186dbd078 |
| frontend/01-FRONTEND-ARCHITECTURE.md | dc1fcec44f9d36a6fd2d7b7fb1b8625e9aa0d82af2203996edac001fef1b0489 |
| frontend/06-REALTIME-UI-AND-NOTIFICATIONS.md | 9b7cabf4cc6c96f2ac1bbbae3f9aa927646b705e9249b51b6a171b865aacde8c |
| frontend/08-FRONTEND-STATE-MANAGEMENT.md | bd7b9d3ff37c8d349ca039c741aff17b532d92c564a57b3ad40c558e5d80f11a |
| frontend/09-FRONTEND-SECURITY.md | 75f4abbcb115671d28ec82a451b674419dd82a8987d3555857c08b0991450414 |
| api/02-PROVIDER-PUBLIC-API.md | 3fc0ab0b2fb103033d8ec43c3f3fc94caeab1b580f29fe834fa4057b57170163 |
| api/08-IDEMPOTENCY-STANDARD.md | b5e4644a16ed65599ee4d43b414cd7ff08b7c7658ea16230424bed58077321c6 |
| api/09-ERROR-CATALOG.md | a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557 |
| security/03-IAM-RBAC-SECURITY.md | 7d5ee238b500964945ea5479f544eb1628cfb931b2b66371f772dabe318ad6c4 |
| security/04-MULTI-TENANT-ISOLATION.md | 49bb46f5ae640583e8e3030d95bf7ea55a8bd897de5828760a77df415cdb775f |
| backend/08-AUTHENTICATION-AUTHORIZATION.md | e9c6989c0fdf3e0860608dad065cf9167a24665797c5bf2e4511bb3ce12f0b70 |
| domains/17-REALTIME-NOTIFICATIONS.md | 187586f5814bfcae74a9328ecfaea733248618021d446236c55ffa2d3137139c |
| planning: implementation-playbook-1.0.0/ui/U00/README.md | 0c0afb022a9869b245e3d4706b887190552996f2fea1e076dab00349d66537ec |
| planning: implementation-playbook-1.0.0/ui/U00/U0.04/README.md | e6bf070ef1b1d7266351384c9b025492b0e464f48e88200d4dbc25fb43b9897d |
| planning: implementation-playbook-1.0.0/ui/U00/U0.04/PROMPT.md | 072b0d36694a99686693474edd17cfe4c58dd246c6fe37b47d73a7ff520ff470 |
| planning: claude-codex-stage-kit-1.0.0/ui/U00/U0.04/CODEX-IMPLEMENTATION-PROMPT.md | 950af71d5f80e8c6906cce4f2e52c41c9b6c657d503628ab7dcb8de085f1edf9 |
| planning: initial claude-codex-stage-kit-1.0.0/ui/U00/U0.04/SESSION-HANDOFF.md | 27c6db1748d0c5264f50c0b03b180863f4b6c02a4db7afeb236db03c50d42426 |

## Helper code/test snapshot

These exact files were stable at helper handoff; root must hash this document itself in its immutable review manifest.

| File | SHA-256 |
| --- | --- |
| delivery/ui/U00/U0.04/STATE-CONTRACT-TESTS.log | beca170204c53e8e018e1ea14bfaa40e2aacb80e887a9c5f7d8514f46eaafa04 |
| delivery/ui/U00/U0.04/STATE-CONTRACT-TYPECHECK.log | 810039cd406b7a982af8ea19f82582bcbf4531181db88c388a16743360e16bfe |
| frontend/packages/api-client/src/authority.ts | cf1bfd95d3b0220df4b83a3fb6c98a67d0209949a75327310c3b89e612b17642 |
| frontend/packages/api-client/src/errors.ts | 1e652cf826647f48cf7d8fd38eb3eecd677ddfc2745bb8785ec2faa08dfc9a5c |
| frontend/packages/api-client/src/fixtures.ts | 73c74e1f4be4ca27b3eb9ef15ab1f2a56071fbb6ce86bff7d27076d4f34a92f5 |
| frontend/packages/api-client/src/index.ts | 79d89f0170844a5c96f66935f0c464dc38fb6aef065902bb72ccd18daf5a8ddc |
| frontend/packages/api-client/src/intent.ts | c30bf3e9e6e4134a755b6112fb0725b056934999dde88c2b922d5db62d4ca164 |
| frontend/packages/api-client/src/statements.ts | 86da08ac5bb95f1d5c2623ebe63562cd0bbd7b62a85e718424ade539bd70d26c |
| frontend/packages/realtime-client/src/index.ts | e10cdcb52ed5b26481a06021afeeb1f01448fd13465897863731b40a13049859 |
| frontend/tests/state-contracts.test.ts | d5982fad27474f25196b587fbb9cfdd5ae94fa782a4008650c4e498e02c9ef98 |


## REQ003 integration obligation

U0.04: pure state-helper source and 21 dedicated tests remain unchanged; all 26 units pass. Dynamic affirmation is repaired at the shared component boundary. Binding a real server intent/preview/authority identity to that boundary is still an integration obligation; generic pure fixtures are not generated contracts. The new reviewedContextId contract is documented in U0.02/DESIGN-SYSTEM.md and the repair execution. A changed amount/recipient still terminates the owner intent and requires a fresh preview; resetting the checkbox alone does not execute those server-state operations. B retest remains pending.
