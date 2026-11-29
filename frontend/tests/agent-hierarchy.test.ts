import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {AgentHierarchy} from '../apps/backoffice/src/AgentHierarchy';
import {agentAdminContexts} from '../apps/backoffice/src/agent-admin-scope';
import {hierarchyExamples} from '../apps/backoffice/src/agent-hierarchy-fixtures';
import {readAgentHierarchy, type RelationshipPeriod} from '../apps/backoffice/src/agent-hierarchy';

const context = agentAdminContexts.current;
const {current: read, zero} = hierarchyExamples;
const previous = read.history[0];
const withCurrent = (changes: Partial<RelationshipPeriod>) =>
  readAgentHierarchy(context, {...read, current: {...read.current, ...changes}});
const withPrevious = (changes: Partial<RelationshipPeriod>) =>
  readAgentHierarchy(context, {...read, history: [{...previous, ...changes}]});

describe('staff reporting hierarchy observation', () => {
  it('keeps current and prior parents and effective dates independent', () => {
    const display = readAgentHierarchy({...context, grants: ['agents.view']}, read);
    expect(display?.current).toMatchObject({subject: 'AG-LOCAL-FLOAT', parent: 'AG-LOCAL-NORTH', version: 2, effectiveTo: null});
    expect(display?.history).toEqual([expect.objectContaining({parent: 'AG-LOCAL-WEST', effectiveTo: read.current.effectiveFrom, version: 1})]);
    expect(JSON.stringify(display)).not.toMatch(/agent-demo|staff-float-demo|agents.view|account-float-demo/);
  });

  it('requires the current staff read and exact scope on the envelope and every period', () => {
    for (const other of [{...context, realm: 'saas' as const}, {...context, realm: 'agent' as const},
      {...context, current: false}, {...context, grants: ['agents.reparent','agents.view_ledger']}]) {
      expect(readAgentHierarchy(other, read)).toBeNull();
    }
    for (const patch of [{agent: 'else'}, {staff: 'else'}, {tenant: 'else'}, {session: 'else'},
      {revision: 8}, {asOf: '2026-09-18T09:00:01Z'}]) {
      const scope = {...context, ...patch};
      expect(readAgentHierarchy(scope, read)).toBeNull();
      expect(readAgentHierarchy(context, {...read, scope})).toBeNull();
      expect(withCurrent({scope})).toBeNull();
      expect(withPrevious({scope})).toBeNull();
    }
  });

  it('admits only complete contiguous periods, comparing fractions without rounding', () => {
    expect(readAgentHierarchy(context, null)).toBeNull();
    expect(readAgentHierarchy(context, {...read, complete: false})).toBeNull();
    expect(withPrevious({effectiveTo: null})).toBeNull();
    expect(withPrevious({version: read.current.version})).toBeNull();
    expect(withPrevious({effectiveFrom: previous.effectiveTo!})).toBeNull();
    for (const end of ['2026-09-15T08:29:59.999999Z', '2026-09-15T08:30:00.000001Z', 'invalid']) {
      expect(withPrevious({effectiveTo: end})).toBeNull();
    }
    for (const changes of [{effectiveFrom: '2026-09-18T09:00:00.000001Z'}, {effectiveTo: context.asOf}, {version: -1}]) {
      expect(withCurrent(changes)).toBeNull();
    }
    expect(withPrevious({effectiveTo: '2026-09-15T08:30:00.000000+00:00'})).not.toBeNull();
  });

  it('requires a consistent same-tenant, acyclic supplied ancestor path for the selected subject', () => {
    const parent = read.current.parent!;
    for (const changes of [{parent: read.current.subject, ancestors: [read.current.subject]},
      {ancestors: [parent, parent]}, {ancestors: []}, {ancestors: [previous.parent!]}, {parent: null},
      {ancestors: [{...parent, tenant: 'foreign'}]}, {parent: {...parent, tenant: 'foreign'}},
      {parent: {...parent, reference: 'unsafe'}}, {subject: zero.current.subject}]) {
      expect(withCurrent(changes)).toBeNull();
    }
    expect(withPrevious({subject: {...previous.subject, reference: 'AG-LOCAL-OTHER'}})).toBeNull();
    expect(withCurrent({ancestors: [previous.parent!, parent]})?.current.path).toEqual(['AG-LOCAL-WEST', 'AG-LOCAL-NORTH']);
  });

  it('renders top-level and empty history only from an explicit complete read and clears denied detail', () => {
    expect(readAgentHierarchy(agentAdminContexts.zero, zero)).toMatchObject({current: {parent: null, path: []}, history: []});
    const draw = (props: Parameters<typeof AgentHierarchy>[0]) => renderToStaticMarkup(createElement(AgentHierarchy, props));
    expect(draw({context: agentAdminContexts.zero})).toContain('No earlier reporting relationships');
    const markup = draw({context});
    expect(markup).toContain('Previous reporting relationships');
    expect(markup).toContain('2026-09-15 08:30:00 UTC');
    expect(markup).not.toMatch(/href=|<button|<form|<input|<select|account-float-demo|AG-LOCAL-FLOAT-ZERO/);
    for (const props of [{context, read: null}, {context, read: zero}, {context: {...context, grants: []}}]) {
      const denied = draw(props);
      expect(denied).toContain('Hierarchy unavailable');
      expect(denied).not.toMatch(/AG-LOCAL|No earlier reporting relationships|2026-09-/);
    }
  });
});
