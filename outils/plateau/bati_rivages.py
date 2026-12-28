"""Une façade de pêche au bord du lac et des menuiseries de Medai.

Les accessoires s'accrochent aux enfourchements et aux potences des façades
existantes. Les deux rives de la cabane restent accessibles au marcheur.
"""

from math import cos, sin, pi

from maillage import BOIS, FER, melange
from bati_formes import CHENE, CHATAIGNE, NOYER, FER_NOIR, OR, BRONZE, IVOIRE
from bati_relief import anneau, cabochon, chanfrein, relief

OSIER = "c79b61"
CORDE = "d3b178"
BLEU = "366a78"
COUPE = "d59c5e"
VERT = "608c84"
ROUGE = "bb462e"


def drisse(m, points, r=0.014, ton=CORDE):
    for a, b in zip(points, points[1:]):
        m.fut(a, b, r, r, ton, BOIS, 5, cap=False)


def flotteur(m, x, y, z, r, ton=ROUGE):
    """Petit fuseau de liège, à demi peint, percé par le fil."""
    with m.repere(x, y, z):
        for a, b, da, db, c in [
            (-1.48, -0.933, 0.247, 0.791, CHENE),
            (-0.933, -0.036, 0.791, 1.0, OSIER),
            (-0.036, 0.346, 1.0, 0.927, IVOIRE),
            (0.346, 1.161, 0.927, 0.573, ton),
            (1.161, 1.493, 0.573, 0.297, ton),
        ]:
            m.fut((0, a * r, 0), (0, b * r, 0), da * r, db * r, c, BOIS, 7, cap=a < -1.4 or b > 1.3)


def filet(m, x, y, z, w, h, p, mailles):
    """Un filet suspendu en deux points, lesté en partie basse.

    Les nœuds de deux losanges adjacents partagent leur position, y compris au
    droit des plis verticaux. Le creux reste en retrait de la traverse du haut.
    """

    def point(u, v):
        b = 4 * u * (1 - u)
        return (
            w * (u - 0.5) * (1 - 0.173 * v) - 0.083 * v,
            -b * h * 0.38 - v * h * (0.53 + 0.127 * sin(u * 4.371)),
            p - 0.057 * b + 0.043 * v * cos(16 * u),
        )

    with m.repere(x, y, z):
        for i in (-1, 1):
            t = i * w * 0.5
            m.fut((t, 0, -0.041), (t, 0, p + 0.067), 0.034, 0.061, NOYER, BOIS, 7)
            cabochon(m, (t, 0, p + 0.057), 0.046, BRONZE)
        # Ralingue et flotteurs. Le filet est vu sous le débord de toiture.
        drisse(m, [point(i / mailles, 0) for i in range(mailles + 1)], 0.024)
        for i in range(1, mailles, 2):
            u = i / mailles
            flotteur(m, *point(u, 0), 0.059 if i % 4 == 1 else 0.043, ROUGE if i % 4 == 1 else VERT)
        for i in range(mailles):
            a = i / mailles
            b = (i + 1) / mailles
            for j in range(3):
                c, d = j / 3, (j + 1) / 3
                if i == 0:
                    drisse(m, [point(a, c), point(a, d)], 0.019)
                if i == mailles - 1:
                    drisse(m, [point(b, c), point(b, d)], 0.019)
                drisse(m, [point(a, c), point(b, d)], 0.009, OSIER)
                drisse(m, [point(a, d), point(b, c)], 0.009, OSIER)
            drisse(m, [point(a, 1), point(b, 1)], 0.012, CHATAIGNE)
            if i % 3 == 0:
                x1, y1, z1 = point(a, 1)
                m.fut((x1, y1 + 0.017, z1), (x1, y1 - 0.076, z1), 0.027, 0.049, FER_NOIR, FER, 6)


def aviron(m, x, y, z, s):
    """Une pale à dos bombé, une poignée, deux tours de cuir et un râtelier mural."""
    with m.repere(x, y, z):
        for k in (-1, 1):
            m.bloc((k * 0.648, -0.068, -0.054), (0.083, 0.103, 0.422), NOYER, BOIS)
            m.bloc((k * 0.648, -0.027, 0.124), (0.107, 0.166, 0.074), FER_NOIR, FER)
            if m.pres:
                cabochon(m, (k * 0.648, -0.017, 0.157), 0.039, OR)
        with m.repere(a=pi if s < 0 else 0):
            m.fut((-1.357, 0, 0), (0.824, 0, 0), 0.052, 0.076, CHATAIGNE, BOIS, 8)
            m.fut((-1.442, 0, 0), (-1.212, 0, 0), 0.079, 0.057, OSIER, BOIS, 8)
            pale = [
                (0.58, -0.036),
                (0.897, -0.147),
                (1.359, -0.163),
                (1.464, -0.107),
                (1.464, 0.115),
                (1.367, 0.172),
                (0.92, 0.165),
                (0.58, 0.051),
            ]
            relief(m, (0, 0, 0), pale, 0.111, COUPE, BOIS, 0.071, True)
            for k in (-1, 1):
                m.bloc((1.253, 0.011, 0.054 * k), (0.103, 0.273, 0.023), VERT, BOIS)
                if m.pres:
                    m.poutre((0.61, 0.003, 0.031 * k), (1.215, 0.003, 0.053 * k), 0.054, CHATAIGNE, BOIS)
            for i in range(4):
                t = -0.861 + i * 0.038
                m.fut((t, 0, 0), (t + 0.033, 0, 0), 0.066, 0.066, OSIER, BOIS, 8)


def glene(m, x, y, z):
    """Boucles distinctes, suspendues à la même cheville et reliées par une surliure."""
    with m.repere(x, y, z):
        m.fut((0, 0, -0.034), (0, 0, 0.244), 0.068, 0.081, NOYER, BOIS, 8)
        cabochon(m, (0, 0, 0.241), 0.053, FER_NOIR, FER)
        for i in range(3):
            r = 0.242 + 0.021 * i
            anneau(
                m,
                (0.033 * sin(2.31 * i), -0.137 - 0.019 * i, 0.091 + 0.039 * i),
                r,
                0.035,
                0.048,
                melange(CORDE, 0.861 + 0.116 * i),
                BOIS,
                18,
                True,
            )
        drisse(
            m,
            [(0.087, 0.078, 0.061), (0.156, 0.065, 0.185), (0.112, -0.023, 0.209), (0.083, -0.093, 0.138)],
            0.023,
            CHENE,
        )
        for i in (-1, 0, 1):
            u = i * 0.143
            y0 = -0.692 - 0.181 * cos(i * 2.28 + 0.403)
            z0 = 0.122 + 0.053 * i
            drisse(m, [(0, -0.393, 0.114), (u, y0, z0), (u, y0 - 0.174, z0)], 0.017)
            flotteur(m, u, y0, z0, 0.074, (ROUGE, BLEU, OSIER)[i + 1])


def volet_lac(m, x, y, z, ton):
    """Trois voliges peintes assemblées par deux bandes et un crochet."""
    with m.repere(x, y, z):
        for i in (-1, 0, 1):
            chanfrein(
                m,
                (i * 0.196, 0, 0.047),
                (0.186, 1.49 - i * 0.014, 0.102),
                melange(ton, 1.0 + 0.094 * i),
                BOIS,
                1,
                0.021,
            )
        for t in (-1, 1):
            m.bloc((0, t * 0.492, 0.103), (0.594, 0.107, 0.086), NOYER, BOIS)
            if m.pres:
                m.bloc((0, t * 0.492, 0.153), (0.463, 0.053, 0.026), FER_NOIR, FER)
                for k in (-1, 1):
                    cabochon(m, (k * 0.169, t * 0.492, 0.166), 0.024, BRONZE)
        m.poutre((-0.218, -0.451, 0.099), (0.213, 0.451, 0.099), 0.086, melange(ton, 0.767), BOIS, 0.067)


def couverture_de_chaume(m):
    """Perches de maintien du chaume et cordes chevauchant le faîtage."""
    for s in (-1, 1):
        for t in (0.686, 0.911):
            z = t * 4 * s
            y = 6.96 - 3.28 * t + 0.017
            m.fut((-5.93, y, z), (5.901, y, z), 0.055, 0.046, CHATAIGNE, BOIS, 7)
        for x in (-5.146, -1.815, 1.472, 4.633):
            m.fut((x, 6.99, 0), (x + 0.096, 3.669, s * 4.039), 0.055, 0.039, NOYER, BOIS, 7)
            if m.pres:
                for t in (0.686, 0.911):
                    with m.repere(x + t * 0.096, 6.96 - 3.28 * t, 4 * t * s):
                        drisse(
                            m,
                            [
                                (-0.102, 0.003, 0.047 * s),
                                (-0.029, 0.095, 0.044 * s),
                                (0.042, 0.113, -0.019 * s),
                                (0.108, 0.047, -0.098 * s),
                            ],
                            0.025,
                            CORDE,
                        )


def attirail(m):
    if not m.lisible:
        return
    couverture_de_chaume(m)
    with m.repere(z=3.32):
        for x in (-10.64 / 3, 10.64 / 3):
            for k in (-1, 1):
                volet_lac(m, x + k * (1.008 if x * k > 0 else 1.092), 1.939, 0, BLEU if x < 0 else VERT)
        aviron(m, -3.558, 3.068, 0.231, 1)
        # Le linteau porte deux crochets et sa coiffe. Garder la prise de la lampe libre.
        chanfrein(m, (0, 3.104, 0.257), (3.149, 0.139, 0.427), CHENE, BOIS, 0, 0.046)
        for k in (-1, 1):
            m.poutre((1.287 * k, 2.822, 0.234), (1.287 * k, 3.196, 0.545), 0.121, NOYER, BOIS)
        for i in range(11):
            x = (i - 5) * 0.293
            m.poutre(
                (x, 3.37, 0.057),
                (x, 3.162, 0.689),
                0.077,
                melange(BLEU, 1 + 0.126 * sin(i * 3.745)),
                BOIS,
                0.284,
            )
        m.bloc((0, 3.113, 0.699), (3.291, 0.139, 0.129), CHATAIGNE, BOIS)
        if m.pres:
            glene(m, 1.811, 2.387, 0.009)
            filet(m, 3.564, 3.268, 0.021, 2.939, 0.664, 0.313, 12)
            for s in (-1, 1):
                for i in (0, 1):
                    m.bloc((s * 0.227, 2.114 + 0.269 * i, 0.188), (0.177, 0.173, 0.046), BLEU, BOIS)
                    cabochon(m, (s * 0.227, 2.114 + 0.269 * i, 0.207), 0.041, OR)
    with m.repere(0, 0, -3.32, pi):
        aviron(m, 2.833, 3.038, 0.226, -1)
        if m.pres:
            filet(m, -2.671, 3.019, 0.013, 3.437, 1.627, 0.224, 14)
            glene(m, 0.471, 2.087, 0.021)
    if m.pres:
        for i in (-1, 1):
            with m.repere(i * 5.32, 0, 0, -i * pi / 2):
                glene(m, -0.347, 2.123, 0.013)
                filet(m, 0.103, 3.186, 0.022, 2.319, 1.164, 0.204, 10)
