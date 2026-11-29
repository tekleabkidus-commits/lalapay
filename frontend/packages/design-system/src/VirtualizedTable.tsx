import {useCallback,useId,useLayoutEffect,useRef,useState,type CSSProperties,type ReactNode} from 'react';
import {defaultRangeExtractor,useVirtualizer,type Range} from '@tanstack/react-virtual';
import {Button,ErrorSummary,Field} from './primitives';
import './virtualized-table.css';

export interface CollectionRow {key:string;cells:readonly ReactNode[]}
export interface VirtualizedTableText {
 viewMode:string; scrolling:string; pages:string; previous:string; next:string;
 jumpLabel:string; jumpHint:string; jumpAction:string; invalidJump:string; invalidJumpTitle:string; jumpFailure?:string;
 loading:string; empty:string; error:string; stale:string; retry:string;
 range:(first:number,last:number,total:number|null)=>string;
}
export interface VirtualizedTableProps {
 caption:string; columns:readonly string[]; rows:readonly CollectionRow[];
 /** Caller-owned query/window identity; changing it discards measured sizes and resets local paging. */
 windowKey:string;
 /** Total data rows from the owner, excluding the header; null means unknown. */
 totalRows:number|null;
 /** Zero-based absolute position of the first row in this supplied contiguous window. */
 startIndex?:number;
 /** A caller-owned open detail may need its original row to remain measurable for return navigation. */
 retainedRowKey?:string;
 state:'ready'|'loading'|'error'|'stale';
 text:VirtualizedTableText; onRetry:()=>void;
}

/** Presentation of one caller-owned retained window. No fetching, filtering, sorting or authority inference. */
export function VirtualizedTable({caption,columns,rows,windowKey,totalRows,startIndex=0,retainedRowKey,state,text,onRetry}:VirtualizedTableProps){
 const id=useId(),viewport=useRef<HTMLDivElement>(null),rowElements=useRef(new Map<string,HTMLDivElement>()),jumpOrigin=useRef<Element|null>(null);
 const [mode,setMode]=useState<'scrolling'|'pages'>('scrolling'),[page,setPage]=useState(0),[jump,setJump]=useState(''),[jumpError,setJumpError]=useState(false);
 const [jumpFailed,setJumpFailed]=useState(false);
 const [focusedKey,setFocusedKey]=useState<string|null>(null),[target,setTarget]=useState<string|null>(null);
 const visibleRows=state==='loading'||state==='error'?[]:rows;
 const count=visibleRows.length,pageSize=25,pageCount=Math.max(1,Math.ceil(count/pageSize)),currentPage=Math.min(page,pageCount-1);
 const focusedIndex=visibleRows.findIndex(row=>row.key===focusedKey),targetIndex=visibleRows.findIndex(row=>row.key===target);
 const retainedIndex=retainedRowKey===undefined?-1:visibleRows.findIndex(row=>row.key===retainedRowKey);
 const getItemKey=useCallback((index:number)=>visibleRows[index].key,[visibleRows]);
 const rangeExtractor=useCallback((range:Range)=>Array.from(new Set([...defaultRangeExtractor(range),...([focusedIndex,targetIndex,retainedIndex].filter(index=>index>=0))])).sort((a,b)=>a-b),[focusedIndex,targetIndex,retainedIndex]);
 const virtualizer=useVirtualizer({count,getScrollElement:()=>viewport.current,estimateSize:()=>240,overscan:3,getItemKey,rangeExtractor,enabled:mode==='scrolling'&&count>0});
 const items=virtualizer.getVirtualItems();
 // A replaced retained window must not accumulate measurements or detached element references.
 useLayoutEffect(()=>{virtualizer.measure();virtualizer.measureElement(null);virtualizer.scrollToOffset(0);setPage(0);setTarget(null);setJumpError(false);setJumpFailed(false);},[virtualizer,windowKey]);
 useLayoutEffect(()=>{virtualizer.measureElement(null);},[virtualizer,rows]);
 // Keep a caller-owned detail on the correct page if its current ordinal changes.
 useLayoutEffect(()=>{
  if(mode==='pages'&&retainedIndex>=0)setPage(Math.floor(retainedIndex/pageSize));
 },[mode,retainedIndex]);
 // Width changes invalidate off-screen estimates. Mounted row size changes are measured by ResizeObserver.
 useLayoutEffect(()=>{
  const element=viewport.current;if(!element)return;
  let width=element.clientWidth;
  const observer=new ResizeObserver(()=>{if(element.clientWidth!==width){width=element.clientWidth;virtualizer.measure();}});
  observer.observe(element);return()=>observer.disconnect();
 },[virtualizer]);
 useLayoutEffect(()=>{
  const outsidePage=mode==='pages'&&(focusedIndex<currentPage*pageSize||focusedIndex>=(currentPage+1)*pageSize);
  if(focusedKey!==null&&(focusedIndex<0||outsidePage)){
   // A page reset can unmount a still-present data row. Only recover focus lost by that removal.
   if(document.activeElement===document.body||document.activeElement===viewport.current)viewport.current?.focus();
   setFocusedKey(null);
  }
  if(target!==null&&targetIndex<0)setTarget(null);
 },[focusedKey,focusedIndex,target,targetIndex,mode,currentPage]);
 useLayoutEffect(()=>{
  if(target===null||targetIndex<0)return;
  const origin=jumpOrigin.current;
  if(document.activeElement!==origin){setTarget(null);return;}
  let frame=0,stableFrames=0,cancelled=false;const started=performance.now();
  const position=()=>{
   const element=rowElements.current.get(target),view=viewport.current;
   if(!element||!view)return false;
   if(mode==='scrolling')virtualizer.scrollToIndex(targetIndex,{align:'start',behavior:'auto'});
   else element.scrollIntoView({block:'nearest',behavior:'instant'});
   return true;
  };
  const settle=()=>{
   if(cancelled)return;
   const element=rowElements.current.get(target),view=viewport.current;
   const row=element?.getBoundingClientRect(),box=view?.getBoundingClientRect();
   const visible=!!row&&!!box&&box.height>2&&row.top>=box.top-1&&row.top<box.bottom-1&&(row.height>box.height-2||row.bottom<=box.bottom+1);
   stableFrames=visible?stableFrames+1:0;
   if(stableFrames>=2&&element){element.scrollIntoView({block:'nearest',behavior:'instant'});element.focus({preventScroll:true});setTarget(null);return;}
   if(performance.now()-started>5000){setJumpFailed(true);setTarget(null);view?.focus();return;}
   if(!visible)position();
   frame=requestAnimationFrame(settle);
  };
  // A pinned element is only a render prerequisite. Complete the jump after visible measured layout.
  const cancel=()=>{cancelled=true;cancelAnimationFrame(frame);setTarget(null);};
  const focusChanged=(event:FocusEvent)=>{if(event.target!==origin&&!rowElements.current.get(target)?.contains(event.target as Node))cancel();};
  position();frame=requestAnimationFrame(settle);
  document.addEventListener('keydown',cancel,true);document.addEventListener('pointerdown',cancel,true);document.addEventListener('wheel',cancel,true);
  document.addEventListener('focusin',focusChanged,true);
  return()=>{cancelled=true;cancelAnimationFrame(frame);document.removeEventListener('keydown',cancel,true);document.removeEventListener('pointerdown',cancel,true);document.removeEventListener('wheel',cancel,true);document.removeEventListener('focusin',focusChanged,true);};
 },[target,targetIndex,mode,currentPage,virtualizer,windowKey]);
 const first=mode==='pages'?currentPage*pageSize:virtualizer.range?.startIndex??0;
 const last=mode==='pages'?Math.min(count,first+pageSize)-1:virtualizer.range?.endIndex??-1;
 const shown=mode==='pages'?visibleRows.slice(first,first+pageSize).map((row,index)=>({row,index:first+index,top:undefined})):items.map(item=>({row:visibleRows[item.index],index:item.index,top:item.start}));
 function go(){
  const number=/^\d+$/.test(jump)?Number(jump):NaN;
  if(!Number.isSafeInteger(number)||number<1||number>count){setJumpError(true);return;}
  jumpOrigin.current=document.activeElement;
  setJumpError(false);setJumpFailed(false);setPage(Math.floor((number-1)/pageSize));setTarget(visibleRows[number-1].key);
 }
 return <section className="virtual-collection" aria-labelledby={`${id}-caption`}>
  <h3 id={`${id}-caption`}>{caption}</h3>
  <div className="collection-controls">
   <fieldset><legend>{text.viewMode}</legend>{(['scrolling','pages'] as const).map(value=><label key={value}><input type="radio" name={`${id}-mode`} checked={mode===value} onChange={()=>{setPage(Math.floor(first/pageSize));setMode(value);setTarget(null);}}/>{text[value]}</label>)}</fieldset>
   <form onSubmit={event=>{event.preventDefault();go();}}>
    <div>{jumpError&&<ErrorSummary title={text.invalidJumpTitle} errors={[{id:`${id}-jump`,text:text.invalidJump}]}/>}<Field id={`${id}-jump`} label={text.jumpLabel} hint={text.jumpHint} error={jumpError?text.invalidJump:undefined} inputMode="numeric" value={jump} onChange={event=>setJump(event.target.value)} disabled={!count}/></div><Button type="submit" disabled={!count}>{text.jumpAction}</Button>
   </form>
  </div>
  <p role="status" aria-live="polite">{state==='loading'?text.loading:state==='error'?text.error:count?text.range(startIndex+first+1,startIndex+last+1,totalRows):text.empty}</p>
  {jumpFailed&&<p role="alert">{text.jumpFailure??text.error}</p>}
  {state==='stale'&&<p className="collection-stale" role="status">{text.stale}</p>}
  {(state==='error'||state==='stale')&&<Button onClick={onRetry}>{text.retry}</Button>}
  <div role="region" aria-label={caption}>
   <div role="table" aria-label={caption} aria-colcount={columns.length} aria-rowcount={totalRows===null?-1:totalRows+1} aria-busy={state==='loading'} style={{'--collection-columns':columns.length} as CSSProperties}>
    <div role="rowgroup" className="collection-header"><div role="row" aria-rowindex={1} className="collection-row">{columns.map((column,index)=><div role="columnheader" key={index}>{column}</div>)}</div></div>
    <div ref={viewport} className={`collection-viewport collection-viewport--${mode}`} tabIndex={0} role="rowgroup">
    <div role="presentation" className="collection-body" style={mode==='scrolling'?{height:virtualizer.getTotalSize()}:undefined}>
     {shown.map(({row,index,top})=><div key={row.key} data-index={index} data-row-key={row.key} role="row" aria-rowindex={startIndex+index+2} tabIndex={-1}
      ref={element=>{
       if(element)rowElements.current.set(row.key,element);else rowElements.current.delete(row.key);
       // Measurement may notify the React adapter synchronously; run it after the ref commit.
       if(mode==='scrolling'){if(element)queueMicrotask(()=>{if(element.isConnected)virtualizer.measureElement(element);});else virtualizer.measureElement(null);}
      }}
      onFocusCapture={()=>setFocusedKey(row.key)} onBlurCapture={event=>{if(!event.currentTarget.contains(event.relatedTarget))setFocusedKey(null);}}
      className="collection-row" style={top===undefined?undefined:{position:'absolute',insetBlockStart:top,inlineSize:'100%'}}>
      {row.cells.map((cell,column)=><div role="cell" key={column}><span className="collection-card-label" aria-hidden="true">{columns[column]}</span>{cell}</div>)}
     </div>)}
    </div>
    </div>
   </div>
  </div>
  {mode==='pages'&&<div className="inline collection-pagination"><Button disabled={currentPage===0||!count} onClick={()=>setPage(currentPage-1)}>{text.previous}</Button><Button disabled={currentPage===pageCount-1||!count} onClick={()=>setPage(currentPage+1)}>{text.next}</Button></div>}
 </section>;
}
