import {useState} from 'react';
import {Button,Drawer,SearchableCombobox} from '@lalapay/design-system';
export function ComboboxHarness(){
 const [open,setOpen]=useState(false),[value,setValue]=useState('a');
 return <main><h1>Combobox composition test</h1><Button onClick={()=>setOpen(true)}>Open choice drawer</Button>
  <Drawer open={open} onClose={()=>setOpen(false)} title="Choose an example" description="Synthetic keyboard composition fixture.">
   <SearchableCombobox label="Example choice" value={value} options={[{value:'a',label:'Example A'},{value:'b',label:'Example B'}]} onChange={setValue}
    text={{openOptions:'Show examples',noResults:'No examples',loading:'Loading examples',results:count=>`${count} examples`}}/>
  </Drawer>
 </main>;
}
