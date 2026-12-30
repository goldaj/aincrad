"""Église du district est 7, nef et aile occidentale.

Le front bâti et l'aile orientale demeurent géoréférencés sur le plateau.
La nef a son origine juste derrière les grands battants. Les travées
s'alignent sur les baies de l'enveloppe, à partir de PREMIERE.
"""

from math import sin, cos, pi, tau
from maillage import BOIS, GRÈS, FER, LAITON, ÉMAIL, ÉTOFFE, VITRE, CHAUX, melange
from interieurs_001_blender import Interieur, losange, pavage
from mobilier_interieur import (
    battant,
    tenture,
    carpette,
    cierge,
    chandelier,
    parchemin,
    etagere,
    coffre,
    lit,
    vase,
    bouquet,
    pietement,
    lame,
    rang,
    BOIS_NOIR,
    CHENE,
    NOYER,
    BRONZE,
    OR,
    FER_NOIR,
    LIN,
    LAINES,
)
from profils import tour, cercle, voussure
from remplage import rose, demi_porte, fond
from eglise_plan import PREMIERE
from bati_eglise import porte
from salles_eglise import chaise

AGATE = "887566"
OMBRE = "4c4143"
PIERRE = "d0ba9b"
CALCAIRE = "ede0be"
CRAIE = "fcf5dd"
PLATRE = "d9ceb7"
BOUE = "857561"
BRUN = "77503c"
DALLAGE = ("797573", "756e67", "69615d", "847e75", "81786b")
BLEUS = ("497eb5", "5eacaa", "275e8a", "d79955", "5081a1", "e9b568")
AXE = 6.52
Z0 = PREMIERE - 0.278
PILIERS = [-5.072 - 6.731 * i for i in range(7)]
OCULUS = (0.0, 24.801, 0.0)
VITRAUX = (2.914, 6.137)
ALTAR = -45.53
LARGEUR = 21.14
FOND = -51.825
LIMITE = -10.57
OUEST = -20.557
SUD = -1.173
NORD = -36.994
ETAGE = 4.686
GRADINS = 26
ESC = -19.037
DEPART = -21.372
ARRIVEE = DEPART + 0.327 * GRADINS
HUIS = -34.417
AILE = 1.145 - Z0
CENTRE = (OUEST + LIMITE) * 0.5
LON = (OUEST - LIMITE) * -1


def chapiteau(m, x, z, b, y=0.0, r=0.548, feston=True):
    """Fût légèrement galbé, tailloirs octogonaux et colonnettes des arcs formerets."""
    with m.repere(x, y, z):
        m.taille_douce((0, 0.109, 0), (r * 2.886, 0.218, r * 2.886), AGATE, GRÈS, coupe=0.127)
        tour(
            m,
            (0, 0, 0),
            [
                (a, k * r)
                for a, k in [
                    (0.211, 1.56),
                    (0.327, 1.481),
                    (0.363, 1.255),
                    (0.512, 1.253),
                    (0.676, 1.056),
                    (0.735, 1.184),
                    (0.849, 1.132),
                    (0.876, 0.918),
                    (b * 0.386, 0.979),
                    (b - 1.771, 0.84),
                    (b - 1.691, 0.944),
                    (b - 1.578, 0.973),
                    (b - 1.521, 0.864),
                    (b - 1.37, 0.885),
                    (b - 0.941, 1.25),
                    (b - 0.671, 1.303),
                    (b - 0.65, 1.476),
                    (b - 0.494, 1.379),
                    (b - 0.418, 1.576),
                    (b - 0.25, 1.615),
                    (b - 0.153, 1.41),
                    (b, 1.592),
                ]
            ],
            PIERRE,
            GRÈS,
            16,
            nuance=0.048,
        )
        for h, rayon, ep in [
            (0.54, 1.23, 0.044),
            (0.792, 1.16, 0.038),
            (b - 1.59, 0.963, 0.039),
            (b - 0.673, 1.414, 0.047),
            (b - 0.219, 1.529, 0.041),
        ]:
            cercle(m, (0, h, 0), r * rayon, ep, BRONZE, LAITON, 18, frontal=False, pans=5)
        for j in range(4 if feston else 2):
            a = j * pi * 0.5 if feston else j * pi
            with m.repere(a=a):
                m.fut((0, 0.546, r * 0.966), (0, b - 0.306, r * 1.049), r * 0.218, r * 0.185, CALCAIRE, GRÈS, 9)
                if feston:
                    for s in (-1, 1):
                        m.courbe(
                            [
                                (
                                    s * r * (0.101 + 0.421 * t / 8.0),
                                    b - 1.402 + t * 0.097,
                                    r * (0.783 + 0.377 * sin(0.17 * t)),
                                )
                                for t in range(9)
                            ],
                            0.06,
                            CALCAIRE,
                            GRÈS,
                            6,
                        )
                        m.boule((s * 0.398 * r, b - 0.816, r * 1.177), (0.099, 0.171, 0.129), OR, LAITON, 8, 4)
        m.taille_douce((0, b - 0.086, 0), (r * 3.072, 0.207, r * 3.072), CALCAIRE, GRÈS, coupe=r * 0.326)


def arcade(m, r, y, h, *, petite=False):
    """Arc brisé avec des voussoirs en coin, plus un tore filant de chaque côté."""
    profil = demi_porte(m, r, y, h, y)[1:]
    ep = 0.23 if petite else 0.692
    l = 0.24 if petite else 0.478
    for s in (-1, 1):
        for j, ((x, u), (X, U)) in enumerate(zip(profil, profil[1:])):

            def lame_arc(z):
                return [
                    (s * a, v, z)
                    for a, v in (
                        (x, u),
                        (X, U),
                        (X * (1.0 + ep / r), U + (U - y) * ep / h),
                        (x * (1.0 + ep / r), u + (u - y) * ep / h),
                    )
                ]

            a, b = lame_arc(l), lame_arc(-l)
            c = m.r.choice([PIERRE, "bdab94", "ccb89b", "deccb0"])
            m.face(a, c, GRÈS)
            m.face(b, c, GRÈS)
            for i in (0, 2):
                m.face([a[i], a[i + 1], b[i + 1], b[i]], AGATE if i == 0 else PIERRE, GRÈS)
            if j % 2 == 0:
                for p in (a, b):
                    rang(m, p[0], p[3], 0.019, AGATE, GRÈS, 5)
    for k in (-1, 1):
        voussure(m, profil, l * k, 0.051 if petite else 0.087, CALCAIRE, GRÈS, n=6)
        if not petite:
            voussure(
                m,
                [(x * (1.0 + ep * 0.592 / r), v + (v - y) * ep * 0.592 / h) for x, v in profil],
                l * k,
                0.046,
                BRONZE,
                LAITON,
                n=6,
            )
    m.taille_douce((0, y + h + ep * 0.419, 0), (0.32, ep * 1.431, l * 2.0 + 0.141), CALCAIRE, GRÈS, coupe=0.065)
    for k in (-1, 1):
        m.disque(0, y + h + ep * 0.482, k * (l + 0.077), 0.109, BRONZE, LAITON, 12, 0.031)


def vitrail(m, x, y, z, w, h, *, n=3, clair=False, ton=None):
    """Vitrail à lancettes et entrelacs, dos de baie opaque."""
    with m.repere(x, y, z):
        r = w * 0.5
        a = h - r * 1.56
        p = demi_porte(m, r, a, h - a)
        fond(m, p, 0.014, FER_NOIR, FER)
        for j in range(n):
            u = w * ((j + 0.5) / n - 0.5)
            b = w / n * 0.5 - 0.029
            with m.repere(u, 0, 0.022):
                pr = demi_porte(m, b, a, b * 1.49)
                c = ton or (("d8b27e", "94b4bb", "dabd8b")[j % 3] if clair else BLEUS[(j + 1) % 6])
                fond(m, pr, 0.012, c, VITRE)
                voussure(m, pr, 0.061, 0.041, PIERRE, GRÈS)
                N = max(2, round(a / (1.94 * b)))
                for t in range(N):
                    vv = (t + 0.5) * (a / N)
                    r1 = (a / N) * 0.5
                    k = [(0, vv - r1, 0.021), (b, vv, 0.021), (0, vv + r1, 0.021), (-b, vv, 0.021)]
                    nuance = melange(c, 0.79 + 0.138 * sin(t * 4.3 + j))
                    if clair and t in (0, N - 1):
                        nuance = "477482" if j % 2 == 0 else "936549"
                    m.face(k, nuance, VITRE)
                    for i in range(4):
                        rang(m, k[i - 1], k[i], 0.011, FER_NOIR, FER, 4)
                    if not clair or t % 3 == 0:
                        losange(
                            m, 0, vv, 0.042, b * 0.147, r1 * 0.32, "edc771" if t % 2 else "b76b48", VITRE, 0.006
                        )
                    if t:
                        m.bloc((0, vv - r1, 0.051), (2 * b, 0.021, 0.023), FER_NOIR, FER)
        if n > 1:
            R = r * (0.229 if n >= 3 else 0.166)
            v = a + r * 1.056
            m.disque(0, v, 0.033, R, "ffe6ab", VITRE, 16, 0.036)
            cercle(m, (0, v, 0.071), R, 0.048, PIERRE, GRÈS, 18)
            for s in (-1, 1):
                m.disque(0.402 * r * s, a + r * 0.697, 0.027, r * 0.128, "c68362", VITRE, 12, 0.018)
        voussure(m, p, 0.127, 0.105, AGATE, GRÈS)
        voussure(m, [(u * 1.091, v * 1.022) for u, v in p], 0.16, 0.093, CALCAIRE, GRÈS)
        m.taille_douce((0, -0.116, 0.156), (w + 0.543, 0.227, 0.492), PIERRE, GRÈS, k=0)
        m.bloc((0, -0.066, 0.194), (w + 0.581, 0.046, 0.528), CALCAIRE, GRÈS)


def onze(m, x, z, largeur, *, haut=1.37, bois=NOYER):
    """Soubassement et doucine au contact des murs."""
    for h, e, p, c in [
        (0.081, 0.16, 0.177, BOIS_NOIR),
        (0.177, 0.066, 0.213, bois),
        (haut - 0.033, 0.117, 0.197, bois),
        (haut + 0.037, 0.047, 0.234, BOIS_NOIR),
    ]:
        m.bloc((x, h, z + p * 0.49), (largeur, e, p), c, BOIS)
    n = max(1, round(largeur / 0.662))
    pas = largeur / n
    for j in range(n):
        xx = x - largeur * 0.5 + pas * (j + 0.5)
        m.bloc(
            (xx, haut * 0.51, z + 0.036),
            (pas - 0.004, haut - 0.09, 0.106),
            melange(bois, m.r.uniform(0.815, 1.17)),
            BOIS,
        )
        m.bloc((xx - pas * 0.481, haut * 0.5, z + 0.105), (0.081, haut - 0.03, 0.091), BOIS_NOIR, BOIS)
        m.taille_douce((xx, haut * 0.542, z + 0.089), (pas * 0.747, haut - 0.48, 0.069), bois, BOIS, coupe=0.026)


def lampion(m, x, y, z, r, plafond):
    with m.repere(x, y, z):
        m.fut((0, 1.438, 0), (0, plafond - y, 0), 0.023, 0.043, FER_NOIR, FER, 6)
        for v, a, ep, c in [
            (0.0, 1.0, 0.049, BRONZE),
            (0.144, 1.0, 0.026, OR),
            (-0.127, 0.82, 0.039, BRONZE),
            (0.319, 0.54, 0.038, CHENE),
        ]:
            cercle(m, (0, v, 0), r * a, ep, c, LAITON, 36, frontal=False, pans=6)
        for j in range(12):
            a = j * tau / 12
            with m.repere(a=a):
                if j % 3 == 0:
                    m.courbe(
                        [(0, 0.145, r), (0.0, 0.691, 0.601 * r), (0.0, 1.731, 0.0)], 0.016, BRONZE, LAITON, 6
                    )
                    m.boule((0, 0.671, 0.621 * r), (0.055, 0.107, 0.055), OR, LAITON, 7, 5)
                rang(m, (0, -0.124, 0.82 * r), (0, 0.14, r), 0.039, BRONZE, LAITON, 6)
                rang(m, (0, 0.14, r), (0, 0.324, 0.535 * r), 0.022, OR, LAITON, 5)
                cierge(m, 0, 0.136, r, 0.23 + 0.057 * (j % 3), 0.044, luxe=False)
                m.boule((0, -0.211, r * 0.821), (0.031, 0.129, 0.036), "599ba1", ÉMAIL, 7, 5)
        m.boule((0, -0.022, 0), (0.244, 0.396, 0.244), "ffb748", VITRE, 12, 8)
        tour(
            m,
            (0, 0, 0),
            [(-0.817, 0.027), (-0.536, 0.087), (-0.428, 0.122), (-0.332, 0.189), (-0.306, 0.176)],
            BRONZE,
            LAITON,
            12,
        )
        tour(
            m,
            (0, 0, 0),
            [(0.296, 0.171), (0.39, 0.229), (0.52, 0.136), (0.736, 0.047), (1.739, 0.033), (1.861, 0.113)],
            BRONZE,
            LAITON,
            12,
        )


def banc(m, w):
    """Banc de chœur sur flasques, agenouilloir et gorge au revers."""
    for i in (-1, 0, 1):
        x = i * (w / 2 - 0.116)
        m.taille_douce((x, 0.231, 0), (0.138, 0.438, 0.527), BOIS_NOIR, BOIS)
        lame(m, (x, 0.102, 0), (0.232, 0.111, 0.646), BRUN)
        m.poutre((x, 0.224, 0.183), (x, 1.037, 0.392), 0.112, BRUN, BOIS, 0.166)
        if i:
            m.bloc((x, 0.571, 0.0), (0.13, 0.236, 0.534), NOYER, BOIS)
            m.boule((x, 0.769, 0.261), (0.092, 0.123, 0.082), BRONZE, LAITON)
    lame(m, (0, 0.431, 0.0), (w, 0.096, 0.597), CHENE)
    lame(m, (0, 0.128, 0.666), (w - 0.121, 0.071, 0.203), BRUN)
    for j in range(3):
        lame(m, (0, 0.619 + 0.151 * j, 0.268 + 0.037 * j), (w - 0.072, 0.148, 0.057), NOYER)
    lame(m, (0, 1.032, 0.38), (w, 0.103, 0.124), CHENE)
    for v in (0.576, 0.937):
        m.bloc((0, v, 0.316 if v < 0.61 else 0.393), (w - 0.091, 0.016, 0.028), BRONZE, LAITON)
    for j in range(5):
        losange(m, (j - 2) * w * 0.17, 0.758, 0.363, 0.061, 0.127, BRONZE, LAITON, 0.013)
    for s in (-1, 1):
        m.bloc((s * w * 0.458, 0.119, 0.468), (0.139, 0.099, 0.46), NOYER, BOIS)


def nef(d):
    m = d.lot("Pierre")
    a = d.lot("Arcs", "Charpente")
    b = d.lot("Stalles", "Mobilier")
    sol = d.lot("Parterre")
    baies = d.lot("Verrieres", "Ornements")
    d.piece(0, FOND * 0.5, LARGEUR, -FOND, "Nef", etiquette=(0, -16.13))
    d.repere("Grand portail", 0, -2.576)
    d.repere("Vers le réfectoire", 9.186, AILE)
    d.repere("Rosace", 0, -7.179)
    pavage(sol, 0, FOND * 0.5, LARGEUR, -FOND, DALLAGE, module=(1.143, 0.913), joint=0.011, quinconce=False)
    for s in (-1, 1):
        for x, t, c in [
            (2.28, 0.131, AGATE),
            (2.391, 0.027, OR),
            (2.251, 0.018, BRONZE),
            (5.926, 0.157, OMBRE),
            (6.834, 0.068, PIERRE),
        ]:
            sol.bloc((s * x, 0.003, -22.0), (t, 0.011, 43.972), c, LAITON if t < 0.054 else GRÈS)
        for j in range(40):
            z = -1.613 - j * 1.056
            sol.face(
                [
                    (s * 2.235, 0.01, z),
                    (s * 2.31, 0.01, z - 0.201),
                    (s * 2.367, 0.01, z),
                    (s * 2.313, 0.01, z + 0.201),
                ],
                OR,
                LAITON,
            )
        x = s * LARGEUR * 0.5
        # Le bas du côté ouest est percé de part en part.
        for u, v, h in (
            [(FOND, 0.0, 0.0)]
            if s == 1
            else [(FOND, HUIS - 1.216, 0.0), (HUIS + 1.216, 0.0, 0.0), (HUIS - 1.216, HUIS + 1.216, 2.822)]
        ):
            p = (x + s * 0.203, (30.4 + h) * 0.5, (u + v) * 0.5)
            taille = (0.406, 30.4 - h, v - u)
            d.bloc(p, taille, plan=h < 2.0)
            m.bloc(p, taille, PLATRE, CHAUX)
        with m.repere(x, 0, 0, s * pi * 0.5), b.repere(x, 0, 0, s * pi * 0.5):
            seuil = AILE if s == 1 else HUIS
            for u, v in [(FOND, seuil - 1.286), (seuil + 1.286, 0.0)]:
                onze(b, s * (u + v) * 0.5, 0.016, v - u, haut=1.463)
            for y, ep, large, ton in [
                (0.21, 0.424, 0.273, AGATE),
                (3.735, 0.111, 0.172, AGATE),
                (3.85, 0.129, 0.192, PIERRE),
                (7.22, 0.134, 0.36, CALCAIRE),
                (7.41, 0.295, 0.42, PIERRE),
                (11.914, 0.397, 0.718, AGATE),
                (12.189, 0.251, 0.781, PIERRE),
                (27.17, 0.348, 0.532, AGATE),
                (27.413, 0.134, 0.611, CALCAIRE),
            ]:
                m.bloc((s * FOND / 2, y, large * 0.5), (-FOND, ep, large), ton, GRÈS)
            if s == 1:
                with b.repere(AILE, 0, 0.063):
                    battant(b, 1.644, 2.525, teinte=BRUN, soleil=True)
                    voussure(b, demi_porte(b, 1.118, 2.698, 0.746), 0.154, 0.103, PIERRE)
                    losange(b, 0, 2.996, 0.069, 0.154, 0.236, BRONZE)
            else:
                with b.repere(-HUIS, 0, 0.03):
                    encadrement(b, 2.432, 2.822)
        for z in (-27.596, -22.536, -17.463):
            d.serie("BaieChoeur", (x, 0, z - 2.464 - Z0), s * pi * 0.5, vitrail, 0, 9.176, 0.021, 2.977, 13.249)
        for j in range(-3, 4):
            d.serie(
                "JourHaut",
                (x, 0, s * j * 4.842 - Z0),
                s * pi * 0.5,
                vitrail,
                0,
                27.538,
                0.039,
                1.032,
                1.885,
                n=1,
                clair=True,
            )
        for i, z in enumerate(PILIERS):
            X = AXE * s
            d.serie("Fut", (X, 0, z), 0, chapiteau, 0, 0, 11.821)
            d.pilier(X, z, 0.817, 12.24)
            d.serie("FutEngage", (x, 0, z), 0, chapiteau, 0, 0, 11.85, r=0.394, feston=False)
            d.pilier(x, z, 0.573, 11.846)
            if i:
                v = (z + PILIERS[i - 1]) * 0.5
                d.serie("ArcNef", (X, 0, v), pi * 0.5, arcade, 2.878, 11.812, 5.557)
                d.serie("ArcEngage", (x, 0, v), s * pi * 0.5, arcade, 2.969, 11.792, 5.199)
                if i < 6:
                    drap = (i + (s + 1) // 2) % 2
                    d.serie(
                        ("OriflammeAzur", "OriflammeOr")[drap],
                        (x - s * 0.467, 7.701, v),
                        s * pi * 0.5,
                        tenture,
                        1.941,
                        5.674,
                        ("22415a", "7d3b31")[drap],
                        branches=12 if not drap else 6,
                    )
                    for signe in (-1, 1):
                        a.fut(
                            (x - s * 0.212, 3.911, v + signe * 1.721),
                            (x - s * 0.212, 11.539, v + signe * 1.721),
                            0.129,
                            0.098,
                            PIERRE,
                            GRÈS,
                            10,
                        )
                        a.bloc((x - s * 0.211, 4.217, v + signe * 1.721), (0.416, 0.587, 0.397), AGATE, GRÈS)
            if z >= -39.0:
                with b.repere(x, 0, z, s * pi * 0.5):
                    for k in (-1, 1):
                        b.poutre((k * 0.153, 2.398, 0.201), (k * 0.588, 3.012, 0.994), 0.043, BRONZE, LAITON)
                        cierge(b, k * 0.588, 3.01, 0.994, 0.346, 0.083)
            # Petit arc au-dessus du déambulatoire.
            d.serie("ArcLateral", ((X + x) * 0.5, 0, z), 0, arcade, 1.614, 11.829, 3.215, petite=True)
    for s, z in [(-1, FOND), (1, 0.0)]:
        d.bloc((0, 15.34, z + s * 0.224), (21.179, 30.68, 0.447))
        m.bloc((0, 15.34, z + s * 0.286), (21.627, 30.68, 0.572), PIERRE, CHAUX)
        with m.repere(0, 0, z, pi if s == 1 else 0):
            for h, e, v, c in [
                (0.326, 0.646, 0.396, AGATE),
                (12.553, 0.635, 0.519, AGATE),
                (12.98, 0.271, 0.634, PIERRE),
                (18.046, 0.373, 0.513, AGATE),
                (18.293, 0.179, 0.596, CALCAIRE),
            ]:
                m.bloc((0, h, v * 0.5), (21.212, e, v), c, GRÈS)
            for k in (-1, 1):
                d.serie("FutPortail", (k * 8.331, 0, z), 0, chapiteau, 0, 0, 18.15, r=0.611)
        with baies.repere(0, 0, z, pi if s == 1 else 0):
            if s == 1:
                rose(baies, 0, 24.801, 0.031, 6.563, 24)
                porte(baies, 0, 0.004, 0.364, 0.988)
            else:
                for k in (-1, 1):
                    for j in VITRAUX:
                        d.serie("BaieAutel", (k * j, 0, z), 0, vitrail, 0, 2.765, 0.082, 2.382, 7.396)
    for i, z in enumerate(PILIERS):
        with a.repere(0, 0, z):
            d.serie("Doubleau", (0, 0, z), 0, arcade, AXE - 0.305, 11.84, 11.776)
            for s in (-1, 1):
                m.bloc((s * AXE, 20.87, z), (0.596, 18.028, 0.642), PIERRE, GRÈS)
                for k in (-1, 1):
                    a.fut(
                        (s * (AXE + k * 0.316), 12.114, 0.024),
                        (s * (AXE + k * 0.316), 27.456, 0.024),
                        0.126,
                        0.165,
                        CALCAIRE,
                        GRÈS,
                        9,
                    )
            # Un entrait tire réellement sur les deux maîtresses de rive.
            a.bloc((0.0, 26.914, 0.0), (21.112, 0.41, 0.42), NOYER, BOIS)
            for s in (-1, 1):
                a.poutre((s * 6.376, 23.5, 0.0), (s * 4.088, 26.99, 0.0), 0.298, NOYER)
                a.poutre((s * 8.031, 26.968, 0.0), (0.0, 30.167, 0.0), 0.292, BRUN)
            a.bloc((0, 28.52, 0.0), (0.413, 3.36, 0.454), BOIS_NOIR, BOIS)
        if i % 2 == 1:
            d.serie("GrandeRoue", (0, 0, z), 0, lampion, 0, 8.122, 0, 1.557, 22.966)
            d.lumiere((0, 8.236, z), "ffba64", 10.735, 2.833, 2.44)
    for j in range(33):
        x = (j - 16) * 0.641
        m.bloc((x, 30.39, FOND * 0.5), (0.633, 0.222, -FOND), m.r.choice((NOYER, BOIS_NOIR, BRUN)), BOIS)
    d.bloc((0, 30.48, FOND * 0.5), (21.23, 0.42, -FOND), plan=False)
    for s in (-1, 1):
        for x in (4.39, 7.18, 10.18):
            a.bloc((s * x, 29.921, FOND * 0.5), (0.42, 0.722, -FOND), NOYER, BOIS)
        for j in range(12):
            z = -8.117 - j * 2.414
            if abs(z - AILE) < 1.9 or abs(z - HUIS) < 1.58:
                continue
            u = s * 4.145
            d.serie("Banc", (u, 0, z), 0, banc, 3.788)
            d.bloc((u, 0.544, z + 0.18), (3.793, 1.086, 0.978))
            if j in (0, 5, 11):
                with b.repere(u - s * 0.674, 0, z - 0.045, 0.147 * s):
                    parchemin(b, 0, 0.486, 0, ouvert=False)
        d.lumiere((s * 7.61, 8.492, -43.743), "76b4db", 14.38, 4.259)
        for j in (-8.226, -22.265, -33.219):
            d.lumiere((s * 8.946, 3.851, j), "ffb66c", 6.892, 1.262, 1.389)
    d.lumiere((0.0, 19.736, -4.862), "96e1ff", 19.244, 8.572)


def autel(d):
    m = d.lot("Choeur")
    o = d.lot("Offrandes", "Ornements")
    d.repere("Autel", 0, ALTAR, 0.332)
    for j in range(2):
        l = 10.14 - 0.587 * j
        p = 11.102 - 0.633 * j
        m.taille_douce((0, 0.166 * j + 0.081, FOND + p * 0.5), (l, 0.166, p), "b69d79", GRÈS, k=0)
        m.bloc((0, 0.166 * j + 0.124, FOND + p + 0.006), (l + 0.045, 0.033, 0.031), BRONZE, LAITON)
    d.bloc((0, 0.166, FOND + 5.059), (9.54, 0.332, 10.118), plan=False)
    for s in (-1, 1):
        d.bloc((s * 4.851, 0.088, FOND + 5.55), (0.41, 0.174, 11.1), plan=False)
    d.rampe((0, 0.001, FOND + 11.534), (0, 0.337, FOND + 10.118), 9.548)
    with m.repere(0, 0.333, ALTAR), o.repere(0, 0.333, ALTAR):
        m.taille_douce((0, 0.106, 0), (4.89, 0.209, 1.76), AGATE, GRÈS, coupe=0.088)
        m.bloc((0, 0.529, 0), (4.49, 0.768, 1.421), CALCAIRE, GRÈS)
        m.taille_douce((0, 0.927, 0), (4.978, 0.285, 1.887), CRAIE, GRÈS, coupe=0.093)
        for s in (-1, 1):
            m.bloc((0, 0.875, 0.961 * s), (4.856, 0.038, 0.033), OR, LAITON)
            for j in range(-4, 5):
                with m.repere(j * 0.451, 0.482, 0.724 * s, pi if s < 0 else 0.0):
                    m.disque(0, 0, 0, 0.202, PIERRE, GRÈS, 16, 0.061)
                    losange(m, 0, 0, 0.036, 0.126, 0.22, BRONZE, LAITON, 0.061)
        m.bloc((0, 1.092, 0.0), (2.245, 0.054, 1.997), LIN, ÉTOFFE)
        for s in (-1, 1):
            m.bloc((0, 0.617, s * 0.987), (2.246, 0.971, 0.064), LIN, ÉTOFFE)
            m.bloc((0, 0.232, s * 1.026), (2.251, 0.086, 0.02), OR, LAITON)
            with o.repere(0, 0.622, s * 1.039, pi if s < 0 else 0):
                tenture(o, 0.493, 0.862, "254859", branches=12, tringle=False)
            for i in range(-9, 10):
                u = 0.111 * i
                if -2 <= i <= 2:
                    continue
                losange(m, u, 0.342, s * 1.026, 0.041, 0.067, BRONZE, LAITON, 0.011)
                rang(m, (u, 0.175, s * 1.024), (u, 0.110, s * 1.024), 0.014, OR, ÉTOFFE, 6)
        with o.repere(0, 1.121, 0.265, -0.168):
            parchemin(o, 0, 0, 0, 0.735, 0.461, enluminure=True)
            o.face(
                [(-0.17, 0.029, 0.212), (-0.135, 0.029, 0.212), (-0.135, 0.005, 0.258), (-0.17, 0.005, 0.258)],
                "85312c",
                ÉTOFFE,
            )
            o.face(
                [
                    (-0.17, 0.005, 0.258),
                    (-0.135, 0.005, 0.258),
                    (-0.136, 0.005, 0.364),
                    (-0.153, 0.005, 0.352),
                    (-0.17, 0.005, 0.364),
                ],
                "8f3032",
                ÉTOFFE,
            )
        for s in (-1, 1):
            chandelier(o, s * 1.785, 1.067, -0.493, 0.921, 5)
            bouquet(o, s * 1.645, 1.066, 0.463, 0.457, n=11)
    d.bloc((0, 0.857, ALTAR), (4.935, 1.121, 1.944))
    # La croix à boucle reprend le signe du clocher, sans statues ni effigies.
    with m.repere(0, 0.0, FOND + 0.667):
        m.bloc((0, 5.611, 0.0), (0.186, 8.717, 0.214), BRONZE, LAITON)
        m.bloc((0, 7.426, 0.0), (3.783, 0.239, 0.237), BRONZE, LAITON)
        cercle(m, (0, 9.406, 0.173), 1.436, 0.154, OR, LAITON, 48)
        cercle(m, (0, 9.406, 0.151), 1.698, 0.027, BRONZE, LAITON, 48)
        for j in range(24):
            a = j * tau / 24
            rang(
                m,
                (1.519 * cos(a), 9.406 + 1.519 * sin(a), 0.154),
                (1.691 * cos(a), 9.406 + 1.691 * sin(a), 0.154),
                0.021,
                OR,
                LAITON,
                5,
            )
        for z in (0.178, 0.251):
            losange(m, 0, 7.426, z, 0.417, 0.885, BRONZE if z < 0.21 else OR, LAITON, 0.154)
    for s in (-1, 1):
        for u, v, n in [(3.117, -49.82, 12), (3.981, -43.877, 7)]:
            x = s * u
            tour(
                m,
                (x, 0.333, v),
                [
                    (0, 0.46),
                    (0.087, 0.548),
                    (0.137, 0.427),
                    (0.271, 0.376),
                    (0.534, 0.173),
                    (0.814, 0.139),
                    (0.928, 0.314),
                    (1.016, 0.583),
                    (1.122, 0.609),
                    (1.181, 0.59),
                    (1.17, 0.492),
                ],
                BRONZE,
                LAITON,
                20,
                boucher=True,
            )
            d.pilier(x, v, 0.538, 1.534, 0.293)
            for i in range(n):
                t = i * tau / n
                cierge(o, x + 0.387 * sin(t), 1.509, v + 0.387 * cos(t), m.r.uniform(0.165, 0.486), 0.058)
            chandelier(o, x, 1.517, v, 0.547, 1)
            d.lumiere((x, 2.109, v), "ff9d38", 6.928, 2.169, 2.364)
        d.lumiere((s * 3.712, 5.757, -49.478), "9cd6eb", 8.997, 4.29)
    d.lumiere((0, 2.717, ALTAR + 1.385), "ffbd67", 6.573, 1.058, 1.793)


def encadrement(m, w, h):
    for s in (-1, 1):
        m.taille_douce((s * (w * 0.5 + 0.047), h * 0.5, 0.006), (0.154, h + 0.024, 0.21), BRUN, BOIS)
        for t in (0.19, h - 0.143):
            m.taille_douce((s * (w * 0.5 + 0.047), t, 0.003), (0.216, 0.2, 0.26), BOIS_NOIR, BOIS)
    lame(m, (0, h + 0.016, 0.0), (w + 0.392, 0.144, 0.261), NOYER)
    lame(m, (0, h + 0.119, 0.005), (w + 0.448, 0.081, 0.271), BRUN)


def escalier(d):
    """Trémie d'une volée en chêne. Les appuis ne débordent pas sur le passage est."""
    m = d.lot("Escalier")
    haut = ETAGE
    pas = (ARRIVEE - DEPART) / GRADINS
    degre = haut / GRADINS
    w = 2.051
    d.rampe((ESC, 0.002, DEPART), (ESC, haut, ARRIVEE), w)
    d.repere("Escalier", ESC, DEPART - 0.852)
    d.repere("Palier", ESC, ARRIVEE + 0.845, ETAGE)
    for j in range(GRADINS):
        z = DEPART + (j + 0.5) * pas
        y = (j + 1) * degre
        lame(m, (ESC, y - 0.034, z), (w, 0.068, pas + 0.021), CHENE)
        m.bloc((ESC, y - 0.132, z - pas * 0.5 + 0.021), (w - 0.027, 0.16, 0.069), NOYER, BOIS)
        m.bloc((ESC, y - 0.029, z - pas * 0.5 - 0.013), (w + 0.026, 0.031, 0.035), BRONZE, LAITON)
        if j < 17:
            m.bloc((ESC, y * 0.5 - 0.053, z), (w - 0.213, y - 0.068, pas + 0.003), BOIS_NOIR, BOIS)
    for s in (-1, 1):
        x = ESC + s * (w * 0.5 - 0.031)
        m.poutre((x, -0.15, DEPART), (x, haut - 0.15, ARRIVEE), 0.169, BOIS_NOIR, BOIS, 0.382)
        m.poutre((x, 1.091, DEPART), (x, haut + 1.091, ARRIVEE), 0.113, CHENE, BOIS, 0.119)
        m.poutre((x, 1.014, DEPART), (x, haut + 1.014, ARRIVEE), 0.052, BRONZE, LAITON, 0.065)
        for j in range(GRADINS + 1):
            t = j / GRADINS
            y = t * haut
            z = DEPART + t * (ARRIVEE - DEPART)
            if j in (0, GRADINS) or j % 7 == 0:
                m.taille_douce((x, y + 0.498, z), (0.142, 1.327, 0.153), NOYER, BOIS)
                m.boule((x, y + 1.187, z), (0.091, 0.137, 0.091), BRONZE, LAITON, 10, 5)
            else:
                tour(
                    m,
                    (x, y, z),
                    [
                        (0, 0.045),
                        (0.313, 0.046),
                        (0.416, 0.032),
                        (0.519, 0.055),
                        (0.568, 0.04),
                        (0.801, 0.021),
                        (0.843, 0.058),
                        (1.012, 0.045),
                    ],
                    NOYER,
                    BOIS,
                    7,
                )
        d.bloc((x, haut * 0.5, (DEPART + ARRIVEE) * 0.5), (0.145, haut + 2.35, ARRIVEE - DEPART), plan=False)
        if s > 0:
            with m.repere(x, 0.0, (DEPART + ARRIVEE) * 0.5, pi * 0.5):
                m.face(
                    [
                        (-(ARRIVEE - DEPART) * 0.5, 0.0, 0),
                        ((ARRIVEE - DEPART) * 0.5, haut - 0.076, 0.0),
                        ((ARRIVEE - DEPART) * 0.5, 0.0, 0.0),
                    ],
                    NOYER,
                    BOIS,
                )
                # Garde-corps le long du dégagement de l'étage.
                for j in range(23):
                    u = (j / 22 - 0.5) * (ARRIVEE - DEPART)
                    m.taille_douce((u, haut + 0.511, 0.0), (0.059, 1.042, 0.059), CHENE, BOIS)
                for t in (haut + 0.192, haut + 1.047):
                    lame(m, (0, t, 0), (ARRIVEE - DEPART, 0.093, 0.113), NOYER)
    d.bloc((ESC, haut * 0.5 - 0.202, ARRIVEE - 0.06), (w, haut - 0.412, 0.132), plan=False)
    m.bloc((ESC, haut * 0.5 - 0.08, ARRIVEE - 0.071), (w, haut - 0.183, 0.127), NOYER, BOIS)
    d.bloc((ESC, haut + 0.571, DEPART), (w, 1.161, 0.105), plan=False)
    for j in range(9):
        x = ESC + (j - 4) * 0.249
        m.bloc((x, haut + 0.537, DEPART), (0.072, 1.124, 0.077), NOYER, BOIS)
    lame(m, (ESC, haut + 1.077, DEPART), (w, 0.124, 0.135), CHENE)


def palier(d):
    m = d.lot("Planchers")
    b = d.lot("Pension", "Aile ouest")
    e = d.lot("Baies", "Aile ouest")
    a, bord = OUEST, LIMITE - 0.405
    centre = (a + bord) * 0.5
    largeur = bord - a
    d.piece(centre, (NORD + SUD) * 0.5, largeur, SUD - NORD)
    d.repere("Salle d’accueil", centre, -28.856)
    d.repere("Atelier", centre, -16.441)
    d.repere("Vestiaire", centre, -5.483)
    # Trois panneaux laissent la trémie ouverte en regard de la baie médiane.
    panneaux = [
        (a, bord, NORD, DEPART),
        (a, bord, ARRIVEE, SUD),
        (ESC + 1.022, bord, DEPART, ARRIVEE),
        (a, ESC - 1.024, DEPART, ARRIVEE),
    ]
    for x0, x1, z0, z1 in panneaux:
        x = (x0 + x1) * 0.5
        z = (z0 + z1) * 0.5
        d.piece(x, z, x1 - x0, z1 - z0, y=ETAGE)
        m.bloc((x, ETAGE - 0.183, z), (x1 - x0, 0.296, z1 - z0), BOIS_NOIR, BOIS)
        pavage(
            m,
            x,
            z,
            x1 - x0,
            z1 - z0,
            (CHENE, "8b603c", "976b44"),
            y=ETAGE,
            module=(0.235, 2.677),
            joint=0.004,
            mat=BOIS,
        )
    pavage(
        m,
        centre,
        (SUD + NORD) * 0.5,
        largeur,
        SUD - NORD,
        ("97826b", "918472", "8e7768"),
        module=(0.88, 0.762),
        mat=GRÈS,
    )
    for xx, p, w, dep in [
        (centre, SUD + 0.157, largeur, 0.314),
        (centre, NORD - 0.157, largeur, 0.314),
        (a - 0.157, (NORD + SUD) * 0.5, 0.314, SUD - NORD),
    ]:
        m.bloc((xx, 9.169, p), (w, 18.338, dep), PLATRE, CHAUX)
        d.bloc((xx, 9.169, p), (w, 18.338, dep))
    d.bloc((centre, 18.274, (NORD + SUD) * 0.5), (largeur, 0.272, SUD - NORD), plan=False)
    m.bloc((centre, 18.223, (NORD + SUD) * 0.5), (largeur, 0.238, SUD - NORD), NOYER, BOIS)
    for x in (-19.441, -17.176, -14.722, -12.411):
        m.bloc((x, 17.893, (NORD + SUD) * 0.5), (0.311, 0.571, SUD - NORD), BOIS_NOIR, BOIS)
    for z in (-14.416, -8.664, -4.393, 2.637, 8.677, 12.493, 16.393, 20.182):
        p = z - Z0
        for y in (17.272, ETAGE - 0.491):
            x0 = ESC + 1.14 if y < ETAGE and DEPART - 0.183 < p < ARRIVEE + 0.183 else a
            m.bloc(((bord + x0) * 0.5, y, p), (bord - x0, 0.317, 0.289), NOYER, BOIS)
        for xx in (a + 0.171, bord - 0.171):
            if xx > centre and abs(p - HUIS) < 1.715:
                continue
            m.taille_douce((xx, 8.766, p), (0.33, 17.572, 0.328), NOYER, BOIS)
            for y in (17.258, ETAGE - 0.494):
                if y < ETAGE and xx < centre and DEPART - 0.7 < p < ARRIVEE + 0.77:
                    continue
                m.poutre((xx, y - 1.146, p), (xx + (1.219 if xx < centre else -1.219), y, p), 0.149, BRUN)
    with b.repere(bord, 0, HUIS, pi * 0.5):
        encadrement(b, 2.451, 2.818)
    with b.repere(-14.998, 0, SUD - 0.065, pi):
        porte(b, 0, 0.009, 0.0, 0.577)
        for s in (-1, 1):
            b.disque(0.156 * s, 1.396, 0.192, 0.086, FER_NOIR, FER, 10, 0.046)
            b.boule((0.156 * s, 1.393, 0.248), (0.041, 0.045, 0.065), OR, LAITON, 9, 5)
            cercle(b, (0.156 * s, 1.287, 0.284), 0.108, 0.019, BRONZE, LAITON, 20)
    with b.repere(bord, 0, 0, pi * 0.5):
        for u, v in [(HUIS + 1.341, SUD), (NORD, HUIS - 1.341)]:
            onze(b, (u + v) * 0.5, 0, v - u, haut=1.179)
    with b.repere(a, 0.0, 0.0, -pi * 0.5):
        onze(b, -(NORD + SUD) * 0.5, 0.005, SUD - NORD, haut=0.739)
    for j, t in enumerate((-11.379, -6.301, -1.072, 5.572, 10.557, 14.457, 18.369)):
        d.serie("BasLogis", (a, 0, t - Z0), -pi * 0.5, vitrail, 0, 0.743, 0.031, 2.427, 3.257, clair=True)
        d.lumiere((a + 1.211, 2.347, t - Z0), "ffd89b", 5.71, 1.306)
    for j, t in enumerate((-11.531, -6.499, -1.029, 5.651, 10.626, 14.451, 18.171)):
        d.serie(
            "HautLogis",
            (a, 0, t - Z0),
            -pi * 0.5,
            vitrail,
            0,
            6.352,
            0.011,
            2.116,
            8.528,
            n=2,
            clair=True,
            ton="bcd8e4",
        )
        d.lumiere((a + 1.717, 8.32, t - Z0), "fff1cb", 7.286, 2.066)
    with e.repere(-14.405, 15.284, SUD - 0.011, pi):
        rose(e, 0, 0, 0, 3.081, 20)
    for x in (-18.122, -13.646):
        d.serie("NordLogis", (x, 0, NORD), 0, vitrail, 0, 5.243, 0.059, 2.652, 8.265, n=3, clair=True)
    for i, z in enumerate((-33.627, -25.118, -17.407, -9.491, -4.157)):
        x = -14.282 if z > -22.0 else centre
        d.serie("PetiteRoue", (x, 0, z), 0, lampion, 0, 2.76, 0, 0.497, 4.32)
        d.lumiere((x, 3.071, z), "ffcf81", 6.577, 2.377, 1.71)
        d.serie("RoueLogis", (x, 0, z), 0, lampion, 0, 10.619, 0, 0.711, 17.827)
        d.lumiere((x, 9.561, z), "ffdc98", 8.747, 2.491, 1.61)
    d.lumiere((-15.21, 11.861, -4.169), "8cc9f2", 11.835, 6.212)
    escalier(d)


def cloison(d, x, z, largeur, h, *, y=0.0, face=False):
    m = d.lot("Cloisons", "Aile ouest")
    taille = (0.191, h, largeur) if face else (largeur, h, 0.191)
    d.bloc((x, y + 0.5 * h, z), taille)
    with m.repere(x, y, z, pi * 0.5 if face else 0):
        m.bloc((0, h / 2.0, 0), (largeur, h, 0.191), PLATRE, CHAUX)
        for s in (-1, 1):
            with m.repere(0, 0, s * 0.089, pi if s < 0 else 0):
                onze(m, 0, 0, largeur, haut=1.09)
                m.bloc((0, h - 0.134, 0.043), (largeur, 0.231, 0.135), BRUN, BOIS)
            m.bloc((s * (largeur * 0.5 - 0.064), h * 0.5, 0), (0.143, h, 0.234), NOYER, BOIS)


def place(d, m, x, z, y, w, prof, h, a=0.0):
    if abs(sin(a)) > 0.712:
        w, prof = prof, w
    d.bloc((x, y + h * 0.5, z), (w, h, prof))
    return m.repere(x, y, z, a)


def rez(d):
    b = d.lot("Accueil", "Mobilier")
    v = d.lot("Etude", "Ornements")
    for x in (-18.418, -13.629):
        with place(d, b, x, NORD + 0.465, 0, 3.37, 0.527, 3.273):
            etagere(b, 3.312, 3.151, rayons=7, stock="mixte" if x > -16 else "livres")
    for x, angle in [(-18.21, -0.073), (-13.438, 0.101)]:
        with place(d, b, x, -27.662, 0.0, 4.163, 1.363, 0.849, pi * 0.5):
            pietement(b, 4.078, 1.273, 0.807, CHENE)
            m = b
            m.bloc((0, 0.827, 0), (3.991, 0.028, 0.529), LIN, ÉTOFFE)
            for i in range(-2, 3):
                with m.repere(0.689 * i, 0.845, (-1) ** i * 0.334, angle * i):
                    if i == 0:
                        bouquet(m, 0, 0, 0, 0.31, n=7)
                    elif i == -1:
                        chandelier(m, 0, 0, 0, 0.513, 3)
                    else:
                        parchemin(m, 0, 0, 0, 0.379, 0.258, ouvert=i != 2, teinte=LAINES[i % 5])
        for i in (-1, 0, 1):
            for s in (-1, 1):
                u = x + s * (1.015 + 0.01 * i)
                a = -s * pi * 0.5
                v0 = -27.673 + i * 1.319
                d.bloc((u, 0.517, v0), (0.487, 1.035, 0.498))
                d.serie("Chaise", (u, 0, v0), a + i * angle * 0.687, chaise, False)
    with place(d, b, -11.872, -15.217, 0, 2.471, 0.515, 2.747, pi * 0.5):
        etagere(b, 2.476, 2.691, stock="mixte")
    with place(d, b, -13.724, -16.943, 0, 3.44, 1.119, 0.824, pi * 0.5):
        pietement(b, 3.325, 1.065, 0.824, BRUN)
        for i in range(8):
            x = 0.242 * i - 0.22
            with b.repere(x, 0.932, 0.024, a=i * 0.073):
                b.fut((0, 0, -0.209), (0.0, 0, 0.209), 0.107, 0.107, b.r.choice(LAINES), ÉTOFFE, 12)
                for j in (-1, 1):
                    cercle(b, (0.0, 0.0, 0.217 * j), 0.079, 0.016, LIN, ÉTOFFE, 12)
        with b.repere(-0.811, 0.832, -0.017, 0.141):
            parchemin(b, 0, 0, 0, 0.463, 0.337)
        chandelier(b, -1.343, 0.832, 0.234, 0.483)
    for x, y, z in [(-15.46, 0.0, -16.366), (-15.453, 0.0, -18.005), (-18.462, 0.0, -6.186)]:
        with place(d, b, x, z, y, 0.544, 0.514, 1.14, pi):
            chaise(b, True)
    with place(d, b, -19.428, -4.162, 0, 3.227, 0.899, 0.806, -pi * 0.5):
        pietement(b, 3.194, 0.879, 0.796, BRUN)
        bouquet(b, 0.843, 0.796, 0.015, 0.569, n=11)
        chandelier(b, -1.064, 0.796, 0, 0.711)
        with b.repere(-0.113, 0.796, 0.019, 0.193):
            parchemin(b, 0, 0, 0, 0.489, 0.38)
    for s in range(3):
        with place(d, b, -11.543, -4.09 - s * 2.166, 0, 1.818, 0.621, 0.74, pi * 0.5):
            coffre(b, 1.779, 0.751, 0.589, NOYER if s % 2 == 0 else CHENE)
    carpette(v, -15.512, 0.002, -7.883, 4.592, 6.644, "475d61", "b69459")
    # Patères et trois manteaux sur le mur du retour, hors de la zone de recul.
    with v.repere(-11.104, 0, -7.394, pi * 0.5):
        lame(v, (0, 1.636, 0.0), (5.617, 0.173, 0.16), BRUN)
        for i in range(12):
            x = 0.434 * (i - 5.5)
            rang(v, (x, 1.621, 0.016), (x, 1.73, 0.19), 0.022, BRONZE, LAITON, 7)
            if i in (0, 4, 7, 10):
                for j in range(7):
                    v.poutre(
                        (x + 0.036 * (j - 3), 1.706 - 0.048 * abs(j - 3), 0.17),
                        (x + 0.062 * (j - 3), 0.601 + 0.066 * sin(i + j), 0.209 + 0.033 * cos(j)),
                        0.082,
                        LAINES[i % 5],
                        ÉTOFFE,
                        0.058,
                    )
    # Les jouets sont laissés sur un tapis à côté de la salle d'étude.
    carpette(v, -15.98, 0.001, -31.534, 2.591, 1.982, "463f54", "c8a667")
    for j in range(12):
        with v.repere(-16.372 + ((j * 11) % 7) * 0.127, 0.037, -31.836 + ((j * 7) % 5) * 0.117, a=j * 0.43):
            v.taille_douce((0, 0.073, 0.0), (0.125, 0.151, 0.117), LAINES[j % 5], BOIS, coupe=0.012)
    with v.repere(-16.772, 0.034, -31.616):
        for s in (-1, 1):
            v.bloc((s * 0.197, 0.159, 0), (0.107, 0.318, 0.132), CHENE, BOIS)
        v.taille_douce((0, 0.354, 0), (0.611, 0.098, 0.147), BRUN)
        v.bloc((0, 0.55, 0), (0.13, 0.317, 0.139), CHENE, BOIS)
        v.fut((0, 0.694, 0), (0, 0.965, 0), 0.142, 0.014, LAINES[1], BOIS, 8)


def marqueterie(m, l, h, ciel, jour, pays, foret, *, clocher=True):
    """Petit paysage composé de filets en relief dans un cadre de noyer, face +z."""
    w = l / 2
    k = h / 2
    m.taille_douce((0, 0, 0.014), (l + 0.147, h + 0.142, 0.116), NOYER, BOIS, coupe=0.052)
    m.bloc((0, 0, 0.076), (l, h, 0.031), ciel, ÉTOFFE)
    for s in (-1, 1):
        m.bloc((w * s, 0, 0.113), (0.026, h, 0.044), OR, LAITON)
        m.bloc((0, k * s, 0.113), (l + 0.027, 0.026, 0.044), OR, LAITON)
        m.bloc((0, s * (k + 0.043), 0.086), (l + 0.107, 0.021, 0.051), CHENE, BOIS)
        for t in (-1, 1):
            m.disque(s * (w + 0.037), t * (k + 0.032), 0.099, 0.028, BRONZE, LAITON, 10, 0.041)
    m.disque(-0.29 * w, 0.183 * k, 0.102, 0.397 * k, jour, ÉTOFFE, 32, 0.012)
    for r in (0.429, 0.489):
        cercle(m, (-0.29 * w, 0.183 * k, 0.116), r * k, 0.005, OR, LAITON, 38)
    for i in range(3):
        q = (-0.172 * i + 0.549) * w
        m.bloc((q, k * (0.709 - i * 0.119), 0.107), (0.381 * w, 0.011, 0.014), jour, ÉTOFFE)
    for j in range(3):
        z = 0.121 + j * 0.008
        top = lambda x: (
            x,
            k * (-0.099 - 0.239 * j + 0.114 * sin(5 * x / w + 2 * j) + 0.121 * cos(8 * x / w - j)),
            z,
        )
        for i in range(52):
            x0 = l * (i / 52 - 0.5)
            x1 = l * ((i + 1) / 52 - 0.5)
            m.face([(x0, -k, z), (x1, -k, z), top(x1), top(x0)], (pays, melange(pays, 0.584), foret)[j], ÉTOFFE)
    for i in range(38):
        x = w * (0.944 - i * 0.051)
        b = 0.139 + 0.546 * abs(x / w) ** 3 + 0.17 * (0.58 + 0.42 * cos(i * 4.951))
        if clocher and 0.087 < x / w < 0.672:
            b *= 0.37
        m.face(
            [(x - 0.047 * w, -k, 0.147), (x + 0.046 * w, -k, 0.147), (x, (-1 + b) * k, 0.147)],
            melange(foret, 1.3 + 0.37 * sin(i * 3.1)),
            ÉTOFFE,
        )
    if clocher:
        for i in range(5):
            x = w * (0.152 + 0.09 * i)
            y = k * (0.589 if i == 2 else 0.156 - 0.081 * abs(2 - i))
            m.bloc(
                (x, (y - 0.531 * k) * 0.5, 0.161), (0.108 * w, y + 0.531 * k, 0.018), melange(foret, 0.82), BOIS
            )
            m.face([(x - 0.066 * w, y, 0.181), (x + 0.066 * w, y, 0.181), (x, y + 0.24 * k, 0.181)], OR, LAITON)
            for s in (-1, 1):
                m.bloc((x + s * 0.021 * w, y - 0.086 * k, 0.177), (0.012 * w, 0.069 * k, 0.012), jour, ÉTOFFE)
    else:
        for s in (-1, 1):
            m.face(
                [(s * 0.219 * w, -k, 0.166), (s * 0.095 * w, -k, 0.166), (0, -0.256 * k, 0.166)], jour, ÉTOFFE
            )


def chambres(d):
    m = d.lot("Linge", "Aile ouest")
    e = d.lot("Pupitres", "Aile ouest")
    y = ETAGE
    cloison_x = -13.889
    # Les petits dortoirs et la chambre d'accueil donnent sur la galerie.
    separations = (-26.194, -15.415, -9.873)
    c = (OUEST + cloison_x) * 0.5
    # La chambre centrale contourne la trémie. Garder libre toute la hauteur des marches.
    retour_x = ESC + 1.282
    retour_z = DEPART - 0.239
    for z in (separations[0], separations[2]):
        cloison(d, c, z, cloison_x - OUEST, 6.123, y=y)
    cloison(d, (retour_x + OUEST) * 0.5, retour_z, retour_x - OUEST, 6.123, y=y)
    cloison(d, retour_x, (retour_z + separations[1]) * 0.5, separations[1] - retour_z, 6.123, y=y, face=True)
    cloison(d, (retour_x + cloison_x) * 0.5, separations[1], cloison_x - retour_x, 6.123, y=y)
    with e.repere(-17.181, y + 2.644, separations[2] - 0.304, pi):
        tenture(e, 1.921, 2.427, "2e5056", branches=12)
    with e.repere(-15.666, y + 2.344, separations[1] + 0.117):
        marqueterie(e, 2.214, 1.156, "314c60", "fee7a6", "9f6b4c", "334740")
    # Entre le montant en 8,677 - Z0 et l'applique en -16,421.
    with e.repere(-11.036, y + 2.137, -14.941, pi * 0.5):
        marqueterie(e, 1.843, 1.299, "854a39", "ffdd8e", "ba7542", "463849", clocher=False)
    with e.repere(-17.969, y + 2.186, separations[2] + 0.116):
        marqueterie(e, 2.292, 1.066, "445355", "eedc9f", "aa855a", "254334", clocher=False)
    with e.repere(-18.432, y + 2.496, separations[0] - 0.131, pi):
        marqueterie(e, 2.842, 1.37, "566e7f", "c5ddd9", "688183", "2d514a", clocher=False)
    with place(d, e, -15.588, separations[1] + 0.497, y, 1.813, 0.723, 0.829):
        pietement(e, 1.781, 0.705, 0.806, BRUN)
        bouquet(e, -0.423, 0.806, 0, 0.604, petales=("a65c68", "bc6438", "f1d290"))
        cierge(e, 0.466, 0.812, 0.114, 0.397, 0.056)
        cierge(e, 0.279, 0.812, -0.114, 0.226, 0.059)
    for i, (u, v, x) in enumerate(
        [
            (NORD, separations[0], -31.25),
            (separations[0], separations[1], -20.456),
            (separations[2], SUD, -4.978),
        ]
    ):
        for a, b in [(u, x - 0.934), (x + 0.934, v)]:
            cloison(d, cloison_x, (a + b) * 0.5, b - a, 6.123, y=y, face=True)
        for s in (-1, 1):
            with m.repere(cloison_x + s * 0.091, y, x, -s * pi * 0.5):
                encadrement(m, 1.788, 2.369)
        m.bloc((cloison_x, y + 4.275, x), (0.187, 3.686, 1.887), PLATRE, CHAUX)
        d.bloc((cloison_x, y + 4.275, x), (0.191, 3.686, 1.868), plan=False)
        with m.repere(cloison_x + 0.101, y, x, -pi * 0.5):
            m.taille_douce((0, 2.882, 0.021), (0.957, 0.387, 0.148), NOYER, BOIS)
            for k in range(i + 1):
                losange(m, (k - i / 2.0) * 0.239, 2.89, 0.114, 0.081, 0.164, OR, LAITON, 0.029)
        d.repere(["Chambre des pins", "Chambre des roses", "Chambre d’hôte"][i], -16.432, x, y)
        d.lumiere((-16.385, y + 2.771, x), "ffe8c7", 5.92, 1.78)
        carpette(
            e,
            -16.111 if i == 1 else -16.344,
            y + 0.004,
            x,
            2.492,
            3.154,
            ("4b5e5c", "904246", "41566b")[i],
            "d39e52",
        )
        with e.repere(
            -17.224, y + 2.623, (u if i < 2 else v) + (0.298 if i < 2 else -0.313), pi if i == 2 else 0
        ):
            if i == 2:
                tenture(e, 1.446, 1.684, "293758", branches=12)
            else:
                tenture(e, 2.076, 2.673, ("234344", "813137")[i], branches=8 if not i else 6)
        if i < 2:
            for j in range(2 if i else 4):
                z = (u + 1.23, u + 3.028, v - 3.201, v - 1.234)[j]
                with place(d, m, -18.844, z, y, 1.236, 2.203, 1.092, -pi * 0.5):
                    lit(m, 1.206, 2.177, LAINES[(i * 3 + j // 2) % len(LAINES)], bois=CHENE if i == 0 else NOYER)
                with place(d, m, -17.321, z, y, 1.01, 0.57, 0.53, -pi * 0.5):
                    coffre(m, 0.996, 0.539, 0.525, CHENE if j % 2 == 0 else BRUN)
            for j, z in enumerate((v - 1.487, u + 1.672)):
                with place(d, e, -14.442, z, y, 1.981, 0.541, 2.157, pi * 0.5):
                    etagere(e, 1.965, 2.135, rayons=4, stock="livres" if i == j else "officine")
            if i:
                with place(d, e, -16.025, -16.043, y, 1.981, 0.747, 0.831):
                    pietement(e, 1.951, 0.733, 0.813)
                    bouquet(e, -0.57, 0.82, 0, 0.397, petales=("f0c792", "b34544", "e5877f"))
                    parchemin(e, 0.236, 0.818, 0, 0.489, 0.38)
                    cierge(e, 0.671, 0.818, 0.086, 0.328, 0.063)
                with e.repere(retour_x + 0.286, y + 2.169, -18.865, -pi * 0.5):
                    tenture(e, 1.687, 1.897, "823535", branches=6)
            else:
                with place(d, e, -19.821, x, y, 0.834, 0.541, 0.707, -pi * 0.5):
                    pietement(e, 0.826, 0.537, 0.699)
                    chandelier(e, 0, 0.699, 0, 0.496)
        else:
            with place(d, m, -18.795, -7.994, y, 1.848, 2.179, 1.188, -pi * 0.5):
                lit(m, 1.82, 2.134, "2f4861")
            with place(d, e, -16.877, -8.094, y, 1.498, 0.616, 0.712, -pi * 0.5):
                coffre(e, 1.497, 0.667, 0.632, BRUN)
            with place(d, e, -18.969, -2.047, y, 2.393, 0.856, 0.82, pi):
                pietement(e, 2.343, 0.841, 0.811, CHENE)
                chandelier(e, -0.794, 0.811, 0.02, 0.518)
                parchemin(e, 0, 0.818, 0.0, 0.411, 0.321)
                vase(e, 0.741, 0.81, 0, 0.317, "52988a", anse=True)
            with place(d, e, -19.011, -2.966, y, 0.474, 0.522, 1.1, pi):
                chaise(e, True)
            with place(d, e, -14.455, -7.938, y, 2.419, 0.533, 2.828, pi * 0.5):
                etagere(e, 2.319, 2.741, stock="mixte")
            with place(d, e, -19.673, -4.792, y, 0.806, 0.749, 0.763):
                pietement(e, 0.826, 0.761, 0.759, BRUN)
                bouquet(e, 0, 0.761, 0, 0.429, petales=("a65c68", "f8e9ae", "b84965"))
    for j in range(6):
        with e.repere(-12.069, y, -34.174 + 6.001 * j):
            carpette(e, 0, 0.001, 0, 1.268, 3.747, "653336", "c99759", centre=False)
    for j, t in enumerate((-33.42, -27.843, -22.184, -16.421, -10.93, -5.381)):
        with e.repere(-11.113, y, t, pi * 0.5):
            # Dessous tourné, rosace d'appui, flamme et plateau de cire.
            e.disque(0, 1.463, 0.107, 0.177, NOYER, BOIS, 14, 0.118)
            cercle(e, (0, 1.463, 0.173), 0.152, 0.018, BRONZE, LAITON, 16)
            lame(e, (0, 1.275, 0.139), (0.619, 0.056, 0.473), BRUN)
            e.poutre((0, 1.248, 0.323), (0, 0.989, 0.094), 0.071, CHENE)
            cierge(e, 0, 1.306, 0.226, 0.319, 0.051)
            cierge(e, 0.153, 1.306, 0.207, 0.19, 0.04)
        d.lumiere((-11.833, y + 1.792, t), "ffd180", 3.42, 1.757, 2.187)


def ouest(d):
    palier(d)
    rez(d)
    chambres(d)
    d.vue("accueil", (-12.461, 1.67, -34.049), (-17.251, 1.125, -26.886), 64)
    d.vue("lin", (-16.272, 1.67, -17.953), (-13.826, 1.062, -16.946), 53)
    d.vue("jeux", (-15.27, 1.359, -30.302), (-16.583, 0.312, -31.447), 54, 1)
    d.vue("montee", (-17.805, 1.67, -23.656), (-19.218, 3.917, -14.681), 67)
    d.vue("palier", (-18.824, ETAGE + 1.67, -11.129), (-14.354, ETAGE + 2.036, -15.271), 72)
    d.vue("roses", (-15.413, ETAGE + 1.67, -18.792), (-18.352, ETAGE + 1.28, -24.679), 71)
    d.vue("pins", (-16.112, ETAGE + 1.67, -34.239), (-18.671, ETAGE + 1.38, -31.146), 65)
    d.vue("hote", (-15.316, ETAGE + 1.67, -4.281), (-18.574, ETAGE + 0.985, -7.385), 67)
    d.vue("ecritoire", (-17.294, ETAGE + 1.67, -3.695), (-18.962, ETAGE + 1.18, -2.098), 55)
    d.vue("jardin", (-14.352, 1.67, -9.984), (-15.314, 1.941, -1.207), 61)


def construire(_cle):
    d = Interieur(
        1003,
        "Église du district est 7",
        "Parvis des trois rosaces",
        (3832.0, 3825.32),
        ambiance="vitrail",
        recul=3.246,
    )
    d.plan.update(court="Église", regard=0.124, superpose=True, largeur_entree=2.845, largeur_sortie=2.715)
    d.plan["porche"] = 49.2
    d.traverse(
        "Cour de l’église",
        "Réfectoire",
        (3846.998, 3824.489),
        (3846.347, 3822.919),
        (0, 1),
        recul=2.257,
        dedans=1.623,
        largeur=1.473,
    )
    d.issue(
        "Vestibule du réfectoire",
        (3843.264, 3803.145),
        (1, 0),
        (10.47, 0, AILE),
        (1, 0),
        recul=1.945,
        largeur=1.016,
        portee=2.544,
    )
    d.issue(
        "Jardin de l’église",
        (3817.002, 3824.562),
        (0, 1),
        (-14.998, 0, SUD),
        (0, 1),
        recul=2.49,
        largeur=1.82,
        portee=3.37,
    )
    nef(d)
    autel(d)
    ouest(d)
    d.vue("battants", (0, 1.67, -2.262), (0, 5.317, -32.377), 62)
    d.vue("travees", (3.058, 1.67, -20.806), (-3.591, 5.293, -36.157), 69)
    d.vue("autel", (-0.467, 1.67, -38.206), (0.434, 3.713, -47.234), 65)
    d.vue("cire", (2.892, 2.002, -43.274), (1.251, 1.823, -45.583), 52)
    d.vue("rose", (3.216, 1.67, -33.134), (0.117, 11.233, -0.034), 64)
    d.vue("livre", (-0.628, 2.003, -44.12), (-0.116, 1.493, -45.568), 40)
    d.vue("passage", (5.588, 1.67, -21.585), (10.418, 1.454, AILE), 55)
    d.vue("coursive", (-8.468, 1.67, -4.317), (-9.821, 3.361, -31.144), 73)
    d.vue("flanc", (-0.058, 1.67, -14.58), (-10.723, 6.816, -17.207), 76)
    d.vue("entree", (0.0, 1.67, -4.421), (0.01, 2.447, -0.014), 69)
    return d
