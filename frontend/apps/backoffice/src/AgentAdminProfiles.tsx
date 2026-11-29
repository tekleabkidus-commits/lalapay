import {useId, useState, type ReactNode} from 'react';
import {Button, ChoiceField, ResponsiveTable} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {agentAdminContexts, canReadAgentAdmin, type AgentAdminContext} from './agent-admin-scope';
import {agentRosterFixture, agentStatuses, profileAvailableFloat, readAgentRoster,
  type AgentProfile, type AgentRoster} from './agent-admin-profiles';

export const agentAdminProfileCopy = {
  heading: 'Agent administration', roster: 'Agent roster', profile: 'Agent profile', reference: 'Agent reference',
  identity: 'Masked identity', status: 'Lifecycle status', filter: 'Filter agents by status', all: 'All statuses',
  noMatches: 'No agents match this status.', empty: 'No agents in this roster.', denied: 'Agent profile access unavailable.',
  unavailable: 'Agent roster unavailable.', balance: 'Available float', missingBalance: 'Unavailable',
  position: 'Agent type', subAgent: 'Sub-agent', agent: 'Agent', observed: 'Profile observed', utc: 'UTC',
  ACTIVE: 'Active', PENDING: 'Pending', SUSPENDED: 'Suspended', BLOCKED: 'Blocked', RISK_FROZEN: 'Risk frozen'
} as const;

interface Props {
  context?: AgentAdminContext | null;
  roster?: AgentRoster | null;
  onSelect?: (context: AgentAdminContext) => void;
  copyPack?: Partial<Record<keyof typeof agentAdminProfileCopy, string>>;
  children?: (context: AgentAdminContext) => ReactNode;
}

export function AgentAdminProfiles({context, roster = agentRosterFixture, onSelect, copyPack, children}: Props) {
  const [local, setLocal] = useState(agentAdminContexts.current);
  const title = useId();
  const active = context === undefined ? local : context;
  const t = createTranslator(agentAdminProfileCopy, copyPack);
  const result = readAgentRoster(active, roster);
  return <section className="panel spaced-panel" id="agent-administration" aria-labelledby={title}>
    <h2 id={title}>{t('heading')}</h2>
    {result.state === 'ready' && active
      ? <ProfileList key={JSON.stringify([active.realm, active.tenant, active.staff, active.session, active.grants])}
          rows={result.rows} selected={result.selected} context={active} t={t}
          selectable={context === undefined || !!onSelect} onSelect={profile => {
            const {agent, revision, asOf} = profile.scope;
            const next = {...active, agent, revision, asOf};
            if (context === undefined) setLocal(next);
            onSelect?.(next);
          }}>{children}</ProfileList>
      : <p role="status">{t(result.state === 'ready' ? 'unavailable' : result.state)}</p>}
  </section>;
}

interface ListProps {
  rows: readonly AgentProfile[];
  selected: AgentProfile;
  context: AgentAdminContext;
  t: (key: keyof typeof agentAdminProfileCopy) => string;
  selectable: boolean;
  onSelect: (row: AgentProfile) => void;
  children?: Props['children'];
}

function ProfileList({rows, selected, context, t, selectable, onSelect, children}: ListProps) {
  const [filter, setFilter] = useState('all');
  const visible = rows.filter(row => filter === 'all' || row.status === filter);
  const balance = canReadAgentAdmin(context, 'agents.view_balance');
  const showProfile = visible.includes(selected);
  return <>
    <ChoiceField label={t('filter')} value={filter} onChange={setFilter}
      options={[{value: 'all', label: t('all')}, ...agentStatuses.map(status => ({value: status, label: t(status)}))]}/>
    {visible.length ? <ResponsiveTable caption={t('roster')}
      columns={[t('reference'), t('status'), ...(balance ? [t('balance')] : [])]}
      rows={visible.map(row => ({
        key: row.publicRef,
        cells: [
          <Button disabled={!selectable} aria-pressed={row === selected} onClick={() => onSelect(row)}>{row.publicRef}</Button>,
          t(row.status),
          ...(balance ? [profileAvailableFloat(context, row) ?? t('missingBalance')] : [])
        ]
      }))}/> : <p role="status">{t('noMatches')}</p>}
    {showProfile && <div key={JSON.stringify([context.agent, context.revision, context.asOf])}>
      <h3>{t('profile')} · {selected.publicRef}</h3>
      <dl className="staff-float-balances">
        <div><dt>{t('identity')}</dt><dd>{selected.maskedIdentity}</dd></div>
        <div><dt>{t('position')}</dt><dd>{t(selected.subAgent ? 'subAgent' : 'agent')}</dd></div>
        <div><dt>{t('status')}</dt><dd>{t(selected.status)}</dd></div>
        <div><dt>{t('observed')}</dt><dd><time dateTime={context.asOf}>{formatTimestamp(context.asOf, 'UTC')} {t('utc')}</time></dd></div>
      </dl>
      {children?.(context)}
    </div>}
  </>;
}
