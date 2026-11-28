"""Draft the bounded shared-copy migration and caller-controlled confirmation availability."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
source=ROOT/'frontend/packages/design-system/src/primitives.tsx';text=source.read_text(encoding='utf-8');base=hashlib.sha256(source.read_bytes()).hexdigest()
changes=[
 ("import { formatMoney } from '@lalapay/shared-utils';","import { formatMoney } from '@lalapay/shared-utils';\nimport {useComponentText} from './component-copy';"),
 ("  return <Modal open={open} title={title} description={description} onClose={onClose} drawer>{children}<Button onClick={onClose}>Close</Button></Modal>;","  const t=useComponentText();return <Modal open={open} title={title} description={description} onClose={onClose} drawer>{children}<Button onClick={onClose}>{t('close')}</Button></Modal>;"),
 ("  const valid = (state === 'AVAILABLE' || state === 'STALE') && amount !== null;","  const t=useComponentText();const valid = (state === 'AVAILABLE' || state === 'STALE') && amount !== null;"),
 ("state === 'NOT_CONFIGURED' ? 'Not configured' : 'Unavailable'","state === 'NOT_CONFIGURED' ? t('notConfigured') : t('unavailable')"),
 ('<StatusBadge label="Stale" tone="warning"/>',"<StatusBadge label={t('stale')} tone=\"warning\"/>"),
 ('severe?:boolean;busy?:boolean;','severe?:boolean;busy?:boolean;confirmDisabled?:boolean;'),
 ('severe=false,busy=false}:DangerousDialogProps)', 'severe=false,busy=false,confirmDisabled=false}:DangerousDialogProps)'),
 ('  const [affirmed,setAffirmed]=useState(false);const id=useId();','  const t=useComponentText();const [affirmed,setAffirmed]=useState(false);const id=useId();'),
 ('<p className="hint">Escape cancels. Use Space to activate a focused button; Enter will not confirm.</p>',"<p className=\"hint\">{t('severeKeyboard')}</p>"),
 ('disabled={!affirmed||busy} onClick={()=>{if(affirmed&&!busy)onConfirm();}}','disabled={!affirmed||busy||confirmDisabled} onClick={()=>{if(affirmed&&!busy&&!confirmDisabled)onConfirm();}}'),
 ("{busy?'Checking result…':confirmLabel}","{busy?t('checkingResult'):confirmLabel}"),
 ("  const labels={UPLOADING:'Upload incomplete',SCAN_PENDING:'Upload complete · scan pending',CLEAN:'Scan complete',REJECTED:'File rejected'};","  const t=useComponentText();const labels={UPLOADING:t('uploadIncomplete'),SCAN_PENDING:t('uploadScanPending'),CLEAN:t('uploadClean'),REJECTED:t('uploadRejected')};"),
 ('  return <Notice title="A corrected statement is available"><p>The displayed revision remains unchanged.</p><div className="inline"><Button onClick={onViewCurrent}>View revision {current}</Button><Button onClick={onViewNewer}>View revision {newer}</Button></div></Notice>;',"  const t=useComponentText();return <Notice title={t('revisionTitle')}><p>{t('revisionBody')}</p><div className=\"inline\"><Button onClick={onViewCurrent}>{t('revisionAction',{revision:current})}</Button><Button onClick={onViewNewer}>{t('revisionAction',{revision:newer})}</Button></div></Notice>;"),
 ('  return <div className="app-frame"><a className="skip-link" href="#main">Skip to content</a>',"  const t=useComponentText();return <div className=\"app-frame\"><a className=\"skip-link\" href=\"#main\">{t('skip')}</a>"),
 ('aria-label="LalaPay home"','aria-label={t(\'home\')}'),
 ('aria-hidden="true">L</span>LalaPay','aria-hidden="true">{t(\'brandMark\')}</span>{t(\'brand\')}')]
for old,new in changes:
 if text.count(old)!=1:raise SystemExit('Expected exactly one unchanged source match: '+old)
 text=text.replace(old,new)
target=OUT/'draft/primitives.tsx';target.write_text(text,encoding='utf-8')
(OUT/'PRIMITIVE-DRAFT-IDENTITY.json').write_text(json.dumps({'source':source.relative_to(ROOT).as_posix(),'beforeSha256':base,'draftSha256':hashlib.sha256(target.read_bytes()).hexdigest(),'replacements':len(changes),'status':'DRAFT_NOT_EXECUTED','semantics':'Existing English text unchanged; optional pack and confirmDisabled remain local presentation contracts.'},indent=2)+'\n',encoding='utf-8')
print('Prepared draft only; no frontend implementation files changed.')
