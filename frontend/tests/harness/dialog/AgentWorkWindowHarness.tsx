import React, {useState} from 'react';
import {App as AgentPortal} from '../../../apps/agent-portal/src/App';
import {assignedWorkExamples, type AssignedWorkFixture} from '../../../apps/agent-portal/src/assignment-fixtures';

const original = assignedWorkExamples.current;
const rows = Array.from({length:75}, (_,i)=>{
  const source=original.rows[0];
  const id='work-'+i, reference='DP-LOCAL-'+String(i).padStart(3,'0');
  return {...source,resourceId:id,record:{...source.record,id,reference}} as typeof source;
});
export function AgentWorkWindowHarness() {
  const [fixture,setFixture]=useState<AssignedWorkFixture>({...original,rows});
  return <>
    <button onClick={()=>setFixture({...original,rows:[rows[63],...rows.filter(row=>row!==rows[63])]})}>Move selected member to the first row</button>
    <button onClick={()=>setFixture({...original,rows:rows.filter(row=>row.resourceId!=='work-63')})}>Remove selected member</button>
    <button onClick={()=>setFixture({...original,scope:'removed',owner:null,rows})}>Revoke the window</button>
    <AgentPortal assignedWorkFixture={fixture}/>
  </>;
}
