import {compareUtcTimestamps} from '@lalapay/shared-utils';
import {agentStatuses, type AgentProfile, type AgentStatus} from './agent-admin-profiles';
import {agentAdminContexts, canReadAgentAdmin, sameAgentAdminScope,
  type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';

export const agentPresenceStates = ['ACTIVE', 'IDLE', 'AWAY', 'BUSY', 'OFFLINE', 'LIFECYCLE_RESTRICTED'] as const;
export type AgentPresenceState = typeof agentPresenceStates[number];

// A synthetic, staff-safe snapshot of effective presence. No device inputs or routing decision are consumed here.
export interface AgentOpsPresenceObservation {
  scope: AgentAdminScope;
  publicRef: string;
  lifecycle: AgentStatus;
  presence: AgentPresenceState;
  emergencyStopped: boolean | null;
  freshness: 'current' | 'stale';
  observedAt: string;
  lastActivityAt: string | null;
}

const {current, zero} = agentAdminContexts;
const fixtures: readonly AgentOpsPresenceObservation[] = [
  {scope: current, publicRef: 'AG-LOCAL-FLOAT', lifecycle: 'ACTIVE', presence: 'LIFECYCLE_RESTRICTED',
    emergencyStopped: true, freshness: 'current', observedAt: current.asOf, lastActivityAt: '2026-09-18T08:57:00Z'},
  {scope: zero, publicRef: 'AG-LOCAL-FLOAT-ZERO', lifecycle: 'PENDING', presence: 'LIFECYCLE_RESTRICTED',
    emergencyStopped: null, freshness: 'current', observedAt: zero.asOf, lastActivityAt: null}
];

export function agentOpsPresenceFixture(scope: AgentAdminScope) {
  return fixtures.find(entry => sameAgentAdminScope(scope, entry.scope)) ?? null;
}

type PresenceRead = {state: 'denied'} | {state: 'unavailable'} | {
  state: 'ready';
  freshness: AgentOpsPresenceObservation['freshness'];
  presence: AgentPresenceState;
  observedAt: string;
  lastActivityAt?: string | null;
  stopped: boolean;
};

function presenceAccess(context: AgentAdminContext | null): context is AgentAdminContext {
  return canReadAgentAdmin(context, 'agents.view') && canReadAgentAdmin(context, 'presence.view');
}

function projectPresence(context: AgentAdminContext, profile: AgentProfile, observation?: AgentOpsPresenceObservation | null): PresenceRead {
  const read = observation === undefined ? agentOpsPresenceFixture(profile.scope) : observation;
  if (!read || !sameAgentAdminScope(profile.scope, read.scope) || profile.publicRef !== read.publicRef
    || !agentStatuses.includes(read.lifecycle) || read.lifecycle !== profile.status
    || !agentPresenceStates.includes(read.presence) || !['current', 'stale'].includes(read.freshness)
    || (read.emergencyStopped !== null && typeof read.emergencyStopped !== 'boolean')) return {state: 'unavailable'};

  // The domain's effective state already includes restrictions. Refuse contradictory snapshots.
  const restricted = read.lifecycle !== 'ACTIVE' || read.emergencyStopped === true;
  if ((read.presence === 'LIFECYCLE_RESTRICTED') !== restricted
    || (read.lifecycle === 'ACTIVE' && read.emergencyStopped === null)) return {state: 'unavailable'};
  const includeActivity = canReadAgentAdmin(context, 'agents.view_activity');
  try {
    if (compareUtcTimestamps(read.observedAt, read.scope.asOf) > 0 ||
      (includeActivity && read.lastActivityAt !== null && compareUtcTimestamps(read.lastActivityAt, read.observedAt) > 0)) {
      return {state: 'unavailable'};
    }
  } catch {
    return {state: 'unavailable'};
  }
  return {state: 'ready', presence: read.presence, freshness: read.freshness, observedAt: read.observedAt,
    ...(includeActivity ? {lastActivityAt: read.lastActivityAt} : {}), stopped: read.emergencyStopped === true};
}

export function readAgentOpsPresence(context: AgentAdminContext | null, profile: AgentProfile,
  observation?: AgentOpsPresenceObservation | null): PresenceRead {
  if (!presenceAccess(context)) return {state: 'denied'};
  if (!sameAgentAdminScope(context, profile.scope)) return {state: 'unavailable'};
  return projectPresence(context, profile, observation);
}

// The roster owner authenticates each row. A peer row has its own revision and observation instant.
export function readRosterAgentOpsPresence(context: AgentAdminContext | null, profile: AgentProfile,
  observation?: AgentOpsPresenceObservation | null): PresenceRead {
  if (!presenceAccess(context)) return {state: 'denied'};
  const scope = profile.scope;
  if (!scope || context.tenant !== scope.tenant || context.staff !== scope.staff || context.session !== scope.session ||
    (context.agent === scope.agent && !sameAgentAdminScope(context, scope))) return {state: 'unavailable'};
  return projectPresence(context, profile, observation);
}

export const agentOpsPresenceCopy = {
  heading: 'Agent presence', signal: 'Presence', observed: 'Presence observed', activity: 'Last activity',
  missingActivity: 'Last activity unavailable', unavailable: 'Presence unavailable', denied: 'Presence access unavailable',
  freshness: 'Signal freshness', current: 'Current', stale: 'Stale', staleState: '{state} (stale)',
  ACTIVE: 'Active', IDLE: 'Idle', AWAY: 'Away', BUSY: 'Busy', OFFLINE: 'Offline',
  LIFECYCLE_RESTRICTED: 'Lifecycle restricted', stopped: 'Stopped by emergency control', utcTime: '{timestamp} UTC'
} as const;
export type AgentOpsPresenceCopyPack = Partial<Record<keyof typeof agentOpsPresenceCopy, string>>;
