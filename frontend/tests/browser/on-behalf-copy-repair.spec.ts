import {test as base,expect,type Page} from '@playwright/test';
import {onBehalfCopy} from '../../apps/backoffice/src/on-behalf-copy';
const url='http://127.0.0.1:4320';
const test=base.extend<{clientErrors:void}>({clientErrors:[async({page},use)=>{const errors:string[]=[],writes:string[]=[];page.on('pageerror',error=>errors.push(error.message));page.on('console',message=>{if(message.type()==='error')errors.push(message.text());});page.on('request',request=>{if(!['GET','HEAD'].includes(request.method()))writes.push(request.method());});await page.route('**/favicon.ico',route=>route.fulfill({status:204}));await use();expect(errors).toEqual([]);expect(writes).toEqual([]);},{auto:true}]});
async function update(page:Page,copy:Partial<Record<keyof typeof onBehalfCopy,string>>){await page.evaluate(value=>window.dispatchEvent(new CustomEvent('fixture-on-behalf-update',{detail:{copy:value}})),copy);}
const cases=[
 ['proposal','exact','exactTitle'],['upward','custom','customTitle'],['pnfEvidence','pnf','pnfTitle'],['checker','approve','approveTitle'],['checker','reject','rejectTitle'],
 ['proposal','exact','dualTitle'],['pnfEvidence','pnf','singleTitle'],['proposal','exact','complete'],['proposal','exact','audit'],
] as const;
for(const [scenario,action,key] of cases)test(`on behalf current ${key} changes and reverts invalidate consent while equal unused and outside copy preserve drafts`,async({page})=>{
 await page.goto(`${url}/?onbehalf=${scenario}`);await page.locator('#on-behalf-examples').getByRole('button',{name:onBehalfCopy[action],exact:true}).click();
 const dialog=page.getByRole('dialog'),box=dialog.getByRole('checkbox'),cancel=dialog.getByRole('button',{name:onBehalfCopy.cancel,exact:true});
 const checker=action==='approve'||action==='reject',editor=dialog.getByRole('textbox',{name:checker?onBehalfCopy.decision:onBehalfCopy.notes,exact:true});
 const draft='Preserve this exact reviewed evidence and decision draft.';await editor.fill(draft);
 if(!checker&&action!=='pnf')await dialog.getByRole('textbox',{name:onBehalfCopy.reason,exact:true}).fill('The assigned agent is unavailable.');
 const originalFields=await dialog.getByRole('textbox').evaluateAll(elements=>elements.map(element=>(element as HTMLInputElement).value));
 const changed=`Current reviewed wording: ${onBehalfCopy[key]}`;let currentComplete:string=onBehalfCopy.complete;
 for(const copy of [{[key]:changed},{}]){
  await box.check();await expect(dialog.getByRole('button',{name:currentComplete,exact:true})).toBeEnabled();
  await editor.focus();await update(page,copy);
  const expected=Object.keys(copy).length?changed:onBehalfCopy[key];
  if(key.endsWith('Title')&&!['dualTitle','singleTitle'].includes(key))await expect(dialog).toHaveAccessibleName(expected);
  else if(key==='complete')await expect(dialog.getByRole('button',{name:expected,exact:true})).toBeVisible();
  else await expect(dialog.getByText(expected,{exact:true})).toBeVisible();
  await expect(box).not.toBeChecked();await expect(cancel).toBeFocused();
  currentComplete=key==='complete'?expected:onBehalfCopy.complete;await expect(dialog.getByRole('button',{name:currentComplete,exact:true})).toBeDisabled();
  expect(await dialog.getByRole('textbox').evaluateAll(elements=>elements.map(element=>(element as HTMLInputElement).value))).toEqual(originalFields);
  await box.check();await editor.focus();await update(page,copy);await expect(box).toBeChecked();await expect(editor).toBeFocused();
 }
 const unused=key==='pnfTitle'||action==='pnf'?'exactTitle':'pnfTitle';
 await update(page,{heading:'A different outside section heading',[unused]:'Unused review title'});await expect(box).toBeChecked();await expect(editor).toBeFocused();await expect(editor).toHaveValue(draft);
 await expect(dialog.getByRole('button',{name:onBehalfCopy.complete,exact:true})).toBeEnabled();await cancel.click();await expect(dialog).not.toBeVisible();
 await expect(page.locator('#on-behalf-examples').getByRole('button',{name:onBehalfCopy[action],exact:true})).toBeFocused();
});
