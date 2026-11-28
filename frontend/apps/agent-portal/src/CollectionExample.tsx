import {useMemo,useState} from 'react';
import {Button,ChoiceField,Field,VirtualizedTable,type CollectionRow} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {collectionCopy} from './collection-copy';

/** Synthetic records computed on demand. Only one 1,000-row window is retained; no IO or financial action. */
export function CollectionExample({copyPack}:{copyPack?:Partial<Record<keyof typeof collectionCopy,string>>}){
 const [query,setQuery]=useState(''),[filter,setFilter]=useState(''),[windowStart,setWindowStart]=useState(0),[expanded,setExpanded]=useState(false),[unknown,setUnknown]=useState(false);
 const [state,setState]=useState<'ready'|'loading'|'error'|'stale'>('ready'),[detail,setDetail]=useState<{kind:'opened';reference:string}|{kind:'refreshed'}|null>(null);
 const t=useMemo(()=>createTranslator(Object.fromEntries(Object.entries(collectionCopy).map(([key,fallback])=>{const value=copyPack?.[key as keyof typeof collectionCopy]??fallback;return [key,expanded?`${value} ${value}`:value];}))),[expanded,copyPack]);
 const window=useMemo(()=>{
  const keys:number[]=[];let total=0;
  for(let index=1;index<=10000;index++)if(`EX-${String(index).padStart(5,'0')}`.toLowerCase().includes(filter.toLowerCase())){if(total>=windowStart&&keys.length<1000)keys.push(index);total++;}
  return {keys,total};
 },[windowStart,filter]);
 const rows:CollectionRow[]=useMemo(()=>window.keys.map(index=>({key:`example-${index}`,cells:[<strong>{`EX-${String(index).padStart(5,'0')}`}</strong>,t(index%7===0?'longDescription':'description'),t('rowState'),<div className="inline"><Button onClick={()=>setDetail({kind:'opened',reference:`EX-${String(index).padStart(5,'0')}`})}>{t('open',{reference:`EX-${String(index).padStart(5,'0')}`})}</Button><Button disabled>{t('unavailable')}</Button></div>]})),[window,t]);
 return <section id="large-collection"><h2>{t('title')}</h2><div className="panel"><p>{t('intro')}</p>
  <form className="inline" onSubmit={event=>{event.preventDefault();setFilter(query);setWindowStart(0);}}><Field label={t('filterLabel')} hint={t('filterHint')} value={query} onChange={event=>setQuery(event.target.value)}/><Button type="submit">{t('filterAction')}</Button></form>
  <div className="inline"><Button disabled={!windowStart} onClick={()=>setWindowStart(Math.max(0,windowStart-1000))}>{t('previousWindow')}</Button><Button disabled={windowStart+1000>=window.total} onClick={()=>setWindowStart(windowStart+1000)}>{t('nextWindow')}</Button><Button onClick={()=>setExpanded(!expanded)}>{t(expanded?'shortCopy':'longCopy')}</Button><Button onClick={()=>setUnknown(!unknown)}>{t(unknown?'knownTotal':'unknownTotal')}</Button></div>
  <ChoiceField label={t('stateLabel')} value={state} onChange={value=>setState(value as typeof state)} options={(['ready','loading','error','stale'] as const).map(value=>({value,label:t(`state_${value}`)}))}/>
  <VirtualizedTable caption={t('caption')} windowKey={JSON.stringify([filter,windowStart])} columns={[t('reference'),t('descriptionHeading'),t('stateHeading'),t('actions')]} rows={rows} totalRows={unknown?null:window.total} startIndex={windowStart} state={state} onRetry={()=>{setState('ready');setDetail({kind:'refreshed'});}}
   text={{viewMode:t('viewMode'),scrolling:t('scrolling'),pages:t('pages'),previous:t('previous'),next:t('next'),jumpLabel:t('jumpLabel'),jumpHint:t('jumpHint'),jumpAction:t('jumpAction'),invalidJump:t('invalidJump'),invalidJumpTitle:t('invalidJumpTitle'),jumpFailure:t('jumpFailure'),loading:t('loading'),empty:t('empty'),error:t('error'),stale:t('stale'),retry:t('retry'),range:(first,last,total)=>t(total===null?'unknownRange':'range',{first:String(first),last:String(last),total:String(total)})}}/>
  <p role="status" aria-label={t('resultLabel')}>{detail?t(detail.kind,detail.kind==='opened'?{reference:detail.reference}:{}):''}</p>
 </div></section>;
}
