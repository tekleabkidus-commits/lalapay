import {useEffect,useState} from 'react';
import {App} from '../../../apps/agent-portal/src/App';
import {depositCopy} from '../../../apps/agent-portal/src/deposit-copy';
import {depositFixtures,type DepositReviewFixture} from '../../../apps/agent-portal/src/deposit-fixtures';
type FixtureUpdate={case?:keyof typeof depositFixtures;patch?:Partial<DepositReviewFixture>;copy?:Partial<Record<keyof typeof depositCopy,string>>};
const expand=()=>Object.fromEntries(Object.entries(depositCopy).map(([key,value])=>[key,`${value} ${value}`]));
/** Test-only owner-projection replacement; no request, financial transition or authority is simulated by a network service. */
export function DepositHarness(){
 const params=new URLSearchParams(location.search),initial=params.get('deposit') as keyof typeof depositFixtures;
 const [fixture,setFixture]=useState<DepositReviewFixture>(depositFixtures[initial]??depositFixtures.downward),[copy,setCopy]=useState<Partial<Record<keyof typeof depositCopy,string>>>(params.has('expanded')?expand():{});
 useEffect(()=>{const update=(event:Event)=>{const detail=(event as CustomEvent<FixtureUpdate>).detail;if(detail.case)setFixture(depositFixtures[detail.case]);if(detail.patch)setFixture(value=>({...value,...detail.patch}));if(detail.copy)setCopy(detail.copy);};window.addEventListener('fixture-deposit-update',update);return()=>window.removeEventListener('fixture-deposit-update',update);},[]);
 return <App depositFixture={fixture} depositCopyPack={copy}/>;
}
