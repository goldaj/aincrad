"""DRY ONLY: exact historical candidate revision, retaining unassigned ownership.

This is deliberately not accepted by apply_reconciliation.py. No writer imported.
Main must already contain a freshly QA-validated plan/asset equal to revised pin.
"""
import argparse,copy,json,pathlib,posixpath,re,time,uuid
from snapshot_exclusions import Git,KEY,REF,REG,FRAG,sha
from reconcile_known_candidate import canonical,safe_path,PIN,QA_PATH,QA_CHECKS
P=pathlib.Path
HASH=re.compile(r"[0-9a-f]{64}")

def legal_paths(key):
    return {f"{FRAG}/{key}.json",f"jeu/art/interieurs_001/{key}.glb",
            f"docs/atelier/interieurs-001-{key}.md",f"outils/plateau/interieur_{key}.py",
            f"sources/plateau/{key.upper()}.blend"}

def change_set(g,old,new,allowed):
    # Refuse merges, deletion, rename, mode changes, and hidden transient paths.
    commits=g.run("rev-list","--reverse","--ancestry-path",old+".."+new).decode().splitlines()
    if not commits or commits[-1]!=new:raise ValueError("revision is not a strict descendant")
    prev=old; touched=set()
    for c in commits:
        parents=g.run("rev-list","--parents","-n","1",c).decode().split()
        if parents!=[c,prev]:raise ValueError("not a linear candidate-only revision")
        raw=g.run("diff-tree","--no-commit-id","-r","--name-status","-z","--no-renames",prev,c).decode()
        parts=raw.rstrip("\0").split("\0") if raw else []
        if not parts or len(parts)%2:raise ValueError("empty or malformed revision diff")
        for status,path in zip(parts[::2],parts[1::2]):
            if status!="M" or path not in allowed:raise ValueError("unexpected revision path/status: "+repr((status,path)))
            for pin in (prev,c):
                row=g.run("ls-tree",pin,"--",path).decode().rstrip("\n")
                if not row.startswith("100644 blob ") or row.split("\t")[-1]!=path:raise ValueError("nonregular or changed file mode")
            touched.add(path)
        prev=c
    # Match explicit declaration exactly, including transient-only changes.
    if touched!=allowed:raise ValueError("declared and actual paths differ")
    changed=[]
    for path in sorted(allowed):
        before,after=sha(g.file(old,path)),sha(g.file(new,path))
        if before==after:raise ValueError("declared path has no net content change")
        changed.append({"path":path,"before_sha256":before,"after_sha256":after})
    return commits,changed

def lf(raw):
    normalized=raw.replace(b"\r\n",b"\n")
    if b"\r" in normalized:raise ValueError("unexpected bare carriage return")
    normalized.decode("utf-8")
    return normalized

def review_finalizer_append(candidate,main,fiche,proof,expected_sha):
    if not HASH.fullmatch(expected_sha):raise ValueError("invalid expected append SHA")
    old,now=lf(candidate),lf(main)
    if not old.endswith(b"\n") or not now.startswith(old):raise ValueError("finalizer fiche prefix was modified")
    suffix=now[len(old):]
    if sha(suffix)!=expected_sha:raise ValueError("finalizer append SHA mismatch")
    proof_path,sep,anchor=proof.partition("#")
    if not sep or not anchor or not safe_path(proof_path,"docs/"):raise ValueError("finalizer proof anchor missing")
    rel=posixpath.relpath(proof_path,posixpath.dirname(fiche))+"#"+anchor
    prefix=f"\n### Validation finale\n\n[Recette complète et revue indépendante]({rel}) : ".encode()
    if not suffix.startswith(prefix) or not suffix.endswith(b"\n"):raise ValueError("unexpected finalizer heading/link")
    summary=suffix[len(prefix):-1].decode("utf-8")
    if not summary or len(summary)>1000 or not re.fullmatch(r"[\w\d.,:; /%+’'−–—\-]+",summary) or not any(c.isdigit() for c in summary):raise ValueError("unexpected finalizer summary")
    return {"fiche":fiche,"candidate_raw_sha256":sha(candidate),"main_raw_sha256":sha(main),"normalized_append_sha256":expected_sha,"proof":proof,"summary":summary}

def strict_json(raw):
    def pairs(xs):
        result={}
        for key,value in xs:
            if key in result:raise ValueError("duplicate JSON key")
            result[key]=value
        return result
    def invalid(value):raise ValueError("nonfinite JSON value")
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid)

def propose(g,key,registry,main,old,new,ref,refs_sha,paths,reason,coordinator="coordinateur",finalizer_append_sha256=None,canonical_main_plan=False):
    if not KEY.fullmatch(key) or not all(PIN.fullmatch(x) for x in (registry,main,old,new)) or old==new or not HASH.fullmatch(refs_sha) or coordinator!="coordinateur" or not reason.strip():raise ValueError("review identity")
    if not ref.startswith("refs/heads/dot/interieurs001-") or ref==REF:raise ValueError("candidate ref")
    if not paths or len(paths)!=len(set(paths)) or set(paths)-legal_paths(key):raise ValueError("invalid explicit revision paths")
    digest,refs=g.heads()
    if digest!=refs_sha or refs.get(REF)!=registry or refs.get("refs/heads/main")!=main or refs.get(ref)!=new:raise ValueError("stale refs")
    requested={registry,main,old,new}
    if requested-g.objects(requested):raise ValueError("missing exact commits")
    raw=g.file(registry,REG);d=strict_json(raw);v=d.get("entries",{}).get(key)
    if d.get("schema")!="aincrad.reservations/1" or not v or v.get("status")!="known_candidate" or v.get("owner")!="unassigned" or v.get("pin")!=old or not isinstance(v.get("history"),list) or not v["history"]:raise ValueError("not exact historical unassigned candidate")
    commits,changes=change_set(g,old,new,set(paths))
    plan_path=f"{FRAG}/{key}.json";asset=f"jeu/art/interieurs_001/{key}.glb"
    identity={ "e":100000,"r":200000,"l":300000 }[key[0]]+int(key[1:])
    plans=[strict_json(g.file(pin,plan_path)) for pin in (old,new,main)]
    if any(p.get("format")!="aincrad.interieur/1" or p.get("id")!=identity for p in plans):raise ValueError("plan identity mismatch")
    if canonical(plans[1])!=canonical(plans[2]):raise ValueError("revised and main plans differ")
    new_asset=sha(g.file(new,asset))
    if canonical(plans[0])==canonical(plans[1]) and sha(g.file(old,asset))==new_asset:raise ValueError("no changed plan or asset requiring historical revision")
    if new_asset!=sha(g.file(main,asset)):raise ValueError("revised and main assets differ")
    # Require exact approved QA record, not inference from presence or old QA.
    qa_raw=g.file(main,QA_PATH);qa=strict_json(qa_raw);q=qa.get("validations",{}).get(key.upper())
    plan_hash=sha(canonical(plans[2]))
    if not q or q.get("plan_sha256")!=plan_hash or any(q.get("checks",{}).get(k)is not True for k in QA_CHECKS):raise ValueError("QA record missing, failed, or stale")
    if q.get("assets_sha256",{}).get(asset)!=new_asset:raise ValueError("QA asset mismatch")
    for p,h in q["assets_sha256"].items():
        if not safe_path(p,"jeu/art/interieurs_001/") or not HASH.fullmatch(h) or sha(g.file(main,p))!=h:raise ValueError("QA asset path/hash mismatch")
    proof=q.get("preuve","");proof_path=proof.split("#",1)[0]
    if not safe_path(proof_path,"docs/"):raise ValueError("unsafe proof path")
    proof_raw=g.file(main,proof_path)
    if not proof_raw:raise ValueError("proof absent")
    # Fiche/source edits are part of revision evidence; main may contain broader
    # changes but each declared exact candidate file must match new bytes.
    fiche=f"docs/atelier/interieurs-001-{key}.md";append=None;plan_normalization=None
    for ch in changes:
        path=ch["path"]
        if sha(g.file(main,path))!=ch["after_sha256"]:
            if path==fiche and finalizer_append_sha256 is not None:
                append=review_finalizer_append(g.file(new,fiche),g.file(main,fiche),fiche,proof,finalizer_append_sha256)
            elif path==plan_path and canonical_main_plan:
                # The semantic comparison and exact QA-normalized hash were
                # already checked above with strict duplicate-key parser.
                plan_normalization={"candidate_raw_sha256":sha(g.file(new,plan_path)),"main_raw_sha256":sha(g.file(main,plan_path)),"canonical_sha256":plan_hash}
            else:raise ValueError("main revision file differs: "+path)
    if finalizer_append_sha256 is not None and append is None:
        # Even if candidate itself did not revise the fiche, require the
        # exact explicit finalizer addition when this mode is selected.
        append=review_finalizer_append(g.file(new,fiche),g.file(main,fiche),fiche,proof,finalizer_append_sha256)
    if canonical_main_plan and plan_normalization is None:
        raise ValueError("canonical-main-plan option unnecessary for unchanged raw plan")
    digest2,refs2=g.heads()
    if digest2!=digest or refs2!=refs:raise ValueError("refs drift during review")
    event={"op":"coordinator_review_historical_revision","owner":coordinator,"utc_ns":time.time_ns(),"nonce":uuid.uuid4().hex,"reason":reason,
           "prior_owner":"unassigned","prior_candidate_pin":old,"pin":new,"prior_registry_pin":registry,"main_pin":main,"candidate_ref":ref,"refs_sha256":digest,
           "commits":commits,"changed_paths":changes,"plan_sha256":plan_hash,"asset_sha256":new_asset,"qa_registry_sha256":sha(qa_raw),"qa_proof":proof,"qa_proof_sha256":sha(proof_raw)}
    if append is not None:event["finalizer_fiche_append"]=append
    if plan_normalization is not None:event["main_plan_normalization"]=plan_normalization
    proposed=copy.deepcopy(d);proposed["entries"][key]={**v,"owner":"unassigned","status":"known_candidate","pin":new,"history":v["history"]+[event]}
    return {"schema":"aincrad.coordinator-historical-revision-dry/1","dry_run_only":True,"key":key,"baseline_registry_pin":registry,"main_pin":main,
            "refs_sha256":digest,"registry_sha256":sha(raw),"event":event,"proposed_registry":proposed}

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin")
    for flag in ("key","registry","main","old","new","candidate-ref","refs-sha256","reason"):a.add_argument("--"+flag,required=True)
    a.add_argument("--finalizer-append-sha256");a.add_argument("--canonical-main-plan",action="store_true");a.add_argument("--path",action="append",required=True);a.add_argument("--out",type=P,required=True);x=a.parse_args()
    result=propose(Git(x.repo,x.remote),x.key,x.registry,x.main,x.old,x.new,x.candidate_ref,x.refs_sha256,x.path,x.reason,finalizer_append_sha256=x.finalizer_append_sha256,canonical_main_plan=x.canonical_main_plan)
    with x.out.open("x",encoding="utf-8")as f:json.dump(result,f,indent=2,ensure_ascii=False);f.write("\n")
    print(json.dumps(result["event"],indent=2))
if __name__=="__main__":main()
