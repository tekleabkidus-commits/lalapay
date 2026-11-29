import {describe,expect,it} from 'vitest';
import {staffTransferRows} from '../apps/backoffice/src/staff-transfers';
import {staffTransferExamples} from '../apps/backoffice/src/staff-transfer-fixtures';
import {staffUnpostedExample} from '../apps/backoffice/src/staff-unposted-transfer-fixtures';
import {staffUnpostedRows,type UnpostedCase,sameWorkbenchParty,unpostedPartiesMatch} from '../apps/backoffice/src/staff-unposted-transfer-projection';

const current=staffTransferExamples.current,early=staffTransferExamples.earlier;
function currentCases() {return staffUnpostedExample(current)!;}
function approved() {
  const read=currentCases();
  return {read,row:read.rows.find(r=>r.status==='APPROVED')!};
}
describe('tenant unposted transfer observations',()=>{
  it('retains six source states across the two authorized bounded observations',()=>{
    const latest=staffUnpostedRows(current,currentCases())!,earlier=staffUnpostedRows(early,staffUnpostedExample(early))!;
    expect(new Set([...latest,...earlier].map(r=>r.status))).toEqual(new Set(['DRAFT','APPROVAL_PENDING','APPROVED','REJECTED','WITHDRAWN','SUPERSEDED']));
    expect(latest[0]).toMatchObject({status:'APPROVED',gross:'500.00 ETB',checker:'Independent checker',
      refusal:'Insufficient AVAILABLE for the full correction'});
    expect(latest.find(r=>r.status==='REJECTED')).toMatchObject({approvalState:'REJECTED',checker:'Independent checker'});
    expect(latest.find(r=>r.status==='SUPERSEDED')?.history.map(r=>r.status)).toEqual(['DRAFT','APPROVAL_PENDING','SUPERSEDED']);
    expect(earlier.find(r=>r.status==='APPROVAL_PENDING')?.reference).toBe(current.response!.rows.find(r=>r.kind==='CORRECTION')!.reference);
  });
  it('retains a refused ordinary draft and withholds all private comparison witnesses',()=>{
    const read=currentCases(),input=read.rows.find(r=>r.status==='APPROVED')!;
    Object.assign(input,{rawEvidence:'never display raw proof'});
    const rows=staffUnpostedRows(current,read)!,row=rows.find(r=>r.status==='APPROVED')!;
    expect(rows.find(r=>r.status==='DRAFT')?.refusal).toBe('Insufficient AVAILABLE for this transfer');
    for(const privateValue of [input.intent.source.agent,input.intent.destination.account,input.intent.maker,input.approval!.checker!,
      'never display raw proof',current.scope.tenant,current.scope.session]) expect(JSON.stringify(row)).not.toContain(privateValue);
    const earlier=staffUnpostedRows(early,staffUnpostedExample(early))!;
    const pending=earlier.find(r=>r.status==='APPROVAL_PENDING')!;
    const receipt=staffTransferRows(current)!.find(r=>r.reference===pending.reference)!;
    expect(sameWorkbenchParty(pending,'parent',receipt,'parent')).toBe(true);
    expect(unpostedPartiesMatch(pending,receipt)).toBe(true);
  });
  it('accepts only the ETB two-digit fixture and preserves values beyond Number precision',()=>{
    const read=currentCases(),row=read.rows.find(r=>r.status==='DRAFT')!;
    for(const [input,expected] of [['000500.00','500.00 ETB'],['9999999999999999.99','9,999,999,999,999,999.99 ETB']]) {
      row.intent.gross=input;
      expect(staffUnpostedRows(current,read)!.find(r=>r.reference===row.reference)?.gross).toBe(expected);
    }
    for(const amount of ['0.00','-1.00','1.001','100','1e2','12345678901234567.00','NaN']) {
      row.intent.gross=amount;expect(staffUnpostedRows(current,read)).toBeNull();
    }
    expect(staffUnpostedRows({...current,scope:{...current.scope,minorUnits:3}},read)).toBeNull();
  });
  it('displays the separately supplied staff-safe refusal for an applicable stop',()=>{
    const {read,row}=approved();
    row.refusal!.code='APPLICABLE_EMERGENCY_STOP';
    row.refusal!.staffExplanation='Tenant-wide stop blocked this execution';
    expect(staffUnpostedRows(current,read)![0].refusal).toBe(row.refusal!.staffExplanation);
    row.refusal!.staffExplanation=' ';
    expect(staffUnpostedRows(current,read)).toBeNull();
  });
  it('orders simultaneous updates by opaque FT reference and rejects duplicate cases',()=>{
    const read=currentCases(),base=read.rows.find(r=>r.status==='DRAFT')!;
    base.refusal=null;
    const other=structuredClone(base);other.reference=other.reference.slice(0,-3)+'009';
    other.history[0].reference=other.reference;other.snapshot!.reference=other.reference;
    read.rows=[base,other];
    expect(staffUnpostedRows(current,read)?.map(r=>r.reference)).toEqual([other.reference,base.reference]);
    read.rows=[base,base];expect(staffUnpostedRows(current,read)).toBeNull();
  });
  it('requires explicit absence for every posting or consumption field',()=>{
    for(const name of ['outEntry','inEntry','confirmedAt','completedAt','capDay','capSettingsHistory','capWindowFrom','capWindowTo']) {
      const {read,row}=approved();
      Object.assign(row,{[name]:'unexpected'});expect(staffUnpostedRows(current,read)).toBeNull();
      Reflect.deleteProperty(row,name);expect(staffUnpostedRows(current,read)).toBeNull();
    }
  });
  it('keeps empty, unavailable and stale distinct',()=>{
    const empty=staffTransferExamples.empty;
    expect(staffUnpostedRows(empty,staffUnpostedExample(empty))).toEqual([]);
    expect(staffUnpostedRows(current,null)).toBeNull();
    expect(staffUnpostedRows(early,staffUnpostedExample(early,'STALE'))).toHaveLength(2);
    for (const view of [staffTransferExamples.denied,staffTransferExamples.switched,staffTransferExamples.missing]) {
      expect(staffUnpostedRows(view,currentCases())).toBeNull();
    }
    const read=currentCases();read.state='STALE';
    expect(staffUnpostedRows(current,read)).toBeNull();
  });
  const replacements:Record<string,(r:UnpostedCase)=>void>={
    'future case history':r=>{r.history[2].at='2027-01-01T12:00:00Z';},
    'malformed case history':r=>{r.history[0].at='2026-02-30T12:00:00Z';},
    'invalid transfer reference':r=>{r.reference='unknown';},
    'unmasked counterparty':r=>{r.intent.source.mask='Account details';},
    'same account':r=>{r.intent.source.account=r.intent.destination.account;},
    'empty history':r=>{r.history=[];},
    'unexpected debit':r=>Object.assign(r,{outEntry:'issued'}),
    'missing explicit cap absence':r=>Reflect.deleteProperty(r,'capDay'),
    'recorded cap window':r=>Object.assign(r,{capWindowTo:r.scope.asOf}),
    'missing approved status in history':r=>{r.history.pop();},
    'initial event in wrong order':r=>{r.history.reverse();},
    'foreign event witness':r=>{r.history[1].scope={...r.scope,session:'other'};},
    'duplicate maker checker':r=>{r.history[2].actor=r.intent.maker;r.approval!.checker=r.intent.maker;},
    'partial countertransfer':r=>{r.intent.gross=r.approval!.intent.gross='499.00';},
    'wrong account orientation':r=>{[r.intent.source,r.intent.destination]=[r.intent.destination,r.intent.source];},
    'wrong currency':r=>{r.intent.currency='USD';},
    'correcting a correction':r=>{r.intent.original=current.response!.rows.find(x=>x.kind==='CORRECTION')!.reference;},
    'different sealed reason':r=>{r.approval!.intent.reason='Another authorized note';},
    'stale approval policy':r=>{r.snapshot!.policyVersion++;},
    'foreign approval resource':r=>{r.approval!.reference=r.intent.original!;},
    'approval already settled':r=>{r.approval!.state='REJECTED';},
    'refusal before approval':r=>{r.refusal!.at=r.history[0].at;},
    'invented refusal':r=>Object.assign(r.refusal!,{code:'METHOD_STOP'}),
  };
  it.each(Object.entries(replacements))('withholds inconsistent observation: %s',(_,mutate)=>{
    const {read,row}=approved();mutate(row);expect(staffUnpostedRows(current,read)).toBeNull();
  });
  it('requires an explicit terminal reason and settles an unexecuted approval',()=>{
    const read=currentCases(),row=read.rows.find(r=>r.status==='REJECTED')!;
    row.approval!.state='APPROVED';expect(staffUnpostedRows(current,read)).toBeNull();
    row.approval!.state='REJECTED';row.history.at(-1)!.reason=' ';
    expect(staffUnpostedRows(current,read)).toBeNull();
  });
  it('requires a single open correction even when the competing filing has its own valid identity',()=>{
    const {read,row}=approved(),other=structuredClone(row);
    other.reference=other.reference.slice(0,-3)+'020';
    other.history.forEach(event=>event.reference=other.reference);
    other.approval!.id='32aa0fcb-79ce-4728-8e77-0dd6017cd044';
    for(const witness of [other.approval!,other.refusal!,other.snapshot!]) witness.reference=other.reference;
    read.rows.push(other);
    expect(staffUnpostedRows(current,read)).toBeNull();
  });
});
