import {useState} from 'react';
import {Button,TypedConfirmationDialog} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {confirmationCopy} from './confirmation-copy';
type Kind='block'|'reversal'|'emergency';
export function ConfirmationExamples({copyPack}:{copyPack?:Partial<Record<keyof typeof confirmationCopy,string>>}){
 const t=createTranslator(confirmationCopy,copyPack);
 const [selected,setSelected]=useState<Kind|null>(null),[result,setResult]=useState<Kind|null>(null);
 return <section id="typed-confirmations" className="panel spaced-panel"><h2>{t('heading')}</h2><p>{t('intro')}</p><div className="inline">{(['block','reversal','emergency'] as const).map(kind=><Button key={kind} onClick={()=>setSelected(kind)}>{t(kind)}</Button>)}</div><p role="status" aria-label={t('resultLabel')}>{result?t('result',{kind:t(result)}):''}</p>
  {selected&&<TypedConfirmationDialog reviewedContextId={JSON.stringify([`local-typed-${selected}-1`,t(`${selected}Consequence`),t('context'),t('affirmation')])} open title={t(`${selected}Title`)} consequence={t(`${selected}Consequence`)} context={<p>{t('context')}</p>} affirmation={t('affirmation')} auditNotice={t('notice')} cancelLabel={t('cancel')} confirmLabel={t('confirm')}
   challenge={{label:t('challengeLabel'),hint:t('challengeHint',{word:t('challengeWord')}),expected:t('challengeWord'),error:t('challengeError')}} onClose={()=>setSelected(null)} onConfirm={()=>{setResult(selected);setSelected(null);}}/>}
 </section>;
}
