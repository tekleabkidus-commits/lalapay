import {test as base,expect,type Page} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
const url='http://127.0.0.1:4320';
const test=base.extend<{errors:void}>({errors:[async({page},use)=>{const errors:string[]=[],writes:string[]=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',e=>{if(e.type()==='error')errors.push(e.text());});page.on('request',r=>{if(!['GET','HEAD'].includes(r.method()))writes.push(r.method());});await page.route('**/favicon.ico',r=>r.fulfill({status:204}));await use();expect(errors).toEqual([]);expect(writes).toEqual([]);},{auto:true}]});
const update=(page:Page,detail:unknown)=>page.evaluate(detail=>window.dispatchEvent(new CustomEvent('fixture-tabs-update',{detail})),detail);
const tab=(page:Page,id:string)=>page.getByRole('tab',{name:`Section ${id}`,exact:true});
async function open(page:Page,query=''){await page.goto(`${url}/?tabs${query}`);return page.locator('#tabs-example');}
test('removing the selected focused tab selects first surviving tab and restores keyboard entry',async({page})=>{
 await open(page);await tab(page,'B').click();await update(page,{ids:['a','c']});await expect(tab(page,'A')).toHaveAttribute('aria-selected','true');await expect(tab(page,'A')).toBeFocused();await expect(page.getByText('Panel A',{exact:true})).toBeVisible();await expect(page.getByRole('tabpanel')).toHaveCount(1);await expect(page.getByLabel('Draft B',{exact:true})).toHaveCount(0);await page.keyboard.press('ArrowRight');await expect(tab(page,'C')).toBeFocused();await expect(tab(page,'C')).toHaveAttribute('aria-selected','true');
});
test('removing a focused selected-panel descendant returns focus to surviving tab',async({page})=>{
 await open(page);await tab(page,'B').click();await page.getByLabel('Draft B',{exact:true}).fill('Private local draft');await update(page,{ids:['c','a']});await expect(tab(page,'C')).toBeFocused();await expect(tab(page,'C')).toHaveAttribute('aria-selected','true');expect(await page.content()).not.toContain('Private local draft');await expect(page.getByLabel('Draft B',{exact:true})).toHaveCount(0);
});
test('restoring a removed old tab does not resurrect selection or its old draft',async({page})=>{
 await open(page);await tab(page,'B').click();await page.getByLabel('Draft B',{exact:true}).fill('Removed draft');await update(page,{ids:['a','c']});await expect(tab(page,'A')).toHaveAttribute('aria-selected','true');await update(page,{ids:['a','b','c']});await expect(tab(page,'A')).toHaveAttribute('aria-selected','true');await tab(page,'B').click();await expect(page.getByLabel('Draft B',{exact:true})).toHaveValue('Draft for b');
});
test('initially empty items gain a selected keyboard entry when populated without stealing outside focus',async({page})=>{
 await open(page,'&empty');await page.locator('#outside-after').focus();await update(page,{ids:['c','a']});await expect(tab(page,'C')).toHaveAttribute('aria-selected','true');await expect(tab(page,'C')).toHaveAttribute('tabindex','0');await expect(page.locator('#outside-after')).toBeFocused();await expect(page.getByText('Panel C',{exact:true})).toBeVisible();
});
test('removing every tab gives honest empty copy and focused recovery before sections return',async({page})=>{
 const section=await open(page);await tab(page,'B').click();await update(page,{ids:[]});await expect(section.getByRole('tablist')).toHaveCount(0);await expect(section.getByRole('status')).toHaveText('No sections available.');await expect(section.locator('.tabs')).toBeFocused();await update(page,{ids:['c','a']});await expect(tab(page,'C')).toBeFocused();await expect(tab(page,'C')).toHaveAttribute('aria-selected','true');
});
test('empty copy updates and default restoration retain the empty fallback focus',async({page})=>{
 const section=await open(page);await tab(page,'A').focus();await update(page,{ids:[],copy:{tabsEmpty:'Current empty section guidance'}});await expect(section.getByRole('status')).toHaveText('Current empty section guidance');await expect(section.locator('.tabs')).toBeFocused();await update(page,{copy:{}});await expect(section.getByRole('status')).toHaveText('No sections available.');await expect(section.locator('.tabs')).toBeFocused();
});
test('outside focus is retained when selected tab or all tabs disappear',async({page})=>{
 await open(page);await tab(page,'B').click();await page.locator('#outside-before').focus();await update(page,{ids:['c','a']});await expect(tab(page,'C')).toHaveAttribute('aria-selected','true');await expect(page.locator('#outside-before')).toBeFocused();await update(page,{ids:[]});await expect(page.locator('#outside-before')).toBeFocused();await update(page,{ids:['a']});await expect(page.locator('#outside-before')).toBeFocused();
});
test('reorder and equal parent renders retain selection draft and focused node with correct arrow order',async({page})=>{
 await open(page);await tab(page,'B').click();const field=page.getByLabel('Draft B',{exact:true});await field.fill('Still permitted draft');await update(page,{ids:['c','b','a']});await expect(field).toBeFocused();await expect(field).toHaveValue('Still permitted draft');await expect(tab(page,'B')).toHaveAttribute('aria-selected','true');await update(page,{});await expect(field).toHaveValue('Still permitted draft');await tab(page,'B').focus();await page.keyboard.press('ArrowRight');await expect(tab(page,'A')).toBeFocused();await page.keyboard.press('Home');await expect(tab(page,'C')).toBeFocused();await page.keyboard.press('End');await expect(tab(page,'A')).toBeFocused();
});
test('modified navigation keys leave selection and focus for browser or assistive technology',async({page})=>{
 await open(page);await tab(page,'B').focus();for(const key of ['Control+ArrowRight','Alt+ArrowLeft','Meta+Home','Control+End']){await page.keyboard.press(key);await expect(tab(page,'B')).toBeFocused();await expect(tab(page,'A')).toHaveAttribute('aria-selected','true');}
});
for(const width of [390,800,1280])test(`dynamic and empty tabs at ${width} preserve expanded labels keyboard targets and accessible semantics`,async({page},info)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});const section=await open(page,'&expanded');const b=page.getByRole('tab',{name:'Section B Section B',exact:true});await b.focus();await page.keyboard.press('Enter');await update(page,{ids:['a','c']});await expect(page.getByRole('tab',{name:'Section A Section A',exact:true})).toBeFocused();expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);let axe=await new AxeBuilder({page}).include('#tabs-example').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>['serious','critical'].includes(v.impact??''))).toEqual([]);await section.screenshot({path:info.outputPath(`tabs-${width}.png`)});await update(page,{ids:[]});await expect(section.getByRole('status')).toHaveText('No sections available. No sections available.');axe=await new AxeBuilder({page}).include('#tabs-example').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>['serious','critical'].includes(v.impact??''))).toEqual([]);await section.screenshot({path:info.outputPath(`empty-tabs-${width}.png`)});
});
