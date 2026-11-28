from pathlib import Path
import json,csv,hashlib,re,collections
own=Path(__file__).resolve().parent;base=own/'review-001/snapshot';add=own/'review-002/snapshot'
out={};texts=[]
for child in ['', 'U0.01','U0.02','U0.03','U0.04']:
    e=base/'delivery/ui/U00'/child/'EXECUTION.md';h=base/'claude-codex-stage-kit-1.0.1/ui/U00'/child/'SESSION-HANDOFF.md'
    a=e.read_text(encoding='utf-8');b=h.read_text(encoding='utf-8')
    marker='## Current execution reconciliation'
    ae=a[a.index(marker):];bh=b[b.index(marker):]
    same=ae.strip()==bh.strip()
    out[child or 'U0']={'execution_hash':hashlib.sha256(e.read_bytes()).hexdigest(),'handoff_hash':hashlib.sha256(h.read_bytes()).hexdigest(),'current_reconciliation_equal':same}
    current='\n'.join(x for x in ae.splitlines() if not x.startswith('Retained earlier') and not x.startswith('[Latest verification]'))
    sections=current.split('### ')
    selected=[x for x in sections if x.startswith((child+' actual behavior', 'U0 actual behavior'))]
    texts+=selected
inv=[]
for n in ['inventory-agent-backoffice.json','inventory-admin-checkout.json']:
 d=json.loads((base/'delivery/ui/U00/U0.01'/n).read_text(encoding='utf-8'))
 screens=d['screens'];inv+=screens
 out[n]={'screen_count':len(screens),'keys':list(screens[0]),'list_field_counts':{k:sum(len(s.get(k,[])) for s in screens) for k in screens[0] if isinstance(screens[0][k],list)}}
selected=[]
for row in inv:
 if re.search(r'manual commission|recovery receipt|transfer preview|disputed|write.off|statement correction|availability history',str(row.get('title','')),re.I):selected.append(row)
out['critical_inventory_rows']=selected
coverage=list(csv.DictReader((base/'delivery/ui/U00/U0.01/source-coverage.csv').open(encoding='utf-8-sig',newline='')))
out['coverage_count']=len(coverage);out['coverage_columns']=list(coverage[0]);out['coverage_first_row']=coverage[0]
supp=list(csv.DictReader((add/'delivery/ui/U00/followup-002/FOUNDATION-SOURCE-UNIT-SUPPLEMENT.csv').open(encoding='utf-8-sig',newline='')))
out['supplement_count']=len(supp);out['supplement_dispositions']=dict(collections.Counter(r['disposition'] for r in supp))
out['supplement_rows']=[{k:v for k,v in r.items() if k not in ['source_excerpt','source_text_sha256','review']} for r in supp]
(own/'review-001/DOCUMENT-INSPECTION.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
(own/'review-001/CHILD-DISPOSITION-EXTRACT.md').write_text('\n\n'.join(texts),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ['critical_inventory_rows','supplement_rows','coverage_first_row']},indent=2))
print('\n'.join(texts))
