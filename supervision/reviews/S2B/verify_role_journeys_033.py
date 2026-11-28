"""Independent immutable source/extraction/continuity verification; no author execution."""
from pathlib import Path
from datetime import datetime, timezone
import ast, csv, hashlib, json, re, sys, difflib
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent; out=own/'review-033'; snap=out/'snapshot'; prior=own/'review-032/snapshot'
prep=snap/'delivery/ui/U00/preparation-033'; pb=snap/'implementation-playbook-1.0.1'
sha=lambda b:hashlib.sha256(b).hexdigest()
def digest(p): return sha(p.read_bytes())
def read(p): return p.read_text(encoding='utf-8')
def js(p): return json.loads(read(p))
def save(n,v): (out/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def table(p,key): return {r[key]:r for r in csv.DictReader(p.open(encoding='utf-8-sig'))}
assert digest(out/'SNAPSHOT-MANIFEST.json')=='d30ce5ad973a3ad4327f7c7361ce4a8e674dc26433f5563a626b5abed1bb6ba9'
manifest=js(out/'SNAPSHOT-MANIFEST.json'); assert len(manifest['files'])==407
paths=set()
for r in manifest['files']:
 rel=Path(r['path']); assert not rel.is_absolute() and '..' not in rel.parts and r['path'] not in paths
 paths.add(r['path']); b=(snap/rel).read_bytes(); assert len(b)==r['bytes'] and sha(b)==r['sha256'],r['path']
carry=js(prep/'FRONTEND-CARRY-FORWARD.json'); software=[p for p in paths if p.startswith('frontend/')]
assert len(software)==len(carry['identities'])==148 and carry['inputs']==132 and carry['artifacts']==16
assert set(software)=={r['path'] for r in carry['identities']}
for r in carry['identities']: assert digest(snap/r['path'])==digest(prior/r['path'])==r['sha256']
assert sum('dist' in Path(p).parts for p in software)==16
unchanged=[]
for p in sorted(paths):
 if (prior/p).is_file() and not p.endswith(('EXECUTION.md','SESSION-HANDOFF.md')):
  assert (snap/p).read_bytes()==(prior/p).read_bytes(),p
  unchanged.append(p)
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md'
assert digest(snap/catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
assert 'delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json' not in paths
docs=table(pb/'registers/SOURCE-DOCUMENTS.csv','doc_id'); units=table(pb/'registers/SOURCE-UNITS.csv','unit_id')
contexts=js(prep/'SOURCE-READS.json')['contexts']; assert len(contexts)==184 and len({r['unitId'] for r in contexts})==184
ctx={r['unitId']:r for r in contexts}; context_checks=[]
for c in contexts:
 u=units[c['unitId']]; d=docs[u['doc_id']]; src=snap/c['path']; lines=read(src).splitlines()
 assert c['docId']==u['doc_id'] and c['sourceVersion']==d['source_version']
 assert c['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
 assert c['sourceSha256']==d['sha256']==digest(src)
 assert (c['startLine'],c['endLine'])==(int(u['start_line']),int(u['end_line']))
 text='\n'.join(lines[c['startLine']-1:c['endLine']]); assert text==c['text']==u['text']
 assert sha(text.encode())==c['textSha256']==u['text_sha256']
 context_checks.append({'unitId':c['unitId'],'docId':c['docId'],'sourceSha256':c['sourceSha256'],'textSha256':c['textSha256'],'status':'EXACT_FULL_REGISTERED_TEXT'})
security=[c for c in contexts if c['docId']=='security/13']; assert len(security)==131
assert {c['unitId'] for c in security}=={k for k,u in units.items() if u['doc_id']=='security/13'}
assert len({c['docId'] for c in contexts})==8
inputs=js(prep/'SOURCE-INPUTS.json')['files']; assert len(inputs)==17
for r in inputs: assert digest(snap/r['path'])==r['sha256'] and (snap/r['path']).stat().st_size==r['bytes']
matrix=js(prep/'ROLE-MATRIX.json'); roles=['OWN','ADM','FIN','AGM','RSK','SUP','RPT','RO']; actors=roles+['AGT','SUB','SAAS','PLAYER']
src=snap/matrix['source']['path']; lines=read(src).splitlines(); assert digest(src)==matrix['source']['sha256']==docs['security/13']['sha256']
section=''; parsed=[]; templates=[]; shorts=[]; statement=[]
for n,line in enumerate(lines,1):
 if re.match(r'^#{2,3} ',line): section=line
 if line.startswith('|'):
  cells=[v.strip() for v in line[1:-1].split('|')]
  if section.startswith(('## 4.','## 12.')) and len(cells)==9 and cells[0] not in ['Family / strings','Permission'] and not re.fullmatch('[-: ]+',cells[0]): parsed.append((n,section,cells))
  if section.startswith('## 3.') and cells[0].startswith('`'): templates.append((n,cells))
  if section.startswith('## 7.') and cells[0].startswith('`'): shorts.append((n,cells))
 if line.startswith('Register `reports.statements.correct`:'):statement.append((n,line))
assert len(parsed)==64 and sum(s.startswith('## 4.') for n,s,c in parsed)==57 and len(templates)==10 and len(shorts)==8 and len(statement)==1
assert matrix['roleColumns']==roles and len(matrix['rows'])==64
def source_line(s,n):
 assert s['line']==n and s['rawLine']==lines[n-1] and s['sourceSha256']==digest(src)
 c=ctx[s['unitId']]; assert c['docId']=='security/13' and c['startLine']<=n<=c['endLine']
cell_checks=[]
for i,(row,(n,sec,cells)) in enumerate(zip(matrix['rows'],parsed),1):
 assert row['id']==f'UIRM-033-{i:03d}' and row['section']==sec and row['familyRaw']==cells[0]
 assert row['cellsRaw']==dict(zip(roles,cells[1:])); source_line(row['source'],n)
 assert row['implementation']=='OPEN' and row['journeyCoverage']=='OPEN_NOT_EXHAUSTIVE'
 for role,raw in zip(roles,cells[1:]):cell_checks.append({'matrixRowId':row['id'],'actor':role,'rawCell':raw,'unitId':row['source']['unitId'],'line':n,'status':'EXACT_RAW_CELL_NOT_EFFECTIVE_PERMISSION'})
for r,(n,cells) in zip(matrix['shorthandMappings'],shorts):
 assert r['shorthandRaw']==cells[0] and r['canonicalRaw']==cells[1]; source_line(r['source'],n)
assert len(matrix['shorthandMappings'])==8
st=matrix['statementProseMapping']; assert len(st)==1
source_line(st[0]['source'],statement[0][0]); assert st[0]['cellsAuthoredFromProse']=={r:'D' if r in ['OWN','FIN','RSK'] else 'absent' for r in roles}
assert 'OWN D, FIN D, RSK D; ADM/AGM/SUP/RPT/RO absent.' in statement[0][1]
assert set(matrix['qualifierSourceUnits'])=={c['unitId'] for c in security if not c['text'].startswith(('|','#','---'))}
roster=js(prep/'ROLE-ROSTER.json'); assert [r['actor'] for r in roster['actors']]==actors
assert roster['completeActorBaselineOnly'] is True and roster['exhaustiveJourneys'] is False and roster['stageAcceptance']=='NOT_GRANTED'
for r,(n,cells) in zip(roster['actors'],templates):
 assert r['actor']==cells[0].strip('`') and r['template']==cells[1] and r['rawIntent']==cells[2]; source_line(r['source'],n)
 assert r['realm']==('tenant' if r['actor'] in roles else 'agent')
for r in roster['actors']:
 assert r['implementation']=='OPEN' and r['integration']==r['enablement']=='NOT_GRANTED'
 if 'sourceUnitIds' in r:assert all(u in ctx for u in r['sourceUnitIds']) and r['template'] is None
inventories=[js(snap/f'delivery/ui/U00/U0.01/{n}.json') for n in ['inventory-agent-backoffice','inventory-admin-checkout']]
assert inventories[0]['roleJourneys']==[] and 'roleJourneys' not in inventories[1]
screens=[s for d in inventories for s in d['screens']]; lookup={s['id']:s for s in screens}
assert len(screens)==len(lookup)==172 and [len(d['screens']) for d in inventories]==[102,70]
assert sum(len(s['fields']) for s in screens)==941 and sum(len(s['actions']) for s in screens)==329
assert sum(len(d['gaps']) for d in inventories)==124
authored=js(prep/'AUTHORED-JOURNEYS.json')['records']; journeys=js(prep/'JOURNEYS.json')['records']; gaps=js(prep/'COVERAGE-GAPS.json')
assert len(authored)==len(journeys)==len(gaps['roleCoverage'])==12 and [j['actor'] for j in journeys]==actors
# Read only literal journey calls; never execute producer code or regenerate its outputs.
tree=ast.parse(read(prep/'author-journeys.py')); calls=[n.value for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='journey']
assert len(calls)==12
keys=['actor','title','inventoryIds','sourceUnitIds','matrixFamilyNeedles','steps','refusal','ambiguousResult','finality','remainingJourneyBranches']
journey_checks=[]
for j,a,call,cov in zip(journeys,authored,calls,gaps['roleCoverage']):
 args=[ast.literal_eval(v) for v in call.args]; assert dict(zip(keys,args))=={k:a[k] for k in keys}
 assert all(j[k]==v for k,v in a.items()) and j['coverage']=='REPRESENTATIVE_ONLY_NOT_EXHAUSTIVE'
 assert j['implementation']=='OPEN' and j['integration']==j['enablement']=='NOT_GRANTED' and j['routeAndDtoBinding']=='OPEN_OWNER_CONTRACT_REQUIRED'
 assert set(j['commonAuthoritySourceUnits'])=={c['unitId'] for c in security} and all(u in ctx for u in j['sourceUnitIds'])
 assert j['sourceJoinVerification']=='PASS_EXACT_TEXT_AND_IDENTITIES_ONLY' and 'OPEN' in j['contractGap']
 assert [r['id'] for r in j['inventoryJoins']]==j['inventoryIds']
 realm='backoffice' if j['actor'] in roles else {'AGT':'agent-portal','SUB':'agent-portal','SAAS':'saas-admin','PLAYER':'iframe-checkout'}[j['actor']]
 for r in j['inventoryJoins']:assert r['title']==lookup[r['id']]['title'] and r['surface']==lookup[r['id']]['surface']==realm
 assert [r['needle'] for r in j['matrixJoins']]==j['matrixFamilyNeedles']
 touched=set()
 for r in j['matrixJoins']:
  # Tokens within inline-code spans avoid the producer's original substring error.
  matches=[m for m in matrix['rows'] if r['needle'] in re.findall(r'`([^`]+)`',m['familyRaw'])]
  assert len(matches)==1; m=matches[0]
  assert r['matrixRowId']==m['id'] and r['roleCellRaw']==m['cellsRaw'][j['actor']]!='—'; touched.add(m['id'])
 assert cov['actor']==j['actor'] and cov['mentionedMatrixRows']==sorted(touched)
 available=[m['id'] for m in matrix['rows'] if j['actor'] in roles and m['cellsRaw'][j['actor']]!='—']
 assert cov['allOtherNonAbsentRawCellRows']==[i for i in available if i not in touched]
 assert cov['remainingBranches']==j['remainingJourneyBranches'] and cov['coverage']=='NOT_EXHAUSTIVE' and cov['implementation']=='OPEN'
 journey_checks.append({'id':j['id'],'actor':j['actor'],'sourceUnitIds':j['sourceUnitIds'],'inventoryIds':j['inventoryIds'],'mentionedMatrixRows':sorted(touched),'otherNonAbsentRawRows':len(cov['allOtherNonAbsentRawCellRows']) if j['actor'] in roles else None,'identityJoins':'PASS','semanticDisposition':'CHANGES_REQUESTED_S2B-SRC-033-F01' if j['actor']=='PLAYER' else 'PASS_SCOPED_REPRESENTATIVE_ONLY','wholeRoleCoverage':'OPEN'})
assert sum(len(j['inventoryIds']) for j in journeys)==39
assert gaps['wholeRolesCovered']==gaps['wholeUnitsAccepted']==0 and gaps['stageAcceptance']=='NOT_GRANTED'
assert gaps['semanticLedgerUnchanged']=={'facts':828,'namedUnits':147,'units':208,'unnamedStructuralUnits':61}
assert len(gaps['globalGaps'])==7 and all(g['status']=='OPEN' for g in gaps['globalGaps'])
assert len(table(snap/'delivery/ui/U00/U0.01/source-coverage.csv','unit_id'))==967
ledgers=[snap/p for p in paths if p.endswith('/FACT-LEDGER.json') and p.startswith('delivery/') and len(Path(p).parts)==5]
facts=[f for p in ledgers for f in js(p)['facts']]; assert len(facts)==828
representation=js(snap/'delivery/ui/U00/preparation-029/CURRENT-REPRESENTATION.json')
assert representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
assert len(representation['units'])==208 and sum(not any(u.get(k) for k in ['manualFactIds','new016FactIds','new019FactIds','new022FactIds','new025FactIds','new027FactIds','new028FactIds','new029FactIds']) for u in representation['units'])==61
run_checks=[]; previous={}; deltas=[]
for run,ic,oc,ec in zip(sorted(prep.glob('validation-*')),[23,23,25],[0,9,10],[1,0,0]):
 mapping=js(run/'INPUT-ARCHIVE-MAP.json'); result=js(run/'RESULT.json')
 assert len(mapping)==ic and len(result['outputs'])==oc and result['exitCode']==ec and result['inputsUnchanged'] is True
 assert digest(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256']; current={}
 for r in mapping:
  archived=run/r['archivePath']; assert digest(archived)==r['sha256'] and archived.stat().st_size==r['bytes']; current[r['path']]=archived.read_bytes()
  if ic==25:assert digest(snap/r['path'])==r['sha256']
 assert len(result['runs'])==2 and [r['exitCode'] for r in result['runs']]==[0,ec]
 for r in result['runs']:
  assert digest(run/r['stdout'])==r['stdoutSha256'] and digest(run/r['stderr'])==r['stderrSha256']
 for r in result['outputs']:
  assert digest(run/'outputs'/r['path'])==r['sha256']
  if ic==25:assert digest(prep/r['path'])==r['sha256']
 if ec==1:assert "AssertionError: ('AGM', 'agents.view')" in read(run/'build-role-map.stderr.log')
 else:assert json.loads(read(run/'build-role-map.stdout.log'))==js(run/'outputs/VALIDATION.json')
 changes=[p for p in sorted(current.keys()|previous.keys()) if current.get(p)!=previous.get(p)] if previous else []
 if previous:
  deltas.append({'run':run.name,'changedOrAdded':changes})
  for p in changes:
   if p.endswith('.py'):deltas.append({'path':p,'diff':''.join(difflib.unified_diff(previous.get(p,b'').decode('utf-8').splitlines(True),current.get(p,b'').decode('utf-8').splitlines(True)))})
 previous=current; run_checks.append({'run':run.name,'inputs':ic,'outputs':oc,'exitCode':ec,'endedAt':result['endedAt'],'rawAndArchiveHashes':'PASS'})
assert deltas[0]['changedOrAdded']==['delivery/ui/U00/preparation-033/build-role-map.py']
assert set(deltas[2]['changedOrAdded'])=={'delivery/ui/U00/preparation-033/build-role-map.py','delivery/ui/U00/preparation-033/run-validation.py','implementation-playbook-1.0.1/ui/U00/U0.01/PROMPT.md','implementation-playbook-1.0.1/ui/U00/U0.01/README.md'}
assert all(r['path'] in previous and sha(previous[r['path']])==r['sha256'] for r in inputs)
prefixes=js(prep/'RECORD-PREFIXES.json'); continuity=js(prep/'DRAFT-CONTINUITY.json'); assert len(prefixes)==len(continuity['records'])==10
assert digest(prep/'PLAN.md')==continuity['planSha256']
record_checks=[]; appends={}
for r in continuity['records']:
 p=r['path']; pre=prefixes[p]; data=(snap/p).read_bytes(); base=(prior/p).read_bytes()
 assert len(base)==r['beforeBytes']==pre['base032PrefixBytes'] and sha(base)==r['beforeSha256']==pre['base032PrefixSha256']
 assert data.startswith(base) and sha(data[:pre['beforeBytes']])==r['sha256']==pre['beforeSha256']
 progress=data[len(base):pre['beforeBytes']].decode('utf-8'); append=data[pre['beforeBytes']:].decode('utf-8')
 assert 'B031/032independentreviewpending' in progress and p in progress
 assert 'B0311340' not in append or 'B0321499' in append
 narrative=read(prep/'CAPTURE-NARRATIVE.md').replace('\n','\r\n'); assert narrative in append
 scope=str(Path(p).parent).replace('\\','/').split('/ui/U00')[1]; appends.setdefault(scope,[]).append(append)
 record_checks.append({'path':p,'base032Bytes':len(base),'progressEndBytes':pre['beforeBytes'],'finalBytes':len(data),'status':'EXACT_BASE_AND_PROGRESS_PREFIX'})
assert len(appends)==5 and all(len(v)==2 and v[0]==v[1] for v in appends.values())
review_checks=[]
for n,count in [('031',1340),('032',1499)]:
 d=js(prep/f'B{n}-DISPOSITION.json'); assert d['verifiedFiles']==count and d['stageAcceptance']=='NOT_GRANTED'
 for field in ['report','manifest']:assert digest(snap/d[field+'Path'])==digest(own.parents[2]/d[field+'Path'])==d[field+'Sha256']
 m=js(snap/d['manifestPath']); assert len(m['files'])==count
 for r in m['files']:assert digest(own/r['path'])==r['sha256']
 review_checks.append({'review':n,'files':count,'reportSha256':d['reportSha256'],'manifestSha256':d['manifestSha256'],'status':'EXACT_SEALED_BYTES'})
finding={'id':'S2B-SRC-033-F01','priority':'P2','actor':'PLAYER','journeyId':'UIJ-033-PLAYER-01','generatedPath':'delivery/ui/U00/preparation-033/JOURNEYS.json','generatedLine':2281,'authoredPath':'delivery/ui/U00/preparation-033/AUTHORED-JOURNEYS.json','authoredLine':469,'authorPath':'delivery/ui/U00/preparation-033/author-journeys.py','authorLine':110,'actualStep':journeys[-1]['steps'][3],'sourceUnitId':'SRC074-U0018','sourceLine':40,'sourceText':ctx['SRC074-U0018']['text'],'sourceSha256':ctx['SRC074-U0018']['sourceSha256'],'requiredCorrection':'Separate pre-submission expiry from Payment Submitted, which stops transaction expiry. A lost submit/expiry race must render fresh authoritative state without asserting successful submission first. Session end-of-life does not expire an already submitted transaction.','scope':'Source planning defect; unchanged software and runtime not alleged.'}
assert 'then authoritative exact/customized confirmation, PNF, expiry or safe error' in finding['actualStep'] and 'submission stops expiry' in finding['sourceText']
save('CONTEXT-VERIFICATION.json',context_checks); save('MATRIX-VERIFICATION.json',{'rawCells':cell_checks,'shorthands':8,'statementProseMappings':1,'qualification':'Exact identities and text do not establish grants or semantic completeness.'})
save('ROLE-JOURNEY-REVIEW.json',journey_checks); save('VALIDATION-HISTORY-REVIEW.json',{'runs':run_checks,'deltas':deltas}); save('RECORD-CONTINUITY-REVIEW.json',record_checks); save('FINDINGS.json',[finding])
save('VERIFICATION.json',{'createdAt':datetime.now(timezone.utc).isoformat(),'identityAndStructuralChecks':'PASS','semanticResult':'CHANGES_REQUESTED','findings':[finding['id']],'snapshotFiles':407,'unchangedPriorFiles':len(unchanged),'softwareInputs':132,'artifacts':16,'unchangedSoftwareIdentities':148,'actors':12,'representativeJourneys':12,'inventoryReferences':39,'rawMatrixRows':64,'rawCells':512,'shorthandRows':8,'proseMappings':1,'sourceContexts':184,'sourceDocuments':8,'builderInputs':17,'runInputs':[23,23,25],'runOutputs':[0,9,10],'tenRecordPrefixes':'PASS_FIVE_EQUAL_FINAL_APPEND_PAIRS','priorReviews':review_checks,'semanticFacts':828,'newSemanticFacts':0,'newSoftwareTests':0,'wholeRolesCovered':0,'legacy124Queue':'INHERITED_NOT_RESUPPLIED','stageAcceptance':'NOT_GRANTED'})
print(read(out/'VERIFICATION.json'))
