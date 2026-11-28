import {useState} from 'react';
import {Button,SearchableCombobox} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {foundationCopy} from './foundation-copy';
export function FoundationInputs({copyPack}:{copyPack?:Partial<Record<keyof typeof foundationCopy,string>>}){
 const t=createTranslator(foundationCopy,copyPack);
 const options=[{value:'deposits',label:t('deposits')},{value:'unavailable',label:t('unavailable'),disabled:true},{value:'withdrawals',label:t('withdrawals')},{value:'statements',label:t('statements')}];
 const [value,setValue]=useState('deposits'),[disabled,setDisabled]=useState(false),[loading,setLoading]=useState(false),[error,setError]=useState(false),[reviewed,setReviewed]=useState(false);
 return <section id="searchable-choice"><div className="section-heading"><h2>{t('title')}</h2></div><div className="panel"><p>{t('intro')}</p>
  <SearchableCombobox label={t('label')} hint={t('hint')} value={value} options={options} onChange={setValue} disabled={disabled} loading={loading} error={error?t('errorText'):undefined}
   text={{openOptions:t('openOptions'),noResults:t('noResults'),loading:t('loading'),results:count=>t('results',{count:String(count)})}}/>
  <Button onClick={()=>setReviewed(true)}>{t('after')}</Button>
  <p className="hint" role="status" aria-label={t('label')}>{t('selection',{topic:options.find(option=>option.value===value)?.label??t('none')})}</p>
  <div className="inline"><Button onClick={()=>setDisabled(!disabled)}>{t(disabled?'enable':'disable')}</Button><Button onClick={()=>setLoading(!loading)}>{t(loading?'loaded':'load')}</Button><Button onClick={()=>setError(!error)}>{t(error?'clearError':'error')}</Button><Button onClick={()=>setValue('statements')}>{t('external')}</Button></div>
  {reviewed&&<p role="status">{t('reviewed')}</p>}
 </div></section>;
}
