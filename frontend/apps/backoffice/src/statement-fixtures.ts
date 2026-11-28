import {immutableCopy,type AuthorityIdentity} from '@lalapay/api-client';
/** Supplied display models, not wire DTOs, authenticated report data or digest verification. */
// Null hides the confirmation-finality column for a cancelled row; it is not a wire enum.
export type StatementRow=Readonly<{reference:string;requested:string;confirmed:string;outcome:'CONFIRMED'|'CANCELLED';providerFinality:'FINALIZED'|'NONE'|null}>;
export type StatementTotals=Readonly<{rowCount:number;requested:string;confirmed:string;cancelled:string;providerFinalized:string;providerUnfinalized:string}>;
export type StatementPage=Readonly<{revision:number;publishedAt:string;supersedes:number|null;ordinal:number;pageCount:number;cursor:string|null;previous:string|null;next:string|null;totals:StatementTotals;rows:readonly StatementRow[]}>;
export type StatementDisplayFixture=Readonly<{
 identity:AuthorityIdentity;lineage:string;day:string;reportKind:string;currency:string;timeZone:string;windowFrom:string;windowTo:string;
 scope:'available'|'removed';fresh:boolean;reachable:boolean;publication:'OPEN'|'CLOSING'|'FINAL'|'UNAVAILABLE';initialRevision:number|null;
 pages:readonly StatementPage[];notice:Readonly<{reference:string;revision:number;supersedes:number;reasonKey:'correctionReason'}>|null;correctionPending:boolean;
 preview:Readonly<{totals:StatementTotals;rows:readonly StatementRow[];ordinal:number;pageCount:number}>|null;
}>;
const totals=immutableCopy({rowCount:5,requested:'10000.00',confirmed:'8000.00',cancelled:'2000.00',providerFinalized:'6000.00',providerUnfinalized:'2000.00'});
const correctedTotals=immutableCopy({...totals,providerFinalized:'8000.00',providerUnfinalized:'0.00'});
const rows:readonly StatementRow[]=immutableCopy([
 {reference:'WD-LOCAL-01',requested:'2000.00',confirmed:'2000.00',outcome:'CONFIRMED',providerFinality:'FINALIZED'},
 {reference:'WD-LOCAL-02',requested:'2000.00',confirmed:'2000.00',outcome:'CONFIRMED',providerFinality:'FINALIZED'},
 {reference:'WD-LOCAL-03',requested:'2000.00',confirmed:'2000.00',outcome:'CONFIRMED',providerFinality:'FINALIZED'},
 {reference:'WD-LOCAL-04',requested:'2000.00',confirmed:'2000.00',outcome:'CONFIRMED',providerFinality:'NONE'},
 {reference:'WD-LOCAL-05',requested:'2000.00',confirmed:'0.00',outcome:'CANCELLED',providerFinality:null}
]);
// All monetary values are supplied constants. No totals or deltas are computed here.
const firstPages:readonly StatementPage[]=immutableCopy([
 {revision:1,publishedAt:'2026-09-09T00:15:00Z',supersedes:null,ordinal:1,pageCount:2,cursor:null,previous:null,next:'local-page-two',totals,rows:rows.slice(0,3)},
 {revision:1,publishedAt:'2026-09-09T00:15:00Z',supersedes:null,ordinal:2,pageCount:2,cursor:'local-page-two',previous:null,next:null,totals,rows:rows.slice(3)}
]);
const secondPages:readonly StatementPage[]=immutableCopy([
 {revision:2,publishedAt:'2026-09-09T01:15:00Z',supersedes:1,ordinal:1,pageCount:2,cursor:null,previous:null,next:'local-page-two',totals:correctedTotals,rows:rows.slice(0,3)},
 {revision:2,publishedAt:'2026-09-09T01:15:00Z',supersedes:1,ordinal:2,pageCount:2,cursor:'local-page-two',previous:null,next:null,totals:correctedTotals,rows:[{...rows[3],providerFinality:'FINALIZED'},rows[4]]}
]);
const base:StatementDisplayFixture=immutableCopy({identity:{tenant:'tenant-local',subject:'staff-local',sessionInstance:'session-local'},lineage:'lineage-local',day:'2026-09-08',reportKind:'local-finality-display',currency:'ETB',timeZone:'Africa/Addis_Ababa',windowFrom:'2026-09-07T21:00:00Z',windowTo:'2026-09-08T21:00:00Z',scope:'available',fresh:true,reachable:true,publication:'FINAL',initialRevision:1,pages:firstPages,notice:null,correctionPending:false,preview:null});
const emptyTotals=immutableCopy({rowCount:0,requested:'0.00',confirmed:'0.00',cancelled:'0.00',providerFinalized:'0.00',providerUnfinalized:'0.00'});
export const statementFixtures=immutableCopy({
 final:base,
 open:{...base,publication:'OPEN',initialRevision:null,pages:[],preview:{totals,rows,ordinal:1,pageCount:1}},
 closing:{...base,publication:'CLOSING',initialRevision:null,pages:[],preview:null},
 unavailable:{...base,publication:'UNAVAILABLE',initialRevision:null,pages:[],preview:null},
 corrected:{...base,pages:[...firstPages,...secondPages],notice:{reference:'notice-local-2',revision:2,supersedes:1,reasonKey:'correctionReason'}},
 zero:{...base,pages:[{revision:1,publishedAt:'2026-09-09T00:15:00Z',supersedes:null,ordinal:1,pageCount:1,cursor:null,previous:null,next:null,totals:emptyTotals,rows:[]}]},
 missingPage:{...base,pages:[firstPages[0]]}
} satisfies Record<string,StatementDisplayFixture>);
