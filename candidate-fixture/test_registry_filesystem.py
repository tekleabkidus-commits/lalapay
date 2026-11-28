"""Simulated Linux syscall faults; these tests do not qualify a Linux filesystem."""
from contextlib import ExitStack
import ctypes
import copy
import pickle
import stat
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import registry_filesystem as fs
from registry_records import MAX_LOG, RegistryFailure

REGISTRY = '1'*32


class Kernel:
    """Public memory nodes with independent descriptor and directory-link identities."""
    def __init__(self):
        self.calls=[]; self.handles={}; self.next_fd=10; self.nodes={}; self.links={}; self.locks={}
        self.uid=1100; self.pid=40; self.write_limit=10000; self.write_fault=None
        self.sync_fault=None; self.close_fault=None; self.hook=None; self.fl_fail=False
        for name,ino,uid,mode in [('root',1,0,0o755),('home',2,0,0o755),('registry',3,1100,0o700)]:
            self.nodes[name]=SimpleNamespace(st_dev=1,st_ino=ino,st_uid=uid,st_mode=stat.S_IFDIR|mode,st_nlink=2,st_size=0,data=b'')
        self.links[('root','home')]='home'; self.links[('home','registry')]='registry'
        constants=dict(O_RDONLY=0,O_RDWR=2,O_CREAT=64,O_EXCL=128,O_APPEND=1024,O_NONBLOCK=2048,O_NOFOLLOW=131072,O_DIRECTORY=65536,O_CLOEXEC=524288)
        self.os=SimpleNamespace(**constants,open=self.open,fstat=self.fstat,stat=self.stat,fsync=self.fsync,
            write=self.write,pread=self.pread,close=self.close,getpid=lambda:self.pid,geteuid=lambda:self.uid)
        self.fcntl=SimpleNamespace(LOCK_EX=2,LOCK_NB=4,flock=self.flock)
    def node(self,fd):return self.nodes[self.handles[fd]]
    def open(self,name,flags,mode=None,*,dir_fd=None):
        self.calls.append(('open',name,flags,mode,dir_fd))
        if name=='/':key='root'
        else:
            parent=self.handles[dir_fd]; key=self.links.get((parent,name))
            if flags&self.os.O_CREAT:
                if key is not None:raise FileExistsError()
                key='file'; self.nodes[key]=SimpleNamespace(st_dev=1,st_ino=4,st_uid=self.uid,st_mode=stat.S_IFREG|mode,st_nlink=1,st_size=0,data=b'')
                self.links[(parent,name)]=key
            elif key is None:raise FileNotFoundError()
        fd=self.next_fd; self.next_fd+=1; self.handles[fd]=key; return fd
    def fstat(self,fd):return copy.copy(self.node(fd))
    def stat(self,name,*,dir_fd,follow_symlinks):
        assert follow_symlinks is False
        return copy.copy(self.nodes[self.links[(self.handles[dir_fd],name)]])
    def flock(self,fd,flags):
        self.calls.append(('flock',fd,flags)); key=self.handles[fd]
        if self.fl_fail or key in self.locks:raise BlockingIOError()
        self.locks[key]=fd
    def fsync(self,fd):
        self.calls.append(('fsync',self.handles[fd]))
        if self.sync_fault==self.handles[fd]:raise OSError('simulated sync uncertainty')
    def write(self,fd,data):
        self.calls.append(('write',len(data)))
        if self.write_fault=='before':raise OSError('simulated write failure')
        n=0 if self.write_fault=='zero' else min(len(data),self.write_limit)
        node=self.node(fd); node.data+=data[:n]; node.st_size=len(node.data)
        if self.hook:self.hook()
        if self.write_fault=='after':raise OSError('simulated retained write failure')
        return n
    def pread(self,fd,n,offset):return self.node(fd).data[offset:offset+n]
    def close(self,fd):
        key=self.handles.pop(fd); self.calls.append(('close',fd))
        if self.locks.get(key)==fd:del self.locks[key]
        if self.close_fault==key:raise OSError('simulated close uncertainty')
    def install(self):
        stack=ExitStack()
        stack.enter_context(patch.object(fs,'_platform_guard',lambda:None))
        stack.enter_context(patch.object(fs,'_disk_filesystem',lambda fd:0xEF53))
        stack.enter_context(patch.object(fs,'os',self.os))
        stack.enter_context(patch.dict(sys.modules,{'fcntl':self.fcntl}))
        return stack
    def storage(self):return fs.LinuxRegistryStorage('/home/registry',owner_uid=1100)


class FilesystemTests(unittest.TestCase):
    def test_native_unsupported_platform_fails_before_open(self):
        # Check the real guard; never execute the adapter on a supported host here.
        try:fs._platform_guard()
        except RegistryFailure:
            with patch.object(fs.os,'open',side_effect=AssertionError('must not open')):
                with self.assertRaisesRegex(RegistryFailure,'^REGISTRY_LINUX_ADAPTER_UNAVAILABLE$'):
                    fs.LinuxRegistryStorage('/public-test-only',owner_uid=1100).open_new(REGISTRY)
        else:self.skipTest('Real target adapter qualification is a separate explicit test job.')

    def test_flags_lock_and_file_then_directory_sync_precede_ready(self):
        k=Kernel()
        with k.install():
            s=k.storage().open_new(REGISTRY)
            opens=[c for c in k.calls if c[0]=='open']
            for call in opens:self.assertEqual(k.os.O_NOFOLLOW|k.os.O_CLOEXEC,call[2]&(k.os.O_NOFOLLOW|k.os.O_CLOEXEC))
            self.assertTrue(all(c[2]&k.os.O_DIRECTORY for c in opens[:3]))
            self.assertEqual(k.os.O_CREAT|k.os.O_EXCL|k.os.O_APPEND,opens[-1][2]&(k.os.O_CREAT|k.os.O_EXCL|k.os.O_APPEND))
            self.assertEqual(0o600,opens[-1][3]); self.assertEqual([('fsync','file'),('fsync','registry')],[c for c in k.calls if c[0]=='fsync'])
            self.assertEqual(6,next(c for c in k.calls if c[0]=='flock')[2])
            self.assertEqual(b'',s.read_bounded(MAX_LOG)); s.close(); self.assertEqual({},k.handles)

    def test_no_existing_overwrite_and_active_read_contender_denied(self):
        k=Kernel()
        with k.install():
            s=k.storage().open_new(REGISTRY); s.append_and_sync(b'public\n',expected_size=0)
            for method in ('open_new','open_existing'):
                with self.assertRaises(RegistryFailure):getattr(k.storage(),method)(REGISTRY)
            self.assertEqual(b'public\n',k.nodes['file'].data); s.close()
            r=k.storage().open_existing(REGISTRY); self.assertEqual(b'public\n',r.read_bounded(MAX_LOG)); r.close()
            with self.assertRaises(RegistryFailure):k.storage().open_new(REGISTRY)
            self.assertEqual(b'public\n',k.nodes['file'].data)

    def test_existing_fifo_open_is_nonblocking_and_rejected_before_lock(self):
        k=Kernel()
        with k.install():k.storage().open_new(REGISTRY).close()
        k.nodes['file'].st_mode=stat.S_IFIFO|0o600; k.calls=[]
        ordinary=k.os.open; observed_flags=[]
        def checked_open(name,flags,mode=None,*,dir_fd=None):
            if name.startswith('registry-'):
                # Capture outside the adapter's exception boundary; assertions in
                # this callback would be swallowed and could give a false pass.
                observed_flags.append(flags)
            return ordinary(name,flags,mode,dir_fd=dir_fd)
        k.os.open=checked_open
        with k.install():
            with self.assertRaises(RegistryFailure):k.storage().open_existing(REGISTRY)
        self.assertEqual(1,len(observed_flags))
        self.assertTrue(observed_flags[0]&k.os.O_NONBLOCK,'FIFO open would wait before type validation')
        self.assertFalse(any(c[0]=='flock' for c in k.calls)); self.assertEqual({},k.handles)
        self.assertEqual(b'',k.nodes['file'].data)

    def test_missing_and_other_nonregular_existing_entries_reject_without_lock_or_read(self):
        for mode in (None,stat.S_IFDIR,stat.S_IFLNK,stat.S_IFCHR,stat.S_IFBLK,stat.S_IFSOCK):
            with self.subTest(mode=mode):
                k=Kernel()
                if mode is not None:
                    with k.install():k.storage().open_new(REGISTRY).close()
                    k.nodes['file'].st_mode=mode|0o600
                k.calls=[]; reads=[]; k.os.pread=lambda *args:reads.append(args)
                with k.install():
                    with self.assertRaises(RegistryFailure):k.storage().open_existing(REGISTRY)
                self.assertEqual([],reads); self.assertFalse(any(c[0]=='flock' for c in k.calls)); self.assertEqual({},k.handles)

    def test_file_descriptor_is_probed_and_cross_device_or_filesystem_rejects_before_lock(self):
        for device,file_magic,fail in [(1,0xEF53,False),(77,0xEF53,False),(1,0x58465342,False),
                                       (1,0x01021994,True),(77,0x01021994,True),(1,0x6969,True),(1,0x794c7630,True)]:
            with self.subTest(device=device,magic=file_magic):
                k=Kernel()
                with k.install():k.storage().open_new(REGISTRY).close()
                k.nodes['file'].st_dev=device; k.calls=[]; probes=[]
                def disk(fd):
                    key=k.handles[fd]; probes.append(key)
                    if key=='file' and fail:raise RegistryFailure('REGISTRY_LOCAL_DISK_FILESYSTEM_UNVERIFIED')
                    return file_magic if key=='file' else 0xEF53
                with k.install(),patch.object(fs,'_disk_filesystem',disk):
                    if device==1 and file_magic==0xEF53 and not fail:
                        s=k.storage().open_existing(REGISTRY); self.assertEqual(b'',s.read_bounded(MAX_LOG)); s.close()
                        self.assertEqual(['registry','file'],probes)
                    else:
                        with self.assertRaises(RegistryFailure):k.storage().open_existing(REGISTRY)
                        self.assertFalse(any(c[0]=='flock' for c in k.calls))
                self.assertEqual({},k.handles); self.assertEqual(b'',k.nodes['file'].data)

    def test_ancestor_owner_permissions_and_file_metadata_reject(self):
        for key,field,value in [('home','st_uid',999),('home','st_mode',stat.S_IFDIR|0o777),('registry','st_mode',stat.S_IFDIR|0o755),('registry','st_uid',0)]:
            k=Kernel(); setattr(k.nodes[key],field,value)
            with k.install(),self.assertRaises(RegistryFailure):k.storage().open_new(REGISTRY)
            self.assertNotIn('file',k.nodes); self.assertEqual({},k.handles)
        for field,value in [('st_uid',999),('st_nlink',2),('st_mode',stat.S_IFREG|0o644),('st_mode',stat.S_IFLNK|0o600),('st_size',MAX_LOG+1)]:
            k=Kernel()
            with k.install():
                k.storage().open_new(REGISTRY).close(); setattr(k.nodes['file'],field,value)
                with self.assertRaises(RegistryFailure):k.storage().open_existing(REGISTRY)
                self.assertEqual({},k.handles)

    def test_directory_and_file_identity_link_size_uid_pid_drift_disables_session(self):
        cases=[('root','st_mode',stat.S_IFDIR|0o777),('home','st_ino',22),('registry','st_dev',2),('registry','st_mode',stat.S_IFDIR|0o777),
               ('file','st_ino',44),('file','st_nlink',2),('file','st_uid',999),('file','st_size',1),('pid',None,41),('uid',None,999),('link',None,None)]
        for key,field,value in cases:
            k=Kernel()
            with k.install():
                s=k.storage().open_new(REGISTRY)
                if key in ('pid','uid'):setattr(k,key,value)
                elif key=='link':
                    k.nodes['replacement']=copy.copy(k.nodes['file']); k.nodes['replacement'].st_ino=99
                    k.links[('registry','registry-'+REGISTRY+'.jsonl')]='replacement'
                else:setattr(k.nodes[key],field,value)
                with self.assertRaises(RegistryFailure):s.read_bounded(MAX_LOG)
                with self.assertRaises(RegistryFailure):s.append_and_sync(b'public\n',expected_size=0)
                s.close(); self.assertEqual({},k.handles); self.assertEqual(b'',k.nodes['file'].data)

    def test_short_writes_sync_uncertainty_and_zero_write_retain_bytes_no_retry(self):
        k=Kernel(); k.write_limit=2
        with k.install():
            s=k.storage().open_new(REGISTRY); s.append_and_sync(b'public\n',expected_size=0)
            self.assertEqual(b'public\n',s.read_bounded(7)); self.assertEqual(4,len([c for c in k.calls if c[0]=='write'])); s.close()
        for failure,retained in [('before',b''),('zero',b''),('after',b'pu'),('sync',b'public\n')]:
            k=Kernel()
            with k.install():
                s=k.storage().open_new(REGISTRY)
                if failure=='sync':k.sync_fault='file'
                else:k.write_fault=failure; k.write_limit=2
                with self.assertRaises(RegistryFailure):s.append_and_sync(b'public\n',expected_size=0)
                self.assertEqual(retained,k.nodes['file'].data)
                k.sync_fault=None; k.write_fault=None
                with self.assertRaises(RegistryFailure):s.append_and_sync(b'again\n',expected_size=0)
                s.close(); self.assertEqual(retained,k.nodes['file'].data)

    def test_creation_sync_failure_retains_exclusive_created_file(self):
        for target in ('file','registry'):
            k=Kernel(); k.sync_fault=target
            with k.install():
                with self.assertRaises(RegistryFailure):k.storage().open_new(REGISTRY)
                self.assertEqual(b'',k.nodes['file'].data); self.assertEqual({},k.handles)
                k.sync_fault=None
                with self.assertRaises(RegistryFailure):k.storage().open_new(REGISTRY)

    def test_existing_readonly_bounds_eof_wrong_size_and_reentry(self):
        for fault in ('readonly','bound','eof','size','reentry','close-reentry'):
            k=Kernel()
            with k.install():
                s=k.storage().open_new(REGISTRY); s.append_and_sync(b'public\n',expected_size=0)
                if fault=='readonly':s.close(); s=k.storage().open_existing(REGISTRY)
                if fault=='eof':k.os.pread=lambda *args:b''
                if fault in ('reentry','close-reentry'):
                    def hook():
                        try:s.close() if fault=='close-reentry' else s.read_bounded(MAX_LOG)
                        except RegistryFailure:pass
                    k.hook=hook
                with self.assertRaises(RegistryFailure):
                    if fault in ('bound','eof'):s.read_bounded(6 if fault=='bound' else MAX_LOG)
                    else:s.append_and_sync(b'next\n',expected_size=0 if fault=='size' else 7)
                s.close(); self.assertEqual({},k.handles)

    def test_close_uncertainty_attempts_all_handles_and_copy_is_denied(self):
        k=Kernel()
        with k.install():
            s=k.storage().open_new(REGISTRY)
            for f in (copy.copy,copy.deepcopy,pickle.dumps):
                with self.assertRaises(TypeError):f(s)
            k.close_fault='file'
            with self.assertRaises(RegistryFailure):s.close()
            self.assertEqual({},k.handles); self.assertIn('file',k.nodes)
            with self.assertRaises(RegistryFailure):s.read_bounded(MAX_LOG)

    def test_fstatfs_abi_probe_allowlist_failures_and_readonly_mount(self):
        class Call:
            def __init__(self,magic,flags=0,code=0):self.magic,self.flags,self.code=magic,flags,code
            def __call__(self,fd,pointer):
                node=ctypes.cast(pointer,ctypes.POINTER(fs._StatFs64)).contents
                node.f_type=self.magic; node.f_flags=self.flags; return self.code
        self.assertEqual(120,ctypes.sizeof(fs._StatFs64))
        for magic,flags,code,accept in [(0xEF53,0,0,True),(0x58465342,0,0,True),(0x6969,0,0,False),
              (0x01021994,0,0,False),(0x794c7630,0,0,False),(0xEF53,1,0,False),(0xEF53,0,-1,False)]:
            libc=SimpleNamespace(gnu_get_libc_version=lambda:b'public',fstatfs=Call(magic,flags,code))
            with patch.object(fs,'_platform_guard',lambda:None),patch.object(fs.ctypes,'CDLL',return_value=libc):
                if accept:self.assertEqual(magic,fs._disk_filesystem(3))
                else:
                    with self.assertRaisesRegex(RegistryFailure,'^REGISTRY_LOCAL_DISK_FILESYSTEM_UNVERIFIED$'):fs._disk_filesystem(3)
        with patch.object(fs,'_platform_guard',lambda:None),patch.object(fs.ctypes,'CDLL',return_value=SimpleNamespace()):
            with self.assertRaises(RegistryFailure):fs._disk_filesystem(3)


if __name__=='__main__':unittest.main(verbosity=2)
