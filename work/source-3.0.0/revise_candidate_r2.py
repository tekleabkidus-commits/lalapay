from pathlib import Path
import csv,difflib,hashlib,json,re,shutil
ROOT=Path(__file__).resolve().parents[2];OLD=ROOT/'candidate-documentation-3.0.0';C=ROOT/'candidate-documentation-3.0.0-r2';B=ROOT/'documentation';W=ROOT/'work/source-3.0.0'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,s):p.write_bytes(s.encode('utf-8'))
def js(p,v):save(p,json.dumps(v,indent=2,ensure_ascii=False)+'\n')
assert not C.exists();old={p.relative_to(OLD).as_posix():sha(p) for p in OLD.rglob('*') if p.is_file()};shutil.copytree(OLD,C)
sec=C/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';t=sec.read_text(encoding='utf-8')
start=t.index('Proposed broker transport is a private Unix-domain socket');end=t.index('\n\nBootstrap audit',start)
t=t[:start]+(W/'request-auth-r2.md').read_text(encoding='utf-8').rstrip()+t[end:]
t=t.replace('| FX02 | Peer UID/PID/start-time/lineage checks, forged consumer and transferred descriptor denied; phase changes seal prior grants |','| FX02 | Per-request kernel sender/framing checks; original-PID-live transferred descriptor denied; capability/FD-export/response-read restrictions and phase sealing verified under §9 |')
save(sec,t)
for name in ['CHANGELOG.md','docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md']:
 p=C/name;t=p.read_text(encoding='utf-8');t+='''

### CHG-0009 candidate revision r2 — S1B-SRC-011-F01

The first immutable candidate remains retained as REQ-011 / ZIP d3d08de09f96996dbd72a709dff4afd078774e2e4dbb354b72e85d13b21f568d. Its connection-time SO_PEERCRED description could not satisfy its own transferred-descriptor denial requirement. security/09 §9 now specifies one bounded SOCK_SEQPACKET request, SO_PASSCRED/SCM_CREDENTIALS sender authentication on every recvmsg, ancillary/truncation rejection, launch-bound live identity/capability checks and separate FD-export/response-custody restrictions. FX02 and the contract/model faults match those obligations. This is an unadopted design repair, not an implemented bypass or a runtime PASS. S1B-SRC-011-F01 is FIXED_PENDING_AGENT_RETEST. Source/library candidate versions remain3.0.0/security2.0.0 within the same unreleased CHG-0009; comparison is still against actual2.1.0, with all six substantive changed bodies. No qualified approval, source adoption or material issuance follows.
''';save(p,t)
matrix=C/'docs-engineering/97-CONSISTENCY-MATRIX.md';t=matrix.read_text(encoding='utf-8');t+='\n\nCandidate r2 M42/M43 clarification: security/09 §9 and FX02 own per-request kernel sender/framing and separate descriptor/response custody. The static contract models transferred-sender denial; actual socket/capability/ancillary evidence remains BLOCKED, not agent-proven runtime.\n';save(matrix,t)
p=C/'RELEASE-REVIEW.md';t=p.read_text(encoding='utf-8');t+='\n\nCandidate revision r2 corrects S1B-SRC-011-F01 with exact per-message sender authentication and descriptor/response custody in security/09 §9, corresponding FX02 and static fault cases. Preserve the full first candidate and REQ-011; no source version is adopted. This r2 archive has a distinct filename/hash. Finding status is FIXED_PENDING_AGENT_RETEST, qualified reviews and all G004 phases remain OPEN.\n';save(p,t)
p=C/'START-HERE.md';t=p.read_text(encoding='utf-8').replace('# LalaPay3.0.0 candidate — NOT ADOPTED','# LalaPay3.0.0 candidate revision r2 — NOT ADOPTED');save(p,t)
contract=json.loads((C/'FIXTURE-CONTRACT.json').read_text(encoding='utf-8'));contract['candidate_revision']='r2';contract['owner_sha256']=sha(sec)
contract['store']['transport']='pathname AF_UNIX/SOCK_SEQPACKET; one request per connection'
contract['store']['peer_checks']=['per-message SCM_CREDENTIALS PID/UID/GID','launch-held pidfd','start-time','registered lineage','phase','no privileged credentials']
contract['request_protocol']={'version':1,'max_packet_bytes':4096,'requests_per_connection':1,'socket':'SOCK_SEQPACKET','receive':'recvmsg','SO_PASSCRED':True,'credential_records':1,'reject_flags':['MSG_TRUNC','MSG_CTRUNC'],'reject_ancillary':['SCM_RIGHTS','missing credentials','duplicate credentials','unknown ancillary'],'sender_basis':'kernel per-message SCM_CREDENTIALS; never connection-only SO_PEERCRED','match_launch_pidfd_ids':True,'drop_client_capabilities':True,'reject_descriptor_export':True,'prevent_unauthorized_response_read':True,'client_send_api':'send/write only; sendmsg/sendmmsg denied','runtime_status':'BLOCKED/NOT_RUN'}
js(C/'FIXTURE-CONTRACT.json',contract)
# Every changed live doc still compares to its actual2.1.0 predecessor.
m=json.loads((C/'docs-manifest.json').read_text(encoding='utf-8'));m['candidate_revision']='r2'
for row in m['documents']:row['sha256']=sha(C/row['path'])
js(C/'docs-manifest.json',m)
maps=json.loads((C/'SECTION-MAP-REVIEW.json').read_text(encoding='utf-8'))
for row in maps['mappings']:
 p=C/row['path'];lines=p.read_text(encoding='utf-8').splitlines();row['line']=lines.index(row['actual_heading'])+1;row['sha256']=sha(p)
js(C/'SECTION-MAP-REVIEW.json',maps)
changed=[r['path'] for r in m['documents'] if sha(B/r['path'])!=sha(C/r['path'])]
save(C/'OWNER-DIFF.patch',''.join(''.join(difflib.unified_diff((B/p).read_text(encoding='utf-8').splitlines(keepends=True),(C/p).read_text(encoding='utf-8').splitlines(keepends=True),fromfile='2.1.0/'+p,tofile='3.0.0-candidate-r2/'+p)) for p in changed))
save(C/'CANDIDATE-R2-DIFF.patch',''.join(''.join(difflib.unified_diff((OLD/p).read_text(encoding='utf-8').splitlines(keepends=True),(C/p).read_text(encoding='utf-8').splitlines(keepends=True),fromfile='candidate-r1/'+p,tofile='candidate-r2/'+p)) for p in changed if sha(OLD/p)!=sha(C/p)))
js(C/'VERIFICATION-RESULTS.json',{'status':'R2_PREPARING_NOT_RELEASE_EVIDENCE','first_candidate_preserved':True,'finding':'S1B-SRC-011-F01','disposition':'FIXED_PENDING_AGENT_RETEST','runtime':'BLOCKED/NOT_RUN','qualified_reviews':'PENDING','adoption':'NOT_ADOPTED'})
assert old=={p.relative_to(OLD).as_posix():sha(p) for p in OLD.rglob('*') if p.is_file()}
print('Created r2, preserved180 first-candidate members; update packaged validator/model before final checks.')
