import React,{useLayoutEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Notice,ResponsiveTable} from '@lalapay/design-system';
import {createTranslator,protectedDefinition,protectedReasons,seededReasons,validReason,type ReasonRow} from '@lalapay/shared-utils';

export const protectedCopy={
  heading:'Protected reasons',intro:'Inspect platform withdrawal templates and check their presence in a sample tenant catalog.',
  example:'Operator view example',current:'Permitted sample operator',denied:'Operator access removed',scope:'Protected catalog unavailable',
  scopeHelp:'A platform operator context with access to protected reasons is required.',seedTenant:'Sample tenant projection',
  full:'Example tenant A',partial:'Example tenant B',missing:'No seed projection',list:'Protected templates',rule:'Protected template',
  action:'Locked action',category:'Default category',impact:'Default performance impact',none:'None',eligible:'Source of selection',
  agent:'Agent',system:'System only',player:'Player only',systemOrStaffExit:'System or verified staff exit',cancel:'Cancel',redirect:'Redirect',
  seed:'Tenant seeding',present:'Verified in sample',absent:'Missing from sample',conflict:'Configuration mismatch',unknown:'Unverified',
  inspect:'Inspect',inspectName:'Inspect {code}',back:'Back to protected templates',detail:'Template details',code:'Stable code',
  lock:'Platform action lock',lockHelp:'Tenants may relabel this reason. The action remains fixed and the protected reason cannot be removed or deactivated.',
  coverage:'{count} of {total} protected templates verified in this sample.',noProjection:'A complete tenant seed projection is unavailable.',
};
export interface SeedView {tenant:string;complete:boolean;rows:readonly ReasonRow[]}
export interface OperatorView {realm:'saas'|'tenant';operator:string|null;grants:readonly string[];revision:string;targets:readonly {id:string;label:string;seed:SeedView|null}[]}
const a='example-tenant-a',b='example-tenant-b';
const normal:OperatorView={realm:'saas',operator:'sample-operator',grants:['saas.protected_reasons.manage'],revision:'catalog-1',targets:[
  {id:a,label:'Example tenant A',seed:{tenant:a,complete:true,rows:seededReasons(a)}},
  {id:b,label:'Example tenant B',seed:{tenant:b,complete:true,rows:seededReasons(b).filter(r=>r.code!=='HOLD_HORIZON_SYSTEM')}},
  {id:'example-unavailable',label:'No seed projection',seed:null},
]};
export function seedStatus(target:string,seed:SeedView|null,code:string):'present'|'absent'|'conflict'|'unknown' {
  if(!protectedDefinition(code)||!seed||seed.tenant!==target||seed.complete!==true||!Array.isArray(seed.rows))return 'unknown';
  const rows=seed.rows.filter(r=>r?.tenant===target&&r.code===code);
  if(!rows.length)return 'absent';
  return rows.length===1&&validReason(rows[0])?'present':'conflict';
}
export function hasProtectedReasonAccess(current: OperatorView | null | undefined): current is OperatorView {
  return current?.realm==='saas'&& typeof current.operator==='string'&&!!current.operator.trim()&&
    typeof current.revision==='string'&&!!current.revision.trim()&&Array.isArray(current.grants)&&current.grants.includes('saas.protected_reasons.manage')&&Array.isArray(current.targets);
}
export function ProtectedReasons({view,copyPack}:{view?:OperatorView|null;copyPack?:Partial<typeof protectedCopy>}) {
  const t=createTranslator(protectedCopy,copyPack),[example,setExample]=useState('current');
  const current=view===undefined?(example==='current'?normal:null):view;
  const allowed = hasProtectedReasonAccess(current);
  return <section id="protected-reasons" aria-label={t('heading')} className="panel spaced-panel reason-catalog"><h2>{t('heading')}</h2><p>{t('intro')}</p>
    {view===undefined&&<ChoiceField label={t('example')} value={example} options={['current','denied'].map(k=>({value:k,label:t(k as 'current'|'denied')}))} onChange={setExample}/>}
    {allowed?<PlatformCatalog key={JSON.stringify([current.operator,current.revision])} view={current} t={t}/>:<Notice title={t('scope')}>{t('scopeHelp')}</Notice>}</section>;
}
function PlatformCatalog({view,t}:{view:OperatorView;t:ReturnType<typeof createTranslator<typeof protectedCopy>>}) {
  const targets=view.targets.filter(target=>target&&typeof target.id==='string'&&!!target.id.trim()&&typeof target.label==='string'&&target.label.trim()&&view.targets.filter(other=>other?.id===target.id).length===1);
  const [id,setId]=useState(()=>targets[0]?.id??''),[code,setCode]=useState('');
  const target=targets.find(item=>item.id===id),heading=useRef<HTMLHeadingElement>(null),root=useRef<HTMLDivElement>(null),source=useRef('');
  const selected=protectedReasons.find(r=>r.code===code);
  useLayoutEffect(()=>{
    if(selected){heading.current?.focus();return;}
    if(source.current){const button=[...root.current!.querySelectorAll<HTMLButtonElement>('[data-code]')].find(b=>b.dataset.code===source.current);
      (button??heading.current)?.focus();source.current='';}
  },[code]);
  const status=(key:string)=>target?seedStatus(target.id,target.seed,key):'unknown';
  const verified=protectedReasons.filter(r=>status(r.code)==='present').length;
  return <div ref={root}><ChoiceField label={t('seedTenant')} value={target?.id??''} options={[...(!target?[{value:'',label:t('missing')}]:[]),...targets.map(item=>({value:item.id,label:item.label}))]}
    onChange={value=>{source.current='';setId(value);setCode('');}}/>
    <p aria-live="polite" aria-atomic="true">{protectedReasons.every(r=>status(r.code)==='unknown')?t('noProjection'):t('coverage',{count:String(verified),total:String(protectedReasons.length)})}</p>
    {selected?<><h3 ref={heading} tabIndex={-1}>{selected.label}</h3><dl className="reason-facts">{[
      [t('code'),selected.code],[t('category'),selected.category],[t('action'),t(selected.action==='CANCEL'?'cancel':'redirect')],
      [t('impact'),t('none')],[t('eligible'),t(selected.actor)],[t('seed'),t(status(selected.code))],
    ].map(([k,v])=><div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
    <Notice title={t('lock')}>{t('lockHelp')}</Notice><Button onClick={()=>setCode('')}>{t('back')}</Button></>:<>
    <h3 ref={heading} tabIndex={-1}>{t('list')}</h3><ResponsiveTable caption={t('list')} columns={[t('rule'),t('action'),t('seed'),t('detail')]} rows={protectedReasons.map(r=>({key:r.code,cells:[
      <><strong>{r.label}</strong><div>{r.code}</div></>,t(r.action==='CANCEL'?'cancel':'redirect'),t(status(r.code)),
      <Button data-code={r.code} aria-label={t('inspectName',{code:r.code})} onClick={()=>{source.current=r.code;setCode(r.code);}}>{t('inspect')}</Button>]}))}/></>}</div>;
}
