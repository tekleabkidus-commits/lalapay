import {useId} from 'react';
import {Notice} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {canReadAgentAdmin, type AgentAdminContext} from './agent-admin-scope';
import {paymentAccountObservation} from './agent-payment-account-fixtures';
import {readAgentPaymentAccounts} from './agent-payment-accounts';

export const paymentAccountCopy = {
  heading: 'Payment accounts', empty: 'This agent has no payment accounts.', unavailable: 'Payment accounts unavailable',
  observed: 'Observed', current: 'Current version {number}', version: 'Version {number}', created: 'Created',
  accountStatus: 'Account status', approvalStatus: 'Version approval', previous: 'Previous versions',
  noPrevious: 'This account has no previous versions.', missingHistory: 'Version history unavailable.',
  mode: 'Approval mode at request', decided: 'Decided', missingApproval: 'Approval request details unavailable.',
  snapshot: 'Assigned deposits keep the account details shown at assignment.',
  BANK_TRANSFER: 'Bank transfer', MOBILE_MONEY: 'Mobile money',
  ACTIVE: 'Active', INACTIVE: 'Inactive', REMOVED: 'Removed', PENDING_APPROVAL: 'Pending approval',
  PENDING: 'Pending', APPROVED: 'Approved', REJECTED: 'Rejected',
  AUTO_APPROVE: 'Automatic approval', ADMIN_APPROVAL_REQUIRED: 'Staff approval required'
} as const;

type CopyPack = Partial<Record<keyof typeof paymentAccountCopy, string>>;
type DisplayAccount = NonNullable<ReturnType<typeof readAgentPaymentAccounts>>[number];

function Timestamp({value}: {value: string}) {
  return <time dateTime={value}>{formatTimestamp(value, 'UTC')} UTC</time>;
}

export function AgentPaymentAccounts({context, copyPack}: {context: AgentAdminContext; copyPack?: CopyPack}) {
  const heading = useId();
  const t = createTranslator(paymentAccountCopy, copyPack);
  const accounts = readAgentPaymentAccounts(context, paymentAccountObservation(context));
  const history = canReadAgentAdmin(context, 'agent_payment_accounts.view_history');
  const approvals = canReadAgentAdmin(context, 'agent_payment_accounts.approve');

  function versionFacts(version: DisplayAccount['current']) {
    return <dl className="staff-float-balances">
      <div><dt>{t('created')}</dt><dd><Timestamp value={version.createdAt}/></dd></div>
      <div><dt>{t('approvalStatus')}</dt><dd>{t(version.approvalStatus)}</dd></div>
      {approvals && (version.approval ? <>
        <div><dt>{t('mode')}</dt><dd>{t(version.approval.modeApplied)}</dd></div>
        {version.approval.decidedAt && <div><dt>{t('decided')}</dt><dd><Timestamp value={version.approval.decidedAt}/></dd></div>}
      </> : <div><dt>{t('mode')}</dt><dd>{t('missingApproval')}</dd></div>)}
    </dl>;
  }

  return <section className="panel spaced-panel" aria-labelledby={heading}>
    <h3 id={heading}>{t('heading')}</h3>
    {accounts === null ? <Notice title={t('unavailable')}/> : accounts.length === 0 ? <p>{t('empty')}</p> :
      <div key={JSON.stringify([context.tenant, context.staff, context.session, context.agent, context.revision, context.asOf, history, approvals])}>
        <p>{t('observed')} <Timestamp value={context.asOf}/></p>
        {accounts.map((account, index) => <article key={index}>
          <h4>{t(account.method)} · {account.current.mask}</h4>
          <p>{t('accountStatus')} · {t(account.status)}</p>
          <h5>{t('current', {number: String(account.current.number)})}</h5>
          {versionFacts(account.current)}
          {history && <details><summary>{t('previous')}</summary>
            {account.previous === null ? <p>{t('missingHistory')}</p> : account.previous.length === 0 ?
              <p>{t('noPrevious')}</p> : account.previous.map(version => <div key={version.number}>
                <h5>{t('version', {number: String(version.number)})} · {version.mask}</h5>
                {versionFacts(version)}
              </div>)}
          </details>}
        </article>)}
        <p>{t('snapshot')}</p>
      </div>}
  </section>;
}
