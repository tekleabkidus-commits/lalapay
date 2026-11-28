"""Adapt028 source validation while preserving its original remainder audit."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;BASE=OUT.parent/'preparation-028'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=(BASE/'build-reconciliation.py').read_text(encoding='utf-8')
pairs=[
 ("('027',U0/'preparation-027',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]","('027',U0/'preparation-027',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']),('028',U0/'preparation-028',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]"),
 ("U0/'preparation-027/CURRENT-REPRESENTATION.json'","U0/'preparation-028/CURRENT-REPRESENTATION.json'"),
 ("len(priorFacts)==689","len(priorFacts)==763"),("len(oldNamed)==128","len(oldNamed)==140"),
 ("len(facts)==12 and sum(map(len,facts.values()))==74","len(facts)==7 and sum(map(len,facts.values()))==65"),
 ("OUT/'REMAINDER-AUDIT.json'","U0/'preparation-028/REMAINDER-AUDIT.json'"),("OUT/'audit-remainder.py'","U0/'preparation-028/audit-remainder.py'"),
 ("UISEM-028-","UISEM-029-"),("len(ledger)==74","len(ledger)==65"),("for f in ledger})==74","for f in ledger})==65"),
 ('historical027Representation','historical028Representation'),('historical027Combined','historical028Combined'),('new028','new029'),
 ('_025_027_AND_OR_028','_025_027_028_AND_OR_029'),('_025_027_OR_028','_025_027_028_OR_029'),
 ("for r in combined)==12","for r in combined)==7"),
 ('74 individually authored facts across12 remaining agent/staff units only','65 individually authored facts across7 remaining substantive agent addendum units only'),
 ("'priorFacts':689","'priorFacts':763"),("'facts':74,'units':12","'facts':65,'units':7"),
 ("'facts':763,'units':208,'namedFactUnits':140,'unitsWithoutNamedFacts':68","'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61"),
 ("for r in selection)==5","for r in selection)==7"),
 ("'selectedUnits':12,'outsideOriginal967':5,'insideOriginal967':7","'selectedUnits':7,'outsideOriginal967':7,'insideOriginal967':0"),
 ('original208surface units contain all12','original208surface units contain all7'),
 ('Five selected units lie outside967 but inside208; seven lie inside967','All seven selected units lie outside967 but inside208'),
 ("'facts':74,'newUnits':12,'priorFactsPreserved':689","'facts':65,'newUnits':7,'priorFactsPreserved':763"),
 ("'facts':74,'newUnits':12,'combinedFacts':763,'combinedNamedUnits':140,'unitsWithoutNamedFacts':68","'facts':65,'newUnits':7,'combinedFacts':828,'combinedNamedUnits':147,'unitsWithoutNamedFacts':61")
]
diagnostics=[]
for old,new in pairs:
 n=s.count(old);assert n,(old,n);diagnostics.append({'old':old,'new':new,'matches':n});s=s.replace(old,new)
start=s.index('owners=');end=s.index('\nledger=[]',start)
s=s[:start]+"owners={'transfer':'domains31 transfer policy/eligibility/preview/privacy/lifecycle/receipt/correction; api04/backend03 actual DTO/binding and frontend08 intent owners','limits':'domains24 per-limit consumption/release/admitted historical window and api09 guard payload owners','statement':'domains20 publication/revision/availability and api02 provider-lineage semantics; agent own-account API/permission/basis binding remains OPEN','general':'frontend02 source-required acceptance scenarios with actual Auth/Files/financial/runtime owners'}"+s[end:]
(OUT/'build-reconciliation.py').write_text(s,encoding='utf-8')
r=(BASE/'run-validation.py').read_text(encoding='utf-8')
r=r.replace(",'REMAINDER-AUDIT.json','audit-remainder.py'",'')
old="('preparation-027',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json'])]";assert old in r
r=r.replace(old,old[:-1]+",('preparation-028',['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json','REMAINDER-AUDIT.json','audit-remainder.py'])]")
(OUT/'run-validation.py').write_text(r,encoding='utf-8')
(OUT/'VALIDATOR-PREPARATION.json').write_text(json.dumps({'baseScriptSha256':sha(BASE/'build-reconciliation.py'),'preparedScriptSha256':sha(OUT/'build-reconciliation.py'),'replacements':diagnostics,'additionalEdits':'Transfer/limit/statement owner groups and unchanged original028audit references; runner archives its exact source dependencies','softwareMutation':False},indent=2)+'\n',encoding='utf-8')
print('Prepared029 source validator and short-path archive runner; no validation executed.')
