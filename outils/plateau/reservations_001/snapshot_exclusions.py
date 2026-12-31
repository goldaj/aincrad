"""Read-only inventory and exclusion snapshot of exact Git heads.

Cité du Départ only: 19,745 stable anonymous origins. No reservation or push.
Requires all inspected git objects present locally; fails closed if stale/missing.
"""
import argparse, csv, hashlib, json, pathlib, re, subprocess, concurrent.futures
P=pathlib.Path
KEY=re.compile(r"(?:e[0-9]{5}|[rl][0-9]{4})")
REF="refs/heads/dot/interieurs001-reservations"
REG="reservations.json"
FRAG="jeu/monde/interieurs_001_additions"
ORIGINS="5bbb4478d48fd9120c6e3ec7c278a45e414aeb840386d5567192acb979c72ae2"
BASE_SCOPE=19745
BASE_EXCLUSIONS={"E03937":"horloger","E04059":"boulanger","E04267":"drapier","E04633":"potier","E04679":"libraire","E04478":"primeur","E04761":"cuivres","E04864":"epices"}
STATIC=("docs/cartes/001-v2/donnees/implantations.csv","jeu/monde/bati.bin","jeu/monde/bati.json","outils/plateau/rives_baties.csv","outils/plateau/logettes.csv","outils/plateau/bati_plan.py","outils/plateau/bati_maisons.py","outils/plateau/bati_rues.py","outils/plateau/bati_logettes.py","outils/plateau/fenetres_logis.py")
def sha(b):return hashlib.sha256(b).hexdigest()
class Git:
 def __init__(self,repo,remote="origin"):self.repo=str(repo);self.remote=remote
 def run(self,*a,data=None):
  p=subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",self.repo,*a],input=data,capture_output=True)
  if p.returncode:raise ValueError("git failed: "+" ".join(a)+" "+p.stderr.decode(errors="replace")[:400])
  return p.stdout
 def heads(self):
  lines=sorted(self.run("ls-remote","--heads",self.remote).decode().splitlines());return sha(("\n".join(lines)+"\n").encode()),{r:p for p,r in (x.split()for x in lines)}
 def file(self,pin,path):return self.run("show",pin+":"+path)
 def fragments(self,pin):
  paths=self.run("ls-tree","-r","--name-only",pin,"--",FRAG).decode().splitlines()
  return {m.group(1)for x in paths if (m:=re.fullmatch(re.escape(FRAG)+r"/((?:e\d{5}|[rl]\d{4}))\.json",x))}
 def objects(self,pins):
  result=self.run("cat-file","--batch-check=%(objectname) %(objecttype)",data=("".join(p+"\n"for p in sorted(pins))).encode()).decode().splitlines()
  return {x.split()[0]for x in result if x.endswith(" commit")}
def load_inventory(csv_file,summary_file,expected_scope=BASE_SCOPE,expected_digest=ORIGINS,excluded=BASE_EXCLUSIONS):
 s=json.loads(summary_file.read_bytes());raw=csv_file.read_bytes()
 if sha(raw)!=s.get("inventory_sha256") or s.get("baseline_origins_sha256")!=expected_digest or s.get("scope_candidates")!=expected_scope or s.get("existing_exclusions")!=excluded:raise ValueError("inventory summary/source mismatch")
 with csv_file.open(encoding="utf-8-sig",newline="") as stream:rows=list(csv.DictReader(stream))
 origins=[r["origin"]for r in rows]
 if len(origins)!=len(set(origins)) or not all(KEY.fullmatch(x.lower()) and x==x.upper()for x in origins) or not set(excluded)<=set(origins):raise ValueError("invalid or duplicate origin")
 scoped=sorted((x for x in origins if x not in excluded),key=lambda x:("ERL".index(x[0]),int(x[1:])))
 if len(scoped)!=expected_scope or sha("".join(x+"\n"for x in scoped).encode())!=expected_digest:raise ValueError("baseline changed")
 # Do not trust stale CSV status; current main and registry decide whether blocked.
 return {x.lower()for x in scoped},s
def snapshot(g,inventory,summary,strict_geometry=True):
 digest,refs=g.heads();main=refs.get("refs/heads/main");reg=refs.get(REF)
 if not main or not reg:raise ValueError("main or active registry absent")
 # Branch trees are read, not only names. No network object fetch or huge checkout.
 selected={r:p for r,p in refs.items() if r!=REF}
 pinned=set(selected.values())|{reg,summary["source_commit"]}
 missing=pinned-g.objects(pinned)
 if missing:raise ValueError("missing exact commits, fetch authorized refs first: "+str(sorted(missing)))
 if strict_geometry:
  for path in STATIC:
   if g.run("rev-parse",summary["source_commit"]+":"+path)!=g.run("rev-parse",main+":"+path):raise ValueError("baseline geometry source changed; re-audit inventory: "+path)
 registry=json.loads(g.file(reg,REG));entries=registry.get("entries")
 if registry.get("schema")!="aincrad.reservations/1" or not isinstance(entries,dict):raise ValueError("invalid registry schema")
 if any(k not in inventory or v.get("status")not in ("reserved","candidate","known_candidate","merged","released")for k,v in entries.items()):raise ValueError("registry outside Cité scope or invalid status")
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex: trees=dict(zip(sorted(set(selected.values())),ex.map(g.fragments,sorted(set(selected.values())))))
 main_keys=trees[main].copy()
 for path in ("jeu/monde/interieurs_001.json","jeu/monde/interieurs_001_adresses.json"):
  a=json.loads(g.file(main,path));main_keys|={k for k in a["lieux"] if KEY.fullmatch(k)}
 if main_keys-inventory:raise ValueError("new ordinary main keys outside approved scope: "+str(sorted(main_keys-inventory)))
 named=set(); branch_keys=set(); by_key={}
 for ref,pin in selected.items():
  if ref=="refs/heads/main":continue
  found=trees[pin]
  branch_keys|=found
  for k in found-main_keys:by_key.setdefault(k,[]).append([ref,pin])
  if ref.startswith("refs/heads/dot/interieurs001"):
   for k in re.findall(r"(?<![a-z0-9])(?:e[0-9]{5}|[rl][0-9]{4})(?![a-z0-9])",ref.lower()):named.add(k)
 registry_block={k for k,v in entries.items()if v["status"]!="released"}
 blocked=(main_keys|branch_keys|registry_block|named)&inventory
 # Risk: unexpected branch names/keys outside scope remain recorded but never become inventory.
 unregistered=(branch_keys|named)-set(entries)-main_keys
 digest2,refs2=g.heads()
 if digest2!=digest or refs2!=refs:raise ValueError("refs advanced during snapshot; retry complete scan")
 return sorted(inventory),sorted(blocked),{"schema":"aincrad.reservation-exclusions/1","main_pin":main,"registry_pin":reg,"refs_sha256":digest,"inventory_source_commit":summary["source_commit"],"inventory_sha256":summary["inventory_sha256"],"inventory_count":len(inventory),"blocked_count":len(blocked),"published_blocked_keys":sorted((main_keys|branch_keys|named)&inventory),"main_count":len(main_keys),"registry_entries":len(entries),"published_outside_main":len((branch_keys-main_keys)&inventory),"named_refs_keys":len(named&inventory),"unregistered_branch_keys":sorted(unregistered&inventory),"out_of_scope_branch_keys":sorted((branch_keys|named)-inventory),"candidate_ref_evidence":by_key,"refs_scanned":len(selected),"heads_count":len(refs),"stale_registry_candidate_pins":sorted(k for k,v in entries.items()if v["status"] in ("known_candidate","candidate") and v.get("pin") not in refs.values()),"registry_status_counts":{s:sum(v["status"]==s for v in entries.values())for s in sorted(set(v["status"]for v in entries.values()))}}
def write_out(out,inv,blocked,report):
 out.mkdir(parents=True,exist_ok=False)
 published=report.pop("published_blocked_keys",[])
 for n,data in (("inventory-keys.json",inv),("blocked-keys.json",blocked),("published-blocked-keys.json",published)):
  b=(json.dumps(data,indent=2)+"\n").encode();(out/n).write_bytes(b);report[n+"_sha256"]=sha(b)
 (out/"snapshot.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin");a.add_argument("--inventory-csv",type=P,required=True);a.add_argument("--inventory-summary",type=P,required=True);a.add_argument("--out",type=P,required=True);args=a.parse_args()
 inv,s=load_inventory(args.inventory_csv,args.inventory_summary);i,b,r=snapshot(Git(args.repo,args.remote),inv,s);write_out(args.out,i,b,r);print(json.dumps({k:v for k,v in r.items()if k!="candidate_ref_evidence"},indent=2))
if __name__=="__main__":main()
