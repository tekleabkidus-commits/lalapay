from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def change(text,old,new):
 if text.count(old)!=1:raise SystemExit('Exact helper match failed: '+old[:90])
 return text.replace(old,new)
files={}
rel='frontend/packages/api-client/src/errors.ts';text=(ROOT/rel).read_text()
marker="export type HttpErrorCode = { [K in CatalogCode]: typeof ERROR_CATALOG[K] extends HttpRule ? K : never }[CatalogCode];"
text=change(text,marker,marker+'''
/** Existing default presentation; operational behavior always comes from ERROR_CATALOG. */
export const problemFallbackCopy=Object.freeze({title:'The request could not be completed',guidance:'Check the current request state before trying again. Use the support reference if needed.',fieldError:'Check this field.'});
export type ProblemCopyPack=Readonly<{
 catalog?:Partial<Record<HttpErrorCode|'UNKNOWN',Readonly<{title?:string;guidance?:string}>>>;
 fieldError?:string;
}>;
function copyText(value:unknown,fallback:string):string{return typeof value==='string'?value:fallback;}
''')
text=change(text,"export function mapProblem(problem: unknown, allowedFields: readonly string[] = []): SafeProblem {","export function mapProblem(problem: unknown, allowedFields: readonly string[] = [], copy:ProblemCopyPack = {}): SafeProblem {")
text=change(text,"fieldErrors[field] = 'Check this field.';","fieldErrors[field] = copyText(copy.fieldError,problemFallbackCopy.fieldError);")
text=change(text,"  return Object.freeze({\n    code: safeRule ? rawCode as HttpErrorCode : 'UNKNOWN',","  const code=safeRule ? rawCode as HttpErrorCode : 'UNKNOWN';\n  const translated=copy.catalog?.[code];\n  return Object.freeze({\n    code,")
text=change(text,"    title: safeRule?.title ?? 'The request could not be completed',","    title: copyText(translated?.title,safeRule?.title ?? problemFallbackCopy.title),")
text=change(text,"    guidance: safeRule?.guidance ?? 'Check the current request state before trying again. Use the support reference if needed.',","    guidance: copyText(translated?.guidance,safeRule?.guidance ?? problemFallbackCopy.guidance),")
files[rel]=text
rel='frontend/packages/api-client/src/fixtures.ts';text=(ROOT/rel).read_text()
text=change(text,"export const CONTRACT_FIXTURE_NOTICE = 'Contract fixture — no backend request or financial effect';","export const fixtureCopy=Object.freeze({notice:'Contract fixture — no backend request or financial effect'});\nexport const CONTRACT_FIXTURE_NOTICE = fixtureCopy.notice;")
text+='''
export type StateFixtureId=(typeof STATE_FIXTURES)[number]['id'];
export type StateCopyPack=Partial<Record<StateFixtureId,Readonly<{title?:string;detail?:string}>>>;
/** Copy-only projection. Stable fixture ids/states remain unchanged and the base is never mutated. */
export function stateFixtures(copy:StateCopyPack={}){
 return Object.freeze(STATE_FIXTURES.map(fixture=>Object.freeze({...fixture,
  title:typeof copy[fixture.id]?.title==='string'?copy[fixture.id]!.title!:fixture.title,
  detail:typeof copy[fixture.id]?.detail==='string'?copy[fixture.id]!.detail!:fixture.detail
 })));
}
'''
files[rel]=text
rel='frontend/packages/shared-utils/src/index.ts';text=(ROOT/rel).read_text()
text="export const displayCopy=Object.freeze({unavailable:'Unavailable'});\nexport type DisplayCopyPack=Partial<Record<keyof typeof displayCopy,string>>;\n"+text
text=change(text,"export function formatMoney(amount: string | null, currency: string, locale = 'en-ET'): string {","export function formatMoney(amount: string | null, currency: string, locale = 'en-ET', copy:DisplayCopyPack = {}): string {")
text=change(text,"  if (amount === null) return 'Unavailable';","  if (amount === null) return typeof copy.unavailable==='string'?copy.unavailable:displayCopy.unavailable;")
files[rel]=text
identity=[]
for rel,text in files.items():
 target=OUT/'draft'/Path(rel).relative_to('frontend');target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text,encoding='utf-8');identity.append({'source':rel,'beforeSha256':sha(ROOT/rel),'draft':target.relative_to(OUT).as_posix(),'draftSha256':sha(target)})
(OUT/'HELPER-DRAFT-IDENTITY.json').write_text(json.dumps({'status':'DRAFT_NOT_EXECUTED','files':identity},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'draftHelperFiles':len(files),'liveSourceChanges':0}))
