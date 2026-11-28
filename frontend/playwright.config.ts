import {defineConfig} from '@playwright/test';
export default defineConfig({testDir:'./tests/browser',fullyParallel:false,workers:1,timeout:30000,
 reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/browser-results.json'}]],
 use:{browserName:'chromium',channel:process.platform==='win32'?'msedge':undefined,headless:true,trace:'retain-on-failure'},
 webServer:[...['agent-portal','backoffice','saas-admin','iframe-checkout'].map((app,index)=>({command:`node tools/serve-artifacts.mjs ${app} ${4310+index}`,url:`http://127.0.0.1:${4310+index}`,reuseExistingServer:false,timeout:60000})),{command:'node tools/serve-dialog-harness.mjs',url:'http://127.0.0.1:4320',reuseExistingServer:false,timeout:60000}]
});
