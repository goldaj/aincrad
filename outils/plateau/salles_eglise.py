"""Les deux pièces qui bordent le vestibule. Parquet et boiseries dans le même repère.

Les points de vue utilisent le sol fixe de l'aile. Les baies extérieures et
le passage depuis la ville appartiennent à l'enveloppe de bati_eglise.
"""

from math import sin, cos, pi

from maillage import BOIS, BLOC, GRÈS, FER, LAITON, PATE, ÉTOFFE, GRAVURE, LAMPE, melange
from profils import tour, cercle, cintre, voussure
from remplage import demi_porte
from eglise_plan import (
    AILE,
    SOL,
    PORTES,
    JOUE,
    PASSAGE,
    VESTIBULE,
    FOND,
    COTES,
    CROISEES,
    TABLE_RONDE,
    TABLES,
    DRESSOIR,
    ARMOIRE,
    chaises,
)

TECK = "825736"
FAUTEUIL = "6b452e"
NOIR = "402b23"
PALI = "654d37"
CHENE = "866038"
TEA = "ada17a"
ETAIN = "8c8574"
OR = "d9af66"
LUMIERE = "f8efb5"


def huis(m, w, h, ton, froid=False):
    """Panneau central et ses deux filets sur un cadre, dans la face +Z."""
    m.bloc((0, h * 0.5, 0.014), (w, h, 0.041), ton, BOIS)
    m.bloc((0, h * 0.5, 0.047), (w - 0.095, h - 0.092, 0.032), melange(ton, 0.821), BOIS)
    if m.pres:
        m.bloc((0, h * 0.5, 0.054), (w - 0.141, h - 0.152, 0.037), melange(ton, 0.758 if froid else 0.934), BOIS)
        for t in (-1, 1):
            m.bloc(
                (t * (w * 0.5 - 0.056), h * 0.5, 0.066),
                (0.013, h - 0.091, 0.016),
                melange(ton, 1.22 if froid else 0.87),
                BOIS,
            )
            m.bloc(
                (0, h * 0.5 + t * (h * 0.5 - 0.04), 0.064),
                (w - 0.081, 0.016, 0.018),
                melange(ton, 1.151 if froid else 0.856),
                BOIS,
            )


def lambris(m, w, ton, pierre=False, hauteur=1.179):
    """Parement mural, plinthe, cimaise et retombée du plafond."""
    m.bloc((0, 2.284, 0.016), (w, 4.594, 0.047), "b9a887" if pierre else "aa9875", BLOC)
    if not m.lisible:
        return
    m.bloc((0, hauteur * 0.5, 0.041), (w, hauteur, 0.063), melange(ton, 0.819), BOIS)
    if m.pres:
        n = max(1, round(w / 0.648))
        for j in range(n):
            x = w * ((j + 0.5) / n - 0.5)
            if w / n < 0.161:
                continue
            with m.repere(x, 0.124, 0.061):
                huis(m, w / n - 0.015, hauteur - 0.162, ton)
    for y, h, d, c in [
        (0.071, 0.142, 0.156, NOIR),
        (hauteur - 0.033, 0.075, 0.172, ton),
        (hauteur + 0.033, 0.042, 0.147, melange(ton, 0.731)),
        (4.343, 0.161, 0.141, ton),
        (4.512, 0.175, 0.216, NOIR),
    ]:
        m.bloc((0, y, 0.034), (w, h, d), c, BOIS)


def mur(m, a, b, z, ton, angle=0.0, hauteur=1.169):
    with m.repere((a + b) * 0.5, 0, z, angle):
        lambris(m, b - a, ton, True, hauteur)


def division(m, x):
    r = PASSAGE * 0.5
    with m.repere(x, 0, JOUE, pi * 0.5):
        courbe = demi_porte(m, r, 2.367, 1.279, -0.044)
        cintre(m, courbe, 2 * JOUE, 4.589, 0.179, -0.179, "ad996e", BLOC, voute=NOIR)
        m.bloc((FOND * 0.5, 2.263, 0), (FOND - JOUE * 2, 4.692, 0.359), "ad996e", BLOC)
        if not m.lisible:
            return
        for s in (-1, 1):
            for a, b in [(-JOUE, -r), (r, FOND - JOUE)]:
                with m.repere((a + b) * 0.5, 0, s * 0.179, 0.0 if s == 1 else pi):
                    lambris(m, b - a - 0.021, PALI)
            for k, ep in [(0, 0.098), (1, 0.039)]:
                voussure(m, courbe, s * (0.168 + 0.08 * k), ep, [CHENE, NOIR][k], BOIS, n=6)
        for t in (-1, 1):
            m.bloc((t * r, 2.357, 0.0), (0.337, 0.102, 0.573), CHENE, BOIS)
            m.bloc((t * r, 0.224, 0.0), (0.341, 0.446, 0.559), PALI, BOIS)
            if m.pres:
                m.bloc((t * r, 0.491, 0.0), (0.373, 0.074, 0.589), CHENE, BOIS)


def fenil(m, x):
    """Les grandes vitres couleur de miel sont en retrait dans le mur blanc."""
    # Aligner l'allège avec le départ de la baie de rue, à 0,819 m.
    with m.repere(x, 0.819 - SOL, 0.053):
        m.bloc((0, 1.641, 0.052), (2.776, 3.291, 0.18), NOIR, BOIS)
        if not m.lisible:
            return
        for t in (-1, 0, 1):
            for i in range(2):
                m.panneau((t * 0.875, 0.813 + i * 1.611, 0.15), (0.822, 0, 0), (0, 1.528, 0), LUMIERE, LAMPE)
            m.bloc((t * 0.875, 1.608, 0.181), (0.849, 0.047, 0.061), PALI, BOIS)
        m.bloc((0, -0.076, 0.126), (3.138, 0.118, 0.577), TECK, BOIS)
        for t in (-1, 1):
            m.bloc((t * 1.403, 1.632, 0.16), (0.103, 3.291, 0.279), PALI, BOIS)
            m.bloc((t * 0.431, 1.618, 0.122), (0.054, 3.256, 0.169), CHENE, BOIS)
            if m.pres:
                for k, dx in enumerate([1.511, 1.497, 1.531, 1.547, 1.616]):
                    x = t * dx
                    m.fut(
                        (x, 0.065, 0.37 + k * 0.024),
                        (x, 3.43, 0.373 + k * 0.024),
                        0.096,
                        0.037,
                        "dac189",
                        ÉTOFFE,
                        7,
                    )
        m.bloc((0, 3.339, 0.143), (3.281, 0.134, 0.412), TECK, BOIS)


def piece(m):
    # Le hall d'entrée est éclairé depuis la rue. L'aile avance autour
    # de la petite armoire, ce qui dégage le passage vers la table ronde.
    for x in PORTES:
        division(m, x)
    mur(m, -13.513, -6.271, 1.781, PALI, hauteur=1.458)
    mur(m, -6.271, -5.736, 0.039, PALI)
    mur(m, -5.355, VESTIBULE[0], 0.035, PALI)
    mur(m, VESTIBULE[1], 2.273, 0.024, PALI)
    mur(m, 2.678, COTES[1], 0.026, TECK, hauteur=0.678)
    m.bloc((-10.863, 2.275, 1.036), (9.246, 4.597, 1.51), TEA, BLOC)
    m.bloc((-14.239, 2.327, 5.291), (1.477, 4.792, 8.694), PALI, BLOC)
    with m.repere(-13.474, 0, 5.414, -pi * 0.5):
        lambris(m, 7.982, PALI, hauteur=1.458)
    with m.repere(-6.215, 0, 0.908, -pi * 0.5):
        lambris(m, 1.825, PALI)
    for x in CROISEES:
        fenil(m, x)
    for a, b in [(-13.483, -5.764), (-5.365, 2.277), (2.666, COTES[1])]:
        mur(m, a, b, FOND - 0.041, NOIR if a < 0 else TECK, pi)
    with m.repere(COTES[1] - 0.028, 0, FOND * 0.5, pi * 0.5):
        lambris(m, FOND, PALI, True)
    with m.repere(COTES[0] + 0.018, 0, FOND * 0.5, -pi * 0.5):
        lambris(m, FOND, PALI, True)
    m.bloc((3, 4.579, 4.842), (36.52, 0.118, 9.786), "ad9168", BLOC)
    for a, b, ton, mat in [
        (-14.96, -5.561, "767c74", GRÈS),
        (-5.551, 2.453, "968462", GRÈS),
        (2.461, 21.155, "875f40", GRAVURE),
    ]:
        m.panneau((0.5 * (a + b), 0.006, FOND * 0.5), (b - a, 0, 0), (0, 0, -FOND), ton, mat)
    if not m.lisible:
        return
    for i in range(12):
        x = -12.186 + 2.897 * i
        m.bloc((x, 4.326, 4.827), (0.224, 0.367, 9.718), NOIR, BOIS)
        for s in (-1, 1):
            z = 4.862 + s * 4.74
            m.bloc((x, 4.127, z), (0.294, 0.779, 0.384), PALI, BOIS)
            m.poutre((x, 3.671, z), (x, 4.312, z - s * 0.866), 0.132, TECK, BOIS)
    for z in [2.251, 7.27]:
        m.bloc((3.47, 4.314, z), (35.257, 0.176, 0.175), PALI, BOIS)
    # Lustres de fer suspendus par trois chaînes.
    for x, z in [(-10.82, 4.238), (-1.28, 5.441), (5.618, 4.463), (12.611, 4.463), (17.912, 4.463)]:
        m.fut((x, 4.547, z), (x, 3.918, z), 0.027, 0.023, NOIR, FER, 6)
        cercle(m, (x, 3.172, z), 0.515, 0.037, NOIR, FER, 20, frontal=False)
        for k in range(6):
            a = k * pi / 3
            p = x + 0.517 * cos(a)
            q = z + 0.517 * sin(a)
            if k % 2 == 0:
                m.fut((x, 3.97, z), (p, 3.163, q), 0.012, 0.013, NOIR, FER, 5)
            m.moulure(p, 3.178, q, 0.097, 0.083, OR, LAITON, 8)
            m.couronne(p, 3.296, q, 0.049, 0.223, "e6d197", PATE, 7)
            m.boule((p, 3.455, q), (0.025, 0.061, 0.025), "ffb450", LAMPE, 6, 3)


def bancs(m):
    for x in (-1.396, 4.876, 8.529, 12.328, 16.299):
        with m.repere(x, 0, 9.357):
            m.bloc((0, 0.439, 0.0), (2.863, 0.091, 0.545), FAUTEUIL, BOIS)
            m.bloc((0, 0.835, 0.196), (2.858, 0.246, 0.076), CHENE, BOIS)
            for s in (-1, 1):
                m.bloc((s * 1.236, 0.221, 0), (0.104, 0.44, 0.416), TECK, BOIS)
                m.bloc((s * 1.25, 0.693, 0.221), (0.083, 0.58, 0.087), NOIR, BOIS)
                if m.pres:
                    m.poutre((s * 1.236, 0.127, 0.013), (s * 0.768, 0.42, 0.013), 0.069, TECK, BOIS)
                    m.boule((s * 1.25, 0.999, 0.221), (0.056, 0.067, 0.056), OR, LAITON, 7, 4)


def dossier(m, froid):
    """Traverse de dossier à double arrondi. Les faces suivent le léger fruit des pieds."""
    col = "877952" if froid else "91624b"
    n = m.echelle(16, 6, 3)
    y = 0.932 if froid else 0.733

    def bande(x):
        arch = (1.0 + cos(abs(x) / 0.2 * pi)) * 0.5
        a = 0.031 * arch * arch + 0.017 * arch
        b = 0.042 * arch
        return y + b * 0.39, y + (0.201 if froid else 0.18) + a

    def sommet(x, v, w):
        return (x, v, 0.244 + 0.097 * (v - 0.5) + w)

    for j in range(n):
        a, b = (0.4 * j / n - 0.2), (0.4 * (j + 1) / n - 0.2)
        p, q = bande(a)
        r, t = bande(b)
        for s in (-1, 1):
            d = 0.019 * s
            m.face([sommet(a, p, d), sommet(b, r, d), sommet(b, t, d), sommet(a, q, d)][::s], col, BOIS)
        for s, (h, k) in [(1, (q, t)), (-1, (p, r))]:
            m.face(
                [sommet(a, h, 0.019), sommet(b, k, 0.019), sommet(b, k, -0.019), sommet(a, h, -0.019)][::s],
                melange(col, 1.116),
                BOIS,
            )
    if m.pres:
        for j in (0, 1):
            m.courbe(
                [sommet(0.4 * t / n - 0.2, bande(0.4 * t / n - 0.2)[j], 0.018) for t in range(n + 1)],
                0.005,
                NOIR,
                BOIS,
                n=4,
            )
    if froid:
        for x in (-0.109, 0.0, 0.109):
            m.poutre((x, 0.454, 0.241), (x, 0.947, 0.286), 0.033, "6b5c3c", BOIS)
    else:
        m.bloc((0, 0.617, 0.257), (0.42, 0.063, 0.029), FAUTEUIL, BOIS)


def chaise(m, froid):
    col = "756640" if froid else "714a39"
    for s in (-1, 1):
        for t in (-1, 1):
            m.poutre((s * 0.201, 0.003, t * 0.207), (s * 0.19, 0.444, t * 0.203), 0.051, col, BOIS)
            if m.pres:
                m.bloc((s * 0.19, 0.398, t * 0.203), (0.064, 0.066, 0.059), melange(col, 0.856), BOIS)
        m.bloc((s * 0.188, 0.174, 0), (0.031, 0.041, 0.421), col, BOIS)
        h = 1.141 if froid else 0.954
        m.poutre((s * 0.193, 0.413, 0.225), (s * 0.193, h, 0.298), 0.056, col, BOIS)
        if m.pres:
            m.boule((s * 0.193, h, 0.298), (0.03, 0.02, 0.031), melange(col, 1.063), BOIS, 7, 3)
    m.bloc((0, 0.44, 0), (0.453, 0.074, 0.472), col, BOIS)
    if froid:
        m.bloc((0, 0.5, 0), (0.429, 0.062, 0.46), "594738", ÉTOFFE)
    dossier(m, froid)


def armoire(m):
    x, z = ARMOIRE
    with m.repere(x, 0, z):
        m.bloc((0, 1.435, 0), (1.89, 2.849, 0.629), "49382e", BOIS)
        for y in (0.072, 2.74, 2.81):
            m.bloc((0, y, 0.024), (1.967, 0.102, 0.727), "644d38", BOIS)
        for s in (-1, 1):
            for i in range(3):
                with m.repere(s * 0.437, 0.162 + i * 0.842, 0.308):
                    huis(m, 0.868, 0.85, "675848", True)
            m.bloc((s * 0.897, 1.41, 0.331), (0.083, 2.661, 0.133), "564131", BOIS)
            m.bloc((s * 0.041, 1.411, 0.333), (0.069, 2.597, 0.126), "65513a", BOIS)
            m.bloc((s * 0.038, 1.663, 0.391), (0.056, 0.323, 0.012), NOIR, BOIS)
            for k in (-1, 1):
                m.disque(s * 0.038, 1.663 + 0.091 * k, 0.412, 0.019, "9c8155", LAITON, 10, 0.041)
            m.courbe(
                [
                    (s * 0.038, 1.663 + 0.091 * cos(i * pi / 10), 0.422 + 0.033 * sin(i * pi / 10))
                    for i in range(11)
                ],
                0.008,
                "9d865f",
                LAITON,
                n=8,
                lisser=True,
            )
            if m.pres:
                for j in range(1, 10):
                    a = pi * j / 10
                    m.boule(
                        (s * 0.038, 1.663 + 0.091 * cos(a), 0.422 + 0.033 * sin(a)),
                        (0.009, 0.009, 0.009),
                        "ae9775" if j % 2 else "806647",
                        LAITON,
                        7,
                        4,
                    )


def vaisselier(m, w, haut, *, salon=False):
    col = "755639" if not salon else "574738"
    ep = 0.324 if salon else 0.0
    m.bloc((0, haut * 0.5, -0.194), (w, haut, 0.244), PALI, BOIS)
    m.bloc((0, 0.452 + ep * 0.5, 0), (w, 0.894 + ep, 0.593), col, BOIS)
    for j in range(4):
        with m.repere(w * ((j + 0.5) / 4 - 0.5), 0.09, 0.291):
            huis(m, w * 0.25 - 0.009, 0.715 + ep, col, True)
            m.disque(0, 0.625 + ep, 0.098, 0.022, OR, LAITON, 9, 0.041)
    for s in (-1, 1):
        m.bloc((s * (w * 0.5 - 0.052), haut * 0.5, 0.014), (0.109, haut, 0.433), CHENE, BOIS)
    for y in (0.063, 0.921 + ep, 0.988 + ep, haut, haut + 0.05):
        m.bloc((0, y, 0.02), (w + 0.11, 0.071, 0.636), PALI, BOIS)
    if salon and m.pres:
        for i in range(3):
            with m.repere(w * ((i + 0.5) / 3 - 0.5), 1.409, -0.077):
                huis(m, w / 3 - 0.013, 0.846, "544637", True)
    for j in range(2 if salon else 1):
        y = 2.316 + 0.377 * j if salon else 1.576
        m.bloc((0, y, 0.03), (w, 0.071, 0.431), CHENE, BOIS)
        if m.pres:
            vals = (1, 3, 5) if salon else (0, 2, 4, 5)
            for k in vals:
                x = w * ((k + 0.5) / 6 - 0.5)
                for t in range(4 - (k % 2)):
                    m.couronne(x, y + 0.043 + t * 0.019, 0.117, 0.102, 0.017, "d7ba89", PATE, 12)
                if (k + j) % 2 == 0:
                    m.couronne(x + 0.119, y + 0.101, 0.134, 0.036, 0.122, "a07a4b", PATE, 9)
    if salon:
        from vaisselle import bougeoir

        with m.repere(w * 0.396, 1.025 + ep, 0.258, pi * 0.478):
            bougeoir(m)
        for a, b, w in [(-0.617, 0.128, 0.09), (-1.121, 0.064, 0.186)]:
            m.bloc((a, 1.024 + ep + b * 0.5, 0.12), (0.25, b, w), FAUTEUIL, BOIS)
    else:
        for x in (-0.756, -0.427, 0.161, 0.775):
            m.couronne(x, 1.128, 0.162, 0.083, 0.237, CHENE, PATE, 11)


def ronde(m):
    from vaisselle import the

    x, z, r = TABLE_RONDE
    with m.repere(x, 0, z):
        n = m.echelle(81, 40, 22)
        tour(
            m,
            (0, 0, 0),
            [
                (0.709, r - 0.018),
                (0.712, r - 0.004),
                (0.721, r),
                (0.775, r),
                (0.783, r - 0.008),
                (0.786, r - 0.013),
            ],
            "807658",
            BOIS,
            n,
            boucher=True,
        )
        cercle(m, (0, 0.718, 0), r - 0.003, 0.009, "594632", BOIS, 49, frontal=False, pans=4)
        tour(
            m,
            (0, 0, 0),
            [
                (0.02, 0.198),
                (0.054, 0.254),
                (0.103, 0.211),
                (0.294, 0.112),
                (0.363, 0.141),
                (0.426, 0.132),
                (0.48, 0.109),
                (0.574, 0.148),
                (0.618, 0.169),
                (0.702, 0.371),
                (0.72, 0.392),
            ],
            "665035",
            BOIS,
            m.echelle(24, 14, 9),
            boucher=True,
        )
        for i in range(4):
            with m.repere(a=0.413 + i * pi / 2):
                m.courbe(
                    [
                        (0.0, 0.301, 0),
                        (0.0, 0.198, 0.221),
                        (0.0, 0.124, 0.521),
                        (0.0, 0.09, 0.612),
                        (0.0, 0.028, 0.656),
                    ],
                    [0.085, 0.087, 0.067, 0.041, 0.046],
                    PALI,
                    BOIS,
                    n=8,
                    lisser=True,
                )
    if m.pres:
        the(m)


def banquet(m, x, z, w, d, j):
    from vaisselle import tabler

    with m.repere(x, 0, z):
        m.bloc((0.0, 0.721, 0.0), (w, 0.098, d), "9d673e", BOIS)
        for s in (-1, 1):
            m.bloc((0, 0.688, s * (d * 0.5 - 0.019)), (w, 0.035, 0.057), "583325", BOIS)
            m.bloc((0, 0.602, s * (d * 0.5 - 0.091)), (w - 0.166, 0.167, 0.037), "835234", BOIS)
            for t in (-1, 1):
                bord = s * (w * 0.5 - 0.263)
                m.bloc((bord, 0.359, t * (d * 0.5 - 0.121)), (0.112, 0.709, 0.107), "794525", BOIS)
                if m.pres:
                    for h in (0.151, 0.527):
                        m.bloc((bord, h, t * (d * 0.5 - 0.121)), (0.123, 0.044, 0.126), TECK, BOIS)
        with m.repere(y=0.774):
            tabler(m, w, d, j)


def maison(m):
    with m.repere(AILE, SOL, 0, pi * 0.5):
        piece(m)
        if not m.lisible:
            return
        bancs(m)
        armoire(m)
        with m.repere(DRESSOIR[0], 0, DRESSOIR[1], -pi * 0.5):
            vaisselier(m, 2.904, 3.017, salon=True)
        with m.repere(19.494, 0, 8.432, pi):
            vaisselier(m, 2.366, 2.204)
        ronde(m)
        for k, (x, z, w, d) in enumerate(TABLES):
            banquet(m, x, z, w, d, k)
        for x, z, a, froid in chaises():
            with m.repere(x, 0, z, a):
                chaise(m, froid)
