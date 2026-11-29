import {useId} from 'react';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {agentAdminContexts, type AgentAdminContext} from './agent-admin-scope';
import {agentRosterFixture, readAgentRoster} from './agent-admin-profiles';
import {agentOpsWorkHref, readAgentOpsWork, type AgentWorkSnapshot} from './agent-ops-work';
import './agent-ops-work.css';
import {StaffDeposits} from './StaffDeposits';
import {StaffWithdrawals} from './StaffWithdrawals';

export const agentOpsWorkCopy = {
  heading: 'Open assignments', deposits: 'Open deposits', withdrawals: 'Open withdrawals',
  depositLink: 'View assigned deposits', withdrawalLink: 'View assigned withdrawals',
  partial: 'Partial observation. The total is unavailable.', stale: 'Last observation is stale. The current total is unavailable.',
  unavailable: 'Assignment observation unavailable.', observed: 'Observed at', utc: 'UTC',
  AWAITING_PAYMENT: 'Awaiting payment', PAYMENT_SUBMITTED: 'Payment submitted', CONFIRMED: 'Confirmed',
  EXPIRED: 'Expired', PAYMENT_NOT_FOUND: 'Payment not found', AGENT_ASSIGNED: 'Agent assigned', PROCESSING: 'Processing',
  FROZEN_FOR_REVIEW: 'Frozen for review', PAYOUT_CLAIMED: 'Payout claimed',
  filtered: 'Open assignments for {ref}', unavailableList: 'Assigned worklist unavailable.',
  back: 'Back to Agent administration'
} as const;

type CopyPack = Partial<Record<keyof typeof agentOpsWorkCopy, string>>;
type Translate = ReturnType<typeof createTranslator<typeof agentOpsWorkCopy>>;
const kinds = ['deposits', 'withdrawals'] as const;

function ObservedAt({at, t}: {at: string; t: Translate}) {
  return <p>{t('observed')} <time dateTime={at}>{formatTimestamp(at, 'UTC')} {t('utc')}</time></p>;
}

export function AgentOpsWork({context, publicRef, snapshot, copyPack}: {
  context: AgentAdminContext; publicRef: string; snapshot?: AgentWorkSnapshot | null; copyPack?: CopyPack
}) {
  const t = createTranslator(agentOpsWorkCopy, copyPack);
  const work = readAgentOpsWork(context, publicRef, snapshot);
  const title = useId();
  if (kinds.every(kind => work[kind].state === 'denied')) return null;
  return <section aria-labelledby={title}>
    <h3 id={title}>{t('heading')}</h3>
    {kinds.map(kind => {
      const field = work[kind];
      if (field.state === 'denied') return null;
      return <div key={kind}>
        <h4>{t(kind)}{field.state === 'ready' && <> · {field.count}</>}</h4>
        {field.observedAt && <ObservedAt at={field.observedAt} t={t}/>}
        {field.state === 'ready' ? <>
          {field.breakdown.length > 0 && <dl className="reason-facts">
            {field.breakdown.map(([state, count]) => <div key={state}><dt>{t(state)}</dt><dd>{count}</dd></div>)}
          </dl>}
          <a className="agent-work-link" href={agentOpsWorkHref(kind, publicRef)}>{t(kind === 'deposits' ? 'depositLink' : 'withdrawalLink')}</a>
        </> : <p>{t(field.state)}</p>}
      </div>;
    })}
  </section>;
}

export function resolveAgentWorkDestination(context: AgentAdminContext | null, params: URLSearchParams) {
  const kind = params.get('agent-work');
  if (params.getAll('agent-work').length !== 1 || params.getAll('agent-ref').length !== 1
    || (kind !== 'deposits' && kind !== 'withdrawals') || !context) return null;
  const roster = readAgentRoster(context, agentRosterFixture);
  if (roster.state !== 'ready') return null;
  // An address selects only a member of the currently authorized roster. The reference supplies no scope or grants.
  const profile = roster.rows.find(row => row.publicRef === params.get('agent-ref'));
  if (!profile) return null;
  const {agent, revision, asOf} = profile.scope;
  const subject = {...context, agent, revision, asOf};
  const {deposits, withdrawals} = readAgentOpsWork(subject, profile.publicRef);
  if (kind === 'deposits' && deposits.state === 'ready') {
    return {kind, publicRef: profile.publicRef, view: deposits.view,
      listOnly: !subject.grants.includes('deposits.view_details')} as const;
  }
  if (kind === 'withdrawals' && withdrawals.state === 'ready') {
    return {kind, publicRef: profile.publicRef, view: withdrawals.view,
      listOnly: !subject.grants.includes('withdrawals.view_details')} as const;
  }
  return null;
}

export function AgentOpsWorkDestination({context = agentAdminContexts.current, copyPack, depositCopyPack, withdrawalCopyPack}: {
  context?: AgentAdminContext | null; copyPack?: CopyPack;
  depositCopyPack?: React.ComponentProps<typeof StaffDeposits>['copyPack'];
  withdrawalCopyPack?: React.ComponentProps<typeof StaffWithdrawals>['copyPack']
}) {
  const t = createTranslator(agentOpsWorkCopy, copyPack);
  const destination = resolveAgentWorkDestination(context, new URLSearchParams(window.location.search));
  const back = <a className="agent-work-link" href={window.location.pathname + '#agent-administration'}>{t('back')}</a>;
  if (!destination) return <><p role="status">{t('unavailableList')}</p>{back}</>;
  return <>
    <h2>{t('filtered', {ref: destination.publicRef})}</h2>
    {destination.kind === 'deposits' ? <StaffDeposits view={destination.view} copyPack={depositCopyPack} listOnly={destination.listOnly}/>
      : <StaffWithdrawals view={destination.view} copyPack={withdrawalCopyPack}
          listOnly={destination.listOnly}/>}
    {back}
  </>;
}
