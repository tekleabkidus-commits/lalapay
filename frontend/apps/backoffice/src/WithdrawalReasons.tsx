import React,{useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,ResponsiveTable,StatusBadge} from '@lalapay/design-system';
import {createTranslator,seededReasons,validReason,type ReasonRow} from '@lalapay/shared-utils';

export const reasonCopy={
  heading:'Withdrawal reasons',intro:'Inspect the withdrawal rules configured for this sample tenant.',
  example:'Tenant view example',current:'Example tenant A',empty:'Empty catalog',denied:'View permission removed',
  unavailable:'Catalog unavailable',scopeHelp:'A current tenant and permission to view its withdrawal reasons are required.',
  filter:'Reason ownership',all:'All reasons',platform:'Platform protected',tenant:'Tenant configured',noRows:'No reasons match this view.',
  list:'Tenant reason catalog',code:'Reason code',label:'Display label',category:'Category',action:'Action',impact:'Performance impact',
  active:'Active',inactive:'Inactive',version:'Version',governance:'Ownership',details:'Details',open:'Inspect',openName:'Inspect {code}',
  back:'Back to reason catalog',locked:'Action locked',custom:'Tenant configured',protectedRule:'Tenant staff can customize the display text. The action is platform-locked and this reason cannot be deactivated.',
  customRule:'This sample shows the tenant configuration at the displayed version.',status:'Status',cancel:'Cancel',redirect:'Redirect',none:'None',negative:'Negative',
};
export interface ReasonView {tenant:string|null; realm:'tenant'|'saas'; grants:readonly string[]; revision:string; rows:readonly ReasonRow[]}
const sampleTenant='sample-tenant-a';
const normal:ReasonView={tenant:sampleTenant,realm:'tenant',grants:['withdrawal_reasons.view'],revision:'catalog-1',rows:[
  {tenant:sampleTenant,code:'AGENT_UNABLE_TO_PROCESS',label:'Agent unable to process',category:'AGENT',action:'REDIRECT',impact:'NEGATIVE',protected:false,active:true,version:3},
  ...seededReasons(sampleTenant),
]};
const scenarios={current:normal,empty:{...normal,rows:[]},denied:{...normal,grants:[]}};
export function WithdrawalReasons({view,copyPack}:{view?:ReasonView|null;copyPack?:Partial<typeof reasonCopy>}) {
  const t=createTranslator(reasonCopy,copyPack);
  const [example,setExample]=useState<keyof typeof scenarios>('current');
  const current=view===undefined?scenarios[example]:view;
  const usable=current?.realm==='tenant' && typeof current.tenant==='string' && !!current.tenant.trim() &&
    typeof current.revision==='string' && !!current.revision.trim() && Array.isArray(current.grants) &&
    current.grants.includes('withdrawal_reasons.view') && Array.isArray(current.rows);
  return <section id="withdrawal-reasons" aria-label={t('heading')} className="panel spaced-panel reason-catalog">
    <h2>{t('heading')}</h2><p>{t('intro')}</p>
    {view===undefined&&<ChoiceField label={t('example')} value={example} options={Object.keys(scenarios).map(k=>({value:k,label:t(k as keyof typeof scenarios)}))}
      onChange={v=>setExample(Object.hasOwn(scenarios,v)?v as keyof typeof scenarios:'denied')}/>}
    {usable ? <TenantCatalog key={JSON.stringify([current.tenant,current.revision])} view={current} t={t}/> : <Notice title={t('unavailable')}>{t('scopeHelp')}</Notice>}
  </section>;
}
function TenantCatalog({view,t}:{view:ReasonView;t:ReturnType<typeof createTranslator<typeof reasonCopy>>}) {
  const [ownership,setOwnership]=useState('all'),[selected,setSelected]=useState<string|null>(null);
  const heading=useRef<HTMLHeadingElement>(null),list=useRef<HTMLDivElement>(null),source=useRef<string|null>(null);
  const owned=view.rows.filter(row=>row?.tenant===view.tenant);
  const seen=new Set<string>(),ambiguous=new Set<string>();
  for(const row of owned){if(seen.has(row.code))ambiguous.add(row.code);seen.add(row.code);}
  const rows=owned.filter(row=>!ambiguous.has(row.code)&&validReason(row)&&(ownership==='all'||row.protected===(ownership==='platform')));
  const detail=rows.find(row=>row.code===selected);
  useLayoutEffect(()=>{
    if(selected&&!detail){setSelected(null);return;}
    if(detail){heading.current?.focus();return;}
    if(source.current){
      const button=[...list.current!.querySelectorAll<HTMLButtonElement>('[data-reason]')].find(b=>b.dataset.reason===source.current);
      (button??heading.current)?.focus();source.current=null;
    }
  },[selected,detail?.code]);
  const values=(r:ReasonRow)=>[r.code,r.label,r.category,t(r.action==='CANCEL'?'cancel':'redirect'),t(r.impact==='NONE'?'none':'negative'),t(r.active?'active':'inactive'),String(r.version),t(r.protected?'locked':'custom')];
  const labels=[t('code'),t('label'),t('category'),t('action'),t('impact'),t('status'),t('version'),t('governance')];
  if(detail) return <div><h3 ref={heading} tabIndex={-1}>{detail.label}</h3>
    <dl className="reason-facts">{values(detail).map((value,i)=><div key={labels[i]}><dt>{labels[i]}</dt><dd>{value}</dd></div>)}</dl>
    <Notice title={t(detail.protected?'locked':'custom')}>{t(detail.protected?'protectedRule':'customRule')}</Notice><Button onClick={()=>setSelected(null)}>{t('back')}</Button></div>;
  return <div ref={list}><h3 ref={heading} tabIndex={-1}>{t('list')}</h3>
    <ChoiceField label={t('filter')} value={ownership} options={['all','platform','tenant'].map(k=>({value:k,label:t(k as 'all'|'platform'|'tenant')}))} onChange={setOwnership}/>
    {rows.length?<ResponsiveTable caption={t('list')} columns={[t('label'),t('action'),t('impact'),t('governance'),t('details')]} rows={rows.map(r=>({key:r.code,cells:[
      <><strong>{r.label}</strong><div>{r.code}</div><div>{r.category} · {t('version')} {r.version} · {t(r.active?'active':'inactive')}</div></>,
      t(r.action==='CANCEL'?'cancel':'redirect'),t(r.impact==='NONE'?'none':'negative'),<StatusBadge label={t(r.protected?'locked':'custom')}/>,
      <Button data-reason={r.code} aria-label={t('openName',{code:r.code})} onClick={()=>{source.current=r.code;setSelected(r.code);}}>{t('open')}</Button>]}))}/>:<p role="status">{t('noRows')}</p>}
  </div>;
}
