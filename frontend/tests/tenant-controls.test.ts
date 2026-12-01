import {describe, expect, it} from 'vitest';
import {tenantAdminFixtureContext as context, type TenantAdminContext} from '../apps/backoffice/src/tenant-admin-scope';
import {tenantControlsFixture as fixture} from '../apps/backoffice/src/tenant-control-fixtures';
import {featureKeys, readTenantControls, tenantControlAccess, type TenantControlsRead} from '../apps/backoffice/src/tenant-controls';

describe('tenant operational controls', () => {
  it('uses catalog identities and distinguishes projected Off, boundary exclusion, missing dependencies and no observation', () => {
    const features = readTenantControls(context, fixture).features!;
    expect(features.map(row => row.key)).toEqual(featureKeys);
    expect(features).toHaveLength(11);
    const one = (key: string) => features.find(row => row.key === key)?.value;
    expect(one('manual_deposits')).toMatchObject({enabled: true, effective: false, dependencyMet: false});
    expect(one('outbound_webhooks')).toMatchObject({boundary: false, enabled: true, effective: false});
    expect(one('agent_topup_requests')).toMatchObject({enabled: false, effective: false});
    expect(one('psp_callback_deposits')).toBeNull();
    expect(one('withdrawal_payout_proof_required')?.threshold).toBe('2,500.00 ETB');
    expect(one('player_withdrawal_cancel')).toMatchObject({enabled: true, effective: true, dependencyMet: null});
  });

  it('suppresses contradictory status, duplicates and unsupported catalog keys', () => {
    const read = structuredClone(fixture), rows = [...read.features!.rows];
    rows[0].effective = true;
    rows.push(rows[1], {...rows[0], key: 'core_audit' as never});
    read.features!.rows = rows;
    const results = readTenantControls(context, read).features!;
    expect(results[0].value).toBeNull();
    expect(results[1].value).toBeNull();
    expect(JSON.stringify(results)).not.toContain('core_audit');
  });

  it.each(['tenant', 'staff', 'session', 'revision', 'asOf'] as const)('binds each surface to the observed %s', field => {
    const changed = {...context, [field]: {tenant: 'another', staff: 'other', session: 'signed-out',
      revision: 5, asOf: '2026-11-29T12:00:00.000001Z'}[field]};
    const {access, ...facts} = readTenantControls(changed, fixture);
    expect(Object.values(access)).toContain(true);
    expect(Object.values(facts).every(value => value === null)).toBe(true);
  });

  it.each([null, {...context, current: false}, {...context, realm: 'saas'}, {...context, realm: 'agent'}, {...context, grants: []}])(
    'does not expose any section without current tenant authority', supplied => {
      expect(Object.values(tenantControlAccess(supplied as TenantAdminContext | null))).not.toContain(true);
    });

  it('checks each read grant independently, including the checker’s extra risk authority', () => {
    const forGrant = (...grants: string[]) => readTenantControls({...context, grants}, fixture);
    expect(forGrant('settings.features.edit')).toMatchObject({history: null, approvals: null, emergencies: null, presence: null, routing: null});
    expect(forGrant('agents.risk_freeze').approvals).toBeNull();
    expect(forGrant('settings.features.edit', 'agents.risk_freeze').approvals?.[0].reference).toBe('AP-DEMO-01');
    expect(forGrant('audit.view_configuration')).toMatchObject({features: null, history: [{oldVersion: 2, version: 3}]});
    expect(forGrant('emergency.deactivate')).toMatchObject({features: null, approvals: null, emergencies: [{above: '10,000.00 ETB'}, {cancelsWithdrawals: true}, {labels: [{kind: 'AGENT'}]}]});
    expect(forGrant('settings.routing.view')).toMatchObject({routing: {idleEligible: false}, presence: null});
    expect(forGrant('settings.presence.view')).toMatchObject({presence: {disconnectGraceSeconds: 30}, routing: null});
  });

  it.each(['features', 'emergencies', 'history', 'approvals'] as const)('checks completeness, collection and nested scope for %s', key => {
    const read = structuredClone(fixture);
    read[key]!.complete = false;
    expect(readTenantControls(context, read)[key]).toBeNull();
    read[key]!.complete = true;
    read[key]!.scope = {...context, session: 'other'};
    expect(readTenantControls(context, read)[key]).toBeNull();
    read[key]!.scope = context;
    read[key]!.rows[0].scope = {...context, staff: 'other'};
    expect(readTenantControls(context, read)[key]).toBeNull();
  });

  it('distinguishes a complete empty emergency control list from unavailable and expired observations', () => {
    const read = structuredClone(fixture);
    read.emergencies!.rows[0].expiresAt = context.asOf;
    expect(readTenantControls(context, read).emergencies).toBeNull();
    read.emergencies!.rows = [];
    expect(readTenantControls(context, read).emergencies).toEqual([]);
    expect(readTenantControls(context, {...read, emergencies: null}).emergencies).toBeNull();
  });

  it('drops approvals after expiry and rejects mismatched action, version or current-policy claims', () => {
    const change = (fields: object) => {
      const read = structuredClone(fixture);
      Object.assign(read.approvals!.rows[0], fields);
      return readTenantControls(context, read).approvals;
    };
    for (const invalid of [{expiresAt: context.asOf}, {proposedAt: '2027-01-01T00:00:00Z'},
      {version: 0}, {action: 'PLATFORM_APPROVAL'}, {status: 'EXECUTED'}, {allowRiskFrozenRecipient: false}]) expect(change(invalid)).toBeNull();
  });

  it('rejects malformed, unsupported or foreign emergency scopes and amounts without rounding', () => {
    const change = (fields: object) => {
      const read = structuredClone(fixture);
      Object.assign(read.emergencies!.rows[0], fields);
      return readTenantControls(context, read).emergencies;
    };
    const threshold = (above: object | null) => ({dimensions: [{kind: 'THRESHOLD', above, below: null}]});
    expect(change(threshold({amount: '9999999999999999.99', currency: 'ETB'}))?.[0].above).toBe('9,999,999,999,999,999.99 ETB');
    for (const invalid of [{dimensions: [{kind: 'RAIL'}]}, {dimensions: []}, {cancelsWithdrawals: true}, threshold(null),
      threshold({amount: 123, currency: 'ETB'}), threshold({amount: '10.1', currency: 'ETB'}), threshold({amount: '1.00', currency: 'USD'})]) expect(change(invalid)).toBeNull();
  });

  it('preserves every combination dimension and never widens unsupported scopes', () => {
    const read = structuredClone(fixture);
    const row = read.emergencies!.rows[0];
    row.dimensions = [{kind: 'METHOD', reference: 'METHOD-DEMO-A'}, {kind: 'INTEGRATION', reference: 'PSP-DEMO-A'},
      {kind: 'DIRECTION', direction: 'WITHDRAWALS'}, {kind: 'THRESHOLD', above: null, below: {amount: '1.00', currency: 'ETB'}}];
    expect(readTenantControls(context, read).emergencies?.[0]).toMatchObject({labels: [
      {kind: 'METHOD', reference: 'METHOD-DEMO-A'}, {kind: 'INTEGRATION', reference: 'PSP-DEMO-A'},
      {kind: 'WITHDRAWALS'}, {kind: 'THRESHOLD'}], below: '1.00 ETB', affectedEntryCount: 0});
    row.dimensions = [...row.dimensions, {kind: 'RAIL'} as never];
    expect(readTenantControls(context, read).emergencies).toBeNull();
    row.dimensions = [{kind: 'TENANT'}];
    expect(readTenantControls(context, read).emergencies?.[0].labels).toEqual([{kind: 'TENANT'}]);
    row.status = 'EXPIRED' as never;
    expect(readTenantControls(context, read).emergencies).toBeNull();
  });

  it('requires meaningful history and current operational fields', () => {
    const read: TenantControlsRead = structuredClone(fixture);
    read.history!.rows[0].version = 7;
    read.routing!.scope = {...context, tenant: 'other'};
    read.presence!.disconnectGraceSeconds = -1;
    expect(readTenantControls(context, read)).toMatchObject({history: null, routing: null, presence: null});
  });
});
