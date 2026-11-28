import {useEffect,useId,useRef,useState} from 'react';

export type ComboboxOption = {value:string;label:string;disabled?:boolean};
type Props = {
 label:string;value:string;options:readonly ComboboxOption[];onChange:(value:string)=>void;
 hint?:string;error?:string;disabled?:boolean;required?:boolean;loading?:boolean;
 text:{openOptions:string;noResults:string;loading:string;results:(count:number)=>string};
};

/** Restricted-choice search: only an explicit enabled option commits a value.
 * Values must be unique stable option identities. Search and focus are local UI state.
 * Callers supply already-authorized options and localized labels; no API access occurs.
 */
export function SearchableCombobox({label,value,options,onChange,hint,error,disabled=false,required=false,loading=false,text}:Props){
 const id=useId(),input=useRef<HTMLInputElement>(null);
 const [state,setState]=useState<{value:string;open:boolean;query:string|null;active:string|null}>({value,open:false,query:null,active:null});
 // An external selection change must not leave an old edited label or suggestion active.
 if(state.value!==value)setState({value,open:false,query:null,active:null});
 const selected=options.find(option=>option.value===value);
 const filtered=loading?[]:options.filter(option=>option.label.toLocaleLowerCase().includes((state.query??'').trim().toLocaleLowerCase()));
 const enabled=filtered.filter(option=>!option.disabled);
 const open=state.open&&!disabled;
 const active=open?enabled.find(option=>option.value===state.active):undefined;
 const optionId=(optionValue:string)=>`${id}-option-${options.findIndex(option=>option.value===optionValue)}`;
 const activeId=active?optionId(active.value):undefined;
 const close=()=>setState({value,open:false,query:null,active:null});
 const choose=(option:ComboboxOption)=>{
  // Recheck current options rather than trusting a previously rendered suggestion.
  const current=options.filter(item=>item.value===option.value&&!item.disabled);
  if(disabled||loading||current.length!==1)return;
  close();onChange(option.value);input.current?.focus();
 };
 useEffect(()=>{if(activeId)document.getElementById(activeId)?.scrollIntoView({block:'nearest'});},[activeId]);
 const describedBy=[hint&&`${id}-hint`,error&&`${id}-error`,open&&`${id}-results`].filter(Boolean).join(' ')||undefined;
 return <div className="field combobox" onBlur={event=>{if(!event.currentTarget.contains(event.relatedTarget as Node|null))close();}}>
  <label htmlFor={id}>{label}{required&&<span aria-hidden="true"> *</span>}</label>
  {hint&&<p className="hint" id={`${id}-hint`}>{hint}</p>}
  <div className="combobox-control">
   <input ref={input} id={id} type="text" role="combobox" autoComplete="off" disabled={disabled} required={required}
    aria-autocomplete="list" aria-expanded={open} aria-controls={open?`${id}-list`:undefined} aria-activedescendant={activeId}
    aria-describedby={describedBy} aria-invalid={error?true:undefined} aria-required={required||undefined}
    value={state.query??selected?.label??''}
    onChange={event=>setState({value,query:event.target.value,open:true,active:null})}
    onPointerDown={()=>setState(current=>({...current,active:null}))}
    onClick={()=>setState(current=>({...current,active:null}))}
    onKeyDown={event=>{
     if(event.nativeEvent.isComposing)return;
     // Native caret/selection commands return visual focus to text, including modified commands.
     // State changes only: browser editing and assistive-technology shortcuts keep their defaults.
     const textNavigation=['ArrowLeft','ArrowRight','Home','End'].includes(event.key);
     const modifiedTextNavigation=(event.ctrlKey||event.metaKey)&&(['ArrowUp','ArrowDown'].includes(event.key)||event.key.toLowerCase()==='a');
     if(textNavigation||modifiedTextNavigation)setState(current=>({...current,active:null}));
     if(event.ctrlKey||event.metaKey)return;
     if(event.key==='Escape'&&open){event.preventDefault();event.stopPropagation();close();return;}
     if(event.altKey&&event.key==='ArrowUp'){event.preventDefault();close();return;}
     if(event.key==='ArrowDown'||event.key==='ArrowUp'){
      event.preventDefault();
      const step=event.key==='ArrowDown'?1:-1,current=enabled.findIndex(option=>option.value===active?.value);
      const next=current<0?(step===1?0:enabled.length-1):Math.max(0,Math.min(enabled.length-1,current+step));
      setState({...state,open:true,active:event.altKey?null:enabled[next]?.value??null});return;
     }
     if(event.key==='Enter'&&open){event.preventDefault();if(active)choose(active);}
     // Home/End, arrows for text editing, selection shortcuts and Tab retain browser behavior.
    }}/>
   <button className="button combobox-toggle" type="button" tabIndex={-1} disabled={disabled} aria-label={text.openOptions}
    onPointerDown={event=>event.preventDefault()} onClick={()=>{if(open)close();else setState({...state,open:true,query:null,active:null});input.current?.focus();}}><span aria-hidden="true">⌄</span></button>
  </div>
  {open&&<div className="combobox-popup">
   <p className="hint combobox-results" id={`${id}-results`} role="status">{loading?text.loading:filtered.length?text.results(filtered.length):text.noResults}</p>
   <ul id={`${id}-list`} role="listbox" aria-label={label} className="combobox-options">
    {filtered.map(option=><li key={option.value} id={optionId(option.value)} role="option" aria-selected={active?.value===option.value} aria-disabled={option.disabled||undefined}
     className={`combobox-option${active?.value===option.value?' combobox-option--active':''}`}
     onPointerDown={event=>event.preventDefault()} onClick={()=>choose(option)}>{option.label}</li>)}
   </ul>
  </div>}
  {error&&<p className="field-error" id={`${id}-error`} role="alert">{error}</p>}
 </div>;
}
