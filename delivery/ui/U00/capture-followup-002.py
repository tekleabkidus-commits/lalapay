from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'delivery/ui/U00';now=datetime.datetime.now(datetime.timezone.utc).isoformat()
request=ROOT/'supervision/requests/S2A/S2A-REQ-002';request.mkdir(parents=True,exist_ok=False)
addition=f'''\n\n## S2A-REQ-002 supplemental evidence — {now}\n\nS2A-REQ-001 snapshot remains immutable and under independent S2B review. New independent evidence is in [followup-002/EXECUTION.md]({(OUT/'followup-002/EXECUTION.md').as_posix()}). U0.01:60 cross-cutting units now have supplemental proposed file/test/limitation dispositions; the original967-unit queue and its pending semantic status remain unchanged. U0.02:5additional browser checks pass (drawer/standard dialog keyboard and doubled literal copy at568×360/reduced motion across all4apps). U0.03:eight deliberately prohibited boundary patterns are rejected in isolated copies. U0.04 has no application change; the previous21dedicated state checks remain the tested baseline. No existing application source/test/checker was edited; only new supplemental tests/scripts and these record appends were added.\n\nManual screen-reader/real device, full keyed localization, live server operations, generated contracts, numeric size policy, deployed framing/old-session retention and E0/E2/E5 joins remain OPEN. No B finding or stage acceptance has yet been received. Next: review B's report when supplied, repair confirmed issues against a new immutable checkpoint, rerun only affected checks, and retain all prior failure and source-gap history.\n'''
records=[]
for scope in ['', 'U0.01','U0.02','U0.03','U0.04']:
    for p in [OUT/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
        with p.open('a',encoding='utf-8') as f:f.write(addition)
        records.append(p)
files=records+[ROOT/'frontend/tools/probe-boundaries.mjs',ROOT/'frontend/tests/browser/foundation-followup.spec.ts',OUT/'followup-source-map.py',Path(__file__).resolve()]+[p for p in (OUT/'followup-002').rglob('*') if p.is_file()]
entries=[]
for p in sorted(set(files)):
    rel=p.relative_to(ROOT);target=request/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);data=target.read_bytes();entries.append({'path':rel.as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
manifest={'requestId':'S2A-REQ-002','createdAt':now,'baseRequest':'S2A-REQ-001','baseManifestSha256':'fa9a1b0ced8cfb5d4877b97d4754bc51b276caaf0b0b869f67bf4b9a911139ef','scope':'New independent evidence and append-only records; existing app code unchanged','snapshotRoot':'snapshot','files':entries}
file=request/'SNAPSHOT-MANIFEST.json';file.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8');print(json.dumps({'files':len(entries),'manifestSha256':hashlib.sha256(file.read_bytes()).hexdigest(),'at':now}))
