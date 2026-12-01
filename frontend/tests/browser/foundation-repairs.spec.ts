import {test,expect} from '@playwright/test';
import {undersizedTargets} from './target-audit';

for(const width of [390,800,1280]) {
 test(`F01 links and disclosures meet 44px in default and error states at ${width}px`,async({page},testInfo)=>{
  await page.setViewportSize({width,height:900});await page.goto('http://127.0.0.1:4310');
  const defaultState=await undersizedTargets(page);
  await page.getByRole('textbox',{name:'Amount (ETB)'}).fill('invalid');
  await page.getByRole('button',{name:'Check input format'}).click();
  const errorLink=page.getByRole('link',{name:'Use a decimal amount, for example 1000.00.'});
  await expect(errorLink).toBeVisible();const errorState=await undersizedTargets(page);
  await testInfo.attach('target-measurements',{body:JSON.stringify({width,defaultState,errorState},null,2),contentType:'application/json'});
  await errorLink.click();await expect(page.getByRole('textbox',{name:'Amount (ETB)'})).toBeFocused();
  const disclosure=page.locator('summary').filter({hasText:'Support details'});
  await disclosure.focus();await page.keyboard.press('Enter');await expect(page.locator('details').filter({has:disclosure})).toHaveAttribute('open','');
  await page.screenshot({path:testInfo.outputPath(`targets-${width}.png`),fullPage:true});
  expect({defaultState,errorState}).toEqual({defaultState:[],errorState:[]});
 });
}

for(const severe of [false,true]) {
 test(`F02 ${severe?'severe':'standard'} consent binds reviewed identity and survives an unchanged rerender`,async({page})=>{
  await page.goto(`http://127.0.0.1:4320/?severe=${severe}`);
  const opener=page.getByRole('button',{name:'Open confirmation'});await opener.click();
  const dialog=page.getByRole('dialog'),affirmation=dialog.getByRole('checkbox');
  const confirm=dialog.getByRole('button',{name:'Confirm current preview',exact:true}),cancel=dialog.getByRole('button',{name:'Cancel',exact:true});
  await expect(cancel).toBeFocused();await expect(confirm).toBeDisabled();
  await affirmation.check();await dialog.getByRole('button',{name:'Rerender unchanged preview'}).click();
  await expect(dialog.getByText('Rerenders: 1')).toBeVisible();await expect(affirmation).toBeChecked();await expect(confirm).toBeEnabled();
  await dialog.getByRole('button',{name:'Apply changed preview'}).click();
  await expect(dialog.getByText('200.00 ETB · Recipient B')).toBeVisible();await expect(affirmation).not.toBeChecked();await expect(confirm).toBeDisabled();
  await dialog.getByRole('button',{name:'Restore earlier preview'}).click();
  await expect(dialog.getByText('100.00 ETB · Recipient A')).toBeVisible();await expect(affirmation).not.toBeChecked();await expect(confirm).toBeDisabled();
  await affirmation.check();await dialog.getByRole('button',{name:'Apply worse consequence'}).click();
  await expect(dialog.getByText('Consequence revision: 1')).toBeVisible();await expect(affirmation).not.toBeChecked();await expect(confirm).toBeDisabled();
  await affirmation.check();await confirm.focus();
  if(severe){await page.keyboard.press('Enter');await expect(dialog).toBeVisible();await expect(page.getByRole('status')).toHaveText('Confirmations: 0');}
  await page.keyboard.press('Tab');await expect(dialog.getByRole('button',{name:'Rerender unchanged preview'})).toBeFocused();
  await page.keyboard.press('Shift+Tab');await expect(confirm).toBeFocused();
  await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();
  await opener.click();await expect(affirmation).not.toBeChecked();await expect(confirm).toBeDisabled();await expect(cancel).toBeFocused();
  await affirmation.check();await confirm.focus();await page.keyboard.press('Space');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();
  await expect(page.getByRole('status')).toHaveText('Confirmations: 1');
 });
}
