import {test as base,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
const url='http://127.0.0.1:4320';
const twice=(text:string)=>`${text} ${text}`;
const test=base.extend<{clientErrors:void}>({clientErrors:[async({page},use)=>{
 const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));page.on('console',message=>{if(message.type()==='error')errors.push(message.text());});
 await page.route('**/favicon.ico',route=>route.fulfill({status:204}));await use();expect(errors).toEqual([]);
},{auto:true}]});

test('exact review uses requested value and current checkbox without changing the deposit',async({page})=>{
 await page.goto(`${url}/?deposit=upward`);const section=page.locator('#deposit-dialog-examples'),opener=section.getByRole('button',{name:'Review exact confirmation',exact:true});await opener.click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local deposit review',exact:true});
 await expect(dialog).toHaveAccessibleDescription('Confirm only after verifying that the requested 1,000.00 ETB arrived in your account.');await expect(dialog.getByRole('textbox')).toHaveCount(0);await expect(confirm).toBeDisabled();await dialog.getByRole('checkbox',{name:'I verified this exact amount arrived in my account.',exact:true}).check();await confirm.click();await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();await expect(section.getByRole('status')).toContainText('No deposit confirmation or financial action was submitted.');
});

test('editable confirmation clears consent without losing native draft focus or reviving earlier values',async({page})=>{
 await page.goto(`${url}/?deposit=downward`);const section=page.locator('#deposit-dialog-examples');await section.getByRole('button',{name:'Review different amount',exact:true}).click();const dialog=page.getByRole('dialog'),amount=dialog.getByRole('textbox',{name:'Amount received',exact:true}),check=dialog.getByRole('checkbox'),confirm=dialog.getByRole('button',{name:'Complete local deposit review',exact:true});
 await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(dialog).toHaveAccessibleDescription('Credits 800.00 ETB; releases 200.00 ETB back to Available.');await check.check();await expect(confirm).toBeEnabled();
 await amount.fill('900.00');await expect(amount).toBeFocused();await expect(check).not.toBeChecked();await expect(confirm).toBeDisabled();await expect(dialog).toHaveAccessibleDescription(/unavailable for this edited amount/);
 await amount.fill('800.00');await expect(amount).toBeFocused();await expect(check).not.toBeChecked();await expect(confirm).toBeDisabled();await check.check();await expect(confirm).toBeEnabled();
 await amount.fill('0.00');await expect(amount).toBeFocused();await expect(amount).toHaveAttribute('aria-invalid','true');await expect(check).not.toBeChecked();await dialog.getByRole('link',{name:'Enter a positive decimal amount.',exact:true}).click();await expect(amount).toBeFocused();await expect(confirm).toBeDisabled();
 await amount.fill('800.00');await check.check();await confirm.click();await expect(dialog).not.toBeVisible();await expect(section.getByRole('button',{name:'Review different amount',exact:true})).toBeFocused();await expect(section.getByRole('status')).toContainText('No deposit confirmation or financial action was submitted.');
});

test('supplied upward delta, insufficient float and cap detail never coerce the received draft',async({page})=>{
 await page.goto(`${url}/?deposit=upward`);const section=page.locator('#deposit-dialog-examples');
 for(const scenario of ['upward','insufficient','cap']){
  await page.evaluate(value=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{case:value}})),scenario);await section.getByRole('button',{name:'Review different amount',exact:true}).click();const dialog=page.getByRole('dialog'),amount=dialog.getByRole('textbox',{name:'Amount received',exact:true}),confirm=dialog.getByRole('button',{name:'Complete local deposit review',exact:true});
  await expect(amount).toHaveValue('1200.00');await expect(dialog).toHaveAccessibleDescription(new RegExp(`Credits 1,200.00 ETB; holds an additional 200.00 ETB from Available, currently ${scenario==='insufficient'?'100.00':'5,000.00'} ETB`));await dialog.getByRole('checkbox').check();
  if(scenario==='upward')await expect(confirm).toBeEnabled();else{
   await expect(confirm).toBeDisabled();await expect(amount).toHaveAttribute('aria-invalid','true');await expect(dialog.getByText('The original reserved amount remains unchanged in this rejected example.',{exact:true})).toBeVisible();
   if(scenario==='cap'){await expect(dialog.getByText('Supplied bound: 1,100.00 ETB',{exact:true})).toBeVisible();await expect(dialog.getByText('Supplied limit: fixture_confirmation_maximum',{exact:true})).toBeVisible();await expect(dialog.getByText(/Resets at/)).toContainText('2026');await expect(dialog.getByText(/If the higher amount was received/)).toBeVisible();}
   await confirm.dispatchEvent('click');await expect(dialog).toBeVisible();await expect(amount).toHaveValue('1200.00');await expect(section.getByRole('status')).toHaveText('');
  }
  await page.keyboard.press('Escape');for(const label of ['Review exact confirmation','Review different amount','Review payment not found'])await expect(section.getByRole('button',{name:label,exact:true})).toBeEnabled();await expect(section.getByText('1,000.00 ETB',{exact:true})).toBeVisible();
 }
});

test('payment-not-found note edits clear consent and review preserves recorded context',async({page})=>{
 await page.goto(`${url}/?deposit=downward`);const section=page.locator('#deposit-dialog-examples'),opener=section.getByRole('button',{name:'Review payment not found',exact:true});await opener.click();const dialog=page.getByRole('dialog'),note=dialog.getByRole('textbox',{name:'Optional note',exact:true}),confirm=dialog.getByRole('button',{name:'Complete local deposit review',exact:true});
 await expect(dialog).toHaveAccessibleDescription('The player will be notified; the payment reference stays recorded.');await dialog.getByRole('checkbox').check();await note.fill('Reviewed the account statement');await expect(note).toBeFocused();await expect(dialog.getByRole('checkbox')).not.toBeChecked();await expect(confirm).toBeDisabled();await dialog.getByRole('checkbox').check();await confirm.click();await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();await expect(section.getByRole('status')).toContainText('DP-LOCAL-DOWN');await expect(section.getByText('Payment submitted',{exact:true})).toBeVisible();
});

test('fresh projection and material copy require renewed consent; stale state keeps edited inputs',async({page})=>{
 await page.goto(`${url}/?deposit=downward`);const section=page.locator('#deposit-dialog-examples');await section.getByRole('button',{name:'Review different amount',exact:true}).click();const dialog=page.getByRole('dialog'),amount=dialog.getByRole('textbox',{name:'Amount received',exact:true});await dialog.getByRole('checkbox').check();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{copy:{heading:'Updated local gallery'}}})));await expect(dialog.getByRole('checkbox')).toBeChecked();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{copy:{downwardConsequence:'Supplied credit {confirmed}, supplied release {delta}.'}}})));await expect(dialog.getByRole('checkbox')).not.toBeChecked();await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(amount).toHaveValue('800.00');
 await amount.fill('900.00');await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{patch:{fresh:false,version:'2'}}})));await expect(amount).toHaveValue('900.00');await expect(dialog.getByRole('button',{name:'Complete local deposit review',exact:true})).toBeDisabled();await expect(dialog.getByText('Current information required',{exact:true})).toBeVisible();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{patch:{fresh:true,version:'3',confirmed:'900.00',delta:'100.00'}}})));await expect(amount).toHaveValue('900.00');await expect(dialog.getByRole('checkbox')).not.toBeChecked();await dialog.getByRole('checkbox').check();await expect(dialog.getByRole('button',{name:'Complete local deposit review',exact:true})).toBeEnabled();
});

test('legal terminal replacement closes review; awaiting detail alone may expire',async({page})=>{
 await page.goto(`${url}/?deposit=downward`);const section=page.locator('#deposit-dialog-examples');await section.getByRole('button',{name:'Review different amount',exact:true}).click();await page.getByRole('dialog').getByRole('checkbox').check();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{patch:{status:'PAYMENT_NOT_FOUND',version:'2'}}})));await expect(page.getByRole('dialog')).not.toBeVisible();await expect(section.getByRole('heading',{name:'Deposit dialog states',exact:true})).toBeFocused();await expect(section.getByRole('button')).toHaveCount(0);await expect(section.getByRole('status')).toHaveText('');await expect(section.getByText(/A terminal routed deposit is never reopened/)).toBeVisible();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{case:'awaiting'}})));await expect(section.getByRole('button')).toHaveCount(0);await expect(section.getByText('Only an awaiting-payment deposit can expire. Confirmation actions are unavailable.',{exact:true})).toBeVisible();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{patch:{status:'EXPIRED',version:'2'}}})));await expect(section.getByRole('button')).toHaveCount(0);await expect(section.getByText('Expired',{exact:true})).toHaveCount(2);await expect(section.getByText('DP-LOCAL-AWAITING',{exact:true})).toBeVisible();
});

for(const width of [390,800,1280])test(`deposit dialogs ${width}px support expanded copy, native focus and accessible recovery`,async({page},info)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto(`${url}/?deposit=cap&expanded`);const section=page.locator('#deposit-dialog-examples');
 for(const [kind,label] of [['custom','Review different amount'],['pnf','Review payment not found']]){
  const opener=section.getByRole('button',{name:twice(label),exact:true});await opener.click();const dialog=page.getByRole('dialog');await expect(dialog.getByRole('button',{name:twice('Cancel'),exact:true})).toBeFocused();await dialog.getByRole('textbox').fill(kind==='custom'?'1200.00':'Local optional note');
  expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);const audit=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(audit.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
  await dialog.screenshot({path:info.outputPath(`deposit-${kind}-${width}.png`)});
  for(let step=0;step<(kind==='custom'?3:2);step++)await page.keyboard.press('Tab');
  const cancel=dialog.getByRole('button',{name:twice('Cancel'),exact:true});await expect(cancel).toBeFocused();const box=await cancel.boundingBox();expect(box?.y).toBeGreaterThanOrEqual(0);expect((box?.y??0)+(box?.height??0)).toBeLessThanOrEqual(901);
  await dialog.screenshot({path:info.outputPath(`deposit-${kind}-actions-${width}.png`)});await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();
 }
});

test('invalid cap reset keeps the original deposit rejection readable',async({page})=>{
 await page.goto(url+'/?deposit=cap');
 const section=page.locator('#deposit-dialog-examples');
 await section.getByRole('button',{name:'Review different amount',exact:true}).click();
 const dialog=page.getByRole('dialog');
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{patch:{
  problem:{code:'CAP_EXCEEDED',bound:'1100.00',windowEndsAt:'2026-02-30T04:00:00Z'}
 }}})));
 await expect(dialog.getByText('Reset time unavailable',{exact:true})).toBeVisible();
 await expect(dialog).toContainText('1,100.00 ETB');
 await dialog.getByRole('checkbox').check();
 await expect(dialog.getByRole('button',{name:'Complete local deposit review'})).toBeDisabled();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-deposit-update',{detail:{case:'cap'}})));
 await expect(dialog.getByText(/^Resets at /)).toBeVisible();
 await expect(dialog.getByRole('checkbox')).not.toBeChecked();
});
