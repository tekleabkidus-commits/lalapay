import {test as base,expect,type Page} from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import {undersizedTargets} from './target-audit';
const url='http://127.0.0.1:4320';
const test=base.extend<{observations:void}>({observations:[async({page},use,info)=>{const errors:string[]=[],writes:string[]=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',e=>{if(e.type()==='error')errors.push(e.text());});page.on('request',r=>{if(!['GET','HEAD'].includes(r.method()))writes.push(r.method());});await use();await info.attach('observations',{body:JSON.stringify({errors,writes}),contentType:'application/json'});expect(errors).toEqual([]);expect(writes).toEqual([]);},{auto:true}]});
const update=(page:Page,detail:unknown)=>page.evaluate(detail=>window.dispatchEvent(new CustomEvent('fixture-metric-update',{detail})),detail);
async function open(page:Page,width:number,expanded=false){await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});await page.goto(`${url}/?metric${expanded?'&expanded':''}`);await expect(page.getByRole('heading',{name:'Retained metric context'})).toBeVisible();return page.locator('#metric-example');}
for(const width of [390,800,1280]){
 test(`stale metric at ${width} withholds a number without nonblank observation context`,async({page})=>{
  const section=await open(page,width);await expect(section.locator('.metric-value')).toHaveText('1,234.50 ETB');await page.locator('#metric-outside').focus();
  for(const asOf of [undefined,null,'','   ','\t\n',42,false,{},[]]){await update(page,{asOf});await expect(section.locator('.metric-value')).toHaveText('Unavailable');await expect(section.locator('.badge')).toHaveCount(0);await expect(section).not.toContainText('1,234.50 ETB');await expect(page.locator('#metric-outside')).toBeFocused();}
  await update(page,{asOf:'Restored caller observation context'});await expect(section.locator('.metric-value')).toHaveText('1,234.50 ETB');await expect(section.getByText('Restored caller observation context',{exact:true})).toBeVisible();await expect(section.getByText('Stale',{exact:true})).toBeVisible();
 });
 test(`metric at ${width} preserves zero and source availability through transitions`,async({page})=>{
  const section=await open(page,width);await update(page,{state:'AVAILABLE',amount:'0.00',asOf:null});await expect(section.locator('.metric-value')).toHaveText('0.00 ETB');await expect(section.locator('.badge')).toHaveCount(0);
  for(const [state,label] of [['NOT_CONFIGURED','Not configured'],['UNAVAILABLE','Unavailable'],['UNKNOWN','Unavailable']]){await update(page,{state,amount:'1234.50'});await expect(section.locator('.metric-value')).toHaveText(label);await expect(section).not.toContainText('1,234.50 ETB');}
  await update(page,{state:'STALE',amount:null,asOf:'Observed previously'});await expect(section.locator('.metric-value')).toHaveText('Unavailable');await expect(section.locator('.badge')).toHaveCount(0);
  await update(page,{state:'STALE',amount:'0.00',asOf:'Verified zero observation'});await expect(section.locator('.metric-value')).toHaveText('0.00 ETB');await expect(section.getByText('Stale',{exact:true})).toBeVisible();
  await update(page,{state:'AVAILABLE',amount:null});await expect(section.locator('.metric-value')).toHaveText('Unavailable');await expect(section.locator('.badge')).toHaveCount(0);
 });
 test(`expanded metric context at ${width} preserves layout focus and safe unavailable copy`,async({page},info)=>{
  const section=await open(page,width,true);await page.locator('#metric-outside').focus();await expect(section.getByText('Stale Stale',{exact:true})).toBeVisible();expect(await undersizedTargets(page)).toEqual([]);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  let axe=await new AxeBuilder({page}).include('#metric-example').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>['serious','critical'].includes(v.impact??''))).toEqual([]);await section.screenshot({path:info.outputPath(`stale-metric-${width}.png`)});
  await update(page,{asOf:''});await expect(section.locator('.metric-value')).toHaveText('Unavailable Unavailable');await expect(section.locator('.badge')).toHaveCount(0);await expect(page.locator('#metric-outside')).toBeFocused();expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);axe=await new AxeBuilder({page}).include('#metric-example').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>['serious','critical'].includes(v.impact??''))).toEqual([]);await section.screenshot({path:info.outputPath(`withheld-metric-${width}.png`)});
 });
}

for(const state of ['AVAILABLE','STALE'] as const){
 test(`invalid metric money stays unavailable in ${state} and recovers without losing context`,async({page})=>{
  const section=await open(page,800,true),value=section.locator('.metric-value');
  const outside=page.locator('#metric-outside');
  await outside.focus();
  for(const [amount,currency] of [
   ...(state==='AVAILABLE'?[[0,'ETB'],['123.45',['ETB']]]:[['123.45',['ETB']],[0,'ETB']]),
   ['123.45','etb'],['123.45',null],[false,'ETB'],[['0.00'],'ETB'],[{},'ETB'],[null,'ETB'],
   ['1e3','ETB'],['-','ETB'],['1,000.00','ETB'],['00.1','ETB']
  ]){
   await update(page,{state,amount,currency,asOf:'Supplied observation',basis:'Supplied report basis'});
   await expect(value).toHaveText('Unavailable Unavailable');
   await expect(section.locator('.badge')).toHaveCount(0);
   await expect(section.getByText('Supplied report basis',{exact:true})).toBeVisible();
   await expect(section.getByText('Supplied observation',{exact:true})).toBeVisible();
   await expect(outside).toBeFocused();
  }
  await update(page,{amount:'0.00',currency:'ETB'});
  await expect(value).toHaveText('0.00 ETB');
  await expect(section.locator('.badge')).toHaveCount(state==='STALE'?1:0);
  await update(page,{amount:'-900719925474099312345.0001',currency:'USD'});
  await expect(value).toHaveText('−900,719,925,474,099,312,345.0001 USD');
  await expect(outside).toBeFocused();
 });
}
