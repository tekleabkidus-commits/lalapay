import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {decodeOfflineObservation} from '@lalapay/api-client';
import {OfflineCompanyProfile} from '../apps/saas-admin/src/CompanyDirectory';
import {OfflineAgentPanels} from '../apps/backoffice/src/OfflineAgentPanels';
import type {AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';

const producer = fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php', import.meta.url));
const read = (tenant: string, surface = 'agent') => JSON.parse(execFileSync('php', [producer, tenant, surface], {encoding: 'utf8'}));
const viewer = (tenant: string): AgentAdminContext => ({realm: 'tenant', current: true,
  tenant:tenant === 'east' ? 'DEMO-TENANT-001' : 'DEMO-TENANT-002', agent: 'AG-EXAMPLE', staff: 'local-reviewer', session: 'offline-session', revision: 1, asOf: '2026-12-01T00:00:00Z',
  grants: ['agents.view', 'settings.financial.view', 'agent_payment_accounts.view', 'agents.view_balance', 'float_transfers.view', 'integrations.logs.view']});
const render = (context: AgentAdminContext, observation: unknown) =>
  renderToStaticMarkup(createElement(OfflineAgentPanels, {context, observation}));
const east = read('east'), west = read('west');

describe('isolated SQLite → owner reads → staff display', () => {
  it('uses persisted status, method, version, lineage and exact effective settings from each bound tenant', () => {
    const a = render(viewer('east'), east), b = render(viewer('west'), west);
    expect(a).toContain('AG-EAST-PARENT');
    expect(a).toContain('Suspended');
    expect(a).toContain('660 seconds');
    expect(a).toContain('61.01 ETB');
    expect(a).toContain('Pair arithmetic and linkage verified');
    expect(a).toContain('Ambiguous');
    expect(b).toContain('No recorded transfers');
    expect(b).toContain('Failure recorded in journal');
    expect(b).not.toContain('61.01 ETB');
    expect(a).toContain('BANK_TRANSFER · version 2');
    expect(b).toContain('Risk frozen');
    expect(b).toContain('420 seconds');
    expect(b).toContain('Top-level agent');
    expect(b).not.toMatch(/660 seconds|AG-EAST-PARENT|BANK_TRANSFER · version/);
    expect(a).not.toMatch(/<(?:button|input|form)\b|Highland Pay|••••|14400 seconds/);
  });
  it.each(['tenant','agent','staff','session','asOf','revision'] as const)('refuses a changed %s', field => {
    const context = viewer('east');
    const other = {...context, [field]: field === 'revision' ? 2 : 'other'};
    expect(decodeOfflineObservation(east, other)).toBeNull();
    expect(render(other, east)).not.toMatch(/AG-EAST-PARENT|660 seconds|BANK_TRANSFER · version/);
  });
  it('withholds database values after loss of display grants or session, regardless of wire claims', () => {
    for (const patch of [{current:false}, {realm:'saas' as const}, {grants:[]}]) {
      const html = render({...viewer('east'), ...patch}, {...east, grants:['agents.view'], current: true});
      expect(html).not.toMatch(/AG-EAST-PARENT|660 seconds|BANK_TRANSFER · version|<dd>Suspended/);
    }
    const limited = render({...viewer('east'), grants:['agents.view']}, east);
    expect(limited).toContain('AG-EAST-PARENT');
    expect(limited).not.toMatch(/660 seconds|BANK_TRANSFER · version|61.01 ETB|Pair arithmetic and linkage verified|<dd>Ambiguous/);
  });
  it('withholds malformed or contradictory exact money and invalid journals without suppressing other groups', () => {
    const html = render(viewer('east'), {...east, float: {...east.float, available_float:'67.01'}, providerJournal:'PAID'});
    expect(html).toContain('Float unavailable');
    expect(html).not.toMatch(/67.01 ETB|<dd>PAID/);
    expect(html).toContain('660 seconds');
  });
  it('drops malformed observations without falling back to demo data or inventing account approval', () => {
    for (const broken of [null, {...east,source:'fixture'}, {...east,status:'OTHER'}, {...east,capabilities:{}}]) {
      expect(decodeOfflineObservation(broken, viewer('east'))).toBeNull();
      expect(render(viewer('east'),broken)).not.toMatch(/AG-EAST-PARENT|660 seconds|Highland Pay/);
    }
    const partial = {...east,lineage:[east.scope.agent,east.scope.agent],paymentVersion:{method:'BANK_TRANSFER',number:0}};
    expect(render(viewer('east'),partial)).toContain('660 seconds');
    expect(render(viewer('east'),partial)).not.toMatch(/AG-EAST-PARENT|BANK_TRANSFER · version/);
  });
});

describe('isolated company profile', () => {
  const observation = read('east','company');
  const selected = 'DEMO-TENANT-001';
  const stamp = {operator:'local-company-reviewer', revision:'local-1', observedAt:'2026-12-01T00:00:00Z'};
  const viewer = {...stamp, realm:'saas' as const,session:'offline-company-session',fresh:true,
    companyAccess:{...stamp,list:true,visible:[selected],profiles:[selected]}};
  const display = (view: Parameters<typeof OfflineCompanyProfile>[0]['viewer'], input:unknown) =>
    renderToStaticMarkup(createElement(OfflineCompanyProfile, {viewer:view, selected, observation:input}));
  it('renders company facts from owner rows, with no activation or other-tenant facts inferred', () => {
    const html = display(viewer,observation);
    expect(html).toContain('East example');
    expect(html).toContain('Africa/Addis_Ababa');
    expect(html).toContain('Unverified');
    expect(display(viewer,read('west','company'))).toBe('');
    expect(observation).not.toHaveProperty('capabilities');
  });
  it('requires current scoped SaaS profile access, a matching company and a different wire projection from staff', () => {
    for (const patch of [{realm:'tenant' as const}, {fresh:false}, {session:'other'}, {operator:'other'},
      {companyAccess:{...viewer.companyAccess,profiles:[]}}, {companyAccess:{...viewer.companyAccess,visible:[]}}]) {
      expect(display({...viewer,...patch},observation)).toBe('');
    }
    expect(display(viewer,east)).toBe('');
    expect(display(viewer,{...observation,status:'TERMINATED'})).toBe('');
    expect(decodeOfflineObservation(observation,{...east.scope})).toBeNull();
  });
});
