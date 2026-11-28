import {AuthorityStore, IntentController, ImmutableStatementCache, type AuthorityIdentity, type AuthorityTicket, type Submission, type StatementIdentity} from '@lalapay/api-client';
import {RealtimeInvalidationBuffer, type RealtimeEnvelope} from '@lalapay/realtime-client';

export type LifecycleState = 'loading' | 'ready' | 'empty' | 'field-error' | 'not-found' | 'denied' | 'stale';
export const INITIAL_FIXTURE_AUTHORITY: AuthorityIdentity = Object.freeze({tenant:'fixture-tenant',subject:'fixture-agent',sessionInstance:'fixture-session'});
const resourceKey='lifecycle-record';
const observedAt='2026-09-10T15:00:00Z';

/** An app-owned local teaching fixture, not a wire adapter or authentication service. */
export class LifecycleFixture {
  readonly store=new AuthorityStore('agent-portal');
  readonly intent: IntentController;
  readonly statements=new ImmutableStatementCache(this.store);
  readonly realtime=new RealtimeInvalidationBuffer();
  #submission: Submission|undefined;
  #generation=this.realtime.reset();
  #unsubscribe: ()=>void;
  #state: LifecycleState='loading';
  #version=0;
  #revision=1;
  #hasUpdate=false;
  #eventSequence=0;
  #disposed=false;

  constructor(mintKey?:()=>string){
    this.intent=new IntentController(this.store,mintKey);
    this.#unsubscribe=this.store.onPurge(()=>{
      this.#submission=undefined;
      this.#generation=this.realtime.reset();
      this.#state='loading';this.#version=0;this.#revision=1;this.#hasUpdate=false;this.#eventSequence=0;
    });
  }
  get state(){return this.#state;}
  get revision(){return this.#revision;}
  get hasUpdate(){return this.#hasUpdate;}
  get submission(){return this.#submission;}
  get realtimeGeneration(){return this.#generation;}
  get resource(){return this.store.getResource(resourceKey);}
  get draft(){const draft=this.store.getDraft(resourceKey);return draft&&typeof draft==='object'&&!Array.isArray(draft)&&'reference' in draft?String(draft.reference):'';}
  get statementIdentity(): StatementIdentity {return {tenant:this.store.identity?.tenant??'',lineage:'fixture-lineage',day:'2026-09-10',reportKind:'fixture-report',revision:this.#revision,cursor:null};}
  get statement(){return this.statements.getArtifact(this.statementIdentity);}
  get notice(){return this.statements.getNotice(this.statementIdentity);}

  establish(identity:AuthorityIdentity=INITIAL_FIXTURE_AUTHORITY){
    this.#assertActive();this.store.switchAuthority(identity);
    // A new generation is mandatory even for the same tenant and a replacement session.
    this.#generation=this.realtime.reset(identity.tenant===INITIAL_FIXTURE_AUTHORITY.tenant?42:84);
  }
  clear(state:LifecycleState='loading'){this.#assertActive();this.store.clearAuthority();this.#state=state;}
  deliverResource(ticket:AuthorityTicket, version:number, empty=false){
    this.#assertActive();
    const accepted=this.store.acceptResource(ticket,resourceKey,{data:{amount:empty?null:'1000.00',currency:'ETB',reference:'Fixture record'},versions:{resource_version:version},fetchedAt:observedAt});
    if(accepted){this.#version=version;this.#state=empty?'empty':this.intent.snapshot().phase==='confirming'&&!this.draft.trim()?'field-error':'ready';}
    return accepted;
  }
  refresh(empty=false){
    this.#assertActive();if(!this.store.identity)return false;
    const accepted=this.deliverResource(this.store.beginRead(),this.#version+1,empty);
    if(accepted)this.statements.acceptArtifact(this.store.beginRead(),{...this.statementIdentity,revision:1},{rows:[{reference:'Saved fixture row',amount:'1000.00'}]});
    return accepted;
  }
  start(){
    this.#assertActive();
    if(['in-flight','checking-result','mfa-required','conflict'].includes(this.intent.snapshot().phase))throw new Error('Resolve the existing fixture intent first.');
    if(!this.store.identity)this.establish();
    this.refresh();this.store.setDraft(resourceKey,{reference:'Draft fixture'});
    this.intent.begin({reference:this.draft,amount:'1000.00',currency:'ETB'});
  }
  edit(reference:string){
    this.#assertActive();
    if(this.intent.snapshot().phase!=='confirming')throw new Error('Only an unsubmitted fixture draft can be edited.');
    this.store.setDraft(resourceKey,{reference});
    this.intent.begin({reference,amount:'1000.00',currency:'ETB'});
    const record=this.resource,data=record?.data;
    const empty=!!data&&typeof data==='object'&&!Array.isArray(data)&&'amount' in data&&data.amount===null;
    this.#state=!reference.trim()?'field-error':!record?'loading':empty?'empty':record.stale||!this.store.reachable?'stale':'ready';
  }
  submit(){
    this.#assertActive();if(this.#state!=='ready'||!this.draft.trim())throw new Error('Review a valid current fixture draft.');
    return this.#submission=this.intent.submit(resourceKey);
  }
  uncertain(){return !!this.#submission&&this.intent.uncertain(this.#submission);}
  processing(){return !!this.#submission&&this.intent.processing(this.#submission);}
  requireMfa(){return !!this.#submission&&this.intent.requireMfa(this.#submission);}
  retry(){return this.#submission=this.intent.retryUnchanged();}
  continueMfa(){return this.#submission=this.intent.continueMfa();}
  conflict(){
    if(!this.#submission||!this.intent.conflict(this.#submission))return false;
    this.#submission=undefined;this.refresh();return true;
  }
  reconfirm(){
    this.store.setDraft(resourceKey,{reference:'Refreshed fixture'});
    this.intent.confirmRefreshed({reference:this.draft,amount:'1000.00',currency:'ETB'});
  }
  reject(){
    if(!this.#submission||!this.intent.reject(this.#submission))return false;
    this.#submission=undefined;return true;
  }
  /** Explicit synthetic final-result control; a real adapter must verify its own finality. */
  finalResult(){
    if(!this.#submission||!this.intent.confirmServerSuccess(this.#submission,{source:'server-final',affectedResources:[resourceKey]}))return false;
    this.#submission=undefined;this.#state='stale';return true;
  }
  cancelDraft(){
    if(this.intent.snapshot().phase!=='confirming')throw new Error('Only an unsubmitted draft can be cancelled here.');
    this.intent.cancel();this.store.removeDraft(resourceKey);this.#submission=undefined;
  }
  offline(){if(this.store.identity){this.store.markApiUnreachable(this.store.beginRead());this.#state='stale';}}
  newerRevision(){if(this.store.identity)this.statements.acceptNotice(this.store.beginRead(),this.statementIdentity,{noticeReference:'fixture-notice',revision:2,correctionNotice:'A separate fixture revision is available.'});}
  viewNewRevision(){
    if(!this.store.identity||!this.store.reachable||!this.notice)return false;
    this.statements.acceptArtifact(this.store.beginRead(),{...this.statementIdentity,revision:2},{rows:[{reference:'Separate revised fixture row',amount:'900.00'}]});
    this.#revision=2;return true;
  }
  receiveEvent(generation:symbol,event:RealtimeEnvelope){
    const accepted=this.realtime.receive(generation,event,0);
    if(accepted)this.#hasUpdate=true;
    return accepted;
  }
  queueUpdate(){
    const sequence=++this.#eventSequence;
    return this.receiveEvent(this.#generation,{event_id:`fixture-event-${sequence}`,event_type:'withdrawal.payout_claimed',schema_version:1,tenant_id:this.store.identity?.tenant===INITIAL_FIXTURE_AUTHORITY.tenant?42:84,resource_type:'WITHDRAWAL',resource_id_ref:'WD-FIXTURE',resource_version:sequence,occurred_at:observedAt,payload:{}});
  }
  reconcile(){this.realtime.drain();this.realtime.reconciled();this.#hasUpdate=false;return this.refresh();}
  dispose(){
    if(this.#disposed)return;
    this.store.clearAuthority();this.#unsubscribe();this.intent.dispose();this.statements.dispose();this.realtime.reset();this.#disposed=true;
  }
  #assertActive(){if(this.#disposed)throw new Error('The fixture owner has been disposed.');}
}
