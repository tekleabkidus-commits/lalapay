export type OnBehalfKind='exact'|'custom'|'pnf';
export type OnBehalfEvidence=Readonly<{reference:string;label:string;availableForReview:boolean}>;
export type OnBehalfAmountReview=Readonly<{amount:string;direction:'exact'|'downward'|'upward';delta:string;available:string;eligible:boolean;problem?:'CAP_EXCEEDED'|'INSUFFICIENT_AVAILABLE_FLOAT'}>;
type OnBehalfPayload=Readonly<{depositReference:string;requested:string;confirmed:string;currency:string;agentReference:string;kind:'exact'|'custom';evidenceRefs:readonly string[];notes:string;reason:string}>;
export type OnBehalfApproval=Readonly<{reference:string;version:string;subjectVersion:string;expiresAt:string;status:'PENDING'|'EXPIRED'|'REJECTED'|'EXECUTED';initiatorReference:string;viewerReference:string;payloadMatches:boolean;payload:OnBehalfPayload}>;
/** Supplied local view examples only; not a generated DTO, permission grant or authenticated approval. */
export type OnBehalfFixture=Readonly<{reference:string;version:string;status:'PAYMENT_SUBMITTED'|'CONFIRMED'|'PAYMENT_NOT_FOUND'|'AWAITING_PAYMENT';requested:string;currency:string;agentReference:string;agentContext:'unavailable'|'blocked'|'suspended'|'nonresponsive'|'available';scope:'available'|'removed';fresh:boolean;mfaCurrent:boolean;phase:'proposal'|'pending'|'checker';permissions:Readonly<{confirm:boolean;pnf:boolean}>;evidence:readonly OnBehalfEvidence[];evidenceOutcome:'received'|'notReceived'|'inconclusive';verifiedReceived?:string;customDefault:string;reviews:readonly OnBehalfAmountReview[];capMaximum:string;capRemaining:string;capWindowEndsAt:string;timeZone:string;approval?:OnBehalfApproval}>;
export const onBehalfKinds=Object.freeze(['exact','custom','pnf'] as const);
const evidence=Object.freeze([Object.freeze({reference:'evidence-local-deposit-24',label:'Supplied deposit account evidence',availableForReview:true})]);
const reviews=Object.freeze([
 Object.freeze({amount:'2000.00',direction:'exact',delta:'0.00',available:'3000.00',eligible:true}),
 Object.freeze({amount:'1500.00',direction:'downward',delta:'500.00',available:'3000.00',eligible:true}),
 Object.freeze({amount:'2500.00',direction:'upward',delta:'500.00',available:'3000.00',eligible:true}),
] as const);
const base={reference:'DP-LOCAL-STAFF-24',version:'1',status:'PAYMENT_SUBMITTED',requested:'2000.00',currency:'ETB',agentReference:'AG-LOCAL-24',agentContext:'unavailable',scope:'available',fresh:true,mfaCurrent:true,phase:'proposal',permissions:Object.freeze({confirm:true,pnf:true}),evidence,evidenceOutcome:'received',verifiedReceived:'2000.00',customDefault:'2000.00',reviews,capMaximum:'5000.00',capRemaining:'7500.00',capWindowEndsAt:'2026-09-10T00:00:00Z',timeZone:'UTC'} as const;
const approval=Object.freeze({reference:'approval-local-deposit-24',version:'1',subjectVersion:'1',expiresAt:'2026-09-10T00:00:00Z',status:'PENDING',initiatorReference:'staff-local-maker',viewerReference:'staff-local-checker',payloadMatches:true,payload:Object.freeze({depositReference:base.reference,requested:base.requested,confirmed:'2500.00',currency:base.currency,agentReference:base.agentReference,kind:'custom',evidenceRefs:Object.freeze(['evidence-local-deposit-24']),notes:'Supplied evidence shows the received amount.',reason:'Assigned agent unavailable; supplied evidence reviewed.'})} as const);
export const onBehalfFixtures=Object.freeze({
 proposal:Object.freeze({...base}),upward:Object.freeze({...base,verifiedReceived:'2500.00',customDefault:'2500.00'}),downward:Object.freeze({...base,verifiedReceived:'1500.00',customDefault:'1500.00'}),pnfEvidence:Object.freeze({...base,evidenceOutcome:'notReceived',verifiedReceived:undefined} as const),
 pending:Object.freeze({...base,verifiedReceived:'2500.00',phase:'pending',approval} as const),checker:Object.freeze({...base,verifiedReceived:'2500.00',phase:'checker',approval} as const),
 self:Object.freeze({...base,verifiedReceived:'2500.00',phase:'checker',approval:Object.freeze({...approval,viewerReference:approval.initiatorReference})} as const),
 mismatch:Object.freeze({...base,verifiedReceived:'2500.00',phase:'checker',approval:Object.freeze({...approval,payloadMatches:false})} as const),
 expired:Object.freeze({...base,verifiedReceived:'2500.00',phase:'checker',approval:Object.freeze({...approval,status:'EXPIRED',expiresAt:'2026-09-08T00:00:00Z'})} as const),
 missingEvidence:Object.freeze({...base,evidence:Object.freeze([]),evidenceOutcome:'inconclusive'} as const),
 capBlocked:Object.freeze({...base,verifiedReceived:'2500.00',customDefault:'2500.00',capRemaining:'400.00',reviews:Object.freeze(reviews.map(r=>Object.freeze({...r,eligible:false,problem:'CAP_EXCEEDED'} as const)))}),
 floatBlocked:Object.freeze({...base,verifiedReceived:'2500.00',customDefault:'2500.00',reviews:Object.freeze(reviews.map(r=>r.direction==='upward'?Object.freeze({...r,available:'400.00',eligible:false,problem:'INSUFFICIENT_AVAILABLE_FLOAT'} as const):r))}),
} satisfies Record<string,OnBehalfFixture>);
