"""Plan en volume de l'îlot. Cotes du bassin au 1/64, relief de la rive amplifié pour la lecture."""

from math import pi, tau, sin, cos
from random import Random
import json

from maillage import BOIS, LAITON, ÉMAIL, GRÈS, LAMPE, melange
from profils import tour, cercle
from mobilier_interieur import CHENE, NOYER, OR, BRONZE
from marqueterie_lac import ENCRE, MIEL, JADE, NACRE
from fenetres_logis import ICI

# V2. Le plan du bassin n'est pas le repère du seuil de la salle.
ECHELLE = 64
CX, CZ = 2834, 3842
RIVES = ((-138, 3, 42), (4, -2, 24), (119, 2, 28))
BORD = 0.931
AMAZONITE = "bbddc2"
POT = "bc5432"
VERT = "579a65"


def maquette_pavillon(m):
    # Axes et files du modèle de rue. Fer et bois légèrement épaissis.
    r = 1 / ECHELLE
    for s in (-1, 1):
        for i in range(-2, 3):
            p = (i * 8 * r, 0, s * 8 * r)
            tour(
                m,
                p,
                [
                    (0, 0.025),
                    (0.027, 0.026),
                    (0.029, 0.021),
                    (0.052, 0.019),
                    (0.148, 0.011),
                    (0.161, 0.021),
                    (0.193, 0.024),
                ],
                NACRE,
                GRÈS,
                8,
                boucher=True,
            )
            m.couronne(p[0], 0.024, p[2], 0.027, 0.007, OR, LAITON, 9)
        m.bloc((0, 0.198, s * 0.133), (0.705, 0.031, 0.026), NOYER, BOIS)
        for t in range(-3, 4):
            m.bloc((t * 0.109, 0.30, s * 0.132), (0.013, 0.201, 0.015), CHENE, BOIS)
            m.bloc((s * 0.327, 0.30, t * 0.043), (0.016, 0.201, 0.011), NOYER, BOIS)
        for y in (0.22, 0.303, 0.374):
            m.bloc((0, y, s * 0.132), (0.666, 0.013, 0.012), OR, LAITON)
        for y in (0.195, 0.384):
            m.taille_douce((0, y, 0), (0.729, 0.021, 0.291), NACRE, GRÈS, coupe=0.008)
    m.bloc((0, 0.296, 0), (0.642, 0.169, 0.253), "48878d", ÉMAIL)
    f = 17.169 * r
    for s in (-1, 1):
        a, b, c, d = (-24.5 * r, 0.401, s * 11 * r), (24.5 * r, 0.401, s * 11 * r), (f, 0.49, 0), (-f, 0.49, 0)
        m.face([a, b, c, d] if s > 0 else [d, c, b, a], POT, ÉMAIL)
        m.poutre(a, b, 0.021, NOYER)
        for i in range(-12, 13):
            t = i / 12
            m.fut((t * 24.5 * r, 0.399, s * 11 * r), (t * f, 0.489, 0), 0.005, 0.004, "dd7340", ÉMAIL, 5)
        a, b, c = (s * 24.5 * r, 0.401, -11 * r), (s * 24.5 * r, 0.401, 11 * r), (s * f, 0.49, 0)
        m.face([c, b, a] if s > 0 else [a, b, c], "ae4937", ÉMAIL)
        m.poutre(a, b, 0.021, NOYER)
        for p in (a, b):
            m.fut(p, c, 0.012, 0.008, MIEL, LAITON, 6)
    m.poutre((-f - 0.012, 0.492, 0), (f + 0.012, 0.492, 0), 0.022, OR, LAITON)


def ilot(m, k, r):
    g = Random(471 + k)
    tour(
        m,
        (0, 0, 0),
        [(0, r + 0.018), (0.021, r), (0.028, r - 0.006), (0.06, r - 0.022), (0.065, r - 0.039)],
        NACRE,
        GRÈS,
        41,
        boucher=True,
    )
    m.couronne(0, 0.068, 0, r - 0.036, 0.019, VERT, ÉMAIL, 40)
    cercle(m, (0, 0.022, 0), r + 0.004, 0.007, OR, LAITON, 43, frontal=False, pans=4)
    if k == 0:
        with m.repere(-2 / ECHELLE, 0.078, -2 / ECHELLE):
            maquette_pavillon(m)
    for i in range((19, 10, 14)[k]):
        t = tau * (i + g.uniform(-0.24, 0.24)) / (19, 10, 14)[k]
        x, z = (r - g.uniform(0.074, 0.131)) * cos(t), (r - g.uniform(0.074, 0.131)) * sin(t)
        if abs(z) < 0.129 or (k == 2 and x > 0 and -0.208 < z < 0.0):
            continue
        if k == 0 and abs(z) < 0.242:
            continue
        h = g.uniform(0.13, 0.239) + (0.136 if k == 1 else 0.0)
        m.couronne(x, 0.077 + h * 0.273, z, 0.013, h * 0.56, NOYER, BOIS, 6)
        c = g.choice(["559163", "356c5a", "7fba64", "82ad50", "568e58"])
        m.boule((x, 0.078 + h * 0.592, z), (0.054, h * 0.478, 0.053), c, ÉMAIL, 7, 5)
        m.boule(
            (x + 0.036, 0.074 + h * 0.417, z + 0.019), (0.04, h * 0.27, 0.043), melange(c, 1.18), ÉMAIL, 6, 4
        )
        m.boule((x - 0.033, 0.104, z - 0.04), (0.068, 0.043, 0.045), "669e5f", ÉMAIL, 6, 3)


def passerelles(m):
    tabliers = json.loads((ICI / "ouvrages.json").read_text(encoding="utf-8"))["tabliers"]
    for t in tabliers:
        if not t["nom"].startswith("Nenuphars"):
            continue
        l = t["longueur"] / ECHELLE
        w = t["largeur"] / ECHELLE
        h = t["profil"]
        with m.repere((t["x"] - CX) / ECHELLE, 0, (t["z"] - CZ) / ECHELLE, t["a"]):

            def pas(i, k=0.0, v=0.0):
                u = h[round((len(h) - 1) * i / 16)]
                return l * (i / 16 - 0.5), 0.084 + 0.044 * (u - h[0]) + v, w * k * 0.66

            for i in range(16):
                p = pas(i + 0.5)
                m.bloc(p, (l / 16 - 0.001, 0.023, w * 1.49), CHENE if i % 2 else "ac6834", BOIS)
                for k in (-1, 1):
                    m.fut(pas(i, k, 0.041), pas(i + 1, k, 0.041), 0.006, 0.006, OR, LAITON, 5)
            for i in range(0, 17, 2):
                for k in (-1, 1):
                    p = pas(i, k, 0.056)
                    m.fut((p[0], 0.0, p[2]), p, 0.014, 0.009, BRONZE, LAITON, 6)
                    m.boule(p, (0.012, 0.013, 0.012), NACRE, LAMPE, 5, 3)


def cadre(m, l, h):
    w = 3.331
    for x in (-2.964, 0.0, 2.964):
        for z in (-1.229, 1.229):
            p = (x, 0.0, z)
            tour(
                m,
                p,
                [
                    (0, 0.158),
                    (0.076, 0.171),
                    (0.094, 0.14),
                    (0.121, 0.138),
                    (0.148, 0.097),
                    (0.303, 0.121),
                    (0.371, 0.124),
                    (0.516, 0.081),
                    (0.597, 0.149),
                    (0.648, 0.152),
                    (0.708, 0.117),
                    (0.846, 0.156),
                ],
                NOYER,
                BOIS,
                12,
            )
            for y, r in ((0.102, 0.154), (0.359, 0.132), (0.601, 0.16)):
                m.couronne(x, y, z, r, 0.039, BRONZE, LAITON, 12)
    m.taille_douce((0, h - 0.176, 0), (l - 0.153, 0.24, w - 0.174), CHENE, BOIS, coupe=0.097)
    m.taille_douce((0, h - 0.103, 0), (l, 0.102, w), NOYER, BOIS, coupe=0.063)
    m.taille_douce((0, h - 0.049, 0), (l, 0.026, w), OR, LAITON, coupe=0.075)
    m.taille_douce((0, h - 0.028, 0), (l - 0.204, 0.024, w - 0.194), ENCRE, ÉMAIL, coupe=0.075)
    for s in (-1, 1):
        for j in range(10):
            x = (j - 4.5) * 0.615
            with m.repere(x, h - 0.217, s * (w * 0.5 - 0.086), 0 if s == 1 else pi):
                m.taille_douce((0, 0, 0.0), (0.589, 0.131, 0.036), NOYER, BOIS, k=2, coupe=0.026)
                m.disque(0, 0, 0.024, 0.036, OR, LAITON, 10, 0.025)
                m.disque(0, 0, 0.04, 0.021, JADE, ÉMAIL, 9, 0.017)
                for k in (-1, 1):
                    m.poutre((k * 0.079, 0, 0.026), (k * 0.239, 0, 0.026), 0.019, MIEL, LAITON)
        for k in (-1, 1):
            m.couronne(s * (l / 2 - 0.117), h - 0.022, k * (w / 2 - 0.117), 0.081, 0.089, BRONZE, LAITON, 12)
            m.couronne(s * (l / 2 - 0.117), h + 0.024, k * (w / 2 - 0.117), 0.057, 0.014, AMAZONITE, ÉMAIL, 10)
    for y, c in ((h - 0.018, NACRE), (h - 0.009, VERT), (h - 0.004, MIEL)):
        q = (h - y) * 7
        m.bloc((0, y - 0.012, 0), (410 / ECHELLE + q, 0.024, 182 / ECHELLE + q), c, ÉMAIL)


def jardin(m):
    cadre(m, 6.927, BORD)
    with m.repere(y=BORD):
        m.bloc((0, -0.013, 0), (410 / ECHELLE, 0.026, 182 / ECHELLE), "428a9d", ÉMAIL)
        for k, (x, z, r) in enumerate(RIVES):
            with m.repere(x / ECHELLE, 0, z / ECHELLE):
                ilot(m, k, r / ECHELLE)
        passerelles(m)
        for s in (-1, 1):
            for i in range(81):
                m.bloc(
                    ((i - 40) * 0.0785, -0.012, s * 1.476),
                    (0.011, 0.013, 0.031 if i % 5 else 0.078),
                    MIEL,
                    LAITON,
                )
            for i in range(35):
                m.bloc(
                    (s * 3.272, -0.012, (i - 17) * 0.0785),
                    (0.053 if i % 5 else 0.09, 0.014, 0.011),
                    MIEL,
                    LAITON,
                )
        g = Random(187)
        for i in range(18):
            x, z = g.uniform(-2.816, 2.157), g.choice((-1, 1)) * g.uniform(0.818, 1.269)
            for a in range(g.randint(1, 3)):
                r = g.uniform(0.072, 0.317)
                v = z + a * 0.036
                pts = [(x + r * (j / 4 - 0.5), 0.003, v + 0.017 * sin(j * 0.91 + i)) for j in range(9)]
                m.courbe(
                    pts,
                    [0.002, 0.003, 0.004, 0.005, 0.006, 0.005, 0.004, 0.003, 0.002],
                    g.choice(["b2e3bf", "a0dbd9", "68babb"]),
                    ÉMAIL,
                    4,
                )
        # Rose des vents sur le coin sud-est, le nord en or.
        with m.repere(2.742, 0.007, 0.993):
            m.couronne(0, 0, 0, 0.302, 0.017, ENCRE, ÉMAIL, 32)
            for r in (0.216, 0.289):
                cercle(m, (0, 0.021, 0), r, 0.008, MIEL, LAITON, 38, frontal=False, pans=5)

            def p(a, r, y=0.017):
                return (-sin(a) * r, y, -cos(a) * r)

            for k in range(16):
                t = k * pi / 8
                for s in (-1, 1):
                    v = [
                        (0, 0.043, 0),
                        p(t, (0.271 if k % 4 == 0 else 0.19) if k % 2 == 0 else 0.121),
                        p(t + s * 0.287, 0.054),
                    ]
                    m.face(v if s > 0 else v[::-1], OR if k == 0 else (NACRE if s > 0 else JADE), ÉMAIL)
            m.couronne(0, 0.05, 0, 0.027, 0.035, OR, LAITON, 11)
