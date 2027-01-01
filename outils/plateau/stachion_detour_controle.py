"""Audit des raccords du détour, sur le sol et les GLB livrés.

Depuis le dépôt, python -B outils/plateau/stachion_detour_controle.py.
Les deux fonctions de terrain prennent des coordonnées monde. Seules les
cotes de « verifier » dépendent du site ou de la silhouette du camp.
"""
import json
from pathlib import Path
import sys

import numpy as np
from relief_jeu import Relief
from stachion_auberge_controle import rencontre, verifier_trajet
from stachion_place_controle import scene_assets, triangles


def suivre_sol(sol, faces, chemin, *, rayon=.31, tete=1.79, pas=.10, pente_max=.37):
    """Sonder un chemin sur terrain triangulé et balayer le volume de marche.

    Sur chaque pas, échantillonner le centre et les deux bords du gabarit
    dans le plan XZ. L'obstacle recherché est au-dessus des pieds. Les
    portées artificielles sont vérifiées séparément par verifier_trajet.
    """
    prises = 0
    chemin = np.asarray(chemin, float)
    for a, b in zip(chemin, chemin[1:]):
        l = np.linalg.norm(b - a)
        if l < 1.e-6:
            raise ValueError(f"Tangente indéfinie en {a}")
        u = (b - a) / l
        v = np.array([-u[1], u[0]])
        n = int(np.ceil(l / pas))
        q = np.linspace(a, b, n + 1)
        y = np.array([[sol.hauteur(*(x + v * s)) for s in (-rayon, 0., rayon)] for x in q])
        if not np.isfinite(y).all() or abs(np.diff(y, axis=0)).max() > pente_max * l / n:
            raise ValueError(f"Rupture d'appui entre {a} et {b}")
        if abs(np.diff(y, axis=1)).max() > pente_max * rayon:
            raise ValueError(f"Dévers entre {a} et {b}")
        prises += y.size
        # Passage dans le repère du tronçon. Les fenêtres successives
        # se chevauchent sur la longueur de deux rayons de capsule.
        repere = np.array([[u[0], 0., u[1]], [0., 1., 0.], [v[0], 0., v[1]]])
        tri = (faces - [a[0], 0., a[1]]) @ repere.T
        bas, haut = tri.min(axis=1), tri.max(axis=1)
        ok = (bas[:, 2] < rayon) & (haut[:, 2] > -rayon) & (bas[:, 0] < l + rayon) & (haut[:, 0] > -rayon)
        tri = tri[ok]
        for j in range(n):
            h = y[j:j+2]
            if rencontre(tri, np.array([j*l/n - rayon, h.min()+.146, -rayon]),
                         np.array([(j+1)*l/n + rayon, h.max()+tete, rayon])):
                raise ValueError(f"Obstacle à {q[j]}")
    return prises


def verifier_pieux(sol, faces, *, rayon=.18, ancrage=.31, tolerance=.038):
    """Contrôler le pied des fûts à base horizontale d'un lot dédié.

    Regrouper les sommets des semelles par proximité puis interpoler le
    terrain sous chaque centre. Les semelles ne doivent pas se chevaucher.
    """
    caps = faces[np.ptp(faces[:, :, 1], axis=1) < .001].reshape(-1, 3)
    p = np.unique(caps, axis=0)
    q = p[np.array([y < sol.hauteur(x, z) for x, y, z in p], bool)]
    nb = 0
    while len(q):
        masque = np.linalg.norm(q - q[0], axis=1) <= 2.01 * rayon
        x, y, z = q[masque].mean(axis=0)
        if masque.sum() < 5 or abs(sol.hauteur(x, z) - y - ancrage) > tolerance:
            raise ValueError(f"Semelle hors sol en {x}, {z}")
        nb += 1
        q = q[~masque]
    return nb


def verifier(racine, export):
    art = export / "jeu/art/stachion"
    doc = json.loads((export / "jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["DetourStachion"]
    lots = fiche["lots"]
    assert len(lots) == 6 and all(k.startswith("detour_") for k in lots)
    bilan = scene_assets.audit(art, {"schema": "scene-3d/1", "glb": [cle + ".glb" for cle in lots],
                                    "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})
    sol = Relief(racine, "stachion")
    objets = {}
    for cle in lots:
        for nom, tri in triangles(art / (cle + ".glb"), (0., 0., 0.)):
            assert nom not in objets
            objets[nom] = tri
    nb = sum(verifier_pieux(sol, f) for nom, f in objets.items() if nom.startswith("AppuisPieux"))
    assert nb == 27, nb
    appuis = np.concatenate([f for nom, f in objets.items() if nom.startswith("Appuis")])
    visuel = np.concatenate([f for nom, f in objets.items() if not nom.startswith("Appuis")])
    # La route 9 se termine à l'arrivée, au pied de la montée de l'atelier.
    routes = json.loads((racine/"docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    chemin = routes["voies"][9]["trace"]
    assert tuple(chemin[-1]) == (3390., -1440.)
    sols = [chemin[-10:] + [[3388., -1440.]], [[3398., -1429.], [3398., -1437.], [3390., -1440.]],
            [[3390., -1440.], [3395., -1442.], [3402., -1442.]],
            [[3382.64, -1455.68], [3378., -1455.], [3372., -1455.]]]
    x, z = 3390., -1440.
    h0 = sol.hauteur(x - 2., z) + .008
    h1 = sol.hauteur(x + 8., z + 11.) + .008
    pont = [(-2., h0, 0.), (-9., 13.42, 0.), (-12., 13.42, 0.), (-12., 13.42, 8.)]
    for k in range(1, 9):
        t = k / 8.
        pont.append((-12., 13.42 + 2.9*t - .608*t*(1.-t), 8. + 11.*t))
    pont += [(-12., 16.32, 22.5), (-5., 16.32, 22.5)]
    for k in range(1, 9):
        t = k / 8.
        pont.append((-5. + 9.*t, 16.32 - 2.62*t - .416*t*(1.-t), 22.5))
    pont += [(8., 13.7, 22.5), (8., 13.7, 19.), (8., h1, 11.)]
    trajet = np.array(pont) + [x, 0., z]
    # Ne projeter à chaque tronçon que les faces voisines de sa boîte.
    bas, haut = visuel.min(axis=1), visuel.max(axis=1)
    def alentours(points):
        points = np.array(points)
        q0 = points.min(axis=0) - .59
        q1 = points.max(axis=0) + .59
        return visuel[(bas[:, 0] <= q1[0]) & (haut[:, 0] >= q0[0]) &
                      (bas[:, 2] <= q1[-1]) & (haut[:, 2] >= q0[-1])]
    n = 0
    for ligne in sols:
        for sens in (ligne, ligne[::-1]):
            n += suivre_sol(sol, appuis, sens)
            suivre_sol(sol, alentours(sens), sens)
    for sens in (trajet, trajet[::-1]):
        n += verifier_trajet(appuis, sens)
        for a, b in zip(sens, sens[1:]):
            verifier_trajet(np.concatenate((appuis, alentours((a, b)))), (a, b), garde=.047)
    # Contrôler l'origine géométrique des instances du cordon boisé.
    touches = 0
    for cellule in fiche["instances"]["lisiere"].values():
        for nom, groupes in cellule.items():
            if not nom.startswith(("Pin", "Charme", "Schiste", "Aubepine", "Herbes", "Fougere", "Asters")):
                continue
            fond = (.21 if nom.startswith(("Pin", "Charme")) else .39 if nom.startswith("Schiste")
                    else .1 if nom.startswith("Aubepine") else .037)
            for poses in groupes.values():
                for x, y, z, _, e, _, _ in np.asarray(poses).reshape(-1, 7):
                    assert abs(sol.hauteur(x, z) - y - fond*e) < .001
                    if fond >= .21:
                        for ligne in sols:
                            q = np.array([x, z]) - np.array(ligne)
                            u = q[:-1] - q[1:]
                            proj = np.clip(np.sum(q[:-1]*u, axis=1) / np.sum(u*u, axis=1), 0., 1.)
                            assert np.linalg.norm(q[:-1]-u*proj[:, None], axis=1).min() > .31 + .75 * e
                    touches += 1
    print(bilan, nb, "pieux,", touches, "poses,", n, "sondages de marche, aller et retour")


if __name__ == "__main__":
    base = Path(sys.argv[1] if len(sys.argv)>1 else ".").resolve()
    verifier(base, Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base)
