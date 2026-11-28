import {useEffect,useRef,useState} from 'react';
import {Button,ChoiceField,Drawer,Notice,UploadRow} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {proofCopy} from './proof-copy';
import {proofFixtures,type ProofFixture,type ProofIdentity} from './proof-fixtures';
import './proof-styles.css';
type CopyPack=Partial<Record<keyof typeof proofCopy,string>>;
const identity=(value:ProofIdentity|null|undefined)=>value&&[value.tenant,value.subject,value.sessionInstance].every(part=>typeof part==='string'&&part.trim()!=='')?JSON.stringify([value.tenant,value.subject,value.sessionInstance]):null;
export function ProofExample({fixture,copyPack}:{fixture?:ProofFixture;copyPack?:CopyPack}){
 const t=createTranslator(proofCopy,copyPack),[choice,setChoice]=useState<keyof typeof proofFixtures>('scanPending'),record=fixture??proofFixtures[choice],file=record.file??null;
 const ownerKey=JSON.stringify([identity(record.identity),record.draftId,record.scope,record.fresh,record.reachable,record.entryAvailable,record.policy,file?identity(file.identity):null,file?.draftId,file?.filename,file?.upload,file?.persistedDigestReady,file?.scan,file?.reuse,fixture?null:choice]);
 const heading=useRef<HTMLHeadingElement>(null),previous=useRef(ownerKey);
 useEffect(()=>{if(previous.current!==ownerKey){previous.current=ownerKey;heading.current?.focus();}},[ownerKey]);
 const readable=record.scope==='available'&&record.fresh===true&&record.reachable===true&&record.entryAvailable===true&&identity(record.identity)!==null&&typeof record.draftId==='string'&&record.draftId.trim()!=='';
 return <section id="proof-examples" className="panel spaced-panel"><h2 ref={heading} tabIndex={-1}>{t('heading')}</h2><p>{t('intro')}</p>
  {!fixture&&<ChoiceField label={t('scenario')} value={choice} onChange={value=>setChoice(value as keyof typeof proofFixtures)} options={(Object.keys(proofFixtures) as (keyof typeof proofFixtures)[]).map(value=>({value,label:t(value)}))}/>}
  {readable?<ScopedProof key={ownerKey} record={record} copyPack={copyPack}/>:<Notice title={t('unavailableTitle')}>{t('unavailableBody')}</Notice>}
 </section>;
}
function ScopedProof({record,copyPack}:{record:ProofFixture;copyPack?:CopyPack}){
 const t=createTranslator(proofCopy,copyPack),[open,setOpen]=useState(false),[reviewed,setReviewed]=useState(false),file=record.file??null;
 const policyKnown=record.policy==='required'||record.policy==='optional';
 const bound=file!==null&&identity(file.identity)!==null&&identity(file.identity)===identity(record.identity)&&file.draftId===record.draftId&&typeof file.filename==='string'&&file.filename.trim()!=='';
 const completed=bound&&file.upload==='complete'&&file.persistedDigestReady===true;
 const scanKnown=file!==null&&['pending','available','quarantined'].includes(file.scan),reuseKnown=file!==null&&['not-reported','allowed','used','blocked'].includes(file.reuse);
 const condition=!policyKnown?'policyUnavailable':file===null?(record.policy==='optional'?'none':'missing'):!bound?'unavailable':!scanKnown||!reuseKnown?'incomplete':file.reuse==='blocked'?'blocked':file.reuse==='used'?'used':file.scan==='quarantined'?'quarantine':file.upload==='uploading'?'uploading':!completed?'incomplete':file.scan==='pending'?'pending':'clean';
 const title={policyUnavailable:'policyUnavailable',none:'noneTitle',missing:'missingTitle',unavailable:'unavailableTitle',incomplete:'incompleteTitle',blocked:'blockedTitle',used:'usedTitle',quarantine:'quarantineTitle',uploading:'uploadingTitle',pending:'pendingTitle',clean:'cleanTitle'} as const;
 const body={policyUnavailable:'policyUnavailableBody',none:'noneBody',missing:'missingBody',unavailable:'unavailableBody',incomplete:'incompleteBody',blocked:'blockedBody',used:'usedBody',quarantine:'quarantineBody',uploading:'uploadingBody',pending:'pendingBody',clean:'cleanBody'} as const;
 const inspectable=condition==='none'||condition==='pending'||condition==='clean';
 const rowState=condition==='uploading'?'UPLOADING':condition==='pending'?'SCAN_PENDING':condition==='clean'?'CLEAN':condition==='quarantine'?'REJECTED':null;
 return <div>{policyKnown&&<p>{t(record.policy==='required'?'required':'optional')}</p>}
  {bound&&policyKnown&&rowState&&<div className="proof-example__file"><div className="proof-example__screen"><UploadRow filename={file.filename} state={rowState}/></div><span className="proof-example__print" aria-hidden="true">{t('printMask')}</span></div>}
  <Notice title={t(title[condition])} tone={inspectable?'neutral':'warning'}>{t(body[condition])}</Notice>
  {condition==='clean'&&file?.reuse==='allowed'&&<Notice title={t('reuseTitle')}>{t('reuseBody')}</Notice>}
  <div className="inline"><Button disabled={!inspectable} onClick={()=>{if(inspectable)setOpen(true);}}>{t('inspect')}</Button><Button disabled>{t('preview')}</Button><Button disabled>{t('submit')}</Button></div>
  <p className="hint">{t('previewGap')}</p><p className="hint">{t('submitGap')}</p><p role="status">{reviewed?t('reviewed'):''}</p>
  <Drawer open={open} title={t('reviewTitle')} description={t('reviewDescription')} onClose={()=>{setOpen(false);setReviewed(true);}}><Notice title={t(title[condition])}>{t(body[condition])}</Notice><Button onClick={()=>{setOpen(false);setReviewed(true);}}>{t('close')}</Button></Drawer>
 </div>;
}
