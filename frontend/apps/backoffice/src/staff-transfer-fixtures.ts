import type {Party,StaffLeg,StaffTransfer,StaffTransferScope,StaffTransferView} from './staff-transfers';

const main:Party={agent:'agent-demo',account:'account-float-demo',mask:'•••• 0015'};
const parent:Party={agent:'agent-transfers-parent',account:'account-transfers-parent',mask:'•••• 0087'};
const child:Party={agent:'agent-transfers-child',account:'account-transfers-child',mask:'•••• 0042'};
const incoming='FT-01K5J6PE000000000000000001',outgoing='FT-01K5J6PE000000000000000002',returned='FT-01K5J6PE000000000000000003';

// Staff-only observations. The two September 19 identifiers and agent-owned legs are independently captured here.
function capture(early:boolean):StaffTransferView {
  const scope:StaffTransferScope={tenant:'tenant-demo',staff:'staff-transfer-inspection',session:'staff-transfer-workbench-session',
    currency:'ETB',minorUnits:2,from:'2026-09-19T00:00:00Z',asOf:early?'2026-09-19T10:05:00Z':'2026-09-20T09:05:00Z',revision:early?1:2};
  function leg(reference:string,at:string,owner:Party,direction:'IN'|'OUT',id:string,sequence:string,amount:string,balanceAfter:string):StaffLeg {
    return {scope,reference,operation:reference+'-'+direction,entry:{tenant:scope.tenant,agent:owner.agent,account:owner.account,currency:scope.currency,
      minorUnits:scope.minorUnits,asOf:at,revision:reference===returned?13:12,id,sequence,postedAt:at,entryType:direction==='IN'?'TRANSFER_IN':'TRANSFER_OUT',
      reference,amount,balanceAfter,attribution:reference===returned?'Staff':null}};
  }
  const atIn='2026-09-19T09:00:00Z',atOut='2026-09-19T10:00:00Z',atCorrection='2026-09-20T09:00:00Z';
  const received:StaffTransfer={scope,reference:incoming,kind:'PARENT_TO_CHILD',status:'POSTED',gross:'500.00',at:atIn,original:null,
    facts:{scope,reference:incoming,parent,child:main,hierarchyVersion:2,policyVersion:4,riskRecipientAllowed:true},
    actor:{scope,reference:incoming,realm:'agent',agent:parent.agent},
    debit:leg(incoming,atIn,parent,'OUT','staff-transfer-parent-4','4','-500.00','9500.00'),
    credit:leg(incoming,atIn,main,'IN','transfer-history-leg-9','9','500.00','12650.75'),
    recovery:{scope,reference:incoming,agent:main.agent,account:main.account,amount:'125.00',balanceAfter:'12525.75',
      reconciliation:{scope,reference:incoming,agent:main.agent,account:main.account,creditId:'transfer-history-leg-9',creditSequence:'9',
        creditAmount:'500.00',creditBalance:'12650.75',recovered:'125.00',closingBalance:'12525.75',
        entries:[{id:'staff-transfer-recovery-10',sequence:'10',amount:'-125.00',balanceAfter:'12525.75'}]},postings:[{...leg(incoming,atIn,main,'IN','staff-transfer-recovery-10','10','-125.00','12525.75').entry,entryType:'REVERSAL',reference:null,attribution:'System'}]}};
  const sent:StaffTransfer={scope,reference:outgoing,kind:'PARENT_TO_CHILD',status:'POSTED',gross:'250.00',at:atOut,original:null,
    facts:{scope,reference:outgoing,parent:main,child,hierarchyVersion:3,policyVersion:4,riskRecipientAllowed:true},
    actor:{scope,reference:outgoing,realm:'agent',agent:main.agent},
    debit:leg(outgoing,atOut,main,'OUT','transfer-history-leg-11','11','-250.00','12275.75'),
    credit:leg(outgoing,atOut,child,'IN','staff-transfer-child-5','5','250.00','650.00'),
    recovery:{scope,reference:outgoing,agent:child.agent,account:child.account,amount:'50.00',balanceAfter:'600.00',
      reconciliation:{scope,reference:outgoing,agent:child.agent,account:child.account,creditId:'staff-transfer-child-5',creditSequence:'5',
        creditAmount:'250.00',creditBalance:'650.00',recovered:'50.00',closingBalance:'600.00',
        entries:[{id:'staff-transfer-recovery-6',sequence:'6',amount:'-50.00',balanceAfter:'600.00'}]},postings:[{...leg(outgoing,atOut,child,'IN','staff-transfer-recovery-6','6','-50.00','600.00').entry,entryType:'REVERSAL',reference:null,attribution:'System'}]}};
  const correction:StaffTransfer={scope,reference:returned,kind:'CORRECTION',status:'POSTED',gross:'250.00',at:atCorrection,original:outgoing,
    facts:{scope,reference:returned,parent:main,child,hierarchyVersion:3,policyVersion:5,riskRecipientAllowed:false},
    actor:{scope,reference:returned,realm:'tenant',maker:'STAFF-LOCAL-FINANCE-12',checker:'STAFF-LOCAL-FINANCE-14'},
    debit:leg(returned,atCorrection,child,'OUT','staff-transfer-child-7','7','-250.00','350.00'),
    credit:leg(returned,atCorrection,main,'IN','staff-transfer-agent-12','12','250.00','12525.75'),recovery:null};
  return {scope,realm:'tenant',current:true,grants:['float_transfers.view'],response:{scope,complete:true,rows:early?[sent,received]:[correction,sent,received]}};
}
const current=capture(false);
const emptyScope={...current.scope,from:'2026-09-16T00:00:00Z',asOf:'2026-09-16T23:59:59Z',revision:1};
export const staffTransferExamples={
  current,earlier:capture(true),empty:{...current,scope:emptyScope,response:{scope:emptyScope,complete:true,rows:[]}},
  missing:{...current,response:null},denied:{...current,grants:['float_transfers.correct']},
  switched:{...current,scope:{...current.scope,tenant:'tenant-switched',session:'changed-staff-session'}},
} satisfies Record<string,StaffTransferView>;
