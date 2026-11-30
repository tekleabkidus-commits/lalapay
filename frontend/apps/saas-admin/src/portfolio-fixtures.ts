import {companyExamples} from './company-fixtures';
import {statementExamples} from './withdrawal-statement-fixtures';
import {attentionExamples} from './attention-fixtures';
import {catalog, type MetricId, type PortfolioObservation, type PortfolioRow, type PortfolioView} from './portfolio';

const scope = {operator:'sample-portfolio-operator', revision:'portfolio-1', observedAt:'2026-09-09T09:00:00Z',
  population:'production-portfolio', mapping:'EXCLUSIONS-1', from:'2026-09-08T00:00:00Z', to:'2026-09-09T00:00:00Z', granularity:'day'} as const;
const opAudit = 'DEMO-AUD-O-001', commercialAudit = 'DEMO-AUD-C-001';
const lifecycle = {name:catalog.onboarded_tenant_count.source, revision:'DEMO-SOURCE-001', dataAsOf:'2026-09-09T08:55:00Z'};
const requests = {name:catalog.transaction_count.source, revision:'DEMO-SOURCE-002', dataAsOf:'2026-09-09T08:55:00Z'};
const statements = {name:catalog.finalized_count.source, revision:'DEMO-SOURCE-003', dataAsOf:'2026-09-09T08:55:00Z'};
const savedRequests = {...requests, revision:'DEMO-SOURCE-004', dataAsOf:'2026-09-09T06:10:00Z'};
function observed(id: MetricId, source: typeof requests, value: string, direction: PortfolioRow['direction'] = null, currency: string | null = null): PortfolioRow {
  return {id, source:{name:source.name, revision:source.revision}, audit:opAudit, direction, currency, value,
    coverage:'complete', availability:'AVAILABLE', dataAsOf:source.dataAsOf};
}
const operational: PortfolioObservation = {...scope, family:'operational', audit:opAudit, sources:[lifecycle,requests,statements,savedRequests], rows:[
  observed('onboarded_tenant_count',lifecycle,'4'), observed('active_tenant_count',requests,'1'),
  observed('transaction_count',requests,'2','deposit'), observed('transaction_count',requests,'0','withdrawal'),
  observed('requested_amount',requests,'100000.00','deposit','ETB'),
  {...observed('requested_amount',savedRequests,'00070.25','deposit','USD'), availability:'STALE'},
  observed('requested_amount',requests,'0.00','withdrawal','ETB'), observed('finalized_count',statements,'4','withdrawal'),
  observed('confirmed_amount',statements,'8000.00','withdrawal','ETB'),
]};
const commercial: PortfolioObservation = {...scope, family:'commercial', audit:commercialAudit, sources:[],
  rows:(Object.keys(catalog) as MetricId[]).filter(id => catalog[id].family === 'commercial').map(id => ({
    id, source:null, audit:commercialAudit, direction:null, currency:'ETB', value:null, dataAsOf:null, availability:'NOT_CONFIGURED',
    coverage:'unconfigured', reason:'billing',
  })),
};
const ops = ['saas.business_metrics.view','cross_tenant.health'];
const billing = ['saas.commercial_metrics.view','cross_tenant.business_metrics'];
const attention = attentionExamples(scope);
const current: PortfolioView = {...scope, realm:'saas', fresh:true, scales:[{currency:'ETB',minorUnits:2},{currency:'USD',minorUnits:2}], grants:[...ops,...billing,'saas.health.view'], operational, commercial,
  activityTenants:attention.tenants, activity:attention.activity, circuits:attention.circuits};
const companies = companyExamples(scope);
const directory = {...current, companyAccess:companies.access, companyRegister:companies.register};
export const portfolioExamples = {
  current:directory, directoryOnly:{...directory, grants:[]},
  directoryListOnly:{...directory, grants:[], companyAccess:{...companies.access, profiles:[]}}, ...statementExamples, operationalOnly:{...current, grants:ops}, commercialOnly:{...current, grants:billing},
  coverageGap:{...current, activity:attention.coverageGap, operational:{...operational, sources:[], rows:operational.rows.map(row => ({...row, availability:'UNAVAILABLE' as const,
    value:null, dataAsOf:null, source:null, coverage:'incomplete' as const, reason:'classification' as const, diagnostic:'DEMO-DIAG-013'}))}},
  quietCircuits:{...current,circuits:attention.quiet}, savedCircuits:{...current,circuits:attention.saved},
  unavailableCircuits:{...current,circuits:attention.missing}, denied:{...current, grants:[]},

} satisfies Record<string, PortfolioView>;
