import React, {useState} from 'react';
import {AssignedWork} from '../../../apps/agent-portal/src/AssignedWork';
import {assignedWorkExamples, type AssignedWorkFixture} from '../../../apps/agent-portal/src/assignment-fixtures';

const original = assignedWorkExamples.current;
const rows = Array.from({length:75}, (_,i)=>{
  const source=original.rows[0];
  const id='work-'+i, reference='DP-LOCAL-'+String(i).padStart(3,'0');
  return {...source,resourceId:id,record:{...source.record,id,reference}} as typeof source;
});
export function AgentWorkWindowHarness() {
  const [fixture,setFixture]=useState<AssignedWorkFixture>({...original,rows});
  return <main>
    <button onClick={()=>setFixture({...original,rows:rows.filter(row=>row.resourceId!=='work-63')})}>Remove selected member</button>
    <button onClick={()=>setFixture({...original,scope:'removed',owner:null,rows})}>Revoke the window</button>
    <AssignedWork fixture={fixture}/>
  </main>;
}
