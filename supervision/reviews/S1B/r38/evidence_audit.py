from pathlib import Path
import json,hashlib,difflib,re
R=Path(__file__).resolve().parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-038';B=Q.parent/'S1A-REQ-037';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((Q/'work/persistent-registry/CATALOG038-PRESERVATION.json').read_text());prefixes=[]
for row in proof['pre_A44_live_records']:
 raw=(Q/row['path']).read_bytes();assert hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256'] and hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==(B/row['path']).read_bytes()
 prefixes.append({'path':row['path'],'original_REQ037_bytes':row['before_bytes'],'A43_prefix_sha256':row['after_sha256'],'A43_prefix_bytes':row['after_bytes']})
handoffs=[p.read_bytes() for p in R.glob('handoff-*.md')];assert len(handoffs)==15 and len(set(handoffs))==1
initial=(Q/'work/persistent-registry/copy038-initial-before-test.py').read_text();final=(R/'candidate-fixture/test_catalog_reconciliation.py').read_text()
diff=''.join(difflib.unified_diff(initial.splitlines(True),final.splitlines(True),fromfile='retained_initial_before',tofile='final'))
assert initial.count('self.assertEqual(0,key.calls);cases+=1')==2
needle='with self.subTest(path=path,deleted=deleted):\n                    p=sample();'
assert initial.count(needle)==1
expected=initial.replace(needle,'with self.subTest(path=path,deleted=deleted):\n                    cases+=1\n                    p=sample();')
needle='self.assertEqual(0,key.calls);cases+=1\n        self.assertEqual(36,cases)'
assert expected.count(needle)==1
expected=expected.replace(needle,'self.assertEqual(0,key.calls)\n        self.assertEqual(36,cases)');assert expected==final
(R/'initial-helper-counter-only.diff').write_text(diff,encoding='utf-8')
logs=[]
for meta in sorted((Q/'evidence/e0/resumed/commands').glob('*.json')):
 record=json.loads(meta.read_text());raw=meta.with_suffix('.log').read_text();assert sha(meta.with_suffix('.log'))==record['log_sha256']
 fails=re.findall(r'^FAIL: (.*)$',raw,re.M);callbacks=[f for f in fails if '(path=' in f];tally=[f for f in fails if '(path=' not in f]
 logs.append({'receipt':meta.name,'receipt_fields':list(record),'command':{k:v for k,v in record.items() if k in ['argv','cwd','exit_code','python_version','platform','runtime','command','executable']},'callback_failures':len(callbacks),'tally_failures':len(tally),'summary':raw[-140:],'raw_sha256':sha(meta.with_suffix('.log'))})
assert [(x['callback_failures'],x['tally_failures']) for x in logs]==[(27,1),(27,0),(0,0)]
assert all('(path=' in f for f in re.findall(r'^FAIL: (.*)$',(Q/'evidence/e0/resumed/commands/20260909T081530-fixture-catalog-copy-repair-before-controls-557ffd.log').read_text(),re.M))
previous=R.parent/'r37';oldindex=json.loads((previous/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(oldindex['files'])==21
assert all(sha(previous/f['path'])==f['sha256'] and (previous/f['path']).stat().st_size==f['bytes'] for f in oldindex['files'])
oldcopies=json.loads((previous/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(previous/folder).as_posix():sha(p) for p in (previous/folder).rglob('*') if p.is_file()}==oldcopies[key]
for n in ['supervision/reviews/S1B/r37/S1B-REV-037.md','supervision/reviews/S1B/r37/REVIEW-EVIDENCE-SHA256.json','supervision/reviews/S1B/REVIEW-INDEX-20260909T0817.json']:assert (Q/n).read_bytes()==(P/n).read_bytes()
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','11','12'):
  content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(content),'body_sha256':hashlib.sha256(content).hexdigest()})
assert joins==json.loads((previous/'final-preservation.json').read_text())['four_source_body_joins']
result={'all15_handoff_appends_byte_identical':True,'all15_original_and_A43_prefixes':prefixes,'author_tests':logs,'initial_to_final_helper_counter_movement_only':True,'original_r37_evidence_entries_preserved':21,'original_B_code_source_copies_preserved':225,'sealed_r37_copies_match_originals':True,'four_previous_actual_source_joins':joins,'scope':'No new protected-original/archive sweep; checked exact author receipt/script claim and retained B r35 independent preservation proof.'}
(R/'evidence-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'prefixes':len(prefixes),'identical_handoffs':15,'helper_delta':diff,'author_tests':logs,'r37_evidence':21,'r37_copies':225,'source_joins':4},indent=2))
