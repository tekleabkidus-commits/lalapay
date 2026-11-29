import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {expect,it} from 'vitest';
import {App} from '../apps/agent-portal/src/App';
import {relatedWindows} from '../apps/agent-portal/src/related-deposit-fixtures';
import {allowsRelated,relatedCandidates,suppliedPlayer,type RelatedWindow} from '../apps/agent-portal/src/related-deposit-projection';
import {depositWindows} from '../apps/backoffice/src/staff-deposit-fixtures';

const view=relatedWindows.first,subject=view.requestedPlayer;
it('hides both agent navigation and flow outside the effective allowance',()=>{
  for(const patch of [{realm:'tenant'},{lifecycle:'SUSPENDED'},{lifecycle:'RISK_FROZEN'},{featureEnabled:false},
    {session:''},{entryPermitted:false},{entryPermitted:undefined},{limitsEnabled:false},{lookupAvailable:false},{grants:['manual_deposits.view']},{agent:''},{provider:''}]){
    const denied={...view,...patch} as RelatedWindow;
    expect(allowsRelated(denied)).toBe(false);
    expect(relatedCandidates(denied,subject)).toEqual([]);
    expect(renderToStaticMarkup(React.createElement(App,{relatedDepositFixture:denied}))).not.toContain('late-payment-support');
  }
});
it('requires a fresh lookup for the exact requested player even with the same masked ID',()=>{
  expect(relatedCandidates(view,null)).toEqual([]);
  expect(relatedCandidates(view,relatedWindows.second.requestedPlayer)).toEqual([]);
  for(const patch of [{session:'old'},{player:'another'},{agent:'parent-agent'},{provider:'other'},{tenant:'foreign'},{revision:'prior'},{fresh:false},
    {observedAt:'2026-09-10T10:16:00.00001Z'},{maskedId:'raw-player'},{maskedName:'Full Name'}]){
    expect(suppliedPlayer({...view,lookup:{...view.lookup!,...patch}})).toBeNull();
  }
  expect(suppliedPlayer(relatedWindows.unavailable)).toBeNull();expect(suppliedPlayer(relatedWindows.stale)).toBeNull();
  expect(view.lookup!.maskedId).toBe(relatedWindows.second.lookup.maskedId);
  for(const sample of [view,relatedWindows.second]){
    const result=relatedCandidates(sample,sample.requestedPlayer);
    expect(result).toHaveLength(1);
    const staff=depositWindows.closed.rows.find(row=>row.reference===result[0].reference);
    expect(staff?.tenant).toBe(sample.tenant);
    expect(staff?.state).toBe(result[0].status);
    expect(staff?.closure?.at).toBe(result[0].closedAt);
    expect(staff?.maskedPlayer).toBe(sample.lookup!.maskedId);
  }
});
it('rejects ambiguous, active, malformed, manual and out-of-scope candidates',()=>{
  const [row]=view.rows;
  for(const patch of [{tenant:'other'},{agent:'parent'},{provider:'foreign'},{revision:'old'},{source:'manual'},{status:'CONFIRMED'},
    {status:'AWAITING_PAYMENT'},{status:'PAYMENT_SUBMITTED'},{player:'foreign'},{reference:'MD-LOCAL-51'},
    {closedAt:'2026-09-10T10:16:00.00001Z'},{requested:1250},{requested:'0.00'},{currency:'USD'},{method:'unknown'}]){
    expect(relatedCandidates({...view,rows:[{...row,...patch} as typeof row]},subject)).toEqual([]);
  }
  for(const other of [row,{...row,agent:'different'},{...row,player:'different'}])
    expect(relatedCandidates({...view,rows:[row,other]},subject)).toEqual([]);
  expect(relatedCandidates({...view,rows:[row,{...row,tenant:'other'}]},subject)).toHaveLength(1);
});

it('recognizes supplied masked initials across scripts and rejects raw names',()=>{
  for(const maskedName of ['ማ•••','ማ••• ተ•••','A\u0301•••','李•••','ማ••• A••• 李•••']){
    const sample={...view,lookup:{...view.lookup!,maskedName}};
    expect(suppliedPlayer(sample)?.maskedName).toBe(maskedName);
    expect(relatedCandidates(sample,subject)).toHaveLength(1);
  }
  for(const maskedName of ['ማርያም','ማርያም•••','Raw Name','A••• Raw','•••','ማ•••<script>']){
    expect(suppliedPlayer({...view,lookup:{...view.lookup!,maskedName}})).toBeNull();
  }
});
