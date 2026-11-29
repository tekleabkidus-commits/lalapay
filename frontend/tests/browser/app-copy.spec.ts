import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {interactiveTargets,undersizedTargets} from './target-audit';
const doubled=(text:string)=>`${text} ${text}`;
for(const app of ['backoffice','saas-admin','iframe-checkout'])for(const width of [390,800,1280])test(`existing ${app} copy ${width}px: real 2x packs preserve states and controls`,async({page},testInfo)=>{
 await page.setViewportSize({width:1280,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto(`http://127.0.0.1:4320/?appcopy=${app}&expanded`);
 if(app==='backoffice'){
  await expect(page.getByRole('button',{name:'Next saved page',exact:true})).toBeVisible();
  await expect(page.getByRole('textbox',{name:doubled('Transaction reference'),exact:true})).toBeVisible();
  await expect(page.getByRole('combobox',{name:doubled('Support lookup example'),exact:true})).toBeVisible();
 }
 const controls=()=>page.locator(interactiveTargets).evaluateAll(nodes=>nodes.map(n=>n.getAttribute('aria-label')||n.textContent));
 const desktop=await controls();await page.setViewportSize({width,height:900});expect(await controls()).toEqual(desktop);
 const title=app==='backoffice'?'Consequences before confirmation':app==='saas-admin'?'Availability is part of the number':'Your payment, clearly explained';await expect(page.getByRole('heading',{level:1})).toHaveText(doubled(title));
 if(app==='backoffice'){
  await page.getByRole('button',{name:doubled('Use compact rows'),exact:true}).click();await expect(page.locator('#history')).toHaveAttribute('data-density','compact');
  const opener=page.getByRole('button',{name:doubled('Review severe confirmation'),exact:true});await opener.click();const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:doubled('Review affirmation'),exact:true});
  await expect(dialog.getByRole('button',{name:doubled('Cancel'),exact:true})).toBeFocused();await expect(confirm).toHaveAccessibleDescription(doubled('This resolves the selected obligation as written off. It does not recover money, change float or unblock the agent.'));await dialog.getByRole('checkbox').check();await confirm.focus();await page.keyboard.press('Enter');await expect(dialog).toBeVisible();
  expect(await dialog.evaluate(el=>el.scrollWidth<=el.clientWidth)).toBe(true);const dialogAxe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(dialogAxe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);await dialog.screenshot({path:testInfo.outputPath(`backoffice-expanded-dialog-${width}.png`)});
  await page.keyboard.press('Escape');await expect(opener).toBeFocused();
 }else if(app==='saas-admin'){
  const portfolio=page.getByRole('region',{name:doubled('Business performance'),exact:true});
  await expect(portfolio.getByRole('combobox',{name:doubled('Portfolio example')})).toBeVisible();
  await expect(portfolio.getByRole('heading',{name:doubled('Onboarded tenants'),exact:true})).toBeVisible();
  const example=portfolio.getByRole('combobox',{name:doubled('Portfolio example')});
  await example.selectOption('statementCorrected');
  await expect(portfolio.getByRole('heading',{name:doubled('Withdrawal statement revisions')})).toBeVisible();
  await portfolio.getByRole('combobox',{name:doubled('Statement revision')}).selectOption('1');
  await expect(portfolio.getByText(doubled('Historical publication'),{exact:true})).toBeVisible();
  await example.selectOption('current');
  await portfolio.getByRole('tab',{name:doubled('Attention'),exact:true}).click();
  await expect(portfolio.getByRole('heading',{name:doubled('Last production request'),exact:true})).toBeVisible();
  await portfolio.getByRole('tab',{name:doubled('Commercial performance')}).click();
  await expect(portfolio.getByRole('heading',{name:doubled('Monthly recurring revenue'),exact:true})).toBeVisible();
  await page.getByRole('button',{name:doubled('Refresh fixture'),exact:true}).click();await expect(page.getByRole('status')).toHaveText(doubled('Fixture reviewed. No data source was queried.'));
  await expect(page.locator('.metric-value').nth(0)).toHaveText(doubled('Not configured'));await expect(page.locator('.metric-value').nth(1)).toHaveText('0.00 ETB');await expect(page.locator('.metric-value').nth(2)).toHaveText('1,000.00 ETB');
 }else{
  const select=page.getByRole('combobox',{name:doubled('Review session state')});for(const state of ['expired','offline','notfound','loading']){await select.selectOption(state);await expect(page.getByRole('button',{name:doubled('Continue'),exact:true})).toBeDisabled();}
  await select.selectOption('expired');await expect(page.getByText(doubled('Return to the site to start a fresh authorized session. A payment already submitted can continue to be processed.'),{exact:true})).toBeVisible();
 }
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);expect(await undersizedTargets(page)).toEqual([]);
 const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(result.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await page.screenshot({path:testInfo.outputPath(`${app}-expanded-${width}.png`),fullPage:true});
});
test('changed caller consequence copy resets the open review and preserves density through default fallback',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?appcopy=backoffice');await page.getByRole('button',{name:'Use compact rows',exact:true}).click();await page.getByRole('button',{name:'Review severe confirmation',exact:true}).click();let dialog=page.getByRole('dialog');await dialog.getByRole('checkbox').check();
 await page.evaluate(()=>window.dispatchEvent(new Event('fixture-copy-toggle')));dialog=page.getByRole('dialog');await expect(dialog.getByRole('checkbox')).not.toBeChecked();await expect(dialog.getByRole('button',{name:doubled('Review affirmation'),exact:true})).toBeDisabled();await expect(dialog.getByRole('button',{name:doubled('Cancel'),exact:true})).toBeFocused();await expect(page.locator('#history')).toHaveAttribute('data-density','compact');
 await page.keyboard.press('Escape');await expect(page.getByRole('button',{name:doubled('Review severe confirmation'),exact:true})).toBeFocused();await page.evaluate(()=>window.dispatchEvent(new Event('fixture-copy-toggle')));await expect(page.getByRole('heading',{level:1})).toHaveText('Consequences before confirmation');await expect(page.locator('#history')).toHaveAttribute('data-density','compact');
});
