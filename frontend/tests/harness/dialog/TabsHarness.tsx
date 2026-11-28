import {useEffect,useState} from 'react';
import {AppFrame,Button,DesignSystemCopyProvider,Field,Tabs,componentCopy} from '@lalapay/design-system';
export function TabsHarness(){
 const query=new URLSearchParams(location.search),expanded=query.has('expanded');
 const [ids,setIds]=useState<string[]>(query.has('empty')?[]:['a','b','c']),[pack,setPack]=useState<Record<string,string>>({}),[repeat,setRepeat]=useState(0);
 useEffect(()=>{const update=(event:Event)=>{const d=(event as CustomEvent).detail;if(d.ids)setIds(d.ids);if(d.copy)setPack(d.copy);setRepeat(n=>n+1);};window.addEventListener('fixture-tabs-update',update);return()=>window.removeEventListener('fixture-tabs-update',update);},[]);
 const text=(s:string)=>expanded?`${s} ${s}`:s;
 const translated=expanded?Object.fromEntries(Object.entries(componentCopy).map(([k,v])=>[k,`${v} ${v}`])):pack;
 return <DesignSystemCopyProvider pack={translated}><AppFrame appName="Local tabs review" environmentLabel="Synthetic component harness" nav={<a href="#tabs-example">Tabs</a>}>
  <h1>Dynamic tab review</h1><p>Caller-supplied local sections; no permissions or financial actions.</p>
  <Button id="outside-before">Outside before</Button><section id="tabs-example" aria-label="Dynamic tabs example"><h2>Sections</h2>
   <Tabs label={text('Local sections')} items={ids.map(id=>({id,label:text(`Section ${id.toUpperCase()}`),content:<><p>{text(`Panel ${id.toUpperCase()}`)}</p><Field label={text(`Draft ${id.toUpperCase()}`)} defaultValue={`Draft for ${id}`}/></>}))}/>
  </section><Button id="outside-after">Outside after</Button><output data-testid="renders">{repeat}</output>
 </AppFrame></DesignSystemCopyProvider>;
}
