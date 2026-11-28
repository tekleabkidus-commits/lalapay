"""Pure bounded decoder of supplied REQ040 public bytes. No producer import, I/O or execution."""
from dataclasses import dataclass
import hashlib
import json

CONTRACT_SHA256='f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5'
OWNER_SHA256='f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e'
STREAMS=('membership','journal','expected_tip','receipt_ack')
FILES=('pending.jsonl','seen-runs.jsonl')+tuple(s+'.jsonl' for s in STREAMS)
MAX_RECORD=8192
LIMITS={name:(2 if name=='pending.jsonl' else 1 if name=='seen-runs.jsonl' else 64) for name in FILES}
ZERO='0'*64
FAMILIES=('broker-process','client-processes','native-process-families','private-leases','database-sessions',
    'broker-channels-and-fds','encrypted-object-map','root-custodian','network-namespace',
    'mount-namespace-and-tmpfs','pid-namespace','public-trust-contexts','host-residue')
MISSING=('TRUSTWORTHY_DURABLE_MEMBERSHIP_AND_SEEN_RUN_STORAGE','INDEPENDENT_EXPECTED_TIP_AUTHORITY',
    'ACTUAL_LINUX_AND_CRASH_TRANSACTION_QUALIFICATION','AUTHORIZED_POST_BROKER_RECOVERY_WRITER',
    'ORIGINAL_DEADLINE_INDEPENDENT_WATCHDOG','ACTUAL_RESOURCE_IDENTITY_AND_ABSENCE',
    'EXACT_ADOPTED_SOURCE_AND_QUALIFIED_RUN_AUTHORITY','COMPLETE_VERIFIED_CLEANUP')
TRANSACTION_SCOPE='PUBLIC_TRANSACTION_BOOKKEEPING_ONLY_NO_OPERATIONAL_AUTHORITY'


class RetainedInputInvalid(ValueError):pass
class RetainedExecutionUnavailable(RuntimeError):pass


def _sha(raw):return hashlib.sha256(raw).hexdigest()
def _json(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')


def _obj(value,keys):
    if type(value) is not dict or len(value)!=len(keys) or any(type(k) is not str for k in value):raise ValueError()
    p=value.copy()
    if any(type(k) is not str for k in p) or p.keys()!=set(keys):raise ValueError()
    return p


def _list(value,maximum):
    if type(value) is not list or len(value)>maximum:raise ValueError()
    p=value.copy()
    if len(p)>maximum:raise ValueError()
    return p


def _hex(value,n,nullable=False):
    if value is None and nullable:return None
    if type(value) is not str or len(value)!=n or any(c not in '0123456789abcdef' for c in value):raise ValueError()
    return value


def _int(value,maximum=2**63-1,minimum=0,nullable=False):
    if value is None and nullable:return None
    if type(value) is not int or not minimum<=value<=maximum:raise ValueError()
    return value


def _enum(value,allowed):
    if type(value) is not str or value not in allowed:raise ValueError()
    return value


def _exact(value,expected):
    if type(value) is not type(expected) or value!=expected:raise ValueError()
    return value


def _identity(value):
    p=_obj(value,('device','inode','uid','mode','links'))
    return {k:_int(v) for k,v in p.items()}


def _run(value):
    p=_obj(value,('run_id','plane','clock_epoch_id','started_monotonic_ns','deadline_monotonic_ns','started_unix_ms',
        'expires_at_unix_ms','public_profile_sha256','contract_sha256','owner_sha256'))
    out={**{k:_hex(p[k],32) for k in ('run_id','clock_epoch_id')},'plane':_enum(p['plane'],('local','ci')),
        **{k:_int(p[k]) for k in ('started_monotonic_ns','deadline_monotonic_ns','started_unix_ms','expires_at_unix_ms')},
        'public_profile_sha256':_hex(p['public_profile_sha256'],64),
        'contract_sha256':_exact(p['contract_sha256'],CONTRACT_SHA256),'owner_sha256':_exact(p['owner_sha256'],OWNER_SHA256)}
    duration=out['deadline_monotonic_ns']-out['started_monotonic_ns'];wall=out['expires_at_unix_ms']-out['started_unix_ms']
    if not 0<duration<=1800000000000 or not 0<wall<=1800000 or abs(duration-wall*1000000)>1000000:raise ValueError()
    return out


def _common(p,store_key='store_id'):
    return {'namespace_id':_hex(p['namespace_id'],32),'original_run':_run(p['original_run']),
        store_key:_hex(p[store_key],32),'owner_token':_hex(p['owner_token'],32)}


def _schema(value,file):
    common=('format','kind','namespace_id','original_run','store_id','owner_token')
    if file in FILES[:2]:
        if type(value) is not dict:raise ValueError()
        kind=value.get('kind')
        if file=='pending.jsonl' and kind=='pending.claim':
            p=_obj(value,common+('root_identity','pending_identity','pending','effect_authority','admission_authority'))
            out={**_common(p),'root_identity':_identity(p['root_identity']),'pending_identity':_identity(p['pending_identity']),
                'pending':_exact(p['pending'],True),'effect_authority':_exact(p['effect_authority'],'NONE'),
                'admission_authority':_exact(p['admission_authority'],'NONE')}
        elif file=='pending.jsonl' and kind=='pending.bindings':
            p=_obj(value,common+('file_identities','pending_claim_sha256','seen_record_sha256','tip_independence','max_operations','max_record_bytes'))
            identities=_obj(p['file_identities'],FILES)
            out={**_common(p),'file_identities':{k:_identity(v) for k,v in identities.items()},
                'pending_claim_sha256':_hex(p['pending_claim_sha256'],64),'seen_record_sha256':_hex(p['seen_record_sha256'],64),
                'tip_independence':_exact(p['tip_independence'],'NOT_PROVEN'),'max_operations':_exact(p['max_operations'],64),
                'max_record_bytes':_exact(p['max_record_bytes'],MAX_RECORD)}
        elif file=='seen-runs.jsonl' and kind=='seen.run':
            p=_obj(value,common+('pending_claim_sha256','pending'))
            out={**_common(p),'pending_claim_sha256':_hex(p['pending_claim_sha256'],64),'pending':_exact(p['pending'],True)}
        else:raise ValueError()
        return {'format':_exact(p['format'],'LPFXPHYSICAL1'),'kind':kind,**out}
    p=_obj(value,('format','namespace_id','original_run','owner_token','declared_store_id','stream','sequence',
        'previous_record_sha256','operation_id','resource_id','payload'))
    stream=_exact(p['stream'],file[:-6])
    if stream=='membership':
        q=_obj(p['payload'],('retained_run_id','seen_run_reservation','family','public_intent_sha256','journal_sequence'))
        payload={'retained_run_id':_hex(q['retained_run_id'],32),'seen_run_reservation':_exact(q['seen_run_reservation'],'PENDING'),
            'family':_enum(q['family'],FAMILIES),'public_intent_sha256':_hex(q['public_intent_sha256'],64),
            'journal_sequence':_int(q['journal_sequence'],64,1)}
    elif stream=='journal':
        q=_obj(p['payload'],('membership_record_sha256','family','public_intent_sha256'))
        payload={'membership_record_sha256':_hex(q['membership_record_sha256'],64),'family':_enum(q['family'],FAMILIES),
            'public_intent_sha256':_hex(q['public_intent_sha256'],64)}
    elif stream=='expected_tip':
        q=_obj(p['payload'],('membership_record_sha256','journal_record_sha256','journal_sequence','tip_independence'))
        payload={'membership_record_sha256':_hex(q['membership_record_sha256'],64),'journal_record_sha256':_hex(q['journal_record_sha256'],64),
            'journal_sequence':_int(q['journal_sequence'],64,1),'tip_independence':_exact(q['tip_independence'],'NOT_PROVEN')}
    else:
        q=_obj(p['payload'],('receipt_sha256','caller_confirmation','journal_record_sha256','tip_record_sha256'))
        payload={'receipt_sha256':_hex(q['receipt_sha256'],64),'caller_confirmation':_exact(q['caller_confirmation'],'SUPPLIED_METADATA_ONLY'),
            'journal_record_sha256':_hex(q['journal_record_sha256'],64),'tip_record_sha256':_hex(q['tip_record_sha256'],64)}
    return {'format':_exact(p['format'],'LPFXTXN1'),**_common(p,'declared_store_id'),'stream':stream,
        'sequence':_int(p['sequence'],64,1),'previous_record_sha256':_hex(p['previous_record_sha256'],64),
        'operation_id':_hex(p['operation_id'],32),'resource_id':_hex(p['resource_id'],32),'payload':payload}


def _pairs(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ValueError()
        result[key]=value
    return result


def _decode(raw,file):
    result={'file':file,'supplied':raw is not None,'byte_count':None if raw is None else len(raw),
        'sha256':None if raw is None else _sha(raw),'complete_line_count':None if raw is None else raw.count(b'\n'),
        'records':[],'unconsumed_offset':None,'unconsumed_bytes':0,'unconsumed_sha256':None,'dispositions':[]}
    if raw is None:result['dispositions']=['NOT_SUPPLIED'];return result
    if not raw:result['dispositions']=['EMPTY'];return result
    offset=0
    while offset<len(raw):
        if len(result['records'])>=LIMITS[file]:result['dispositions'].append('RECORD_COUNT_BOUND');break
        end=raw.find(b'\n',offset,offset+MAX_RECORD)
        if end<0:
            result['dispositions'].append('OVERSIZED_RECORD' if len(raw)-offset>=MAX_RECORD else 'PARTIAL_TRAILING_RECORD');break
        line=raw[offset:end+1];entry={'index':len(result['records']),'offset':offset,'bytes':len(line),'sha256':_sha(line),
            'status':'MALFORMED','value':None,'issues':[]}
        try:
            parsed=json.loads(line.decode('ascii'),object_pairs_hook=_pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError()))
            value=_schema(parsed,file)
            if line!=_json(value)+b'\n':raise ValueError()
            entry['value']=value;entry['status']='STRUCTURALLY_VALID_RECORD'
        except (ValueError,TypeError,RecursionError,UnicodeError):entry['issues'].append('INVALID_CLOSED_CANONICAL_RECORD')
        result['records'].append(entry);offset=end+1
    if offset<len(raw):
        result['unconsumed_offset']=offset;result['unconsumed_bytes']=len(raw)-offset;result['unconsumed_sha256']=_sha(raw[offset:])
    if any(x['value'] is None for x in result['records']):result['dispositions'].append('MALFORMED_RECORDS')
    return result


def _ack(value):
    p=_obj(value,('namespace_id','run_id','owner_token','store_id','stream','sequence','previous_record_sha256','record_sha256','bytes_appended','status'))
    return {**{k:_hex(p[k],32) for k in ('namespace_id','run_id','owner_token','store_id')},'stream':_enum(p['stream'],STREAMS),
        'sequence':_int(p['sequence'],64,1),'previous_record_sha256':_hex(p['previous_record_sha256'],64),
        'record_sha256':_hex(p['record_sha256'],64),'bytes_appended':_int(p['bytes_appended'],MAX_RECORD,1),
        'status':_exact(p['status'],'ACK_REPORTED')}


def _normalize(value):
    p=_obj(value,('version','files','observations','expectations','clock'));_exact(p['version'],1)
    files=_obj(p['files'],FILES)
    # All six byte bounds are checked before any decoding or aggregate copying.
    for name,raw in files.items():
        if raw is not None and (type(raw) is not bytes or len(raw)>LIMITS[name]*MAX_RECORD):raise ValueError()
    obs=_obj(p['observations'],('producer_acknowledgments','coordinator_acknowledgments','caller_returns','file_observations'))
    normalized={}
    for key in ('producer_acknowledgments','coordinator_acknowledgments'):
        normalized[key]=[]
        for row in _list(obs[key],256):
            q=_obj(row,('report_id','ack'));normalized[key].append({'report_id':_hex(q['report_id'],32),'ack':_ack(q['ack'])})
    normalized['caller_returns']=[]
    for row in _list(obs['caller_returns'],128):
        q=_obj(row,('report_id','stage','operation_id','sequence','receipt_sha256','outcome'))
        normalized['caller_returns'].append({'report_id':_hex(q['report_id'],32),
            'stage':_enum(q['stage'],('OFFERED_RECEIPT_RETURN','FINAL_CONFIRMATION_RETURN')),'operation_id':_hex(q['operation_id'],32),
            'sequence':_int(q['sequence'],64,1),'receipt_sha256':_hex(q['receipt_sha256'],64),
            'outcome':_enum(q['outcome'],('RECEIVED_REPORTED','LOST_REPORTED','UNKNOWN'))})
    normalized['file_observations']=[]
    for row in _list(obs['file_observations'],12):
        q=_obj(row,('report_id','file','status','identity','public_file_sha256'))
        normalized['file_observations'].append({'report_id':_hex(q['report_id'],32),'file':_enum(q['file'],FILES),
            'status':_enum(q['status'],('NOT_OBSERVED','MISSING_REPORTED','UNREADABLE_REPORTED','PRESENT_REPORTED')),
            'identity':None if q['identity'] is None else _identity(q['identity']),
            'public_file_sha256':_hex(q['public_file_sha256'],64,True)})
    expectations=[]
    for row in _list(p['expectations'],12):
        q=_obj(row,('report_id','file','record_count','tip_sha256','public_file_sha256','independence'));name=_enum(q['file'],FILES)
        expectations.append({'report_id':_hex(q['report_id'],32),'file':name,'record_count':_int(q['record_count'],LIMITS[name]),
            'tip_sha256':_hex(q['tip_sha256'],64,True),'public_file_sha256':_hex(q['public_file_sha256'],64,True),
            'independence':_enum(q['independence'],('UNKNOWN','SAME_STORE_REPORTED','INDEPENDENT_REPORTED'))})
    clock=_obj(p['clock'],('status','clock_epoch_id','monotonic_ns'))
    clock={'status':_enum(clock['status'],('SUPPLIED','UNAVAILABLE','EPOCH_LOST')),
        'clock_epoch_id':_hex(clock['clock_epoch_id'],32,True),'monotonic_ns':_int(clock['monotonic_ns'],nullable=True)}
    return files,normalized,expectations,clock


@dataclass(frozen=True)
class RetainedAssessment:
    metadata_json:bytes
    metadata_sha256:str
    status:str='CLEANUP_PENDING'
    scope:str='SUPPLIED_RETAINED_PUBLIC_BYTES_ONLY'
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    cleanup_authority:str='NONE'
    recovery_authority:str='NONE'
    source_adoption:str='NOT_ADOPTED'
    observations:str='SUPPLIED_UNVERIFIED'
    completeness:str='NOT_PROVEN_COHERENT_ROLLBACK_OR_DIRECTORY_REPLACEMENT_UNDETECTABLE'
    missing_integrations:tuple=MISSING


def assess_retained(value):
    try:files,observations,expectations,clock=_normalize(value)
    except Exception:raise RetainedInputInvalid('RETAINED_PUBLIC_INPUT_SCHEMA_OR_BOUND_INVALID') from None
    decoded={name:_decode(files[name],name) for name in FILES};issues=set()
    def add(domain,code,*places):issues.add((domain,code,tuple(places)))
    def loc(name,index):return name+'['+str(index)+']'
    def record_issue(name,entry,code):
        if code not in entry['issues']:entry['issues'].append(code)
        if entry['value'] is not None:entry['status']='CONFLICTING'
        add('BYTES',code,loc(name,entry['index']))
    for name,data in decoded.items():
        for disposition in data['dispositions']:
            if disposition!='EMPTY':add('BYTES',disposition,name)
        for entry in data['records']:
            for code in entry['issues']:add('BYTES',code,loc(name,entry['index']))
    def setup(name,index,kind):
        data=decoded[name]
        if index>=len(data['records']):
            state=('NOT_SUPPLIED' if files[name] is None else 'EMPTY' if files[name]==b'' else
                'UNCONSUMED_RECORD_UNAVAILABLE' if data['unconsumed_offset'] is not None else 'NOT_RETAINED_IN_SUPPLIED_BYTES')
            return None,{'status':state,'location':loc(name,index),'record_sha256':None}
        entry=data['records'][index]
        if entry['value'] is not None and entry['value'].get('kind')!=kind:record_issue(name,entry,'SETUP_RECORD_ORDER_CONFLICT')
        return (entry if entry['value'] is not None and entry['value'].get('kind')==kind else None),{
            'status':entry['status'],'location':loc(name,index),'record_sha256':entry['sha256']}
    claim,claim_state=setup('pending.jsonl',0,'pending.claim');binding,binding_state=setup('pending.jsonl',1,'pending.bindings')
    seen,seen_state=setup('seen-runs.jsonl',0,'seen.run')
    if claim is None:add('SETUP','ORIGINAL_CLAIM_UNAVAILABLE','pending.jsonl')
    if binding is None:add('SETUP','FULL_FILE_BINDINGS_UNAVAILABLE','pending.jsonl')
    if seen is None:add('SETUP','SEEN_RUN_RECORD_UNAVAILABLE','seen-runs.jsonl')
    baseline=None if claim is None else _common(claim['value'])
    original_declarations={}
    for name,data in decoded.items():
        for entry in data['records']:
            p=entry['value']
            if p is None:continue
            common=_common(p,'declared_store_id' if name in FILES[2:] else 'store_id')
            if 'declared_store_id' in common:common['store_id']=common.pop('declared_store_id')
            original_declarations.setdefault(_json(common),[]).append(loc(name,entry['index']))
            if baseline is not None and common!=baseline:record_issue(name,entry,'ORIGINAL_BINDING_CONFLICT')
    if len(original_declarations)>1:add('SETUP','CONFLICTING_ORIGINAL_DECLARATIONS',*(place for places in original_declarations.values() for place in places))
    if claim is not None:
        p=claim['value'];expected_store=_sha(_json({'root':p['root_identity'],'pending':p['pending_identity'],'namespace':p['namespace_id']}))[:32]
        if p['store_id']!=expected_store:record_issue('pending.jsonl',claim,'STORE_LABEL_BINDING_CONFLICT')
        if p['owner_token']!=_sha(_json({'store':p['store_id'],'original_run':p['original_run']}))[:32]:record_issue('pending.jsonl',claim,'OWNER_LABEL_BINDING_CONFLICT')
    for name,entry in [('seen-runs.jsonl',seen),('pending.jsonl',binding)]:
        if entry is None:continue
        if claim is None:add('SETUP','CLAIM_LINK_UNAVAILABLE',loc(name,entry['index']))
        elif entry['value']['pending_claim_sha256']!=claim['sha256']:record_issue(name,entry,'CLAIM_HASH_CONFLICT')
    if binding is not None:
        p=binding['value']
        if seen is None:add('SETUP','SEEN_LINK_UNAVAILABLE','pending.jsonl[1]')
        elif p['seen_record_sha256']!=seen['sha256']:record_issue('pending.jsonl',binding,'SEEN_HASH_CONFLICT')
        if claim is not None and p['file_identities']['pending.jsonl']!=claim['value']['pending_identity']:record_issue('pending.jsonl',binding,'PENDING_IDENTITY_CONFLICT')
        identities=[(v['device'],v['inode']) for v in p['file_identities'].values()]
        if len(set(identities))!=len(identities):record_issue('pending.jsonl',binding,'ALIASED_FILE_IDENTITY_DECLARATIONS')
        for name in FILES:
            if files[name] is None:add('SETUP','BOUND_FILE_BYTES_NOT_SUPPLIED',name)
    groups={s:{} for s in STREAMS}
    for stream in STREAMS:
        name=stream+'.jsonl';data=decoded[name];previous=ZERO
        for entry in data['records']:
            p=entry['value']
            if p is not None:
                groups[stream].setdefault(p['sequence'],[]).append(entry)
                if p['sequence']!=entry['index']+1:record_issue(name,entry,'SEQUENCE_ORDER_OR_GAP')
                if p['previous_record_sha256']!=previous:record_issue(name,entry,'PREDECESSOR_HASH_CONFLICT')
                if entry['index'] and data['records'][entry['index']-1]['value'] is None:record_issue(name,entry,'PREDECESSOR_RECORD_INVALID')
            previous=entry['sha256']
        if data['records'] and (claim is None or binding is None or seen is None):add('TRANSACTION','SETUP_LINK_UNAVAILABLE_FOR_RETAINED_RECORDS',name)
        for sequence,entries in groups[stream].items():
            if len(entries)>1:
                for entry in entries:record_issue(name,entry,'DUPLICATE_SEQUENCE')
    def unique(stream,sequence):
        rows=groups[stream].get(sequence,[]);return rows[0] if len(rows)==1 else None
    def receipt_digest(sequence):
        m,j,tip=(unique(s,sequence) for s in STREAMS[:3])
        if any(x is None for x in (m,j,tip)):return None
        p=m['value']
        # Internal hash comparison only; never emit/reconstruct a success receipt.
        return _sha(_json({'namespace_id':p['namespace_id'],'run_id':p['original_run']['run_id'],'operation_id':p['operation_id'],
            'resource_id':p['resource_id'],'sequence':sequence,'membership_record_sha256':m['sha256'],'journal_record_sha256':j['sha256'],
            'tip_record_sha256':tip['sha256'],'scope':TRANSACTION_SCOPE,'state':'AWAITING_CALLER_METADATA_CONFIRMATION',
            'effect_authority':'NONE','admission_authority':'NONE','tip_independence':'NOT_PROVEN','pending_ownership':True}))
    for key in ('operation_id','resource_id'):
        indices={}
        for entry in decoded['membership.jsonl']['records']:
            if entry['value'] is not None:indices.setdefault(entry['value'][key],[]).append(entry)
        for entries in indices.values():
            if len(entries)>1:
                for entry in entries:record_issue('membership.jsonl',entry,'REUSED_'+key.upper())
    for stream in STREAMS:
        name=stream+'.jsonl'
        for entry in decoded[name]['records']:
            p=entry['value']
            if p is None:continue
            seq=p['sequence'];q=p['payload'];member=unique('membership',seq)
            if stream=='membership':
                if q['retained_run_id']!=p['original_run']['run_id'] or q['journal_sequence']!=seq:record_issue(name,entry,'MEMBERSHIP_BINDING_CONFLICT')
                continue
            if member is None:record_issue(name,entry,'MEMBERSHIP_LINK_UNAVAILABLE')
            elif any(p[k]!=member['value'][k] for k in ('operation_id','resource_id')):record_issue(name,entry,'OPERATION_RESOURCE_CONFLICT')
            dependencies={'journal':(('membership','membership_record_sha256'),),
                'expected_tip':(('membership','membership_record_sha256'),('journal','journal_record_sha256')),
                'receipt_ack':(('journal','journal_record_sha256'),('expected_tip','tip_record_sha256'))}[stream]
            for previous_stream,field in dependencies:
                target=unique(previous_stream,seq)
                if target is None:record_issue(name,entry,'CROSS_STREAM_LINK_UNAVAILABLE')
                elif q[field]!=target['sha256']:record_issue(name,entry,'CROSS_STREAM_HASH_CONFLICT')
            if stream=='journal' and member is not None and any(q[k]!=member['value']['payload'][k] for k in ('family','public_intent_sha256')):record_issue(name,entry,'INTENT_PAYLOAD_CONFLICT')
            if stream=='expected_tip' and q['journal_sequence']!=seq:record_issue(name,entry,'TIP_SEQUENCE_CONFLICT')
            if stream=='receipt_ack':
                expected=receipt_digest(seq)
                if expected is None:record_issue(name,entry,'RECEIPT_LINK_UNAVAILABLE')
                elif q['receipt_sha256']!=expected:record_issue(name,entry,'RECEIPT_HASH_CONFLICT')
    counts=[decoded[s+'.jsonl']['complete_line_count'] for s in STREAMS]
    if any(x is None for x in counts):add('TRANSACTION','RETAINED_CUT_UNDETERMINED_NOT_SUPPLIED',*FILES[2:])
    elif not (counts[0]>=counts[1]>=counts[2]>=counts[3] and counts[0]-counts[3]<=1):add('TRANSACTION','INCONSISTENT_RETAINED_CROSS_STREAM_CUT',*FILES[2:])
    # Reports are retained individually, including duplicate/conflicting report IDs.
    def report_duplicates(rows,label):
        ids={}
        for i,row in enumerate(rows):ids.setdefault(row['report_id'],[]).append(i)
        for indices in ids.values():
            if len(indices)>1:
                add('REPORT','DUPLICATE_REPORT_ID',*(loc(label,i) for i in indices))
                if any(rows[i]!=rows[indices[0]] for i in indices[1:]):add('REPORT','CONFLICTING_REPORT_ID',*(loc(label,i) for i in indices))
    for key,rows in observations.items():report_duplicates(rows,key)
    report_duplicates(expectations,'expectations')
    for label,rows,key_fields,ignored in [('expectations',expectations,('file',),('report_id','independence')),
            ('caller_returns',observations['caller_returns'],('stage','operation_id','sequence'),('report_id',)),
            ('file_observations',observations['file_observations'],('file',),('report_id',))]:
        grouped={}
        for i,row in enumerate(rows):grouped.setdefault(tuple(row[k] for k in key_fields),[]).append(i)
        for indices in grouped.values():
            variants={_json({k:v for k,v in rows[i].items() if k not in ignored}) for i in indices}
            if len(variants)>1:add('REPORT','CONFLICTING_SUPPLIED_REPORTS',*(loc(label,i) for i in indices))
    for key in ('producer_acknowledgments','coordinator_acknowledgments'):
        for i,row in enumerate(observations[key]):
            a=row['ack'];entry=unique(a['stream'],a['sequence']);at=loc(key,i)
            if entry is None:add('REPORT','ACK_RETAINED_RECORD_UNAVAILABLE',at);continue
            p=entry['value'];expected={'namespace_id':p['namespace_id'],'run_id':p['original_run']['run_id'],'owner_token':p['owner_token'],
                'store_id':p['declared_store_id'],'stream':p['stream'],'sequence':p['sequence'],'previous_record_sha256':p['previous_record_sha256'],
                'record_sha256':entry['sha256'],'bytes_appended':entry['bytes'],'status':'ACK_REPORTED'}
            if a!=expected:add('REPORT','ACK_RETAINED_RECORD_DISAGREEMENT',at,loc(a['stream']+'.jsonl',entry['index']))
    for i,row in enumerate(observations['caller_returns']):
        at=loc('caller_returns',i);member=unique('membership',row['sequence']);digest=receipt_digest(row['sequence'])
        if member is None or digest is None:add('REPORT','CALLER_RETURN_JOIN_UNAVAILABLE',at)
        elif row['operation_id']!=member['value']['operation_id'] or row['receipt_sha256']!=digest:add('REPORT','CALLER_RETURN_JOIN_DISAGREEMENT',at)
        if row['stage']=='FINAL_CONFIRMATION_RETURN' and unique('receipt_ack',row['sequence']) is None:add('REPORT','FINAL_RETURN_WITHOUT_RETAINED_CONFIRMATION',at)
    for i,row in enumerate(observations['file_observations']):
        data=decoded[row['file']];at=loc('file_observations',i)
        if row['status']=='MISSING_REPORTED' and data['supplied']:add('REPORT','MISSING_REPORT_WITH_SUPPLIED_BYTES',at)
        if row['public_file_sha256'] is not None and row['public_file_sha256']!=data['sha256']:add('REPORT','FILE_REPORT_HASH_DISAGREEMENT',at)
        if row['identity'] is not None:
            if binding is None:add('REPORT','FILE_IDENTITY_JOIN_UNAVAILABLE',at)
            elif row['identity']!=binding['value']['file_identities'][row['file']]:add('REPORT','FILE_IDENTITY_REPORT_DISAGREEMENT',at)
    for i,row in enumerate(expectations):
        data=decoded[row['file']];at=loc('expectations',i)
        if not data['supplied']:add('EXPECTATION','EXPECTED_BYTES_NOT_SUPPLIED',at);continue
        if row['record_count']!=data['complete_line_count']:add('EXPECTATION','EXPECTED_RECORD_COUNT_DISAGREEMENT',at)
        tip=data['records'][-1]['sha256'] if data['records'] else ZERO
        if row['tip_sha256'] is not None and (row['tip_sha256']!=tip or 'RECORD_COUNT_BOUND' in data['dispositions']):add('EXPECTATION','EXPECTED_TIP_DISAGREEMENT',at)
        if row['public_file_sha256'] is not None and row['public_file_sha256']!=data['sha256']:add('EXPECTATION','EXPECTED_FILE_HASH_DISAGREEMENT',at)
    if clock['status']!='SUPPLIED' or clock['clock_epoch_id'] is None or clock['monotonic_ns'] is None:add('CLOCK','ORIGINAL_CLOCK_UNAVAILABLE','clock')
    else:
        for declaration,places in original_declarations.items():
            original=json.loads(declaration)['original_run']
            if clock['clock_epoch_id']!=original['clock_epoch_id']:add('CLOCK','ORIGINAL_EPOCH_DISAGREEMENT','clock',places[0])
            elif not original['started_monotonic_ns']<=clock['monotonic_ns']<original['deadline_monotonic_ns']:add('CLOCK','ORIGINAL_LIFETIME_NOT_CURRENT','clock',places[0])
    for name,data in decoded.items():
        if any(x['status']=='CONFLICTING' for x in data['records']):data['dispositions'].append('CONFLICTING_RECORDS')
        if not data['dispositions']:data['dispositions'].append('STRUCTURALLY_CONSISTENT_SUPPLIED_RECORDS')
        for entry in data['records']:entry['issues'].sort()
    sequences=set(sequence for stream in STREAMS for sequence in groups[stream])
    for key in ('producer_acknowledgments','coordinator_acknowledgments'):
        sequences.update(row['ack']['sequence'] for row in observations[key])
    sequences.update(row['sequence'] for row in observations['caller_returns'])
    fact_rows=[]
    for sequence in sorted(sequences):
        fact_rows.append({'sequence':sequence,
            'retained_record_locations':{stream:[loc(stream+'.jsonl',e['index']) for e in groups[stream].get(sequence,[])] for stream in STREAMS},
            'producer_acknowledgment_report_indices':[i for i,row in enumerate(observations['producer_acknowledgments']) if row['ack']['sequence']==sequence],
            'coordinator_acknowledgment_report_indices':[i for i,row in enumerate(observations['coordinator_acknowledgments']) if row['ack']['sequence']==sequence],
            'retained_caller_confirmation_locations':[loc('receipt_ack.jsonl',e['index']) for e in groups['receipt_ack'].get(sequence,[])],
            'caller_return_report_indices':[i for i,row in enumerate(observations['caller_returns']) if row['sequence']==sequence],
            'all_reports':'SUPPLIED_UNVERIFIED','delivery':'NEVER_INFERRED'})
    # Refresh setup component status after all independent link comparisons.
    for entry,state in ((claim,claim_state),(binding,binding_state),(seen,seen_state)):
        if entry is not None:state['status']=entry['status']
    payload={'format':'LPFXRETAINEDASSESSMENT1','files':[decoded[name] for name in FILES],
        'setup_components':{'pending_claim':claim_state,'pending_bindings':binding_state,'seen_run':seen_state},
        'supplied_observations':observations,'supplied_expectations':expectations,'supplied_clock':clock,'fact_rows':fact_rows,
        'discrepancies':[{'domain':domain,'code':code,'locations':places} for domain,code,places in sorted(issues)],
        'byte_structure':'INCOMPLETE_OR_CONFLICTING_SUPPLIED_BYTES' if any(x[0] in ('BYTES','SETUP','TRANSACTION') for x in issues) else 'STRUCTURALLY_CONSISTENT_SUPPLIED_BYTES',
        'facts':{'retained_bytes':'SUPPLIED_ONLY','producer_acknowledgments':'SEPARATELY_SUPPLIED_UNVERIFIED',
            'coordinator_received_acknowledgments':'SEPARATELY_SUPPLIED_UNVERIFIED','caller_confirmation_records':'RETAINED_BYTES_ONLY_NOT_DELIVERY',
            'caller_return_delivery':'SEPARATELY_REPORTED_UNVERIFIED_NEVER_INFERRED'},
        'compatibility':{'registry035':'UNAVAILABLE_REQUIRED_REGISTRY_AND_RESOURCE_FIELDS_ABSENT',
            'catalog037':'UNAVAILABLE_REQUIRED_CATALOG_REGISTRY_JOURNAL_IDS_AND_OBSERVATIONS_ABSENT'},
        'completeness':'NOT_PROVEN_COHERENT_ROLLBACK_OR_DIRECTORY_REPLACEMENT_UNDETECTABLE','pending_ownership':True,
        'effect_authority':'NONE','admission_authority':'NONE','cleanup_authority':'NONE','recovery_authority':'NONE',
        'source_adoption':'NOT_ADOPTED','missing_integrations':MISSING}
    raw=_json(payload);return RetainedAssessment(raw,_sha(raw))


def execute_retained_assessment(*args,**kwargs):
    raise RetainedExecutionUnavailable('No effect, admission, cleanup, replay, resume, renewal or recovery authority.')
