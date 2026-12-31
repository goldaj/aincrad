"""Inventory of anonymous buildings in Aincrad 001 Cité du Départ.
Read-only source checkout. Match every stable exterior plan origin to a unique real
LOD0 transform; do not treat an obstacle proximity sample as a navigability test.
Usage: python -B inventaire_001.py --repo ROOT --sortie FOLDER [--ref REF] [--qa-registre JSON]
"""
import argparse
import ast
from collections import Counter, defaultdict
import csv
import hashlib
import json
from math import atan2, cos, floor, hypot, sin
from pathlib import Path
import struct
import subprocess
import sys

PREFIXES = {"E": 100000, "R": 200000, "L": 300000}
KINDS = ("Cite", "Rue", "Logette")
EXPECTED_EXCLUSIONS = {"E03937": "horloger", "E04059": "boulanger", "E04267": "drapier", "E04633": "potier", "E04679": "libraire", "E04478": "primeur", "E04761": "cuivres", "E04864": "epices"}
CELL = 32
RADIUS = .35
BASELINE_REF = "ddc478c0d4fb409b392c7598abfa3a6f52fedf3b"
BASELINE_SCOPE = 19745
BASELINE_ORIGINS_SHA256 = "5bbb4478d48fd9120c6e3ec7c278a45e414aeb840386d5567192acb979c72ae2"
SOURCE_PATHS = ("jeu/monde/bati.bin", "jeu/monde/bati.json", "jeu/monde/interieurs_001.json", "docs/cartes/001-v2/donnees/implantations.csv", "outils/plateau/rives_baties.csv", "outils/plateau/logettes.csv", "outils/plateau/bati_plan.py", "outils/plateau/bati_maisons.py", "outils/plateau/bati_rues.py", "outils/plateau/bati_logettes.py", "outils/plateau/fenetres_logis.py")
QA_CHECKS = ("assets_graphiques", "collisions", "entree_sortie_E", "carte", "regression")


def entrance_id(origin):
    return PREFIXES[origin[0]] + int(origin[1:])


def origin_digest(rows):
    ids = sorted((r["origin"] for r in rows if r["origin"] not in EXPECTED_EXCLUSIONS), key=lambda x:("ERL".index(x[0]),int(x[1:])))
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate stable origin")
    return hashlib.sha256(("".join(x+"\n" for x in ids)).encode()).hexdigest()


def unique_lod0_match(buckets, key, x, z):
    matches = [row for i in range(floor(x)-1,floor(x)+2) for j in range(floor(z)-1,floor(z)+2) for row in buckets.get((key,i,j),()) if hypot(row[2][3]-x,row[2][11]-z)<.01]
    if len(matches) != 1:
        raise ValueError(f"{key} at {x},{z}: {len(matches)} exact LOD0 matches")
    return matches[0]


def plan_digest(plan):
    return hashlib.sha256(json.dumps(plan, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()).hexdigest()


def load_registry(root):
    """Registry may contain the legacy monolith plus independently reviewed fragments."""
    base = root/"jeu/monde/interieurs_001.json"
    legacy = json.loads(base.read_text(encoding="utf-8"))
    if legacy.get("format") != "aincrad.interieurs/1": raise ValueError("Legacy registry has unknown format")
    seen={}; by_id={}; buckets=defaultdict(list); files=[base]
    def add(key,p,source):
        if key in seen: raise ValueError(f"Duplicate interior key {key}")
        if not isinstance(p,dict) or p.get("format")!="aincrad.interieur/1" or not isinstance(p.get("id"),int) or len(p.get("seuil",[]))!=2:
            raise ValueError(f"Invalid interior plan {key} ({source})")
        if p["id"] in by_id: raise ValueError(f"Duplicate interior ID {p['id']}")
        seen[key]=(p,source);by_id[p["id"]]=key
        x,z=p["seuil"]; buckets[floor(x),floor(z)].append(key)
    for key,p in legacy["lieux"].items(): add(key,p,"registre")
    for path in sorted((root/"jeu/monde/interieurs_001_additions").glob("*.json")):
        raw=json.loads(path.read_text(encoding="utf-8")); files.append(path)
        source="fragment:"+path.name
        if raw.get("format")=="aincrad.interieurs/1":
            for key,plan in raw["lieux"].items(): add(key,plan,source)
        elif raw.get("format")=="aincrad.interieur/1":
            add(path.stem,raw,source)
        elif isinstance(raw.get("plan"),dict) and isinstance(raw.get("cle"),str):
            add(raw["cle"],raw["plan"],source)
        else: raise ValueError(f"Unknown fragment structure {path.name}")
    return seen,by_id,buckets,files


def corresponding_entry(origin, threshold, seen, by_id, buckets):
    x,z=threshold
    known=[key for i in range(floor(x)-1,floor(x)+2) for j in range(floor(z)-1,floor(z)+2) for key in buckets.get((i,j),()) if hypot(x-seen[key][0]["seuil"][0],z-seen[key][0]["seuil"][1])<.03]
    if len(known)>1:raise ValueError(f"{origin}: multiple interior thresholds {known}")
    expected=entrance_id(origin)
    if expected in by_id and known!=[by_id[expected]]:raise ValueError(f"{origin}: assigned ID does not match exterior threshold")
    if known and origin not in EXPECTED_EXCLUSIONS and seen[known[0]][0]["id"]!=expected:raise ValueError(f"{origin}: wrong stable entrance ID for plan {known[0]}")
    return known[0] if known else None


def load_qa(path):
    if not path or not path.is_file():return {}
    raw=json.loads(path.read_text(encoding="utf-8"))
    if raw.get("format")!="aincrad.qa-interieurs-001/1" or not isinstance(raw.get("validations"),dict):raise ValueError("Unknown QA ledger format")
    return raw["validations"]


def progress(origin, key, plan, source, qa, asset_root=None):
    if origin in EXPECTED_EXCLUSIONS:return "hors_perimetre_existant", "hors_perimetre", ""
    if key is None:return "a_faire", "non_commence", ""
    digest=plan_digest(plan); record=qa.get(origin,{})
    checks=record.get("checks",{})
    assets=record.get("assets_sha256",{})
    assets_valid=False
    if asset_root is not None and isinstance(assets,dict) and assets:
        asset_root=asset_root.resolve()
        assets_valid=True
        for rel,d in assets.items():
            target=(asset_root/rel).resolve()
            if not target.is_relative_to(asset_root/"jeu") or not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest()!=d:
                assets_valid=False;break
    validated=(record.get("plan_sha256")==digest and assets_valid and all(checks.get(c) is True for c in QA_CHECKS) and isinstance(record.get("preuve"),str) and bool(record["preuve"].strip()))
    return ("qa_valide" if validated else "fragment_present" if source.startswith("fragment:") else "a_controler"), ("qa_valide" if validated else "a_controler"), digest


def verify_sources(root, ref, files):
    """Check canonical git bytes against source checkout; permit CRLF only for text."""
    sha=subprocess.check_output(["git","-C",str(root),"rev-parse",ref],text=True).strip()
    hashes={}
    for f in sorted(set(SOURCE_PATHS)|{x.relative_to(root).as_posix() for x in files}):
        local=(root/f).read_bytes(); raw=subprocess.run(["git","-C",str(root),"show",sha+":"+f],capture_output=True,check=False)
        if raw.returncode:
            if f in SOURCE_PATHS:raise ValueError(f"Missing source at {sha}: {f}")
            hashes[f]={"sha256_worktree":hashlib.sha256(local).hexdigest(),"tracked_at_ref":False}
            continue
        blob=raw.stdout
        if local!=blob and (f.endswith(".bin") or local.replace(b"\r\n",b"\n")!=blob.replace(b"\r\n",b"\n")):raise ValueError(f"Source differs from selected commit {sha}: {f}")
        hashes[f]={"sha256_git":hashlib.sha256(blob).hexdigest(),"sha256_worktree":hashlib.sha256(local).hexdigest(),"tracked_at_ref":True,"only_crlf_difference":local!=blob}
    return sha,hashes

def load_street_profiles(root):
    tree = ast.parse((root / "outils/plateau/bati_rues.py").read_text(encoding="utf-8"))
    node = next(n.value for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "RUES" for t in n.targets))
    return [tuple(ast.literal_eval(a) for a in n.args) for n in node.elts]

def lod0(root):
    idx = json.loads((root / "jeu/monde/bati.json").read_text(encoding="utf-8")); data = (root / "jeu/monde/bati.bin").read_bytes()
    assert idx["plateau"] == 1 and len(data) == idx["octets"]
    buckets = defaultdict(list); all_candidates = []
    for _, _, ph, _ in idx["secteurs"]:
        k, size, n = ph[0]; end = k + size
        for _ in range(n):
            i, nb = struct.unpack_from("<II", data, k); k += 8
            model = idx["noms"][i]; bank = idx["banques"][i]
            for _ in range(nb):
                g = struct.unpack_from("<16f", data, k); k += 64
                if model.startswith(KINDS):
                    row = (model, bank, g)
                    all_candidates.append(row)
                    buckets[(model, floor(g[3]), floor(g[11]))].append(row)
        assert k == end
    return buckets, all_candidates

def model_dims(code, sx, sy, sz, profiles):
    if code.startswith("Cite"):
        v = int(code[4:]); n = 2 + v % 2
        rez = (3.829, 3.737, 4.031, 3.591)[v % 4]
        return (16.64*sx, 10.24*sz, rez*sy, 3.11*sy, n, 2.26*sx, 2.742*sy, 0., 5.12, "habitation_polyvalente", "toit_terrasse" if v%4 != 1 else "toit_pente")
    if code.startswith("Rue"):
        v = int(code[3:]); p = profiles[v]
        metier, n, roof, _, _, rez = p[:6]
        door = 2.157 if metier in ("Armes", "Occasion", "Cuivre") else 2.636 if metier == "Auberge" else 1.858
        return (16.64*sx, 10.24*sz, rez*sy, 3.11*sy, n, door*sx, 2.669*sy, 0., 5.12, metier, roof)
    v = int(code[7:]); n = 3 if v in (0,2,3,4) else 2
    lx = (-3.007,0.,3.007)[(1,0,2,1,1,2)[v]]
    # Interior level measurements are design values aligned with the exterior bands,
    # and are NOT a surveyed existing interior.
    return (9.328*sx, 6.304*sz, 4.049*sy, 3.311*sy, n, 1.846*sx, 2.877*sy, lx, 3.152, "atelier", "toit_terrasse")

def obstacle_index(poses, off):
    buckets = defaultdict(list)
    for p in poses:
        for x,z,w,d,a,h,b in p.obstacles:
            if h < .3: continue
            x += off[0]; z += off[1]; rad = hypot(w, d)/2 if d else w/2
            obj=(p.origine or p.nom, x, z, w, d, a)
            for i in range(floor((x-rad-RADIUS)/CELL),floor((x+rad+RADIUS)/CELL)+1):
                for j in range(floor((z-rad-RADIUS)/CELL),floor((z+rad+RADIUS)/CELL)+1):
                    buckets[i,j].append(obj)
    return buckets

def obstructed(index, origin, x,z):
    blockers=[]
    for key, ox,oz,w,d,a in index[floor(x/CELL),floor(z/CELL)]:
        if key==origin: continue
        dx,dz=x-ox,z-oz
        if d:
            u,v=abs(dx*cos(a)+dz*sin(a))-w/2,abs(-dx*sin(a)+dz*cos(a))-d/2
            dist=hypot(max(u,0),max(v,0))
        else: dist=hypot(dx,dz)-w/2
        if dist<RADIUS: blockers.append(key)
    return sorted(set(blockers))

def inspect(root, output, ref="HEAD", qa_path=None):
    sys.path.insert(0,str(root / "outils/plateau"))
    from bati_plan import plan, OFF
    from fenetres_logis import repere, dehors
    p_all=plan(); P=[p for p in p_all if p.nom.startswith(KINDS)]
    profiles=load_street_profiles(root); buckets, actual=lod0(root)
    seen,by_id,threshold_buckets,files=load_registry(root)
    qa_path=qa_path or root/"jeu/monde/interieurs_001_validation.json"
    qa=load_qa(qa_path)
    if qa_path.is_file() and qa_path.is_relative_to(root):files.append(qa_path)
    source_commit,source_hashes=verify_sources(root,ref,files)
    assert len(set(p.origine for p in P))==len(P)
    used=set(); rows=[]; excluded={}; registered_matches=set();index=obstacle_index(p_all, OFF)
    for p in sorted(P,key=lambda x:("ERL".index(x.origine[0]),int(x.origine[1:]))):
        key=p.nom+"_0"; x,z=p.x+OFF[0],p.z+OFF[1]
        _, bank,g=unique_lod0_match(buckets,key,x,z); marker=(key,g[3],g[11]); assert marker not in used;used.add(marker)
        sx,sy,sz=hypot(g[0],g[8]),g[5],hypot(g[2],g[10])
        w,d,rez,upper,n,door,door_h,lx,lz,role,roof=model_dims(p.nom,sx,sy,sz,profiles)
        threshold=repere(g,lx,lz); outward=dehors(g)
        known=corresponding_entry(p.origine,threshold,seen,by_id,threshold_buckets)
        entry,source=seen[known] if known else (None,"")
        if known:registered_matches.add(known)
        if known and p.origine in EXPECTED_EXCLUSIONS: excluded[p.origine]=known
        status,qa_status,digest=progress(p.origine,known,entry,source,qa,root)
        blockers=sorted({b for dist in (.8,1.2,1.6,2.,2.4,2.8,3.2) for b in obstructed(index,p.origine,threshold[0]+outward[0]*dist,threshold[1]+outward[1]*dist)})
        # Partition stable by provenance number; geographic group uses 256-m tiles.
        rows.append(dict(origin=p.origine, entrance_id=entrance_id(p.origine), model=p.nom, bank=bank, role_hint=role, roof=roof, status=status, qa_status=qa_status, existing_key=known or "", existing_entrance_id=entry["id"] if entry else "", entry_source=source, plan_sha256=digest, lane=int(p.origine[1:])%5, tile=f"{floor(x/256):+03d}_{floor(z/256):+03d}", plan_x=p.x, plan_z=p.z, game_x=g[3], game_y=g[7], game_z=g[11], angle_rad=atan2(g[8],g[0]), sx=sx, sy=sy, sz=sz, threshold_x=threshold[0], threshold_z=threshold[1], outward_x=outward[0], outward_z=outward[1], shell_width=w,shell_depth=d,ground_storey_height=rez,upper_storey_height=upper,storeys=n,door_width=door,door_height=door_h,door_local_x=lx*sx,door_local_z=lz*sz, approach_status="obstacle_proche" if blockers else "aucun_appui_detecte",approach_blockers=";".join(blockers)))
    assert len(used)==len(actual), (len(used),len(actual))
    orphaned=[k for k,(v,source) in seen.items() if k not in registered_matches and (source.startswith("fragment:") or v["id"]>=100000)]
    if orphaned:raise ValueError(f"Unmatched ordinary interior entries: {orphaned}")
    if excluded!=EXPECTED_EXCLUSIONS:raise ValueError(f"Baseline exclusions changed: {excluded}")
    if origin_digest(rows)!=BASELINE_ORIGINS_SHA256 or len(rows)-len(excluded)!=BASELINE_SCOPE:raise ValueError("Baseline origin set changed, explicit scope reconciliation required")
    assert len({r["entrance_id"] for r in rows})==len(rows)
    output.mkdir(parents=True,exist_ok=True)
    dest=output/"candidates_001.csv"
    with dest.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader()
        for row in rows:
            writer.writerow({k:f"{v:.9f}" if isinstance(v,float) else v for k,v in row.items()})
    scope=[r for r in rows if r["status"]!="hors_perimetre_existant"]
    short=[r for r in scope if r["status"]=="a_faire"]
    pending=[r for r in scope if r["qa_status"]=="a_controler"]
    passed=[r for r in scope if r["qa_status"]=="qa_valide"]
    res=dict(source_commit=source_commit, source_sha256=source_hashes, baseline_ref=BASELINE_REF, baseline_origins_sha256=BASELINE_ORIGINS_SHA256, qa_registry_sha256=hashlib.sha256(qa_path.read_bytes()).hexdigest() if qa_path.is_file() else None, exterior_poses=len(p_all), ordinary_count=len(rows), exact_lod0_matches=len(used), existing_exclusions=excluded, scope_candidates=BASELINE_SCOPE, candidates=len(short), awaiting_qa=len(pending), completed_ordinary=len(passed), by_status=dict(Counter(r["status"] for r in scope)), by_family=dict(Counter(r["model"].rstrip("0123456789") for r in short)), by_lane=dict(Counter(str(r["lane"]) for r in short)), by_origin=dict(Counter(r["origin"][0] for r in short)), by_role=dict(Counter(r["role_hint"] for r in short)), geometric_screen=dict(Counter(r["approach_status"] for r in scope)), inventory_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(), note="Cite/Rue/Logette only; bespoke composite iconic buildings and all non-city settlements excluded. No interior art or real walking QA claimed. Dimensions describe the exterior shell; door approach screen is planar and conservative only. Lanes 0..4 are disjoint by stable origin suffix modulus 5.")
    (output/"summary_001.json").write_text(json.dumps(res,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(res,ensure_ascii=True,indent=2))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--repo",type=Path,required=True);parser.add_argument("--sortie",type=Path,required=True);parser.add_argument("--ref",default="HEAD");parser.add_argument("--qa-registre",type=Path);args=parser.parse_args();inspect(args.repo.resolve(),args.sortie.resolve(),args.ref,args.qa_registre.resolve() if args.qa_registre else None)
