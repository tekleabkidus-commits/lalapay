import {test,expect} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';

test('large collection bounds mounted rows, jumps by keyboard and preserves focused off-screen rows',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const section=page.locator('#large-collection'),table=section.getByRole('table'),viewport=section.locator('.collection-viewport');
 await expect(table).toHaveAttribute('aria-rowcount','10001');expect(await table.getByRole('row').count()).toBeLessThan(40);
 await section.getByRole('textbox',{name:'Row in retained window'}).fill('1000');await page.keyboard.press('Enter');
 const last=table.locator('[data-row-key="example-1000"]');await expect(last).toBeFocused();await expect(last).toHaveAttribute('aria-rowindex','1001');
 await viewport.evaluate(element=>{element.scrollTop=0;});await expect(table.locator('[data-row-key="example-1"]')).toBeVisible();
 await expect(last).toBeFocused();expect(await table.getByRole('row').count()).toBeLessThan(40);
 await section.getByRole('button',{name:'Next retained window',exact:true}).dispatchEvent('click');
 await expect(viewport).toBeFocused();await expect(table.locator('[data-row-key="example-1000"]')).toHaveCount(0);
 await expect(table.locator('[data-row-key="example-1001"]')).toHaveAttribute('aria-rowindex','1002');
});

test('paged view exposes every loaded row through ordinary controls and keeps absolute positions',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const section=page.locator('#large-collection'),table=section.getByRole('table');
 await section.getByRole('radio',{name:'Paged view',exact:true}).check();await expect(table.getByRole('row')).toHaveCount(26);
 const next=section.getByRole('button',{name:'Next page',exact:true});await next.focus();await page.keyboard.press('Enter');
 await expect(next).toBeFocused();await expect(table.locator('[data-row-key="example-26"]')).toHaveAttribute('aria-rowindex','27');
 await section.getByRole('textbox',{name:'Row in retained window'}).fill('999');await page.keyboard.press('Enter');
 await expect(table.locator('[data-row-key="example-999"]')).toBeFocused();await page.keyboard.press('Tab');
 await expect(section.getByRole('button',{name:'Review EX-00999',exact:true})).toBeFocused();await page.keyboard.press('Enter');await expect(section.getByRole('status',{name:'Collection review result'})).toContainText('Opened local details for EX-00999');
 await expect(next).toBeDisabled();await expect(table.locator('[data-row-key="example-1000"]')).toHaveAttribute('aria-rowindex','1001');
});

test('collection filters replace supplied rows; unavailable states, unknown total and row errors stay explicit',async({page})=>{
 await page.goto('http://127.0.0.1:4310');const section=page.locator('#large-collection'),table=section.getByRole('table');
 await section.getByRole('button',{name:'Show unknown total'}).click();await expect(table).toHaveAttribute('aria-rowcount','-1');await expect(section.getByText(/total unknown/)).toBeVisible();
 const jump=section.getByRole('textbox',{name:'Row in retained window'});await jump.fill('1001');await page.keyboard.press('Enter');await expect(jump).toHaveAttribute('aria-invalid','true');await expect(jump).toHaveAccessibleDescription(/Enter a whole row number within the loaded window/);
 await section.getByRole('link',{name:'Enter a whole row number within the loaded window.'}).click();await expect(jump).toBeFocused();
 for(const state of ['loading','error','stale']){
  await section.getByLabel('Collection data state').selectOption(state);
  if(state==='loading'||state==='error')await expect(table.locator('[data-row-key]')).toHaveCount(0);
  else expect(await table.locator('[data-row-key]').count()).toBeGreaterThan(0);
  const axe=await new AxeBuilder({page}).include('#large-collection').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 }
 await section.getByRole('button',{name:'Refresh local collection'}).click();await expect(section.getByLabel('Collection data state')).toHaveValue('ready');
 await section.getByRole('textbox',{name:'Example reference filter'}).fill('EX-09999');await section.getByRole('button',{name:'Apply local filter'}).click();
 await expect(table.locator('[data-row-key]')).toHaveCount(1);await expect(table.locator('[data-row-key="example-9999"]')).toHaveAttribute('aria-rowindex','2');
 await section.getByRole('textbox',{name:'Example reference filter'}).fill('no matching reference');await section.getByRole('button',{name:'Apply local filter'}).click();
 await expect(section.getByText('No examples match this filter.',{exact:true})).toBeVisible();await expect(table.locator('[data-row-key]')).toHaveCount(0);
});

test('collection remeasures on resize and supports native keyboard scrolling without row overlap',async({page})=>{
 const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));
 await page.goto('http://127.0.0.1:4310');const section=page.locator('#large-collection'),viewport=section.locator('.collection-viewport');
 await section.getByRole('button',{name:'Expand example copy',exact:true}).click();
 for(const width of [1280,390,800]){
  await page.setViewportSize({width,height:900});await section.getByRole('textbox',{name:/Row in retained window/}).fill('77');await section.getByRole('button',{name:/Go to row/}).click();
  await expect(section.locator('[data-row-key="example-77"]')).toBeFocused();
  await expect.poll(async()=>section.locator('[data-row-key]').evaluateAll(rows=>rows.every((row,index)=>index===0||rows[index-1].getBoundingClientRect().bottom<=row.getBoundingClientRect().top+1))).toBe(true);
  await viewport.focus();const before=await viewport.evaluate(element=>element.scrollTop);await page.keyboard.press('PageDown');await expect.poll(async()=>viewport.evaluate(element=>element.scrollTop)).toBeGreaterThan(before);
 }
 expect(errors).toEqual([]);
});

for(const width of [390,800,1280])test(`large collection ${width}px: expanded variable rows, parity, keyboard, targets and axe`,async({page},testInfo)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto('http://127.0.0.1:4310');const section=page.locator('#large-collection');
 await section.getByRole('button',{name:'Expand example copy',exact:true}).click();
 await section.getByRole('textbox',{name:/Row in retained window/}).fill('7');await section.getByRole('button',{name:/Go to row/}).click();
 await expect(section.locator('[data-row-key="example-7"]')).toBeFocused();
 await expect.poll(async()=>section.locator('[data-row-key]').evaluateAll(rows=>rows.every((row,index)=>index===0||rows[index-1].getBoundingClientRect().bottom<=row.getBoundingClientRect().top+1))).toBe(true);
 expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 await expect(section.locator('[data-row-key="example-7"]').getByRole('button',{name:/Financial action unavailable/})).toBeDisabled();
 const axe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 expect(await page.locator('.skip-link').evaluate(element=>element.getBoundingClientRect().bottom)).toBeLessThan(0);
 await section.screenshot({path:testInfo.outputPath(`collection-${width}.png`)});
 await section.locator('.collection-viewport').screenshot({path:testInfo.outputPath(`collection-viewport-${width}.png`)});
});
