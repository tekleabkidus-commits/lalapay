"""Prepare bounded shared Tabs repair against the unchanged live032 source."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source=ROOT/'frontend/packages/design-system/src/primitives.tsx';text=source.read_text(encoding='utf-8');start=text.index('export function Tabs(');end=text.index('export function Timeline(',start)
replacement='''/** Caller owns permitted items and identity. Removed items discard local selection;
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
  return <div className="tabs" ref={root} role={items.length?undefined:'group'} aria-label={items.length?undefined:label} tabIndex={items.length?undefined:-1}
    onFocusCapture={event=>{focused.current=event.target as HTMLElement;}} onBlurCapture={()=>{focused.current=null;}}>
    {items.length===0?<p role="status">{t('tabsEmpty')}</p>:<><div role="tablist" aria-label={label}>{items.map((item,index)=><button className="tab" key={item.id} ref={el=>{refs.current[index]=el;}} role="tab" id={`${uid}-${item.id}`} aria-controls={`${uid}-${item.id}-panel`} aria-selected={active===item.id} tabIndex={active===item.id?0:-1} onClick={()=>setCurrent(item.id)} onKeyDown={event=>{
      if(event.altKey||event.ctrlKey||event.metaKey)return;
      let next:number|undefined;if(event.key==='ArrowRight')next=(index+1)%items.length;if(event.key==='ArrowLeft')next=(index-1+items.length)%items.length;if(event.key==='Home')next=0;if(event.key==='End')next=items.length-1;
      if(next!==undefined){event.preventDefault();setCurrent(items[next].id);refs.current[next]?.focus();}
    }}>{item.label}</button>)}</div>{items.map(item=><section key={item.id} role="tabpanel" tabIndex={0} id={`${uid}-${item.id}-panel`} aria-labelledby={`${uid}-${item.id}`} hidden={active!==item.id}>{item.content}</section>)}</>}
  </div>;
}
'''
text=text[:start]+replacement+text[end:];assert text.count('useEffect, useId')==1;text=text.replace('useEffect, useId','useEffect, useLayoutEffect, useId')
target=OUT/'draft/packages/design-system/src/primitives.tsx';target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text,encoding='utf-8')
copy=ROOT/'frontend/packages/design-system/src/component-copy.tsx';body=copy.read_text(encoding='utf-8');assert body.count("close:'Close',")==1;body=body.replace("close:'Close',","tabsEmpty:'No sections available.',close:'Close',");copytarget=target.with_name('component-copy.tsx');copytarget.write_text(body,encoding='utf-8')
(OUT/'REPAIR-PREPARATION.json').write_text(json.dumps({'files':[{'source':p.relative_to(ROOT).as_posix(),'beforeSha256':sha(p),'draft':q.relative_to(OUT).as_posix(),'afterSha256':sha(q)} for p,q in [(source,target),(copy,copytarget)]],'change':'Replace only Tabs block/add useLayoutEffect import; one keyed English empty-copy label. Native Windows newline serialization. No live changes.'},indent=2)+'\n',encoding='utf-8')
print('Prepared Tabs selection/focus/empty/modifier draft; original baseline retained')
