from pathlib import Path
import sys,json,hashlib,itertools,copy,ast,builtins
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import catalog_reconciliation as c
import test_catalog_reconciliation as h
counts={}
def inc(name):counts[name]=counts.get(name,0)+1
def assess(p,group):
 inc(group);before=copy.deepcopy(p);r=c.assess_catalog(p)
 assert p==before and json.loads(r.metadata_json)==p and r.metadata_sha256==hashlib.sha256(r.metadata_json).hexdigest()
 assert (r.status,r.reference_status,r.tail_completeness,r.effect_authority,r.admission_authority,r.source_adoption)==('CLEANUP_PENDING','SUPPLIED_NOT_OPENED_OR_VERIFIED','NOT_PROVEN','NONE','NONE','NOT_ADOPTED')
 assert len(r.open_requirements)==len(set(r.open_requirements))==8
 assert [(d.code,d.locations) for d in r.discrepancies]==sorted(set((d.code,d.locations) for d in r.discrepancies))
 return r
def codes(r):return {x.code for x in r.discrepancies}

# Exact discrepancy oracle for all independently varied declaration/journal/tip
# sequence relationships. Other identity/hash fields remain coherent.
seq=(None,0,1,4,5,6,4096)
for m,j,td,ts in itertools.product(seq,repeat=4):
 p=h.sample();p['members'][0]['declared_sequence']=m;p['supplied_journals'][0]['sequence']=j;p['tips'][0].update(declared_sequence=td,supplied_sequence=ts)
 expected={'RECOVERY_WRITER_AUTHORITY_UNVERIFIED'}
 if m is None:expected.add('DECLARED_TIP_MISSING')
 if j is None:expected.add('JOURNAL_SEQUENCE_MISSING')
 elif m is not None and j!=m:expected.add('SUPPLIED_PREFIX_BEHIND_DECLARATION' if j<m else 'SUPPLIED_PREFIX_AHEAD_OF_DECLARATION')
 if td is None or ts is None:expected.add('TIP_DECLARATION_OR_REPORT_INCOMPLETE')
 elif td!=ts:expected.add('TIP_DECLARATION_REPORT_CONFLICT')
 else:expected.add('MATCHING_TIP_UNVERIFIED')
 if td!=m:expected.add('TIP_MEMBER_DECLARATION_CONFLICT')
 if ts!=j:expected.add('TIP_JOURNAL_REPORT_CONFLICT')
 r=assess(p,'sequence_quadruples');assert codes(r)==expected,(m,j,td,ts,codes(r),expected)

# Source/document ordering oracle, independent of the exported EDGES table.
steps=['LOAD_DECLARED_CATALOG','RETAIN_ORIGINAL_RECORDS','COMPARE_REGISTERED_MEMBERS','COMPARE_SUPPLIED_JOURNALS','COMPARE_SUPPLIED_TIPS','ASSESS_ORIGINAL_CLOCK','RECORD_RECOVERY_OWNER_GAP','RETAIN_PENDING']
valid=0
for order in itertools.permutations(steps):
 pos={v:i for i,v in enumerate(order)};v=[pos[s] for s in steps]
 good=v[0]<v[1]<v[2]<v[3]<v[4]<v[7] and v[1]<v[5]<v[7] and v[1]<v[6]<v[7]
 p=h.sample();p['steps']=list(order);r=assess(p,'all_step_permutations')
 assert ('STEP_ORDER_CONFLICT' not in codes(r))==good
 valid+=good
assert valid==20

for original,writer,evidence,authority,audit in itertools.product(('REPORTED_AVAILABLE','FAILED','EXITED','UNKNOWN'),(None,h.ident(7)),(None,h.ident(8)),('MISSING','SUPPLIED_UNVERIFIED'),(None,h.ident(9))):
 p=h.sample();p['recovery'].update(original_writer_state=original,proposed_writer_id=writer,authority_evidence_id=evidence,authority_status=authority,audit_report_id=audit)
 expected={'MATCHING_TIP_UNVERIFIED'}
 if original!='REPORTED_AVAILABLE':expected.add('ORIGINAL_WRITER_'+original)
 expected.add('RECOVERY_WRITER_AUTHORITY_MISSING' if writer is None or evidence is None or authority=='MISSING' else 'RECOVERY_WRITER_AUTHORITY_UNVERIFIED')
 if audit is None:expected.add('RECOVERY_AUDIT_REPORT_MISSING')
 assert codes(assess(p,'writer_responsibility_matrix'))==expected

for status,epoch,now in itertools.product(('SUPPLIED','UNAVAILABLE','EPOCH_LOST'),(None,h.ident(30),h.ident(99)),(None,0,99_999_999_999,100_000_000_000,1_899_999_999_999,1_900_000_000_000,2**63-1)):
 p=h.sample();p['clock'].update(status=status,epoch_id=epoch,monotonic_ns=now);expected={'MATCHING_TIP_UNVERIFIED','RECOVERY_WRITER_AUTHORITY_UNVERIFIED'}
 if status!='SUPPLIED' or epoch is None or now is None:expected.add('CURRENT_CLOCK_UNAVAILABLE_OR_EPOCH_LOST')
 if status=='SUPPLIED' and epoch is not None:
  if epoch!=h.ident(30):expected.add('ORIGINAL_CLOCK_EPOCH_UNRESOLVED')
  elif now is not None:
   if now>=1_900_000_000_000:expected.add('ORIGINAL_DEADLINE_REACHED_REPORTED')
   if now<100_000_000_000:expected.add('CLOCK_PREDATES_ORIGINAL_START')
 assert codes(assess(p,'clock_matrix'))==expected

# Preserve duplicate/contradictory rows and their original positions in a larger
# three-registry input. A new catalog ID never cures duplicated history.
p=h.sample();p['members']=[];p['retained_runs']=[];p['supplied_journals']=[];p['tips']=[]
for i in range(3):
 q=h.sample();reg=h.ident(100+i);run=h.ident(200+i);journal=h.ident(300+i)
 q['members'][0].update(registry_id=reg,run_id=run,journal_id=journal)
 q['retained_runs'][0]['run_id']=run;q['supplied_journals'][0].update(registry_id=reg,run_id=run,journal_id=journal)
 q['tips'][0].update(registry_id=reg,declared_tip_id=h.ident(400+i),supplied_tip_id=h.ident(400+i))
 for field in ('members','retained_runs','supplied_journals','tips'):p[field]+=q[field]
for field,duplicate,conflict in [('members','DUPLICATE_REGISTRY_MEMBERSHIP','CONFLICTING_REGISTRY_MEMBERSHIP'),('retained_runs','DUPLICATE_RETAINED_RUN','CONFLICTING_RETAINED_RUN'),('supplied_journals','DUPLICATE_JOURNAL_REPORT','CONFLICTING_JOURNAL_REPORT'),('tips','DUPLICATE_TIP_REPORT','CONFLICTING_TIP_REPORT')]:
 for order in itertools.permutations(range(3)):
  q=copy.deepcopy(p);q[field]=[q[field][i] for i in order];r=assess(q,'three_registry_permutations');assert codes(r)=={'MATCHING_TIP_UNVERIFIED','RECOVERY_WRITER_AUTHORITY_UNVERIFIED'}
  extra=copy.deepcopy(q[field][1]);q[field].insert(0,extra);r=assess(q,'duplicate_original_index_controls');issue=next(x for x in r.discrepancies if x.code==duplicate);assert issue.locations==(field+'[0]',field+'[2]') and conflict not in codes(r)
  if field=='retained_runs':q[field][0]['original_time']['started_unix_ms']+=1
  else:q[field][0][{'members':'creation_state','supplied_journals':'status','tips':'independence'}[field]]={'members':'UNCERTAIN','supplied_journals':'DAMAGED','tips':'UNKNOWN'}[field]
  r=assess(q,'conflict_original_index_controls');issue=next(x for x in r.discrepancies if x.code==conflict);assert issue.locations==(field+'[0]',field+'[2]')

def dictionaries(value,path=()):
 if type(value) is dict:
  yield path,value
  for k,v in value.items():yield from dictionaries(v,path+(k,))
 elif type(value) is list:
  for i,v in enumerate(value):yield from dictionaries(v,path+(i,))
for path,_ in dictionaries(h.sample()):
 q=h.sample();node=q
 for part in path:node=node[part]
 for i in range(256):node['B-DELETED-'+str(i)]=None
 for i in range(256):del node['B-DELETED-'+str(i)]
 assert c.assess_catalog(q)==c.assess_catalog(h.sample());inc('sparse_plain_dictionary_positive')

# Bound all collections together; duplicates remain fully represented and no
# maximum count is interpreted as complete resource/history coverage.
q=h.sample()
for name,n in [('members',64),('retained_runs',128),('supplied_journals',128),('tips',128),('steps',16)]:q[name]=[copy.deepcopy(q[name][0]) for i in range(n)]
maximum=assess(q,'combined_maximum_collections');assert len(maximum.metadata_json)<=262144
with patch('builtins.open',side_effect=AssertionError('no reference open')),patch.object(Path,'read_bytes',side_effect=AssertionError('no reference read')),patch.object(Path,'read_text',side_effect=AssertionError('no reference read')):
 r=c.assess_catalog(h.sample());inc('guarded_no_reference_read')
 for value in (r,c.CatalogAssessment(b'{}','0'*64,(),status='DESTROYED',effect_authority='APPROVED'),None):
  try:c.execute_catalog_recovery(value)
  except c.CatalogExecutionUnavailable:inc('executor_denials')
  else:raise AssertionError('executor accepted')
tree=ast.parse(Path(c.__file__).read_text());modules={n.module for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)}|{a.name for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names};assert modules=={'dataclasses','hashlib','json'}
(R/'independent-results.json').write_text(json.dumps({'counts':counts,'valid_partial_order_permutations':valid,'combined_maximum_metadata_bytes':len(maximum.metadata_json),'combined_maximum_discrepancies':len(maximum.discrepancies),'all_expected_controls_passed':True,'scope':'Pure metadata only; author sample helper reused with independent discrepancy/order/index oracles'},indent=2)+'\n',encoding='utf-8');print(json.dumps(counts,indent=2))
