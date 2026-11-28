# Sole-instance composition and cleanup contract preparation

Prepared 2026-09-09 UTC against immutable REQ030 (manifest SHA256 661141f14e1e32b16da148100451e516de7149920d4ba8b842bb872fa871aad2) while its three composition-profile files await independent review. REQ029's producer compatibility is accepted in its inert scope by S1B-REV-029. This separate work note proposes the next bounded integration contract. It changes no accepted or pending candidate code and grants no runtime authority.

The active source remains 2.1.0 and the active Playbook/Kit remains 1.0.1. The r3 owner and fixture contract remain NOT_ADOPTED. All G004-A/B/C, FX01–13, qualified, full-fixture, E0, UI and hosted gates remain open. Constructor implementation consuming REQ030 waits for its exact disposition; confirmed repairs take priority.

## 1. Identity and construction ownership

The next inert composition should hold one run registry, one producer journal, one run controller, one native controller and exactly four channel instances for its lifetime. It should expose bounded operations through one owner, with stable internal references to the six journal sinks. It must not accept independently advanced controllers, replacement journals, replacement native slots or reconstructed channel state. This is an implementation direction for one trusted Python owner, not persistent exclusivity across processes, imports, privileged mutation or host restart.

Preparation output is public metadata. A caller can construct PreparedComposition directly, so neither its type, scope string nor fingerprint authenticates it. Any consuming constructor must validate the original typed declarations again with prepare_composition, retain those validated immutable declarations and associate the resulting metadata fingerprint with its internal graph. It must not trust deserialized dictionaries or a caller-supplied approval field. If a prepared fingerprint is supplied for comparison, mismatch must reject construction before a run is claimed. A matching fingerprint still proves only declaration agreement, not artifact contents, real process identity or approval.

Validate all declarations and dependency shapes before claiming a run. After any claim, a partial constructor failure must leave the owner terminal and preserve that registry's pending/seen identity; do not release or replace the registry to retry the same run. The implementation must record which objects were constructed without pretending an uncreated object was cleaned. No operational resource allocation belongs in the proposed inert constructor. A later operational constructor requires separately reviewed transactional acquisition and persistent ownership/reconciliation.

The default journal backend, phase effects and native adapter remain unavailable. There is no enable flag, credential input, material callback, backend auto-detection, filesystem creation or application entrypoint integration in this increment. Inert test dependencies may acknowledge metadata only. resolve, publish_material and every runtime/material constructor continue to deny regardless of those acknowledgments.

## 2. Stable bindings and serialized operations

All components use the same validated run/plane/contract/start/deadline/wall expiry and trusted clock inputs. The lifecycle and native journal sinks remain fixed to their respective producer families; each Channel uses only its registered principal's protocol sink. Producer attempt IDs, channel request IDs and the global journal ID retain their accepted separate meanings. Existing safe events and their pending/uncertain outcomes pass through the accepted strict union unchanged.

Every native/channel phase callback must observe the same run controller through the composition's failure latch. A failed latch exposes no grant, including the orderly TEARDOWN administration grant. It must not derive phase from a cached profile, a caller string or the native controller's last observed phase. Public operations must not hand callers the mutable Channel/controller/journal objects or resettable counters as an alternative path around the composition boundary. Python access conventions are not a sandbox or protection from trusted-process tampering.

Current components have different locking behavior: lifecycle/native methods hold their own locks while invoking effects, clocks or audit, journal notification happens after releasing the journal lock, and Channel has mutable request state without an internal lock. Directly wiring callbacks across these objects can therefore introduce cross-component lock cycles or reentry even though each component's isolated tests pass. An owner-level serialized dispatch boundary should acquire locks in a single reviewed order, reject recursive public operations and prevent concurrent calls on the same Channel. Do not claim thread safety solely because ProducerJournal has a lock.

A journal or Channel failure callback must only set a terminal failure latch and preserve a fixed safe reason while the invoking component may be busy. It must not synchronously call lifecycle.revoke, native.revoke or cleanup under an unknown producer lock. Once the outer operation unwinds, the owner drains that latch through idempotent local revocation of the existing graph. Any raised exception, a suppressed callback error or an uncertain return keeps the latch terminal. The invoking operation must never return an inert response or successful state transition after the latch is set. These are required integration properties, not guarantees already supplied by the existing separate classes.

An owner-level lock does not make a blocking callback or backend interruptible. Independent watchdog enforcement, actual descriptor shutdown and host-side expiry remain separate missing implementations. The note does not select a real threading, process or signal architecture for that watchdog.

## 3. Ordinary transitions and immediate revocation

Phase effects must check the native boundary at the correct side of a transition. Before leaving CERTIFICATE_ISSUE, the issuer family and lease must be retired; before leaving INITDB, initdb must be retired; entering later active phases requires the server family metadata to be RUNNING. Existing check_boundary reads the current phase, so a wrapper cannot assume it validates an arbitrary proposed next phase. Transition code must explicitly use the current/target pair and the sealed launch states, without changing original producer event meanings or inventing missing transition fields.

ROOT_READY, TLS_VERIFIED, PROVISION and TEST labels in inert tests remain simulated states. The future real effects must separately prove root custody, authenticated objects, certificate issuance, initdb, credential-free TLS probe and roles/session settings. A supplied metadata acknowledgment cannot replace those missing operations.

begin_teardown is the limited orderly administration path from PROVISION or TEST while original time bounds still permit it. Explicit revoke, audit failure, any critical component failure or expiry must latch immediate failure, deny all channels including db.provision, clear pending inert responses and revoke native publication/launch. No reconnect or fresh channel is allocated. A callback failure cannot leave an independently usable client or native component behind.

No cleanup attempt extends an expired grant or moves a failed run back to TEARDOWN. Failed/uncertain audit is terminal for the sole journal and all six sinks. Reconstructing a journal, replacing its backend, resetting counters or replaying a retained event cannot repair that run. Subsequent cleanup evidence through that failed sink cannot claim durable acknowledgment. The future persistent reconciler requires a separately reviewed evidence path that retains the original failure; it is absent here.

## 4. Cleanup coverage and completion boundary

The native controller's acknowledgment covers exactly its registered nine-resource metadata subset: three process families, three private leases, network, trust context and tmpfs. The composition profile adds one broker and four harness resource IDs. Those fourteen entries are a bound of the current metadata model, not the source's complete resource count and not proof that all actual residue is registered.

| Obligation | Current metadata or implementation | Required before whole-run destruction can be acknowledged |
|---|---|---|
| Three native families and leases | NativePlan identity declarations; inert family-before-lease removal observations | Actual immutable process/lineage and descriptor/file identities; verified family exit before lease removal, including partial launch/publication |
| Four harnesses and their database sessions | Catalog resource IDs and Principal declarations; Channel request state | Terminate each actual client/session context, revoke inherited/duplicated descriptors and verify exact registered absence; a closed Python Channel flag is insufficient |
| Broker/root/object store | Broker resource ID; unverified-record revocation; root crypto unavailable | Actual broker ownership and root/child material lifetime, process/memory cleanup with honest assurance limits; deleting a metadata reference is insufficient |
| Network, namespaces and tmpfs | Native nine-resource subset includes network/tmpfs; namespace coverage remains incomplete | Verify all required actual IDs, owners and resolved paths; terminate sessions/processes before destroying their isolated resources; no pattern-based deletion |
| Public CA/client trust state | One native trust-context declaration | Remove every client trust mapping/context and retained public trust file as required; key deletion alone cannot revoke an existing trusted peer |
| Host residue and interrupted acquisition | No persistent resource/run registry or reconciler | Reconcile prior exact run records, partial creation, mounts/cores/swap/unexpected processes; remain pending on unknown identity, verification or removal failure |
| Audit and final receipt | Inert journal and producer outcomes; default backend unavailable | Preserve failures and exact removal evidence; actual required durability and independent assessment; never translate subset acknowledgment into DESTROYED |

The native cleanup routine has its own fixed removal order. An integration must ensure required harness/session termination happens before the native routine removes shared network/trust/tmpfs resources; merely appending five synthetic success receipts afterward is not a valid join. The broker is also the future sole audit writer and part of teardown, so its lifetime relative to final persisted evidence and independent watchdog/reconciler must be explicitly designed. This note does not invent a final broker receipt emitted after the writer has exited.

The next inert composition must keep whole-run destroy-and-verify unavailable until a distinct complete cleanup contract exists. It may exercise native subset cleanup and report that result plus outstanding obligations while the run stays CLEANUP_PENDING. It must not implement PhaseEffects.destroy_and_verify as a no-op or delegate it only to native.cleanup. Default unavailable dependencies must never yield DESTROYED. Inert success fixtures, if later used to test a complete metadata contract, must remain explicitly scoped to that contract and must never count as actual resource destruction.

Partial absence acknowledgments retain their exact identities and order. Any mismatch or uncertain deletion remains pending, blocks a new run in the same owner/registry and preserves the original failure. Completion of an inert subset does not clear those obligations or authorize restarting a native slot, resuming an old mount, reusing a run ID, root or CA.

## 5. Actual owner mapping and next review boundary

Mappings below were checked against the contents of r3 security/09, not inferred from section numbers. Owner SHA256: f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e. Contract SHA256: f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5.

| Owner section and actual subject | Constraint carried by this note |
|---|---|
| §7, Bounded local/CI PostgreSQL fixture contract | Original lifetime, one broker, fixed UID plan, isolated host controls; all remain proposed and unqualified |
| §8, Exact inventory-to-consumer bindings | One audited resolver; nine socket grants and three disjoint native grants; root stays internal |
| §9, Store, transport, audit and private lease custody | Per-message sender/custody, audit before release, terminal sink failure, lease retirement and no reconnect fallback |
| §9.1, Encrypted fixture objects and authenticated binding | Single root/counter ownership, no nonce reuse or unverified plaintext release; no crypto implemented by this wiring note |
| §9.2, Root bootstrap, audit and plaintext lifetime | Missing root/generation/crypto producers cannot be fabricated from phase acknowledgments |
| §9.3, Repeat resolution and distinct consumer launch profiles | Four persistent bounded channels and three separate native profiles; exact sealed identities and launch lifetime |
| §10, Bootstrap, TLS and role separation | Inert phase order must not be confused with actual bootstrap/TLS/role evidence |
| §11, Expiry, interruption and cleanup | Immediate revocation, exact resource registration, verified destruction, persistent recovery, independent watchdog and retained failure evidence |
| §12, Qualification phases and required evidence | Exact source/run approval and qualified identities before material; agent review and metadata tests do not close A/B/C or FX gates |

After REQ030's exact review, the next implementation review can cover only a disabled owner facade, stable graph bindings, serialized inert dispatch and terminal failure propagation. Required tests should exercise constructor rejection before claim, partial constructor failure, duplicate owner/run attempts within the same registry, all four channel identities, cross-component reentry and concurrency, before/after audit uncertainty, phase-boundary retirement, orderly admin versus immediate revoke, preserved event identities and native subset cleanup that cannot produce whole-run DESTROYED. Existing accepted components should remain unchanged unless a confirmed integration defect justifies a separately identified repair.

No implementation test was run for this note. Validation is limited to direct source/code inspection and frozen-input hash checks. No controller, registry, journal backend, private material, filesystem lease, native process/service, crypto, socket, container, database, actual fsync or resource removal was created or performed. No archive or unchanged full suite was repeated.
