import {useEffect} from 'react';
/** App-supplied metadata text. No markup, focus change or app remount. */
export function DocumentTitle({title}:{title:string}){
 useEffect(()=>{document.title=title;},[title]);
 return null;
}
