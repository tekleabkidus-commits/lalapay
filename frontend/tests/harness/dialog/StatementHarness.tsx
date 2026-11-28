import {useEffect,useState} from 'react';
import {App} from '../../../apps/backoffice/src/App';
import {statementCopy} from '../../../apps/backoffice/src/statement-copy';
import {statementFixtures,type StatementDisplayFixture} from '../../../apps/backoffice/src/statement-fixtures';
type Update={case?:keyof typeof statementFixtures;patch?:Partial<StatementDisplayFixture>;copy?:Partial<Record<keyof typeof statementCopy,string>>};
/** Test-only supplied snapshots; no report service, real authority or publication. */
export function StatementHarness(){
 const params=new URLSearchParams(location.search),initial=params.get('statement') as keyof typeof statementFixtures;
 const [fixture,setFixture]=useState<StatementDisplayFixture>(statementFixtures[initial]??statementFixtures.final),[copy,setCopy]=useState<Partial<Record<keyof typeof statementCopy,string>>>(params.has('expanded')?Object.fromEntries(Object.entries(statementCopy).map(([key,value])=>[key,`${value} ${value}`])):{});
 useEffect(()=>{const update=(event:Event)=>{const data=(event as CustomEvent<Update>).detail;if(data.case)setFixture(statementFixtures[data.case]);if(data.patch)setFixture(value=>({...value,...data.patch}));if(data.copy)setCopy(data.copy);};window.addEventListener('fixture-statement-update',update);return()=>window.removeEventListener('fixture-statement-update',update);},[]);
 return <App statementFixture={fixture} statementCopyPack={copy}/>;
}
