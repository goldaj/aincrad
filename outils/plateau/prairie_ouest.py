"""Interprétation de l'horizon et des premiers plans de la prairie du 001.

Comme escales.TABLES, centres en X et Z V2. Les données de composition
restent locales à chaque îlot. On laisse les trois accès existants intacts.
"""

from math import hypot, sin, cos, pi
from random import Random

from dalhari import arrondir
from flore_especes import ARBRES
from terrain import local

# Centre X, Z, sol, deux demi-axes, descente, déport de la pointe,
# variété de couverture, essences, nombre de ligneux, nom d'ambiance.
HAUTEURS = {
    "Corniche": (-3497.0, 2052.5, 70.33, 25.3, 23.4, 37.8, 14.0, 3, (1, 5, 12, 15), 7, "Corniche des aiguilles"),
    "Miroirs": (-3671.0, 2069.0, 50.1, 63.0, 45.5, 31.0, 14.0, 4, (11, 12, 1, 18), 48, "Prés des miroirs"),
    "Luciole": (-3985.0, 1922.0, 55.8, 30.6, 26.0, 38.0, -17.0, 5, (15, 19, 19, 13), 13, "Îlot des lucioles"),
    "Fanal": (-4028.0, 1802.0, 67.1, 31.0, 31.0, 46.0, -24.0, 5, (8, 9, 10), 17, "La flèche du fanal"),
    "Croissant": (-3572.0, 1931.0, 79.0, 27.0, 25.3, 36.0, 13.0, 4, (8, 9, 18, 19), 11, "Croissant du soir"),
    "Aloes": (-3362.0, 1433.0, 71.7, 53.0, 56.0, 48.0, -20.0, 5, (5, 7, 13, 16, 19), 52, "Bois des alisiers"),
    "Embrun": (-3400.0, 1783.0, 62.2, 40.0, 43.0, 40.0, 27.0, 5, (0, 1, 2, 14, 18), 39, "Îlot des embruns"),
}
# Positions locales des astres. La dernière valeur vaut un pour les croissants.
ASTRES = {
    "Sources": (0.0, 8.58, 83.8, 4.86, 0.753, 0),
    "Croissant": (-8.4, 6.33, 10.71, 3.65, 1.08, 1),
    "Miroirs": (-25.0, 6.82, 24.1, 2.77, -0.126, 0),
    "Luciole": (9.8, 6.5, -9.6, 4.85, 0.187, 1),
    "Fanal": (16.4, 4.86, 8.2, 3.47, 0.394, 0),
    "Verger": (46.0, 7.53, 7.1, 3.75, 0.084, 1),
}

# L'axe de la vue depuis la corniche reste dégagé entre les deux bouquets.
# Pointes calcaires (X, Z, rayon du pied, hauteur).
CORNES = (
    (-23.09, -5.556, 0.158, 0.97),
    (-22.832, -4.93, 0.094, 0.609),
    (-23.69, -5.27, 0.101, 0.956),
    (-23.53, -6.037, 0.126, 1.161),
    (-22.576, -8.827, 0.111, 0.612),
    (-22.111, -9.244, 0.113, 0.945),
    (-21.604, -9.341, 0.124, 0.776),
    (-21.768, -10.567, 0.149, 1.244),
    (-21.24, -11.206, 0.119, 0.928),
    (-19.733, -11.04, 0.201, 1.476),
    (-15.879, -10.72, 0.252, 1.61),
    (-14.53, -13.8, 0.21, 1.37),
    (-12.42, 3.29, 0.341, 2.47),
    (-12.9, 4.39, 0.212, 1.18),
    (6.76, -4.59, 0.383, 2.227),
)


def peupler(sites):
    """Placements stables par lieu, indépendants du nombre de jardins voisins."""
    for nom, (x, z, y, w, d, h, b, nature, palette, nombre, nom_long) in HAUTEURS.items():
        hasard = Random("001/prairie/" + nom)
        arbres = []
        fleurs = []

        def libre(u, v):
            if nom == "Corniche" and u < 1.6 and -13.1 < v < 1.2:
                return False
            if nom == "Croissant" and (u < 6.57 or v > 3.74):
                return False
            if nom == "Miroirs" and (v > 11.8 or (u < 5.4 and v > -31.0)):
                return False
            if nature in (4, 5) and min(abs(u), abs(v)) < 2.37:
                return False
            if nom in ASTRES:
                a, _, c, r, *_ = ASTRES[nom]
                if hypot(u - a, v - c) < r + 4.4:
                    return False
            return all(hypot(u - p, v - q) > 1.3 + r for p, q, r, _ in (CORNES if nom == "Corniche" else ()))

        for _ in range(nombre * 112):
            if len(arbres) >= nombre:
                break
            u, v = hasard.uniform(-w, w), hasard.uniform(-d, d)
            if not libre(u, v) or not 0.26 < hypot(u / w, v / d) < 0.871:
                continue
            if nature == 4 and hypot(u / w, v / d) < 0.696:
                continue
            espece = ARBRES[hasard.choice(palette)]
            r = hasard.uniform(1.079, 3.281)
            e = min(hasard.uniform(0.82, 1.29) * r, (89.0 - y) / espece.hauteur)
            if any(hypot(u - a[1], v - a[2]) < 0.827 * (a[3] + r) for a in arbres):
                continue
            arbres.append(
                [
                    espece.nom,
                    *arrondir(
                        u, v, r, e, hasard.uniform(-pi, pi), e * espece.hauteur, max(r * espece.tronc, 0.086)
                    ),
                ]
            )

        def bouquet(u, v, espece, taille):
            for _ in range(hasard.randint(7, 15)):
                a, c = u + hasard.gauss(0, 0.75), v + hasard.gauss(0, 0.61)
                if hypot(a / w, c / d) > 0.952 or any(hypot(q[1] - a, q[2] - c) < q[7] + 0.23 for q in arbres):
                    continue
                if any(hypot(q[1] - a, q[2] - c) < 0.239 for q in fleurs):
                    continue
                if nature == 4 and hypot(a / w, c / d) < 0.729:
                    continue
                if nom == "Corniche" and a < -10 and abs(c + 6.5 - (a + 18) * 0.333) < 0.516:
                    continue
                e = taille * hasard.uniform(0.584, 1.193)
                fleurs.append(
                    [
                        espece,
                        *arrondir(a, c, e, e * hasard.uniform(0.853, 1.267), hasard.uniform(-pi, pi), 1.25 * e),
                    ]
                )

        for _ in range(24):
            a = hasard.uniform(-pi, pi)
            r = hasard.uniform(0.735 if nature == 4 else 0.246, 0.918)
            espece = hasard.choice(
                ("Iris", "Anemone", "Trefle")
                if nature == 4
                else ("Anemone", "Trefle", "Aster", "Fougere", "Pavot")
            )
            bouquet(cos(a) * r * w, sin(a) * r * d, espece, 1.011)
        if nom == "Corniche":
            for u, v, espece, e in [
                (-20.32, -5.452, "Anemone", 0.76),
                (-19.41, -5.1, "Trefle", 1.14),
                (-21.1, -9.08, "Aster", 0.64),
                (-19.14, -8.92, "Trefle", 0.99),
                (-19.23, -4.39, "Pavot", 0.699),
                (-17.2, -4.3, "Aster", 0.783),
            ]:
                bouquet(u, v, espece, e)
        sites[nom] = dict(
            centre=list(local(x, z)),
            y=y,
            w=w,
            d=d,
            h=h,
            b=b,
            rayon=max(w, d, abs(b)) + 4,
            genre="table",
            pres=nature,
            titre=nom_long,
            arbres=arbres,
            fleurs=fleurs,
        )
    sites["Corniche"]["cornes"] = CORNES
    for nom, astre in ASTRES.items():
        sites[nom]["astre"] = astre
