"""Essai du village, du clocher et de sa ligne de vue, de la boutique et des rives."""
from pathlib import Path
import json
import sys
import numpy as np

from lexio_bourgs_controle import examiner,visée
from relief_jeu import Relief
from stachion_auberge_controle import rencontre,verifier_trajet
from stachion_place_controle import RACINE
from lexio_tripla_plan import *


def verifier(racine,disque):
    sol=Relief.depuis_disque(disque/"lexio.bin",json.loads((disque/"lexio.json").read_text(encoding="utf-8-sig")))
    b=lire(RACINE)
    appuis=[]
    lac=[]
    maxi=0.
    a,v=map(np.asarray,(église(*REGARD),boutique(*CIBLE)))
    # La cible est le centre de la lentille. Le verre bombé avance de 43 cm.
    v[2]-=.431
    l,valider=visée(a,v,.115,.073)
    # Les derniers mètres entrent dans le pan de façade derrière la rose.
    r,retour=visée(boutique(*CONTRECHAMP),église(*FAÇADE),10.731,.054)
    def voir(nom,contact,f):
        nonlocal maxi
        p,q=f.min((0,1)),f.max((0,1))
        if p[0]>-2150.:
            if contact:lac.append(f)
            return
        if not (nom.startswith("Appuis") or "Clocher" in nom or "Nefs" in nom or "Chaleurs" in nom or "Horloge" in nom or "LumiereDuLac" in nom):
            maxi=max(maxi,float(q[1]))
        if contact and p[0]<VITRINE[0]+22 and q[0]>NEF[0]-22 and p[2]<VITRINE[1]+18 and q[2]>NEF[1]-18:
            appuis.append(f)
        valider(nom,f,p,q)
        retour(nom,f,p,q)
    examiner(racine/"jeu","lexio","TriplaLexio",b,sol,voir)
    assert maxi<SOL+TOIT,(maxi,"bâtiment plus haut que le toit de Tripla")
    c=np.concatenate(appuis)
    trajets=[(église,montée()),(église,NEF_BASSE),(église,CLOÎTRE),
             (église,[(-13.623,TOIT,9.026),(-13.623,TOIT,-5.641),(-11.723,TOIT,-5.641)])]
    trajets.extend(((boutique,ÉTAL),(boutique,ESCALIER),
                    (boutique,[(3.856,PLANCHER,5.342),(3.856,PLANCHER,5.975)])))
    for placer,chemin in trajets:
        pts=[placer(*q) for q in chemin]
        prises=verifier_trajet(c,pts,rayon=.382,tete=1.942,pas=.101,garde=.019)
        print(f"{placer.__name__} {sum(np.linalg.norm(t) for t in np.diff(pts,axis=0)):.2f} m · {prises} appuis")
    # Les appuis du parvis s'ajoutent aux triangles du relief à Y 12.
    for ligne in accès():
        for p,q in zip(ligne,ligne[1:]):
            x,z=np.subtract(q,p)
            t=np.hypot(x,z)
            m=np.array([[x/t,0.,z/t],[0.,1.,0.],[-z/t,0.,x/t]]).T
            f=(c-[p[0],SOL,p[1]])@m
            assert not rencontre(f,np.array([-.31,.127,-.423]),np.array([t+.31,2.053,.423])),(p,q)
            for x,z in np.linspace(p,q,int(t/.227)+2):
                assert abs(sol.hauteur(x,z)-SOL)<.026
    print(f"{len(accès())} accès depuis la place, dont les centres de l'église et de la boutique")
    eau=np.concatenate(lac)
    for chemin in (étang,boucle):
        pts=chemin(sol)
        n=verifier_trajet(eau,pts,rayon=.382,tete=1.942,pas=.119,garde=.019)
        print(f"{chemin.__name__} {sum(np.linalg.norm(t) for t in np.diff(pts,axis=0)):.2f} m · {n} appuis")
    print(f"Vue libre sur {l:.2f} m et contrechamp sur {r:.2f} m, autres silhouettes à {maxi:.2f} m au plus, terrasse à {SOL+TOIT:.2f} m")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
