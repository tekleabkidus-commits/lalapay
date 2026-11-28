"""Extract exact source role cells and validate representative journey joins, not executable grants."""
from pathlib import Path
import csv,hashlib,json,re
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent
PB=ROOT/'implementation-playbook-1.0.1'; SOURCE=PB/'reference/baseline-2.1.0'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,value): (OUT/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
docs={r['doc_id']:r for r in csv.DictReader((PB/'registers/SOURCE-DOCUMENTS.csv').open(encoding='utf-8-sig'))}
units={r['unit_id']:r for r in csv.DictReader((PB/'registers/SOURCE-UNITS.csv').open(encoding='utf-8-sig'))}
inputs={PB/'registers/SOURCE-DOCUMENTS.csv',PB/'registers/SOURCE-UNITS.csv',OUT/'AUTHORED-JOURNEYS.json',OUT/'author-journeys.py',Path(__file__).resolve()}
planning=[PB/'ui/U00/U0.01/PROMPT.md',PB/'ui/U00/U0.01/README.md']; inputs.update(planning)
reads={}
def context(uid):
 if uid in reads: return reads[uid]
 u=units[uid]; d=docs[u['doc_id']]; p=SOURCE/d['source_path']; inputs.add(p)
 assert sha(p)==d['sha256'],uid
 lines=p.read_text(encoding='utf-8').splitlines(); text='\n'.join(lines[int(u['start_line'])-1:int(u['end_line'])])
 assert text==u['text'] and hashlib.sha256(text.encode()).hexdigest()==u['text_sha256'],uid
 reads[uid]={'unitId':uid,'docId':u['doc_id'],'sourceVersion':d['source_version'],'path':p.relative_to(ROOT).as_posix(),'sourceSha256':sha(p),'startLine':int(u['start_line']),'endLine':int(u['end_line']),'textSha256':u['text_sha256'],'text':text}
 return reads[uid]
security_units=[context(k) for k,u in units.items() if u['doc_id']=='security/13']
security=SOURCE/docs['security/13']['source_path']; lines=security.read_text(encoding='utf-8').splitlines()
def line_source(n):
 matches=[c for c in security_units if c['startLine']<=n<=c['endLine']]
 assert len(matches)==1,(n,len(matches))
 return {'unitId':matches[0]['unitId'],'line':n,'rawLine':lines[n-1],'sourceSha256':sha(security)}
roles=['OWN','ADM','FIN','AGM','RSK','SUP','RPT','RO']; actors=roles+['AGT','SUB','SAAS','PLAYER']
section=''; roster=[]; matrix=[]; shorthand=[]; statements=[]
for n,line in enumerate(lines,1):
 if line.startswith('## ') or line.startswith('### '): section=line
 if line.startswith('| `') and section.startswith('## 3.'):
  parts=[v.strip() for v in line.strip('|').split('|')]; assert len(parts)==3
  roster.append({'actor':parts[0].strip('`'),'template':parts[1],'rawIntent':parts[2],'realm':'tenant' if parts[0].strip('`') in roles else 'agent','source':line_source(n)})
 if line.startswith('|') and section.startswith(('## 4.','## 12.')):
  parts=[v.strip() for v in line.strip('|').split('|')]
  if parts[0] in ['Family / strings','Permission']:
   assert parts[1:]==roles; continue
  if re.fullmatch(r'[-: ]+',parts[0]): continue
  assert len(parts)==9,(n,parts)
  matrix.append({'id':f'UIRM-033-{len(matrix)+1:03d}','section':section,'familyRaw':parts[0],'cellsRaw':dict(zip(roles,parts[1:])),'source':line_source(n),'interpretation':'RAW_TEMPLATE_CELLS_ONLY; compact families and qualifiers not expanded into effective grants','journeyCoverage':'OPEN_NOT_EXHAUSTIVE','implementation':'OPEN'})
 if line.startswith('| `') and section.startswith('## 7.'):
  parts=[v.strip() for v in line.strip('|').split('|')]; assert len(parts)==2
  shorthand.append({'shorthandRaw':parts[0],'canonicalRaw':parts[1],'source':line_source(n),'interpretation':'Exact owner shorthand table; not executable expansion'})
 if line.startswith('Register `reports.statements.correct`:'):
  statements.append({'id':'UIRM-033-STATEMENTS','permission':'reports.statements.correct','cellsAuthoredFromProse':{r:'D' if r in ['OWN','FIN','RSK'] else 'absent' for r in roles},'source':line_source(n),'interpretation':'Separate mapping authored from exact prose, not a literal matrix row or effective permission','implementation':'OPEN','journeyCoverage':'OPEN_NOT_EXHAUSTIVE'})
assert [r['actor'] for r in roster]==roles+['AGT','SUB'] and len(statements)==1
for a,title,realm,uids in [('SAAS','SaaS operator provisioned per person','saas',['SRC073-U0004','SRC073-U0007','SRC125-U0030']),('PLAYER','Checkout player bound to an authorized session','player-session',['SRC074-U0004','SRC056-U0009'])]:
 roster.append({'actor':a,'template':None,'title':title,'realm':realm,'sourceUnitIds':[context(u)['unitId'] for u in uids],'qualification':'Not a tenant template; no inherited tenant permission or public-reference authentication'})
for r in roster: r.update({'implementation':'OPEN','integration':'NOT_GRANTED','verification':'SOURCE_MAPPING_ONLY','enablement':'NOT_GRANTED','coverage':'ACTOR_IDENTIFIED_NOT_EXHAUSTIVE_JOURNEYS'})
inv_paths=[OUT.parent/'U0.01/inventory-agent-backoffice.json',OUT.parent/'U0.01/inventory-admin-checkout.json']; inputs.update(inv_paths)
inv=[json.loads(p.read_text(encoding='utf-8')) for p in inv_paths]; assert inv[0]['roleJourneys']==[] and 'roleJourneys' not in inv[1]
screens={r['id']:r for d in inv for r in d['screens']}; assert len(screens)==172
authored=json.loads((OUT/'AUTHORED-JOURNEYS.json').read_text(encoding='utf-8'))['records']; assert [j['actor'] for j in authored]==actors
context('SRC073-U0029') # Commercial analytics explicitly does not implement billing.
journeys=[]; coverage=[]
for j in authored:
 assert j['coverage']=='REPRESENTATIVE_ONLY_NOT_EXHAUSTIVE' and j['implementation']=='OPEN'
 assert all(j[k] for k in ['steps','refusal','ambiguousResult','finality','returnNavigation','remainingJourneyBranches'])
 expected='backoffice' if j['actor'] in roles else {'AGT':'agent-portal','SUB':'agent-portal','SAAS':'saas-admin','PLAYER':'iframe-checkout'}[j['actor']]
 # Surface names are preserved from the original inventory; prefixes enforce realm without inventing routes.
 prefix='UIINV-BO-' if j['actor'] in roles else {'AGT':'UIINV-AG-','SUB':'UIINV-AG-','SAAS':'UIINV-SA-','PLAYER':'UIINV-CO-'}[j['actor']]
 assert all(i in screens and i.startswith(prefix) for i in j['inventoryIds']),j['id']
 for uid in j['sourceUnitIds']: context(uid)
 matches=[]
 for needle in j['matrixFamilyNeedles']:
  rows=[r for r in matrix if re.search(r'(?<![\w.])'+re.escape(needle)+r'(?![\w.])',r['familyRaw'])]; assert len(rows)==1,(j['actor'],needle)
  r=rows[0]; assert r['cellsRaw'][j['actor']]!='—',(j['actor'],needle)
  matches.append({'needle':needle,'matrixRowId':r['id'],'roleCellRaw':r['cellsRaw'][j['actor']],'meaning':'Family mention only; qualified cell does not establish exact effective permission or exhaustive branch coverage'})
 record=dict(j); record['inventoryJoins']=[{'id':i,'title':screens[i]['title'],'surface':screens[i]['surface'],'meaning':'Existing concept inventory ID; routes and DTOs remain unratified'} for i in j['inventoryIds']]
 record['matrixJoins']=matches; record['commonAuthoritySourceUnits']=[c['unitId'] for c in security_units]; record['sourceJoinVerification']='PASS_EXACT_TEXT_AND_IDENTITIES_ONLY'
 record['contractOwner']='api/05 backoffice and security/03 current authority' if j['actor'] in roles else {'AGT':'api/04 agent and current lifecycle/assignment owners','SUB':'api/04 agent and current lifecycle/assignment owners','SAAS':'api/03 SaaS and explicit capability/SaaSContext owners','PLAYER':'api/06 checkout and domains/18 session owner'}[j['actor']]
 record['contractGap']='Exact route, generated field/type/nullability, action/status/error/pagination and authority joins remain OPEN; a source concept or matrix mention is not a ratified contract.'
 journeys.append(record)
 touched={m['matrixRowId'] for m in matches}
 available=[r for r in matrix if j['actor'] in roles and r['cellsRaw'][j['actor']]!='—']
 coverage.append({'actor':j['actor'],'representativeJourneyIds':[j['id']],'mentionedMatrixRows':sorted(touched),'allOtherNonAbsentRawCellRows':[r['id'] for r in available if r['id'] not in touched],'touchedFamiliesStillRequire':'Every unrepresented field/action/status/refusal/uncertainty/return branch within mentioned families; a family match never closes a family.','remainingBranches':j['remainingJourneyBranches'],'statementCorrection':'OPEN_SEPARATE_PROSE_MAPPING; no representative correction journey' if j['actor'] in roles else 'NOT_TENANT_ROLE_GRANT','nonTenantMatrixMeaning':'NOT_APPLICABLE; explicit agent allowances or per-person SaaS or bound player session require separate complete journey maps' if j['actor'] not in roles else None,'coverage':'NOT_EXHAUSTIVE','implementation':'OPEN'})
qualifiers=[c for c in security_units if not c['text'].startswith(('|','#','---'))]
save('ROLE-ROSTER.json',{'schemaVersion':1,'actors':roster,'completeActorBaselineOnly':True,'exhaustiveJourneys':False,'stageAcceptance':'NOT_GRANTED'})
save('ROLE-MATRIX.json',{'schemaVersion':1,'source':{'path':security.relative_to(ROOT).as_posix(),'sha256':sha(security),'version':docs['security/13']['source_version']},'roleColumns':roles,'rows':matrix,'statementProseMapping':statements,'shorthandMappings':shorthand,'qualifierSourceUnits':[c['unitId'] for c in qualifiers],'decisionQualification':'Intro/section10 interim default in force pending DEC-016; section12 extensions described as template proposals. Both retained; no adoption or inferred grant. Specific qualified cells constrain generic role intent.','resolutionQualification':'Template is not effective authority. Clone and resolution intersect boundary; DENY wins; source-specific MFA, lifecycle, assignment, no-self/version and distinct-holder guards apply. SOD_CONFLICT is visible informational, not a blocked grant.','stageAcceptance':'NOT_GRANTED'})
save('JOURNEYS.json',{'schemaVersion':1,'records':journeys,'stageAcceptance':'NOT_GRANTED'})
save('COVERAGE-GAPS.json',{'schemaVersion':1,'historicalInventory':{'screens':172,'fields':941,'actions':329,'gaps':124,'agentBackofficeRoleJourneys':'EMPTY_ARRAY','adminCheckoutRoleJourneys':'KEY_ABSENT','originalsUnchanged':True},'actorBaseline':12,'representativeJourneys':12,'wholeRolesCovered':0,'wholeUnitsAccepted':0,'semanticLedgerUnchanged':{'facts':828,'namedUnits':147,'units':208,'unnamedStructuralUnits':61},'roleCoverage':coverage,'globalGaps':[{'id':f'UIJG-033-{i:02d}','owner':owner,'obligation':text,'status':'OPEN','closureEvidence':evidence} for i,(owner,text,evidence) in enumerate([
 ('S2A/U0.01','Complete all remaining role/screen/field/action/state journeys, including addenda and branches inside touched families.','Source-linked exhaustive inventory and independent review; 12 representatives do not suffice.'),
 ('E2/security owners with S2A integration','Effective authorization, grant boundary, DENY, current MFA/lifecycle/assignment, distinct approval and audited sensitive read.','Ratified contracts and joined positive/negative/race/audit tests.'),
 ('Reporting/Files owners with S2A','Generated report permissions/DTO/basis/revisions/pages/digest/export and support-case destinations.','Approved report/Auth/Files contracts and canonical runtime evidence.'),
 ('SaaS security/source owners','Per-person cross-tenant capability/SaaSContext and unresolved endpoint conjunction joins; no tenant-template inheritance.','Exact source-owner contract and audited realm-negative tests.'),
 ('S2A/U0.01 with product source owners','Formal player disputes and native billing are excluded flows; safe support and authorized commercial read surfaces still required.','Explicit exclusion map joined to authoritative source; no inferred removal of support or invented billing.'),
 ('Supervisor/product owner','DEC-016 signoff and any source precedence/permission-family expansion decisions.','Explicit adopted owner disposition; do not infer from extraction.'),
 ('S2A/U0.02/U0.04 plus runtime owners','Real locale, AT/device, backend/provider, financial and deployed journeys remain unverified.','Actual joined runtime qualification and supervisor gates.')],1)],'stageAcceptance':'NOT_GRANTED'})
save('SOURCE-READS.json',{'contexts':list(reads.values()),'meaning':'Exact full registered unit text; security13 includes full document units. No semantic-ledger facts added.'})
save('SOURCE-INPUTS.json',{'files':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(inputs)]})
summary=['# Role baseline and representative journeys','',
 'This source-only map identifies all 12 requested actor classes. It provides one representative journey per actor, 39 existing inventory references, and the exact 57-row default plus 7-row extension matrix (512 raw role cells). It does not complete any role, source unit or U0 criterion. Original inventory files remain unchanged.','',
 '| Actor | Representative journey | Mentioned matrix rows | Other non-absent raw-cell rows still unmapped |',
 '| --- | --- | ---: | ---: |']
for j,c in zip(journeys,coverage): summary.append(f"| {j['actor']} | {j['title']} | {len(c['mentionedMatrixRows'])} | {len(c['allOtherNonAbsentRawCellRows']) if j['actor'] in roles else 'Separate realm; tenant matrix inapplicable'} |")
summary += ['', 'Mentioned families still have unrepresented branches. The other-row count is not a count of effective permissions or missing screens. Qualified cells, compound families, generated report IDs and explicit exclusions remain raw source values in ROLE-MATRIX.json. Statement correction is a separate prose-derived mapping; all its journeys remain open. Eight canonical shorthand rows are preserved without expanding compact strings into executable grants.','',
 'Authority remains source-owned: boundary and DENY precedence; current MFA, lifecycle and assignment; explicit agent allowances; distinct eligible holders and no self-approval. SoD conflicts are visible informational events, not blocked grants. Core onboarding coverage differs from optional feature/policy activation. DEC-016 remains open: the introduction says interim default in force, while extension assignments are described as proposals. Neither phrase is silently discarded.','',
 'Formal player-dispute and native billing workflows are explicitly excluded by U0.01 procedure 5; this does not remove safe support, late-payment guidance or permitted commercial analytics. Frontend/04 U29 also explicitly excludes implementing billing. The planning prompt and README are hashed inputs; these exclusions are not newly invented business policy.','',
 'JOURNEYS.json holds entry/steps, refusal, ambiguous result, finality, return, owner, source and inventory joins. COVERAGE-GAPS.json enumerates remaining matrix rows per tenant role, branches inside touched families and non-tenant journeys, plus closure owners/evidence. SOURCE-READS.json retains complete exact registered source text. Original 172-screen/941-field/329-action/124-gap concepts and 828-fact/147-of-208/61-structural history are unchanged.','',
 'U0.01 AC01–03 have only partial source-planning evidence here. AC04–05 runtime/state/keyboard/screen-reader checks are NOT RUN for this source-only change. The 12 records are implementation OPEN, integration and enablement NOT_GRANTED. Actual Auth/Files/provider/financial/AT/device/locale/deployed qualification and supervisor acceptance remain open.','']
(OUT/'ROLE-JOURNEY-MAP.md').write_text('\n'.join(summary),encoding='utf-8')
save('VALIDATION.json',{'status':'PASS_SOURCE_JOINS_ONLY','actors':len(roster),'representativeJourneys':len(journeys),'baseMatrixRows':sum(r['section'].startswith('## 4.') for r in matrix),'extensionMatrixRows':sum(r['section'].startswith('## 12.') for r in matrix),'rawRoleCells':len(matrix)*8,'statementProseMappings':len(statements),'shorthandRows':len(shorthand),'sourceContexts':len(reads),'sourceDocuments':len({r['docId'] for r in reads.values()}),'inputs':len(inputs),'inventoryScreenReferences':sum(len(j['inventoryIds']) for j in journeys),'wholeRoleCoverage':0,'newSemanticFacts':0,'newSoftwareChecks':0,'stageAcceptance':'NOT_GRANTED'})
print((OUT/'VALIDATION.json').read_text(encoding='utf-8'))
