import {defineConfig} from 'vite';
import {appCopy} from './src/app-copy.ts';
const title=appCopy.documentTitle.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
export default defineConfig({plugins:[{name:'app-document-title',transformIndexHtml(html){return html.replace('__LALAPAY_DOCUMENT_TITLE__',()=>title);}}],build:{manifest:true,target:'es2022'},server:{host:'127.0.0.1',strictPort:true}});
