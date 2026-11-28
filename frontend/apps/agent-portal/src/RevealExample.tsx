import {useEffect,useRef,useState} from 'react';
import {immutableCopy} from '@lalapay/api-client';
import {Button,ChoiceField,MaskedValue,Notice,Skeleton} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {revealCopy} from './reveal-copy';
import {revealFixtures,suppliedReveal,type RevealFixture,type RevealRequest,type RequestLocalReveal} from './reveal-fixtures';
type CopyPack=Partial<Record<keyof typeof revealCopy,string>>;
function binding(request:RevealRequest):string{return JSON.stringify([request.identity.tenant,request.identity.subject,request.identity.sessionInstance,request.reference,request.assignmentVersion]);}
export function RevealExample({fixture,copyPack,requestLocalReveal}:{fixture?:RevealFixture;copyPack?:CopyPack;requestLocalReveal?:RequestLocalReveal}){
 const t=createTranslator(revealCopy,copyPack),[choice,setChoice]=useState<keyof typeof revealFixtures>('ready'),record=fixture??revealFixtures[choice];
 const ownerKey=JSON.stringify([binding(record),record.scope,record.currentAssignee,record.fresh,record.reachable,record.readCondition,record.masked,fixture?null:choice]),heading=useRef<HTMLHeadingElement>(null),previous=useRef(ownerKey);
 useEffect(()=>{if(previous.current!==ownerKey){previous.current=ownerKey;heading.current?.focus();}},[ownerKey]);
 return <section id="reveal-examples" className="panel spaced-panel"><h2 tabIndex={-1} ref={heading}>{t('heading')}</h2><p>{t('intro')}</p>{!fixture&&<ChoiceField label={t('scenario')} value={choice} onChange={value=>setChoice(value as keyof typeof revealFixtures)} options={(Object.keys(revealFixtures) as (keyof typeof revealFixtures)[]).map(value=>({value,label:t(value)}))}/>}
  {record.scope!=='available'?<Notice title={t('removedTitle')}>{t('removedBody')}</Notice>:<ScopedReveal key={ownerKey} record={record} copyPack={copyPack} requestLocalReveal={requestLocalReveal}/>}
 </section>;
}
function ScopedReveal({record,copyPack,requestLocalReveal}:{record:RevealFixture;copyPack?:CopyPack;requestLocalReveal?:RequestLocalReveal}){
 const t=createTranslator(revealCopy,copyPack),[state,setState]=useState<'masked'|'loading'|'revealed'|'unavailable'|'audit-not-ready'>('masked'),[value,setValue]=useState<string|null>(null),active=useRef(false),sequence=useRef(0),revealControl=useRef<HTMLDivElement>(null),returnFocus=useRef(false);
 useEffect(()=>{active.current=true;return()=>{active.current=false;sequence.current+=1;};},[]);
 useEffect(()=>{if(returnFocus.current&&state!=='loading'){returnFocus.current=false;revealControl.current?.querySelector<HTMLButtonElement>('button')?.focus();}},[state]);
 const allowed=record.currentAssignee===true&&record.fresh===true&&record.reachable===true;
 const hide=()=>{sequence.current+=1;returnFocus.current=true;setValue(null);setState('masked');};
 const request=async()=>{
  if(!allowed||state==='loading')return;const generation=++sequence.current,input=immutableCopy({identity:record.identity,reference:record.reference,assignmentVersion:record.assignmentVersion}),key=binding(input);setValue(null);setState('loading');
  try{
   const result=await (requestLocalReveal?requestLocalReveal(input):suppliedReveal(input,record.readCondition));if(!active.current||sequence.current!==generation)return;returnFocus.current=true;
   if(!result||binding(result)!==key||result.available!==true){setState('unavailable');return;}
   if(result.localAuditCondition!==true){setState('audit-not-ready');return;}
   if(typeof result.value!=='string'||result.value.trim()===''){setState('unavailable');return;}
   setValue(result.value);setState('revealed');
  }catch{if(active.current&&sequence.current===generation){returnFocus.current=true;setValue(null);setState('unavailable');}}
 };
 const visible=allowed&&state==='revealed'&&value!==null;
 return <div><p><strong>{t('reference')}</strong>: {record.reference}</p><h3>{t('destination')}</h3>
  {record.currentAssignee!==true&&<Notice title={t('permissionTitle')}>{t('permissionBody')}</Notice>}{(record.fresh!==true||record.reachable!==true)&&<Notice title={t('staleTitle')}>{t('staleBody')}</Notice>}
  <div ref={revealControl}>{visible?<MaskedValue masked={record.masked} label={t('reveal')} disabled={false} revealedValue={value} hideLabel={t('hide')} onHide={hide}/>:<MaskedValue masked={record.masked} label={t('reveal')} onReveal={request} disabled={!allowed||state==='loading'}/>}</div>
  {state==='loading'?<><Skeleton label={t('loading')}/><Button onClick={hide}>{t('cancel')}</Button></>:<p role="status">{t(visible?'revealed':'hidden')}</p>}
  {state==='unavailable'&&<Notice title={t('unavailableTitle')}>{t('unavailableBody')}</Notice>}{state==='audit-not-ready'&&<Notice title={t('auditTitle')}>{t('auditBody')}</Notice>}
  <Button disabled>{t('copy')}</Button><p className="hint">{t('copyGate')}</p><p className="hint">{t('privacy')}</p><p className="hint">{t('print')}</p>
 </div>;
}
