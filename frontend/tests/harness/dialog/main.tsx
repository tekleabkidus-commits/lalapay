import {AgentWorkWindowHarness} from './AgentWorkWindowHarness';
import {LifecycleHarness} from './LifecycleHarness';
import {MetricHarness} from './MetricHarness';
import {ProofHarness} from './ProofHarness';
import {TabsHarness} from './TabsHarness';
import {RevealHarness} from './RevealHarness';
import {StatementHarness} from './StatementHarness';
import {ReviewCopyHarness} from './ReviewCopyHarness';
import {OnBehalfHarness} from './OnBehalfHarness';
import {FrozenHarness} from './FrozenHarness';
import {WithdrawalHarness} from './WithdrawalHarness';
import {DepositHarness} from './DepositHarness';
import {ChildCopyHarness} from './ChildCopyHarness';
import {AppCopyHarness} from './AppCopyHarness';
import React,{useState} from 'react';
import {createRoot} from 'react-dom/client';
import {Button,DangerousDialog} from '@lalapay/design-system';
import '@lalapay/design-system/styles.css';
import {ComboboxHarness} from './ComboboxHarness';
import {CollectionRepairHarness} from './CollectionRepairHarness';
import {TypedHarness} from './TypedHarness';

/** Isolated synthetic regression harness; never included in any app build. */
function Harness(){
 const [open,setOpen]=useState(false),[preview,setPreview]=useState('A'),[revision,setRevision]=useState(0),[renders,setRenders]=useState(0),[confirmations,setConfirmations]=useState(0);
 const severe=new URLSearchParams(location.search).get('severe')==='true';
 return <main><h1>DangerousDialog regression harness</h1><Button onClick={()=>setOpen(true)}>Open confirmation</Button><p role="status">Confirmations: {confirmations}</p>
  <DangerousDialog open={open} severe={severe} reviewedContextId={`synthetic-intent:${preview}:consequence:${revision}`} title="Review current preview" consequence={revision?'The revised preview has a greater recovery consequence.':'Review the amount and recipient before confirming.'}
   context={<><p>{preview==='A'?'100.00 ETB · Recipient A':'200.00 ETB · Recipient B'}</p><p>Rerenders: {renders}</p><p>Consequence revision: {revision}</p><div className="inline"><Button onClick={()=>setRenders(n=>n+1)}>Rerender unchanged preview</Button><Button onClick={()=>setPreview('B')}>Apply changed preview</Button><Button onClick={()=>setPreview('A')}>Restore earlier preview</Button><Button onClick={()=>setRevision(n=>n+1)}>Apply worse consequence</Button></div></>}
   affirmation="I reviewed this exact context" auditNotice="Synthetic component test; no request is sent." cancelLabel="Cancel" confirmLabel="Confirm current preview" onClose={()=>setOpen(false)} onConfirm={()=>{setConfirmations(n=>n+1);setOpen(false);}}/>
 </main>;
}
createRoot(document.getElementById('root')!).render(new URLSearchParams(location.search).has('agent-work-window')?<React.StrictMode><AgentWorkWindowHarness/></React.StrictMode>:new URLSearchParams(location.search).has('lifecycle')?<React.StrictMode><LifecycleHarness/></React.StrictMode>:new URLSearchParams(location.search).has('metric')?<React.StrictMode><MetricHarness/></React.StrictMode>:new URLSearchParams(location.search).has('proof')?<React.StrictMode><ProofHarness/></React.StrictMode>:new URLSearchParams(location.search).has('tabs')?<React.StrictMode><TabsHarness/></React.StrictMode>:new URLSearchParams(location.search).has('reveal')?<React.StrictMode><RevealHarness/></React.StrictMode>:new URLSearchParams(location.search).has('statement')?<React.StrictMode><StatementHarness/></React.StrictMode>:new URLSearchParams(location.search).has('reviewcopy')?<React.StrictMode><ReviewCopyHarness/></React.StrictMode>:new URLSearchParams(location.search).has('onbehalf')?<React.StrictMode><OnBehalfHarness/></React.StrictMode>:new URLSearchParams(location.search).has('frozen')?<React.StrictMode><FrozenHarness/></React.StrictMode>:new URLSearchParams(location.search).has('withdrawal')?<React.StrictMode><WithdrawalHarness/></React.StrictMode>:new URLSearchParams(location.search).has('deposit')?<React.StrictMode><DepositHarness/></React.StrictMode>:new URLSearchParams(location.search).has('childcopy')?<React.StrictMode><ChildCopyHarness/></React.StrictMode>:new URLSearchParams(location.search).has('appcopy')?<AppCopyHarness/>:new URLSearchParams(location.search).has('typed')?<TypedHarness/>:new URLSearchParams(location.search).has('collection')?<CollectionRepairHarness/>:<React.StrictMode>{new URLSearchParams(location.search).has('combobox')?<ComboboxHarness/>:<Harness/>}</React.StrictMode>);
