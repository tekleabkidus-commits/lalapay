import {test,expect,type Page} from '@playwright/test';
async function jump(page:Page,row:number){await page.getByRole('textbox',{name:'Row in retained window'}).fill(String(row));await page.getByRole('button',{name:'Go to row',exact:true}).click();await expect(page.locator(`[data-row-key="row-${row}"]`)).toBeFocused();}
async function inViewport(page:Page,row:number){return page.locator(`[data-row-key="row-${row}"]`).evaluate(element=>{const box=element.getBoundingClientRect(),view=element.closest('.collection-viewport')!.getBoundingClientRect();return box.bottom>view.top+1&&box.top<view.bottom-1;});}
test.beforeEach(async({page})=>{await page.goto('http://127.0.0.1:4320/?collection');});

test('paged window reset restores collection focus when the focused row stays in data but leaves the page',async({page})=>{
 await page.getByRole('radio',{name:'Paged view',exact:true}).check();await jump(page,100);await page.getByRole('button',{name:'Inspect row 100',exact:true}).focus();
 await page.getByRole('button',{name:'Replace retained window',exact:true}).dispatchEvent('click');await expect(page.locator('[data-row-key="row-1"]')).toBeVisible();await expect(page.locator('[data-row-key="row-100"]')).toHaveCount(0);await expect(page.locator('.collection-viewport')).toBeFocused();
});
test('paged window reset leaves an outside initiating control focused',async({page})=>{
 await page.getByRole('radio',{name:'Paged view',exact:true}).check();await jump(page,100);await page.getByRole('button',{name:'Inspect row 100',exact:true}).focus();
 const replace=page.getByRole('button',{name:'Replace retained window',exact:true});await replace.click();await expect(page.locator('[data-row-key="row-1"]')).toBeVisible();await expect(replace).toBeFocused();
});
test('a newer outside focus move cancels a pending jump instead of pulling focus back',async({page})=>{
 await page.getByRole('textbox',{name:'Row in retained window'}).fill('200');
 await page.evaluate(()=>{const input=document.querySelector<HTMLInputElement>('input[inputmode="numeric"]')!;input.closest('form')!.requestSubmit();Array.from(document.querySelectorAll<HTMLButtonElement>('button')).find(button=>button.textContent==='Replace retained window')!.focus();});
 const outside=page.getByRole('button',{name:'Replace retained window',exact:true});await expect(outside).toBeFocused();
 await page.evaluate(()=>new Promise<void>(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve())))));
 await expect(outside).toBeFocused();
});
for(const width of [390,1280])test(`collection ${width}px distant jumps keep the requested row visibly focused after height replacement`,async({page},info)=>{
 await page.setViewportSize({width,height:900});
 for(const row of [1,100,200,7]){await jump(page,row);await expect.poll(()=>inViewport(page,row)).toBe(true);expect(await page.locator('[data-row-key]').count()).toBeLessThan(40);}
 await page.getByRole('button',{name:'Replace window with different heights'}).click();
 for(const row of [100,200,1]){await jump(page,row);await expect.poll(()=>inViewport(page,row)).toBe(true);}
 await page.locator('.collection-viewport').screenshot({path:info.outputPath(`jump-first-${width}.png`)});
});
test('collection keeps a focused control mounted across scrolling and restores fallback on removal',async({page})=>{
 await jump(page,100);await page.getByRole('button',{name:'Inspect row 100',exact:true}).focus();await page.locator('.collection-viewport').evaluate(element=>{element.scrollTop=0;});await expect(page.getByRole('button',{name:'Inspect row 100',exact:true})).toBeFocused();
 await page.getByRole('button',{name:'Remove focused row 100',exact:true}).dispatchEvent('click');await expect(page.locator('.collection-viewport')).toBeFocused();await expect(page.locator('[data-row-key="row-100"]')).toHaveCount(0);
});
test('collection retains valid indices and nonoverlapping measured rows after height replacement',async({page})=>{
 await jump(page,100);await page.getByRole('button',{name:'Replace window with different heights'}).dispatchEvent('click');await jump(page,180);
 await expect.poll(async()=>page.locator('[data-row-key]').evaluateAll(rows=>rows.every((row,index)=>index===0||rows[index-1].getBoundingClientRect().bottom<=row.getBoundingClientRect().top+1))).toBe(true);await expect(page.locator('[data-row-key="row-180"]')).toHaveAttribute('aria-rowindex','181');await expect.poll(()=>inViewport(page,180)).toBe(true);
});
test('loading removes collection row controls and restores focus to the viewport',async({page})=>{
 await jump(page,100);await page.getByRole('button',{name:'Inspect row 100',exact:true}).focus();await page.getByRole('button',{name:'Toggle loading'}).dispatchEvent('click');await expect(page.locator('.collection-viewport')).toBeFocused();await expect(page.locator('[data-row-key]')).toHaveCount(0);await expect(page.getByRole('table')).toHaveAttribute('aria-busy','true');
});
