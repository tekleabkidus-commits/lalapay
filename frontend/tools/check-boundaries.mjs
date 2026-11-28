import ts from 'typescript';
import {readdir,readFile} from 'node:fs/promises';
import path from 'node:path';
const root=process.cwd();
const files=[];
async function walk(dir){for(const entry of await readdir(dir,{withFileTypes:true})){if(['node_modules','dist'].includes(entry.name))continue;const p=path.join(dir,entry.name);if(entry.isDirectory())await walk(p);else if(/\.(ts|tsx)$/.test(p))files.push(p);}}
await walk(path.join(root,'apps'));await walk(path.join(root,'packages'));
const failures=[];
for(const file of files){const body=await readFile(file,'utf8');const relative=path.relative(root,file).replaceAll('\\','/');
 const source=ts.createSourceFile(file,body,ts.ScriptTarget.Latest,true);
 const refs=[];
 function visit(node){
  if((ts.isImportDeclaration(node)||ts.isExportDeclaration(node))&&node.moduleSpecifier&&ts.isStringLiteral(node.moduleSpecifier))refs.push(node.moduleSpecifier.text);
  if(ts.isCallExpression(node)&&node.expression.kind===ts.SyntaxKind.ImportKeyword){if(ts.isStringLiteral(node.arguments[0]))refs.push(node.arguments[0].text);else failures.push(`${relative}: computed dynamic import is not allowed`);}
  ts.forEachChild(node,visit);
 }visit(source);
 for(const ref of refs){let target=ref.startsWith('.')?path.relative(root,path.resolve(path.dirname(file),ref)).replaceAll('\\','/'):ref;
  if(target.startsWith('apps/')&&(!relative.startsWith('apps/')||target.split('/')[1]!==relative.split('/')[1]))failures.push(`${relative}: cross-app import ${ref}`);
  if(/^@lalapay\/(agent-portal|backoffice|saas-admin|iframe-checkout)/.test(ref))failures.push(`${relative}: app package import ${ref}`);
  if(target.startsWith('../'))failures.push(`${relative}: import escapes frontend ${ref}`);
 }
 for(const expression of [/dangerouslySetInnerHTML/,/\b(?:eval|Function)\s*\(/,/\.innerHTML\s*=/,/\b(?:localStorage|sessionStorage|indexedDB|caches)\b/,/\bparseFloat\s*\(/])if(expression.test(body))failures.push(`${relative}: banned boundary ${expression}`);
 if(!relative.startsWith('packages/api-client/')&&/\b(?:fetch|XMLHttpRequest|WebSocket|EventSource)\b/.test(body))failures.push(`${relative}: raw network access outside api-client`);
 if(relative.startsWith('apps/iframe-checkout/')&&/\b(?:serviceWorker|tenant_user|saas_user|auth:agent)\b/.test(body))failures.push(`${relative}: checkout includes another trust realm or service worker`);
}
console.log(JSON.stringify({check:'U0.03-AC01 static import/security boundaries',files:files.length,result:failures.length?'FAIL':'PASS',failures},null,2));
if(failures.length)process.exitCode=1;
