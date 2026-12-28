"""Travail du bois, du fer et du foin. Axes des voitures dans les emprises des cours."""

from math import cos, sin, tau

from maillage import BOIS, FER, LAITON, CHAUME, melange
from bati_formes import CHENE, NOYER, CHATAIGNE, BRONZE, FER_NOIR


def cercle(m, r0, r1, largeur, teinte, mat, n):
    """Roues verticales en quatre couronnes. Les jantes ont un sommet exactement au sol."""
    for j in range(n):
        a, b = tau * j / n, tau * (j + 1) / n
        bord = [(r * cos(t), r * sin(t)) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))]
        ar = [(*p, -largeur / 2) for p in bord]
        av = [(*p, largeur / 2) for p in bord]
        ton = melange(teinte, 0.966 + 0.051 * cos(j * 2.761)) if mat == BOIS else teinte
        m.face(av, ton, mat)
        m.face(ar[::-1], ton, mat)
        for i, k in ((1, 2), (3, 0)):
            m.face([ar[i], ar[k], av[k], av[i]], ton, mat)


def roue(m, s):
    n = m.echelle(28, 16, 12)
    if m.lisible:
        cercle(m, 0.709, 0.848, 0.173, CHENE, BOIS, n)
        cercle(m, 0.834, 0.884, 0.192, FER_NOIR, FER, n)
    else:
        cercle(m, 0.726, 0.884, 0.185, NOYER, BOIS, n)
    rayons = m.echelle(12, 8, 6)
    for i in range(rayons):
        a = tau * i / rayons
        m.poutre(
            (0.102 * cos(a), 0.102 * sin(a), 0), (0.783 * cos(a), 0.783 * sin(a), 0), 0.089, CHATAIGNE, BOIS
        )
        if m.pres:
            m.disque(0.782 * cos(a), 0.782 * sin(a), s * 0.09, 0.046, BRONZE, LAITON, 7, 0.051)
    m.disque(0, 0, 0, 0.207, NOYER, BOIS, m.echelle(14, 10, 7), 0.289)
    if m.lisible:
        m.disque(0, 0, s * 0.138, 0.146, FER_NOIR, FER, 10, 0.072)
        m.disque(0, 0, s * 0.183, 0.076, BRONZE, LAITON, 7, 0.049)


def chariot(m):
    """Quatre roues calées, deux essieux, des brancards repliés contre le flanc."""
    foin = m.code == "Roulotte"
    m.bloc((0, 1.083, 0), (5.56, 0.209, 2.441), NOYER, BOIS)
    for s in (-1, 1):
        m.bloc((0, 0.948, s * 0.937), (5.713, 0.332, 0.264), CHENE, BOIS)
        m.fut((s * 1.912, 0.855, -1.501), (s * 1.912, 0.855, 1.501), 0.143, 0.143, FER_NOIR, FER, 10)
        for k in (-1, 1):
            m.bloc((s * 1.912, 0.939, k * 0.94), (0.499, 0.368, 0.432), NOYER, BOIS)
            with m.repere(s * 1.912, 0.855, k * 1.426):
                roue(m, k)
            if m.lisible:
                # Le plan de la cale coupe le bandage en dessous du premier rayon.
                m.bloc((s * 2.486, 0.074, k * 1.423), (0.419, 0.255, 0.235), NOYER, BOIS)
                m.poutre(
                    (s * 2.332, 0.217, k * 1.423), (s * 2.685, 0.038, k * 1.423), 0.047, CHATAIGNE, BOIS, 0.229
                )
        for j in range(4):
            ton = melange(CHENE, 0.881 + 0.081 * j)
            y = 1.274 + 0.218 * j
            m.bloc((0, y, s * 1.194), (5.424, 0.209, 0.103), ton, BOIS)
            if s == -1 or not foin or j <= 1:
                m.bloc((s * 2.663, y, 0), (0.119, 0.206, 2.338), ton, BOIS)
        for k in (-1, 1):
            m.bloc((k * 2.638, 1.541, s * 1.241), (0.152, 1.456, 0.121), NOYER, BOIS)
            if m.lisible:
                m.bloc((k * 2.638, 2.219, s * 1.241), (0.191, 0.178, 0.168), FER_NOIR, FER)
                m.bloc((k * 2.681, 1.367, s * 0.926), (0.115, 1.009, 0.122), NOYER, BOIS)
                m.bloc((k * 2.731, 1.242, s * 0.919), (0.063, 0.141, 0.468), FER_NOIR, FER)
                m.fut(
                    (k * 2.711, 1.241, s * 0.932),
                    (k * 2.803, 1.241, s * 0.932),
                    0.054,
                    0.064,
                    BRONZE,
                    LAITON,
                    8,
                )
        m.poutre((2.29, 1.044, s * 1.215), (0.912, 2.218, s * 1.298), 0.146, CHATAIGNE, BOIS)
        m.bloc((0.592, 2.176, s * 1.281), (4.311, 0.121, 0.156), CHENE, BOIS)
        if m.lisible:
            m.bloc((2.663, 2.136, s * 1.279), (0.194, 0.196, 0.181), FER_NOIR, FER)
            m.bloc((-0.65, 1.851, s * 1.251), (0.157, 0.968, 0.193), NOYER, BOIS)
            m.bloc((-0.65, 2.219, s * 1.262), (0.191, 0.168, 0.209), FER_NOIR, FER)
            m.bloc((-1.501, 2.175, s * 1.28), (0.46, 0.157, 0.171), BRONZE, LAITON)
        if m.pres:
            with m.repere(s * 2.754, 0, 0, -s * tau / 4):
                for k in (-1, 1):
                    m.disque(k * 0.615, 1.362, 0, 0.082, BRONZE, LAITON, 9, 0.106)
                    m.bloc((k * 1.09, 1.396, -0.013), (0.093, 0.398, 0.113), FER_NOIR, FER)
            if not foin:
                for k in range(5):
                    m.bloc((0, 1.187, s * (k + 0.5) * 0.216), (5.21, 0.078, 0.208), CHATAIGNE, BOIS)
    if foin:
        ballot(m)


def ballot(m):
    for i in range(3):
        q = (1.143, 1.431, 1.204)[i]
        with m.repere((i - 1) * 1.62, 1.17, 0, 0.049 * (i - 1)):
            ton = ("c98c38", "e3ac56", "edbe62")[i]
            m.bloc((0, q * 0.5, 0), (1.602, q, 2.129), ton, CHAUME)
            if m.lisible:
                m.bloc((0, q + 0.043, 0), (1.473, 0.169, 1.95), melange(ton, 1.053), CHAUME)
                for k in (-1, 1):
                    m.bloc((0, q + 0.082, k * 0.639), (1.628, 0.138, 0.101), NOYER, BOIS)
                    for s in (-1, 1):
                        m.bloc((s * 0.809, q * 0.495, k * 0.639), (0.077, q + 0.156, 0.104), NOYER, BOIS)
            if m.pres:
                for j in range(30):
                    a = m.r.uniform(-1, 1)
                    x = m.r.uniform(-0.661, 0.661)
                    z = m.r.uniform(-0.911, 0.911)
                    m.poutre(
                        (x, q + 0.114, z),
                        (x + 0.114 * a, q + m.r.uniform(0.115, 0.258), z + 0.146),
                        0.037,
                        melange(ton, m.r.uniform(0.87, 1.22)),
                        CHAUME,
                    )
        if i == 2 and m.pres:
            for j in (-1, 1):
                for k in range(14):
                    y = 1.211 + q * (k + 0.13) * 0.067
                    z = j * m.r.uniform(0.02, 0.974)
                    m.poutre(
                        (2.386, y, z - 0.147),
                        (2.495, y - 0.042, z + 0.098),
                        0.039,
                        melange(ton, m.r.uniform(0.81, 1.29)),
                        CHAUME,
                    )


def paille(m):
    """Pied tassé et quatre retombées de fibres sur une meule stabilisée par son mât."""
    n = m.echelle(29, 17, 11)
    profil = [
        (-0.36, 1.658),
        (0.13, 1.736),
        (0.96, 1.686),
        (1.613, 1.579),
        (1.874, 1.429),
        (2.247, 0.976),
        (2.47, 0.509),
        (2.635, 0.175),
    ]

    def point(a, y, r):
        v = 1 + 0.037 * cos(3 * a + 0.26) + 0.017 * sin(7 * a - 1.566)
        f = max(0, y / 2.63)
        return (0.115 * f + r * cos(a) * v, y + 0.072 * sin(4 * a + 1) * min(1, r), -0.07 * f + r * sin(a) * v)

    def rayon(y):
        for (u, r), (v, s) in zip(profil, profil[1:]):
            if y <= v:
                return r + (s - r) * (y - u) / (v - u)
        return profil[-1][1]

    bas = None
    for j, (y, r) in enumerate(profil):
        cercle = [point(tau * i / n, y, r) for i in range(n)]
        if bas:
            couleur = melange("d49b4d", 0.794 + 0.067 * j)
            for i in range(n):
                b = (i + 1) % n
                m.face(
                    [bas[b], bas[i], cercle[i], cercle[b]],
                    melange(couleur, 0.987 + 0.087 * cos(i * 19.127)),
                    CHAUME,
                    [(i + 0.67, 1), (i, 1), (i, 0), (i + 0.67, 0)],
                )
        bas = cercle
    m.face(bas[::-1], "c08438", CHAUME)
    m.fut((0.111, 2.387, -0.083), (0.144, 2.929, -0.061), 0.142, 0.1, NOYER, BOIS, m.echelle(12, 8, 6))
    if not m.lisible:
        return
    for i in range(6):
        a = tau * i / 6
        m.poutre((0.123, 2.69, -0.051), point(a, 2.287, 1.053), 0.057, NOYER)
        m.poutre(point(a, 2.287, 1.053), point(a, 1.786, 1.563), 0.058, CHENE)
    m.couronne(0.129, 2.718, -0.07, 0.154, 0.071, BRONZE, LAITON, 10)
    # Les franges sont groupées en petites mèches. L'extrémité retombe au
    # hasard mais reste dans le volume utile, même au diamètre de la plus grande meule.
    for j, (y0, y1) in enumerate(
        (
            (1.226, 0.134),
            (1.763, 0.836),
            (2.253, 1.55),
            (2.563, 2.142),
        )
    ):
        nb = (183, 161, 142, 85)[j] if m.pres else (58, 54, 46, 29)[j]
        for i in range(nb):
            a = tau * (i + m.r.uniform(-0.41, 0.4)) / nb
            demi = m.r.uniform(0.021, 0.055) * (0.72 if m.pres else 1.87)
            fin = a + m.r.uniform(-0.056, 0.059)
            b = y1 + m.r.uniform(-0.139, 0.118)
            hauteur = min(2.575, y0 + m.r.uniform(-0.078, 0.071))
            r0 = rayon(hauteur) - (0.127 if m.pres else 0.168)
            r = rayon(b) + m.r.uniform(0.011, 0.070)
            y = b + (hauteur - b) * 0.515
            rr = rayon(y) + m.r.uniform(0.018, 0.056)
            ton = melange(("bc863d", "ce9449", "dba351", "e2ae61")[j], m.r.uniform(0.771, 1.261))
            r0a = point(a - demi, hauteur, r0)
            r0b = point(a + demi, hauteur, r0)
            ra = point((fin + a) * 0.5 - demi, y, rr)
            rb = point((fin + a) * 0.5 + demi, y, rr)
            m.face([r0a, r0b, rb, ra], ton, CHAUME, [(0, 0), (0.211, 0), (0.211, 0.43), (0, 0.43)])
            m.face([ra, rb, point(fin, b, r)], ton, CHAUME, [(0, 0.43), (0.211, 0.43), (0.101, 0.856)])
            if m.pres and i % 3 == 1:
                m.face(
                    [rb, point(fin + 0.017, b - 0.058, r + 0.036), point(fin, b + 0.023, r + 0.027)],
                    melange(ton, 1.071),
                    CHAUME,
                )
