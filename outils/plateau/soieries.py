"""Soieries de la Cité. Les mêmes lisières suivent le voile, le rouleau et la chaîne."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, ÉTOFFE, FER, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import cercle, tour


SOIES = (
    "83325b",
    "a44a68",
    "d78573",
    "e5b866",
    "20716e",
    "35618e",
    "695691",
    "778238",
    "7c2745",
    "c14f34",
    "577987",
    "e1b979",
)
FIL = "ebb866"
ECRU = "f4dfb6"


def laize(m, point, teinte, n=16, bords=14, *, galon=FIL):
    """Garder la bordure tissée dans la surface, y compris au retour d'un drap sur la table."""
    us = (
        [0.0, 0.019, 0.044, 0.057]
        + [0.057 + 0.886 * i / bords for i in range(1, bords)]
        + [0.943, 0.956, 0.981, 1.0]
    )
    for j in range(n):
        for i, (l, r) in enumerate(zip(us, us[1:])):
            u = min(i, len(us) - i - 2)
            ton = galon if u == 1 else ECRU if u == 2 else melange(teinte, 1.0 + 0.113 * cos(i * 1.41))
            m.face([point(l, j / n), point(r, j / n), point(r, (j + 1) / n), point(l, (j + 1) / n)], ton, ÉTOFFE)


def dais(m, ton, dist):
    """Lé remonté à chaque pointe, pendeloque en fil d’or au point bas."""

    def point(u, v):
        pli = sin(u * 3.457 * pi + v * 1.001)
        w = 0.32 + 0.539 * v
        return (u - 0.5) * w, -0.071 - 0.617 * sin(pi * v) + 0.048 * pli + 0.062 * (v - 0.5), dist * v

    laize(m, point, ton, 22, 10)
    m.fut((-0.524, 0, dist), (0.524, 0, dist), 0.031, 0.031, BRONZE, LAITON, 11)
    for k in (-1, 1):
        m.fut((k * 0.404, -0.131, dist), (k * 0.404, 0.403, dist), 0.019, 0.019, BRONZE, LAITON, 8)
        m.fut((k * 0.123, -0.164, 0), (k * 0.123, 0.014, 0), 0.014, 0.014, OR, LAITON, 7)
        x, y, z = point(0.5 + 0.498 * k, 0.503)
        tour(
            m,
            (x, y - 0.297, z),
            [(0, 0.054), (0.114, 0.022), (0.127, 0.045), (0.156, 0.021), (0.158, 0.008), (0.318, 0.008)],
            FIL,
            ÉTOFFE,
            10,
            boucher=True,
        )
        m.boule((x, y - 0.131, z), (0.047, 0.051, 0.047), OR, LAITON, 10, 5)


def cascade(m, mode):
    """Étoffe déroulée d’une tringle au sol puis reprise par une ceinture de cuivre."""
    ton = SOIES[mode % len(SOIES)]
    w = 0.988
    m.fut((-0.613, 2.733, -0.055), (0.613, 2.733, -0.055), 0.043, 0.043, BRONZE, LAITON, 11)
    for k in (-1, 1):
        m.boule((k * 0.563, 2.733, -0.055), (0.072, 0.084, 0.085), OR, LAITON, 9, 6)

    def point(u, v):
        t = 1 - v
        largeur = w * (1 - 0.661 * sin(pi * t) ** 6 + 0.046 * cos(v * pi * 2.731))
        x = largeur * (u - 0.5) + 0.113 * sin(pi * v) * (mode % 2 * 2 - 1)
        y = 0.102 + v * 2.675 + 0.036 * cos(u * 5 * pi) * (1 - v)
        z = (
            0.019
            + (0.074 * sin(u * tau * 4 + 0.834 * v) + 0.026 * cos(8 * tau * u)) * (1 - 0.566 * sin(pi * t) ** 6)
            + 0.209 * t**13
        )
        return x, y, z

    laize(m, point, ton, 19, 30)
    for u in (0.044, 0.318, 0.655, 0.956):
        x, y, z = point(u, 1)
        with m.repere(x, 2.733, -0.041, -pi / 2):
            cercle(m, (0, 0, 0), 0.084, 0.014, OR, LAITON, 14)
    x, y, z = point(0.5, 0.501)
    tour(m, (x, y, 0), [(-0.107, 0.22), (-0.052, 0.191), (0.073, 0.193), (0.089, 0.22)], BRONZE, LAITON, 17)
    m.disque(x, y, 0.192, 0.123, OR, LAITON, 8, 0.042)
    m.disque(x, y, 0.212, 0.074, ton, ÉTOFFE, 4, 0.038)
    for i in range(19):
        x, y, z = point((i + 0.5) / 19, 0.006)
        m.fut((x, y, z), (x + 0.019 * sin(i), 0.021, z + 0.06), 0.012, 0.013, FIL, ÉTOFFE, 5)


def rouleau(m, ton, l, r):
    m.fut((0, 0, -0.5 * l), (0, 0, 0.5 * l), r, r, ton, ÉTOFFE, 19)
    for j in (-1, 1):
        z = 0.5 * j * l
        for rayon in (0.45, 0.61, 0.774, 0.91):
            cercle(m, (0, 0, z), r * rayon, 0.006, melange(ton, 1.52), ÉTOFFE, 17, pans=4)
        m.fut((0, 0, z), (0, 0, z + 0.031 * j), 0.32 * r, 0.32 * r, CHENE, BOIS, 14)
        m.fut((0, 0, z + 0.031 * j), (0, 0, z + 0.034 * j), 0.233 * r, 0.233 * r, NOYER, BOIS, 14)
        m.fut((0, 0, 0.289 * j * l), (0, 0, 0.349 * j * l), r + 0.004, r + 0.004, FIL, ÉTOFFE, 19)


def rayon(m, mode):
    for k in (-1, 1):
        m.taille_douce((k * 1.329, 1.216, 0), (0.108, 2.432, 1.063), NOYER, BOIS)
        for y in (0.16, 2.32):
            m.bloc((1.33 * k, y, 0.0), (0.14, 0.073, 1.093), BRONZE, LAITON)
    for j in range(5):
        h = 0.173 + j * 0.542
        m.taille_douce((0, h, 0), (2.768, 0.079, 1.146), CHENE, BOIS)
        m.bloc((0, h, 0.571), (2.651, 0.019, 0.016), FIL, LAITON)
        if j == 4:
            continue
        for i in range(6):
            with m.repere((i - 2.5) * 0.422, h + 0.24, 0.052 * cos(j * 2.68 + i)):
                rouleau(m, SOIES[(i + j * 3 + mode * 5) % len(SOIES)], 1.048 + 0.073 * sin(i * 3.457 + j), 0.187)
    for k in (-1, 1):
        m.boule((k * 1.323, 2.475, 0), (0.103, 0.109, 0.098), OR, LAITON, 10, 6)


def metier(m):
    """Deux ensouples, lisses alternées, pédales et étoffe rayée en cours."""
    for k in (-1, 1):
        x = 1.179 * k
        for z, h in ((-1.024, 1.333), (-0.311, 2.214), (0.317, 2.214), (1.021, 1.183)):
            m.taille_douce((x, h * 0.5, z), (0.153, h, 0.163), NOYER, BOIS)
            m.taille_douce((x, 0.21, z), (0.204, 0.304, 0.205), CHENE, BOIS)
            m.taille_douce((x, h - 0.1, z), (0.186, 0.079, 0.185), BRONZE, LAITON)
        for y in (0.16, 0.856):
            m.taille_douce((x, y, 0), (0.113, 0.143, 2.367), CHENE, BOIS)
        for y in (0.346, 2.093):
            m.taille_douce((x, y, 0), (0.15, 0.146, 1.069), CHENE, BOIS)
        for j in (-1, 1):
            m.poutre((x, 0.219, 1.067 * j), (x, 0.771, 0.312 * j), 0.082, NOYER, BOIS)
            m.boule((x, 2.237, 0.318 * j), (0.086, 0.096, 0.086), OR, LAITON, 10, 5)
    for z in (-0.309, 0.309):
        m.taille_douce((0, 2.11, z), (2.613, 0.117, 0.121), NOYER, BOIS)
        m.taille_douce((0, 0.166, z), (2.613, 0.098, 0.118), NOYER, BOIS)
    for j in (0, 1):
        y, z, ton = ((1.113, -1.017, ECRU), (1.013, 1.029, SOIES[4]))[j]
        m.fut((-1.343, y, z), (1.465, y, z), 0.059, 0.059, BRONZE, LAITON, 12)
        m.fut((-1.026, y, z), (1.026, y, z), 0.135, 0.135, ton, ÉTOFFE, 23)
        for k in (-1, 1):
            m.fut((1.016 * k, y, z), (1.107 * k, y, z), 0.217, 0.217, NOYER, BOIS, 23)
            m.fut((1.097 * k, y, z), (1.13 * k, y, z), 0.166, 0.152, BRONZE, LAITON, 23)
        with m.repere(1.342, y, z, -pi / 2):
            cercle(m, (0, 0, 0), 0.216, 0.024, BRONZE, LAITON, 21)
            for i in range(7):
                a = tau * i / 7
                m.poutre((0, 0, 0), (0.217 * cos(a), 0.217 * sin(a), 0), 0.025, CHENE, BOIS)
            m.fut((0.216, 0, 0), (0.216, 0, 0.219), 0.036, 0.04, CHENE, BOIS, 8)
    for k in (-1, 1):
        z = k * 0.161
        for j in (-1, 1):
            m.bloc((0, 1.191 + j * 0.443 + k * 0.147, z), (2.146, 0.053, 0.054), CHENE, BOIS)
            m.fut(
                (j * 1.04, 0.71 + k * 0.147, z),
                (j * 1.04, 1.646 + k * 0.147, z),
                0.017,
                0.017,
                BRONZE,
                LAITON,
                8,
            )
            m.poutre((j * 0.863, 1.617 + k * 0.147, z), (j * 0.863, 2.086, 0.309 * k), 0.019, ECRU, ÉTOFFE)
            m.poutre((j * 0.719, 0.745 + k * 0.147, z), (k * 0.308, 0.273 + k * 0.074, z), 0.016, ECRU, ÉTOFFE)
        a = (k * 0.308, 0.23, -0.464)
        c = (k * 0.308, 0.18 + k * 0.113, 1.392)
        m.poutre(a, c, 0.086, NOYER, BOIS, 0.158)
        m.bloc(c, (0.276, 0.091, 0.314), CHENE, BOIS)
    # Chaque fil repasse dans un œillet décalé à travers le peigne.
    for i in range(56):
        x = (i - 27.5) * 0.035
        k = 1 if i % 2 else -1
        z = k * 0.161
        y = 1.191 + k * 0.147
        teinte = (FIL, SOIES[3], ECRU, SOIES[4], SOIES[8], ECRU, SOIES[4])[(i // 4) % 7]
        m.fut((x, y - 0.45, z), (x, y + 0.45, z), 0.005, 0.005, ECRU, ÉTOFFE, 5)
        m.courbe([(x, 1.241, -1.024), (x, y, z), (x, 1.156, 0.519)], [0.009, 0.008, 0.01], teinte, ÉTOFFE, 6)
        m.poutre((x, 1.019, 0.479), (x, 1.453, 0.479), 0.007, BRONZE, LAITON)
    for y in (1.017, 1.469):
        m.taille_douce((0, y, 0.479), (2.227, 0.055, 0.081), NOYER, BOIS)
    for k in (-1, 1):
        m.poutre((k * 1.137, 2.088, 0.321), (k * 1.077, 1.016, 0.482), 0.052, CHENE, BOIS)

    def p(i, v):
        x = (i - 7) * 0.14
        if v < 0.4:
            return x, 1.156, 0.495 + 1.339 * v
        a = (v - 0.4) * pi
        return x, 1.013 + 0.143 * cos(a), 1.031 + 0.143 * sin(a)

    for i in range(14):
        teinte = (FIL, SOIES[3], ECRU, SOIES[4], SOIES[8], ECRU, SOIES[4])[i % 7]
        for j in range(10):
            m.face(
                [p(i, j * 0.1), p(i, (j + 1) * 0.1), p(i + 1, (j + 1) * 0.1), p(i + 1, j * 0.1)], teinte, ÉTOFFE
            )
    with m.repere(0.337, 1.154, 0.823, 0.151):
        m.taille_douce((0, 0.042, 0), (0.523, 0.073, 0.131), CHENE, BOIS, coupe=0.061)
        m.fut((-0.126, 0.101, 0), (0.126, 0.101, 0), 0.047, 0.047, SOIES[8], ÉTOFFE, 11)


def cerceau(m, ton):
    """Broderie tendue à plat avec son cercle de serrage et un motif en huit pétales."""
    m.couronne(0, 0.044, 0, 0.433, 0.041, ton, ÉTOFFE, 45)
    for r in (0.432, 0.447):
        cercle(m, (0, 0.053, 0), r, 0.013, CHENE, BOIS, 43, frontal=False)
    m.bloc((0.446, 0.057, 0), (0.061, 0.047, 0.124), BRONZE, LAITON)
    m.fut((0.454, 0.057, -0.123), (0.454, 0.057, 0.091), 0.012, 0.011, OR, LAITON, 7)
    for i in range(8):
        with m.repere(a=tau * i / 8):
            m.courbe(
                [
                    (0.087, 0.072, 0),
                    (0.216, 0.072, 0.062),
                    (0.349, 0.072, 0),
                    (0.216, 0.072, -0.062),
                    (0.087, 0.072, 0),
                ],
                0.014,
                FIL,
                ÉTOFFE,
                6,
            )
            m.boule((0.219, 0.071, 0.0), (0.068, 0.011, 0.029), ECRU, ÉTOFFE, 10, 5)
    cercle(m, (0, 0.072, 0), 0.077, 0.018, FIL, ÉTOFFE, 20, frontal=False)
    m.courbe(
        [
            (0.119, 0.081, 0.017),
            (0.204, 0.084, 0.093),
            (0.114, 0.077, 0.366),
            (0.321, 0.078, 0.515),
            (0.567, 0.024, 0.369),
        ],
        0.005,
        FIL,
        ÉTOFFE,
        5,
    )
    m.fut((0.457, 0.019, 0.287), (0.567, 0.024, 0.369), 0.001, 0.005, "abadb6", FER, 6)


def ciseaux(m):
    for k in (-1, 1):
        cercle(m, (-0.119, 0.022, 0.054 * k), 0.047, 0.01, OR, LAITON, 15, frontal=False)
        m.poutre((-0.084, 0.019, 0.044 * k), (0.206, 0.022, -0.048 * k), 0.013, "b1aea3", FER, 0.022)
    m.couronne(0, 0.027, 0, 0.021, 0.027, BRONZE, LAITON, 10)
