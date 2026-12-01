import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {OfflineSeedChecks} from '../apps/saas-admin/src/OfflineSeedChecks';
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
