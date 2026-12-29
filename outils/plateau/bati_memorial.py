"""Petite terrasse gravée. Pierre de l'arrivée, volutes, cierges de pierre et haut fût."""

from math import pi

from maillage import GRÈS, LAITON, PLEIN, melange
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
        for k in (-1, 1):
            with m.repere(s * 2.504, 0.662, k * 2.656):
                debut = len(m.sommets)
                pinacle(m)
                proportionner(m, debut, (0.672, 0.858, 0.672), pivot=(s * 2.504, 0.662, k * 2.656))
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
    """Trois palmes incisées, avec une ombre et un filet saillant sur les flancs."""
    if not m.lisible:
        return

    def arabesque(trait, w=0.031):
        debut = len(m.sommets)
        for h, rayon, ton, dx in [(0.662, w * 2.24, "776953", 0), (0.706, w * 1.76, FILET, -0.024)]:
            v = [(s * (2.307 + u * 0.946 + dx), h, z * 1.224 + 0.277) for u, z in trait]
            rinceau(m, v, rayon, ton, GRÈS, n=7, pas=10 if m.pres else 5)
        proportionner(m, debut, (1.0, 0.47, 1.0), pivot=(0.0, 0.661, 0.0))

    arabesque(
        [
            (0.37, 1.44),
            (-0.28, 1.384),
            (-0.49, 0.965),
            (-0.337, 0.48),
            (-0.173, 0.078),
            (0.382, -0.167),
            (0.231, -0.934),
            (0.193, -1.348),
            (-0.33, -1.385),
            (-0.284, -0.982),
            (-0.237, -0.76),
            (0.036, -0.882),
            (-0.061, -1.023),
        ],
        0.051,
    )
    arabesque(
        [
            (-0.242, 0.496),
            (0.121, 0.351),
            (0.31, 0.741),
            (0.424, 0.268),
            (0.57, -0.367),
            (-0.12, -0.257),
            (0.063, 0.086),
            (0.136, 0.212),
            (0.275, 0.091),
            (0.194, 0.012),
        ],
        0.035,
    )
    arabesque(
        [
            (-0.241, 1.046),
            (0.019, 0.819),
            (0.364, 0.85),
            (0.173, 1.096),
            (0.031, 1.314),
            (-0.098, 1.006),
            (0.078, 1.012),
        ],
        0.032,
    )
    arabesque(
        [
            (-0.088, -0.003),
            (-0.006, -0.412),
            (-0.683, -0.261),
            (-0.476, -0.657),
            (-0.394, -0.901),
            (-0.115, -0.701),
            (-0.339, -0.596),
        ],
        0.039,
    )
    if m.pres:
        for a, b in [(-0.469, 1.23), (0.356, -0.614), (-0.356, 0.06)]:
            tour(
                m,
                (s * (2.289 + a * 0.881), 0.661, b * 1.224 + 0.277),
                [(0, 0.069), (0.024, 0.037), (0.031, 0.01)],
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
                        (0.856, 4.271, 0.856),
                        (-0.856, 4.271, 0.856),
                    ],
                    MARBRE,
                    GRÈS,
                )
                if m.lisible:
                    for s in (-1, 1):
                        m.poutre((s * 1.12, 3.407, 1.217), (s * 0.768, 4.262, 0.854), 0.021, OR, LAITON)
        for y, w, h, c in [
            (4.301, 1.85, 0.126, OCRE),
            (4.451, 1.741, 0.177, CHAMP),
            (8.291, 1.494, 7.647, OCRE),
            (12.187, 1.605, 0.146, MARBRE),
            (12.412, 1.835, 0.307, CHAMP),
            (12.621, 1.97, 0.121, OCRE),
        ]:
            m.taille_douce((0, y, 0), (w, h, w), c, GRÈS, coupe=0.161)
        for j in range(4):
            with m.repere(a=j * pi / 2):
                for i in range(4):
                    y = 5.463 + i * 1.913
                    m.bloc((0, y, 0.76), (0.942, 1.595, 0.066), CUIT, GRÈS)
                    if m.lisible:
                        for k in (-1, 1):
                            chanfrein(m, (k * 0.523, y, 0.78), (0.074, 1.731, 0.103), MARBRE, GRÈS, 1, 0.011)
                            m.bloc((0, y + 0.834 * k, 0.779), (1.117, 0.067, 0.088), CHAMP, GRÈS)
                            m.bloc((k * 0.455, y, 0.791), (0.023, 1.555, 0.034), FILET, LAITON)
                        m.bloc((0, y - 0.941, 0.758), (1.218, 0.069, 0.069), IVOIRE, GRÈS)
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
