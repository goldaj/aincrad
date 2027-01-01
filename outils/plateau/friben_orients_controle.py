"""Contrôle du bois, de la passerelle, des habitats et des dégagements de l'anneau."""
from argparse import ArgumentParser
import json
from pathlib import Path
import sys
import numpy as np
from stachion_place_controle import scene_assets,triangles,RACINE
from galeries_controle import Chemins
from degagements_quartiers import instances
from stachion_auberge_controle import verifier_trajet
from stachion_detour_controle import suivre_sol
from lexio_casino_controle import verifier_vis
import friben_orients_plan as plan


def secteur(liste):
    f=np.concatenate(liste)
    bas,haut=f.min(axis=1),f.max(axis=1)
    def extrait(pts):
        a,b=np.min(pts,axis=0)-[.826,.453,.826],np.max(pts,axis=0)+[.826,2.284,.826]
        return f[((bas<=b)&(haut>=a)).all(axis=1)]
    return extrait


def verifier(export,monde):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/f"sources/plateau/{plan.NOM}.blend")
    carte,emp,sol=plan.lire(RACINE,monde)
    art=export/"jeu/art/friben"
    doc=json.loads((export/"jeu/monde/quartiers_friben.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"][plan.NOM]
    lots=sorted({*fiche["instances"],*fiche["lots"]})
    bilan=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    def lire():
        for cle in fiche["lots"]:
            for nom,f in triangles(art/(cle+".glb"),(0.,0.,0.)):
                yield nom,nom.startswith("Appuis"),f
        yield from instances(export/"jeu","friben",plan.NOM)
    axes=[]
    for i in plan.SITES:
        for j,chemin,l in plan.voies(carte,i):
            pts=[]
            for a,b in zip(np.array(chemin),np.array(chemin)[1:]):
                n=int(np.ceil(np.linalg.norm(b-a)/.712))
                for x,z in np.linspace(a,b,n,endpoint=False):
                    pts.append((x,sol.hauteur(x,z),z))
            x,z=chemin[-1]
            pts.append((x,sol.hauteur(x,z),z))
            axes.append(((i,j),pts,l,2.432))
    voies=Chemins(axes)
    vus=[]
    supports=[]
    maxi=0.
    for nom,contact,f in lire():
        y=f[:,:,1].max()
        maxi=max(maxi,y)
        if y>97.:raise ValueError((nom,y))
        voies.examiner(nom,contact,f)
        vus.append(f)
        if contact:supports.append(f)
    print("Y max",round(float(maxi),3),len(axes),"axes",voies.total,"triangles en pose",str(bilan)[:96],flush=True)
    c=secteur(supports)
    v=secteur(vus)
    prises=0
    erreurs=[]
    def essayer(nom,pts,polaire=False):
        nonlocal prises
        f,g=c(pts),v(pts)
        try:
            for chemin in (pts,pts[::-1]):
                if polaire:
                    prises+=verifier_vis(f,g,chemin,plan.CENTRE_TRONC)
                else:
                    prises+=verifier_trajet(f,chemin)
                    verifier_trajet(g,chemin,garde=.113)
        except AssertionError as e:
            erreurs.append((nom,e.args))
    for nom,pts in plan.rues_tronc(sol).items():essayer(nom,pts)
    for nom,pts in (("rampe",plan.volée()),("haut",plan.paliers())):
        for i in range(0,len(pts)-1,6):
            essayer(f"{nom} {i}",pts[i:i+7],True)
    pont=plan.ligne_pont(sol)
    for k in range(len(pont)-1):
        essayer(f"pont {k}",pont[k:k+2])
    essayer("retrait",[(plan.AXE,20.01,-260.),(plan.AXE-3.661,20.01,-260.)])
    liaisons={str(i):plan.liaison(i) for i in plan.SITES}
    for t in emp[26]:
        if plan.chalet(t) or t.sorte=="kiosque":
            pts=plan.perron(sol,t)
            essayer(f"gîte ou loge {t.x}",pts)
            if plan.chalet(t):
                liaisons["26"]+=[pts[0][::2]]
    liaisons["nord"]=[(3906.07,-346.472),(3895.,-346.472),(3895.,-345.111)]
    for nom,pts in liaisons.items():
        f=v([(x,sol.hauteur(x,z),z) for x,z in pts])
        try:
            for chemin in (pts,pts[::-1]):
                prises+=suivre_sol(sol,f,chemin)
        except ValueError as e:
            erreurs.append((nom,e.args))
    if erreurs:
        for nom,args in erreurs[:12]:
            print(nom,str(args)[:150])
        raise AssertionError(f"{len(erreurs)} accès à reprendre")
    print(prises,"appuis aller-retour sur le bois, les galeries et le terrain")


if __name__=="__main__":
    analyse=ArgumentParser()
    analyse.add_argument("--racine",type=Path,default=RACINE)
    analyse.add_argument("--monde",type=Path)
    opt=analyse.parse_args()
    verifier(opt.racine,opt.monde or opt.racine/"jeu/monde")
