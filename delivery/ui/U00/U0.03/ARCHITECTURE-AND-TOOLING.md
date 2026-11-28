# U0.03 four-app preparation and E0 command contract

Record S2A-U003-ARCH-001, 2026-09-08 UTC. Implementation root `C:/Users/Kidus/Documents/ChatGPT/Lapay/frontend`. No HEAD exists in the shared repository at initial inspection; no commit or worktree baseline is claimed. Shared root CI belongs to S1A. This document covers local source preparation only.

## Boundaries and artifacts

| App / U0.03 screen | Source auth realm | Build command inside frontend | Local artifact review port | Deployment owner requirement |
|---|---|---|---|---|
| agent-portal / SC01 | auth:agent | npm run build --workspace=@lalapay/agent-portal | 4310 | app.{platform}, deny framing; agent-only PWA later |
| backoffice / SC02 | auth:tenant_user | npm run build --workspace=@lalapay/backoffice | 4311 | office.{tenant-domain}, deny framing |
| saas-admin / SC03 | auth:saas_user | npm run build --workspace=@lalapay/saas-admin | 4312 | admin.{platform}, deny framing |
| iframe-checkout / SC04 | session token, no staff/agent cookies | npm run build --workspace=@lalapay/iframe-checkout | 4313 | checkout.{platform}, tenant/session-derived frame allowlist |

Four `dist/` directories have separate index pages and content-hashed assets. Shared packages: `design-system` for primitives, `api-client` for provisional pure state/error/intent contracts, `realtime-client` for reconciliation fixtures, and `shared-utils` for exact display/date/URL/i18n helpers. There is no shared credential/session singleton, role selector, auth client, raw fetch or service worker. Sharing source utilities does not share an application runtime.

Each local entry is explicitly a foundation review screen. All identity, tenant branding, feature projection, permitted product navigation and support URLs require ratified owner DTOs before real shell bootstrap. The iframe intentionally has only checkout loading/ended/offline/unavailable fixtures and never imports dashboard pages or another app's auth. Product routes from frontend/02–05 remain in the inventory; local review anchors do not invent API routes.

## Tooling choice and commands

Observed Node 24.14.1, npm 11.11.0, Windows host. Pinned React/DOM 19.2.8, Vite 8.2.2, TypeScript 5.9.3, Vitest 5.0.0, Playwright 1.63.0 and axe-core/playwright 4.13.0. Version queries were made against npm on this run. Vite runtime prerequisites checked against its [official guide](https://vite.dev/guide/); browser axe setup follows [Playwright's documentation](https://playwright.dev/docs/accessibility-testing). This is an S2A implementation proposal awaiting E0 integration, not an adopted global toolchain decision.

TypeScript 7.0.2 was initially installed but could not resolve its native Windows compiler package and did not expose the JavaScript compiler AST API used by the boundary checker. S2A-FIX-001 pins 5.9.3 and preserves the initial failed log. S2A-FIX-002 writes generated HTML as UTF-8 after the first Vite build rejected Windows-encoded bytes. The first npm install failed ECONNRESET; a maxsockets=2 retry completed. No install scripts were enabled.

Run `npm ci --ignore-scripts`, then `npm run typecheck`, `npm run check:boundaries`, `npm test`, `npm run build`, `npm run check:artifacts`, `node tools/verify-independence.mjs`, `npm run test:browser`, and `npm audit --ignore-scripts --audit-level=high`. `python tools/run-verification.py` records these actual checks and input hashes. Windows browser tests use installed Edge; non-Windows uses Playwright Chromium (install with `npx playwright install --with-deps chromium`). This platform branch selects only the test browser; it does not change product behavior.

For a local browser after building: `node tools/serve-artifacts.mjs agent-portal 4310` (likewise other app names/ports). The verification server is local-only and serves strict script/style CSP, no-referrer, no-sniff and immutable asset caching. Staff/agent apps also send XFO DENY. Checkout currently denies all framing because no tenant/session allowlist has been ratified; this fail-closed development posture is NOT evidence of working authorized embedding. Production hostnames, policy injection, CSP telemetry and actual deployment headers remain infrastructure/E2/E9 gates.

## Acceptance evidence boundaries

U0.03-AC01: AST import checks plus prohibited-pattern scan; later independent negative-import test still required if not in current verification report. No live credential behavior exists to certify. AC02: isolated backoffice text change must change its output while a checkout rebuild remains byte-identical. AC03: the isolated script retains vN asset bytes and builds differing vN+1 bytes; this proves the local artifact fixture, not an old real payment session finishing across a deployment. Session lifetime, retention duration, hosted cleanup and compatibility integration remain unverified.

The checkout gzip size is measured, but a normative numeric release budget has not been located/ratified. UIGAP-U0-003 belongs to frontend performance/infrastructure owner; it requires an explicit limit and CI policy before acceptance. No arbitrary size number is treated as authority. Generated error/event constant drift checks await the owning backend contracts. Root CI, E0 toolchain acceptance and actual deployment integration remain OPEN.
