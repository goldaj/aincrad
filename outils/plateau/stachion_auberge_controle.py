"""Audit des appuis, des dégagements et des deux vues depuis la 201.

Exécuter depuis le dépôt. Le gabarit et les prélèvements au sol peuvent
être repris pour d'autres volées, quel que soit leur axe horizontal.
"""
import json
from pathlib import Path
import sys

import numpy as np
from stachion_place_controle import RACINE, scene_assets, triangles


def rencontre(faces, mini, maxi):
    """Intersection de triangles et d'une boîte par les axes séparateurs."""
    milieu, rayon = .5 * (mini + maxi), .5 * (maxi - mini)
    f = faces[((faces.min(axis=1) <= maxi) & (faces.max(axis=1) >= mini)).all(axis=1)] - milieu
    if not len(f):
        return False
    aretes = np.roll(f, 1, axis=1) - f
    normale = np.cross(aretes[:, 0], aretes[:, 1])
    axes = np.cross(aretes[:, :, None], np.eye(3)).reshape(len(f), 9, 3)
    axes = np.concatenate((normale[:, None], axes), axis=1)
    pr = f @ axes.transpose(0, 2, 1)
    limite = abs(axes) @ rayon + 1.e-10
    return ((pr.min(axis=1) <= limite) & (pr.max(axis=1) >= -limite)).all(axis=1).any()


def verifier_trajet(faces, points, *, rayon=.31, tete=1.79, pas=.05, garde=.016):
    """Contrôle continu au-dessus des pieds et trois lignes d'appuis.

    Dans le repère du tronçon, la pente est rabattue à l'horizontale.
    Une boîte balaie le trajet sur toute sa largeur. Le jeu aux pieds
    inclut la hauteur prise sur le rayon lors du changement de pente.
    """
    prises = 0
    points = np.asarray(points, dtype=float)
    for a, b in zip(points, points[1:]):
        x, y, z = b - a
        l = np.hypot(x, z)
        if l < .001:
            raise ValueError(f"Tronçon vertical ou nul en {a}")
        t, v = np.array([x, 0., z]) / l, np.array([-z, 0., x]) / l
        f = (faces - a) @ np.array([t, [0., 1., 0.] - t * (y / l), v]).T
        marge = abs(y / l) * rayon
        assert not rencontre(f, np.array([0., garde, -rayon]),
                             np.array([l, tete, rayon])), (a, b, "obstacle")
        # Aux deux bouts, prolonger le passage au-delà de l'axe du palier
        # jusqu'au rayon du corps, hors de l'arrondi du talon.
        assert not rencontre(f, np.array([-rayon, rayon, -rayon]),
                             np.array([l + rayon, tete + marge, rayon])), (a, b, "angle")
        # Ne retenir que les faces au niveau et à la pente attendus.
        sol = f[(np.max(abs(f[:, :, 1]), axis=1) < garde) &
                (f[:, :, 2].min(axis=1) <= rayon) & (f[:, :, 2].max(axis=1) >= -rayon)]
        p, q, r = sol[:, :, [0, 2]].transpose(1, 0, 2)
        u, v = q - p, r - p

        def determinant(a, b):
            return a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]
        det = determinant(u, v)
        ok = abs(det) > 1.e-7
        u, v, p, det = u[ok], v[ok], p[ok], det[ok]
        for lateral in (-rayon * .8, 0., rayon * .8):
            ligne = np.linspace((0., lateral), (l, lateral), int(np.ceil(l / pas)) + 1)
            w = ligne[:, None] - p
            i, j = determinant(w, v) / det, determinant(u, w) / det
            bien = ((i > -.0002) & (j > -.0002) & (i + j < 1.0002)).any(axis=1)
            assert bien.all(), (a, b, "appui manquant", ligne[~bien][0])
            prises += len(ligne)
    return prises


def verifier(export):
    dossier = export / "jeu/art/stachion"
    doc = json.loads((export / "jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    lots = doc["chantiers"]["AubergeStachion"]["lots"]
    audit = scene_assets.audit(dossier, {"schema": "scene-3d/1", "glb": [nom + ".glb" for nom in lots],
                                      "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})
    objets = {}
    for lot in lots:
        for nom, tri in triangles(dossier / (lot + ".glb"), (2420., 15.06, -2438.)):
            assert nom not in objets
            objets[nom] = tri
    appuis = np.concatenate([f for nom, f in objets.items() if nom.startswith("Appuis")])
    visuel = np.concatenate([f for nom, f in objets.items() if not nom.startswith("Appuis")])
    assert len(lots) == 4 and len(objets) == 13
    # Le terrain du plateau rejoint la petite pente à 12,495 m.
    assert not rencontre(appuis, np.array([11.8, .015, -.31]), np.array([16., 1.79, .31]))
    assert not rencontre(visuel, np.array([11.8, .015, -.31]), np.array([16., 1.79, .31]))
    trajet = [(12.495, -.06, 0.), (12., 0., 0.), (-10.7, 0., 0.), (-10.7, 0., 2.4), (-9.4, 0., 2.4),
              (1.8, 4., 2.4), (9.6, 4., 2.4), (9.6, 4., 6.)]
    n = 0
    detour = [(5.6, 0., -1.32), (5.6, 0., 7.01), (-10.7, 0., 7.01), (-10.7, 0., 2.4)]
    for ligne in (trajet, trajet[::-1], detour, detour[::-1]):
        n += verifier_trajet(appuis, ligne)
        # Relever les intrusions visibles au-dessus des marches.
        verifier_trajet(np.concatenate((appuis, visuel)), ligne, garde=.112)
    # Fenêtres sud et est. Espace libre centré sur l'œil, hors meneaux.
    for a, b in (((9.41, 5.52, 5.918), (9.81, 5.82, 8.67)),
                 ((9.53, 5.52, 5.721), (12.52, 5.82, 6.102))):
        for surfaces in (visuel, appuis):
            assert not rencontre(surfaces, np.array(a), np.array(b)), (a, b)
    print(audit, len(objets), "maillages,", n, "appuis aller-retour, deux baies libres")


if __name__ == "__main__":
    verifier(Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE)
