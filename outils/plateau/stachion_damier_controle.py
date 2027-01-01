"""Marche sur les deux escaliers et le sol réel avec les volumes alentour.

python -B outils/plateau/stachion_damier_controle.py [racine] [export]
"""
import json
from pathlib import Path
import sys
import numpy as np
from shapely import LineString, box, polygons, distance
from relief_jeu import Relief
from stachion_abords_controle import lire_poses, limites
from stachion_place_controle import scene_assets, triangles, RACINE
from stachion_detour_controle import suivre_sol
from stachion_auberge_controle import verifier_trajet
from stachion_damier_plan import GALERIE, GRANDE_RUE, DETOURS, CHEMINS


def fiche(dossier):
    return json.loads((dossier / "jeu/monde/quartiers_stachion.json").read_text(
        encoding="utf-8-sig"))["chantiers"]


def lire(dossier, cle):
    return dict(triangles(dossier / "jeu/art/stachion" / (cle+".glb"), (0.,0.,0.)))


def voisins(racine, emprise):
    # Charger les contacts des maisons, de leurs perrons et des abords concernés.
    scenes=fiche(racine)
    for nom in ("RuesStachion","AbordsStachion","PlaceStachion"):
        f=scenes[nom]
        for cle in f.get("appuis",[]):
            objets=lire(racine,cle)
            for k,q,m in lire_poses(f["instances"][cle]):
                if not (emprise[0]-42<q[0]<emprise[2]+42 and emprise[1]-42<q[2]<emprise[3]+42):
                    continue
                if "Appuis"+k in objets:
                    yield objets["Appuis"+k]@m+q
        for cle in f["lots"]:
            for k,tri in lire(racine,cle).items():
                if k.startswith("Appuis"):
                    yield tri


def rues(routes,tri,nom):
    rect=limites(tri)
    # Inclut la rive du couronnement et l'égout du toit, en plus des appuis.
    bord=polygons(tri[:,:,::2])
    marge=100.
    for ligne,l in routes:
        if ligne.distance(rect)>l+3.:
            continue
        d=distance(ligne,bord).min()-l
        assert d>=0., (nom,round(d,3),ligne.coords[0])
        marge=min(marge,d)
    return marge


def secteurs(triangles):
    """Filtrer une seule fois les faces dehors, avant de balayer chaque chemin."""
    mini=triangles[:,:,::2].min(axis=1)
    maxi=triangles[:,:,::2].max(axis=1)
    def selection(chemin):
        points=np.asarray(chemin)[:,[0,-1]]
        masque=(maxi>=points.min(axis=0)-.5)&(mini<=points.max(axis=0)+.5)
        return triangles[masque.all(axis=1)]
    return selection


def verifier(racine,export):
    lot=fiche(export)["DamierStachion"]
    art=export / "jeu/art/stachion"
    scene_assets.audit(art, {"schema":"scene-3d/1","glb":[cle+".glb" for cle in lot["lots"]],
                            "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    plan=json.loads((racine / "docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    routes=[(LineString(v["trace"]),v["largeur"]/2.) for v in plan["voies"]+plan["rues"]]
    appuis,volumes,marges=[],[],[]
    for cle in lot["lots"]:
        for nom,tri in lire(export,cle).items():
            assert not limites(tri).intersects(box(2175.,-2445.,2225.,-2395.))
            marges.append(rues(routes,tri,nom))
            volumes.append(tri)
            if nom.startswith("Appuis"):
                appuis.append(tri)
    sol=Relief(racine,"stachion")
    region=(2172.,-2502.,2262.,-2209.)
    autres=list(voisins(racine,region))
    contacts=secteurs(np.concatenate(appuis+autres))
    visuel=secteurs(np.concatenate(volumes+autres))
    points=0
    # Les reliefs en étages et les grilles ne doivent laisser aucune première marche en l'air.
    for palier in (GRANDE_RUE,GALERIE):
        for x,y,z in (palier[0],palier[-1]):
            assert abs(sol.hauteur(x,z)-y)<.016, (x,z)
    for chemin in (GRANDE_RUE,GALERIE,*DETOURS):
        points+=verifier_trajet(contacts(chemin),chemin)
        verifier_trajet(visuel(chemin),chemin,garde=.117)
    for nom,chemin in CHEMINS.items():
        try:
            points+=suivre_sol(sol,visuel(chemin),chemin,pas=.083)
        except ValueError as exc:
            raise ValueError(f"{nom} · {exc}") from exc
    print(len(volumes),"maillages,",sum(map(len,appuis)),"triangles de contact,",
          points,"prises de pied, marge des rues",round(min(marges),3),"m")


if __name__=="__main__":
    racine=Path(sys.argv[1]) if len(sys.argv)>1 else RACINE
    verifier(racine,Path(sys.argv[2]) if len(sys.argv)>2 else racine)
