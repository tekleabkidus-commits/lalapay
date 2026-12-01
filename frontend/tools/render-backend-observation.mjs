import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {createServer} from 'vite';

const tenant = process.argv[2] ?? 'east';
if (!['east', 'west'].includes(tenant)) throw new Error('Expected east or west.');
const surface = process.argv[3] ?? 'agent';
const titles = {agent:'Tenant Backoffice · Agent profile',company:'SaaS Administration · Company profile',
  self:'Agent Portal · Own account','player-deposit':'Player Checkout · Deposit','player-withdrawal':'Player Checkout · Withdrawal'};
if (!Object.hasOwn(titles,surface)) throw new Error('Unknown offline observation surface.');
const example = process.argv[4] ?? 'status';
const withdrawalExample = ['held','paid','claimed','cancelled-agent','cancelled-player','cancelled-destination','refunded-agent','restoration','recovery','exception','lapsed-unpaid'].includes(example);
const fundingExample = ['submitted-pending','dual-pending','dual-approved','dual-executed','expired-approval','rejected-quarantine',
  'withdrawn','single-executed','permitted-absent','expired-file','rejected-resubmittable'].some(scenario=>example === 'funding-'+scenario);
if (!(fundingExample && ['agent','self'].includes(surface)) && !(withdrawalExample && ['agent','self','player-withdrawal'].includes(surface)) && example !== 'status' && !(surface === 'player-deposit' && ['receipt','submitted','expired','not-found'].includes(example))) throw new Error('Unknown read example.');
const selected = tenant === 'east' ? 'DEMO-TENANT-001' : 'DEMO-TENANT-002';
const producer = fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php', import.meta.url));
const observation = JSON.parse(execFileSync('php', [producer, tenant, surface, example], {encoding: 'utf8'}));

// This viewer is a local test input independent of the producer. Its grants only exercise display paths.
const context = {tenant:selected, agent: 'AG-EXAMPLE', staff: 'local-reviewer', session: 'offline-session', revision: 1,
  asOf: '2026-12-01T00:00:00Z', realm: 'tenant', current: true,
  grants: ['agents.view', 'settings.financial.view', 'agent_payment_accounts.view', 'agents.view_balance', 'float_transfers.view', 'integrations.logs.view', 'deposits.view','deposits.view_pending','settings.features.edit']};
const root = fileURLToPath(new URL('../', import.meta.url));
const vite = await createServer({root, configFile: false, appType: 'custom', logLevel: 'error',
  server: {middlewareMode: true, hmr: false, watch: null}});
try {
  let content;
  if (fundingExample) {
    const staff=surface === 'agent';
    const viewer={realm:staff?'tenant':'agent',current:true,tenant:tenant==='east'?'DEMO-FUNDING-007':'DEMO-FUNDING-008',
      agent:'AG-FUNDING-021',reference:'FR-01K00000000000000000000001',session:'local-'+tenant+'-'+surface+'-'+example,
      revision:1,asOf:'2026-09-01T12:08:00.000000Z',...(staff?{staff:'local-funding-reader',grants:['funding_requests.view']}:{})};
    const panel=staff ? (await vite.ssrLoadModule('/apps/backoffice/src/StaffFundingRequests.tsx')).StaffFundingRequests
      : (await vite.ssrLoadModule('/apps/agent-portal/src/FundingHistory.tsx')).FundingHistory;
    content=createElement('main',null,createElement('h1',null,staff?'Tenant Backoffice':'Agent Portal'),
      createElement(panel,{view:null,currentRequest:{viewer,observation}}));
  } else if (withdrawalExample && (surface === 'agent' || surface === 'self')) {
    const staff = surface === 'agent';
    const viewer = {realm:staff ? 'tenant' : 'agent',current:true,tenant:tenant === 'east' ? 'DEMO-WITHDRAWAL-007' : 'DEMO-WITHDRAWAL-008',
      agent:'AG-WITHDRAWAL-021',session:'local-'+tenant+'-'+surface+'-'+example,revision:1,asOf:'2026-09-01T12:08:00Z',
      ...(staff ? {staff:'local-withdrawal-reviewer',grants:['agents.view','withdrawals.view']} : {})};
    const panel = staff ? (await vite.ssrLoadModule('/apps/backoffice/src/OfflineAgentPanels.tsx')).OfflineStaffWithdrawal
      : (await vite.ssrLoadModule('/apps/agent-portal/src/OfflineOwnAccount.tsx')).OfflineOwnWithdrawal;
    content = createElement(panel,{viewer,observation});
  } else if (surface === 'company') {
    const {OfflineCompanyProfile} = await vite.ssrLoadModule('/apps/saas-admin/src/CompanyDirectory.tsx');
    const {OfflineSeedChecks,OfflineCompanyFeature,OfflineCancellationReasons} = await vite.ssrLoadModule('/apps/saas-admin/src/OfflineSeedChecks.tsx');
    const stamp = {operator:'local-company-reviewer', revision:'local-1', observedAt:context.asOf};
    const viewer = {...stamp, realm:'saas', session:'offline-company-session', fresh:true,
      companyAccess:{...stamp, list:true, visible:[selected], profiles:[selected]},
      onboardingAccess:{...stamp,session:'offline-company-session',tenant:selected},
      reasonAccess:{...stamp,session:'offline-company-session',tenant:selected,grant:'saas.protected_reasons.manage'},
      featureAccess:{...stamp,session:'offline-company-session',tenant:selected,grant:'saas.feature_boundaries.manage'}};
    content = createElement('main', null, createElement('h1', null, 'Offline company observation'),
      createElement('p', null, 'Synthetic records read from an isolated SQLite database.'),
      createElement(OfflineCompanyProfile, {viewer, selected, observation}),
      createElement(OfflineSeedChecks, {viewer, selected, observation}),
      createElement(OfflineCancellationReasons,{viewer,selected,observation}),
      createElement(OfflineCompanyFeature, {viewer,selected,observation}));
  } else if (surface.startsWith('player-')) {
    const {OfflineCheckout} = await vite.ssrLoadModule('/apps/iframe-checkout/src/OfflineCheckout.tsx');
    const viewer = {realm:'player',current:true,tenant:withdrawalExample ? (tenant === 'east' ? 'DEMO-WITHDRAWAL-007' : 'DEMO-WITHDRAWAL-008') : selected,session:'local-'+tenant+'-'+surface+(example === 'status' ? '' : '-'+example),
      direction:surface === 'player-deposit' ? 'DEPOSIT' : 'WITHDRAWAL',revision:1,asOf:withdrawalExample ? '2026-09-01T12:08:00Z' : '2026-12-01T00:00:00Z'};
    content = createElement(OfflineCheckout, {viewer, observation});
  } else if (surface === 'self') {
    const {OfflineOwnAccount} = await vite.ssrLoadModule('/apps/agent-portal/src/OfflineOwnAccount.tsx');
    const viewer = {realm:'agent', current:true, tenant:selected, agent:'AG-EXAMPLE', account:'own-etb-account',
      session:'local-agent-session', revision:1, asOf:'2026-12-01T00:00:00Z'};
    content = createElement(OfflineOwnAccount, {viewer, observation});
  } else {
    const {OfflineAgentPanels} = await vite.ssrLoadModule('/apps/backoffice/src/OfflineAgentPanels.tsx');
    content = createElement(OfflineAgentPanels, {context, observation, capDay:'2026-11-30'});
  }
  const markup = renderToStaticMarkup(content);
  process.stdout.write('<!doctype html><html lang="en"><meta charset="utf-8"><title>' + (fundingExample ? (surface === 'agent' ? 'Tenant Backoffice · Funding requests' : 'Agent Portal · Funding request history') : titles[surface]) + '</title><body>'
    + markup + '</body></html>\n');
} finally {
  await vite.close();
}
