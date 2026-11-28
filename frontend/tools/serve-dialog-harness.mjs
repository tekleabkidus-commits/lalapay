/** Local test-only Vite harness. Not an app entry or a production host. */
import {createServer} from 'vite';
const server=await createServer({configFile:false,root:'tests/harness/dialog',server:{host:'127.0.0.1',port:4320,strictPort:true}});
await server.listen();
