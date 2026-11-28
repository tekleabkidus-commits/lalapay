"""Simulated Linux descriptor/filesystem controls; no actual Linux qualification."""
from contextlib import ExitStack,nullcontext
import copy
import json
import stat
import sys
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import transaction_coordinator as t
import transaction_filesystem as f
from test_transaction_coordinator import ident,run,intent,confirmation,Clock


class Kernel:
    """Independent synthetic nodes, directory links, descriptors, bytes and advisory locks."""
    def __init__(self):
        self.nodes={};self.links={};self.handles={};self.locks={};self.next_fd=10;self.next_inode=10
        self.uid=1100;self.pid=40;self.events=[];self.probes=[];self.limit=10000
        self.atomic=threading.RLock()
        self.fault_at=None;self.fault_when='before';self.error=OSError;self.hook=None;self.count=0
        for name,ino,uid,mode in [('root',1,0,0o755),('home',2,0,0o755),('store',3,1100,0o700)]:
            self.nodes[name]=self.node(ino,uid,stat.S_IFDIR|mode,2)
        self.links[('root','home')]='home';self.links[('home','store')]='store'
        c=dict(O_RDONLY=0,O_RDWR=2,O_CREAT=64,O_EXCL=128,O_APPEND=1024,O_NONBLOCK=2048,O_NOFOLLOW=131072,O_DIRECTORY=65536,O_CLOEXEC=524288)
        self.os=SimpleNamespace(**c,open=self.open,fstat=self.fstat,stat=self.stat,scandir=self.scandir,
            fsync=self.fsync,write=self.write,pread=self.pread,close=self.close,getpid=lambda:self.pid,geteuid=lambda:self.uid)
        self.fcntl=SimpleNamespace(LOCK_EX=2,LOCK_NB=4,flock=self.flock)
    @staticmethod
    def node(ino,uid,mode,links=1):
        return SimpleNamespace(st_dev=1,st_ino=ino,st_uid=uid,st_mode=mode,st_nlink=links,st_size=0,data=b'',magic=0xEF53)
    def event(self,kind,action):
        self.count+=1;n=self.count;self.events.append(kind)
        if self.fault_at==n and self.fault_when=='before':raise self.error('SIMULATED_STORAGE_CUT')
        value=action()
        if self.hook:self.hook(kind)
        if self.fault_at==n and self.fault_when=='after':raise self.error('SIMULATED_STORAGE_CUT')
        return value
    def open(self,name,flags,mode=None,*,dir_fd=None):
        def action():
            if name=='/':key='root'
            else:
                parent=self.handles[dir_fd];key=self.links.get((parent,name))
                if flags&self.os.O_CREAT:
                    if not flags&self.os.O_EXCL or key is not None:raise FileExistsError()
                    key='file'+str(self.next_inode);self.nodes[key]=self.node(self.next_inode,self.uid,stat.S_IFREG|mode)
                    self.next_inode+=1;self.links[(parent,name)]=key
                elif key is None:raise FileNotFoundError()
            fd=self.next_fd;self.next_fd+=1;self.handles[fd]=key;return fd
        self.events.append(('flags',name,flags,mode))
        return self.event('open:'+name,action)
    def fstat(self,fd):return copy.copy(self.nodes[self.handles[fd]])
    def stat(self,name,*,dir_fd,follow_symlinks):
        if follow_symlinks is not False:raise AssertionError('FOLLOWED_LINK')
        return copy.copy(self.nodes[self.links[(self.handles[dir_fd],name)]])
    def scandir(self,fd):
        return nullcontext([SimpleNamespace(name=name) for (parent,name) in self.links if parent==self.handles[fd]])
    def flock(self,fd,flags):
        def action():
            with self.atomic:
                key=self.handles[fd]
                if flags!=6 or key in self.locks:raise BlockingIOError()
                self.locks[key]=fd
        return self.event('lock:'+self.handles[fd],action)
    def disk(self,fd):
        node=self.nodes[self.handles[fd]];self.probes.append(self.handles[fd])
        if node.magic not in (0xEF53,0x58465342):raise ValueError('UNSUPPORTED_FILESYSTEM')
        return node.magic
    def name(self,fd):
        key=self.handles[fd]
        return next((name for (parent,name),target in self.links.items() if target==key),'/')
    def fsync(self,fd):return self.event('sync:'+self.name(fd),lambda:None)
    def write(self,fd,data):
        def action():
            count=min(self.limit,len(data));node=self.nodes[self.handles[fd]]
            node.data+=data[:count];node.st_size=len(node.data);return count
        return self.event('write:'+self.name(fd),action)
    def pread(self,fd,count,offset):return self.nodes[self.handles[fd]].data[offset:offset+count]
    def close(self,fd):
        def action():
            key=self.handles.pop(fd)
            if self.locks.get(key)==fd:del self.locks[key]
        return self.event('close:'+self.name(fd),action)
    def bytes(self):return {name:self.nodes[key].data for (parent,name),key in self.links.items() if parent=='store'}
    def install(self):
        stack=ExitStack();stack.enter_context(patch.object(f,'os',self.os))
        stack.enter_context(patch.object(f,'_platform_guard',lambda:None));stack.enter_context(patch.object(f,'_disk_filesystem',self.disk))
        stack.enter_context(patch.dict(sys.modules,{'fcntl':self.fcntl}));return stack
    def storage(self):return f.LinuxTransactionStorage('/home/store',owner_uid=1100)


class PhysicalTests(unittest.TestCase):
    def owner(self,k,plane='ci',clock=None):return t.TransactionCoordinator(ident(1),run(plane),storage=k.storage(),clock=clock or Clock())
    def finish(self,owner,n=1):
        receipt=owner.register_intent(intent(n));owner.confirm_receipt(confirmation(receipt));return receipt
    def assert_pending(self,owner):
        result=owner.snapshot();self.assertTrue(result.pending_ownership);self.assertEqual('NONE',result.effect_authority)
        self.assertEqual('NONE',result.admission_authority);self.assertEqual('NOT_PROVEN',result.tip_independence)
        self.assertEqual(t.MISSING,result.missing_integrations)

    def test_native_windows_guard_denies_before_any_open(self):
        if sys.platform!='win32':self.skipTest('This exact negative is for the current Windows host.')
        opened=[]
        with patch.object(f.os,'open',side_effect=lambda *a,**k:opened.append(a)):
            with self.assertRaises(t.TransactionFailure):f.LinuxTransactionStorage('/public-only',owner_uid=1100).open_new(ident(1),t._canonical(run()))
        self.assertEqual([],opened)

    def test_original_coordinator_positive_binds_layout_identities_and_all_record_bytes(self):
        for plane in ('local','ci'):
            k=Kernel()
            with k.install():
                owner=self.owner(k,plane);self.finish(owner);self.finish(owner,2)
                data=k.bytes();self.assertEqual(set(f.LAYOUT),set(data))
                pending=[json.loads(line) for line in data['pending.jsonl'].splitlines()]
                self.assertEqual(['pending.claim','pending.bindings'],[p['kind'] for p in pending])
                self.assertEqual(run(plane),pending[0]['original_run']);self.assertEqual(set(f.LAYOUT),set(pending[1]['file_identities']))
                self.assertEqual(run(plane),json.loads(data['seen-runs.jsonl'])['original_run'])
                for i,attempt in enumerate(owner.snapshot().attempts):
                    a=json.loads(attempt)
                    for stream in t.STREAMS:self.assertEqual(a['attempted_records'][stream].encode(),data[stream+'.jsonl'].splitlines(True)[i])
                self.assert_pending(owner);owner.close();self.assertEqual({},k.handles);self.assertEqual(data,k.bytes())

    def test_nofollow_exclusive_nonblocking_type_and_file_filesystem_checks_precede_file_locks(self):
        k=Kernel()
        with k.install():owner=self.owner(k);owner.close()
        flags=[event for event in k.events if type(event) is tuple]
        for _,name,mode,permissions in flags:
            self.assertEqual(k.os.O_NOFOLLOW|k.os.O_NONBLOCK|k.os.O_CLOEXEC,mode&(k.os.O_NOFOLLOW|k.os.O_NONBLOCK|k.os.O_CLOEXEC))
            if name in f.LAYOUT:
                self.assertEqual(0o600,permissions);self.assertTrue(mode&k.os.O_EXCL);self.assertTrue(mode&k.os.O_APPEND)
        for key in [target for (parent,name),target in k.links.items() if parent=='store']:self.assertIn(key,k.probes)

    def test_each_open_lock_write_file_and_directory_sync_cut_retains_artifacts_and_denies_success(self):
        baseline=Kernel()
        with baseline.install():owner=self.owner(baseline);self.finish(owner)
        events=[e for e in baseline.events if type(e) is str]
        self.assertEqual(len(events),baseline.count)
        cases=0
        for cut in range(1,len(events)+1):
            for when in ('before','after'):
                k=Kernel();k.fault_at=cut;k.fault_when=when;owner=None
                with k.install():
                    with self.assertRaises(t.TransactionFailure):
                        owner=self.owner(k);self.finish(owner)
                    if owner is not None:
                        self.assertEqual('TERMINAL_UNCERTAIN_PENDING',owner.snapshot().state);self.assert_pending(owner)
                        retained=k.bytes();k.fault_at=None
                        with self.assertRaises(t.TransactionFailure):owner.register_intent(intent(2))
                        self.assertEqual(retained,k.bytes())
                    # Created entries are never removed, even if no descriptor returned.
                    creates=[e for e in k.events if type(e) is str and e.startswith('open:') and e[5:] in f.LAYOUT]
                    self.assertLessEqual(len(k.bytes()),len(creates));cases+=1
        self.assertGreater(cases,80)

    def test_short_writes_complete_or_retain_partial_failure_without_retry(self):
        k=Kernel();k.limit=3
        with k.install():
            owner=self.owner(k);self.finish(owner);self.assert_pending(owner);owner.close()
        for fault in ('zero','partial_after','sync_file','sync_directory'):
            k=Kernel()
            with k.install():
                owner=self.owner(k)
                if fault=='zero':k.limit=0
                elif fault=='partial_after':k.limit=4;k.fault_at=k.count+1;k.fault_when='after'
                elif fault=='sync_file':k.fault_at=k.count+2
                else:k.fault_at=k.count+3
                with self.assertRaises(t.TransactionFailure):owner.register_intent(intent())
                data=k.bytes()['membership.jsonl']
                if fault=='zero':self.assertEqual(b'',data)
                elif fault=='partial_after':self.assertEqual(4,len(data))
                else:self.assertTrue(data.endswith(b'\n'))
                old=k.bytes();k.fault_at=None;k.limit=10000
                with self.assertRaises(t.TransactionFailure):owner.register_intent(intent(2))
                self.assertEqual(old,k.bytes());self.assert_pending(owner)

    def test_acknowledgment_loss_preserves_physical_steps_but_not_received_coordinator_ack(self):
        for lost in t.STREAMS:
            k=Kernel()
            with k.install():
                owner=self.owner(k);session=owner._session;original=session.append_and_acknowledge
                def lose(stream,*args,**kwargs):
                    value=original(stream,*args,**kwargs)
                    if stream==lost:raise OSError('ACK_RETURN_LOST')
                    return value
                session.append_and_acknowledge=lose
                with self.assertRaises(t.TransactionFailure):self.finish(owner)
                a=json.loads(owner.snapshot().attempts[0]);self.assertNotIn(lost,a['acknowledged_streams'])
                self.assertTrue(k.bytes()[lost+'.jsonl'].endswith(b'\n'))
                s=json.loads(session.snapshot());self.assertTrue(any(e['kind']=='ack.produced' and e['value']['stream']==lost for e in s['events']))
                self.assert_pending(owner)

    def test_clock_and_process_control_failures_do_not_reopen_or_extend_run(self):
        for error in (KeyboardInterrupt,SystemExit):
            for stream in t.STREAMS:
                k=Kernel()
                with k.install():
                    owner=self.owner(k)
                    def fail(kind):
                        if kind=='write:'+stream+'.jsonl':raise error()
                    k.hook=fail
                    with self.assertRaises(error):self.finish(owner)
                    self.assertEqual('TERMINAL_UNCERTAIN_PENDING',owner.snapshot().state);self.assertEqual(run(),json.loads(owner.snapshot().original_run_metadata))
                    self.assert_pending(owner);self.assertEqual({},k.handles)
        for cut in range(1,11):
            k=Kernel();clock=Clock();clock.fail_at=cut
            with k.install():
                with self.assertRaises(t.TransactionFailure):owner=self.owner(k,clock=clock);self.finish(owner)
                self.assertEqual({},k.handles)
                if cut==1:self.assertEqual({},k.bytes())
                else:self.assertEqual(set(f.LAYOUT),set(k.bytes()))

    def test_existing_pending_seen_stream_or_unexpected_entry_rejects_without_file_open(self):
        for name in (*f.LAYOUT,'unexpected'):
            for mode in (stat.S_IFREG,stat.S_IFIFO,stat.S_IFLNK):
                k=Kernel();k.nodes['old']=k.node(20,1100,mode|0o600);k.nodes['old'].data=b'old';k.nodes['old'].st_size=3;k.links[('store',name)]='old'
                with k.install(),self.assertRaises(t.TransactionFailure):self.owner(k)
                self.assertEqual({name:b'old'},k.bytes());self.assertEqual({},k.handles)
                self.assertFalse(any(type(e) is str and e=='open:'+name for e in k.events))

    def test_missing_extra_conflicting_and_same_length_rewritten_history_disable_owner(self):
        for mode in ('missing','extra','replaced','same_length','partial'):
            for name in ('pending.jsonl','seen-runs.jsonl','membership.jsonl'):
                k=Kernel()
                with k.install():
                    owner=self.owner(k);self.finish(owner)
                    key=k.links[('store',name)]
                    if mode=='missing':del k.links[('store',name)]
                    elif mode=='extra':k.links[('store','unexpected')]=key
                    elif mode=='replaced':k.nodes['replacement']=copy.copy(k.nodes[key]);k.nodes['replacement'].st_ino=999;k.links[('store',name)]='replacement'
                    elif mode=='same_length':k.nodes[key].data=b'X'+k.nodes[key].data[1:]
                    else:k.nodes[key].data=k.nodes[key].data[:-1];k.nodes[key].st_size-=1
                    old=k.bytes()
                    with self.assertRaises(t.TransactionFailure):owner.register_intent(intent(2))
                    self.assertEqual(old,k.bytes());self.assert_pending(owner)

    def test_reopen_after_success_close_and_pending_partial_cannot_select_new_namespace_or_run(self):
        k=Kernel()
        with k.install():
            owner=self.owner(k);self.finish(owner);owner.close();old=k.bytes()
            for ns,meta in ((ident(1),run()),(ident(9),run()),(ident(9),dict(run(),run_id=ident(99)))):
                with self.assertRaises(t.TransactionFailure):k.storage().open_new(ns,t._canonical(meta))
            self.assertEqual(old,k.bytes());self.assertEqual({},k.handles)

    def test_two_directory_lock_contenders_have_one_owner_and_one_conservative_denial(self):
        k=Kernel();barrier=threading.Barrier(2);out=[]
        def create():
            barrier.wait(3)
            try:out.append(self.owner(k))
            except t.TransactionFailure:out.append(None)
        with k.install():
            threads=[threading.Thread(target=create) for _ in range(2)]
            for thread in threads:thread.start()
            for thread in threads:thread.join(3)
            self.assertTrue(all(not thread.is_alive() for thread in threads));self.assertEqual(1,sum(x is not None for x in out))
            next(x for x in out if x is not None).close();self.assertEqual({},k.handles)

    def test_queued_failed_writer_and_swallowed_reentry_cannot_add_records(self):
        k=Kernel();entered=threading.Event();release=threading.Event();out=[]
        with k.install():
            owner=self.owner(k)
            def hook(kind):
                if kind=='write:membership.jsonl':
                    entered.set();release.wait(3);raise OSError('FAILED_WRITER')
            k.hook=hook
            def call(n):
                try:owner.register_intent(intent(n));out.append('unexpected')
                except t.TransactionFailure:out.append('denied')
            first=threading.Thread(target=call,args=(1,));first.start();threads=[]
            try:
                self.assertTrue(entered.wait(3));threads=[threading.Thread(target=call,args=(n,)) for n in range(2,10)]
                for thread in threads:thread.start()
            finally:
                release.set()
                for thread in [first,*threads]:thread.join(3)
            self.assertTrue(all(not x.is_alive() for x in [first,*threads]));self.assertEqual(['denied']*9,out)
            self.assertEqual(1,owner.snapshot().sequence);self.assertEqual(b'',k.bytes()['journal.jsonl']);self.assert_pending(owner)
        for close in (False,True):
            k=Kernel()
            with k.install():
                owner=self.owner(k);session=owner._session;observed=[]
                def reenter(kind):
                    if kind=='write:membership.jsonl':
                        try:
                            if close:session.close()
                            else:session.append_and_acknowledge('membership',b'{}',expected_sequence=1,previous_record_sha256=t.ZERO)
                        except t.TransactionFailure:observed.append(bool(k.handles))
                k.hook=reenter
                with self.assertRaises(t.TransactionFailure):owner.register_intent(intent())
                self.assertEqual([True],observed);self.assertEqual({},k.handles);self.assert_pending(owner)

    def test_ancestor_descriptor_metadata_device_filesystem_pid_and_uid_changes_deny(self):
        cases=[('home','st_mode',stat.S_IFDIR|0o777),('store','st_uid',999),('file','st_mode',stat.S_IFIFO|0o600),
            ('file','st_nlink',2),('file','st_dev',99),('file','magic',0x6969),('pid',None,41),('uid',None,999)]
        for node,field,value in cases:
            k=Kernel()
            with k.install():
                owner=self.owner(k)
                if node in ('pid','uid'):setattr(k,node,value)
                else:
                    key=k.links[('store','pending.jsonl')] if node=='file' else node
                    setattr(k.nodes[key],field,value)
                old=k.bytes()
                with self.assertRaises(t.TransactionFailure):owner.register_intent(intent())
                self.assertEqual(old,k.bytes());self.assertEqual({},k.handles)

    def test_nonregular_or_cross_device_created_fd_rejected_before_file_lock_or_write(self):
        for field,value in [('st_mode',stat.S_IFIFO|0o600),('st_nlink',2),('st_uid',999),('st_dev',2),('magic',0x6969)]:
            k=Kernel()
            def tamper(kind):
                if kind=='open:pending.jsonl':setattr(k.nodes[k.links[('store','pending.jsonl')]],field,value)
            k.hook=tamper
            with k.install(),self.assertRaises(t.TransactionFailure):self.owner(k)
            self.assertEqual(b'',k.bytes()['pending.jsonl']);self.assertNotIn('lock:file10',k.events)
            self.assertEqual({},k.handles)

    def test_close_faults_attempt_all_handles_preserve_bytes_and_report_uncertainty(self):
        for when in ('before','after'):
            k=Kernel()
            with k.install():
                owner=self.owner(k);self.finish(owner);old=k.bytes();session=owner._session
                k.fault_at=k.count+1;k.fault_when=when;before=set(k.handles);owner.close()
                events=json.loads(session.snapshot())['events'];self.assertTrue(any(x['kind']=='close.uncertain' for x in events))
                self.assertEqual(old,k.bytes());self.assertEqual(1 if when=='before' else 0,len(k.handles))
                self.assertEqual(len(before),len([e for e in k.events[-len(before):] if type(e) is str and e.startswith('close:')]))

    def test_schema_canonical_bindings_and_record_order_deny_before_append(self):
        k=Kernel()
        with k.install():
            owner=self.owner(k);receipt=owner.register_intent(intent());a=json.loads(owner.snapshot().attempts[0]);record=a['attempted_records']['membership'].encode();owner.close()
        for mutation in ('duplicate_key','wrong_run','bool_sequence','whitespace','wrong_stream','wrong_hash'):
            k=Kernel()
            with k.install():
                owner=self.owner(k);session=owner._session;old=k.bytes();p=json.loads(record)
                # Each fresh simulator yields the same exact declared identities.
                if mutation=='duplicate_key':bad=record.replace(b'{',b'{"format":"LPFXTXN1",',1)
                elif mutation=='wrong_run':p['original_run']['run_id']=ident(999);bad=t._canonical(p)+b'\n'
                elif mutation=='bool_sequence':p['sequence']=True;bad=t._canonical(p)+b'\n'
                elif mutation=='whitespace':bad=b' '+record
                else:bad=record
                with self.assertRaises(t.TransactionFailure):session.append_and_acknowledge('journal' if mutation=='wrong_stream' else 'membership',bad,
                    expected_sequence=1,previous_record_sha256='f'*64 if mutation=='wrong_hash' else t.ZERO)
                self.assertEqual(old,k.bytes());self.assert_pending(owner)

    def test_maximum_operations_and_duplicate_direct_record_cannot_truncate_or_retry(self):
        k=Kernel()
        with k.install():
            owner=self.owner(k)
            for n in range(1,65):self.finish(owner,n)
            old=k.bytes();self.assertTrue(all(len(old[s+'.jsonl'].splitlines())==64 for s in t.STREAMS))
            with self.assertRaises(t.TransactionFailure):owner.register_intent(intent(65))
            self.assertEqual(old,k.bytes());self.assert_pending(owner)
        k=Kernel()
        with k.install():
            owner=self.owner(k);self.finish(owner);a=json.loads(owner.snapshot().attempts[0]);old=k.bytes()
            p=json.loads(a['attempted_records']['membership']);p['sequence']=2;p['payload']['journal_sequence']=2
            p['previous_record_sha256']=t._sha(a['attempted_records']['membership'].encode())
            with self.assertRaises(t.TransactionFailure):owner._session.append_and_acknowledge('membership',t._canonical(p)+b'\n',
                expected_sequence=2,previous_record_sha256=p['previous_record_sha256'])
            self.assertEqual(old,k.bytes())

    def test_invalid_run_and_foreign_stream_sequence_inputs_fail_before_any_append(self):
        class Foreign:
            calls=0
            def __eq__(self,other):Foreign.calls+=1;raise AssertionError('FOREIGN_COMPARE')
        for raw in (b'{}',b'{"run_id":1,"run_id":2}',b' '*8193,{},t._canonical(dict(run(),started_monotonic_ns=True))):
            k=Kernel()
            with k.install(),self.assertRaises(t.TransactionFailure):k.storage().open_new(ident(1),raw)
            self.assertEqual([],k.events)
        for stream,sequence,previous in ((Foreign(),1,t.ZERO),('membership',True,t.ZERO),('membership',Foreign(),t.ZERO),('membership',1,Foreign())):
            k=Kernel()
            with k.install():
                owner=self.owner(k);old=k.bytes()
                with self.assertRaises(t.TransactionFailure):owner._session.append_and_acknowledge(stream,b'{}',expected_sequence=sequence,previous_record_sha256=previous)
                self.assertEqual(old,k.bytes())
        self.assertEqual(0,Foreign.calls)

    def test_unsupported_root_and_ancestor_custody_fail_before_any_file_creation(self):
        for node,field,value in [('store','magic',0x6969),('store','st_mode',stat.S_IFDIR|0o755),
                ('home','st_mode',stat.S_IFDIR|0o777),('home','st_uid',999),('store','st_uid',0)]:
            k=Kernel();setattr(k.nodes[node],field,value)
            with k.install(),self.assertRaises(t.TransactionFailure):self.owner(k)
            self.assertEqual({},k.bytes());self.assertEqual({},k.handles)


if __name__=='__main__':unittest.main(verbosity=2)
