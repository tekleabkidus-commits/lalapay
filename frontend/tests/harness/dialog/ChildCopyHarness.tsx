import {useEffect,useState} from 'react';
import {App as Agent} from '../../../apps/agent-portal/src/App';
import {App as Backoffice} from '../../../apps/backoffice/src/App';
import {foundationCopy} from '../../../apps/agent-portal/src/foundation-copy';
import {collectionCopy} from '../../../apps/agent-portal/src/collection-copy';
import {confirmationCopy} from '../../../apps/backoffice/src/confirmation-copy';
type Packs={foundation?:Partial<Record<keyof typeof foundationCopy,string>>;collection?:Partial<Record<keyof typeof collectionCopy,string>>;confirmation?:Partial<Record<keyof typeof confirmationCopy,string>>};
const expand=(copy:Record<string,string>)=>Object.fromEntries(Object.entries(copy).map(([key,value])=>[key,`${value} ${value}`]));
/** Test-only caller-prop replacement on the actual apps; no tenant pack provider. */
export function ChildCopyHarness(){
 const params=new URLSearchParams(location.search);
 const [packs,setPacks]=useState<Packs>(()=>params.has('expanded')?{foundation:expand(foundationCopy),collection:expand(collectionCopy),confirmation:expand(confirmationCopy)}:{});
 useEffect(()=>{const update=(event:Event)=>setPacks((event as CustomEvent<Packs>).detail);window.addEventListener('fixture-child-copy',update);return()=>window.removeEventListener('fixture-child-copy',update);},[]);
 return params.get('childcopy')==='backoffice'?<Backoffice confirmationCopyPack={packs.confirmation}/>:<Agent foundationCopyPack={packs.foundation} collectionCopyPack={packs.collection}/>;
}
