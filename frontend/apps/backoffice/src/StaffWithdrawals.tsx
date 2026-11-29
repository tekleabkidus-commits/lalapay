import React,{useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,ResponsiveTable,StatusBadge,Timeline} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {assignmentHistory,claimRecorder,claimReference,redirectSnapshot,scoped,stamp,withdrawals,type StaffWindow,type StaffState} from './staff-withdrawal-projection';
import {staffWithdrawalWindows} from './staff-withdrawal-fixtures';

export const staffWithdrawalCopy={
  title:'Withdrawals',intro:'Review the status and assignment history of sample tenant withdrawals.',example:'Withdrawal worklist example',
  current:'Current sample',staffRecorded:'Staff-recorded payout claim',stale:'Last known sample',empty:'Empty worklist',denied:'View permission removed',unavailable:'Withdrawal worklist unavailable',
  deniedHelp:'A bound tenant staff view and withdrawal read permission are required.',list:'Tenant withdrawal worklist',filter:'Status family',
  all:'All statuses',active:'Active assignments',claims:'Payout claims',frozen:'Frozen reviews',noRows:'No withdrawals in this selection.',
  AGENT_ASSIGNED:'Agent assigned',PROCESSING:'Processing',PAYOUT_CLAIMED:'Payout claimed',FROZEN_FOR_REVIEW:'Frozen for review',
  ref:'Withdrawal',money:'Amount and method',assignee:'Assignment',stateAge:'Time in status',details:'Details',inspect:'Inspect',inspectRef:'Inspect {ref}',
  version:'Assignment version',redirects:'Redirects',minutes:'{count} min',bank:'Bank transfer',wallet:'Mobile money',amount:'Amount',method:'Method',
  agent:'Current assigned agent',destination:'Masked destination',asOf:'Observed at',back:'Back to withdrawal worklist',history:'Recorded assignment history',
  snapshot:'Recorded redirect reason',reasonVersion:'Reason version',unavailableSnapshot:'The reason snapshot is unavailable for this assignment.',previousAssignment:'Assignment {count}',impact:'Performance impact',historyMissing:'The assignment history is unavailable for this observation.',claim:'Recorded payout claim',claimMissing:'A matching claim reference is unavailable.',
  agentClaim:'The agent reported this payout.',staffClaim:'Staff recorded this payout on behalf of the agent after a verified-paid review.',unknownRecorder:'The claim recorder is unavailable.',claimHelp:'This payout claim is awaiting provider finality.',freezeHelp:'The payout outcome needs review. No payment or release outcome is established.',
  staleTitle:'Last known withdrawals',staleHelp:'These rows are retained from the displayed observation. A current scoped view is required for details.',
};
const family=(s:StaffState)=>s==='PAYOUT_CLAIMED'?'claims':s==='FROZEN_FOR_REVIEW'?'frozen':'active';
export function StaffWithdrawals({view,copyPack,listOnly=false}:{view?:StaffWindow|null;listOnly?:boolean;copyPack?:Partial<typeof staffWithdrawalCopy>}) {
  const t=createTranslator(staffWithdrawalCopy,copyPack),[key,setKey]=useState<keyof typeof staffWithdrawalWindows>('current');
  const current=view===undefined?staffWithdrawalWindows[key]:view;
  return <section id="staff-withdrawals" aria-label={t('title')} className="panel spaced-panel reason-catalog"><h2>{t('title')}</h2><p>{t('intro')}</p>
    {view===undefined&&<ChoiceField label={t('example')} value={key} options={Object.keys(staffWithdrawalWindows).map(k=>({value:k,label:t(k as keyof typeof staffWithdrawalWindows)}))} onChange={k=>setKey(Object.hasOwn(staffWithdrawalWindows,k)?k as keyof typeof staffWithdrawalWindows:'denied')}/>}
    {scoped(current)?<Worklist key={JSON.stringify([current.tenant,current.staff,current.revision])} view={current} t={t} listOnly={listOnly}/>:<Notice title={t('unavailable')}>{t('deniedHelp')}</Notice>}</section>;
}
function Worklist({view,t,listOnly}:{view:StaffWindow;listOnly:boolean;t:ReturnType<typeof createTranslator<typeof staffWithdrawalCopy>>}) {
  const [filter,setFilter]=useState('all'),[selected,setSelected]=useState<string|null>(null);
  const root=useRef<HTMLDivElement>(null),header=useRef<HTMLHeadingElement>(null),origin=useRef<string|null>(null);
  const rows=withdrawals(view).filter(({row})=>filter==='all'||filter===family(row.state));
  const subject=(r:typeof rows[number]['row'])=>JSON.stringify([r.reference,r.version,r.state,r.agent,r.agentRef]);
  const detail=!listOnly&&view.fresh&&selected?rows.find(({row})=>subject(row)===selected):undefined;
  useLayoutEffect(()=>{
    if(selected&&!detail){setSelected(null);return;}
    if(detail){header.current?.focus();return;}
    if(origin.current){const opener=[...root.current!.querySelectorAll<HTMLButtonElement>('[data-withdrawal]')].find(b=>!b.disabled&&b.dataset.withdrawal===origin.current);
      (opener??header.current)?.focus();origin.current=null;}
  },[selected,detail?.row.reference]);
  const observation=<p>{t('asOf')} <time dateTime={view.observedAt}>{stamp(view.observedAt)} UTC</time></p>;
  if(detail){
    const {row,amount,age}=detail,history=assignmentHistory(row),claim=claimReference(row),recorder=claimRecorder(row,history);
    const fields=[[t('amount'),amount],[t('method'),t(row.method)],[t('destination'),row.maskedDestination],[t('agent'),row.agentRef],
      [t('version'),String(row.version)],[t('redirects'),String(row.redirects)],[t('stateAge'),t('minutes',{count:String(age)})]];
    return <div><h3 ref={header} tabIndex={-1}>{row.reference}</h3><StatusBadge label={t(row.state)}/>{observation}
      <dl className="reason-facts">{fields.map(([label,value])=><div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}</dl>
      <h4>{t('history')}</h4>{history?<Timeline label={t('history')} entries={history.map(e=>({label:t(e.state),detail:stamp(e.at)+' UTC · '+e.agentRef+' · '+t('version')+' '+e.version}))}/>:<p>{t('historyMissing')}</p>}
      {history?.map((prior,i)=>{
        if(history[i+1]?.version!==prior.version+1)return null;
        const snap=redirectSnapshot(row,prior);
        return <div key={prior.version}><h4>{t('snapshot')} · {t('previousAssignment',{count:String(prior.version)})}</h4>
          {snap?<p>{snap.label} · {snap.code}<br/>{t('reasonVersion')} {snap.reasonVersion} · {snap.category} · {snap.action} · {t('impact')} {snap.impact}</p>:<p>{t('unavailableSnapshot')}</p>}</div>;
      })}
      {row.state==='PAYOUT_CLAIMED'&&<Notice title={t('claim')}>{claim??t('claimMissing')}<br/>{t(recorder==='staff'?'staffClaim':recorder==='agent'?'agentClaim':'unknownRecorder')}<br/>{t('claimHelp')}</Notice>}
      {row.state==='FROZEN_FOR_REVIEW'&&<Notice title={t('frozen')}>{t('freezeHelp')}</Notice>}
      <Button onClick={()=>setSelected(null)}>{t('back')}</Button></div>;
  }
  return <div ref={root}><h3 ref={header} tabIndex={-1}>{t('list')}</h3>{observation}
    <ChoiceField label={t('filter')} value={filter} onChange={setFilter} options={(['all','active','claims','frozen'] as const).map(k=>({value:k,label:t(k)}))}/>
    {!view.fresh&&<Notice title={t('staleTitle')}>{t('staleHelp')}</Notice>}
    {rows.length?<ResponsiveTable caption={t('list')} columns={[t('ref'),t('money'),t('assignee'),...(listOnly?[]:[t('details')])]} rows={rows.map(({row,amount,age})=>({
      key:row.reference,cells:[<><strong>{row.reference}</strong><div><StatusBadge label={t(row.state)}/></div></>,
        <><strong>{amount}</strong><div>{t(row.method)}</div></>,<>{row.agentRef}<div>{t('version')} {row.version} · {t('redirects')} {row.redirects}</div><div>{t('stateAge')} · {t('minutes',{count:String(age)})}</div></>,
        ...(listOnly?[]:[<Button data-withdrawal={row.reference} disabled={!view.fresh} aria-label={t('inspectRef',{ref:row.reference})} onClick={()=>{origin.current=row.reference;setSelected(subject(row));}}>{t('inspect')}</Button>])]}))}/>:<p>{t('noRows')}</p>}</div>;
}
