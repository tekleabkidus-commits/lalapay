import {useEffect,useState,type ComponentProps} from 'react';
import {DangerousDialog,Field} from './primitives';

type Props=Omit<ComponentProps<typeof DangerousDialog>,'severe'|'editableContextId'> & {
 challenge:{label:string;hint:string;expected:string;error:string};
};
/** Caller-defined challenge; no action, permission, MFA or financial authority is granted by matching text. */
export function TypedConfirmationDialog(props:Props){return <ReviewedTypedConfirmation key={JSON.stringify([props.reviewedContextId,props.challenge.expected])} {...props}/>;}
function ReviewedTypedConfirmation({challenge,context,confirmDisabled=false,...props}:Props){
 const [typed,setTyped]=useState('');
 useEffect(()=>{if(!props.open)setTyped('');},[props.open]);
 const matches=challenge.expected.trim().length>0&&typed===challenge.expected;
 return <DangerousDialog {...props} severe confirmDisabled={confirmDisabled||!matches} context={<>{context}<Field label={challenge.label} hint={challenge.hint} required value={typed} disabled={props.busy} error={typed&&!matches?challenge.error:undefined} autoComplete="off" onChange={event=>setTyped(event.target.value)}/></>}/>;
}
