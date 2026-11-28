import {it,expect} from 'vitest';
import {readFileSync} from 'node:fs';
function luminance(hex:string){const rgb=hex.match(/[a-f0-9]{2}/gi)!.map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return .2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2];}
function ratio(a:string,b:string){const aa=luminance(a),bb=luminance(b);return(Math.max(aa,bb)+.05)/(Math.min(aa,bb)+.05);}
it('U0.02-AC01 shipped light token text and focus contrast',()=>{
 const css=readFileSync(new URL('../packages/design-system/src/styles.css',import.meta.url),'utf8');
 const vars=Object.fromEntries([...css.matchAll(/--([a-z-]+):#([a-f0-9]{6})/g)].map(m=>[m[1],m[2]]));
 for(const [text,bg] of [['ink','surface'],['muted','surface'],['muted','canvas'],['surface','accent'],['surface','danger'],['warning','warning-bg'],['danger','danger-bg'],['accent','accent-soft']])expect(ratio(vars[text],vars[bg]),`${text}/${bg}`).toBeGreaterThanOrEqual(4.5);
 expect(ratio(vars.focus,vars.surface)).toBeGreaterThanOrEqual(3);
});
