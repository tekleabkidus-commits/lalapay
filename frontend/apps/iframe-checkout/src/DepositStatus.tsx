import React from 'react';
import {compareUtcTimestamps, formatMoney, tryFormatTimestamp} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import type {DepositPreview} from './deposit-preview';

type Translate = (key: keyof typeof appCopy, values?: Record<string, string>) => string;
type ConfirmedDeposit = Extract<DepositPreview, {status: 'confirmed'}>;

// Read the two independently supplied decimals as one receipt. A missing value cannot stand in for the other.
export function formatReceiptAmounts(deposit: ConfirmedDeposit) {
  const {requested, credited, currency} = deposit;
  // backend/11 §§3,6: the V1 posted-money projection is ETB with exactly two fractional digits.
  function isPostedAmount(value: unknown): value is string {
    return typeof value === 'string' && /^(?:0|[1-9]\d{0,15})\.\d{2}$/.test(value) && value !== '0.00';
  }
  if (currency !== 'ETB' || !isPostedAmount(requested) || !isPostedAmount(credited)) return null;
  return {requested: formatMoney(requested, currency), credited: formatMoney(credited, currency)};
}

export function depositObservationTimes(deposit: DepositPreview) {
  const observed = tryFormatTimestamp(deposit.observedAt, 'UTC');
  if (!observed) return null;
  if (deposit.status !== 'submitted') return {observed};

  const submitted = tryFormatTimestamp(deposit.submittedAt, 'UTC');
  if (!submitted || compareUtcTimestamps(deposit.submittedAt, deposit.observedAt) > 0) return null;
  const elapsedMinutes = (Date.parse(deposit.observedAt) - Date.parse(deposit.submittedAt)) / 60_000;
  return {observed, submitted, elapsedMinutes};
}

const statusTitle = {
  submitted: 'submittedTitle', confirming: 'confirmingTitle', confirmed: 'confirmedTitle',
  paymentNotFound: 'paymentNotFoundTitle', paymentWindowExpired: 'paymentWindowExpiredTitle',
} as const;
export function DepositStatus({deposit, stale, t}: {deposit: DepositPreview; stale: boolean; t: Translate}) {
  const times = depositObservationTimes(deposit);
  if (!times) return <section aria-label={t('boundDepositPreview')}><h2>{t('depositStatusUnavailable')}</h2></section>;
  const amounts = deposit.status === 'confirmed' ? formatReceiptAmounts(deposit) : null;
  const unavailable = deposit.status === 'confirmed' && !amounts;
  return <section aria-label={t('boundDepositPreview')}>
    <h2>{t(unavailable ? 'receiptUnavailable' : stale ? 'lastKnownStatus' : statusTitle[deposit.status])}</h2>
    {deposit.status === 'submitted' && <>
      <p>{t(stale ? 'lastKnownSubmitted' : 'waitingForConfirmation')}</p>
      <p>{t('submittedAt')} <time dateTime={deposit.submittedAt}>{times.submitted} UTC</time></p>
    </>}
    {deposit.status === 'confirming' && <p>{t(stale ? 'lastKnownConfirming' : 'confirmingDescription')}</p>}
    {deposit.status === 'paymentNotFound' && <>
      <p>{t(stale ? 'lastKnownNotFound' : 'paymentNotFoundDescription')}</p>
      <p>{t('paymentNotFoundHelp')}</p>
    </>}
    {deposit.status === 'paymentWindowExpired' && <>
      <p>{t(stale ? 'lastKnownWindowExpired' : 'paymentWindowExpiredDescription')}</p>
      <p>{t('paidAfterWindowHelp')}</p>
      <p>{t('unpaidAfterWindowHelp')}</p>
    </>}
    {(deposit.status==='paymentNotFound' || deposit.status==='paymentWindowExpired')
      && typeof deposit.publicReference==='string' && /^DP-LOCAL-[A-Z0-9-]+$/.test(deposit.publicReference)
      && <p>{t('publicDepositReference')} <strong>{deposit.publicReference}</strong></p>}
    {unavailable && <p>{t('receiptAmountsUnavailable')}</p>}
    {deposit.status === 'confirmed' && amounts && <>
      {stale && <p>{t('lastKnownConfirmed')}</p>}
      <dl>
        <dt>{t('requestedAmount')}</dt><dd>{amounts.requested}</dd>
        <dt>{t('creditedAmount')}</dt><dd>{amounts.credited}</dd>
      </dl>
      <p>{t('paymentMethod', {method: deposit.method})}</p>
    </>}
    <p>{t('observedAt')} <time dateTime={deposit.observedAt}>{times.observed} UTC</time></p>
    {times.elapsedMinutes !== undefined && <p>{t('elapsedAtObservation', {
      elapsed: new Intl.NumberFormat('en-ET', {style: 'unit', unit: 'minute', unitDisplay: 'long'})
        .format(times.elapsedMinutes),
    })}</p>}
  </section>;
}
