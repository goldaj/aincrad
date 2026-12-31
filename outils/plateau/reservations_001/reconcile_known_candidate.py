"""Coordinator dry-only known_candidate → merged reconciliation.

No remote writes, no owner impersonation, no release. Exact candidate plan/asset
must match QA-validated main. Any normalization/mismatch requires separate review.
"""
import argparse,copy,hashlib,json,pathlib,re,time,uuid
from snapshot_exclusions import Git,KEY,REF,REG,FRAG,sha
P=pathlib.Path
QA_PATH="jeu/monde/interieurs_001_validation.json"
QA_CHECKS={"assets_graphiques","collisions","entree_sortie_E","carte","regression"}
PIN=re.compile(r"[0-9a-f]{40}")
OWNER=re.compile(r"[a-z0-9][a-z0-9_-]{1,63}")
def canonical(d):return json.dumps(d,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":")).encode()
def safe_path(v,prefix):
 return isinstance(v,str)and v.startswith(prefix)and "\\"not in v and not any(x in (".","..","")for x in v.split("/")) and "\x00"not in v
def plan_reconcile(g,key,expected_registry,expected_main,expected_candidate,coordinator,reason):
 if not KEY.fullmatch(key)or not all(PIN.fullmatch(x)for x in (expected_registry,expected_main,expected_candidate))or not OWNER.fullmatch(coordinator)or coordinator=="unassigned"or not reason.strip():raise ValueError("invalid review identity")
 digest,refs=g.heads()
 if refs.get("refs/heads/main")!=expected_main or refs.get(REF)!=expected_registry:raise ValueError("stale main or registry")
 if {expected_registry,expected_main,expected_candidate}-g.objects({expected_registry,expected_main,expected_candidate}):raise ValueError("missing exact commits")
 d=json.loads(g.file(expected_registry,REG));v=d.get("entries",{}).get(key)
 if d.get("schema")!="aincrad.reservations/1"or not v or v.get("status")!="known_candidate"or v.get("owner")!="unassigned"or v.get("pin")!=expected_candidate:raise ValueError("not exact known_candidate")
 path=FRAG+"/"+key+".json";asset="jeu/art/interieurs_001/"+key+".glb"
 candidate=json.loads(g.file(expected_candidate,path));main=json.loads(g.file(expected_main,path))
 expected_id={"e":100000,"r":200000,"l":300000}[key[0]]+int(key[1:])
 if candidate.get("format")!="aincrad.interieur/1"or main.get("format")!="aincrad.interieur/1"or candidate.get("id")!=expected_id or main.get("id")!=expected_id:raise ValueError("fragment identity")
 if canonical(candidate)!=canonical(main):raise ValueError("candidate and main plan differ; require separate coordinator review")
 plan_sha=sha(canonical(main));raw_main=g.file(expected_main,asset);asset_sha=sha(raw_main)
 if sha(g.file(expected_candidate,asset))!=asset_sha:raise ValueError("candidate and main asset differ")
 qa_raw=g.file(expected_main,QA_PATH);qa=json.loads(qa_raw);q=qa.get("validations",{}).get(key.upper())
 if not q or q.get("plan_sha256")!=plan_sha or any(q.get("checks",{}).get(k)is not True for k in QA_CHECKS):raise ValueError("QA record missing, failed, or stale")
 if q.get("assets_sha256",{}).get(asset)!=asset_sha:raise ValueError("QA asset hash mismatch")
 for p,h in q["assets_sha256"].items():
  if not safe_path(p,"jeu/art/interieurs_001/")or not re.fullmatch(r"[0-9a-f]{64}",h)or sha(g.file(expected_main,p))!=h:raise ValueError("QA asset path or hash mismatch")
 proof=q.get("preuve","");proof_path=proof.split("#",1)[0]
 if not safe_path(proof_path,"docs/")or not g.file(expected_main,proof_path):raise ValueError("QA evidence path absent")
 digest2,refs2=g.heads()
 if digest2!=digest or refs2!=refs:raise ValueError("refs advanced during review")
 proposal=copy.deepcopy(d);event={"op":"coordinator_reconcile_known_candidate","owner":coordinator,"utc_ns":time.time_ns(),"reason":reason,"nonce":uuid.uuid4().hex,"pin":expected_main,"prior_owner":"unassigned","prior_candidate_pin":expected_candidate,"prior_registry_pin":expected_registry,"plan_sha256":plan_sha,"asset_sha256":asset_sha,"qa_registry_sha256":sha(qa_raw),"qa_proof":proof,"main_pin":expected_main,"refs_sha256":digest}
 proposal["entries"][key]={"owner":coordinator,"status":"merged","pin":expected_main,"history":v["history"]+[event]}
 return {"schema":"aincrad.coordinator-reconcile-proposal/1","dry_run_only":True,"key":key,"baseline_registry_pin":expected_registry,"main_pin":expected_main,"refs_sha256":digest,"proposed_registry":proposal,"event":event}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin");a.add_argument("--key",required=True);a.add_argument("--expected-registry",required=True);a.add_argument("--expected-main",required=True);a.add_argument("--expected-candidate",required=True);a.add_argument("--coordinator",required=True);a.add_argument("--reason",required=True);a.add_argument("--out",type=P,required=True);x=a.parse_args();d=plan_reconcile(Git(x.repo,x.remote),x.key,x.expected_registry,x.expected_main,x.expected_candidate,x.coordinator,x.reason);out=x.out.open("x",encoding="utf-8");json.dump(d,out,indent=2,ensure_ascii=False);out.write("\n");out.close();print(json.dumps(d["event"],indent=2))
if __name__=="__main__":main()
