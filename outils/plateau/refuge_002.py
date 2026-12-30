"""Ermitage des roches hautes, invention de la V1 du 002. Repère d'Urbus.

La sente et la terrasse sont des choix de modelé. Le toit, son orientation,
le banc, la haie et la couronne de l'arbre viennent du poste abri de sites.cjs.
Les fonctions du plan s'utilisent en Python ordinaire, sans importer Blender.
"""

from math import cos, sin, tau
from random import Random

import numpy as np


DEPART = 510  # Index de falun au départ d'Urbus. La V1 est dans ce sens.
PALIER = 21.60
CENTRE = (2699.0, 718.0)
ASSISE = (2707.0, 720.0)
ARBRE = (2690.0, 717.0)
ANGLE = 0.13
APPUI = "ffffff"
FONCE = "563e34"
MIEL = "aa7041"
FER_BRUN = "483d38"


def _lisse(t):
    x = np.clip(t, 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)


def trace():
    """De la bifurcation à 1,45 m devant le banc. Chaque point est [est, sud, cote]."""
    from urbus_plan import lire, local

    _, est, sud, alt = lire("itineraires.json")["troncons"]["falun"]["points"][DEPART]
    guides = np.array(
        [
            local(est, sud),
            (2665.0, 616.0),
            (2659.0, 635.0),
            (2669.0, 657.0),
            (2686.0, 672.0),
            (2704.0, 690.0),
            (2709.8, 704.0),
            (ASSISE[0] + 1.45, ASSISE[1]),
        ]
    )
    # Quadratiques jointives. Les demi-segments de part et d'autre d'une
    # inflexion ont la même tangente. Rééchantillonner à distance constante.
    noeuds = np.vstack((guides[0], (guides[1:] + guides[:-1]) * 0.5, guides[-1]))
    t = np.arange(20)[:, None] / 20.0
    pts = [
        a * (1.0 - t) ** 2 + 2.0 * b * t * (1.0 - t) + c * t**2
        for a, b, c in zip(noeuds, guides, noeuds[1:])
    ]
    ligne = np.vstack([*pts, guides[-1]])
    abscisse = np.r_[0.0, np.linalg.norm(np.diff(ligne, axis=0), axis=1).cumsum()]
    s = np.linspace(0.0, abscisse[-1], 1 + int(np.ceil(abscisse[-1] / 2.0)))
    # Deux raccordements paraboliques de 12 m à une rampe de terre continue.
    longueur = s[-1] - 30.0
    p = np.clip(s - 10.0, 0.0, longueur)
    r = 12.0
    p = (
        p
        - r * 0.5
        + (np.maximum(r - p, 0.0) ** 2 - np.maximum(p - longueur + r, 0.0) ** 2)
        / (2 * r)
    )
    y = alt + (PALIER - alt) * p / (longueur - r)
    return (
        np.column_stack([np.interp(s, abscisse, v) for v in ligne.T] + [y])
        .round(5)
        .tolist()
    )


def relief(est, sud, terrain, pistes):
    """Travailler sur les triangles du sol, sans platelage ni collision superposée."""
    i = slice(*est.searchsorted([2625.0, 2750.0]))
    j = slice(*sud.searchsorted([570.0, 760.0]))
    x, z = np.meshgrid(est[i].astype(float), sud[j].astype(float))
    h = terrain[j, i]
    distance = np.full(x.shape, np.inf)
    cote = np.zeros_like(x)
    ligne = trace()
    for (a, b, y), (u, v, k) in zip(ligne, ligne[1:]):
        dx, dz = u - a, v - b
        t = np.clip(((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz), 0.0, 1.0)
        d = (x - a - t * dx) ** 2 + (z - b - t * dz) ** 2
        ok = d < distance
        distance[ok] = d[ok]
        cote[ok] = y + (k - y) * t[ok]
    # Le maillage courant a un pas de 5 m. Garder les trois sommets des
    # triangles de la voie au profil historique, y compris au pied de la montée.
    voie = _lisse((pistes[j, i] - 7.2) / 5.8)
    rampe = _lisse((26.0 - np.sqrt(distance)) / 17.5)
    h += (cote - h) * rampe * voie
    replat = _lisse((24.0 - abs(x - CENTRE[0])) / 10.0) * _lisse(
        (21.0 - abs(z - 719.0)) / 10.0
    )
    h += (PALIER - h) * replat * voie


class _Abri:
    def __init__(self, g):
        from maillage import V, rotation

        self.o = g.lot("RefugeHaut", "Refuge")
        self.c = g.appuis
        self.b = V((CENTRE[0], PALIER + 0.062, CENTRE[1]))
        self.axes = rotation(ANGLE)
        self.u, self.y, self.w = self.axes

    def p(self, x, h, z):
        return self.b + self.u * x + self.y * h + self.w * z

    def bloc(self, x, h, z, dims, ton, mat, appui=False):
        q = self.p(x, h, z)
        self.o.bloc(q, dims, ton, mat, self.axes)
        if appui:
            self.c.bloc(q, dims, APPUI, axes=self.axes)

    def lien(self, a, b, d, ton, mat, appui=False):
        p, q = self.p(*a), self.p(*b)
        self.o.poutre(p, q, d, ton, mat)
        if appui:
            self.c.poutre(p, q, d, APPUI)


def _murs(a):
    """Refuge de passage. La baie est de plain-pied et tournée vers le levant."""
    from maillage import BLOC, BOIS, CHAUX, FER, GRÈS, LAITON

    a.bloc(0.0, -0.142, 0.0, (9.16, 0.284, 6.11), "97836b", BLOC, True)
    # Six centimètres de perron absorbés par le glacis. La lèvre basse
    # mord le terrain de 8 mm pour éviter un joint ouvert devant la porte.
    talon = a.p(4.58, 0.0, -1.026)
    appui = a.p(4.58, 0.0, 1.026)
    pied = a.p(5.05, -0.07, -1.026)
    bout = a.p(5.05, -0.07, 1.026)
    a.c.face([talon, appui, bout, pied])
    for i in range(5):
        d, e = i / 5, (i + 1) / 5
        a.o.face(
            [
                talon.lerp(appui, d),
                talon.lerp(appui, e),
                pied.lerp(bout, e),
                pied.lerp(bout, d),
            ],
            "c4a680" if i % 2 else "b29270",
            GRÈS,
        )
    for s in (-1, 1):
        a.o.face(
            [
                a.p(4.58, 0.0, s * 1.026),
                a.p(4.58, -0.07, s * 1.026),
                a.p(5.05, -0.07, s * 1.026),
            ][::s],
            "977750",
            GRÈS,
        )
    # Quatre travées et un large passage ouvert à l'est.
    for s in (-1, 1):
        a.bloc(0.0, 0.396, s * 2.634, (8.37, 0.792, 0.339), "9b8064", BLOC, True)
        a.bloc(0.0, 2.467, s * 2.634, (8.37, 0.441, 0.294), "dbbb88", CHAUX, True)
        a.bloc(0.0, 0.838, s * 2.634, (8.56, 0.126, 0.42), FONCE, BOIS, True)
        a.bloc(0.0, 2.543, s * 2.634, (8.96, 0.233, 0.401), FONCE, BOIS)
        for k in (-1, 1):
            # Deux fenêtres s'ouvrent de part et d'autre du passage.
            if k != s:
                a.bloc(
                    k * 2.089,
                    1.56,
                    2.644 * s,
                    (1.573, 1.493, 0.253),
                    "e2c99e",
                    CHAUX,
                    True,
                )
            else:
                for x in (-0.591, 0, 0.591):
                    a.bloc(
                        k * 2.089 + x,
                        1.543,
                        2.644 * s,
                        (0.067, 1.41, 0.148),
                        FONCE,
                        BOIS,
                        True,
                    )
                a.bloc(
                    k * 2.089, 0.961, 2.644 * s, (1.834, 0.131, 0.576), MIEL, BOIS, True
                )
            a.bloc(
                k * 3.402, 1.56, 2.634 * s, (1.352, 1.513, 0.263), "d1ae7c", CHAUX, True
            )
            a.bloc(
                k * 0.668, 1.56, 2.634 * s, (1.281, 1.513, 0.263), "d6b581", CHAUX, True
            )
            a.lien(
                (k * 2.876, 0.89, 2.782 * s),
                (k * 4.006, 2.311, 2.782 * s),
                0.159,
                "815339",
                BOIS,
            )
        for x in (-4.084, -2.899, -1.276, 0.0, 1.276, 2.899, 4.084):
            a.bloc(x, 1.731, s * 2.634, (0.173, 1.722, 0.361), "634332", BOIS, True)
        # Trumeaux est avec pierres de pied et bras de contreventement.
        a.bloc(4.086, 1.24, s * 1.887, (0.275, 2.48, 1.478), "dfc392", CHAUX, True)
        a.bloc(4.086, 0.329, s * 1.887, (0.386, 0.658, 1.459), "a68263", BLOC, True)
        for z in (1.162, 2.555):
            a.bloc(4.123, 1.295, z * s, (0.362, 2.59, 0.243), FONCE, BOIS, True)
            a.bloc(4.123, 0.199, z * s, (0.49, 0.398, 0.342), "b49f83", GRÈS)
            for y in (0.491, 2.143):
                a.bloc(4.123, y, z * s, (0.39, 0.082, 0.268), FER_BRUN, FER)
                a.o.fut(
                    a.p(4.3, y, z * s),
                    a.p(4.341, y, z * s),
                    0.042,
                    0.022,
                    "c29452",
                    LAITON,
                    n=6,
                )
        a.lien((4.235, 0.734, 2.412 * s), (4.235, 2.226, 1.323 * s), 0.143, MIEL, BOIS)
    a.bloc(-4.086, 1.321, 0.0, (0.318, 2.642, 5.386), "a58a67", BLOC, True)
    a.bloc(4.077, 2.433, 0.0, (0.439, 0.306, 5.814), "865538", BOIS, True)
    for k in (-1, 0, 1):
        a.bloc(4.321, 2.446, k * 0.28, (0.051, 0.146, 0.146), "bc9053", LAITON)
    for x in (-3.81, -1.241, 1.241, 3.81):
        a.bloc(x, 2.651, 0.0, (0.212, 0.221, 5.894), "805237", BOIS, True)


def _chaume(a, r):
    """Quatre croupes de la V1. Bottes chevauchantes, couture de faîte et rives ébouriffées."""
    from maillage import BOIS, CHAUME, TRONC, Y, melange

    p = a.p
    rive = 2.866
    gauche, droite = p(-2.27, 5.706, 0.0), p(2.27, 5.706, 0.0)
    tetes = [gauche, gauche, droite, droite]
    coins = [
        p(-5.0, rive, -3.5),
        p(-5.0, rive, 3.5),
        p(5.0, rive, 3.5),
        p(5.0, rive, -3.5),
    ]
    ep = Y * 0.407
    for i, b in enumerate(coins):
        bas, c, d = coins[i - 1], tetes[i], tetes[i - 1]
        face = [bas, b, c] if i % 2 else [bas, b, c, d]
        dessous = [v - ep for v in reversed(face)]
        chant = [b, bas, bas - ep, b - ep]
        for piece in (face, dessous, chant):
            a.c.face(piece)
        a.o.face(dessous, "785136", CHAUME)
        a.o.face(chant, "a97438", CHAUME)
        a.o.poutre(bas - ep, b - ep, 0.136, FONCE, BOIS)
        for k in range(8):
            t = k / 8
            f = (k + 1) / 8
            u, v = bas.lerp(d, t), b.lerp(c, t)
            w, z = bas.lerp(d, f), b.lerp(c, f)
            # Une ligne de bottes dépasse sur la précédente et ombre la couture.
            levre = Y * (0.089 if k else 0.025)
            bande = (
                [u + levre, v + levre, z]
                if i % 2 and k == 7
                else [u + levre, v + levre, z, w]
            )
            ton = melange("c7974c", 1.0 + 0.118 * cos(i * 0.817 + 3.46 * k))
            a.o.face(bande, ton, CHAUME)
            a.o.face([v + levre, u + levre, u, v], "996931", CHAUME)
        a.o.fut(b, c, 0.194, 0.088, "bd8c48", CHAUME, n=9)
        a.o.poutre(b - ep, c - ep, 0.172, MIEL, BOIS)
        nb = 15 if i % 2 else 21
        for k in range(1, nb):
            t = k / nb
            u = bas.lerp(b, t)
            v = d.lerp(c, t)
            if k % 2:
                a.o.poutre(u - ep, v - ep, 0.081, "72452b", BOIS)
            # Le groupe de brins a sa racine dans le chaume, même aux angles.
            tangente = (b - bas).normalized()
            pied = u - Y * 0.08
            loin = (u - v).normalized()
            for j in (-1, 0, 1):
                q = pied + tangente * j * 0.124
                largeur = tangente * r.uniform(0.047, 0.096)
                bout = q + loin * r.uniform(0.117, 0.241) - Y * r.uniform(0.068, 0.237)
                a.o.face(
                    [
                        q - largeur,
                        q + largeur,
                        bout + largeur * 0.548,
                        bout - largeur * 0.713,
                    ],
                    r.choice(("cf9951", "e2b364", "aa763e")),
                    CHAUME,
                )
    # Coutures alternées et long chevron intérieur de la panne faîtière.
    a.o.fut(gauche, droite, 0.261, 0.261, "d7ad60", CHAUME, n=10)
    a.o.fut(gauche - Y * 0.517, droite - Y * 0.517, 0.147, 0.147, "643d2a", TRONC, n=8)
    for k in range(13):
        x = -2.185 + 0.364 * k
        for s in (-1, 1):
            a.lien(
                (x, 5.953, s * 0.086),
                (x + 0.166, 5.33, s * 0.62),
                0.041,
                "76502b",
                BOIS,
            )
    for s in (-1, 1):
        a.bloc(s * 1.241, 3.927, 0.0, (0.186, 2.489, 0.174), FONCE, BOIS)
        for k in (-1, 1):
            a.lien(
                (s * 1.241, 2.721, k * 2.558),
                (s * 1.241, 4.739, k * 0.37),
                0.125,
                MIEL,
                BOIS,
            )


def _foyer(a, r):
    from maillage import BLOC, BOIS, CUIVRE, FER, GRÈS, LAITON, LAMPE, TRONC, Y

    # La souche en haut du rampant nord est à l'aplomb du foyer froid.
    a.bloc(2.35, 2.413, -2.094, (1.157, 4.826, 0.778), "ab8865", BLOC, True)
    a.bloc(2.35, 4.822, -2.094, (1.326, 0.163, 0.941), "977358", GRÈS, True)
    a.bloc(2.35, 4.969, -2.094, (1.058, 0.173, 0.698), "483829", FER)
    a.bloc(2.35, 5.144, -2.094, (1.341, 0.209, 0.976), "aa6f50", GRÈS, True)
    a.bloc(2.35, 0.143, -1.546, (1.936, 0.286, 1.578), "987455", GRÈS, True)
    a.bloc(2.35, 0.741, -1.69, (1.093, 0.912, 0.056), "352c29", BLOC)
    for s in (-1, 1):
        a.bloc(
            2.35 + s * 0.691, 0.693, -1.388, (0.315, 0.916, 0.768), "ac8965", BLOC, True
        )
    a.bloc(2.35, 1.178, -1.455, (1.839, 0.227, 1.109), "c7a375", GRÈS, True)
    a.bloc(2.35, 1.464, -1.619, (1.426, 0.392, 0.842), "997560", BLOC, True)
    for k in range(4):
        a.o.fut(
            a.p(1.954, 0.366, -1.441 + k * 0.137),
            a.p(2.745, 0.354, -1.432 + k * 0.128),
            0.081,
            0.068,
            r.choice(("44322b", "603d2e", "49382f")),
            TRONC,
            n=7,
        )
    a.o.fut(
        a.p(2.35, 0.434, -1.233),
        a.p(2.35, 0.686, -1.233),
        0.164,
        0.207,
        "754434",
        CUIVRE,
        n=9,
    )
    a.o.fut(
        a.p(2.35, 0.684, -1.233),
        a.p(2.35, 0.729, -1.233),
        0.229,
        0.177,
        FER_BRUN,
        FER,
        n=9,
    )
    # Cruches et fagots sous l'étagère, sans encombrer le passage.
    a.bloc(-3.52, 0.891, 0.217, (0.781, 0.101, 3.44), MIEL, BOIS, True)
    for s in (-1, 1):
        a.bloc(-3.4, 0.431, 0.229 + s * 1.333, (0.126, 0.862, 0.166), FONCE, BOIS, True)
    for i in range(3):
        q = a.p(-3.52, 0.939, -0.643 + 0.491 * i)
        a.o.fut(q, q + Y * 0.238, 0.119, 0.186, "916147", CUIVRE, n=9)
        a.o.fut(q + Y * 0.238, q + Y * 0.312, 0.186, 0.08, "9b6343", CUIVRE, n=9)
        a.o.fut(q + Y * 0.312, q + Y * 0.369, 0.077, 0.091, "c59153", LAITON, n=9)
    for i in range(13):
        x = -3.729 + 0.128 * (i % 4)
        y = 0.113 + 0.175 * (i // 4)
        a.o.fut(
            a.p(x, y, -0.624),
            a.p(x + 0.039, y, 0.783 + r.uniform(-0.12, 0.13)),
            0.087,
            0.097,
            "88593a",
            TRONC,
            n=7,
        )
    a.bloc(-3.69, 0.351, 0.156, (0.432, 0.702, 0.881), FONCE, BOIS, True)
    # Deux appliques au seuil. Le verre doré reste à l'abri des bottes de chaume.
    for s in (-1, 1):
        q = a.p(4.415, 1.873, s * 1.384)
        a.o.poutre(q - a.u * 0.442, q, 0.048, FER_BRUN, FER)
        a.o.fut(q - Y * 0.132, q + Y * 0.141, 0.098, 0.124, "ffc372", LAMPE, n=6)
        for k in (-1, 1):
            a.o.fut(
                q + Y * 0.133 * k, q + Y * 0.214 * k, 0.142, 0.054, FER_BRUN, FER, n=6
            )


def _banc(g, o):
    from maillage import BOIS, FER, Y, X, Z

    p = g.sol(*ASSISE)
    for k in (-1, 0, 1):
        o.bloc(
            p + Y * 0.437 + X * (k * 0.229),
            (0.212, 0.083, 3.0),
            MIEL if k else "c89255",
            BOIS,
        )
    g.appuis.bloc(p + Y * 0.435, (0.672, 0.085, 3.0), APPUI)
    for s in (-1, 1):
        q = p + Z * (1.164 * s)
        o.bloc(q + Y * 0.336, (0.757, 0.122, 0.114), FONCE, BOIS)
        for t in (-1, 1):
            o.bloc(q + X * (t * 0.215) + Y * 0.157, (0.108, 0.314, 0.142), FONCE, BOIS)
            o.fut(
                q + X * (t * 0.229) + Y * 0.471,
                q + X * (t * 0.229) + Y * 0.486,
                0.026,
                0.023,
                FER_BRUN,
                FER,
                n=7,
            )
        g.appuis.bloc(q + Y * 0.189, (0.574, 0.378, 0.132), APPUI, dessous=False)
    o.bloc(p + Y * 0.222, (0.089, 0.108, 2.369), "73492e", BOIS)


def _feuillage(g, r):
    from maillage import TRONC, Y, Z, melange
    from urbus_flore import couronne, feuille
    from ensembles_blender import radial

    o = g.lot("RefugeFeuillage", "Refuge")
    # Une seule masse discontinue le long des 16 mètres du trait V1.
    for i in range(25):
        t = i / 24.0
        x, z = 2691.0 + 16.0 * t, 727.0
        p = g.sol(x, z)
        h = 0.741 + 0.132 * cos(3.622 * i) + 0.105 * sin(11 * t)
        o.fut(p - Y * 0.098, p + Y * h, 0.052, 0.025, FONCE, TRONC, n=5)
        couronne(
            o, p + Y * (h - 0.218), i * 2.39, (0.534, 0.618, 0.624), "487337", i, False
        )
        couronne(
            o,
            p + Y * h - Z * 0.113,
            i * 1.72,
            (0.487, 0.406, 0.498),
            melange("87a74a", r.uniform(0.843, 1.176)),
            i,
            True,
        )
        for k in range(5):
            u = radial(r.uniform(0, tau))
            q = p + u * 0.36 + Y * (h - 0.196)
            feuille(o, q, q + u * 0.303 + Y * 0.245, u.cross(Y) * 0.126, "91b347")
    g.appuis.bloc(
        g.sol(2699.0, 727.0) + Y * 0.444, (16.355, 0.888, 1.113), APPUI, dessous=False
    )
    # Un vieux feuillu côté ouest. Maintenir le dessous de la ramure hors
    # de l'auvent et arquer les racines vers les côtés du talus.
    q = g.sol(*ARBRE)
    u = radial(4.127)
    ligne = [
        q - Y * 0.58,
        q + Y * 0.186,
        q + u * 0.184 + Y * 1.699,
        q + u * 0.074 + Y * 3.017,
        q + u * 0.417 + Y * 4.479,
        q + Y * 6.047,
    ]
    rayons = [0.638, 0.543, 0.428, 0.369, 0.28, 0.126]
    for lot, n in ((o, 11), (g.appuis, 7)):
        lot.courbe(ligne, rayons, "684b35", TRONC, n=n)
    for i in range(8):
        d = radial(i * 2.4)
        o.courbe(
            [
                ligne[1] + Y * 0.481,
                q + d * 0.494 + Y * 0.263,
                q + d * 0.867 + Y * 0.132,
                q + d * r.uniform(1.34, 2.168) - Y * 0.14,
            ],
            [0.249, 0.175, 0.094, 0.035],
            "724936",
            TRONC,
            n=6,
        )
    for i in range(18):
        a = i * 2.396 + 0.033 * r.uniform(-3.0, 3.0)
        d = radial(a)
        n = d.cross(Y)
        port = (3.279 if i < 9 else 2.189 if i < 15 else 0.86) * r.uniform(0.911, 1.051)
        h = 4.61 + i * 0.172 + r.uniform(-0.374, 0.407)
        base = ligne[3 if i < 9 else 4]
        p = q + d * port + Y * h
        coude = base.lerp(p, 0.528) + d * 0.313 + n * 0.279 - Y * 0.047
        cime = r.choice(("769741", "59843d", "86ae47", "6d903e"))
        o.courbe([base, coude, p], [0.218, 0.108, 0.023], "674934", TRONC, n=6)
        g.appuis.courbe([base, coude, p], [0.203, 0.107, 0.041], APPUI, n=5, cap=False)
        couronne(o, p, a, (1.543, 1.449, 1.486), cime, i, True)
        for s in (-1, 1):
            b = p + n * (s * 0.872) + d * 0.369 - Y * 0.553
            o.fut(coude, b, 0.061, 0.024, FONCE, TRONC, n=5)
            couronne(o, b, a, (0.774, 0.661, 0.694), melange(cime, 1.045), i + s, True)
            for k in range(6):
                f = radial(k * 2.4)
                t = b + f * 0.466 - Y * 0.24
                feuille(
                    o,
                    t,
                    t + f * 0.426 + Y * r.uniform(-0.22, 0.136),
                    f.cross(Y) * 0.156,
                    cime,
                )


def _talus(g, o, r):
    from maillage import ROC, MOUSSE, Y
    from ensembles_blender import radial

    # Des lèvres de la roche d'origine cadrent la vue sans la fermer devant le banc.
    for x, z, d in (
        (2714.0, 707.0, 1.43),
        (2715.5, 709.3, 1.227),
        (2715.3, 724.9, 1.66),
        (2714.2, 727.4, 1.29),
        (2686.0, 709.0, 2.211),
        (2682.0, 712.3, 1.54),
    ):
        p = g.sol(x, z)
        v = [radial(k * tau / 9) * d * r.uniform(0.747, 1.15) for k in range(9)]
        bas = min(g.sol(p.x + u.x, p.z + u.z).y for u in v) - 0.64
        avant = [p + u + Y * (bas - p.y) for u in v]
        for k in range(9):
            for lot in (o, g.appuis):
                lot.face([p + Y * (bas - p.y), avant[k - 1], avant[k]], "735440", ROC)
        for t, rayon, ton in (
            (0.091, 1.0, "976442"),
            (0.294, 0.912, "c28f5b"),
            (0.346, 0.937, "885138"),
            (0.579, 0.646, "d1a26a"),
        ):
            bord = [p + u * rayon + Y * (d * t - 0.109 * u.x - 0.044 * u.z) for u in v]
            for k in range(9):
                for points in (
                    [avant[k], avant[k - 1], bord[k]],
                    [bord[k], avant[k - 1], bord[k - 1]],
                ):
                    o.face(points, ton, ROC)
                    g.appuis.face(points)
            avant = bord
        for k in range(9):
            points = [p + Y * d * 0.626, bord[k], bord[k - 1]]
            o.face(points, "c8a576", MOUSSE if k % 4 else ROC)
            g.appuis.face(points)


def installer(g):
    a = _Abri(g)
    r = Random(16993232)
    _murs(a)
    _chaume(a, r)
    _foyer(a, r)
    _reserve(a)
    _banc(g, a.o)
    _feuillage(g, r)
    _talus(g, a.o, r)


def _reserve(a):
    """Eau, claie à sécher et tapis tissé du refuge, en retrait du seuil."""
    from maillage import BOIS, ÉTOFFE, FER, FRUIT, LIMBE, Y

    # Une rangée de gourdes, au-dessus des jarres. Les bois s'encastrent
    # dans le mur arrière sans gagner sur le passage.
    a.bloc(-3.73, 1.706, 0.0, (0.399, 0.079, 3.98), MIEL, BOIS)
    for s in (-1, 1):
        a.lien((-3.89, 1.28, s * 1.669), (-3.56, 1.69, s * 1.669), 0.082, FONCE, BOIS)
    for j in range(9):
        z = -1.52 + j * 0.374
        ton = ("658581", "c78250", "527c85", "88553c")[j % 4]
        q = a.p(-3.725, 1.748, z)
        k = 0.67 + 0.13 * (j % 3)
        for h, b, t, r in (
            (0.0, 0.122, 0.158, 0.061),
            (0.061, 0.158, 0.128, 0.241),
            (0.241, 0.128, 0.053, 0.31),
            (0.31, 0.053, 0.061, 0.398),
        ):
            a.o.fut(q + Y * h * k, q + Y * r * k, b * k, t * k, ton, FRUIT, n=10)
        a.o.fut(
            q + Y * 0.395 * k,
            q + Y * 0.467 * k,
            0.046 * k,
            0.056 * k,
            "a25937",
            BOIS,
            n=6,
        )
    for s in (-1, 1):
        # Tenture claire sur les deux fenêtres. Le lin se resserre à mi-hauteur.
        for cote in (-1, 1):
            for i in range(6):
                x = s * 2.089 + cote * (0.844 - i * 0.059)
                for k in range(2):

                    def coin(ligne, n):
                        h = (0.69, 1.46, 2.369)[ligne]
                        w = (0.066, 0.022, 0.069)[ligne]
                        u = x - cote * n * w + cote * (w - 0.058) * i
                        return a.p(
                            u,
                            h + (sin(i * 1.72 + n) * 0.028 if ligne == 0 else 0.0),
                            s * (2.362 + 0.071 * cos((i + n) * 1.411)),
                        )

                    face = [coin(k, 0), coin(k, 1), coin(k + 1, 1), coin(k + 1, 0)]
                    a.o.face(face, "c25231" if i in (0, 4) else "f5da99", ÉTOFFE)
                    a.o.face(face[::-1], "d89461" if i in (0, 4) else "e5b974", ÉTOFFE)
        a.bloc(s * 2.089, 2.362, s * 2.362, (2.21, 0.074, 0.081), MIEL, BOIS)
    for j in range(53):
        z = -0.917 + j * 0.035
        ton = "ab4234" if j % 7 in (0, 1) else "e5ae62" if j % 7 == 3 else "455c5b"
        a.bloc(-0.38, 0.009, z, (4.163, 0.015, 0.035), ton, ÉTOFFE)
        for s in (-1, 1):
            a.bloc(
                -0.38 + s * 2.134,
                0.009,
                z,
                (0.146 if j % 3 else 0.198, 0.012, 0.019),
                "e9cb88",
                ÉTOFFE,
            )
    for j in range(11):
        t = (j - 5) * 0.331
        for s in (-1, 1):
            for u in (-1, 1):
                a.lien(
                    (t - 0.38, 0.027, s * 0.466),
                    (t - 0.38 + u * 0.125, 0.027, s * 0.246),
                    0.029,
                    "eebd73",
                    ÉTOFFE,
                )
    # Trois bouquets serrés sur la solive du mur sud.
    for i in range(3):
        q = a.p(-2.741 + i * 0.576, 2.32, 2.248)
        a.o.fut(q, q + Y * 0.288, 0.021, 0.022, "493e35", FER, n=5)
        for j in range(7):
            p = (
                q
                + a.u * sin(j * 2.38) * 0.118
                + a.w * cos(j * 2.38) * 0.114
                - Y * (0.231 + 0.1 * cos(j * 2.38))
            )
            a.o.fut(q, p, 0.018, 0.01, "88632f", BOIS, n=4)
            a.o.boule(
                p, (0.078, 0.159, 0.074), "829642" if j % 3 else "cd9751", LIMBE, 6, 3
            )
