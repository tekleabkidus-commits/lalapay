import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe, expect, it} from 'vitest';
import {agentAdminContexts, type AgentAdminContext} from '../apps/backoffice/src/agent-admin-scope';
import {AgentOpsRanking, AgentOpsRankSummary} from '../apps/backoffice/src/agent-ops-ranking-panel';
import {agentOpsRankingFixture, readAgentOpsRanking, readAgentRankSummary} from '../apps/backoffice/src/agent-ops-ranking';

const grants = ['agents.view', 'ranking.view', 'agents.view_performance', 'ranking.view_scores', 'ranking.view_history'];
const context = {...agentAdminContexts.current, grants};
const sample = () => structuredClone(agentOpsRankingFixture);
const render = (ctx: AgentAdminContext) => renderToStaticMarkup(createElement(AgentOpsRanking, {context: ctx}));

describe('scheduled Agent ranking observations', () => {
  it('shows deposit and withdrawal published ranks separately from scores and live weight', () => {
    expect(readAgentRankSummary(context)).toEqual({deposit: 4, withdrawal: 9});
    const markup = render(context);
    for (const value of ['Deposit', 'Withdrawal', 'Published rank', '0.842000', '0.52', 'Probation',
      'Configuration version', '2026-09-15', '0.789000', 'Live routing weight', 'No earlier published ranks.']) {
      expect(markup).toContain(value);
    }
    expect(markup).not.toMatch(/<button|<input|routing weight<\/dt>/i);
  });

  it('adds authorized confidence and probation to the published rank for the requested domain', () => {
    const renderCell = (ctx: AgentAdminContext) => renderToStaticMarkup(createElement(AgentOpsRankSummary, {
      context: ctx, domain: 'WITHDRAWAL', publicRef: 'AG-LOCAL-FLOAT'
    }));
    const full = renderCell(context);
    expect(full).toContain('#9');
    expect(full).toContain('0.52');
    expect(full).toContain('Probation');
    expect(full).not.toMatch(/0\.93|0\.613000/);
    const rankOnly = renderCell({...context, grants: ['agents.view', 'ranking.view']});
    expect(rankOnly).toContain('#9');
    expect(rankOnly).not.toMatch(/Confidence|Probation|0\.52/);
  });

  it('requires the Agent and ranking read and has independent performance, scores, and history gates', () => {
    const roster = {...context, grants: ['agents.view', 'ranking.view']};
    expect(readAgentRankSummary(roster)).toEqual({deposit: 4, withdrawal: 9});
    expect(render(roster)).toBe('');
    for (const missing of ['agents.view', 'ranking.view']) {
      const ctx = {...context, grants: grants.filter(grant => grant !== missing)};
      expect(readAgentRankSummary(ctx)).toBeNull();
      expect(render(ctx)).toBe('');
    }
    const noScores = render({...context, grants: grants.filter(grant => grant !== 'ranking.view_scores')});
    expect(noScores).toContain('2026-09-15');
    expect(noScores).not.toMatch(/Performance score|0\.842000|0\.789000/);
    const noHistory = render({...context, grants: grants.filter(grant => grant !== 'ranking.view_history')});
    expect(noHistory).toContain('0.842000');
    expect(noHistory).not.toMatch(/2026-09-15|Previous published ranks|0\.789000/);
  });

  it('suppresses observations upon realm, staff, session, tenant, Agent, revision, time, or reference changes', () => {
    for (const change of [{realm: 'saas' as const}, {realm: 'agent' as const}, {current: false}, {tenant: 'other'},
      {staff: 'other'}, {session: 'other'}, {agent: 'other'}, {revision: 99}, {asOf: '2026-09-18T09:00:00.000001Z'}]) {
      const ctx = {...context, ...change};
      expect(readAgentRankSummary(ctx)).toBeNull();
      expect(readAgentOpsRanking(ctx)).toBeNull();
      expect(render(ctx)).not.toContain('0.842000');
    }
    expect(readAgentRankSummary(context, sample(), 'AG-OTHER')).toBeNull();
    expect(readAgentOpsRanking(context, sample(), 'AG-OTHER')).toBeNull();
    expect(readAgentRankSummary({...agentAdminContexts.zero, grants})).toBeNull();
    expect(readAgentOpsRanking(context, null)).toBeNull();
  });

  it('quarantines foreign, future, impossible and wrong-domain observations without borrowing the other rank', () => {
    for (const change of [{scope: {...context, agent: 'elsewhere'}}, {calculatedAt: '2026-09-18T09:00:00.000001Z'},
      {calculatedAt: 'yesterday'}, {domain: 'WITHDRAWAL' as const}, {rank: 0}, {configVersion: -1}, {period: ''}]) {
      const read = sample();
      Object.assign(read.domains.DEPOSIT!.latest!, change);
      expect(readAgentRankSummary(context, read)).toEqual({deposit: null, withdrawal: 9});
      expect(readAgentOpsRanking(context, read)?.[0].latest).toBeNull();
    }
  });

  it('retains absent values and only displays independently valid score, confidence and probation evidence', () => {
    const read = sample(), latest = read.domains.DEPOSIT!.latest!;
    Object.assign(latest, {confidence: 1.1, score: 'not a score', probation: null});
    expect(readAgentOpsRanking(context, read)?.[0].latest).toMatchObject({rank: 4, score: null, confidence: null, probation: null});
    Object.assign(latest, {confidence: 0, score: '0.000000', probation: false});
    expect(readAgentOpsRanking(context, read)?.[0].latest).toMatchObject({confidence: 0, score: '0.000000', probation: false});
    read.domains.DEPOSIT!.latest = null;
    expect(readAgentRankSummary(context, read)?.deposit).toBeNull();
    expect(readAgentOpsRanking(context, read)?.[0].history).toHaveLength(1);
  });

  it('orders published observations by reporting period even when a prior period was calculated later', () => {
    const read = sample(), section = read.domains.DEPOSIT!, history = section.history!;
    const prior = {...history.rows[0], calculatedAt: '2026-09-18T08:30:00Z'};
    section.history = {...history, rows: [prior]};
    expect(readAgentOpsRanking(context, read)?.[0].history?.[0].period).toBe(prior.period);
    section.history = {...history, rows: [{...prior, period: '2026-09-19', calculatedAt: '2026-09-15T07:30:00Z'}]};
    expect(readAgentOpsRanking(context, read)?.[0].history).toBeNull();
  });

  it('requires independently scoped complete history and rejects duplicate periods, wrong order and cross-domain rows', () => {
    const read = sample(), section = read.domains.DEPOSIT!, history = section.history!, row = history.rows[0];
    for (const bad of [{...history, complete: false}, {...history, scope: {...context, session: 'other'}},
      {...history, rows: [row, row]}, {...history, rows: [section.latest!]},
      {...history, rows: [{...row, domain: 'WITHDRAWAL' as const}]},
      {...history, rows: [{...row, scope: {...context, tenant: 'other'}}]},
      {...history, rows: [row, {...row, period: 'separate', calculatedAt: '2026-09-16T05:00:00Z'}]}]) {
      section.history = bad;
      const result = readAgentOpsRanking(context, read)![0];
      expect(result.history).toBeNull();
      expect(result.latest?.rank).toBe(4);
    }
  });
});
