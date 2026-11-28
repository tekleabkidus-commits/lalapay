import {test,expect} from '@playwright/test';
const twice=(text:string)=>`${text} ${text}`;
const refreshMessage='Fixture refreshed. No server request was made.';
const reviewMessage='Confirmation interaction reviewed. No payment was submitted.';
const replaceCopy=async(page:import('@playwright/test').Page)=>page.evaluate(()=>window.dispatchEvent(new Event('fixture-copy-toggle')));
const notice=(page:import('@playwright/test').Page)=>page.locator('#main > p[role="status"]');
test('stored refresh notice follows caller copy/default fallback without resetting draft, revision or pending intent',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal');await expect(notice(page)).toHaveText('');await page.locator('#amount').fill('999.00');await page.getByRole('tab',{name:'Status & history',exact:true}).click();await page.getByRole('button',{name:'View revision 2',exact:true}).click();
 const gallery=page.locator('#interaction-standard');for(const label of ['Start fixture intent','Submit fixture','Simulate response loss'])await gallery.getByRole('button',{name:label,exact:true}).click();await page.getByRole('button',{name:'Refresh fixture',exact:true}).click();await expect(notice(page)).toHaveText(refreshMessage);
 await replaceCopy(page);await expect(notice(page)).toHaveText(twice(refreshMessage));await expect(page.locator('#amount')).toHaveValue('999.00');await expect(page.getByText(twice('Viewing saved revision 2'),{exact:true})).toBeVisible();await expect(gallery.getByRole('status',{name:twice('Fixture intent phase'),exact:true})).toHaveText(twice('checking-result'));await expect(page.getByRole('dialog')).toHaveCount(0);
 await replaceCopy(page);await expect(notice(page)).toHaveText(refreshMessage);await expect(page.locator('#amount')).toHaveValue('999.00');await expect(page.getByText('Viewing saved revision 2',{exact:true})).toBeVisible();await expect(gallery.getByRole('status',{name:'Fixture intent phase',exact:true})).toHaveText('checking-result');
});
test('stored local confirmation notice follows caller copy and defaults without reopening or repeating review',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal');await page.locator('#amount').fill('888.00');await page.getByRole('button',{name:'Review exact amount',exact:true}).click();const dialog=page.getByRole('dialog');await dialog.getByRole('checkbox').check();await dialog.getByRole('button',{name:'Review confirmation',exact:true}).click();await expect(notice(page)).toHaveText(reviewMessage);await expect(page.getByRole('button',{name:'Review exact amount',exact:true})).toBeFocused();
 await replaceCopy(page);await expect(notice(page)).toHaveText(twice(reviewMessage));await expect(page.getByRole('dialog')).toHaveCount(0);await expect(page.locator('#amount')).toHaveValue('888.00');await expect(page.getByRole('button',{name:twice('Review exact amount'),exact:true})).toBeFocused();
 await replaceCopy(page);await expect(notice(page)).toHaveText(reviewMessage);await expect(page.getByRole('dialog')).toHaveCount(0);await expect(page.getByRole('button',{name:'Review exact amount',exact:true})).toBeFocused();
});
test('latest notice replaces its predecessor and no notice is invented by a copy update',async({page})=>{
 await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal');await replaceCopy(page);await expect(notice(page)).toHaveText('');await page.getByRole('button',{name:twice('Refresh fixture'),exact:true}).click();await page.getByRole('button',{name:twice('Review exact amount'),exact:true}).click();const dialog=page.getByRole('dialog');await dialog.getByRole('checkbox').check();await dialog.getByRole('button',{name:twice('Review confirmation'),exact:true}).click();await expect(notice(page)).toHaveText(twice(reviewMessage));
 await page.getByRole('button',{name:twice('Refresh fixture'),exact:true}).click();await expect(notice(page)).toHaveText(twice(refreshMessage));await replaceCopy(page);await expect(notice(page)).toHaveText(refreshMessage);await expect(notice(page)).toHaveCount(1);
});
