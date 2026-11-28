"""Author029 source-only capturer from028's preserved protocol, with explicit deltas."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent;BASE=OUT.parent/'preparation-028'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=(BASE/'capture-checkpoint.py').read_text(encoding='utf-8')
# Protect old identifiers while shifting only this checkpoint and its base.
s=s.replace('S2A-REQ-028','S2A-REQ-TARGET').replace('S2A-REQ-027','S2A-REQ-028').replace('S2A-REQ-TARGET','S2A-REQ-029')
pairs=[
 ('Freeze028','Freeze029'),('678da333c180700f9af46133be0879f930ac6f3cd244eb34d77b2e0987c9bd3b','aefc5db876f1e4bab7ad9d5cd9294ef51dc417f00cb336b5f9de7be13622f184'),
 ('validation-20260909T092032Z','validation-20260909T093004Z'),('len(base)==287','len(base)==336'),
 ('len(mapping)==len(im)==52','len(mapping)==len(im)==48'),
 ('==(74,12,689,410)','==(65,7,763,276)'),('len(facts)==74','len(facts)==65'),
 ("'facts':763,'units':208,'namedFactUnits':140,'unitsWithoutNamedFacts':68","'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61"),
 ("selection['outsideOriginal967']==5 and selection['insideOriginal967']==7","selection['outsideOriginal967']==7 and selection['insideOriginal967']==0"),
 ("(OUT/f'B{number}-DISPOSITION.json')","(U0/'preparation-028'/f'B{number}-DISPOSITION.json')"),
 ('## REQ028 — Agent/staff inventory source reconciliation','## REQ029 — Agent addendum inventory source reconciliation'),
 ('# Agent/staff source reconciliation','# Agent addendum source reconciliation'),
 ("'facts':74,'newUnits':12,'sourceContextUnits':410,'combinedFacts':763,'combinedNamedUnits':140,'unnamedUnits':68","'facts':65,'newUnits':7,'sourceContextUnits':276,'combinedFacts':828,'combinedNamedUnits':147,'unnamedUnits':61"),
 ("'remainingSubstantiveUnits':7","'remainingSubstantiveUnits':0"),
 ("'B028':'PENDING'","'B028':'PENDING_AT_CAPTURE','B029':'PENDING'"),
 ("'sourceFacts':74,'newUnits':12","'sourceFacts':65,'newUnits':7")
]
diagnostics=[]
for old,new in pairs:
 n=s.count(old);assert n,(old,n);diagnostics.append({'old':old,'new':new,'matches':n});s=s.replace(old,new)
start=s.index("continuity=json.loads");end=s.index("selected.update(p for p in OUT.rglob",start)
s=s[:start]+"""for p in records:
 data=p.read_bytes();assert data==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes() and b'## REQ029 ' not in data
selected.update(U0/'preparation-028'/n for n in ['B026-DISPOSITION.json','B027-DISPOSITION.json','B027-VERIFICATION-ATTEMPTS.json','verify-b027-first-attempt.py','b027-verification-retry.stdout.log','b027-verification-retry.stderr.log'])
"""+s[end:]
start=s.index('details=');end=s.index(';prefixes={}',start)
s=s[:start]+"details={'':'Parent:65newfacts7agentaddendumunits, no softwarechange; B028reviewpending and029proposed.','U0.01':'828facts147/208units61unnamed structuralentries retained/open;276contexts,7outside967inside208. Allpriorqueues/ledgers immutable; no wholeunitacceptance.','U0.02':'Transfer/limits/statement requirements named with privacy/preview/agentstatement binding gaps; next remaining U0.02components/states/keyedcopy. No component changed here.','U0.03':'Exact026-028119inputs16artifacts; no build/dependency/backendchange. Originalcatalog and shortmappedsourcearchives verified.','U0.04':'65future required source scenarios, no newsoftwaretests. Prior02666unit155browser remains scoped historical evidence. Auth/Files/financial/AT/device/deployed gapsOPEN.'}"+s[end:]
s=s.replace("'base027PrefixBytes'","'base028PrefixBytes'").replace("'intermediateContinuity':'DRAFT-CONTINUITY.json then B026-CLOSURE-CONTINUITY.json'","'intermediateContinuity':'NONE; exact028record prefix'")
start=s.index("write(OUT/'NEXT-ACTION.md'");end=s.index('\ngit=subprocess.run',start)
s=s[:start]+"write(OUT/'NEXT-ACTION.md','# Next action\\n\\nB reviews02965facts/276contexts separately after028; allimplementationOPEN. A continues source-defined U0.02 components/dialogs/states/keyedcopy with exact bounded runtime evidence. Keep61structural identities/open gaps and allfrozenhistory. User4870untouched; U0NOT_GRANTED.\\n')"+s[end:]
s=s.replace("'scope':'74agent/staff sourcefacts12newunits410contexts; proposedremainderclassification; unchanged026/027software; tenrecordappends andB026/B027scopedclosures'","'scope':'65agent addendum sourcefacts7newunits276contexts;61structuralidentitiesretained; unchanged026-028software; tenrecordappends andB028pending'")
start=s.index("write(REQ.parent/'S2A-REQ-029.md'");end=s.index('\nassert all(sha(REQ/',start)
s=s[:start]+'''write(REQ.parent/'S2A-REQ-029.md',f"""# S2A-REQ-029 — seven agent addendum source units

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)}files.65facts7previouslyunnamedfrontend02units276contexts. Proposed828facts147/208units61structural/source-metadata entries remainunnamed/open; no implementation orwholeunitacceptance. All7outside967inside208; actualallocations/original967/exact195/124 andallpriorledgers unchanged. Source2.1.0/adopted1.0.1/U0NOT_GRANTED.

Review FACT-LEDGER/REVIEW-LEDGER/SOURCE-READS and first093004Zarchivedvalidator:65anchors7disjointunits276contexts,{len(mapping)}shortmappedinputs6outputs/raw. Transferprivacy/preview/intent/retry/receipt/correction/limits and immutable statement/zero/null requirements are qualified. Api02providerlineage semantics do not bindagentportal; own-accountroute/DTO/permission/basis remainsOPEN. Same135software026-028/no newsoftwarechecks or resources. Originalcatalog/pathpreflight/noHEAD retained.

B02874facts/proposed19substantive61structural audit remainspending; new02965facts separate. ReverifiedB0261058closure/B027304sourcepass/leadscopedacceptance andexact028recordprefixes. Alltenappendedactualsource/review/gaps. Source-read nonexistentdomains32 andemptyoutofrangeapi02helperqualified, correctedfullrelevantread; unarchivedanchorpreflightnotreplayableevidence. Userexact“all good”/stable4870untouched. AcontinuesremainingU0.02components/states/keyedcopy whileBreviewsimmutable028/029.
""")'''+s[end:]
(OUT/'capture-checkpoint.py').write_text(s,encoding='utf-8')
(OUT/'CAPTURE-PREPARATION.json').write_text(json.dumps({'baseScriptSha256':sha(BASE/'capture-checkpoint.py'),'preparedScriptSha256':sha(OUT/'capture-checkpoint.py'),'replacements':diagnostics,'additionalEdits':'Checkpoint/base IDshift, exact028prefix protocol, priorBdispositionselection, actual029child/request/next narratives; no runtime or source changes'},indent=2)+'\n',encoding='utf-8')
print('Prepared029 capturer; no record/request mutation yet.')
