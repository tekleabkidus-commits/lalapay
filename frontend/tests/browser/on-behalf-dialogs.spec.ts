import {test as base,expect,type Page} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
import {onBehalfFixtures} from '../../apps/backoffice/src/on-behalf-fixtures';
const url='http://127.0.0.1:4320';
const test=base.extend<{clientErrors:void}>({clientErrors:[async({page},use)=>{const errors:string[]=[],writes:string[]=[];page.on('pageerror',error=>errors.push(error.message));page.on('console',message=>{if(message.type()==='error')errors.push(message.text());});page.on('request',request=>{if(!['GET','HEAD'].includes(request.method()))writes.push(request.method());});await page.route('**/favicon.ico',route=>route.fulfill({status:204}));await use();expect(errors).toEqual([]);expect(writes).toEqual([]);},{auto:true}]});
async function update(page:Page,detail:unknown){await page.evaluate(value=>window.dispatchEvent(new CustomEvent('fixture-on-behalf-update',{detail:value})),detail);}
async function fillReview(page:Page){const dialog=page.getByRole('dialog');await dialog.getByRole('textbox',{name:'Evidence notes',exact:true}).fill('The supplied account evidence supports this resolution.');await dialog.getByRole('textbox',{name:'Resolution reason',exact:true}).fill('The assigned agent is unavailable.');}
const cases=[['proposal','exact','Confirm exact on behalf','2,000.00 ETB','This debits the agent’s float'],['proposal','custom','Confirm customized on behalf','2,000.00 ETB','This debits the agent’s float'],['upward','custom','Confirm customized on behalf','2,500.00 ETB','additional float 500.00 ETB'],['downward','custom','Confirm customized on behalf','1,500.00 ETB','exposure difference 500.00 ETB']] as const;
for(const [scenario,kind,label,amount,meaning] of cases)test(`on behalf ${scenario} ${kind} requires supported evidence and only reviews a dual proposal`,async({page})=>{
 await page.goto(`${url}/?onbehalf=${scenario}`);const section=page.locator('#on-behalf-examples'),opener=section.getByRole('button',{name:label,exact:true});await opener.click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(dialog).toHaveAccessibleDescription(new RegExp(meaning));await expect(dialog.getByText('Independent approval is required',{exact:true})).toBeVisible();await expect(dialog.getByText(amount,{exact:true}).first()).toBeVisible();await expect(confirm).toBeDisabled();
 await dialog.getByRole('textbox',{name:'Evidence notes',exact:true}).fill('   ');await dialog.getByRole('link',{name:'Enter the evidence notes.',exact:true}).click();await expect(dialog.getByRole('textbox',{name:'Evidence notes',exact:true})).toBeFocused();await fillReview(page);await expect(confirm).toBeDisabled();await dialog.getByRole('checkbox').check();await confirm.click();await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();await expect(section.getByRole('status')).toContainText('confirmation proposal');await expect(section.getByRole('status')).toContainText('No approval, deposit resolution or financial action was submitted.');await expect(section.getByRole('button')).toHaveCount(3);
});
test('on behalf PNF needs no-receipt evidence and current MFA without a dual proposal or invented required reason',async({page})=>{
 await page.goto(`${url}/?onbehalf=pnfEvidence`);const section=page.locator('#on-behalf-examples');await section.getByRole('button',{name:'Payment not found on behalf',exact:true}).click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});await expect(dialog).toHaveAccessibleDescription(/No ledger entry or player credit/);await expect(dialog.getByText('Single-approver PNF review',{exact:true})).toBeVisible();await expect(dialog.getByRole('textbox',{name:'Resolution reason',exact:true})).toHaveCount(0);await expect(dialog.getByRole('textbox',{name:'Evidence notes',exact:true})).not.toHaveAttribute('required','');await dialog.getByRole('checkbox').check();await expect(confirm).toBeEnabled();await update(page,{patch:{mfaCurrent:false}});await expect(confirm).toBeDisabled();await update(page,{patch:{mfaCurrent:true}});await dialog.getByRole('checkbox').check();await confirm.click();await expect(section.getByRole('status')).toContainText('Reviewed payment not found');await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();
});
test('on behalf mismatched cash facts block exact PNF and lower custom amounts even when a review is eligible',async({page})=>{
 await page.goto(`${url}/?onbehalf=upward`);const section=page.locator('#on-behalf-examples');for(const label of ['Confirm exact on behalf','Payment not found on behalf']){await section.getByRole('button',{name:label,exact:true}).click();const dialog=page.getByRole('dialog');if(label.startsWith('Confirm'))await fillReview(page);await dialog.getByRole('checkbox').check();await expect(dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true})).toBeDisabled();await expect(dialog.getByText('Evidence is not ready',{exact:true})).toBeVisible();await dialog.getByRole('button',{name:'Cancel',exact:true}).click();}
 await section.getByRole('button',{name:'Confirm customized on behalf',exact:true}).click();await fillReview(page);const dialog=page.getByRole('dialog'),amount=dialog.getByRole('textbox',{name:'Actual received amount',exact:true}),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});await dialog.getByRole('checkbox').check();await expect(confirm).toBeEnabled();await amount.fill('1500.00');await expect(amount).toBeFocused();await expect(dialog.getByRole('checkbox')).not.toBeChecked();await dialog.getByRole('checkbox').check();await expect(confirm).toBeDisabled();await amount.fill('2500.00');await dialog.getByRole('checkbox').check();await expect(confirm).toBeEnabled();
});
test('on behalf custom input preserves strings and blocks malformed zero and unsupported amounts',async({page})=>{
 await page.goto(`${url}/?onbehalf=upward`);await page.locator('#on-behalf-examples').getByRole('button',{name:'Confirm customized on behalf',exact:true}).click();await fillReview(page);const dialog=page.getByRole('dialog'),amount=dialog.getByRole('textbox',{name:'Actual received amount',exact:true}),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});for(const value of ['','0','0.00','-1','1e3','1,000',' 2500.00 ','NaN','Infinity','1.2.3','999999999999999999999999999999.00','2500.01']){await amount.fill(value);await expect(amount).toHaveValue(value);await dialog.getByRole('checkbox').check();await expect(confirm).toBeDisabled();}await amount.fill('2500.00');await dialog.getByRole('checkbox').check();await expect(confirm).toBeEnabled();
});
for(const scenario of ['capBlocked','floatBlocked'] as const)test(`on behalf ${scenario} keeps verified cash and submitted state while confirmation is blocked`,async({page})=>{
 await page.goto(`${url}/?onbehalf=${scenario}`);const section=page.locator('#on-behalf-examples');await section.getByRole('button',{name:'Confirm customized on behalf',exact:true}).click();await fillReview(page);const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});await dialog.getByRole('checkbox').check();await expect(confirm).toBeDisabled();await expect(dialog.getByText('Confirmation remains blocked',{exact:true})).toBeVisible();await expect(dialog.getByText(/Keep the real received amount/)).toBeVisible();await expect(dialog.getByText(/successful execution on the staff and tenant day/)).toBeVisible();await confirm.dispatchEvent('click');await expect(dialog).toBeVisible();await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();
});
test('on behalf missing evidence and permission combinations never permit a local resolution',async({page})=>{
 await page.goto(`${url}/?onbehalf=missingEvidence`);const section=page.locator('#on-behalf-examples');await section.getByRole('button',{name:'Confirm exact on behalf',exact:true}).click();await fillReview(page);const dialog=page.getByRole('dialog');await dialog.getByRole('checkbox').check();await expect(dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true})).toBeDisabled();await dialog.getByRole('button',{name:'Cancel',exact:true}).click();for(const permissions of [{confirm:false,pnf:false},{confirm:true,pnf:false},{confirm:false,pnf:true},{confirm:true,pnf:true}]){await update(page,{case:'proposal',patch:{permissions}});await expect(section.getByRole('button')).toHaveCount((permissions.confirm?2:0)+(permissions.pnf?1:0));}
});
test('on behalf pending and blocked checker projections preserve sealed fields and forbid self stale or closed approval',async({page})=>{
 await page.goto(`${url}/?onbehalf=pending`);const section=page.locator('#on-behalf-examples');await expect(section.getByText('Sealed confirmation proposal',{exact:true})).toBeVisible();await expect(section.getByText('Supplied approval expires',{exact:true})).toBeVisible();await expect(section.getByText('2,500.00 ETB',{exact:true})).toBeVisible();await expect(section.getByRole('button')).toHaveCount(0);for(const scenario of ['self','mismatch','expired']){await update(page,{case:scenario});await expect(section.getByRole('button',{name:'Review approval',exact:true})).toBeDisabled();await expect(section.getByRole('button',{name:'Review rejection',exact:true})).toBeDisabled();}
});
for(const action of ['approval','rejection'] as const)test(`on behalf independent ${action} is local and keeps the pending deposit and approval`,async({page})=>{
 await page.goto(`${url}/?onbehalf=checker`);const section=page.locator('#on-behalf-examples'),opener=section.getByRole('button',{name:`Review ${action}`,exact:true});await opener.click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});await expect(confirm).toBeDisabled();await dialog.getByRole('textbox',{name:'Review decision reason',exact:true}).fill('Reviewed the exact supplied evidence and payload.');await dialog.getByRole('checkbox').check();await confirm.click();await expect(opener).toBeFocused();await expect(section.getByRole('status')).toContainText(`independent ${action}`);await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();await expect(section.getByText('Awaiting independent confirmation review',{exact:true})).toBeVisible();
});
test('on behalf changed sealed identity unknown amount and evidence mismatch hard-block checker confirmation',async({page})=>{
 await page.goto(`${url}/?onbehalf=checker`);const section=page.locator('#on-behalf-examples'),approval=onBehalfFixtures.checker.approval;
 for(const patch of [{reference:''},{initiatorReference:' '},{viewerReference:''},{subjectVersion:'private-stale-24'},{payloadMatches:false},{payload:{...approval.payload,depositReference:'DP-OTHER'}},{payload:{...approval.payload,requested:'1.00'}},{payload:{...approval.payload,confirmed:'9999.00'}},{payload:{...approval.payload,currency:'USD'}},{payload:{...approval.payload,agentReference:'AG-OTHER'}},{payload:{...approval.payload,evidenceRefs:[]}},{payload:{...approval.payload,notes:' '}},{payload:{...approval.payload,reason:' '}}]){await update(page,{case:'checker',patch:{approval:{...approval,...patch}}});await expect(section.getByRole('button',{name:'Review approval',exact:true})).toBeDisabled();await expect(section.getByRole('button',{name:'Review rejection',exact:true})).toBeDisabled();}
 await expect(section).not.toContainText('private-stale-24');await update(page,{case:'checker'});await section.getByRole('button',{name:'Review approval',exact:true}).click();const dialog=page.getByRole('dialog');await dialog.getByRole('textbox',{name:'Review decision reason',exact:true}).fill('Current reason');await dialog.getByRole('checkbox').check();await update(page,{patch:{verifiedReceived:'1500.00'}});await dialog.getByRole('checkbox').check();await expect(dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true})).toBeDisabled();
});
test('on behalf material copy and amount edits reset consent while harmless copy keeps focus and results current',async({page})=>{
 await page.goto(`${url}/?onbehalf=upward`);const section=page.locator('#on-behalf-examples');await section.getByRole('button',{name:'Confirm customized on behalf',exact:true}).click();await fillReview(page);const dialog=page.getByRole('dialog'),notes=dialog.getByRole('textbox',{name:'Evidence notes',exact:true});await dialog.getByRole('checkbox').check();await notes.fill('Changed evidence notes');await expect(notes).toBeFocused();await expect(dialog.getByRole('checkbox')).not.toBeChecked();await dialog.getByRole('checkbox').check();await update(page,{copy:{bankTransfer:'Current transfer method'}});await expect(dialog.getByRole('checkbox')).not.toBeChecked();await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(notes).toHaveValue('Changed evidence notes');await dialog.getByRole('checkbox').check();await update(page,{copy:{}});await expect(dialog.getByRole('checkbox')).not.toBeChecked();await dialog.getByRole('checkbox').check();await notes.focus();await update(page,{copy:{heading:'Current staff evidence reviews'}});await expect(notes).toBeFocused();await expect(dialog.getByRole('checkbox')).toBeChecked();await dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true}).click();await update(page,{copy:{result:'Current {action} for {reference}',proposalKind:'proposal'}});await expect(section.getByRole('status')).toHaveText('Current proposal for DP-LOCAL-STAFF-24');
});
test('on behalf checker can reject a complete cap-blocked proposal without approving its execution',async({page})=>{
 await page.goto(`${url}/?onbehalf=checker`);await update(page,{patch:{reviews:onBehalfFixtures.capBlocked.reviews,capRemaining:'400.00'}});const section=page.locator('#on-behalf-examples');await section.getByRole('button',{name:'Review approval',exact:true}).click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});await dialog.getByRole('textbox',{name:'Review decision reason',exact:true}).fill('Cap does not permit execution.');await dialog.getByRole('checkbox').check();await expect(confirm).toBeDisabled();await dialog.getByRole('button',{name:'Cancel',exact:true}).click();await section.getByRole('button',{name:'Review rejection',exact:true}).click();await dialog.getByRole('textbox',{name:'Review decision reason',exact:true}).fill('Reject the complete proposal without resolving the deposit.');await dialog.getByRole('checkbox').check();await expect(confirm).toBeEnabled();await expect(dialog).toHaveAccessibleDescription(/does not resolve the deposit as payment not found/);await confirm.click();await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();await expect(section.getByRole('status')).toContainText('independent rejection');
});
test('on behalf status permission case and scope changes close or purge current private review',async({page})=>{
 await page.goto(`${url}/?onbehalf=proposal`);const section=page.locator('#on-behalf-examples');await section.getByRole('button',{name:'Confirm exact on behalf',exact:true}).click();await fillReview(page);await page.getByRole('dialog').getByRole('checkbox').check();await update(page,{patch:{permissions:{confirm:false,pnf:true}}});await expect(page.getByRole('dialog')).not.toBeVisible();await expect(section.getByRole('heading',{level:2})).toBeFocused();for(const status of ['AWAITING_PAYMENT','CONFIRMED','PAYMENT_NOT_FOUND']){await update(page,{case:'proposal',patch:{status}});await expect(section.getByRole('button')).toHaveCount(0);}await update(page,{case:'proposal',patch:{agentContext:'available'}});await expect(section.getByRole('button')).toHaveCount(0);await update(page,{case:'proposal'});await section.getByRole('button',{name:'Confirm exact on behalf',exact:true}).click();await fillReview(page);await update(page,{patch:{reference:'DP-NEW-24'}});await expect(page.getByRole('dialog').getByRole('textbox',{name:'Evidence notes',exact:true})).toHaveValue('');await update(page,{patch:{scope:'removed'}});await expect(page.getByRole('dialog')).not.toBeVisible();await expect(section).not.toContainText('DP-NEW-24');await expect(section).not.toContainText('AG-LOCAL-24');await expect(section.getByRole('heading',{level:2})).toBeFocused();
});
for(const width of [390,800,1280])test(`on behalf expanded ${width}px keeps dialog targets focus and layout usable`,async({page},info)=>{
 await page.setViewportSize({width,height:900});await page.goto(`${url}/?onbehalf=upward&expanded=1`);const section=page.locator('#on-behalf-examples'),opener=section.getByRole('button',{name:'Confirm customized on behalf Confirm customized on behalf',exact:true});await opener.click();const dialog=page.getByRole('dialog');await expect(dialog.getByRole('button',{name:'Cancel Cancel',exact:true})).toBeFocused();expect(await dialog.evaluate(element=>element.scrollWidth<=element.clientWidth)).toBe(true);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);expect(await undersizedTargets(page)).toEqual([]);const audit=await new AxeBuilder({page}).include('dialog[open]').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);await dialog.screenshot({path:info.outputPath(`on-behalf-${width}.png`)});await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();
});

test('invalid cap reset blocks staff confirmation until a fresh review',async({page})=>{
 await page.goto(url+'/?onbehalf=proposal');
 const section=page.locator('#on-behalf-examples');
 await section.getByRole('button',{name:'Confirm exact on behalf',exact:true}).click();
 await fillReview(page);
 const dialog=page.getByRole('dialog'),check=dialog.getByRole('checkbox');
 const complete=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});
 await check.check();
 await expect(complete).toBeEnabled();
 await update(page,{patch:{capWindowEndsAt:'2026-02-30T04:00:00Z'}});
 await expect(dialog.getByText('Time unavailable',{exact:true})).toBeVisible();
 await expect(check).not.toBeChecked();
 await check.check();
 await expect(complete).toBeDisabled();
 await update(page,{case:'proposal'});
 await expect(dialog.getByText('Time unavailable',{exact:true})).toHaveCount(0);
 await expect(check).not.toBeChecked();
 await check.check();
 await expect(complete).toBeEnabled();
});
test('invalid approval expiry preserves sealed review and blocks checker actions',async({page})=>{
 await page.goto(url+'/?onbehalf=checker');
 const section=page.locator('#on-behalf-examples');
 const approve=section.getByRole('button',{name:'Review approval',exact:true});
 const reject=section.getByRole('button',{name:'Review rejection',exact:true});
 await expect(approve).toBeEnabled();
 await update(page,{patch:{approval:{...onBehalfFixtures.checker.approval,expiresAt:'2026-02-30T04:00:00Z'}}});
 await expect(section.getByText('Time unavailable',{exact:true})).toBeVisible();
 await expect(approve).toBeDisabled();
 await expect(reject).toBeDisabled();
 await update(page,{case:'checker'});
 await expect(approve).toBeEnabled();
 await expect(reject).toBeEnabled();
});

for(const [scenario,opener] of [
 ['proposal','Confirm exact on behalf'],['upward','Confirm customized on behalf'],['pnfEvidence','Payment not found on behalf']
]){
 test(`missing staff review currency preserves ${scenario} context and prevents completion`,async({page})=>{
  await page.goto(url+'/?onbehalf='+scenario);
  const section=page.locator('#on-behalf-examples');
  await section.getByRole('button',{name:opener,exact:true}).click();
  const dialog=page.getByRole('dialog'),check=dialog.getByRole('checkbox');
  const complete=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});
  if(scenario!=='pnfEvidence')await fillReview(page);
  await check.check();
  await expect(complete).toBeEnabled();
  await update(page,{copy:{currencyRequired:'Unused currency warning',amountUnavailable:'Unused amount message'}});
  await expect(check).toBeChecked();
  await update(page,{copy:{}});
  await expect(check).toBeChecked();
  for(const currency of [['ETB'],null,'etb']){
   await update(page,{patch:{currency}});
   await expect(dialog).toHaveAccessibleDescription('The currency is unavailable. Refresh the deposit details before completing this review.');
   await expect(dialog).not.toContainText('ETB');
   await expect(dialog.getByText('Amount unavailable',{exact:true}).first()).toBeVisible();
   await check.check();
   await expect(complete).toBeDisabled();
   await complete.evaluate(button=>(button as HTMLButtonElement).click());
   await expect(dialog).toBeVisible();
   await expect(section.locator('[aria-label="Local on-behalf review result"]')).toBeEmpty();
  }
  await update(page,{patch:{currency:'ETB',mfaCurrent:false}});
  await check.check();
  await expect(complete).toBeDisabled();
  await update(page,{patch:{mfaCurrent:true}});
  await expect(check).not.toBeChecked();
  await check.check();
  await expect(complete).toBeEnabled();
  await complete.click();
  await expect(section.getByRole('status')).toContainText('No approval, deposit resolution or financial action was submitted.');
 });
}

test('missing staff review currency withholds sealed amounts and blocks both checker choices',async({page})=>{
 await page.goto(url+'/?onbehalf=checker');
 const section=page.locator('#on-behalf-examples'),approval=onBehalfFixtures.checker.approval;
 const approve=section.getByRole('button',{name:'Review approval',exact:true});
 const reject=section.getByRole('button',{name:'Review rejection',exact:true});
 await approve.click();
 const dialog=page.getByRole('dialog'),check=dialog.getByRole('checkbox');
 const complete=dialog.getByRole('button',{name:'Complete local on-behalf review',exact:true});
 await dialog.getByRole('textbox',{name:'Review decision reason'}).fill('Independent exact review');
 await check.check();
 await expect(complete).toBeEnabled();
 await update(page,{patch:{approval:{...approval,payload:{...approval.payload,currency:['ETB']}}}});
 await expect(dialog).toHaveAccessibleDescription('The currency is unavailable. Refresh the deposit details before completing this review.');
 await expect(dialog.getByText('Amount unavailable',{exact:true})).toHaveCount(2);
 await expect(check).not.toBeChecked();
 await check.check();
 await expect(complete).toBeDisabled();
 await dialog.getByRole('button',{name:'Cancel',exact:true}).click();
 for(const currency of [null,'etb']){
  await update(page,{patch:{approval:{...approval,payload:{...approval.payload,currency}}}});
  await expect(section.getByText('Amount unavailable',{exact:true})).toHaveCount(2);
  await expect(approve).toBeDisabled();
  await expect(reject).toBeDisabled();
 }
 await update(page,{case:'checker'});
 await expect(approve).toBeEnabled();
 await expect(reject).toBeEnabled();
});
