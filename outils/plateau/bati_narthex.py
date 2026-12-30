"""Fer Noir, front méridional. Verrière, cinq lanternons et porche sur le même axe."""

from math import sin, cos, pi, tau

from maillage import GRÈS, FER, LAITON, ÉMAIL, melange

from bati_relief import cabochon, chanfrein, anneau, palmette
from profils import tour, cercle, cintre, voussure

ETAIN = "91a298"
BLEU = "495757"
ANTHRACITE = "283834"
NUIT = "192823"
PERLE = "cbd2c8"
FER_VERT = "39493e"


def ogive_du_palais(m):
    """Le blanc s'arrête aux impostes, les colonnes se détachent devant le bronze."""
    n = m.echelle(20, 13, 8)
    z = 139.48

    def profil(r, y, pied):
        # Contrôle des deux tangentes, verticale à la naissance et à 31° à la clef.
        def point(i):
            t = i / n
            q = 1 - t
            return r * q * (q * q + 3 * q * t + 1.961 * t * t), 20.25 + y * t * (
                1.087 * q * q + 1.828 * q * t + t * t
            )

        return [(r, pied)] + [point(i) for i in range(n + 1)]

    cintre(m, profil(7.357, 7.756, 19.5), 20.26, 30.72, z, 133.87, PERLE, GRÈS, voute="3e514d")
    # Retombée à l'arrière. Le deuxième cintre s'éteint au contact de la voûte de la galerie.
    cintre(m, profil(7.268, 7.452, 19.29), 20.37, 30.77, 133.87, 129.528, "586a64", FER, voute="233430")
    for r, h, ep, c, mat in (
        (7.333, 7.751, 0.118, ETAIN, FER),
        (7.446, 7.888, 0.084, "f0f3db", GRÈS),
        (7.655, 8.101, 0.083, "a4ab9d", GRÈS),
        (7.798, 8.283, 0.045, "e5ecc9", GRÈS),
    ):
        if m.lisible or ep > 0.1:
            voussure(m, profil(r, h, 19.687), z + 0.03, ep, c, mat, n=m.echelle(7, 5, 4))
    for s in (-1, 1):
        m.bloc((s * 13.135, 9.44, 134.275), (11.31, 20.44, 9.47), ANTHRACITE, FER)
        m.bloc((s * 14.234, 25.094, 134.014), (8.136, 12.42, 8.739), BLEU, FER)
        # Des ressauts, visibles à hauteur d'œil sur le côté, portent les sommiers.
        for h, e, l, d, c, a in (
            (0.49, 1.926, 11.44, 9.756, "657274", FER),
            (1.556, 0.243, 11.602, 9.803, ETAIN, FER),
            (3.734, 0.111, 10.971, 9.69, "657274", FER),
            (17.496, 0.375, 11.416, 9.793, "526562", FER),
            (18.473, 0.568, 11.71, 10.177, ETAIN, FER),
            (19.15, 0.84, 11.654, 10.232, BLEU, FER),
            (19.632, 0.23, 11.98, 10.526, "adb5ae", FER),
        ):
            m.bloc((s * 13.213, h, 134.271), (l, e, d), c, a)
        x = s * 7.933
        tour(
            m,
            (x, 0, 139.366),
            [
                (-0.715, 0.973),
                (0.226, 0.976),
                (0.357, 0.831),
                (0.98, 0.826),
                (1.095, 0.972),
                (1.242, 0.972),
                (1.468, 0.733),
                (1.932, 0.722),
                (2.107, 0.604),
                (16.93, 0.529),
                (17.212, 0.653),
                (17.479, 0.648),
                (17.837, 0.932),
                (18.211, 1.009),
                (18.373, 0.931),
                (18.76, 1.127),
                (19.461, 1.142),
            ],
            "a5b6b5",
            FER,
            m.echelle(26, 16, 10),
        )
        for y, r, t in (
            (1.263, 0.886, 0.072),
            (1.824, 0.773, 0.084),
            (16.927, 0.586, 0.099),
            (17.29, 0.625, 0.086),
            (18.368, 0.966, 0.083),
        ):
            cercle(m, (x, y, 139.366), r, t, ETAIN, FER, m.echelle(22, 12, 8), frontal=False, pans=5)
        chanfrein(m, (s * 8.74, 19.866, z - 0.17), (3.282, 0.537, 2.273), PERLE, GRÈS, 1, 0.082)
        m.bloc((s * 8.744, 20.14, z - 0.392), (3.414, 0.148, 2.34), "eef1e0", GRÈS)
        for i in range(6):
            a = s * (10.673 + i * 1.333)
            m.bloc((a, 11.563, 139.11), (0.132, 10.961, 0.274), FER_VERT, FER)
            if m.lisible:
                m.disque(a, 16.895, 139.229, 0.136, "65756a", FER, 8, 0.068)
        # L'écu bas-relief est volontairement presque du ton de la pierre.
        y = 25.946
        m.disque(x, y, z + 0.022, 0.889, "778674", GRÈS, 18, 0.095)
        anneau(m, (x, y, z + 0.076), 0.927, 0.091, 0.081, "dce0d4", GRÈS)
        if m.lisible:
            for i in range(7):
                palmette(m, (x, y, z + 0.162), 0.799, 0.285, 0.093, i * tau / 7, PERLE, GRÈS)
            cabochon(m, (x, y, z + 0.23), 0.201, "d2debf", FER)
    for h, e, l, d, c in (
        (30.315, 0.166, 20.546, 6.413, "e0ebdf"),
        (30.612, 0.354, 20.51, 6.357, "9da9a0"),
        (30.949, 0.412, 21.128, 6.943, "d6dfd1"),
        (31.209, 0.231, 21.438, 7.18, "ebefe1"),
    ):
        chanfrein(m, (0, h, 136.618), (l, e, d), c, GRÈS, 1, min(0.063, e * 0.17))


def verriere(m):
    """Éventail de verres et de longues nervures cintrées devant le grand tambour."""

    # Chaque travée est un profil de l'arc. La vitre ferme également le dessus
    # pour que le raccord au grand dôme reste visible en vol.
    def cote(x):
        return 45.667 - 0.02304 * x * x

    v = 135.872
    for s in (-1, 1):
        m.bloc((s * 16.073, 27.906, 134.898), (12.758, 5.946, 6.88), NUIT, FER)
        for i in range(14):
            x = s * (10.364 + i * 0.882)
            m.bloc((x, 27.573, 138.396), (0.247, 5.84, 0.394), BLEU, FER)
            if m.lisible:
                m.bloc((x, 29.872, 138.555), (0.516, 0.236, 0.387), ETAIN, FER)
        for y, w, c in (
            (25.084, 0.513, BLEU),
            (30.037, 0.411, FER_VERT),
            (30.476, 0.494, ANTHRACITE),
            (30.789, 0.151, ETAIN),
        ):
            m.bloc((s * 16.326, y, 136.786), (13.082, w, 4.118), c, FER)
        for i in range(6):
            x = 3.742 * i
            b = x + 3.742
            p = cote(x)
            q = cote(b)
            if i >= 1:
                pts = [(s * x, 30.66, v), (s * b, 30.66, v), (s * b, q, v), (s * x, p, v)]
                m.face(pts if s == 1 else pts[::-1], melange("758377", 0.94 + 0.08 * cos(i * 27.7)), ÉMAIL)
                pts = [(s * x, p, v), (s * b, q, v), (s * b, q, 118.16), (s * x, p, 118.16)]
                m.face(pts if s == 1 else pts[::-1], FER_VERT, FER)
            if i > 0:
                m.bloc((s * b, (q + 30.47) / 2, v + 0.12), (0.42, q - 30.47, 0.38), ANTHRACITE, FER)
                if m.lisible:
                    m.bloc((s * b, (q + 30.47) / 2, v + 0.28), (0.094, q - 30.47, 0.159), "647361", FER)
        for y in (31.08, 33.404, 35.88, 38.36, 40.86):
            x = ((45.667 - y) / 0.02304) ** 0.5
            m.bloc((s * (x + 6) / 2, y, v + 0.064), (x - 6, 0.293, 0.346), ANTHRACITE, FER)
        m.bloc((s * 22.236, 32.671, 126.932), (0.724, 4.632, 17.989), BLEU, FER)
        m.bloc((s * 22.084, 31.865, 135.583), (1.312, 3.519, 1.824), ANTHRACITE, FER)
    n = m.echelle(58, 36, 22)
    for dy, dz, e, c in (
        (0.031, 0.15, 0.498, NUIT),
        (0.68, 0.164, 0.481, BLEU),
        (0.287, 0.598, 0.096, ETAIN),
        (1.245, 0.315, 0.142, "92a297"),
    ):
        pts = [(x, cote(x) + dy, v + dz) for x in (22.928 * (2 * j / n - 1) for j in range(n + 1))]
        m.courbe(pts, e, c, FER, n=m.echelle(8, 6, 4), lisser=True)


def coupole(m, x, z, y, r, h, teinte, *, centre=False):
    """Calotte douce et nervures de cuivre terni, avec collerette ajourée à l'avant."""
    n = m.echelle(48, 28, 18) if centre else m.echelle(32, 22, 14)
    p = m.echelle(16, 10, 7)

    def section(i):
        a = pi * 0.498 * i / p
        return y + h * sin(a), r * cos(a) * (1 + 0.075 * sin(a))

    tour(m, (x, 0, z), [section(i) for i in range(p + 1)], teinte, FER, n, nuance=0.036)
    for j in range(12):
        a = tau * (j + 0.5) / 12
        pts = [(x + q * cos(a), t, z + q * sin(a)) for t, q in (section(i) for i in range(p))]
        m.courbe(pts, [0.101 - 0.059 * i / p for i in range(p)], "687567", FER, m.echelle(5, 4, 3))
    for dy, w, dr, c in (
        (-0.612, 0.371, 0.211, ANTHRACITE),
        (-0.311, 0.242, 0.624, ETAIN),
        (0.016, 0.436, 0.347, FER_VERT),
        (0.196, 0.104, 0.211, BLEU),
    ):
        m.couronne(x, y + dy, z, r + dr, w, c, FER, n)
    if centre:
        tour(
            m,
            (x, y + h, z),
            [
                (-0.26, 1.882),
                (0.143, 1.293),
                (0.854, 0.604),
                (1.711, 0.292),
                (1.893, 0.613),
                (2.456, 0.227),
                (5.716, 0.029),
            ],
            "7c7f64",
            LAITON,
            m.echelle(16, 12, 8),
        )
        m.fut((-1.348, y + h + 2.01, z), (1.348, y + h + 2.01, z), 0.12, 0.12, ETAIN, FER, 8)
    else:
        m.couronne(x, y + h, z, 0.613, 0.148, ETAIN, FER, n // 2)
    pas = 56 if centre else 40
    bas = 31.21 if centre else y - 3.68
    tour(m, (x, 0, z), [(bas - 0.25, r - 0.71), (y - 0.292, r - 0.71)], NUIT, FER, n)
    for i in range(pas):
        a = tau * i / pas
        with m.repere(x - (r - 0.312) * sin(a), 0, z + (r - 0.312) * cos(a), a):
            m.bloc((0, (y + bas - 0.49) / 2, 0), (0.366, y - bas - 0.49, 0.85), "52604f", FER)
            if m.lisible or centre:
                m.bloc((0, y - 0.871, 0), (0.721, 0.618, 0.943), "60715c", FER)
                m.bloc((0, bas + 0.237, 0.013), (0.581, 0.584, 0.978), BLEU, FER)
                if m.lisible:
                    m.fut((0, y - 1.742, 0.135), (0, y - 0.94, 0.135), 0.194, 0.473, ETAIN, FER, 6)


def auvent(m):
    verriere(m)
    coupole(m, 0, 134.977, 35.128, 10.291, 11.723, "78816e", centre=True)
    for s in (-1, 1):
        x, z = 31.734 * s, 124.386
        tour(
            m,
            (x, 0, z),
            [(21.3, 9.872), (27.689, 9.678), (29.543, 9.512), (31.302, 9.986)],
            BLEU,
            FER,
            m.echelle(32, 22, 14),
        )
        coupole(m, x, z, 34.547, 9.684, 10.245, "495849")
        # Tourelles basses, visibles de part et d'autre du porche.
        x, z = 19.162 * s, 134.478
        rq = 8.186
        tour(
            m,
            (x, 0, z),
            [
                (-0.9, 8.304),
                (1.051, 8.428),
                (1.446, 8.319),
                (1.758, 8.043),
                (13.284, 7.995),
                (14.311, 8.292),
                (16.321, 8.264),
                (17.053, 8.001),
            ],
            "33423e",
            FER,
            m.echelle(36, 24, 16),
        )
        for y, r, e, c in (
            (0.787, 8.464, 0.161, ETAIN),
            (2.266, 8.138, 0.32, BLEU),
            (3.153, 8.084, 0.142, ETAIN),
            (10.012, 8.135, 0.19, BLEU),
            (13.124, 8.228, 0.343, BLEU),
            (13.714, 8.269, 0.111, ETAIN),
            (15.391, 8.401, 0.227, ANTHRACITE),
            (16.676, 8.383, 0.294, ETAIN),
        ):
            m.couronne(x, y, z, r, e, c, FER, m.echelle(36, 24, 16))
        if m.lisible:
            for j in range(-9, 10):
                a = tau * j / 36
                with m.repere(x - 8.112 * sin(a), 0, z + 8.112 * cos(a), a):
                    m.bloc((0, 8.11, 0), (0.126, 9.604, 0.293), BLEU, FER)
                    m.disque(0, 14.764, 0.147, 0.256, NUIT, FER, 10, 0.143)
                    anneau(m, (0, 14.764, 0.265), 0.27, 0.049, 0.048, ETAIN, FER)
        coupole(m, x, z, 20.143, rq, 8.716, "465441")
