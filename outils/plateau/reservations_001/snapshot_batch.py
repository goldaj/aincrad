"""Experimental faster read-only adapter for snapshot_exclusions.snapshot.

Exact Git tree/commit reads via one cat-file process and immutable in-process
object cache. Existing snapshot policy, inventory, static checks and live refs
before/after are unchanged. No writes, fetches, durable cache or reservations.
"""
import contextlib,hashlib,os,pathlib,re,subprocess,threading,time
from snapshot_exclusions import Git,FRAG,STATIC,KEY
PIN=re.compile(r"[0-9a-f]{40}")
TYPE=re.compile(rb"(?:commit|tree|blob|tag)")
MAX_OBJECT=64*1024*1024
MAX_CACHE=64*1024*1024
MAX_CACHE_OBJECTS=30000
MAX_PARSED_ENTRIES=200000
def guard_repository(repo):
    """Reject stores/quoting where exact local-only equivalence is not proven.

    Git 2.33 may not honor GIT_NO_LAZY_FETCH, so do not start cat-file at all
    when a partial/promisor marker exists. Reject alternates as uninspected stores.
    Config is effective (including includes and environment overrides).
    """
    env=os.environ.copy();env["GIT_NO_REPLACE_OBJECTS"]="1";env["GIT_OPTIONAL_LOCKS"]="0"
    if "GIT_REPLACE_REF_BASE" in env:
        raise ValueError("custom replacement ref namespace unsupported")
    if env.get("GIT_OBJECT_DIRECTORY") or env.get("GIT_ALTERNATE_OBJECT_DIRECTORIES"):
        raise ValueError("external object stores unsupported")
    def run(*args,allow_missing=False):
        r=subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),*args],capture_output=True,env=env,timeout=10)
        if r.returncode==1 and allow_missing:return None
        if r.returncode:raise ValueError("repository guard failed: "+" ".join(args))
        return r.stdout
    if run("rev-parse","--show-object-format").strip()!=b"sha1":raise ValueError("SHA1 repositories only")
    if run("for-each-ref","--format=%(refname)","refs/replace").strip():raise ValueError("replacement refs unsupported: original parity unproved")
    if run("config","--get-regexp",r"^(extensions\.partialclone|remote\..*\.(promisor|partialclonefilter))$",allow_missing=True) is not None:
        raise ValueError("partial/promisor repository unsupported")
    quote=run("config","--type=bool","--get","core.quotePath",allow_missing=True)
    if quote is not None and quote.strip()!=b"true":raise ValueError("core.quotePath=false unsupported: Unicode evidence parity")
    raw=run("rev-parse","--git-path","objects").rstrip(b"\r\n")
    objects=pathlib.Path(os.fsdecode(raw));objects=objects if objects.is_absolute() else pathlib.Path(repo)/objects
    if not objects.is_dir():raise ValueError("object store not readable")
    if (objects/"info/alternates").exists():raise ValueError("alternate object store unsupported")
    if any((objects/"pack").glob("*.promisor")):raise ValueError("promisor pack unsupported")

class ObjectReader:
    def __init__(self,repo,max_seconds=30):
        if not (0 < max_seconds <= 120):raise ValueError("invalid batch time bound")
        guard_repository(repo)
        self.repo=str(repo);self.cache={};self.parsed={};self.cache_bytes=0;self.parsed_entries=0;self.lock=threading.RLock()
        self.requests=0;self.hits=0;self.bytes_read=0;self.seconds=0
        self.env=os.environ.copy();self.env["GIT_NO_REPLACE_OBJECTS"]="1";self.env["GIT_NO_LAZY_FETCH"]="1";self.env["GIT_OPTIONAL_LOCKS"]="0"
        self.proc=subprocess.Popen(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",self.repo,"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,env=self.env)
        self.closed=False;self.timed_out=threading.Event()
        self._network_active=False
        self._deadline=time.monotonic()+max_seconds
        self.timer=threading.Timer(max_seconds,self._timeout);self.timer.daemon=True;self.timer.start()
    @contextlib.contextmanager
    def network_wait(self):
        """Pause the cumulative scan clock for one synchronous, bounded Git call.

        Exclude all other readers, including cache hits. Join the old timer
        before checking expiry. A stale callback must never kill a new turn.
        """
        with self.lock:
            if self.closed:raise ValueError("object reader closed")
            if self._network_active:raise ValueError("object access during network wait")
            self.timer.cancel()
            self.timer.join()
            start=time.monotonic()
            if self.timed_out.is_set() or start>=self._deadline:
                self._timeout()
                raise ValueError("object scan deadline exceeded")
            self._network_active=True
            try:
                yield
            finally:
                self._network_active=False
                self._deadline+=time.monotonic()-start
                if not self.closed:
                    self.timer=threading.Timer(max(0,self._deadline-time.monotonic()),self._timeout)
                    self.timer.daemon=True
                    self.timer.start()

    def _timeout(self):
        self.timed_out.set()
        try:self.proc.kill()
        except OSError:pass
    def close(self):
        if self.closed:return
        self.closed=True;self.timer.cancel()
        try:self.proc.stdin.close()
        except OSError:pass
        finally:
            try:self.proc.wait(timeout=5)
            except subprocess.TimeoutExpired:self.proc.kill();self.proc.wait(timeout=5)
            self.proc.stdout.close()
    def get(self,oid,expected):
        if not PIN.fullmatch(oid):raise ValueError("invalid exact SHA1 object id")
        with self.lock:
            if self.closed:raise ValueError("object reader closed")
            if self._network_active:raise ValueError("object access during network wait")
            if self.timed_out.is_set():raise ValueError("object scan deadline exceeded")
            if oid in self.cache:
                kind,raw=self.cache[oid];self.hits+=1
                if kind!=expected:raise ValueError("cached object type mismatch")
                return raw
            t=time.perf_counter();self.requests+=1
            try:
                self.proc.stdin.write(oid.encode()+b"\n");self.proc.stdin.flush()
                line=self.proc.stdout.readline(256)
                m=re.fullmatch(rb"([0-9a-f]{40}) (commit|tree|blob|tag) ([0-9]+)\n",line)
                if not m or m[1].decode()!=oid or m[2].decode()!=expected:raise ValueError("missing/exact object type mismatch: "+oid)
                n=int(m[3])
                if n>MAX_OBJECT:raise ValueError("object exceeds diagnostic bound")
                raw=self.proc.stdout.read(n)
                if len(raw)!=n or self.proc.stdout.read(1)!=b"\n":raise ValueError("truncated cat-file response")
                actual=hashlib.sha1(m[2]+b" "+str(n).encode()+b"\0"+raw).hexdigest()
                if actual!=oid:raise ValueError("object content hash mismatch")
            except (OSError,ValueError):
                # A partially consumed batch response cannot be resynchronized.
                # Poison this reader, fail the whole scan; never use partial keys.
                try:self.proc.kill()
                except OSError:pass
                self.close()
                if self.timed_out.is_set():raise ValueError("object scan deadline exceeded")
                raise
            self.bytes_read+=n;self.seconds+=time.perf_counter()-t
            if self.cache_bytes+n<=MAX_CACHE and len(self.cache)<MAX_CACHE_OBJECTS:
                self.cache[oid]=(expected,raw);self.cache_bytes+=n
            return raw
    def root_tree(self,pin):
        raw=self.get(pin,"commit")
        m=re.match(rb"tree ([0-9a-f]{40})\n",raw)
        if not m:raise ValueError("invalid commit root")
        return m[1].decode()
    def tree(self,oid):
        with self.lock:
            if oid in self.parsed:
                self.hits+=1;return self.parsed[oid]
            raw=self.get(oid,"tree");i=0;entries={}
            while i<len(raw):
                a=raw.find(b" ",i);b=raw.find(b"\0",a+1)
                if a<0 or b<0 or b+21>len(raw):raise ValueError("invalid raw tree")
                mode=raw[i:a];name=raw[a+1:b];value=raw[b+1:b+21].hex()
                if mode not in (b"40000",b"040000",b"100644",b"100755",b"120000",b"160000") or not name or b"/" in name or name in entries:raise ValueError("invalid tree entry")
                entries[name]=(mode,value);i=b+21
            # Return immutable tuples; parsed cache only for content-addressed raw cached tree.
            result=tuple(entries.items())
            if oid in self.cache and self.parsed_entries+len(result)<=MAX_PARSED_ENTRIES:
                self.parsed[oid]=result;self.parsed_entries+=len(result)
            return result
    def path(self,pin,path,missing_ok=False):
        if not path or path.startswith("/") or any(x in (".","..","")for x in path.split("/")):raise ValueError("invalid relative tree path")
        tree=self.root_tree(pin);parts=path.encode("utf-8").split(b"/")
        for i,name in enumerate(parts):
            found=dict(self.tree(tree)).get(name)
            if found is None:
                if missing_ok:return None
                raise ValueError("missing exact path: "+path)
            mode,value=found
            if i==len(parts)-1:return found
            if mode not in (b"40000",b"040000"):raise ValueError("non-tree path ancestor; fail closed")
            tree=value
        raise AssertionError("unreachable")
    def fragments(self,pin):
        path=self.path(pin,FRAG,missing_ok=True)
        if path is None:return set()
        mode,oid=path
        if mode not in (b"40000",b"040000"):raise ValueError("non-tree fragment root; fail closed")
        keys=set()
        # Existing ls-tree -r --name-only with regex directly under FRAG:
        # only matching direct non-tree entries can match. To keep failure
        # semantics conservative, recursively validate nested tree objects too.
        stack=[(oid,True)]
        while stack:
            t,direct=stack.pop()
            for name,(m,child) in self.tree(t):
                if m in (b"40000",b"040000"):stack.append((child,False));continue
                if not direct:continue
                try:s=name.decode("ascii")
                except UnicodeDecodeError:continue
                if s.endswith(".json") and KEY.fullmatch(s[:-5]):keys.add(s[:-5])
        return keys
class BatchTreeGit(Git):
    def __init__(self,repo,remote="origin"):
        super().__init__(repo,remote);self.reader=ObjectReader(repo);self.command_counts={};self.command_seconds={};self.metrics_lock=threading.Lock()
    def close(self):self.reader.close()
    def __enter__(self):return self
    def __exit__(self,*_):self.close()
    def run(self,*a,data=None):
        # Only the existing static path rev-parse calls get the batch shortcut.
        if len(a)==2 and a[0]=="rev-parse" and ":" in a[1]:
            pin,path=a[1].split(":",1)
            if PIN.fullmatch(pin) and path in STATIC:
                return self.reader.path(pin,path)[1].encode()+b"\n"
        t=time.perf_counter()
        env=os.environ.copy();env["GIT_NO_REPLACE_OBJECTS"]="1";env["GIT_NO_LAZY_FETCH"]="1";env["GIT_OPTIONAL_LOCKS"]="0"
        p=subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",self.repo,*a],input=data,capture_output=True,env=env,timeout=30)
        with self.metrics_lock:
            self.command_counts[a[0]]=self.command_counts.get(a[0],0)+1;self.command_seconds[a[0]]=self.command_seconds.get(a[0],0)+time.perf_counter()-t
        if p.returncode:raise ValueError("git failed: "+" ".join(a)+" "+p.stderr.decode(errors="replace")[:400])
        return p.stdout
    def fragments(self,pin):return self.reader.fragments(pin)
    def file(self,pin,path):
        mode,oid=self.reader.path(pin,path)
        if mode not in (b"100644",b"100755"):raise ValueError("nonregular snapshot file; fail closed")
        return self.reader.get(oid,"blob")
    def stats(self):
        r=self.reader
        return {"subprocess_counts":dict(self.command_counts),"subprocess_seconds_sum":dict(self.command_seconds),"batch_processes":1,"batch_object_reads":r.requests,"batch_cache_hits":r.hits,"batch_bytes_read":r.bytes_read,"batch_cache_bytes":r.cache_bytes,"batch_parsed_entries":r.parsed_entries,"batch_read_seconds_sum":r.seconds}
