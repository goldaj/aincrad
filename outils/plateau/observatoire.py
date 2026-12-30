"""Objets d'étude de la galerie vitrée, dispositif décoratif sans commande de jeu."""

from math import tau, pi, sin, cos
from maillage import BOIS, LAITON, ÉMAIL, LAMPE
from profils import tour, cercle
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, pietement, parchemin, bouquet, carpette, coffre
from marqueterie_lac import ENCRE, MIEL, JADE, EAU, NACRE
from hotellerie import fauteuil, installer, clef, tabouret
from plantes_logis import pot
from chambres_auberge import armillaire, poste
from interieur_horloger import longue_vue
from clepsydre import eau, jet
from maquette_jardin import jardin
from rive_pavillon import feuillage

VIN = "894047"
CELADON = "9dd2bb"
CORAIL = "d3603d"


def quadrant(m):
    """Arc gradué avec alidade et fil à plomb, posé sur son chevalet."""
    r = 0.571
    for s in (-1, 1):
        m.poutre((s * 0.378, 0.024, 0.054), (0, 0.788, 0.0), 0.044, NOYER)
        m.taille_douce((s * 0.361, 0.034, 0), (0.116, 0.069, 0.422), CHENE, BOIS, coupe=0.029)
        m.poutre((s * 0.359, 0.057, -0.184), (0, 0.788, 0), 0.032, BRONZE, LAITON)
    m.poutre((-0.37, 0.192, 0.032), (0.37, 0.192, 0.032), 0.046, NOYER)
    with m.repere(0, 0.841, 0.13):

        def p(t, f=1, y=0):
            return r * f * sin(t), -r * f * cos(t), y

        m.disque(0, 0, -0.071, 0.041, BRONZE, LAITON, 12, 0.218)
        for t in (-pi * 0.25, 0, pi * 0.25):
            m.poutre((0, 0, 0), p(t), 0.039, MIEL, LAITON)
        for k in range(90):
            t = (k - 45) * pi / 180
            q = t + pi / 180
            m.face([p(t, 0.778), p(t), p(q), p(q, 0.778)], ENCRE, ÉMAIL)
            m.poutre(
                p(t, 0.82 if k % 10 == 0 else 0.883 if k % 5 == 0 else 0.939, 0.016),
                p(t, 0.994, 0.016),
                0.005 if k % 5 else 0.009,
                NACRE,
                LAITON,
            )
        for f in (0.776, 0.993):
            pts = [p((i - 12) * pi / 48, f) for i in range(25)]
            m.courbe(pts, [0.014] * 25, OR, LAITON, 6)
        for t, b, ton in [(0.352, 0.041, OR), (-0.173, 0.078, BRONZE)]:
            m.fut(p(t, -0.074, b), p(t, 1.08, b), 0.016, 0.016, ton, LAITON, 9)
            for u in (-0.11, 1.013):
                m.fut(p(t, u, b), p(t, u + 0.086, b), 0.032, 0.036, ENCRE, ÉMAIL, 11)
        m.fut((0, 0, 0.088), (0, -0.623, 0.088), 0.003, 0.003, BRONZE, LAITON, 5)
        m.fut((0, -0.612, 0.088), (0, -0.671, 0.088), 0.028, 0.002, OR, LAITON, 9)
        m.disque(0.0, 0, 0.093, 0.051, OR, LAITON, 13, 0.063)
        m.disque(0.0, 0, 0.128, 0.029, JADE, ÉMAIL, 11, 0.016)


def banc_eau(m, e):
    """Trois récipients, deux déversoirs, réglette du flotteur. Cotes relatives au plateau de l'établi."""
    pietement(m, 5.637, 1.59, 0.898, CHENE)
    m.taille_douce((0, 0.477, -0.069), (4.966, 0.665, 1.166), NOYER, BOIS, coupe=0.063)
    for s in (-1, 1):
        for j in range(6):
            with m.repere((j - 2.5) * 0.8, 0.489, s * 0.569 - 0.069, pi if s < 0 else 0):
                for v in (-0.142, 0.142):
                    m.taille_douce((0, v, 0.034), (0.781, 0.266, 0.088), CHENE, BOIS, k=2, coupe=0.037)
                    m.taille_douce((0, v, 0.077), (0.674, 0.179, 0.038), ENCRE, BOIS, k=2, coupe=0.025)
                    m.disque(0, v, 0.113, 0.048, OR, LAITON, 10, 0.052)
                    for k in (-1, 1):
                        m.disque(k * 0.264, v, 0.101, 0.019, MIEL, LAITON, 8, 0.014)
    with m.repere(y=0.9), e.repere(y=0.9):
        m.taille_douce((0.002, 0.036, 0.0), (3.412, 0.061, 1.263), NOYER, BOIS, coupe=0.093)
        for i in range(3):
            x = (i - 1) * 1.047
            h = 0.544 + (2 - i) * 0.459
            with m.repere(x, 0.0, 0), e.repere(x, 0.0, 0):
                tour(
                    m,
                    (0, 0, 0),
                    [
                        (0.059, 0.405),
                        (0.094, 0.423),
                        (0.13, 0.351),
                        (0.161, 0.183),
                        (h - 0.344, 0.112),
                        (h - 0.276, 0.31),
                        (h - 0.22, 0.34),
                        (h - 0.041, 0.433),
                        (h + 0.013, 0.43),
                        (h + 0.014, 0.409),
                        (h - 0.082, 0.378),
                        (h - 0.19, 0.28),
                    ],
                    (ENCRE, EAU, VIN)[i],
                    ÉMAIL,
                    33,
                )
                m.couronne(0, h - 0.172, 0, 0.323, 0.044, "246579", ÉMAIL, 29)
                for y, r, t in [
                    (0.103, 0.389, 0.024),
                    (0.146, 0.241, 0.021),
                    (h - 0.301, 0.263, 0.021),
                    (h - 0.244, 0.341, 0.015),
                    (h - 0.081, 0.42, 0.009),
                    (h + 0.013, 0.421, 0.023),
                ]:
                    cercle(m, (0, y, 0), r, t, OR, LAITON, 29, frontal=False, pans=6)
                eau(e, 0.389, h - 0.044)
                for s in (-1, 1):
                    m.couronne(0, h * 0.5 + 0.229, s * 0.351, 0.026, h + 0.342, BRONZE, LAITON, 9)
                    m.boule((0, h + 0.407, s * 0.351), (0.046, 0.052, 0.045), OR, LAITON, 9, 5)
                    m.bloc((0, h + 0.028, s * 0.372), (0.123, 0.697, 0.031), NACRE, ÉMAIL)
                    for j in range(23):
                        m.bloc(
                            (s * 0.011, h - 0.253 + j * 0.026, s * 0.389),
                            (0.093 if j % 5 == 0 else 0.041, 0.006, 0.008),
                            ENCRE,
                            ÉMAIL,
                        )
                m.poutre((0, h + 0.311, -0.364), (0, h + 0.311, 0.364), 0.039, OR, LAITON)
                m.boule((0, h - 0.037, 0), (0.153, 0.083, 0.153), MIEL, LAITON, 17, 7)
                m.couronne(0, h + 0.222, 0, 0.017, 0.517, BRONZE, LAITON, 10)
                m.boule((0, h + 0.486, 0), (0.054, 0.061, 0.054), CELADON, ÉMAIL, 11, 6)
                m.poutre((0, h + 0.118, 0), (0.12, h + 0.118, 0.419), 0.013, OR, LAITON)
                m.fut((0.011, h + 0.117, 0.412), (0.15, h + 0.117, 0.412), 0.003, 0.027, CORAIL, ÉMAIL, 8)
                if i < 2:
                    p = (0.563, h - 0.086, 0)
                    m.fut((0.352, h - 0.105, 0), p, 0.051, 0.041, MIEL, LAITON, 12)
                    m.fut((0.521, h - 0.09, 0), p, 0.057, 0.058, OR, LAITON, 12)
                    jet(e, p, (0.802, h - 0.512, 0), 0.019, 0.032, n=13)
        with m.repere(2.237, 0, -0.151, -0.15):
            quadrant(m)
        with m.repere(-2.187, 0, -0.185, 0.146):
            parchemin(m, 0, 0, 0, 0.412, 0.311, enluminure=True)
        m.taille_douce((-2.256, 0.231, -0.64), (0.919, 0.462, 0.086), NOYER, BOIS, k=2, coupe=0.047)
        for i in range(4):
            with m.repere(-2.555 + 0.208 * i, 0.326, -0.571):
                m.disque(0, 0.026, -0.008, 0.014, OR, LAITON, 8, 0.069)
                clef(m, 0.167 + 0.027 * i)


def corolle(m):
    """Lustre à lys. La cage de chaque fleur s'ouvre autour d'un verre opalin."""
    r = 1.531
    m.couronne(0, 1.786, 0, 0.046, 3.575, BRONZE, LAITON, 10)
    tour(
        m,
        (0, 0, 0),
        [
            (-0.863, 0.047),
            (-0.59, 0.198),
            (-0.297, 0.213),
            (-0.18, 0.368),
            (0.061, 0.296),
            (0.14, 0.211),
            (0.341, 0.148),
            (0.442, 0.093),
            (1.422, 0.064),
            (1.552, 0.212),
            (1.647, 0.189),
            (1.711, 0.063),
        ],
        EAU,
        ÉMAIL,
        18,
    )
    for y, p in ((-0.252, 0.35), (0.066, 0.313), (1.596, 0.216)):
        m.couronne(0, y, 0, p, 0.071, OR, LAITON, 16)
    for h in (0.014, 0.168):
        cercle(m, (0, h, 0), r, 0.034, OR, LAITON, 32, frontal=False, pans=6)
    for i in range(8):
        t = tau * i / 8
        with m.repere(a=t):
            m.courbe(
                [(0, 0.074, 0.187), (0, -0.302, 0.78), (0, -0.258, 1.139), (0, 0.069, r), (0, 0.218, r + 0.218)],
                [0.046, 0.043, 0.036, 0.041, 0.045],
                BRONZE,
                LAITON,
                8,
            )
            m.poutre((0, -0.101, r), (0, 0.182, r), 0.071, OR, LAITON)
            if not i % 2:
                m.fut((0, 1.652, 0), (0, 0.164, r), 0.021, 0.021, MIEL, LAITON, 7)
            with m.repere(0, 0.219, r + 0.214):
                m.boule((0, 0.183, 0), (0.134, 0.216, 0.134), "fff4c2", LAMPE, 9, 6)
                for j in range(6):
                    with m.repere(a=tau * j / 6):
                        pts = [(0, -0.023, 0), (0.084, 0.171, 0.117), (0, 0.296, 0.214), (-0.084, 0.171, 0.117)]
                        for k in range(4):
                            m.face([pts[k - 1], pts[k], (0, 0.157, 0.15)], NACRE if j % 2 else CELADON, ÉMAIL)
                        m.fut((0, 0.014, 0), (0, 0.29, 0.208), 0.019, 0.009, OR, LAITON, 6)
                tour(
                    m,
                    (0, -0.313, 0),
                    [(0, 0.044), (0.129, 0.097), (0.225, 0.053), (0.29, 0.103), (0.326, 0.135)],
                    OR,
                    LAITON,
                    9,
                )
            with m.repere(0, -0.403, r):
                m.fut((0, 0.363, 0), (0, 0.083, 0), 0.011, 0.011, OR, LAITON, 6)
                m.boule((0, 0.001, 0), (0.067, 0.126, 0.069), JADE, ÉMAIL, 7, 5)
    m.boule((0, -0.815, 0), (0.177, 0.311, 0.177), "bae3ed", LAMPE, 14, 7)


def guéridon(m):
    pietement(m, 1.08, 0.67, 0.514)
    bouquet(m, -0.192, 0.514, -0.094, 0.316, teinte=EAU)
    with m.repere(0.203, 0.516, 0.021, -0.131):
        parchemin(m, 0, 0, 0, 0.191, 0.179, ouvert=False, teinte=VIN)


def repos(d, x, y, z, a=0.0):
    for k in (-1, 1):
        p = (x + k * 1.231 * cos(a), y, z + k * 1.231 * sin(a))
        installer(d, "Banquette", p, a + k * 0.274, (1.209, 1.134, 0.909), fauteuil, EAU, largeur=1.209)
    installer(d, "Gueridon", (x, y, z), a, (1.083, 0.906, 0.672), guéridon)


def panier(m, style):
    # La console ramène la largeur de la jardinière au diamètre du fût intérieur.
    tour(
        m,
        (0, 0, 0),
        [(2.665, 0.189), (2.723, 0.222), (2.865, 0.231), (2.987, 0.429), (3.001, 0.482), (3.052, 0.477)],
        BRONZE,
        LAITON,
        22,
    )
    for h, r in ((2.687, 0.214), (2.862, 0.249), (3.042, 0.488)):
        cercle(m, (0, h, 0), r, 0.019, MIEL, LAITON, 22, frontal=False)
    m.couronne(0, 3.319, 0, 0.603, 0.16, NOYER, BOIS, 24)
    feuillage(m, style)


def ameubler(d, x, z, haut):
    m = d.lot("Cabinets")
    e = d.lot("EauLogis")
    for i, (u, v, c) in enumerate(
        (
            (-11.879, 5.11, 1),
            (-6.049, 5.11, 0),
            (-11.879, -5.141, 0),
            (0.0, -5.141, 2),
            (11.879, -5.141, 2),
            (18.12, 0, 1),
        )
    ):
        d.serie("Jardiniere" + str(c), (x + u, 0.952 + 0.214 * (i % 3), z + v), 0.462 * i, panier, c)
    installer(d, "Maquette", (x - 10.685, 0, z - 0.312), 0, (6.927, 1.513, 3.331), jardin)
    with m.repere(x + 10.744, 0, z - 1.153), e.repere(x + 10.744, 0, z - 1.153):
        banc_eau(m, e)
    d.bloc((x + 10.744, 1.337, z - 1.153), (5.637, 2.674, 1.59))
    for j in (9.539, 12.631):
        installer(d, "Assise", (x + j, 0, z + 0.349), 0, (0.523, 0.571, 0.493), tabouret)
    for k in (-1, 1):
        d.serie("Lustre", (x + 10.147 * k, 10.077, z - 0.351), k * 0.337, corolle)
        d.lumiere((x + 10.147 * k, 9.713, z - 0.351), "ffdfb1" if k < 0 else "ffebc1", 10.831, 4.637)
    d.lumiere((x - 10.176, 3.171, z + 0.411), "b0ebff", 5.388, 1.916)
    d.lumiere((x + 11.406, 3.116, z + 0.412), "ffd2a1", 5.439, 2.044)
    repos(d, x - 8.921, 0, z - 7.386)
    repos(d, x + 14.543, 0, z - 7.413)
    repos(d, x - 14.611, 0, z + 7.396, pi)
    repos(d, x - 11.167, haut, z + 7.328, pi)
    repos(d, x + 13.217, haut, z - 7.261)
    for a, b, y, t in [
        (-8.914, -6.431, 0, VIN),
        (14.564, -6.429, 0, EAU),
        (-14.61, 6.388, 0, ENCRE),
        (-11.134, 6.479, haut, VIN),
        (13.247, -6.522, haut, EAU),
    ]:
        carpette(m, x + a, y + 0.007, z + b, 4.12, 2.824, t, "d8ad62")
    for j, (u, v, y, k) in enumerate(
        (
            (-19.71, 3.676, 0, 1),
            (-19.819, -6.894, 0, 0),
            (-12.28, -7.23, 0, 3),
            (-6.218, -7.319, 0, 1),
            (3.819, -7.32, 0, 0),
            (11.876, -7.128, 0, 2),
            (19.736, -6.94, 0, 1),
            (19.966, 6.921, 0, 0),
            (6.433, 7.592, 0, 3),
            (-8.063, 7.17, 0, 0),
            (-2.936, 7.263, 0, 3),
            (-16.312, 4.859, 0, 2),
            (-19.889, 6.991, haut, 0),
            (-15.348, 7.168, haut, 2),
            (-8.722, 7.291, haut, 3),
            (-19.863, -6.991, haut, 1),
            (-6.571, -7.298, haut, 2),
            (4.683, -7.391, haut, 0),
            (10.867, -7.491, haut, 3),
            (15.656, -7.36, haut, 2),
            (19.639, 7.029, haut, 0),
        )
    ):
        pot(d, x + u, z + v, y=y, choix=k, angle=j * 0.873)
    # Pivots visuels, vides ménagés au droit de la main courante et des vues de la carte.
    for u, v, angle in [
        (-11.153, -6.953, 0.101),
        (6.994, -7.009, -0.123),
        (-19.417, 2.111, -pi / 2 + 0.033),
        (19.376, -3.272, pi / 2 - 0.078),
    ]:
        installer(d, "Lunette", (x + u, haut, z + v), angle, (1.482, 2.131, 1.607), longue_vue)
    for u, v, angle in ((-15.484, -7.376, 0.0), (2.943, 7.302, pi), (-2.313, -7.33, 0.0)):
        installer(d, "Poste", (x + u, haut, z + v), angle, (2.044, 1.306, 0.824), poste, cartes=True)
    for u, v, y in ((-6.952, 7.182, haut), (19.863, 3.618, haut), (7.469, -7.252, 0.0)):
        installer(d, "Armillaire", (x + u, y, z + v), 0, (1.261, 2.12, 1.261), armillaire)
    for u, v, a in ((-19.748, -2.712, -pi * 0.5), (-13.444, -7.291, 0.0), (0.742, 7.427, pi)):
        installer(d, "Coffret", (x + u, haut, z + v), a, (0.961, 0.531, 0.535), coffre)
    for v in (-6.104, 6.113):
        for u in (-12.15, -3.84, 4.711, 15.292):
            if u > 8 and v > 0:
                continue
            d.lumiere((x + u, haut + 2.32, z + v), "ffcf92", 6.419, 1.493)
