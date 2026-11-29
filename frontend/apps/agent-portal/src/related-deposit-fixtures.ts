import type {RelatedWindow,RelatedCandidate} from './related-deposit-projection';

const scope={session:'sample-session-1',tenant:'tenant-demo',agent:'agent-demo',provider:'provider-example',revision:'related-1'};
const observedAt='2026-09-10T10:16:00Z';
const first='sample-player-51',second='sample-player-52';
const expiry:RelatedCandidate={...scope,player:first,source:'routed',reference:'DP-LOCAL-CLOSED-51',status:'EXPIRED',
  closedAt:'2026-09-10T10:15:00Z',requested:'1250.00',currency:'ETB',method:'bank'};
const missing:RelatedCandidate={...scope,player:second,source:'routed',reference:'DP-LOCAL-CLOSED-52',status:'PAYMENT_NOT_FOUND',
  closedAt:'2026-09-10T10:06:00Z',requested:'425.00',currency:'ETB',method:'bank'};
const base:RelatedWindow={...scope,realm:'agent',lifecycle:'ACTIVE',featureEnabled:true,grants:['manual_deposits.create'],
  limitsEnabled:true,entryPermitted:true,lookupAvailable:true,fresh:true,observedAt,requestedPlayer:first,linkRequired:true,
  lookup:{...scope,fresh:true,player:first,maskedId:'•••• 4321',maskedName:'A••• D•••',observedAt},rows:[expiry,missing]};
export const relatedWindows={
  first:base,
  second:{...base,requestedPlayer:second,lookup:{...scope,fresh:true,player:second,maskedId:'•••• 4321',maskedName:'B••• M•••',observedAt}},
  empty:{...base,rows:[]}, stale:{...base,fresh:false}, unavailable:{...base,lookup:null},
} satisfies Record<string,RelatedWindow>;
