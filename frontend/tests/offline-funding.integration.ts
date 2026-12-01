import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createElement} from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {describe,expect,it} from 'vitest';
import {type FundingObservationViewer} from '@lalapay/api-client';
import {FundingHistory} from '../apps/agent-portal/src/FundingHistory';
import {StaffFundingRequests} from '../apps/backoffice/src/StaffFundingRequests';

const producer=fileURLToPath(new URL('../../application/tests/Fixtures/emit-offline-agent-observation.php',import.meta.url));
const database=(surface:string,scenario:string,location='east')=>
  JSON.parse(execFileSync('php',[producer,location,surface,'funding-'+scenario],{encoding:'utf8'}));
const reference='FR-01K00000000000000000000001';
function current(surface:'agent'|'self',scenario:string):FundingObservationViewer {
  return {realm:surface==='agent'?'tenant':'agent',tenant:'DEMO-FUNDING-007',agent:'AG-FUNDING-021',
    reference,revision:1,current:true,asOf:'2026-09-01T12:08:00.000000Z',session:'local-east-'+surface+'-funding-'+scenario,
    ...(surface==='agent'?{staff:'local-funding-reader',grants:['funding_requests.view']}:{})};
}
function render(surface:'self'|'agent',viewer:FundingObservationViewer,observation:unknown) {
  const props={view:null,currentRequest:{viewer,observation}};
  return renderToStaticMarkup(surface==='agent'?createElement(StaffFundingRequests,props):createElement(FundingHistory,props));
}

describe('current funding request observed from tenant SQLite owners',()=>{
  it.each([
    ['submitted-pending','Submitted','Upload complete, scan pending','No linked approval'],
    ['dual-pending','Approval recorded','Scanned proof available','Second approval pending'],
    ['dual-approved','Approval recorded','Scanned proof available','Second approval recorded'],
    ['dual-executed','Executed','Scanned proof available','Approval executed'],
    ['single-executed','Executed','Scanned proof available','No linked approval'],
    ['expired-approval','Under review','Scanned proof available','Approval expired'],
    ['rejected-quarantine','Rejected','Proof quarantined','No linked approval'],
    ['withdrawn','Withdrawn','Scanned proof available','Approval rejected'],
    ['rejected-resubmittable','Rejected','Scanned proof available','No linked approval'],
    ['expired-file','Executed','Proof expired','Approval executed'],
    ['permitted-absent','Submitted','No proof required for this request','No linked approval'],
  ])('%s shows only the facts established for each actor',(scenario,status,proof,approval)=>{
    for (const surface of ['self','agent'] as const) {
      const data=database(surface,scenario),html=render(surface,current(surface,scenario),data);
      expect(html).toContain(reference); expect(html).toContain('120.00'); expect(html).toContain(status);
      expect(html).toContain(status==='Executed'?'Float posting recorded':'No');
      expect(html).not.toMatch(/<input|<button|<select|bank-slip|internal review reason|approver id|FFR-FR/);
      expect(JSON.stringify(data)).not.toMatch(/bank-slip|version-one|synthetic immutable funding proof|internal review reason|payload_hash|executed_ledger_entry_id|balance_after|reviewer_id|[a-f0-9]{64}/);
      if (surface==='agent') {
        expect(html).toContain(proof); expect(html).toContain(approval); expect(html).toContain('Review deadline');
        if (scenario==='dual-approved') expect(html).not.toContain('awaiting second approval');
      } else {
        expect(data).not.toHaveProperty('proof'); expect(data).not.toHaveProperty('approval'); expect(data).not.toHaveProperty('reviewSlaAt');
        expect(html).not.toMatch(/Proof state|Review deadline|Second approval pending/);
        if (scenario==='rejected-quarantine') expect(html).toContain('cannot be used again');
        if (scenario==='rejected-resubmittable') expect(html).toContain('may resubmit');
      }
    }
  });
  it.each(['self','agent'] as const)('%s requires independent matching realm, principal and selection',surface=>{
    const scenario='dual-pending',viewer=current(surface,scenario),data=database(surface,scenario);
    for (const change of [{tenant:'other'},{agent:'other'},{session:'other'},{reference:'FR-01K00000000000000000000002'},
      {revision:2},{asOf:'bad'},{current:false},...(surface==='agent'?[{grants:['funding_requests.approve']},{staff:'other'}]:[{staff:'other'}])]) {
      expect(render(surface,{...viewer,...change},data)).toMatch(/unavailable/i);
    }
    expect(render(surface,viewer,database(surface==='agent'?'self':'agent',scenario))).toMatch(/unavailable/i);
    expect(database(surface,scenario,'west')).toBeNull();
    for (const change of [{posted:true},{resubmittable:false},{amount:'0.00'},{updatedAt:'2026-09-01T12:08:00.000001Z'},
      {status:'UNKNOWN'},...(surface==='agent'?[{approval:'EXECUTED'},{proof:'QUARANTINED'},{reviewSlaAt:'bad'}]:[{proof:'AVAILABLE'}])]) {
      expect(render(surface,viewer,{...data,...change})).toMatch(/unavailable/i);
    }
  });
  it('opens neither funding view from a company or checkout viewer',()=>{
    expect(database('company','dual-pending')).toBeNull();
    expect(database('player-deposit','dual-pending')).toBeNull();
    expect(database('player-withdrawal','dual-pending')).toBeNull();
  });
});
