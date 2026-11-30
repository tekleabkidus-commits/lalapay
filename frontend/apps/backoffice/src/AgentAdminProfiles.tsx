import {useId, useState, type ComponentProps, type ReactNode} from 'react';
import {Button, ChoiceField, ResponsiveTable} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {agentAdminContexts, canReadAgentAdmin, type AgentAdminContext} from './agent-admin-scope';
import {agentOpsPresenceCopy, agentPresenceStates, readRosterAgentOpsPresence,
  type AgentOpsPresenceCopyPack} from './agent-ops-presence';
import {AgentOpsPresenceSummary} from './agent-ops-presence-panel';
import {readAgentOpsWork, canReadAgentOpsWork, agentOpsWorkHref} from './agent-ops-work';
import {AgentOpsRankSummary} from './agent-ops-ranking-panel';
import {canReadAgentRank, readAgentRankSummary} from './agent-ops-ranking';
import './agent-roster.css';
import {agentRosterFixture, agentStatuses, profileAvailableFloat, readAgentRoster,
  type AgentProfile, type AgentRoster} from './agent-admin-profiles';

export const agentAdminProfileCopy = {
  heading: 'Agent administration', roster: 'Agent roster', profile: 'Agent profile', reference: 'Agent reference',
  identity: 'Masked identity', status: 'Lifecycle status', filter: 'Filter agents by status', all: 'All statuses',
  noMatches: 'No agents match this status.', empty: 'No agents in this roster.', denied: 'Agent profile access unavailable.',
  unavailable: 'Agent roster unavailable.', balance: 'Available float', missingBalance: 'Unavailable',
  position: 'Agent type', subAgent: 'Sub-agent', agent: 'Agent', observed: 'Profile observed', utc: 'UTC',
  presence: 'Presence', filterPresence: 'Filter agents by presence', allPresence: 'All presence states',
  filterWork: 'Filter agents by open assignments', allWork: 'All assignments', withDeposits: 'With open deposits',
  withoutDeposits: 'With no open deposits', withWithdrawals: 'With open withdrawals', withoutWithdrawals: 'With no open withdrawals',
  deposits: 'Open deposits', withdrawals: 'Open withdrawals', depositRank: 'Deposit rank', withdrawalRank: 'Withdrawal rank',
  partial: 'Incomplete', staleWork: 'Stale', noFilteredMatches: 'No agents match these filters.',
  sort: 'Sort agents by', referenceAscending: 'Agent reference (A–Z)', referenceDescending: 'Agent reference (Z–A)',
  mostDeposits: 'Most open deposits', mostWithdrawals: 'Most open withdrawals',
  bestDepositRank: 'Best deposit rank', bestWithdrawalRank: 'Best withdrawal rank',
  workLink: '{kind} for {agent} ({count})', worklist: 'Assigned worklist',
  ACTIVE: 'Active', PENDING: 'Pending', SUSPENDED: 'Suspended', BLOCKED: 'Blocked', RISK_FROZEN: 'Risk frozen'
} as const;

interface Props {
  context?: AgentAdminContext | null;
  roster?: AgentRoster | null;
  onSelect?: (context: AgentAdminContext) => void;
  copyPack?: Partial<Record<keyof typeof agentAdminProfileCopy, string>>;
  presenceCopy?: AgentOpsPresenceCopyPack;
  rankingCopy?: ComponentProps<typeof AgentOpsRankSummary>['copyPack'];
  children?: (context: AgentAdminContext, profile: AgentProfile) => ReactNode;
}

export function AgentAdminProfiles({context, roster = agentRosterFixture, onSelect, copyPack, presenceCopy, rankingCopy, children}: Props) {
  const [local, setLocal] = useState(agentAdminContexts.current);
  const title = useId();
  const active = context === undefined ? local : context;
  const t = createTranslator(agentAdminProfileCopy, copyPack);
  const result = readAgentRoster(active, roster);
  return <section className="panel spaced-panel" id="agent-administration" aria-labelledby={title}>
    <h2 id={title}>{t('heading')}</h2>
    {result.state === 'ready' && active
      ? <ProfileList key={JSON.stringify([active.realm, active.tenant, active.staff, active.session, active.grants])}
          presenceCopy={presenceCopy} rankingCopy={rankingCopy} rows={result.rows} selected={result.selected} context={active} t={t}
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
  t: (key: keyof typeof agentAdminProfileCopy, args?: Record<string, string>) => string;
  presenceCopy?: AgentOpsPresenceCopyPack;
  rankingCopy?: ComponentProps<typeof AgentOpsRankSummary>['copyPack'];
  selectable: boolean;
  onSelect: (row: AgentProfile) => void;
  children?: Props['children'];
}

export function agentRosterAccess(context: AgentAdminContext) {
  return {
    presence: canReadAgentAdmin(context, 'presence.view'),
    deposits: canReadAgentOpsWork(context, 'deposits'),
    withdrawals: canReadAgentOpsWork(context, 'withdrawals'),
    rank: canReadAgentRank(context),
    balance: canReadAgentAdmin(context, 'agents.view_balance')
  };
}

function ProfileList({rows, selected, context, t, presenceCopy, rankingCopy, selectable, onSelect, children}: ListProps) {
  const [filter, setFilter] = useState('all');
  const [presenceFilter, setPresenceFilter] = useState('all');
  const [workFilter, setWorkFilter] = useState('all');
  const [sort, setSort] = useState('referenceAscending');
  const access = agentRosterAccess(context);
  const p = createTranslator(agentOpsPresenceCopy, presenceCopy);
  const workChoices = [
    ...(access.deposits ? ['withDeposits', 'withoutDeposits'] as const : []),
    ...(access.withdrawals ? ['withWithdrawals', 'withoutWithdrawals'] as const : [])
  ];
  const sortChoices = ['referenceAscending', 'referenceDescending',
    ...(access.deposits ? ['mostDeposits'] as const : []),
    ...(access.withdrawals ? ['mostWithdrawals'] as const : []),
    ...(access.rank ? ['bestDepositRank', 'bestWithdrawalRank'] as const : [])
  ] as const;
  const projected = rows.map(profile => {
    // Roster validation binds every peer to this staff and session. Preserve active grants.
    const {agent, revision, asOf} = profile.scope;
    const subject = {...context, agent, revision, asOf};
    const presence = access.presence ? readRosterAgentOpsPresence(context, profile) : null;
    const work = access.deposits || access.withdrawals ? readAgentOpsWork(subject, profile.publicRef) : null;
    const rank = access.rank ? readAgentRankSummary(subject, undefined, profile.publicRef) : null;
    return {profile, subject, presence: presence?.state === 'ready' && presence.freshness === 'current' ? presence.presence : null,
      deposits: work?.deposits, withdrawals: work?.withdrawals, rank};
  });
  type Row = typeof projected[number];
  function count(row: Row, kind: 'deposits' | 'withdrawals') {
    const read = row[kind];
    return read?.state === 'ready' ? read.count : null;
  }
  function sortValue(row: Row) {
    switch (sort) {
      case 'mostDeposits': return count(row, 'deposits');
      case 'mostWithdrawals': return count(row, 'withdrawals');
      case 'bestDepositRank': return row.rank?.deposit ?? null;
      case 'bestWithdrawalRank': return row.rank?.withdrawal ?? null;
      default: return null;
    }
  }
  const visible = projected.filter(row => {
    if (filter !== 'all' && row.profile.status !== filter) return false;
    if (presenceFilter !== 'all' && row.presence !== presenceFilter) return false;
    switch (workFilter) {
      case 'withDeposits': return (count(row, 'deposits') ?? 0) > 0;
      case 'withoutDeposits': return count(row, 'deposits') === 0;
      case 'withWithdrawals': return (count(row, 'withdrawals') ?? 0) > 0;
      case 'withoutWithdrawals': return count(row, 'withdrawals') === 0;
      default: return true;
    }
  }).sort((a, b) => {
    const lhs = sortValue(a), rhs = sortValue(b);
    if (lhs === null && rhs !== null) return 1;
    if (lhs !== null && rhs === null) return -1;
    if (lhs !== null && rhs !== null && lhs !== rhs) {
      return sort === 'mostDeposits' || sort === 'mostWithdrawals' ? rhs - lhs : lhs - rhs;
    }
    const order = a.profile.publicRef.localeCompare(b.profile.publicRef, 'en');
    return sort === 'referenceDescending' ? -order : order;
  });
  function workCell(row: Row, kind: 'deposits' | 'withdrawals') {
    const n = count(row, kind);
    if (n === null) {
      const state = row[kind]?.state;
      return t(state === 'partial' ? 'partial' : state === 'stale' ? 'staleWork' : 'missingBalance');
    }
    const ref = row.profile.publicRef;
    return <a className="agent-work-link" href={agentOpsWorkHref(kind, ref)}
      aria-label={t('workLink', {count: String(n), kind: t(kind), agent: ref})}>{n}</a>;
  }
  const showProfile = visible.some(row => row.profile === selected);
  return <>
    <div className="agent-roster-controls">
      <ChoiceField label={t('filter')} value={filter} onChange={setFilter}
        options={[{value: 'all', label: t('all')}, ...agentStatuses.map(status => ({value: status, label: t(status)}))]}/>
      {access.presence && <ChoiceField label={t('filterPresence')} value={presenceFilter} onChange={setPresenceFilter}
        options={[{value: 'all', label: t('allPresence')}, ...agentPresenceStates.map(value => ({value, label: p(value)}))]}/>}
      {workChoices.length > 0 && <ChoiceField label={t('filterWork')} value={workFilter} onChange={setWorkFilter}
        options={[{value: 'all', label: t('allWork')}, ...workChoices.map(value => ({value, label: t(value)}))]}/>}
      <ChoiceField label={t('sort')} value={sort} onChange={setSort} options={sortChoices.map(value => ({value, label: t(value)}))}/>
    </div>
    {visible.length ? <div className="agent-roster-table"><ResponsiveTable caption={t('roster')}
      columns={[t('reference'), t('status'), ...(access.presence ? [t('presence')] : []),
        ...(access.balance ? [t('balance')] : []), ...(access.deposits ? [t('deposits')] : []),
        ...(access.withdrawals ? [t('withdrawals')] : []), ...(access.rank ? [t('depositRank'), t('withdrawalRank')] : [])]}
      rows={visible.map(row => ({
        key: row.profile.publicRef,
        cells: [
          <Button disabled={!selectable} aria-pressed={row.profile === selected} onClick={() => onSelect(row.profile)}>{row.profile.publicRef}</Button>,
          t(row.profile.status),
          ...(access.presence ? [<AgentOpsPresenceSummary context={context} profile={row.profile} copyPack={presenceCopy}/>] : []),
          ...(access.balance ? [profileAvailableFloat(context, row.profile) ?? t('missingBalance')] : []),
          ...(access.deposits ? [workCell(row, 'deposits')] : []), ...(access.withdrawals ? [workCell(row, 'withdrawals')] : []),
          ...(access.rank ? (['DEPOSIT', 'WITHDRAWAL'] as const).map(domain => <AgentOpsRankSummary
            context={row.subject} publicRef={row.profile.publicRef} domain={domain} copyPack={rankingCopy}/>) : [])
        ]
      }))}/></div> : <p role="status">{t(presenceFilter === 'all' && workFilter === 'all' ? 'noMatches' : 'noFilteredMatches')}</p>}
    {showProfile && <div key={JSON.stringify([context.agent, context.revision, context.asOf])}>
      <h3>{t('profile')} · {selected.publicRef}</h3>
      <dl className="staff-float-balances">
        <div><dt>{t('identity')}</dt><dd>{selected.maskedIdentity}</dd></div>
        <div><dt>{t('position')}</dt><dd>{t(selected.subAgent ? 'subAgent' : 'agent')}</dd></div>
        <div><dt>{t('status')}</dt><dd>{t(selected.status)}</dd></div>
        <div><dt>{t('observed')}</dt><dd><time dateTime={context.asOf}>{formatTimestamp(context.asOf, 'UTC')} {t('utc')}</time></dd></div>
      </dl>
      {children?.(context, selected)}
    </div>}
  </>;
}
