"""Salon de thé sur la deuxième arcade. Les grappes retombent autour de la desserte."""

from math import cos, sin, tau, pi
from random import Random

from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, PATE, FRUIT, LIMBE, PETALE, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, carpette, pietement, bouquet
from profils import cercle, tour
from enseignes import SARCELLE, VERMILLON
from maisons_sur_arcade import Maison, ETAGE, PLAFOND
from charpente_logis import suspension
from hotellerie import installer, fauteuil, comptoir
from plantes_logis import pot
from ceramiques import tablette
from dinanderie import bouilloire
from fournil import gateau
from objets_logis import linge

LIN = "fae9c6"
TILLEUL = "8ca951"
BLEU = "36679a"
MURE = "744466"
FRAISE = "c23a37"
LAVANDE = ("aa6fb4", "bc8bc5", "9271b9", "e4bde0")


def tasse(m, ton):
    m.couronne(0, 0.01, 0, 0.146, 0.018, LIN, ÉMAIL, 17)
    cercle(m, (0, 0.022, 0), 0.128, 0.006, ton, ÉMAIL, 21, frontal=False)
    tour(
        m,
        (0, 0.019, 0),
        [
            (0, 0.054),
            (0.016, 0.054),
            (0.033, 0.073),
            (0.093, 0.102),
            (0.132, 0.108),
            (0.132, 0.095),
            (0.043, 0.061),
        ],
        LIN,
        ÉMAIL,
        22,
    )
    m.couronne(0, 0.136, 0, 0.096, 0.006, "a56226", ÉMAIL, 18)
    cercle(m, (0, 0.152, 0), 0.102, 0.005, OR, LAITON, 21, frontal=False)
    cercle(m, (0.119, 0.089, 0), 0.042, 0.011, ton, ÉMAIL, 13)
    for i in range(10):
        with m.repere(a=tau * i / 10):
            m.disque(0, 0.108, 0.099, 0.016, ton, ÉMAIL, 7, 0.009)


def theiere(m, ton):
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.091),
            (0.015, 0.102),
            (0.047, 0.128),
            (0.094, 0.166),
            (0.144, 0.18),
            (0.197, 0.162),
            (0.239, 0.127),
            (0.254, 0.111),
        ],
        ton,
        ÉMAIL,
        27,
    )
    for y, r, t in ((0.034, 0.118, LIN), (0.075, 0.151, LIN), (0.244, 0.126, OR), (0.26, 0.119, LIN)):
        cercle(m, (0, y, 0), r, 0.008, t, ÉMAIL, 22, frontal=False)
    m.boule((0, 0.254, 0), (0.125, 0.042, 0.125), LIN, ÉMAIL, 21, 6)
    m.boule((0, 0.312, 0), (0.031, 0.041, 0.031), OR, LAITON, 13)
    m.courbe(
        [(-0.102, 0.067, 0), (-0.182, 0.105, 0), (-0.232, 0.177, 0), (-0.26, 0.244, 0), (-0.321, 0.262, 0)],
        [0.059, 0.056, 0.039, 0.028, 0.034],
        ton,
        ÉMAIL,
        15,
        lisser=True,
    )
    m.fut((-0.322, 0.262, 0), (-0.325, 0.263, 0), 0.025, 0.023, "4d2d23", BOIS, 14)
    m.courbe(
        [
            (0.116, 0.207, 0),
            (0.211, 0.246, 0),
            (0.257, 0.215, 0),
            (0.266, 0.148, 0),
            (0.221, 0.076, 0),
            (0.137, 0.058, 0),
        ],
        0.023,
        LIN,
        ÉMAIL,
        12,
        lisser=True,
    )
    for i in range(14):
        with m.repere(a=tau * i / 14 + 0.178):
            m.disque(0, 0.151, 0.178, 0.028, LIN, ÉMAIL, 4, 0.015)


def mignardise(m, col):
    for i, c in enumerate(("d7914f", LIN, "d19148")):
        m.couronne(0, 0.012 + 0.024 * i, 0, 0.082, 0.024, c, PATE, 11)
    for i in range(5):
        a = tau * i / 5
        m.boule((0.051 * sin(a), 0.076, 0.051 * cos(a)), (0.022, 0.016, 0.022), LIN, PATE, 7, 4)
    m.boule((0, 0.092, 0), (0.041, 0.045, 0.041), col, FRUIT, 9, 5)


def assiette(m, ton):
    for k, j in enumerate((0.341, 0.29, 0.198)):
        y = 0.078 + k * 0.259
        m.couronne(0, y, 0, j, 0.026, LIN, ÉMAIL, 24)
        cercle(m, (0, y + 0.016, 0), j - 0.007, 0.008, OR, LAITON, 24, frontal=False)
        n = (7, 5, 3)[k]
        for i in range(n):
            with m.repere(a=tau * i / n + k * 0.244):
                with m.repere(0, y + 0.012, j - 0.089):
                    mignardise(m, ton if (i + k) % 2 else MURE)
    m.couronne(0, 0.019, 0, 0.152, 0.036, OR, LAITON, 22)
    m.couronne(0, 0.366, 0, 0.021, 0.725, BRONZE, LAITON, 10)
    cercle(m, (0, 0.746, 0), 0.061, 0.012, OR, LAITON, 15)


def table(m, mode):
    ton = (MURE, SARCELLE, BLEU)[mode]
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.297),
            (0.053, 0.302),
            (0.119, 0.177),
            (0.286, 0.104),
            (0.549, 0.082),
            (0.647, 0.153),
            (0.689, 0.322),
        ],
        NOYER,
        BOIS,
        17,
    )
    for y in (0.2, 0.533):
        m.couronne(0, y, 0, 0.148 if y < 0.3 else 0.101, 0.044, OR, LAITON, 18)
    m.couronne(0, 0.718, 0, 0.746, 0.087, CHENE, BOIS, 41)
    cercle(m, (0, 0.736, 0), 0.742, 0.019, OR, LAITON, 44, frontal=False)
    m.couronne(0, 0.77, 0, 0.636, 0.018, ton, ÉTOFFE, 41)
    cercle(m, (0, 0.78, 0), 0.563, 0.009, LIN, ÉTOFFE, 46, frontal=False)
    for k in (-1, 1):
        with m.repere(0, 0.778, k * 0.46, k * pi * 0.49):
            tasse(m, ton)
    with m.repere(-0.299, 0.779, 0.071, -0.214):
        theiere(m, ton)
    with m.repere(0.236, 0.78, -0.079):
        if mode == 1:
            gateau(m, 0.221, FRAISE)
        else:
            m.couronne(0, 0.014, 0, 0.231, 0.028, LIN, ÉMAIL, 22)
            for i in range(3):
                with m.repere(a=tau * i / 3):
                    with m.repere(0, 0.026, 0.117):
                        mignardise(m, FRAISE if mode == 0 else "bc773d")


def feuille(m, p, longueur, largeur, angle, couleur, *, bas=0.23, petale=False):
    """Deux pans par demi-feuille et nervure prise dans la silhouette."""
    with m.repere(*p, angle):
        prev = None
        for t in (0.0, 0.361, 0.641, 1.0):
            e = largeur * (0.04 + sin(pi * t) ** 0.821)
            y = longueur * (0.162 * sin(pi * t) - bas * t)
            q = [(e * s, y + abs(s) * e * 0.316, t * longueur) for s in (-1, 0, 1)]
            if prev:
                for k in (0, 1):
                    ton = melange(couleur, (1.13 if k else 0.934) * (0.89 + t * 0.236))
                    m.face([prev[k], q[k], q[k + 1], prev[k + 1]], ton, PETALE if petale else LIMBE)
            prev = q


def glycine(m, n):
    r = Random(519 + n)
    for k in range(5):
        a = k * 2.381 + n
        u, w = 0.536 * cos(a), 0.426 * sin(a)
        v = r.uniform(-0.272, 0.126)
        m.courbe([(0, 0, 0), (0.38 * u, 0.082, 0.39 * w), (u, v, w)], [0.047, 0.032, 0.011], "633f23", BOIS)
        for j in range(8):
            f = 0.16 + j * 0.119
            feuille(
                m,
                (u * f, v * f, w * f),
                r.uniform(0.248, 0.417),
                r.uniform(0.068, 0.135),
                a + 2.42 * j,
                r.choice(("406939", "689732", "44783b", TILLEUL)),
                bas=r.uniform(-0.164, 0.773),
            )
        if k == 1 and n % 2:
            continue
        h = r.uniform(0.507, 1.107)
        m.courbe(
            [(u, v, w), (u + 0.06, v - h * 0.486, w - 0.04), (u, v - h, w + 0.012)],
            [0.015, 0.009, 0.004],
            "648642",
            LIMBE,
        )
        for j in range(38):
            t = j / 38
            e = (1.04 - t * 0.694) * r.uniform(0.102, 0.161)
            p = (u + 0.06 * sin(pi * t), v - h * t, w - 0.04 * sin(pi * t))
            a = j * 2.4 + n
            couleur = melange(LAVANDE[(k + n + j // 17) % 4], r.uniform(0.891, 1.19))
            feuille(m, p, e, e * 0.514, a, couleur, bas=0.805, petale=True)
            feuille(m, p, e * 0.725, e * 0.44, a + 0.239, melange(couleur, 1.381), bas=1.169, petale=True)


def boite(m, t):
    tour(
        m, (0, 0, 0), [(0, 0.102), (0.026, 0.126), (0.232, 0.126), (0.244, 0.111), (0.269, 0.108)], t, ÉMAIL, 17
    )
    m.couronne(0, 0.29, 0, 0.118, 0.049, BRONZE, LAITON, 18)
    cercle(m, (0, 0.316, 0), 0.087, 0.009, OR, LAITON, 14, frontal=False)
    m.boule((0, 0.332, 0), (0.04, 0.021, 0.04), CHENE, BOIS, 10)
    for j in range(4):
        with m.repere(a=tau * j / 4):
            m.disque(0, 0.13, 0.124, 0.066, LIN, ÉMAIL, 4, 0.013)
            m.disque(0, 0.132, 0.134, 0.033, OR, LAITON, 12, 0.023)


def armoire(m, n):
    niveaux = (0.118, 0.728, 1.231, 1.734, 2.239)
    tablette(m, 3.349, 2.284, niveaux, p=0.722)
    for j, v in enumerate(niveaux):
        for i in range(-4, 5):
            if j in (1, 3):
                with m.repere(i * 0.337, v, 0.108, 0.334 * i + n):
                    boite(m, (SARCELLE, MURE, BLEU, VERMILLON)[(n + j + i // 3) % 4])
            elif j == 2:
                if i % 2 == 0:
                    with m.repere(i * 0.598 / 2, v, 0.042, 0.113 * i):
                        theiere(m, (BLEU, LIN, SARCELLE)[(i + n) % 3])
            elif j == 0:
                if i in (-3, -1, 1, 3):
                    with m.repere(i * 0.364, v, 0):
                        linge(m, 0.572, 0.407, n=4)
            elif i in (-3, 3):
                bouquet(m, i * 0.376, v, 0, 0.406, teinte=BLEU, petales=LAVANDE)
            elif abs(i) < 2:
                with m.repere(i * 0.423, v, 0.066):
                    boite(m, MURE)


def desserte(m, n):
    comptoir(m, 5.483, caissons=5, haut=1.012, teinte=SARCELLE if not n else MURE)
    with m.repere(-1.531, 1.012, 0.046, -0.279):
        assiette(m, FRAISE if n == 0 else "ec9934")
    with m.repere(0.98, 1.012, -0.066, 0.402):
        gateau(m, 0.298, MURE if n == 0 else FRAISE)
    with m.repere(0.117, 1.012, -0.137):
        theiere(m, MURE if n == 0 else "428679")
    for i in (-1, 1):
        with m.repere(0.26 * i - 0.184, 1.012, 0.222, 0.102 + i):
            tasse(m, SARCELLE if i < 0 else BLEU)
    for k in (-1, 1):
        with m.repere(2.218 * k, 1.012, -0.109):
            if k < 0:
                bouquet(
                    m,
                    0,
                    0,
                    0,
                    0.426,
                    teinte=MURE if n else LIN,
                    petales=LAVANDE if n else (LIN, "f6a663", FRAISE),
                )
            else:
                bouilloire(m, n)
    for k in range(5):
        with m.repere(1.539 + 0.089 * k, 1.012, 0.294):
            m.couronne(0, 0.042, 0, 0.044, 0.083, LIN, ÉMAIL, 12)
            m.couronne(0, 0.084, 0, 0.035, 0.004, "a77238", ÉMAIL, 12)


def console(m, n):
    pietement(m, 3.671, 0.848, 0.956)
    for k in (-1, 1):
        with m.repere(k * 1.351, 0.956, 0, -0.624 * k):
            if k < 0:
                bouilloire(m, 2)
            else:
                linge(m, n=5)
    for k in range(-2, 3):
        with m.repere(k * 0.329, 0.956, -0.124, 0.016 * k):
            boite(m, (MURE, BLEU, SARCELLE, "bc7937", LIN)[k + n - 1])
        with m.repere(k * 0.329, 0.956, 0.194, 0.461):
            tasse(m, BLEU)


def treille(d, x, y, z):
    m = d.lot("Glycines")
    h = y + 3.831
    for s in (-1, 1):
        u = x + s * 3.017
        for k in (-1, 1):
            v = z + 0.864 * k
            d.pilier(u, v, 0.155, 3.86, y=y, n=8)
            m.couronne(u, y + 1.876, v, 0.101, 3.812, NOYER, BOIS, 14)
            for t, r in ((0.108, 0.163), (0.236, 0.137), (1.116, 0.13), (3.217, 0.129), (3.62, 0.175)):
                m.couronne(u, y + t, v, r, 0.042 if t > 0.2 else 0.214, OR if t > 0.2 else BRONZE, LAITON, 15)
            m.poutre((u, h - 0.707, v), (u - s * 0.752, h - 0.036, v), 0.106, CHENE, BOIS)
            m.courbe(
                [(u + 0.108 * cos(t * 0.375), y + 0.061 * t, v + 0.113 * sin(t * 0.375)) for t in range(63)],
                0.026,
                "586335",
                BOIS,
            )
            for j in range(27):
                a = j * 0.823 + k
                feuille(
                    m,
                    (u + 0.102 * cos(a), y + 0.134 * j, v + 0.102 * sin(a)),
                    0.221,
                    0.084,
                    1.571 - a,
                    "698834" if j % 2 else "39653a",
                    bas=0.36,
                )
        m.bloc((x, h, z + s * 0.864), (7.244, 0.176, 0.162), NOYER, BOIS)
        m.bloc((x, h - 0.021, z + s * 0.956), (7.107, 0.046, 0.024), OR, LAITON)
        for j in range(-4, 5):
            u = x + 0.784 * j
            if s == 1:
                m.bloc((u, h + 0.13, z), (0.124, 0.127, 2.771), CHENE, BOIS)
            n = (j + 2 * s) % 5
            d.serie("Glycine" + str(n), (u, h + 0.08, z + s * 1.112), s * 1.042 + j * 2.214, glycine, n)
    for j in (-1, 0, 1):
        suspension(
            d,
            x + j * 1.568,
            z,
            h - 0.74 if j else h - 0.963,
            h + 0.102,
            taille=0.509 if j else 0.636,
            teinte="ffc28b",
            rayon=5.81,
            niveau=1.626,
        )


def construire(cle):
    b = Maison(cle)
    d = b.d
    x, z, y = b.cx, b.cz, ETAGE
    m = d.lot("Salon")
    carpette(m, x, y + 0.015, z, 8.118, 4.538, "305551", "cc9e58")
    treille(d, x, y, z)
    for k in (-1, 1):
        a = 0 if k > 0 else pi
        n = 1 if k > 0 else 0
        installer(d, "Desserte" + str(n), (x, y, z + 0.487 * k), a, (5.482, 1.682, 1.008), desserte, n)
        installer(
            d,
            "Armoire" + str(n),
            (x + 11.553 * k, y, z - 0.147 * k),
            pi * 0.5 * k,
            (3.387, 2.38, 0.73),
            armoire,
            n,
        )
        installer(d, "Tisanes" + str(n), (x, y, z + 7.437 * k), pi - a, (3.663, 1.374, 0.868), console, n)
        pot(d, x + 11.128 * k, z - 6.871 * k, y=y, choix=n, angle=1.285 * k)
        pot(d, x + 11.01 * k, z + 3.161 * k, y=y, choix=3, angle=0.319 * k)
        pot(d, x + 2.691 * k, z - 7.261 * k, y=y, choix=0 if k > 0 else 3)
        for j, (u, v, t) in enumerate(((8.018, 0.146, 0.11), (8.652, -5.401, -1.774), (4.342, -4.857, 0.206))):
            mode = (n + j) % 3
            angle = a + t
            u, v = x + k * u, z + k * v
            carpette(
                m,
                u,
                y + 0.016,
                v,
                3.951 if j == 1 else 2.495,
                2.591 if j == 1 else 3.977,
                ("7e3b50", "326d6f", "284765")[mode],
                "ebc68a",
                centre=False,
            )
            d.serie("The" + str(mode), (u, y, v), angle, table, mode)
            d.pilier(u, v, 0.745, 1.076, y=y, n=23)
            for s in (-1, 1):
                installer(
                    d,
                    "Fauteuil" + str(mode),
                    (u - 1.312 * s * sin(angle), y, v + 1.312 * s * cos(angle)),
                    angle + (pi if s > 0 else 0) - 0.138 * s,
                    (0.858, 1.254, 0.872),
                    fauteuil,
                    (MURE, SARCELLE, BLEU)[mode],
                )
            if j < 2:
                suspension(d, u, v, y + 3.022, PLAFOND, taille=0.737, teinte="ffca97", niveau=2.18, rayon=6.131)
    b.repere("Buffet", 0.371, 2.131)
    b.repere("Gâteaux", -1.466, -2.361)
    b.repere("Vaisselle", 9.431, -0.832)
    b.repere("Glycines", 4.512, 1.618)
    b.repere("Tisanes", 0.312, 5.94)
    b.repere("Fauteuils", -5.95, 4.817)
    for v in (
        ("hall", (4.621, 6.634), (-0.346, 2.128, 0.162), 64),
        ("desserte", (0.126, 3.945), (-0.17, 1.875, 0), 58),
        ("glycines", (2.381, 2.181), (1.142, 3.263, 1.262), 56),
        ("service", (5.252, 1.189), (7.918, 0.991, 0.123), 55),
        ("tasse", (-6.827, -0.024), (-8.069, 0.833, 0.094), 52),
        ("fruit", (-1.493, 1.902), (-1.491, 1.372, 0.579), 51),
        ("theiere", (0.873, 1.949), (0.101, 1.137, 0.448), 46),
        ("mur", (-9.414, 1.076), (-11.48, 1.432, 0.141), 56),
        ("fenetre", (-8.386, 3.064), (-8.788, 1.502, 7.287), 64),
        ("salon", (5.872, -2.027), (6.992, 1.343, -5.271), 62),
        ("boites", (-0.121, 5.631), (-0.061, 1.101, 7.36), 51),
        ("revers", (-3.48, -6.381), (0.273, 2.083, 0.483), 67),
        ("flanc", (-9.622, -2.765), (1.887, 1.88, 0.521), 65),
        ("table", (-5.834, 4.274), (-4.37, 0.885, 4.75), 55),
    ):
        b.vue(*v)
    return d
