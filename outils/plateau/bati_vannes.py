"""L'est de la Cité, la voûte sur la route tangente et les deux fronts d'eau."""

from math import cos, sin, sqrt, pi, tau

from maillage import melange, BOIS, BLOC, GRÈS, LAITON, FER
from bati_formes import CALCAIRE, IVOIRE, ASSISE, FER_NOIR, OR, BRONZE, NOYER
from bati_plan import TAMBOURS, VANNES


def galerie(m, ton):
    """Les tympans de la seconde voûte ferment d'un seul tenant le dessous de la pile."""
    with m.repere(-27.6, 0, -7.94, pi / 2):
        m.voute(21.64, 3.54, 7.76, 2.944, 7.39, 20.48, CALCAIRE, BLOC, pied=-2.3)
        for z in (-10.23, -5.24, 0.0, 5.24, 10.23) if m.pres else (-10.23, 10.23):
            bout = abs(z) > 10
            m.arc(0, 3.551, z, 7.554, 0.839 if bout else 0.504, 0.841 if bout else 0.511, IVOIRE, GRÈS, 0.383)
            if bout:
                m.bloc((0, 7.342, z), (21.86, 0.518, 1.08), ASSISE, GRÈS)
                if m.lisible:
                    m.arc(0, 3.516, z, 7.495, 0.214, 1.088, BRONZE, LAITON, 0.374, 15)
            if not m.lisible:
                continue
            # Engager les pierres d'angle dans le tympan pour dégager les deux virages.
            pied = z * 0.961 if bout else z
            for k in (-1, 1):
                m.bloc((k * 8.156, 1.283, pied), (1.092, 4.633, 0.931), IVOIRE, BLOC)
                m.bloc((k * 8.116, 3.493, z), (1.674, 0.435, 1.351), CALCAIRE, GRÈS)
                m.bloc((k * 8.303, 0.165, pied), (1.431, 1.073, 1.17), ASSISE, GRÈS)
                if m.pres:
                    with m.repere(k * 7.697, 0, pied, pi * k / 2):
                        if z in (-5.24, 5.24):
                            m.lanterne(0, 2.976, 0.165, 1.43)
                        # Les pierres de chaînage rejoignent le sol à travers
                        # le bandeau continu du soubassement.
                        m.bloc((0, 0.049, 0.058), (0.914, 1.352, 0.176), CALCAIRE, GRÈS)
                        m.bloc((0, 0.114, 0.062), (1.037, 0.891, 0.194), "dbbf94", GRÈS)
                        m.bloc((0, 0.608, 0.063), (0.961, 0.096, 0.167), IVOIRE, GRÈS)
                        for i in range(5):
                            m.bloc(
                                (0, 0.911 + i * 0.514, 0.047),
                                (0.893, 0.481, 0.173),
                                melange(CALCAIRE, 1.0 + 0.093 * cos(i * 27.4)),
                                GRÈS,
                            )
        if m.lisible:
            # Encadrement du départ de la montée sur les deux faces de la pile.
            for k in (-1, 1):
                with m.repere(0, 0, k * 10.24, pi if k == -1 else 0):
                    m.disque(0, 6.69, 0.477, 0.608, ASSISE, GRÈS, 8, 0.28)
                    m.disque(0, 6.69, 0.623, 0.438, OR, LAITON, 8, 0.205)
                    m.disque(0, 6.69, 0.736, 0.331, ton, FER, 8, 0.133)
                    if m.pres:
                        m.lanterne(-k * 8.142, 2.952, 0.326, 1.877)
                        m.lanterne(k * 8.142, 2.952, 0.326, 1.877)
            for k in (-1, 1):
                m.bloc((k * 7.787, 0.549, 0), (0.318, 1.814, 20.539), ASSISE, GRÈS)
                m.bloc((k * 7.729, 1.505, 0), (0.384, 0.149, 20.563), IVOIRE, GRÈS)
                m.bloc((k * 7.681, 3.537, 0), (0.331, 0.159, 20.558), CALCAIRE, GRÈS)


def herse(m, pas, amont):
    """Vantaux reculés, doubles ferrures, puis barreaux qui épousent l'intrados."""
    r = pas * 0.5 - 0.994
    y = 2.038
    h = 1.382
    m.voute(pas, y, r, h, 4.214, 1.626, CALCAIRE, BLOC, pied=-2.65)
    m.bloc((0, 1.157, -0.691), (r * 2.169, 5.42, 0.528), "191e26", BOIS)
    m.arc(0, y - 0.017, 0.854, r - 0.076, 0.481, 0.52, IVOIRE, GRÈS, h / r, m.echelle(17, 11, 7))
    # Les vantaux sont jointifs au dos de la grille, la chaussée ne découvre jamais le lit.
    for k in (-1, 1):
        m.bloc(
            (k * (r * 0.5 + 0.016), 0.48, -0.356),
            (r - 0.046, 3.12, 0.183),
            "474038" if amont else "3b453a",
            BOIS,
        )
        for j in (0, 1):
            m.bloc((k * r * 0.5, 0.564 + j * 1.253, -0.202), (r - 0.112, 0.165, 0.141), BRONZE, LAITON)
        if m.lisible:
            m.bloc((k * (r + 0.146), 0.329, 0.848), (0.435, 3.55, 0.47), IVOIRE, GRÈS)
            m.poutre((k * (r - 0.151), 1.781, -0.169), (k * 0.165, 0.612, -0.169), 0.157, NOYER, BOIS)
    if not m.lisible:
        return
    n = m.echelle(16, 10, 6)
    for i in range(1, n):
        x = r * (2 * i / n - 1.0)
        sommet = y + h * sqrt(1.0 - (x / r) ** 2) + 0.052
        m.bloc(
            (x, sommet * 0.5 - 0.237, 0.493),
            (0.128 if m.pres else 0.164, sommet + 0.476, 0.173),
            FER_NOIR,
            FER,
        )
        if m.pres:
            for j in (0, 1):
                m.disque(x, 0.846 + j * 1.139, 0.696, 0.063, OR, LAITON, 6, 0.086)
    for j in (0, 1):
        m.bloc((0, 0.846 + j * 1.139, 0.574), (2 * r + 0.12, 0.188, 0.18), BRONZE, LAITON)
    if m.pres:
        for i in range(7):
            # La ferrure médiane recouvre le joint de 78 mm entre les vantaux.
            m.bloc(
                (r * (i - 3) * 0.258, 0.303, -0.261),
                (0.108 if i == 3 else 0.062, 3.131, 0.063),
                FER_NOIR,
                FER,
            )


def chenal(m, u, s, w, n, ton):
    """Trois baies plus larges que le lit amont, deux baies à l'aval. Cote d'eau du terrain."""
    pas = (w - 2.28) / n
    with m.repere(u, 0, s * 26.32, pi if s < 0 else 0):
        m.bloc((0, 0.75, -4.615), (w, 6.832, 7.75), "bea686", BLOC)
        m.bloc((0, 4.249, -3.816), (w + 0.392, 0.313, 10.145), IVOIRE, GRÈS)
        if m.lisible:
            with m.repere(0, 0, -8.31, pi):
                m.bloc((0, 1.012, 0.077), (n * pas, 2.451, 0.335), ASSISE, BLOC)
                m.bloc((0, 2.225, 0.097), (n * pas + 0.074, 0.199, 0.427), IVOIRE, GRÈS)
        for i in range(n):
            with m.repere((i - (n - 1) * 0.5) * pas, 0, 0):
                herse(m, pas, s < 0)
                if m.lisible:
                    with m.repere(0, 0, -8.31, pi):
                        m.arc(0, 1.542, 0.144, 1.721, 0.379, 0.465, CALCAIRE, GRÈS, 0.957, 13)
                        for k in (-1, 1):
                            m.bloc((k * 1.91, 0.236, 0.127), (0.375, 2.662, 0.461), CALCAIRE, GRÈS)
                        m.bloc((0, 1.114, 0.11), (3.385, 2.31, 0.204), "695846", BLOC)
                        m.disque(0, 2.172, 0.274, 0.608, ASSISE, GRÈS, 10, 0.175)
                        m.disque(0, 2.172, 0.376, 0.406, BRONZE, LAITON, 10, 0.092)
        for i in range(n + 1):
            x = (i - n * 0.5) * pas
            m.bloc((x, 0.726, 0.279), (2.28, 6.881, 1.996), CALCAIRE, BLOC)
            m.bloc((x, 0.833, 1.063), (1.616, 3.992, 1.643), ASSISE, BLOC)
            m.bloc((x, 2.784, 1.129), (1.859, 0.38, 1.918), IVOIRE, GRÈS)
            m.bloc((x, 4.332, 0.189), (2.447, 0.53, 2.646), CALCAIRE, GRÈS)
            if not m.lisible:
                continue
            m.bloc((x, 4.73, 0.259), (1.222, 0.504, 1.561), ASSISE, BLOC)
            m.bloc((x, 5.01, 0.22), (1.485, 0.238, 1.727), IVOIRE, GRÈS)
            if m.pres:
                for j in range(5):
                    m.bloc(
                        (x, 0.383 + 0.486 * j, 1.918),
                        (1.556, 0.44, 0.28),
                        melange(ASSISE, 1 + 0.091 * cos(j * 71.3)),
                        GRÈS,
                    )
                m.disque(x, 3.552, 1.34, 0.392, BRONZE, LAITON, 10, 0.184)
                m.disque(x, 3.552, 1.463, 0.299, ton, FER, 10, 0.161)
                with m.repere(x, 0, -8.544, pi):
                    m.lanterne(0, 3.429, 0, 1.79)
        if m.lisible:
            for k in (-1, 1):
                m.bloc((w * 0.5 * k, 1.107, -4.512), (0.352, 2.81, 7.94), ASSISE, GRÈS)
                m.bloc((w * 0.5 * k, 2.579, -4.502), (0.511, 0.217, 7.983), CALCAIRE, GRÈS)


def derive(m, ton):
    galerie(m, ton)
    for u, s, w, n in VANNES:
        chenal(m, u, s, w, n, ton)
    for u, v, r in TAMBOURS:
        # Deux tambours de liaison ferment les pointes du chenal sous les piles.
        n = m.echelle(32, 18, 12)
        m.couronne(u, 0.744, v, r, 6.942, "c1a98a", BLOC, n)
        m.couronne(u, 4.348, v, r + 0.155, 0.323, IVOIRE, GRÈS, n)
        if m.lisible:
            m.couronne(u, 0.512, v, r + 0.114, 1.871, ASSISE, GRÈS, n)
            m.couronne(u, 1.49, v, r + 0.215, 0.173, IVOIRE, GRÈS, n)
        if m.pres:
            for j in range(9):
                a = tau * j / 9
                with m.repere(u + r * sin(a), 0, v + r * cos(a), -a):
                    m.bloc((0, 1.653, 0), (0.61, 4.517, 0.451), CALCAIRE, GRÈS)
                    m.bloc((0, 3.937, 0.021), (0.887, 0.356, 0.714), ASSISE, GRÈS)
                    m.bloc((0, 0.455, 0.023), (0.657, 1.81, 0.414), CALCAIRE, GRÈS)
                    if j % 3 == 1:
                        m.lanterne(0, 3.159, 0.19, 1.579)
