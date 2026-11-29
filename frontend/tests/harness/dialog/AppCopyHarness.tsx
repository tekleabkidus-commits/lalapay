import {transferCopy} from '../../../apps/agent-portal/src/TransferHistory';
import {componentCopy as floatComponentCopy} from '../../../apps/agent-portal/src/FloatComponentDetails';
import {agentComponentExamples,type AgentComponents} from '../../../apps/agent-portal/src/float-components';
import {fundingHistoryCopy} from '../../../apps/agent-portal/src/FundingHistory';
import {exampleFundingRead,type AgentFundingRead} from '../../../apps/agent-portal/src/funding-history';
import {ledgerCopy} from '../../../apps/agent-portal/src/PostedLedger';
import {agentLedgerExamples,type AgentLedgerPage,type AgentLedgerRead} from '../../../apps/agent-portal/src/agent-ledger';
import {ERROR_CATALOG,STATE_FIXTURES,problemFallbackCopy,type ProblemCopyPack,type StateCopyPack} from '@lalapay/api-client';
import {App as Agent} from '../../../apps/agent-portal/src/App';
import {agentFloatExamples, type AgentFloatView} from '../../../apps/agent-portal/src/agent-float';
import {floatCopy} from '../../../apps/agent-portal/src/FloatOverview';
import {appCopy as agentCopy} from '../../../apps/agent-portal/src/app-copy';
import {interactionCopy} from '../../../apps/agent-portal/src/interaction-copy';
import {useEffect,useState} from 'react';
import {DesignSystemCopyProvider,componentCopy} from '@lalapay/design-system';
import {App as Backoffice} from '../../../apps/backoffice/src/App';
import {recoveryLookupCopy} from '../../../apps/backoffice/src/RecoveryLookup';
import {appCopy as backofficeCopy} from '../../../apps/backoffice/src/app-copy';
import {App as Administration} from '../../../apps/saas-admin/src/App';
import {portfolioCopy} from '../../../apps/saas-admin/src/PortfolioDashboard';
import {catalog} from '../../../apps/saas-admin/src/portfolio';
import {appCopy as adminCopy} from '../../../apps/saas-admin/src/app-copy';
import {Checkout} from '../../../apps/iframe-checkout/src/App';
import {appCopy as checkoutCopy} from '../../../apps/iframe-checkout/src/app-copy';
const expand=(copy:Record<string,string>)=>Object.fromEntries(Object.entries(copy).map(([key,value])=>[key,`${value} ${value}`]));
const portfolioText={...portfolioCopy,...Object.fromEntries(Object.entries(catalog).flatMap(([id,m])=>[[id,m.title],[id+'Definition',m.definition],[id+'Source',m.source]]))};
const expandedProblems:ProblemCopyPack={catalog:{...Object.fromEntries(Object.entries(ERROR_CATALOG).flatMap(([code,rule])=>rule.channel==='http'?[[code,{title:`${rule.title} ${rule.title}`,guidance:`${rule.guidance} ${rule.guidance}`}]]:[])),UNKNOWN:{title:`${problemFallbackCopy.title} ${problemFallbackCopy.title}`,guidance:`${problemFallbackCopy.guidance} ${problemFallbackCopy.guidance}`}},fieldError:`${problemFallbackCopy.fieldError} ${problemFallbackCopy.fieldError}`};
const expandedStates:StateCopyPack=Object.fromEntries(STATE_FIXTURES.map(f=>[f.id,{title:`${f.title} ${f.title}`,detail:`${f.detail} ${f.detail}`} ]));
/** Test-only prop replacement; no tenant-language/runtime pack provider is asserted. */
export function AppCopyHarness(){
 const params=new URLSearchParams(location.search),[expanded,setExpanded]=useState(params.has('expanded'));
 const useReads=params.has('floatReads');
 const [componentRead,setComponentRead]=useState<AgentComponents|null|undefined>(()=>useReads?agentComponentExamples.current:undefined);
 useEffect(()=>{
   if (!useReads) return;
   const update=(event:Event)=>{
     const detail=(event as CustomEvent<{example:keyof typeof agentComponentExamples;reference?:string;swap?:boolean}|null>).detail;
     const read=structuredClone(detail?agentComponentExamples[detail.example]??null:null);
     if (detail?.reference && read?.routing_exposure?.rows[0]) read.routing_exposure.rows[0].reference=detail.reference;
     if (detail?.swap && read?.routing_exposure?.rows.length===2) {
       const [first,second]=read.routing_exposure.rows;[first.amount,second.amount]=[second.amount,first.amount];
     }
     setComponentRead(read);
   };
   window.addEventListener('fixture-component-read',update);return ()=>window.removeEventListener('fixture-component-read',update);
 },[useReads]);
 const [fundingRead,setFundingRead]=useState<AgentFundingRead|null|undefined>(()=>useReads?exampleFundingRead('current','earlier'):undefined);
 useEffect(()=>{
   if (!useReads) return;
   const update=(event:Event)=>{
     const change=(event as CustomEvent<{example:'current'|'earlier'|'off';amount?:string}|null>).detail;
     const read=change?exampleFundingRead('current',change.example):null;
     if (change?.amount && read?.response) read.response.rows[0].amount=change.amount;
     setFundingRead(read);
   };
   window.addEventListener('fixture-funding-read',update);return ()=>window.removeEventListener('fixture-funding-read',update);
 },[useReads]);
 const [ledgerRead,setLedgerRead]=useState<AgentLedgerRead|null|undefined>(()=>useReads?agentLedgerExamples.current:undefined);
 useEffect(()=>{
   if (!useReads) return;
   const update=(event:Event)=>{
     const patch=(event as CustomEvent<{page?:Partial<AgentLedgerPage>;row?:Partial<AgentLedgerPage['rows'][number]>}|null>).detail;
     const read=structuredClone(agentLedgerExamples.current!);
     if (patch) {Object.assign(read.pages[0].rows[0],patch.row);Object.assign(read.pages[0],patch.page);}
     setLedgerRead(patch?read:null);
   };
   window.addEventListener('fixture-ledger-read',update);return ()=>window.removeEventListener('fixture-ledger-read',update);
 },[useReads]);
 const [floatView,setFloatView]=useState<AgentFloatView|null|undefined>(()=>params.has('floatReads')?agentFloatExamples.current:undefined);
 useEffect(()=>{
   if(!params.has('floatReads')) return;
   const read=(event:Event)=>{
     const update=(event as CustomEvent<{example:keyof typeof agentFloatExamples;patch?:Partial<AgentFloatView>}>).detail;
     setFloatView(update ? {...agentFloatExamples[update.example],...update.patch} : null);
   };
   window.addEventListener('fixture-float-read',read);
   return ()=>window.removeEventListener('fixture-float-read',read);
 },[params.has('floatReads')]);
 const [title,setTitle]=useState<string|undefined>();const pack=(copy:Record<string,string>)=>({...expanded?expand(copy):{},...title===undefined?{}:{documentTitle:title}});
 useEffect(()=>{const update=(event:Event)=>setTitle((event as CustomEvent<{title?:string}>).detail.title);window.addEventListener('fixture-title-update',update);return()=>window.removeEventListener('fixture-title-update',update);},[]);
 useEffect(()=>{const toggle=()=>setExpanded(value=>!value);window.addEventListener('fixture-copy-toggle',toggle);return()=>window.removeEventListener('fixture-copy-toggle',toggle);},[]);
 return <DesignSystemCopyProvider pack={expanded?expand(componentCopy):{}}>{params.get('appcopy')==='agent-portal'?<Agent transferCopyPack={expanded?expand(transferCopy):{}} componentRead={componentRead} componentCopyPack={expanded?expand(floatComponentCopy):{}} fundingRead={fundingRead} fundingCopyPack={expanded?expand(fundingHistoryCopy):{}} copyPack={pack(agentCopy)} floatView={floatView} ledgerRead={ledgerRead} ledgerCopyPack={expanded?expand(ledgerCopy):{}} floatCopyPack={expanded?expand(floatCopy):{}} interactionCopyPack={expanded?expand(interactionCopy):{}} problemCopy={expanded?expandedProblems:{}} stateCopy={expanded?expandedStates:{}}/>:params.get('appcopy')==='backoffice'?<Backoffice copyPack={pack(backofficeCopy)} supportCopyPack={expanded?expand(recoveryLookupCopy):{}}/>:params.get('appcopy')==='saas-admin'?<Administration copyPack={pack(adminCopy)} portfolioCopyPack={expanded?expand(portfolioText):{}}/>:<Checkout copyPack={pack(checkoutCopy)}/>}</DesignSystemCopyProvider>;
}
