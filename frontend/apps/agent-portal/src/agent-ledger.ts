import {compareUtcTimestamps, displayPostedLedgerRow, isCalendarDate, postedLedgerExamples, sameLedgerAccount,
  tryFormatTimestamp, validLedgerAccount, type FloatAccountScope, type PostedLedgerRow} from '@lalapay/shared-utils';
import {agentFloatExamples, agentFloatSnapshot, canReadAgentFloat, type AgentFloatView} from './agent-float';

type LedgerTicket=FloatAccountScope & {lastSequence:string} & Pick<AgentFloatView,'session'|'lifecycle'|'state'|'observedAt'>;
export interface AgentLedgerPage extends LedgerTicket {
  date:string|null; cursor:string|null; nextCursor:string|null; hasMore:boolean; complete:boolean; rows:PostedLedgerRow[];
}
export interface AgentLedgerRead extends LedgerTicket {pages:AgentLedgerPage[]}
function capture(view:AgentFloatView,empty=false):AgentLedgerRead {
  const {tenant,agent,account,currency,minorUnits,revision,asOf,session,lifecycle,state,observedAt}=view;
  const ticket={lastSequence:empty?'0':'7',tenant,agent,account,currency,minorUnits,revision,asOf,session,lifecycle,state,observedAt};
  const [reversal,adjustment,transfer,manual,deposit,withdrawal,topup]=postedLedgerExamples();
  const page=(date:string|null,cursor:string|null,nextCursor:string|null,rows:PostedLedgerRow[]):AgentLedgerPage=>
    ({...ticket,date,cursor,nextCursor,hasMore:nextCursor!==null,complete:true,rows});
  const first=[reversal,adjustment,transfer],second=[manual,deposit,withdrawal];
  return {...ticket,pages:empty?[page(null,null,null,[])]:[
    page(null,null,'saved-all-b',first),page(null,'saved-all-b','saved-all-c',second),page(null,'saved-all-c',null,[topup]),
    page('2026-09-18',null,'saved-day-b',first),page('2026-09-18','saved-day-b',null,second),
    page('2026-09-17',null,null,[topup]),page('2026-09-16',null,null,[]),
  ]};
}
export const agentLedgerExamples:Partial<Record<keyof typeof agentFloatExamples,AgentLedgerRead>>={
  current:capture(agentFloatExamples.current),stale:capture(agentFloatExamples.stale),suspended:capture(agentFloatExamples.suspended),
  zero:capture(agentFloatExamples.zero,true),
};
function sameTicket(expected:Omit<LedgerTicket,'lastSequence'>,actual:LedgerTicket) {
  return sameLedgerAccount(expected,actual) && actual.session===expected.session && actual.lifecycle===expected.lifecycle
    && actual.state===expected.state && actual.observedAt===expected.observedAt;
}
export function admittedLedger(view:AgentFloatView|null,read:AgentLedgerRead|null):read is AgentLedgerRead {
  return canReadAgentFloat(view) && !!read && validLedgerAccount(read) && sameTicket(view,read)
    && (read.state==='CURRENT' || read.state==='STALE') && !!tryFormatTimestamp(read.observedAt,'UTC')
    && typeof read.lastSequence==='string' && /^(?:0|[1-9]\d{0,18})$/.test(read.lastSequence) && BigInt(read.lastSequence)<=9223372036854775807n
    && compareUtcTimestamps(read.asOf,read.observedAt)<=0 && Array.isArray(read.pages);
}
function opaqueCursor(value:unknown):value is string {return typeof value==='string' && !!value.trim();}

// Validate the visited cursor chain only. Older pages can independently be absent.
export function ownLedgerPage(view:AgentFloatView|null,read:AgentLedgerRead|null,date:string|null,path:(string|null)[]) {
  if (!admittedLedger(view,read) || (date!==null && (!isCalendarDate(date) || compareUtcTimestamps(date+'T00:00:00Z',read.asOf)>0)) || !Array.isArray(path) || path[0]!==null) return null;
  const account=agentFloatSnapshot(view);
  const suppliedBook=view?.response?.snapshot?.ledger_balance;
  if (account && suppliedBook && read.lastSequence==='0' && /[1-9]/.test(suppliedBook)) return null;
  const seen=new Set<string>(),cursors=new Set<string|null>();
  let previousSequence:bigint|null=null,expectedCursor:string|null=null;
  let newer:PostedLedgerRow|null=null;
  const trail:{cursor:string|null;nextCursor:string|null;rows:NonNullable<ReturnType<typeof displayPostedLedgerRow>>[]}[]=[];
  for(const cursor of path) {
    if (cursor!==expectedCursor || cursors.has(cursor)) return null;
    cursors.add(cursor);
    const matches:AgentLedgerPage[]=read.pages.filter(page=>page && page.cursor===cursor && page.date===date);
    if (matches.length!==1) return null;
    const page=matches[0];
    if (!sameTicket(read,page) || read.lastSequence!==page.lastSequence || page.complete!==true || !Array.isArray(page.rows)
      || (page.nextCursor!==null && (!opaqueCursor(page.nextCursor) || cursors.has(page.nextCursor)))
      || page.hasMore!==(page.nextCursor!==null) || (!page.rows.length && (page.hasMore || cursor!==null))) return null;
    if (date===null && cursor===null && (page.rows[0]?.sequence ?? '0')!==read.lastSequence) return null;
    const rows=[];
    for(const source of page.rows) {
      const row=displayPostedLedgerRow(read,source);
      if (!row || seen.has(row.id) || (date!==null && (compareUtcTimestamps(row.postedAt,date+'T00:00:00Z')<0
        || compareUtcTimestamps(row.postedAt,date+'T24:00:00Z')>=0))) return null;
      if (account && row.sequence===read.lastSequence && row.balanceAfter!==account.amounts.ledger_balance) return null;
      const sequence=BigInt(row.sequence);
      if (sequence>BigInt(read.lastSequence) || (previousSequence!==null && previousSequence<=sequence)) return null;
      if (previousSequence!==null && newer) {
        const adjacent=previousSequence===sequence+1n;
        if (!adjacent && date===null) return null;
        if (adjacent) {
          const newerBalance=BigInt(newer.balanceAfter.replace('.','')),olderBalance=BigInt(source.balanceAfter.replace('.',''));
          const debit=newer.amount.startsWith('-');
          const larger=debit?olderBalance:newerBalance,smaller=debit?newerBalance:olderBalance;
          const magnitude=BigInt(newer.amount.replace(/^-/,'').replace('.',''));
          if (larger<=smaller || magnitude>larger || (magnitude===larger)!==(smaller===0n)) return null;
        }
      }
      previousSequence=sequence; newer=source; seen.add(row.id); rows.push(row);
    }
    if (date===null && page.rows.length && !page.hasMore && previousSequence!==1n) return null;
    expectedCursor=page.nextCursor;
    trail.push({cursor,rows,nextCursor:page.nextCursor});
  }
  const last=trail.at(-1);
  return last?{...last,trail}:null;
}
