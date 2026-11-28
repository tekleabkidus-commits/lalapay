from pathlib import Path
import hashlib,json,difflib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-011';C=R/'candidate';B=R/'baseline'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
cmp=json.loads((R/'comparison.json').read_text())
pred=json.loads((C/'PREDECESSOR-SHA256.json').read_text())
assert pred['files']==cmp['baseline']
origpath=P/'evidence/documentation-1.0.1/before-sha256.json';original=json.loads(origpath.read_text(encoding='utf-8'))['roots']
preserved=[]
for base,files in original.items():
 for rel,digest in files.items():
  p=P/base/rel;assert sha(p)==digest,str(p)
  preserved.append({'path':p.relative_to(P).as_posix(),'sha256':digest})
assert len(preserved)==3463
held={'LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b','LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d','LalaPay-2.1.0-Updated-Documentation.zip':'5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552'}
for n,v in held.items():assert sha(P/'outputs'/n)==v
e=[]
for n in sorted((S/'delivery/engineering/E00').rglob('EXECUTION.md')):
 rel=n.relative_to(S);old=P/'supervision/requests/S1A/S1A-REQ-010'/rel
 if not old.is_file():old=P/'supervision/requests/S1A/S1A-REQ-009'/rel
 assert old.is_file() and n.read_bytes().startswith(old.read_bytes())
 assert '## E0-CHG-A09' in n.read_text(encoding='utf-8')
 e.append({'path':rel.as_posix(),'prior_snapshot_path':old.relative_to(P).as_posix(),'prior_prefix_sha256':sha(old),'req011_sha256':sha(n)})
assert len(e)==7
prov=json.loads((C/'LITERAL-PROBE-PROVENANCE.json').read_text())
old=P/'supervision/requests/S1A/S1A-REQ-009'/prov['source']
assert sha(old)==prov['source_sha256']
new=C/prov['candidate_script'];assert sha(new)==prov['candidate_sha256']
a=old.read_text(encoding='utf-8');b=new.read_text(encoding='utf-8')
assert b.splitlines()[2:]==a.replace("('2.1.0', 160)","('3.0.0', 160)").splitlines()
(R/'literal-provenance-diff.patch').write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(old),tofile=str(new))),encoding='utf-8')
result={'predecessor_172_exact':True,'held_file_manifest_sha256':sha(origpath),'held_files_verified':len(preserved),'held_archives':held,'execution_records_preserve_exact_req010_prefix':e,'candidate_literal_provenance_exact':True,'scope_limit':'Seven immutable engineering records reviewed; eight current kit/continuity records claimed by A are absent from REQ011 and not independently re-reviewed here. Live reads above only verify held preservation identities, never substitute candidate inputs.'}
(R/'supplement.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
