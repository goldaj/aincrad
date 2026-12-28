"""Une pause au bout de l'avenue. Les ajouts n'occultent pas la rampe basse du plan."""

from math import sin, cos, pi, tau

from maillage import GRÈS, FER, LAITON, LAMPE, melange
from bati_formes import ASSISE, CALCAIRE, IVOIRE, FER_NOIR, OR, BRONZE

PATINE = "387780"
ENCRE = "304f64"
CRAIE = "eee2c9"


def assises(m):
    """Trois sièges de pierre jointifs sur un même arc, avec deux variantes de dossier."""
    claire = m.code == "Exedre0"
    ton = CALCAIRE if claire else "cdbb9e"
    for i in (-1, 0, 1):
        with m.repere(i * 1.593, 0, i * i * 0.158, i * 0.212):
            m.bloc((0, 0.441, 0), (1.624, 0.145, 0.827), IVOIRE, GRÈS)
            if not m.lisible:
                m.bloc((0, 0.136, 0), (0.86, 0.504, 0.611), ton, GRÈS)
                m.bloc((0, 0.821, -0.372), (1.683, 0.604, 0.159), ton, GRÈS)
                continue
            m.bloc((0, 0.347, 0), (1.583, 0.106, 0.735), ton, GRÈS)
            for s in (-1, 1):
                m.bloc((s * 0.48, 0.004, 0), (0.244, 0.747, 0.66), ASSISE, GRÈS)
                m.bloc((s * 0.48, 0.094, 0), (0.321, 0.184, 0.782), ton, GRÈS)
                m.bloc((s * 0.48, 0.279, 0), (0.307, 0.113, 0.716), IVOIRE, GRÈS)
                m.bloc((s * 0.657, 0.686, -0.337), (0.147, 0.968, 0.193), ton, GRÈS)
                if m.pres:
                    m.disque(s * 0.657, 0.807, -0.219, 0.048, BRONZE, LAITON, 8)
            m.bloc((0, 1.063, -0.359), (1.681, 0.136, 0.207), CRAIE, GRÈS)
            m.bloc((0, 0.578, -0.338), (1.691, 0.117, 0.199), PATINE, FER)
            if not claire:
                m.bloc((0, 0.787, -0.355), (1.693, 0.38, 0.106), ton, GRÈS)
            if m.pres:
                # Déclinaison du même éventail par petits arcs en retrait. Les vides
                # du dossier laissent voir le sol de l'autre côté des bancs ajourés.
                for j in range(3):
                    x = (j - 1) * 0.39
                    for k in (-1, 1):
                        m.poutre((x + k * 0.184, 0.581, -0.269), (x, 1.028, -0.276), 0.037, PATINE, FER)
                    m.disque(x, 0.752, -0.266, 0.054, OR, LAITON, 7, 0.056)
                m.bloc((0, 1.135, -0.352), (1.659, 0.033, 0.179), BRONZE, LAITON)
                m.bloc((0, 0.422, 0.419), (1.598, 0.033, 0.022), BRONZE, LAITON)
                if i:
                    m.bloc((i * 0.733, 0.511, 0.007), (0.174, 0.524, 0.814), ton, GRÈS)
                    m.poutre((i * 0.733, 0.778, 0.345), (i * 0.733, 0.821, -0.321), 0.119, IVOIRE, GRÈS)
                    m.disque(i * 0.733, 0.634, 0.429, 0.073, PATINE, FER, 10)


def lanterneau(m):
    """Deux lanternes suspendues à la traverse, faîtière à pointe de laiton."""
    n = m.echelle(16, 10, 7)
    m.couronne(0, 0.134, 0, 0.734, 0.795, ASSISE, GRÈS, 8)
    m.colonne(0, 0, 0.231, 1.169, 0.482, CALCAIRE, GRÈS, 8)
    m.fut((0, 1.158, 0), (0, 5.257, 0), 0.193, 0.114, ENCRE, FER, n)
    m.fut((0, 5.159, 0), (0, 5.784, 0), 0.29, 0.019, BRONZE, LAITON, 8)
    m.bloc((0, 4.676, 0), (3.081, 0.109, 0.133), PATINE, FER)
    if m.lisible:
        m.boule((0, 5.723, 0), (0.138, 0.219, 0.138), OR, LAITON, 9, 5)
        for y, r, t in [
            (0.254, 0.761, IVOIRE),
            (1.151, 0.531, IVOIRE),
            (1.337, 0.319, BRONZE),
            (2.14, 0.239, PATINE),
            (4.721, 0.201, OR),
        ]:
            m.moulure(0, y, 0, r, 0.106, t, GRÈS if y < 1.3 else LAITON, n)
        for j in range(8):
            a = tau * j / 8
            with m.repere(0.172 * sin(a), 0, 0.172 * cos(a), -a):
                m.poutre((0, 1.452, 0.028), (0, 4.178, -0.036), 0.033, BRONZE, LAITON)
    for k in (-1, 1):
        x = k * 1.274
        m.fut((x, 3.376, 0), (x, 4.04, 0), 0.222, 0.338, "ffdb85", LAMPE, 8)
        m.fut((x, 4.036, 0), (x, 4.366, 0), 0.417, 0.058, PATINE, FER, 8)
        m.fut((x, 3.371, 0), (x, 3.201, 0), 0.249, 0.063, BRONZE, LAITON, 8)
        m.poutre((x, 4.338, 0), (x, 4.699, 0), 0.067, FER_NOIR, FER)
        if m.lisible:
            m.poutre((k * 0.049, 3.758, 0), (k * 0.894, 4.697, 0), 0.105, PATINE, FER)
            m.couronne(x, 4.02, 0, 0.373, 0.069, OR, LAITON, 8)
            m.couronne(x, 3.374, 0, 0.261, 0.074, FER_NOIR, FER, 8)
            for j in range(8):
                a = tau * j / 8
                m.poutre(
                    (x + 0.223 * cos(a), 3.37, 0.223 * sin(a)),
                    (x + 0.336 * cos(a), 4.045, 0.336 * sin(a)),
                    0.045,
                    BRONZE,
                    LAITON,
                )
        if m.pres:
            # La volute suit une courbe de Bézier quadratique réduite en segments.
            def point(t):
                return (
                    k * (0.149 * (1 - t) ** 2 + 2 * 0.448 * t * (1 - t) + 1.601 * t * t),
                    4.959 * (1 - t) ** 2 + 2 * 5.264 * t * (1 - t) + 4.67 * t * t,
                    0,
                )

            for j in range(8):
                m.poutre(point(j / 8), point((j + 1) / 8), 0.065, OR, LAITON)
            m.boule((k * 1.568, 4.686, 0), (0.147, 0.181, 0.147), BRONZE, LAITON, 9, 5)
            m.boule((x, 3.178, 0), (0.081, 0.116, 0.081), OR, LAITON, 8, 4)


def aiguille(m, r, y):
    """Seize triangles de cuivre et de pierre colorée. Aucune inscription rapportée."""

    def xy(a, r, dy=0):
        return r * sin(a), y + dy, r * cos(a)

    for j in range(8):
        a = j * tau / 8
        k = 0.94 if j % 2 == 0 else 0.707
        pointe = xy(a, k * r)
        centre = (0, y + 0.004, 0)
        m.face([centre, pointe, xy(a + pi / 8, r * 0.243)], OR, LAITON)
        m.face([centre, xy(a - pi / 8, r * 0.243), pointe], BRONZE, LAITON)


def balise(m):
    n = m.echelle(24, 16, 8)
    m.couronne(0, 0.021, 0, 0.784, 0.391, ASSISE, GRÈS, 8)
    m.fut((0, 0.208, 0), (0, 0.957, 0), 0.619, 0.48, CALCAIRE, GRÈS, 8)
    m.moulure(0, 0.965, 0, 0.703, 0.136, IVOIRE, GRÈS, n)
    m.couronne(0, 1.059, 0, 0.706, 0.082, BRONZE, LAITON, n)
    if m.lisible:
        m.couronne(0, 1.11, 0, 0.627, 0.027, ENCRE, FER, n)
        aiguille(m, 0.609, 1.13)
        m.couronne(0, 1.144, 0, 0.074, 0.029, OR, LAITON, 8)
        for j in range(8):
            a = tau * (j + 0.5) / 8
            with m.repere(0.512 * sin(a), 0.58, 0.512 * cos(a), -a):
                m.disque(0, 0, 0.031, 0.138, PATINE, FER, 10, 0.056)
                m.disque(0, 0, 0.077, 0.081, OR, LAITON, 10, 0.055)


def rose(m):
    """Incrustation affleurante sur la légère pente du parvis de la pointe."""
    n = m.echelle(64, 48, 32)
    m.couronne(0, -0.076, 0, 5.4, 0.175, ASSISE, GRÈS, n)
    if not m.lisible:
        return
    m.couronne(0, 0.011, 0, 4.237, 0.007, ENCRE, GRÈS, n)
    aiguille(m, 4.161, 0.018)
    m.couronne(0, 0.018, 0, 0.274, 0.021, OR, LAITON, 16)
    for j in range(n):
        a, b = tau * j / n, tau * (j + 1) / n

        def couronne(r, s, y, ton, matiere):
            m.face([(u * sin(t), y, u * cos(t)) for t, u in ((a, r), (a, s), (b, s), (b, r))], ton, matiere)

        couronne(4.197, 4.409, 0.018, BRONZE, LAITON)
        couronne(
            4.408, 5.268, 0.014, melange(IVOIRE if j % 4 else CALCAIRE, 0.991 + 0.086 * cos(4.25 * j)), GRÈS
        )
        couronne(5.261, 5.388, 0.016, BRONZE, LAITON)
        if m.pres:
            couronne(4.694, 5.114, 0.018, PATINE if j % 4 else OR, GRÈS if j % 4 else LAITON)
            if not j % 4:
                with m.repere(a=-a):
                    m.bloc((0, 0.016, 4.886), (0.104, 0.014, 0.789), OR, LAITON)


def mobilier(m):
    if m.code.startswith("Exedre"):
        assises(m)
    elif m.code == "Lanterneau":
        lanterneau(m)
    elif m.code == "Rose":
        rose(m)
    else:
        balise(m)
