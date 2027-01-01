"""Blender sans affichage. Vérifier les tentures dans les triangles des GLB exportés."""
from collections import Counter
import json
from math import cos, sin
from pathlib import Path
import sys

from mathutils.bvhtree import BVHTree
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from surfaces import surfaces


def arbre(triangles):
    n = len(triangles)
    return BVHTree.FromPolygons(triangles.reshape(-1, 3).tolist(),
                                np.arange(3*n).reshape(n, 3).tolist(), all_triangles=True)


def poser(faces, position):
    x,y,z,a = position
    return faces @ [[cos(a),0,sin(a)], [0,1,0], [-sin(a),0,cos(a)]] + [x,y,z]


def examiner(racine, adresse):
    plan = racine/"jeu/monde/interieurs_001_additions"/(adresse+".json")
    poses = json.loads(plan.read_bytes())["series"]
    asset = racine/"jeu/art/interieurs_001"/(adresse+".glb")
    murs, fenetres, noms = [], [], []
    for nom, points, indices, surface in surfaces(asset):
        if nom.startswith("Appuis"):
            continue
        if nom.startswith("SerieCroisee"):
            m = surface[indices[:,0]]
            tri = points[indices]
            tissu = tri[m == 21]
            if not len(tissu):
                continue
            # Le plateau de chêne saillant et ses joues sous la fenêtre.
            appui = tri[(m == 2) & (tri[:,:,1].max(1) < -.23) & (tri[:,:,2].max(1) > .289)]
            # Exclure les montants noyés dans le mur. La tringle et ses embouts
            # se trouvent au-dessus du centre de la baie et devant son cadre.
            tringle = tri[((m == 2) | (m == 9)) & (tri[:,:,1].min(1) > .16)
                          & (tri[:,:,2].min(1) > .190)]
            if not len(appui) or not len(tringle):
                raise ValueError(f"{nom} · appui ou tringle absents")
            for position in poses[nom]:
                fenetres.append((nom, poser(tissu,position), poser(appui,position),
                                 poser(tringle,position)))
        else:
            for position in poses.get(nom, [[0,0,0,0]]):
                murs.append(poser(points[indices],position))
                noms.append(nom)
    minimum = {"e00012":24, "e00016":28}.get(adresse, 1)
    if len(fenetres) < minimum or not murs:
        raise ValueError("Aucune fenêtre habillée ou aucun mur")
    decor = arbre(np.concatenate(murs))
    bornes = np.cumsum([len(f) for f in murs])
    conflits = Counter()
    for nom,tissu,appui,barre in fenetres:
        lin = arbre(tissu)
        if lin.overlap(arbre(appui)):
            conflits["ourlet contre appui"] += 1
        for cle, objet in (("tringle",arbre(barre)), ("rideau",lin)):
            touches = {noms[np.searchsorted(bornes, i, side="right")] for _,i in objet.overlap(decor)}
            if touches:
                print(nom[12:-2], cle, sorted(touches))
            for piece in touches:
                conflits[cle+" contre "+piece] += 1
    print(adresse, len(fenetres), "baies habillées", dict(conflits), flush=True)
    return len(conflits)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--")+1:]
    if len(args) < 2:
        raise ValueError("Indiquer le dossier et au moins une adresse")
    erreurs = sum(examiner(Path(args[0]), cle) for cle in args[1:])
    if erreurs:
        raise ValueError(f"{erreurs} types de contacts à examiner")
