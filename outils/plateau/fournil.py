"""Objets du fournil. Les silhouettes, le grignage et les couleurs changent selon les pains."""

from math import cos, sin, pi, tau, sqrt
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, GRÈS, BLOC, FEU, PATE, FRUIT, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import tour, cercle

BRUN = "603525"
CRAIE = "e1c49c"
TERRE = "974833"
DORURE = "dd963e"


def pain_rond(m, r, mode, ton):
    h = r * (0.793 + 0.142 * (mode % 2))
    n = 21
    profil = [
        (v * h, t * r)
        for v, t in (
            (0, 0.806),
            (0.134, 0.972),
            (0.294, 1),
            (0.591, 0.867),
            (0.842, 0.617),
            (0.964, 0.322),
            (1, 0.011),
        )
    ]
    tour(m, (0, 0, 0), profil, ton, PATE, n, boucher=True, nuance=0.093)
    for k in range(-1, 2):
        u = k * 0.41
        m.courbe(
            [
                (r * (u + 0.079 * i), h * (1.021 - 0.544 * u * u - 0.051 * i * i), r * i * 0.259)
                for i in range(-2, 3)
            ],
            [0.016 * r, 0.072 * r, 0.091 * r, 0.083 * r, 0.009 * r],
            CRAIE,
            PATE,
            5,
            lisser=True,
        )
    if mode:
        for i in range(19):
            a = 2.4 * i
            u = 0.817 * sqrt((i + 0.5) / 19)
            m.boule(
                (r * u * sin(a), h * (1.013 - 0.401 * u * u - 0.36 * u**4), r * u * cos(a)),
                (r * 0.037, r * 0.023, r * 0.061),
                "edc277" if mode % 2 == 1 else BRUN,
                FRUIT,
                5,
                3,
            )


def tresse(m, l=0.721, ton="c26d24"):
    for n in range(3):
        q = []
        r = []
        for i in range(49):
            u = i / 48
            t = tau * (u * 2.166 + n / 3)
            q.append(((u - 0.5) * l, 0.093 + 0.041 * sin(t * 2), 0.069 * cos(t)))
            r.append(0.058 if 0 < i < 48 else 0.022)
        m.courbe(q, r, melange(ton, 1.0 + 0.087 * n), PATE, 9, lisser=True)
    for k in (-1, 1):
        m.boule((k * (l * 0.5 - 0.028), 0.085, 0), (0.07, 0.078, 0.099), ton, PATE, 10, 5)


def torsade(m, mode):
    if mode == 1:
        tresse(m)
    elif mode == 0:
        pain_rond(m, 0.163, 1, "bc672d")
    else:
        for j in range(3):
            p = []
            for i in range(18):
                a = tau * i / 17
                r = 0.119 + 0.014 * sin(a * 7 + j * pi)
                p.append((r * sin(a), 0.068 + 0.021 * cos(a * 7 + j * pi * 0.666), r * cos(a)))
            m.courbe(p, 0.041, ("e7a652", "b9632e", "d88837")[j], PATE, 7)


def claies(m, mode):
    """Quatre fournées sur clayettes. Garder les reliefs visibles depuis le comptoir."""
    for x in (-1.36, 1.36):
        for z in (-0.357, 0.357):
            m.taille_douce((x, 1.164, z), (0.096, 2.329, 0.081), NOYER, BOIS)
        for y in (0.212, 1.941):
            m.bloc((x, y, 0), (0.134, 0.087, 0.771), BRONZE, LAITON)
        m.poutre((x, 0.181, -0.343), (x, 2.266, 0.343), 0.043, CHENE)
        m.boule((x, 2.336, 0.0), (0.089, 0.091, 0.087), BRONZE, LAITON, 9, 5)
    for j in range(4):
        y = 0.318 + 0.532 * j
        m.taille_douce((0, y, 0), (2.761, 0.086, 0.782), CHENE, BOIS)
        for s in (-1, 1):
            m.bloc((0, y + 0.078, s * 0.367), (2.663, 0.051, 0.041), NOYER, BOIS)
        nouveau = (j + mode) % 3
        n = 3 if nouveau == 1 else 6
        for i in range(n):
            x = (i - (n - 1) * 0.5) * 2.522 / n
            with m.repere(x, y + 0.046, -0.016 + 0.069 * sin(i * 1.871 + j), 0.106 * cos(i * 3.114 + j)):
                torsade(m, nouveau)
    m.bloc((0, 2.231, -0.101), (2.793, 0.13, 0.143), NOYER, BOIS)
    for i in range(9):
        m.disque(0.29 * (i - 4), 2.224, -0.012, 0.037, OR, LAITON, 4, 0.041)


def gateau(m, r, fruit):
    m.couronne(0, 0.026, 0, r + 0.037, 0.047, CRAIE, ÉMAIL, 26)
    cercle(m, (0, 0.053, 0), r + 0.028, 0.009, OR, n=22, frontal=False)
    for y, k, t in (
        (0.083, 1.0, "c48143"),
        (0.121, 0.99, "eed198"),
        (0.151, 1.0, "b75a31"),
        (0.176, 1.02, "f8dcbb"),
    ):
        m.couronne(0, y, 0, r * k, 0.043, t, PATE, 24)
    for j in range(2):
        nb = 14 if not j else 7
        for i in range(nb):
            a = tau * (i + 0.411 * j) / nb
            t = r * (0.751 - 0.319 * j)
            x, z = t * sin(a), t * cos(a)
            m.boule((x, 0.216, z), (0.044, 0.045, 0.044), fruit if (i + j) % 3 else "98462e", FRUIT, 8, 4)
            if not j:
                m.boule((r * sin(a), 0.181, r * cos(a)), (0.032, 0.024, 0.033), "ffdfa8", PATE, 7, 4)
    for k in (-1, 1):
        m.boule((k * 0.027, 0.225, 0), (0.048, 0.031, 0.023), "70a34d", FRUIT, 7, 4)


def presentoir(m, mode):
    m.taille_douce((0, 0.027, 0), (0.938, 0.054, 0.691), CHENE, BOIS, coupe=0.047)
    m.bloc((0, 0.061, 0), (0.873, 0.019, 0.607), CRAIE, ÉTOFFE)
    for k in (-1, 1):
        m.bloc((0, 0.073, k * 0.263), (0.884, 0.013, 0.027), TERRE, ÉTOFFE)
        m.bloc((k * 0.421, 0.082, 0), (0.041, 0.114, 0.67), NOYER, BOIS)
    v = ("9f3732", "5a4164", "bd5730")[mode]
    with m.repere(y=0.071):
        if mode < 2:
            gateau(m, 0.213, v)
        else:
            for j in range(2):
                with m.repere((j - 0.5) * 0.381, 0, 0):
                    pain_rond(m, 0.168, 1, ("dd8643", "ad5f29")[j])


def foyer(m, h):
    """Four surélevé. L'appareil cintré fait le tour de la sole et le conduit traverse les pièces hautes."""
    for i in range(3):
        for k in range(5):
            m.taille_douce(
                ((k - 2) * 0.658, 0.164 + 0.324 * i, 0),
                (0.65, 0.315, 1.974),
                melange("97694d", 0.921 + 0.117 * cos(i + 4 * k)),
                BLOC,
            )
    m.taille_douce((0, 1.016, 0.134), (3.497, 0.193, 2.312), "b59870", GRÈS, coupe=0.071)
    m.bloc((0, 1.763, -0.779), (3.179, 1.634, 0.421), "492a20", BLOC)
    for i in range(4):
        for k in (-1, 1):
            m.taille_douce((k * 1.379, 1.235 + i * 0.285, -0.062), (0.527, 0.277, 1.983), TERRE, BLOC)
    m.arc(0, 1.308, 0.179, 1.141, 0.288, 1.691, TERRE, BLOC, 0.87, 17)
    m.arc(0, 1.307, 1.044, 1.043, 0.321, 0.312, "bb8052", BLOC, 0.891, 19)
    for k in (-1, 1):
        m.taille_douce((k * 1.214, 1.217, 1.028), (0.319, 0.246, 0.377), "ab724e", BLOC)
        m.bloc((k * 1.241, 1.303, 1.064), (0.458, 0.071, 0.399), BRONZE, LAITON)
        for j in range(4):
            m.disque(k * 1.479, 1.234 + j * 0.298, 0.971, 0.037, OR, LAITON, 8, 0.117)
    m.taille_douce((0, 2.514, 0.0), (3.561, 0.213, 2.253), NOYER, BOIS, coupe=0.041)
    for i in range(5):
        m.bloc((0, 2.691 + i * 0.147, -0.093 * i), (3.277 - i * 0.491, 0.143, 1.986 - i * 0.209), "b7643b", BLOC)
    for k in (-1, 1):
        m.bloc((0, 2.525 + k * 0.08, 0.0), (3.587, 0.029, 2.312), BRONZE, LAITON)
    if h > 3.413:
        m.bloc((0, (h + 3.377) * 0.5, -0.423), (1.386, h - 3.377, 1.017), "804a32", BLOC)
    m.bloc((0, 1.119, 0.038), (2.278, 0.081, 1.744), "47332a", GRÈS)
    for i in range(12):
        x, z = (i - 5.5) * 0.156, -0.283 + 0.114 * sin(i * 4.226)
        m.boule((x, 1.241, z), (0.151, 0.094, 0.161), "922e11" if i % 2 else "3b2020", BLOC, 10, 5)
        hauteur = 0.343 + 0.208 * cos(1.46 * i) + 0.147 * sin(i * 0.563)
        p = [
            (x + 0.033 * sin(i + j * 1.441) * j * 0.5, 1.277 + j * hauteur * 0.25, z + 0.02 * j)
            for j in range(5)
        ]
        m.courbe(p, [0.109, 0.085, 0.054, 0.036, 0.004], "ff5013" if i % 3 else "ffa825", FEU, 7, lisser=True)
    for i in range(4):
        with m.repere((i - 1.5) * 0.487, 1.174, 0.453):
            pain_rond(m, 0.18, 0, "c38242")
