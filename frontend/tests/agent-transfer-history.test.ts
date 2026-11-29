import {describe,expect,it} from 'vitest';
import {agentFloatExamples} from '../apps/agent-portal/src/agent-float';
import {transferExample} from '../apps/agent-portal/src/transfer-examples';
import {continuesTransfers,ownTransfers} from '../apps/agent-portal/src/transfer-history';

const view=agentFloatExamples.current;
const capture=()=>transferExample('current')!;
describe('own posted transfer receipts',()=>{
  it('shows both authorized directions and distinct gross, signed and resulting balances while creation is off',()=>{
    const history=ownTransfers(view,capture())!;
    expect(history.creationEnabled).toBe(false);
    const [sent,received]=history.pages.flat();
    expect(sent).toMatchObject({direction:'OUT',party:'•••• 0042',gross:'250.00 ETB',signed:'−250.00 ETB',balance:'12,275.75 ETB',evaluated:true,exact:null});
    expect(received).toMatchObject({direction:'IN',party:'•••• 0087',signed:'+500.00 ETB',balance:'12,650.75 ETB',
      exact:{amount:'125.00 ETB',balance:'12,525.75 ETB'}});
    const read=capture(), {recovery,leg}=read.pages[1].rows[0];
    if (recovery.kind!=='recipient' || !recovery.detail) throw Error('missing recovery');
    const units=(amount:string)=>BigInt(amount.replace('.',''));
    expect(units(leg.balanceAfter)-units(recovery.detail.amount)).toBe(units(recovery.detail.balanceAfter));
    expect(units(recovery.detail.balanceAfter)+units(read.pages[0].rows[0].leg.amount)).toBe(units(read.pages[0].rows[0].leg.balanceAfter));
    expect(sent.operationReference).toBe(sent.reference+'-OUT');
    expect(received.operationReference).toBe(received.reference+'-IN');
  });
  it('distinguishes a verified empty period, stale read, revoked authority and an absent read',()=>{
    expect(ownTransfers(agentFloatExamples.zero,transferExample('zero'))?.pages).toEqual([[]]);
    expect(ownTransfers(agentFloatExamples.stale,transferExample('stale'))?.stale).toBe(true);
    expect(ownTransfers(agentFloatExamples.suspended,transferExample('suspended'))?.pages).toHaveLength(2);
    expect(ownTransfers(agentFloatExamples.revoked,capture())).toBeNull();
    expect(ownTransfers(agentFloatExamples.switched,capture())).toBeNull();
    expect(ownTransfers({...view,lifecycle:'RISK_FROZEN'},capture())).toBeNull();
    expect(ownTransfers(view,null)).toBeNull();
  });
  it('rejects foreign receipts, parties, cursors, operations, unposted transfers and unbound recovery',()=>{
    const edits:((read:ReturnType<typeof capture>)=>void)[]=[
      read=>{read.session='different';},
      read=>{read.pages[0].rows[0].maskedParty='Full name';},
      read=>{read.pages[0].rows[0].leg.reference='FT-LOCAL-LEDGER-15';},
      read=>{read.pages[0].rows[0].leg.operationReference+='-IN';},
      read=>{read.pages[0].rows[0].gross='200.00';},
      read=>{Object.assign(read.pages[0].rows[0],{status:'DRAFT'});},
      read=>{read.pages[0].rows[0].recovery=read.pages[1].rows[0].recovery;},
      read=>{Object.assign(read.pages[0].rows[0].recovery,{detail:{amount:'999.00'}});},
      read=>{read.pages[0].complete=false;},
    ];
    for (const edit of edits) {const read=capture();edit(read);expect(ownTransfers(view,read)).toBeNull();}
  });
  it('keeps the recent page while an older cursor is unavailable, invalid or arriving',()=>{
    const edits:((read:ReturnType<typeof capture>)=>void)[]=[
      read=>{read.pages.pop();},
      read=>{read.pages[1].rows[0].tenant='elsewhere';},
      read=>{read.pages[1].rows[0].leg.agent='other';},
      read=>{read.pages[1].session='different';},
      read=>{const recovery=read.pages[1].rows[0].recovery;if(recovery.kind==='recipient') recovery.detail!.account='other';},
      read=>{const recovery=read.pages[1].rows[0].recovery;if(recovery.kind==='recipient') recovery.detail!.reference=read.pages[0].rows[0].reference;},
      read=>{read.pages[0].next='unknown';},
      read=>{read.pages[1].rows=[read.pages[0].rows[0]];},
    ];
    const complete=ownTransfers(view,capture())!;
    for (const edit of edits) {
      const read=capture();edit(read);
      const partial=ownTransfers(view,read)!;
      expect(partial.pages).toEqual([complete.pages[0]]);
      expect(partial.olderUnavailable).toBe(true);
    }
    const later=transferExample('replacement')!;
    const partial=ownTransfers(view,later,complete.bindings)!;
    expect(continuesTransfers(complete,partial)).toBe(true);
    expect(continuesTransfers(partial,ownTransfers(view,capture(),partial.bindings)!)).toBe(true);
    const withdrawnPage=capture();
    withdrawnPage.pages.pop();
    const recent=withdrawnPage.pages[0];
    recent.next=null;
    withdrawnPage.revision=recent.revision=recent.rows[0].revision=recent.rows[0].leg.revision=complete.revision+1;
    const retained=new Map([...complete.bindings,...partial.bindings]);
    expect(ownTransfers(view,withdrawnPage,retained)).toBeNull();
    const changed=capture();
    changed.pages[1].rows[0].maskedParty='•••• 0044';
    expect(ownTransfers(view,changed,complete.bindings)?.pages).toEqual([complete.pages[0]]);
    const empty=capture();
    empty.pages[0].rows=[];
    expect(ownTransfers(view,empty)).toBeNull();
  });
  it('preserves exact amounts with leading zeroes and permits recovery funded by existing balance',()=>{
    const read=capture(),received=read.pages[1].rows[0];
    received.gross='0500.00';received.leg.amount='0500.00';
    if (received.recovery.kind!=='recipient') throw Error('missing recipient example');
    received.recovery.detail!.amount='01000.00';received.recovery.detail!.balanceAfter='11650.75';
    expect(ownTransfers(view,read)?.pages[1][0].exact).toEqual({amount:'1,000.00 ETB',balance:'11,650.75 ETB'});
  });
  it('rejects changed posted receipt content and older observations in the same mounted window',()=>{
    const previous=ownTransfers(view,capture())!,changed=capture();
    changed.pages[0].rows[0].maskedParty='•••• 0099';
    expect(continuesTransfers(previous,ownTransfers(view,changed)!)).toBe(false);
    expect(continuesTransfers(previous,{...previous,revision:previous.revision-1})).toBe(false);
    expect(continuesTransfers(previous,previous)).toBe(true);
  });
});
