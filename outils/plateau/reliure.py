"""Des rayonnages en exèdre aux outils de reliure. Axes locaux des travées tournés vers le lecteur."""

from math import sin, cos, pi, tau
from maillage import BOIS, LAITON, PATE, ÉTOFFE, ÉMAIL
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from brocante import ENCRES, VELIN, recueil
from profils import tour, cercle

NUIT = "304459"
CHATAIGNE = "783729"
MIEL = "ce9253"
ROUGE = "7f3035"


def rangee(m, w, y, h, j, ton):
    """Les reliures ont des nerfs, des coiffes et un signet. Chaque couleur existe en plusieurs épaisseurs."""
    u = 0.025 - w * 0.5
    i = 0
    while u < w * 0.5 - 0.07:
        e = min(w * 0.5 - u - 0.011, m.r.uniform(0.053, 0.108))
        if e < 0.037:
            break
        x = u + e * 0.5
        haut = h * (0.707 + 0.219 * m.r.random()) if (i + j) % 3 else 0.883 * h
        z = 0.163 + 0.028 * sin(3.342 * i + 1.964 * j)
        c = m.r.choice(ENCRES) if (i + j) % 4 else ton
        m.bloc((x, y + 0.5 * haut, z - 0.129), (e - 0.005, haut, 0.253), c, ÉTOFFE)
        m.bloc((x, y + 0.517 * haut, z - 0.133), (e - 0.013, haut * 0.979, 0.233), VELIN, PATE)
        for f in (0.141, 0.862):
            m.bloc((x, y + f * haut, z), (e - 0.004, 0.013, 0.024), BRONZE, LAITON)
        if i % 3 == 0:
            m.disque(x, y + 0.564 * haut, z + 0.004, e * 0.356, OR, LAITON, 4, 0.013)
        elif i % 3 == 1:
            m.bloc((x, y + 0.578 * haut, z + 0.004), (e * 0.668, 0.073, 0.012), VELIN, PATE)
        else:
            m.bloc((x, y + haut * 0.312, z + 0.003), (e * 0.886, 0.011, 0.014), OR, LAITON)
        u += e + 0.003
        i += 1


def travee(m, mode):
    """Sept travées biseautées se rejoignent sur un arc. Le revers se voit depuis la galerie."""
    h = 6.869
    ton = (ROUGE, NUIT, "416764", CHATAIGNE)[mode]
    # La tapisserie du revers ferme l'angle entre les montants.
    m.bloc((0, h * 0.5, -0.137), (1.218, h, 0.134), NOYER, BOIS)
    for k in (-1, 1):
        m.taille_douce((k * 0.508, h * 0.5, 0.0), (0.081, h, 0.488), CHENE, BOIS)
        m.bloc((0.591 * k, h * 0.5, -0.221), (0.048, h, 0.064), CHENE, BOIS)
        m.couronne(0.518 * k, h * 0.5, 0.226, 0.069, h - 0.534, NOYER, BOIS, 10)
        for v in (0.383, 2.964, 4.311, 6.609):
            m.couronne(0.518 * k, v, 0.22, 0.077, 0.089, BRONZE, LAITON, 10)
    for y in (0.16, 3.01, 4.322, 6.701):
        m.taille_douce((0, y, 0), (1.088, 0.234, 0.567), NOYER, BOIS)
        for j in (-1, 1):
            m.bloc((0, y + j * 0.073, 0.279), (1.079, 0.024, 0.044), OR, LAITON)
            m.bloc((0, y + j * 0.073, -0.264), (1.194, 0.024, 0.054), BRONZE, LAITON)
    for y in (1.684, 5.538):
        with m.repere(0, y, -0.217, pi):
            m.taille_douce((0, 0, 0), (0.987, 2.033 if y < 3 else 1.916, 0.071), ton, BOIS, k=2, coupe=0.157)
            for k in (-1, 1):
                m.poutre((0, -0.832, 0.047), (k * 0.418, 0, 0.047), 0.03, MIEL, BOIS)
                m.poutre((0, 0.832, 0.047), (k * 0.418, 0, 0.047), 0.03, MIEL, BOIS)
            m.disque(0, 0, 0.061, 0.282, BRONZE, LAITON, 8, 0.046)
            m.disque(0, 0, 0.097, 0.241, NOYER, BOIS, 8, 0.041)
            m.disque(0, 0, 0.124, 0.159, OR, LAITON, 4 + mode, 0.034)
    for offset, haut, n in ((0.279, 2.873, 6), (3.124, 4.195, 2), (4.442, 6.41, 4)):
        pas = (haut - offset) / n
        for j in range(n):
            y = offset + j * pas
            m.taille_douce((0, y + 0.031, 0.036), (0.958, 0.061, 0.414), CHENE, BOIS, coupe=0.014)
            if (j + mode) % 5 == 0:
                for k in (-1, 1):
                    for i in range(4):
                        c = ENCRES[(i + k + j) % len(ENCRES)]
                        m.taille_douce(
                            (0.216 * k + 0.036 * cos(i), y + 0.116 + i * 0.083, 0.028),
                            (0.35, 0.078, 0.304),
                            c,
                            BOIS,
                            coupe=0.018,
                        )
                        m.bloc(
                            (0.216 * k + 0.036 * cos(i), y + 0.116 + i * 0.083, 0.179),
                            (0.316, 0.053, 0.019),
                            VELIN,
                            PATE,
                        )
            else:
                rangee(m, 0.964, y + 0.063, pas - 0.077, j, ton)
    m.arc(0, 6.16, 0.228, 0.413, 0.085, 0.141, NOYER, BOIS, 0.887, 12)
    m.disque(0, 6.538, 0.317, 0.121, OR, LAITON, 8, 0.034)
    m.disque(0, 6.538, 0.339, 0.071, ton, ÉMAIL, 4, 0.033)


def echelle(m):
    """La paire de galets suit une barre brassée à hauteur du premier bandeau."""
    for k in (-1, 1):
        x = 0.352 * k
        m.poutre((x, 0.098, 0.811), (x, 3.194, 0.04), 0.084, CHENE, BOIS, 0.092)
        with m.repere(x, 0.126, 0.816, -pi / 2):
            m.disque(0, 0, 0, 0.121, NOYER, BOIS, 18, 0.112)
            m.disque(0, 0, k * 0.052, 0.078, BRONZE, LAITON, 13, 0.065)
        with m.repere(x, 3.023, 0.069, -pi / 2):
            cercle(m, (0, 0, 0), 0.095, 0.021, BRONZE, LAITON, 17)
        m.courbe(
            [(x, 1.055, 0.558), (x, 1.252, 0.701), (x, 2.412, 0.414), (x, 2.576, 0.183)],
            0.024,
            BRONZE,
            LAITON,
            7,
        )
    for i in range(10):
        y = 0.32 + 0.286 * i
        z = 0.811 - 0.249 * (y - 0.098)
        m.taille_douce((0, y, z), (0.711, 0.049, 0.153), CHENE, BOIS, coupe=0.013)
        for k in (-1, 1):
            m.disque(0.351 * k, y, z + 0.064, 0.02, OR, LAITON, 7, 0.035)


def presse(m):
    """La vis à pas visible déplace la mâchoire entre deux guides. Le volant est fixe."""
    m.taille_douce((0, 0.071, 0), (1.842, 0.142, 0.951), NOYER, BOIS, coupe=0.043)
    for k in (-1, 1):
        m.taille_douce((k * 0.73, 0.645, 0), (0.173, 1.19, 0.324), CHENE, BOIS)
        m.bloc((k * 0.73, 0.146, 0.014), (0.226, 0.164, 0.393), BRONZE, LAITON)
        m.disque(k * 0.727, 1.087, 0.214, 0.057, OR, LAITON, 8, 0.045)
        m.fut((k * 0.73, 0.719, 0.177), (k * 0.73, 0.888, 0.281), 0.047, 0.042, BRONZE, LAITON, 8)
    m.taille_douce((0, 1.092, 0), (1.86, 0.237, 0.402), NOYER, BOIS, coupe=0.03)
    m.taille_douce((0, 0.498, 0), (1.293, 0.179, 0.78), CHENE, BOIS)
    for i in range(4):
        with m.repere((i - 1.5) * 0.298, 0.143, 0):
            for j in range(3):
                with m.repere(y=0.086 * j):
                    recueil(m, 0.281, 0.601, 0.083, ENCRES[(i + j) % 6])
    m.couronne(0, 0.957, 0, 0.091, 0.726, BRONZE, LAITON, 17)
    m.courbe(
        [(0.094 * sin(tau * i / 18), 0.599 + 0.721 * i / 216, 0.094 * cos(tau * i / 18)) for i in range(217)],
        0.014,
        OR,
        LAITON,
        6,
    )
    for y in (0.594, 1.216, 1.336):
        m.couronne(0, y, 0, 0.153, 0.076, BRONZE, LAITON, 19)
    m.fut((-0.644, 1.317, -0.176), (0.644, 1.317, 0.176), 0.039, 0.039, CHENE, BOIS, 12)
    for k in (-1, 1):
        m.boule((k * 0.631, 1.317, k * 0.172), (0.084, 0.079, 0.077), OR, LAITON, 10, 7)


def fers(m, large=1.644):
    """Petit cabinet de fers à dorer, cuirs et feuilles. Le fer repose sur le cuir d’essai."""
    for k in (-1, 1):
        m.taille_douce((k * large * 0.488, 0.283, -0.28), (0.078, 0.566, 0.393), NOYER, BOIS)
        m.bloc((0, 0.348 + 0.148 * k, -0.316), (large, 0.043, 0.249), CHENE, BOIS)
    for i in range(9):
        x = (i - 4) * large * 0.097
        m.couronne(x, 0.316, -0.273, 0.024, 0.611, BRONZE, LAITON, 10)
        m.bloc((x, 0.054, -0.273), (0.109, 0.076, 0.109), OR, LAITON)
        tour(
            m,
            (x, 0.568, -0.273),
            [(0, 0.033), (0.096, 0.057), (0.166, 0.031), (0.221, 0.059), (0.243, 0.027)],
            CHENE,
            BOIS,
            10,
            boucher=True,
        )
    m.taille_douce((0.052, 0.017, 0.19), (0.957, 0.027, 0.421), ROUGE, ÉTOFFE, coupe=0.019)
    m.bloc((-0.14, 0.089, 0.147), (0.126, 0.106, 0.12), OR, LAITON)
    m.fut((-0.18, 0.096, 0.147), (0.354, 0.139, 0.341), 0.019, 0.032, BRONZE, LAITON, 11)
    m.fut((0.301, 0.132, 0.326), (0.573, 0.147, 0.419), 0.053, 0.043, NOYER, BOIS, 10)
    for x in (-0.356, 0.005, 0.393):
        m.couronne(x, 0.036, 0.089, 0.054, 0.007, OR, LAITON, 8)
        m.couronne(x, 0.038, 0.089, 0.041, 0.009, ROUGE, ÉMAIL, 4)


def aile(m):
    """Motif du livre ouvert autour du lustre. Les feuilles s’enroulent sur un dos de laiton."""
    for k in (-1, 1):
        m.courbe(
            [
                (0, 0.076, 1.119),
                (0.031 * k, -0.058, 1.471),
                (0.148 * k, -0.019, 1.681),
                (0.241 * k, 0.037, 1.772),
                (0.186 * k, 0.127, 1.698),
            ],
            0.024,
            BRONZE,
            LAITON,
            7,
            lisser=True,
        )
        for j in range(3):
            p = []
            for i in range(9):
                t = i / 8
                p.append(
                    (
                        0.296 * t * k,
                        0.047 + 0.124 * sin(t * pi * 0.934) + 0.061 * t * j + 0.029 * j,
                        1.147 + 0.129 * t,
                    )
                )
            m.courbe(p, 0.016 if j else 0.023, OR if j else BRONZE, LAITON, 7)
    m.courbe([(0, 0.037, 1.139), (0, 0.224, 1.035), (0, 0.636, 0.493), (0, 0.799, 0.426)], 0.029, OR, LAITON, 8)
    m.fut((0, -0.339, 1.568), (0, 0.01, 1.568), 0.014, 0.016, OR, LAITON, 8)
    m.boule((0, -0.398, 1.568), (0.072, 0.144, 0.072), MIEL, ÉMAIL, 9, 6)
    from orfevrerie_logis import verre

    with m.repere(0, 0.122, 1.581):
        verre(m, "ffd58c", h=0.631)


def lustre(d, x, y, z, plafond):
    from orfevrerie_logis import verre

    m = d.lot("Lustre", "Orfèvrerie")
    with m.repere(x, y, z):
        for v, r, e in (
            (-0.058, 1.151, 0.019),
            (0.0, 1.151, 0.046),
            (0.047, 1.177, 0.016),
            (0.789, 0.437, 0.047),
            (1.077, 0.316, 0.028),
        ):
            cercle(m, (0, v, 0), r, e, OR if v else BRONZE, LAITON, 43, frontal=False)
        tour(
            m,
            (0, 0, 0),
            [
                (-0.243, 0.078),
                (-0.113, 0.202),
                (0.001, 0.236),
                (0.147, 0.067),
                (0.651, 0.073),
                (0.71, 0.172),
                (0.821, 0.16),
                (0.987, 0.081),
                (1.074, 0.133),
                (1.22, 0.041),
                (plafond - y - 0.209, 0.044),
                (plafond - y, 0.33),
            ],
            BRONZE,
            LAITON,
            23,
            boucher=True,
        )
        with m.repere(y=-0.653):
            verre(m, "ffdda4", h=1.113)
        for i in range(9):
            a = tau * i / 9
            d.serie("Feuille", (x, y, z), a, aile)
            with m.repere(a=a):
                m.poutre((0, 0, 0.141), (0, 0, 1.164), 0.057, BRONZE, LAITON)
                m.poutre((0, 0.791, 0.043), (0, 0.791, 0.447), 0.033, OR, LAITON)
                m.poutre((0, 0.781, 0.443), (0, 1.191, 0.046), 0.022, OR, LAITON)
                m.poutre((0, 1.029, 0.073), (0, 1.078, 0.323), 0.022, OR, LAITON)
    d.lumiere((x, y - 0.549, z), "ffcf8e", 6.628, 2.419, 1.312)
    d.lumiere((x, y + 0.838, z), "ffdd99", 5.747, 2.339, 1.734)
