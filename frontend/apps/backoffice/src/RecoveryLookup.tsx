import React, {useId, useState} from 'react';
import {Button, Field} from '@lalapay/design-system';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import {canSearchRecovery, recoveryTimeline, recoveryWindows, type RecoveryWindow} from './recovery-timeline';

export const recoveryLookupCopy = {
  title: 'Support lookup', example: 'Support lookup example', current: 'Recorded late-payment recovery',
  downward: 'Recorded downward confirmation', upward: 'Recorded upward confirmation',
  notFound: 'Recorded payment-not-found decision', restricted: 'Masked subject only', stale: 'Stale observation', denied: 'Support access removed',
  query: 'Deposit reference', search: 'Find timeline', sample: 'Open example timeline', unavailable: 'Support lookup unavailable.',
  empty: 'No matching timeline.', timeline: 'Recorded payment timeline', observed: 'Observed at',
  requested: 'Requested amount', submitted: 'Payment submitted', notFoundDecision: 'Payment not found recorded',
  assigned: 'Routed deposit assigned', deadline: 'Payment window ended', expired: 'Routed deposit expired',
  drafted: 'Manual deposit drafted for late payment', held: 'Manual deposit hold recorded',
  pending: 'Manual deposit awaiting provider credit',
  confirmed: 'Manual deposit confirmed', routedConfirmation: 'Routed deposit confirmed', credited: 'Credited amount',
  NONE: 'Exact confirmation', DOWNWARD: 'Downward adjustment', UPWARD: 'Upward adjustment',
};
type Pack = Partial<Record<keyof typeof recoveryLookupCopy, string>>;

function LookupForm({view, pack, example}: {view: RecoveryWindow | null; pack: Pack; example: string | undefined}) {
  const t = createTranslator(recoveryLookupCopy, pack);
  const [input, setInput] = useState('');
  const [query, setQuery] = useState<string | null>(null);
  if (!canSearchRecovery(view)) return <p role="status">{t('unavailable')}</p>;
  const rows = query === null ? [] : recoveryTimeline(view, query);
  const search = (reference: string) => {setQuery(reference); setInput('');};
  return <>
    <form onSubmit={event => {event.preventDefault(); search(input);}}>
      <Field label={t('query')} value={input} autoComplete="off" onChange={event => setInput(event.target.value)}/>
      <Button type="submit">{t('search')}</Button>
      {example && <Button type="button" onClick={() => search(example)}>{t('sample')}</Button>}
    </form>
    {query !== null && <div aria-live="polite">{rows.length === 0 ? <p>{t('empty')}</p> : <>
      <h3>{t('timeline')}</h3>
      <p>{t('observed')} <time dateTime={view.observedAt}>{formatTimestamp(view.observedAt,'UTC')} UTC</time></p>
      <ol>{rows.map(row => <li key={row.label}><strong>{t(row.label)}</strong> · {row.maskedReference} · {' '}
        <time dateTime={row.at}>{formatTimestamp(row.at,'UTC')} UTC</time>
        {row.requestedAmount && <p>{t('requested')} · {row.requestedAmount}</p>}
        {row.creditedAmount && row.customization && <p>{t('credited')} · {row.creditedAmount} · {t(row.customization)}</p>}</li>)}</ol>
    </>}</div>}
  </>;
}

export function RecoveryLookup({view, copyPack = {}}: {view?: RecoveryWindow | null; copyPack?: Pack}) {
  const sampleId = useId();
  const [sample, setSample] = useState<keyof typeof recoveryWindows>('current');
  const t = createTranslator(recoveryLookupCopy, copyPack);
  const window = view === undefined ? recoveryWindows[sample] : view;
  const identity = window && canSearchRecovery(window) ? JSON.stringify([sample, window.realm, window.tenant, window.staff, window.revision,
    window.fresh, window.observedAt, window.grants]) : 'unavailable';
  const exampleRecords = recoveryWindows[sample].routed;
  const exampleRef = Array.isArray(exampleRecords) ? exampleRecords[0].reference : exampleRecords.reference;
  return <section id="support-lookup" className="panel" aria-labelledby="support-lookup-heading">
    <h2 id="support-lookup-heading">{t('title')}</h2>
    {view === undefined && <div className="field"><label htmlFor={sampleId}>{t('example')}</label>
      <select id={sampleId} value={sample} onChange={event => setSample(event.target.value as keyof typeof recoveryWindows)}>
      {(Object.keys(recoveryWindows) as (keyof typeof recoveryWindows)[]).map(key => <option key={key} value={key}>{t(key)}</option>)}
    </select></div>}
    <LookupForm key={identity} view={window} pack={copyPack} example={view === undefined ? exampleRef : undefined}/>
  </section>;
}
