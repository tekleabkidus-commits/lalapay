import {useMemo,useState} from 'react';
import {Button,VirtualizedTable,type CollectionRow} from '@lalapay/design-system';

/** Local regression adaptation of S2B's independent valid-window probe; not included in app builds. */
export function CollectionRepairHarness(){
 const [revision,setRevision]=useState(0),[tall,setTall]=useState(false),[removed,setRemoved]=useState<number|null>(null),[state,setState]=useState<'ready'|'loading'|'error'|'stale'>('ready');
 const rows:CollectionRow[]=useMemo(()=>Array.from({length:200},(_,index)=>index+1).filter(index=>index!==removed).map(index=>({key:`row-${index}`,cells:[`Row ${index}`,<div style={{minHeight:tall?350+(index%5)*50:50+(index%3)*30}}>Variable row {index}. {('Descriptive text that wraps at narrow widths. ').repeat(index%7===0?10:1)}</div>,<Button>Inspect row {index}</Button>]})),[removed,tall]);
 return <main style={{padding:24,maxWidth:1100}}><h1>Collection repair harness</h1><div className="inline">
  <Button onClick={()=>setRevision(value=>value+1)}>Replace retained window</Button>
  <Button onClick={()=>{setRevision(value=>value+1);setTall(value=>!value);}}>Replace window with different heights</Button>
  <Button onClick={()=>{setRevision(value=>value+1);setRemoved(100);}}>Remove focused row 100</Button>
  <Button onClick={()=>setState(value=>value==='ready'?'loading':'ready')}>Toggle loading</Button>
 </div><VirtualizedTable caption="Review records" columns={['Reference','Description','Actions']} rows={rows} windowKey={`window-${revision}`} totalRows={rows.length} state={state} onRetry={()=>setState('ready')}
 text={{viewMode:'View mode',scrolling:'Scrolling view',pages:'Paged view',previous:'Previous page',next:'Next page',jumpLabel:'Row in retained window',jumpHint:'Choose a loaded row',jumpAction:'Go to row',invalidJump:'Choose a valid row',invalidJumpTitle:'Check row',loading:'Loading records',empty:'No records',error:'Records unavailable',stale:'Records stale',retry:'Retry records',range:(first,last,total)=>`${first} through ${last} of ${total}`}}/>
 </main>;
}
