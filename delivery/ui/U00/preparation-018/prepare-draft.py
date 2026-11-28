from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
paths=['apps/agent-portal/src/WithdrawalExamples.tsx','tests/browser/withdrawal-dialogs.spec.ts'];rows=[]
tests=r'''

for(const kind of ['issue','claim'] as const)test(`withdrawal ${kind} method copy change and revert reset consent while equal and unrelated copy preserve it`,async({page})=>{
 await page.goto(`${url}/?withdrawal=processing`);const section=page.locator('#withdrawal-dialog-examples');await section.getByRole('button',{name:kind==='issue'?'Review report issue':'Review payout reference',exact:true}).click();
 const dialog=page.getByRole('dialog'),confirm=dialog.getByRole('button',{name:'Complete local withdrawal review',exact:true}),cancel=dialog.getByRole('button',{name:'Cancel',exact:true}),input=dialog.getByRole('textbox');
 if(kind==='issue')await dialog.getByRole('radio',{name:'Invalid account number Cancel withdrawal',exact:true}).check();await input.fill(kind==='issue'?'Keep this reviewed note':'TX-METHOD-718');
 await dialog.getByRole('checkbox').check();await confirm.focus();await expect(confirm).toBeEnabled();
 for(const bank of ['Current method name','Bank transfer']){
  await page.evaluate(value=>window.dispatchEvent(new CustomEvent('fixture-withdrawal-update',{detail:{copy:{bank:value}}})),bank);
  await expect(dialog.getByText(`•••• 1234 · ${bank}`,{exact:true})).toBeVisible();await expect(dialog.getByRole('checkbox')).not.toBeChecked();await expect(confirm).toBeDisabled();await expect(cancel).toBeFocused();await expect(input).toHaveValue(kind==='issue'?'Keep this reviewed note':'TX-METHOD-718');await confirm.dispatchEvent('click');await expect(dialog).toBeVisible();await expect(section.getByRole('status')).toBeEmpty();
  await dialog.getByRole('checkbox').check();await expect(confirm).toBeEnabled();
 }
 await input.focus();await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-withdrawal-update',{detail:{copy:{bank:'Bank transfer',resultLabel:'Updated local result label'}}})));
 await expect(input).toBeFocused();await expect(dialog.getByRole('checkbox')).toBeChecked();await expect(confirm).toBeEnabled();
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('fixture-withdrawal-update',{detail:{copy:undefined}})));await expect(input).toBeFocused();await expect(dialog.getByRole('checkbox')).toBeChecked();await expect(confirm).toBeEnabled();
 await confirm.click();await expect(dialog).not.toBeVisible();await expect(section.getByRole('status')).toContainText('was reviewed locally. No withdrawal command or financial action was submitted.');
});
'''
for rel in paths:
 p=FRONT/rel;body=p.read_text(encoding='utf-8')
 if rel.endswith('WithdrawalExamples.tsx'):
  before='[record,kind,t(\'cancelConsequence\')';after='[record,kind,t(\'bank\'),t(\'cancelConsequence\')';assert body.count(before)==1;body=body.replace(before,after)
 else:body+=tests
 dst=OUT/'draft'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(body,encoding='utf-8');rows.append({'path':rel,'beforeSha256':sha(p),'draftSha256':sha(dst)})
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'files':rows,'scope':'Bind rendered method copy into reviewed context; two new issue/claim regressions, no prior assertions changed.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'newCases':2}))
