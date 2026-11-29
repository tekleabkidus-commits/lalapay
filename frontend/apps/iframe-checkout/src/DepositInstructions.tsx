import React, {useEffect, useRef, useState} from 'react';
import {Button, ChoiceField} from '@lalapay/design-system';
import {formatMoney, formatTimestamp} from '@lalapay/shared-utils';
import {instructionsPublicReference} from './deposit-preview';
import {appCopy} from './app-copy';

const snapshot = {
  method: 'Demo Bank', amount: '1250.00', currency: 'ETB', holder: 'Sample Holder Delta',
  identifier: 'DEMO-ONLY-DELTA', observedAt: '2026-09-10T10:00:00Z', expiresAt: '2026-09-10T10:05:00Z',
} as const;
const references = {
  used: 'DEMO-TX-USED', first: 'DEMO-TX-ALPHA', second: 'DEMO-TX-BRAVO',
} as const;
type Reference = keyof typeof references;
type Screen = 'instructions' | 'reference' | 'receipt';
type Translate = (key: keyof typeof appCopy, values?: Record<string,string>) => string;
const durationMs = Date.parse(snapshot.expiresAt) - Date.parse(snapshot.observedAt);

export function DepositInstructions({t, showSubmitted, showExpired}: {
  t: Translate; showSubmitted: () => void; showExpired: () => void;
}) {
  const [screen, setScreen] = useState<Screen>('instructions');
  const [reference, setReference] = useState<Reference | null>(null);
  const [duplicate, setDuplicate] = useState(false);
  const [copyFeedback, setCopyFeedback] = useState<'sampleCopied' | 'copyUnavailable' | null>(null);
  const [deadline] = useState(() => performance.now() + durationMs);
  const [seconds, setSeconds] = useState(durationMs / 1000);
  const heading = useRef<HTMLHeadingElement>(null);
  const lastScreen = useRef(screen);
  useEffect(() => {
    if (screen !== lastScreen.current) heading.current?.focus();
    lastScreen.current = screen;
  }, [screen]);
  useEffect(() => {
    if (screen === 'receipt') return;
    const refresh = () => setSeconds(Math.max(0, Math.ceil((deadline - performance.now()) / 1000)));
    refresh();
    const timer = window.setInterval(refresh, 1000);
    return () => window.clearInterval(timer);
  }, [deadline, screen]);
  function openWindow() {
    if (performance.now() < deadline) return true;
    setSeconds(0);
    return false;
  }
  function enter(next: Screen) {
    if (!openWindow()) return;
    setReference(null);
    setDuplicate(false);
    setCopyFeedback(null);
    setScreen(next);
  }
  function submit() {
    if (!openWindow() || !reference) return;
    if (reference === 'used') { setDuplicate(true); return; }
    setScreen('receipt');
  }
  async function copySample(text: string) {
    if (!openWindow()) return;
    try {
      await navigator.clipboard.writeText(text);
      setCopyFeedback('sampleCopied');
    } catch { setCopyFeedback('copyUnavailable'); }
  }
  const title = screen === 'receipt' ? 'referenceSampleComplete' : screen === 'reference' ? 'chooseSampleReference' : 'depositInstructionsTitle';
  return <section className="deposit-instructions" aria-label={t('instructionsExample')}>
    <h2 ref={heading} tabIndex={-1}>{t(title)}</h2>
    {screen === 'receipt' ? <>
      <p>{t('localReferenceOnly')}</p>
      <dl className="withdrawal-times"><div><dt>{t('sampleReference')}</dt><dd>{reference && references[reference]}</dd></div></dl>
      <Button onClick={showSubmitted}>{t('openSubmittedExample')}</Button>
    </> : <>
      <p>{t('sampleInstructionsNotice')}</p>
      <dl className="withdrawal-times">
        <div><dt>{t('publicDepositReference')}</dt><dd>{instructionsPublicReference}</dd></div>
        <div><dt>{t('depositMethodLabel')}</dt><dd>{snapshot.method}</dd></div>
        <div><dt>{t('instructionAmount')}</dt><dd>{formatMoney(snapshot.amount, snapshot.currency)}</dd></div>
        <div><dt>{t('sampleHolder')}</dt><dd>{snapshot.holder}</dd></div>
        <div><dt>{t('instructionIdentifier')}</dt><dd>{snapshot.identifier}</dd></div>
        <div><dt>{t('windowDeadline')}</dt><dd><time dateTime={snapshot.expiresAt}>{formatTimestamp(snapshot.expiresAt, 'UTC')} UTC</time></dd></div>
        <div><dt>{t('sampleWindowRemaining')}</dt><dd><span role="timer" aria-label={t('sampleWindowRemaining')}>
          {String(Math.floor(seconds / 60)).padStart(2,'0')}:{String(seconds % 60).padStart(2,'0')}
        </span></dd></div>
      </dl>
      {seconds === 0 ? <>
        <p role="status">{t('sampleWindowEnded')}</p>
        <Button onClick={showExpired}>{t('openExpiredExample')}</Button>
      </> : screen === 'instructions' ? <>
        <div className="sample-copy-actions">
          <Button onClick={() => void copySample(snapshot.identifier)}>{t('copySampleIdentifier')}</Button>
          <Button onClick={() => void copySample(snapshot.amount)}>{t('copySampleAmount')}</Button>
        </div>
        <div role="status">{copyFeedback && t(copyFeedback)}</div>
        <Button kind="primary" onClick={() => enter('reference')}>{t('chooseSampleReference')}</Button>
        <Button onClick={showExpired}>{t('openExpiredExample')}</Button>
      </> : <>
        <ChoiceField label={t('sampleReference')} value={reference ?? ''}
          options={[{value: '', label: t('chooseSample')}, ...Object.entries(references).map(([value,label]) => ({value,label}))]}
          onChange={value => {setReference(Object.hasOwn(references,value) ? value as Reference : null); setDuplicate(false);}}/>
        {duplicate && <p role="alert">{t('duplicateSampleReference')}</p>}
        <Button onClick={() => enter('instructions')}>{t('backToInstructions')}</Button>
        <Button kind="primary" disabled={!reference || duplicate} onClick={submit}>{t('submitSampleReference')}</Button>
      </>}
    </>}
  </section>;
}
