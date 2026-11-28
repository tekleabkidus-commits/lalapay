import {readdir,readFile,stat} from 'node:fs/promises';
import {gzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
const apps=['agent-portal','backoffice','saas-admin','iframe-checkout'];
const output=[];
for(const app of apps){const dir=`apps/${app}/dist`;await stat(`${dir}/index.html`);const assets=[];
 for(const name of await readdir(`${dir}/assets`)){const data=await readFile(`${dir}/assets/${name}`);assets.push({name,bytes:data.length,gzipBytes:gzipSync(data).length,sha256:createHash('sha256').update(data).digest('hex')});}
 output.push({app,assets,totalGzipBytes:assets.reduce((n,a)=>n+a.gzipBytes,0)});
}
console.log(JSON.stringify({check:'independent artifacts and measured sizes',result:'PASS',budgetStatus:'CONTRACT_REQUIRED: normative numeric checkout size budget not yet located/ratified; no invented release threshold',apps:output},null,2));
