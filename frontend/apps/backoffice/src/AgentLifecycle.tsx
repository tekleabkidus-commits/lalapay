import {useId} from 'react';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import type {AgentAdminContext} from './agent-admin-scope';
import {agentLifecycleCopy, lifecycleDisposition, lifecycleLabels, type LifecycleCopyPack} from './agent-lifecycle-copy';
import {readAgentLifecycle, type LifecycleRead} from './agent-lifecycle';
import {selectedLifecycleRead} from './agent-lifecycle-fixtures';
import './agent-lifecycle.css';

export {agentLifecycleCopy};
export function AgentLifecycle({context, read, copyPack}: {
  context: AgentAdminContext; read?: LifecycleRead | null; copyPack?: LifecycleCopyPack
}) {
  const heading = useId(), t = createTranslator(agentLifecycleCopy, copyPack);
  const lifecycle = readAgentLifecycle(context, read === undefined ? selectedLifecycleRead(context) : read);
  const time = (at: string) => <time dateTime={at}>{t('utcTime', {timestamp: formatTimestamp(at, 'UTC')})}</time>;
  return <section aria-labelledby={heading} className="agent-lifecycle">
    <h3 id={heading}>{t('heading')}</h3>
    {lifecycle ? <>
      <dl>
        <dt>{t('status')}</dt><dd>{t(lifecycleLabels[lifecycle.status])}</dd>
        <dt>{t('observed')}</dt><dd>{time(lifecycle.observedAt)}</dd>
      </dl>
      <ul>{lifecycleDisposition[lifecycle.status].map(key => <li key={key}>{t(key)}</li>)}</ul>
      <h4>{t('restrictions')}</h4>
      <dl>
        <dt>{t('stop')}</dt>
        <dd>{t(lifecycle.emergencyStop === null ? 'missingStop' : lifecycle.emergencyStop ? 'activeStop' : 'clearStop')}</dd>
        <dt>{t('debt')}</dt><dd>{t('missingDebt')}</dd>
      </dl>
      <h4>{t('history')}</h4>
      {lifecycle.history.state === 'denied' ? <p>{t('deniedHistory')}</p>
        : lifecycle.history.state === 'missing' ? <p>{t('missingHistory')}</p>
        : lifecycle.history.rows.length === 0 ? <p>{t('emptyHistory')}</p>
        : <ol>{lifecycle.history.rows.map(row => <li key={row.at}>
          <details><summary>{t('transition', {from: t(lifecycleLabels[row.from]), to: t(lifecycleLabels[row.to])})} · {time(row.at)}</summary>
            <dl>
              <dt>{t('reason')}</dt><dd>{row.reason ?? t('missingReason')}</dd>
              <dt>{t('evidence')}</dt><dd>{row.evidenceSummary ?? t('missingEvidence')}</dd>
            </dl>
            {row.disposition && <dl>
              <dt>{t('disposition')}</dt>
              <dd>{row.disposition.state === 'recorded'
                ? <>{t('withdrawalMoved', {reference: row.disposition.reference})} {t('observed')} {time(row.disposition.observedAt)}</>
                : t(row.disposition.state === 'denied' ? 'deniedWithdrawal' : 'missingWithdrawal')}</dd>
            </dl>}
            <p><strong>{t('workRules')}</strong></p>
            <ul>{lifecycleDisposition[row.to].map(key => <li key={key}>{t(key)}</li>)}</ul>
          </details>
        </li>)}</ol>}
    </> : <p>{t('unavailable')}</p>}
  </section>;
}

export default AgentLifecycle;
