"""Author a separate non-adopted candidate; never edit supplied source or held ZIPs."""
from pathlib import Path
from datetime import datetime, timezone
import csv, difflib, hashlib, json, re, shutil, sys

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'documentation'
OUT=ROOT/'candidate-documentation-3.0.0'
WORK=ROOT/'work/source-3.0.0'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(s.encode('utf-8'))
def js(p,v):save(p,json.dumps(v,indent=2,ensure_ascii=False)+'\n')
before={p.relative_to(BASE).as_posix():sha(p) for p in BASE.rglob('*') if p.is_file()}
if OUT.exists():raise SystemExit('Refusing to overwrite candidate directory')
changelog=(BASE/'CHANGELOG.md').read_text(encoding='utf-8')
if 'CHG-0009' in changelog:raise SystemExit('Chosen CHG already exists')
shutil.copytree(BASE,OUT)
js(WORK/'source-before.json',before)

def revise(rel,ver,fn):
 p=OUT/rel;t=p.read_text(encoding='utf-8');head,body=t.split('---',2)[1:]
 old=re.search(r'^doc_version: (.+)$',head,re.M).group(1)
 head=re.sub(r'^doc_version: .+$','doc_version: '+ver,head,flags=re.M)
 head=re.sub(r'^changed_on: .+$','changed_on: 2026-09-09',head,flags=re.M)
 head=re.sub(r'^change_ref: .+$','change_ref: CHG-0009',head,flags=re.M)
 head=re.sub(r'^supersedes: .+\n?','',head,flags=re.M).rstrip()+'\nsupersedes: '+old+'\n'
 save(p,'---'+head+'---'+fn(body))

sec='docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
def security(body):
 body=body.replace('## 1. The refs-only axiom (normative)', '**Candidate release3.0.0: NOT ADOPTED. Qualified review and SUP-G004-A/B/C are OPEN. §§7–13 define the exact bounded fixture proposal; no provisioning authority is granted by delivery.**\n\n## 1. The refs-only axiom (normative)')
 # Keep the axiom and state the narrow custody rule in the same MAJOR owner diff.
 body=body.replace('DB-dump scans and repo secret-scans enforce continuously (`security/12`).','DB-dump scans and repo secret-scans enforce continuously (`security/12`). For the bounded fixture in §§7–12 only, protected volatile store leases may hold operational material, and PostgreSQL\'s isolated authentication catalog may hold the necessary salted SCRAM verifiers. These are sensitive store/authentication custody, not application tables, general configuration or publishable dumps. All other parts of the axiom remain binding; the explicit custody addition is subject to the same MAJOR qualified review.')
 rows='''| PostgreSQL connection credentials, separated by infrastructure plane and database role; including derived SCRAM authentication verifiers | Audited use-time app_rw/app_migrate/app_ro connectors; separately isolated initdb/provisioning administration; exact fixture bindings §8 | Local/CI: new per bounded synthetic run, no reuse, revoked/destroyed with teardown (§§7–12). Hosted issuance disabled until qualified store/namespace/rotation/session-impact contracts and evidence; no numeric hosted cadence presumed. |
| Ephemeral local/CI PostgreSQL-fixture TLS private keys: separate server and per-run test-issuer keys | Isolated server and certificate issuer through the single audited resolver/broker, exact §8 bindings | New keys and trust root each run, bounded validity and verified interruption/teardown (§§7–12). No staging/production TLS provisioning authority. |
'''
 body=body.replace('\nRegistry rule:', '\n'+rows+'\nRegistry rule:')
 # Table must remain contiguous with its existing rows.
 body=body.replace('| Observability/export credentials | V10 path | provider-standard |\n\n| PostgreSQL', '| Observability/export credentials | V10 path | provider-standard |\n| PostgreSQL')
 body=body.replace("Registry rule: a secret class not in this table cannot be provisioned (the store's namespace policy mirrors the table).", "Registry rule: a secret class not in this table cannot be provisioned (the store's namespace policy mirrors the table). The two new rows implement database/01 §§4/12 only through the exact fixture contract below; they do not create a synthetic-secret exemption, privileged application connection or hosted-store parity claim. Configuration/cache remain reference-only. Every actual subtype, bootstrap consumer and lease uses the single audited resolver with exact plane/run/role authorization; audit failure denies release. Source, application config/cache, arguments, logs, client assets and evidence contain no material. Failed cleanup retains a secret-free pending record and leaves the fixture disabled. Hosted provisioning requires its separate qualified contracts and evidence.")
 return body.rstrip()+'\n\n'+(WORK/'security-addition.md').read_text(encoding='utf-8')
revise(sec,'2.0.0',security)
db='docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md'
revise(db,'2.1.1',lambda b:b.replace('Secrets for DB credentials live in the platform secret store (`security/09`).','Secrets for DB credentials live in the platform secret store (`security/09`). The bounded local/CI fixture uses only the explicitly scoped candidate test-store/lease and authentication-verifier custody in security/09 §§7–12, subject to source adoption and qualified test-execution authority; it does not establish platform-store parity. Role separation and TLS are mandatory in that fixture, including bootstrap administration. Hosted issuance remains gated. The candidate itself is NOT ADOPTED and grants no credential or key issuance.'))
idx='docs-engineering/00-README-DOCUMENTATION-INDEX.md'
def index(b):
 b=re.sub(r'\*\*Library release: 2\.1\.0\*\*[^\n]+','**Library release: 3.0.0** (CHG-0009, 2026-09-09; candidate, NOT ADOPTED; exact source2.1.0 predecessor and owner diff in root RELEASE-REVIEW.md; root docs-manifest.json is this candidate inventory).',b)
 b=b.replace('**Documentation status:** Updated library delivered for implementation and owner review.', '**Documentation status:** Candidate library delivered for agent/qualified owner review; no source adoption or operational credential/key issuance.')
 b=b.replace('Release 2.1.0 keeps the same 160 live-file inventory;', 'Candidate release 3.0.0 keeps the same 160 live-file inventory;')
 b+='\n\n### CHG-0009 candidate tracker disposition\n\nNo new live document was added and no prior tracker row was reset. security/09 owns the two inventory additions and exact fixture contract (§§7–13); database/01 §12 consumes it, and 97 §9 traces it. Their versions and whole-file diffs are in CHANGELOG/OWNER-DIFF.patch. All other normative owners, business decisions, external projections, specification and errata remain unchanged. Qualified architecture/security review, affected DB-owner review and SUP-G004-A/B/C remain OPEN. Packaging companions and scripts are covered by package hashes, excluded from the160-live count. Active Playbook/Stage Kit1.0.1 and original source2.1.0 pointers remain unchanged.\n'
 return b
revise(idx,'2.1.1',index)
revise('docs-engineering/97-CONSISTENCY-MATRIX.md','2.2.0',lambda b:b+'''

## 9. Candidate credential and fixture TLS custody (CHG-0009)

| Rule / spec disposition | Current owner | Consumers | Required verification / current state |
|---|---|---|---|
| M42 PostgreSQL credential inventory, exact role/run namespaces and narrow verifier custody; spec-conformant §29.7/§37.3 | security/09 §§1–2,7–9 | database/01 §§4/12; E0.03/04; E0.05/06 inherit dependency; no FE/API payload | FX01–05,07–12; source/contract static review only, actual runtime BLOCKED; SUP-G004-A/B/C OPEN |
| M43 Local/CI server and separate fixture issuer private keys, audited private leases, verified TLS before credential connections | security/09 §§2,8–12 | database/01 §12; E0.03/04; E0.05/06; no hosted or client-key class | FX01–06,09–12; exact SAN/CA/expiry and interruption/cleanup, actual runtime BLOCKED |
| M44 MAJOR source adoption/qualified authority precedes bounded qualification, which precedes distinct hosted acceptance | implementation/08 §§4/7/11; security/09 §12 | source release review; E0 handoffs; future fixture runner | Two distinct qualified architecture/security reviewers with exact artifact IDs, DB owner involvement; agent review labelled; all phases OPEN |

These rows extend technical custody only. No business decision or existing payment/approval state, permission, feature key, error code, ledger type or wire schema moved. Candidate status is NOT ADOPTED; historical matrix rows remain historical/current to their unchanged owners. Root SECTION-MAP-REVIEW.json records actual cited headings and source hashes, rather than inferring contents from numbering.
''')
revise('docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md','1.8.1',lambda b:b+'''

## 14. Candidate3.0.0 audit boundary (CHG-0009)

NOT ADOPTED. This append retains all historical audit text and PASS entries without reusing them as current evidence. security/09 §§1–2/7–13 adds the exact DB-credential/TLS-key inventory and bounded custody contract; database/01 §12 consumes it; 97 §9 maps it. The root RELEASE-REVIEW.md, VERIFICATION-RESULTS.json and accompanying immutable verification report identify actual candidate checks against supplied2.1.0 bytes. Passing documentary checks is not qualified security approval or fixture execution. All FX01–12 runtime scenarios, qualified architecture/security/DB-owner decisions and SUP-G004-A/B/C are pending; no credentials/keys issued. No 2.0.0 or full historical1.5.1 comparison is claimed by this batch. This release's focused mechanical review checks the changed text and unchanged governing catalogs; it does not claim a new full natural-language audit of every old document.
''')
entry='''## 3.0.0 — 2026-09-09 — CHG-0009 — Candidate DB credentials and fixture TLS custody

**CANDIDATE / NOT ADOPTED / NO PROVISIONING AUTHORITY.** The highest change is MAJOR: security/09 changes a closed registry from prohibiting absent database/TLS classes to a precisely bounded proposed authorization after qualified gates. Preserve all eight existing rows; add PostgreSQL credentials (including mandatory derived SCRAM verifier custody) and local/CI server/issuer TLS keys, a single audited broker/resolver, role/run namespaces, protected volatile leases, bootstrap/TLS sequencing and expiry/interruption/cleanup. The lease/authentication-catalog clarification in §1 is an explicit part of the MAJOR diff, not a hidden wording exception. Actual execution remains blocked.

Annotated spec-conformant: security/09 implements Spec §29.7 separated environments and §37.3 scoped secret management/rotation. No business decision, payment semantics, public permission, feature key, API error, ledger/state string or wire contract changes. No errata/spec or98 modification is proposed; any identified deviation requires same-batch errata before adoption. The author assessment is not a qualified owner approval. Required quorum: at least two distinct qualified reviewers collectively including architecture owner and security engineer, affected DB-owner involvement, exact artifact identities and decision scope (implementation/08 §§4/7/11). All are PENDING. Agent reviews remain agent reviews. SUP-G004-A/B/C all OPEN; only A can authorize the exact bounded run producing B; C is separately hosted.

| Exact doc_id / file | Prior → candidate version | Classification and reason |
|---|---|---|
| security/09 — docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md | 1.0.0 → 2.0.0 | MAJOR behavior/custody change and concrete fixture contract |
| database/01 — docs-engineering/database/01-POSTGRESQL-ARCHITECTURE.md | 2.1.0 → 2.1.1 | PATCH owner cross-reference; TLS, platform-store/least-privilege controls retained |
| 97 — docs-engineering/97-CONSISTENCY-MATRIX.md | 2.1.0 → 2.2.0 | MINOR additive technical traceability M42–44 |
| 00-README — docs-engineering/00-README-DOCUMENTATION-INDEX.md | 2.1.0 → 2.1.1 | PATCH release header, candidate/activation boundary and unchanged tracker disposition |
| 99 — docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md | 1.8.0 → 1.8.1 | PATCH append candidate verification scope, retain historical conclusions |
| CHANGELOG — CHANGELOG.md | 2.1.0 → 3.0.0 | MAJOR library release record follows highest batch bump |

All six bodies changed; there are no metadata-only bumps. All154 other live documents/fixtures and all historical archive bytes are unchanged from the actual supplied2.1.0 directory. Every source2.1.0 physical file stays unchanged in place. Changed package companions are candidate-specific; prior companions are preserved externally in the supplied source and identified by PREDECESSOR-SHA256.json. The unchanged verifier/regressions are reused with explicit root/baseline; no held1.0.1 or active execution record is replaced. OWNER-DIFF.patch contains the complete live-file diffs, SECTION-MAP-REVIEW.json their actual-heading mappings. Source2.1.0 still governs implementation until a separate adoption decision.

---

'''
revise('CHANGELOG.md','3.0.0',lambda b:b.replace('## 2.1.0 —',entry+'## 2.1.0 —',1))

save(OUT/'START-HERE.md','''# LalaPay3.0.0 candidate — NOT ADOPTED

Read RELEASE-REVIEW.md and security/09 §§1–2/7–13. This complete candidate package is derived from the supplied2.1.0 source, which remains unchanged and active. Playbook and Stage Kit1.0.1 are unaffected. No credential/key issuance or test-execution approval is granted by this package.

Root docs-manifest.json is the160-live-file candidate inventory. PACKAGE-CONTENTS-SHA256.csv independently covers every package member except itself. Archive files retain exact historical bytes. OWNER-DIFF.patch, PREDECESSOR-SHA256.json, SECTION-MAP-REVIEW.json and FIXTURE-CONTRACT.json are review companions, excluded from the live count. VERIFICATION-RESULTS.json names actual checks and pending gates; the external final report binds final package hashes. Qualified review/adoption, actual fixture tests and hosted qualification remain separately pending.
''')
save(OUT/'RELEASE-REVIEW.md','''# Candidate3.0.0 release review

Status: NOT ADOPTED. Source2.1.0 remains active and byte-for-byte unchanged. security/09 1.0.0→2.0.0 is MAJOR; library2.1.0→3.0.0 follows the highest bump. CHG-0009 was absent from the complete supplied CHANGELOG. Six live files change;160 live files remain. Full owner diffs and per-file predecessor/current identities are included. No external projection, source spec/errata/business decision or application/policy pointer changes.

The closed secret registry omitted PostgreSQL credentials although database/01 requires them. The candidate adds their precise role/plane scope, plus the separate server and issuer TLS keys needed for a self-contained local/CI fixture. It expressly accounts for sensitive SCRAM authentication verifiers and protected volatile operational leases in the same MAJOR owner diff. Read security/09 §§7–13 for the complete proposed broker, consumer, audit, TLS, session and interruption/cleanup contract. No implementation, host identity or successful runtime is presumed.

Source conformance is the author's documented assessment of actual Spec §29.7 and §37.3; qualified review may require further changes/errata. The exact supplied2.1.0 directory is the comparative baseline. Historical2.0.0/1.5.1 checks are not recast as new results. The frozen verifier runs outside the package and writes outside it; final integrity/version/mechanical/negative evidence is packaged as a separate immutable review input, with pre-final summary inside this package. No circular self-hash claim.

Qualified review record (all PENDING): at least two distinct actual reviewers collectively cover architecture owner (MAJOR) and security engineer (security-normative), with separately identified affected database-owner involvement and documented role overlap if any. Each must record actual identity/qualification, source+contract+code/runtime hashes, decision/time and authorized scope. No named person or approval is supplied. Agent review is separate and cannot satisfy these roles. Full authoring/delivery is permitted under implementation/08 §11 while these gates remain pending.

SUP-G004-A OPEN: exact amendment adoption plus qualified review/authorization of the bounded qualification implementation and runner precedes operational material generation. B OPEN: that authorized run produces actual FX01–12 evidence and independent acceptance, TLS verified before credential-bearing connections. C OPEN: hosted identities/stores/rotation/pooling/deployment require separate evidence. A draft or agent PASS closes none of these. No stage/application/financial acceptance is requested. No new operational secret, key, certificate, service or database has been created.

Consumers: E0.03 inventory/connector/readiness, E0.04 actual migration/roles, E0.05 database audit/outbox and E0.06 integration CI retain the dependency. Other independent work may continue. Current live handoffs and all review/evidence history remain outside this proposed source package and are preserved. Later adoption must regenerate derived references with reconciliation; never install initial templates over live state.
''')
js(OUT/'PREDECESSOR-SHA256.json',{'release':'2.1.0','source_directory':'documentation','files':before,'zip_sha256':sha(ROOT/'outputs/LalaPay-2.1.0-Updated-Documentation.zip')})
save(OUT/'OWNER-DIFF.patch',''.join(''.join(difflib.unified_diff((BASE/p).read_text(encoding='utf-8').splitlines(keepends=True),(OUT/p).read_text(encoding='utf-8').splitlines(keepends=True),fromfile='2.1.0/'+p,tofile='3.0.0-candidate/'+p)) for p in before if p.endswith('.md') and (p=='CHANGELOG.md' or p.startswith('docs-engineering/')) and sha(BASE/p)!=sha(OUT/p)))
if before!={p.relative_to(BASE).as_posix():sha(p) for p in BASE.rglob('*') if p.is_file()}:raise SystemExit('Source preservation failed')
print('Created candidate; source unchanged:',len(before),'files. Manifest/verification companions must be finalized before packaging.')
