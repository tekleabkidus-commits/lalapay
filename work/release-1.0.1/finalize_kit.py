"""Append verified release checkpoint; keep earlier pending/failure records intact."""
from pathlib import Path
from datetime import datetime, timezone
import json, shutil

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / 'claude-codex-stage-kit-1.0.1'
E = ROOT / 'evidence/documentation-1.0.1'
now = datetime.now(timezone.utc).isoformat()
result = json.loads((KIT / 'VALIDATION-RESULTS.json').read_text())
assert result['result'] == 'PASS'
report = {'timestamp_utc': now, 'result': 'PASS', 'playbook_checks': 15, 'kit_checks': 7,
          'F-002': 'VERIFIED_FIXED: intersection-only parent context validated in all substage prompts',
          'F-001': 'VERIFIED_FIXED within documented coverage; unreviewed fallback is explicitly identified',
          'F-003': 'CLARIFIED: 265 paired scope templates; 1244 scenario instances / 1042 distinct texts',
          'F-004': 'VERIFIED_FIXED: global authority citations separate from mapped ownership',
          'kit_retest': 'Initial source-set check failed because its expected set omitted mapped_source_ids; validator now compares the complete independent catalog-derived set, and all 7 checks pass.',
          'limits': 'Document correction validation only; no Claude re-review, owner acceptance, application acceptance, deployment or prior-release 2.0.0 byte comparison.'}
(E / 'release-checkpoint.json').write_text(json.dumps(report, indent=2)+'\n')
dest = KIT / 'execution-evidence/documentation-1.0.1'
shutil.copy2(E / 'release-checkpoint.json', dest / 'release-checkpoint.json')
shutil.copytree(E / 'commands', dest / 'commands', dirs_exist_ok=True)
entry = f'''\n## DOCS-1.0.1-VALIDATED — {now}

Current documentary disposition supersedes the pending kit status above: F-001 and F-004 verified within the stated mapping coverage; F-002 verified after all seven kit checks passed; F-003 reuse counts clarified and measured. All 15 Playbook checks and eight correction regressions passed. The initial kit source-set validator failed on its outdated expected set; mapped destination sources are now included and the retest passes. Initial failure logs remain in execution-evidence/documentation-1.0.1/commands; the current review is release-checkpoint.json. These are Codex corrections and self-validation, with read-only subagent checks, not a Claude re-review or owner acceptance.

The standalone 1.0.1 Playbook has been packaged and its finalized bytes copied into this kit. A fresh live-preservation rebuild and archive byte verification follow this entry. The package is a dated snapshot; subsequent E0 work is recorded in the active filesystem handoffs and must never be replaced by an archived snapshot. Next dependency-ready work is E0.01 baseline CI and exact acceptance probes in application/. E0 application acceptance remains pending. Codex root retains sole edit ownership; original source 2.1.0 and all original 1.0.0 assets remain unchanged.
'''
for rel in ['CONTINUITY-REGISTER.md','FINDINGS-REGISTER.md','engineering/E00/SESSION-HANDOFF.md','engineering/E00/E0.01/SESSION-HANDOFF.md']:
    path = KIT / rel
    with path.open('a', encoding='utf-8') as f:
        f.write(entry)
with (KIT / 'SESSION-CONTRACT.md').open('a', encoding='utf-8') as f:
    f.write('''\n## 1.0.1 correction to the historical rebuild warning

The §8 warning above describes the original generator. Version 1.0.1 merges planning registers by stable ID, preserving execution fields, classifications, custom columns and evidence; removed IDs fail validation. Existing live handoffs and registers are preserved by the kit builder. Changed definitions are recorded for evidence revalidation without erasing prior history. Never restore initial templates over current live records.\n''')
print('Appended verified documentation checkpoint and retained all prior entries.')
