import React from 'react';
import {decodeCheckout, type CheckoutViewer} from '@lalapay/api-client';
import {createTranslator, formatMoney} from '@lalapay/shared-utils';
import {DepositStatus} from './DepositStatus';
import {WithdrawalStatus} from './WithdrawalStatus';
import {appCopy} from './app-copy';

export function OfflineCheckout({viewer, observation}: {viewer:CheckoutViewer; observation:unknown}) {
  const result = decodeCheckout(observation,viewer);
  const t = createTranslator(appCopy,{});
  if (!result) return <main><h1>Checkout status unavailable</h1></main>;
  const {status, observedAt} = result;
  return <main><h1>Checkout status</h1><p>Synthetic records read from an isolated SQLite database.</p>
    {status === 'confirmed'
      ? <DepositStatus deposit={{status, observedAt, requested:result.requested, credited:result.credited,
          currency:result.currency, method:result.method}} stale={false} t={t}/>
      : <dl><dt>{t('requestedAmount')}</dt><dd>{formatMoney(result.requested,result.currency)}</dd></dl>}
    {status === 'submitted' && <DepositStatus deposit={{status, observedAt, submittedAt:result.submittedAt}} stale={false} t={t}/>}
    {(status === 'paymentWindowExpired' || status === 'paymentNotFound') && <>
      <DepositStatus deposit={{status, observedAt}} stale={false} t={t}/>
      <p>{t('publicDepositReference')} <strong>{result.publicReference}</strong></p>
    </>}
    {status === 'confirming' && <DepositStatus deposit={{status, observedAt}} stale={false} t={t}/>}
    {status === 'instructionsUnavailable' && <section><h2>Payment instructions unavailable</h2></section>}
    {status === 'withdrawalPaid' && <WithdrawalStatus withdrawal={{status:'confirmed',finality:'payoutFinal',observedAt,
      destinationSuffix:result.destinationSuffix}} stale={false} t={t}/>}
    {status === 'withdrawalCancelled' && <WithdrawalStatus withdrawal={{status:'cancelled',finality:'releaseFinal',observedAt,
      category:result.category}} stale={false} t={t}/>}
    {status === 'withdrawalCancellationPending' && <section><h2>{t('cancellationPendingTitle')}</h2><p>{t('cancellationPendingExplanation')}</p></section>}
    {(status === 'findingAgent' || status === 'processing') && <WithdrawalStatus withdrawal={{status,observedAt,elapsedMinutes:null}} stale={false} t={t}/>}
    {status === 'holdPending' && <WithdrawalStatus withdrawal={{status:'HOLD_PENDING',observedAt}} stale={false} t={t}/>}
  </main>;
}
