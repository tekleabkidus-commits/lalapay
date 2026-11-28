import {useEffect,useState} from 'react';
import {App} from '../../../apps/backoffice/src/App';
import {frozenCopy} from '../../../apps/backoffice/src/frozen-copy';
import {frozenFixtures,type FrozenReviewFixture} from '../../../apps/backoffice/src/frozen-fixtures';
type Update={case?:keyof typeof frozenFixtures;patch?:Partial<FrozenReviewFixture>;copy?:Partial<Record<keyof typeof frozenCopy,string>>};
/** Local owner-view replacement only; no server projection or authenticated approval. */
export function FrozenHarness(){
 const params=new URLSearchParams(location.search),initial=params.get('frozen') as keyof typeof frozenFixtures;
 const [fixture,setFixture]=useState<FrozenReviewFixture>(frozenFixtures[initial]??frozenFixtures.proposal),[copy,setCopy]=useState<Partial<Record<keyof typeof frozenCopy,string>>>(params.has('expanded')?Object.fromEntries(Object.entries(frozenCopy).map(([key,value])=>[key,`${value} ${value}`])):{});
 useEffect(()=>{const update=(event:Event)=>{const data=(event as CustomEvent<Update>).detail;if(data.case)setFixture(frozenFixtures[data.case]);if(data.patch)setFixture(value=>({...value,...data.patch}));if(data.copy)setCopy(data.copy);};window.addEventListener('fixture-frozen-update',update);return()=>window.removeEventListener('fixture-frozen-update',update);},[]);
 return <App frozenFixture={fixture} frozenCopyPack={copy}/>;
}
