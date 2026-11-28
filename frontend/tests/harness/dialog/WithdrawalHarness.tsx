import {useEffect,useState} from 'react';
import {App} from '../../../apps/agent-portal/src/App';
import {withdrawalCopy} from '../../../apps/agent-portal/src/withdrawal-copy';
import {withdrawalFixtures,type WithdrawalReviewFixture} from '../../../apps/agent-portal/src/withdrawal-fixtures';
type Update={case?:keyof typeof withdrawalFixtures;patch?:Partial<WithdrawalReviewFixture>;copy?:Partial<Record<keyof typeof withdrawalCopy,string>>};
/** Test-only replacement of local owner-view fixtures and copy; no external service. */
export function WithdrawalHarness(){
 const params=new URLSearchParams(location.search),initial=params.get('withdrawal') as keyof typeof withdrawalFixtures;
 const [fixture,setFixture]=useState<WithdrawalReviewFixture>(withdrawalFixtures[initial]??withdrawalFixtures.processing),[copy,setCopy]=useState<Partial<Record<keyof typeof withdrawalCopy,string>>>(params.has('expanded')?Object.fromEntries(Object.entries(withdrawalCopy).map(([key,value])=>[key,`${value} ${value}`])):{});
 useEffect(()=>{const update=(event:Event)=>{const data=(event as CustomEvent<Update>).detail;if(data.case)setFixture(withdrawalFixtures[data.case]);if(data.patch)setFixture(value=>({...value,...data.patch}));if(data.copy)setCopy(data.copy);};window.addEventListener('fixture-withdrawal-update',update);return()=>window.removeEventListener('fixture-withdrawal-update',update);},[]);
 return <App withdrawalFixture={fixture} withdrawalCopyPack={copy}/>;
}
