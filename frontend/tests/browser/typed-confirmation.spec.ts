import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

test('typed confirmation needs exact text and checkbox; severe Enter never confirms',async({page})=>{
 await page.goto('http://127.0.0.1:4311');const section=page.locator('#typed-confirmations'),opener=section.getByRole('button',{name:'Block example'});await opener.click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local review'}),input=dialog.getByRole('textbox');
 await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(confirm).toBeDisabled();await dialog.getByRole('checkbox').check();await expect(confirm).toBeDisabled();
 await input.fill('review');await expect(input).toHaveAttribute('aria-invalid','true');await expect(confirm).toBeDisabled();await input.fill('REVIEW');await expect(confirm).toBeEnabled();
 await confirm.focus();await page.keyboard.press('Enter');await expect(dialog).toBeVisible();await expect(section.getByRole('status')).toHaveText('');await page.keyboard.press('Space');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();await expect(section.getByRole('status')).toContainText('No financial or administrative action was submitted.');
});

test('typed and checkbox consent reset on changed context/challenge and reopen, but survive ordinary rerender',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?typed');const opener=page.getByRole('button',{name:'Open typed confirmation'});await opener.click();const dialog=page.getByRole('dialog'),input=dialog.getByRole('textbox'),checkbox=dialog.getByRole('checkbox'),confirm=dialog.getByRole('button',{name:'Confirm local review'});
 await input.fill('REVIEW');await checkbox.check();await dialog.getByRole('button',{name:'Rerender unchanged context'}).click();await expect(input).toHaveValue('REVIEW');await expect(checkbox).toBeChecked();await expect(confirm).toBeEnabled();
 await dialog.getByRole('button',{name:'Change reviewed context'}).click();await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(input).toHaveValue('');await expect(checkbox).not.toBeChecked();await expect(confirm).toBeDisabled();
 await input.fill('REVIEW');await checkbox.check();await dialog.getByRole('button',{name:'Change challenge'}).click();await expect(input).toHaveValue('');await expect(checkbox).not.toBeChecked();await expect(confirm).toBeDisabled();await expect(input).toHaveAccessibleDescription('Type ARCHIVE exactly.');
 await input.fill('ARCHIVE');await checkbox.check();await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();await opener.click();await expect(input).toHaveValue('');await expect(checkbox).not.toBeChecked();
});

test('external restriction and busy state prevent confirmation without erasing unchanged review',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?typed');await page.getByRole('button',{name:'Open typed confirmation'}).click();const dialog=page.getByRole('dialog'),input=dialog.getByRole('textbox'),checkbox=dialog.getByRole('checkbox'),confirm=dialog.getByRole('button',{name:'Confirm local review'});
 await input.fill('REVIEW');await checkbox.check();await dialog.getByRole('button',{name:'Toggle confirmation restriction'}).click();await expect(confirm).toBeDisabled();await confirm.dispatchEvent('click');await expect(page.getByRole('status')).toHaveText('Confirmations: 0');
 await dialog.getByRole('button',{name:'Toggle confirmation restriction'}).click();await expect(confirm).toBeEnabled();await dialog.getByRole('button',{name:'Toggle busy'}).click();await expect(input).toBeDisabled();await expect(checkbox).toBeDisabled();await expect(dialog.getByRole('button',{name:'Checking result…',exact:true})).toBeDisabled();
 await dialog.getByRole('button',{name:'Toggle busy'}).click();await expect(input).toHaveValue('REVIEW');await expect(checkbox).toBeChecked();await expect(confirm).toBeEnabled();
});

test('shared copy pack updates built-in labels and interpolation without declaring a tenant language',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?typed');await page.getByRole('button',{name:'Toggle expanded component copy'}).click();
 await expect(page.getByText('Not configured Not configured',{exact:true})).toBeVisible();await expect(page.getByText('Unavailable Unavailable',{exact:true})).toBeVisible();await expect(page.getByText('Stale Stale',{exact:true})).toBeVisible();await expect(page.getByText('Upload complete · scan pending Upload complete · scan pending',{exact:true})).toBeVisible();
 await expect(page.getByRole('button',{name:'View revision 1 View revision 1',exact:true})).toBeVisible();await page.getByRole('button',{name:'Open copy drawer'}).click();await page.getByRole('dialog').getByRole('button',{name:'Close Close',exact:true}).click();await expect(page.getByRole('dialog')).not.toBeVisible();
 await page.getByRole('button',{name:'Open typed confirmation'}).click();await expect(page.getByText('Escape cancels. Use Space to activate a focused button; Enter will not confirm. Escape cancels. Use Space to activate a focused button; Enter will not confirm.',{exact:true})).toBeVisible();
});

for(const width of [390,800,1280])test(`typed confirmation ${width}px: all classes, keyboard targets, sheets and axe`,async({page},testInfo)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto('http://127.0.0.1:4311');
 for(const kind of ['Block','Reversal','Emergency']){
  const opener=page.locator('#typed-confirmations').getByRole('button',{name:`${kind} example`});await opener.click();const dialog=page.getByRole('dialog');await expect(dialog).toBeVisible();expect(await undersizedTargets(page)).toEqual([]);
  await dialog.getByRole('textbox').fill('REVIEW');await dialog.getByRole('checkbox').check();await expect(dialog.getByRole('button',{name:'Complete local review'})).toHaveAccessibleDescription(/Reviewing this local example/);
  const axe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
  if(width<640){const box=await dialog.boundingBox();expect(box?.width).toBe(width);expect(box?.height).toBe(900);}
  await dialog.screenshot({path:testInfo.outputPath(`typed-${kind}-${width}.png`)});await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();
 }
});
