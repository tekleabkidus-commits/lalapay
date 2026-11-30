import React, {useState} from 'react';
import {ChoiceField, ResponsiveTable} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {displayPortfolioAmount} from './portfolio';
import {Instant} from './ReportTime';
import type {withdrawalStatements} from './withdrawal-statements';

export const statementCopy = {
  statementSaved:'Saved withdrawal statement aggregate', staleRead:'Stale aggregate observation', lastRead:'Last verified data', unavailableReason:'Diagnostic reference',
  statementCorrected:'Corrected withdrawal statement', statementPending:'Withdrawal correction pending', statementClosing:'Withdrawal statement closing',
  statementTitle:'Withdrawal statement revisions', statementPeriod:'Original reporting period', storedCalendar:'Historical calendar version',
  statementBasis:'The period includes withdrawals by their recorded finalized_at, from the start up to the exclusive end.',
  statementScope:'Certified production integrations · sandbox excluded', statementMapping:'Exclusion mapping', statementReceipt:'Example audit reference',
  statementObserved:'Portfolio observation', chooseRevision:'Statement revision', revisionLabel:'Revision {revision}', latestLabel:'Revision {revision} · Latest',
  historicalLabel:'Historical publication', publishedLabel:'Published', verifiedLabel:'Aggregate capture verified',
  correctionLabel:'Supersedes revision {revision}. The provider confirmed previously unfinalized withdrawal principal. The original reporting period is unchanged.',
  pendingLabel:'Correction pending. The last verified publication still applies.', closingLabel:'Closing. Verified withdrawal totals are unavailable.',
  statementTotals:'Confirmed withdrawal principal', confirmedGroup:'All confirmed withdrawals, including exceptions',
  finalizedGroup:'Confirmed with provider finality', exceptionGroup:'Confirmed exceptions without provider finality',
  finalityBasis:'Finality basis', withdrawalCount:'Withdrawal count', withdrawalPrincipal:'Withdrawal principal',
};
type Result = NonNullable<ReturnType<typeof withdrawalStatements>>;
export function StatementRevisions({report,copyPack}: {report:Result;copyPack:Partial<typeof statementCopy>}) {
  const t = createTranslator(statementCopy,copyPack);
  const [selected,setSelected] = useState<number|null>(null);
  const current = report.revisions.find(row => row.revision===(selected ?? report.latest));
  return <section aria-label={t('statementTitle')}>
    <h3>{t('statementTitle')}</h3>
    <p>{t('statementPeriod')} · {report.day} · {report.timezone} · {t('storedCalendar')} {report.calendarVersion}</p>
    <p><Instant value={report.from}/> – <Instant value={report.to}/></p>
    <p>{t('statementBasis')}</p>
    <p>{t('statementScope')} · {t('statementMapping')} {report.mapping} · {report.currency}</p>
    <p>{t('statementObserved')} <Instant value={report.observedAt}/> · {t('statementReceipt')} {report.audit}</p>
    {report.availability==='STALE' && <p>{t('staleRead')}</p>}
    {report.dataAsOf && <p>{t('lastRead')} <Instant value={report.dataAsOf}/></p>}
    {report.correctionPending && <p>{t('pendingLabel')}</p>}
    {current ? <>
      {report.revisions.length>1 && <ChoiceField label={t('chooseRevision')} value={String(current.revision)}
        onChange={value=>setSelected(Number(value))} options={report.revisions.map(row=>({value:String(row.revision),
          label:t(row.revision===report.latest?'latestLabel':'revisionLabel',{revision:String(row.revision)})}))}/>}
      <div aria-live="polite">
        <h4>{t(current.revision===report.latest?'latestLabel':'revisionLabel',{revision:String(current.revision)})}</h4>
        {current.revision!==report.latest && <p>{t('historicalLabel')}</p>}
        <p>{t('publishedLabel')} <Instant value={current.publishedAt}/> · {t('verifiedLabel')} <Instant value={current.verifiedAt}/></p>
        {current.corrected && <p>{t('correctionLabel',{revision:String(current.supersedes)})}</p>}
        <ResponsiveTable caption={t('statementTotals')} columns={[t('finalityBasis'),t('withdrawalCount'),t('withdrawalPrincipal')]}
          rows={[{key:'confirmed',cells:[t('confirmedGroup'),String(current.confirmed.count),displayPortfolioAmount(current.confirmed.amount,report.currency)]},
            {key:'finalized',cells:[t('finalizedGroup'),String(current.finalized.count),displayPortfolioAmount(current.finalized.amount,report.currency)]},
            {key:'exceptions',cells:[t('exceptionGroup'),String(current.exceptions.count),displayPortfolioAmount(current.exceptions.amount,report.currency)]}]}/>
      </div>
    </> : <p>{t('closingLabel')} {t('unavailableReason')} {report.diagnostic}</p>}
  </section>;
}
