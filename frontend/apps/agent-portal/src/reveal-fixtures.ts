import {immutableCopy,type AuthorityIdentity} from '@lalapay/api-client';
/** Local display/request models only, not a generated reveal endpoint, DTO or audit proof. */
export type RevealFixture=Readonly<{identity:AuthorityIdentity;reference:string;assignmentVersion:string;masked:string;scope:'available'|'removed';currentAssignee:boolean;fresh:boolean;reachable:boolean;readCondition:'available'|'unavailable'|'audit-not-ready'}>;
export type RevealRequest=Readonly<Pick<RevealFixture,'identity'|'reference'|'assignmentVersion'>>;
export type RevealProjection=Readonly<RevealRequest&{value:string|null;available:boolean;localAuditCondition:boolean}>;
export type RequestLocalReveal=(request:RevealRequest)=>Promise<RevealProjection>;
const ready:RevealFixture=immutableCopy({identity:{tenant:'tenant-reveal-local',subject:'agent-reveal-local',sessionInstance:'session-reveal-local'},reference:'WD-LOCAL-REVEAL-32',assignmentVersion:'assignment-local-1',masked:'Sample recipient · •••• 0042',scope:'available',currentAssignee:true,fresh:true,reachable:true,readCondition:'available'});
export const revealFixtures=immutableCopy({ready,notAssigned:{...ready,currentAssignee:false},auditUnavailable:{...ready,readCondition:'audit-not-ready'},missing:{...ready,readCondition:'unavailable'},removed:{...ready,scope:'removed'},stale:{...ready,fresh:false},offline:{...ready,reachable:false}} satisfies Record<string,RevealFixture>);
export function suppliedReveal(request:RevealRequest,condition:RevealFixture['readCondition']):Promise<RevealProjection>{return Promise.resolve(immutableCopy({...request,value:condition==='available'?'Sample recipient · SAMPLE-DESTINATION-0042':null,available:condition!=='unavailable',localAuditCondition:condition==='available'}));}
