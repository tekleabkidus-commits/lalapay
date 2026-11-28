export type FrozenExit='paid'|'redirect'|'cancel';
export type FrozenEvidence=Readonly<{reference:string;label:string;availableForReview:boolean}>;
type SealedPayload=Readonly<{caseReference:string;amount:string;currency:string;agentReference:string;verdict:FrozenExit;evidenceRefs:readonly string[];notes:string;reason:string;payoutReference?:string}>;
export type FrozenApproval=Readonly<{reference:string;version:string;subjectVersion:string;status:'PENDING'|'EXPIRED'|'REJECTED'|'EXECUTED';initiatorReference:string;viewerReference:string;payloadMatches:boolean;payload:SealedPayload}>;
/** Provisional local view fixtures, never a generated DTO, authenticated hash or permission assertion. */
export type FrozenReviewFixture=Readonly<{reference:string;version:string;amount:string;currency:string;agentReference:string;frozenAge:string;fresh:boolean;scope:'available'|'removed';phase:'proposal'|'pending'|'checker';permissions:Readonly<Record<FrozenExit,boolean>>;mfaCurrent:boolean;evidenceConclusive:boolean;evidence:readonly FrozenEvidence[];approval?:FrozenApproval;problem?:'EXTERNAL_REFERENCE_ALREADY_USED'}>;
export const frozenExits=Object.freeze(['paid','redirect','cancel'] as const);
const evidence=Object.freeze([Object.freeze({reference:'evidence-local-bank-1',label:'Local statement line',availableForReview:true})]);
const base={reference:'WD-LOCAL-FROZEN-20',version:'1',amount:'2500.00',currency:'ETB',agentReference:'AG-LOCAL-20',frozenAge:'02:00:00',fresh:true,scope:'available',phase:'proposal',permissions:Object.freeze({paid:true,redirect:true,cancel:true}),mfaCurrent:true,evidenceConclusive:true,evidence} as const;
const approval=Object.freeze({reference:'approval-local-20',version:'1',subjectVersion:'1',status:'PENDING',initiatorReference:'staff-local-maker',viewerReference:'staff-local-checker',payloadMatches:true,payload:Object.freeze({caseReference:base.reference,amount:base.amount,currency:base.currency,agentReference:base.agentReference,verdict:'paid',evidenceRefs:Object.freeze(['evidence-local-bank-1']),notes:'Supplied statement matches the payout.',reason:'Supplied evidence confirms the agent paid.',payoutReference:'TX-LOCAL-SEALED-20'})} as const);
export const frozenFixtures=Object.freeze({
 proposal:Object.freeze({...base}),pending:Object.freeze({...base,phase:'pending',approval} as const),checker:Object.freeze({...base,phase:'checker',approval} as const),
 self:Object.freeze({...base,phase:'checker',approval:Object.freeze({...approval,viewerReference:approval.initiatorReference})} as const),
 mismatch:Object.freeze({...base,phase:'checker',approval:Object.freeze({...approval,payloadMatches:false})} as const),
 expired:Object.freeze({...base,phase:'checker',approval:Object.freeze({...approval,status:'EXPIRED'})} as const),
 missingEvidence:Object.freeze({...base,evidence:Object.freeze([]),evidenceConclusive:false}),duplicate:Object.freeze({...base,problem:'EXTERNAL_REFERENCE_ALREADY_USED'} as const)
} satisfies Record<string,FrozenReviewFixture>);
