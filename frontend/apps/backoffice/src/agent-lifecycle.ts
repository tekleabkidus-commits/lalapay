import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';

import type {AgentLifecycleStatus} from './agent-lifecycle-copy';
import {lifecycleLabels} from './agent-lifecycle-copy';

export interface LifecycleTransition {
  scope: AgentAdminScope;
  at: string;
  from: AgentLifecycleStatus;
  to: AgentLifecycleStatus;
  /** Display-approved excerpts from the tenant operational event projection. */
  reason: string | null;
  evidenceSummary: string | null;
  release?: {separateStaffDecision: true; outstandingAtDecision: 0};
  withdrawal?: {
    scope: AgentAdminScope;
    transitionAt: string;
    observedAt: string;
    reference: string;
    from: 'PROCESSING';
    to: 'FROZEN_FOR_REVIEW';
    cause: 'AGENT_BLOCKED' | 'AGENT_RISK_FROZEN';
  };
}
export interface LifecycleRead {
  scope: AgentAdminScope;
  status: AgentLifecycleStatus;
  history: {scope: AgentAdminScope; complete: boolean; rows: readonly LifecycleTransition[]} | null;
  /** A separately observed agent-scoped exclusion. No financial projection is included. */
  emergencyStop: {scope: AgentAdminScope; active: boolean} | null;
}

const isStatus = (value: unknown): value is AgentLifecycleStatus =>
  typeof value === 'string' && Object.hasOwn(lifecycleLabels, value);

function permittedTransition(from: AgentLifecycleStatus, to: AgentLifecycleStatus, priorToFreeze: AgentLifecycleStatus | null) {
  if (from === to) return false;
  if (from === 'RISK_FROZEN') return to === priorToFreeze;
  if (to === 'BLOCKED' || to === 'RISK_FROZEN') return true;
  if (from === 'ACTIVE') return to === 'SUSPENDED';
  return (from === 'PENDING' || from === 'SUSPENDED') && to === 'ACTIVE';
}

function readDisposition(context: AgentAdminContext, row: LifecycleTransition) {
  if (row.to !== 'BLOCKED' && row.to !== 'RISK_FROZEN') return null;
  if (!canReadAgentAdmin(context, 'withdrawals.view')) return {state: 'denied'} as const;
  const work = row.withdrawal;
  if (!work || !sameAgentAdminScope(context, work.scope) || work.transitionAt !== row.at
    || work.from !== 'PROCESSING' || work.to !== 'FROZEN_FOR_REVIEW'
    || work.cause !== (row.to === 'BLOCKED' ? 'AGENT_BLOCKED' : 'AGENT_RISK_FROZEN')
    || typeof work.reference !== 'string' || !/^WD-[0-7][0-9A-HJKMNP-TV-Z]{25}$/.test(work.reference)
    || !tryFormatTimestamp(work.observedAt, 'UTC') || compareUtcTimestamps(work.observedAt, row.at) < 0
    || compareUtcTimestamps(work.observedAt, context.asOf) > 0) return {state: 'missing'} as const;
  return {state: 'recorded', reference: work.reference, observedAt: work.observedAt} as const;
}

function readHistory(context: AgentAdminContext, read: LifecycleRead) {
  if (!canReadAgentAdmin(context, 'audit.view_operational')) return {state: 'denied'} as const;
  const history = read.history;
  if (!history || !sameAgentAdminScope(context, history.scope) || history.complete !== true || !Array.isArray(history.rows)) {
    return {state: 'missing'} as const;
  }
  let lastStatus: AgentLifecycleStatus = 'PENDING';
  let priorToFreeze: AgentLifecycleStatus | null = null;
  let lastTime: string | null = null;
  for (const row of history.rows as readonly LifecycleTransition[]) {
    if (!row || !sameAgentAdminScope(context, row.scope) || !isStatus(row.from) || !isStatus(row.to)
      || row.from !== lastStatus || !permittedTransition(row.from, row.to, priorToFreeze)
      || (row.from === 'RISK_FROZEN' && (row.release?.separateStaffDecision !== true || row.release.outstandingAtDecision !== 0))
      || !tryFormatTimestamp(row.at, 'UTC') || compareUtcTimestamps(row.at, context.asOf) > 0
      || (lastTime !== null && compareUtcTimestamps(lastTime, row.at) >= 0)) {
      return {state: 'missing'} as const;
    }
    priorToFreeze = row.to === 'RISK_FROZEN' ? row.from : null;
    lastStatus = row.to;
    lastTime = row.at;
  }
  if (lastStatus !== read.status) return {state: 'missing'} as const;
  const excerpt = (text: string | null) => typeof text === 'string' && text.trim() ? text : null;
  const rows = history.rows.map((row: LifecycleTransition) => ({
    at: row.at, from: row.from, to: row.to, reason: excerpt(row.reason), evidenceSummary: excerpt(row.evidenceSummary),
    disposition: readDisposition(context, row)
  })).reverse();
  return {state: 'ready', rows} as const;
}

export function readAgentLifecycle(context: AgentAdminContext, read: LifecycleRead | null | undefined) {
  if (!canReadAgentAdmin(context, 'agents.view') || !read || !sameAgentAdminScope(context, read.scope)
    || !isStatus(read.status) || !tryFormatTimestamp(context.asOf, 'UTC')) return null;
  const stop = read.emergencyStop;
  return {
    status: read.status, observedAt: context.asOf, history: readHistory(context, read),
    emergencyStop: stop && sameAgentAdminScope(context, stop.scope) && typeof stop.active === 'boolean' ? stop.active : null
  };
}
