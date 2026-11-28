import { useEffect, useLayoutEffect, useId, useRef, useState, type ReactNode, type ButtonHTMLAttributes, type InputHTMLAttributes } from 'react';
import { formatMoney } from '@lalapay/shared-utils';
import {useComponentText} from './component-copy';

export function Button({kind = 'secondary', ...props}: ButtonHTMLAttributes<HTMLButtonElement> & {kind?: 'primary'|'secondary'|'danger'|'quiet'}) {
  return <button type="button" {...props} className={`button button--${kind} ${props.className ?? ''}`}/>;
}
export function Field({label, hint, error, ...props}: InputHTMLAttributes<HTMLInputElement> & {label:string; hint?:string; error?:string}) {
  const uid = useId(); const id = props.id ?? uid;
  return <div className="field"><label htmlFor={id}>{label}{props.required && <span aria-hidden="true"> *</span>}</label>
    {hint && <p id={`${id}-hint`} className="hint">{hint}</p>}
    <input {...props} id={id} aria-invalid={error ? true : undefined} aria-describedby={[hint && `${id}-hint`, error && `${id}-error`].filter(Boolean).join(' ') || undefined}/>
    {error && <p className="field-error" id={`${id}-error`} role="alert">{error}</p>}</div>;
}
export function AmountField(props: Omit<Parameters<typeof Field>[0], 'type'|'inputMode'>) {
  return <Field {...props} type="text" inputMode="decimal" autoComplete="off"/>;
}
export function ChoiceField({label, value, options, onChange, disabled = false}: {label:string; value:string; options:readonly {value:string;label:string}[]; onChange:(value:string)=>void; disabled?:boolean}) {
  const id = useId(); return <div className="field"><label htmlFor={id}>{label}</label><select id={id} value={value} disabled={disabled} onChange={e=>onChange(e.target.value)}>{options.map(o=><option key={o.value} value={o.value}>{o.label}</option>)}</select></div>;
}
export function StatusBadge({label,tone='neutral'}:{label:string;tone?:'neutral'|'positive'|'warning'|'danger'}) {
  return <span className={`badge badge--${tone}`}><span aria-hidden="true" className="badge-dot"/>{label}</span>;
}
export function Notice({title,children,tone='neutral'}:{title:string;children?:ReactNode;tone?:'neutral'|'warning'|'danger'}) {
  return <section className={`notice notice--${tone}`}><strong>{title}</strong>{children && <div>{children}</div>}</section>;
}
export function Skeleton({label}:{label:string}) {return <div className="skeleton" role="status"><span>{label}</span><i aria-hidden="true"/><i aria-hidden="true"/></div>;}
function metricAmount(amount:string|null,currency:string):string|null {
  if (typeof amount !== 'string' || typeof currency !== 'string') return null;
  try { return formatMoney(amount,currency); }
  catch { return null; }
}
export function Metric({label,amount,currency,state,asOf,basis}:{label:string;amount:string|null;currency:string;state:'AVAILABLE'|'STALE'|'NOT_CONFIGURED'|'UNAVAILABLE';asOf?:string;basis:string}) {
  const t=useComponentText();const hasAsOf=typeof asOf==='string' && asOf.trim().length>0;
  const value=state==='AVAILABLE' || (state==='STALE' && hasAsOf) ? metricAmount(amount,currency) : null;
  return <article className="metric"><p>{label}</p><strong className="metric-value">{value ?? (state === 'NOT_CONFIGURED' ? t('notConfigured') : t('unavailable'))}</strong><p className="hint">{basis}</p>{value!==null && state === 'STALE' && <StatusBadge label={t('stale')} tone="warning"/>}{hasAsOf && <p className="hint">{asOf}</p>}</article>;
}
export function ErrorSummary({title,errors}:{title:string;errors:readonly {id:string;text:string}[]}) {
  return <div className="notice notice--danger error-summary" role="alert"><strong>{title}</strong><ul>{errors.map(e=><li key={e.id}><a href={`#${e.id}`} onClick={()=>document.getElementById(e.id)?.focus()}>{e.text}</a></li>)}</ul></div>;
}
/** Caller owns permitted items and identity. Removed items discard local selection;
 * retained hidden panels stay mounted. Focus recovery is local, never authorization. */
export function Tabs({label,items}:{label:string;items:readonly {id:string;label:string;content:ReactNode}[]}) {
  const t=useComponentText(),uid=useId();const [current,setCurrent]=useState(items[0]?.id);
  const root=useRef<HTMLDivElement>(null),focused=useRef<HTMLElement|null>(null),refs=useRef<(HTMLButtonElement|null)[]>([]);
  const active=items.some(item=>item.id===current)?current:items[0]?.id;
  if(current!==active)setCurrent(active);
  useLayoutEffect(()=>{
    const old=focused.current,container=root.current;if(!old||!container)return;
    if((!old.isConnected&&document.activeElement===document.body)||(old===container&&document.activeElement===container&&items.length>0)){
      const target=refs.current[items.findIndex(item=>item.id===active)]??container;target.focus();
    }
  });
  return <div className="tabs" ref={root} role={items.length?undefined:'group'} aria-label={items.length?undefined:label} tabIndex={-1}
    onFocusCapture={event=>{focused.current=event.target as HTMLElement;}} onBlurCapture={()=>{focused.current=null;}}>
    {items.length===0?<p role="status">{t('tabsEmpty')}</p>:<><div role="tablist" aria-label={label}>{items.map((item,index)=><button className="tab" key={item.id} ref={el=>{refs.current[index]=el;}} role="tab" id={`${uid}-${item.id}`} aria-controls={`${uid}-${item.id}-panel`} aria-selected={active===item.id} tabIndex={active===item.id?0:-1} onClick={()=>setCurrent(item.id)} onKeyDown={event=>{
      if(event.altKey||event.ctrlKey||event.metaKey)return;
      let next:number|undefined;if(event.key==='ArrowRight')next=(index+1)%items.length;if(event.key==='ArrowLeft')next=(index-1+items.length)%items.length;if(event.key==='Home')next=0;if(event.key==='End')next=items.length-1;
      if(next!==undefined){event.preventDefault();setCurrent(items[next].id);refs.current[next]?.focus();}
    }}>{item.label}</button>)}</div>{items.map(item=><section key={item.id} role="tabpanel" tabIndex={0} id={`${uid}-${item.id}-panel`} aria-labelledby={`${uid}-${item.id}`} hidden={active!==item.id}>{item.content}</section>)}</>}
  </div>;
}
export function Timeline({label,entries}:{label:string;entries:readonly {label:string;detail:string}[]}) {
  return <ol className="timeline" aria-label={label}>{entries.map((entry,i)=><li key={i}><strong>{entry.label}</strong><p className="hint">{entry.detail}</p></li>)}</ol>;
}
export function ResponsiveTable({caption,columns,rows}:{caption:string;columns:readonly string[];rows:readonly {key:string;cells:readonly ReactNode[]}[]}) {
  return <div className="table-frame"><table><caption>{caption}</caption><thead><tr>{columns.map(c=><th scope="col" key={c}>{c}</th>)}</tr></thead><tbody>{rows.map(row=><tr key={row.key}>{row.cells.map((cell,i)=><td key={i}><span className="card-label" aria-hidden="true">{columns[i]}</span>{cell}</td>)}</tr>)}</tbody></table></div>;
}

type DialogProps = {open:boolean;title:string;description:string;children?:ReactNode;onClose:()=>void};
export function Drawer({open,title,description,children,onClose}:DialogProps) {
  const t=useComponentText();return <Modal open={open} title={title} description={description} onClose={onClose} drawer>{children}<Button onClick={onClose}>{t('close')}</Button></Modal>;
}
function Modal({open,title,description,children,onClose,drawer=false,severe=false}:{drawer?:boolean;severe?:boolean}&DialogProps) {
  const id=useId();const ref=useRef<HTMLDialogElement>(null);const opener=useRef<HTMLElement|null>(null);
  useEffect(()=>{ const dialog=ref.current;if(!dialog)return;
    if(open && !dialog.open){opener.current=document.activeElement instanceof HTMLElement?document.activeElement:null;dialog.showModal();dialog.querySelector<HTMLButtonElement>('[data-cancel]')?.focus();}
    if(!open && dialog.open){dialog.close();opener.current?.focus();}
    return ()=>{if(dialog.open){dialog.close();opener.current?.focus();}};
  },[open]);
  return <dialog ref={ref} className={drawer?'dialog drawer':'dialog'} aria-labelledby={`${id}-title`} aria-describedby={`${id}-description`} onCancel={e=>{e.preventDefault();onClose();}} onKeyDown={e=>{
    if(severe && e.key==='Enter'){e.preventDefault();e.stopPropagation();}
    if(e.key==='Tab'){
      const controls=Array.from(e.currentTarget.querySelectorAll<HTMLElement>('button:not(:disabled),input:not(:disabled),select:not(:disabled),textarea:not(:disabled),a[href],[tabindex="0"]')).filter(el=>el.getClientRects().length>0);
      const first=controls[0],last=controls.at(-1);
      if(e.shiftKey&&document.activeElement===first){e.preventDefault();last?.focus();}
      if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first?.focus();}
    }
  }}>
    <div className="dialog-content"><h2 id={`${id}-title`}>{title}</h2><p id={`${id}-description`}>{description}</p>{children}</div></dialog>;
}
type DangerousDialogProps = {
  reviewedContextId:string;editableContextId?:string;open:boolean;title:string;consequence:string;context:ReactNode;affirmation:string;auditNotice:string;cancelLabel:string;confirmLabel:string;onClose:()=>void;onConfirm:()=>void;severe?:boolean;busy?:boolean;confirmDisabled?:boolean;
};
/**
 * Stable identity for the exact reviewed intent/preview and its consequences.
 * Callers change it when amount, recipient, authority, preview or consequences change.
 * It is not a ReactNode identity, request credential or proof of server authorization.
 * Replacing the keyed dialog synchronously discards consent and focuses Cancel again.
 * Optional editableContextId identifies local draft fields. Changes synchronously clear
 * affirmation while keeping the editor mounted/focused; revisiting an earlier value
 * never restores its previous consent. External facts still use reviewedContextId.
 * Dialog-owned title, audit/button labels, severity and severe keyboard guidance also
 * reset consent by resolved value. Equal/unused copy and busy/disabled changes do not.
 * Callers still identify domain context/consequences; local editable consequence changes
 * must keep their editor mounted through editableContextId, not a ReactNode-derived key.
 */
export function DangerousDialog(props:DangerousDialogProps) {
  const t=useComponentText();
  const reviewIdentity=JSON.stringify([props.reviewedContextId,props.title,props.auditNotice,props.cancelLabel,props.confirmLabel,!!props.severe,props.severe?t('severeKeyboard'):null]);
  return <ReviewedDangerousDialog key={reviewIdentity} {...props}/>;
}
function ReviewedDangerousDialog({open,editableContextId,title,consequence,context,affirmation,auditNotice,cancelLabel,confirmLabel,onClose,onConfirm,severe=false,busy=false,confirmDisabled=false}:DangerousDialogProps) {
  const t=useComponentText();const [review,setReview]=useState({editableContextId,affirmed:false});const id=useId();
  if(review.editableContextId!==editableContextId)setReview({editableContextId,affirmed:false});
  const affirmed=review.editableContextId===editableContextId&&review.affirmed;
  useEffect(()=>{if(!open)setReview({editableContextId,affirmed:false});},[open]);
  return <Modal open={open} title={title} description={consequence} onClose={onClose} severe={severe}>
    <div className="dialog-context">{context}</div><p id={`${id}-consequence`}>{consequence}</p>
    <label className="check-label"><input type="checkbox" checked={affirmed} disabled={busy} onChange={e=>setReview({editableContextId,affirmed:e.target.checked})}/><span>{affirmation}</span></label>
    <p className="hint">{auditNotice}</p>{severe && <p className="hint">{t('severeKeyboard')}</p>}
    <div className="dialog-actions"><Button data-cancel="true" onClick={onClose} disabled={busy}>{cancelLabel}</Button><Button kind="danger" disabled={!affirmed||busy||confirmDisabled} onClick={()=>{if(affirmed&&!busy&&!confirmDisabled)onConfirm();}} aria-describedby={`${id}-consequence`}>{busy?t('checkingResult'):confirmLabel}</Button></div>
  </Modal>;
}
/** Controlled display only: caller owns authorization/audited retrieval and clears revoked data.
 * Without an explicitly supplied allowed value, no hidden secret is rendered. */
type MaskedValueProps={masked:string;label:string;onReveal?:()=>void;disabled?:boolean}&({revealedValue?:undefined;hideLabel?:never;onHide?:never}|{revealedValue:string;hideLabel:string;onHide:()=>void});
export function MaskedValue({masked,label,onReveal,disabled=true,revealedValue,hideLabel,onHide}:MaskedValueProps) {
  const shown=!disabled&&typeof revealedValue==='string';
  return <div className="inline masked-value"><span className={shown?'masked-value__print':''} aria-hidden={shown?true:undefined}>{masked}</span>{shown&&<span className="masked-value__revealed">{revealedValue}</span>}<Button disabled={disabled} onClick={shown?onHide:onReveal} aria-label={shown?hideLabel:label}>{shown?hideLabel:label}</Button></div>;
}
/** Contract-only file row: never opens, uploads or previews data. */
export function UploadRow({filename,state}:{filename:string;state:'UPLOADING'|'SCAN_PENDING'|'CLEAN'|'REJECTED'}) {
  const t=useComponentText();const labels={UPLOADING:t('uploadIncomplete'),SCAN_PENDING:t('uploadScanPending'),CLEAN:t('uploadClean'),REJECTED:t('uploadRejected')};
  return <div className="upload-row"><strong>{filename}</strong><StatusBadge label={labels[state]} tone={state==='REJECTED'?'danger':'neutral'}/></div>;
}
export function RevisionNotice({current,newer,onViewCurrent,onViewNewer}:{current:string;newer:string;onViewCurrent:()=>void;onViewNewer:()=>void}) {
  const t=useComponentText();return <Notice title={t('revisionTitle')}><p>{t('revisionBody')}</p><div className="inline"><Button onClick={onViewCurrent}>{t('revisionAction',{revision:current})}</Button><Button onClick={onViewNewer}>{t('revisionAction',{revision:newer})}</Button></div></Notice>;
}
export function AppFrame({appName,children,nav,environmentLabel}:{appName:string;children:ReactNode;nav:ReactNode;environmentLabel:string}) {
  const t=useComponentText();return <div className="app-frame"><a className="skip-link" href="#main">{t('skip')}</a><aside className="sidebar"><a className="brand" href="/" aria-label={t('home')}><span className="brand-symbol" aria-hidden="true">{t('brandMark')}</span>{t('brand')}</a><p className="app-name">{appName}</p><nav aria-label={appName}>{nav}</nav><p className="sidebar-foot">{environmentLabel}</p></aside><div className="workspace"><header className="topbar"><span>{appName}</span><span className="review-label">{environmentLabel}</span></header><main id="main" tabIndex={-1}>{children}</main></div></div>;
}
