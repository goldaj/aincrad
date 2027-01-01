"""Éprouver les deux voies, les neuf rues et les loggias sur les poses finales."""
from argparse import ArgumentParser
from itertools import pairwise
from math import ceil, hypot
import json
from pathlib import Path

import numpy as np

from shapely import LineString, Point

from degagements_quartiers import instances
from galeries_controle import Chemins
from relief_jeu import Relief
from stachion_place_controle import RACINE, scene_assets
from surfaces import surfaces, verifier_surfaces


def itineraire(sol, trace, largeur, nom, mesures, pas=.35):
    """Sonder le terrain dans les deux sens, au centre et aux deux bords."""
    axe = []
    pente = 0.
    for (x, z), (x1, z1) in pairwise(trace):
        dx, dz = x1-x, z1-z
        longueur = hypot(dx, dz)
        u, v = -dz/longueur, dx/longueur
        a = np.linspace(0., 1., ceil(longueur/pas)+1)
        for t in (0., .5*largeur-.044, -.5*largeur+.044):
            y = np.array([sol.hauteur(x+dx*k+t*u, z+dz*k+t*v) for k in a])
            pente = max(pente, float(np.max(np.abs(np.diff(y))))*(len(a)-1)/longueur)
            mesures[0] += len(y)
            if t==0.:
                axe.append((x, y[0], z))
    x, z = trace[-1]
    axe.append((x, sol.hauteur(x, z), z))
    if not np.isfinite(pente) or pente>.41:
        raise ValueError(f"{nom}, pente du chemin {pente:.3f}")
    mesures[1] = max(pente, mesures[1])
    return nom, axe, largeur, 2.45


def parcours(plan, donnees):
    # Les douze axes de traversée sont dérivés des emprises de la carte.
    halles = []
    for typ, x, z, largeur, e, a in plan["batiments"]:
        if typ!="toit" or hypot(x-3240., z-1720.)>80.:
            continue
        def porte(t):
            return x-t*np.sin(a), 13.03, z+t*np.cos(a)
        halles.append((f"loggia {len(halles)}", [porte(t*e*.477) for t in (-1, 1)],
                       largeur/13.*2.25, 2.374))
    if len(halles)!=12:
        raise ValueError("Nombre de traversées du village à revoir")
    detours = [
        ("puits", [(3234.7, 1728.81), (3240., 1720.), (3246.61, 1721.6)]),
        ("bassin", [(3226.73, 1714.05), (3216.24, 1710.18), (3203.19, 1706.9)]),
        ("rose", [(3970., 440.), (3981., 437.), (3993.2, 434.38)]),
    ]
    haltes = []
    for groupes in donnees["instances"]["relais_argile"].values():
        for nom, portees in groupes.items():
            if nom.startswith("AbriDuSel"):
                for poses in portees.values():
                    for x, y, z, a, largeur, _, e in np.array(poses).reshape(-1, 7):
                        halte = [(x-t*np.sin(a), z+t*np.cos(a)) for t in (-2.446, 0., 3.282)]
                        if hypot(x-3240., z-1720.)>80.:
                            axes = [LineString(plan["voies"][i]) for i in (6, 18)]
                            axe = min(axes, key=Point(x, z).distance)
                            t = axe.interpolate(axe.project(Point(x, z)))
                            # Accès au plus près de la piste, jusque sous l'abri.
                            halte.append((t.x, t.y))
                        haltes.append((f"abri {len(haltes)}", halte))
    if len(haltes)!=11:
        raise ValueError("Nombre d'abris à revoir")
    return halles, detours, haltes


def verifier(jeu, terrain, carte):
    monde = terrain/"monde" if (terrain/"monde/stachion.bin").exists() else terrain
    plan = json.loads((monde/"stachion.json").read_text(encoding="utf-8"))
    atlas = json.loads((carte/"donnees/traces.json").read_text(encoding="utf-8-sig"))
    sol = Relief.depuis_disque(monde/"stachion.bin", plan)
    mesures = [0, 0.]
    routes = []
    for cle, nombres, groupe in (("voies", (6, 18), "voies"), ("rues", range(72, 81), "annexes")):
        for i in nombres:
            f = atlas[cle][i]
            if f["trace"]!=plan[groupe][i]:
                raise ValueError(f"{cle} {i} à revoir")
            routes.append(itineraire(sol, f["trace"], f["largeur"], f"{cle} {i}", mesures))
    route = Chemins(routes)
    fiche = json.loads((jeu/"monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    donnees = fiche["chantiers"]["RelaisStachion"]
    art = jeu/"art/stachion"
    glb = [cle+".glb" for cle in sorted(set(donnees["lots"])|set(donnees["instances"]))]
    scene_assets.audit(art, {"schema":"scene-3d/1", "glb":glb,
                       "attributes":["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})
    halles, detours, haltes = parcours(plan, donnees)
    loggias = Chemins(halles)
    supplement = [0, 0.]
    acces = Chemins([itineraire(sol, trace, .922, nom, supplement, .121)
                     for nom, trace in detours+haltes])

    def examiner(nom, contact, faces):
        route.examiner(nom, contact, faces)
        loggias.examiner(nom, contact, faces)
        acces.examiner(nom, contact, faces)
    for cle in donnees["lots"]:
        chemin = art/(cle+".glb")
        verifier_surfaces(chemin)
        for nom,pts,tri,_ in surfaces(chemin):
            examiner(nom, nom.startswith("Appuis"), pts[tri])
    for nom, contact, faces in instances(jeu, "stachion", "RelaisStachion"):
        examiner(nom, contact, faces)
    loggias.sondes(.113)
    print(f"{len(detours)} détours et {len(haltes)} abris sur {supplement[0]} sondes, pente ≤ {supplement[1]:.3f}")
    print(f"{len(routes)} axes, {route.longueurs.sum():.2f} m en plan, {mesures[0]} sondes, "
          f"pente absolue ≤ {mesures[1]:.3f}, {route.total} triangles après pose")


if __name__=="__main__":
    args = ArgumentParser()
    args.add_argument("--jeu", type=Path, default=RACINE/"jeu")
    args.add_argument("--carte", type=Path, default=RACINE/"docs/cartes/006-v1")
    args.add_argument("--terrain", type=Path)
    opt = args.parse_args()
    verifier(opt.jeu, opt.terrain or opt.jeu, opt.carte)
