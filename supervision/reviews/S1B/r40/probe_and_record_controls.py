from pathlib import Path
import sys,json,copy,hashlib
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import transaction_coordinator as t
import transaction_filesystem as f
from test_transaction_filesystem import Kernel,Clock,ident,run,intent,confirmation
def make(k):return t.TransactionCoordinator(ident(1),run(),storage=k.storage(),clock=Clock())
def finish(o,n=1):r=o.register_intent(intent(n));o.confirm_receipt(confirmation(r));return r
class ProbeKernel(Kernel):
 def __init__(self):self.trace=[];self.probe_fault=None;self.probe_when='before';self.probe_fired=False;super().__init__()
 def call(self,label,action):
  self.trace.append(label);at=len(self.trace)
  if at==self.probe_fault and self.probe_when=='before':self.probe_fired=True;raise OSError('B descriptor probe failure')
  result=action()
  if at==self.probe_fault and self.probe_when=='after':self.probe_fired=True;raise OSError('B descriptor probe failure')
  return result
 def fstat(self,fd):return self.call('fstat:'+self.name(fd),lambda:super(ProbeKernel,self).fstat(fd))
 def stat(self,name,**kwargs):return self.call('stat:'+name,lambda:super(ProbeKernel,self).stat(name,**kwargs))
 def scandir(self,fd):return self.call('scandir:'+self.name(fd),lambda:super(ProbeKernel,self).scandir(fd))
 def disk(self,fd):return self.call('fstatfs:'+self.name(fd),lambda:super(ProbeKernel,self).disk(fd))
 def pread(self,fd,count,offset):return self.call('pread:'+self.name(fd),lambda:super(ProbeKernel,self).pread(fd,count,offset))
baseline=ProbeKernel()
with baseline.install():o=make(baseline);finish(o);finish(o,2);trace=baseline.trace.copy();o.close()
positions=set()
for label in set(trace):
 indices=[i+1 for i,x in enumerate(trace) if x==label];positions.update((indices[0],indices[-1]))
probes=[]
for at in sorted(positions):
 for when in ('before','after'):
  k=ProbeKernel();k.probe_fault=at;k.probe_when=when;o=None
  with k.install():
   try:o=make(k);finish(o);finish(o,2);raise AssertionError('Probe failure returned success')
   except t.TransactionFailure:pass
   assert k.probe_fired and k.handles=={}
   if o is not None:
    s=o.snapshot();assert s.state=='TERMINAL_UNCERTAIN_PENDING' and s.pending_ownership and s.effect_authority==s.admission_authority=='NONE'
    prior=k.bytes();attempts=s.attempts;k.probe_fault=None
    try:o.register_intent(intent(3));raise AssertionError('Disabled owner returned')
    except t.TransactionFailure:pass
    assert k.bytes()==prior and o.snapshot().attempts==attempts
  probes.append({'baseline_call':at,'probe':trace[at-1],'fault':when,'known_handles_closed':True,'retained_files':len(k.bytes()),'returned_owner':o is not None})
k=Kernel()
with k.install():
 o=make(k);finish(o);original={s:k.bytes()[s+'.jsonl'] for s in t.STREAMS};o.close()
def altered(value):
 if type(value) is int:return value+1
 if type(value) is bool:return not value
 if type(value) is str:return 'f'*len(value) if value!='f'*len(value) else 'e'*len(value)
 return None
cases=[]
for stream in t.STREAMS:
 p=json.loads(original[stream]);raw=original[stream];mutations=[]
 for field in ('format','namespace_id','owner_token','declared_store_id','stream','sequence','previous_record_sha256'):
  row=copy.deepcopy(p);row[field]=altered(row[field]);mutations.append(('top.'+field,t._canonical(row)+b'\n'))
 for field in ('operation_id','resource_id'):
  row=copy.deepcopy(p);row[field]='z'*32;mutations.append(('top.'+field,t._canonical(row)+b'\n'))
 for field in p['original_run']:
  row=copy.deepcopy(p);row['original_run'][field]=altered(row['original_run'][field]);mutations.append(('original_run.'+field,t._canonical(row)+b'\n'))
 for field in p['payload']:
  row=copy.deepcopy(p);row['payload'][field]=altered(row['payload'][field])
  if stream=='membership' and field=='public_intent_sha256':row['payload'][field]='z'*64
  mutations.append(('payload.'+field,t._canonical(row)+b'\n'))
 mutations.extend([('duplicate_top',raw.replace(b'{',b'{"format":"LPFXTXN1",',1)),('duplicate_payload',raw.replace(b'"payload":{',b'"payload":{"B-duplicate":1,"B-duplicate":2,',1)),('extra_top',t._canonical(dict(p,extra=1))+b'\n'),('missing_top',t._canonical({k:v for k,v in p.items() if k!='namespace_id'})+b'\n'),('no_lf',raw[:-1]),('crlf',raw[:-1]+b'\r\n'),('extra_lf',raw+b'\n'),('leading_space',b' '+raw),('nonascii',b'\xff'+raw),('oversize',b' '*8193)])
 for label,bad in mutations:
  k=Kernel();idx=t.STREAMS.index(stream)
  with k.install():
   session=k.storage().open_new(ident(1),t._canonical(run()))
   for preceding in t.STREAMS[:idx]:session.append_and_acknowledge(preceding,original[preceding],expected_sequence=1,previous_record_sha256=t.ZERO)
   prior=k.bytes();before_events=json.loads(session.snapshot())['events']
   try:session.append_and_acknowledge(stream,bad,expected_sequence=1,previous_record_sha256=t.ZERO);raise AssertionError('Malformed record accepted: '+stream+' '+label)
   except t.TransactionFailure:pass
   state=json.loads(session.snapshot());assert state['failed'] and state['closed'] and state['pending_ownership'] and state['effect_authority']==state['admission_authority']=='NONE'
   assert k.bytes()==prior and k.handles=={} and len([e for e in state['events'] if e['kind']=='ack.produced'])==idx
   cases.append({'stream':stream,'mutation':label,'prior_streams_preserved':idx,'no_append_or_ack':True})
assert len(cases)==132
(R/'probe-and-record-controls-results.json').write_text(json.dumps({'baseline_metadata_probe_calls':len(trace),'distinct_probe_labels':len(set(trace)),'first_and_last_probe_cuts':probes,'malformed_record_cases':cases,'scope':'Simulated first/last fstat/stat/scandir/fstatfs/pread failure boundaries and raw public grammar/binding checks, no Linux qualification.'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'baseline_probe_calls':len(trace),'distinct_labels':len(set(trace)),'before_after_first_last_cuts':len(probes),'malformed_records':len(cases)},indent=2))
