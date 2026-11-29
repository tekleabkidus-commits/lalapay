import {compareUtcTimestamps, isCalendarDate} from '@lalapay/shared-utils';
import {agentAdminContexts, canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';

export const rankingDomains = ['DEPOSIT', 'WITHDRAWAL'] as const;
export type RankingDomain = typeof rankingDomains[number];

interface PublishedSnapshot {
  scope: AgentAdminScope;
  domain: RankingDomain;
  /** The synthetic read uses sortable calendar-day period keys supplied by the ranking run. */
  period: string;
  calculatedAt: string;
  configVersion: number;
  rank: number;
  score: string | null;
  confidence: number | null;
  probation: boolean | null;
}
interface PublishedHistory {
  scope: AgentAdminScope;
  domain: RankingDomain;
  complete: boolean;
  /** Prior published snapshots, newest first. */
  rows: readonly PublishedSnapshot[];
}
export interface AgentOpsRankingRead {
  publicRef: string;
  scope: AgentAdminScope;
  domains: Partial<Record<RankingDomain, {
    latest: PublishedSnapshot | null;
    history: PublishedHistory | null;
  }>>;
}

const current = agentAdminContexts.current;
function fixtureSnapshot(domain: RankingDomain, period: string, rank: number, score: string, confidence: number,
  probation: boolean): PublishedSnapshot {
  return {scope: current, domain, period, calculatedAt: period + 'T07:30:00Z', configVersion: 3,
    rank, score, confidence, probation};
}

// Each rank and score is a supplied synthetic run result. No local scoring or routing calculation.
export const agentOpsRankingFixture: AgentOpsRankingRead = {
  scope: current, publicRef: 'AG-LOCAL-FLOAT', domains: {
    DEPOSIT: {
      latest: fixtureSnapshot('DEPOSIT', '2026-09-18', 4, '0.842000', 0.93, false),
      history: {scope: current, domain: 'DEPOSIT', complete: true,
        rows: [fixtureSnapshot('DEPOSIT', '2026-09-15', 6, '0.789000', 0.9, false)]}
    },
    WITHDRAWAL: {
      latest: fixtureSnapshot('WITHDRAWAL', '2026-09-18', 9, '0.613000', 0.52, true),
      history: {scope: current, domain: 'WITHDRAWAL', complete: true, rows: []}
    }
  }
};

export function canReadAgentRank(context: AgentAdminContext) {
  return canReadAgentAdmin(context, 'agents.view') && canReadAgentAdmin(context, 'ranking.view');
}

function published(context: AgentAdminContext, domain: RankingDomain, row: PublishedSnapshot | null | undefined) {
  if (!row || !sameAgentAdminScope(context, row.scope) || row.domain !== domain
    || typeof row.period !== 'string' || !isCalendarDate(row.period) || !Number.isSafeInteger(row.configVersion)
    || row.configVersion < 0 || !Number.isSafeInteger(row.rank) || row.rank <= 0) return null;
  try {
    if (compareUtcTimestamps(row.calculatedAt, context.asOf) > 0) return null;
  } catch { return null; }
  return row;
}

function confidenceFor(row: PublishedSnapshot) {
  const {confidence, probation} = row;
  return {
    confidence: typeof confidence === 'number' && Number.isFinite(confidence) && confidence >= 0 && confidence <= 1 ? confidence : null,
    probation: typeof probation === 'boolean' ? probation : null
  };
}

function projectSnapshot(context: AgentAdminContext, row: PublishedSnapshot) {
  const {period, calculatedAt, configVersion, rank} = row;
  const canReadScore = canReadAgentAdmin(context, 'ranking.view_scores');
  return {period, calculatedAt, configVersion, rank, ...confidenceFor(row),
    ...(canReadScore ? {score: typeof row.score === 'string' && /^-?\d{1,6}(?:\.\d{1,6})?$/.test(row.score) ? row.score : null} : {})};
}

function historyFor(context: AgentAdminContext, domain: RankingDomain, history: PublishedHistory | null, latest: PublishedSnapshot | null) {
  if (!history || !sameAgentAdminScope(context, history.scope) || history.domain !== domain
    || history.complete !== true || !Array.isArray(history.rows)) return null;
  let previousPeriod = latest?.period;
  const rows = [];
  for (const candidate of history.rows) {
    const row = published(context, domain, candidate);
    if (!row || (previousPeriod !== undefined && row.period >= previousPeriod)) return null;
    previousPeriod = row.period;
    rows.push(projectSnapshot(context, row));
  }
  return rows;
}

function matchingRead(context: AgentAdminContext, read: AgentOpsRankingRead | null, expectedPublicRef?: string): read is AgentOpsRankingRead {
  return !!read && sameAgentAdminScope(context, read.scope)
    && typeof read.publicRef === 'string' && /^AG-[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(read.publicRef)
    && (expectedPublicRef === undefined || read.publicRef === expectedPublicRef);
}

export function readAgentRankCell(context: AgentAdminContext, domain: RankingDomain,
  read: AgentOpsRankingRead | null = agentOpsRankingFixture, expectedPublicRef?: string) {
  if (!canReadAgentRank(context) || !matchingRead(context, read, expectedPublicRef)) return null;
  const row = published(context, domain, read.domains?.[domain]?.latest);
  if (!row) return null;
  return {rank: row.rank,
    ...(canReadAgentAdmin(context, 'agents.view_performance') ? confidenceFor(row) : {})};
}

export function readAgentRankSummary(context: AgentAdminContext, read: AgentOpsRankingRead | null = agentOpsRankingFixture, expectedPublicRef?: string) {
  if (!canReadAgentRank(context) || !matchingRead(context, read, expectedPublicRef)) return null;
  return {
    deposit: published(context, 'DEPOSIT', read.domains?.DEPOSIT?.latest)?.rank ?? null,
    withdrawal: published(context, 'WITHDRAWAL', read.domains?.WITHDRAWAL?.latest)?.rank ?? null
  };
}

export function readAgentOpsRanking(context: AgentAdminContext, read: AgentOpsRankingRead | null = agentOpsRankingFixture, expectedPublicRef?: string) {
  if (!canReadAgentRank(context) || !canReadAgentAdmin(context, 'agents.view_performance')
    || !matchingRead(context, read, expectedPublicRef)) return null;
  return rankingDomains.map(domain => {
    const section = read.domains?.[domain];
    const latest = published(context, domain, section?.latest);
    return {domain, latest: latest ? projectSnapshot(context, latest) : null,
      ...(canReadAgentAdmin(context, 'ranking.view_history')
        ? {history: section ? historyFor(context, domain, section.history, latest) : null} : {})};
  });
}
