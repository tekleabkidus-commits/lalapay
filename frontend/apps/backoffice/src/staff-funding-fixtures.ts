import {fundingRequestExamples,type FundingRequestRow} from '@lalapay/shared-utils';
import {staffLedgerExamples} from './staff-ledger-fixtures';
import type {FinanceScope,FundingReview,ProofState,StaffFundingView} from './staff-funding';

const main={agent:'agent-demo',account:'account-float-demo',alias:'AG-LOCAL-FLOAT'};
const second={agent:'agent-funding-two',account:'account-funding-two',alias:'AG-LOCAL-FUNDING-02'};
const submitted='FR-01M2W54PM00000000000000008',quarantined='FR-01M2TTSQ800000000000000009';
type Reviewed=[sla:string,proof:ProofState,reviewer:string|null,first:string|null,executor:string|null];
const reviewer='STAFF-LOCAL-QUEUE-01',first='STAFF-LOCAL-FINANCE-05',checker='STAFF-LOCAL-FINANCE-07';
function worklist(early:boolean):StaffFundingView{
 const source=fundingRequestExamples(early?'earlier':'current'),book=staffLedgerExamples.current;
 const scope:FinanceScope={tenant:'tenant-demo',staff:book.selected.staff,session:book.selected.session,asOf:source[0].asOf,revision:early?1:2};
 const peer={tenant:scope.tenant,agent:second.agent,account:second.account,currency:'ETB',minorUnits:2,asOf:scope.asOf};
 const requests:FundingRequestRow[]=[...source,
  {...peer,reference:submitted,kind:'TOPUP',amount:'225.00',status:'SUBMITTED',timeline:[{status:'SUBMITTED',at:'2026-09-19T06:20:00Z'}],execution:null,rejection:null},
  {...peer,reference:quarantined,kind:'CASHOUT',amount:'175.00',status:'REJECTED',timeline:[{status:'SUBMITTED',at:'2026-09-18T18:00:00Z'},
   {status:'REJECTED',at:'2026-09-18T18:03:00Z'}],execution:null,rejection:{reason:'The attached proof was quarantined.',resubmittable:false}}
 ];
 // Separate staff observations. The SLA is the stored deadline from submission, including after review.
 const observed:Record<string,Reviewed>={
  'FR-01M2QJ2WP00000000000000001':['2026-09-17T15:30:00Z','AVAILABLE',reviewer,null,'STAFF-LOCAL-FINANCE-02'],
  'FR-01M2T66HG00000000000000002':['2026-09-18T16:00:00Z','PERMITTED_WITHOUT_PROOF',reviewer,first,checker],
  'FR-01M2TD28R00000000000000003':['2026-09-18T18:00:00Z','AVAILABLE',reviewer,null,null],
  'FR-01M2TGG4C00000000000000004':['2026-09-18T19:00:00Z','PERMITTED_WITHOUT_PROOF',null,null,null],
  'FR-01M2TKY0000000000000000007':['2026-09-18T20:00:00Z','AVAILABLE',reviewer,null,null],
  'FR-01M2W7DYC00000000000000005':['2026-09-19T11:00:00Z','AVAILABLE',reviewer,first,null],
  'FR-01M2WAVT000000000000000006':['2026-09-19T12:00:00Z',early?'SCAN_PENDING':'AVAILABLE',early?null:reviewer,null,null],
  [submitted]:['2026-09-19T10:20:00Z','PERMITTED_WITHOUT_PROOF',null,null,null],
  [quarantined]:['2026-09-18T22:00:00Z','QUARANTINED',null,null,null]
 };
 const rows=requests.map(request=>{
  const [reviewSlaAt,proof,claimant,firstApprover,executingApprover]=observed[request.reference];
  const review:FundingReview={scope,reference:request.reference,agent:request.agent,account:request.account,status:request.status,
   at:request.timeline.at(-1)!.at,proof,reviewer:claimant,firstApprover,executingApprover};
  return {scope,reviewSlaAt,request,review};
 });
 return {realm:'tenant',current:true,scope,grants:['funding_requests.view'],agents:[main,second],entryFeatures:'on',response:{scope,complete:true,rows},ledger:null};
}
const current=worklist(false),response=current.response!;
export const staffFundingExamples={
 current,withLedger:{...current,grants:['funding_requests.view','agents.view_ledger'],ledger:staffLedgerExamples.current},
 earlier:worklist(true),featuresOff:{...current,entryFeatures:'off'},missingDetail:{...current,response:{...response,rows:response.rows.map(row=>({...row,review:null}))}},
 empty:{...current,response:{...response,rows:[]}},denied:{...current,grants:['funding_requests.review','funding_requests.approve','agents.view_ledger']}
} satisfies Record<string,StaffFundingView>;
