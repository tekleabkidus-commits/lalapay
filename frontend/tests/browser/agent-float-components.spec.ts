import {test,expect,type Locator} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
async function openDetails(region:Locator) {
  for (const details of await region.locator('details').all())
    if (!await details.evaluate(e=>(e as HTMLDetailsElement).open)) await details.locator('summary').click();
}
for (const width of [320,1280]) test('Agent inspects own active float sources at '+width+'px',async({page})=>{
  const keyErrors:string[]=[];
  page.on('console',message=>{if (message.type()==='error' && /same key/.test(message.text())) keyErrors.push(message.text());});
  await page.setViewportSize({width,height:900});await page.goto('http://127.0.0.1:4310/');
  await page.getByRole('link',{name:'Float component details',exact:true}).click();
  const region=page.getByRole('region',{name:'Float component details',exact:true}),example=page.getByLabel('Float account example');
  await expect(region.locator('summary')).toHaveText(['Reserved deposits','Pending confirmation holds']);
  await openDetails(region);
  const exposure=region.getByRole('table',{name:'Active routing exposures'}),hold=region.getByRole('table',{name:'Active holds by source'});
  await expect(exposure.locator('tbody tr')).toHaveCount(2);
  await expect(exposure.getByRole('row',{name:/DP-FLOAT-ASSIGNED/})).toContainText('1,300.25 ETB');
  await expect(exposure.getByRole('row',{name:/DP-FLOAT-SECOND/})).toContainText('500.00 ETB');
  await expect(hold.getByRole('row',{name:/DP-FLOAT-CREDIT/})).toContainText('700.50 ETB');
  await expect(region.locator('time')).toHaveAttribute('datetime','2026-09-18T09:00:00Z');
  expect((await new AxeBuilder({page}).include('#float-components').analyze()).violations).toEqual([]);
  expect(await region.evaluate(el=>el.scrollWidth<=el.clientWidth+1)).toBe(true);
  await example.selectOption('replacement');await expect(region).toHaveCount(1);await openDetails(region);await expect(exposure.locator('tbody tr')).toHaveCount(1);
  await expect(region).not.toContainText('DP-FLOAT-SECOND');await expect(region.locator('time')).toHaveAttribute('datetime','2026-09-18T09:12:00Z');
  await example.selectOption('missingHold');await openDetails(region);await expect(exposure.locator('tbody tr')).toHaveCount(2);
  await expect(region).toContainText('Verified details are unavailable.');await expect(hold).toHaveCount(0);
  await expect(page.locator('#float-overview dd').last()).toHaveText('700.50 ETB');
  await example.selectOption('zero');await openDetails(region);await expect(region).toContainText('No active routing exposures.');
  await expect(region).toContainText('No active holds.');await expect(region.locator('table')).toHaveCount(0);
  await example.selectOption('manual');await openDetails(region);await expect(region).toContainText('No active routing exposures.');
  await expect(hold.getByRole('row',{name:/MD-01M2SWF8J0000000000000000A/})).toContainText('225.00 ETB');
  await expect(hold.getByRole('cell',{name:'Manual deposit',exact:true})).toBeVisible();
  await example.selectOption('stale');await openDetails(region);await expect(region.getByText('Stale',{exact:true})).toBeVisible();
  await expect(region.locator('time').last()).toHaveAttribute('datetime','2026-09-18T09:10:00Z');await expect(hold.locator('tbody tr')).toHaveCount(1);
  await example.selectOption('suspended');await openDetails(region);await expect(exposure.locator('tbody tr')).toHaveCount(2);
  for (const choice of ['switched','unavailable','revoked']) {await example.selectOption(choice);await expect(region.locator('details,time,table')).toHaveCount(0);}
  await expect(page.getByRole('link',{name:'Float component details',exact:true})).toHaveCount(0);expect(keyErrors).toEqual([]);
});
test('mounted component disclosures reject overwritten same-revision rows, late versions and revoked access',async({page})=>{
  await page.goto('http://127.0.0.1:4320/?appcopy=agent-portal&floatReads');
  const region=page.getByRole('region',{name:'Float component details',exact:true}),reserve=region.locator('details').first(),hold=region.locator('details').last();
  const send=(name:string,detail:object|null)=>page.evaluate(({name,detail})=>window.dispatchEvent(new CustomEvent(name,{detail})),{name,detail});
  const components=(detail:object|null)=>send('fixture-component-read',detail);
  await openDetails(region);await expect(reserve.locator('tbody tr')).toHaveCount(2);
  for(const update of [{reference:'DP-01M2SWF8J0000000000000000A'},{swap:true}]) {
    await components({example:'current',...update});await expect(reserve).toContainText('Verified details are unavailable.');await expect(hold.locator('tbody tr')).toHaveCount(1);
    await components({example:'current'});await expect(reserve.locator('tbody tr')).toHaveCount(2);
  }
  await components(null);await expect(region.locator('table,time')).toHaveCount(0);
  await send('fixture-float-read',{example:'replacement'});await components({example:'replacement'});await openDetails(region);
  await expect(reserve.locator('tbody tr')).toHaveCount(1);
  await components({example:'current'});await send('fixture-float-read',{example:'current'});await expect(region.locator('table,time')).toHaveCount(0);
  await send('fixture-float-read',{example:'revoked'});await expect(region).toContainText('Float account access unavailable.');
});
