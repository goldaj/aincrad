"""Contrôle du bâti instancié, de ses traversées, des 18 axes et des détours de la place."""
from argparse import ArgumentParser
import json
from pathlib import Path
import sys
import numpy as np
from stachion_place_controle import scene_assets,triangles,RACINE
from galeries_controle import Chemins
from degagements_quartiers import instances
from relief_jeu import Relief
from stachion_auberge_controle import verifier_trajet
import friben_suruva_plan as plan


def axes(carte,emp,monde):
    source=json.loads((monde/"friben.json").read_text(encoding="utf-8-sig"))
    relief=Relief.depuis_disque(monde/"friben.bin",source)
    lignes=[]
    nombre=0
    def appui(x,z):
        nonlocal nombre
        if abs(relief.hauteur(x,z)-plan.SOL)>.025:
            raise ValueError(f"Vérifier le sol de Suruva en {x:.2f} {z:.2f}")
        nombre+=1
    for groupe,i,axe,largeur in plan.rayons(carte):
        if source["annexes" if groupe=="rues" else "voies"][i]!=carte[groupe][i]["trace"]:
            raise ValueError(f"Revoir {groupe} {i} sur le relief")
        for a,b in zip(np.array(axe),np.array(axe)[1:]):
            u=b-a
            l=np.linalg.norm(u)
            v=np.array([-u[1],u[0]])/l
            for lat in (-largeur*.5,0.,largeur*.5):
                for q in np.linspace(a+v*lat,b+v*lat,int(np.ceil(l/.722))+1):
                    if np.hypot(q[0],q[1]-1700.)<447.9:
                        appui(*q)
        lignes.append((f"{groupe} {i}",[(x,plan.SOL,z) for x,z in axe],largeur,2.452))
    passages=[]
    for i,(t,k,h) in enumerate(plan.adresses(emp)):
        appui(t.x,t.z)
        for s in (-1,1):
            for d in (-1,1):
                appui(*t.decalage(t.largeur*.491*s,t.epaisseur*.491*d))
        if t.sorte=="toit" and k in plan.PORCHES:
            y=plan.SOL+.032*h
            l=t.largeur*.142
            p=.443
        elif t.sorte=="kiosque":
            y=plan.SOL+.05*t.largeur/9.571
            l=3.549
            p=.405
        else:continue
        def seuil(s):
            x,z=t.decalage(0.,t.epaisseur*p*s)
            return x,y,z
        passages.append((f"passage {i}",[seuil(-1.),seuil(1.)],l,2.372))
    for _,x,z,_,_ in plan.mobilier(carte,emp):
        appui(x,z)
    print(len(lignes),"axes,",len(passages),"traversées,",nombre,"appuis du terrain",flush=True)
    return Chemins(lignes),Chemins(passages)


def verifier(export,monde):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/f"sources/plateau/{plan.NOM}.blend")
    art=export/"jeu/art/friben"
    doc=json.loads((export/"jeu/monde/quartiers_friben.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"][plan.NOM]
    lots=sorted({*fiche["instances"],*fiche["lots"]})
    bilan=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    rues,arches=axes(*plan.lire(RACINE),monde)
    def lire():
        for cle in fiche["lots"]:
            for nom,f in triangles(art/(cle+".glb"),(0.,0.,0.)):
                yield nom,nom.startswith("Appuis"),f
        yield from instances(export/"jeu","friben",plan.NOM)
    contacts=[]
    visibles=[]
    compte=[0,0,0]
    for nom,contact,f in lire():
        rues.examiner(nom,contact,f)
        arches.examiner(nom,contact,f)
        if f[:,:,2].min()<1180.:
            raise ValueError(f"{nom} hors du secteur de la capitale")
        compte[2 if contact else int(nom.startswith("Proche"))]+=len(f)
        valid=(np.abs(f[:,:,0])<=42.)&(np.abs(f[:,:,2]-1700.)<=47.)
        if valid.any():
            visibles.append(f)
            if contact:
                contacts.append(f)
    arches.sondes(.254)
    print("Triangles en place (silhouettes, finitions, contacts)",compte,"GLB",str(bilan)[:96],flush=True)
    def secteur(t):
        f=np.concatenate(t)
        bas,haut=f.min(axis=1),f.max(axis=1)
        def extrait(pts):
            a,b=np.min(pts,axis=0)-[.588,.241,.588],np.max(pts,axis=0)+[.588,2.137,.588]
            return f[((bas<=b)&(haut>=a)).all(axis=1)]
        return extrait
    c,v=secteur(contacts),secteur(visibles)
    prises=0
    for nom,pts in plan.marches().items():
        appuis,vus=c(pts),v(pts)
        try:
            for chemin in (pts,pts[::-1]):
                prises+=verifier_trajet(appuis,chemin)
                verifier_trajet(vus,chemin,garde=.113)
        except AssertionError as e:
            raise AssertionError((nom,e.args)) from e
    print(prises,"appuis aller-retour sur la place")


if __name__=="__main__":
    analyse=ArgumentParser()
    analyse.add_argument("--racine",type=Path,default=RACINE)
    analyse.add_argument("--monde",type=Path)
    opt=analyse.parse_args()
    verifier(opt.racine,opt.monde or opt.racine/"jeu/monde")
