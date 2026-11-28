from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (OUT/'PREPARATION.json').exists()
spec=FRONT/'tests/browser/agent-copy.spec.ts';text=spec.read_text(encoding='utf-8')
extra='''
for(const width of [390,800,1280])test(`debt labels are separate from funding at ${width}px`,async({page},testInfo)=>{
 await page.setViewportSize({width,height:900});await page.emulateMedia({reducedMotion:'reduce'});
 const errors:string[]=[],writes:string[]=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text());});page.on('request',r=>{if(!['GET','HEAD'].includes(r.method()))writes.push(r.method()+' '+r.url());});
 await page.goto('http://127.0.0.1:4992/?appcopy=agent-portal&expanded');
 const status=page.getByRole('tab',{name:twice('Status & history'),exact:true});await status.focus();await page.keyboard.press('Enter');
 const funding=page.locator('.panel').filter({has:page.getByRole('heading',{name:twice('Funding request timeline'),exact:true})});
 await expect(funding.getByText(twice('Written off'),{exact:true})).toHaveCount(0);
 await expect(funding.getByText(twice('Recovered'),{exact:true})).toHaveCount(0);
 await expect(funding.getByText(twice('Submitted'),{exact:true})).toBeVisible();await expect(funding.getByText(twice('Under review'),{exact:true})).toBeVisible();
 const debt=page.getByRole('region',{name:twice('Debt disposition examples'),exact:true});await expect(debt).toBeVisible();
 for(const text of ['Written off','External recovery recorded','Writing off debt does not recover money, change float or release a risk freeze.','A separately verified full external receipt requires an approved policy. The obligation remains written off; recording the receipt does not change float or reopen the obligation.','A disputed receipt remains recorded and is excluded from verified recovery totals.'])await expect(debt.getByText(twice(text),{exact:true})).toBeVisible();
 await expect(debt.locator('button,input,a,select,textarea')).toHaveCount(0);expect(await debt.evaluate(e=>e.scrollWidth<=e.clientWidth)).toBe(true);expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 const axe=await new AxeBuilder({page}).include('#components').withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();expect(axe.violations.filter(v=>v.impact==='serious'||v.impact==='critical')).toEqual([]);
 await debt.screenshot({path:testInfo.outputPath(`debt-${width}.png`)});
 await page.evaluate(()=>window.dispatchEvent(new Event('fixture-copy-toggle')));await expect(page.getByRole('region',{name:'Debt disposition examples',exact:true})).toBeVisible();await expect(page.getByRole('tab',{name:'Status & history',exact:true})).toHaveAttribute('aria-selected','true');
 expect(errors).toEqual([]);expect(writes).toEqual([]);await testInfo.attach('local-observation',{body:JSON.stringify({width,errors,writes}),contentType:'application/json'});
});
'''
dest=OUT/'draft/tests/browser/agent-copy.spec.ts';dest.parent.mkdir(parents=True);dest.write_text(text.replace('4320','4992')+extra,encoding='utf-8')
prior=OUT.parent/'preparation-035/run-regression.py';runner=prior.read_text(encoding='utf-8');transforms=[('funding attachment presentation','debt grouping'),('funding-proof-035','debt-grouping-036'),('4993','4992'),('funding-proof.spec.ts','agent-copy.spec.ts'),("testMatch:'agent-copy.spec.ts',workers", "testMatch:'agent-copy.spec.ts',grep:/debt labels/,workers"),('Actual-App synthetic funding attachment probes','Actual-App debt grouping probes')]
for a,b in transforms:assert a in runner;runner=runner.replace(a,b)
(OUT/'run-regression.py').write_text(runner,encoding='utf-8')
(OUT/'PREPARATION.json').write_text(json.dumps({'existingSpec':str(spec.relative_to(ROOT)),'specBeforeSha256':sha(spec),'draftSpecSha256':sha(dest),'newCases':3,'baselineApp':'UNCHANGED035','runnerSource':str(prior.relative_to(ROOT)),'runnerSourceSha256':sha(prior),'literalTransforms':transforms,'runnerSha256':sha(OUT/'run-regression.py')},indent=2)+'\n',encoding='utf-8')
print('Added three source-distinction probes; unchanged035 app is baseline; port4992.')
