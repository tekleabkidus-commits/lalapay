import {test as base,expect,type Page,type Locator} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
import {statementFixtures} from '../../apps/backoffice/src/statement-fixtures';
import {statementCopy} from '../../apps/backoffice/src/statement-copy';
const url='http://127.0.0.1:4320';
const test=base.extend<{clientErrors:void}>({clientErrors:[async({page},use)=>{const errors:string[]=[],writes:string[]=[];page.on('pageerror',error=>errors.push(error.message));page.on('console',message=>{if(message.type()==='error')errors.push(message.text());});page.on('request',request=>{if(!['GET','HEAD'].includes(request.method()))writes.push(request.method());});await page.route('**/favicon.ico',route=>route.fulfill({status:204}));await use();expect(errors).toEqual([]);expect(writes).toEqual([]);},{auto:true}]});
async function update(page:Page,detail:unknown){await page.evaluate(value=>window.dispatchEvent(new CustomEvent('fixture-statement-update',{detail:value})),detail);}
async function open(page:Page,scenario='final'){await page.goto(`${url}/?statement=${scenario}`);const section=page.locator('#statement-display-examples');await expect(section.getByText(statementCopy.loading,{exact:true})).toHaveCount(0);return section;}
const value=(section:Locator,label:string)=>section.locator('dt').filter({hasText:new RegExp(`^${label}$`)}).locator('xpath=following-sibling::dd[1]');
const next=(section:Locator)=>section.getByRole('button',{name:statementCopy.next,exact:true});
const previous=(section:Locator)=>section.getByRole('button',{name:statementCopy.previous,exact:true});
test('saved Final displays supplied whole totals historical basis and revision-pinned pages',async({page})=>{
 const section=await open(page);await expect(value(section,statementCopy.revision)).toHaveText('1');await expect(value(section,statementCopy.zone)).toHaveText('Africa/Addis_Ababa');await expect(value(section,statementCopy.window)).toHaveText('2026-09-07T21:00:00Z → 2026-09-08T21:00:00Z');await expect(value(section,statementCopy.basis)).toHaveText(statementCopy.basisText);
 for(const [label,amount] of [[statementCopy.rows,'5'],[statementCopy.requested,'10,000.00 ETB'],[statementCopy.confirmed,'8,000.00 ETB'],[statementCopy.cancelled,'2,000.00 ETB'],[statementCopy.finalized,'6,000.00 ETB'],[statementCopy.unfinalized,'2,000.00 ETB']])await expect(value(section,label)).toHaveText(amount);
 await expect(section.getByRole('row')).toHaveCount(4);await expect(previous(section)).toBeDisabled();await next(section).click();await expect(section.getByRole('status')).toHaveText('Page 2 of 2');await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toContainText('Not finalized');await expect(section.getByRole('row',{name:/WD-LOCAL-05/})).toContainText('Not applicable');await expect(next(section)).toBeDisabled();await previous(section).click();await expect(section.getByRole('status')).toHaveText('Page 1 of 2');
 for(const label of [statementCopy.download,statementCopy.refresh])await expect(section.getByRole('button',{name:label,exact:true})).toBeDisabled();await expect(section).not.toContainText(/tenant-local|staff-local|session-local|lineage-local/);await expect(page).not.toHaveTitle(/tenant-local|staff-local|session-local/);
});
test('Open preview stays provisional after browser time advances and Closing has unavailable values',async({page})=>{
 await page.clock.install({time:new Date('2026-09-09T02:00:00Z')});const section=await open(page,'open');await expect(section.getByText(statementCopy.provisional,{exact:true})).toBeVisible();await expect(section.getByRole('row')).toHaveCount(6);await page.clock.fastForward(86400000);await expect(section.getByText(statementCopy.openState,{exact:true})).toBeVisible();await expect(section.getByText(statementCopy.finalState,{exact:true})).toHaveCount(0);
 await update(page,{case:'closing'});await expect(section.getByText(statementCopy.closingBody,{exact:true})).toBeVisible();await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();await expect(section.locator('.statement-totals')).toHaveCount(0);await expect(section.getByText(statementCopy.noActivity,{exact:true})).toHaveCount(0);await expect(section.getByRole('button',{name:/force.*final/i})).toHaveCount(0);await expect(section.getByRole('button',{name:statementCopy.supportCase,exact:true})).toBeDisabled();await expect(section.getByText(statementCopy.supportGate,{exact:true})).toBeVisible();
});
test('Unavailable data differs from an admitted empty Final with supplied zero amounts',async({page})=>{
 const section=await open(page,'unavailable');await expect(section.getByText(statementCopy.unavailableBody,{exact:true})).toBeVisible();await expect(section.locator('.statement-totals')).toHaveCount(0);await expect(section.getByText(statementCopy.noActivity,{exact:true})).toHaveCount(0);
 await update(page,{case:'zero'});await expect(section.getByText(statementCopy.noActivity,{exact:true})).toBeVisible();await expect(value(section,statementCopy.rows)).toHaveText('0');await expect(value(section,statementCopy.confirmed)).toHaveText('0.00 ETB');await expect(section.getByRole('table')).toHaveCount(0);await expect(section.getByText(statementCopy.finalState,{exact:true})).toBeVisible();
});
test('new correction announces both revisions without replacing the selected old page or adding money',async({page})=>{
 const section=await open(page);await next(section).click();await update(page,{case:'corrected'});await expect(section.getByText(statementCopy.correctionTitle,{exact:true})).toBeVisible();await expect(section.getByRole('status')).toHaveText('Page 2 of 2');await expect(value(section,statementCopy.revision)).toHaveText('1');await expect(value(section,statementCopy.finalized)).toHaveText('6,000.00 ETB');await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toContainText('Not finalized');await expect(section.getByRole('button',{name:'View revision 1',exact:true})).toHaveAttribute('aria-pressed','true');
 await section.getByRole('button',{name:'View revision 2',exact:true}).click();await expect(section.getByRole('status')).toHaveText('Page 1 of 2');await expect(value(section,statementCopy.revision)).toHaveText('2');await expect(value(section,statementCopy.finalized)).toHaveText('8,000.00 ETB');await expect(value(section,statementCopy.confirmed)).toHaveText('8,000.00 ETB');await expect(section.getByText('Supersedes revision 1',{exact:true})).toBeVisible();await next(section).click();await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toContainText('Finalized');
 await section.getByRole('button',{name:'View revision 1',exact:true}).click();await next(section).click();await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toContainText('Not finalized');await expect(value(section,statementCopy.confirmed)).toHaveText('8,000.00 ETB');
});
test('same revision replacement cannot rewrite saved totals rows or historical metadata',async({page})=>{
 const section=await open(page);await next(section).click();await update(page,{patch:{currency:'USD',timeZone:'UTC',windowFrom:'2026-09-01T00:00:00Z',pages:statementFixtures.final.pages.map(p=>({...p,publishedAt:'2026-10-01T00:00:00Z',totals:{...p.totals,confirmed:'99999.00'},rows:p.rows.map(r=>({...r,reference:'REPLACEMENT',confirmed:'99999.00'}))}))}});
 await expect(value(section,statementCopy.confirmed)).toHaveText('8,000.00 ETB');await expect(value(section,statementCopy.zone)).toHaveText('Africa/Addis_Ababa');await expect(value(section,statementCopy.window)).toContainText('2026-09-07T21:00:00Z');await expect(section.locator('time')).toHaveAttribute('datetime','2026-09-09T00:15:00Z');await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toBeVisible();await expect(section).not.toContainText('REPLACEMENT');
});
test('missing selected page stays unavailable within its revision and Previous restores saved page one',async({page})=>{
 const section=await open(page,'missingPage');await next(section).click();await expect(section.getByText(statementCopy.pageUnavailable,{exact:true})).toBeVisible();await expect(section.getByRole('table')).toHaveCount(0);await expect(value(section,statementCopy.revision)).toHaveText('1');await expect(value(section,statementCopy.rows)).toHaveText('5');await expect(next(section)).toBeDisabled();await previous(section).click();await expect(section.getByRole('status')).toHaveText('Page 1 of 2');await expect(section.getByRole('row',{name:/WD-LOCAL-01/})).toBeVisible();
});
test('removed access clears saved data and focus while restored scope starts a new cache',async({page})=>{
 const section=await open(page,'corrected');await section.getByRole('button',{name:'View revision 2',exact:true}).click();await next(section).click();await update(page,{patch:{scope:'removed'}});await expect(section.getByText(statementCopy.removedBody,{exact:true})).toBeVisible();await expect(section.getByRole('heading',{name:statementCopy.heading,exact:true})).toBeFocused();await expect(section.getByRole('table')).toHaveCount(0);await expect(section.getByRole('button')).toHaveCount(0);
 await update(page,{case:'zero'});await expect(section.getByText(statementCopy.noActivity,{exact:true})).toBeVisible();await expect(section.getByRole('button',{name:/View revision/})).toHaveCount(0);await expect(value(section,statementCopy.revision)).toHaveText('1');await expect(value(section,statementCopy.confirmed)).toHaveText('0.00 ETB');
});
for(const field of ['identity','day','lineage','reportKind'] as const)test(`changed ${field} discards retained revisions and old rows`,async({page})=>{
 const section=await open(page,'corrected');await section.getByRole('button',{name:'View revision 2',exact:true}).click();const patch=field==='identity'?{identity:{...statementFixtures.final.identity,sessionInstance:'new-local-session'}}:field==='day'?{day:'2026-09-07'}:field==='lineage'?{lineage:'new-local-lineage'}:{reportKind:'new-local-report'};
 await update(page,{patch:{...patch,pages:[],notice:null,initialRevision:null,publication:'UNAVAILABLE'}});await expect(section.getByRole('table')).toHaveCount(0);await expect(section.getByRole('button',{name:/View revision/})).toHaveCount(0);await expect(section.getByRole('heading',{name:statementCopy.heading,exact:true})).toBeFocused();await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();
});
test('stale API loss and correction pending keep the old Final readable without queued actions',async({page})=>{
 const section=await open(page);await next(section).click();await update(page,{patch:{fresh:false,reachable:false,publication:'UNAVAILABLE',pages:[],correctionPending:true}});for(const text of [statementCopy.staleBody,statementCopy.offlineBody,statementCopy.pendingBody,statementCopy.unavailableBody])await expect(section.getByText(text,{exact:true})).toBeVisible();await expect(section.getByText(statementCopy.finalState,{exact:true})).toBeVisible();await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toBeVisible();await previous(section).click();await expect(section.getByRole('status')).toHaveText('Page 1 of 2');await update(page,{patch:{fresh:true,reachable:true,publication:'FINAL',correctionPending:false}});await expect(section.getByText(statementCopy.offlineBody,{exact:true})).toHaveCount(0);await expect(value(section,statementCopy.confirmed)).toHaveText('8,000.00 ETB');
});
test('incomplete Final page is unavailable and never creates zero values or activity',async({page})=>{
 const section=await open(page,'unavailable');await update(page,{patch:{publication:'FINAL',initialRevision:1,pages:[{...statementFixtures.final.pages[0],totals:null}]}});await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();await expect(section.getByText(statementCopy.noActivity,{exact:true})).toHaveCount(0);await expect(section.locator('.statement-totals')).toHaveCount(0);await expect(section.getByRole('table')).toHaveCount(0);await expect(section.getByText(statementCopy.finalState,{exact:true})).toHaveCount(0);
});
test('incomplete previews and unavailable-state preview payloads never render made-up zero data',async({page})=>{
 const section=await open(page,'closing');for(const preview of [{...statementFixtures.open.preview,totals:null},{...statementFixtures.open.preview,rows:[{...statementFixtures.final.pages[0].rows[0],confirmed:null}]}]){await update(page,{patch:{publication:'OPEN',preview}});await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();await expect(section.locator('.statement-totals')).toHaveCount(0);await expect(section.getByRole('table')).toHaveCount(0);}
 await update(page,{patch:{publication:'UNAVAILABLE',preview:statementFixtures.open.preview}});await expect(section.locator('.statement-totals')).toHaveCount(0);await expect(section.getByRole('table')).toHaveCount(0);await expect(section.getByText(statementCopy.noActivity,{exact:true})).toHaveCount(0);
});
test('current copy and default restoration translate selected saved data without changing revision or page',async({page})=>{
 const section=await open(page,'corrected');await section.getByRole('button',{name:'View revision 2',exact:true}).click();await next(section).click();await update(page,{copy:{heading:'Current statement examples',page:'Current page {page} of {pages}',correctionReason:'Current correction evidence wording.',finalized:'Current finalized amount'}});await expect(section.getByRole('heading',{name:'Current statement examples',exact:true})).toBeVisible();await expect(section.getByRole('status')).toHaveText('Current page 2 of 2');await expect(value(section,'Current finalized amount')).toHaveText('8,000.00 ETB');await expect(section.getByText('Current correction evidence wording.',{exact:true}).first()).toBeVisible();await expect(value(section,statementCopy.revision)).toHaveText('2');
 await update(page,{copy:{}});await expect(section.getByRole('status')).toHaveText('Page 2 of 2');await expect(value(section,statementCopy.revision)).toHaveText('2');await expect(value(section,statementCopy.finalized)).toHaveText('8,000.00 ETB');await update(page,{copy:{openBody:'Unused Open wording'}});await expect(section.getByRole('status')).toHaveText('Page 2 of 2');
});
for(const width of [390,800,1280])test(`statement expanded copy at ${width} keeps keyboard pages targets and accessibility`,async({page},info)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto(`${url}/?statement=corrected&expanded`);const section=page.locator('#statement-display-examples'),second=section.getByRole('button',{name:'View revision 2 View revision 2',exact:true});await second.focus();await page.keyboard.press('Enter');await expect(section.getByRole('status')).toHaveText('Page 1 of 2 Page 1 of 2');const nextPage=section.getByRole('button',{name:`${statementCopy.next} ${statementCopy.next}`,exact:true});await nextPage.focus();await page.keyboard.press('Enter');await expect(section.getByRole('status')).toHaveText('Page 2 of 2 Page 2 of 2');const previousPage=section.getByRole('button',{name:`${statementCopy.previous} ${statementCopy.previous}`,exact:true});await previousPage.focus();await page.keyboard.press('Enter');await expect(section.getByRole('status')).toHaveText('Page 1 of 2 Page 1 of 2');
 expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);const result=await new AxeBuilder({page}).include('#statement-display-examples').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(result.violations.filter(v=>['serious','critical'].includes(v.impact??''))).toEqual([]);await section.screenshot({path:info.outputPath(`statement-${width}.png`)});
});
test('historical time rejects invalid Final periods and publication dates',async({page})=>{
 const section=await open(page,'unavailable');
 for(const [index,patch] of [
  {day:'2026-02-30'},
  {windowTo:statementFixtures.final.windowFrom},
  {windowFrom:'2026-09-08T20:59:59.000009Z',windowTo:'2026-09-08T20:59:59.000008Z'},
  {timeZone:'+03:00'},
  {windowTo:'2026-09-09T00:15:00.000001Z'},
  {pages:statementFixtures.final.pages.map(p=>({...p,publishedAt:'2026-02-30T00:00:00Z'}))}
 ].entries()){
  await update(page,{case:'final',patch:{...patch,lineage:'invalid-period-'+index}});
  await expect(section.getByText(statementCopy.unavailableState,{exact:true}).first()).toBeVisible();
  await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();
  await expect(section.locator('.statement-totals,table,time')).toHaveCount(0);
 }
});
test('historical time preserves supplied short long and submillisecond periods',async({page})=>{
 const section=await open(page,'unavailable');
 for(const [day,from,to] of [
  ['2026-03-08','2026-03-08T05:00:00Z','2026-03-09T04:00:00Z'],
  ['2026-11-01','2026-11-01T04:00:00Z','2026-11-02T05:00:00Z'],
  ['2026-11-02','2026-11-02T05:00:00.000008Z','2026-11-02T05:00:00.000009Z']
 ]){
  const publishedAt=to;
  await update(page,{case:'final',patch:{day,timeZone:'America/New_York',windowFrom:from,windowTo:to,pages:statementFixtures.final.pages.map(p=>({...p,publishedAt}))}});
  await expect(value(section,statementCopy.window)).toHaveText(from+' → '+to);
  await expect(section.locator('time')).toHaveAttribute('datetime',publishedAt);
  await expect(value(section,statementCopy.confirmed)).toHaveText('8,000.00 ETB');
 }
});
test('historical time gates provisional data and contradictory publication states',async({page})=>{
 const section=await open(page,'unavailable');
 for(const publication of ['OPEN','CLOSING','UNAVAILABLE']){
  await update(page,{case:'final',patch:{publication,timeZone:'',preview:statementFixtures.open.preview,lineage:'contradiction-'+publication}});
  await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();
  await expect(value(section,statementCopy.zone)).toHaveCount(0);
  await expect(section.locator('.statement-totals,table,time')).toHaveCount(0);
  await update(page,{patch:{timeZone:'UTC'}});
  await expect(value(section,statementCopy.zone)).toHaveText('UTC');
  await expect(section.locator('time')).toHaveCount(0);
  await expect(section.getByText(statementCopy.finalState,{exact:true})).toHaveCount(0);
  if(publication!=='UNAVAILABLE')await expect(section.getByText(statementCopy.provisional,{exact:true})).toBeVisible();
 }
});
test('historical time rejects inconsistent late pages and admits a matching retry',async({page})=>{
 const section=await open(page,'missingPage');
 await next(section).click();
 const continuation=statementFixtures.final.pages[1];
 for(const [index,patch] of [
  {timeZone:'UTC'}, {windowFrom:'2026-09-07T21:00:00.000001Z'},
  {pages:[{...continuation,publishedAt:'2026-09-09T00:15:00.000001Z'}]}
 ].entries()){
  const heading='Historical statement '+index;
  await update(page,{case:'final',patch:{pages:[continuation],...patch},copy:{heading}});
  await expect(section.getByRole('heading',{name:heading})).toBeVisible();
  await expect(section.getByText(statementCopy.pageUnavailable,{exact:true})).toBeVisible();
  await expect(section.getByRole('table')).toHaveCount(0);
 }
 await update(page,{case:'final',patch:{pages:[{...continuation,publishedAt:'2026-09-09T00:15:00.000000Z'}]}});
 await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toBeVisible();
 await expect(value(section,statementCopy.zone)).toHaveText('Africa/Addis_Ababa');
});

test('withdrawal rows and whole totals reject contradictory supplied outcomes and money',async({page})=>{
 const section=await open(page,'unavailable');
 const root=statementFixtures.final.pages[0],confirmed=root.rows[0],cancelled=statementFixtures.final.pages[1].rows[1];
 const invalid=[
  {rows:[{...confirmed,providerFinality:null}]},
  {rows:[{...cancelled,providerFinality:'FINALIZED'}]},
  {rows:[{...cancelled,providerFinality:'NONE'}]},
  {rows:[{...confirmed,confirmed:'1999.99'}]},
  {rows:[{...cancelled,confirmed:'0.01'}]},
  {rows:[{...confirmed,requested:'2000.0',confirmed:'2000.0'}]},
  {rows:[{...confirmed,requested:'00000000000002000.00',confirmed:'00000000000002000.00'}]},
  {totals:{...root.totals,providerFinalized:'6000.000'}},
  {totals:{...root.totals,confirmed:'0.00'}},
  {totals:{...root.totals,providerFinalized:'0.00'}},
  {totals:{...root.totals,providerUnfinalized:'00.00'}},
  {totals:{...root.totals,providerUnfinalized:'8000.00'}},
  {totals:{...root.totals,cancelled:'-2000.00'}}
 ];
 for(const [index,changes] of invalid.entries()){
  const heading='Invalid withdrawal statement '+index;
  await update(page,{case:'final',patch:{lineage:'bad-withdrawal-'+index,pages:[{...root,...changes}]},copy:{heading}});
  await expect(section.getByRole('heading',{name:heading})).toBeVisible();
  await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();
  await expect(section.locator('.statement-totals,table,time')).toHaveCount(0);
  await update(page,{case:'open',patch:{preview:{...statementFixtures.open.preview,...changes}}});
  await expect(section.getByText(statementCopy.openState,{exact:true})).toBeVisible();
  await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();
  await expect(section.locator('.statement-totals,table')).toHaveCount(0);
 }
 await update(page,{case:'final',patch:{currency:'USD',lineage:'not-enabled-for-v1'}});
 await expect(section.getByText(statementCopy.unavailableState,{exact:true}).first()).toBeVisible();
 await expect(section.locator('.statement-totals,table')).toHaveCount(0);
});

test('zero activity requires every supplied whole amount to be zero',async({page})=>{
 const section=await open(page,'unavailable'),empty=statementFixtures.zero.pages[0];
 for(const field of ['requested','confirmed','cancelled','providerFinalized','providerUnfinalized']){
  const bad={...empty,totals:{...empty.totals,[field]:'0.01'}};
  await update(page,{case:'zero',patch:{lineage:'contradictory-zero-'+field,pages:[bad]},copy:{heading:field}});
  await expect(section.getByRole('heading',{name:field,exact:true})).toBeVisible();
  await expect(section.getByText(statementCopy.noPreview,{exact:true})).toBeVisible();
  await expect(section.getByText(statementCopy.noActivity,{exact:true})).toHaveCount(0);
  await update(page,{case:'closing',patch:{preview:bad}});
  await expect(section.getByText(statementCopy.closingBody,{exact:true})).toBeVisible();
  await expect(section.locator('.statement-totals,table')).toHaveCount(0);
 }
 await update(page,{case:'zero',patch:{pages:[{...empty,totals:{...empty.totals,providerUnfinalized:'000.00'}}]}});
 await expect(section.getByText(statementCopy.noActivity,{exact:true})).toBeVisible();
 await expect(value(section,statementCopy.unfinalized)).toHaveText('0.00 ETB');
});

test('valid padded withdrawal amounts survive a contradictory continuation and admit its valid retry',async({page})=>{
 const section=await open(page,'missingPage'),continuation=statementFixtures.final.pages[1];
 await next(section).click();
 await update(page,{patch:{pages:[{...continuation,rows:[{...continuation.rows[1],providerFinality:'FINALIZED'}]}]}});
 await expect(section.getByText(statementCopy.pageUnavailable,{exact:true})).toBeVisible();
 await expect(section.getByRole('table')).toHaveCount(0);
 await expect(value(section,statementCopy.confirmed)).toHaveText('8,000.00 ETB');
 await update(page,{patch:{pages:[{...continuation,rows:[
  {...continuation.rows[0],requested:'0000000000002000.00'},
  {...continuation.rows[1],confirmed:'000.00'}
 ]}]}});
 await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toContainText('Not finalized');
 await expect(section.getByRole('row',{name:/WD-LOCAL-05/})).toContainText('Not applicable');
 await expect(section.getByRole('row',{name:/WD-LOCAL-04/})).toContainText('2,000.00 ETB');
});
