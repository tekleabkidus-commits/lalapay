"""Prepare exact narrow shared/App/harness edits in the isolated032 draft only."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';changes=[]
def alter(rel,replacements,append=''):
 p=FRONT/rel;text=p.read_text(encoding='utf-8')
 for old,new in replacements:
  assert text.count(old)==1,(rel,old,text.count(old));text=text.replace(old,new)
 target=OUT/'draft'/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text+append,encoding='utf-8');changes.append({'path':rel,'sourceSha256':hashlib.sha256(p.read_bytes()).hexdigest(),'draftSha256':hashlib.sha256(target.read_bytes()).hexdigest(),'literalReplacements':[{'old':a,'new':b} for a,b in replacements],'append':append})
old='''/** The caller supplies only the server-masked projection; no hidden secret in DOM. */
export function MaskedValue({masked,label,onReveal,disabled=true}:{masked:string;label:string;onReveal?:()=>void;disabled?:boolean}) {
  return <div className="inline"><span>{masked}</span><Button disabled={disabled} onClick={onReveal} aria-label={label}>{label}</Button></div>;
}'''
new='''/** Controlled display only: caller owns authorization/audited retrieval and clears revoked data.
 * Without an explicitly supplied allowed value, no hidden secret is rendered. */
type MaskedValueProps={masked:string;label:string;onReveal?:()=>void;disabled?:boolean}&({revealedValue?:undefined;hideLabel?:never;onHide?:never}|{revealedValue:string;hideLabel:string;onHide:()=>void});
export function MaskedValue({masked,label,onReveal,disabled=true,revealedValue,hideLabel,onHide}:MaskedValueProps) {
  const shown=!disabled&&typeof revealedValue==='string';
  return <div className="inline masked-value"><span className={shown?'masked-value__print':''} aria-hidden={shown?true:undefined}>{masked}</span>{shown&&<span className="masked-value__revealed">{revealedValue}</span>}<Button disabled={disabled} onClick={shown?onHide:onReveal} aria-label={shown?hideLabel:label}>{shown?hideLabel:label}</Button></div>;
}'''
alter('packages/design-system/src/primitives.tsx',[(old,new)])
alter('packages/design-system/src/styles.css',[],append='\n.masked-value__print {display:none;}\n@media print {.masked-value__print {display:inline!important;} .masked-value__revealed {display:none!important;}}\n')
alter('apps/agent-portal/src/App.tsx',[("import {DocumentTitle}","import {RevealExample} from './RevealExample';\nimport {revealCopy} from './reveal-copy';\nimport type {RevealFixture,RequestLocalReveal} from './reveal-fixtures';\nimport {DocumentTitle}"),('withdrawalFixture}:','withdrawalFixture,revealFixture,revealCopyPack,requestLocalReveal}:'),('withdrawalFixture?:WithdrawalReviewFixture})','withdrawalFixture?:WithdrawalReviewFixture;revealFixture?:RevealFixture;revealCopyPack?:Partial<Record<keyof typeof revealCopy,string>>;requestLocalReveal?:RequestLocalReveal})'),('<InteractionGallery','<RevealExample fixture={revealFixture} copyPack={revealCopyPack} requestLocalReveal={requestLocalReveal}/><InteractionGallery')])
alter('tests/harness/dialog/main.tsx',[("import {StatementHarness}","import {RevealHarness} from './RevealHarness';\nimport {StatementHarness}"),(".render(new URLSearchParams(location.search).has('statement')?",".render(new URLSearchParams(location.search).has('reveal')?<React.StrictMode><RevealHarness/></React.StrictMode>:new URLSearchParams(location.search).has('statement')?")])
(OUT/'DRAFT-PREPARATION.json').write_text(json.dumps({'files':changes},indent=2)+'\n',encoding='utf-8');print(json.dumps({'preparedExistingFiles':len(changes)}))
