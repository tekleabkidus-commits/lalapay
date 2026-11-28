"""Stateless inert audit catalog tests; no journal or material-producing operation."""
from dataclasses import replace
import json
import unittest

from audit_catalog import (CatalogContext,CatalogFailure,CatalogLaunch,CatalogResource,NATIVE,ROOT_CLASS,
                           SCHEMAS,SCOPE,UnavailableCatalogEmitter,encode_event,parse_event)
from object_format import CLASSES
from precheck import CONTRACT_SHA256,FixtureExecutionDisabled
from protocol import SOCKET_GRANTS,SOCKET_UIDS

RUN='a'*32


def context(plane='ci'):
    launches,resources=[],[]
    for i,(consumer,(uid,phase,namespace,item)) in enumerate(NATIVE.items(),1):
        lease,family=f'{i*2:032x}',f'{i*2+1:032x}'
        launches.append(CatalogLaunch(consumer,f'{i+20:032x}',lease,family))
        resources += [CatalogResource(lease,'lease',uid),CatalogResource(family,'native-family',uid)]
    resources += [CatalogResource(f'{i:032x}',kind,1100) for i,kind in enumerate(['network','tmpfs','trust-context'],10)]
    return CatalogContext(plane,RUN,CONTRACT_SHA256,2_800_000,4100,41,tuple(launches),tuple(resources))


def event(operation,c):
    e=dict(operation=operation,phase='INITDB',outcome='INERT_ATTEMPT',correlation_id='inert-catalog-01')
    def object_fields(ns,item):
        return {'reference':c.reference(ns,item),'class':CLASSES[(ns,item)]}
    if operation in {'generate_root','destroy_root'}:
        e.update(consumer='store.crypto',uid=1100,reference=c.reference('fixture-store-root','encryption-key'),
                 **{'class':ROOT_CLASS},phase='ROOT_READY' if operation=='generate_root' else 'TEARDOWN')
    elif operation in {'store.generate.db','store.derive.scram','store.generate.tls','encrypt_object','decrypt_object','object.remove'}:
        ns,item=('database-role-verifier','app_rw') if operation=='store.derive.scram' else ('database-tls-server','private-key') if operation=='store.generate.tls' else ('database-app-rw','password')
        e.update(consumer='store.crypto',uid=1100,nonce_counter=1,object_version=1,expires_at_unix_ms=c.expires_at_unix_ms,**object_fields(ns,item))
        if operation=='store.generate.tls':e['phase']='CERTIFICATE_ISSUE'
        if operation in {'decrypt_object','object.remove'}:e['phase']='TEST'
        if operation=='decrypt_object':e['recipient']='db.runtime'
    elif operation=='read':
        e.update(phase='TEST',consumer='db.runtime',uid=1105,pid=5105,request_seq=1,**object_fields('database-app-rw','password'))
    elif operation in {'lease.publish','native.launch','native.identity','native.retire'}:
        l=c.launches[0];uid,phase,ns,item=NATIVE[l.consumer]
        e.update(phase=phase,consumer=l.consumer,uid=uid,launch_id=l.launch_id,
                 resource_id=l.lease_resource_id if operation=='lease.publish' else l.family_resource_id,**object_fields(ns,item))
        if operation=='native.identity':e.update(pid=5101,start_ticks=61,parent_pid=c.launcher_pid,parent_start_ticks=c.launcher_start_ticks)
    elif operation in {'run.phase','run.revoke','run.cleanup','resource.remove'}:
        e.update(consumer='supervisor',uid=1100,phase='TEARDOWN')
        if operation=='run.phase':e.update(phase='PRECHECK',previous_phase='PRECHECK',next_phase='AUDIT_READY')
        if operation=='resource.remove':e['resource_id']=c.resources[0].resource_id
    else:
        e.update(phase='TEST',outcome='INERT_DENIED',reason='UNREGISTERED_SENDER',channel_id='channel-inert-01',
                 expected_request_seq=1,observed_pid=None,observed_uid=0,observed_gid=None)
    return e


