from pathlib import Path
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;PB=ROOT/'implementation-playbook-1.0.1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(n,v):(OUT/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
up=PB/'registers/SOURCE-UNITS.csv';dp=PB/'registers/SOURCE-DOCUMENTS.csv';units={u['unit_id']:u for u in rows(up)};docs={d['doc_id']:d for d in rows(dp)}
def source(uid):
 u=units[uid];d=docs[u['doc_id']];p=PB/'reference/baseline-2.1.0'/d['source_path'];assert sha(p)==d['sha256'];text='\n'.join(p.read_text(encoding='utf-8').splitlines()[int(u['start_line'])-1:int(u['end_line'])]);assert text==u['text'] and hashlib.sha256(text.encode()).hexdigest()==u['text_sha256']
 return {'unitId':uid,'docId':u['doc_id'],'path':p.relative_to(ROOT).as_posix(),'fileSha256':sha(p),'startLine':int(u['start_line']),'endLine':int(u['end_line']),'text':text,'textSha256':u['text_sha256']}
aspects={
 'SRC072-U0040':'Source-defined unavailable-agent submitted-deposit entry, dual confirm/custom and separate PNF review; domain/API evidence wording qualified.',
 'SRC072-U0035':'Reuse the staff evidence/notes/reason/MFA/maker-checker frame for confirmation proposals and supplied checker views; no frozen-age meaning is invented for deposits.',
 'SRC045-U0054':'Confirm evidence asserts agent received the exact amount; agent-float debit and player credit consequences use supplied decimal values only.',
 'SRC045-U0055':'PNF is single approver plus evidence; no ledger/player credit, no extra mandatory note/reason introduced by this local example.',
 'SRC045-U0033':'Submitted deposits never auto-expire; non-submitted example states have no on-behalf action.',
 'SRC046-U0017':'Display supplied exact/downward/upward consequences; current evidence matches selected amount, no client hold/delta/arithmetic.',
 'SRC046-U0025':'Cap refusal keeps original submitted request; no false exact/downward, PNF or manual splitting to evade limits.',
 'SRC046-U0038':'Custom input equal to requested uses the supplied exact/NONE consequence; button choice does not derive financial type.',
 'SRC045-U0057':'Full-C staff/tenant on-behalf caps apply at successful execution; supplied headroom/window labels, no proposal/approval consumption.',
 'SRC125-U0015':'Two canonical source permissions underlie supplied confirm and PNF rendering bits; no guessed role/grant or generated matrix claim.',
 'SRC125-U0039':'Current supplied MFA gates every dangerous review; actual session-bound step-up/intent replay remains open.',
 'SRC011-U0031':'Supplied pending/checker sealed fields and expiry; distinct holder/current version/payload equality/status checks; no202creation or authenticated hash.',
 'SRC070-U0014':'All money supplied as exact strings; only shared formatting and exact fixture lookup/equality, no financial truth calculation.',
 'SRC070-U0020':'New local copy keys and optional problem-copy overrides; current result keys translate at render; real language-pack delivery remains open.',
 'SRC079-U0009':'Native dialog Cancel focus, editable consent invalidation and opener/heading restoration; scoped keyboard checks only.',
 'SRC079-U0013':'Visible labels, required confirmation/checker fields and linked inline errors; PNF note remains optional.',
 'SRC079-U0019':'Expanded custom upward proposal at390/800/1280 checks overflow/targets/axe; no whole-device/AT or all-checker-layout acceptance.'
}
ranges={'frontend/01':[(46,52)],'frontend/03':[(76,88)],'frontend/10':[(13,48)],'domains/07':[(71,71),(79,79),(85,85),(91,119)],'domains/08':[(28,39),(48,49),(71,75),(87,87)],'domains/24':[(80,80),(101,101),(115,117)],'security/03':[(26,45),(74,78)],'security/13':[(53,54)],'api/05':[(33,33),(48,50)]}
selected=list(dict.fromkeys(list(aspects)+[uid for uid,u in units.items() if any(a<=int(u['start_line'])<=b for a,b in ranges.get(u['doc_id'],[]))]));reads=[source(uid) for uid in selected]
save('SOURCE-READS.json',{'records':reads,'boundary':'Exact frozen source/context read and joined; no whole-unit/semantic-ledger mutation'})
save('SOURCE-CONTRACT.json',{'sourceRelease':'2.1.0','planningRelease':'1.0.1','registerInputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in [up,dp]],'unitAspects':[{**source(uid),'boundedPreparationAspect':text,'remainingOwnedGap':'Authenticated permission/state/DTO/evidence/MFA/approval/intent/cap/provider/financial joins and applicable required scenarios remain incomplete; real AT/copy delivery/deployed qualification remains open.','wholeUnitAcceptance':'NOT_CLAIMED','semanticQueueMutation':'NONE'} for uid,text in aspects.items()],'qualifications':['PNF frontend03 encourages evidence, while normative domain07/API05 require it; local gating retains both wordings, no qualified-owner closure of the join.','Confirmation uses mandatory shared-frame notes/reason; optional PNF notes add no new required reason policy.','Evidence outcome and verified received amount are supplied local flags, not real proof or Files admission.','Custom NONE/downward/upward/delta/caps are supplied values, never client calculations; 12invalid/unsupported inputs are UI-only checks.','Complete supplied checker payloads only; rejection of incomplete/inaccessible evidence is an open owner integration. Cap-blocked complete proposal rejection is separate from approval.','Supplied approval expiry display does not compute authority or automatically expire deposits; current owner status is the local gate.','App-specific examples, no new shared interactive primitive, backend action or U0 acceptance.'],'status':'SEVENTEEN_BOUNDED_ON_BEHALF_ASPECTS_ONLY'})
print(json.dumps({'sourceContextUnits':len(reads),'boundedAspects':len(aspects),'status':'PASS_EXACT_SOURCE_CONTEXT_ONLY'}))
