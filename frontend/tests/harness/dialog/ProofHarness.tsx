import {useEffect,useState} from 'react';
import {App} from '../../../apps/agent-portal/src/App';
import {proofFixtures,type ProofFixture} from '../../../apps/agent-portal/src/proof-fixtures';
import {proofCopy} from '../../../apps/agent-portal/src/proof-copy';
export function ProofHarness(){
 const query=new URLSearchParams(location.search),name=query.get('proof') as keyof typeof proofFixtures;
 const [fixture,setFixture]=useState<ProofFixture>(proofFixtures[name]??proofFixtures.scanPending),[pack,setPack]=useState<Record<string,string>>(query.has('expanded')?Object.fromEntries(Object.entries(proofCopy).map(([k,v])=>[k,`${v} ${v}`])):{});
 useEffect(()=>{const update=(event:Event)=>{const d=(event as CustomEvent).detail;if(d.case)setFixture(proofFixtures[d.case as keyof typeof proofFixtures]);if(d.patch)setFixture(old=>({...old,...d.patch}));if(d.copy)setPack(d.copy);};window.addEventListener('fixture-proof-update',update);return()=>window.removeEventListener('fixture-proof-update',update);},[]);
 return <App proofFixture={fixture} proofCopyPack={pack}/>;
}
