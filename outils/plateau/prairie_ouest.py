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
    "Corniche": (
        -3532.7055,
        2159.5284,
        70.33,
        25.3,
        23.4,
        37.8,
        14.0,
        3,
        (1, 5, 12, 15),
        7,
        "Corniche des aiguilles",
    ),
    "Miroirs": (
        -3698.0,
        2107.0,
        36.87,
        67.0,
        44.0,
        23.89,
        14.0,
        6,
        (8, 8, 10, 12, 18, 19),
        92,
        "Prés des miroirs",
    ),
    "Luciole": (
        -3827.65,
        1924.09,
        35.76,
        36.1,
        21.76,
        23.31,
        -27.13,
        7,
        (15, 19, 19, 13),
        0,
        "Îlot des lucioles",
    ),
    "Fanal": (-3784.62, 1889.85, 44.1, 31.0, 16.0, 31.763, -24.4, 7, (8, 9, 10), 0, "La flèche du fanal"),
    "Braise": (-3810.3, 2140.33, 31.44, 17.92, 12.747, 14.526, -4.23, 7, (5, 18, 19), 0, "Vasque de la braise"),
    # AJ01, vers 5 min 59 s. Le croissant de gauche repose sur une
    # petite coupe, entre les Prés des miroirs et la Braise.
    "Amande": (-3775.0, 2139.0, 57.72, 13.82, 13.18, 14.59, -8.63, 7, (15, 17, 19, 16), 13, "Coupe en amande"),
    "Croissant": (-3533.0, 2050.0, 75.61, 61.0, 23.0, 38.0, 28.83, 4, (8, 9, 18, 19), 36, "Croissant du soir"),
    "Aloes": (-3362.0, 1433.0, 71.7, 53.0, 56.0, 48.0, -20.0, 5, (5, 7, 13, 16, 19), 52, "Bois des alisiers"),
    "Embrun": (-3400.0, 1783.0, 62.2, 40.0, 43.0, 40.0, 27.0, 5, (0, 1, 2, 14, 18), 39, "Îlot des embruns"),
    # Les quatre profils de l'éclaircie, de l'est vers l'ouest.
    "Aurore": (
        -2701.9,
        2435.0,
        57.83,
        65.3,
        46.6,
        43.72,
        22.932,
        5,
        (9, 8, 1, 1, 5, 14),
        86,
        "Haut pré de l’aurore",
    ),
    "Ardoises": (
        -2961.61,
        2305.0,
        44.38,
        41.29,
        21.67,
        22.56,
        -3.237,
        5,
        (8, 9, 10, 8, 1, 13),
        43,
        "Jardin des ardoises",
    ),
    "Brume": (
        -3208.71,
        2529.0,
        55.74,
        52.4,
        32.01,
        27,
        -0.11,
        5,
        (2, 7, 13, 16, 19),
        62,
        "Les îles de la brume",
    ),
    "Merisiers": (
        -3193.69,
        2149.0,
        34.93,
        35.18,
        28.1,
        19.71,
        -2.433,
        5,
        (14, 15, 16, 17, 19, 19),
        105,
        "Rond des merisiers",
    ),
}
# Le manteau se resserre vers la périphérie. Vue d'en bas, la ligne de
# cime du verger proche descend avant la lèvre, celle du bois reste haute.
CIMES = {
    "Amande": (4.72, 0.854),
    "Aurore": (13.71, 0.741),
    "Ardoises": (8.419, 0.566),
    "Brume": (7.331, 0.698),
    "Merisiers": (5.967, 0.692),
}
# Positions locales des astres. La dernière valeur vaut un pour les croissants.
ASTRES = {
    "Sources": (0.0, 8.675, 83.8, 3.106, 0.753, 0),
    "Croissant": (-45.129, 6.39, -4.875, 2.878, 1.433, 1),
    "Braise": (0.0, 3.38, 0.0, 1.822, 0.942, 0),
    "Luciole": (0.392, 4.622, 0.204, 2.763, 1.113, 1),
    "Fanal": (0.06, 3.49, 0.106, 1.67, 1.589, 0),
    "Amande": (0.711, 6.217, -0.436, 2.243, 0.739, 1),
}

# L'axe de la vue depuis la corniche reste dégagé entre les deux bouquets.
# Pointes calcaires (X, Z, rayon du pied, hauteur).
CORNES = (
    (-22.309, -10.313, 0.109, 0.695),
    (-20.946, -10.115, 0.145, 0.903),
    (-20.923, -10.268, 0.061, 0.355),
    (-20.793, -10.234, 0.042, 0.244),
    (-19.523, -10.254, 0.088, 0.833),
    (-19.717, -13.618, 0.081, 0.553),
    (-19.673, -13.885, 0.121, 0.645),
    (-19.574, -14.062, 0.056, 0.233),
    (-18.619, -12.444, 0.089, 0.925),
    (-18.542, -12.65, 0.061, 0.522),
    (-18.634, -15.301, 0.107, 0.871),
    (-18.204, -13.974, 0.104, 0.972),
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
            if nom == "Corniche" and u < -5.8 and v < -4.7:
                return False
            if nom == "Croissant" and (u < -26.16 or v > 11.727):
                return False
            if nom == "Amande" and u > -1.54 and abs(v) < 6.379:
                return False
            if nom == "Miroirs" and (abs(u) < 8.7 or v > 13.8 or (u < -29.4 and v > -9.0)):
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
            if nom in CIMES and hypot(u / w, v / d) > CIMES[nom][1]:
                continue
            if nature in (4, 6) and hypot(u / w, v / d) < 0.696:
                continue
            espece = ARBRES[hasard.choice(palette)]
            r = hasard.uniform(1.14, 2.411) if nature == 6 else hasard.uniform(1.079, 3.281)
            e = min(hasard.uniform(0.82, 1.29) * r, (89.0 - y) / espece.hauteur)
            if nom in CIMES:
                haut, levere = CIMES[nom]
                marge = hypot(u / w, v / d) / levere
                e = min(e * 1.381, haut * (1.0 - 0.53 * marge**3) / espece.hauteur)
                r = min(e * 1.267, r)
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

        # Deux presqu'îles boisées sur le pourtour du miroir. Leurs
        # groupes étroits suivent les vraies échancrures de la berge.
        if nom in ("Miroirs", "Croissant"):
            bandes = (
                [
                    (-23.0, -9.0, 5.0, 4.0, 17),
                    (-17.0, -30.0, 6.0, 2.0, 17),
                    (27.0, -2.0, 8.0, 3.0, 27),
                    (39.0, -11.0, 8.0, 4.0, 43),
                    (43.0, -24.0, 3.0, 4.0, 23),
                ]
                if nom == "Miroirs"
                else [(-24.0, 10.0, 4.0, 2.0, 19), (-14.0, 3.0, 4.0, 5.0, 22)]
            )
            for xc, zc, rx, rz, n in bandes:
                for _ in range(n):
                    u = hasard.gauss(xc, rx * 0.734)
                    v = hasard.gauss(zc, rz * 0.831)
                    r = hasard.uniform(0.765, 1.71)
                    if hypot(u / w, v / d) > 0.931 or nom == "Croissant" and u < -27.0:
                        continue
                    if any(hypot(u - a[1], v - a[2]) < 0.619 * (a[3] + r) for a in arbres):
                        continue
                    espece = ARBRES[hasard.choice([18, 18, 18, 8, 8, 10, 19, 19])]
                    e = r * hasard.uniform(0.986, 1.623)
                    arbres.append(
                        [
                            espece.nom,
                            *arrondir(
                                u,
                                v,
                                r,
                                e,
                                hasard.uniform(-pi, pi),
                                e * espece.hauteur,
                                max(r * espece.tronc, 0.086),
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
                if nature in (4, 6, 7) and hypot(a / w, c / d) < 0.729:
                    continue
                if nom == "Corniche" and a < -10 and -13.6 < c < -7.7:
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
            r = hasard.uniform(0.735 if nature in (4, 6, 7) else 0.246, 0.918)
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
        if nom == "Luciole":
            # Buissons du revers. On les voit sous le croissant depuis le
            # fond du vallon mais pas au bord du canal des Sources.
            for j in range(25):
                a = 0.752 + j * 0.0425
                t = 0.823 + 0.063 * cos(4.53 * j)
                u, v = w * t * cos(a), d * t * sin(a)
                espece = ARBRES[(15, 19, 19, 16, 15)[j % 5]]
                r = 1.074 + 0.281 * sin(1.812 * j)
                hauteur = 1.59 + 0.713 * sin(1.141 * j) ** 2 + 0.703 * sin((a - 0.741) * pi)
                arbres.append(
                    [
                        espece.nom,
                        *arrondir(
                            u,
                            v,
                            r,
                            hauteur / espece.hauteur,
                            j * 2.39996 % (2 * pi),
                            hauteur,
                            max(r * espece.tronc, 0.086),
                        ),
                    ]
                )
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
