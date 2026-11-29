import {useId} from 'react';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import type {AgentProfile} from './agent-admin-profiles';
import type {AgentAdminContext} from './agent-admin-scope';
import {agentOpsPresenceCopy, readAgentOpsPresence, readRosterAgentOpsPresence,
  type AgentOpsPresenceCopyPack, type AgentOpsPresenceObservation} from './agent-ops-presence';

interface PresenceProps {
  context: AgentAdminContext | null;
  profile: AgentProfile;
  observation?: AgentOpsPresenceObservation | null;
  copyPack?: AgentOpsPresenceCopyPack;
}

export function AgentOpsPresenceSummary({context, profile, observation, copyPack}: PresenceProps) {
  const read = readRosterAgentOpsPresence(context, profile, observation);
  const t = createTranslator(agentOpsPresenceCopy, copyPack);
  if (read.state !== 'ready') return <>{t(read.state)}</>;
  const state = t(read.stopped ? 'stopped' : read.presence);
  return <>{read.freshness === 'stale' ? t('staleState', {state}) : state}</>;
}

export function AgentOpsPresence({context, profile, observation, copyPack}: PresenceProps) {
  const heading = useId();
  const read = readAgentOpsPresence(context, profile, observation);
  const t = createTranslator(agentOpsPresenceCopy, copyPack);
  const time = (at: string) => <time dateTime={at}>{t('utcTime', {timestamp: formatTimestamp(at, 'UTC')})}</time>;
  return <section aria-labelledby={heading}>
    <h3 id={heading}>{t('heading')}</h3>
    {read.state === 'ready' ? <dl className="staff-float-balances">
      <div><dt>{t('signal')}</dt><dd>{t(read.stopped ? 'stopped' : read.presence)}</dd></div>
      <div><dt>{t('freshness')}</dt><dd>{t(read.freshness)}</dd></div>
      <div><dt>{t('observed')}</dt><dd>{time(read.observedAt)}</dd></div>
      {'lastActivityAt' in read && <div><dt>{t('activity')}</dt><dd>{read.lastActivityAt ? time(read.lastActivityAt) : t('missingActivity')}</dd></div>}
    </dl> : <p>{t(read.state)}</p>}
  </section>;
}
