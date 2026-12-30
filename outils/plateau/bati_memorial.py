"""Petite terrasse gravée. Pierre de l'arrivée, volutes, cierges de pierre et haut fût."""

from math import pi

from maillage import GRÈS, LAITON, PLEIN, melange
from bati_plan import PIED_STELE
from bati_relief import chanfrein
from profils import rinceau, tour, cercle, proportionner

IVOIRE = "f1ead3"
OCRE = "c3aa91"
CUIT = "a57962"
MARBRE = "c8ba9e"
CHAMP = "cec3a7"
FILET = "ded0a6"
OR = "bd945b"
OMBRE = "564c42"
BRONZE = "775739"


def base(m):
    """Quatre marches de 147 mm. La profondeur du giron se lit aux deux extrémités."""
    for i in range(4):
        t = 4.376 - 0.427 * i
        y = 0.147 * (i + 1)
        chanfrein(
            m,
            (0, (y - 0.241) / 2, (t - 3.073) / 2),
            (5.926, y + 0.241, t + 3.073),
            ("cec3ac", "e1d6bc", "eadfca", IVOIRE)[i],
            GRÈS,
            0,
            0.011,
        )
        if m.lisible:
            chanfrein(m, (0, y - 0.029, t + 0.001), (5.923, 0.047, 0.034), IVOIRE, GRÈS, 0, 0.009)
            m.bloc((0, y - 0.064, t + 0.001), (5.92, 0.012, 0.014), OCRE, GRÈS)
    # Les côtés restent un ressaut visible. La volée sud est ouverte.
    for s in (-1, 1):
        m.bloc((s * 2.965, 0.267, -0.221), (0.062, 0.44, 5.682), OCRE, GRÈS)
        chanfrein(m, (s * 2.324, 0.596, -0.019), (1.205, 0.132, 6.072), MARBRE, GRÈS, 2, 0.017)
        if m.lisible:
            m.bloc((s * 1.72, 0.637, -0.051), (0.033, 0.048, 5.991), IVOIRE, GRÈS)
            m.bloc((s * 2.891, 0.657, -0.051), (0.027, 0.018, 5.991), FILET, LAITON)
        # Le pinacle aval repose sur une console engagée dans le deuxième giron.
        chanfrein(m, (s * 2.504, 0.411, PIED_STELE), (0.508, 0.502, 0.51), MARBRE, GRÈS, 1, 0.027)
        for z, h in ((-2.656, 0.858), (PIED_STELE, 1.0)):
            with m.repere(s * 2.504, 0.662, z):
                debut = len(m.sommets)
                pinacle(m)
                proportionner(m, debut, (0.672, h, 0.672), pivot=(s * 2.504, 0.662, z))
    if m.lisible:
        for i in range(7):
            x = (i - 3) * 0.463
            m.bloc((x, 0.585, 2.966), (0.016, 0.006, 0.267), OCRE, GRÈS)


def pinacle(m):
    for y, h, w, teinte in [
        (0.084, 0.169, 0.737, MARBRE),
        (0.234, 0.142, 0.631, OMBRE),
        (0.326, 0.048, 0.686, IVOIRE),
        (0.525, 0.354, 0.466, OCRE),
        (0.723, 0.072, 0.63, MARBRE),
    ]:
        chanfrein(m, (0, y, 0), (w, h, w), teinte, GRÈS, 0, 0.009)

    def coins(r, y):
        return [(s * r, y, k * r) for s, k in ((-1, -1), (-1, 1), (1, 1), (1, -1))]

    a, b, c = coins(0.175, 0.749), coins(0.278, 0.927), coins(0.166, 2.014)
    for i in range(4):
        j = (i + 1) % 4
        m.face([a[i], a[j], b[j], b[i]], OCRE, GRÈS)
        m.face([b[i], b[j], c[j], c[i]], melange(IVOIRE, (0.875, 0.984, 1.0, 0.932)[i]), PLEIN)
        m.face([c[i], c[j], (0, 2.184, 0)], IVOIRE, GRÈS)
        if m.pres:
            m.poutre(b[i], c[i], 0.012, FILET, LAITON)


def console(m, s):
    """Sur la face haute, creux des palmes, nervure effilée et bord poli.

    Les cotes sont celles de la pierre en mètres, vues du haut. Une ligne
    montante en S rassemble la feuille double et deux retours sur le chant.
    """
    if not m.lisible:
        return

    def palme(trait, w):
        debut = len(m.sommets)
        lits = (
            (0.660, w * 1.18, "605946", 0.0),
            (0.688, w * 0.74, "aba88b", -0.003),
            (0.717, w * 0.31, "edeacf", -0.47 * w),
        )
        for h, rayon, ton, dx in lits[: 3 if m.pres else 2]:
            v = [(s * (u + dx), h, z) for u, z in trait]
            rinceau(m, v, rayon, ton, GRÈS, n=7 if m.pres else 5, pas=10 if m.pres else 5)
        proportionner(m, debut, (1.0, 0.43, 1.0), pivot=(0.0, 0.661, 0.0))

    palme(
        [
            (2.12, 2.28),
            (1.82, 2.31),
            (1.759, 1.79),
            (1.965, 1.493),
            (2.15, 1.233),
            (2.551, 1.034),
            (2.414, 0.456),
            (2.343, 0.104),
            (2.176, 0.297),
            (2.202, 0.68),
        ],
        0.082,
    )
    palme(
        [
            (2.19, 0.652),
            (2.227, 0.884),
            (2.108, 1.266),
            (1.972, 1.014),
            (1.866, 0.817),
            (1.969, 0.573),
            (1.998, 0.717),
            (2.015, 0.819),
            (2.124, 0.834),
            (2.147, 0.717),
        ],
        0.076,
    )
    palme(
        [
            (1.845, 0.715),
            (1.728, 0.96),
            (1.895, 1.353),
            (2.086, 1.15),
        ],
        0.045,
    )
    palme(
        [
            (2.627, 0.69),
            (2.598, 0.786),
            (2.67, 1.003),
            (2.508, 1.172),
            (2.298, 1.386),
            (2.572, 1.528),
            (2.552, 1.29),
        ],
        0.057,
    )
    palme(
        [
            (2.635, 1.083),
            (2.874, 1.034),
            (2.82, 0.513),
            (2.651, 0.55),
            (2.547, 0.572),
            (2.545, 0.7),
            (2.579, 0.723),
        ],
        0.05,
    )
    palme(
        [
            (2.842, 1.144),
            (2.921, 1.36),
            (2.815, 1.505),
            (2.7, 1.325),
            (2.641, 1.231),
            (2.621, 1.13),
            (2.518, 1.183),
        ],
        0.05,
    )
    palme(
        [
            (2.076, 2.302),
            (2.302, 2.335),
            (2.362, 1.906),
            (2.16, 1.877),
            (2.019, 1.858),
            (2.063, 2.01),
            (2.098, 1.954),
        ],
        0.069,
    )
    if m.pres:
        palme([(2.114, 0.363), (2.098, 0.194), (2.156, 0.099), (2.222, 0.111)], 0.033)
        palme([(2.531, 1.643), (2.465, 1.5), (2.298, 1.543), (2.254, 1.705)], 0.04)
        palme([(2.842, 1.118), (2.796, 1.283), (2.708, 1.057), (2.594, 1.16)], 0.034)
        for a, b in [(2.292, 0.173), (2.141, 2.441), (2.39, 1.663)]:
            tour(
                m,
                (s * a, 0.66, b),
                [(0, 0.036), (0.012, 0.025), (0.018, 0.009)],
                OR,
                LAITON,
                9,
            )


def fleuron(m, x, y, z):
    n = m.echelle(12, 9, 5)
    tour(
        m,
        (x, y, z),
        [
            (0, 0.134),
            (0.117, 0.089),
            (0.243, 0.056),
            (0.295, 0.091),
            (0.339, 0.13),
            (0.476, 0.097),
            (0.584, 0.027),
        ],
        BRONZE,
        LAITON,
        n,
    )
    if m.lisible:
        cercle(m, (x, y + 0.354, z), 0.132, 0.014, OR, LAITON, n, frontal=False)


def pierre(m):
    """La face porte un cartouche en retrait. Aucune inscription canonique supposée."""
    for y, h, w, d, c in [
        (0.739, 0.372, 3.54, 3.181, OCRE),
        (0.941, 0.121, 3.376, 3.041, CHAMP),
        (1.932, 1.952, 3.207, 2.77, MARBRE),
        (2.93, 0.112, 3.391, 2.872, OCRE),
        (3.029, 0.146, 3.427, 2.974, CHAMP),
    ]:
        chanfrein(m, (0, y, -1.767), (w, h, d), c, GRÈS, 0, 0.019)
    for s in (-1, 1):
        for t in (-1, 1):
            fleuron(m, s * 1.543, 3.092, -1.767 + t * 1.33)

    # Parement incliné. L'encadrement et la plaque sont solidaires de ce plan.
    def p(x, y, e=0):
        return x, 0.78 + y, -0.044 - y * 0.164 + e

    for s in (-1, 1):
        q = [p(0, 0), p(s * 1.584, 0), p(s * 1.584, 2.086), p(0, 2.086)]
        m.face(q[::s], "ccc1ac", PLEIN)
        q = [p(s * 1.584, 0), (s * 1.584, 0.78, -0.443), (s * 1.584, 2.866, -0.443), p(s * 1.584, 2.086)]
        m.face(q[::s], MARBRE, GRÈS)
        if not m.lisible:
            continue
        for u, w in [(1.513, 0.014), (1.366, 0.016), (1.324, 0.007)]:
            m.poutre(p(u * s, 0, 0.002), p(u * s, 2.086, 0.002), w, FILET, LAITON)
        for i in range(17):
            h = 0.036 + i * 0.119
            a, b, c = p(s * 1.488, h, 0.008), p(1.379 * s, h + 0.059, 0.008), p(s * 1.488, h + 0.118, 0.008)
            m.face([a, b, c][::-s], OCRE, GRÈS)
            m.poutre(a, b, 0.017, IVOIRE, GRÈS)
            m.poutre(b, c, 0.017, OMBRE, GRÈS)
    if not m.lisible:
        return
    for y in (0.072, 0.145, 1.811, 1.985):
        m.poutre(p(-1.305, y), p(1.305, y), 0.014, OCRE, GRÈS)
    # Titres du projet, sans restituer des caractères illisibles sur l'image.
    from lettrage import ligne

    ligne(m, p, "AINCRAD", (0.0, 1.679), 1.606, 0.204, OMBRE, IVOIRE, 1.29)
    ligne(m, p, "CITÉ DU DÉPART", (0.0, 1.376), 1.866, 0.137, BRONZE, IVOIRE, 1.16)
    if not m.pres:
        return
    for i, nom in enumerate(
        ("Grande place et tour-horloge", "Palais du Fer Noir", "Allée du marché", "Église et ruelles de la Cité")
    ):
        ligne(m, p, nom, (0.0, 1.109 - i * 0.156), 2.073, 0.089, OMBRE, IVOIRE, 1.108)
    ligne(m, p, "PREMIER ÉTAGE", (0.0, 0.286), 1.253, 0.076, BRONZE, IVOIRE, 1.203)


def aiguille(m):
    """Fût octogonal à panneaux. Les angles répondent à ceux de la tour-horloge."""
    with m.repere(z=-1.767):
        m.taille_douce((0, 3.126, 0), (2.694, 0.114, 2.694), MARBRE, GRÈS, coupe=0.228)
        if m.lisible:
            for j in range(4):
                with m.repere(a=j * pi / 2):
                    for i in range(-9, 10):
                        m.bloc((i * 0.119, 3.196, 1.255), (0.062, 0.134, 0.161), IVOIRE, GRÈS)
        m.taille_douce((0, 3.341, 0), (2.63, 0.153, 2.63), OCRE, GRÈS, coupe=0.21)
        for j in range(4):
            with m.repere(a=j * pi / 2):
                m.face(
                    [
                        (-1.217, 3.403, 1.217),
                        (1.217, 3.403, 1.217),
                        (0.856, 4.815, 0.856),
                        (-0.856, 4.815, 0.856),
                    ],
                    MARBRE,
                    GRÈS,
                )
                if m.lisible:
                    for s in (-1, 1):
                        m.poutre((s * 1.12, 3.407, 1.217), (s * 0.768, 4.812, 0.859), 0.021, OR, LAITON)
        for y, w, h, c in [
            (4.845, 1.85, 0.126, OCRE),
            (4.995, 1.741, 0.177, CHAMP),
            (8.568, 1.494, 7.093, OCRE),
            (12.187, 1.605, 0.146, MARBRE),
            (12.412, 1.835, 0.307, CHAMP),
            (12.621, 1.97, 0.121, OCRE),
        ]:
            m.taille_douce((0, y, 0), (w, h, w), c, GRÈS, coupe=0.161)
        for j in range(4):
            with m.repere(a=j * pi / 2):
                for i in range(3):
                    y = 6.261 + i * 2.339
                    m.bloc((0, y, 0.76), (0.942, 1.97, 0.066), CUIT, GRÈS)
                    if m.lisible:
                        for k in (-1, 1):
                            chanfrein(m, (k * 0.523, y, 0.78), (0.089, 2.129, 0.103), MARBRE, GRÈS, 1, 0.011)
                            m.bloc((0, y + 1.026 * k, 0.779), (1.117, 0.082, 0.088), CHAMP, GRÈS)
                            m.bloc((k * 0.455, y, 0.791), (0.023, 1.902, 0.034), FILET, LAITON)
                        m.bloc((0, y - 1.136, 0.758), (1.218, 0.069, 0.069), IVOIRE, GRÈS)
        tour(
            m,
            (0, 12.681, 0),
            [
                (0, 0.826),
                (0.134, 0.792),
                (0.524, 0.317),
                (0.762, 0.242),
                (0.816, 0.389),
                (0.927, 0.365),
                (1.21, 0.154),
                (1.792, 0.022),
            ],
            BRONZE,
            LAITON,
            m.echelle(16, 12, 8),
            boucher=True,
        )
        for h, r in ((12.773, 0.796), (13.516, 0.384)):
            cercle(m, (0, h, 0), r, 0.044, OR, LAITON, m.echelle(20, 12, 8), frontal=False)


def memorial(m):
    base(m)
    for s in (-1, 1):
        console(m, s)
    pierre(m)
    aiguille(m)
