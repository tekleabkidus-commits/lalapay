/** Negative probes in an isolated temporary source copy; reviewed code stays untouched. */
import {cp,mkdir,writeFile,unlink} from 'node:fs/promises';
import {spawnSync} from 'node:child_process';
import path from 'node:path';
const root=process.cwd();const run=path.join(root,'.verification',`negative-boundaries-${Date.now()}`);
await mkdir(run,{recursive:true});
for(const folder of ['apps','packages'])await cp(path.join(root,folder),path.join(run,folder),{recursive:true,filter:p=>!p.split(path.sep).includes('dist')});
const command=path.join(root,'tools/check-boundaries.mjs');
const invoke=()=>spawnSync(process.execPath,[command],{cwd:run,encoding:'utf8'});
const baseline=invoke();if(baseline.status!==0)throw new Error('Clean copied input failed');
const scenarios=[
 ['cross-app-relative','apps/agent-portal/src/probe.ts',"import '../../backoffice/src/main';",'cross-app import'],
 ['package-to-app','packages/shared-utils/src/probe.ts',"import '../../../apps/backoffice/src/main';",'cross-app import'],
 ['app-package-import','apps/iframe-checkout/src/probe.ts',"import '@lalapay/agent-portal';",'app package import'],
 ['raw-network','apps/saas-admin/src/probe.ts',"export const probe = () => fetch('/not-a-real-endpoint');",'raw network access'],
 ['credential-storage','apps/agent-portal/src/probe.ts',"export const probe = localStorage;",'banned boundary'],
 ['unsafe-html','packages/design-system/src/probe.ts',"export const probe = {dangerouslySetInnerHTML:{__html:'blocked'}};",'banned boundary'],
 ['computed-import','apps/iframe-checkout/src/probe.ts',"const name='test'; import(name);",'computed dynamic import'],
 ['checkout-worker','apps/iframe-checkout/src/probe.ts',"export const probe = navigator.serviceWorker;",'checkout includes']
];
const results=[];
for(const [id,relative,source,expected] of scenarios){const file=path.resolve(run,relative);if(!file.startsWith(run+path.sep))throw new Error('Probe path escaped');await writeFile(file,source);
 const result=invoke();const passed=result.status!==0&&result.stdout.includes(expected);results.push({id,result:passed?'EXPECTED_REJECTION':'FAIL',exitCode:result.status,stdout:result.stdout,stderr:result.stderr});await unlink(file);
 if(!passed)throw new Error(`Negative probe ${id} did not fail as required`);
}
const report={scope:'U0.03-AC01 isolated negative import/security probes',result:'PASS_SCOPED',createdAt:new Date().toISOString(),isolatedRoot:run,baselineExit:baseline.status,probes:results,limitation:'AST/syntax boundary test, not dynamic credential or deployment isolation proof'};
await writeFile('../delivery/ui/U00/followup-002/BOUNDARY-NEGATIVE-RESULTS.json',JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify({...report,probes:results.map(({id,result,exitCode})=>({id,result,exitCode}))},null,2));
