import React from 'react';
import {decodeAgentSelf, decodeAssignedWithdrawal, type AssignedWithdrawalViewer, type AgentSelfViewer} from '@lalapay/api-client';
import {FloatOverview} from './FloatOverview';
import type {AgentFloatView} from './agent-float';

export function OfflineOwnAccount({viewer, observation}: {viewer:AgentSelfViewer; observation:unknown}) {
  const own = decodeAgentSelf(observation, viewer);
  let view:AgentFloatView | null = null;
  if (own) {
    const {tenant, agent, account, session, asOf, revision} = viewer;
    const scope = {tenant, agent, account, currency:'ETB', minorUnits:2, revision, asOf};
    const ticket = {session, lifecycle:own.lifecycle, observedAt:asOf, state:'CURRENT' as const};
    view = {...scope, ...ticket, realm:'agent', access:'bound',
      response:{...ticket, snapshot:own.amounts ? {...scope, ...own.amounts} : null}};
  }
  return <main><h1>Your account</h1><p>Synthetic records read from an isolated SQLite database.</p>
    <FloatOverview view={view} example="current" setExample={()=>{}}/>
    {own && <section><h2>Your pending deposits</h2>{own.pendingDeposits === null ? <p>Assignment data unavailable</p>
      : own.pendingDeposits.length === 0 ? <p>No pending deposits</p> : <ul>{own.pendingDeposits.map(row =>
        <li key={row.reference}>{row.reference} · {row.status === 'PAYMENT_SUBMITTED' ? 'Payment submitted' : 'Awaiting payment'} · {row.requested} ETB</li>)}</ul>}</section>}
    {own && <section><h2>Your posted transfer movements</h2>
      {own.postedTransfers === null ? <p>Transfer movements unavailable</p> : own.postedTransfers.length === 0
        ? <p>No posted transfer movements</p> : <ul>{own.postedTransfers.map(leg => <li key={leg.reference}>
          <p>{leg.reference}</p><dl><dt>Movement</dt><dd>{leg.movement} ETB</dd>
            <dt>Your balance after posting</dt><dd>{leg.balanceAfter} ETB</dd>
            <dt>Posted at</dt><dd><time dateTime={leg.postedAt}>{leg.postedAt}</time></dd></dl></li>)}</ul>}
    </section>}
    {own && <section><h2>Approved payment account</h2>
      <p>{own.paymentVersion ? own.paymentVersion.method + ' · version ' + own.paymentVersion.number : 'Unavailable'}</p>
    </section>}
  </main>;
}

export function OfflineOwnWithdrawal({viewer,observation}:{viewer:AssignedWithdrawalViewer;observation:unknown}) {
  const row = viewer.realm === 'agent' ? decodeAssignedWithdrawal(observation,viewer) : null;
  if (!row) return <main><h1>Withdrawal unavailable</h1></main>;
  return <main><h1>Your assigned withdrawal</h1><p>{row.reference} · {row.amount} ETB</p>
    <h2>{row.status === 'paid' ? 'Payout confirmed' : row.status === 'claimRecorded' ? 'Payout claim recorded' : 'Withdrawal cancelled'}</h2>
    {row.status === 'cancelledWithAttestation' && <p>Your unpaid attestation was recorded.</p>}
  </main>;
}
