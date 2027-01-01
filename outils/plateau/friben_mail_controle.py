"""Essai des jardins du 008. Utilise les triangles de contact et les ornements visibles."""
import json
from pathlib import Path
import sys
import numpy as np
from stachion_place_controle import RACINE,scene_assets
from stachion_auberge_controle import rencontre
from lexio_salines_controle import Sols
from lexio_bourgs_controle import visée
from degagements_quartiers import instances
from surfaces import surfaces,verifier_surfaces
from relief_jeu import Relief
import friben_mail_plan as plan


def charger(jeu):
    dossier=jeu/"art/friben"
    f=json.loads((jeu/"monde/quartiers_friben.json").read_bytes())["chantiers"]["MailFriben"]
    lots=sorted(set(f["lots"])|set(f["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in lots],
                      "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    for cle in f["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for obj,sommets,indices,_ in surfaces(fichier):
            yield obj,obj.startswith("Appuis"),sommets[indices]
    yield from instances(jeu,"friben","MailFriben")



def verifier(racine,disque):
    terrain=json.loads((disque/"friben.json").read_bytes())
    sol=Relief.depuis_disque(disque/"friben.bin",terrain)
    assert abs(plan.EAU-terrain["niveau_eau"])<.001
    for i in (8,13,14,15):
        x,y,z=terrain["poses"][i][:3]
        assert abs(sol.hauteur(x,z)-y)<.036,(i,"départ")
    vues=[visée((0.,10.01,806.),(0.,30.,-320.)),
          visée((-139.,3.4182,771.),(-206.,5.14,771.)),
          visée((-204.,3.283,771.),(-414.,3.26,771.)),
          visée((139.,8.791,760.),(415.,10.13,760.)),
          visée((-3710.,15.615,-220.),(-3560.,16.41,-220.)),
          visée((-3523.,4.223,-220.),(-3280.,3.5,-220.))]
    total=0
    contacts={k:[] for k in plan.SITES}
    for nom,appui,f in charger(racine/"jeu"):
        total+=len(f)
        a,b=f.min((0,1)),f.max((0,1))
        if a[0]<5.001 and b[0]>-5.001:
            assert not rencontre(f,np.array([-5.,-1.,172.]),np.array([5.,52.,1180.])),(nom,"mail 10 m")
        if a[0]>-2700.:
            assert a[2]>172. and b[2]<1180.,(nom,"abords voisins")
        if a[0]>-150. and b[0]>0. and a[2]<235.:
            assert a[2]>213.,(nom,"voie 2")
        if appui:
            for n,(x,_,z) in plan.LIGNES.items():
                if a[2]<z+39 and b[2]>z-39 and (a[0]<-3000)==(x<-3000) and a[0]*x>0:
                    contacts[n].append(f)
        else:
            for _,voir in vues:voir(nom,f,a,b)
    print(total,"triangles en situation, axe 10 m et six perspectives")
    for n,(_,terrasses,v,rampes) in plan.SITES.items():
        a,q=plan.visite(sol,n)
        t=Sols(contacts[n])
        t.passage(a,largeur=1.778,sol=sol)
        départ=a[-1]
        appuis,écart=t.passage([v[0][1][0][0:2]+(départ[2],)]+q,largeur=.782,pas=.101)
        solnu=np.array(a)
        assert np.max(abs(np.diff(solnu[:,1])/np.diff(solnu[:,0])))<.372,(n,"versant")
        essais=0
        for i,(l,trace) in enumerate(v):
            for j,(u,w) in enumerate(zip(trace,trace[1:])):
                b=np.array(w)-np.array(u)
                m=np.hypot(*b[::2])
                r=b[::2][::-1]*[-1,1]/m
                emprise=[]
                for x,y,z in np.linspace(u,w,int(m/.197)+2):
                    emprise.append([sol.hauteur(x+s*r[0],z+départ[2]+s*r[1])-y for s in (-.79,0.,.79)])
                if i in rampes:
                    assert min(emprise[0])>0. and max(emprise[-1])<0.,(n,i,"raccord",emprise[0])
                else:
                    assert np.max(emprise)<0.,(n,i,j,"relief haut")
                essais+=len(emprise)*3
        mètres=sum(np.linalg.norm(np.diff(r,axis=0),axis=1).sum() for r in (a,[départ]+q))
        print(f"{n} · {mètres:.1f} m · {appuis} appuis ±{écart:.4f} m · {essais} sondes")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
