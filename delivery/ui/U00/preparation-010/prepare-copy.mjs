import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {createRequire} from 'node:module';
const out=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const root=path.resolve(out,'../../../..');
const require=createRequire(path.join(root,'frontend/package.json'));const ts=require('typescript');
const sha=body=>crypto.createHash('sha256').update(body).digest('hex');
const apps=[['backoffice','App'],['saas-admin','App'],['iframe-checkout','Checkout']];
const ledger=[];
const copyAttributes=new Set(['appName','environmentLabel','label','title','consequence','affirmation','auditNotice','cancelLabel','confirmLabel','basis','asOf','description','caption','aria-label']);
function jsxText(text){const lines=text.split(/\r\n|\n|\r/);let result='';for(let i=0;i<lines.length;i++){let line=lines[i].replace(/\t/g,' ');if(i!==0)line=line.replace(/^ +/,'');if(i!==lines.length-1)line=line.replace(/ +$/,'');if(line){result+=line;if(i!==lines.length-1)result+=' ';}}return result;}
for(const [app,component] of apps){
 const rel=`frontend/apps/${app}/src/main.tsx`;const before=fs.readFileSync(path.join(root,rel),'utf8');
 const source=ts.createSourceFile(rel,before,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);const replacements=[];const copy={};const stringKeys=new Map();const extraction=[];
 function key(text){if(stringKeys.has(text))return stringKeys.get(text);const words=text.match(/[A-Za-z0-9]+/g)||['text'];let name=words.slice(0,7).map((w,i)=>i?w[0].toUpperCase()+w.slice(1).toLowerCase():w.toLowerCase()).join('');if(/^\d/.test(name))name='text'+name;let chosen=name,n=2;while(Object.hasOwn(copy,chosen))chosen=name+n++;copy[chosen]=text;stringKeys.set(text,chosen);return chosen;}
 function add(node,text,kind){const k=key(text),start=kind==='jsx-text'?node.pos:node.getStart(source);const call=`t('${k}')`;replacements.push({start,end:node.end,value:kind==='jsx-text'||kind==='jsx-attribute'?`{${call}}`:call});extraction.push({kind,startLine:source.getLineAndCharacterOfPosition(start).line+1,key:k,text});}
 function visit(node){
  if(ts.isJsxText(node)){const text=jsxText(before.slice(node.pos,node.end));if(text.trim())add(node,text,'jsx-text');return;}
  if(ts.isStringLiteral(node)){
   const parent=node.parent;
   if(ts.isJsxAttribute(parent)){if(copyAttributes.has(parent.name.getText(source)))add(node,node.text,'jsx-attribute');return;}
   if(ts.isImportDeclaration(parent)||ts.isExportDeclaration(parent)||ts.isLiteralTypeNode(parent))return;
   // Reviewed presentation expressions: uppercase word or natural-language phrase.
   // State, currency, status, route, style, role and identifier values stay structural.
   if((/\s/.test(node.text)||/[A-Z]/.test(node.text))&&!/^[A-Z][A-Z0-9_]*$/.test(node.text))add(node,node.text,'expression');
  }
  ts.forEachChild(node,visit);
 }
 visit(source);let after=before;for(const edit of replacements.sort((a,b)=>b.start-a.start))after=after.slice(0,edit.start)+edit.value+after.slice(edit.end);
 after=after.replace("import {createRoot} from 'react-dom/client';\n",'').replace("import {createRoot} from 'react-dom/client';\r\n",'');
 const marker='createRoot(document.getElementById';if(after.indexOf(marker)<0)throw Error('Missing exact bootstrap');after=after.slice(0,after.indexOf(marker));
 const signature=`function ${component}(){`;if(!after.includes(signature))throw Error('Unexpected component signature');after=after.replace(signature,`export function ${component}({copyPack={}}:{copyPack?:Partial<Record<keyof typeof appCopy,string>>}){const t=createTranslator(appCopy,copyPack);`);
 if(app==='backoffice')after=after.replace('reviewedContextId="fixture-writeoff-01-preview-1"',"reviewedContextId={JSON.stringify(['fixture-writeoff-01-preview-1',t('thisResolvesTheSelectedObligationAsWritten'),t('selectedObligationContractOnlyExample'),t('iUnderstandThatAccessAndFloatDo')])}");
 after="import {createTranslator} from '@lalapay/shared-utils';\nimport {appCopy} from './app-copy';\n"+after;
 const target=path.join(out,'draft',app);fs.mkdirSync(target,{recursive:true});fs.writeFileSync(path.join(target,'App.tsx'),after);fs.writeFileSync(path.join(target,'app-copy.ts'),'/** Existing English presentation copy; callers provide reviewed overrides. */\nexport const appCopy='+JSON.stringify(copy,null,2)+';\n');
 const boot=`import React from 'react';\nimport {createRoot} from 'react-dom/client';\nimport {${component}} from './App';\ncreateRoot(document.getElementById('root')!).render(<React.StrictMode><${component}/></React.StrictMode>);\n`;fs.writeFileSync(path.join(target,'main.tsx'),boot);
 ledger.push({app,source:rel,beforeSha256:sha(before),draftAppSha256:sha(after),keys:Object.keys(copy).length,extraction});
}
fs.writeFileSync(path.join(out,'EXTRACTION-LEDGER.json'),JSON.stringify({status:'DRAFT_REQUIRES_INSPECTION_AND_EXECUTION',applications:ledger},null,2)+'\n');
process.stdout.write(JSON.stringify(ledger.map(({app,keys,extraction})=>({app,keys,extracted:extraction.length})))+'\n');
