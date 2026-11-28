"""Author the next source validator from the archived, independently reviewed027 pattern."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;BASE=OUT.parent/'preparation-027'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=(BASE/'build-reconciliation.py').read_text(encoding='utf-8')
pairs=[
 ('authored checkout facts','authored agent/staff facts'),
 ("('025',U0/'preparation-025',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]", "('025',U0/'preparation-025',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('027',U0/'preparation-027',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]"),
 ("U0/'preparation-025/CURRENT-REPRESENTATION.json'","U0/'preparation-027/CURRENT-REPRESENTATION.json'"),
 ("len(priorFacts)==636","len(priorFacts)==689"),("len(oldNamed)==113","len(oldNamed)==128"),
 ("len(facts)==15 and sum(map(len,facts.values()))==53","len(facts)==12 and sum(map(len,facts.values()))==74"),
 ("src['docId']=='frontend/05'","src['docId'] in ['frontend/02','frontend/03']"),
 ("config['unitGroups'][str(int(uid[-4:]))]","config['unitGroups'][uid]"),
 ("'surface':'iframe-checkout','role':'Player in a valid server-created checkout session bound to one transaction; public reference and origin alone never confer authority'","'surface':'agent-portal' if src['docId']=='frontend/02' else 'tenant-backoffice','role':'Authenticated agent with current assignment/lifecycle/allowance and feature guards' if src['docId']=='frontend/02' else 'Authenticated tenant staff within current canonical permissions and tenant scope'"),
 ('assigned checkout UI/engineering integration owners','assigned agent/backoffice UI/engineering integration owners'),
 ("UISEM-027-","UISEM-028-"),("len(ledger)==53","len(ledger)==74"),("for f in ledger})==53","for f in ledger})==74"),
 ('historical025Representation','historical027Representation'),('historical025Combined','historical027Combined'),('new027','new028'),
 ('_025_AND_OR_027','_025_027_AND_OR_028'),('_025_OR_027','_025_027_OR_028'),
 ("for r in combined)==15","for r in combined)==12"),
 ('53 individually authored facts across15 remaining checkout units only','74 individually authored facts across12 remaining agent/staff units only'),
 ("'priorFacts':636","'priorFacts':689"),("'facts':53,'units':15","'facts':74,'units':12"),
 ("'facts':689,'units':208,'namedFactUnits':128,'unitsWithoutNamedFacts':80","'facts':763,'units':208,'namedFactUnits':140,'unitsWithoutNamedFacts':68"),
 ("for r in selection)==0","for r in selection)==5"),
 ("'selectedUnits':15,'outsideOriginal967':0,'insideOriginal967':15","'selectedUnits':12,'outsideOriginal967':5,'insideOriginal967':7"),
 ('original208surface units contain all15','original208surface units contain all12'),
 ('All15 are already in the queue','Five selected units lie outside967 but inside208; seven lie inside967'),
 ("'facts':53,'newUnits':15,'priorFactsPreserved':636","'facts':74,'newUnits':12,'priorFactsPreserved':689"),
 ("'facts':53,'newUnits':15,'combinedFacts':689,'combinedNamedUnits':128,'unitsWithoutNamedFacts':80","'facts':74,'newUnits':12,'combinedFacts':763,'combinedNamedUnits':140,'unitsWithoutNamedFacts':68")
]
diagnostics=[]
for old,new in pairs:
 n=s.count(old);assert n,(old,n);diagnostics.append({'old':old,'new':new,'matches':n});s=s.replace(old,new)
start=s.index('owners=');end=s.index('\nledger=[]',start)
s=s[:start]+"owners={'general':'frontend01/06/08/09/10 canonical app/reconciliation/state/security/accessibility; api04 and lifecycle owners','manual':'domains09 manual lookup/linkage/reference/evidence and transaction guards; domains24 limits; api04/Files/auth owners','funding':'domains29 sealed requests/approval/ledger and digest lifecycle; backend09 secure Files; security13 SoD/allowance; api04/feature/auth owners','features':'domains23/28 emergency/effective entry gates and lifecycle distinction; domains27 player cancel; api09 cap window','mobile':'frontend07 actual PWA/platform behavior and domains13 current-work grace, not routing eligibility','security':'frontend09 and backend09 authorized reveal/evidence/leakage/audit owners','staff':'security03 canonical tenant permissions, api05 contracts and frontend dangerous pattern'}"+s[end:]
needle="config=json.loads((OUT/'CONTEXT-RANGES.json').read_text())"
addition="""
audit=json.loads((OUT/'REMAINDER-AUDIT.json').read_text())
assert audit['facts']==689 and audit['namedUnits']==128 and len(audit['records'])==80
assert all(sha(ROOT/i['path'])==i['sha256'] for i in audit['inputs'])
assert audit['proposedCounts']=={'SOURCE_METADATA':4,'HEADING':47,'SUBSTANTIVE_PENDING':19,'SEPARATOR':4,'TABLE_HEADER_OR_SEPARATOR':4,'STRUCTURAL_LABEL':2}
assert set(facts)<={r['unitId'] for r in audit['records'] if r['proposedClassification']=='SUBSTANTIVE_PENDING'}
assert all(r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['implementationStatus']=='OPEN' and r['classificationReview']=='PENDING_B' for r in audit['records'])
"""
assert needle in s;s=s.replace(needle,needle+addition)
s=s.replace("OUT/'REVIEW-LEDGER.md',Path(__file__).resolve()","OUT/'REVIEW-LEDGER.md',OUT/'REMAINDER-AUDIT.json',OUT/'audit-remainder.py',Path(__file__).resolve()")
(OUT/'build-reconciliation.py').write_text(s,encoding='utf-8')
r=(BASE/'run-validation.py').read_text(encoding='utf-8').replace("docids={'frontend/05'}","docids={'frontend/02','frontend/03','frontend/04','frontend/05'}")
r=r.replace("'run-validation.py']","'run-validation.py','REMAINDER-AUDIT.json','audit-remainder.py']")
old="('preparation-025',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]"
assert old in r;r=r.replace(old,old[:-1]+",('preparation-027',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]")
(OUT/'run-validation.py').write_text(r,encoding='utf-8')
(OUT/'VALIDATOR-PREPARATION.json').write_text(json.dumps({'baseScriptSha256':sha(BASE/'build-reconciliation.py'),'preparedScriptSha256':sha(OUT/'build-reconciliation.py'),'replacements':diagnostics,'additionalEdits':'Explicit per-doc role/surface, full-unit group keys, owner groups, proposed remainder audit/input checks and runner archive inputs','softwareMutation':False},indent=2)+'\n',encoding='utf-8')
print('Prepared028 source validator and short-path archive runner; no validation executed.')
