"""Petits ouvrages de levage, outils, harnachement et selle sur chevalet. Tous en volume."""

from math import cos, sin, pi, tau
from maillage import BOIS, FER, LAITON, ÉTOFFE, CHAUME, PATE, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, FER_NOIR, rang
from charpente_logis import CIDRE
from profils import cercle

CHANVRE = "bb9146"
SANGLE = "472e24"
CUIR = "903f24"
ACIER = "8c8a83"


def corde(m, p, q, e=0.027, ton=CHANVRE, n=7):
    rang(m, p, q, e, ton, BOIS, n)


def palan(m, y, *, descente=2.651):
    """Poulie à réa, axe traversant, taquet et croc. Axe du réa parallèle à Z."""
    with m.repere(y=y):
        for s in (-1, 1):
            m.disque(0, 0, 0.048 * s, 0.312, CHENE, BOIS, 24, 0.083)
            cercle(m, (0, 0, 0.089 * s), 0.285, 0.031, FER_NOIR, FER, 32)
            m.taille_douce((0, 0.111, 0.127 * s), (0.197, 0.704, 0.058), NOYER, BOIS, coupe=0.026)
            m.bloc((0, 0.381, 0.13 * s), (0.222, 0.087, 0.069), FER_NOIR, FER)
            m.disque(0, 0, 0.176 * s, 0.067, BRONZE, LAITON, 12, 0.092)
            for i in range(7):
                a = tau * i / 7
                m.disque(0.209 * sin(a), 0.209 * cos(a), 0.096 * s, 0.027, BRONZE, LAITON, 9, 0.022)
        m.bloc((0, 0.483, 0), (0.242, 0.148, 0.348), NOYER, BOIS)
        m.bloc((0, 0.577, 0), (0.093, 0.226, 0.083), FER_NOIR, FER)
        m.courbe(
            [(0.318 * cos(pi * i / 20), 0.318 * sin(pi * i / 20), 0) for i in range(21)], 0.026, CHANVRE, BOIS, 8
        )
        m.courbe([(-0.318, 0, 0), (-0.33, -0.591, 0.018), (-0.346, -descente, 0.018)], 0.026, CHANVRE, BOIS, 8)
        m.courbe(
            [
                (0.318, 0, 0),
                (0.322, -0.312, 0),
                (0.426, -0.516, 0),
                (1.132, -0.812, 0.011),
                (1.699, -0.94, 0.029),
                (1.911, -1.036, 0.036),
            ],
            0.025,
            CHANVRE,
            BOIS,
            8,
        )
        for i in range(6):
            cercle(
                m,
                (-0.346, -descente + 0.097 - 0.031 * i, 0.018),
                0.034,
                0.015,
                "995e30",
                BOIS,
                n=11,
                frontal=False,
            )
        m.fut((-0.346, -descente, 0.018), (-0.346, -descente - 0.182, 0.018), 0.041, 0.033, FER_NOIR, FER, 9)
        m.courbe(
            [
                (-0.346, -descente - 0.164, 0.018),
                (-0.353, -descente - 0.247, 0.018),
                (-0.402, -descente - 0.316, 0.018),
                (-0.412, -descente - 0.386, 0.018),
                (-0.329, -descente - 0.443, 0.018),
                (-0.23, -descente - 0.415, 0.018),
                (-0.194, -descente - 0.314, 0.018),
            ],
            [0.034, 0.039, 0.037, 0.036, 0.035, 0.021, 0.005],
            ACIER,
            FER,
            12,
            lisser=True,
        )
        for i in range(6):
            cercle(m, (1.937, -1.359, 0.03 * i + 0.038), 0.306 - 0.002 * i, 0.024, CHANVRE, BOIS, 26)
        m.fut((1.937, -1.041, -0.101), (1.937, -1.041, 0.298), 0.069, 0.048, NOYER, BOIS, 9)
        m.disque(1.937, -1.041, 0.301, 0.067, BRONZE, LAITON, 11, 0.039)


def outillage(m):
    """Râtelier à fourche, houe, pelle et râteau."""
    for y in (0.238, 1.396):
        m.taille_douce((0, y, 0.051), (2.064, 0.141, 0.161), NOYER, BOIS, k=0)
        for s in (-1, 1):
            m.disque(s * 0.932, y, 0.142, 0.024, BRONZE, LAITON, 10)
    for i in range(4):
        x = (i - 1.5) * 0.49
        h = (2.073, 1.871, 1.996, 1.652)[i]
        with m.repere(x, 0, 0.229):
            for t in (-1, 1):
                m.bloc((t * 0.051, 1.395, 0), (0.045, 0.054, 0.246), FER_NOIR, FER)
            rang(m, (0, 0.082, 0.051), (0, h, 0), 0.035, CHENE, BOIS, 10)
            rang(m, (0, h - 0.196, 0), (0, h + 0.016, 0), 0.048, FER_NOIR, FER, 10)
            m.boule((0, 0.081, 0.051), (0.06, 0.069, 0.059), CIDRE, BOIS, 10, 5)
            if i == 0:
                for j in range(4):
                    m.courbe(
                        [
                            (0, h - 0.053, 0),
                            ((j - 1.5) * 0.096, h + 0.076, 0),
                            ((j - 1.5) * 0.099, h + 0.356, 0.041),
                            ((j - 1.5) * 0.099, h + 0.429, 0.076),
                        ],
                        [0.024, 0.019, 0.016, 0.005],
                        ACIER,
                        FER,
                        7,
                    )
            elif i == 1:
                m.bloc((0, h, 0), (0.264, 0.077, 0.089), FER_NOIR, FER)
                m.poutre((0, h, 0.02), (0, h - 0.058, 0.193), 0.056, ACIER, FER, largeur=0.253)
            elif i == 2:
                m.bloc((0, h, 0), (0.471, 0.084, 0.093), CHENE, BOIS)
                for k in range(8):
                    m.fut(
                        ((k - 3.5) * 0.055, h, 0),
                        ((k - 3.5) * 0.055, h - 0.012, 0.193),
                        0.016,
                        0.009,
                        ACIER,
                        FER,
                        6,
                    )
            else:
                m.bloc((0, h + 0.126, 0), (0.331, 0.286, 0.031), ACIER, FER)
                m.face(
                    [(0.161, h + 0.233, -0.016), (0, h + 0.405, 0.017), (-0.161, h + 0.233, -0.016)], ACIER, FER
                )
                m.bloc((0, h + 0.104, 0.018), (0.057, 0.262, 0.064), FER_NOIR, FER)


def harnachement(m, cuir=CUIR):
    """Bride de mur, mors articulé, montants, rênes et anneaux d'attache."""
    m.taille_douce((0, 0, 0.01), (0.294, 0.238, 0.137), NOYER, BOIS)
    m.fut((0, 0, 0.03), (0, 0, 0.28), 0.046, 0.044, FER_NOIR, FER, 11)
    m.boule((0, 0, 0.274), (0.056, 0.066, 0.059), BRONZE, LAITON, 10, 6)
    for s in (-1, 1):
        m.courbe(
            [
                (0, 0.066, 0.152),
                (s * 0.14, 0.021, 0.159),
                (s * 0.206, -0.137, 0.134),
                (s * 0.212, -0.496, 0.136),
                (s * 0.157, -0.841, 0.117),
                (s * 0.16, -0.95, 0.139),
            ],
            0.024,
            cuir,
            BOIS,
            8,
        )
        m.courbe(
            [
                (s * 0.16, -0.992, 0.134),
                (s * 0.243, -1.139, 0.181),
                (s * 0.374, -1.046, 0.182),
                (s * 0.386, -0.627, 0.156),
                (s * 0.278, -0.216, 0.197),
                (0, 0.049, 0.218),
            ],
            0.016,
            SANGLE,
            BOIS,
            8,
            lisser=True,
        )
        for j in range(7):
            m.disque(s * 0.211, -0.201 - j * 0.043, 0.159, 0.008, BRONZE, LAITON, 6, 0.007)
        cercle(m, (s * 0.194, -0.637, 0.168), 0.054, 0.009, OR, LAITON, 18)
        cercle(m, (s * 0.163, -1.013, 0.129), 0.064, 0.012, ACIER, FER, 17)
    m.poutre((-0.164, -1.009, 0.122), (0.164, -1.008, 0.122), 0.03, ACIER, FER)
    for h, l in [(-0.293, 0.217), (-0.837, 0.174)]:
        m.courbe([(-l, h, 0.147), (0, h - 0.042, 0.211), (l, h, 0.147)], 0.029, cuir, BOIS, 7)
        m.disque(0, h - 0.04, 0.229, 0.042, BRONZE, LAITON, 9, 0.025)


def selle(m, laine="784031", cuir=CUIR):
    """Chevalet de sellier, tapis ourlé, quartier galbé, étriers métalliques."""
    for s in (-1, 1):
        for v in (-1, 1):
            m.poutre((s * 0.324, 0.019, v * 0.369), (s * 0.081, 1.058, v * 0.369), 0.106, NOYER)
        m.bloc((s * 0.269, 0.269, 0), (0.099, 0.093, 0.821), CHENE, BOIS)
        m.bloc((0, 0.54, s * 0.377), (0.469, 0.071, 0.104), CIDRE, BOIS)
    m.taille_douce((0, 1.007, 0), (0.382, 0.191, 1.196), CHENE, BOIS, k=2, coupe=0.08)
    # Sections transversales continues, bords ourlés et contre-sanglons.
    for s in (-1, 1):
        profil = [(0, 1.148), (0.146, 1.111), (0.269, 1.041), (0.348, 0.931), (0.356, 0.736), (0.389, 0.527)]
        for (u, y), (v, t) in zip(profil, profil[1:]):
            m.face([(u * s, y, -0.55), (v * s, t, -0.55), (v * s, t, 0.511), (u * s, y, 0.511)], laine, ÉTOFFE)
            for z in (-0.511, 0.472):
                rang(m, (u * s, y + 0.011, z), (v * s, t + 0.011, z), 0.015, OR, ÉTOFFE)
        for j in range(18):
            z = -0.513 + j * 0.057
            rang(m, (s * 0.389, 0.528, z), (s * 0.385, 0.461 + 0.02 * sin(j * 3), z), 0.012, laine, ÉTOFFE)
        m.bloc((s * 0.389, 0.533, -0.014), (0.021, 0.071, 1.07), laine, ÉTOFFE)
        m.bloc((s * 0.402, 0.566, -0.014), (0.011, 0.013, 1.07), OR, ÉTOFFE)
        m.boule((s * 0.326, 0.924, -0.101), (0.094, 0.277, 0.287), cuir, PATE, 27, 16, 0.046)
        m.boule((s * 0.419, 0.786, -0.096), (0.047, 0.154, 0.118), melange(cuir, 0.78), PATE, 21, 12, 0.047)
        for i in range(2):
            u = (0.421 + 0.024 * i) * s
            m.poutre((u, 0.967, 0.048), (u, 0.591, 0.05), 0.033, SANGLE, BOIS)
            m.courbe(
                [
                    (u, 0.613, 0.05),
                    (u, 0.573, -0.058),
                    (u, 0.451, -0.095),
                    (u, 0.442, 0.17),
                    (u, 0.566, 0.146),
                    (u, 0.613, 0.05),
                ],
                0.014,
                ACIER,
                FER,
                8,
            )
        m.fut((s * 0.417, 0.878, 0.088), (s * 0.461, 0.878, 0.088), 0.037, 0.031, BRONZE, LAITON, 9)
    m.boule((0, 1.139, -0.047), (0.391, 0.123, 0.458), SANGLE, PATE, 31, 16, 0.041)
    for z, b, t in [(-0.338, 0.29, 0.16), (0.331, 0.314, 0.192)]:
        m.boule((0, 1.216, z), (b, t, 0.142), cuir, PATE, 29, 14, 0.044)
        # Passepoil et piqûres sous les rivets du troussequin et du pommeau.
        for s in (-1, 1):
            m.courbe(
                [
                    (b * 0.798 * cos(pi * j / 24), 1.216 + t * 0.798 * sin(pi * j / 24), z + s * 0.088)
                    for j in range(25)
                ],
                0.0067,
                "cd914c",
                ÉTOFFE,
                6,
                lisser=True,
            )
            for i in range(26):
                a0 = pi * (i + 0.1) / 26
                a1 = pi * (i + 0.73) / 26
                rang(
                    m,
                    (b * 0.699 * cos(a0), 1.216 + t * 0.699 * sin(a0), z + s * 0.102),
                    (b * 0.699 * cos(a1), 1.216 + t * 0.699 * sin(a1), z + s * 0.102),
                    0.0031,
                    "e5c084",
                    ÉTOFFE,
                    5,
                )
        for i in range(11):
            a = pi * (i + 1) / 12
            m.boule(
                (b * 0.925 * cos(a), 1.216 + 0.947 * t * sin(a), z + 0.035),
                (0.021, 0.018, 0.018),
                BRONZE,
                LAITON,
                7,
                4,
            )


def litiere(m, w=3.593, prof=3.359):
    g = m.r
    m.taille_douce((0, 0.015, 0), (w, 0.031, prof), "bb9243", CHAUME, coupe=0.164)
    for s in (-1, 1):
        for j in range(93):
            x = g.uniform(-0.487 * w, 0.487 * w)
            z = g.uniform(0.379 * prof, 0.511 * prof) * s
            for k in range(2):
                v = 0.166 * g.random()
                m.face(
                    [
                        (x, 0.034, z),
                        (x + 0.017, 0.044, z + 0.03),
                        (x + 0.136 * g.uniform(-0.79, 1.116), 0.028 + v, z + 0.154 * g.uniform(-0.466, 0.567)),
                    ],
                    g.choice(("cc9236", "b4893d", "dbb568", "ab853e")),
                    CHAUME,
                )
    for i in range(483):
        a = g.random() * tau
        x = g.uniform(0.487 * -w, 0.487 * w)
        z = g.uniform(0.48 * -prof, 0.478 * prof)
        t = g.uniform(0.05, 0.301)
        y = 0.028 + 0.041 * g.random()
        m.face(
            [
                (x, y, z),
                (x + t * cos(a), y + g.uniform(-0.037, 0.062), z + t * sin(a)),
                (x + 0.032 * sin(a), y + 0.008, z - 0.032 * cos(a)),
            ],
            g.choice(("e7b958", "e0c278", "b4873d", "866525", "cf9643")),
            CHAUME,
        )
