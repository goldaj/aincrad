"""Petits paysages cloisonnés des repos du 001.

Ces images sont dessinées dans le relief même des panneaux d'émail. Un côté
porte le disque du ciel, l'autre la silhouette du lieu. Pas de vue extérieure.
"""

from math import cos, sin, pi, atan2
from random import Random

from incrustations import Marqueterie
from maillage import GRAVURE, GRÈS, ÉMAIL, LAITON, Y, melange


# Horizon, crépuscule, astre, profil de l'avant-plan. 08 n'a pas de
# double baie. Les rayonnages du 11 restent sur leurs murs.
EMAUX = {
    2: ("325782", "65d6bf", "ffde9e", "voile"),
    3: ("57233a", "e77a29", "ffbc57", "âtre"),
    4: ("254f45", "8eae65", "e0edb6", "feuillage"),
    5: ("3d5683", "aaaee5", "d8f4ff", "éclats"),
    6: ("243250", "495c89", "fedc91", "lune"),
    7: ("512c45", "c86f43", "f5c376", "campanile"),
    9: ("314171", "5fc8d1", "b3e8fa", "arches"),
    10: ("6f273c", "bf6248", "fcc784", "fanions"),
    12: ("3e532d", "c49836", "ffe571", "feuillage"),
    13: ("1b385d", "7e7d9d", "d7e3de", "campanile"),
    14: ("194973", "78b6d2", "f6eddc", "voile"),
    15: ("3e2242", "a43554", "ff947d", "feuillage"),
    16: ("2b5570", "679dbc", "cbf6fb", "éclats"),
    17: ("402551", "c56948", "ffd66b", "fanions"),
    18: ("672745", "ed9055", "ffea8b", "arches"),
    19: ("212246", "483c82", "f6b985", "lune"),
}


def baie(g, q, n, s):
    """Pose dans un emplacement mural de 3,06 m au minimum."""
    u = Y.cross(n)
    num = g.p.n
    ciel, jour, astre, mode = EMAUX[num]
    # Les côtés d'un même diptyque se répondent sans symétrie du contenu.
    r = Random(1703 * num + 41 * s + round(q.x * 8 + q.z))
    o = g.decor
    metal = g.metal
    axes = (u, Y, n)
    centre = q + n * 0.124 + Y * 1.912
    o.taille_douce(centre, (2.842, 3.376, 0.267), "42404c", GRÈS, axes, k=2, coupe=0.098)
    for k in (-1, 1):
        a = centre + n * 0.133 + u * (1.249 * k)
        o.taille_douce(a, (0.201, 3.294, 0.276), "827064", GRÈS, axes, k=2, coupe=0.039)
        o.poutre(a + n * 0.144 - Y * 1.419, a + n * 0.144 + Y * 1.419, 0.029, metal, LAITON)
        for t in (-1, 1):
            o.taille_douce(a + Y * 1.466 * t, (0.244, 0.202, 0.352), metal, LAITON, axes, k=2, coupe=0.036)
        b = centre + n * 0.167 + Y * (1.516 * k)
        o.taille_douce(b, (2.827, 0.177, 0.333), "636279", GRÈS, axes, k=2, coupe=0.042)
        o.bloc(b + n * 0.171, (2.723, 0.054, 0.024), metal, LAITON, axes)
    p = centre + n * 0.156
    # Ouverture de 2,298 × 2,855. Le ciel et les crêtes ont leur propre
    # couleur à chaque sommet. Les plombs sont séparés du fond à la pose.
    m = Marqueterie(o, p, metal, u, Y, n, pas=0.0054)
    for i in range(6):
        x = -1.194 + i * 0.398
        a = p + u * x
        b = a + u * 0.398
        f = melange(jour, 1.0 - 0.037 * abs(i - 2))
        o.face(
            [a - Y * 1.454, b - Y * 1.454, b + Y * 1.451, a + Y * 1.451],
            mat=GRAVURE,
            tons=(f, f, ciel, ciel),
            vent=(0.76, 0.76, 0.14, 0.14),
        )

    # Les silhouettes sont en retrait dans la baie.
    def xy(x, y):
        return u * x + Y * y

    def trait(x1, y1, x2, y2, ep, ton, lit, mat=ÉMAIL):
        m.ruban([xy(x1, y1), xy(x2, y2)], ep, ton, lit, bord=0, mat=mat)

    def disque(x, y, a, ton, lit):
        m.bague(a, a, lit, centre=xy(x, y), ton=ton, mat=GRAVURE, n=22)

    a = -s * 0.417
    b = 0.651 if mode != "lune" else 0.48
    rayon = 0.229 if s < 0 else 0.387
    if mode == "lune":
        rayon = 0.532
    disque(a, b, rayon, astre, 1)
    if mode == "lune" or (mode in ("voile", "éclats") and s < 0):
        disque(a + 0.122, b + 0.044, rayon * 0.912, melange(ciel, 0.67), 2)
    m.bague(rayon + 0.103, 0.019, 3, centre=xy(a, b), ton=astre, n=26)
    for j in range(7):
        x, y = r.uniform(-0.951, 0.951), r.uniform(0.12, 1.14)
        if (x - a) ** 2 + (y - b) ** 2 > (rayon + 0.19) ** 2:
            m.eclat(xy(x, y), pi / 2, 0.029 + r.uniform(0, 0.068), 0.023, astre, 2, LAITON)
    if mode in ("éclats", "lune", "voile", "feuillage"):
        for j in range(2):
            base = -0.531 - j * 0.261
            for i in range(5):
                x = -1.14 + i * 0.454
                h = base + r.uniform(0.31, 0.971) * (1.0 if mode == "éclats" else 0.58)
                m.facette(
                    [xy(x, base), xy(x + 0.451, base), xy(x + r.uniform(0.138, 0.33), h)],
                    melange(jour, 1.14 if j == 0 else 0.64),
                    4 + j,
                )
    noir = melange(ciel, 0.49)
    if mode in ("voile", "arches"):
        if mode == "voile":
            x = -a * 0.829
            trait(x, -0.711, x, 0.332, 0.021, noir, 7)
            m.facette([xy(x - 0.055, 0.306), xy(x - 0.055, -0.45), xy(x - 0.564, -0.431)], astre, 6, GRAVURE)
            m.facette([xy(x + 0.054, 0.132), xy(x + 0.068, -0.444), xy(x + 0.481, -0.421)], jour, 6)
            m.facette(
                [xy(x - 0.641, -0.512), xy(x + 0.536, -0.506), xy(x + 0.279, -0.761), xy(x - 0.368, -0.744)],
                noir,
                7,
            )
        else:
            for j in range(3):
                x = (j - 1) * 0.734
                m.bague(0.371, 0.096, 6, centre=xy(x, -0.246), arc=(0, pi), n=10)
                trait(x - 0.315, -0.843, x - 0.315, -0.24, 0.056, noir, 7)
            trait(-1.07, 0.146, 1.07, 0.146, 0.039, metal, 8, LAITON)
        for j in range(5):
            y = -0.793 - j * 0.112
            ligne = [xy(i * 0.139, y + 0.039 * cos(0.77 * i + 0.687 * j)) for i in range(-8, 9)]
            m.ruban(ligne, 0.039, jour if j % 2 else melange(ciel, 1.66), 9 + j, bord=0.008)
    elif mode == "feuillage":
        x = -a * 0.871
        trait(x, -1.216, x, 0.686, 0.054, noir, 7)
        for j in range(6):
            k = 1 if j % 2 else -1
            y = -0.74 + j * 0.241
            pt = xy(x + k * 0.271, y + 0.318)
            trait(x, y, x + k * 0.469, y + 0.392, 0.024, noir, 8)
            m.eclat(pt, atan2(0.359, k * 0.443), 0.389, 0.143, jour if j % 2 else astre, 9 + j, GRAVURE)
            if num == 15:
                m.eclat(pt - Y * 0.193, pi * 0.42, 0.116, 0.052, metal, 10 + j, LAITON)
            if num == 12:
                m.bague(0.127, 0.03, 10 + j, centre=pt + Y * 0.213, ton=astre, n=6)
    elif mode in ("campanile", "fanions", "âtre"):
        for i in range(5):
            x = (i - 2) * 0.424
            h = (
                0.32 + 0.557 * sin(i * 0.88 + s) - 0.241
                if mode == "âtre"
                else r.uniform(-0.511, 0.067) + (0.61 if i == 2 else 0)
            )
            trait(x, -1.33, x, h, 0.158, noir, 6)
            m.facette([xy(x - 0.191, h), xy(x + 0.191, h), xy(x + 0.022, h + 0.397)], metal, 7, LAITON)
            for k in range(2):
                trait(x, -0.94 + 0.28 * k, x, -0.821 + 0.28 * k, 0.056, astre, 8, GRAVURE)
            if mode == "fanions" and i < 4:
                m.facette(
                    [xy(x, h + 0.351), xy(x, h + 0.581), xy(x + 0.314, h + 0.442)],
                    jour if i % 2 else astre,
                    10,
                    GRAVURE,
                )
            elif mode == "campanile" and i == 2:
                disque(x, h - 0.194, 0.117, astre, 10)
    else:
        for i in range(8):
            x = (i - 3.5) * 0.274
            m.eclat(
                xy(x, -0.788),
                pi * 0.5,
                r.uniform(0.22, 0.563),
                0.156,
                jour if i % 2 else astre,
                7 + i % 2,
                GRAVURE,
            )

    # Réseau de plomb légèrement saillant et couronnement ajouré.
    for j in (-1, 1):
        a = p + n * 0.097 + u * (0.796 * j)
        o.poutre(a - Y * 1.47, a + Y * 1.431, 0.032, "483946", LAITON)
        a = p + n * 0.098 + Y * (1.27 * j)
        o.poutre(a - u * 1.163, a + u * 1.163, 0.044, metal, LAITON)
    m.bague(1.116, 0.032, 17, centre=Y * 0.11, arc=(0, pi), n=28, ton=metal)
