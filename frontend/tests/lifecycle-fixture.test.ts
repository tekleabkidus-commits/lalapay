import {describe,it,expect} from 'vitest';
import {LifecycleFixture,INITIAL_FIXTURE_AUTHORITY} from '../apps/agent-portal/src/lifecycle-fixture';
import type {RealtimeEnvelope} from '@lalapay/realtime-client';
function setup(){let serial=0;const model=new LifecycleFixture(()=>`00000000-0000-4000-8000-${String(++serial).padStart(12,'0')}`);model.start();return model;}
const event:RealtimeEnvelope={event_id:'late-fixture-event',event_type:'withdrawal.payout_claimed',schema_version:1,tenant_id:42,resource_type:'WITHDRAWAL',resource_id_ref:'WD-FIXTURE',resource_version:20,occurred_at:'fixture-time',payload:{amount:'untrusted-event-payload'}};

describe('composed U0 lifecycle fixture',()=>{
  it('two views share owned immutable server truth while edits only change the draft and intent',()=>{
    const m=setup(),first=m.resource,second=m.resource;
    expect(first).toBe(second);expect(Object.isFrozen(first?.data)).toBe(true);
    m.edit('Corrected draft');expect(m.draft).toBe('Corrected draft');expect(m.resource).toBe(first);
    m.refresh();expect(m.resource).not.toBe(first);expect(m.resource).toBe(m.resource);
    const request=m.submit().request;expect(request.versions).toEqual({resource_version:2});expect(request.payload).toEqual({reference:'Corrected draft',amount:'1000.00',currency:'ETB'});expect(m.draft).toBe('');
    expect(request.idempotencyKey).toBe('00000000-0000-4000-8000-000000000002');
  });
  it('unchanged retry/MFA keeps exact request while stale recovery never dispatches',()=>{
    const m=setup(),original=m.submit();expect(m.uncertain()).toBe(true);m.offline();
    expect(m.resource?.stale).toBe(true);expect(m.resource?.fetchedAt).toBe('2026-09-10T15:00:00Z');expect(()=>m.retry()).toThrow();
    m.refresh();expect(m.submission).toBe(original);expect(m.intent.snapshot().phase).toBe('checking-result');
    const retry=m.retry();expect(retry.request).toBe(original.request);expect(m.requireMfa()).toBe(true);
    const continued=m.continueMfa();expect(continued.request).toBe(original.request);expect(continued).not.toBe(retry);
    expect(m.intent.confirmServerSuccess(original,{source:'server-final',affectedResources:[]})).toBe(false);expect(m.intent.snapshot().phase).toBe('in-flight');
  });
  it('in-flight409 differs from stale conflict, with explicit new confirmation after refreshed facts',()=>{
    const m=setup(),original=m.submit();m.processing();expect(m.intent.snapshot()).toMatchObject({phase:'checking-result',recovery:'processing',hasPendingKey:true});
    expect(m.retry().request).toBe(original.request);m.conflict();
    expect(m.intent.snapshot()).toMatchObject({phase:'conflict',hasPendingKey:false});expect(m.submission).toBeUndefined();expect(m.resource?.stale).toBe(false);
    expect(()=>m.submit()).toThrow();m.reconfirm();const next=m.submit();expect(next.request.idempotencyKey).not.toBe(original.request.idempotencyKey);expect(next.request.versions).toEqual({resource_version:2});
  });
  it('unsubmitted cancel clears draft; definitive outcomes retire the request and only final fixture invalidates',()=>{
    const m=setup();m.cancelDraft();expect(m.draft).toBe('');expect(m.intent.snapshot()).toMatchObject({phase:'terminal',outcome:'cancelled',hasPendingKey:false});
    m.start();m.submit();m.reject();expect(m.intent.snapshot()).toMatchObject({outcome:'rejected',hasPendingKey:false});expect(m.submission).toBeUndefined();
    m.start();m.submit();expect(()=>m.cancelDraft()).toThrow();expect(()=>m.start()).toThrow();m.finalResult();expect(m.intent.snapshot()).toMatchObject({outcome:'confirmed-success',hasPendingKey:false});expect(m.resource?.stale).toBe(true);expect(m.submission).toBeUndefined();
  });
  it.each(['logout','expiry','tenant','subject','session'] as const)('purges every composed store, owner reference and old arrival on %s',kind=>{
    const m=setup(),ticket=m.store.beginRead(),generation=m.realtimeGeneration,submission=m.submit();m.uncertain();
    m.store.setDraft('another-draft',{reference:'old private fixture'});m.newerRevision();m.queueUpdate();const identity=m.statementIdentity;
    expect(m.statement).toBeDefined();expect(m.notice).toBeDefined();expect(m.hasUpdate).toBe(true);
    if(kind==='logout'||kind==='expiry')m.clear();else m.establish({...INITIAL_FIXTURE_AUTHORITY,...(kind==='tenant'?{tenant:'different-fixture-tenant'}:kind==='subject'?{subject:'other-subject'}:{sessionInstance:'other-session'})});
    expect(m.store.resourceCount).toBe(0);expect(m.store.draftCount).toBe(0);expect(m.resource).toBeUndefined();expect(m.draft).toBe('');expect(m.statement).toBeUndefined();expect(m.notice).toBeUndefined();expect(m.statements.getArtifact(identity)).toBeUndefined();
    expect(m.intent.snapshot()).toEqual({phase:'idle',hasPendingKey:false});expect(m.submission).toBeUndefined();expect(m.hasUpdate).toBe(false);expect(m.realtime.drain()).toEqual([]);
    if(!m.store.identity)m.establish();m.refresh();const current=m.resource;
    expect(m.deliverResource(ticket,999)).toBe(false);expect(m.statements.acceptArtifact(ticket,identity,{rows:['late-secret']})).toBe(false);expect(m.receiveEvent(generation,event)).toBe(false);expect(m.intent.confirmServerSuccess(submission,{source:'server-final',affectedResources:[]})).toBe(false);expect(m.resource).toBe(current);expect(m.hasUpdate).toBe(false);
  });
  it('a notice and realtime invalidation cannot patch a pinned statement or a financial resource',()=>{
    const m=setup(),pinned=m.statement,identity=m.statementIdentity,resource=m.resource;m.newerRevision();m.queueUpdate();
    expect(m.statement).toBe(pinned);expect(m.resource).toBe(resource);expect(m.revision).toBe(1);expect(m.notice?.revision).toBe(2);
    expect(m.viewNewRevision()).toBe(true);expect(m.revision).toBe(2);expect(m.statement).toEqual({rows:[{reference:'Separate revised fixture row',amount:'900.00'}]});expect(m.statements.getArtifact(identity)).toBe(pinned);
    m.reconcile();expect(m.hasUpdate).toBe(false);expect(m.intent.snapshot().phase).toBe('confirming');expect(m.submission).toBeUndefined();
  });
  it('instances cannot exchange read tickets or pending events even under matching fixture labels',()=>{
    const a=setup(),b=setup(),ticket=a.store.beginRead();a.queueUpdate();
    expect(b.deliverResource(ticket,99)).toBe(false);expect(b.receiveEvent(a.realtimeGeneration,event)).toBe(false);a.clear();expect(b.resource).toBeDefined();expect(b.intent.snapshot().phase).toBe('confirming');
  });
  it('empty and invalid draft are distinct from zero; unavailable/denied clears rendered source material',()=>{
    const m=setup();m.edit(' ');expect(m.state).toBe('field-error');expect(()=>m.submit()).toThrow();m.refresh();expect(m.state).toBe('field-error');expect(()=>m.submit()).toThrow();m.edit('New draft');m.refresh(true);expect(m.resource?.data).toMatchObject({amount:null});expect(m.state).toBe('empty');m.edit('Another draft');expect(m.state).toBe('empty');expect(()=>m.submit()).toThrow();
    m.clear('not-found');expect(m.state).toBe('not-found');expect(m.resource).toBeUndefined();m.start();m.clear('denied');expect(m.draft).toBe('');expect(m.statement).toBeUndefined();expect(m.notice).toBeUndefined();expect(m.state).toBe('denied');
  });
  it('disposal clears the owner and blocks further establishment or old responses',()=>{
    const m=setup(),ticket=m.store.beginRead();m.submit();m.newerRevision();m.queueUpdate();m.dispose();m.dispose();
    expect(m.store.identity).toBeUndefined();expect(m.intent.snapshot()).toEqual({phase:'idle',hasPendingKey:false});expect(m.submission).toBeUndefined();expect(m.realtime.drain()).toEqual([]);expect(()=>m.establish()).toThrow();expect(()=>m.deliverResource(ticket,99)).toThrow();
  });
});
