import {staffTransferExamples} from './staff-transfer-fixtures';
import {sameTransferScope, transferAccess, type StaffTransfer, type StaffTransferView} from './staff-transfers';
import type {CaseEvent,CaseStatus,Intent,StaffUnpostedRead,UnpostedCase} from './staff-unposted-transfer-projection';

const maker='STAFF-LOCAL-FINANCE-12',checker='STAFF-LOCAL-FINANCE-14';
const ft=(suffix:string)=>'FT-01K5J6PE000000000000000'+suffix;
const emptyPosting={outEntry:null,inEntry:null,completedAt:null,confirmedAt:null,capDay:null,capSettingsHistory:null,capWindowFrom:null,capWindowTo:null};

function capture(view:StaffTransferView,earlier:boolean):UnpostedCase[] {
  const scope=view.scope;
  const originals=view.response!.rows.filter(row=>row.kind==='PARENT_TO_CHILD');
  const incoming=originals.find(row=>row.reference===ft('001'))!,outgoing=originals.find(row=>row.reference===ft('002'))!;
  function caseRow(reference:string,base:StaffTransfer,correction:boolean,states:CaseStatus[],start:string,reason:string|null=null):UnpostedCase {
    const {parent,child,hierarchyVersion}=base.facts;
    const policyVersion=reference===ft('003')?5:base.facts.policyVersion;
    const witness={reference,scope},suffix=reference.slice(-3);
    const intent:Intent={kind:correction?'CORRECTION':'PARENT_TO_CHILD',source:correction?child:parent,destination:correction?parent:child,
      currency:scope.currency,gross:correction?base.gross:'80.00',original:correction?base.reference:null,maker:correction?maker:parent.agent,
      reason:correction?'Full return requested after transfer review':null,
      evidenceReference:correction?'a8bd8591-c5b7-4857-b91c-000000000'+suffix:null};
    const history:CaseEvent[]=states.map((status,index)=>({...witness,status,at:start+String(index).padStart(2,'0')+'Z',
      actor:status==='APPROVED'||status==='REJECTED'||status==='SUPERSEDED'?checker:intent.maker,
      reason:index===states.length-1?reason:null}));
    const status=states.at(-1)!;
    const approval:UnpostedCase['approval']=states.includes('APPROVAL_PENDING')?
      {...witness,action:'TRANSFER_CORRECTION',id:'b93320db-94e0-47bd-8a24-000000000'+suffix,
        intent:structuredClone(intent),hierarchyVersion,policyVersion,checker:states.includes('APPROVED')?checker:null,
        state:status==='APPROVED'?'APPROVED':status==='APPROVAL_PENDING'?'PENDING':'REJECTED'}:null;
    return {...witness,...emptyPosting,intent,status,history,approval,
      snapshot:{...witness,hierarchyVersion,policyVersion},
      refusal:status==='APPROVED'?{...witness,status:'APPROVED',at:'2026-09-20T08:42:00Z',code:'INSUFFICIENT_AVAILABLE'}:null};
  }
  const draft=caseRow(ft('010'),incoming,false,['DRAFT'],'2026-09-19T09:58:');
  draft.refusal={scope,reference:draft.reference,status:'DRAFT',at:'2026-09-19T09:59:00Z',code:'DRAFT_AVAILABLE'};
  if (earlier) return [draft,caseRow(ft('003'),outgoing,true,['DRAFT','APPROVAL_PENDING'],'2026-09-19T10:02:')];
  return [draft,
    caseRow(ft('011'),incoming,true,['DRAFT','APPROVAL_PENDING','APPROVED'],'2026-09-20T08:40:'),
    caseRow(ft('012'),incoming,true,['DRAFT','APPROVAL_PENDING','APPROVED','REJECTED'],'2026-09-20T08:10:','Correction rejected after staff review'),
    caseRow(ft('013'),outgoing,false,['DRAFT','WITHDRAWN'],'2026-09-20T08:15:','Parent withdrew the draft'),
    caseRow(ft('014'),incoming,true,['DRAFT','APPROVAL_PENDING','SUPERSEDED'],'2026-09-20T08:22:','A changed preview required a new correction intent')];
}

export function staffUnpostedExample(view:StaffTransferView|null|undefined,state:'CURRENT'|'STALE'='CURRENT'):StaffUnpostedRead|null {
  if (!transferAccess(view) || !view.response?.complete) return null;
  const known=[staffTransferExamples.current,staffTransferExamples.earlier,staffTransferExamples.empty].find(v=>sameTransferScope(view.scope,v.scope));
  if (!known) return null;
  const scope=known.scope;
  const observedAt=state==='CURRENT'?scope.asOf:new Date(Date.parse(scope.asOf)+600_000).toISOString();
  const rows=known===staffTransferExamples.empty?[]:capture(known,known===staffTransferExamples.earlier);
  return structuredClone({scope,state,observedAt,complete:true,rows});
}
