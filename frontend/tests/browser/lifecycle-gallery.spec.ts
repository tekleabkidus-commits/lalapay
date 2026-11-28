import {test,expect,type Page} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
const observations=new WeakMap<Page,{errors:string[];writes:string[]}>();
test.beforeEach(async({page})=>{const o={errors:[] as string[],writes:[] as string[]};observations.set(page,o);page.on('pageerror',e=>o.errors.push(e.message));page.on('console',m=>{if(m.type()==='error')o.errors.push(m.text());});page.on('request',r=>{if(!['GET','HEAD'].includes(r.method()))o.writes.push(`${r.method()} ${r.url()}`);});});
test.afterEach(async({page},info)=>{await info.attach('lifecycle-observations',{body:JSON.stringify(observations.get(page)),contentType:'application/json'});});
async function open(page:Page,width:number){await page.setViewportSize({width,height:900});await page.goto('http://127.0.0.1:4320/?lifecycle');await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();await page.getByText('Review lifecycle and cache states',{exact:true}).click();return page.locator('#lifecycle-fixture');}
async function clean(page:Page){expect(observations.get(page)).toEqual({errors:[],writes:[]});expect(await page.evaluate(()=>({local:Object.keys(localStorage),session:Object.keys(sessionStorage)}))).toEqual({local:[],session:[]});expect(await page.title()).not.toMatch(/Draft fixture|1000|00000000-/);expect(page.url()).not.toMatch(/Draft|1000|00000000-/);expect(await page.locator('body').innerText()).not.toMatch(/00000000-|resource_version|idempotencyKey|sessionInstance/);}
for(const width of [390,800,1280]){
  test(`lifecycle ${width}px unchanged recovery MFA conflict and explicit reconfirmation`,async({page})=>{
    const panel=await open(page,width),phase=page.getByRole('status',{name:'Fixture intent phase'});
    await page.getByRole('textbox',{name:'Unsubmitted fixture reference'}).fill('Edited fixture');
    await page.getByRole('button',{name:'Submit fixture',exact:true}).click();await expect(phase).toHaveText('in-flight');await expect(page.getByRole('button',{name:'Start fixture intent',exact:true})).toBeDisabled();
    await page.getByRole('button',{name:'Simulate response loss'}).click();await page.getByRole('button',{name:'Simulate API loss'}).click();await expect(page.getByRole('button',{name:'Retry unchanged fixture'})).toBeDisabled();await expect(panel.getByText('Last saved fixture is stale')).toBeVisible();
    await page.getByRole('button',{name:'Refetch lifecycle fixture'}).click();await expect(phase).toHaveText('checking-result');
    await page.getByRole('button',{name:'Retry unchanged fixture'}).click();await page.getByRole('button',{name:'Simulate MFA requirement'}).click();await expect(phase).toHaveText('mfa-required');
    await page.getByRole('button',{name:'Simulate MFA continuation'}).click();await page.getByRole('button',{name:'Simulate version conflict'}).click();await expect(phase).toHaveText('conflict');await expect(page.getByRole('button',{name:'Submit fixture',exact:true})).toBeDisabled();
    await page.getByRole('button',{name:'Refetch lifecycle fixture'}).click();await expect(phase).toHaveText('conflict');await page.getByRole('button',{name:'Reconfirm refreshed fixture'}).click();await expect(phase).toHaveText('confirming');await expect(panel.getByRole('textbox')).toHaveValue('Refreshed fixture');
    await expect(panel.getByText('Fixture result confirmed. No financial action occurred.')).toHaveCount(0);await clean(page);
  });
  test(`lifecycle ${width}px authority changes purge rendered draft record statement and pending update`,async({page})=>{
    const panel=await open(page,width),phase=page.getByRole('status',{name:'Fixture intent phase'});
    for(const kind of ['session','tenant','subject','logout']){
      if(kind!=='session')await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();
      await page.getByRole('textbox',{name:'Unsubmitted fixture reference'}).fill('Sensitive synthetic draft');
      await page.getByRole('button',{name:'Simulate a revision notice'}).click();await page.getByRole('button',{name:'Queue a fixture invalidation'}).click();
      await expect(panel.getByText('Saved fixture row',{exact:true})).toBeVisible();await expect(panel.getByText('A separate newer revision is available. The pinned row has not changed.')).toBeVisible();
      await page.getByLabel('Fixture authority change').selectOption(kind);await page.getByRole('button',{name:'Apply fixture authority change'}).click();
      await expect(phase).toHaveText('idle');await expect(panel.getByRole('textbox')).toHaveValue('');await expect(panel.getByRole('textbox')).toBeDisabled();await expect(panel.getByText('Saved fixture row',{exact:true})).toHaveCount(0);await expect(panel.getByText('Saved record — first view',{exact:true})).toHaveCount(0);await expect(panel.getByText('A separate newer revision is available. The pinned row has not changed.')).toHaveCount(0);await expect(panel.getByText('No pending fixture update.')).toBeVisible();await expect(panel.getByRole('button',{name:'Retry unchanged fixture'})).toBeDisabled();
    }
    await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();await page.getByRole('button',{name:'Submit fixture',exact:true}).click();await page.getByRole('button',{name:'Simulate MFA requirement'}).click();await page.getByRole('button',{name:'Purge fixture session'}).click();await expect(phase).toHaveText('idle');await expect(page.getByRole('button',{name:'Simulate MFA continuation'})).toBeDisabled();await clean(page);
  });
  test(`lifecycle ${width}px debounced polite summaries refresh outcome and purge cancel pending speech`,async({page})=>{
    const panel=await open(page,width),summary=panel.getByRole('status',{name:'Fixture update summary'}),refresh=panel.getByRole('status',{name:'Fixture refresh outcome'});
    await page.clock.install();await page.clock.pauseAt(new Date());
    await page.getByRole('button',{name:'Queue a fixture invalidation'}).click();await page.getByRole('button',{name:'Queue a fixture invalidation'}).click();
    await expect(summary).toHaveText('');await expect(summary).toHaveAttribute('aria-live','polite');await page.clock.runFor(299);await expect(summary).toHaveText('');await page.clock.runFor(1);await expect(summary).toHaveText('2 fixture updates need reconciliation. Saved values have not changed.');
    await page.getByRole('button',{name:'Refetch lifecycle fixture'}).click();await expect(refresh).toHaveText('Fixture refresh 1 completed. No intent was submitted.');await expect(page.getByRole('status',{name:'Fixture intent phase'})).toHaveText('confirming');
    await page.getByRole('button',{name:'Reconcile fixture invalidations'}).click();await expect(summary).toHaveText('');await expect(refresh).toHaveText('Fixture refresh 2 completed. No intent was submitted.');
    await page.getByRole('button',{name:'Queue a fixture invalidation'}).click();await page.getByRole('button',{name:'Purge fixture session'}).click();await page.clock.runFor(500);await expect(summary).toHaveText('');await expect(refresh).toHaveText('');await clean(page);
  });
  test(`lifecycle ${width}px empty validation terminal pinned content and expanded keyboard layout`,async({page},info)=>{
    const panel=await open(page,width),phase=page.getByRole('status',{name:'Fixture intent phase'});
    await panel.getByRole('textbox').fill(' ');await expect(panel.getByRole('textbox')).toHaveAttribute('aria-invalid','true');await page.getByRole('button',{name:'Submit fixture',exact:true}).click();await expect(phase).toHaveText('confirming');await expect(panel.getByRole('alert').filter({hasText:'Review the fixture reference before submitting.'})).toBeVisible();await panel.getByRole('link',{name:'Enter a reference for this fixture.'}).click();await expect(panel.getByRole('textbox')).toBeFocused();await panel.getByRole('textbox').fill('Checked fixture');await expect(panel.getByRole('link',{name:'Enter a reference for this fixture.'})).toHaveCount(0);
    await page.getByRole('button',{name:'Simulate a revision notice'}).click();await expect(panel.getByText('Viewing saved fixture revision 1')).toBeVisible();await expect(panel.getByText('Saved fixture row',{exact:true})).toBeVisible();await page.getByRole('button',{name:'Open separate fixture revision'}).click();await expect(panel.getByText('Viewing saved fixture revision 2')).toBeVisible();await expect(panel.getByText('Separate revised fixture row')).toBeVisible();
    await page.getByRole('button',{name:'Cancel unsubmitted fixture'}).click();await expect(phase).toHaveText('terminal');await expect(panel.getByText('Unsubmitted fixture draft discarded.')).toBeVisible();
    await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();await page.getByRole('button',{name:'Submit fixture',exact:true}).click();await page.getByRole('button',{name:'Simulate definitive rejection'}).click();await expect(panel.getByText('Fixture intent rejected. Review a new attempt separately.')).toBeVisible();
    await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();await page.getByRole('button',{name:'Submit fixture',exact:true}).click();await page.getByRole('button',{name:'Simulate verified final fixture result'}).click();await expect(panel.getByText('Fixture result confirmed. No financial action occurred.')).toBeVisible();
    await page.getByRole('button',{name:'Load true empty fixture'}).click();await expect(panel.getByText('No matching fixture records')).toBeVisible();await expect(panel.getByText('1,000.00 ETB',{exact:true})).toHaveCount(0);
    await page.getByRole('button',{name:'Simulate safe not-found'}).click();await expect(panel.getByText('Fixture record unavailable',{exact:true})).toBeVisible();await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();await page.getByRole('button',{name:'Simulate permission removal'}).click();await expect(panel.getByText('Fixture access removed')).toBeVisible();
    await page.getByRole('button',{name:'Start fixture intent',exact:true}).click();await page.emulateMedia({reducedMotion:'reduce'});await page.getByRole('button',{name:'Toggle expanded lifecycle copy'}).click();
    await panel.locator('summary').focus();await page.keyboard.press('Enter');await expect(panel.getByRole('textbox')).not.toBeVisible();await page.keyboard.press('Enter');await expect(panel.getByRole('textbox')).toBeVisible();await page.keyboard.press('Tab');await expect(panel.getByRole('textbox')).toBeFocused();
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBe(true);expect((await new AxeBuilder({page}).include('#lifecycle-fixture').analyze()).violations.filter(v=>['serious','critical'].includes(v.impact??''))).toEqual([]);
    expect(await undersizedTargets(page)).toEqual([]);await panel.screenshot({path:info.outputPath(`lifecycle-${width}-expanded.png`)});await clean(page);
  });
}
