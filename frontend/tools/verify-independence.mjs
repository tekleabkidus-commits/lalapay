import {cp,mkdir,readFile,writeFile,readdir,stat,symlink} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const root=process.cwd(),run=path.join(root,'.verification',`independence-${Date.now()}`);
const digest=data=>createHash('sha256').update(data).digest('hex');
const report={result:'RUNNING',run,builds:[],mutations:[],packageResolutions:[],limitation:'Local artifact separation and file-retention fixture only. No actual old-session completion or deployed retention window.'};
await mkdir(run,{recursive:true});
async function persist(){await writeFile(path.join(run,'evidence.json'),JSON.stringify(report,null,2)+'\n');}
function build(app){
 const command=[process.execPath,path.join(root,'node_modules/vite/bin/vite.js'),'build'];
 const start=new Date().toISOString(),result=spawnSync(command[0],command.slice(1),{cwd:path.join(run,'apps',app),encoding:'utf8'});
 report.builds.push({app,command,cwd:path.join(run,'apps',app),start,end:new Date().toISOString(),status:result.status,stdout:result.stdout,stderr:result.stderr,error:result.error?.message});
 if(result.status!==0)throw new Error(`Isolated ${app} build failed`);
}
async function hashes(app){
 const base=path.join(run,'apps',app,'dist'),result={};
 async function walk(dir){for(const item of (await readdir(dir)).sort()){const p=path.join(dir,item);if((await stat(p)).isDirectory())await walk(p);else result[path.relative(base,p).split(path.sep).join('/')]=digest(await readFile(p));}}
 await walk(base);return result;
}
async function mutate(relative,original,replacement){
 const file=path.join(run,relative),before=await readFile(file,'utf8');
 if(before.split(original).length!==2)throw new Error(`Expected exactly one current copy marker in ${relative}`);
 const after=before.replace(original,replacement);
 if(after===before)throw new Error(`No source delta in ${relative}`);
 await writeFile(file,after);
 report.mutations.push({path:relative,original,replacement,beforeSha256:digest(before),afterSha256:digest(after)});
 await persist();
}
try{
 for(const item of ['apps','packages','tsconfig.json','package.json','package-lock.json'])await cp(path.join(root,item),path.join(run,item),{recursive:true,filter:p=>!p.split(path.sep).some(part=>['dist','node_modules'].includes(part))});
 await mkdir(path.join(run,'node_modules','@lalapay'),{recursive:true});
 for(const item of await readdir(path.join(root,'node_modules'))){
  if(item==='@lalapay')continue;
  const from=path.join(root,'node_modules',item),to=path.join(run,'node_modules',item);
  if((await stat(from)).isDirectory())await symlink(from,to,'junction');else await cp(from,to);
 }
 for(const name of ['design-system','api-client','realtime-client','shared-utils'])await symlink(path.join(run,'packages',name),path.join(run,'node_modules','@lalapay',name),'junction');
 const resolution=spawnSync(process.execPath,['--input-type=module','-e',"for(const name of ['design-system','api-client','realtime-client','shared-utils'])console.log(import.meta.resolve('@lalapay/'+name));"],{cwd:run,encoding:'utf8'});
 report.resolutionCommand={status:resolution.status,stdout:resolution.stdout,stderr:resolution.stderr};
 if(resolution.status!==0)throw new Error('Copied package resolution failed');
 report.packageResolutions=resolution.stdout.trim().split(/\r?\n/).map(value=>fileURLToPath(value));
 for(const name of ['design-system','api-client','realtime-client','shared-utils'])if(!report.packageResolutions.includes(path.join(run,'packages',name,'src/index.ts')))throw new Error(`Nonlocal ${name} resolution`);
 build('iframe-checkout');await persist();report.oldCheckout=await hashes('iframe-checkout');
 await cp(path.join(run,'apps/iframe-checkout/dist'),path.join(run,'retained-checkout-vN'),{recursive:true});
 build('backoffice');await persist();report.oldOffice=await hashes('backoffice');
 await mutate('apps/backoffice/src/app-copy.ts','Consequences before confirmation','Independent backoffice build change');
 build('backoffice');await persist();report.newOffice=await hashes('backoffice');
 if(JSON.stringify(report.oldOffice)===JSON.stringify(report.newOffice))throw new Error('Probe did not change backoffice output');
 report.backofficeChanged=true;
 build('iframe-checkout');await persist();report.newCheckout=await hashes('iframe-checkout');
 if(JSON.stringify(report.oldCheckout)!==JSON.stringify(report.newCheckout))throw new Error('Backoffice change affected checkout output');
 report.checkoutUnchangedOnBackofficeChange=true;
 await mutate('apps/iframe-checkout/src/app-copy.ts','Your payment, clearly explained','Checkout next-version fixture');
 build('iframe-checkout');await persist();report.nextCheckout=await hashes('iframe-checkout');
 if(JSON.stringify(report.oldCheckout)===JSON.stringify(report.nextCheckout))throw new Error('Checkout version probe did not change artifact');
 report.checkoutChanged=true;
 for(const [name,hash] of Object.entries(report.oldCheckout))if(digest(await readFile(path.join(run,'retained-checkout-vN',name)))!==hash)throw new Error('Old retained artifact changed');
 report.oldVersionAssetsRetained=true;report.result='PASS';
}catch(error){report.result='FAIL';report.failure=String(error);process.exitCode=1;}
finally{
 await persist();await writeFile('../delivery/ui/U00/independence-results.json',JSON.stringify(report,null,2)+'\n');
 console.log(JSON.stringify({...report,builds:report.builds.map(({app,status,start,end})=>({app,status,start,end}))},null,2));
}
