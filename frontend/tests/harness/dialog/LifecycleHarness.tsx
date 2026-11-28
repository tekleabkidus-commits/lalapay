import {useState} from 'react';
import {Button} from '@lalapay/design-system';
import {InteractionGallery} from '../../../apps/agent-portal/src/InteractionGallery';
import {interactionCopy} from '../../../apps/agent-portal/src/interaction-copy';
import {lifecycleCopy} from '../../../apps/agent-portal/src/lifecycle-copy';
const doubled=<T extends Record<string,string>>(pack:T)=>Object.fromEntries(Object.entries(pack).map(([key,value])=>[key,`${value} ${value}`])) as T;
export function LifecycleHarness(){
  const [expanded,setExpanded]=useState(false);
  return <main className="page"><h1>Local lifecycle regression fixture</h1><Button onClick={()=>setExpanded(!expanded)}>Toggle expanded lifecycle copy</Button><InteractionGallery copyPack={expanded?doubled(interactionCopy):{}} lifecycleCopyPack={expanded?doubled(lifecycleCopy):{}}/></main>;
}
