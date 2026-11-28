from pathlib import Path
own=Path(__file__).resolve().parent; work=own/'retest-018/frontend'
(work/'reviewer-fallback-tests').mkdir()
prefix=(work/'reviewer-tests/withdrawal.spec.ts').read_text(encoding='utf-8').split("for(const kind of ['issue','claim'] as const)test(")[0].replace('4677','4679')
body='''for(const kind of ['issue','claim'] as const)test(`${kind}: actual empty and blank copy fallback resets only material method changes`,async({page},info)=>{
 await page.goto(url);await open(page,kind);const field=dialog(page).getByRole('textbox'),check=dialog(page).getByRole('checkbox');await field.fill('B018 / ባንክ-001');const rows=[];
 for(const fallback of [{},{bank:''},{bank:'Bank transfer'}]){
  for(const copy of [{bank:'Current payment method'},fallback]){
   await check.check();await expect(confirm(page)).toBeEnabled();await update(page,{copy});await expect(check).not.toBeChecked();await expect(confirm(page)).toBeDisabled();await expect(dialog(page).getByRole('button',{name:'Cancel',exact:true})).toBeFocused();await expect(field).toHaveValue('B018 / ባንክ-001');await confirm(page).dispatchEvent('click');await expect(dialog(page)).toBeVisible();await expect(section(page).getByRole('status')).toHaveText('');rows.push({copy,reset:true});
  }
 }
 await check.check();await field.focus();
 for(const copy of [{},{bank:''},{bank:'Bank transfer',resultLabel:'Current result label'},{}]){await update(page,{copy});await expect(check).toBeChecked();await expect(confirm(page)).toBeEnabled();await expect(field).toBeFocused();await expect(field).toHaveValue('B018 / ባንክ-001');rows.push({copy,preserved:true});}
 await confirm(page).click();await expect(dialog(page)).not.toBeVisible();await expect(section(page).getByRole('button',{name:kind==='issue'?'Review report issue':'Review payout reference',exact:true})).toBeFocused();await expect(section(page).getByRole('status')).toContainText('was reviewed locally');await info.attach('fallback-observations',{body:JSON.stringify(rows),contentType:'application/json'});
});
'''
(work/'reviewer-fallback-tests/fallback.spec.ts').write_text(prefix+body,encoding='utf-8')
config=(work/'reviewer.playwright.config.ts').read_text(encoding='utf-8').replace('./reviewer-tests','./reviewer-fallback-tests').replace('independent-probes','independent-fallback-probes').replace('reviewer-serve.mjs','reviewer-fallback-serve.mjs').replace('4677','4679')
(work/'reviewer.fallback.config.ts').write_text(config,encoding='utf-8')
(work/'reviewer-fallback-serve.mjs').write_text((work/'reviewer-serve.mjs').read_text(encoding='utf-8').replace('4677','4679'),encoding='utf-8')
