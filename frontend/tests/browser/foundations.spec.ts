import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {interactiveTargets,undersizedTargets} from './target-audit';
const widths=[390,800,1280];
for(const [index,app] of ['agent-portal','backoffice','saas-admin','iframe-checkout'].entries()){
 for(const width of widths){test(`${app} ${width}px: accessibility, parity and no storage`,async({page})=>{
   await page.setViewportSize({width:1280,height:900});const response=await page.goto(`http://127.0.0.1:${4310+index}`);
   expect(response?.headers()['content-security-policy']).toContain("frame-ancestors 'none'");
   if(app!=='iframe-checkout')expect(response?.headers()['x-frame-options']).toBe('DENY');
   // Compare the same full page of rows; virtual overscan varies with measured row height.
   if(app==='agent-portal')await page.locator('#large-collection').getByRole('radio',{name:'Paged view',exact:true}).check();
   if(app==='backoffice')await expect(page.getByRole('button',{name:'Next saved page',exact:true})).toBeVisible();
   const controlNames=()=>page.locator(interactiveTargets).evaluateAll(nodes=>nodes.map(n=>n.getAttribute('aria-label')||n.getAttribute('id')||n.textContent));
   const desktopControls=await controlNames();await page.setViewportSize({width,height:900});expect(await controlNames()).toEqual(desktopControls);
   await expect(page.locator('h1')).toBeVisible();
   const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
   expect(result.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
   expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
   expect(await page.evaluate(()=>({local:localStorage.length,session:sessionStorage.length}))).toEqual({local:0,session:0});
   expect(await undersizedTargets(page)).toEqual([]);
   await page.screenshot({path:`../delivery/ui/U00/screenshots/${app}-${width}.png`,fullPage:true});
   if(app==='agent-portal'){
    await page.getByRole('textbox',{name:'Amount (ETB)'}).fill('invalid');await page.getByRole('button',{name:'Check input format'}).click();
    const errorControls=await controlNames();await page.setViewportSize({width:1280,height:900});expect(await controlNames()).toEqual(errorControls);
    await page.setViewportSize({width,height:900});expect(await undersizedTargets(page)).toEqual([]);
   }
 });}
}
test('severe dialog: cancel first, trap, affirmation, Enter blocked, Escape and focus return',async({page})=>{
 await page.goto('http://127.0.0.1:4311');const invoker=page.getByRole('button',{name:'Review severe confirmation'});await invoker.click();
 const dialog=page.getByRole('dialog');await expect(dialog).toBeVisible();const cancel=dialog.getByRole('button',{name:'Cancel',exact:true});await expect(cancel).toBeFocused();
 await expect(dialog.getByRole('button',{name:'Review affirmation'})).toBeDisabled();
 await dialog.getByRole('checkbox').check();const confirm=dialog.getByRole('button',{name:'Review affirmation'});await confirm.focus();await page.keyboard.press('Enter');await expect(dialog).toBeVisible();
 await page.keyboard.press('Tab');await expect(dialog.getByRole('checkbox')).toBeFocused();
 await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(invoker).toBeFocused();
});
test('mobile severe sheet, 2x text, reduced motion, consequence and focus remain usable',async({page})=>{
 await page.setViewportSize({width:390,height:844});await page.emulateMedia({reducedMotion:'reduce'});await page.goto('http://127.0.0.1:4311');
 await page.evaluate(()=>{document.documentElement.style.fontSize='32px';});await page.getByRole('button',{name:'Review severe confirmation'}).click();const dialog=page.getByRole('dialog');
 expect((await dialog.boundingBox())?.width).toBe(390);await expect(dialog.getByRole('button',{name:'Cancel',exact:true})).toBeFocused();
 const confirm=dialog.getByRole('button',{name:'Review affirmation'});await expect(confirm).toHaveAttribute('aria-describedby',/.+/);
 const results=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(results.violations.filter(v=>v.impact==='critical'||v.impact==='serious')).toEqual([]);
 await confirm.scrollIntoViewIfNeeded();expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 await page.screenshot({path:'../delivery/ui/U00/screenshots/backoffice-severe-mobile-expanded-actions.png'});
 await dialog.evaluate(el=>{el.scrollTop=0;});await page.screenshot({path:'../delivery/ui/U00/screenshots/backoffice-severe-mobile-expanded-top.png'});
});
test('tabs keyboard, errors associated, revision pinned, recovery states and refresh announcement',async({page})=>{
 await page.goto('http://127.0.0.1:4310');await page.getByRole('textbox',{name:'Amount (ETB)'}).fill('not-a-number');await page.getByRole('button',{name:'Check input format'}).click();await expect(page.locator('#amount')).toHaveAttribute('aria-invalid','true');
 await page.getByRole('tab',{name:'Forms & validation'}).focus();await page.keyboard.press('ArrowRight');await expect(page.getByRole('tab',{name:'Status & history'})).toBeFocused();await expect(page.getByText('Viewing saved revision 1')).toBeVisible();await page.getByRole('button',{name:'View revision 2'}).click();await expect(page.getByText('Viewing saved revision 2')).toBeVisible();
 for(const value of ['loading','empty','stale','notfound','denied','ready']){await page.getByLabel('Review data state').selectOption(value);await expect(page.locator('#data-states').getByRole('button',{name:'Financial action unavailable'})).toBeDisabled();}
 await page.getByRole('button',{name:'Refresh fixture'}).click();await expect(page.getByText('Fixture refreshed. No server request was made.')).toBeVisible();
});
test('U0.04 visible uncertainty/MFA/conflict fixtures never show payment success or replay on refresh',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const phase=page.getByRole('status',{name:'Fixture intent phase'});
 await page.getByRole('button',{name:'Start fixture intent'}).click();await expect(phase).toHaveText('confirming');
 await page.getByRole('button',{name:'Submit fixture',exact:true}).click();await expect(phase).toHaveText('in-flight');
 await page.getByRole('button',{name:'Simulate response loss'}).click();await expect(phase).toHaveText('checking-result');
 await page.getByRole('button',{name:'Refresh fixture',exact:true}).click();await expect(phase).toHaveText('checking-result');
 await page.getByRole('button',{name:'Retry unchanged fixture'}).click();await page.getByRole('button',{name:'Simulate MFA requirement'}).click();await expect(phase).toHaveText('mfa-required');
 await page.getByRole('button',{name:'Simulate MFA continuation'}).click();await page.getByRole('button',{name:'Simulate version conflict'}).click();await expect(phase).toHaveText('conflict');
 await page.getByRole('button',{name:'Reconfirm refreshed fixture'}).click();await expect(phase).toHaveText('confirming');await page.getByRole('button',{name:'Purge fixture session'}).click();await expect(phase).toHaveText('idle');
});
