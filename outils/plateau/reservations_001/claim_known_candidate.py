"""Coordinator-only claim of an unmerged historical candidate; exact pins, dry then explicit CAS."""
import argparse, copy, json, math, pathlib, re, struct, time, uuid
from snapshot_exclusions import Git as AuditGit, KEY, REF, REG, FRAG, STATIC, load_inventory, sha
from reservations import Git as WriteGit, validate, OWNER
from apply_reconciliation import without_registry
from reconcile_known_candidate import QA_PATH, PIN, canonical

P=pathlib.Path
MAIN="refs/heads/main"
SCHEMA="aincrad.coordinator-claim-proposal/1"
def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def parse(raw):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,"duplicate JSON key")
            d[k]=v
        return d
    def invalid(x):
        raise ValueError("nonfinite JSON")
    def finite_float(value):
        y=float(value)
        require(math.isfinite(y),"nonfinite JSON float")
        return y
    result=json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid,parse_float=finite_float)
    require(isinstance(result,dict),"JSON root not object")
    return result

def inventory_proof(csv_file,summary_file):
    csv_raw=csv_file.read_bytes()
    summary_raw=summary_file.read_bytes()
    parsed=parse(summary_raw)
    inv,s=load_inventory(csv_file,summary_file)
    require(canonical(s)==canonical(parsed) and csv_file.read_bytes()==csv_raw and summary_file.read_bytes()==summary_raw,"inventory changed during read")
    return inv,s,sha(summary_raw)

def plan_claim(g,key,registry,main,candidate,source_ref,owner,reason,inventory):
    require(KEY.fullmatch(key) and all(PIN.fullmatch(x) for x in (registry,main,candidate)), "invalid pinned identity")
    require(OWNER.fullmatch(owner) and owner not in ("unassigned","coordinateur"), "explicit producer owner required")
    require(isinstance(reason,str) and reason.strip(), "reason required")
    require(source_ref.startswith("refs/heads/") and source_ref not in (REF,MAIN), "explicit non-main source ref required")
    g.run("check-ref-format",source_ref)
    inv,s,summary_sha=inventory
    require(key in inv and PIN.fullmatch(s["source_commit"]), "candidate outside exact inventory")
    digest,refs=g.heads()
    require(refs.get(MAIN)==main and refs.get(REF)==registry and refs.get(source_ref)==candidate, "stale main, registry or exact source ref")
    pins={registry,main,candidate,s["source_commit"]}
    require(g.objects(pins)==pins,"missing exact commit objects")
    for path in STATIC:
        require(g.run("rev-parse",s["source_commit"]+":"+path)==g.run("rev-parse",main+":"+path),"inventory source drift: "+path)
    d=parse(g.file(registry,REG));validate(d)
    require(set(d["entries"])<=inv,"registry outside scope")
    v=d["entries"].get(key)
    require(v and v["status"]=="known_candidate" and v["owner"]=="unassigned" and v["pin"]==candidate,"not exact unassigned known_candidate")
    plan=FRAG+"/"+key+".json"
    asset="jeu/art/interieurs_001/"+key+".glb"
    require(key not in g.fragments(main),"already in main fragments")
    for path in ("jeu/monde/interieurs_001.json","jeu/monde/interieurs_001_adresses.json"):
        obj=parse(g.file(main,path))
        require(isinstance(obj.get("lieux"),dict),"malformed main index")
        require(key not in obj["lieux"] and key.upper() not in obj["lieux"],"already in main index")
    qa=parse(g.file(main,QA_PATH))
    require(isinstance(qa.get("validations"),dict),"malformed main QA")
    require(key.upper() not in qa["validations"] and key not in qa["validations"],"already in main QA")
    require(not g.run("ls-tree",main,"--",asset,asset+".import"),"main contains orphan candidate asset/remap")
    plan_raw=g.file(candidate,plan)
    p=parse(plan_raw)
    require(p.get("format")=="aincrad.interieur/1" and type(p.get("id")) is int and p["id"]=={"e":100000,"r":200000,"l":300000}[key[0]]+int(key[1:]),"fragment identity mismatch")
    glb=g.file(candidate,asset)
    require(len(glb)>=20 and struct.unpack("<4sII",glb[:12])==(b"glTF",2,len(glb)),"invalid GLB header")
    require(g.heads()==(digest,refs),"refs advanced during review")
    event={"op":"coordinator_claim_known_candidate","coordinator":"coordinateur","owner":owner,"prior_owner":"unassigned","pin":candidate,"prior_candidate_pin":candidate,"prior_registry_pin":registry,"main_pin":main,"source_ref":source_ref,"reason":reason,"utc_ns":time.time_ns(),"nonce":uuid.uuid4().hex,"plan_sha256":sha(plan_raw),"asset_sha256":sha(glb),"refs_sha256":digest,"inventory_source_commit":s["source_commit"],"inventory_sha256":s["inventory_sha256"],"inventory_summary_sha256":summary_sha}
    proposal=copy.deepcopy(d)
    proposal["entries"][key].update(owner=owner,status="candidate",history=v["history"]+[event])
    validate(proposal)
    return {"schema":SCHEMA,"dry_run_only":True,"key":key,"baseline_registry_pin":registry,"main_pin":main,"refs_sha256":digest,"proposed_registry":proposal,"event":event}

def validate_reconstructed_strict(original,fresh,key):
    require(original.get("dry_run_only") is True,"dry_run_only must be boolean true")
    a=original["event"];b=fresh["event"]
    facts=lambda event:canonical({k:v for k,v in event.items() if k not in ("nonce","utc_ns")})
    require(facts(a)==facts(b),"proposal facts differ from fresh proof")
    expected=copy.deepcopy(fresh)
    expected["event"]=a
    expected["proposed_registry"]["entries"][key]["history"][-1]=a
    require(canonical(original)==canonical(expected),"proposal altered registry/history or other key")
    validate(original["proposed_registry"])

def external_output(g,path):
    # Resolve symlinks/junctions before checking, and detect any other working tree
    # or recognizable bare repository on the ancestor chain.
    path=path.resolve()
    repo=P(g.repo).resolve()
    git_dir=P(g.run("rev-parse","--absolute-git-dir").decode().strip()).resolve()
    common=P(g.run("rev-parse","--git-common-dir").decode().strip())
    common=(repo/common).resolve() if not common.is_absolute() else common.resolve()
    roots={repo,git_dir,common}
    bare=g.run("rev-parse","--is-bare-repository").decode().strip()
    require(bare in ("true","false"),"cannot determine Git repository boundary")
    if bare=="false":
        roots.add(P(g.run("rev-parse","--show-toplevel").decode().strip()).resolve())
    require(not any(path==r or r in path.parents for r in roots),"proposal output must be outside repository and Git directories")
    for parent in path.parents:
        require(not (parent/".git").exists() and not ((parent/"HEAD").is_file() and (parent/"objects").is_dir() and (parent/"refs").is_dir()),"proposal output must be outside any Git checkout or bare repository")
    return path

def apply_claim(audit,writer,raw,expected_sha,key,registry,main,candidate,source_ref,owner,refs_sha,inventory,confirm=False):
    require(confirm is True,"coordinator explicit approval and exact-ref protection attestation required")
    require(sha(raw)==expected_sha,"reviewed proposal SHA mismatch")
    approved=parse(raw)
    require(isinstance(approved.get("event"),dict),"invalid event")
    event=approved["event"]
    require(isinstance(event.get("nonce"),str) and re.fullmatch(r"[0-9a-f]{32}",event["nonce"]) and type(event.get("utc_ns")) is int and event["utc_ns"]>0,"invalid reviewed event")
    digest,refs=audit.heads()
    require(digest==refs_sha,"approved refs stale")
    fresh=plan_claim(audit,key,registry,main,candidate,source_ref,owner,event.get("reason"),inventory)
    require(fresh["refs_sha256"]==refs_sha,"fresh refs changed")
    validate_reconstructed_strict(approved,fresh,key)
    require(audit.heads()==(digest,refs),"refs drift before commit")
    new=writer.make(registry,approved["proposed_registry"])
    require(audit.heads()==(digest,refs),"refs drift before CAS")
    push=writer.publish(new)
    tip,observed=writer.read()
    ok=tip is not None and (tip==new or writer.run("merge-base","--is-ancestor",new,tip,check=False).returncode==0)
    actual=observed.get("entries",{}).get(key,{}) if observed else {}
    require(ok and any(canonical(h)==canonical(event) for h in actual.get("history",[])) and actual.get("status")=="candidate" and actual.get("owner")==owner and actual.get("pin")==candidate,"CAS not verified or concurrent advance; do not retry old proposal")
    after_digest,after=audit.heads()
    return {"applied":True,"commit":new,"verified_registry_tip":tip,"key":key,"candidate_pin":candidate,"owner":owner,"nonce":event["nonce"],"transport_recovered":push.returncode!=0,"other_refs_changed_after_push":without_registry(after)!=without_registry(refs),"post_refs_sha256":after_digest}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("mode",choices=("plan","apply"))
    a.add_argument("--repo",type=P,required=True)
    a.add_argument("--remote",default="origin")
    for name in ("key","expected-registry","expected-main","expected-candidate","source-ref","owner"):
        a.add_argument("--"+name,required=True)
    for name in ("inventory-csv","inventory-summary","proposal"):
        a.add_argument("--"+name,type=P,required=True)
    a.add_argument("--reason");a.add_argument("--expected-proposal-sha256");a.add_argument("--expected-refs-sha256")
    a.add_argument("--confirm-coordinator-apply",action="store_true")
    x=a.parse_args()
    try:
        g=AuditGit(x.repo,x.remote)
        inventory=inventory_proof(x.inventory_csv,x.inventory_summary)
        fields=(x.key,x.expected_registry,x.expected_main,x.expected_candidate,x.source_ref,x.owner)
        if x.mode=="plan":
            require(not x.confirm_coordinator_apply and x.reason and not x.expected_proposal_sha256 and not x.expected_refs_sha256,"plan is dry only")
            d=plan_claim(g,*fields,x.reason,inventory)
            with external_output(g,x.proposal).open("x",encoding="utf-8") as file:
                json.dump(d,file,indent=2,ensure_ascii=False);file.write("\n")
            print(json.dumps(d["event"],indent=2))
        else:
            require(x.reason is None and x.expected_proposal_sha256 and x.expected_refs_sha256,"apply requires approved proposal and exact SHA/refs")
            print(json.dumps(apply_claim(g,WriteGit(x.repo,x.remote),x.proposal.read_bytes(),x.expected_proposal_sha256,*fields,x.expected_refs_sha256,inventory,x.confirm_coordinator_apply),indent=2))
    except (ValueError,TypeError,KeyError,OSError,RuntimeError,AttributeError) as e:
        a.exit(2,"claim refused: "+str(e)+"\n")
if __name__=="__main__":main()
