import type {withdrawalCopy} from './withdrawal-copy';
export type WithdrawalReasonFixture=Readonly<{id:string;code:string;version:string;labelKey:keyof typeof withdrawalCopy;label?:string;categoryKey:'playerCategory'|'agentCategory'|'systemCategory';action:'CANCEL'|'REDIRECT';active:boolean}>;
/** App-local preparation data, never a generated API DTO or authority assertion. */
export type WithdrawalReviewFixture=Readonly<{id:string;reference:string;resourceVersion:string;assignmentVersion:string;status:'AGENT_ASSIGNED'|'PROCESSING'|'PAYOUT_CLAIMED'|'FROZEN_FOR_REVIEW';fresh:boolean;scope:'available'|'removed';amount:string;currency:string;maskedDestination:string;proofRequired:boolean;reasons:readonly WithdrawalReasonFixture[];problem?:'EXTERNAL_REFERENCE_ALREADY_USED'|'REASON_CONFIGURATION_CHANGED'}>;
export type WithdrawalReviewKind='start'|'issue'|'claim';
export const withdrawalReviewActions:Readonly<Record<WithdrawalReviewFixture['status'],readonly WithdrawalReviewKind[]>>=Object.freeze({AGENT_ASSIGNED:Object.freeze(['start','issue'] as const),PROCESSING:Object.freeze(['claim','issue'] as const),PAYOUT_CLAIMED:Object.freeze([]),FROZEN_FOR_REVIEW:Object.freeze([])});
/** Protected set including addenda: these five are not agent-selectable. */
export const nonAgentReasonCodes=Object.freeze(['ROUTING_EXHAUSTED','AGENT_UNAVAILABLE_SYSTEM','HOLD_HORIZON_SYSTEM','PLAYER_CANCELLED_SYSTEM','PROVIDER_HOLD_REVOKED_SYSTEM']);
const protectedCancel=Object.freeze(['ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT','INVALID_ACCOUNT_NUMBER','ACCOUNT_NOT_FOUND']);
export function selectableReason(reason:WithdrawalReasonFixture){return reason.active&&!nonAgentReasonCodes.includes(reason.code)&&(!protectedCancel.includes(reason.code)||reason.action==='CANCEL');}
const reasons:readonly WithdrawalReasonFixture[]=Object.freeze([
 Object.freeze({id:'reason-local-invalid',code:'INVALID_ACCOUNT_NUMBER',version:'1',labelKey:'invalidAccount',categoryKey:'playerCategory',action:'CANCEL',active:true} as const),
 Object.freeze({id:'reason-local-unable',code:'AGENT_UNABLE_TO_PROCESS',version:'1',labelKey:'agentUnable',categoryKey:'agentCategory',action:'REDIRECT',active:true} as const),
 ...nonAgentReasonCodes.map(code=>Object.freeze({id:`reason-local-${code}`,code,version:'1',labelKey:'excludedReason',categoryKey:code==='PLAYER_CANCELLED_SYSTEM'?'playerCategory':'systemCategory',action:code==='AGENT_UNAVAILABLE_SYSTEM'?'REDIRECT':'CANCEL',active:true} as const))
]);
const base={resourceVersion:'1',assignmentVersion:'1',fresh:true,scope:'available',amount:'2500.00',currency:'ETB',maskedDestination:'•••• 1234',proofRequired:false,reasons} as const;
export const withdrawalFixtures=Object.freeze({
 assigned:Object.freeze({...base,id:'assigned',reference:'WD-LOCAL-ASSIGNED',status:'AGENT_ASSIGNED'} as const),
 processing:Object.freeze({...base,id:'processing',reference:'WD-LOCAL-PROCESSING',status:'PROCESSING'} as const),
 duplicate:Object.freeze({...base,id:'duplicate',reference:'WD-LOCAL-DUPLICATE',status:'PROCESSING',problem:'EXTERNAL_REFERENCE_ALREADY_USED'} as const),
 changed:Object.freeze({...base,id:'changed',reference:'WD-LOCAL-CHANGED',status:'PROCESSING',problem:'REASON_CONFIGURATION_CHANGED'} as const),
 claimed:Object.freeze({...base,id:'claimed',reference:'WD-LOCAL-CLAIMED',status:'PAYOUT_CLAIMED'} as const),
 frozen:Object.freeze({...base,id:'frozen',reference:'WD-LOCAL-FROZEN',status:'FROZEN_FOR_REVIEW'} as const)
} satisfies Record<string,WithdrawalReviewFixture>);
