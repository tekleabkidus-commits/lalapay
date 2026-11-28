"""Explicit Linux/glibc x86_64 local-filesystem registry adapter; never selected by default."""
import ctypes
import os
import platform
import stat
import sys
import threading

from registry_records import MAX_LOG, MAX_RECORD, RegistryFailure, _hex, _integer, _path


class _StatFs64(ctypes.Structure):
    # Linux/glibc x86_64 ABI only. Other ABIs fail before calling libc.
    _fields_ = [('f_type',ctypes.c_int64),('f_bsize',ctypes.c_int64),('f_blocks',ctypes.c_uint64),
        ('f_bfree',ctypes.c_uint64),('f_bavail',ctypes.c_uint64),('f_files',ctypes.c_uint64),('f_ffree',ctypes.c_uint64),
        ('f_fsid',ctypes.c_int32*2),('f_namelen',ctypes.c_int64),('f_frsize',ctypes.c_int64),
        ('f_flags',ctypes.c_int64),('f_spare',ctypes.c_int64*4)]


def _platform_guard():
    if (sys.platform!='linux' or platform.machine()!='x86_64' or ctypes.sizeof(ctypes.c_long)!=8
            or ctypes.sizeof(_StatFs64)!=120 or not all(hasattr(os,name) for name in
                ('O_NOFOLLOW','O_DIRECTORY','O_CLOEXEC','O_NONBLOCK','geteuid','pread'))):
        raise RegistryFailure('REGISTRY_LINUX_ADAPTER_UNAVAILABLE')


def _disk_filesystem(fd):
    _platform_guard()
    try:
        libc = ctypes.CDLL(None,use_errno=True)
        # Restrict the declared struct layout to glibc rather than guessing musl/other ABIs.
        getattr(libc,'gnu_get_libc_version')
        call = libc.fstatfs
        call.argtypes,call.restype = [ctypes.c_int,ctypes.POINTER(_StatFs64)],ctypes.c_int
        result = _StatFs64()
        if call(fd,ctypes.byref(result))!=0: raise RegistryFailure('REGISTRY_FILESYSTEM_PROBE_FAILED')
        # EXT2/3/4 share the first magic; this does not claim a specific ext version.
        if result.f_type not in (0xEF53,0x58465342) or result.f_flags & 1:
            raise RegistryFailure('REGISTRY_FILESYSTEM_UNSUPPORTED')
        return result.f_type
    except Exception:
        raise RegistryFailure('REGISTRY_LOCAL_DISK_FILESYSTEM_UNVERIFIED') from None


def _identity(node):
    return (node.st_dev,node.st_ino,node.st_uid,node.st_mode,node.st_nlink)


class LinuxRegistryStorage:
    """Configuration only; open_new/open_existing explicitly perform public metadata I/O.

    Eligibility is limited to Linux/glibc x86_64 on writable EXT-family/XFS,
    protected pre-existing ancestors and a caller-owned0700 final directory.
    API acknowledgment is not qualified hardware/crash/host durability.
    """
    def __init__(self,directory,*,owner_uid):
        self._directory,self._owner_uid = directory,owner_uid

    def open_new(self,registry_id):
        return _LinuxSession(self._directory,self._owner_uid,registry_id,True)

    def open_existing(self,registry_id):
        return _LinuxSession(self._directory,self._owner_uid,registry_id,False)


class _LinuxSession:
    def __init__(self,directory,owner_uid,registry_id,create):
        self._fd = None; self._directories = []; self._links = []
        self._failed = False; self._lock = threading.RLock(); self._busy = False
        _platform_guard()
        if not _path(directory) or not _integer(owner_uid,0,2**32-1) or not _hex(registry_id,32) or os.geteuid()!=owner_uid:
            raise RegistryFailure('REGISTRY_DIRECTORY_OR_OWNER_INVALID')
        self.registry_id,self.created_new = registry_id,create
        self._owner_uid,self._creator_pid = owner_uid,os.getpid()
        self._name = 'registry-'+registry_id+'.jsonl'
        self._size = 0
        try:
            import fcntl
            self._fcntl = fcntl
            flags = os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC
            current = os.open('/',flags)
            self._directories.append(current)
            root_node = os.fstat(current)
            self._check_directory(root_node,False)
            self._ancestor_root_identity = _identity(root_node)
            parts = directory.split('/')[1:]
            for i,part in enumerate(parts):
                child = os.open(part,flags,dir_fd=current)
                self._directories.append(child)
                node = os.fstat(child)
                self._check_directory(node,i==len(parts)-1)
                self._links.append((current,part,child,_identity(node)))
                current = child
            self._root_fd = current
            self._filesystem = _disk_filesystem(current)
            flags = os.O_NOFOLLOW|os.O_CLOEXEC|(os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_APPEND if create else os.O_RDONLY|os.O_NONBLOCK)
            self._fd = os.open(self._name,flags,0o600,dir_fd=current)
            node = os.fstat(self._fd)
            if (not stat.S_ISREG(node.st_mode) or node.st_uid!=owner_uid or stat.S_IMODE(node.st_mode)!=0o600
                    or node.st_nlink!=1 or node.st_size>MAX_LOG or create and node.st_size!=0):
                raise RegistryFailure('REGISTRY_FILE_IDENTITY_INVALID')
            # A regular file can be a mount point on a different filesystem.
            # Probe its own descriptor; parent eligibility is insufficient.
            self._file_filesystem = _disk_filesystem(self._fd)
            if node.st_dev!=os.fstat(current).st_dev or self._file_filesystem!=self._filesystem:
                raise RegistryFailure('REGISTRY_FILE_FILESYSTEM_OR_DEVICE_MISMATCH')
            fcntl.flock(self._fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            self._file_identity = _identity(node); self._size = node.st_size
            self._check()
            if create:
                os.fsync(self._fd)
                os.fsync(self._root_fd)
                self._check()
        except Exception:
            self._failed = True
            try: self.close()
            except Exception: pass
            # Keep every created/uncertain file; no unlink, rename or truncation.
            raise RegistryFailure('REGISTRY_OPEN_OR_OWNERSHIP_UNCERTAIN') from None

    def _check_directory(self,node,final):
        if (not stat.S_ISDIR(node.st_mode) or node.st_uid not in (0,self._owner_uid) or stat.S_IMODE(node.st_mode)&0o022
                or final and (node.st_uid!=self._owner_uid or stat.S_IMODE(node.st_mode)!=0o700)):
            raise RegistryFailure('REGISTRY_ANCESTOR_CUSTODY_INVALID')

    def _check(self):
        if self._failed or self._fd is None or os.getpid()!=self._creator_pid or os.geteuid()!=self._owner_uid:
            raise RegistryFailure('REGISTRY_SESSION_DISABLED_OR_INHERITED')
        if _identity(os.fstat(self._directories[0]))!=self._ancestor_root_identity:
            raise RegistryFailure('REGISTRY_ROOT_ANCESTOR_CHANGED')
        for parent,name,child,identity in self._links:
            live,linked = os.fstat(child),os.stat(name,dir_fd=parent,follow_symlinks=False)
            if _identity(live)!=identity or _identity(linked)!=identity:
                raise RegistryFailure('REGISTRY_DIRECTORY_REPLACED')
        node,linked = os.fstat(self._fd),os.stat(self._name,dir_fd=self._root_fd,follow_symlinks=False)
        if (_identity(node)!=self._file_identity or _identity(linked)!=self._file_identity or node.st_size!=self._size
                or linked.st_size!=self._size or not stat.S_ISREG(node.st_mode) or node.st_nlink!=1):
            raise RegistryFailure('REGISTRY_FILE_REPLACED_OR_CHANGED')

    def _operation(self,action):
        with self._lock:
            if self._busy:
                self._failed = True
                raise RegistryFailure('REGISTRY_STORAGE_REENTRY_DENIED')
            self._busy = True
            try:
                self._check(); value=action(); self._check(); return value
            except Exception:
                self._failed = True
                raise RegistryFailure('REGISTRY_STORAGE_FAILED_OR_UNCERTAIN') from None
            finally: self._busy = False

    def read_bounded(self,maximum):
        def action():
            if not _integer(maximum,0,MAX_LOG) or self._size>maximum: raise RegistryFailure('REGISTRY_READ_BOUND')
            result = bytearray(); offset=0
            while offset<self._size:
                chunk = os.pread(self._fd,min(65536,self._size-offset),offset)
                if not chunk: raise RegistryFailure('REGISTRY_UNEXPECTED_EOF')
                result.extend(chunk); offset+=len(chunk)
            return bytes(result)
        return self._operation(action)

    def append_and_sync(self,line,*,expected_size):
        def action():
            if (not self.created_new or type(line) is not bytes or not 0<len(line)<=MAX_RECORD or not line.endswith(b'\n')
                    or not _integer(expected_size,0,MAX_LOG) or expected_size!=self._size or self._size+len(line)>MAX_LOG):
                raise RegistryFailure('REGISTRY_APPEND_INVALID_OR_RECOVERY_READ_ONLY')
            offset=0
            while offset<len(line):
                written=os.write(self._fd,line[offset:])
                if written<=0: raise RegistryFailure('REGISTRY_SHORT_WRITE')
                offset+=written
            os.fsync(self._fd)
            self._size+=len(line)
        return self._operation(action)

    def close(self):
        with self._lock:
            if self._busy:
                self._failed=True
                raise RegistryFailure('REGISTRY_STORAGE_REENTRY_DENIED')
            self._failed=True; uncertain=False
            handles=([self._fd] if self._fd is not None else [])+list(reversed(self._directories))
            self._fd=None; self._directories=[]
            # close releases the advisory lease; it does not clear recorded run ownership.
            for fd in handles:
                try: os.close(fd)
                except OSError: uncertain=True
            if uncertain: raise RegistryFailure('REGISTRY_STORAGE_CLOSE_UNCERTAIN')

    def __reduce__(self):
        raise TypeError('Registry filesystem sessions cannot be copied or serialized.')
