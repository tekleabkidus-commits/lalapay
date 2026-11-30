import {describe, expect, it} from 'vitest';
import {bindTenantAdminSibling, tenantAdminFixtureContext as current, type TenantAdminContext} from '../apps/backoffice/src/tenant-admin-scope';
import {readTenantSettings, tenantSettingsFixture as fixture} from '../apps/backoffice/src/tenant-settings';

describe('tenant settings observations', () => {
  it('presents the effective settings and original version values, most recent first', () => {
    const result = readTenantSettings(current);
    expect(result.branding?.name).toBe('Highland Pay');
    expect(result.financial?.currency).toBe('ETB');
    expect(result.history?.map(row => [row.version, row.timezone, row.depositExpirySeconds])).toEqual([
      [2, 'Africa/Addis_Ababa', 900], [1, 'Africa/Nairobi', 600]
    ]);
    expect(fixture.history!.value[0].version).toBe(1);
  });

  it.each([
    [[], false, false, false],
    [['settings.financial.edit', 'settings.branding.edit'], false, false, false],
    [['settings.branding.view'], true, false, false],
    [['audit.view_configuration'], false, false, false],
    [['settings.financial.view'], false, true, false],
    [['settings.financial.view', 'audit.view_configuration'], false, true, true]
  ] as const)('checks each effective read grant independently (%j)', (grants, branding, financial, history) => {
    const read = readTenantSettings({...current, grants});
    expect([!!read.branding, !!read.financial, !!read.history]).toEqual([branding, financial, history]);
  });

  it.each([null, {tenant: 'other'}, {realm: 'saas'}, {realm: 'agent'}, {current: false}, {staff: 'other'},
    {session: 'other'}, {session: '  '}, {asOf: 'invalid'}, {asOf: '2026-11-29T12:00:00.000001Z'},
    {revision: current.revision + 1}, {revision: NaN}] as (Partial<TenantAdminContext> | null)[])(
    'drops every prior value on scope loss (%j)', patch => {
      const result = readTenantSettings(patch && {...current, ...patch});
      expect([result.branding, result.financial, result.history]).toEqual([null, null, null]);
    });

  it('does not manufacture current values from history or incomplete observations', () => {
    expect(readTenantSettings(current, null).financial).toBeNull();
    const result = readTenantSettings(current, {...fixture, financial: {...fixture.financial!, complete: false}});
    expect(result.history).toBeNull();
    expect(result.financial).toBeNull();
    expect(result.branding).toBeTruthy();
  });

  it('uses the effective schedule and supplied completeness when version identifiers skip', () => {
    const [first, latest] = fixture.history!.value;
    const read = readTenantSettings(current, {...fixture,
      financial: {...fixture.financial!, value: {...fixture.financial!.value, version: 7}},
      history: {...fixture.history!, value: [{...latest, version: 7}, first]}
    });
    expect(read.history?.map(row => row.version)).toEqual([7, 1]);
  });

  it('rejects malformed, stale and contradictory history while retaining the independent current observation', () => {
    const [first, latest] = fixture.history!.value;
    for (const value of [[], [first, first], [first, {...latest, scope: {...current, tenant: 'other'}}],
      [{...first, effectiveFrom: latest.effectiveFrom}, latest], [first, {...latest, depositExpirySeconds: 600}],
      [first, {...latest, timezone: 'Invalid/Region'}], [first, {...latest, effectiveFrom: '2030-01-01T00:00:00Z'}]]) {
      const read = readTenantSettings(current, {...fixture, history: {...fixture.history!, value}});
      expect(read.history).toBeNull();
      expect(read.financial?.currency).toBe('ETB');
    }
  });

  it.each(['XYZ', 'USD'])('refuses a currency outside the enabled V1 catalog (%s)', currency => {
    const read = readTenantSettings(current, {...fixture,
      financial: {...fixture.financial!, value: {...fixture.financial!.value, currency}}
    });
    expect(read.financial).toBeNull();
    expect(read.history).toBeNull();
    expect(read.branding?.name).toBe('Highland Pay');
  });

  it('rejects malformed display inputs without selecting another tenant or falling back to defaults', () => {
    const result = readTenantSettings(current, {...fixture,
      branding: {...fixture.branding!, value: {...fixture.branding!.value, primaryColor: 'url(red)'}},
      financial: {...fixture.financial!, value: {...fixture.financial!.value, currency: 'etb'}}
    });
    expect([result.branding, result.financial, result.history]).toEqual([null, null, null]);
  });
});

describe('cross-workspace staff authorization', () => {
  it('keeps the independent observation revision while narrowing every read grant to the current viewer', () => {
    const view = {...current, revision: 19, asOf: '2026-11-25T00:00:00Z', grants: ['agents.view', 'agents.view_balance']};
    expect(bindTenantAdminSibling({...current, grants: ['agents.view']}, view, view)).toEqual({...view, grants: ['agents.view']});
    expect(bindTenantAdminSibling({...current, grants: []}, view, view)).toBeNull();
    expect(bindTenantAdminSibling({...current, grants: ['agents.view']}, view, {...view, session: 'different'})).toBeNull();
    expect(bindTenantAdminSibling(null, view, view)).toBeNull();
  });
});
