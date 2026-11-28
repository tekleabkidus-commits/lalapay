"""Pure supplied-public-metadata reconciliation. No registry imports, I/O or authority."""
from dataclasses import dataclass
import hashlib
import json

CONTRACT_SHA256='f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5'
OWNER_SHA256='f93a72344cb6e1f51a39379e73e273cb74552ef81d1df46d113519da1273a43e'
SCOPE='SUPPLIED_CATALOG_RECONCILIATION_ONLY_NO_OBSERVATION_OR_AUTHORITY'
STEPS=('LOAD_DECLARED_CATALOG','RETAIN_ORIGINAL_RECORDS','COMPARE_REGISTERED_MEMBERS','COMPARE_SUPPLIED_JOURNALS',
       'COMPARE_SUPPLIED_TIPS','ASSESS_ORIGINAL_CLOCK','RECORD_RECOVERY_OWNER_GAP','RETAIN_PENDING')
EDGES=((STEPS[0],STEPS[1]),(STEPS[1],STEPS[2]),(STEPS[2],STEPS[3]),(STEPS[3],STEPS[4]),
       (STEPS[1],STEPS[5]),(STEPS[1],STEPS[6]),(STEPS[4],STEPS[7]),(STEPS[5],STEPS[7]),(STEPS[6],STEPS[7]))
OPEN_REQUIREMENTS=('EXACT_SOURCE_AND_QUALIFIED_RUN_AUTHORITY','TRUSTWORTHY_COMPLETE_MEMBERSHIP_STORAGE',
    'DURABLE_SEEN_RUN_HISTORY','INDEPENDENT_TRUSTED_TIP_AND_CRASH_TRANSACTION',
    'AUTHORIZED_RECOVERY_EVIDENCE_WRITER','ACTUAL_RESOURCE_IDENTITY_AND_ABSENCE',
    'ORIGINAL_DEADLINE_INDEPENDENT_WATCHDOG','COMPLETE_VERIFIED_CLEANUP')
TIME_KEYS=('clock_epoch_id','started_monotonic_ns','deadline_monotonic_ns','started_unix_ms','expires_at_unix_ms')


class CatalogValidationFailure(RuntimeError):pass
class CatalogExecutionUnavailable(RuntimeError):pass


def _obj(value,keys):
    if type(value) is not dict or len(value)!=len(keys):raise ValueError()
    # Sparse dict.copy may rebuild its table and invoke equality on colliding
    # foreign keys. Preflight every key before copying; recheck the snapshot too.
    if any(type(k) is not str for k in value):raise ValueError()
    result=value.copy()
    if any(type(k) is not str for k in result) or result.keys()!=set(keys):raise ValueError()
    return result


def _seq(value,maximum):
    if type(value) is not list or len(value)>maximum:raise ValueError()
    result=value.copy()
    if len(result)>maximum:raise ValueError()
    return result


def _hex(value,size,nullable=False):
    if value is None and nullable:return None
    if type(value) is not str or len(value)!=size or any(c not in '0123456789abcdef' for c in value):raise ValueError()
    return value


def _int(value,maximum=2**63-1,nullable=False):
    if value is None and nullable:return None
    if type(value) is not int or not 0<=value<=maximum:raise ValueError()
    return value


def _enum(value,allowed):
    if type(value) is not str or value not in allowed:raise ValueError()
    return value


def _time(value):
    p=_obj(value,TIME_KEYS)
    return {k:(_hex(p[k],32,True) if k=='clock_epoch_id' else _int(p[k],nullable=True)) for k in TIME_KEYS}


def _member(value):
    p=_obj(value,('registry_id','run_id','journal_id','creation_state','declared_sequence','declared_tip_sha256','declared_file_sha256'))
    return {**{k:_hex(p[k],32) for k in ('registry_id','run_id','journal_id')},
        'creation_state':_enum(p['creation_state'],('INTENT_ONLY','FILE_REPORTED','UNCERTAIN')),
        'declared_sequence':_int(p['declared_sequence'],4096,True),
        'declared_tip_sha256':_hex(p['declared_tip_sha256'],64,True),'declared_file_sha256':_hex(p['declared_file_sha256'],64,True)}


def _run(value):
    p=_obj(value,('run_id','original_time'))
    return {'run_id':_hex(p['run_id'],32),'original_time':_time(p['original_time'])}


def _journal(value):
    p=_obj(value,('registry_id','journal_id','run_id','status','sequence','tip_sha256','public_file_sha256','original_time'))
    return {'registry_id':_hex(p['registry_id'],32),'journal_id':_hex(p['journal_id'],32,True),'run_id':_hex(p['run_id'],32,True),
        'status':_enum(p['status'],('NOT_OBSERVED','MISSING','EMPTY','VALID_PREFIX','DAMAGED','CONFLICTING','UNREADABLE','CREATION_UNCERTAIN')),
        'sequence':_int(p['sequence'],4096,True),'tip_sha256':_hex(p['tip_sha256'],64,True),
        'public_file_sha256':_hex(p['public_file_sha256'],64,True),
        'original_time':None if p['original_time'] is None else _time(p['original_time'])}


def _tip(value):
    p=_obj(value,('registry_id','declared_tip_id','declared_sequence','declared_sha256','supplied_tip_id','supplied_sequence',
                  'supplied_sha256','independence','source_report_id'))
    return {'registry_id':_hex(p['registry_id'],32),**{k:_hex(p[k],32,True) for k in ('declared_tip_id','supplied_tip_id','source_report_id')},
        **{k:_int(p[k],4096,True) for k in ('declared_sequence','supplied_sequence')},
        **{k:_hex(p[k],64,True) for k in ('declared_sha256','supplied_sha256')},
        'independence':_enum(p['independence'],('UNKNOWN','SAME_STORE_REPORTED','INDEPENDENT_REPORTED'))}


def _normalize(value):
    p=_obj(value,('version','catalog_id','plane','contract_sha256','owner_sha256','catalog_state','members','retained_runs',
                  'supplied_journals','tips','clock','recovery','steps'))
    if _int(p['version'],1)!=1 or _hex(p['contract_sha256'],64)!=CONTRACT_SHA256 or _hex(p['owner_sha256'],64)!=OWNER_SHA256:raise ValueError()
    clock=_obj(p['clock'],('epoch_id','monotonic_ns','status'))
    recovery=_obj(p['recovery'],('original_writer_state','proposed_writer_id','authority_evidence_id','authority_status','audit_report_id'))
    return {'version':1,'catalog_id':_hex(p['catalog_id'],32),'plane':_enum(p['plane'],('local','ci')),
        'contract_sha256':CONTRACT_SHA256,'owner_sha256':OWNER_SHA256,
        'catalog_state':_enum(p['catalog_state'],('DECLARED','CREATION_UNCERTAIN','MISSING','UNREADABLE')),
        'members':[_member(x) for x in _seq(p['members'],64)],'retained_runs':[_run(x) for x in _seq(p['retained_runs'],128)],
        'supplied_journals':[_journal(x) for x in _seq(p['supplied_journals'],128)],'tips':[_tip(x) for x in _seq(p['tips'],128)],
        'clock':{'epoch_id':_hex(clock['epoch_id'],32,True),'monotonic_ns':_int(clock['monotonic_ns'],nullable=True),
                 'status':_enum(clock['status'],('SUPPLIED','UNAVAILABLE','EPOCH_LOST'))},
        'recovery':{'original_writer_state':_enum(recovery['original_writer_state'],('REPORTED_AVAILABLE','FAILED','EXITED','UNKNOWN')),
            **{k:_hex(recovery[k],32,True) for k in ('proposed_writer_id','authority_evidence_id','audit_report_id')},
            'authority_status':_enum(recovery['authority_status'],('MISSING','SUPPLIED_UNVERIFIED'))},
        'steps':[_enum(x,STEPS) for x in _seq(p['steps'],16)]}


def _canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')


@dataclass(frozen=True)
class Discrepancy:
    code:str
    locations:tuple


@dataclass(frozen=True)
class CatalogAssessment:
    metadata_json:bytes
    metadata_sha256:str
    discrepancies:tuple
    scope:str=SCOPE
    status:str='CLEANUP_PENDING'
    reference_status:str='SUPPLIED_NOT_OPENED_OR_VERIFIED'
    tail_completeness:str='NOT_PROVEN'
    effect_authority:str='NONE'
    admission_authority:str='NONE'
    source_adoption:str='NOT_ADOPTED'
    open_requirements:tuple=OPEN_REQUIREMENTS


def assess_catalog(value):
    try:
        p=_normalize(value); raw=_canonical(p)
        if len(raw)>262144:raise ValueError()
    except Exception:raise CatalogValidationFailure('CATALOG_PUBLIC_SCHEMA_INVALID') from None
    issues=set()
    def add(code,*locations):issues.add((code,tuple(locations)))
    def loc(name,i):return f'{name}[{i}]'
    def index(name,key,duplicate,conflicting):
        result={}
        for i,item in enumerate(p[name]):result.setdefault(item[key],[]).append(i)
        for indices in result.values():
            if len(indices)>1:
                places=tuple(loc(name,i) for i in indices);add(duplicate,*places)
                if any(p[name][i]!=p[name][indices[0]] for i in indices[1:]):add(conflicting,*places)
        return result
    members=index('members','registry_id','DUPLICATE_REGISTRY_MEMBERSHIP','CONFLICTING_REGISTRY_MEMBERSHIP')
    runs=index('retained_runs','run_id','DUPLICATE_RETAINED_RUN','CONFLICTING_RETAINED_RUN')
    journals=index('supplied_journals','registry_id','DUPLICATE_JOURNAL_REPORT','CONFLICTING_JOURNAL_REPORT')
    tips=index('tips','registry_id','DUPLICATE_TIP_REPORT','CONFLICTING_TIP_REPORT')
    if p['catalog_state']!='DECLARED':add('CATALOG_'+p['catalog_state'],'catalog_state')
    if not p['members']:add('NO_DECLARED_MEMBERS','members')
    for key,code in (('run_id','RUN_REUSED_ACROSS_REGISTRIES'),('journal_id','JOURNAL_ID_REUSED_ACROSS_REGISTRIES')):
        groups={}
        for i,m in enumerate(p['members']):groups.setdefault(m[key],[]).append(i)
        for indices in groups.values():
            if len({p['members'][i]['registry_id'] for i in indices})>1:add(code,*(loc('members',i) for i in indices))
    for i,m in enumerate(p['members']):
        at=loc('members',i);rid=m['registry_id']
        if m['run_id'] not in runs:add('RUN_NOT_RETAINED',at)
        if m['creation_state']!='FILE_REPORTED':add('MEMBER_'+m['creation_state'],at)
        if rid not in journals:add('JOURNAL_REPORT_MISSING',at)
        if rid not in tips:add('TIP_REPORT_MISSING',at)
        if m['declared_sequence'] is None or m['declared_tip_sha256'] is None:add('DECLARED_TIP_MISSING',at)
        if m['declared_file_sha256'] is None:add('DECLARED_FILE_HASH_MISSING',at)
    for name,group,extra in (('supplied_journals',journals,'EXTRA_JOURNAL_REPORT'),('tips',tips,'EXTRA_TIP_REPORT')):
        for rid,indices in group.items():
            if rid not in members:
                for i in indices:add(extra,loc(name,i))
            elif len(members[rid])!=1:
                for i in indices:add('AMBIGUOUS_MEMBERSHIP_BINDING',loc(name,i),*(loc('members',j) for j in members[rid]))
    clock=p['clock']
    if clock['status']!='SUPPLIED' or clock['epoch_id'] is None or clock['monotonic_ns'] is None:add('CURRENT_CLOCK_UNAVAILABLE_OR_EPOCH_LOST','clock')
    for i,r in enumerate(p['retained_runs']):
        at=loc('retained_runs',i);t=r['original_time']
        if not any(m['run_id']==r['run_id'] for m in p['members']):add('RETAINED_RUN_WITHOUT_MEMBER',at)
        if any(x is None for x in t.values()):add('ORIGINAL_TIME_INCOMPLETE',at)
        else:
            duration=t['deadline_monotonic_ns']-t['started_monotonic_ns'];wall=t['expires_at_unix_ms']-t['started_unix_ms']
            if not 0<duration<=1800000000000 or not 0<wall<=1800000 or abs(duration-wall*1000000)>1000000:add('ORIGINAL_TIME_BOUND_CONFLICT',at)
        if clock['status']=='SUPPLIED' and clock['epoch_id'] is not None:
            if t['clock_epoch_id'] is None or t['clock_epoch_id']!=clock['epoch_id']:add('ORIGINAL_CLOCK_EPOCH_UNRESOLVED',at,'clock')
            elif clock['monotonic_ns'] is not None:
                if t['deadline_monotonic_ns'] is not None and clock['monotonic_ns']>=t['deadline_monotonic_ns']:add('ORIGINAL_DEADLINE_REACHED_REPORTED',at,'clock')
                if t['started_monotonic_ns'] is not None and clock['monotonic_ns']<t['started_monotonic_ns']:add('CLOCK_PREDATES_ORIGINAL_START',at,'clock')
    for i,j in enumerate(p['supplied_journals']):
        at=loc('supplied_journals',i);indices=members.get(j['registry_id'],[])
        if j['status']!='VALID_PREFIX':add('JOURNAL_'+j['status'],at)
        if j['status'] in ('MISSING','NOT_OBSERVED','UNREADABLE') and any(j[k] is not None for k in ('journal_id','run_id','sequence','tip_sha256','public_file_sha256','original_time')):add('JOURNAL_STATUS_METADATA_CONFLICT',at)
        if j['status']=='EMPTY' and (j['sequence'] not in (None,0) or j['tip_sha256'] is not None):add('JOURNAL_EMPTY_WITH_RECORD_METADATA',at)
        if len(indices)!=1:continue
        m=p['members'][indices[0]];other=loc('members',indices[0])
        for key,expected in (('journal_id',m['journal_id']),('run_id',m['run_id'])):
            if j[key]!=expected:add('JOURNAL_'+key.upper()+'_CONFLICT',at,other)
        if j['sequence'] is None:add('JOURNAL_SEQUENCE_MISSING',at)
        elif m['declared_sequence'] is not None and j['sequence']!=m['declared_sequence']:
            add('SUPPLIED_PREFIX_BEHIND_DECLARATION' if j['sequence']<m['declared_sequence'] else 'SUPPLIED_PREFIX_AHEAD_OF_DECLARATION',at,other)
        for actual,expected,code in (('tip_sha256','declared_tip_sha256','JOURNAL_TIP'),('public_file_sha256','declared_file_sha256','JOURNAL_FILE_HASH')):
            if j[actual] is None:add(code+'_MISSING',at)
            elif m[expected] is not None and j[actual]!=m[expected]:add(code+'_CONFLICT',at,other)
        ri=runs.get(m['run_id'],[])
        if len(ri)==1:
            if j['original_time']!=p['retained_runs'][ri[0]]['original_time']:add('JOURNAL_ORIGINAL_TIME_CONFLICT',at,loc('retained_runs',ri[0]))
        else:add('JOURNAL_ORIGINAL_RUN_AMBIGUOUS_OR_MISSING',at)
    for i,t in enumerate(p['tips']):
        at=loc('tips',i);indices=members.get(t['registry_id'],[])
        if t['independence']!='INDEPENDENT_REPORTED':add('TIP_INDEPENDENCE_'+t['independence'],at)
        # A claimed independent source and matching values are still supplied reports.
        if t['source_report_id'] is None:add('TIP_SOURCE_REPORT_MISSING',at)
        matching=True
        for a,b in (('declared_tip_id','supplied_tip_id'),('declared_sequence','supplied_sequence'),('declared_sha256','supplied_sha256')):
            if t[a] is None or t[b] is None:add('TIP_DECLARATION_OR_REPORT_INCOMPLETE',at);matching=False
            elif t[a]!=t[b]:add('TIP_DECLARATION_REPORT_CONFLICT',at);matching=False
        if matching:add('MATCHING_TIP_UNVERIFIED',at)
        if len(indices)==1:
            m=p['members'][indices[0]];other=loc('members',indices[0])
            if t['declared_sequence']!=m['declared_sequence'] or t['declared_sha256']!=m['declared_tip_sha256']:add('TIP_MEMBER_DECLARATION_CONFLICT',at,other)
            for ji in journals.get(t['registry_id'],[]):
                j=p['supplied_journals'][ji]
                if t['supplied_sequence']!=j['sequence'] or t['supplied_sha256']!=j['tip_sha256']:add('TIP_JOURNAL_REPORT_CONFLICT',at,loc('supplied_journals',ji))
    recovery=p['recovery']
    if recovery['original_writer_state']!='REPORTED_AVAILABLE':add('ORIGINAL_WRITER_'+recovery['original_writer_state'],'recovery')
    if recovery['proposed_writer_id'] is None or recovery['authority_evidence_id'] is None or recovery['authority_status']=='MISSING':add('RECOVERY_WRITER_AUTHORITY_MISSING','recovery')
    else:add('RECOVERY_WRITER_AUTHORITY_UNVERIFIED','recovery')
    if recovery['audit_report_id'] is None:add('RECOVERY_AUDIT_REPORT_MISSING','recovery')
    positions={s:[i for i,x in enumerate(p['steps']) if x==s] for s in STEPS}
    for step,indices in positions.items():
        if not indices:add('STEP_MISSING_'+step,'steps')
        elif len(indices)>1:add('STEP_DUPLICATED_'+step,*(loc('steps',i) for i in indices))
    for first,second in EDGES:
        a,b=positions[first],positions[second]
        if a and b and max(a)>=min(b):add('STEP_ORDER_CONFLICT',*(loc('steps',i) for i in a+b))
    return CatalogAssessment(raw,hashlib.sha256(raw).hexdigest(),tuple(Discrepancy(code,locations) for code,locations in sorted(issues)))


def execute_catalog_recovery(*args,**kwargs):
    raise CatalogExecutionUnavailable('Catalog reports grant no cleanup, admission, resume, renewal, writer or source authority.')
