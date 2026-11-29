import type {ActivityEvidence, ActivityReport, ActivityRow, CircuitReport} from './attention';
import type {ReportScope} from './portfolio';

export function attentionExamples(scope:ReportScope) {
  const audit = 'DEMO-AUD-A-001';
  const tenants = [{ref:'DEMO-TENANT-001',alias:'Example tenant A'}, {ref:'DEMO-TENANT-002',alias:'Example tenant B'},
    {ref:'DEMO-TENANT-003',alias:'Example tenant C'}];
  function captured(index:number, revision:string, dataAsOf:string, createdAt:string|null):ActivityEvidence {
    const tenant = tenants[index].ref;
    return {tenant, audit, revision, dataAsOf, cutoff:scope.to, mapping:scope.mapping, source:'production-player-request-history',
      complete:true, certification:{tenant, environment:'PRODUCTION', at:'2026-08-01T00:00:00Z',
        ...(index===2 && {disabledAt:'2026-09-07T18:00:00Z'})},
      latest:createdAt ? {tenant,environment:'PRODUCTION',kind:'PLAYER_DEPOSIT',createdAt} : null};
  }
  const evidence = [captured(0,'DEMO-SOURCE-011','2026-09-09T08:55:00Z','2026-09-08T17:12:00Z'),
    captured(1,'DEMO-SOURCE-012','2026-09-09T08:55:00Z',null),
    captured(2,'DEMO-SOURCE-013','2026-09-09T06:10:00Z','2026-09-06T14:35:00Z')];
  const rows:ActivityRow[] = evidence.map((source,i) => ({tenant:source.tenant,audit,revision:source.revision,dataAsOf:source.dataAsOf,
    availability:i===2?'STALE':'AVAILABLE',value:source.latest?.createdAt ?? null,reason:source.latest ? null : 'NO_ACTIVITY'}));
  const activity:ActivityReport = {...scope, metric:'last_activity_at',audit,rows,sources:evidence};
  const coverageGap:ActivityReport = {...activity,sources:[],rows:tenants.map(tenant=>({tenant:tenant.ref, audit, revision:null,
    dataAsOf:null, availability:'UNAVAILABLE', value:null, reason:'MISSING_CLASSIFICATION', diagnostic:'DEMO-DIAG-014'}))};
  const healthAudit = 'DEMO-AUD-H-001';
  const evidenceNow = {audit:healthAudit,source:'provider-circuit-state',revision:'DEMO-SOURCE-014',dataAsOf:'2026-09-09T08:58:00Z'} as const;
  const circuits:CircuitReport = {...scope,metric:'tenant_health',audit:healthAudit,evidence:evidenceNow,
    capture:{audit:healthAudit, revision:evidenceNow.revision,dataAsOf:evidenceNow.dataAsOf,availability:'AVAILABLE',
      coverage:'complete',dimension:'open-provider-circuits',count:'2',grade:'P2'}};
  const quietSource = {...evidenceNow,revision:'DEMO-SOURCE-015'};
  const quiet:CircuitReport = {...circuits,evidence:quietSource,capture:{...circuits.capture,revision:quietSource.revision,count:'0',grade:null}};
  const savedSource = {...evidenceNow,revision:'DEMO-SOURCE-016',dataAsOf:'2026-09-09T05:15:00Z'};
  const saved:CircuitReport = {...circuits,evidence:savedSource,capture:{...circuits.capture,revision:savedSource.revision,
    dataAsOf:savedSource.dataAsOf,availability:'STALE'}};
  const missing:CircuitReport = {...circuits,evidence:null,capture:{...circuits.capture,availability:'UNAVAILABLE',coverage:'incomplete',
    revision:null,dataAsOf:null,count:null,grade:null,diagnostic:'DEMO-DIAG-015'}};
  return {tenants,activity,coverageGap,circuits,quiet,saved,missing};
}
