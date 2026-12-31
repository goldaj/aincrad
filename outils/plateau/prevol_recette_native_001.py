"""Read-only preflight of an authored ordinary E house, independent from real game QA.

Builds exact contracts and separate JSON reports. No publication, no PCK,
no native game/GPU, no changes to candidate files. Optional isolated Blender reexport.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time

SCHEMA="aincrad.prevol-recette/1"
RADIUS=.31
HEIGHT=1.79
MASK_MARGIN=.53


def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(1048576),b""):h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_bytes())


def write(path,obj):
    Path(path).write_text(json.dumps(obj,ensure_ascii=False,allow_nan=False,indent=2,sort_keys=True)+"\n","utf-8",newline="\n")


def vec(p,n):
    if not isinstance(p,(tuple,list)) or len(p)!=n or any(type(x) not in (int,float) or not math.isfinite(x) for x in p):
        raise ValueError(f"Expected {n} finite numbers: {p!r}")
    return tuple(map(float,p))


def inside(child,parent):
    try: Path(child).resolve().relative_to(Path(parent).resolve());return True
    except ValueError:return False


def unique_output(stage,sortie):
    stage,sortie=Path(stage).resolve(),Path(sortie).resolve()
    if inside(sortie,stage) or inside(stage,sortie) or sortie.exists():
        raise ValueError("Output must be new and outside candidate stage")
    sortie.mkdir(parents=True,exist_ok=False)
    return sortie


def paths(stage,key):
    if re.fullmatch(r"e[0-9]{5}",key) and int(key[1:])>0:expected=100000+int(key[1:])
    elif re.fullmatch(r"[rl][0-9]{4}",key):expected=(200000 if key[0]=="r" else 300000)+int(key[1:])
    else:raise ValueError("Ordinary E/R/L candidate key required")
    root=Path(stage).resolve()
    files={"plan":root/f"jeu/monde/interieurs_001_additions/{key}.json",
           "glb":root/f"jeu/art/interieurs_001/{key}.glb",
           "recipe":root/f"outils/plateau/interieur_{key}.py",
           "blend":root/f"sources/plateau/{key.upper()}.blend"}
    for f in files.values():
        if not inside(f,root) or not f.is_file():raise ValueError(f"Missing candidate file: {f.name}")
    for k in ("plan","recipe"):
        raw=files[k].read_bytes()
        if b"\r" in raw or raw.startswith(b"\xef\xbb\xbf") or not raw.endswith(b"\n"):raise ValueError("Candidate text must be canonical UTF8 LF")
        raw.decode("utf-8")
    compile(files["recipe"].read_text("utf-8"),str(files["recipe"]),"exec")
    p=read(files["plan"])
    if p.get("format")!="aincrad.interieur/1" or p.get("id")!=expected:raise ValueError("Wrong format or id")
    if p.get("annexes"):raise ValueError("Preflight covers single-bank ordinary candidates only")
    for f in ("parcours","stations","murs","pieces","volees"):
        if not isinstance(p.get(f),list) or not p[f]:raise ValueError(f"Required plan list {f}")
    for field in ("series","vues"):
        if not isinstance(p.get(field),dict) or not p[field]:raise ValueError(f"Required plan dictionary {field}")
    return files,p


def close(a,b,t=.00001):return abs(a-b)<=t


def rectangle_clip(a,b,xlo,xhi,zlo,zhi):
    """Does the open rectangle intersect the closed segment (nonempty interior)?"""
    t0,t1=0.,1.
    for u,v,lo,hi in ((a[0],b[0],xlo,xhi),(a[1],b[1],zlo,zhi)):
        d=v-u
        if d==0:
            if not lo<u<hi:return False
            continue
        r,s=sorted(((lo-u)/d,(hi-u)/d));t0=max(t0,r);t1=min(t1,s)
        if t0>=t1:return False
    return t0<t1


def flights(p):
    rows=[]
    for i,v in enumerate(p["volees"]):
        x,y,z,q,h,zz,w=vec(v,7)
        if abs(z-zz)>.001 or x==q or h<=y or not 1.173<=w:raise ValueError("Only horizontal-x ordinary flights supported")
        rows.append((i,x,y,z,q,h,zz,w))
    return rows


def relevant(y,f):return abs(y-f[2])<.02 or abs(y-f[5])<.02


def explicit_approach(a,b,f):
    """Only collinear, short extensions beyond designated foot or landing.
    Returns lower or upper; never suppresses a lateral/crossing segment."""
    _,x,y,z,q,h,zz,w=f
    if not close(a[1],z) or not close(b[1],z) or not close(a[2],b[2]):return None
    s=1 if q>x else -1
    for anchor,level,direction,label in ((x,y,-s,"lower"),(q,h,s,"upper")):
        if abs(a[2]-level)>.02:continue
        for end,other in ((a,b),(b,a)):
            if close(end[0],anchor):
                extension=(other[0]-anchor)*direction
                if MASK_MARGIN<=extension<=.95:return label
    return None


def strict_flights(p,route):
    rows=flights(p);bad=[];allowed={};n=0;transitions=[]
    for i,(a,b) in enumerate(zip(route,route[1:])):
        if not close(a[2],b[2]):
            if not any((close(a[0],f[1]) and close(b[0],f[4]) and abs(a[2]-f[2])<.02 and abs(b[2]-f[5])<.02 or close(b[0],f[1]) and close(a[0],f[4]) and abs(b[2]-f[2])<.02 and abs(a[2]-f[5])<.02) and close(a[1],f[3]) and close(b[1],f[6]) for f in rows):
                bad.append({"edge":i,"reason":"unrecognized_height_transition","from":a,"to":b})
            else:transitions.append(i)
            continue
        for f in rows:
            if not relevant(a[2],f):continue
            k,x,y,z,q,h,zz,w=f
            kind=explicit_approach(a,b,f)
            if kind:
                allowed.setdefault(i,[]).append({"flight":k,"kind":kind});continue
            n+=1
            if rectangle_clip(a,b,min(x,q)-MASK_MARGIN,max(x,q)+MASK_MARGIN,z-w/2-MASK_MARGIN,z+w/2+MASK_MARGIN):
                bad.append({"edge":i,"flight":k,"from":a,"to":b})
    return {"horizontal_tests":n,"violations":bad,"explicit_approach":allowed,"height_transitions":transitions}


def analytic(p):
    route=[(0.,-float(p["accueil"]),0.)]+[vec(x,3) for x in p["parcours"]]
    walls=[vec(x,6) for x in p["murs"]];floors=[vec(x,5) for x in p["pieces"]];stairs=flights(p)
    stations=[];keys=set()
    for n,*v in p["stations"]:
        if n in keys or not isinstance(n,str):raise ValueError("Duplicate or invalid station")
        keys.add(n);stations.append((n,vec(v,3)))
    def support(x,z,y):
        if any(abs(y-yy)<.04 and abs(x-cx)<=w/2+.02 and abs(z-cz)<=dep/2+.02 for cx,cz,w,dep,yy in floors):return True
        return any(min(px,qx)-.02<=x<=max(px,qx)+.02 and abs(z-pz)<=w/2-.15 and abs(y-py-(qy-py)*(x-px)/(qx-px))<.06 for _,px,py,pz,qx,qy,qz,w in stairs)
    def hits(x,z,y):
        return [v for v in walls for cx,cz,w,dep,lo,h in [v] if lo+h>=y+.025 and lo<y+1.83 and math.hypot(max(abs(x-cx)-w/2,0),max(abs(z-cz)-dep/2,0))<.225]
    bad_count=0;witness=[];dist=0.;samples=0
    for i,(a,b) in enumerate(zip(route,route[1:])):
        l=math.dist(a,b);dist+=l;n=max(1,math.ceil(l/.10))
        for k in range(n+1):
            q=tuple(x+(y-x)*k/n for x,y in zip(a,b));samples+=1
            b0=hits(*q);s=support(*q)
            if b0 or not s:
                bad_count+=1
                if len(witness)<30:witness.append({"edge":i,"point":q,"walls":b0,"support":s})
    missing=[n for n,v in stations if not any(math.dist(v,q)<.001 for q in route)]
    station_errors=[n for n,v in stations if hits(*v) or not support(*v)]
    return route,{"distance_m":dist,"samples":samples,"station_count":len(stations),"missing_stations":missing,
                  "station_errors":station_errors,"errors":bad_count,"witness":witness,"return_to_start":math.dist(route[0],route[-1])<.001,
                  "strict_flights":strict_flights(p,route)}


def capsule_contract(p,route):
    return {"schema":"capsule-route-diagnostic/1","collision_meshes":["Appuis_0"],"radius":RADIUS,
            "height":HEIGHT,"probe_radius":.34,"step":.05,"grid_cell":.55,"support_tolerance":.025,
            "stations":[{"id":n,"foot":[x,y,z]} for n,x,z,y in p["stations"]],
            "route":[[x,y,z] for x,z,y in route]}


def capsule_summary(report,route,strict):
    flagged={int(e["index"]):e for e in report["edges"] if e["measure"]=="within_capsule_radius"}
    lower={int(k) for k,v in strict["explicit_approach"].items() if any(x["kind"]=="lower" for x in v)}
    malformed=[i for i in flagged if not 0<=i<len(route)-1]
    if malformed:raise ValueError("Unexpected capsule edges")
    return {"station_hits":[n for n,v in report["station_results"].items() if v["measure"]=="within_capsule_radius"],
            "lower_approach_hits":sorted(set(flagged)&lower),"other_horizontal_hits":sorted(set(flagged)-lower),
            "height_skipped":sum(e["measure"]=="skipped_height_transition" for e in report["edges"])}


def objects(p,g,decorative):
    meshes=set(g.meshes);used=set(p["series"])
    if not used<=meshes or "Appuis_0" not in meshes:raise ValueError("Unknown series or missing Appuis")
    if not set(decorative)<=used:raise ValueError("Unknown decorative series")
    result=[];excluded=[{"mesh":"Appuis_0","reason":"Invisible collision geometry"}]
    for n in sorted(meshes):
        if n=="Appuis_0":continue
        if n in used:
            for i,v in enumerate(p["series"][n]):
                x,y,z,a=vec(v,4)
                # Native Basis(UP,-a); toolkit camera local_ray uses right-handed +Y.
                result.append({"id":f"{n}#{i}","mesh":n,
                   "role":"window" if n.startswith("SerieCroisee") else ("decor" if n in decorative else "furniture"),
                   "translation":[x,y,z],"yaw":(-a if a!=0. else a)})
        else:result.append({"id":n,"mesh":n,"role":"architecture"})
    return result,excluded


def camera_contract(p,g,focus,deco):
    result,excluded=objects(p,g,deco)
    if set(focus)!=set(p["vues"]):raise ValueError("Focus declaration must cover each view exactly")
    byid={a["id"]:a for a in result};views=[]
    for key,v in sorted(p["vues"].items()):
        v=vec(v,8)
        f=focus[key]
        if f is None:ids=[]
        elif f in byid:ids=[f]
        elif isinstance(f,str):
            candidates=[o for o in result if o["mesh"]==f and "translation" in o]
            if not candidates:raise ValueError(f"Unresolved camera focus: {key}: {f}")
            ids=[min(candidates,key=lambda o:(math.dist(o["translation"],v[3:6]),o["id"]))["id"]]
        else:raise ValueError("Focus must be exact instance, series mesh or explicitly null")
        views.append({"id":key,"eye":v[:3],"target":v[3:6],"fov_vertical_deg":v[6],"aspect":16/9,"focus_ids":ids})
    return {"schema":"camera-diagnostic/1","grid":[33,19],"close_distance":.6,
            "objects":result,"excluded_meshes":excluded,"views":views}


def posed_bounds(p,g,decorative):
    rows=[]
    for name,poses in sorted(p["series"].items()):
        if name.startswith("SerieCroisee") or name in decorative:continue
        pts=[v for pr in g.meshes[name]["primitives"] for v in g.accessor(pr["attributes"]["POSITION"],True)]
        if not pts:raise ValueError("Empty furniture")
        for i,v in enumerate(poses):
            x,y,z,a=vec(v,4);c,s=math.cos(a),math.sin(a)
            world=[(x+u*c-w*s,y+v,z+u*s+w*c) for u,v,w in pts]
            mn=[min(v[k] for v in world) for k in range(3)];mx=[max(v[k] for v in world) for k in range(3)]
            fits=[]
            for j,(cx,cz,w,dep,lo,h) in enumerate(p["murs"]):
                box=[cx-w/2,lo,cz-dep/2,cx+w/2,lo+h,cz+dep/2]
                if abs(lo-y)>.025:continue
                overflow=max(0.,*[a-b for a,b in zip(box[:3],mn)],*[a-b for a,b in zip(mx,box[3:])])
                if overflow>.0001:continue
                # Avoid crediting an encompassing wall or room; require close
                # dimensions and all six faces within a conservative .08 m.
                excess=max(*[b-a for a,b in zip(box[:3],mn)],*[a-b for a,b in zip(box[3:],mx)])
                if excess<=.08:fits.append({"wall_index":j,"bounds":box,"overflow":overflow,"excess":excess})
            rows.append({"mesh":name,"pose":i,"min":mn,"max":mx,"fits":fits,"unique":len(fits)==1})
    return rows


def shape_report(p,g,refs,GLB,deco):
    def signatures(obj,names):
        return [{"mesh":n,**obj.shape(n)} for n in sorted(names)]
    primary=signatures(g,[n for n in p["series"] if not n.startswith("SerieCroisee") and n not in deco])
    a={v["shape_sha256"] for v in primary}
    results=[]
    for r in refs:
        path=Path(r).resolve();other=GLB(path)
        # Exact candidate shape set, not infer all furniture from non-series.
        ns=[n for n in other.meshes if n.startswith("Serie") and not n.startswith("SerieCroisee")]
        b={v["shape_sha256"] for v in signatures(other,ns)}
        results.append({"path":str(path),"sha256":sha(path),"count":len(b),"overlap":sorted(a&b)})
    return {"primary":primary,"distinct":len(a),"comparisons":results,
            "scope":"Normalized triangle signatures; no aesthetic verdict; rotation/retriangulation not normalized"}


def pose_contract(g,p,kind):
    guards=sorted(n for n in g.meshes if n.startswith("Garde"))
    static=["Pans_0","Boiseries_0","Degres_0","Solives_0","Suspensions_0"]+guards
    if not guards or not set(static)<=set(g.meshes):raise ValueError("Expected structural mesh set")
    return {"schema":"aincrad.audit-poses/1","static":static if kind=="static" else guards,
            "exclude_series":[{"prefix":"SerieCroisee","reason":"Encased windows; compare separately against other poses and guards"}] if kind=="static" else [],
            "allowed":[],"max_samples":8}


def run_tool(cmd,out,name,env=None):
    begin=time.perf_counter()
    res=subprocess.run([str(x) for x in cmd],stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
    (out/f"{name}.stdout.log").write_bytes(res.stdout)
    (out/f"{name}.stderr.log").write_bytes(res.stderr)
    return {"command":[str(x) for x in cmd],"returncode":res.returncode,"seconds":time.perf_counter()-begin,
            "stdout_sha256":sha(out/f"{name}.stdout.log"),"stderr_sha256":sha(out/f"{name}.stderr.log")}


def check_json_file(path,asset_sha,plan_sha=None):
    report=read(path)
    if report.get("error"):raise ValueError(str(report["error"]))
    if report.get("asset_sha256",report.get("glb_sha256"))!=asset_sha:raise ValueError("Report asset hash mismatch")
    if plan_sha is not None and report.get("plan_sha256")!=plan_sha:raise ValueError("Report plan hash mismatch")
    return report



# Optional diagnostics have their own status, never a native or publication gate.
def identity_meshes(g,names):
    """Refuse ambiguous/unbaked GLB node transforms for local-axis diagnostics.

    One mesh per named node, one active root occurrence, no parent, no
    animation, skin, weights, transform-bearing extensions or morph targets.
    Explicit identity TRS/matrix is permitted without tolerance.
    """
    doc=g.document
    if doc.get("animations") or doc.get("skins"):raise ValueError("Optional diagnostics require static unskinned geometry")
    nodes=doc.get("nodes",[]);meshes=doc.get("meshes",[]);scenes=doc.get("scenes",[])
    if not all(isinstance(v,list) and all(isinstance(x,dict) for x in v) for v in (nodes,meshes,scenes)):
        raise ValueError("Invalid GLB scene arrays")
    active=doc.get("scene",0)
    if type(active) is not int or not 0<=active<len(scenes):raise ValueError("No unambiguous active GLB scene")
    roots=scenes[active].get("nodes",[])
    if not isinstance(roots,list) or any(type(i) is not int or not 0<=i<len(nodes) for i in roots):raise ValueError("Invalid scene roots")
    if any(not isinstance(n.get("children",[]),list) or any(type(i) is not int or not 0<=i<len(nodes) for i in n.get("children",[])) for n in nodes):raise ValueError("Invalid node children")
    ident={"translation":(0,0,0),"rotation":(0,0,0,1),"scale":(1,1,1),
           "matrix":(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1)}
    for name in names:
        ids=[i for i,m in enumerate(meshes) if m.get("name")==name]
        if len(ids)!=1:raise ValueError("Unknown or ambiguous mesh "+name)
        who=[i for i,n in enumerate(nodes) if n.get("mesh")==ids[0]]
        if len(who)!=1:raise ValueError("Expected one baked node for "+name)
        i=who[0];node=nodes[i]
        if roots.count(i)!=1 or any(i in n.get("children",[]) for n in nodes):
            raise ValueError("Expected one unparented active root for "+name)
        if node.get("children") or any(k in node for k in ("skin","weights","extensions")) or any(k in meshes[ids[0]] for k in ("weights","extensions")) or any(pr.get("targets") or pr.get("extensions") for pr in meshes[ids[0]].get("primitives",[])):
            raise ValueError("Unsupported node/mesh transform or deformation for "+name)
        if "matrix" in node and any(k in node for k in ("translation","rotation","scale")):
            raise ValueError("Conflicting GLB transform for "+name)
        for k,v in ident.items():
            if k in node and vec(node[k],len(v))!=v:raise ValueError("Nonidentity GLB "+k+" for "+name)


FOOT_PARAMETERS={"radius":RADIUS,"height":HEIGHT,"eye_height":1.67,
                 "eye_support_tolerance":.23,"foot_ray_half":.128,
                 "head_ray":.133,"max_downward":30,
                 "minimum_eye_normal_y":.75,"minimum_foot_normal_y":.661,
                 "capsule_lift":.023,"grid_cell":.55}
COPLANAR_PARAMETERS={"plane_eps":1e-6,"min_area":1e-6,
                     "max_pairs":2000000,"max_plane_pairs":5000000}


def view_feet_contract(p,g):
    identity_meshes(g,["Appuis_0"])
    if "Appuis_0" in p["series"]:raise ValueError("Collision mesh must not be instanced in plan")
    views=[{"id":name,"eye":vec(v,8)[:3]} for name,v in sorted(p["vues"].items())]
    if not views:raise ValueError("No authored views")
    return {"schema":"view-feet-diagnostic/1","collision_meshes":["Appuis_0"],**FOOT_PARAMETERS,"views":views}


def view_feet_summary(report,contract,contract_sha,asset_sha):
    if (report.get("schema")!="view-feet-diagnostic/1" or report.get("asset_sha256")!=asset_sha or
            report.get("contract_sha256")!=contract_sha or report.get("parameters")!=FOOT_PARAMETERS or
            report.get("collision_meshes")!=contract["collision_meshes"]):
        raise ValueError("View-feet report identity/contract mismatch")
    goals={v["id"]:tuple(v["eye"]) for v in contract["views"]}
    views=report["views"]
    if set(views)!=set(goals):raise ValueError("View-feet report coverage mismatch")
    warnings={}
    for name,v in views.items():
        if vec(v["eye"],3)!=goals[name]:raise ValueError("View-feet report eye mismatch")
        items=v["warnings"]
        if not isinstance(items,list) or any(not isinstance(x,str) or not x for x in items) or len(items)!=len(set(items)):
            raise ValueError("Invalid warning codes")
        if items:warnings[name]=items
    listed=report["warning_views"]
    if not isinstance(listed,list) or any(not isinstance(x,str) for x in listed) or sorted(listed)!=sorted(warnings):raise ValueError("View-feet warning summary mismatch")
    if not isinstance(report["limitation"],str) or not report["limitation"]:raise ValueError("Missing view-feet limitation")
    return {"views":len(goals),"warnings":warnings,"warning_count":sum(map(len,warnings.values())),
            "warning_views":sorted(warnings),"limitation":report["limitation"]}


def coplanar_summary(report,names,asset_sha):
    if (report.get("schema")!="coplanar-axis-probe/1" or report.get("glb_sha256")!=asset_sha or
            report.get("parameters")!=COPLANAR_PARAMETERS or set(report["meshes"])!=set(names)):
        raise ValueError("Coplanar report identity/selection mismatch")
    results={}
    for name,v in report["meshes"].items():
        w=v["warnings"]
        if not isinstance(w,list) or type(v["warning_count"]) is not int or len(w)!=v["warning_count"]:
            raise ValueError("Coplanar warning count mismatch")
        areas={True:[],False:[]}
        for item in w:
            facing=item["same_facing"];area=item["area_m2"]
            if type(facing) is not bool or type(area) not in (int,float) or not math.isfinite(area) or area<=0:
                raise ValueError("Invalid coplanar witness")
            areas[facing].append(area)
        if not math.isclose(sum(areas[True])+sum(areas[False]),v["positive_area_sum_m2_nonunion"],rel_tol=1e-9,abs_tol=1e-12):
            raise ValueError("Coplanar area summary mismatch")
        results[name]={"same_facing_pairs":len(areas[True]),"opposite_facing_pairs":len(areas[False]),
                       "same_facing_area_sum_m2_nonunion":sum(areas[True]),"opposite_facing_area_sum_m2_nonunion":sum(areas[False])}
    return {"meshes":results,"same_facing_pairs":sum(v["same_facing_pairs"] for v in results.values()),
            "limitation":"Intra-mesh local axis-aligned near-coplanar triangles only; positive areas summed per pair, not union. Opposite contact may be intentional. Not native z-fighting or artistic approval."}


def optional_advisories(a,tool,p,glb,files,asset_sha,out,tools,states,runlog):
    # No extra default states or commands: historical unrequested path intact.
    names=getattr(a,"coplanar_mesh",None) or []
    jobs=[]
    if getattr(a,"foot_diagnostic",False):
        jobs.append(("view-feet",("view_feet_diagnostic.py","mesh_support_gap.py","capsule_route.py")))
    if names:jobs.append(("coplanar",("coplanar_axis_probe.py",)))
    for kind,dependencies in jobs:
        state={"flagged":None,"advisory_only":True,"status":"not_run"}
        states[kind]=state
        try:
            # Hash optional and indirect common modules exactly; fail visibly
            # if a concurrently edited toolkit changes during the call.
            deps=dependencies+("scene_assets.py","mesh_intersections.py","interior_audit.py")
            pinned={n:sha(tool/n) for n in deps}
            if any(n in tools and tools[n]!=h for n,h in pinned.items()):
                raise ValueError("Toolkit dependency changed before optional diagnostic")
            tools.update(pinned)
            result=out/f"{kind}.json"
            if kind=="view-feet":
                cfg=view_feet_contract(p,glb);contract=out/"view-feet-contract.json";write(contract,cfg)
                cmd=[sys.executable,tool/dependencies[0],files["glb"],contract,"--out",result]
            else:
                if len(names)>24 or len(names)!=len(set(names)) or any(not isinstance(n,str) or not n or n.startswith("-") for n in names):
                    raise ValueError("Select 1–24 different exact mesh names")
                identity_meshes(glb,names)
                cmd=[sys.executable,tool/dependencies[0],files["glb"],"--out",result]
                for n in names:cmd+=["--mesh",n]
                for k,v in COPLANAR_PARAMETERS.items():cmd+=["--"+k.replace("_","-"),str(v)]
            runlog[kind]=run_tool(cmd,out,kind)
            if runlog[kind]["returncode"]!=0:raise ValueError("Diagnostic returned nonzero; see separate logs")
            if any(sha(tool/n)!=h for n,h in pinned.items()):raise ValueError("Toolkit changed during optional diagnostic")
            report=read(result)
            summary=(view_feet_summary(report,cfg,sha(contract),asset_sha) if kind=="view-feet" else coplanar_summary(report,names,asset_sha))
            state.update(status="completed",**summary)
        except (OSError,ValueError,TypeError,KeyError,IndexError) as e:
            # An optional diagnostic failure must be visible and must not hide
            # standard preflight results or falsely imply a passed check.
            state.update(status="unavailable",reason=str(e))

def do_work(a):
    files,p=paths(a.stage,a.key);out=unique_output(a.stage,a.sortie);a._output_created=True
    before={n:{"sha256":sha(f),"size":f.stat().st_size} for n,f in files.items()}
    toolkit=a.toolkit.resolve();tool=toolkit/"tools/game-development/scene-3d"
    names=("interior_audit.py","mesh_intersections.py","capsule_route.py","camera_diagnostic.py")
    tools={n:sha(tool/n) for n in names}
    tools["orchestrator"]=sha(Path(__file__))
    tools["posed_audit"]=sha(a.posed_audit)
    if a.spike_audit:tools["spike_audit"]=sha(a.spike_audit)
    if a.blender:tools["blender"]=sha(a.blender);tools["exporter"]=sha(a.exporter)
    sys.path.insert(0,str(tool))
    from interior_audit import GLB
    glb=GLB(files["glb"]);deco=set(a.decorative or [])
    if not deco<=set(p["series"]):raise ValueError("Unknown decorative series")
    states={};runlog={}
    route,diag=analytic(p);write(out/"analytic.json",diag)
    states["analytic"]={"flagged":bool(diag["errors"] or diag["station_errors"] or diag["missing_stations"] or not diag["return_to_start"] or diag["strict_flights"]["violations"])}
    bounds=posed_bounds(p,glb,deco);write(out/"bounds.json",bounds);states["bounds"]={"flagged":any(not v["unique"] for v in bounds),"pose_count":len(bounds)}
    shapes=shape_report(p,glb,a.reference or [],GLB,deco);write(out/"shapes.json",shapes);states["shapes"]={"flagged":shapes["distinct"]!=len(shapes["primary"]) or any(v["overlap"] for v in shapes["comparisons"]),"distinct":shapes["distinct"]}
    asset_sha=before["glb"]["sha256"];plan_sha=before["plan"]["sha256"]
    for kind in ("static","dynamic"):
        contract=out/f"poses-{kind}-contract.json";result=out/f"poses-{kind}.json";write(contract,pose_contract(glb,p,kind))
        name=f"poses-{kind}"
        runlog[name]=run_tool([sys.executable,a.posed_audit,files["glb"],files["plan"],contract,"--toolkit",toolkit,"--report",result],out,name)
        report=check_json_file(result,asset_sha,plan_sha);states[name]={"flagged":bool(report["static_crossings"] or report["dynamic_crossings"] or runlog[name]["returncode"]),"retained_poses":report["retained_poses"]}
    cc=out/"capsule-contract.json";write(cc,capsule_contract(p,route));runlog["capsule"]=run_tool([sys.executable,tool/"capsule_route.py",files["glb"],cc],out,"capsule")
    capsule=check_json_file(out/"capsule.stdout.log",asset_sha)
    cs=capsule_summary(capsule,route,diag["strict_flights"]);states["capsule"]={"flagged":bool(cs["station_hits"] or cs["other_horizontal_hits"] or runlog["capsule"]["returncode"]),**cs}
    focus=read(a.focus);cfg=camera_contract(p,glb,focus,deco);ca=out/"camera-contract.json";write(ca,cfg)
    runlog["camera"]=run_tool([sys.executable,tool/"camera_diagnostic.py",files["glb"],ca],out,"camera")
    cam=check_json_file(out/"camera.stdout.log",asset_sha);goals={v["id"]:v["focus_ids"] for v in cfg["views"]}
    missed=[k for k,v in cam["views"].items() if goals[k] and (not v["center"] or v["center"]["object_id"] not in goals[k])]
    states["camera"]={"flagged":bool(missed or runlog["camera"]["returncode"]),"center_missed":missed,"declared_architecture":[k for k in goals if not goals[k]],"near_fraction_max":max(v["near_fraction"] for v in cam["views"].values())}
    if a.spike_audit:
        result=out/"spike.json"
        runlog["spike"]=run_tool([sys.executable,a.spike_audit,files["glb"],"--toolkit",tool,"--out",result],out,"spike")
        spike=read(result)
        if spike.get("sha256")!=asset_sha or spike.get("schema")!="mesh-spike-fan-advisory/1":raise ValueError("Spike report identity mismatch")
        states["spike"]={"flagged":bool(spike["count"] or runlog["spike"]["returncode"]),"count":spike["count"],"scope":spike["scope"]}
    else:states["spike"]={"flagged":None,"not_run":"No explicit advisory spike script supplied"}
    # Native spawn camera yaw and pitch must agree with authored arrival view;
    # outside this tolerance flag only, since runtime/render still decides.
    v=p["vues"]["entree"];dx,dy,dz=(v[i+3]-v[i] for i in range(3));yaw=math.atan2(-dx,-dz);pitch=math.atan2(dy,math.hypot(dx,dz))
    yd=abs(math.atan2(math.sin(yaw-float(p.get("orientation_accueil",0.))),math.cos(yaw-float(p.get("orientation_accueil",0.)))))
    pd=abs(pitch-float(p.get("regard",-.048)))
    states["arrival_orientation"]={"flagged":yd>.035 or pd>.035,"yaw_difference_rad":yd,"pitch_difference_rad":pd}
    if a.blender:
        reexport=out/"reexport";reexport.mkdir()
        env=dict(os.environ,AGENT_TOOLKIT=str(toolkit),PYTHONDONTWRITEBYTECODE="1")
        runlog["reexport"]=run_tool([a.blender,"-b","--factory-startup","--threads","1","--python-exit-code","1","--python",a.exporter,"--",files["blend"],reexport],out,"reexport",env)
        exact=reexport/f"jeu/art/interieurs_001/{a.key}.glb"
        states["reexport"]={"flagged":runlog["reexport"]["returncode"]!=0 or not exact.is_file() or sha(exact)!=asset_sha,"sha256":sha(exact) if exact.is_file() else None}
    else:states["reexport"]={"flagged":None,"not_run":"No Blender/exporter supplied"}
    optional_advisories(a,tool,p,glb,files,asset_sha,out,tools,states,runlog)
    after={n:{"sha256":sha(f),"size":f.stat().st_size} for n,f in files.items()}
    if before!=after:raise ValueError("Candidate changed during preflight")
    reports={str(f.relative_to(out)):sha(f) for f in sorted(out.rglob("*")) if f.is_file()}
    result={"schema":SCHEMA,"candidate":a.key,"input_files":before,"tools":tools,"focus_sha256":sha(a.focus),
            "decorative":sorted(deco),"states":states,"commands":runlog,"report_sha256":reports,
            "advisory_only":True,"game_qa_passed":False,"visual_qa_passed":False,"publication_allowed":False}
    write(out/"receipt.json",result);return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage",type=Path,required=True);parser.add_argument("--key",required=True)
    parser.add_argument("--sortie",type=Path,required=True);parser.add_argument("--toolkit",type=Path,required=True)
    parser.add_argument("--posed-audit",type=Path,required=True);parser.add_argument("--focus",type=Path,required=True)
    parser.add_argument("--reference",type=Path,action="append");parser.add_argument("--decorative",action="append")
    parser.add_argument("--blender",type=Path);parser.add_argument("--exporter",type=Path)
    parser.add_argument("--spike-audit",type=Path,help="Explicit optional compatible fan heuristic script")
    parser.add_argument("--foot-diagnostic",action="store_true",help="Optional baked Appuis camera/support/capsule advisory; all views, no native bypass")
    parser.add_argument("--coplanar-mesh",action="append",help="Optional exact mesh name for local-axis coplanar advisory (repeat; 1–24; fixed budgets)")
    a=parser.parse_args()
    if bool(a.blender)!=bool(a.exporter):parser.error("--blender and --exporter required together")
    try:
        r=do_work(a)
        brief={"candidate":a.key,"flags":[k for k,v in r["states"].items() if v["flagged"] is True],"native_qa":False,"receipt":str(a.sortie/"receipt.json")}
        advisory={k:{"status":v["status"],**({"reason":v["reason"]} if "reason" in v else {}),
                      **({"warning_count":v["warning_count"]} if "warning_count" in v else {}),
                      **({"same_facing_pairs":v["same_facing_pairs"]} if "same_facing_pairs" in v else {})}
                  for k,v in r["states"].items() if k in ("view-feet","coplanar")}
        if advisory:brief["optional_advisories"]=advisory
        print(json.dumps(brief,ensure_ascii=False));return 0
    except (OSError,ValueError,TypeError,KeyError,IndexError) as e:
        if getattr(a,"_output_created",False):
            write(a.sortie/"failure.json",{"schema":SCHEMA,"candidate":a.key,"error":str(e),"advisory_only":True,"game_qa_passed":False,"visual_qa_passed":False,"publication_allowed":False})
        print(str(e),file=sys.stderr);return 2

if __name__=="__main__":raise SystemExit(main())
