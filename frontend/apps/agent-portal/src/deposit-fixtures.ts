/** Provisional local view fixtures, not generated API DTOs or approved policy. */
export type DepositReviewFixture=Readonly<{
 method?:'bank'|'wallet';id:string;reference:string;version:string;status:'PAYMENT_SUBMITTED'|'AWAITING_PAYMENT'|'EXPIRED'|'PAYMENT_NOT_FOUND';fresh:boolean;
 requested:string;confirmed:string;delta:string;available:string;direction:'DOWNWARD'|'UPWARD';currency:string;maskedPlayer:string;timeZone:string;
 problem?:Readonly<{code:'INSUFFICIENT_AVAILABLE_FLOAT'|'CAP_EXCEEDED';limitKey?:string;bound?:string;windowEndsAt?:string}>;
}>;
const base={version:'1',status:'PAYMENT_SUBMITTED',fresh:true,requested:'1000.00',currency:'ETB',maskedPlayer:'•••• 4321',timeZone:'Africa/Addis_Ababa'} as const;
const down={confirmed:'800.00',delta:'200.00',available:'5000.00',direction:'DOWNWARD'} as const;
const up={confirmed:'1200.00',delta:'200.00',available:'5000.00',direction:'UPWARD'} as const;
export const depositFixtures=Object.freeze({
 downward:Object.freeze({...base,...down,id:'downward',reference:'DP-LOCAL-DOWN'}),
 upward:Object.freeze({...base,...up,id:'upward',reference:'DP-LOCAL-UP'}),
 insufficient:Object.freeze({...base,...up,id:'insufficient',reference:'DP-LOCAL-FLOAT',available:'100.00',problem:Object.freeze({code:'INSUFFICIENT_AVAILABLE_FLOAT'} as const)}),
 cap:Object.freeze({...base,...up,id:'cap',reference:'DP-LOCAL-CAP',problem:Object.freeze({code:'CAP_EXCEEDED',limitKey:'fixture_confirmation_maximum',bound:'1100.00',windowEndsAt:'2026-09-09T21:00:00Z'} as const)}),
 awaiting:Object.freeze({...base,...down,id:'awaiting',reference:'DP-LOCAL-AWAITING',status:'AWAITING_PAYMENT'} as const),
 expired:Object.freeze({...base,...down,id:'expired',reference:'DP-LOCAL-EXPIRED',status:'EXPIRED'} as const)
} satisfies Record<string,DepositReviewFixture>);

/** A distinct enabled mobile-money assignment in the local queue, with no live account. */
export const walletAssignmentFixture: DepositReviewFixture = Object.freeze({
 ...depositFixtures.awaiting, id:'wallet-awaiting', reference:'DP-LOCAL-WALLET', method:'wallet',
 requested:'350.00', confirmed:'300.00', delta:'50.00', maskedPlayer:'•••• 8765',
});

/** Only the four declared local states are covered; server CAS/authority remains an integration gate. */
export type DepositReviewKind='exact'|'custom'|'pnf';
export const depositReviewActions:Readonly<Record<DepositReviewFixture['status'],readonly DepositReviewKind[]>>=Object.freeze({
 PAYMENT_SUBMITTED:Object.freeze(['exact','custom','pnf'] as const),
 AWAITING_PAYMENT:Object.freeze([]),EXPIRED:Object.freeze([]),PAYMENT_NOT_FOUND:Object.freeze([])
});
