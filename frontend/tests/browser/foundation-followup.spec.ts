import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
test('U0.02 drawer and standard dialog keyboard closure return to their invokers',async({page})=>{
 await page.goto('http://127.0.0.1:4310');
 const drawerOpener=page.getByRole('button',{name:'Open notification drawer'});await drawerOpener.click();let dialog=page.getByRole('dialog');await expect(dialog).toBeVisible();
 const close=dialog.getByRole('button',{name:'Close',exact:true});await close.focus();await page.keyboard.press('Tab');await expect(close).toBeFocused();await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(drawerOpener).toBeFocused();
 const confirmOpener=page.getByRole('button',{name:'Review exact amount'});await confirmOpener.click();dialog=page.getByRole('dialog');await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(dialog.getByRole('button',{name:'Review confirmation',exact:true})).toBeDisabled();await dialog.getByRole('checkbox').check();await dialog.getByRole('button',{name:'Review confirmation',exact:true}).focus();await page.keyboard.press('Space');await expect(dialog).not.toBeVisible();await expect(confirmOpener).toBeFocused();await expect(page.getByText('Confirmation interaction reviewed. No payment was submitted.')).toBeVisible();
});
for(const [index,app] of ['agent-portal','backoffice','saas-admin','iframe-checkout'].entries()){
 test(`U0.02 2x literal-copy expansion ${app} narrow landscape parity`,async({page})=>{
  await page.setViewportSize({width:568,height:360});await page.emulateMedia({reducedMotion:'reduce'});await page.goto(`http://127.0.0.1:${4310+index}`);
  const controlsBefore=await page.locator('button:visible,input:visible,select:visible').count();
  await page.evaluate(()=>{const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const nodes:Text[]=[];while(walker.nextNode()){const n=walker.currentNode as Text;if(n.parentElement&&!['SCRIPT','STYLE','OPTION'].includes(n.parentElement.tagName)&&n.textContent?.trim())nodes.push(n);}for(const node of nodes)node.textContent=`${node.textContent} ${node.textContent}`;});
  expect(await page.locator('button:visible,input:visible,select:visible').count()).toBe(controlsBefore);
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  const results=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(results.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
  await page.screenshot({path:`../delivery/ui/U00/followup-002/screenshots/${app}-copy-expansion-landscape.png`,fullPage:true});
 });
}
