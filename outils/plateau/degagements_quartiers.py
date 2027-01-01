"""Contrôles communs des quartiers à instances. Coordonnées X, hauteur, Z en mètres.

Les appuis et les modèles visibles sont relus dans les GLB avec les matrices
du registre. Une terrasse plane se vérifie en donnant sa hauteur. Pour une
pente, segmenter la voie et contrôler les tranches à leurs propres cotes.
"""
from math import cos, sin
import json

import numpy as np
from shapely import LineString, box, distance

from surfaces import surfaces, verifier_surfaces


def instances(jeu, quartier, chantier):
    """Rendre le nom, le statut d'appui et les triangles à leur pose finale."""
    fichier = jeu/"monde"/f"quartiers_{quartier}.json"
    fiche = json.loads(fichier.read_text(encoding="utf-8"))["chantiers"][chantier]
    for banque, cellules in fiche["instances"].items():
        glb = jeu/"art"/quartier/f"{banque}.glb"
        verifier_surfaces(glb)
        modeles = {nom: (pts, idx) for nom, pts, idx, _ in surfaces(glb)}
        for familles in cellules.values():
            for nom, portees in familles.items():
                contact = "Appuis"+nom
                noms = [nom]
                if banque in fiche.get("appuis", []) and contact in modeles:
                    noms.append(contact)
                for poses in portees.values():
                    for x, y, z, a, l, h, e in np.asarray(poses, float).reshape(-1, 7):
                        co, si = cos(a), sin(a)
                        matrice = [[l*co, 0, l*si], [0, h, 0], [-e*si, 0, e*co]]
                        for cle in noms:
                            pts, idx = modeles[cle]
                            yield nom, cle==contact, (pts@matrice+[x,y,z])[idx]


def empreintes(triangles, sol, pied=.082, tete=2.65):
    """Rejet prudent par boîte de chaque triangle. Un échec est à examiner en jeu."""
    y = triangles[:, :, 1]
    t = triangles[(y.min(axis=1)<sol+tete) & (y.max(axis=1)>sol+pied), :, ::2]
    if not len(t):
        return np.empty(0, object)
    return box(*t.min(axis=1).T, *t.max(axis=1).T)


def degagements(obstacles, chemins):
    """Chemins nommés, définis par leurs points X/Z et leur demi-largeur libre."""
    if not len(obstacles) or not chemins:
        raise ValueError("Contrôle vide")
    marges = {}
    for nom, points, rayon in chemins:
        marge = float(distance(LineString(points), obstacles).min())-rayon
        if not np.isfinite(marge) or marge<-.001:
            raise ValueError(f"{nom} · saillie possible de {-marge:.3f} m")
        marges[nom] = round(marge, 3)
    return marges


def profil(appuis, chemin, sol, plafond):
    """Hauteur du plus haut appui à chaque point du trajet, sous le plafond indiqué."""
    a, b, c = appuis.transpose(1, 0, 2)
    u, v = b-a, c-a
    det = u[:,0]*v[:,2]-u[:,2]*v[:,0]
    ok = np.abs(det)>1.e-9
    a, u, v, det = a[ok], u[ok], v[ok], det[ok]
    hauteurs = []
    for x, z in chemin:
        j = ((x-a[:,0])*v[:,2]-(z-a[:,2])*v[:,0])/det
        k = ((z-a[:,2])*u[:,0]-(x-a[:,0])*u[:,2])/det
        y = a[:,1]+j*u[:,1]+k*v[:,1]
        dedans = (j>=-1.e-7) & (k>=-1.e-7) & (j+k<=1.0000001) & (y<=plafond)
        hauteurs.append(y[dedans].max(initial=sol))
    return np.asarray(hauteurs)
