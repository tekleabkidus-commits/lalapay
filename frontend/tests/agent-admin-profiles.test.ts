import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it, vi} from 'vitest';
import {AgentAdminProfiles} from '../apps/backoffice/src/AgentAdminProfiles';
import {agentAdminContexts, canReadAgentAdmin, sameAgentAdminScope,
  type AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';
import {agentRosterFixture, profileAvailableFloat, readAgentRoster,
  type AgentRoster} from '../apps/backoffice/src/agent-admin-profiles';

const {current, zero} = agentAdminContexts;
const [first, second] = agentRosterFixture.rows;

describe('tenant Agent administration profiles', () => {
  it.each([current, zero])('binds selection to its own staff-read observation', context => {
    const child = vi.fn(() => 'selected detail');
    const html = renderToStaticMarkup(createElement(AgentAdminProfiles, {context, children: child}));
    expect(child).toHaveBeenCalledExactlyOnceWith(context, context === current ? first : second);
    expect(html).toContain(context === current ? first.maskedIdentity : second.maskedIdentity);
    expect(html).not.toContain(context === current ? second.maskedIdentity : first.maskedIdentity);
    expect(html).not.toContain(context.agent);
    expect(html).not.toContain(context.session);
  });

  it.each([
    {...current, realm: 'agent'}, {...current, realm: 'saas'}, {...current, current: false},
    {...current, grants: ['agents.edit', 'agents.view_balance']}, {...current, asOf: '2026-02-30T00:00:00Z'},
    {...current, agent: ' '}, {...current, revision: -1}, {...current, revision: 1.5}
  ])('refuses inactive, wrong-realm, malformed or unentitled reads', context => {
    expect(canReadAgentAdmin(context as AgentAdminContext, 'agents.view')).toBe(false);
    expect(readAgentRoster(context as AgentAdminContext, agentRosterFixture)).toEqual({state: 'denied'});
  });

  it.each(['tenant', 'staff', 'session', 'agent', 'revision', 'asOf'] as const)('rejects a mismatched %s', key => {
    const changed = {...current, [key]: key === 'revision' ? 8 : key === 'asOf' ? '2026-09-18T09:00:01Z' : 'other'};
    expect(sameAgentAdminScope(current, changed)).toBe(false);
    expect(readAgentRoster(changed, agentRosterFixture)).toEqual({state: 'unavailable'});
  });

  it.each<Partial<AgentRoster>>([
    {complete: false}, {asOf: 'bad'}, {rows: [first, first]},
    {rows: [first, {...second, publicRef: first.publicRef}]}, {rows: [{...first, maskedIdentity: 'raw 0015'}]},
    {rows: [first, {...second, scope: {...second.scope, tenant: 'elsewhere'}}]},
    {rows: [first, {...second, scope: {...second.scope, asOf: '2027-01-01T00:00:00Z'}}]}
  ])('withholds malformed or mixed-scope pages and selected children', changes => {
    const child = vi.fn(() => 'private panel');
    const html = renderToStaticMarkup(createElement(AgentAdminProfiles, {
      context: current, roster: {...agentRosterFixture, ...changes}, children: child
    }));
    expect(child).not.toHaveBeenCalled();
    expect(html).not.toContain(first.publicRef);
    expect(html).not.toContain(first.maskedIdentity);
  });

  it('distinguishes an authorized empty roster, missing reads and denied reads', () => {
    const roster = {...agentRosterFixture, rows: []};
    expect(readAgentRoster(current, roster)).toEqual({state: 'empty'});
    expect(readAgentRoster(current, null)).toEqual({state: 'unavailable'});
    expect(readAgentRoster(null, roster)).toEqual({state: 'denied'});
  });

  it('uses exact, separately authorized staff float observations for the roster', () => {
    expect(profileAvailableFloat(current, first)).toMatch(/10,000\.00/);
    expect(profileAvailableFloat(current, second)).toMatch(/0\.00/);
    expect(profileAvailableFloat(current, {...first, publicRef: second.publicRef})).toBeNull();
    expect(profileAvailableFloat(current, {...first, scope: {...first.scope, revision: 9}})).toBeNull();
    const profileOnly = {...current, grants: ['agents.view']};
    expect(profileAvailableFloat(profileOnly, first)).toBeNull();
    const html = renderToStaticMarkup(createElement(AgentAdminProfiles, {context: profileOnly}));
    expect(html).toContain(first.maskedIdentity);
    expect(html).not.toContain('Available float');
    expect(html).not.toContain('10,000.00');
  });
});
