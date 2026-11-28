from pathlib import Path
import sys,json,copy,stat,threading
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import transaction_coordinator as t
import transaction_filesystem as f
from test_transaction_filesystem import Kernel,Clock,ident,run,intent,confirmation
def owner(k):return t.TransactionCoordinator(ident(1),run(),storage=k.storage(),clock=Clock())
def finish(o,n=1):r=o.register_intent(intent(n));o.confirm_receipt(confirmation(r));return r
def failed(action):
 try:action()
 except t.TransactionFailure:return
 raise AssertionError('Unexpected success')
def pending(o):
 s=o.snapshot();assert s.pending_ownership and s.effect_authority==s.admission_authority=='NONE' and s.tip_independence=='NOT_PROVEN' and len(s.missing_integrations)==8
 return s
filesystems=[]
for target in f.LAYOUT:
 for root_magic in (0xEF53,0x58465342):
  for file_magic in (0xEF53,0x58465342,0x01021994,0x6969,0x794c7630):
   for device in (1,2):
    k=Kernel();k.nodes['store'].magic=root_magic
    def mutate(kind):
     if kind.startswith('open:') and kind[5:] in f.LAYOUT:
      name=kind[5:];node=k.nodes[k.links[('store',name)]];node.magic=root_magic
      if name==target:node.magic=file_magic;node.st_dev=device
    k.hook=mutate;allowed=file_magic==root_magic and device==1
    with k.install():
     if allowed:o=owner(k);finish(o);pending(o);o.close()
     else:failed(lambda:owner(k))
    key=k.links[('store',target)];assert allowed or ('lock:'+key not in k.events and 'write:'+target not in k.events and k.bytes()[target]==b'')
    assert k.handles=={};filesystems.append({'file':target,'root_magic':root_magic,'file_magic':file_magic,'device':device,'allowed':allowed,'rejected_before_target_lock_or_write':not allowed})
custody=[]
for target in f.LAYOUT:
 for field,value in [('st_mode',stat.S_IFIFO|0o600),('st_mode',stat.S_IFCHR|0o600),('st_mode',stat.S_IFLNK|0o600),('st_mode',stat.S_IFREG|0o640),('st_uid',999),('st_nlink',2),('st_size',1)]:
  k=Kernel()
  def mutate(kind):
   if kind=='open:'+target:setattr(k.nodes[k.links[('store',target)]],field,value)
  k.hook=mutate
  with k.install():failed(lambda:owner(k))
  key=k.links[('store',target)];assert 'lock:'+key not in k.events and 'write:'+target not in k.events and k.handles=={}
  custody.append({'file':target,'field':field,'value':value,'denied_before_lock_or_write':True})
tampering=[]
for target in f.LAYOUT:
 for trigger in ('before_operation','write:membership.jsonl','sync:membership.jsonl','sync:store'):
  k=Kernel();did=[]
  with k.install():
   o=owner(k);finish(o);prior=k.bytes();assert prior[target]
   def tamper(kind=None):
    if not did and (trigger=='before_operation' or kind==trigger):
     node=k.nodes[k.links[('store',target)]];node.data=bytes([node.data[0]^1])+node.data[1:];did.append(True)
   if trigger=='before_operation':tamper()
   else:k.hook=tamper
   failed(lambda:o.register_intent(intent(2)));s=pending(o);assert did==[True] and s.state=='TERMINAL_UNCERTAIN_PENDING' and not json.loads(s.attempts[-1])['acknowledged_streams']
   changed=k.bytes();k.hook=None;failed(lambda:o.register_intent(intent(3)));assert k.bytes()==changed and k.handles=={}
   tampering.append({'file':target,'trigger':trigger,'same_length_mutation_detected':True,'membership_ack_denied':True})
closes=[]
for ordinal in range(1,10):
 for when in ('before','after'):
  for error in (OSError,KeyboardInterrupt,SystemExit):
   k=Kernel()
   with k.install():
    o=owner(k);finish(o);original=k.bytes();fds=set(k.handles);assert len(fds)==9;session=o._session;directory=session._directory
    k.fault_at=k.count+ordinal;k.fault_when=when;k.error=error;count=k.count;caught=None
    try:o.close()
    except BaseException as e:caught=type(e)
    assert caught==(None if error is OSError else error),(ordinal,when,error,caught)
    assert k.count-count==9 and len(k.handles)==(1 if when=='before' else 0) and k.bytes()==original
    assert any(x['kind']=='close.uncertain' for x in json.loads(session.snapshot())['events'])
    assert any(json.loads(x)['kind']=='owner.close.uncertain' for x in o.snapshot().events)
    count=k.count;o.close();session.close();directory.close();assert k.count==count
    closes.append({'ordinal':ordinal,'fault':when,'error':error.__name__,'known_closes_attempted_once':9,'remaining_uncertain_handles':len(k.handles),'no_descriptor_retry':True})
assert len(filesystems)==120 and sum(x['allowed'] for x in filesystems)==12 and len(custody)==42 and len(tampering)==24 and len(closes)==54
(R/'descriptor-controls-results.json').write_text(json.dumps({'own_file_filesystem_device_matrix':filesystems,'created_type_custody_matrix':custody,'retained_byte_tampering':tampering,'close_uncertainty':closes,'scope':'Synthetic descriptors and Linux reports only; known handles close once, before-close faults retain uncertain handles; no actual Linux I/O.'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'filesystem_device_cases':len(filesystems),'positive':12,'denied_before_target_lock':108,'created_type_custody_cases':42,'same_length_tamper_cases':24,'all9_close_positions':len(closes)},indent=2))
