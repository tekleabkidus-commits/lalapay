import {defineConfig} from '@playwright/test';
import base from './playwright.config';
export default defineConfig({...base,
 reporter:[['list'],['json',{outputFile:'../delivery/ui/U00/repair-browser-results.json'}]]
});
