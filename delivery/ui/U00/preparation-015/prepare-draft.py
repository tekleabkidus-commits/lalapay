from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base=ROOT/'supervision/requests/S2A/S2A-REQ-014';mp=base/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='2ac88a106e5bf2bce6e26742d41d5c3a9d98dd2769662866471b8a148e5a1ab5'
assert all(sha(base/'snapshot'/r['path'])==r['sha256'] for r in json.loads(mp.read_text())['files'])
edits={
 'packages/design-system/src/primitives.tsx':[
 ('reviewedContextId:string;open:boolean;', 'reviewedContextId:string;editableContextId?:string;open:boolean;'),
 (' * Replacing the keyed dialog synchronously discards consent and focuses Cancel again.', ' * Replacing the keyed dialog synchronously discards consent and focuses Cancel again.\n * Optional editableContextId identifies local draft fields. Changes synchronously clear\n * affirmation while keeping the editor mounted/focused; revisiting an earlier value\n * never restores its previous consent. External facts still use reviewedContextId.'),
 ('function ReviewedDangerousDialog({open,title,', 'function ReviewedDangerousDialog({open,editableContextId,title,'),
 ("const t=useComponentText();const [affirmed,setAffirmed]=useState(false);const id=useId();\n  useEffect(()=>{if(!open)setAffirmed(false);},[open]);", "const t=useComponentText();const [review,setReview]=useState({editableContextId,affirmed:false});const id=useId();\n  if(review.editableContextId!==editableContextId)setReview({editableContextId,affirmed:false});\n  const affirmed=review.editableContextId===editableContextId&&review.affirmed;\n  useEffect(()=>{if(!open)setReview({editableContextId,affirmed:false});},[open]);"),
 ('onChange={e=>setAffirmed(e.target.checked)}','onChange={e=>setReview({editableContextId,affirmed:e.target.checked})}')],
 'packages/design-system/src/TypedConfirmationDialog.tsx':[("'severe'>", "'severe'|'editableContextId'>")],
 'apps/agent-portal/src/App.tsx':[
 ("import {CollectionExample}","import {DepositExamples} from './DepositExamples';\nimport {depositCopy} from './deposit-copy';\nimport type {DepositReviewFixture} from './deposit-fixtures';\nimport {CollectionExample}"),
 ('foundationCopyPack,collectionCopyPack}:','foundationCopyPack,collectionCopyPack,depositCopyPack,depositFixture}:'),
 ('collectionCopyPack?:Partial<Record<keyof typeof collectionCopy,string>>}', 'collectionCopyPack?:Partial<Record<keyof typeof collectionCopy,string>>;depositCopyPack?:Partial<Record<keyof typeof depositCopy,string>>;depositFixture?:DepositReviewFixture}'),
 ('<CollectionExample copyPack={collectionCopyPack}/></AppFrame>','<CollectionExample copyPack={collectionCopyPack}/><DepositExamples copyPack={depositCopyPack} fixture={depositFixture} problemCopy={problemCopy}/></AppFrame>')],
 'tests/harness/dialog/main.tsx':[
 ("import {ChildCopyHarness}","import {DepositHarness} from './DepositHarness';\nimport {ChildCopyHarness}"),
 (".render(new URLSearchParams(location.search).has('childcopy')?", ".render(new URLSearchParams(location.search).has('deposit')?<React.StrictMode><DepositHarness/></React.StrictMode>:new URLSearchParams(location.search).has('childcopy')?")]
}
rows=[]
for rel,replacements in edits.items():
 src=ROOT/'frontend'/rel;text=src.read_text(encoding='utf-8')
 for old,new in replacements:assert text.count(old)==1,(rel,old,text.count(old));text=text.replace(old,new)
 dst=OUT/'draft'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(text,encoding='utf-8');rows.append({'source':'frontend/'+rel,'beforeSha256':sha(src),'draft':dst.relative_to(OUT).as_posix(),'draftSha256':sha(dst)})
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'baseManifestSha256':sha(mp),'files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'existingDraftFiles':len(rows)}))
