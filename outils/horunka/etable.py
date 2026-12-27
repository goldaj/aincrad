"""Les gerbes, le treuil et les loges extérieures de la petite étable."""

from math import sin, cos, tau, pi, ceil
import random

from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    rotation,
    melange,
    BOIS,
    GRAVURE,
    PLEIN,
    LAITON,
    TERRE,
    CHAUME,
)
from instances import Serie
from toits import versant, faitage
from fontaine import volute

CHENE = "ab6f3b"
RONDIN = "775036"
NOYER = "4d3224"
OMBRE = "321d16"
SUIE = "3b3532"
POT = "ae6b49"
SANGLE = "412b27"
OSIER = "d49b56"
CORDE = "d0a063"
CUIR = "813924"
FER = "695346"
OR = "db924a"
FANES = ("d39c55", "edba63", "bc8849", "d9a14a", "e3ba71")


def roue(m, q, axe, droit, rayon, epaisseur, rng):
    # Douze rayons à section chanfreinée, jante en six secteurs et bandage riveté.
    def cercle(a, r=rayon):
        return q + r * (Y * cos(a) + droit * sin(a))

    for j in range(12):
        t = tau * j / 12 + 0.125
        m.poutre(cercle(t, rayon * 0.183), cercle(t, rayon * 0.944), 0.054, CHENE, BOIS, 0.069)
    for k in range(6):
        ton = rng.choice(["ae7147", "995935", "b77945", "c49263"])
        for j in range(8):
            a, b = [tau * (k * 8 + j + t) / 48 for t in (0, 1)]
            for r, s, h, typ, c in [(0.837, 1.0, 0.51, BOIS, ton), (0.986, 1.027, 0.567, LAITON, FER)]:
                p = [cercle(a, rayon * r), cercle(b, rayon * r), cercle(b, rayon * s), cercle(a, rayon * s)]
                d = h * epaisseur * axe
                for sens in (-1, 1):
                    m.face(
                        [(i + d * sens) for i in p],
                        c,
                        typ,
                        [
                            (j * 0.034, 0.04),
                            ((j + 1) * 0.034, 0.04),
                            ((j + 1) * 0.034, 0.107),
                            (j * 0.034, 0.107),
                        ],
                    )
                for l0, l1 in [(0, 1), (2, 3)]:
                    m.face([p[l0] - d, p[l1] - d, p[l1] + d, p[l0] + d], melange(c, 0.789), typ)
        for t in (0.086, 0.914):
            p = cercle((k + t) * tau / 6, 0.93 * rayon)
            m.fut(p + axe * 0.046, p + axe * 0.073, 0.018, 0.019, SUIE, LAITON, 8)
    for x, y, r, s, c, mat in [
        (-0.139, 0.119, 0.149, 0.124, RONDIN, BOIS),
        (0.094, 0.144, 0.123, 0.119, FER, LAITON),
        (0.139, 0.18, 0.086, 0.073, CHENE, GRAVURE),
        (0.172, 0.201, 0.066, 0.059, SUIE, LAITON),
    ]:
        m.fut(q + axe * x, q + axe * y, r, s, c, mat, 20)
    m.fut(q + axe * 0.199 - Y * 0.045, q + axe * 0.199 + Y * 0.099, 0.013, 0.008, OR, LAITON, n=9)


def lie(m, p, q, r=0.022):
    """Trois torons suivent le brin porteur pour les cordes exposées."""
    axe = (q - p).normalized()
    u = axe.cross(Z if abs(axe.z) < 0.87 else X).normalized()
    v = axe.cross(u)
    longueur = (q - p).length
    n = max(6, ceil(longueur / 0.022))
    for j in range(3):
        pts = []
        for i in range(n + 1):
            t = tau * (j / 3 + longueur * i / (n * 0.123))
            pts.append(p.lerp(q, i / n) + (u * cos(t) + v * sin(t)) * (r * 0.446))
        m.courbe(pts, r * 0.549, [CORDE, "bf8c50", "9b653b"][j], TERRE, 5)


def bottes(m, p, a, rng, dimensions=(1.03, 0.568, 0.569)):
    u, _, v = rotation(a)
    w, h, d = dimensions
    p = p + Y * h * 0.5
    m.taille_douce(p, (w, h, d), "fdcf81", CHAUME, rotation(a), 0, 0.072)
    for s in (-1, 1):
        for i in range(42):
            q = (
                p
                + v * s * 0.498 * d
                + u * rng.uniform(-0.478, 0.477) * w
                + Y * h * rng.uniform(-0.391, 0.395)
            )
            k = q + v * rng.uniform(-0.011, 0.023) + Y * rng.uniform(-0.051, 0.053)
            m.face([q + 0.006 * Y, k - u * 0.162, q - 0.005 * Y, q + u * 0.174], rng.choice(FANES))
        q = p + u * s * 0.279 * w
        courbe = []
        for j in range(25):
            t = tau * j / 24

            def pli(t):
                return abs(t) ** 0.27 * (1 if t > 0 else -1)

            courbe.append(q + v * 0.509 * d * pli(cos(t)) + Y * 0.52 * h * pli(sin(t)))
        m.courbe(courbe, 0.013, "76492d", TERRE, 6)
        lie(m, q + v * 0.518 * d - Y * 0.217 * h, q + v * 0.518 * d + Y * 0.297 * h, 0.012)
    m.obstacle(p, (w, h, d), a, "Etable-gerbe")


def meules(profil, mat, sol, depot):
    rng = random.Random("le long de l'étable")
    lot = Serie(depot, "Franges", "Gerbes", "paille")
    for k, (x, z) in enumerate(profil["meules"]):
        p = V((x, sol(x, z), z))
        m = Lot(f"Meule_{k}", p, groupe="Pâtures")
        rayon = rng.uniform(0.917, 1.09)
        echelle = rng.uniform(0.86, 1.135)
        profil_foin = [
            (-0.058, 1.23),
            (0.259, 1.198),
            (0.546, 1.149),
            (0.816, 1.112),
            (1.091, 1.016),
            (1.315, 0.895),
            (1.533, 0.719),
            (1.769, 0.478),
            (1.916, 0.311),
            (1.985, 0.106),
        ]
        for j, ((h, r), (y, s)) in enumerate(zip(profil_foin, profil_foin[1:])):
            u, v = h * Y * echelle, y * Y * echelle
            m.fut(u, v, rayon * r, rayon * s, "efb764", CHAUME, 32, False, 0.079)
            n = ceil(r * tau / 0.403)
            for i in range(n):
                e, _, t = rotation(tau * (i + rng.uniform(-0.13, 0.13)) / n)
                origine = v + e * (s * rayon + 0.014)
                chute = u + e * (r * rayon + 0.033) - origine
                normale = chute.normalized().cross(-t)
                lot.poser(
                    p + origine,
                    -t * rng.uniform(0.382, 0.555),
                    normale * 0.726,
                    chute * rng.uniform(0.815, 1.239),
                    "dfbe88",
                )
        m.fut(-0.029 * Y, Y * (2.12 * echelle), 0.067, 0.049, RONDIN, BOIS, 11)
        for h, r in [(0.52, 1.184), (1.113, 1.062), (1.713, 0.593)]:
            m.courbe(
                [
                    rotation(i * tau / 36)[0] * r * rayon
                    + Y * (h * echelle + 0.053 * sin(tau * i / 18 + k))
                    for i in range(37)
                ],
                0.028,
                "8c562c",
                TERRE,
                7,
            )
        m.obstacle(Y * 0.926, (1.18 * rayon, 1.88 * echelle))
        m.finir(mat)


def loges(m, a, b, rng):
    pas = 2 * a / 7
    for s in (-1, 1):
        for i in range(7):
            x = (i - 3) * pas
            if (i == 3 and s == 1) or i in (1, 5):
                continue
            c = V((x, 1.886, (b + 0.137) * s))
            m.taille_douce(c, (pas * 0.775, 1.753, 0.133), RONDIN, GRAVURE, k=2)
            m.bloc(c + Z * s * 0.087, (pas * 0.671, 1.567, 0.041), "2c1f17", PLEIN)
            for j in range(9):
                q = c + X * (j - 4) * pas * 0.0721
                m.taille_douce(
                    q - Y * 0.352 + Z * s * 0.121,
                    (pas * 0.07, 0.853, 0.098),
                    melange(CHENE, rng.uniform(0.627, 1.26)),
                    BOIS,
                    k=1,
                    coupe=0.008,
                )
                m.taille_douce(
                    q + Y * 0.438 + Z * s * 0.14, (0.061, 0.718, 0.066), RONDIN, BOIS, coupe=0.009
                )
            for h in (0.774, 0.096, -0.761):
                m.taille_douce(c + Y * h + Z * 0.218 * s, (pas * 0.784, 0.109, 0.114), CHENE, BOIS, k=0)
            m.poutre(
                c + X * 0.783 + Z * 0.216 * s - Y * 0.144,
                c - X * 0.782 + Z * 0.216 * s - Y * 0.726,
                0.115,
                NOYER,
            )
            for u in (-1, 1):
                for h in (-0.632, -0.08):
                    q = c + Y * h + X * 0.846 * u + Z * 0.227 * s
                    m.bloc(q, (0.347, 0.059, 0.048), FER, LAITON)
                    m.fut(q + Z * s * 0.026, q + Z * s * 0.064, 0.019, 0.016, OR, LAITON, 8)
        # Reprise d'effort des pans et clous forgés dans les croix de refend.
        for j in range(4):
            q = V((a * s, 1.93, b * (j - 1.5) * 0.5))
            m.bloc(q + X * s * 0.094, (0.154, 2.184, 1.825), RONDIN, BOIS)
            for i in range(7):
                m.taille_douce(
                    q + X * s * 0.179 + Z * (i - 3) * 0.249,
                    (0.098, 2.056, 0.232),
                    melange(CHENE, rng.uniform(0.69, 1.04)),
                    BOIS,
                    coupe=0.012,
                )
            for v in (-1, 1):
                m.poutre(
                    q - X * 0.0 + X * 0.247 * s + Z * 0.815 + Y * 0.966 * v,
                    q + X * 0.247 * s - Z * 0.815 - Y * 0.966 * v,
                    0.153,
                    NOYER,
                )
            c = q + X * 0.338 * s
            m.fut(c, c + X * s * 0.035, 0.123, 0.107, SUIE, LAITON, 12)
            m.fut(c + 0.033 * X * s, c + 0.051 * X * s, 0.052, 0.045, OR, LAITON, 10)


def treuil(m, p):
    # Le treuil laisse un passage libre de plus de trois mètres.
    m.taille_douce(p + Z * 0.624, (0.214, 0.239, 2.184), CHENE, BOIS, k=2)
    for z in (0.13, 0.289, 1.142, 1.585):
        m.taille_douce(p + Z * z, (0.253, 0.269, 0.084), SUIE, LAITON, k=2)
    m.poutre(p - Y * 0.62, p + Z * 0.617, 0.143, NOYER)
    centre = p - Y * 0.34 + Z * 1.386
    for i in (-1, 1):
        m.bloc(centre + X * (i * 0.098) + Y * 0.099, (0.046, 0.511, 0.117), FER, LAITON)
        m.fut(centre + X * (i * 0.092), centre + X * (i * 0.153), 0.052, 0.049, SUIE, LAITON, 10)
    m.fut(centre - X * 0.071, centre + X * 0.071, 0.19, 0.19, RONDIN, BOIS, 24)
    a = centre + Z * 0.222
    ligne = [centre - Z * 0.221 - Y * 0.971, centre - Z * 0.222]
    for j in range(1, 17):
        angle = pi * j / 16
        ligne.append(centre + Y * 0.222 * sin(angle) - Z * 0.222 * cos(angle))
    m.courbe(ligne, 0.026, CORDE, TERRE, 10)
    q = a - Y * 1.47
    lie(m, a, q, 0.027)
    m.fut(q + Y * 0.025, q - Y * 0.104, 0.061, 0.041, FER, LAITON, 12)
    m.courbe(
        *volute(
            [
                q + Y * y + X * x
                for x, y in [
                    (0.0, -0.07),
                    (0.016, -0.171),
                    (0.089, -0.279),
                    (0.025, -0.352),
                    (-0.079, -0.34),
                    (-0.118, -0.271),
                    (-0.112, -0.183),
                ]
            ],
            [0.036, 0.031, 0.028, 0.03, 0.021, 0.017, 0.007],
        ),
        SUIE,
        LAITON,
        n=9,
    )
    q = centre - Z * 0.221 - Y * 0.971
    for j in range(4):
        m.courbe(
            [
                q + Z * 0.009 * j + X * 0.1 * cos(i * tau / 24) - Y * 0.228 * (1.0 - sin(i * tau / 24))
                for i in range(25)
            ],
            0.016,
            CORDE,
            TERRE,
            n=6,
        )


def fenil(m, b, rng, depot):
    sommet = 6.927
    c = Z * (b + 0.687)
    m.bloc(c + Y * 4.86 - Z * 1.516, (3.4, 2.326, 3.126), RONDIN, BOIS)
    m.face(
        [
            c - X * 1.749 + Y * 5.926 + Z * 0.089,
            c + X * 1.749 + Y * 5.926 + Z * 0.089,
            c + Y * sommet + Z * 0.089,
        ],
        CHENE,
        BOIS,
    )
    m.bloc(c + Y * 4.739 + Z * 0.089, (2.43, 1.944, 0.115), OMBRE, BOIS)
    m.taille_douce(c + Y * 3.794 + Z * 0.107, (3.874, 0.187, 0.812), NOYER, GRAVURE, k=0)
    for s in (-1, 1):
        p = c + X * 1.381 * s
        m.poutre(p + Y * 3.755 + Z * 0.312, p + Y * 3.132 - Z * 0.531, 0.132, CHENE)
        m.bloc(p + Y * 4.88 + Z * 0.115, (0.217, 2.185, 0.238), CHENE, BOIS)
        # Volets coulissants, un côté reste plus ouvert que l'autre.
        q = c + s * X * (0.967 if s > 0 else 1.274) + Y * 4.763 + Z * 0.289
        for i in range(5):
            m.taille_douce(
                q + X * (i - 2) * 0.184,
                (0.176, 1.739, 0.091),
                rng.choice(["6d4724", "bc713c", "995538"]),
                BOIS,
                coupe=0.012,
            )
        for h in (-0.644, 0.638):
            m.taille_douce(q + Y * h + Z * 0.051, (0.936, 0.143, 0.082), OSIER, BOIS, k=0)
        m.poutre(
            q - X * 0.366 * s - Y * 0.614 + Z * 0.063,
            q + X * 0.366 * s + Y * 0.603 + Z * 0.063,
            0.116,
            CHENE,
        )
        m.bloc(q + Y * 0.912, (0.147, 0.169, 0.093), FER, LAITON)
        m.poutre(c + X * 1.948 * s + Y * 5.706 + Z * 0.329, c + Y * 6.911 + Z * 0.329, 0.187, NOYER)
        m.poutre(c + X * 1.911 * s + Y * 5.606 + Z * 0.383, c + Y * 6.778 + Z * 0.383, 0.059, OSIER)
    for i in (-1, 1):
        m.taille_douce(
            c + Y * (5.91 + i * 0.104) + Z * 0.144,
            (4.041, 0.124, 0.173),
            NOYER if i < 0 else CHENE,
            BOIS,
            k=0,
        )
    for j in range(3):
        q = c + X * (j - 1) * 0.471 + Y * 4.117 + Z * 0.102
        m.taille_douce(q, (0.464, 0.477, 0.351), "f5cd70", CHAUME, k=0, coupe=0.072)
        for i in range(34):
            a = q + X * rng.uniform(-0.22, 0.22) + Y * rng.uniform(0.032, 0.19) + Z * 0.148
            m.face(
                [
                    a - X * 0.011,
                    a + X * 0.01,
                    a + Y * rng.uniform(0.053, 0.21) + X * rng.uniform(-0.121, 0.091) + Z * 0.225,
                ],
                rng.choice(FANES),
            )
    for j in range(52):
        a = c + X * rng.uniform(-0.807, 0.528) + Y * 3.934 + Z * rng.uniform(0.459, 0.543)
        m.face(
            [
                a - X * 0.011,
                a + X * 0.015,
                a + Y * rng.uniform(-0.261, -0.097) + X * rng.uniform(-0.18, 0.167) + Z * 0.079,
            ],
            rng.choice(FANES),
        )
    treuil(m, c + Y * 6.005 + Z * 0.263)

    def serie(n, famille="toit"):
        return Serie(depot, n, "Fenil", famille, m.centre, m.angle)

    pans = serie("Botte")
    franges = serie("Franges")
    crete = serie("Faitiere", "crete")
    for s in (-1, 1):
        v = c - Z * 1.632
        p = v + Y * sommet
        q = v + X * s * 1.956 + Y * 5.772
        m.face([p - Z * 2.087, p + Z * 2.087, q + Z * 2.087, q - Z * 2.087][::s], "e5af57", CHAUME)
        versant(pans, franges, p, q, -s * Z, 2.097, 2.097, CHAUME, "f3bf70", rng)
    faitage(crete, p - Z * 2.12 + Y * 0.075, p + Z * 2.131 + Y * 0.075, Y, 0.191, "864330", rng)


def harnais(m, p):
    m.fut(p - 0.157 * Z, p + 0.174 * Z, 0.047, 0.044, RONDIN, BOIS, 10)
    for k in range(2):
        pts = [
            p
            + Y * (0.421 * sin(i * tau / 36) - 0.36)
            + X * (0.224 * cos(i * tau / 36) * (1.0 + 0.204 * sin(i * tau / 36)))
            + Z * (0.075 - 0.064 * k)
            for i in range(37)
        ]
        m.courbe(pts, 0.043 if k == 0 else 0.03, CUIR if k == 0 else SANGLE, GRAVURE, 9)
        for s in (-1, 1):
            q = p + X * (0.207 * s) - Y * 0.482 + Z * 0.146
            m.taille_douce(q, (0.146, 0.146, 0.039), OR, LAITON, k=2, coupe=0.026)
            m.taille_douce(q + 0.014 * Z, (0.087, 0.097, 0.024), SANGLE, GRAVURE, k=2, coupe=0.021)
            if k == 0:
                m.courbe(
                    *volute(
                        [q, q - 0.347 * Y, q - Y * 0.605 + X * 0.112 * s, q - Y * 0.951 + X * 0.254 * s],
                        [0.025, 0.027, 0.02, 0.026],
                    ),
                    SANGLE,
                    GRAVURE,
                    n=6,
                )


def etable(profil, materiaux, depot, sol):
    plan = next(b for b in profil["batis"] if b["type"] == "etable")
    x, z, w, d, a = plan["plan"]
    m = Lot("Atelier_Etable", (x, plan["sol"], z), a, "Menuiserie")
    b = d * 0.5 - plan.get("retrait", 0.68)
    rng = random.Random("gerbes et avoine")
    loges(m, w * 0.5 - 0.62, b, rng)
    fenil(m, b, rng, depot)
    for j in range(3):
        p = V((-3.061 - 0.988 * j, 0.0, b + 0.846))
        bottes(m, p, rng.uniform(-0.164, 0.163), rng, (0.988, 0.546, 0.592))
    bottes(m, V((-4.528, 0.571, b + 0.821)), 0.038, rng)
    bottes(m, V((-3.918, 0.0, b + 1.548)), -0.34, rng)
    harnais(m, V((-1.897, 2.333, b + 0.206)))
    for i in (-1, 1):
        p = X * (-6.961 + i * 1.743) + Z * (b + 2.436)
        m.taille_douce(p + Y * 0.629, (0.209, 1.3, 0.207), CHENE, BOIS, coupe=0.044)
        m.taille_douce(p + Y * 1.221, (0.23, 0.106, 0.23), SUIE, LAITON, coupe=0.028)
        m.fut(p + Y * 1.288, p + Y * 1.332, 0.115, 0.057, OSIER, GRAVURE, 8)
    p = X * (-6.961) + Z * (b + 2.436)
    m.taille_douce(p + Y * 1.067, (4.047, 0.139, 0.166), RONDIN, BOIS, k=0)
    for j in range(7):
        centre = p + X * (0.648 + j * 0.032) + Y * 1.063
        m.courbe(
            [centre + Y * 0.093 * cos(tau * i / 16) + Z * 0.098 * sin(tau * i / 16) for i in range(17)],
            0.015,
            CORDE,
            TERRE,
            6,
        )
    lie(m, p + X * 0.856 + Z * 0.078 + Y * 1.067, p + X * 0.873 + Z * 0.114 + Y * 0.328, 0.016)
    m.obstacle(p + Y * 0.614, (4.05, 1.285, 0.211), etiquette="Etable-attache")
    m.finir(materiaux)
    meules(profil, materiaux, sol, depot)
