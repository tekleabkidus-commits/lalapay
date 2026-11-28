import {useEffect,useState} from 'react';
import {App} from '../../../apps/backoffice/src/App';
import {onBehalfCopy} from '../../../apps/backoffice/src/on-behalf-copy';
import {onBehalfFixtures,type OnBehalfFixture} from '../../../apps/backoffice/src/on-behalf-fixtures';
import type {ProblemCopyPack} from '@lalapay/api-client';
type Update={case?:keyof typeof onBehalfFixtures;patch?:Partial<OnBehalfFixture>;copy?:Partial<Record<keyof typeof onBehalfCopy,string>>;problemCopy?:ProblemCopyPack};
/** Local view replacement, never an authenticated actor, evidence admission or approval. */
export function OnBehalfHarness(){
 const params=new URLSearchParams(location.search),initial=params.get('onbehalf') as keyof typeof onBehalfFixtures;
 const [fixture,setFixture]=useState<OnBehalfFixture>(onBehalfFixtures[initial]??onBehalfFixtures.proposal),[copy,setCopy]=useState<Partial<Record<keyof typeof onBehalfCopy,string>>>(params.has('expanded')?Object.fromEntries(Object.entries(onBehalfCopy).map(([key,value])=>[key,`${value} ${value}`])):{}),[problemCopy,setProblemCopy]=useState<ProblemCopyPack>();
 useEffect(()=>{const update=(event:Event)=>{const data=(event as CustomEvent<Update>).detail;if(data.case)setFixture(onBehalfFixtures[data.case]);if(data.patch)setFixture(value=>({...value,...data.patch}));if(data.copy)setCopy(data.copy);if('problemCopy' in data)setProblemCopy(data.problemCopy);};window.addEventListener('fixture-on-behalf-update',update);return()=>window.removeEventListener('fixture-on-behalf-update',update);},[]);
 return <App onBehalfFixture={fixture} onBehalfCopyPack={copy} onBehalfProblemCopy={problemCopy}/>;
}
