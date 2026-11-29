import React from 'react';
import {ChoiceField, StatusBadge, Tabs} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {portfolioExamples} from './portfolio-fixtures';
import {catalog, displayValue, hasPortfolioAccess, portfolioReport, type Family, type PortfolioObservation, type PortfolioView} from './portfolio';

export const portfolioCopy = {
  heading:'Business performance', sample:'Portfolio example', current:'Recorded portfolio', coverageGap:'Classification history missing',
  operationalOnly:'Operational access only', commercialOnly:'Commercial access only', denied:'Access removed',
  operational:'Operational performance', commercial:'Commercial performance', view:'Performance view', access:'Portfolio access unavailable.',
  missing:'The requested portfolio observation is unavailable.', population:'Certified production integrations · sandbox excluded',
  mapping:'Exclusion mapping', filters:'Filters', basis:'Basis', source:'Source', data:'Last verified', audit:'Example audit reference',
  coverage:'Source coverage', complete:'Complete', incomplete:'Incomplete', unconfiguredCoverage:'Source unconfigured',
  expectedSource:'Expected source', currencyExample:'Local currency-group examples. V1 enables ETB.',
  observed:'Observed', period:'UTC interval (start included, end excluded)', instant:'UTC cutoff', day:'Daily grouping', month:'Monthly grouping',
  available:'Available', stale:'Stale', unavailable:'Unavailable', unconfigured:'Not configured', noTimestamp:'No verified timestamp',
  billing:'Pricing approval and a verified billing, receipt or contract source are required (DEC-027).',
  classification:'Production classification history is incomplete.', diagnostic:'Diagnostic reference',
  deposit:'Deposits', withdrawal:'Withdrawals',
};
export type PortfolioPack = Partial<Record<keyof typeof portfolioCopy, string>> & Partial<Record<string, string>>;
type Translator = ReturnType<typeof createTranslator<typeof portfolioCopy>>;
export type Example = keyof typeof portfolioExamples;
function Instant({value}: {value: string}) {
  return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/, ' UTC')}</time>;
}
function Report({report,t,pack}: {report:PortfolioObservation;t:Translator;pack:PortfolioPack}) {
  return <div className="portfolio-report">
    <p>{t('filters')} · {t('population')} · {t('mapping')} {report.mapping} · {t(report.granularity)} · {t('currencyExample')}</p>
    <p>{t('observed')} <Instant value={report.observedAt}/> · {t('audit')} {report.audit}</p>
    <div className="portfolio-grid">{report.rows.map(row => {
      const spec = catalog[row.id], label = pack[row.id] ?? spec.title;
      const value = displayValue(row);
      const status = {AVAILABLE:'available', STALE:'stale', UNAVAILABLE:'unavailable', NOT_CONFIGURED:'unconfigured'} as const;
      return <article key={[row.id,row.direction,row.currency].join('/')} className="portfolio-card" aria-label={[label,row.direction && t(row.direction),row.currency].filter(Boolean).join(' · ')}>
        <h3>{label}</h3>
        {(row.direction || row.currency) && <p className="hint">{[row.direction && t(row.direction),row.currency].filter(Boolean).join(' · ')}</p>}
        {value !== null && <strong className="portfolio-value">{value}</strong>}{' '}
        <StatusBadge label={t(status[row.availability])} tone={row.availability === 'STALE' || row.availability === 'UNAVAILABLE' ? 'warning' : 'neutral'}/>
        {row.reason && <p>{t(row.reason)} {row.diagnostic && <span>{t('diagnostic')} {row.diagnostic}</span>}</p>}
        <p>{pack[row.id + 'Definition'] ?? spec.definition}</p>
        <dl><dt>{t(row.source ? 'source' : 'expectedSource')}</dt><dd>{pack[row.id + 'Source'] ?? spec.source}{row.source && <> · {row.source.revision}</>}</dd>
          <dt>{t('basis')}</dt><dd>{spec.basis === 'window' ? <>{t('period')}<br/><Instant value={report.from}/> – <Instant value={report.to}/></>
            : <>{t('instant')} <Instant value={report.to}/></>}</dd>
          <dt>{t('coverage')}</dt><dd>{t(row.coverage === 'unconfigured' ? 'unconfiguredCoverage' : row.coverage)}</dd>
          <dt>{t('data')}</dt><dd>{row.dataAsOf ? <Instant value={row.dataAsOf}/> : t('noTimestamp')}</dd></dl>
      </article>;
    })}</div>
  </div>;
}
export function PortfolioDashboard({view,example,onExample,copyPack={}}: {
  view:PortfolioView|null; example?:Example; onExample:(value:Example)=>void; copyPack?:PortfolioPack;
}) {
  const t = createTranslator(portfolioCopy,copyPack);
  const families = (['operational','commercial'] as const).filter(family => hasPortfolioAccess(view,family));
  function panel(family: Family) {
    const report = portfolioReport(view,family);
    return report ? <Report report={report} t={t} pack={copyPack}/> : <p>{t('missing')}</p>;
  }
  return <section id="business-performance" aria-label={t('heading')} className="panel spaced-panel portfolio">
    <h2>{t('heading')}</h2>
    {example && <ChoiceField label={t('sample')} value={example} onChange={v => onExample(v as Example)}
      options={(Object.keys(portfolioExamples) as Example[]).map(key=>({value:key,label:t(key)}))}/>}
    {families.length ? <Tabs key={JSON.stringify([view?.operator,view?.revision,view?.from,view?.to,families])} label={t('view')}
      items={families.map(family => ({id:family, label:t(family), content:panel(family)}))}/> : <p>{t('access')}</p>}
  </section>;
}
