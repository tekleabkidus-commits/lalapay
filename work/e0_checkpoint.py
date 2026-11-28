"""Append, never reinitialize, active E0 handoffs from an explicit reviewed entry."""
from pathlib import Path
from datetime import datetime, timezone
import argparse

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('entry',type=Path)
p.add_argument('scopes',nargs='+')
args=p.parse_args()
text=args.entry.read_text(encoding='utf-8')
kit=ROOT/'claude-codex-stage-kit-1.0.1'
paths=[kit/'CONTINUITY-REGISTER.md',kit/'engineering/E00/SESSION-HANDOFF.md']
paths += [kit/'engineering/E00'/scope/'SESSION-HANDOFF.md' for scope in args.scopes]
for path in paths:
    with path.open('a',encoding='utf-8') as f:
        f.write('\n\n## E0 implementation checkpoint — '+datetime.now(timezone.utc).isoformat()+'\n\n'+text.rstrip()+'\n')
print('Appended to '+str(len(paths))+' live records.')
