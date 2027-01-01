"""Audit des emprises et des dégagements de l'axe des boutiques.

python -B outils/plateau/stachion_abords_controle.py [racine] [export]
Analyse les poses réellement livrées en appliquant les matrices du jeu.
"""
from pathlib import Path
import json
import sys

import numpy as np
from shapely import LineString, MultiPoint, STRtree, box

from relief_jeu import Relief
from stachion_abords_plan import implantation
from stachion_detour_controle import suivre_sol
from stachion_place_controle import scene_assets, triangles


def lire_poses(banque):
    for cellule in banque.values():
        for nom, classes in cellule.items():
            for poses in classes.values():
                for x, y, z, a, l, h, e in np.array(poses, float).reshape(-1, 7):
                    c, s = np.cos(a), np.sin(a)
                    m = np.array([[c*l, 0., s*l], [0., h, 0.], [-s*e, 0., c*e]])
                    yield nom, np.array([x, y, z]), m


def limites(tri):
    p = tri.reshape(-1, 3)[:, [0, 2]]
    return box(*p.min(axis=0), *p.max(axis=0))


def verifier(racine, export):
    art = export / "jeu/art/stachion"
    doc = json.loads((export / "jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["AbordsStachion"]
    principal, detail = "abords_treilles", "abords_email"
    assert fiche["appuis"] == [principal] and set(fiche["instances"]) == {principal, detail}
    audit = scene_assets.audit(art, {"schema": "scene-3d/1", "glb": [principal+".glb", detail+".glb"],
                                    "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})
    poses, maisons = implantation(racine)
    p = list(lire_poses(fiche["instances"][principal]))
    assert len(p) == len(poses) + 2 * len(maisons)
    assert len(p) == len(list(lire_poses(fiche["instances"][detail])))
    modele = {nom: f for cle in (principal,detail)
              for nom,f in triangles(art/(cle+".glb"), (0.,0.,0.))}
    plan = json.loads((racine/"docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    routes = [(LineString(v["trace"]), v["largeur"]/2.) for v in plan["voies"] + plan["rues"]]
    routes = [(v, l) for v,l in routes if v.distance(box(2040.,-2491.,2500.,-2330.)) < l]
    carre = box(2175., -2445., 2225., -2395.)
    sol = Relief(racine, "stachion")
    ajouts, appuis, marges = [], [], []
    for nom, q, m in p:
        assert nom in modele and "Proche"+nom in modele, nom
        contact = "Appuis"+nom
        visuel = np.concatenate((modele[nom],modele["Proche"+nom])) @ m + q
        rect = limites(visuel)
        assert not rect.intersects(carre)
        if nom.startswith("AbriCorniche"):
            # L'angle du débord doit s'appuyer au bord de la terrasse.
            assert any(abs(q[1] - (h+4.203+3.2*(n-1))) < .002 and
                       abs(max(abs(q[0]-2200.-x)-l/2,abs(q[2]+2420.-z)-e/2)) < .002
                       for x,h,z,l,e,n,i in maisons), q
        else:
            assert abs(sol.hauteur(q[0], q[2])-q[1]) < .002
            for x,z in list(rect.exterior.coords)[:4]:
                assert abs(sol.hauteur(x,z)-q[1]) < .01
            ajouts.append((nom, rect))
        if contact in modele:
            tri = modele[contact] @ m + q
            appuis.append(tri)
            b = MultiPoint(tri.reshape(-1, 3)[:, [0, 2]]).convex_hull
        else:
            assert nom.startswith("AbriBord") and visuel[:,:,1].max() < 15.05
            b = rect
        marges.append((min(ligne.distance(b)-l for ligne,l in routes), nom, q.tolist()))
    assert min(marges)[0] >= -.001, min(marges)
    for i, (nom, r) in enumerate(ajouts):
        for autre, b in ajouts[:i]:
            assert r.intersection(b).area < .003, (nom, autre, r.bounds, b.bounds)
    # Contrôler aussi les seuils et les loges déjà intégrés dans la place.
    base = json.loads((racine/"jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))["chantiers"]
    for lot in base["PlaceStachion"]["lots"]:
        for cle, f in triangles(racine/"jeu/art/stachion"/(lot+".glb"), (0.,0.,0.)):
            if not cle.startswith("Appuis"):
                continue
            f = f[f[:,:,1].max(axis=1)>15.129]
            if not len(f):
                continue
            for nom, rect in ajouts:
                if rect.distance(carre) >= 21. or not limites(f).intersects(rect):
                    continue
                x,z,x1,z1 = rect.bounds
                proches = f[(f[:,:,0].max(axis=1)>x)&(f[:,:,0].min(axis=1)<x1)&
                             (f[:,:,2].max(axis=1)>z)&(f[:,:,2].min(axis=1)<z1)]
                for face in proches:
                    assert not MultiPoint(face[:,[0,2]]).convex_hull.intersects(rect), (nom,cle,rect.bounds)
    # Confronter les décors à l'emprise de chaque façade et de chaque
    # devanture après orientation et mise à l'échelle dans le registre.
    index = STRtree([r for _,r in ajouts])
    for cle in ("stachion_ilots", "stachion_boutiques"):
        coques = {k[6:]:f for k,f in triangles(racine/"jeu/art/stachion"/(cle+".glb"), (0.,0.,0.))
                  if k.startswith("Appuis")}
        for nom, q, m in lire_poses(base["RuesStachion"]["instances"][cle]):
            if nom not in coques or not (2030.<q[0]<2510. and -2510.<q[2]<-2314.):
                continue
            faces = coques[nom] @ m + q
            f = faces[faces[:,:,1].min(axis=1) < 22.]
            if len(f):
                b = limites(f)
                for i in index.query(b):
                    assert ajouts[i][1].distance(b) > .003, (nom, q, ajouts[i])
    for nom, rect in ajouts:
        assert not rect.intersects(box(2407.61,-2446.52,2432.42,-2429.46)), (nom, rect)
    # Cheminer sur la totalité de l'axe est et revenir jusqu'au portail.
    chemin = [[2225.,-2420.],[2442.,-2420.],[2442.,-2438.],[2432.5,-2438.]]
    contacts = np.concatenate(appuis)
    n = sum(suivre_sol(sol,contacts,t,pas=.193) for t in (chemin,chemin[::-1]))
    print(audit, len(p), "poses principales,", len(routes), "voies, marge minimale",
          round(min(marges)[0],3), "m,", n, "sondages de marche")


if __name__ == "__main__":
    base = Path(sys.argv[1] if len(sys.argv)>1 else ".").resolve()
    verifier(base, Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base)
