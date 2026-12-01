import React from 'react';
import {ChoiceField, StatusBadge, Tabs} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {Instant} from './ReportTime';
import {StatementRevisions, statementCopy} from './StatementRevisions';
import {withdrawalStatements} from './withdrawal-statements';
import {activityHistory, circuitObservation} from './attention';
import {portfolioExamples} from './portfolio-fixtures';
import {catalog, displayValue, hasPortfolioAccess, portfolioReport, type Family, type PortfolioObservation, type PortfolioView} from './portfolio';

export const portfolioCopy = {
  ...statementCopy,
  heading:'Business performance', sample:'Portfolio example', current:'Recorded portfolio', coverageGap:'Classification history missing',
  directoryOnly:'Company directory only', directoryListOnly:'Company list without profiles',
  operationalOnly:'Operational access only', commercialOnly:'Commercial access only', denied:'Access removed',
  operational:'Operational performance', commercial:'Commercial performance', view:'Performance view', access:'Portfolio access unavailable.',
  missing:'The requested portfolio observation is unavailable.', population:'Certified production integrations · sandbox excluded',
  mapping:'Exclusion mapping', filters:'Filters', basis:'Basis', source:'Source', data:'Last verified', audit:'Example audit reference',
  coverage:'Source coverage', complete:'Complete', incomplete:'Incomplete', unconfiguredCoverage:'Source unconfigured',
  quietCircuits:'No open provider circuits', savedCircuits:'Saved provider circuit alert', unavailableCircuits:'Health feed incomplete',
  attention:'Attention', lastActivity:'Last production request', noActivity:'No qualifying requests through the verified cutoff',
  lastActivityBasis:'Latest creation of a production player deposit or withdrawal for each permitted tenant, through the UTC cutoff. Earlier requests can precede the displayed interval.',
  activitySource:'Production player-request history', noActivityPartial:'The last verified history contained no qualifying request.',
  sourceMissing:'Activity feed unavailable.', circuitTitle:'Aggregate provider health', openCircuits:'Open provider circuits',
  circuitSource:'Health Center provider circuit observation', circuitGrade:'P2 · Urgent during business hours', circuitMissing:'Aggregate circuit observation unavailable.',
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
function AttentionPanel({view,t}: {view:PortfolioView;t:Translator}) {
  const activity = activityHistory(view);
  const showHealth = view.grants.includes('saas.health.view');
  const circuit = circuitObservation(view);
  return <>
    <h3>{t('lastActivity')}</h3><p>{t('lastActivityBasis')}</p>
    {activity ? <>
      <p>{t('filters')} · {t('population')} · {t('mapping')} {activity.report.mapping} · {t(activity.report.granularity)}</p>
      <p>{t('period')} <Instant value={activity.report.from}/> – <Instant value={activity.report.to}/></p>
      <p>{t('instant')} <Instant value={activity.report.to}/> · {t('observed')} <Instant value={activity.report.observedAt}/>
        {' · '}{t('audit')} {activity.report.audit}</p>
      <div className="portfolio-grid">{activity.results.map(({alias,row}) =>
        <article key={alias} className="portfolio-card" aria-label={alias}>
          <h4>{alias}</h4>
          {!row ? <p>{t('sourceMissing')}</p> : row.availability === 'UNAVAILABLE' ? <>
            <StatusBadge label={t('unavailable')} tone="warning"/>
            <p>{t(row.reason === 'MISSING_CLASSIFICATION' ? 'classification' : 'sourceMissing')}</p>
            <p>{t('diagnostic')} {row.diagnostic}</p>
          </> : <>
            <StatusBadge label={t(row.availability === 'STALE' ? 'stale' : 'available')} tone={row.availability === 'STALE' ? 'warning' : 'neutral'}/>
            <p>{row.value !== null ? <Instant value={row.value}/> : t(row.availability === 'STALE' ? 'noActivityPartial' : 'noActivity')}</p>
            <p>{t('coverage')} · {t('complete')}</p>
            <p>{t('source')} · {t('activitySource')} · {row.revision}</p>
            <p>{t('data')} <Instant value={row.dataAsOf!}/></p>
          </>}
        </article>)}</div>
    </> : <p>{t('missing')}</p>}
    {showHealth && <section aria-label={t('circuitTitle')}><h3>{t('circuitTitle')}</h3>
      {!circuit ? <p>{t('circuitMissing')}</p> : circuit.availability === 'UNAVAILABLE' ? <>
        <StatusBadge label={t('unavailable')} tone="warning"/><p>{t('circuitMissing')}</p>
        <p>{t('diagnostic')} {circuit.diagnostic}</p>
      </> : <>
        <StatusBadge label={t(circuit.availability === 'STALE' ? 'stale' : 'available')} tone={circuit.availability === 'STALE' ? 'warning' : 'neutral'}/>
        <p>{t('openCircuits')} · {circuit.count}{circuit.grade && <> · {t('circuitGrade')}</>}</p>
        <p>{t('filters')} · {t('population')} · {t('mapping')} {view.mapping}</p>
        <p>{t('source')} · {t('circuitSource')} · {circuit.revision} · {t('audit')} {circuit.audit}</p>
        <p>{t('data')} <Instant value={circuit.dataAsOf!}/> · {t('observed')} <Instant value={view.observedAt}/></p>
      </>}
    </section>}
  </>;
}
export function PortfolioDashboard({view,example,onExample,copyPack={}}: {
  view:PortfolioView|null; example?:Example; onExample:(value:Example)=>void; copyPack?:PortfolioPack;
}) {
  const t = createTranslator(portfolioCopy,copyPack);
  const families = (['operational','commercial'] as const).filter(family => hasPortfolioAccess(view,family));
  function panel(family: Family) {
    if (family==='operational' && view && (view.statementFilter!==undefined || view.withdrawalStatements!==undefined)) {
      const result=withdrawalStatements(view);
      return result ? <StatementRevisions key={JSON.stringify([view.operator,view.revision,result.audit,result.latest])} report={result} copyPack={copyPack}/>
        : <p>{t('missing')}</p>;
    }
    const report = portfolioReport(view,family);
    return report ? <Report report={report} t={t} pack={copyPack}/> : <p>{t('missing')}</p>;
  }
  return <section id="business-performance" aria-label={t('heading')} className="panel spaced-panel portfolio">
    <h2>{t('heading')}</h2>
    {example && <ChoiceField label={t('sample')} value={example} onChange={v => onExample(v as Example)}
      options={(Object.keys(portfolioExamples) as Example[]).map(key=>({value:key,label:t(key)}))}/>}
    {families.length ? <Tabs key={JSON.stringify([view?.operator,view?.revision,view?.from,view?.to,families])} label={t('view')}
      items={[...families.map(family => ({id:family, label:t(family), content:panel(family)})),
        ...(hasPortfolioAccess(view,'operational') ? [{id:'attention',label:t('attention'),content:<AttentionPanel view={view} t={t}/>}] : [])]}/> : <p>{t('access')}</p>}
  </section>;
}
