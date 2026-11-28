# Lalapay interactive demo

A fictional-data prototype based on the Lalapay documentation in the parent workspace.

## Explore

The app opens on the tenant dashboard. Use the header to switch between Tenant backoffice, Agent portal, Player checkout and Platform admin. Demo studio has 23 prepared scenarios and the complete screen inventory.

- **Deposit:** Player checkout → method → amount → review → assigned account → sample reference → submit → assigned agent view → confirm amount → simulate provider success → receipt and ledger.
- **Withdrawal:** Player checkout → method → amount/destination → review → simulate balance hold → agent starts processing → payout reference → simulate provider success. Cancellation, redirection, provider recovery and frozen review have separate branches.
- **Independent review:** Propose as Sara, open Approvals, switch to Dawit, enter demo MFA `123456`, approve, then open the payment and simulate provider finality.
- **Funding:** Request from Agent portal. In Backoffice Funding requests, claim review as Sara, switch to Dawit, approve with demo MFA, then execute. Only execution changes float.
- **Transfer:** Agent portal as Hana → Float transfers → direct child → amount/note → review → demo MFA → confirm. Both ledger legs use one reference.
- **API credentials:** Backoffice → API credentials → Generate API key → choose capabilities and expiry → reason/demo MFA → copy the one-time signing secret → run a local signed-request test. Rotation, replacement, overlap expiry and revocation are supported. Production issuance remains certification-gated.
- **Support:** Backoffice → Support lookup → search a tenant-scoped DP-/WD-/MD-/player/agent reference → open the immutable timeline → reveal masked fields with an audit event → append an internal case note. Agent portal → Support shows the tenant’s existing Telegram contact; there is no in-product player-agent chat.

The tenant and agent views include payment queues/details, manual recovery, accounts, float ledger, funding, transfers, statements, risk, support, audit, presence, performance, configuration and administration. The platform includes tenants/onboarding, commercial source scenarios, method/provider catalogs, protected reasons, feature boundaries, technical checkout configuration, impersonation and health.

## Scope

- Fictional accounts, receipts, agents and money. No live financial connections.
- Shared state persists to this browser's localStorage. Reset demo restores samples. Different origins/browsers do not share state.
- Money uses integer minor units. Available float = balance − reserved deposits − locked confirmations.
- Provider responses, MFA, identity/role access, document verification, Telegram, health and billing sources are simulated. This is not a production authentication or payment backend.
- Secondary administration screens provide sample record editing/inspection, account versions or explicit policy gates; they do not implement every production policy in the normative specifications.
- Illustrative trend charts and historical statements are clearly labelled. Payment tables, balances and current-session totals use shared state.
- Paydrom remains uncertified/disabled; write-off and external recovery creation stay policy-gated.

## Run and validate

Requires Node 22.13+ (Node 24 supports the regression script's direct TypeScript imports).

```sh
npm install
npm run dev
node scripts/demo-checks.mjs
node scripts/api-checks.mjs
npx tsc --noEmit
npm run build
```

Validation: 30 payment/navigation checks and 11 API credential checks, TypeScript, production build and HTTP rendering. Browser interaction tests were not run.

Primary source: `app/page.tsx` (shell/dashboard), `app/journeys.tsx` (checkout/forms), `app/operations.tsx` (operations), `lib/demo-engine.ts` (state/money), `lib/demo-catalog.ts` (screen/scenario inventory), and `app/globals.css` (responsive styles).
