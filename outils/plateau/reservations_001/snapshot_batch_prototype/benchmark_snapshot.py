"""Read-only benchmark of original snapshot and batch-tree prototype.

For historical comparison: capture exact heads once, require every commit
present locally, run both on identical pins. Frozen heads are ONLY a benchmark
witness; no reservation/exclusion output is exported. Live before/after drift
reported. Production adapter invokes unchanged snapshot with live heads.
"""
import argparse,hashlib,json,pathlib,statistics,threading,time
from snapshot_exclusions import Git,snapshot,load_inventory,REF
from snapshot_batch import BatchTreeGit
P=pathlib.Path
class ProfileGit(Git):
 def __init__(self,repo,remote="origin"):
  super().__init__(repo,remote);self.counts={};self.seconds={};self.lock=threading.Lock()
 def run(self,*a,data=None):
  t=time.perf_counter()
  try:return super().run(*a,data=data)
  finally:
   with self.lock:
    self.counts[a[0]]=self.counts.get(a[0],0)+1;self.seconds[a[0]]=self.seconds.get(a[0],0)+time.perf_counter()-t
 def stats(self):return {"subprocess_counts":dict(self.counts),"subprocess_seconds_sum":dict(self.seconds)}
class FrozenProfileGit(ProfileGit):
 def __init__(self,repo,remote,heads):super().__init__(repo,remote);self.frozen=heads
 def heads(self):return self.frozen[0],dict(self.frozen[1])
class FrozenBatchGit(BatchTreeGit):
 def __init__(self,repo,remote,heads):super().__init__(repo,remote);self.frozen=heads
 def heads(self):return self.frozen[0],dict(self.frozen[1])
def digest_result(r):
 return hashlib.sha256(json.dumps(r,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
def measure(repo,remote,inventory,summary,repeats=3,frozen=False):
    live=Git(repo,remote);t=time.perf_counter();heads=live.heads();head_s=time.perf_counter()-t
    if live.run("for-each-ref","--format=%(refname)","refs/replace").strip():raise ValueError("replace refs present; comparison refused")
    if set(heads[1].values())-live.objects(set(heads[1].values())):raise ValueError("missing exact commits; do not fetch in benchmark")
    results=[];baseline=None
    for i in range(repeats):
        for kind in (("original","batch") if i%2==0 else ("batch","original")):
            g=(FrozenProfileGit(repo,remote,heads) if kind=="original" else FrozenBatchGit(repo,remote,heads))if frozen else (ProfileGit(repo,remote)if kind=="original"else BatchTreeGit(repo,remote))
            t=time.perf_counter()
            try:
                r=snapshot(g,inventory,summary);elapsed=time.perf_counter()-t;h=digest_result(r)
                if baseline is None:baseline=h
                if h!=baseline:raise ValueError("snapshot results differ or live refs changed")
                results.append({"kind":kind,"seconds":elapsed,"result_sha256":h,"stats":g.stats()})
            finally:
                if isinstance(g,BatchTreeGit):g.close()
    t=time.perf_counter();after=live.heads();after_s=time.perf_counter()-t
    summary_out={k:{"median_seconds":statistics.median(x["seconds"]for x in results if x["kind"]==k),"all_seconds":[x["seconds"]for x in results if x["kind"]==k]}for k in ("original","batch")}
    return {"schema":"aincrad.snapshot-batch-benchmark/1","benchmark_only":True,"historical_frozen_pins":frozen,"live_refs_drifted":heads!=after,"head_count":len(heads[1]),"unique_commit_count":len(set(heads[1].values())),"head_digest":heads[0],"head_check_before_s":head_s,"head_check_after_s":after_s,"result_sha256":baseline,"results":results,"summary":summary_out}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin");a.add_argument("--inventory-csv",type=P,required=True);a.add_argument("--inventory-summary",type=P,required=True);a.add_argument("--out",type=P,required=True);a.add_argument("--repeats",type=int,default=3);a.add_argument("--historical-frozen-pins",action="store_true");x=a.parse_args()
 if not 1<=x.repeats<=5:raise ValueError("repeats bounded")
 inv,s=load_inventory(x.inventory_csv,x.inventory_summary);d=measure(x.repo,x.remote,inv,s,x.repeats,x.historical_frozen_pins)
 with x.out.open("x",encoding="utf-8")as f:json.dump(d,f,indent=2);f.write("\n")
 print(json.dumps({k:d[k]for k in ("head_count","unique_commit_count","live_refs_drifted","summary")},indent=2))
if __name__=="__main__":main()
