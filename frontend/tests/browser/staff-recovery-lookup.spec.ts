import {expect,test} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const width of [320, 1280]) test(`staff reads later linked recovery at ${width}px`, async ({page,baseURL}) => {
  await page.setViewportSize({width,height:900});
  await page.goto(baseURL ?? 'http://127.0.0.1:4311/');
  await page.getByRole('link',{name:'Support lookup',exact:true}).click();
  const lookup = page.getByRole('region',{name:'Support lookup'});
  const input = lookup.getByRole('textbox',{name:'Transaction reference'});
  await input.fill('DP-LOCAL-CLOSED-51'); await input.press('Enter');
  const entries = lookup.getByRole('listitem');
  await expect(entries).toHaveCount(7);
  await expect(entries.nth(2)).toContainText('Routed deposit expired · DP-••••-51');
  await expect(entries.nth(2).locator('time')).toHaveAttribute('datetime','2026-09-10T10:15:00Z');
  await expect(entries.last()).toContainText('Manual deposit confirmed · MD-••••-81');
  await expect(entries.last().locator('time')).toHaveAttribute('datetime','2026-09-10T10:35:00Z');
  await expect(input).toHaveValue('');
  await expect(lookup).not.toContainText(/DP-LOCAL-|MD-LOCAL-|sample-player-51/);
  expect((await new AxeBuilder({page}).include('#support-lookup').analyze()).violations).toEqual([]);
  expect(await lookup.evaluate(el => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
  const sample = lookup.getByRole('combobox',{name:'Support lookup example'});
  await sample.selectOption('restricted');
  await expect(entries).toHaveCount(0);
  await input.fill('MD-LOCAL-RECOVERY-81'); await input.press('Enter');
  await expect(entries).toHaveCount(4);
  await expect(entries.first()).toContainText('MD-••••-81');
  await expect(lookup).not.toContainText('DP-••••-51');
  await lookup.getByRole('button',{name:'Open example timeline'}).click();
  await expect(entries).toHaveCount(3);
  await sample.selectOption('denied');
  await expect(lookup).toContainText('Support lookup unavailable.');
  await expect(entries).toHaveCount(0); await expect(input).toHaveCount(0);
});

for (const width of [320, 1280]) test(`exact staff lookup of payment-not-found at ${width}px`, async ({page,baseURL}) => {
  await page.setViewportSize({width,height:900});
  await page.goto(baseURL ?? 'http://127.0.0.1:4311/');
  await page.getByRole('link',{name:'Support lookup',exact:true}).click();
  const lookup = page.getByRole('region',{name:'Support lookup',exact:true});
  const query = lookup.getByRole('textbox',{name:'Transaction reference'});
  await query.fill('DP-LOCAL-CLOSED-52'); await query.press('Enter');
  const history = lookup.getByRole('listitem');
  await expect(history).toHaveCount(3);
  await expect(history.nth(0)).toContainText('Requested amount · 425.00 ETB');
  await expect(history.nth(1)).toContainText('Payment submitted · DP-••••-52');
  await expect(history.nth(2)).toContainText('Payment not found recorded · DP-••••-52');
  const times = await history.locator('time').evaluateAll(nodes => nodes.map(el => el.getAttribute('datetime')));
  expect(times).toEqual(['2026-09-10T09:50:00Z','2026-09-10T10:00:00Z','2026-09-10T10:06:00Z']);
  await expect(lookup).not.toContainText(/DP-LOCAL-|MD-••••|manual deposit|credited|payment window ended/i);
  const sample = lookup.getByRole('combobox',{name:'Support lookup example'});
  await sample.selectOption('notFound'); await expect(history).toHaveCount(0);
  await lookup.getByRole('button',{name:'Open example timeline'}).click(); await expect(history).toHaveCount(3);
  await query.fill('MD-LOCAL-RECOVERY-81'); await query.press('Enter'); await expect(lookup).toContainText('No matching timeline.');
  await sample.selectOption('denied'); await expect(query).toHaveCount(0); await expect(history).toHaveCount(0);
});

for (const width of [320,1280]) test(`adjusted confirmation remains a scoped masked lookup at ${width}px`, async ({page,baseURL})=>{
  await page.setViewportSize({width,height:900}); await page.goto(baseURL ?? 'http://127.0.0.1:4311/');
  await page.getByRole('link',{name:'Support lookup',exact:true}).click();
  const lookup=page.getByRole('region',{name:'Support lookup',exact:true});
  const sample=lookup.getByRole('combobox',{name:'Support lookup example'});
  for(const [scenario,masked,amount] of [['downward','DP-••••-42','500.00 ETB'],['upward','DP-••••-43','1,500.00 ETB']]){
    await sample.selectOption(scenario); await expect(lookup.getByRole('listitem')).toHaveCount(0);
    await lookup.getByRole('button',{name:'Open example timeline'}).click();
    const rows=lookup.getByRole('listitem'); await expect(rows).toHaveCount(3);
    await expect(rows.first()).toContainText('Requested amount · 1,000.00 ETB');
    await expect(rows.nth(1)).toContainText('Payment submitted');
    await expect(rows.last()).toContainText('Routed deposit confirmed · '+masked);
    await expect(rows.last()).toContainText('Credited amount · '+amount);
    expect(await rows.locator('time').evaluateAll(nodes=>nodes.map(el=>el.getAttribute('datetime')))).toEqual([
      '2026-09-10T09:51:00Z','2026-09-10T10:00:00Z','2026-09-10T10:05:00Z']);
    expect(await lookup.evaluate(el=>el.scrollWidth<=el.clientWidth+1)).toBe(true);
  }
  await sample.selectOption('stale'); await expect(lookup).toContainText('Support lookup unavailable.');
  await expect(lookup.getByRole('listitem')).toHaveCount(0); await expect(lookup).not.toContainText(/ETB|DP-••••/);
});
