"""Auditer les poses natives Interieur et leurs contacts stricts.

Le GLB stocke les géométries de série en repère local; les poses sont dans le
plan JSON et sont matérialisées par Godot. Ne jamais confondre deux modèles
centrés à l'origine avec deux meubles au même endroit dans l'intérieur.
Le diagnostic ne valide ni appuis/collisions de jeu, ni beauté, ni
intersections internes d'un même maillage. Il réutilise le noyau exact du
module Agent Toolkit mesh_intersections.py.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from math import cos,sin,isfinite
from pathlib import Path
import argparse,hashlib,importlib,json,sys,os

SCHEMA="aincrad.audit-poses/1"


def nombres(v,n,label):
    if not isinstance(v,(list,tuple)) or len(v)!=n or any(type(x) not in (int,float) or not isfinite(x) for x in v):
        raise ValueError(f"{label}: {n} nombres finis attendus")
    return tuple(map(float,v))


def pose_point(p,pose,origin=(0,0,0)):
    """Basis(Vector3.UP,-angle) puis translation native; coordonnées GLTF jeu."""
    x,y,z,a=nombres(pose,4,"pose")
    ox,oy,oz=nombres(origin,3,"origine commune")
    u,v,w=nombres(p,3,"sommet")
    c,s=cos(a),sin(a)
    return ox+x+c*u-s*w,oy+y+v,oz+z+s*u+c*w


def transform(tris,pose,origin=(0,0,0)):
    # Version batch : valider une fois puis appliquer à chaque sommet.
    x,y,z,a=nombres(pose,4,"pose")
    ox,oy,oz=nombres(origin,3,"origine commune")
    c,s=cos(a),sin(a)
    return [tuple((ox+x+c*u-s*w,oy+y+v,oz+z+s*u+c*w) for u,v,w in t) for t in tris]


def toolkit(path=None):
    if path is None:path=os.environ.get("AGENT_TOOLKIT")
    if not path:raise ValueError("Renseigner --toolkit ou AGENT_TOOLKIT")
    p=Path(path).resolve(strict=True)
    source=p/"tools/game-development/scene-3d"
    if not (source/"mesh_intersections.py").is_file():raise ValueError("Toolkit sans mesh_intersections.py")
    sys.path.insert(0,str(source))
    return importlib.import_module("mesh_intersections")


@dataclass(frozen=True)
class Occurrence:
    mesh:str
    index:int|None
    pose:tuple
    bb:tuple
    triangles:list

    @property
    def code(self):
        return self.mesh if self.index is None else f"{self.mesh}#{self.index}"


def limites(value):
    if not isinstance(value,(list,tuple)) or len(value)!=2:raise ValueError("Region [min,max] attendue")
    a,b=(nombres(v,3,"région") for v in value)
    if any(x>y for x,y in zip(a,b)):raise ValueError("Région inversée")
    return a,b


def prepare(meshes,series,contract,core):
    """Sélection explicite : aucune exclusion silencieuse des fenêtres ou luminaires."""
    if contract.get("schema")!=SCHEMA:raise ValueError("Schéma audit non pris en charge")
    if not isinstance(series,dict) or not series:raise ValueError("Plan sans séries")
    static=contract.get("static")
    if not isinstance(static,list) or not static or len(set(static))!=len(static):
        raise ValueError("Liste de maillages statiques distincts requise")
    if any(n in series for n in static):raise ValueError("Série déclarée statique")
    if any(n not in meshes for n in static):raise ValueError("Maillage statique inconnu")
    origin=nombres(contract.get("origin",(0,0,0)),3,"origine commune")
    excluded={}
    for e in contract.get("exclude_series",[]):
        prefix=e["prefix"];reason=e["reason"]
        if not isinstance(prefix,str) or not prefix or not isinstance(reason,str) or not reason.strip():
            raise ValueError("Toute exclusion doit être ciblée et motivée")
        matches=[n for n in series if n.startswith(prefix)]
        if not matches:raise ValueError(f"Préfixe d'exclusion absent: {prefix}")
        for n in matches:
            if n in excluded and excluded[n]!=reason:raise ValueError(f"Exclusions contradictoires pour {n}")
            excluded[n]=reason
    ids=[]
    for n,poses in series.items():
        if n not in meshes:raise ValueError(f"Serie sans maillage: {n}")
        if not isinstance(poses,list) or not poses:raise ValueError(f"Série sans pose: {n}")
        for idx,p in enumerate(poses):
            pose=nombres(p,4,"pose")
            if n not in excluded:
                t=transform(meshes[n],pose,origin)
                ids.append(Occurrence(n,idx,pose,core.bounds([p for tri in t for p in tri]),t))
    if not ids:raise ValueError("Aucune instance retenue")
    roots=[]
    for n in static:
        t=transform(meshes[n],(0,0,0,0),origin)
        roots.append(Occurrence(n,None,(0.,0.,0.,0.),core.bounds([p for tri in t for p in tri]),t))
    return ids,roots,excluded,origin


def make_tree(t,core):
    return core.Tree([(core.bounds(p),p) for p in t])


def diagnostic_pair(a,b,tree,core,allowed,limit):
    count=accept=tests=0;samples=[]
    relevant=[e for e in allowed if set(e["pair"])=={a.code,b.code}]
    if not core.overlaps(a.bb,b.bb):
        return None
    for t in a.triangles:
        for u in tree.candidates(core.bounds(t)):
            tests+=1
            points=list(core.crossings(t,u))
            if not points:continue
            # Toute traversée doit être dans une zone motivée de cette paire exacte.
            unmatched=[pt for pt in points if not any(core.inside(pt,e["region"]) for e in relevant)]
            if not unmatched:
                accept+=1;continue
            count+=1
            if len(samples)<limit:samples.append(unmatched[0])
    return {"a":a.code,"b":b.code,"candidate_triangle_pairs":tests,
            "unexplained_crossings":count,"allowed_crossings":accept,"samples":samples,
            "samples_truncated":count>len(samples)}


def audit(meshes,series,contract,core):
    ids,roots,excluded,origin=prepare(meshes,series,contract,core)
    limit=contract.get("max_samples",4)
    if type(limit) is not int or not 1<=limit<=100:raise ValueError("max_samples hors limites")
    allowed=[];codes={o.code for o in ids+roots}
    for v in contract.get("allowed",[]):
        pair=v["pair"];reason=v["reason"]
        if not isinstance(pair,list) or len(pair)!=2 or pair[0]==pair[1] or any(x not in codes for x in pair):
            raise ValueError("Paire d'exception inconnue")
        if not isinstance(reason,str) or not reason.strip():raise ValueError("Exception non motivée")
        allowed.append({"pair":pair,"reason":reason,"region":limites(v["region"])})
    root_trees={o.code:make_tree(o.triangles,core) for o in roots}
    dynamic_trees={};report={"schema":SCHEMA,"scope":
        "Traversées strictes non coplanaires entre poses et structure sélectionnée, et entre poses distinctes. Ni collision, ni contact coplanaire, ni contrôle interne, ni validation en jeu.",
        "origin":origin,"static":list(contract["static"]),"excluded_series":excluded,
        "retained_poses":len(ids),"series_count":len(series),"allowed":allowed,
        "static_aabb_pairs":0,"dynamic_aabb_pairs":0,"static_crossings":0,"dynamic_crossings":0,
        "allowed_crossings":0,"pairs_with_crossings":[]}
    def add(a,b,tree,kind):
        r=diagnostic_pair(a,b,tree,core,allowed,limit)
        if r is None:return
        report[f"{kind}_aabb_pairs"]+=1
        report[f"{kind}_crossings"]+=r["unexplained_crossings"]
        report["allowed_crossings"]+=r["allowed_crossings"]
        if r["unexplained_crossings"] or r["allowed_crossings"]:
            report["pairs_with_crossings"].append(r)
    for a in ids:
        for b in roots:
            if core.overlaps(a.bb,b.bb):add(a,b,root_trees[b.code],"static")
    for a,b in combinations(ids,2):
        if not core.overlaps(a.bb,b.bb):continue
        if b.code not in dynamic_trees:dynamic_trees[b.code]=make_tree(b.triangles,core)
        add(a,b,dynamic_trees[b.code],"dynamic")
    return report


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("glb",type=Path);parser.add_argument("plan",type=Path)
    parser.add_argument("contract",type=Path);parser.add_argument("--toolkit",type=Path)
    parser.add_argument("--report",type=Path)
    args=parser.parse_args()
    try:
        core=toolkit(args.toolkit)
        plan=json.loads(args.plan.read_text(encoding="utf-8-sig"))
        config=json.loads(args.contract.read_text(encoding="utf-8-sig"))
        g=core.GLB(args.glb)
        names=set(config.get("static",[]))|set(plan["series"])
        meshes={name:core.decoded(g,name) for name in sorted(names)}
        report=audit(meshes,plan["series"],config,core)
        report.update(glb_sha256=sha(args.glb),plan_sha256=sha(args.plan),contract_sha256=sha(args.contract))
        content=json.dumps(report,indent=2,sort_keys=True,ensure_ascii=False)+"\n"
        if args.report:args.report.write_text(content,encoding="utf-8")
        print(content)
        raise SystemExit(1 if report["static_crossings"] or report["dynamic_crossings"] else 0)
    except (OSError,ValueError,TypeError,KeyError,IndexError) as err:
        parser.error(str(err))


if __name__=="__main__":main()
