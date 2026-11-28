from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
R=Path(__file__).resolve().parent;S=R.parent;P=R.parents[3];Q=P/'supervision/requests/S1A/S1A-REQ-037';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(Q/'files-manifest.json')=='c59dd8f7855ef45ad981425e471e58c073a41a14e9c93114f0e78b51f142f342';m=json.loads((Q/'files-manifest.json').read_text());assert all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in m['files'])
c=json.loads((R/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(R/folder).as_posix():sha(p) for p in (R/folder).rglob('*') if p.is_file()}==c[key]
old=S/'r36';oldindex=json.loads((old/'REVIEW-EVIDENCE-SHA256.json').read_text());assert len(oldindex['files'])==31 and all(sha(old/f['path'])==f['sha256'] for f in oldindex['files']);oldcopies=json.loads((old/'copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:assert {p.relative_to(old/folder).as_posix():sha(p) for p in (old/folder).rglob('*') if p.is_file()}==oldcopies[key]
proof=json.loads((Q/'work/persistent-registry/CATALOG037-PRESERVATION.json').read_text());prefixes=[]
for row in proof['pre_A42_live_records']:
 raw=(Q/row['path']).read_bytes();at=raw.index(b'## E0-CHG-A42');matches=[n for n in range(max(0,at-8),at+1) if hashlib.sha256(raw[:n]).hexdigest()==row['after_sha256']];assert len(matches)==1
 assert hashlib.sha256(raw[:row['before_bytes']]).hexdigest()==row['before_sha256'];prefixes.append({'path':row['path'],'A41_prefix_bytes':matches[0],'A41_prefix_sha256':row['after_sha256']})
owner=R/'candidate-documentation-3.0.0-r3/docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';body=owner.read_text();sections=list(re.finditer(r'^#{2,3} (\d+(?:\.\d+)?)\.?(?: )(.+)$',body,re.M));joins=[]
for i,section in enumerate(sections):
 if section[1] in ('7','9.2','11','12'):
  content=body[section.start():sections[i+1].start() if i+1<len(sections) else len(body)].encode();joins.append({'section':section[1],'actual_heading':section[2],'bytes':len(content),'body_sha256':hashlib.sha256(content).hexdigest()})
assert joins==proof['owner_source_joins']
(R/'final-preservation.json').write_text(json.dumps({'257request_43code_182source_stable':True,'r36_indexed_evidence_preserved':31,'r36_B_copies_preserved':222,'A41_exact_prefixes':prefixes,'four_source_body_joins':joins,'all_B_workers_finished':True,'scope':'No repeated current protected-original/archive sweep; prior independent preservation proof remains bound in r35 history'},indent=2)+'\n',encoding='utf-8')
e=R/'REVIEW-EVIDENCE-SHA256.json';assert not e.exists();rows=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in {'candidate-fixture','candidate-documentation-3.0.0-r3','temp','cache'}];e.write_text(json.dumps({'scope':'REQ037 pure catalog contract review; copied trees separately bound','files':rows},indent=2)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc);prev=S/'REVIEW-INDEX-20260909T0738.json';idx=S/('REVIEW-INDEX-'+now.strftime('%Y%m%dT%H%M')+'.json');assert not idx.exists()
idx.write_text(json.dumps({'at_utc':now.isoformat(),'previous_index':{'path':prev.name,'sha256':sha(prev)},'reports_and_evidence':[{'path':'r37/'+n,'sha256':sha(R/n)} for n in ['S1B-REV-037.md','REVIEW-EVIDENCE-SHA256.json']],'disposition':'REPAIR_REQUIRED','open_current_repair_findings':['S1B-CAT-037-F01'],'source_adoption':'NOT_GRANTED','SUP-G004':'A/B/C OPEN','stage_acceptance':'NOT_GRANTED'},indent=2)+'\n',encoding='utf-8')
p=S/'STATUS.md';old=p.read_text(encoding='utf-8');top=f'''# S1B review status

Current checkpoint: {now.strftime('%Y-%m-%d %H:%M UTC')}. REQ037 REPAIR REQUIRED at r37/S1B-REV-037.md. P2 S1B-CAT-037-F01: builtin dict.copy before exact key preflight invokes foreign equality while compacting sparse colliding-key tables.27/36 cases across9 dictionary boundaries invoke callbacks; bounded clock-key worker stack points to _obj line28 and waits before eventual rejection. All workers finish. Prior findings retain scoped closures.

-24 original methods pass. Independent2401 sequence combinations/40320 orderings(20valid)/64 writer/63 clock/24 row permutations+24duplicate+24conflict index controls/9 sparse plain-dict positives and combined bounds/no-reference/executor controls pass. No authority or completeness inferred.
-257input/43code/182source stable;40accepted code unchanged;15 A42 original/A41 prefixes intact;31 r36 evidence/222 B copies preserved. Four actual source-body joins verified. No repeated full suite/archive/protected-original sweep; earlier B preservation proof remains intact.
-Source2.1.0/Kit1.0.1 active; r3 NOT_ADOPTED. SUP-G001–003/G004-A/B/C/FX01–13, qualified reviewer/code/runtime/run authority and incomplete E0/UI/hosted gates OPEN. No actual resource/material/storage/clock action.
-Next: narrow immutable F01 repair and exact sparse-copy/bounded-callback retest. One bounded peer wait, then resume on input.
-Latest index {idx.name}, SHA256 {sha(idx)}.

Earlier checkpoints (preserved):

''';p.write_text(top+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'report_sha256':sha(R/'S1B-REV-037.md'),'index':idx.name,'index_sha256':sha(idx)},indent=2))
