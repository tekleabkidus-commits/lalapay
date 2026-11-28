import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {createRequire} from 'node:module';
const out=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));const root=path.resolve(out,'../../../..');const ts=createRequire(path.join(root,'frontend/package.json'))('typescript');
const sha=body=>crypto.createHash('sha256').update(body).digest('hex');const ledger=[];
const attrs=new Set(['appName','environmentLabel','label','title','consequence','affirmation','auditNotice','cancelLabel','confirmLabel','basis','asOf','description','caption','hint','filename','aria-label']);
const structural=text=>/^[A-Z][A-Z0-9_-]*$/.test(text)||/^\d{4}-\d\d-\d\dT/.test(text)||/^(?:DP|EX)-/.test(text);
function jsxText(text){const lines=text.split(/\r\n|\n|\r/);let result='';for(let i=0;i<lines.length;i++){let line=lines[i].replace(/\t/g,' ');if(i!==0)line=line.replace(/^ +/,'');if(i!==lines.length-1)line=line.replace(/ +$/,'');if(line){result+=line;if(i!==lines.length-1)result+=' ';}}return result;}
for(const kind of ['root','interaction']){
 const filename=kind==='root'?'main.tsx':'InteractionGallery.tsx',rel=`frontend/apps/agent-portal/src/${filename}`,before=fs.readFileSync(path.join(root,rel),'utf8');let parseText=before;const copy={};
 if(kind==='root'){
  const original=ts.createSourceFile(rel,before,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);let declaration;
  original.forEachChild(node=>{if(ts.isVariableStatement(node)&&node.declarationList.declarations.some(d=>d.name.getText(original)==='t'))declaration=node;});
  if(!declaration)throw Error('Existing translator absent');const init=declaration.declarationList.declarations[0].initializer;if(!ts.isCallExpression(init)||!ts.isObjectLiteralExpression(init.arguments[0]))throw Error('Unexpected base catalog');
  for(const prop of init.arguments[0].properties){if(!ts.isPropertyAssignment(prop)||!ts.isStringLiteral(prop.initializer))throw Error('Nonliteral original key');copy[prop.name.getText(original)]=prop.initializer.text;}
  parseText=before.slice(0,declaration.getStart(original))+before.slice(declaration.end);
 }
 const source=ts.createSourceFile(rel,parseText,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX),changes=[],extraction=[],strings=new Map(Object.entries(copy).map(([k,v])=>[v,k]));
 function key(text,suggested){if(strings.has(text))return strings.get(text);const words=text.match(/[A-Za-z0-9]+/g)||['text'];let name=suggested||words.slice(0,7).map((w,i)=>i?w[0].toUpperCase()+w.slice(1).toLowerCase():w.toLowerCase()).join('');if(/^\d/.test(name))name='text'+name;let k=name,n=2;while(Object.hasOwn(copy,k))k=name+n++;copy[k]=text;strings.set(text,k);return k;}
 function add(node,text,kind){const k=key(text),start=kind==='jsx-text'?node.pos:node.getStart(source),call=`t('${k}')`;changes.push({start,end:node.end,value:kind==='jsx-text'||kind==='jsx-attribute'?`{${call}}`:call});extraction.push({kind,startLine:source.getLineAndCharacterOfPosition(start).line+1,key:k,text});}
 function visit(node){
  if(ts.isJsxText(node)){const text=jsxText(parseText.slice(node.pos,node.end));if(text.trim()&&!structural(text.trim()))add(node,text,'jsx-text');return;}
  if(ts.isStringLiteral(node)){
   const parent=node.parent;
   if(ts.isJsxAttribute(parent)){if(attrs.has(parent.name.getText(source)))add(node,node.text,'jsx-attribute');return;}
   if(ts.isImportDeclaration(parent)||ts.isExportDeclaration(parent)||ts.isLiteralTypeNode(parent))return;
   if(ts.isCallExpression(parent)&&parent.expression.getText(source)==='t')return;
   if((/\s/.test(node.text)||/[A-Z]/.test(node.text))&&!structural(node.text))add(node,node.text,'expression');
  }ts.forEachChild(node,visit);
 }
 visit(source);let after=parseText;for(const c of changes.sort((a,b)=>b.start-a.start))after=after.slice(0,c.start)+c.value+after.slice(c.end);
 if(kind==='root'){
  after=after.replace(/import \{createRoot\} from 'react-dom\/client';\r?\n/,'');const marker='createRoot(document.getElementById';if(!after.includes(marker))throw Error('No bootstrap');after=after.slice(0,after.indexOf(marker));
  after=after.replace('function App(){',"export function App({copyPack={},interactionCopyPack={}}:{copyPack?:Partial<Record<keyof typeof appCopy,string>>;interactionCopyPack?:Partial<Record<keyof typeof interactionCopy,string>>}){const t=createTranslator(appCopy,copyPack);");
  const revision=key('Viewing saved revision {revision}','viewingSavedRevision');if(!after.includes('`Viewing saved revision ${revision}`'))throw Error('Missing exact revision expression');after=after.replace('`Viewing saved revision ${revision}`',`t('${revision}',{revision})`);
  const states=['ready','loading','empty','stale','notfound','denied'];for(const state of states)key(state,`state${state[0].toUpperCase()+state.slice(1)}`);
  after=after.replace("const recordRows=",`const stateLabels={${states.map(s=>`${s}:t('${strings.get(s)}')`).join(',')}};\n const recordRows=`).replace(".map(value=>({value,label:value}))",".map(value=>({value,label:stateLabels[value as keyof typeof stateLabels]}))");
  after=after.replace('<InteractionGallery/>','<InteractionGallery copyPack={interactionCopyPack}/>');
  after=after.replace('reviewedContextId="fixture-deposit-01-preview-1"',`reviewedContextId={JSON.stringify(['fixture-deposit-01-preview-1',t('${strings.get('Confirm only after verifying that this exact amount arrived in your account.')}'),t('${strings.get('Player •••• 4321 · Bank transfer')}'),t('${strings.get('I verified this exact amount arrived in my account')}')])}`);
  const playerSource='Player •••• 4321 · Bank transfer',playerKey=strings.get(playerSource);delete copy[playerKey];strings.delete(playerSource);const playerTemplate=key('Player {player} · {method}','playerMethod'),methodKey=key('Bank transfer','bankTransfer');
  after=after.replaceAll(`t('${playerKey}')`,`t('${playerTemplate}',{player:'•••• 4321',method:t('${methodKey}')})`);
  for(const item of extraction)if(item.key===playerKey){item.key=playerTemplate;item.generatedTemplate='Player {player} · {method}';item.parameters='Masked fixture player stays in application data; method display is a separate key.';}
  after="import {appCopy} from './app-copy';\nimport {interactionCopy} from './interaction-copy';\n"+after;
 }else{
  const phases=['idle','confirming','in-flight','checking-result','mfa-required','conflict','terminal'];for(const phase of phases)key(phase,'phase'+phase.split('-').map(w=>w[0].toUpperCase()+w.slice(1)).join(''));
  after=after.replace('export function InteractionGallery(){',`export function InteractionGallery({copyPack={}}:{copyPack?:Partial<Record<keyof typeof interactionCopy,string>>}){const t=createTranslator(interactionCopy,copyPack);const phaseLabels={${phases.map(p=>`'${p}':t('${strings.get(p)}')`).join(',')}};`).replace('label={view.phase}','label={phaseLabels[view.phase]}');
  after="import {createTranslator} from '@lalapay/shared-utils';\nimport {interactionCopy} from './interaction-copy';\n"+after;
 }
 if(after.includes("t('undefined')"))throw Error('Missing exact semantic key');
 const dir=path.join(out,'draft');fs.mkdirSync(dir,{recursive:true});const target=kind==='root'?'App.tsx':'InteractionGallery.tsx',catalog=kind==='root'?'app-copy':'interaction-copy',exportName=kind==='root'?'appCopy':'interactionCopy';
 fs.writeFileSync(path.join(dir,target),after);fs.writeFileSync(path.join(dir,catalog+'.ts'),'/** Existing English fixture presentation; caller-supplied overrides only. */\nexport const '+exportName+'='+JSON.stringify(copy,null,2)+';\n');
 ledger.push({kind,source:rel,beforeSha256:sha(before),draftSha256:sha(after),keys:Object.keys(copy).length,extraction,lineNumberBasis:'Root spans follow removal of the old inline catalog; unchanged full source is bound by beforeSha256.'});
}
fs.writeFileSync(path.join(out,'draft/main.tsx'),"import React from 'react';\nimport {createRoot} from 'react-dom/client';\nimport {App} from './App';\ncreateRoot(document.getElementById('root')!).render(<React.StrictMode><App/></React.StrictMode>);\n");
fs.writeFileSync(path.join(out,'EXTRACTION-LEDGER.json'),JSON.stringify({status:'DRAFT_REQUIRES_INSPECTION_AND_EXECUTION',applications:ledger},null,2)+'\n');process.stdout.write(JSON.stringify(ledger.map(({kind,keys,extraction})=>({kind,keys,extracted:extraction.length})))+'\n');
