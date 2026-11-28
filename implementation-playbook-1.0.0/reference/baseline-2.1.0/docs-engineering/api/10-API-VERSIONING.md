---
doc_id: api/10
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# API 10 — API VERSIONING
## Version strategy, compatibility rules, and deprecation lifecycle across the six surfaces

**Classification:** NORMATIVE. Owns version/compatibility policy for all APIs, event schemas, and the client tolerance rules. Schema evolution twin: `database/11` (the same TOLERATE-before-ENABLE philosophy applied to contracts).
**Source requirements:** Spec §29.15 (evolution philosophy), §11A.4 (event schema_version); `api/01 §9` toolchain.

---

## 1. Purpose

Let contracts evolve continuously without breaking: the first-party apps (which deploy in step but overlap during rollouts), the provider integrations (which upgrade on *their* schedule), and the event consumers.

## 2. Version scheme (normative)

Path major versions per surface (`/v1/…`); majors are rare, reserved for incompatible re-shapes. Everything else evolves **within** a major under the compatibility rules below. Internal surface is unversioned (co-deployed). Event envelopes carry `schema_version` per event_type (`domains/17 §3`) with the same additive rules.

## 3. Compatibility rules within a major (normative)

**Always allowed (additive):** new endpoints; new optional request fields; new response fields; new enum values *on fields documented as open sets* (statuses are open sets by decree — see §4); new error codes (clients must default-handle unknown codes as their HTTP class); relaxed validations.
**Never within a major (breaking):** removing/renaming fields or endpoints; type changes; tightening validation on existing inputs; changing semantics of an existing field; making optional required; changing an error code's meaning.
Breaking needs: new major, or (preferred) additive parallel field/endpoint + deprecation lifecycle (§5).

## 4. Client tolerance obligations (normative — the contract's other half)

All clients (first-party apps, provider integrators via published guide) MUST: ignore unknown response fields; render unknown status/enum values safely with no actions (the TOLERATE posture — `database/11 §5.2` reaching the wire); switch on error `code` with HTTP-class fallback for unknown codes; treat event streams per `domains/17 §5` (dedupe, version-compare, unknown event_type ignored). First-party enforcement: generated-client types model open enums; contract tests inject unknown values (`qa/03` fixtures). Provider-facing: tolerance rules are certification items (`domains/19 §9` guide addendum).

## 5. Deprecation lifecycle

Announce (changelog + `Deprecation`/`Sunset` headers on affected endpoints/fields) → overlap window (both shapes served; telemetry on old-shape usage per credential/app-version) → contract removal only at zero-usage or window end with direct integrator notice. First-party overlap minimum: one full release (mirrors CONTRACT lag); provider surface: contractual notice period (config; default 90 days). Removals are CONTRACT-classed changes requiring the usage-telemetry check — the same discipline as schema CONTRACT (`database/11 §3`).

## 6. Rollout interplay

During app rollouts, N and N−1 clients coexist against one API: therefore server changes ship additive-first always, and the frontend's minimum-version kill-switch (`frontend/07 §8`) exists for the rare emergency where old clients must be forced off — never as routine versioning.

## 7. OpenAPI governance

Each surface's OpenAPI is the versioned source (`api/01 §9`); CI diff-classifies every change (additive/breaking) against these rules — a breaking diff without a major bump or deprecation record fails the pipeline; changelogs generate from classified diffs.

## 8. Tests / acceptance criteria

Diff-classifier fixtures (each §3 rule as allowed/blocked case); unknown-value tolerance suites in all first-party clients; deprecation-header presence tests; old-shape telemetry wiring test. Acceptance: zero unclassified contract changes merge; provider guide documents §4 obligations verbatim.

## 9. Dependencies

`api/01–09`, `database/11`, `domains/17/19`, `frontend/07/08`, `qa/03/08`.

## 10. Release 2.0 reconciliation contract migration

The source library is a documentation baseline, not evidence of any deployed client. The new stable-snapshot/correction semantics are published at `/v2/transactions`, `/v2/statements/{day}` and `/v2/statement-notices` per `api/02`; ordinary `/v1/checkout-sessions`, `/v1/transactions/{public_ref}` and existing callback/status surfaces remain unchanged. OpenAPI path servers and examples must reflect the actual major for each operation.

The formerly proposed v1 reconciliation list/statement surfaces are not enabled for a new installation under this release. If an installation already serves them, inventory consumers and complete the normal §5 notice/overlap/migration process with an explicitly certified compatibility adapter; do not abruptly disable a live contract based on this document. The old unsafe midnight/G guarantee must not be advertised. V2 certification covers immutable rows, revision-bound paging, historical windows and replacement notice processing. The closed boolean is retained as a convenience alias where v2 defines it; lifecycle state/revision remains authoritative. New debt and transfer endpoints are additive first-party v1 endpoints, separate from this provider reconciliation migration.
