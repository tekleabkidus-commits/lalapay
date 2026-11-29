import type {PortfolioView} from './portfolio';
import type {AggregateCapture, Publication, WithdrawalStatementReport, WithdrawalTotals} from './withdrawal-statements';

const filter = {series:'DEMO-SERIES-021',day:'2026-09-15',timezone:'Africa/Addis_Ababa',calendarVersion:3,currency:'ETB'};
const scope = {operator:'sample-portfolio-operator', revision:'aggregate-observation-2', observedAt:'2026-09-17T09:00:00Z',
  population:'production-portfolio', mapping:'EXCLUSIONS-1', from:'2026-09-14T21:00:00Z',to:'2026-09-15T21:00:00Z',granularity:'day'} as const;
function captured(revision:number,id:string,verifiedAt:string,totals:WithdrawalTotals):AggregateCapture {
  return {...filter,revision,id,verifiedAt,totals,from:scope.from,to:scope.to,population:scope.population,mapping:scope.mapping,
    basis:'finalized_at',status:'VERIFIED_COMPLETE'};
}
const first = captured(1,'DEMO-CAPTURE-021','2026-09-15T21:07:00Z',{
  confirmed:{count:4,amount:'6300.00'},finalized:{count:2,amount:'3600.00'},exceptions:{count:2,amount:'2700.00'},
});
const replacement = captured(2,'DEMO-CAPTURE-022','2026-09-17T07:15:00Z',{
  confirmed:{count:4,amount:'6300.00'},finalized:{count:3,amount:'5600.00'},exceptions:{count:1,amount:'700.00'},
});
const original:Publication = {series:filter.series,revision:1,supersedes:null,capture:first.id,state:'FINAL',publishedAt:'2026-09-15T21:10:00Z',notice:null,
  control:{series:filter.series,revision:1,capture:first.id,currency:'ETB',verifiedAt:'2026-09-15T21:07:00Z',
    totals:{confirmed:{count:4,amount:'6300.00'},finalized:{count:2,amount:'3600.00'},exceptions:{count:2,amount:'2700.00'}}}};
const publishedAt='2026-09-17T07:20:00Z';
const notice = {series:filter.series,revision:2,supersedes:1,capture:replacement.id,publishedAt,reason:'PROVIDER_FINALITY_RECONFIRMED'} as const;
const corrected:Publication = {...original, revision:2,supersedes:1,capture:replacement.id,publishedAt,notice,
  control:{series:filter.series,revision:2,capture:replacement.id,currency:'ETB',verifiedAt:'2026-09-17T07:15:00Z',
    totals:{confirmed:{count:4,amount:'6300.00'},finalized:{count:3,amount:'5600.00'},exceptions:{count:1,amount:'700.00'}}}};
const report:WithdrawalStatementReport = {...scope,...filter,audit:'DEMO-AUD-W-021',latest:2,state:'FINAL',correctionPending:false,availability:'AVAILABLE',dataAsOf:'2026-09-17T08:55:00Z',
  captures:[first,replacement],publications:[original,corrected]};
const authority:PortfolioView = {...scope,realm:'saas',fresh:true, grants:['saas.business_metrics.view','cross_tenant.health'],
  scales:[{currency:'ETB',minorUnits:2}], statementFilter:filter};
function observed(originalReport:WithdrawalStatementReport):PortfolioView {
  const {audit,latest,availability,dataAsOf,correctionPending,state,observedAt,revision}=originalReport;
  return {...authority,observedAt,revision,statementReceipt:{audit,latest,availability,dataAsOf,correctionPending,state},withdrawalStatements:originalReport};
}
export const statementExamples = {
  statementCorrected:observed(report),
  statementPending:observed({...report,revision:'aggregate-observation-1',observedAt:'2026-09-16T09:00:00Z',audit:'DEMO-AUD-W-020',
    latest:1,dataAsOf:'2026-09-16T08:55:00Z',correctionPending:true,captures:[first],publications:[original]}),
  statementSaved:observed({...report,revision:'aggregate-observation-saved',observedAt:'2026-09-18T09:00:00Z',audit:'DEMO-AUD-W-022',availability:'STALE'}),
  statementClosing:observed({...report,revision:'aggregate-observation-0',observedAt:'2026-09-15T21:01:00Z',audit:'DEMO-AUD-W-019',
    state:'CLOSING',availability:'UNAVAILABLE',dataAsOf:null,diagnostic:'DEMO-DIAG-021',latest:null,captures:[],publications:[]}),
};
