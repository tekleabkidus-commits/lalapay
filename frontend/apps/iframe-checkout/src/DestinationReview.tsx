import React, {useEffect, useRef, useState} from 'react';
import {Button, ChoiceField} from '@lalapay/design-system';
import {appCopy} from './app-copy';

const samples = {
  bank: {method: 'bankSample', holder: 'holderAlpha', destination: 'DEMO-BANK-ALPHA', ending: 'ALPHA'},
  wallet: {method: 'walletSample', holder: 'holderBravo', destination: 'DEMO-WALLET-BRAVO', ending: 'BRAVO'},
} as const;
type Sample = keyof typeof samples;
type Step =
  | {screen: 'choose'; sample: Sample | null}
  | {screen: 'review'; sample: Sample}
  | {screen: 'receipt'; sample: Sample};

type Translate = (key: keyof typeof appCopy) => string;

function ReviewDetails({sample, t, change, confirm}: {sample: Sample; t: Translate; change: () => void; confirm: () => void}) {
  const [acknowledged, setAcknowledged] = useState(false);
  const details = samples[sample];
  return <>
    <dl className="withdrawal-times">
      <div><dt>{t('payoutMethod')}</dt><dd>{t(details.method)}</dd></div>
      <div><dt>{t('sampleHolder')}</dt><dd>{t(details.holder)}</dd></div>
      <div><dt>{t('payoutDestination')}</dt><dd>{details.destination}</dd></div>
    </dl>
    <p>{t('destinationConsequence')}</p>
    <label className="destination-ack"><input type="checkbox" checked={acknowledged}
      onChange={event => setAcknowledged(event.target.checked)}/><span>{t('acknowledgeDestination')}</span></label>
    <Button onClick={change}>{t('changeDestination')}</Button>
    <Button kind="primary" disabled={!acknowledged} onClick={() => { if (acknowledged) confirm(); }}>{t('confirmSampleReview')}</Button>
  </>;
}

export function DestinationReview({t, showProcessing, showHold}: {t: Translate; showProcessing: () => void; showHold: () => void}) {
  const [step, setStep] = useState<Step>({screen: 'choose', sample: null});
  const heading = useRef<HTMLHeadingElement>(null);
  const previousScreen = useRef(step.screen);
  useEffect(() => {
    if (previousScreen.current !== step.screen) heading.current?.focus();
    previousScreen.current = step.screen;
  }, [step.screen]);

  const title = step.screen === 'choose' ? 'chooseDestination' : step.screen === 'review' ? 'reviewDestination' : 'sampleReviewComplete';
  return <section className="destination-review" aria-label={t('destinationPreview')}>
    <h2 ref={heading} tabIndex={-1} data-journey-heading>{t(title)}</h2>
    {step.screen === 'choose' && <>
      <p>{t('chooseFictionalDetails')}</p>
      <ChoiceField label={t('sampleDestination')} value={step.sample ?? ''}
        options={[{value: '', label: t('chooseSample')}, {value: 'bank', label: t('bankSample')}, {value: 'wallet', label: t('walletSample')}]}
        onChange={value => setStep({screen: 'choose', sample: value === 'bank' || value === 'wallet' ? value : null})}/>
      <Button kind="primary" disabled={!step.sample} onClick={() => {
        if (step.sample) setStep({screen: 'review', sample: step.sample});
      }}>{t('reviewDetails')}</Button>
    </>}
    {step.screen === 'review' && <ReviewDetails
      key={JSON.stringify([step.sample, t(samples[step.sample].method), t(samples[step.sample].holder),
        samples[step.sample].destination, t('payoutMethod'), t('sampleHolder'), t('payoutDestination'),
        t('destinationConsequence'), t('acknowledgeDestination'), t('confirmSampleReview')])}
      sample={step.sample} t={t}
      change={() => setStep({screen: 'choose', sample: step.sample})}
      confirm={() => setStep({screen: 'receipt', sample: step.sample})}/>}
    {step.screen === 'receipt' && <>
      <p>{t('localReviewReceipt')}</p>
      <dl className="withdrawal-times"><div><dt>{t('sampleEnding')}</dt><dd>{samples[step.sample].ending}</dd></div></dl>
      <Button onClick={showHold}>{t('openHoldSample')}</Button>
      <Button onClick={showProcessing}>{t('openProcessingExample')}</Button>
    </>}
  </section>;
}
