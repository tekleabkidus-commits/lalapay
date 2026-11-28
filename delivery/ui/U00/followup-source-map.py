"""New supplemental evidence only; does not mutate S2A-REQ-001 or its source queue."""
from pathlib import Path
import csv,datetime,json,hashlib
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'delivery/ui/U00/followup-002';OUT.mkdir(exist_ok=True)
source=ROOT/'delivery/ui/U00/U0.01/source-coverage.csv'
rows=list(csv.DictReader(source.open(encoding='utf-8-sig',newline='')))
# Reviewed section-specific evidence and practical limits; no section gets full integration PASS.
rules={
'frontend/01':[
(1,20,'AUTHORITY_REFERENCE','U0.01/U0.03','delivery/ui/U00/U0.03/ARCHITECTURE-AND-TOOLING.md','Normative authority/purpose; no product action conferred.'),
(21,40,'IMPLEMENTED_PREPARATION','U0.03','frontend/apps/;frontend/packages/;frontend/tools/check-boundaries.mjs','Four bundles/packages present; no live realm credential or complete generated client.'),
(41,44,'PARTIAL','U0.03','frontend/tools/serve-artifacts.mjs;frontend/tools/verify-independence.mjs','Local response headers, hashes and retained files tested; deployed hostnames/session-derived framing/retention contract open.'),
(45,54,'PARTIAL','U0.02/U0.04','frontend/packages/shared-utils/src/index.ts;frontend/packages/api-client/src/intent.ts','Decimal display/current versions/intents/code mapping implemented as fixtures. Full translations, real scoped reveals and endpoint contracts missing.'),
(55,58,'PARTIAL','U0.02','frontend/packages/design-system/src/primitives.tsx','18 exports including AppFrame; searchable combobox, virtualization/server pagination and all composed product screens incomplete.'),
(59,66,'PARTIAL_VERIFICATION','U0.02/U0.03','frontend/tests/browser/foundations.spec.ts;frontend/tools/check-artifacts.mjs','26unit/16browser checks cover foundations; backend drift/real golden journeys/numeric budget/production deployment not established.'),
(67,99,'DEPENDENCY_GAP','U0.03','frontend/tools/check-boundaries.mjs','Workspace and raw-network ban implemented; generated API consumer remains missing pending ratified owner export.')],
'frontend/08':[
(1,23,'AUTHORITY_REFERENCE','U0.04','delivery/ui/U00/U0.04/STATE-CONTRACT-STANDARD.md','Scope/taxonomy authority; no complete production state implementation claimed.'),
(24,34,'PARTIAL','U0.04','frontend/packages/api-client/src/authority.ts;frontend/apps/agent-portal/src/InteractionGallery.tsx','Separate draft/resource/local UI example; no query-library adapter, real bootstrap, TTL/window-focus or full reference-cache strategy.'),
(35,42,'PARTIAL','U0.04','frontend/packages/api-client/src/authority.ts;frontend/packages/api-client/src/intent.ts;frontend/tests/state-contracts.test.ts','Immutable single-resource entries and submit-time version test; list id/version references, actual auto-refetch and network adapter missing.'),
(43,54,'IMPLEMENTED_PREPARATION','U0.04','frontend/packages/api-client/src/intent.ts;frontend/tests/state-contracts.test.ts','Stable uncertain/MFA retry and retire/new key behavior tested; generic provisional payload is not generated endpoint money typing or live mandatory-header proof.'),
(55,62,'PARTIAL','U0.04','frontend/packages/api-client/src/intent.ts;frontend/packages/api-client/src/authority.ts','Pure phases and session purge/LRU implemented; routing persistence hook, outstanding live command reconciliation and virtualization absent.'),
(63,70,'PARTIAL_VERIFICATION','U0.04','frontend/tests/state-contracts.test.ts;frontend/tests/browser/foundations.spec.ts','Local key/cache/purge/browser storage checks pass. No real network-header or generated endpoint type test; source suggests a query-class adapter still pending.'),
(71,73,'DEPENDENCY_GAP','U0.04','frontend/packages/api-client/src/fixtures.ts;frontend/packages/api-client/src/errors.ts','Money fixture exact decimal and feature invalidation instructions exist; all real exact-scale request DTOs/FeatureGate refresh adapters remain unratified.'),
(74,99,'PARTIAL','U0.04','frontend/packages/api-client/src/statements.ts;frontend/tests/state-contracts.test.ts','Revision/cursor identity and latest metadata isolation tested; actual transfer preview/debt approval adapters and private server consequences absent.')],
'frontend/09':[
(1,22,'AUTHORITY_REFERENCE','U0.02/U0.03/U0.04','delivery/ui/U00/U0.03/ARCHITECTURE-AND-TOOLING.md','Security scope applies to all apps; source references are not runtime proof.'),
(23,25,'PARTIAL','U0.03','frontend/tools/check-boundaries.mjs;frontend/packages/shared-utils/src/index.ts','React text and safe external URL helper plus raw HTML ban; actual Files sandbox viewer absent.'),
(26,39,'PARTIAL','U0.03','frontend/tools/serve-artifacts.mjs;frontend/tests/browser/foundations.spec.ts','Local hardening response headers and no third-party scripts; tenant framing, CSP report telemetry and deployed policy security review missing.'),
(40,45,'DEPENDENCY_GAP','U0.03/U0.04','frontend/packages/api-client/src/authority.ts;frontend/tools/serve-artifacts.mjs','No real sessions/cookies/XSRF/token transport; all framing denied locally. Pure hygiene fixtures do not close live authentication.'),
(46,50,'IMPLEMENTED_PREPARATION','U0.02','frontend/packages/design-system/src/primitives.tsx;frontend/tests/browser/foundations.spec.ts','Standard/severe examples have confirmation consequence, context, affirmation, audit copy, cancel first/Enter block; complete dangerous-action tier map still missing.'),
(51,54,'PARTIAL','U0.02/U0.03','frontend/packages/design-system/src/primitives.tsx;frontend/tests/browser/foundations.spec.ts','No real secrets/data or telemetry in examples; storage check does not prove future URL/history/log/print/clipboard production redaction.'),
(55,58,'IMPLEMENTED_PREPARATION','U0.03','frontend/package-lock.json;frontend/.npmrc;delivery/ui/U00/verification/20260908T220612Z/08---audit-level-high.log','Pinned dependencies, install scripts disabled, audit zero at run; actual shared CI supply-chain gate not integrated.'),
(59,99,'PARTIAL_VERIFICATION','U0.02/U0.03/U0.04','frontend/tools/check-boundaries.mjs;frontend/tests/browser/foundations.spec.ts','Selected lint/header/keyboard/storage checks; real session expiry/XSRF/tier generation/penetration tests not run.')],
'frontend/10':[
(1,23,'AUTHORITY_REFERENCE','U0.02','delivery/ui/U00/U0.02/DESIGN-SYSTEM.md','Target WCAG2.1AA and component ownership; not conformance certification.'),
(24,28,'PARTIAL','U0.02','frontend/packages/design-system/src/primitives.tsx;frontend/tests/browser/foundations.spec.ts','Native semantic controls, roving tabs, modal wrap/return, skip links, text badges verified; exhaustive control/screen-reader and realtime debouncing still absent.'),
(29,32,'IMPLEMENTED_PREPARATION','U0.02','frontend/packages/design-system/src/primitives.tsx;frontend/tests/browser/foundations.spec.ts','Visible labels, hint/error association, error-summary links and consequence-describedby tested on present fixtures.'),
(33,40,'PARTIAL_VERIFICATION','U0.02','frontend/packages/design-system/src/styles.css;frontend/tests/tokens.test.ts;frontend/tests/browser/foundations.spec.ts','Shipped light text token audit/serious axe/44px and reduced-motion checks; every state/focus pair and full component set still requires review.'),
(41,48,'PARTIAL','U0.02','frontend/packages/design-system/src/styles.css;frontend/tests/browser/foundations.spec.ts','390/800/1280 control parity, cards/mobile sheets, 2x text and logical CSS; 2x translated strings, orientation/RTL and all layouts incomplete.'),
(49,58,'PARTIAL_VERIFICATION','U0.02','frontend/tests/browser/foundations.spec.ts','Foundation browser checks pass; four real golden journeys/NVDA/VoiceOver and release-wide parity NOT_RUN.'),
(59,99,'PARTIAL','U0.02','frontend/apps/backoffice/src/main.tsx;frontend/packages/design-system/src/primitives.tsx','Write-off consequence and distinct statement/debt/availability labels present; parent/child transfer privacy dialog and both saved artifact links need real scoped DTOs.')]
}
mapped=[]
for row in rows:
    doc=row['doc_id']
    if doc not in rules or row['structural_disposition']=='REFERENCE_ONLY_STRUCTURAL_MARKUP':continue
    start,end=int(row['start_line']),int(row['end_line'])
    matching=[r for r in rules[doc] if start<=r[1] and end>=r[0]]
    assert matching,(doc,start,end)
    mapped.append({'unit_id':row['unit_id'],'source_path':row['source_path'],'start_line':start,'end_line':end,'source_text_sha256':row['text_sha256'],'source_excerpt':row['source_text_excerpt'],'owning_substage':';'.join(sorted(set(r[3] for r in matching))),'disposition':';'.join(sorted(set(r[2] for r in matching))),'implementation_or_evidence':';'.join(sorted(set(r[4] for r in matching))),'practical_limits':' '.join(r[5] for r in matching),'review':'PENDING_S2B; not merged into checkpoint001 source queue'})
target=OUT/'FOUNDATION-SOURCE-UNIT-SUPPLEMENT.csv'
with target.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(mapped[0]));w.writeheader();w.writerows(mapped)
record={'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sourceQueueSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'units':len(mapped),'filesUnchanged':'No file in S2A-REQ-001 snapshot was edited','supplementSha256':hashlib.sha256(target.read_bytes()).hexdigest(),'status':'SEMANTIC_PREPARATION_MAPPING_FOR_REVIEW; not full compliance'}
(OUT/'SUPPLEMENT-IDENTITY.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(json.dumps(record))
