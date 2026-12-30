"""Trois ateliers au pied de la même transmission. Cotes dans le repère du moulin central."""

from math import sin, cos, pi, tau
from random import Random
from maillage import BOIS, PATE, GRÈS, LAITON, ÉMAIL, FER, ÉTOFFE, BLOC, FRUIT, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import tour, cercle
from tour_meuniere import POUTRE, AVOINE, FERS
from transmission_moulin import reduire, jante, cheville, BOULEAU, PIN

FARINE = "f0d7a4"
PULPE = "d4c393"
HUILE = "9da043"


def cuve(m, r, y, h, ton, *, n=28, contenu=None, bois=CHENE):
    """Cuve à douelles, paroi intérieure et tête de chaque lame visibles d'en haut."""
    m.couronne(0, y + 0.045, 0, r - 0.038, 0.09, POUTRE, BOIS, n)
    for j in range(n):
        with m.repere(a=tau * j / n):
            m.taille_douce(
                (0, y + h * 0.5, r - 0.039),
                (tau * (r - 0.04) / n - 0.006, h, 0.081),
                melange(bois, 0.947 + 0.156 * sin(j * 4.227)),
                BOIS,
                coupe=0.012,
            )
            for u in (0.12, 0.85):
                m.disque(0, y + h * u, r + 0.027, 0.026, OR, LAITON, 8, 0.014)
    for u in (0.12, 0.85):
        jante(m, r + 0.023, y + h * u, 0.033, 0.091, BRONZE, LAITON, n=n)
    if ton:
        jante(m, r + 0.015, y + h * 0.605, 0.021, 0.113, ton, ÉMAIL, n=n)
    if contenu:
        m.couronne(0, y + h * 0.81, 0, r - 0.073, 0.027, contenu, PATE, n)


def socle(m, r, h, ton):
    m.couronne(0, h * 0.22, 0, r * 0.78, h * 0.44, POUTRE, BOIS, 24)
    tour(
        m,
        (0, 0, 0),
        [
            (0, r * 0.819),
            (0.079, r * 0.874),
            (0.157, r * 0.874),
            (0.219, r * 0.756),
            (h - 0.158, r * 0.889),
            (h - 0.112, r * 0.976),
            (h - 0.026, r),
            (h, r * 0.987),
        ],
        "a79479",
        BLOC,
        38,
        boucher=True,
        nuance=0.117,
    )
    jante(m, r * 0.966, h - 0.127, 0.087, 0.074, BRONZE, LAITON)
    jante(m, r * 0.91, h - 0.214, 0.087, 0.079, ton, ÉMAIL)
    for j in range(12):
        with m.repere(a=tau * j / 12):
            m.taille_douce(
                (0, h * 0.477, r * 0.795),
                (0.151, h * 0.621, 0.154),
                melange(PIN, 1 + 0.126 * sin(j)),
                BOIS,
                coupe=0.023,
            )
            cheville(m, (0, h * 0.522, r * 0.876), OR, 0.032)


def pige(m, ton, r=0.673):
    # Peigne de fer au centre d'un collier de bois.
    m.couronne(0, 0, 0, r, 0.243, NOYER, BOIS, 28)
    jante(m, r + 0.027, 0, 0.074, 0.109, ton, ÉMAIL)
    for i in range(16):
        with m.repere(a=tau * i / 16):
            m.taille_douce((0, 0.011, r + 0.047), (0.118, 0.181, 0.189), BOULEAU, BOIS, coupe=0.017)
            m.couronne(0, 0.141, r - 0.107, 0.035, 0.041, BRONZE, LAITON, 9)


def pales(m, s, ton):
    for k in (-1, 1):
        m.poutre((0.19 * k, 0, 0), (0.968 * k, 0, 0), 0.161, NOYER)
        m.bloc((0.929 * k, -0.236, 0), (0.103, 0.513, 0.131), PIN, BOIS)
        m.bloc((0.813 * k, -0.476, 0), (0.365, 0.081, 0.162), BOULEAU, BOIS)
    m.couronne(0, 0, 0, 0.367, 0.258, ton, ÉMAIL, 22)
    jante(m, 0.381, 0, 0.061, 0.071, BRONZE, LAITON)
    reduire(m, s)


def bol_farines(m, s, ton):
    socle(m, 1.171, 0.568, ton)
    cuve(m, 1.167, 0.548, 0.426, ton, n=40, contenu=FARINE)
    for k in (-1, 1):
        u = k * 0.861
        m.bloc((u, 2.139, -0.912), (0.142, 2.397, 0.144), CHENE, BOIS)
        m.poutre((u, 2.981, -0.77), (0.427 * k, 2.377, -0.553), 0.093, NOYER)
    m.bloc((0, 2.991, -0.9129), (1.976, 0.144, 0.211), NOYER, BOIS)
    # Descente de farine et manchon de toile séparés du moyeu central.
    m.bloc((-0.673, 2.958, 0.221), (0.402, 1.391, 0.414), CHENE, BOIS)
    m.bloc((-0.673, 2.317, 0.221), (0.447, 0.146, 0.493), ton, ÉMAIL)
    tour(
        m,
        (-0.673, 2.301, 0.221),
        [
            (-0.684, 0.127),
            (-0.663, 0.151),
            (-0.594, 0.136),
            (-0.519, 0.129),
            (-0.374, 0.183),
            (-0.338, 0.172),
            (-0.139, 0.218),
            (-0.114, 0.227),
            (0.017, 0.218),
        ],
        AVOINE,
        ÉTOFFE,
        17,
        nuance=0.113,
    )
    for r, h in ((0.233, 2.215), (0.152, 1.649)):
        cercle(m, (-0.673, h, 0.221), r, 0.022, BRONZE, LAITON, 19, frontal=False)
    m.bloc((-0.721, 2.469, 0.534), (0.139, 0.102, 0.491), FERS, FER)
    m.boule((-0.721, 2.479, 0.786), (0.094, 0.094, 0.094), ton, ÉMAIL, 12, 6)
    reduire(m, s)


def meule(m, s):
    # Quartiers de silex cerclés. Les rayons tournent avec la pierre supérieure.
    m.couronne(0, 0, 0, 1.091, 0.284, "b1a295", GRÈS, 44)
    jante(m, 1.114, -0.013, 0.051, 0.081, FERS, FER)
    for j in range(16):
        with m.repere(a=tau * j / 16):
            m.poutre((0.025, 0.143, 0.363), (0.156, 0.143, 1.06), 0.018, "695943", GRÈS)
            m.taille_douce((0, 0.169, 0.917), (0.116, 0.063, 0.133), BRONZE, LAITON, coupe=0.019)
            cheville(m, (0, 0.211, 0.92), OR, 0.031)
    jante(m, 0.449, 0.163, 0.126, 0.082, CHENE, BOIS)
    reduire(m, s)


def ouverture(m, bas, haut, r0, r1, ton):
    n = 12
    for j in range(n):

        def p(i, r, v):
            return r * sin(i * tau / n), v, r * cos(i * tau / n)

        points = [p(j, r0, bas), p(j + 1, r0, bas), p(j + 1, r1, haut), p(j, r1, haut)]
        m.face(points, melange(CHENE, 0.89 + 0.167 * cos(2.84 * j)), BOIS)
        m.poutre(points[0], points[3], 0.068, NOYER)
        m.poutre(points[2], points[3], 0.109, ton)
    for i in (0.171, 0.853):
        jante(m, r0 + (r1 - r0) * i + 0.012, bas + (haut - bas) * i, 0.067, 0.079, BRONZE, LAITON, n)


def trémie(m, s, ton):
    ouverture(m, 0.676, 2.191, 0.298, 0.948, ton)
    for k in (-1, 1):
        m.bloc((1.206 * k, 1.384, 0), (0.166, 2.764, 0.181), NOYER, BOIS)
        m.bloc((1.206 * k, 0.336, 0), (0.229, 0.672, 0.231), CHENE, BOIS)
        m.bloc((1.206 * k, 2.512, 0), (0.241, 0.124, 0.297), ton, ÉMAIL)
        m.poutre((1.208 * k, 1.203, 0), (0.721 * k, 1.875, 0), 0.137, CHENE)
        m.poutre((0.976 * k, 2.164, 0), (1.213 * k, 2.164, 0), 0.146, CHENE)
        m.boule((1.206 * k, 2.812, 0), (0.122, 0.122, 0.122), OR, LAITON, 12, 6)
    m.couronne(0, 2.024, 0, 0.862, 0.061, "daa04d", GRÈS, 21)
    g = Random(57)
    for i in range(117):
        t = tau * g.random()
        r = g.uniform(0.293, 0.812)
        m.boule(
            (r * sin(t), 2.047 + g.random() * 0.038, r * cos(t)),
            (0.039, 0.023, 0.027),
            melange("e9ab4e", g.uniform(0.66, 1.261)),
            FRUIT,
            6,
            3,
        )
    reduire(m, s)


def galets(m, s):
    # x/r=1,5. Les deux centres opposés sont solidaires du vilebrequin.
    for k in (-1, 1):
        with m.repere(x=k * 0.732, a=-k * pi * 0.5):
            m.disque(0, 0, 0, 0.488, "928071", GRÈS, 32, 0.419)
            for v in (-1, 1):
                cercle(m, (0, 0, 0.207 * v), 0.449, 0.027, "b39e84", GRÈS, 31)
                m.disque(0, 0, 0.222 * v, 0.197, FERS, FER, 18, 0.063)
                for j in range(8):
                    t = tau * j / 8
                    m.disque(0.147 * sin(t), 0.147 * cos(t), 0.256 * v, 0.023, OR, LAITON, 9, 0.028)
                    m.poutre(
                        (0.198 * sin(t), 0.198 * cos(t), 0.21 * v),
                        (0.442 * sin(t + 0.233), 0.442 * cos(t + 0.233), 0.21 * v),
                        0.017,
                        "604d45",
                        GRÈS,
                    )
    reduire(m, s)


def bras(m, s):
    m.fut((-1.049, 0, 0), (1.049, 0, 0), 0.132, 0.132, NOYER, BOIS, 12)
    m.couronne(0, 0, 0, 0.347, 0.398, CHENE, BOIS, 18)
    for k in (-1, 1):
        m.fut((1.021 * k, 0, 0), (1.105 * k, 0, 0), 0.156, 0.098, BRONZE, LAITON, 13)
        m.boule((1.106 * k, 0, 0), (0.053, 0.081, 0.081), OR, LAITON, 11, 5)
        m.poutre((0, 0.296 * k, 0), (0.393 * k, 0, 0), 0.13, FERS, FER)
        jante(m, 0.358, 0.157 * k, 0.083, 0.086, FERS, FER, n=18)
    reduire(m, s)


def olives(m, s, ton):
    socle(m, 1.209, 0.756, ton)
    m.couronne(0, 0.788, 0, 1.209, 0.096, "92846d", GRÈS, 48)
    jante(m, 1.21, 0.951, 0.072, 0.296, "a3987d", GRÈS)
    jante(m, 1.222, 0.963, 0.031, 0.099, ton, ÉMAIL)
    m.couronne(0, 0.831, 0, 1.148, 0.021, "839037", ÉMAIL, 37)
    g = Random(763)
    for j in range(159):
        t = g.random() * tau
        r = g.uniform(0.39, 1.087)
        h = 0.864 if 0.51 > r or r > 0.964 else 0.848
        m.boule(
            (r * sin(t), h, r * cos(t)),
            (0.032, 0.024, 0.044),
            melange(g.choice(("82752c", "635029", "39273b", "787a22")), g.uniform(0.762, 1.133)),
            FRUIT,
            7,
            3,
        )
    reduire(m, s)


def battage(m, s, ton):
    socle(m, 1.091, 0.452, ton)
    cuve(m, 1.208, 0.441, 0.572, ton, n=32, contenu=PULPE)
    for i in range(5):
        a = tau * i / 5
        with m.repere(a=a):
            m.taille_douce((0, 1.889, 1.169), (0.161, 2.067, 0.151), PIN, BOIS, coupe=0.027)
            for y in (1.423, 2.61):
                for j in (-1, 1):
                    m.bloc((j * 0.174, y, 0.913), (0.083, 0.173, 0.678), NOYER, BOIS)
                    cheville(m, (j * 0.174, y, 1.257), OR)
                m.bloc((0, y, 0.949), (0.335, 0.171, 0.09), CHENE, BOIS)
                m.bloc((0, y, 1.168), (0.192, 0.204, 0.188), BRONZE, LAITON)
            m.bloc((0, 2.897, 1.151), (0.23, 0.118, 0.217), ton, ÉMAIL)
    jante(m, 1.203, 2.933, 0.258, 0.107, NOYER, BOIS, n=20)
    jante(m, 1.211, 2.959, 0.058, 0.067, BRONZE, LAITON, n=20)
    reduire(m, s)


def pilon(m, s, ton):
    m.taille_douce((0, 1.744, 0), (0.216, 2.107, 0.249), BOULEAU, BOIS, coupe=0.018)
    m.taille_douce((0, 0.973, 0), (0.379, 0.379, 0.401), CHENE, BOIS, coupe=0.031)
    m.bloc((0, 0.868, 0), (0.406, 0.128, 0.432), FERS, FER)
    m.bloc((0, 1.847, -0.176), (0.165, 0.14, 0.473), NOYER, BOIS)
    m.disque(0, 1.841, 0.134, 0.066, OR, LAITON, 10, 0.039)
    m.bloc((0, 2.801, 0), (0.307, 0.084, 0.307), ton, ÉMAIL)
    for y in (1.139, 1.723, 2.357):
        m.bloc((0, y, 0), (0.232, 0.081, 0.268), BRONZE, LAITON)
    reduire(m, s)


def cames(m, s, ton):
    # Deux lobes symétriques passent successivement sous les ergots.
    m.couronne(0, 0, 0, 0.329, 0.279, ton, ÉMAIL, 17)
    for i in range(48):
        u = i * tau / 48

        def p(a, r, y):
            return r * sin(a), y, r * cos(a)

        def h(a):
            return 0.348 * (0.5 + 0.5 * cos(2 * a)) ** 2

        v = (i + 1) * tau / 48
        for r, q in ((0.311, 0.511), (0.511, 0.311)):
            y, z = (h(u), h(v)) if r < q else (-0.121, -0.121)
            m.face([p(u, r, y), p(u, q, y), p(v, q, z), p(v, r, z)], CHENE, BOIS)
            m.face(
                [p(u, q, h(u)), p(v, q, h(v)), p(v, q, -0.122), p(u, q, -0.122)],
                melange(POUTRE, 1 + 0.126 * sin(u * 12)),
                BOIS,
            )
        m.fut(p(u, 0.501, h(u)), p(v, 0.501, h(v)), 0.028, 0.028, BRONZE, LAITON, 7)
    reduire(m, s)


def levier(m, s, ton):
    # Sous le plancher des meules le cerclage tient les quatre coins de l'arbre.
    pige(m, ton, 0.779)
    for k in (-1, 1):
        m.couronne(0, k * 0.133, 0, 0.364, 0.103, PIN, BOIS, 24)
        cercle(m, (0, k * 0.187, 0), 0.337, 0.027, OR, LAITON, 26, frontal=False)
    reduire(m, s)


def commande(b):
    s, d, ton = b.s, b.d, b.couleur

    def immobile(nom, y, forme):
        d.serie(nom, b.coord(0, y * s, 0), b.a, forme, s, ton)

    def mobile(nom, y, forme, *args, tours=2, phase=pi / 18, mode="y", param=0.0):
        d.mouvement(nom, b.coord(0, y * s, 0), b.a, (tours, param, phase, mode), forme, s, *args)

    if not b.k:
        immobile("Bluterie", 0, bol_farines)
        mobile("Racloirs", 1.397, pales, ton)
        d.pilier(b.x, b.z, 1.176 * s, 1.483 * s)
        d.pilier(*b.coord(-0.673 * s, 0, 0.221 * s)[::2], 0.247, 2.192, 1.232)
        immobile("Tremie", 3.643, trémie)
        mobile("Pierre", 4.157, meule)
        d.serie("Dormante", b.coord(0, 3.643 * s, 0), b.a, socle, 1.13 * s, 0.371 * s, ton)
        d.pilier(b.x, b.z, 1.116 * s, 0.696 * s, b.ys[1])
        d.pilier(b.x, b.z, 0.934 * s, 1.612 * s, 4.339 * s)
        for k in (-1, 1):
            d.pilier(*b.coord(k * 1.206 * s, 0, 0)[::2], 0.136, 2.793 * s, b.ys[1])
        b.vue("sasseur", 1.97, -1.417, 0, (0, 1.071, 0.0), 66)
        b.vue("mouture", -2.303, -0.654, 1, (0, 4.761, 0), 71)
    elif b.k == 1:
        immobile("Bassin", 0, olives)
        mobile("Galets", 1.329, galets, phase=0, mode="rouleau", param=1.5)
        mobile("Timon", 1.329, bras, phase=0)
        d.pilier(b.x, b.z, 1.216 * s, 1.847 * s)
        b.vue("galets", -0.278, 2.367, 0, (0.084, 1.114 * s, 0.026), 63)
    else:
        immobile("Batterie", 0, battage)
        mobile("Cames", 1.755, cames, ton)
        for i in range(5):
            a = tau * i / 5
            p = b.coord(0.746 * s * sin(a), 0, 0.746 * s * cos(a))
            d.mouvement("Pilon", p, b.a - a, (4, 0.348 * s, pi * 0.5 + pi / 9 - 2 * a, "levee"), pilon, s, ton)
        d.pilier(b.x, b.z, 1.254 * s, 3.016 * s)
        b.vue("piles", -1.971, 1.289, 0, (-0.269, 1.506 * s, 0.061), 68)
    mobile("Enrayure", 10.258, levier, ton)
    d.pilier(b.x, b.z, 0.926 * s, 0.471 * s, 10.03 * s)
