import {agentFloatExamples} from './agent-float';
import type {AgentTransferRead,OwnTransfer,TransferPage,TransferTicket} from './transfer-history';

// This bounded September 19 observation is separate from September 18's complete ledger and its local FT alias.
export function transferExample(account:keyof typeof agentFloatExamples):AgentTransferRead|null {
  if (!['current','zero','replacement','suspended','stale'].includes(account)) return null;
  const {tenant,agent,account:accountId,currency,minorUnits,session,lifecycle}=agentFloatExamples[account];
  const asOf='2026-09-19T10:05:00Z', stale=account==='stale';
  const ticket:TransferTicket={realm:'agent',tenant,agent,account:accountId,currency,minorUnits,lifecycle,session,
    asOf,from:'2026-09-19T00:00:00Z',observedAt:stale?'2026-09-19T10:15:00Z':asOf,state:stale?'STALE':'CURRENT',
    revision:account==='zero'?1:12,creationEnabled:false};
  const page=(cursor:string|null,next:string|null,rows:OwnTransfer[]):TransferPage=>({...ticket,cursor,next,rows,complete:true});
  if (account==='zero') return {...ticket,pages:[page(null,null,[])]};
  const outgoing='FT-01K5J6PE000000000000000002',incoming='FT-01K5J6PE000000000000000001';
  const atOut='2026-09-19T10:00:00Z', atIn='2026-09-19T09:00:00Z';
  const sent:OwnTransfer={...ticket,reference:outgoing,status:'POSTED',direction:'OUT',maskedParty:'•••• 0042',gross:'250.00',postedAt:atOut,
    leg:{...ticket,id:'transfer-history-leg-11',sequence:'11',postedAt:atOut,entryType:'TRANSFER_OUT',reference:outgoing,
      operationReference:outgoing+'-OUT',amount:'-250.00',balanceAfter:'12275.75',attribution:null},recovery:{kind:'sender',evaluated:true}};
  const received:OwnTransfer={...ticket,reference:incoming,status:'POSTED',direction:'IN',maskedParty:'•••• 0087',gross:'500.00',postedAt:atIn,
    leg:{...ticket,id:'transfer-history-leg-9',sequence:'9',postedAt:atIn,entryType:'TRANSFER_IN',reference:incoming,
      operationReference:incoming+'-IN',amount:'500.00',balanceAfter:'12650.75',attribution:null},
    recovery:{kind:'recipient',detail:{...ticket,reference:incoming,amount:'125.00',balanceAfter:'12525.75'}}};
  const recent=page(null,'saved-older-transfers',[sent]);
  return {...ticket,pages:account==='replacement'?[recent]:[recent,page('saved-older-transfers',null,[received])]};
}
