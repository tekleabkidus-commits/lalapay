import {useCallback,useEffect,useRef,useState} from 'react';
import {App} from '../../../apps/agent-portal/src/App';
import {revealCopy} from '../../../apps/agent-portal/src/reveal-copy';
import {revealFixtures,type RevealFixture,type RevealProjection,type RevealRequest} from '../../../apps/agent-portal/src/reveal-fixtures';
type Update={case?:keyof typeof revealFixtures;patch?:Partial<RevealFixture>;copy?:Partial<Record<keyof typeof revealCopy,string>>};
type Pending={request:RevealRequest;resolve:(value:RevealProjection)=>void;reject:(reason:Error)=>void};
/** Test-only deferred responses. No server, audit or clipboard connection. */
export function RevealHarness(){
 const params=new URLSearchParams(location.search),initial=params.get('reveal') as keyof typeof revealFixtures,[fixture,setFixture]=useState<RevealFixture>(revealFixtures[initial]??revealFixtures.ready),[copy,setCopy]=useState<Partial<Record<keyof typeof revealCopy,string>>>(params.has('expanded')?Object.fromEntries(Object.entries(revealCopy).map(([key,value])=>[key,`${value} ${value}`])):{}),pending=useRef(new Map<number,Pending>()),sequence=useRef(0),[requests,setRequests]=useState(0);
 const request=useCallback((input:RevealRequest)=>new Promise<RevealProjection>((resolve,reject)=>{const index=++sequence.current;pending.current.set(index,{request:input,resolve,reject});setRequests(index);}),[]);
 useEffect(()=>{
  const update=(event:Event)=>{const data=(event as CustomEvent<Update>).detail;if(data.case)setFixture(revealFixtures[data.case]);if(data.patch)setFixture(value=>({...value,...data.patch}));if(data.copy)setCopy(data.copy);};
  const response=(event:Event)=>{const {index,patch,reject}=(event as CustomEvent<{index:number;patch?:Partial<RevealProjection>;reject?:boolean}>).detail;const entry=pending.current.get(index);if(!entry)throw Error('Unknown local reveal response');pending.current.delete(index);if(reject)entry.reject(Error('Synthetic private response detail must not be displayed'));else entry.resolve({...entry.request,value:'Sample recipient · SAMPLE-DESTINATION-0042',available:true,localAuditCondition:true,...patch});};
  window.addEventListener('fixture-reveal-update',update);window.addEventListener('fixture-reveal-response',response);return()=>{window.removeEventListener('fixture-reveal-update',update);window.removeEventListener('fixture-reveal-response',response);};
 },[]);
 return <><App revealFixture={fixture} revealCopyPack={copy} requestLocalReveal={params.has('defer')?request:undefined}/><p data-testid="local-reveal-requests">{requests}</p></>;
}
