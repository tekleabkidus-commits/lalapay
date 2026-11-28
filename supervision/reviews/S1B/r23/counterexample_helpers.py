from pathlib import Path
import sys,json,threading,stat,copy
from datetime import datetime,timezone,timedelta
from types import SimpleNamespace
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'));import audit_journal as a
RUN='d'*32;HASH='23'*32
def event(**changes):
 d={'run_id':RUN,'consumer':'db.runtime','pid':8001,'uid':1105,'phase':'TEST','reference':f'secret://ci/database-app-rw/{RUN}/password','sequence':1,'correlation_id':'B.journal-1','class':'postgresql-connection-credential','observed_monotonic':100.,'operation':'read','outcome':'METADATA_VALIDATED_NO_STORE_ACCESS'};d.update(changes);return d
class Memory:
 def __init__(self,fault=None):self.lines=[];self.calls=0;self.fault=fault
 def append_and_fsync(self,line):
  self.calls+=1
  if self.fault=='before':raise OSError('B inert error')
  self.lines.append(line if self.fault!='partial' else line[:31])
  if self.fault in ['after','partial']:raise OSError('B inert uncertain write')
def journal(backend=None,on_failure=None,clock=lambda:100.,utc=lambda:datetime(2026,9,9,tzinfo=timezone.utc)):
 return a.AuditJournal(plane='ci',run_id=RUN,contract_sha256=HASH,clock=clock,utc_clock=utc,backend=backend,on_failure=on_failure)
