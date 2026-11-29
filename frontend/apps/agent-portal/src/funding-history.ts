import {compareUtcTimestamps,displayFundingRequest,fundingRequestExamples,sameFundingScope,tryFormatTimestamp,validFundingScope,
  type FundingRequestRow,type FundingScope} from '@lalapay/shared-utils';
import {agentFloatExamples,canReadAgentFloat,type AgentFloatView} from './agent-float';

type FundingTicket=FundingScope & Pick<AgentFloatView,'session'|'lifecycle'> & {
  realm:'agent';state:'CURRENT'|'STALE';observedAt:string;version:number;creationDisabled:boolean;
};
export interface AgentFundingRead extends FundingTicket {response:(FundingTicket & {complete:boolean;rows:FundingRequestRow[]})|null}
export type FundingExample='current'|'earlier'|'stale'|'off'|'missing';
export function exampleFundingRead(account:keyof typeof agentFloatExamples,example:FundingExample):AgentFundingRead|null {
  if (example==='missing' || !['current','stale','zero','suspended','replacement'].includes(account)) return null;
  const {tenant,agent,currency,minorUnits,session,lifecycle,account:accountId}=agentFloatExamples[account];
  const rows=account==='zero'?[]:fundingRequestExamples(example==='earlier'?'earlier':'current');
  const asOf=example==='earlier'?'2026-09-19T08:05:00Z':'2026-09-19T10:00:00Z';
  const stale=account==='stale'||example==='stale';
  const ticket:FundingTicket={realm:'agent',tenant,agent,account:accountId,currency,minorUnits,session,lifecycle,asOf,
    state:stale?'STALE':'CURRENT',observedAt:stale?'2026-09-19T10:15:00Z':asOf,version:example==='earlier'?1:2,creationDisabled:example==='off'};
  return {...ticket,response:{...ticket,complete:true,rows}};
}
export function ownFundingHistory(view:AgentFloatView|null,read:AgentFundingRead|null) {
  if (!canReadAgentFloat(view) || !read || read.realm!=='agent' || !validFundingScope(read) || !Number.isSafeInteger(read.version) || read.version<0
    || (read.state!=='CURRENT' && read.state!=='STALE') || typeof read.creationDisabled!=='boolean' || !tryFormatTimestamp(read.observedAt,'UTC')
    || compareUtcTimestamps(read.asOf,read.observedAt)>0) return null;
  const actorKeys=['tenant','agent','account','currency','minorUnits','session','lifecycle'] as const;
  const receipt=read.response;
  if (actorKeys.some(key=>view[key]!==read[key]) || !receipt || !sameFundingScope(read,receipt)
    || (['realm','session','lifecycle','state','version','observedAt','creationDisabled'] as const).some(key=>read[key]!==receipt[key])
    || receipt.complete!==true || !Array.isArray(receipt.rows)) return null;
  const references=new Set<string>(),openKinds=new Set<string>(),postings=new Set<string>();
  const rows=[];
  for (const source of receipt.rows) {
    const row=displayFundingRequest(read,source);
    if (!row || references.has(row.reference)) return null;
    references.add(row.reference);
    if (row.status==='SUBMITTED' || row.status==='UNDER_REVIEW' || row.status==='APPROVED') {
      if (openKinds.has(row.kind)) return null;
      openKinds.add(row.kind);
    }
    if (source.execution) {
      if (postings.has(source.execution.entryId)) return null;
      postings.add(source.execution.entryId);
    }
    rows.push(row);
  }
  return {rows,asOf:read.asOf,observedAt:read.observedAt,version:read.version,stale:read.state==='STALE',creationDisabled:read.creationDisabled};
}
type History=NonNullable<ReturnType<typeof ownFundingHistory>>;
export function continuesFundingHistory(previous:History,next:History):boolean {
  if (next.version<previous.version || compareUtcTimestamps(next.asOf,previous.asOf)<0 || compareUtcTimestamps(next.observedAt,previous.observedAt)<0
    || (next.version===previous.version && previous.rows.length!==next.rows.length)) return false;
  const indexed=new Map(next.rows.map(row=>[row.reference,row]));
  return previous.rows.every(prior=>{
    const row=indexed.get(prior.reference);
    return !!row && row.kind===prior.kind && row.amount===prior.amount
      && (next.version!==previous.version || row.timeline.length===prior.timeline.length)
      && prior.timeline.every((event,i)=>row.timeline[i]?.status===event.status && compareUtcTimestamps(row.timeline[i].at,event.at)===0)
      && (!prior.execution || (row.execution?.entryType===prior.execution.entryType && row.execution.amount===prior.execution.amount
        && row.execution.operationReference===prior.execution.operationReference && compareUtcTimestamps(row.execution.executedAt,prior.execution.executedAt)===0))
      && (!prior.rejection || JSON.stringify(prior.rejection)===JSON.stringify(row.rejection));
  });
}

// Retain only the verified posting bindings needed to recognize immutable execution witnesses on a later own read.
export function fundingPostingBindings(read:AgentFundingRead) {
  const result=new Map<string,string>();
  for (const row of read.response!.rows) {
    if (row.execution) {
      const entry=row.execution.postedEntry;
      result.set(row.reference,JSON.stringify([entry.id,entry.sequence,entry.balanceAfter.replace(/^0+(?=\d)/,'')]));
    }
  }
  return result;
}
