"""Strict result interpretation around real scanners; this module does not detect secrets/advisories."""
from __future__ import annotations
import hashlib,re

class InvalidReport(ValueError): pass

def count(value):
    if type(value) is not int or value < 0: raise InvalidReport('Invalid nonnegative count')
    return value

def composer_result(report, exit_code):
    if not isinstance(report,dict) or 'advisories' not in report or 'abandoned' not in report:
        raise InvalidReport('Incomplete Composer audit result')
    if report.get('unreachable-repositories') or report.get('errors'):
        raise InvalidReport('Advisory source unavailable or errored')
    groups=[]
    for key in ('advisories','abandoned','ignored-advisories'):
        value=report.get(key,{})
        if value != [] and not isinstance(value,dict): raise InvalidReport('Malformed Composer result group')
        groups.append(value)
    if exit_code not in (0,1,2,3): raise InvalidReport('Composer audit infrastructure failure')
    findings=[]
    for package, advisories in (groups[0].items() if isinstance(groups[0],dict) else []):
        if not isinstance(package,str) or not isinstance(advisories,(list,dict)): raise InvalidReport('Malformed advisory package')
        rows=advisories.values() if isinstance(advisories,dict) else advisories
        for row in rows:
            if not isinstance(row,dict) or not isinstance(row.get('advisoryId'),str): raise InvalidReport('Missing advisory identity')
            severity=row.get('severity')
            if severity not in ('low','medium','moderate','high','critical',None): raise InvalidReport('Unknown advisory severity')
            findings.append({'package':package,'advisory_id':row['advisoryId'],'severity':severity or 'UNKNOWN'})
    blocked=any(bool(x) for x in groups)
    if (exit_code==0 and blocked) or (exit_code!=0 and not blocked): raise InvalidReport('Composer exit/report inconsistency')
    return {'status':'FAIL' if blocked else 'COMMAND_PASSED','findings':findings,
        'abandoned_count':len(groups[1]),'ignored_advisory_groups':len(groups[2]),
        'policy':'All findings block here; no signed low-severity exception supplied; ignored findings are never clean.'}

def npm_result(report, exit_code):
    if not isinstance(report,dict) or report.get('error') or report.get('auditReportVersion')!=2 or not isinstance(report.get('vulnerabilities'),dict):
        raise InvalidReport('Incomplete npm audit result')
    metadata=report.get('metadata');v=metadata.get('vulnerabilities') if isinstance(metadata,dict) else None
    deps=metadata.get('dependencies') if isinstance(metadata,dict) else None
    if not isinstance(v,dict) or not isinstance(deps,dict) or count(deps.get('total'))<1:
        raise InvalidReport('Missing audited dependency population')
    counts={key:count(v.get(key)) for key in ('info','low','moderate','high','critical','total')}
    if sum(counts[k] for k in counts if k!='total')!=counts['total'] or len(report['vulnerabilities'])!=counts['total']:
        raise InvalidReport('npm vulnerability count inconsistency')
    findings=[]
    for name,row in report['vulnerabilities'].items():
        if not isinstance(row,dict) or row.get('severity') not in counts or row.get('severity')=='total':
            raise InvalidReport('Malformed npm advisory row')
        if not isinstance(row.get('via'),list) or not row['via'] or not isinstance(row.get('nodes'),list) or not row['nodes']:
            raise InvalidReport('Incomplete npm advisory path')
        findings.append({'package':name,'severity':row['severity'],'affected_nodes':len(row['nodes'])})
    if exit_code not in (0,1) or (exit_code==0)!=(counts['total']==0):
        raise InvalidReport('npm exit/report inconsistency or infrastructure failure')
    return {'status':'FAIL' if counts['total'] else 'COMMAND_PASSED','counts':counts,
        'dependency_count':deps['total'],'findings':findings,'policy':'No audit fix or exception; all findings block pending owner disposition.'}

def gitleaks_result(report, exit_code, *, stdin_sha256=None):
    if stdin_sha256 is not None and (not isinstance(stdin_sha256,str) or not re.fullmatch(r'[0-9a-f]{64}',stdin_sha256)):
        raise InvalidReport('Invalid stdin identity')
    if not isinstance(report,list) or exit_code not in (0,20): raise InvalidReport('Missing/malformed secret scan or scanner failure')
    if (exit_code==0)!=(len(report)==0): raise InvalidReport('Secret scanner exit/report inconsistency')
    findings=[]
    for row in report:
        if not isinstance(row,dict) or not isinstance(row.get('RuleID'),str) or not re.fullmatch(r'[a-z0-9_-]{1,100}',row['RuleID']) or not isinstance(row.get('File'),str) or (not row['File'] and stdin_sha256 is None):
            raise InvalidReport('Malformed secret finding location')
        line=count(row.get('StartLine'))
        if line<1:raise InvalidReport('Missing secret finding line')
        # Never return Match, Secret, surrounding text, author/email or commit message.
        file=row['File'] if stdin_sha256 is None else '<stdin>'
        locator=f"{row['RuleID']}|{file}|{line}" if stdin_sha256 is None else f"{row['RuleID']}|{file}|{stdin_sha256}|{line}"
        finding={'rule_id':row['RuleID'],'file':file,'line':line,'location_fingerprint':hashlib.sha256(locator.encode()).hexdigest()}
        if stdin_sha256 is not None:
            finding.update(location_kind='STDIN_STREAM_LINE',stream_sha256=stdin_sha256)
        findings.append(finding)
    return {'status':'FAIL' if findings else 'COMMAND_PASSED','finding_count':len(findings),'findings':findings}

def aggregate(rows):
    if not rows or any(r.get('status')=='FAIL' for r in rows):return 'FAIL'
    if any(r.get('status')!='COMMAND_PASSED' for r in rows):return 'BLOCKED'
    return 'COMMAND_PASSED'
