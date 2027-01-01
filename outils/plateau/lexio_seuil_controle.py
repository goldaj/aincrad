"""Essai de la porte, des deux volées et du passage sous la terrasse sur les GLB."""
from pathlib import Path
import csv
import json
import sys
import numpy as np
from degagements_quartiers import instances
from stachion_auberge_controle import rencontre,verifier_trajet
from stachion_place_controle import RACINE,scene_assets
from surfaces import surfaces,verifier_surfaces
from relief_jeu import Relief
from lexio_seuil_plan import HALTES,LAME,PIED,emprise,voies,ALTIER, AXE, DALLE, SEUIL, SORTIE, TRAVERS, BELVÉDÈRE, monde


class Couloirs:
    """Contrôle des 8 m dans le repère de chaque segment. Sélection spatiale avant projection."""
    def __init__(self,rel):
        self.bords=[]
        self.haltes={}
        self.appuis=0
        for i,(r,a,b) in enumerate(voies(rel)):
            if not i:a=2.6
            for halte in HALTES[i]:
                q,l,h,y=emprise(rel,r,halte)
                self.haltes[halte[0]]=(np.array(q.xy(0.,0.)),[],q,h,y)
            for x,z in zip(r.longueurs,r.longueurs[1:]):
                x,z=max(x,a),min(z,b)
                if z<=x:continue
                p,q=np.asarray([r.xy(x),r.xy(z)])
                u=(q-p)/(z-x)
                matrice=np.array([[u[0],0.,u[1]],[0.,1.,0.],[u[1],0.,-u[0]]])
                h=np.array([rel.hauteur(*r.xy(j)) for j in np.linspace(x,z,8)])
                self.bords.append((p,(i,x),matrice,
                                   np.array([-.018,min(h)+.132,-4.]),
                                   np.array([z-x+.018,max(h)+2.062,4.]),
                                   np.minimum(p,q)-4.091,np.maximum(p,q)+4.091))
        self.mini,self.maxi=(np.array([j[k] for j in self.bords]) for k in (-2,-1))

    def examiner(self,tri,nom,appui):
        a,b=tri[:,:,::2].min((0,1)),tri[:,:,::2].max((0,1))
        if appui:
            for p,liste,_,_,_ in self.haltes.values():
                if abs(a[0]-p[0])<35 and abs(a[1]-p[1])<35:liste.append(tri)
        if not len(tri):return
        for k in np.flatnonzero(((self.maxi>=a)&(self.mini<=b)).all(axis=1)):
            p,segment,m,mi,ma,_,_=self.bords[k]
            f=(tri-[p[0],0.,p[1]])@m
            if rencontre(f,mi,ma):raise AssertionError((nom,segment,"axe de la route"))

    def essais(self):
        for s,(p,liste,q,h,y) in self.haltes.items():
            f=np.concatenate(liste)
            chemin=[q.point(0.,y,PIED),q.point(0.,h,LAME),q.point(0.,h,1.72),q.point(-1.121,h,1.72)]
            self.appuis+=verifier_trajet(f,chemin,rayon=.364,tete=1.957,pas=.063)
            assert q.h(0.,PIED)>y and q.h(0.,LAME)<h
        print(len(self.bords),"tronçons de 8 m,",len(self.haltes),"accès et",self.appuis,"appuis aux haltes")


def verifier(racine,disque):
    with (RACINE/"docs/cartes/007-v1/donnees/implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        portails=[ligne for ligne in csv.DictReader(f) if ligne["type"]=="portail" and
                  (float(ligne["x_est_m"]),float(ligne["y_sud_m"]))==SEUIL[::2]]
    assert len(portails)==1 and (float(portails[0]["largeur_m"]),float(portails[0]["profondeur_m"]))==(16.2,3.)
    sol=Relief.depuis_disque(disque/"lexio.bin",json.loads((disque/"lexio.json").read_text(encoding="utf-8-sig")))
    voies_libres=Couloirs(sol)
    jeu=racine/"jeu"
    dossier=jeu/"art/lexio"
    doc=json.loads((jeu/"monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["SeuilLexio"]
    cles=sorted(set(fiche["lots"])|set(fiche["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in cles],
                         "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    def local(q):
        f=np.asarray(q,dtype=float).copy()-SEUIL
        f[:,:,::2]=f[:,:,::2]@np.column_stack([TRAVERS,SORTIE])
        return f
    contact=[]
    visible=[]
    for cle in cles:
        fichier=dossier/(cle+".glb")
        if cle in fiche["instances"]:continue
        verifier_surfaces(fichier)
        for nom,pts,idx,_ in surfaces(fichier):
            voies_libres.examiner(pts[idx],nom,nom.startswith("Appuis"))
            if cle not in ("marches_lexio","jardin_marches"):continue
            (contact if nom.startswith("Appuis") else visible).append(local(pts[idx]))
    for nom,appui,f in instances(jeu,"lexio","SeuilLexio"):
        voies_libres.examiner(f,nom,appui)
        if (abs(f[0,0,::2]-SEUIL[::2])<65.).all():
            (contact if appui else visible).append(local(f))
    voies_libres.essais()
    c,o=np.concatenate(contact),np.concatenate(visible)
    print("Terminal",len(c),"triangles de contact",len(o),"visibles")
    for f in (c,o):
        assert not rencontre(f,np.array([-.61,.118,.374]),np.array([.61,2.13,32.])), "départ"
        assert not rencontre(f,np.array([-3.97,.112,2.55]),np.array([3.97,2.13,33.])), "piste"
        assert not rencontre(f,np.array([-10.99,.137,4.62]),np.array([10.99,2.025,5.38])), "arcades"
        assert not rencontre(f,np.array([-AXE,ALTIER+.123,.015]),np.array([AXE,ALTIER+1.961,.74])), "belvédère"
    trajets=(BELVÉDÈRE,((-10.81,DALLE,5.),(10.81,DALLE,5.)),((0.,DALLE,2.6),(0.,DALLE,.616)))
    prises=sum(verifier_trajet(c,t,rayon=.382,tete=1.959,pas=.075) for t in trajets)
    print(prises,"appuis. Boucle",round(sum(np.linalg.norm(d) for d in np.diff(BELVÉDÈRE,axis=0)),1),"m")
    assert all(abs(sol.hauteur(*monde(x,0.,z)[::2])-SEUIL[1])<.008 for x,_,z in BELVÉDÈRE)


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
