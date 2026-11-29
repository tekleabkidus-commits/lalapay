import {expect,it} from 'vitest';
import {staffTransferExamples} from '../apps/backoffice/src/staff-transfer-fixtures';
import {staffTransferRows} from '../apps/backoffice/src/staff-transfers';
import {staffUnpostedExample} from '../apps/backoffice/src/staff-unposted-transfer-fixtures';
import {staffUnpostedRows} from '../apps/backoffice/src/staff-unposted-transfer-projection';
import {continuesUnposted,type UnpostedHistory} from '../apps/backoffice/src/staff-transfer-observations';

function observation(key:'earlier'|'current',stale=false):UnpostedHistory {
  const view=staffTransferExamples[key],read=staffUnpostedExample(view,stale?'STALE':'CURRENT')!;
  return {scope:{...view.scope},observedAt:read.observedAt,rows:staffUnpostedRows(view,read)!};
}
it('admits newer ongoing cases, a posted replacement and a progressively stale observation',()=>{
  const earlier=observation('earlier'),next=observation('current'),posted=staffTransferRows(staffTransferExamples.current)!;
  expect(continuesUnposted(earlier,next,posted)).toBe(true);
  expect(continuesUnposted(earlier,next,[])).toBe(false);
  expect(continuesUnposted(next,observation('current',true),posted)).toBe(true);
  expect(continuesUnposted(observation('current',true),next,posted)).toBe(false);
  expect(continuesUnposted(next,earlier,posted)).toBe(false);
});
it('requires preserved approval identity, immutable intent, posted actor and complete terminal history',()=>{
  const prior=observation('current'),posted=staffTransferRows(staffTransferExamples.current)!;
  const changes:((next:UnpostedHistory)=>void)[]=[
    next=>{next.rows=next.rows.filter(row=>row.status!=='WITHDRAWN');},
    next=>{next.rows.find(row=>row.status==='APPROVED')!.approvalReference='replacement';},
    next=>{next.rows.find(row=>row.status==='APPROVED')!.reason='replacement';},
    next=>{next.rows.find(row=>row.status==='APPROVED')!.history[0].at='2026-09-19T00:00:00Z';},
    next=>{next.rows.find(row=>row.status==='REJECTED')!.history.at(-1)!.reason='changed';},
  ];
  for(const change of changes) {
    const next=observation('current');next.scope.revision++;change(next);
    expect(continuesUnposted(prior,next,posted)).toBe(false);
  }
  const exchanged=posted.map(row=>row.kind==='CORRECTION'?{...row,actor:'wrong maker'}:row);
  expect(continuesUnposted(observation('earlier'),prior,exchanged)).toBe(false);
});
