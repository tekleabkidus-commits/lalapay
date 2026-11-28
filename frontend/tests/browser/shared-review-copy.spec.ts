import {test as base,expect,type Page} from '@playwright/test';
import {componentCopy} from '../../packages/design-system/src/component-copy';
import {depositCopy} from '../../apps/agent-portal/src/deposit-copy';
import {confirmationCopy} from '../../apps/backoffice/src/confirmation-copy';
const url='http://127.0.0.1:4320';
const test=base.extend<{clientErrors:void}>({clientErrors:[async({page},use)=>{const errors:string[]=[],writes:string[]=[];page.on('pageerror',error=>errors.push(error.message));page.on('console',message=>{if(message.type()==='error')errors.push(message.text());});page.on('request',request=>{if(!['GET','HEAD'].includes(request.method()))writes.push(request.method());});await page.route('**/favicon.ico',route=>route.fulfill({status:204}));await use();expect(errors).toEqual([]);expect(writes).toEqual([]);},{auto:true}]});
async function send(page:Page,event:string,detail:unknown){await page.evaluate(({event,detail})=>window.dispatchEvent(new CustomEvent(event,{detail})),{event,detail});}
const defaults={title:'Review supplied context',auditNotice:'Local review only; no audit event is sent.',cancelLabel:'Cancel review',confirmLabel:'Complete review'};
for(const key of ['title','auditNotice','cancelLabel','confirmLabel','severeKeyboard','severe'] as const)test(`shared ${key} change and restoration require fresh consent and preserve editable draft`,async({page})=>{
 await page.goto(`${url}/?reviewcopy`);const opener=page.getByRole('button',{name:'Open review',exact:true});await opener.click();const dialog=page.getByRole('dialog'),box=dialog.getByRole('checkbox'),input=dialog.getByRole('textbox',{name:'Review draft',exact:true});await input.fill('Preserve this local input.');
 let confirm:string=defaults.confirmLabel,cancel:string=defaults.cancelLabel;
 const changed=key==='severe'?false:key==='severeKeyboard'?`Current wording: ${componentCopy.severeKeyboard}`:`Current wording: ${defaults[key]}`;
 for(const restoring of [false,true]){
  await box.check();await expect(dialog.getByRole('button',{name:confirm,exact:true})).toBeEnabled();await input.focus();
  const update=key==='severe'?{severe:restoring}:key==='severeKeyboard'?{component:restoring?{}:{severeKeyboard:changed}}:{copy:restoring?{}:{[key]:changed}};
  await send(page,'fixture-review-copy',update);
  if(key==='title')await expect(dialog).toHaveAccessibleName(restoring?defaults.title:String(changed));
  else if(key==='severe')await expect(dialog.getByText(componentCopy.severeKeyboard,{exact:true})).toHaveCount(restoring?1:0);
  else if(key==='severeKeyboard')await expect(dialog.getByText(restoring?componentCopy.severeKeyboard:String(changed),{exact:true})).toBeVisible();
  else if(key==='auditNotice')await expect(dialog.getByText(restoring?defaults.auditNotice:String(changed),{exact:true})).toBeVisible();
  if(key==='confirmLabel')confirm=restoring?defaults.confirmLabel:String(changed);if(key==='cancelLabel')cancel=restoring?defaults.cancelLabel:String(changed);
  await expect(box).not.toBeChecked();await expect(dialog.getByRole('button',{name:confirm,exact:true})).toBeDisabled();await expect(dialog.getByRole('button',{name:cancel,exact:true})).toBeFocused();await expect(input).toHaveValue('Preserve this local input.');
  await box.check();await input.focus();await send(page,'fixture-review-copy',update);await expect(box).toBeChecked();await expect(input).toBeFocused();
 }
 await send(page,'fixture-review-copy',{outside:'An unrelated heading',component:{revisionTitle:'Unused revision copy'}});await expect(box).toBeChecked();await expect(input).toBeFocused();await expect(dialog.getByRole('button',{name:defaults.confirmLabel,exact:true})).toBeEnabled();
 await dialog.getByRole('button',{name:defaults.cancelLabel,exact:true}).click();await expect(opener).toBeFocused();await opener.click();await expect(box).not.toBeChecked();await expect(input).toHaveValue('Preserve this local input.');
});

test('actual custom deposit title changes and restores without keeping checkbox consent',async({page})=>{
 await page.goto(`${url}/?deposit=downward`);const opener=page.locator('#deposit-dialog-examples').getByRole('button',{name:depositCopy.customAction,exact:true});await opener.click();const dialog=page.getByRole('dialog'),input=dialog.getByRole('textbox',{name:depositCopy.amount,exact:true}),box=dialog.getByRole('checkbox');const value=await input.inputValue();
 for(const copy of [{customTitle:`Current wording: ${depositCopy.customTitle}`},{}]){await box.check();await expect(dialog.getByRole('button',{name:depositCopy.confirm,exact:true})).toBeEnabled();await input.focus();await send(page,'fixture-deposit-update',{copy});await expect(box).not.toBeChecked();await expect(dialog.getByRole('button',{name:depositCopy.cancel,exact:true})).toBeFocused();await expect(input).toHaveValue(value);await box.check();await input.focus();await send(page,'fixture-deposit-update',{copy});await expect(box).toBeChecked();await expect(input).toBeFocused();}
 await dialog.getByRole('button',{name:depositCopy.cancel,exact:true}).click();await expect(opener).toBeFocused();
});

test('actual typed block title changes and restores without keeping checkbox consent or clearing the unchanged typed input',async({page})=>{
 await page.goto(`${url}/?childcopy=backoffice`);const opener=page.locator('#typed-confirmations').getByRole('button',{name:confirmationCopy.block,exact:true});await opener.click();const dialog=page.getByRole('dialog'),input=dialog.getByRole('textbox'),box=dialog.getByRole('checkbox');await input.fill('REVIEW');
 for(const copy of [{blockTitle:`Current wording: ${confirmationCopy.blockTitle}`},{}]){await box.check();await expect(dialog.getByRole('button',{name:confirmationCopy.confirm,exact:true})).toBeEnabled();await input.focus();await send(page,'fixture-child-copy',{confirmation:copy});await expect(box).not.toBeChecked();await expect(dialog.getByRole('button',{name:confirmationCopy.cancel,exact:true})).toBeFocused();await expect(input).toHaveValue('REVIEW');await box.check();await input.focus();await send(page,'fixture-child-copy',{confirmation:copy});await expect(box).toBeChecked();await expect(input).toBeFocused();}
 await dialog.getByRole('button',{name:confirmationCopy.cancel,exact:true}).click();await expect(opener).toBeFocused();
});
