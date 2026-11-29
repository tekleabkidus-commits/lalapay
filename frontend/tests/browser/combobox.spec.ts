import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
test.use({hasTouch:true});

test('combobox filters and commits only explicit enabled choices; Escape and Tab retain prior selection',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const combo=page.getByRole('combobox',{name:'Review topic'}),selection=page.getByRole('status',{name:'Review topic'});
 const topics=page.getByRole('listbox',{name:'Review topic',exact:true});
 await combo.focus();await expect(combo).toHaveValue('Deposits');await page.keyboard.press('ArrowDown');await expect(topics.getByRole('option',{name:'Deposits',exact:true})).toHaveAttribute('aria-selected','true');
 await page.keyboard.press('ArrowDown');await expect(topics.getByRole('option',{name:'Withdrawals',exact:true})).toHaveAttribute('aria-selected','true');await expect(selection).toHaveText('Selected topic: Deposits');
 await combo.dispatchEvent('keydown',{key:'Enter',isComposing:true});await expect(combo).toHaveAttribute('aria-expanded','true');await expect(selection).toHaveText('Selected topic: Deposits');
 await page.keyboard.press('Enter');await expect(combo).toHaveValue('Withdrawals');await expect(combo).toHaveAttribute('aria-expanded','false');await expect(combo).toBeFocused();await expect(selection).toHaveText('Selected topic: Withdrawals');
 await combo.fill('no matching topic');await expect(page.getByText('No matching topics',{exact:true})).toBeVisible();await page.keyboard.press('Enter');await expect(selection).toHaveText('Selected topic: Withdrawals');
 const emptyAxe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(emptyAxe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await page.keyboard.press('Escape');await expect(combo).toHaveValue('Withdrawals');await expect(combo).toHaveAttribute('aria-expanded','false');
 await combo.fill('sta');await page.keyboard.press('ArrowDown');await expect(topics.getByRole('option',{name:'Statements',exact:true})).toHaveAttribute('aria-selected','true');
 await page.keyboard.press('Tab');await expect(page.getByRole('button',{name:'Continue component review'})).toBeFocused();await expect(combo).toHaveValue('Withdrawals');await expect(selection).toHaveText('Selected topic: Withdrawals');
});

test('combobox preserves text editing, supports pointer selection and never selects a disabled option',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const combo=page.getByRole('combobox',{name:'Review topic'});
 const topics=page.getByRole('listbox',{name:'Review topic',exact:true});
 await combo.fill('sta');await page.keyboard.press('Home');expect(await combo.evaluate(el=>(el as HTMLInputElement).selectionStart)).toBe(0);await page.keyboard.press('End');expect(await combo.evaluate(el=>(el as HTMLInputElement).selectionStart)).toBe(3);
 await page.keyboard.press('ArrowDown');await page.keyboard.press('Home');await expect(combo).not.toHaveAttribute('aria-activedescendant',/.+/);expect(await combo.evaluate(el=>(el as HTMLInputElement).selectionStart)).toBe(0);
 await page.keyboard.press('ArrowDown');await page.keyboard.press('Enter');await expect(combo).toHaveValue('Statements');
 await page.getByRole('button',{name:'Show review topics'}).click();const unavailable=topics.getByRole('option',{name:'Transfers · unavailable example'});await expect(unavailable).toHaveAttribute('aria-disabled','true');await unavailable.click({force:true});await expect(combo).toHaveValue('Statements');await expect(combo).toBeFocused();
 await topics.getByRole('option',{name:'Deposits',exact:true}).click();await expect(combo).toHaveValue('Deposits');await expect(combo).toHaveAttribute('aria-expanded','false');await expect(combo).toBeFocused();
});

test('combobox loading, disabled, external selection and associated errors remain explicit',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const combo=page.getByRole('combobox',{name:'Review topic'});
 await page.getByRole('button',{name:'Show loading example'}).click();await combo.focus();await page.keyboard.press('ArrowDown');await expect(page.getByText('Loading topics…',{exact:true})).toBeVisible();await expect(page.locator('#searchable-choice').getByRole('option')).toHaveCount(0);await page.keyboard.press('Enter');await expect(combo).toHaveValue('Deposits');
 const loadingAxe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(loadingAxe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await page.getByRole('button',{name:'Show loaded example'}).click();await combo.fill('dep');
 // A synthetic parent prop update without blur: ordinary clicking would mask stale local query state.
 await page.getByRole('button',{name:'Set selection to Statements'}).dispatchEvent('click');await expect(combo).toHaveValue('Statements');await expect(combo).toHaveAttribute('aria-expanded','false');await expect(combo).toBeFocused();
 await page.getByRole('button',{name:'Disable example field'}).click();await expect(combo).toBeDisabled();await expect(page.getByRole('button',{name:'Show review topics'})).toBeDisabled();
 await page.getByRole('button',{name:'Enable example field'}).click();await page.getByRole('button',{name:'Show field error'}).click();await expect(combo).toHaveAttribute('aria-invalid','true');await expect(combo).toHaveAccessibleDescription(/Choose an available review topic/);
});

for(const width of [390,800,1280])test(`combobox ${width}px: touch, target sizes, 2x copy, motion and axe`,async({page},testInfo)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto('http://127.0.0.1:4310');
 await page.getByRole('button',{name:'Show review topics'}).tap();
 const topics=page.getByRole('listbox',{name:'Review topic',exact:true});
 const options=topics.getByRole('option');expect(await options.count()).toBe(4);expect(await undersizedTargets(page)).toEqual([]);
 await topics.getByRole('option',{name:'Statements',exact:true}).tap();await expect(page.getByRole('combobox',{name:'Review topic'})).toHaveValue('Statements');
 await page.getByRole('button',{name:'Show review topics'}).tap();
 await page.locator('#searchable-choice').evaluate(el=>{const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const nodes:Text[]=[];while(walker.nextNode())nodes.push(walker.currentNode as Text);for(const node of nodes)if(node.textContent?.trim())node.textContent=`${node.textContent} ${node.textContent}`;});
 expect(await options.count()).toBe(4);expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 const axe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await page.locator('#searchable-choice').screenshot({path:testInfo.outputPath(`combobox-${width}.png`)});
});

test('combobox popup Escape closes before its containing drawer; next Escape returns to invoker',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?combobox');const opener=page.getByRole('button',{name:'Open choice drawer'});await opener.click();const dialog=page.getByRole('dialog'),combo=dialog.getByRole('combobox',{name:'Example choice'});
 await combo.focus();await page.keyboard.press('ArrowDown');await page.keyboard.press('ArrowDown');await expect(dialog.getByRole('listbox',{name:'Example choice',exact:true}).getByRole('option',{name:'Example B'})).toHaveAttribute('aria-selected','true');
 await page.keyboard.press('Escape');await expect(combo).toHaveAttribute('aria-expanded','false');await expect(dialog).toBeVisible();await expect(combo).toHaveValue('Example A');await expect(combo).toBeFocused();
 await page.keyboard.press('Escape');await expect(dialog).not.toBeVisible();await expect(opener).toBeFocused();
});
