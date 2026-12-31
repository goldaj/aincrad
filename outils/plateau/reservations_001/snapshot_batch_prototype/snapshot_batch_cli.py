"""Explicit opt-in read-only batch exclusions; no implicit fallback or reservation."""
import argparse,ctypes,errno,json,os,pathlib,sys,tempfile,shutil,time
from snapshot_exclusions import load_inventory,snapshot,write_out
from snapshot_batch import BatchTreeGit
P=pathlib.Path

def rename_noreplace(source,target):
 # Windows os.rename fails if target exists. Linux renameat2 with
 # RENAME_NOREPLACE prevents an empty directory racing the existence check.
 # No unsafe generic POSIX fallback; unsupported platforms fail closed.
 if os.name=='nt':os.rename(source,target);return
 if sys.platform.startswith('linux'):
  libc=ctypes.CDLL(None,use_errno=True)
  renameat2=getattr(libc,'renameat2',None)
  if renameat2 is None:raise ValueError('atomic no-replace rename unavailable')
  renameat2.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint];renameat2.restype=ctypes.c_int
  if renameat2(-100,os.fsencode(source),-100,os.fsencode(target),1)!=0:
   error=ctypes.get_errno()
   if error==errno.EEXIST:raise FileExistsError(error,'destination appeared during atomic publication',str(target))
   raise OSError(error,os.strerror(error),str(target))
  return
 raise ValueError('atomic no-replace publication unsupported on this platform')

def run(g,inventory,summary,out):
 out=out.resolve();parent=out.parent
 if out.exists():raise ValueError('destination already exists')
 if not parent.is_dir():raise ValueError('destination parent must exist')
 t=time.perf_counter();i,b,r=snapshot(g,inventory,summary)
 # The old policy and result are untouched. Stage output in a fresh sibling,
 # then require the live heads digest still matches before publication.
 staging=P(tempfile.mkdtemp(prefix='.snapshot-batch-',dir=parent));payload=staging/'result'
 try:
  write_out(payload,i,b,r)
  digest,refs=g.heads()
  if digest!=r['refs_sha256'] or refs.get('refs/heads/main')!=r['main_pin'] or refs.get('refs/heads/dot/interieurs001-reservations')!=r['registry_pin']:raise ValueError('refs advanced during staging; no snapshot published')
  if out.exists():raise ValueError('destination appeared during staging')
  rename_noreplace(payload,out)
 finally:
  # Only this invocation's fresh staging sibling is removed.
  shutil.rmtree(staging)
 return {'schema':'aincrad.snapshot-batch-run/1','mode':'explicit-batch-opt-in','elapsed_seconds':time.perf_counter()-t,'refs_sha256':r['refs_sha256'],'main_pin':r['main_pin'],'registry_pin':r['registry_pin'],'inventory_count':r['inventory_count'],'blocked_count':r['blocked_count'],'stats':g.stats(),'out':str(out)}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=P,required=True);p.add_argument('--remote',default='origin');p.add_argument('--inventory-csv',type=P,required=True);p.add_argument('--inventory-summary',type=P,required=True);p.add_argument('--out',type=P,required=True);a=p.parse_args()
 inv,s=load_inventory(a.inventory_csv,a.inventory_summary)
 with BatchTreeGit(a.repo,a.remote) as g:r=run(g,inv,s,a.out)
 print(json.dumps(r,indent=2))
if __name__=='__main__':main()
