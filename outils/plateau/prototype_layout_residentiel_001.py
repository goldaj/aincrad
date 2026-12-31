"""Prototype hors jeu : implantation résidentielle sur cotes Cite existantes.

Aucune scène/GLB/entrée publiée. Les bornes de circulation 2D et les témoins
de mobilier réels servent uniquement à filtrer les propositions avant création.
"""
from __future__ import annotations

import argparse
from collections import Counter, deque
import csv
import hashlib
import importlib.util
import itertools
import json
import math
from pathlib import Path
import random
import time

# IDs du panel préinscrit : dix coques distinctes dimensionnées, hors des
# premiers candidats authored. Topologie étroite E00103 adaptée en v5 après
# 3 échecs documentés. 5/5 coques de 2/3 étages.
PANEL = {
 "E00107":((1,1),(1,1)), "E00190":((1,2),(1,1)),
 "E00144":((2,2),(1,2)), "E00110":((1,2),(2,2)),
 "E00120":((2,2),(2,2)), "E00116":((1,1),(1,2),(1,1)),
 "E00117":((1,2),(2,2),(1,1)), "E00109":((2,2),(1,1),(1,2)),
 "E00127":((1,1),(2,2),(2,2)), "E00103":((1,1),(1,1),(1,1)),
}
# E00103 conserve son identité; le programme plus compact est explicite.
RADIUS=.34
GRID=.20
WALL=.16
DOOR=1.10
GAP=.18


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def filehash(path):
    # Entrées textuelles seulement : empreinte canonique LF, stable sous autocrlf.
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n",b"\n")).hexdigest()


def charger_semantique(path):
    spec=importlib.util.spec_from_file_location("semantic_layout",path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def coque(row):
    modele=row["model"]
    if not modele.startswith("Cite") or not modele[4:].isdigit() or row["status"]!="a_faire":
        raise ValueError("Coque ordinaire Cite non disponible")
    v=int(modele[4:]); n=int(row["storeys"])
    if n!=2+v%2:raise ValueError("Étages différents de la famille")
    w,d,sx,sy,sz=[float(row[k]) for k in ("shell_width","shell_depth","sx","sy","sz")]
    if abs(float(row["door_local_x"]))>.01 or min(w,d)<6 or min(sx,sy,sz)<=0 or float(row["door_width"])<2*RADIUS+.2:
        raise ValueError("Coque/porte hors contrat du prototype")
    h=float(row["ground_storey_height"]);h2=float(row["upper_storey_height"])
    levels=[0,h]+([h+h2] if n==3 else [])
    expected=(3.829,3.737,4.031,3.591)[v%4]*sy
    if abs(h-expected)>.01 or abs(h2-3.11*sy)>.01:raise ValueError("Hauteurs source incompatibles")
    # bati_maisons.maison : largeur du corps sans avant-toit, 3.87 m
    # de cadence, front impair, latéraux 2; 1.37 m ou 0.426 pas.
    bays=[]
    for i,y in enumerate(levels):
        for side in range(4):
            span=w if side%2==0 else d; scale=sx if side%2==0 else sz
            steps=max(2, round(span/scale/3.87))
            if side==0 and steps%2==0:steps+=1
            if side%2:steps=2
            step=span/steps
            width=min(1.37*scale,step*.426)
            for k in range(steps):
                if i==0 and side==0 and k==steps//2:continue
                center=(k+.5)*step-span/2
                if side%2: center-=d/2
                bays.append({"level":i,"side":side,"u":center,"width":width,
                             "height_conservative":1.482*sy,"height_nominal_near":(1.481 if i==0 else 1.376)*sy,"y":y+(1.937 if i==0 else 1.548)*sy})
    return {"id":row["origin"],"model":modele,"w":w,"d":d,"floors":levels,
            "door_width":float(row["door_width"]),"door_height":float(row["door_height"]),
            "threshold":[float(row["threshold_x"]),float(row["threshold_z"])],
            "outward":[float(row["outward_x"]),float(row["outward_z"])],"bays":bays,
            "source_dimensions":{k:row[k] for k in ("sx","sy","sz","shell_width","shell_depth","ground_storey_height","upper_storey_height","storeys","door_width","door_height","door_local_x","door_local_z","model","threshold_x","threshold_z","outward_x","outward_z")}}


def bounds(a,b,step=.1):
    return [round(a+i*step,8) for i in range(math.floor((b-a)/step)+1)]


def hall_width(c):
    w=c["w"]
    # Hall central assez large pour une cage à deux volées. Murs alignés
    # sur des meneaux libres en façade/contre-façade, tous les niveaux.
    candidates=[]
    for b in bounds(2.35,w/2-3.25,.04):
        if all(abs(abs(win["u"])-b)>win["width"]/2+WALL/2+.12
               for win in c["bays"] if win["side"]%2==0):
            candidates.append(b)
    if not candidates:raise ValueError("Aucun alignement de cloison compatible avec les baies")
    return min(candidates,key=lambda b:abs(b-2.55))


def stair(c,hall):
    d=c["d"]; rises=[b-a for a,b in zip(c["floors"],c["floors"][1:])]
    vols=[]
    for h in rises:
        n=math.ceil(h/.19); a=n//2;b=n-a
        run=(max(a,b)-1)*.25
        vols.append({"rise":h,"risers":[a,b],"riser":h/n,"tread":.25,"run":run,
                     "landing":1.25,"flight_width":1.18,"headroom":"non_verifie_3d"})
    width=2.65
    length=max(v["run"]+v["landing"] for v in vols)
    rect=(-width/2,-d+.30,width/2,-d+.30+length)
    if rect[0]<-hall+.14 or rect[2]>hall-.14 or rect[3]>-.95:raise ValueError("Cage incompatible")
    return {"bounds":list(rect),"flights":vols,"landing_front":[0,rect[3]+.82]}


def partages(c,side,nb):
    d=c["d"]
    if nb==1:return []
    if nb!=2:raise ValueError("Prototype limité à une ou deux pièces par aile")
    valid=[z for z in bounds(-d+.30+3.0,-.30-3.0,.04)
           if all(abs(win["u"]-z)>win["width"]/2+WALL/2+.12
                  for win in c["bays"] if win["side"]==side)]
    if not valid:raise ValueError("Aucun refend compatible avec les pignons")
    return [min(valid,key=lambda z:abs(z+d/2))]


def reserve_baie(c,level,room):
    # Zone conservatrice 2D: aucune emprise de mobilier dans l'embrasure
    # intérieure, même s'il est plus bas que l'allège.
    x0,z0,x1,z1=room
    out=[]
    for b in c["bays"]:
        if b["level"]!=level:continue
        u,w,s=b["u"],b["width"]/2+.12,b["side"]
        if s==0 and z1>-.35:r=(u-w,z1-.42,u+w,z1)
        elif s==2 and z0<-c["d"]+.35:r=(u-w,z0,u+w,z0+.42)
        elif s==1 and x1>c["w"]/2-.35:r=(x1-.42,u-w,x1,u+w)
        elif s==3 and x0<-c["w"]/2+.35:r=(x0,u-w,x0+.42,u+w)
        else:continue
        r=(max(x0,r[0]),max(z0,r[1]),min(x1,r[2]),min(z1,r[3]))
        if r[0]<r[2] and r[1]<r[3]:out.append(r)
    return out


# Les usages sont des propositions ludiques originales, jamais des lieux
# attribués à SAO. La liste est adaptée à la topologie, dans l'ordre aile
# gauche puis droite, pièces de l'arrière à l'avant.
USAGES = {
 "E00107":("couple",(("salon","cuisine"),("chambre","lecture"))),
 "E00190":("couple",(("salon","reserve","cuisine"),("chambre","lecture"))),
 "E00144":("artisan",(("atelier","boutique","stock","accueil"),("chambre","lecture","reserve"))),
 "E00110":("artisan",(("atelier","stock","boutique"),("chambre","lecture","reserve","salle"))),
 "E00120":("guilde",(("commune","briefing","accueil","stock"),("dortoir","equipement","repos","lecture"))),
 "E00116":("guilde",(("commune","accueil"),("briefing","stock","equipement"),("dortoir","repos"))),
 "E00117":("aventuriers",(("equipement","preparation","stock"),("repos","chambre","lecture","reserve"),("chambre","salle"))),
 "E00109":("aventuriers",(("equipement","preparation","stock","salle"),("repos","chambre"),("chambre","lecture","reserve"))),
 "E00127":("famille",(("salon","cuisine"),("chambre_parents","chambre_enfant","lecture","salle"),("chambre_enfant","reserve","chambre","lecture"))),
 "E00103":("famille",(("salon","cuisine"),("chambre_parents","chambre_enfant"),("lecture","reserve"))),
}
REQUIRED = {
 "couple":{"salon","cuisine","chambre"},
 "artisan":{"atelier","boutique","stock","chambre"},
 "guilde":{"commune","briefing","stock","dortoir"},
 "aventuriers":{"equipement","preparation","stock","repos"},
 "famille":{"salon","cuisine","chambre_parents","chambre_enfant"},
}
FAMILIES={"salon":("table","banc","rangement"),"cuisine":("table","rangement"),
          "reserve":("rangement","banc"),"salle":("table","banc"),
          "chambre":("lit","rangement"),"lecture":("table","banc"),
          "atelier":("table","rangement"),"boutique":("table","rangement"),
          "stock":("rangement","banc"),"accueil":("banc","table"),
          "commune":("table","banc","rangement"),"briefing":("table","banc"),
          "dortoir":("lit","rangement"),"repos":("lit","banc"),
          "equipement":("rangement","table"),"preparation":("table","rangement"),
          "chambre_parents":("lit","rangement"),"chambre_enfant":("lit","rangement")}


def role(level,side,i,nb):
    # Témoin générique fixe, volontairement sans programme d'usage.
    if level==0:return ("salon" if side==0 else "cuisine") if i==nb-1 else ("reserve" if side==0 else "salle")
    return "chambre" if i==nb-1 else ("lecture" if side==0 else "reserve")


def mobilier(report):
    family={}
    for c in report["cas"]:
        if not c["bornes_ok"] or c["famille"] not in ("rangement","table","banc","lit"):continue
        f=family.setdefault(c["famille"],{})
        # Première occurrence des trois formes; pas la variante de recoloration.
        dims=c["local_dimensions"]
        f.setdefault(c["variante"],{"mesh":c["famille"]+"_"+c["variante"],"variant":c["variante"],
              "footprint":[math.ceil(dims[0]*1000)/1000,math.ceil(dims[2]*1000)/1000],
              "height":dims[1],"geometry_sha256":c["shape_sha256"],"triangles":c["triangles"]})
    if set(family)!={"rangement","table","banc","lit"} or any(len(v)!=3 for v in family.values()):
        raise ValueError("Douze témoins formes attendus")
    flat=[q["geometry_sha256"] for v in family.values() for q in v.values()]
    if len(set(flat))!=12:raise ValueError("Témoins de triangulation dupliqués")
    return {f:[v[k] for k in sorted(v)] for f,v in family.items()}


def variantes(catalogue,index):
    fams=sorted(catalogue)
    return {f:catalogue[f][(index//(3**i))%3] for i,f in enumerate(fams)}


def piece(c,level,side,i,nb,edges,hall,escalier,style,sem,seed,metier):
    z0,z1=edges[i:i+2]
    # Inclure une réserve de mur et gérer précisément les ouvertures.
    if side==0:x0,x1=-c["w"]/2+.30,-hall-WALL/2
    else:x0,x1=hall+WALL/2,c["w"]/2-.30
    z0+=WALL/2 if i else 0
    z1-=WALL/2 if i<nb-1 else 0
    r=(x0,z0,x1,z1)
    if min(x1-x0,z1-z0)<2.7:raise ValueError("Pièce trop étroite")
    # Le hall élargi laisse deux couloirs le long de la cage; la grille
    # vérifie effectivement l’accès à chaque porte, y compris derrière la cage.
    low=z0+DOOR/2+.30
    high=z1-DOOR/2-.30
    if low>high:raise ValueError("Porte de pièce bloquée par cage")
    dz=(low+high)/2
    dx=x1 if side==0 else x0
    zoneporte=(max(x0,dx-1.25),max(z0,dz-DOOR/2-.30),min(x1,dx+1.25),min(z1,dz+DOOR/2+.30))
    reserved=reserve_baie(c,level,r)+[zoneporte]
    mods=[{"id":f"{n}-{f}","role":f,"zone":"piece","variants":[style[f]],"wall": f=="rangement"}
          for n,f in enumerate(FAMILIES[metier])]
    contract={"schema":"semantic-layout/1","room":list(r),"zones":{"piece":list(r)},
              "reserved":[list(a) for a in reserved],"clearance":GAP,"grid_step":.35,"modules":mods}
    # Plusieurs propositions limitées, aucune modification de l'enveloppe.
    p=sem.propose(contract,seed)
    return {"id":f"N{level}-{'G' if side==0 else 'D'}{i}","role":metier,
            "bounds":list(r),"porte":[dx,dz],"door_width":DOOR,"reserved":reserved,
            "placements":p["placements"],"candidate_visits":p["candidate_visits"]}


def obstacles(level,rooms,c,hall,esc,hall_mobilier=()):
    obs=[tuple(esc["bounds"])]
    # Cloisons de séparation de l'aile: chaque pièce possède une porte
    # ouverte dans la cloison du hall. Cloisons transversales continues.
    for side in (0,1):
        ps=[p for p in rooms if ("-G" if side==0 else "-D") in p["id"]]
        x=-hall if side==0 else hall
        for p in ps:
            _,z0,_,z1=p["bounds"]; dz=p["porte"][1]
            obs.extend([(x-WALL/2,z0-WALL/2,x+WALL/2,dz-DOOR/2),
                        (x-WALL/2,dz+DOOR/2,x+WALL/2,z1+WALL/2)])
        for p in ps[:-1]:
            x0,_,x1,z1=p["bounds"]
            obs.append((x0,z1,x1,z1+WALL))
    for p in rooms:
        obs.extend(tuple(v["bounds"]) for v in p["placements"])
    obs.extend(tuple(v["bounds"]) for v in hall_mobilier)
    return obs


def circulation(rooms,c,hall,esc,level,hall_mobilier=()):
    # Représentation conservatrice d'un disque joueur via rectangles
    # dilatés (coins carrés). Pas d'assurance 3D/physique.
    x0,z0,x1,z1=-c["w"]/2+.30,-c["d"]+.30,c["w"]/2-.30,-.30
    obs=obstacles(level,rooms,c,hall,esc,hall_mobilier)
    nx=int((x1-x0-2*RADIUS)/GRID)+1; nz=int((z1-z0-2*RADIUS)/GRID)+1
    def coord(i,j):return (x0+RADIUS+i*GRID,z0+RADIUS+j*GRID)
    free=set()
    for i,j in itertools.product(range(nx),range(nz)):
        x,z=coord(i,j)
        if not any(a-RADIUS<x<b+RADIUS and d-RADIUS<z<e+RADIUS for a,d,b,e in obs):free.add((i,j))
    target=(0,-.75) if level==0 else tuple(esc["landing_front"])
    if not free:raise ValueError("Aucune circulation")
    start=min(free,key=lambda k:math.dist(coord(*k),target))
    if math.dist(coord(*start),target)>.42:raise ValueError("Seuil ou palier inaccessible")
    reached={start}; queue=deque([start])
    while queue:
        i,j=queue.popleft()
        for cell in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
            if cell in free and cell not in reached:reached.add(cell);queue.append(cell)
    coords=[coord(*k) for k in reached]
    station_count=0
    witnesses={}
    for p in rooms:
        x,z=p["porte"]
        x0,z0,x1,z1=p["bounds"]
        dedans=[(a,b) for a,b in coords if x0<=a<=x1 and z0<=b<=z1]
        if not any(math.dist((a,b),(x,z))<.32 for a,b in dedans):
            raise ValueError("Porte intérieure inaccessible: "+p["id"])
        if not any(math.dist((a,b),(x,z))<.32 and -hall<=a<=hall for a,b in coords):
            raise ValueError("Porte côté hall inaccessible: "+p["id"])
        for f in p["placements"]:
            a,d,b,e=f["bounds"]
            pos=next(((x,z) for x,z in dedans if a-.75<=x<=b+.75 and d-.75<=z<=e+.75),None)
            if pos is None:
                raise ValueError("Mobilier inaccessible: "+p["id"]+"/"+f["id"])
            witnesses[p["id"]+"/"+f["id"]]=list(pos)
            station_count+=1
    for f in hall_mobilier:
        a,d,b,e=f["bounds"]
        pos=next(((x,z) for x,z in coords if -hall<=x<=hall and a-.75<=x<=b+.75 and d-.75<=z<=e+.75),None)
        if pos is None:raise ValueError("Mobilier hall inaccessible")
        witnesses["hall/"+f["id"]]=list(pos)
        station_count+=1
    if not any(math.dist(k,esc["landing_front"])<.36 for k in coords):raise ValueError("Palier inaccessible")
    return {"cells":len(free),"reachable":len(reached),"doors":len(rooms),"furniture_reachable":station_count,
            "stairs_landing_reachable":True,"grid":GRID,"radius":RADIUS,"station_witnesses":witnesses}


def meubler_hall(c,level,hall,esc,rooms,style,sem,seed):
    r=(-hall+WALL/2,-c["d"]+.30,hall-WALL/2,-.30)
    def clip(a):
        return [max(r[0],a[0]),max(r[1],a[1]),min(r[2],a[2]),min(r[3],a[3])]
    # Réserver traversée de seuil à palier, porte de chaque pièce et deux
    # corridors latéraux autour de la cage; ne jamais occuper une baie.
    rsv=[clip((-0.72,r[1],.72,r[3])),clip(tuple(esc["bounds"]))]
    for p in rooms:
        x,z=p["porte"]
        rsv.append(clip((min(x,0)-.26,z-.65,max(x,0)+.26,z+.65)))
    for win in reserve_baie(c,level,r):rsv.append(list(win))
    for side in (-1,1):
        # Dégagement continu 1.0 m autour de la cage sur les côtés.
        z0,z1=esc["bounds"][1],esc["bounds"][3]+.25
        a,b=((esc["bounds"][0]-1.0,esc["bounds"][0]) if side<0 else (esc["bounds"][2],esc["bounds"][2]+1.0))
        rsv.append(clip((a,z0,b,z1)))
    rsv=[a for a in rsv if a[0]<a[2] and a[1]<a[3]]
    # Banc d'attente et rangement de passage. Au moins le banc; si le
    # second meuble ne tient pas, le refus est enregistré et le hall
    # conserve ses circulations plutôt que d'introduire un obstacle.
    for fs in (("banc","rangement"),("banc",)):
        mods=[{"id":f,"role":f,"zone":"hall","variants":[style[f]]} for f in fs]
        try:
            p=sem.propose({"schema":"semantic-layout/1","room":list(r),"zones":{"hall":list(r)},"reserved":rsv,"clearance":GAP,"grid_step":.35,"modules":mods},seed)
            return p["placements"],len(fs)==1,rsv
        except ValueError:
            pass
    raise ValueError("Hall sans mobilier admissible")


def proposer(c,patterns,style,sem,index,usage=None):

    if len(c["floors"])!=len(patterns):raise ValueError("Nombre de niveaux")
    hall=hall_width(c);esc=stair(c,hall);levels=[];edges=[]
    categorie,programme=usage if usage else ("temoin",None)
    if programme is not None and (len(programme)!=len(patterns) or any(len(pr)!=sum(pa) for pr,pa in zip(programme,patterns))):
        raise ValueError("Programme de pièces incomplet")
    if programme is not None and not REQUIRED[categorie]<=set(itertools.chain.from_iterable(programme)):
        raise ValueError("Usages essentiels absents")
    for l,pattern in enumerate(patterns):
        for retry in range(6):
            try:
                rooms=[]
                ordinal=0
                for side,nb in enumerate(pattern):
                    splits=[-c["d"]+.30]+partages(c,3 if side==0 else 1,nb)+[-.30]
                    for i in range(nb):
                        metier=programme[l][ordinal] if programme else role(l,side,i,nb)
                        rooms.append(piece(c,l,side,i,nb,splits,hall,esc,style,sem,index*10000+l*1000+retry*100+side*10+i,metier))
                        ordinal+=1
                hall_mobilier,hall_reduit,hall_reserved=meubler_hall(c,l,hall,esc,rooms,style,sem,index*10000+l*1000+retry*100+99)
                qa=circulation(rooms,c,hall,esc,l,hall_mobilier)
                break
            except ValueError as e:
                if retry==5:raise
        levels.append({"y":c["floors"][l],"rooms":rooms,"hall_mobilier":hall_mobilier,"hall_reduit":hall_reduit,"hall_reserved":hall_reserved,"circulation":qa,"attempt":retry+1})
        edges += [[f"Hall{l}",p["id"]] for p in rooms]
        if l:edges.append([f"Hall{l-1}",f"Hall{l}"])
    # Structural signature ignores absolute scale, mirroring, colors, model ID.
    graph_class=[sorted(pair) for pair in patterns]
    all_m=[m for l in levels for p in l["rooms"] for m in p["placements"]]+[m for l in levels for m in l["hall_mobilier"]]
    return {"coque":c,"category":categorie,"program_signature":digest([sorted(p["role"] for p in l["rooms"]) for l in levels]),"hall_half_width":hall,"stairs":esc,"levels":levels,"graph_edges":edges,
            "topology_sha256":digest(graph_class),"topology":graph_class,
            "furniture_shapes":sorted({m["geometry_sha256"] for m in all_m}),
            "furniture_count":len(all_m),"furniture_histogram":Counter(m["geometry_sha256"] for m in all_m),
            "status":"PROPOSITION_2D_NON_VALIDEE_EN_JEU"}


def run(inv,meubles,sem_path,out):
    t=time.perf_counter()
    sem=charger_semantique(sem_path)
    catalogue= mobilier(json.loads(meubles.read_text("utf-8-sig")))
    with inv.open(encoding="utf-8-sig",newline="") as flux:
        rows={r["origin"]:r for r in csv.DictReader(flux)}
    result=[];fails=[]
    for i,(ident,pats) in enumerate(PANEL.items()):
        try:result.append(proposer(coque(rows[ident]),pats,variantes(catalogue,27 if ident=='E00103' else i),sem,i,USAGES[ident]))
        except (ValueError,KeyError) as e:fails.append({"id":ident,"erreur":str(e)})
    baseline=[];baseline_fails=[]
    for i,ident in enumerate(PANEL):
        try:
            c=coque(rows[ident]);baseline.append(proposer(c,((1,1),)*len(c["floors"]),variantes(catalogue,0),sem,i))
        except (ValueError,KeyError) as e:baseline_fails.append({"id":ident,"erreur":str(e)})
    report={"baseline":baseline,"baseline_failures":baseline_fails,"schema":"aincrad.prototype_layout_residentiel_001/1","sample":list(PANEL),"inputs":{p.name:filehash(p) for p in (inv,meubles,sem_path)},
            "houses":result,"failures":fails,"topologies_distinctes":len({p["topology_sha256"] for p in result}),
            "sets_mobilier_distincts":len({digest(p["furniture_shapes"]) for p in result}),
            "programmes_distincts":len({p["program_signature"] for p in result}),
            "categories":dict(Counter(p["category"] for p in result)),
            "baseline_topologies_same_2rooms_per_floor":len({p["topology_sha256"] for p in baseline}),
            "baseline_furniture_sets_same_style":len({digest(p["furniture_shapes"]) for p in baseline}),
            "seconds":time.perf_counter()-t,"visuel_valide":False,"maisons_livrees":0}
    with out.open("x",encoding="utf-8",newline="\n") as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write("\n")
    print(len(result),"propositions",len(fails),"rejets", report["topologies_distinctes"],report["sets_mobilier_distincts"],report["seconds"])
    for f in fails: print(f)
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ("inventaire","mobilier","semantic-layout","sortie"):p.add_argument("--"+a,type=Path,required=True)
    a=p.parse_args()
    r=run(a.inventaire,a.mobilier,a.semantic_layout,a.sortie)
    return 0 if len(r["houses"])==len(PANEL) else 1

if __name__=="__main__":raise SystemExit(main())
