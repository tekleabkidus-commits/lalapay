import {useEffect,useState} from 'react';
import {Button,DangerousDialog,DesignSystemCopyProvider,Field,type ComponentCopyPack} from '@lalapay/design-system';
type Copy={title:string;auditNotice:string;cancelLabel:string;confirmLabel:string};
const defaults:Copy={title:'Review supplied context',auditNotice:'Local review only; no audit event is sent.',cancelLabel:'Cancel review',confirmLabel:'Complete review'};
type Update={copy?:Partial<Copy>;component?:ComponentCopyPack;severe?:boolean;outside?:string};
/** Fixed caller identity tests the shared component's own text. No server or authority. */
export function ReviewCopyHarness(){
 const [open,setOpen]=useState(false),[copy,setCopy]=useState<Partial<Copy>>({}),[component,setComponent]=useState<ComponentCopyPack>({}),[severe,setSevere]=useState(true),[outside,setOutside]=useState('Outside heading'),[draft,setDraft]=useState(''),[count,setCount]=useState(0);
 useEffect(()=>{const update=(event:Event)=>{const detail=(event as CustomEvent<Update>).detail;if(detail.copy)setCopy(detail.copy);if(detail.component)setComponent(detail.component);if(detail.severe!==undefined)setSevere(detail.severe);if(detail.outside!==undefined)setOutside(detail.outside);};window.addEventListener('fixture-review-copy',update);return()=>window.removeEventListener('fixture-review-copy',update);},[]);
 return <DesignSystemCopyProvider pack={component}><main><h1>{outside}</h1><Button onClick={()=>setOpen(true)}>Open review</Button><p role="status">Completed local reviews: {count}</p><DangerousDialog {...defaults} {...copy} reviewedContextId="unchanged-synthetic-owner-context" editableContextId={draft} open={open} severe={severe} consequence="Review the supplied synthetic context; no command is sent." affirmation="I reviewed these values" context={<><p>Supplied reference FT-LOCAL-01</p><Field label="Review draft" value={draft} onChange={event=>setDraft(event.target.value)}/></>} onClose={()=>setOpen(false)} onConfirm={()=>{setCount(value=>value+1);setOpen(false);}}/></main></DesignSystemCopyProvider>;
}
