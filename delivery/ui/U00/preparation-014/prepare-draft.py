from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-013';mp=base/'SNAPSHOT-MANIFEST.json'
assert sha(mp)=='5a2beced0c8661c900bf801401a8d367346c774322c4c0852e2f32c21dbf3c0a'
assert all(sha(base/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
b=ROOT/'supervision/reviews/S2B'; report=b/'retest-012/S2B-UI-012.md';manifest=b/'retest-012/REPORT-MANIFEST.json'
assert sha(report)=='7842dcc3df4c37c85ab3ed9a339d25dacbec739194cd7d04d25d8028574121eb'
assert sha(manifest)=='314727329ce3d855b92ee5cd58f2053c32a3bcfd7a424fda10cfc8e2a6018f78'
rows=json.loads(manifest.read_text())['files'];assert len(rows)==762 and all(sha(b/r['path'])==r['sha256'] for r in rows)
(OUT/'B012-CLOSURE.json').write_text(json.dumps({'reportPath':report.relative_to(ROOT).as_posix(),'reportSha256':sha(report),'manifestPath':manifest.relative_to(ROOT).as_posix(),'manifestSha256':sha(manifest),'verifiedFiles':len(rows),'disposition':'PASS_SCOPED_S2B-UI-011-F01_CLOSED','confidence':'high','newFindings':[],'BCommands':'clean install,types,boundaries,26 units,four builds/artifacts,77 submitted browser,nine unchanged B011 probes and five corrected supplemental probes pass','limitations':'Named local notice defect only; disclosed reviewer parse/literal-check failures retained; no whole-unit,stage,authenticated,device/AT/IME or new audit qualification.'},indent=2)+'\n',encoding='utf-8')
edits={
 'apps/agent-portal/src/FoundationInputs.tsx':[
 ("const t=createTranslator(foundationCopy);\nconst options=", "const optionsUnused="),
 ("const optionsUnused=[{value:'deposits',label:t('deposits')},{value:'unavailable',label:t('unavailable'),disabled:true},{value:'withdrawals',label:t('withdrawals')},{value:'statements',label:t('statements')}];\nexport function FoundationInputs(){", "export function FoundationInputs({copyPack}:{copyPack?:Partial<Record<keyof typeof foundationCopy,string>>}){\n const t=createTranslator(foundationCopy,copyPack);\n const options=[{value:'deposits',label:t('deposits')},{value:'unavailable',label:t('unavailable'),disabled:true},{value:'withdrawals',label:t('withdrawals')},{value:'statements',label:t('statements')}];")],
 'apps/agent-portal/src/CollectionExample.tsx':[
 ('export function CollectionExample(){','export function CollectionExample({copyPack}:{copyPack?:Partial<Record<keyof typeof collectionCopy,string>>}){'),
 ("[detail,setDetail]=useState('');","[detail,setDetail]=useState<{kind:'opened';reference:string}|{kind:'refreshed'}|null>(null);"),
 ('Object.entries(collectionCopy).map(([key,value])=>[key,expanded?`${value} ${value}`:value])','Object.entries(collectionCopy).map(([key,fallback])=>{const value=copyPack?.[key as keyof typeof collectionCopy]??fallback;return [key,expanded?`${value} ${value}`:value];})'),
 (')),[expanded]);',')),[expanded,copyPack]);'),
 ("setDetail(t('opened',{reference:`EX-${String(index).padStart(5,'0')}`}))","setDetail({kind:'opened',reference:`EX-${String(index).padStart(5,'0')}`})"),
 ("setDetail(t('refreshed'))","setDetail({kind:'refreshed'})"),
 ('>{detail}</p>',">{detail?t(detail.kind,detail.kind==='opened'?{reference:detail.reference}:{}):''}</p>")],
 'apps/backoffice/src/ConfirmationExamples.tsx':[
 ('const t=createTranslator(confirmationCopy);\n',''),
 ('export function ConfirmationExamples(){', 'export function ConfirmationExamples({copyPack}:{copyPack?:Partial<Record<keyof typeof confirmationCopy,string>>}){\n const t=createTranslator(confirmationCopy,copyPack);'),
 ("[result,setResult]=useState('');","[result,setResult]=useState<Kind|null>(null);"),
 ('>{result}</p>',">{result?t('result',{kind:t(result)}):''}</p>"),
 ('reviewedContextId={`local-typed-${selected}-1`}',"reviewedContextId={JSON.stringify([`local-typed-${selected}-1`,t(`${selected}Consequence`),t('context'),t('affirmation')])}"),
 ("setResult(t('result',{kind:t(selected)}))",'setResult(selected)')],
 'apps/agent-portal/src/App.tsx':[
 ("import {FoundationInputs}","import {foundationCopy} from './foundation-copy';\nimport {collectionCopy} from './collection-copy';\nimport {FoundationInputs}"),
 ('stateCopy={}}:', 'stateCopy={},foundationCopyPack,collectionCopyPack}:'),
 ('stateCopy?:StateCopyPack}', 'stateCopy?:StateCopyPack;foundationCopyPack?:Partial<Record<keyof typeof foundationCopy,string>>;collectionCopyPack?:Partial<Record<keyof typeof collectionCopy,string>>}'),
 ('<FoundationInputs/><CollectionExample/>','<FoundationInputs copyPack={foundationCopyPack}/><CollectionExample copyPack={collectionCopyPack}/>')],
 'apps/backoffice/src/App.tsx':[
 ("import {ConfirmationExamples}","import {confirmationCopy} from './confirmation-copy';\nimport {ConfirmationExamples}"),
 ('App({copyPack={}}:', 'App({copyPack={},confirmationCopyPack}:'),
 ('keyof typeof appCopy,string>>}', 'keyof typeof appCopy,string>>;confirmationCopyPack?:Partial<Record<keyof typeof confirmationCopy,string>>}'),
 ('<ConfirmationExamples/>','<ConfirmationExamples copyPack={confirmationCopyPack}/>')],
 'tests/harness/dialog/main.tsx':[
 ("import {AppCopyHarness}","import {ChildCopyHarness} from './ChildCopyHarness';\nimport {AppCopyHarness}"),
 (".render(new URLSearchParams(location.search).has('appcopy')?", ".render(new URLSearchParams(location.search).has('childcopy')?<React.StrictMode><ChildCopyHarness/></React.StrictMode>:new URLSearchParams(location.search).has('appcopy')?")]
}
identities=[]
for rel,replacements in edits.items():
 src=ROOT/'frontend'/rel;text=src.read_text(encoding='utf-8')
 for old,new in replacements:
  assert text.count(old)==1,(rel,old,text.count(old));text=text.replace(old,new)
 dst=OUT/'draft'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(text,encoding='utf-8')
 identities.append({'source':'frontend/'+rel,'beforeSha256':sha(src),'draft':dst.relative_to(OUT).as_posix(),'draftSha256':sha(dst)})
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'files':identities},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'draftFiles':len(identities),'B012VerifiedFiles':len(rows)}))
