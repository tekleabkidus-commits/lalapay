import type {DepositWindow,StaffDeposit} from './staff-deposit-projection';

const tenant='tenant-demo';
const stamp=(time:string)=>'2026-09-10T'+time+':00Z';
const common={tenant,currency:'ETB',agentRef:'AG-LOCAL-32',method:'bank',maskedPlayer:'•••• 4321'} as const;
const submitted:StaffDeposit={...common,reference:'DP-LOCAL-DOWN',state:'PAYMENT_SUBMITTED',requested:'1000.00',
  assignedAt:stamp('08:43'),submittedAt:stamp('08:58'),deadline:stamp('09:03')};
const waiting:StaffDeposit={...common,reference:'DP-LOCAL-WALLET',state:'AWAITING_PAYMENT',requested:'350.00',
  method:'wallet',maskedPlayer:'•••• 8765',assignedAt:stamp('08:50'),deadline:stamp('09:05')};
const reference='DP-LOCAL-STAFF-EXACT-41';
const exact={...common,reference,state:'CONFIRMED',requested:'225.50',agentRef:'AG-LOCAL-41',maskedPlayer:'•••• 4141',
  assignedAt:stamp('08:00'),submittedAt:stamp('08:05'),
  receipt:{tenant,reference,currency:'ETB',amount:'225.50',at:stamp('08:09'),customization:'NONE'}} as const satisfies StaffDeposit;
const grants=['deposits.view','deposits.view_pending','deposits.view_confirmed','deposits.view_details'];
const current:DepositWindow={tenant,realm:'tenant',staff:'staff-local-31',revision:'deposit-list-1',observedAt:stamp('09:00'),
  fresh:true,grants,rows:[submitted,waiting,exact]};
// Each completed observation has its own staff-visible identity. The player examples expose R and C.
function customized(reference:string, direction:'DOWNWARD'|'UPWARD', confirmed:string, maskedPlayer:string) {
  return {...common,reference,state:'CONFIRMED',requested:'1000.00',maskedPlayer,
    assignedAt:stamp('09:51'),submittedAt:stamp('10:00'),
    receipt:{tenant,reference,currency:'ETB',requested:'1000.00',amount:confirmed,at:stamp('10:05'),customization:direction}} as const satisfies StaffDeposit;
}
export const confirmedDeposits = {
  exact, downward:customized('DP-LOCAL-ADJUSTED-42','DOWNWARD','500.00','•••• 4242'),
  upward:customized('DP-LOCAL-ADJUSTED-43','UPWARD','1500.00','•••• 4343'),
};
const history:DepositWindow={...current,revision:'deposit-history-2',observedAt:stamp('10:05'),
  grants:[...grants,'customized_deposits.view','customized_deposits.view_details'],
  rows:Object.values(confirmedDeposits)};
const expiredRef='DP-LOCAL-CLOSED-51',missingRef='DP-LOCAL-CLOSED-52';
const expired:StaffDeposit={...common,reference:expiredRef,state:'EXPIRED',requested:'1250.00',assignedAt:stamp('09:59'),
  closure:{tenant,reference:expiredRef,state:'EXPIRED',paymentDeadline:stamp('10:05'),at:stamp('10:15')}};
export const notFoundDeposit={...common,reference:missingRef,state:'PAYMENT_NOT_FOUND',requested:'425.00',
  assignedAt:stamp('09:50'),submittedAt:stamp('10:00'),closure:{tenant,reference:missingRef,state:'PAYMENT_NOT_FOUND',at:stamp('10:06')}} as const satisfies StaffDeposit;
const closedGrants=['deposits.view','deposits.view_details','deposits.view_expired','deposits.view_payment_not_found'];
const closed:DepositWindow={...current,revision:'deposit-closures-1',observedAt:stamp('10:15'),grants:closedGrants,rows:[expired,notFoundDeposit]};
export const depositWindows={
  closed, expiredOnly:{...closed,grants:closedGrants.filter(grant=>grant!=='deposits.view_payment_not_found')},
  closedListOnly:{...closed,grants:closedGrants.filter(grant=>grant!=='deposits.view_details')},closedStale:{...closed,fresh:false},
  history, historyListOnly:{...history,grants:[...grants,'customized_deposits.view']},
  historyOrdinary:{...history,grants}, historyStale:{...history,fresh:false},
  current, stale:{...current,fresh:false}, empty:{...current,rows:[]},
  listOnly:{...current,grants:grants.filter(grant=>grant!=='deposits.view_details')}, denied:{...current,grants:[]},
};
