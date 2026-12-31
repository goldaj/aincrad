"""Frozen exact-object snapshot parity witness; NOT a complete Git clone or live exclusions."""
import argparse,hashlib,json,os,pathlib,re,subprocess,time,zipfile,zlib,threading
from snapshot_exclusions import Git,snapshot,load_inventory
from snapshot_batch import BatchTreeGit,guard_repository
from benchmark_snapshot import FrozenBatchGit,FrozenProfileGit,digest_result
P=pathlib.Path
SCHEMA='aincrad.snapshot-forensic/1'; MAX_BYTES=96*1024*1024;MAX_OBJECTS=50000;MAX_OBJECT=64*1024*1024

def verify_object(oid,data):
 if not re.fullmatch('[0-9a-f]{40}',oid):raise ValueError('bad object name')
 if len(data)>MAX_OBJECT:raise ValueError('Object limit')
 if hashlib.sha1(data).hexdigest()!=oid:raise ValueError('object SHA mismatch')
 m=re.fullmatch(rb'(commit|tree|blob) ([0-9]+)',data.split(b'\0',1)[0])
 if not m or int(m[2])!=len(data.split(b'\0',1)[1]):raise ValueError('bad object frame')
 return m[1].decode()

def capture(repo,remote,inventory,summary,out):
 if out.exists():raise ValueError('bundle destination already exists')
 t=time.perf_counter();deadline=t+30
 class BoundedGit(Git):
  def run(self,*a,data=None):
   left=deadline-time.perf_counter()
   if left<=0:raise ValueError('capture deadline exceeded')
   env=os.environ.copy();env['GIT_NO_REPLACE_OBJECTS']='1';env['GIT_NO_LAZY_FETCH']='1';env['GIT_OPTIONAL_LOCKS']='0'
   p=subprocess.run(['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',self.repo,*a],input=data,capture_output=True,env=env,timeout=min(left,10))
   if p.returncode:raise ValueError('capture git command failed: '+a[0])
   return p.stdout
 guard_repository(repo);live=BoundedGit(repo,remote);head=live.heads()
 if live.run('for-each-ref','--format=%(refname)','refs/replace').strip():raise ValueError('replace refs present; original parity unproved')
 objects={};bytes0=0
 # Reader hook records all exact object contents actually consulted; no traversal of unrelated assets or ancestry.
 with FrozenBatchGit(repo,remote,head) as g:
  left=deadline-time.perf_counter()
  if left<=0:raise ValueError('capture deadline exceeded')
  g.reader.timer.cancel();g.reader.timer=threading.Timer(left,g.reader._timeout);g.reader.timer.daemon=True;g.reader.timer.start()
  old=g.reader.get
  def store(oid,kind):
   nonlocal bytes0
   with g.reader.lock:
    if time.perf_counter()>deadline:raise ValueError('capture deadline exceeded')
    raw=old(oid,kind)
    if oid not in objects:
     data=kind.encode()+b' '+str(len(raw)).encode()+b'\0'+raw;verify_object(oid,data);bytes0+=len(data)
     if bytes0>MAX_BYTES or len(objects)>=MAX_OBJECTS:raise ValueError('forensic capture bound exceeded')
     objects[oid]=zlib.compress(data,1)
    return raw
  g.reader.get=store
  result=snapshot(g,inventory,summary);stats=g.stats()
  # confirm capture all exact commit pins / no potential absent ancestry requirement hidden.
  for pin in set(head[1].values())|{summary['source_commit']}:
   if pin not in objects:g.reader.get(pin,'commit')
 after=live.heads();elapsed=time.perf_counter()-t
 meta={'schema':SCHEMA,'not_live':True,'explicitly_incomplete_object_store':True,'heads_sha256':head[0],'heads':head[1],'heads_after_sha256':after[0],'live_refs_drifted':head!=after,'inventory':sorted(inventory),'inventory_summary':summary,'result_sha256':digest_result(result),'object_count':len(objects),'object_uncompressed_bytes':bytes0,'capture_seconds':elapsed,'stats':stats}
 with zipfile.ZipFile(out,'x',zipfile.ZIP_STORED) as z:
  z.writestr('manifest.json',json.dumps(meta,sort_keys=True));
  for oid,b in sorted(objects.items()):z.writestr('objects/'+oid,b)
 return meta

def restore(bundle,dest):
 # Preflight entire bundle and raw object hashes before creating destination.
 if dest.exists():raise ValueError('destination already exists')
 with zipfile.ZipFile(bundle)as z:
  names=z.namelist()
  if len(names)!=len(set(names)) or 'manifest.json' not in names or len(names)>MAX_OBJECTS+1:raise ValueError('invalid bundle inventory')
  if z.getinfo('manifest.json').file_size>8*1024*1024:raise ValueError('manifest exceeds bound')
  meta=json.loads(z.read('manifest.json'))
  if meta.get('schema')!=SCHEMA or meta.get('not_live') is not True or meta.get('explicitly_incomplete_object_store') is not True:raise ValueError('invalid forensic schema')
  if len(names)-1 != meta['object_count'] or meta['object_count']>MAX_OBJECTS:raise ValueError('object count mismatch')
  entries={};total=0
  for name in names:
   if name=='manifest.json':continue
   if not re.fullmatch(r'objects/[0-9a-f]{40}',name):raise ValueError('unsafe package path')
   oid=name.split('/')[-1]
   if z.getinfo(name).file_size>MAX_OBJECT+1024*1024:raise ValueError('compressed object too large')
   compressed=z.read(name);dec=zlib.decompressobj();raw=dec.decompress(compressed,MAX_OBJECT+1)
   if not dec.eof or dec.unused_data or dec.unconsumed_tail:raise ValueError('invalid/bounded compressed object')
   kind=verify_object(oid,raw);total+=len(raw)
   if total>MAX_BYTES:raise ValueError('bundle raw bytes limit')
   entries[oid]=(kind,compressed)
 if total!=meta['object_uncompressed_bytes']:raise ValueError('bundle raw bytes mismatch')
 refrows=[pin+'\t'+ref for ref,pin in meta['heads'].items()]
 if hashlib.sha256(('\n'.join(sorted(refrows))+'\n').encode()).hexdigest()!=meta['heads_sha256']:raise ValueError('heads evidence mismatch')
 for ref,pin in meta['heads'].items():
  if not ref.startswith('refs/heads/') or pin not in entries or entries[pin][0]!='commit' or subprocess.run(['git','check-ref-format',ref],capture_output=True).returncode:raise ValueError('unsafe or missing ref')
 subprocess.run(['git','init','--bare',str(dest)],check=True,capture_output=True)
 for oid,(kind,b)in entries.items():
  p=dest/'objects'/oid[:2]/oid[2:];p.parent.mkdir(exist_ok=True);p.write_bytes(b)
 commands=''.join('create '+r+' '+p+'\n'for r,p in sorted(meta['heads'].items()))
 subprocess.run(['git','-C',str(dest),'update-ref','--stdin'],input=commands.encode(),check=True,capture_output=True)
 subprocess.run(['git','-C',str(dest),'symbolic-ref','HEAD','refs/heads/main'],check=True,capture_output=True)
 # Deliberately incomplete isolated forensic witness, no remote URL or object fetching.
 return meta

def replay(bundle,dest):
 meta=restore(bundle,dest);head=(meta['heads_sha256'],dict(sorted(meta['heads'].items(),key=lambda x:(x[1],x[0]))));inventory=set(meta['inventory']);summary=meta['inventory_summary'];answers=[]
 for kind in ('original','batch'):
  g=FrozenProfileGit(dest,str(dest),head) if kind=='original'else FrozenBatchGit(dest,str(dest),head);t=time.perf_counter()
  try:
   res=snapshot(g,inventory,summary);answers.append({'kind':kind,'seconds':time.perf_counter()-t,'result_sha256':digest_result(res),'stats':g.stats()})
  finally:
   if isinstance(g,BatchTreeGit):g.close()
 if not all(x['result_sha256']==meta['result_sha256']for x in answers):raise ValueError('forensic parity mismatch')
 return {'schema':SCHEMA,'not_live':True,'same_frozen_heads':head[0],'head_count':len(head[1]),'object_count':meta['object_count'],'capture_seconds':meta['capture_seconds'],'live_refs_drifted_during_capture':meta['live_refs_drifted'],'result_sha256':meta['result_sha256'],'replay':answers}

def main():
 a=argparse.ArgumentParser(description=__doc__);sub=a.add_subparsers(dest='op',required=True);c=sub.add_parser('capture');c.add_argument('--repo',type=P,required=True);c.add_argument('--remote',default='origin');c.add_argument('--inventory-csv',type=P,required=True);c.add_argument('--inventory-summary',type=P,required=True);c.add_argument('--out',type=P,required=True);r=sub.add_parser('replay');r.add_argument('--bundle',type=P,required=True);r.add_argument('--bare',type=P,required=True);r.add_argument('--out',type=P,required=True);x=a.parse_args()
 if x.op=='capture':
  inv,s=load_inventory(x.inventory_csv,x.inventory_summary);m=capture(x.repo,x.remote,inv,s,x.out);print(json.dumps({k:m[k]for k in ('heads_sha256','object_count','object_uncompressed_bytes','capture_seconds','live_refs_drifted','result_sha256')},indent=2))
 else:
  result=replay(x.bundle,x.bare);x.out.write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
