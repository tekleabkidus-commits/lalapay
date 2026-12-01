import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {OfflineSeedChecks,OfflineCompanyFeature,OfflineCancellationReasons} from '../apps/saas-admin/src/OfflineSeedChecks';
import {OfflineAgentPanels} from '../apps/backoffice/src/OfflineAgentPanels';
import type {AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';

const producer = fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php', import.meta.url));
const read = (tenant:string, surface:string) => JSON.parse(execFileSync('php',[producer,tenant,surface],{encoding:'utf8'}));
const selected = 'DEMO-TENANT-001', cutoff = '2026-12-01T00:00:00Z';
const stamp = {operator:'local-company-reviewer',revision:'local-1',observedAt:cutoff};
const viewer = {...stamp,session:'offline-company-session',realm:'saas' as const,fresh:true,
  companyAccess:{...stamp,list:true,visible:[selected],profiles:[selected]},
  onboardingAccess:{...stamp,session:'offline-company-session',tenant:selected}};
const company = read('east','company');
const showChecks = (v:Parameters<typeof OfflineSeedChecks>[0]['viewer'], observation:unknown) =>
  renderToStaticMarkup(createElement(OfflineSeedChecks,{viewer:v,selected,observation}));
const tenant:AgentAdminContext = {realm:'tenant',current:true,tenant:selected,agent:'AG-EXAMPLE',staff:'local-reviewer',
  session:'offline-session',revision:1,asOf:cutoff,grants:['agents.view','deposits.view']};
const cap = (context:AgentAdminContext, observation:unknown, capDay='2026-11-30') =>
  renderToStaticMarkup(createElement(OfflineAgentPanels,{context,observation,capDay}));
const east = read('east','agent'), west = read('west','agent');
describe('offline onboarding evidence', () => {
  it('shows scoped seven-group owner results and keeps the tenant ceiling and activation unverified', () => {
    const markup = showChecks(viewer,company);
    expect(markup).toContain('Report checkpoint</dt><dd>Verified');
    expect(markup).toContain('Payment method adoption</dt><dd>Verified');
    expect(markup).toContain('Tenant permission ceiling</dt><dd>Unverified');
    expect(markup).toContain('Activation readiness remains unverified');
    expect(read('west','company').seedChecks.ReportCheckpoint).toBe('Absent');
  });
  it('requires a separately bound onboarding policy and company access', () => {
    for (const changed of [{onboardingAccess:undefined},{fresh:false},{onboardingAccess:{...viewer.onboardingAccess,tenant:'other'}},
      {onboardingAccess:{...viewer.onboardingAccess,revision:'other'}},{companyAccess:{...viewer.companyAccess,profiles:[]}}]) {
      expect(showChecks({...viewer,...changed},company)).toBe('');
    }
    expect(showChecks(viewer,read('west','company'))).toBe('');
    expect(showChecks(viewer,{...company,seedChecks:{...company.seedChecks,GrantBoundary:'Verified'}})).toContain('evidence unavailable');
    expect(showChecks(viewer,{...company,seedChecks:{}})).toContain('evidence unavailable');
  });
});
describe('historical deposit consumption on the staff account', () => {
  it('uses the persisted historical window and assignment while rejecting another tenant’s historical settings identity', () => {
    expect(cap(tenant,east)).toContain('Retained amount</dt><dd>10.00 ETB');
    expect(cap({...tenant,tenant:'DEMO-TENANT-002'},west)).toContain('Historical consumption unavailable');
    expect(cap(tenant,west)).not.toContain('Retained amount');
  });
  it('requires the same day, valid amount/count and both independently supplied display grants', () => {
    expect(cap(tenant,east,'2026-11-29')).toContain('Historical consumption unavailable');
    for (const grants of [[],['agents.view'],['deposits.view']]) expect(cap({...tenant,grants},east)).not.toContain('Retained amount');
    expect(cap(tenant,{...east,historicalDepositCap:{...east.historicalDepositCap,assignmentCount:-1}})).toContain('Historical consumption unavailable');
  });
});

describe('independently authorized feature and assignment observations', () => {
  const permit = {...viewer.onboardingAccess,grant:'saas.feature_boundaries.manage' as const};
  const feature = (v:Parameters<typeof OfflineCompanyFeature>[0]['viewer'], read:unknown) =>
    renderToStaticMarkup(createElement(OfflineCompanyFeature,{viewer:v,selected,observation:read}));
  it('joins the catalog boundary, saved toggle and effective cancellation state without granting an action', () => {
    const granted = {...viewer,featureAccess:permit};
    expect(feature(granted,company)).toContain('Effective setting</dt><dd>On');
    expect(feature(viewer,company)).toBe('');
    expect(feature({...granted,featureAccess:{...permit,session:'else'}},company)).toBe('');
    expect(feature(granted,{...company,withdrawalCancelFeature:{effective:true,enableable:false,configured:true}})).toContain('unavailable');
    expect(feature(granted,read('west','company'))).toBe('');
    expect(feature(granted,company)).not.toMatch(/<button|<form|cancellable/);
  });
  it('shows tenant settings for both funding directions without deriving a permission to submit', () => {
    const granted={...viewer,featureAccess:permit};
    const html=feature(granted,company);
    expect(html).toContain('Top-up requests</dt><dd>Enableable · Enabled');
    expect(html).toContain('Cash-out requests</dt><dd>Enableable · Disabled');
    expect(html).not.toMatch(/Submit a request|FR-01|<button/);
    expect(feature(viewer,company)).not.toContain('Agent funding');
    expect(feature(granted,{...company,fundingConfiguration:{topup:{enableable:'yes',configured:true},cashout:{}}})).toContain('Funding configuration unavailable');
    const west='DEMO-TENANT-002', operator={...granted,companyAccess:{...granted.companyAccess,visible:[west],profiles:[west]},
      featureAccess:{...permit,tenant:west}};
    const westMarkup=renderToStaticMarkup(createElement(OfflineCompanyFeature,{viewer:operator,selected:west,observation:read('west','company')}));
    expect(westMarkup).toContain('Cash-out entry requires an enableable top-up boundary.');
  });
  it('staff needs the selected agent and pending-work grant, feature setting uses its own grant', () => {
    const all = {...tenant,grants:['agents.view','deposits.view_pending','settings.features.edit']};
    const markup = cap(all,east);
    expect(markup).toContain('DP-01M2QJ2WP00000000000000001');
    expect(markup).toContain('Player withdrawal cancellation feature</dt><dd>Effective');
    expect(markup).not.toContain('987.50');
    expect(cap({...all,grants:['agents.view']},east)).not.toMatch(/DP-01M2|Player withdrawal cancellation feature/);
    const malformed = {...east,pendingDeposits:[...east.pendingDeposits,...east.pendingDeposits]};
    expect(cap(all,malformed)).toContain('Assignment data unavailable');
    expect(cap(all,{...east,pendingDeposits:[{...east.pendingDeposits[0],assignedAt:'2030-12-01T00:00:00Z'}]})).not.toContain('DP-01M2');
  });
});

describe('protected cancellation reason versions', () => {
  it('reads the selected company’s two protected versions under an independent permit', () => {
    const west = 'DEMO-TENANT-002';
    const westViewer = {...viewer,companyAccess:{...viewer.companyAccess,visible:[west],profiles:[west]},
      reasonAccess:{...viewer.onboardingAccess,tenant:west,grant:'saas.protected_reasons.manage' as const}};
    const data = read('west','company');
    const show = (scope:Parameters<typeof OfflineCancellationReasons>[0]['viewer'], item:unknown) =>
      renderToStaticMarkup(createElement(OfflineCancellationReasons,{viewer:scope,selected:west,observation:item}));
    expect(show(westViewer,data)).toContain('Verified version 3');
    expect(show(westViewer,data)).toContain('Verified version 2');
    expect(show({...westViewer,reasonAccess:undefined},data)).toBe('');
    expect(show({...westViewer,reasonAccess:{...westViewer.reasonAccess,tenant:selected}},data)).toBe('');
    expect(show(westViewer,company)).toBe('');
    expect(show(westViewer,{...data,cancellationReasonVersions:{...data.cancellationReasonVersions,PLAYER_CANCELLED_SYSTEM:-1}})).toBe('');
    expect(show(westViewer,data)).not.toMatch(/WD-|agent_confirmed_unpaid|<button|<input/);
  });
});
