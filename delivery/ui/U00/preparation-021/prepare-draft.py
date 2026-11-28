from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';rows=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def draft(rel,body):
 p=FRONT/rel;dst=OUT/'draft'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(body,encoding='utf-8');rows.append({'source':p.relative_to(ROOT).as_posix(),'draft':dst.relative_to(OUT).as_posix(),'beforeSha256':sha(p),'draftSha256':sha(dst)})
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 root=f'apps/{app}/';html=(FRONT/root/'index.html').read_text();match=re.search(r'<title>(.*?)</title>',html);assert match;title=match.group(1)
 draft(root+'index.html',html.replace('<title>'+title+'</title>','<title>__LALAPAY_DOCUMENT_TITLE__</title>'))
 p=FRONT/root/'src/app-copy.ts';body=p.read_text();m=re.search(r'export const appCopy\s*=\s*\{',body);assert m;draft(root+'src/app-copy.ts',body[:m.end()]+'\n documentTitle:'+json.dumps(title,ensure_ascii=False)+','+body[m.end():])
 p=FRONT/root/'src/App.tsx';body="import {DocumentTitle} from '@lalapay/design-system';\n"+p.read_text();marker='<div className="checkout-page">' if app=='iframe-checkout' else '<div className="page-heading">';assert body.count(marker)==1;body=body.replace(marker,marker+'<DocumentTitle title={t(\'documentTitle\')}/>' if app=='iframe-checkout' else '<DocumentTitle title={t(\'documentTitle\')}/>'+marker);draft(root+'src/App.tsx',body)
 config="""import {defineConfig} from 'vite';
import {appCopy} from './src/app-copy.ts';
const title=appCopy.documentTitle.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
export default defineConfig({plugins:[{name:'app-document-title',transformIndexHtml(html){return html.replace('__LALAPAY_DOCUMENT_TITLE__',title);}}],build:{manifest:true,target:'es2022'},server:{host:'127.0.0.1',strictPort:true}});
"""
 draft(root+'vite.config.ts',config)
rel='packages/design-system/src/index.ts';draft(rel,(FRONT/rel).read_text()+"export * from './DocumentTitle';\n")
rel='tests/harness/dialog/AppCopyHarness.tsx';body=(FRONT/rel).read_text();before="const params=new URLSearchParams(location.search),[expanded,setExpanded]=useState(params.has('expanded'));";assert body.count(before)==1;body=body.replace(before,before+"\n const [title,setTitle]=useState<string|undefined>();const pack=(copy:Record<string,string>)=>({...expanded?expand(copy):{},...title===undefined?{}:{documentTitle:title}});\n useEffect(()=>{const update=(event:Event)=>setTitle((event as CustomEvent<{title?:string}>).detail.title);window.addEventListener('fixture-title-update',update);return()=>window.removeEventListener('fixture-title-update',update);},[]);")
for name in ['agentCopy','backofficeCopy','adminCopy','checkoutCopy']:
 before='copyPack={expanded?expand('+name+'):{}'+'}';assert body.count(before)==1;body=body.replace(before,'copyPack={pack('+name+')}')
draft(rel,body)
(OUT/'DRAFT-IDENTITY.json').write_text(json.dumps({'files':rows,'scope':'Four app title keys, initial HTML build transforms, plain runtime metadata helper and title-only harness replacement.'},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'changedDraftFiles':len(rows)}))
