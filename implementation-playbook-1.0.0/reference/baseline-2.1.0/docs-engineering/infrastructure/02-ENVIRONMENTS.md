---
doc_id: infrastructure/02
doc_version: 2.0.0
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0007
supersedes: 1.0.0
---

# INFRASTRUCTURE 02 — ENVIRONMENTS
## The environment set, separation guarantees, promotion path, and configuration discipline

**Classification:** NORMATIVE for the environment inventory, separation rules, and promotion path. Pipeline stages that move artifacts between environments: `infrastructure/11`; secret handling per environment: `security/09`.
**Source requirements:** Spec §28 (sandbox/production separation), §37.3 (separate sandbox/production secrets), §48.3; `database/08 §3` (integration environments), `implementation/06–07`.

---

## 1. Environment inventory (normative)

| Env | Purpose | Data | Providers | Traffic |
|---|---|---|---|---|
| `local` | developer machines | synthetic seeds only | FakeProvider only | developer |
| `ci` | pipeline test runs | ephemeral per-run | FakeProvider only | none |
| `staging` | production-shape verification: chaos, load, game-days, release candidates | synthetic + anonymized-shape fixtures; **never production data copies** | FakeProvider + provider **sandbox** integrations | internal |
| `production` | real money | real | provider **production** integrations | real |

No other long-lived environments. Ephemeral preview environments (if the platform offers them — `VERIFY WITH CURRENT LARAVEL CLOUD DOCUMENTATION`, add as V11 to the `infrastructure/01 §3` register) are treated as `ci`-class: FakeProvider only, synthetic data, auto-expiring.

## 2. Separation guarantees (normative)

1. **Hard separation planes** between staging and production: separate database instances, Redis instances, buckets (`env` key segment, `backend/09 §4.3`), secret stores (Spec §37.3), Telegram bots, provider credentials, and callback URLs. Nothing is shared; no cross-plane network path is configured.
2. **Application-level tenanting is not environment separation.** The provider-integration `environment` column (`database/08 §3`) distinguishes SANDBOX/PRODUCTION *integrations inside production* for onboarding/certification flows (Spec §31); it never substitutes for the infrastructure planes above. A PRODUCTION-environment integration row can exist only in the production environment plane.
3. **Production data never leaves production.** Staging fixtures are generated (factories, `qa` fixture sets) — never restored production backups, however anonymized; the only production-data restore target is the DR-rehearsal environment defined in `infrastructure/09 §4`, which is access-controlled as production.
4. **Configuration parity:** staging runs the same topology shape (`infrastructure/01 §2`), queue classes, timeout classes (`database/01 §6`), and session-setting contract (`infrastructure/04 §1`) at reduced scale; deliberate divergences are listed in one parity-exceptions file reviewed at each release (an unlisted divergence found during incident review is a process defect).

## 3. Configuration discipline

Per-environment configuration = environment variables/secret-store refs consumed only through `config/` (DS-B14); no environment-conditional business logic in code (`if (production)` around financial behavior is a merge-blocker — behavior differences are config values with the same code path). Config changes to production follow change control: audited, four-eyes for financially relevant values (limits defaults, circuit thresholds, retention), and never bundled silently into unrelated deploys. A nightly config-drift job compares live values against the committed expected-config manifest per environment (`database/01 §17` pattern generalized).

## 4. Promotion path

```text
local → ci (every PR) → staging (release candidate) → production
```

Artifacts promote unchanged (`infrastructure/11 §1` pipeline); environment differences are configuration only. Gates: staging entry = green pipeline; production entry = `implementation/06` complete for first launch, `infrastructure/11 §2` sequencing for routine releases. Provider adapters additionally promote through their certification path: sandbox-certified in staging (Spec §44) before their production integration is enabled.

## 5. Tests / acceptance criteria

Separation probes in staging game-days: production secret refs unreachable from staging runtime; staging callback URL rejected by production webhook config; bucket `env` prefix isolation test (`backend/09 §11`). Parity check: automated diff of topology/queue/timeout config between staging and production against the parity-exceptions file. Drift job alerting verified with a seeded divergence. Acceptance: every `implementation/06 §5` environment item maps to a check here.

## 6. Dependencies

`infrastructure/01` (topology + V-register), `infrastructure/11` (promotion mechanics), `security/09` (per-env secrets), `backend/09` (env key segment), `database/08` (integration environment semantics), `implementation/06–07`.
