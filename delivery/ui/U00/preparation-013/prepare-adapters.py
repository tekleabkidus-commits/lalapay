from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def change(text,old,new):
 if text.count(old)!=1:raise SystemExit('Adapter match failed: '+old[:100])
 return text.replace(old,new)
files={}
rel='frontend/apps/agent-portal/src/InteractionGallery.tsx';text=(ROOT/rel).read_text()
text=change(text,'mapProblem,STATE_FIXTURES,type Submission','mapProblem,STATE_FIXTURES,stateFixtures,type ProblemCopyPack,type StateCopyPack,type Submission')
text=change(text,"export function InteractionGallery({copyPack={}}:{copyPack?:Partial<Record<keyof typeof interactionCopy,string>>})","export function InteractionGallery({copyPack={},problemCopy={},stateCopy={}}:{copyPack?:Partial<Record<keyof typeof interactionCopy,string>>;problemCopy?:ProblemCopyPack;stateCopy?:StateCopyPack})")
text=change(text,'const stateFixture=STATE_FIXTURES.find','const displayStates=stateFixtures(stateCopy);const stateFixture=displayStates.find')
text=change(text,"mapProblem({code:problem,correlation_id:'fixture-support-reference'})","mapProblem({code:problem,correlation_id:'fixture-support-reference'},[],problemCopy)")
text=change(text,'options={STATE_FIXTURES.map','options={displayStates.map');files[rel]=text
rel='frontend/apps/agent-portal/src/App.tsx';text=(ROOT/rel).read_text()
text="import type {ProblemCopyPack,StateCopyPack} from '@lalapay/api-client';\n"+text
text=change(text,'App({copyPack={},interactionCopyPack={}}:', 'App({copyPack={},interactionCopyPack={},problemCopy={},stateCopy={}}:')
text=change(text,'interactionCopyPack?:Partial<Record<keyof typeof interactionCopy,string>>}', 'interactionCopyPack?:Partial<Record<keyof typeof interactionCopy,string>>;problemCopy?:ProblemCopyPack;stateCopy?:StateCopyPack}')
text=change(text,'<InteractionGallery copyPack={interactionCopyPack}/>','<InteractionGallery copyPack={interactionCopyPack} problemCopy={problemCopy} stateCopy={stateCopy}/>');files[rel]=text
rel='frontend/tests/harness/dialog/AppCopyHarness.tsx';text=(ROOT/rel).read_text()
text="import {ERROR_CATALOG,STATE_FIXTURES,problemFallbackCopy,type ProblemCopyPack,type StateCopyPack} from '@lalapay/api-client';\n"+text
marker='/** Test-only prop replacement; no tenant-language/runtime pack provider is asserted. */'
extra="""const expandedProblems:ProblemCopyPack={catalog:{...Object.fromEntries(Object.entries(ERROR_CATALOG).flatMap(([code,rule])=>rule.channel==='http'?[[code,{title:`${rule.title} ${rule.title}`,guidance:`${rule.guidance} ${rule.guidance}`}]]:[])),UNKNOWN:{title:`${problemFallbackCopy.title} ${problemFallbackCopy.title}`,guidance:`${problemFallbackCopy.guidance} ${problemFallbackCopy.guidance}`}},fieldError:`${problemFallbackCopy.fieldError} ${problemFallbackCopy.fieldError}`};
const expandedStates:StateCopyPack=Object.fromEntries(STATE_FIXTURES.map(f=>[f.id,{title:`${f.title} ${f.title}`,detail:`${f.detail} ${f.detail}`} ]));
"""
text=change(text,marker,extra+marker)
text=change(text,'interactionCopyPack={expanded?expand(interactionCopy):{}}/>','interactionCopyPack={expanded?expand(interactionCopy):{}} problemCopy={expanded?expandedProblems:{}} stateCopy={expanded?expandedStates:{}}/>');files[rel]=text
identity=[]
for rel,text in files.items():
 target=OUT/'draft'/Path(rel).relative_to('frontend');target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text,encoding='utf-8');identity.append({'source':rel,'beforeSha256':sha(ROOT/rel),'draft':target.relative_to(OUT).as_posix(),'draftSha256':sha(target)})
(OUT/'ADAPTER-DRAFT-IDENTITY.json').write_text(json.dumps({'status':'DRAFT_NOT_EXECUTED','files':identity},indent=2)+'\n',encoding='utf-8');print(json.dumps({'draftAdapterFiles':len(files),'liveSourceChanges':0}))
