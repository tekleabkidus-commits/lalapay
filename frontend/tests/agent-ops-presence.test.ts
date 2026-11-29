import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {agentRosterFixture} from '../apps/backoffice/src/agent-admin-profiles';
import {agentAdminContexts} from '../apps/backoffice/src/agent-admin-scope';
import {agentOpsPresenceFixture, agentPresenceStates, readAgentOpsPresence, readRosterAgentOpsPresence,
  type AgentOpsPresenceObservation} from '../apps/backoffice/src/agent-ops-presence';
import {AgentOpsPresence, AgentOpsPresenceSummary} from '../apps/backoffice/src/agent-ops-presence-panel';

const grants = ['agents.view', 'presence.view', 'agents.view_activity'];
const current = {...agentAdminContexts.current, grants};
const zero = {...agentAdminContexts.zero, grants};
const [first, second] = agentRosterFixture.rows;
const observed = agentOpsPresenceFixture(first.scope)!;

describe('staff presence and activity observations', () => {
  it('keeps the agent-scoped emergency stop separate from lifecycle and missing activity', () => {
    expect(first.status).toBe('ACTIVE');
    expect(readAgentOpsPresence(current, first)).toEqual({state: 'ready', presence: 'LIFECYCLE_RESTRICTED',
      stopped: true, freshness: 'current', observedAt: current.asOf, lastActivityAt: '2026-09-18T08:57:00Z'});
    expect(readAgentOpsPresence(zero, second)).toMatchObject({presence: 'LIFECYCLE_RESTRICTED', stopped: false, lastActivityAt: null});
    expect(renderToStaticMarkup(createElement(AgentOpsPresence, {context: zero, profile: second}))).toContain('Last activity unavailable');
  });

  it('withholds last activity independently while retaining the authorized presence signal', () => {
    const context = {...current, grants: ['agents.view', 'presence.view']};
    for (const lastActivityAt of [observed.lastActivityAt, 'invalid']) {
      const observation = {...observed, lastActivityAt};
      for (const read of [readAgentOpsPresence, readRosterAgentOpsPresence]) {
        const result = read(context, first, observation);
        expect(result.state).toBe('ready');
        expect(result).not.toHaveProperty('lastActivityAt');
      }
      const html = renderToStaticMarkup(createElement(AgentOpsPresence, {context, profile: first, observation}));
      expect(html).toContain('Stopped by emergency control');
      expect(html).not.toMatch(/Last activity|08:57:00/);
    }
  });

  it.each(agentPresenceStates.filter(state => state !== 'LIFECYCLE_RESTRICTED'))('presents supplied %s without an eligibility decision', presence => {
    const observation = {...observed, presence, emergencyStopped: false};
    expect(readAgentOpsPresence(current, first, observation)).toMatchObject({state: 'ready', presence});
    const html = renderToStaticMarkup(createElement(AgentOpsPresence, {context: current, profile: first, observation}));
    expect(html).not.toMatch(/routing|eligible|<button|<form/i);
  });

  it.each(['PENDING', 'SUSPENDED', 'BLOCKED', 'RISK_FROZEN'] as const)('rejects unrestricted presence for %s', lifecycle => {
    const profile = {...first, status: lifecycle};
    const read = {...observed, lifecycle, emergencyStopped: false};
    expect(readAgentOpsPresence(current, profile, {...read, presence: 'ACTIVE'})).toEqual({state: 'unavailable'});
    expect(readAgentOpsPresence(current, profile, read)).toMatchObject({state: 'ready', presence: 'LIFECYCLE_RESTRICTED'});
  });

  it.each([null, {...current, grants: ['agents.view']}, {...current, grants: ['presence.view']},
    {...current, grants: ['presence.configure', 'agents.edit']}, {...current, current: false},
    {...current, realm: 'agent' as const}, {...current, realm: 'saas' as const}])('checks both grants and current tenant realm on each read', context => {
    expect(readAgentOpsPresence(context, first)).toEqual({state: 'denied'});
    expect(readRosterAgentOpsPresence(context, second)).toEqual({state: 'denied'});
    const html = renderToStaticMarkup(createElement(AgentOpsPresence, {context, profile: first}));
    expect(html).not.toMatch(/<time|Last activity|Stopped by/);
  });

  it.each(['agent', 'tenant', 'staff', 'session', 'asOf', 'revision'] as const)('requires an exact %s on the response', field => {
    const scope = {...observed.scope, [field]: field === 'revision' ? 0 : 'different'};
    expect(readAgentOpsPresence(current, first, {...observed, scope})).toEqual({state: 'unavailable'});
    expect(readRosterAgentOpsPresence(zero, first, {...observed, scope})).toEqual({state: 'unavailable'});
  });

  it('binds peer roster rows to the logged-in staff and clears old detail when switching rows', () => {
    expect(readRosterAgentOpsPresence(current, second)).toMatchObject({state: 'ready', lastActivityAt: null});
    expect(readAgentOpsPresence(current, second)).toEqual({state: 'unavailable'});
    expect(readAgentOpsPresence(zero, second, observed)).toEqual({state: 'unavailable'});
    for (const field of ['tenant', 'staff', 'session']) {
      expect(readRosterAgentOpsPresence({...zero, [field]: 'foreign'}, first)).toEqual({state: 'unavailable'});
    }
    expect(readRosterAgentOpsPresence({...current, revision: current.revision + 1}, first)).toEqual({state: 'unavailable'});
    expect(readAgentOpsPresence(current, {...first, publicRef: second.publicRef})).toEqual({state: 'unavailable'});
    expect(readAgentOpsPresence(current, {...first, status: 'BLOCKED'})).toEqual({state: 'unavailable'});
  });

  it.each<Partial<AgentOpsPresenceObservation>>([
    {presence: 'ACTIVE'}, {emergencyStopped: false}, {emergencyStopped: null}, {freshness: 'bad' as 'stale'},
    {presence: 'invalid' as 'IDLE'}, {observedAt: '2026-02-30T00:00:00Z'}, {observedAt: '2026-09-18T09:00:00.00001Z'},
    {lastActivityAt: 'bad'}, {lastActivityAt: '2026-09-18T09:00:00.00002Z'}
  ])('withholds malformed or contradictory observations', patch => {
    expect(readAgentOpsPresence(current, first, {...observed, ...patch})).toEqual({state: 'unavailable'});
  });

  it('keeps stale and missing signals distinct from a current offline observation', () => {
    const observation: AgentOpsPresenceObservation = {...observed, presence: 'OFFLINE', emergencyStopped: false,
      freshness: 'stale', observedAt: '2026-09-18T08:59:00Z'};
    const props = {context: current, profile: first, observation};
    const details = renderToStaticMarkup(createElement(AgentOpsPresence, props));
    expect(details).toContain('Stale');
    expect(details).toContain('2026-09-18T08:59:00Z');
    expect(renderToStaticMarkup(createElement(AgentOpsPresenceSummary, props))).toContain('Offline (stale)');
    expect(renderToStaticMarkup(createElement(AgentOpsPresence, {...props, observation: null}))).not.toMatch(/Offline|<time/);
  });

  it('emits only explicitly allowed fields and translated copy', () => {
    const observation = {...observed, device: 'private-device', rawSignal: 'private-event', ip: 'private-address'};
    const result = readAgentOpsPresence(current, first, observation);
    expect(Object.keys(result).sort()).toEqual(['freshness', 'lastActivityAt', 'observedAt', 'presence', 'state', 'stopped']);
    const html = renderToStaticMarkup(createElement(AgentOpsPresence, {context: current, profile: first, observation,
      copyPack: {stopped: 'Translated stop', heading: 'Translated signal'}}));
    expect(html).toContain('Translated stop');
    expect(html).toContain('Translated signal');
    expect(html).not.toMatch(/private-|tenant-demo|staff-view-demo|agent-demo|rawSignal/);
  });
});
