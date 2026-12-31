"""Dry-only coordinator reconciliation of an explicitly reviewed superseded historical pin.

Never writes refs or applies a registry update. Old strict reconciliation unchanged.
"""
import argparse,ast,copy,json,pathlib,re,struct,time,uuid
from claim_known_candidate import parse,require,external_output,inventory_proof,MAIN
from reconcile_known_candidate import PIN,QA_PATH,QA_CHECKS,canonical,safe_path
from snapshot_exclusions import Git,KEY,REF,REG,FRAG,STATIC,sha
from reservations import validate
P=pathlib.Path
SCHEMA="aincrad.coordinator-superseded-reconcile-proposal/1"
SHA256=re.compile(r"[0-9a-f]{64}")
MAX_CHAIN=32
INDEX="outils/plateau/index_interieurs_additions.py"
INDEX_FORMAT="aincrad.adresses_interieurs/1"
INDEX_FIELDS=("format","id","nom","rue","court","seuil","dehors","recul","portee","largeur_entree","largeur_sortie","accueil","ancre","normale","orientation_accueil","regard")

def asset_paths(key):
    return [FRAG+"/"+key+".json","jeu/art/interieurs_001/"+key+".glb",
            "outils/plateau/interieur_"+key+".py","sources/plateau/"+key.upper()+".blend",
            "docs/atelier/001/"+key+".md"]

def regular_blob(g,pin,path):
    record=g.run("ls-tree","-z",pin,"--",path).decode("utf8")
    require(re.fullmatch(r"100644 blob [0-9a-f]{40}\t"+re.escape(path)+r"\x00",record) is not None,"artifact must be regular Git blob mode 100644")
def artifact(g,pin,path):
    regular_blob(g,pin,path)
    raw=g.file(pin,path)
    require(bool(raw),"empty candidate artifact")
    if path.endswith(".glb"):
        require(len(raw)>=20 and struct.unpack("<4sII",raw[:12])==(b"glTF",2,len(raw)),"invalid GLB header")
    return {"git_blob":g.run("rev-parse",pin+":"+path).decode().strip(),"sha256":sha(raw),"bytes":len(raw)}

def linear_chain(g,old,new,paths):
    # Explicit bounded walk, single parent only; no merge or unrelated path changes.
    tip=new; reverse=[]
    while tip!=old:
        require(len(reverse)<MAX_CHAIN,"historical ancestor not reached in chain budget")
        row=g.run("show","-s","--format=%P",tip).decode().strip().split()
        require(len(row)==1 and PIN.fullmatch(row[0]),"nonlinear historical chain")
        parent=row[0]
        diff=g.run("diff","--name-status","--no-renames","-z",parent,tip).decode("utf8").split("\x00")
        require(diff[-1]=="" and len(diff[:-1])%2==0,"invalid chain diff")
        changed=[{"status":diff[i],"path":diff[i+1]} for i in range(0,len(diff)-1,2)]
        require(changed and all(x["status"]=="M" and x["path"] in paths and x["path"]!=paths[0] for x in changed),"chain modifies outside exact candidate correction scope or plan")
        for row in changed:
            regular_blob(g,tip,row["path"])
        reverse.append({"parent":parent,"commit":tip,"changed":changed})
        tip=parent
    require(reverse,"historical pin and source tip must differ")
    return list(reversed(reverse))

def plan_reconcile_superseded(g,key,registry,main,old,new,source_ref,reason,inventory,expected):
    require(KEY.fullmatch(key) and all(PIN.fullmatch(x) for x in (registry,main,old,new)),"invalid exact pins")
    require(len({registry,main,old,new})==4 and isinstance(reason,str) and reason.strip(),"distinct historical source and explicit reason required")
    require(source_ref.startswith("refs/heads/") and source_ref not in (REF,MAIN),"explicit candidate source ref required")
    g.run("check-ref-format",source_ref)
    require(set(expected)=={"old_glb_sha256","new_glb_sha256","plan_raw_sha256","qa_registry_sha256","qa_proof_sha256"} and all(isinstance(v,str) and SHA256.fullmatch(v) for v in expected.values()),"expected SHA contract invalid")
    inv,s,summary_sha=inventory
    require(key in inv and PIN.fullmatch(s["source_commit"]),"candidate outside exact inventory")
    digest,refs=g.heads()
    require(refs.get(MAIN)==main and refs.get(REF)==registry and refs.get(source_ref)==new,"stale main, registry or exact source ref")
    pins={registry,main,old,new,s["source_commit"]}
    require(g.objects(pins)==pins,"missing exact commit objects")
    for path in STATIC:
        require(g.run("rev-parse",s["source_commit"]+":"+path)==g.run("rev-parse",main+":"+path),"inventory source drift")
    regular_blob(g,registry,REG)
    d=parse(g.file(registry,REG));validate(d)
    require(set(d["entries"])<=inv,"registry outside scope")
    v=d["entries"].get(key)
    require(v and v["status"]=="known_candidate" and v["owner"]=="unassigned" and v["pin"]==old,"not exact historical unassigned known_candidate")
    paths=asset_paths(key)
    chain=linear_chain(g,old,new,paths)
    before={p:artifact(g,old,p) for p in paths}
    after={p:artifact(g,new,p) for p in paths}
    require(before[paths[0]]==after[paths[0]] and before[paths[0]]["sha256"]==expected["plan_raw_sha256"],"historical plan changed")
    require(before[paths[1]]["sha256"]==expected["old_glb_sha256"] and after[paths[1]]["sha256"]==expected["new_glb_sha256"] and expected["old_glb_sha256"]!=expected["new_glb_sha256"],"exact corrected asset mismatch")
    ident={"e":100000,"r":200000,"l":300000}[key[0]]+int(key[1:])
    artifact(g,main,paths[0])
    candidate,publication=[parse(g.file(pin,paths[0])) for pin in (new,main)]
    require(all(x.get("format")=="aincrad.interieur/1" and type(x.get("id")) is int and x["id"]==ident for x in (candidate,publication)),"fragment identity mismatch")
    require(canonical(candidate)==canonical(publication),"corrected plan differs from main")
    require(artifact(g,main,paths[1])["sha256"]==expected["new_glb_sha256"],"corrected asset differs from main")
    # Other reviewed source files must also survive exactly; CRLF in docs/source
    # should never be normalized silently in this special transition.
    for path in paths[2:4]:
        require(artifact(g,main,path)==after[path],"corrected source differs from main: "+path)
    # Match the actual pinned runtime index field schema, fail closed on drift.
    regular_blob(g,main,INDEX)
    regular_blob(g,main,"jeu/monde/interieurs_001_adresses.json")
    src=ast.parse(g.file(main,INDEX).decode("utf8"))
    fields=[ast.literal_eval(node.value) for node in src.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="CHAMPS" for t in node.targets)]
    formats=[ast.literal_eval(node.value) for node in src.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="FORMAT" for t in node.targets)]
    require(fields==[INDEX_FIELDS] and formats==[INDEX_FORMAT],"unsupported pinned address index schema")
    addr=parse(g.file(main,"jeu/monde/interieurs_001_adresses.json"))
    require(addr.get("format")==INDEX_FORMAT and isinstance(addr.get("lieux"),dict) and isinstance(addr["lieux"].get(key),dict),"published ordinary address absent")
    entry=addr["lieux"][key]
    require(canonical(entry)==canonical({k:publication[k] for k in INDEX_FIELDS if k in publication}),"published address projection mismatch")
    regular_blob(g,main,QA_PATH)
    qa_raw=g.file(main,QA_PATH)
    require(sha(qa_raw)==expected["qa_registry_sha256"],"QA registry SHA mismatch")
    qa=parse(qa_raw);q=qa.get("validations",{}).get(key.upper())
    plan_sha=sha(canonical(publication))
    require(isinstance(q,dict) and isinstance(q.get("checks"),dict) and set(q["checks"])==QA_CHECKS and q.get("plan_sha256")==plan_sha and all(q["checks"].get(k) is True for k in QA_CHECKS),"QA checks absent/failed/stale")
    require(isinstance(q.get("assets_sha256"),dict) and set(q["assets_sha256"])=={paths[1]} and q["assets_sha256"].get(paths[1])==expected["new_glb_sha256"],"QA corrected asset SHA mismatch")
    for p,h in q["assets_sha256"].items():
        require(safe_path(p,"jeu/art/interieurs_001/") and isinstance(h,str) and SHA256.fullmatch(h) and sha(g.file(main,p))==h,"QA asset missing/changed")
    proof=q.get("preuve","");require(isinstance(proof,str),"invalid QA proof")
    proof_path=proof.split("#",1)[0]
    require(safe_path(proof_path,"docs/"),"QA proof path invalid")
    regular_blob(g,main,proof_path)
    require(sha(g.file(main,proof_path))==expected["qa_proof_sha256"],"QA proof SHA mismatch")
    artifact(g,main,paths[-1])
    old_fiche=g.file(new,paths[-1]);published_fiche=g.file(main,paths[-1])
    require(published_fiche.startswith(old_fiche),"published fiche rewrote candidate history")
    appendix=published_fiche[len(old_fiche):]
    if appendix:
        # Finalizer appends an exact, linked QA section. Do not normalize
        # or allow arbitrary changes of prior author documentation.
        require(proof.startswith("docs/plateau/essais.md#"),"unsupported finalizer proof link")
        anchor=proof.split("#",1)[1]
        text=appendix.decode("utf8")
        prefix="\n### Validation finale\n\n[Recette complète et revue indépendante](../../plateau/essais.md#"+anchor+") : "
        require(text.startswith(prefix) and re.fullmatch(r"[0-9]+/[0-9]+, [0-9]+ nouvelles vues, [0-9.]+ m à pied, régression [ERL][0-9]+ [0-9]+/[0-9]+\.\n",text[len(prefix):]),"unexpected fiche appendix")
    fiche_sha=sha(published_fiche)
    require(g.heads()==(digest,refs),"refs advanced during review")
    event={"op":"coordinator_reconcile_superseded_known_candidate","owner":"coordinateur","prior_owner":"unassigned","prior_candidate_pin":old,"corrected_candidate_pin":new,"prior_registry_pin":registry,"main_pin":main,"pin":main,"source_ref":source_ref,"reason":reason,"utc_ns":time.time_ns(),"nonce":uuid.uuid4().hex,"chain":chain,"old_artifacts":before,"corrected_artifacts":after,"plan_sha256":plan_sha,"asset_sha256":expected["new_glb_sha256"],"qa_registry_sha256":expected["qa_registry_sha256"],"qa_proof":proof,"qa_proof_sha256":expected["qa_proof_sha256"],"published_fiche_sha256":fiche_sha,"address_index_sha256":sha(g.file(main,"jeu/monde/interieurs_001_adresses.json")),"index_source_sha256":sha(g.file(main,INDEX)),"refs_sha256":digest,"inventory_source_commit":s["source_commit"],"inventory_sha256":s["inventory_sha256"],"inventory_summary_sha256":summary_sha}
    proposal=copy.deepcopy(d)
    proposal["entries"][key].update(owner="coordinateur",status="merged",pin=main,history=v["history"]+[event])
    validate(proposal)
    return {"schema":SCHEMA,"dry_run_only":True,"key":key,"baseline_registry_pin":registry,"main_pin":main,"refs_sha256":digest,"proposed_registry":proposal,"event":event}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin")
    for n in ("key","registry","main","old","new","source-ref","reason","old-glb-sha256","new-glb-sha256","plan-raw-sha256","qa-registry-sha256","qa-proof-sha256"):
        a.add_argument("--"+n,required=True)
    for n in ("inventory-csv","inventory-summary","out"):a.add_argument("--"+n,type=P,required=True)
    x=a.parse_args()
    try:
        g=Git(x.repo,x.remote)
        expected={k:getattr(x,k) for k in ("old_glb_sha256","new_glb_sha256","plan_raw_sha256","qa_registry_sha256","qa_proof_sha256")}
        result=plan_reconcile_superseded(g,x.key,x.registry,x.main,x.old,x.new,x.source_ref,x.reason,inventory_proof(x.inventory_csv,x.inventory_summary),expected)
        with external_output(g,x.out).open("x",encoding="utf8") as f:json.dump(result,f,indent=2,ensure_ascii=False);f.write("\n")
        print(json.dumps(result["event"],indent=2,ensure_ascii=False))
    except (ValueError,TypeError,KeyError,OSError,RuntimeError,AttributeError,SyntaxError) as e:
        a.exit(2,"reconciliation refused: "+str(e)+"\n")
if __name__=="__main__":main()
