import {useEffect,useState,type ComponentProps} from 'react';
import {AppFrame,Button,DesignSystemCopyProvider,Metric} from '@lalapay/design-system';
/** Synthetic component probe; event updates deliberately include malformed metadata. */
export function MetricHarness(){
 const expanded=new URLSearchParams(location.search).has('expanded');
 const text=(s:string)=>expanded?`${s} ${s}`:s;
 const [value,setValue]=useState<ComponentProps<typeof Metric>>({label:text('Retained metric fixture'),amount:'1234.50',currency:'ETB',state:'STALE',asOf:text('Illustrative last verified observation: 09 September 2026, 20:00 UTC'),basis:text('Synthetic server-supplied amount; no aggregation or real source')});
 useEffect(()=>{const update=(event:Event)=>setValue(current=>({...current,...(event as CustomEvent).detail}));window.addEventListener('fixture-metric-update',update);return()=>window.removeEventListener('fixture-metric-update',update);},[]);
 return <DesignSystemCopyProvider pack={expanded?{unavailable:'Unavailable Unavailable',notConfigured:'Not configured Not configured',stale:'Stale Stale'}:{}}><AppFrame appName="Metric component review" environmentLabel="Synthetic component harness" nav={<a href="#metric-example">Metric</a>}>
  <h1>Retained metric context</h1><p>Local presentation only. No metric service, source verification or financial operation.</p>
  <Button id="metric-outside">Outside focus</Button><section id="metric-example" aria-label="Metric fixture"><Metric {...value}/></section>
 </AppFrame></DesignSystemCopyProvider>;
}
