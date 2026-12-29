"""De la route des provisions au filon. Coordonnées locales du plateau 002."""

import csv
import gzip
from math import atan2, cos, sin, tau, hypot
from random import Random

from ensembles_blender import anneau
from maillage import (
    X,
    Y,
    Z,
    BOIS,
    GRÈS,
    ROC,
    TUILE,
    CHAUX,
    LAITON,
    BLOC,
    VITRE,
    FER,
    melange,
    rotation,
)
from urbus_plan import DOSSIER, local, contient
import forge_marome
import marome_halle
import marome_jardins


def _maison(g, i, t):
    _, x, z, w, d, a = t
    r = Random(60190 + i * 7)
    o = g.lot(f"MaromeMaison{i:02}", "Marome")
    u, _, n = rotation(a)
    p = g.sol(x, z)
    assert abs(p.y - 4.0) < 0.003
    haut = 3.31 + r.uniform(-0.13, 0.24)
    etage = i % 4 != 3
    h = haut + (r.uniform(2.81, 3.124) if etage else 0.0)
    direc = 1.0 if n.x * (2121 - x) + n.z * (2121 - z) > 0 else -1.0
    enduit = r.choice(
        ["dfbb89", "ecd9ac", "d79163", "dcad76", "f0c797", "dda282", "e3d6aa"]
    )
    teinte = r.choice(["35585b", "782d21", "395454", "6d3930", "5b6848", "9f4b24"])
    poutre = r.choice(["6e4533", "754333", "643533", "765039"])
    tuiles = r.choice(
        ["995037", "a0412d", "45545a", "733725", "986037", "41686c", "b66a40"]
    )
    o.bloc(
        p + Y * (h * 0.5 - 0.16),
        (w - 0.11, h + 0.32, d - 0.11),
        enduit,
        CHAUX,
        (u, Y, n),
    )
    o.bloc(
        p + Y * 0.326,
        (w + 0.08, 0.825, d + 0.08),
        r.choice(["806953", "9c7854", "876142"]),
        BLOC,
        (u, Y, n),
    )
    g.masque(p + Y * h * 0.5, (w - 0.21, h - 0.12, d - 0.21), a)
    g.corps(p + Y * (h * 0.5 - 0.15), (w + 0.19, h + 0.3, d + 0.19), a)
    for y, ep, ton, mat in [
        (0.721, 0.119, "cb9961", GRÈS),
        (0.831, 0.153, poutre, BOIS),
        (haut - 0.165, 0.269, poutre, BOIS),
        (h - 0.121, 0.254, poutre, BOIS),
    ]:
        if not etage and y == haut - 0.165:
            continue
        o.bloc(p + Y * y, (w + 0.245, ep, d + 0.245), ton, mat, (u, Y, n))

    def fenetre(m, t, b, volets):
        o.bloc(m, (1.135, 1.545, 0.119), poutre, BOIS, (t, Y, b))
        o.bloc(m + b * 0.075, (0.915, 1.349, 0.062), "578182", VITRE, (t, Y, b))
        for k in (-1, 0, 1):
            o.bloc(
                m + b * 0.119 + t * (k * 0.459),
                (0.054, 1.376, 0.057),
                "57382b",
                BOIS,
                (t, Y, b),
            )
            o.bloc(
                m + b * 0.121 + Y * (k * 0.512),
                (0.932, 0.069, 0.061),
                "624331",
                BOIS,
                (t, Y, b),
            )
        o.bloc(
            m - Y * 0.824 + b * 0.108, (1.352, 0.156, 0.354), "cfad7a", GRÈS, (t, Y, b)
        )
        if volets:
            for s in (-1, 1):
                q = m + t * s * 0.827
                o.bloc(q, (0.46, 1.435, 0.099), teinte, BOIS, (t, Y, b))
                for j in range(5):
                    o.bloc(
                        q + Y * (j - 2) * 0.24 + b * 0.059,
                        (0.398, 0.086, 0.055),
                        melange(teinte, 1.246),
                        BOIS,
                        (t, Y, b),
                    )

    for j in range(4):
        t, b, largeur, prof = [
            (u, n, w, d),
            (-n, u, d, w),
            (-u, -n, w, d),
            (n, -u, d, w),
        ][j]
        axe = (t, Y, b)
        f = p + b * (prof * 0.5 + 0.047)
        nb = max(3, round(largeur / 2.98))
        facade = (j == 0 and direc > 0) or (j == 2 and direc < 0)
        entree = nb // 2 if i % 3 else nb // 2 - 1
        for k in range(nb):
            bord = f + t * ((k / nb - 0.5) * largeur)
            m = bord + t * (largeur * 0.5 / nb)
            o.bloc(bord + Y * h * 0.5, (0.214, h, 0.232), poutre, BOIS, axe)
            if facade and k == entree:
                o.bloc(m + Y * 1.27, (1.592, 2.553, 0.156), poutre, BOIS, axe)
                for l in range(6):
                    o.bloc(
                        m + t * (l - 2.5) * 0.216 + b * 0.108 + Y * 1.172,
                        (0.207, 2.27, 0.064),
                        melange(teinte, 0.88 + r.random() * 0.24),
                        BOIS,
                        axe,
                    )
                for dy in [0.428, 1.871]:
                    o.bloc(
                        m + b * 0.169 + Y * dy, (1.337, 0.119, 0.06), "464247", FER, axe
                    )
                    for dx in [-0.544, 0.544]:
                        o.boule(
                            m + t * dx + b * 0.212 + Y * dy,
                            (0.04, 0.04, 0.039),
                            "b7894d",
                            LAITON,
                            6,
                            3,
                        )
                anneau(
                    o,
                    m + Y * 1.189 + t * 0.439 + b * 0.208,
                    t,
                    Y,
                    0.091,
                    0.022,
                    "d2a951",
                    LAITON,
                    12,
                )
                o.bloc(
                    m + b * 0.298 + Y * 0.049, (1.76, 0.098, 0.711), "c3a882", GRÈS, axe
                )
                g.appuis.bloc(
                    m + b * 0.298 + Y * 0.046, (1.728, 0.092, 0.691), "ffffff", axes=axe
                )
                o.bloc(
                    m + Y * 2.664 + b * 0.319, (2.112, 0.141, 0.931), tuiles, TUILE, axe
                )
                for s in [-1, 1]:
                    o.poutre(
                        m + t * 0.878 * s + Y * 2.169,
                        m + t * 0.878 * s + Y * 2.629 + b * 0.619,
                        0.112,
                        poutre,
                        BOIS,
                    )
                marome_jardins.porte(o, m, t, b, i)
            elif (j + k + i) % 5:
                fenetre(m + Y * 1.834, t, b, facade and largeur / nb > 2.51)
                if (facade and (i + k) % 3 != 0) or (i + j * 3 + k) % 7 == 0:
                    marome_jardins.fenetre(o, m + Y * 1.834, t, b, i * 100 + j * 10 + k)
            else:
                o.poutre(
                    bord + Y * 0.933,
                    m + t * (largeur * 0.5 / nb) + Y * (haut - 0.32),
                    0.163,
                    poutre,
                    BOIS,
                )
            if etage:
                if (i + j + k) % 4:
                    fenetre(
                        m + Y * (haut + 1.462),
                        t,
                        b,
                        (k + i) % 2 == 0 and largeur / nb > 2.51,
                    )
                else:
                    for s in [-1, 1]:
                        o.poutre(
                            m - t * 1.013 * s + Y * (haut + 0.065),
                            m + t * 1.013 * s + Y * (h - 0.258),
                            0.146,
                            poutre,
                            BOIS,
                        )
                if facade and i % 3 == 0:
                    o.bloc(
                        m + b * 0.307 + Y * haut,
                        (largeur / nb, 0.142, 0.842),
                        poutre,
                        BOIS,
                        axe,
                    )
                    for y in [0.224, 0.938]:
                        o.bloc(
                            m + b * 0.702 + Y * (haut + y),
                            (largeur / nb, 0.095, 0.086),
                            poutre,
                            BOIS,
                            axe,
                        )
                    for l in range(6):
                        o.bloc(
                            m
                            + t * ((l - 2.5) / 6 * largeur / nb)
                            + b * 0.7
                            + Y * (haut + 0.57),
                            (0.082, 0.693, 0.076),
                            teinte,
                            BOIS,
                            axe,
                        )
                    g.appuis.bloc(
                        m + b * 0.31 + Y * (haut + 0.404),
                        (largeur / nb, 0.957, 0.816),
                        "ffffff",
                        axes=axe,
                    )
    # Deux pans en petites tuiles décalées, rives de bois sombre.
    faitage = h + r.uniform(2.093, 3.697)
    for s in (-1, 1):
        m = p + u * s * (w * 0.5 - 0.047)
        o.face(
            [
                m + n * d * 0.5 + Y * (h - 0.097),
                m + Y * faitage,
                m - n * d * 0.5 + Y * (h - 0.097),
            ],
            enduit,
            CHAUX,
        )
        g.appuis.face(
            [
                m + n * d * 0.5 + Y * (h - 0.105),
                m + Y * faitage,
                m - n * d * 0.5 + Y * (h - 0.105),
            ]
        )
        o.bloc(
            m + Y * ((faitage + h) * 0.5),
            (0.217, faitage - h, 0.236),
            poutre,
            BOIS,
            (u, Y, n),
        )
        sommet = p + Y * faitage
        bord = p + Y * (h - 0.043) + n * ((d * 0.5 + 0.56) * s)
        pente = (bord - sommet).normalized()
        longueur = (bord - sommet).length
        normale = pente.cross(u) * s
        axes = (u * s, normale, pente)
        centre = (sommet + bord) * 0.5
        o.bloc(
            centre - normale * 0.044, (w + 1.16, 0.172, longueur), poutre, BOIS, axes
        )
        g.appuis.bloc(centre, (w + 1.12, 0.154, longueur), "ffffff", axes=axes)
        for signe in (-1, 1):
            o.bloc(
                centre + u * (w * 0.5 + 0.527) * signe,
                (0.183, 0.298, longueur + 0.162),
                poutre,
                BOIS,
                axes,
            )
        nb = max(9, round(longueur / 0.435))
        m = max(14, round((w + 0.921) / 0.536))
        for k in range(nb):
            for j in range(m + k % 2):
                gauche = max(0.0, j - (k % 2) * 0.5)
                droite = min(m, j + 1.0 - (k % 2) * 0.5)
                a0 = (w + 0.94) * (gauche / m - 0.5)
                b0 = (w + 0.94) * (droite / m - 0.5)
                q = (
                    sommet
                    + normale * (0.077 + r.uniform(-0.003, 0.009))
                    + pente * (k * longueur / nb)
                )
                l = q + u * (a0 + 0.004)
                pte = q + u * (b0 - 0.004)
                v = pente * (longueur / nb + 0.047) + normale * 0.049
                o.face(
                    [l, pte, pte + v, l + v],
                    melange(tuiles, r.uniform(0.824, 1.207)),
                    TUILE,
                )
                o.face(
                    [
                        l + v,
                        pte + v,
                        pte + v - normale * 0.062,
                        l + v - normale * 0.062,
                    ],
                    melange(tuiles, 0.643),
                    TUILE,
                )
        o.bloc(bord, (w + 1.213, 0.152, 0.19), poutre, BOIS, (u, Y, n))
    o.fut(
        p - u * (0.5 * w + 0.677) + Y * faitage,
        p + u * (0.5 * w + 0.677) + Y * faitage,
        0.17,
        0.17,
        melange(tuiles, 0.69),
        TUILE,
        9,
    )
    # La cheminée garde le même arrêt de caméra que sa couronne.
    q = p + u * (w * 0.317 * (-1 if i % 2 else 1)) - n * 0.942 + Y * faitage
    o.bloc(q, (0.818, 2.433, 0.781), "957052", BLOC, (u, Y, n))
    o.bloc(q + Y * 1.169, (1.004, 0.244, 1.022), "593d34", GRÈS, (u, Y, n))
    g.corps(q + Y * 0.044, (0.84, 2.493, 0.79), a)
    for s in [-1, 1]:
        o.fut(
            q + Y * 1.27 + u * 0.204 * s,
            q + Y * 1.55 + u * 0.204 * s,
            0.155,
            0.184,
            tuiles,
            TUILE,
            8,
        )


def _campagne(g):
    r = Random(344203)
    for k, i in (("marome", 267), ("mine", 0), ("relais", 0)):
        v = g.carte.sillons[k]
        for (x, z, _), (a, b, _) in zip(v[i:], v[i + 1 :]):
            u, _, n = rotation(atan2(b - z, a - x))
            centre = X * x + Z * z
            for j in range(47):
                s = 1 if j % 2 else -1
                q = (
                    centre
                    + u * r.uniform(-1.0, 6.1)
                    + s
                    * n
                    * (
                        2.45
                        + r.random() ** 1.41
                        * (15.64 + 9.26 * cos(0.038 * x - 0.074 * z + s))
                    )
                )
                if (
                    hypot(q.x - 2121, q.z - 2121) < 99.0
                    or hypot(q.x - 895., q.z - 2516.) < 3.36
                    or g.carte.mesure(q.x, q.z, g.carte.v) < 2.57
                ):
                    continue
                if k == "mine":
                    nom = r.choice(
                        [
                            "GresEclats0",
                            "GresEclats1",
                            "HerbesFolles",
                            "Herbes5",
                            "Herbes6",
                            "Herbes2",
                        ]
                    )
                elif sin(0.019 * q.x + 0.048 * q.z) + cos(0.41 * q.z) > 0.624:
                    nom = r.choice(
                        ["Chaume0", "HerbesLupin0", "HerbesLupin1", "HerbesFolles"]
                    )
                else:
                    nom = "Herbes" + str(j % 7)
                g.poser(
                    nom,
                    g.sol(q.x, q.z, -0.022),
                    r.random() * tau,
                    r.uniform(0.36, 1.187),
                )
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        it = csv.reader(f)
        next(it)
        for t in it:
            x, z, d, s = map(float, t)
            x, z = local(x, z)
            if not (1005 <= z <= 4540 and 1019 <= x < 2775 and contient(x, z)):
                continue
            if hypot(x - 2121, z - 2121) < 119:
                continue
            if x > 2300 and abs(z - 2395) < 93:
                continue
            if taillis(s, x, z) and g.carte.mesure(x, z, g.carte.v) >= 6.13:
                feuillu(g, x, z, d, s)


def taillis_est(g):
    # La desserte des sources est ajoutée au plan 3D. Maintenir sa
    # trouée en plus de celle des axes V1 de la lèvre et du verger.
    import mare_plan
    sente = [p[:2] for p in g.plan["sources"]["voie"]]
    refuge = [p[:2] for p in g.plan["falun"]["refuge"]]
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        it = csv.reader(f)
        next(it)
        for t in it:
            x,z,d,s=map(float,t)
            x,z=local(x,z)
            est = x>=2775 and (z<=4540 or x>=4650)
            bois = (x>=1240 and z<495) or (x>=1164 and 495<=z<1005)
            # Au-delà des semis déjà traités par les villages, les
            # prairies, la savane, le pont et la cuvette. Les régions
            # se partagent les mêmes centres de la V1 sans doublon.
            nord = (z<=-508. and x<1240.) or (z<=-148. and x<=-486.)
            ouest = (x<=-1840. and z<=4540.) or (x<=-1310. and 955.<=z<=4540.)
            centre = ((x<=-320. and 2599.<=z<=4540.) or
                      (959.<=x<1019. and 2599.<=z<=4540.) or
                      (-320.<x<959. and 4492.<=z<=4540.) or
                      (80.<=x<1019. and 1005.<=z<1500.))
            if not ((est or bois or nord or ouest or centre) and contient(x,z) and taillis(s,x,z)):
                continue
            if (nord or ouest or centre):
                if (x< -1790. and ((s*1.467)%1. >.312 or
                    hypot(x+2340.,z-1140.)<68. or hypot(x+1923.,z-1805.)<34. or
                    hypot(x+2610.,z-1590.)<44. or hypot(x+2737.,z-2175.)<29.)):
                    continue
                if x< -1790. and abs(x+3100.)<133. and abs(z-2790.)<151.:
                    continue
                if 638.<x<1108. and -641.<z< -280.:
                    continue
                if g.carte.mesure(x,z,g.carte.v)<8.6:
                    continue
                y=g.carte.mesure(x,z)
                if max(abs(g.carte.mesure(x+u,z+v)-y) for u,v in ((-1.6,0),(1.6,0),(0,1.6),(0,-1.6)))<.917:
                    feuillu(g,x,z,d,s)
                continue
            if (hypot(x-2699,z-718)<22. or hypot(x-3130,z-808)<17. or
                    hypot(x-3781,z-1625)<12. or hypot(x-3793,z-1638)<14. or
                    hypot(x-2041,z-228)<16. or hypot(x-3460,z-1180)<46. or
                    (abs(x-3205)<51. and abs(z-2151)<(32. if z<2150. else 19.))):
                continue
            if 2610<x<2780 and 582<z<750 and mare_plan.ecart(x,z,refuge)<5.4:
                continue
            if (hypot(x-4380,z-1960)<118. or hypot(x-4900,z-2790)<60. or
                    hypot(x-5550,z-3850)<60. or hypot(x-4540,z-4063)<158.):
                continue
            if 4550<x<5010 and 3970<z<4535 and mare_plan.ecart(x,z,sente)<5.6:
                continue
            if g.carte.mesure(x,z,g.carte.v)>=6.13:
                feuillu(g,x,z,d,s)


def taillis(s, x, z):
    return (s * 5.61) % 1 <= 0.43 + 0.241 * sin(0.069 * x + 0.028 * z)


def feuillu(g, x, z, d, s):
    p = g.sol(x, z, -0.11)
    e = min(1.37, max(0.66, d * 0.267))
    nom = "Bosquet" + str(int(s * 29) % 5)
    g.poser(
        nom,
        p,
        s * 0.179,
        (e, e * (0.788 + 0.15 * sin(s)), e),
    )
    g.plan["motifs"][nom][-1].append(7)


def _mine(g):
    r = Random(425127)
    o = g.lot("MaromeFilon", "Marome")
    # Bord vif du filon au nord de la piste. Chaque dalle a une face
    # de coupe un peu différente, les veinules se prolongent sur la suivante.
    for i in range(-10, 11):
        x = 2540 + 3.777 * i
        z = 2411.0 - 0.031 * i**2 + 0.631 * sin(i * 0.88)
        p = g.sol(x, z)
        h = 6.9 + 3.04 * cos(i * 0.46) + 1.62 * sin(i * 0.97) + r.uniform(-0.524, 0.914)
        avant = []
        a = 0.31 * cos(i * 0.235)
        u, _, n = rotation(a)
        precedent = -3.0
        for k, (y, c, ton) in enumerate(
            [
                (-2.51, 0.236, "6b4a39"),
                (0.0, 0.159, "9a6748"),
                (0.616, 0.207, "b18053"),
                (0.89, 0.016, "654738"),
                (1.301, -0.137, "74614d"),
                (1.52, -0.168, "425150"),
                (1.818, -0.086, "707c75"),
                (1.95, -0.043, "a1aca2"),
                (2.054, -0.031, "40514e"),
                (2.636, -0.14, "735544"),
                (3.0, -0.17, "925c3e"),
                (h * 0.21 + 2.42, -0.49, "b87c53"),
                (h * 0.55 + 1.79, -0.67, "9e6843"),
                (h * 0.8 + 1.09, -0.94, "d59663"),
                (h + 1.0, -1.6, "c39d64"),
            ]
        ):
            if k >= 11:
                y = max(precedent + 0.32, y)
            assert y > precedent
            precedent = y
            ligne = []
            for j, (du, dv) in enumerate(
                [
                    (-2.51, -0.6),
                    (-1.834, 0.067),
                    (-0.389, 0.22),
                    (1.717, 0.047),
                    (2.39, -0.56),
                    (2.443, -5.11),
                    (0.3, -6.37),
                    (-2.337, -5.34),
                ]
            ):
                v = u * (du + r.uniform(-0.103, 0.103)) + n * (
                    dv + c + r.uniform(-0.062, 0.062)
                )
                q = (
                    p
                    + v
                    + Y
                    * (
                        y
                        + 0.107 * du
                        + 0.209 * sin(0.367 * (x + du))
                        + 0.349 * sin(i * 0.52)
                    )
                )
                ligne.append(q)
            if avant:
                for j in range(len(ligne)):
                    pts = [avant[j - 1], ligne[j - 1], ligne[j], avant[j]]
                    o.face(pts, melange(ton, r.uniform(0.831, 1.123)), ROC)
                    g.appuis.face(pts)
            avant = ligne
        o.face(avant, "9e9957", ROC)
        g.appuis.face(avant)
        for j in range(25):
            q = p + u * r.uniform(-1.971, 1.979) + n * r.uniform(0.525, 3.719)
            pied = g.sol(q.x, q.z)
            e = r.uniform(0.049, 0.286)
            o.boule(
                pied + Y * 0.016,
                (e, 0.758 * e, 0.842 * e),
                r.choice(["616664", "856348", "997145", "695441"]),
                ROC,
                6,
                3,
                0.238,
            )
    # Trois étais indiquent le front de taille encore ouvert sur le ciel.
    for x in [2535.92, 2543.62, 2550.51]:
        p = g.sol(x, 2414.19)
        fin = p + Y * 3.93 - Z * 2.12
        o.poutre(p - Y * 0.35, fin, 0.231, "704632", BOIS)
        g.appuis.poutre(p - Y * 0.35, fin, 0.224, "ffffff")
        for t in [0.076, 0.183, 0.856]:
            q = p.lerp(fin, t)
            o.fut(q, q + (fin - p) * 0.023, 0.197, 0.191, "45464a", FER, 8)
        o.poutre(fin - X * 1.976, fin + X * 1.962, 0.256, "734332", BOIS)
        for s in (-1, 1):
            q = fin + X * s * 1.368
            o.poutre(q, q - Z * 2.822, 0.234, "69442c", BOIS)
            o.poutre(p.lerp(fin, 0.758), q, 0.145, "916443", BOIS)
            o.fut(q + Z * 0.13, q + Z * 0.187, 0.067, 0.067, "535350", FER, 8)
    _charrette(g, o, r)


def _charrette(g, o, r):
    a = 0.286
    u, _, n = rotation(a)
    p = g.sol(2530.71, 2414.71)
    axe = (u, Y, n)
    for s in (-1, 1):
        m = p + n * s * 0.864
        m = g.sol(m.x, m.z) + Y * 0.578
        anneau(o, m, u, Y, 0.553, 0.063, "613c29", BOIS, 24)
        anneau(o, m, u, Y, 0.608, 0.023, "47454a", FER, 24)
        o.fut(m - n * 0.17, m + n * 0.17, 0.114, 0.117, "a06032", BOIS, 10)
        o.fut(m + n * s * 0.163, m + n * s * 0.196, 0.081, 0.081, "9a814a", LAITON, 10)
        for i in range(10):
            t = tau * i / 10
            o.poutre(m, m + 0.547 * (u * cos(t) + Y * sin(t)), 0.051, "aa7043", BOIS)
        o.poutre(
            p + u * 1.33 + n * s * 0.559 + Y * 0.733,
            p - u * 3.164 + n * s * 0.554 + Y * 0.206,
            0.125,
            "805533",
            BOIS,
        )
        o.poutre(
            p - u * 1.66 + n * s * 0.552 - Y * 0.076,
            p - u * 1.69 + n * s * 0.552 + Y * 0.414,
            0.122,
            "573c30",
            BOIS,
        )
    o.fut(
        p + Y * 0.567 - n * 0.91,
        p + Y * 0.567 + n * 0.91,
        0.091,
        0.091,
        "45322b",
        BOIS,
        9,
    )
    o.bloc(p + Y * 0.714, (2.386, 0.163, 1.323), "755034", BOIS, axe)
    for s in [-1, 1]:
        for k in range(3):
            m = p + Y * (0.891 + 0.201 * k)
            o.bloc(
                m + u * s * 1.149,
                (0.078, 0.189, 1.342),
                r.choice(["97623b", "845236", "9d6239"]),
                BOIS,
                axe,
            )
            o.bloc(
                m + n * s * 0.674,
                (2.411, 0.189, 0.078),
                r.choice(["6d472d", "845236", "a17249"]),
                BOIS,
                axe,
            )
        for j in [-1, 1]:
            m = p + n * s * 0.746 + u * j * 1.041
            o.bloc(m + Y * 1.038, (0.084, 0.782, 0.067), "414045", FER, axe)
            for k in range(3):
                q = m + Y * (0.891 + 0.201 * k) + n * s * 0.033
                o.fut(q, q + n * s * 0.024, 0.026, 0.027, "b4a07e", LAITON, 6)
    for k in range(130):
        e = r.uniform(0.064, 0.207)
        b = r.uniform(-0.951, 0.951)
        c = r.uniform(-0.469, 0.469)
        q = (
            p
            + u * b
            + n * c
            + Y * (1.404 - 0.159 * b * b - 0.63 * c * c + r.uniform(-0.127, 0.074))
        )
        o.boule(
            q,
            (e, e * 0.773, e * 0.946),
            r.choice(["475354", "695543", "746350", "6b8387", "94734b"]),
            ROC,
            6,
            3,
            0.214,
        )
    g.corps(p + Y * 0.69, (2.421, 1.568, 1.884), a)
    g.corps(p + Y * 0.237 - u * 2.152, (1.937, 0.583, 1.193), a)


def installer(g):
    maisons = [v for v in g.carte.marome if v[0] == "marome-maison"]
    assert len(maisons) == 22
    for i, t in enumerate(maisons):
        _maison(g, i, t)
    for i, (k, x, z, w, _, _) in enumerate(g.carte.marome):
        if k != "arbre":
            continue
        p = g.sol(x, z, -0.07)
        e = w * 0.167
        g.poser("Bosquet" + str(i % 5), p, 0.387 * i, (e, e * 0.921, e))
        g.appuis.fut(p - Y * 0.39, p + Y * 2.1, e * 0.296, e * 0.242, "ffffff", n=7)
    forge_marome.installer(g)
    marome_halle.installer(g)
    marome_jardins.installer(g, maisons)
    _campagne(g)
    _mine(g)
