/** Synthetic presentation models only; none are generated wire DTOs or authorization evidence. */
export type ProofIdentity=Readonly<{tenant:string;subject:string;sessionInstance:string}>;
export type ProofFile=Readonly<{identity:ProofIdentity;draftId:string;filename:string;upload:'uploading'|'complete';persistedDigestReady:boolean;scan:'pending'|'available'|'quarantined';reuse:'not-reported'|'allowed'|'used'|'blocked'}>;
export type ProofFixture=Readonly<{identity:ProofIdentity;draftId:string;scope:'available'|'removed';fresh:boolean;reachable:boolean;entryAvailable:boolean;policy:'required'|'optional'|'unknown';file:ProofFile|null}>;
const identity=Object.freeze({tenant:'proof-local-tenant',subject:'proof-local-agent',sessionInstance:'proof-local-session'}),draftId='proof-local-draft-35';
const file=Object.freeze({identity,draftId,filename:'SAMPLE-FUNDING-PROOF-0035.pdf',upload:'complete' as const,persistedDigestReady:true,scan:'pending' as const,reuse:'not-reported' as const});
const base:ProofFixture=Object.freeze({identity,draftId,scope:'available',fresh:true,reachable:true,entryAvailable:true,policy:'required',file});
export const proofFixtures={
 requiredMissing:Object.freeze({...base,file:null}),optionalNone:Object.freeze({...base,policy:'optional' as const,file:null}),
 uploading:Object.freeze({...base,file:Object.freeze({...file,upload:'uploading' as const,persistedDigestReady:false})}),scanPending:base,
 clean:Object.freeze({...base,file:Object.freeze({...file,scan:'available' as const})}),quarantined:Object.freeze({...base,file:Object.freeze({...file,scan:'quarantined' as const})}),
 missingDigest:Object.freeze({...base,file:Object.freeze({...file,persistedDigestReady:false})}),used:Object.freeze({...base,file:Object.freeze({...file,scan:'available' as const,reuse:'used' as const})}),blocked:Object.freeze({...base,file:Object.freeze({...file,scan:'available' as const,reuse:'blocked' as const})}),
 reuseAllowed:Object.freeze({...base,file:Object.freeze({...file,scan:'available' as const,reuse:'allowed' as const})}),unknownPolicy:Object.freeze({...base,policy:'unknown' as const}),
 stale:Object.freeze({...base,fresh:false}),offline:Object.freeze({...base,reachable:false}),removed:Object.freeze({...base,scope:'removed' as const})
} satisfies Record<string,ProofFixture>;
