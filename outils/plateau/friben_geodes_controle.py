"""Le passage de la voie 10, les deux cavités et l'accès réel aux tentes."""
import csv
import json
from math import hypot, sin, cos, radians
from pathlib import Path
import sys
import numpy as np
from stachion_place_controle import scene_assets, RACINE
from galeries_controle import Chemins
from surfaces import surfaces, verifier_surfaces
from relief_jeu import Relief
from lexio_salines_controle import Sols

CENTRE = np.array([2470.,-3200.])


def parcours(sol):
    u = np.array([.765,.644])
    u /= np.linalg.norm(u)
    v = np.array([-u[1],u[0]])
    axe = sol.plan["voies"][10]
    ids = [i for i,p in enumerate(axe) if np.linalg.norm(p-CENTRE)<104.]
    assert ids and sol.plan["largeurs"][10]==4
    yield "voie",np.array(axe[min(ids)-1:max(ids)+2]),4.
    yield "améthyste",np.array([CENTRE,CENTRE-20.7*v]),1.721
    yield "aigue",np.array([CENTRE-u*6.3,CENTRE-u*6.3+v*19.4]),1.618
    yield "étal du miel",np.array([CENTRE+u*10.24,CENTRE+u*10.24+v*9.36]),1.178
    yield "taille",np.array([CENTRE-u*12.4,CENTRE-u*12.4-v*7.52]),1.178
    # Une boucle relie les sept banques de la halte.
    arc = np.linspace(0.,2*np.pi,109)
    yield "tour du camp",CENTRE+np.column_stack((np.cos(arc),np.sin(arc)))*31.,1.4
    nombre = 0
    with (RACINE/"docs/cartes/008-v1/donnees/implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        for ligne in csv.DictReader(f,strict=True):
            x,z,a = (float(ligne[k]) for k in ("x_est_m","y_sud_m","angle_horaire_deg"))
            if hypot(x-CENTRE[0],z-CENTRE[1])>=102.: continue
            assert ligne["type"]=="tente"
            angle = radians(a)
            yield "tente%d"%a,np.array([CENTRE+np.array([cos(angle),sin(angle)])*31.,[x,z]]),1.032
            nombre += 1
    assert nombre==14


def densifier(xz,sol):
    for a,b in zip(xz,xz[1:]):
        n = max(1,int(np.ceil(np.linalg.norm(b-a)/.68)))
        for x,z in np.linspace(a,b,n,endpoint=False):
            yield x,sol.hauteur(x,z),z
    x,z = xz[-1]
    yield x,sol.hauteur(x,z),z


def verifier(racine,disque):
    sol = Relief.depuis_disque(disque/"friben.bin",json.loads((disque/"friben.json").read_bytes()))
    chemins = [(nom,list(densifier(xz,sol)),largeur,2.4) for nom,xz,largeur in parcours(sol)]
    garde = Chemins(chemins)
    chemin = racine/"jeu/art/friben"
    f = json.loads((racine/"jeu/monde/quartiers_friben.json").read_bytes())["chantiers"]["GeodesFriben"]
    assert len(f["lots"])==7
    scene_assets.audit(chemin,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in f["lots"]],
                            "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    appuis = []
    for cle in f["lots"]:
        p = chemin/(cle+".glb")
        verifier_surfaces(p)
        for obj,sommets,indices,_ in surfaces(p):
            t = sommets[indices]
            assert t[:,:,1].max()<57.
            assert np.max(np.sum((t[:,:,::2]-CENTRE)**2,axis=-1))<102.**2
            garde.examiner(obj,False,t)
            if obj.startswith("Appuis"): appuis.append(t)
    blocs = Sols(appuis)
    n = 0
    distance = 0.
    for nom,ligne,largeur,h in chemins:
        for sens in (1,-1):
            n += blocs.passage(ligne[::sens],largeur=largeur,sol=sol)[0]
            distance += np.linalg.norm(np.diff(ligne,axis=0),axis=1).sum()
    print(f"{len(chemins)} parcours, {distance:.2f} m, {n} appuis, {garde.total} triangles, {len(f['lumieres'])} lumières")


if __name__=="__main__":
    base = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
