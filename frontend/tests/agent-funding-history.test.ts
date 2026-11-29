import {describe,expect,it} from 'vitest';
import {displayFundingRequest,fundingRequestExamples,postedLedgerExamples,type FundingRequestRow} from '@lalapay/shared-utils';
import {agentFloatExamples} from '../apps/agent-portal/src/agent-float';
import {continuesFundingHistory,exampleFundingRead,fundingPostingBindings,ownFundingHistory,type AgentFundingRead} from '../apps/agent-portal/src/funding-history';
const view=agentFloatExamples.current,read=exampleFundingRead('current','current')!;
const [review,approved,blocked,withdrawn,rejected,cashout,topup]=fundingRequestExamples();
const mutate=(fn:(r:AgentFundingRead)=>void)=>{const copy=structuredClone(read);fn(copy);return copy;};
const shown=(row:FundingRequestRow)=>displayFundingRequest(topup,row);
describe('own funding request history',()=>{
  it('shows independently supplied Flow 17/18 postings for executions, including the original posted top-up',()=>{
    const row=shown(topup)!;
    expect(topup.execution!.postedEntry).toEqual(postedLedgerExamples().find(e=>e.id==='local-post-11'));
    expect(row).toMatchObject({kind:'TOPUP',amount:'10,000.00 ETB',execution:{entryType:'ADMIN_TOPUP',amount:'+10,000.00 ETB',
      operationReference:'FFR-FR-01M2QJ2WP00000000000000001',executedAt:'2026-09-17T12:00:00Z'}});
    expect(shown(cashout)).toMatchObject({kind:'CASHOUT',amount:'350.00 ETB',execution:{entryType:'ADMIN_DEDUCTION',amount:'−350.00 ETB'}});
    expect(shown(approved)).toMatchObject({amount:'600.00 ETB',status:'APPROVED',execution:null});
    expect(shown(withdrawn)?.execution).toBeNull();expect(shown(rejected)?.rejection?.resubmittable).toBe(true);
    expect(shown(blocked)?.rejection?.resubmittable).toBe(false);
    expect(JSON.stringify(row)).not.toMatch(/local-post|correlation|proof_digest|entryId|actor_id|tenant-demo|balanceAfter/);
  });
  it('requires an independently bound execution and treats a returned approval as expired',()=>{
    const check=(fn:(r:FundingRequestRow)=>void)=>{const r=structuredClone(cashout);fn(r);expect(shown(r)).toBeNull();};
    for(const fn of [(r:FundingRequestRow)=>{r.execution=null;},(r:FundingRequestRow)=>{r.execution!.entryId='unrelated';},
      (r:FundingRequestRow)=>{r.execution!.requestReference=topup.reference;},(r:FundingRequestRow)=>{r.execution!.operationReference='FFR-other';},
      (r:FundingRequestRow)=>{r.execution!.postedEntry.amount='-349.99';},(r:FundingRequestRow)=>{r.execution!.postedEntry.account='other';},
      (r:FundingRequestRow)=>{r.execution!.postedEntry.postedAt='2026-09-18T12:30:00.000000001Z';},
      (r:FundingRequestRow)=>{r.execution!.postedEntry.entryType='ADJUSTMENT_DEBIT';},(r:FundingRequestRow)=>{r.timeline.splice(2,1);},
      (r:FundingRequestRow)=>{r.timeline.splice(3,0,{status:'UNDER_REVIEW',at:'2026-09-18T12:25:00Z'});},
      (r:FundingRequestRow)=>{r.timeline[0].at='2026-09-18T12:50:00Z';}]) check(fn);
    expect(shown({...approved,execution:cashout.execution})).toBeNull();
    expect(shown({...approved,reference:'FR-correlator'})).toBeNull();
    expect(shown({...review,amount:'-800.00'})).toBeNull();
    expect(shown({...review,amount:'0000000000000800.00'})?.amount).toBe('800.00 ETB');
    expect(shown({...review,amount:'9007199254740993.01'})?.amount).toBe('9,007,199,254,740,993.01 ETB');
    expect(shown({...blocked,rejection:{reason:'',resubmittable:false}})).toBeNull();
    expect(shown({...approved,timeline:[...approved.timeline,{status:'UNDER_REVIEW',at:'2026-09-19T07:30:00Z'}],status:'UNDER_REVIEW'})).toBeTruthy();
  });
  it('allows read-only history independently of entry toggles, permits real zeros, and checks own scope and duplicate postings',()=>{
    for(const example of ['earlier','off','stale','current'] as const) expect(ownFundingHistory(view,exampleFundingRead('current',example))?.rows).toHaveLength(7);
    expect(ownFundingHistory(agentFloatExamples.zero,exampleFundingRead('zero','current'))?.rows).toEqual([]);
    expect(ownFundingHistory(agentFloatExamples.suspended,exampleFundingRead('suspended','off'))).toBeTruthy();
    for(const v of [agentFloatExamples.revoked,agentFloatExamples.suspended,agentFloatExamples.switched,{...view,realm:'saas'}] as typeof view[])
      expect(ownFundingHistory(v,read)).toBeNull();
    for(const changed of [null,mutate(r=>{r.response=null;}),mutate(r=>{r.response!.complete='true' as unknown as boolean;}),
      mutate(r=>{r.response!.rows.push(r.response!.rows[0]);}),mutate(r=>{r.response!.asOf='2026-09-19T09:00:00Z';}),
      mutate(r=>{r.response!.rows.push({...review,reference:'FR-01M2WAVT000000000000000007'});}),
      mutate(r=>{const closure=r.response!.rows[5].execution!;closure.entryId='local-post-11';closure.postedEntry.id=closure.entryId;})])
      expect(ownFundingHistory(view,changed)).toBeNull();
  });
  it('preserves sealed public terms, entire known timelines, terminal decisions and posting link identity on reread',()=>{
    const early=ownFundingHistory(view,exampleFundingRead('current','earlier'))!,now=ownFundingHistory(view,read)!;
    expect(early.rows[0].status).toBe('SUBMITTED');expect(continuesFundingHistory(early,now)).toBe(true);expect(continuesFundingHistory(now,early)).toBe(false);
    for(const changed of [mutate(r=>{r.response!.rows[0].amount='850.00';}),mutate(r=>{r.response!.rows.pop();}),
      mutate(r=>{r.response!.rows[1].timeline[1].at='2026-09-19T07:11:00Z';}),mutate(r=>{r.response!.rows[2].rejection!.reason='Different reason';})]) {
      expect(continuesFundingHistory(now,ownFundingHistory(view,changed)!)).toBe(false);
    }
    const equivalent=mutate(r=>{
      const row=r.response!.rows[6];row.timeline.at(-1)!.at='2026-09-17T12:00:00.000Z';
      row.execution!.executedAt='2026-09-17T12:00:00+00:00';row.execution!.postedEntry.postedAt='2026-09-17T12:00:00.0Z';
    });
    expect(continuesFundingHistory(now,ownFundingHistory(view,equivalent)!)).toBe(true);
    expect(fundingPostingBindings(read)).toEqual(fundingPostingBindings(equivalent));
    const changed=mutate(r=>{r.response!.rows[6].execution!.entryId='substitute';r.response!.rows[6].execution!.postedEntry.id='substitute';});
    expect(fundingPostingBindings(changed)).not.toEqual(fundingPostingBindings(read));
  });
});
