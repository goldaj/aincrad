"""Essai des jardins du 008. Utilise les triangles de contact et les ornements visibles."""
import json
from pathlib import Path
import sys
import numpy as np
from stachion_place_controle import RACINE,scene_assets
from stachion_auberge_controle import rencontre
from lexio_salines_controle import Sols
from galeries_controle import Chemins
from degagements_quartiers import instances
from surfaces import surfaces,verifier_surfaces
from relief_jeu import Relief
import friben_rameaux_plan as plan


def charger(jeu):
    dossier=jeu/"art/friben"
    f=json.loads((jeu/"monde/quartiers_friben.json").read_bytes())["chantiers"]["RameauxFriben"]
    lots=sorted(set(f["lots"])|set(f["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in lots],
                      "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    for cle in f["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for obj,sommets,indices,_ in surfaces(fichier):
            yield obj,obj.startswith("Appuis"),sommets[indices]
    yield from instances(jeu,"friben","RameauxFriben")




def axes(sol):
    v=sol.plan["voies"]
    for i,centre in plan.CENTRES.items():
        for j in plan.SENTIERS[i]:
            a,b=centre
            r=plan.RAYONS[i]+16.
            l=[k for k,(x,z) in enumerate(v[j]) if (x-a)**2+(z-b)**2<r*r]
            chemin=[(x,0.,z) for x,z in v[j][min(l)-1:max(l)+2]]
            yield f"{i} voie {j}",chemin,sol.plan["largeurs"][j],46. if i in (19,20) else 26.


def vérifier_lieu(i,f,sol):
    t=Sols(f)
    x,y,z=sol.plan["poses"][i][:3]
    assert (x,z)==plan.CENTRES[i] and abs(y-sol.hauteur(x,z))<.021
    t.passage([(x-.448,y,z),(x+.448,y,z)],largeur=.863,sol=sol)
    if i==11:
        ligne=plan.sous_bois(sol)
        yield ligne,t.passage(ligne,largeur=1.361,sol=sol)
    if i==27:
        for ligne in plan.roseraie():yield ligne,t.passage(ligne,largeur=.811,pas=.12)
    if i==29:
        ligne=plan.roc()+[plan.monde(29,-62.,plan.DALLE,0.)]
        yield ligne,t.passage(ligne,largeur=.912,pas=.11)
    if i in (27,29):
        ligne=plan.jardin() if i==27 else plan.roc()
        a,b=ligne[:2]
        for j in (-.43,0.,.43):assert sol.hauteur(a[0],z+j)>a[1] and sol.hauteur(b[0],z+j)<b[1]
    if i==19:
        for ligne in plan.galeries():yield ligne,t.passage(ligne,largeur=.806,pas=.108)
    if i==20:
        a=plan.spirale()
        yield a,t.passage(a,largeur=.802,pas=.128)
        t.passage([plan.monde(20,j,38.,0.) for j in (-19.,0.,19.,45.)],largeur=1.997,sol=sol)


def verifier(racine,disque):
    sol=Relief.depuis_disque(disque/"friben.bin",json.loads((disque/"friben.json").read_bytes()))
    chemins=Chemins(list(axes(sol)))
    contacts={k:[] for k in plan.CENTRES}
    ymax=0.
    for n,appui,f in charger(racine/"jeu"):
        chemins.examiner(n,False,f)
        a,b=f.min((0,1)),f.max((0,1))
        x,z=(a+b)[::2]*.5
        i=min(plan.CENTRES,key=lambda k: (plan.CENTRES[k][0]-x)**2+(plan.CENTRES[k][1]-z)**2)
        assert np.max(np.sum((f[:,:,::2]-plan.CENTRES[i])**2,axis=-1))<plan.RAYONS[i]**2,(n,i,"emprise")
        ymax=max(ymax,b[1])
        assert ymax<=97.,(n,ymax,"réserve sous-face")
        if appui:contacts[i].append(f)
    print(f"{chemins.total} triangles en situation, voies 5 à 7 dégagées, sommet {ymax:.3f} m")
    for i,v in contacts.items():
        for ligne,(n,e) in vérifier_lieu(i,v,sol):
            print(f"{i} · {np.linalg.norm(np.diff(ligne,axis=0),axis=1).sum():.2f} m · {n} appuis ±{e:.4f} m")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
