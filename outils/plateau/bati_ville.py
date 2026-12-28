"""Composition de la place et du marché sur le pavement du sud de la Cité."""

from math import cos, sin, pi, tau
from maillage import BOIS, GRÈS, LAITON, FER, LAMPE, ÉMAIL, ÉTOFFE, PATE, melange
from bati_formes import ASSISE, CALCAIRE, CHENE, CHATAIGNE, FER_NOIR, OR, IVOIRE, NOYER, BRONZE
from bati_bourgs import carafe
from bati_jardinieres import jardiniere
from bati_cours import fanal
from bati_ciselure import attaches, pommette

MARBRE = "648187"
PAVES = "ceb992"
VERDE = "397575"


def gravure(m, points, ton, y=0.037, mat=GRÈS):
    # Le plateau de la Cité présente une pente vers le sud de 1,25 mm par
    # mètre, au centimètre près. La pierre suit le sol sans seuil de marche.
    m.face([(x, y - z * 0.00125, z) for x, z in points], ton, mat)


def parterre(m):
    """Douze rayons autour du portail et des joints alignés sur les cadrans."""
    n = m.echelle(192, 144, 72)

    def xy(r, a):
        return r * sin(a), r * cos(a)

    for r, w, ton in [
        (10.02, 4.412, PAVES),
        (14.43, 1.153, MARBRE),
        (15.58, 0.328, "db9e42"),
        (15.91, 2.067, CALCAIRE),
        (17.98, 1.022, "527a78"),
        (19.0, 0.36, OR),
        (19.36, 4.187, "eacfa4"),
        (23.55, 0.724, MARBRE),
        (24.28, 1.046, CALCAIRE),
        (41.51, 0.816, "be8752"),
        (42.33, 1.68, MARBRE),
        (44.02, 1.299, "c8b08d"),
        (47.63, 0.379, OR),
        (48.02, 0.779, MARBRE),
        (49.13, 0.512, CALCAIRE),
        (76.76, 1.133, MARBRE),
        (77.91, 0.468, CALCAIRE),
        (78.39, 0.714, "a27c51"),
        (85.37, 0.725, MARBRE),
        (86.13, 0.275, "eab24c"),
    ]:
        for i in range(n):
            angle = tau / n
            a = i * angle
            b = (i + 0.985) * angle
            gravure(
                m,
                [xy(r, a), xy(r + w, a), xy(r + w, b), xy(r, b)],
                melange(ton, 1.0 + 0.093 * sin(i * 10.403)),
                0.036,
                LAITON if ton == OR else GRÈS,
            )
    for i in range(24):
        a = tau * i / 24
        r = 40.87 if not i % 2 else 32.67
        gravure(m, [xy(25.361, a - 0.092), xy(25.361, a - 0.002), xy(r, a)], "507478")
        gravure(m, [xy(25.361, a + 0.092), xy(25.361, a + 0.002), xy(r, a)], "eace8d")
        if m.lisible:
            t = 41.256 if not i % 2 else 33.211
            gravure(
                m, [xy(25.375, a - 0.103), xy(25.375, a - 0.093), xy(r, a), xy(t, a)], "f7cb68", 0.039, LAITON
            )
            gravure(m, [xy(25.375, a + 0.103), xy(25.375, a + 0.093), xy(r, a), xy(t, a)], "6c4a31")
        if i % 2:
            gravure(m, [xy(34.918, a), xy(37.679, a - 0.034), xy(40.544, a), xy(37.679, a + 0.034)], "ac794c")
            gravure(
                m, [xy(35.837, a), xy(37.679, a - 0.016), xy(39.581, a), xy(37.679, a + 0.016)], "edd99a", 0.048
            )
        else:
            for j in range(2):
                k = a + j * pi / 12
                gravure(
                    m,
                    [xy(19.872, k), xy(21.442, k - 0.079), xy(23.12, k), xy(21.442, k + 0.079)],
                    MARBRE if j else "a34832",
                    0.049,
                )
        if m.lisible:
            for j in range(2):
                k = a + j * tau / 48
                gravure(
                    m, [xy(45.316, k - 0.038), xy(47.51, k), xy(45.316, k + 0.038)], "8a5637" if j else "47878e"
                )
    # Au pied de chaque poteau, un disque accompagne le seuil joaillier.
    for i in range(4):
        a = i * pi / 2
        for k in (-1, 1):
            b = a + k * 0.478
            gravure(
                m,
                [xy(11.714, b - 0.085), xy(13.357, b - 0.055), xy(13.365, b + 0.055), xy(11.714, b + 0.085)],
                MARBRE,
                0.049,
            )


def antichambre(m):
    """Seuil du palais à filets de cuivre, cour pavée et entrée en tapis sombre."""
    teintes = ("a7aaa4", "b7b7aa", "c1c1b5", "ada9a0")
    pas = 1.621
    nb = 28 if m.lisible else 2
    # Lit de mortier sous les joints. Le terrain varie de moins de 8 mm
    # autour du plan incliné du seuil et les dalles sont à 37 mm.
    gravure(m, [(-26.92, -22.14), (26.92, -22.14), (26.92, 22.86), (-26.92, 22.86)], "414c50", 0.021)
    for i in range(nb):
        z = -22.14 + i * 45.0 / nb
        z1 = z + 45.0 / nb - 0.023
        for x0, x1, ton in [
            (-26.92, -19.67, "9babac"),
            (-19.634, -17.671, "5a6874"),
            (-17.648, -6.14, teintes[(i + 2) % 4]),
            (-6.105, -5.631, "d0a259"),
            (-5.61, 5.61, "435c69"),
            (5.631, 6.105, "d0a259"),
            (6.14, 17.648, teintes[(i + 1) % 4]),
            (17.671, 19.634, "5a6874"),
            (19.67, 26.92, "9babac"),
        ]:
            n = max(1, round((x1 - x0) / pas)) if m.lisible else 1
            for j in range(n):
                u = x0 + (x1 - x0) * j / n
                v = x0 + (x1 - x0) * (j + 1) / n - 0.017
                gravure(
                    m, [(u, z), (v, z), (v, z1), (u, z1)], melange(ton, 0.918 + 0.107 * cos(i * 372 + j * 4.63))
                )
        if i % 4 == 1:
            for k in (-1, 1):
                gravure(m, [(0, z), (k * 4.51, z + 2.35), (k * 4.51, z + 3.01), (0, z + 0.62)], "d5c7a6", 0.05)


def lanterne_de_rue(m, x, y, z, k, ton, verre, nb):
    """Verrière à pans coupés. La garde et la collerette restent à moyenne distance."""
    with m.repere(x, y, z):
        n = nb if m.lisible else min(nb, 5)
        m.fut((0, -0.563 * k, 0), (0, -0.366 * k, 0), 0.118 * k, 0.381 * k, BRONZE, LAITON, n)
        m.fut((0, -0.369 * k, 0), (0, 0.368 * k, 0), 0.319 * k, 0.427 * k, verre, LAMPE, n)
        m.fut((0, 0.409 * k, 0), (0, 0.762 * k, 0), 0.526 * k, 0.081 * k, ton, FER, n)
        if not m.lisible:
            return
        m.couronne(0, 0.378 * k, 0, 0.531 * k, 0.113 * k, FER_NOIR, FER, n)
        m.couronne(0, -0.367 * k, 0, 0.392 * k, 0.073 * k, FER_NOIR, FER, n)
        m.couronne(0, 0.761 * k, 0, 0.114 * k, 0.112 * k, BRONZE, LAITON, n)
        for i in range(nb):
            # Le premier sommet de fut() sur axe Y est en +Z, même sur les six pans.
            u, v = sin(tau * i / nb) * k, cos(tau * i / nb) * k
            m.poutre(
                (u * 0.344, -0.442 * k, v * 0.344), (u * 0.452, 0.379 * k, v * 0.452), 0.054 * k, FER_NOIR, FER
            )
            if m.pres:
                m.poutre(
                    (u * 0.517, 0.431 * k, v * 0.517),
                    (u * 0.086, 0.759 * k, v * 0.086),
                    0.034 * k,
                    BRONZE,
                    LAITON,
                )
        if m.pres:
            m.couronne(0, -0.517 * k, 0, 0.187 * k, 0.034 * k, OR, LAITON, nb)


def socle(m, profil):
    """Trois assises contre le sol et une pastille de bronze aux points de rencontre."""
    m.bloc((0, 0.237, 0), (0.719, 1.215, 0.709), ASSISE, GRÈS)
    if not m.lisible:
        return
    m.bloc((0, 0.784, 0), (0.927, 0.193, 0.931), CALCAIRE, GRÈS)
    m.bloc((0, 0.046, 0), (0.887, 0.226, 0.887), "bcaa8f", GRÈS)
    if m.pres:
        m.bloc((0, 0.654, 0), (0.805, 0.085, 0.823), "b09567", GRÈS)
        m.bloc((0, 0.175, 0), (0.788, 0.054, 0.795), "86785f", GRÈS)
        for s in (-1, 1):
            with m.repere(a=0 if s == 1 else pi):
                m.disque(0, 0.412, 0.351, 0.199, BRONZE, LAITON, 10, 0.074)
                m.disque(
                    0, 0.412, 0.389, 0.152, ("784138", "327676", "ac8842", "3a5675")[profil], ÉMAIL, 10, 0.026
                )
                m.disque(0, 0.412, 0.408, 0.097, OR, LAITON, 4 + profil, 0.021)


def fanaux(m):
    """Lanterne de boulevard ou aiguille de la place sur un socle de calcaire."""
    grand = m.code == "Dais"
    if not grand:
        profil = int(m.code[-1])
        socle(m, profil)
        if profil == 0 and m.lisible:
            fanal(m, 0, 0.837, 0, 1.357)
            return
        n = m.echelle(10, 8, 5)
        haut = (3.47, 5.286, 5.447, 3.686)[profil]
        m.fut((0, 0.771, 0), (0, haut, 0), 0.172, 0.122, FER_NOIR, FER, n)
        if m.lisible:
            m.fut((0, 0.791, 0), (0, 1.352, 0), 0.334, 0.211, VERDE, FER, n)
            for h, r in ((0.916, 0.392), (1.322, 0.244), (1.547, 0.215), (2.817, 0.202)):
                m.couronne(0, h, 0, r, 0.098, BRONZE, LAITON, n)
            if profil == 3:
                m.couronne(0, haut - 0.159, 0, 0.201, 0.098, BRONZE, LAITON, n)
        if profil in (0, 3):
            lanterne_de_rue(m, 0, haut + 0.65, 0, 1.269, "33526c" if profil else VERDE, "ffdf99", 6)
            if m.lisible:
                m.fut((0, haut + 1.567, 0), (0, haut + 2.031, 0), 0.087, 0.005, OR, LAITON, n)
        else:
            # Potence unique au-dessus de la chaussée ou paire dans l'axe du trottoir.
            for s in (1,) if profil == 1 else (-1, 1):
                with m.repere(a=pi / 2 if profil == 1 else 0):
                    m.poutre((0, haut - 0.256, 0), (s * 1.567, haut - 0.011, 0), 0.138, FER_NOIR, FER)
                    m.poutre((0, haut - 1.228, 0), (s * 1.168, haut - 0.076, 0), 0.096, FER_NOIR, FER)
                    m.poutre((s * 1.413, haut - 0.027, 0), (s * 1.413, haut - 0.36, 0), 0.075, BRONZE, LAITON)
                    if m.pres:
                        attaches(m, s, haut)
                    lanterne_de_rue(
                        m,
                        s * 1.413,
                        haut - 1.182,
                        0,
                        1.118,
                        "447779" if profil == 1 else "80573d",
                        "ffd998" if profil == 1 else "ffe0b0",
                        8 if profil == 1 else 6,
                    )
                    if m.lisible:
                        m.poutre(
                            (s * 0.443, haut - 0.76, 0), (s * 0.443, haut - 0.146, 0), 0.059, BRONZE, LAITON
                        )
                        m.couronne(s * 1.413, haut - 1.808, 0, 0.099, 0.133, OR, LAITON, 6)
            pommette(m, haut, VERDE)
            if m.lisible and profil == 2:
                m.banniere(0, haut - 0.923, 0.191, 0.816, 1.83, "863e37")
        return
    m.couronne(0, 0.13, 0, 1.292, 0.79, ASSISE, GRÈS, 8)
    m.couronne(0, 0.718, 0, 1.139, 0.475, CALCAIRE, GRÈS, 8)
    m.fut((0, 0.841, 0), (0, 2.187, 0), 0.941, 0.673, "a66338", GRÈS, 8)
    m.couronne(0, 2.27, 0, 0.861, 0.21, BRONZE, LAITON, 8)
    m.fut((0, 2.355, 0), (0, 7.877, 0), 0.527, 0.367, "436169", FER, 12)
    m.couronne(0, 7.753, 0, 0.647, 0.346, BRONZE, LAITON, 10)
    m.couronne(0, 8.243, 0, 0.397, 0.642, VERDE, FER, 10)
    m.fut((0, 8.506, 0), (0, 10.368, 0), 0.453, 0.018, OR, LAITON, 10)
    m.boule((0, 8.659, 0), (0.537,) * 3, "85baa9", ÉMAIL, 10, 5)
    for s in (-1, 1):
        m.poutre((0, 6.616, 0), (s * 2.332, 7.239, 0), 0.193, FER_NOIR, FER)
        m.poutre((0, 5.247, 0), (s * 1.995, 7.121, 0), 0.163, FER_NOIR, FER)
        m.fut((s * 2.175, 6.017, 0), (s * 2.175, 6.874, 0), 0.347, 0.435, "ffe3a1", LAMPE, 8)
        m.fut((s * 2.175, 6.827, 0), (s * 2.175, 7.227, 0), 0.52, 0.092, VERDE, FER, 8)
        m.fut((s * 2.175, 5.648, 0), (s * 2.175, 6.046, 0), 0.031, 0.382, BRONZE, LAITON, 8)
        if m.lisible:
            for j in (-1, 1):
                for k in (-1, 1):
                    m.poutre(
                        (s * 2.175 + j * 0.258, 6.017, k * 0.258),
                        (s * 2.175 + j * 0.324, 6.87, k * 0.324),
                        0.053,
                        FER_NOIR,
                        FER,
                    )
            m.poutre((s * 0.214, 3.256, 0), (s * 0.307, 6.428, 0), 0.068, OR, LAITON)
    if m.lisible:
        m.banniere(0, 6.557, 0.641, 1.434, 3.789, "a23c2e")
        m.bloc((0, 6.557, 0.298), (0.128, 0.159, 0.91), BRONZE, LAITON)
    if m.pres:
        for j in range(8):
            a = tau * (j + 0.5) / 8
            with m.repere(a=a):
                m.disque(0, 1.623, 0.778, 0.218, BRONZE, LAITON, 12, 0.111)
                m.disque(0, 1.623, 0.86, 0.143, VERDE, ÉMAIL, 10, 0.09)


def corbeille(m):
    """Banquette double, jardinières et haie basse sur la couronne de la place."""
    from bati_jardinieres import buis

    m.bloc((0, 0.327, 0), (6.772, 1.538, 1.341), "c4b498", GRÈS)
    m.bloc((0, 1.146, 0), (7.086, 0.266, 1.694), CALCAIRE, GRÈS)
    buis(m)
    if not m.lisible:
        return
    for s in (-1, 1):
        with m.repere(a=pi if s < 0 else 0):
            m.bloc((0, 0.485, 0.894), (6.46, 0.178, 0.664), CALCAIRE, GRÈS)
            for x in (-2.899, 0, 2.899):
                m.bloc((x, 0.118, 0.864), (0.356, 0.602, 0.563), ASSISE, GRÈS)
                if m.pres:
                    m.bloc((x, 0.362, 0.914), (0.477, 0.091, 0.597), CALCAIRE, GRÈS)
                    m.bloc((x, 0.045, 0.914), (0.507, 0.147, 0.604), CALCAIRE, GRÈS)
            if m.pres:
                # Débord de l’assise, fine gorge et moulure au-dessous des bacs.
                m.bloc((0, 0.514, 1.225), (6.448, 0.074, 0.021), "e4cda6", GRÈS)
                m.bloc((0, 1.01, 0.692), (6.89, 0.093, 0.162), "bda47b", GRÈS)
                m.bloc((0, 1.247, 0.843), (7.013, 0.028, 0.022), "d6bf93", GRÈS)
            for k in (-1, 1):
                jardiniere(m, k * 1.496, 1.373, 0.238, 2.918, "ba3347" if k * s > 0 else "ec9634", CHATAIGNE)
                if m.pres:
                    x = k * 1.296
                    m.disque(x, 0.812, 0.687, 0.162, BRONZE, LAITON, 28, 0.067)
                    m.disque(x, 0.812, 0.722, 0.137, VERDE, ÉMAIL, 26, 0.017)
                    for i in range(8):
                        a = tau * i / 8
                        m.disque(
                            x + 0.092 * cos(a), 0.812 + 0.092 * sin(a), 0.733, 0.024, OR, LAITON, 10, 0.014
                        )
                    m.disque(x, 0.812, 0.739, 0.048, OR, LAITON, 18, 0.021)


def objet_ville(m):
    if m.code.startswith("Fanal") or m.code == "Dais":
        fanaux(m)
    elif m.code == "Rosace":
        parterre(m)
    elif m.code == "Porche":
        antichambre(m)
    elif m.code == "Corbeille":
        corbeille(m)
    else:
        return False
    return True


def pavillon_etal(m, ton, style):
    """Les attaches ne suivent pas le vent. Seule la bordure libre peut bouger."""
    from bati_maisons import store

    w, d = 4.653, 2.52
    bas = 3.463
    if style == 0:
        for signe in (-1, 1):
            with m.repere(0, 3.84, 0, 0 if signe == 1 else pi):
                store(m, 0, 0, 0, 2 * w, d, ton)
        return
    n = m.echelle(16, 12, 6)
    if style == 1:
        # Boulanger, deux longs pans et pignons de toile.
        h = 4.596
        axe = ((0, h), (d * 0.457, 3.993), (d, bas))
    elif style == 2:
        # Drapier, pavillon à quatre pointes, couronnement sur mât central.
        h = 4.983
        axe = ()
    else:
        # Potiers, arceaux portant une toile cintrée.
        h = 4.34
        nombre = m.echelle(7, 4, 2)
        axe = tuple(
            (d * sin(pi * 0.5 * j / nombre), bas + (h - bas) * cos(pi * 0.5 * j / nombre))
            for j in range(nombre + 1)
        )
    if style == 2:
        m.bloc((0, 4.421, 0), (0.166, 1.219, 0.166), NOYER, BOIS)
        m.boule((0, h + 0.013, 0), (0.189, 0.198, 0.189), OR, LAITON, 8, 4)
    else:
        m.bloc((0, h - 0.049, 0), (w * 2 + 0.183, 0.141, 0.186), NOYER, BOIS)
        for s in (-1, 1):
            m.bloc((s * 4.116, (h + 3.777) * 0.5, 0), (0.164, h - 3.68, 0.177), CHATAIGNE, BOIS)
    for s in (-1, 1):
        with m.repere(a=0 if s == 1 else pi):
            for i in range(n):
                a, b = (2 * i / n - 1) * w, (2 * (i + 1) / n - 1) * w
                tissu = (
                    (ton if i % 2 == 0 else IVOIRE)
                    if style == 1
                    else (ton if i % 4 != 3 else "f4ce79")
                    if style == 2
                    else (ton if i % 4 < 2 else "acd3ac")
                )
                if style == 2:
                    m.face([(0, h, 0), (b, bas, d), (a, bas, d)], tissu, ÉTOFFE)
                else:
                    for (v, y), (v2, y2) in zip(axe, axe[1:]):
                        m.face([(a, y, v), (b, y, v), (b, y2, v2), (a, y2, v2)], tissu, ÉTOFFE)
                key = 0.19 if style != 2 else 0.223 + 0.073 * sin((i + 0.5) * pi / n)
                pointe = (0.105, 0.173, 0.053)[style - 1]
                m.face(
                    [
                        (a, bas, d),
                        (b, bas, d),
                        (b, bas - key, d),
                        ((a + b) * 0.5, bas - key - pointe, d),
                        (a, bas - key, d),
                    ],
                    tissu,
                    ÉTOFFE,
                    vent=[0, 0, 0.056, 0.084, 0.056],
                )
                if m.pres and style == 2:
                    mid = (a + b) * 0.5
                    y = bas - key - pointe + 0.013
                    m.face(
                        [
                            (mid - 0.041, y + 0.018, d + 0.007),
                            (mid + 0.041, y + 0.018, d + 0.007),
                            (mid, y - 0.164, d + 0.007),
                        ],
                        OR,
                        ÉTOFFE,
                        vent=[0.082, 0.082, 0.131],
                    )
            if style == 2:
                # La demi-ferme droite est visible de l'extérieur du marché.
                for i in range(6):
                    a, b = d * (i / 3 - 1), d * ((i + 1) / 3 - 1)
                    m.face([(0, h, 0), (w, bas, a), (w, bas, b)], ton if i % 2 == 0 else "f4ce79", ÉTOFFE)
                if m.lisible:
                    for k in (-1, 1):
                        m.poutre((0, h - 0.066, 0), (k * w, bas - 0.047, d), 0.119, NOYER, BOIS)
            else:
                for (v, y), (v2, y2) in zip(axe, axe[1:]):
                    for k in (-1, 1):
                        a = k * (w - 0.155)
                        if m.lisible:
                            m.poutre((a, y - 0.043, v), (a, y2 - 0.056, v2), 0.094, CHENE, BOIS)
                        if style == 1:
                            m.face([(a, 3.396, v), (a, 3.396, v2), (a, y2, v2), (a, y, v)], ton, ÉTOFFE)
            m.bloc((0, bas - 0.027, d - 0.043), (2 * w + 0.078, 0.108, 0.113), NOYER, BOIS)
            for k in (-1, 1):
                m.poutre((k * 4.124, 3.069, 1.89), (k * 4.124, bas - 0.043, d), 0.096, NOYER, BOIS)


def marche(m, ton):
    """Fruits, pains, étoffes et vaisselle. Les étals du fond gardent leur silhouette."""
    style = int(m.code[-1])
    tissus = ("b94736", "326b78", "c49a46", "6b446e", "51856e", "b8593b", "846345")
    m.bloc((0, -0.021, 2.411), (10.324, 0.102, 10.614), "b09979", GRÈS, dessous=False)
    m.bloc((0, 3.813, 0), (9.624, 0.222, 0.222), NOYER, BOIS)
    m.bloc((0, 0.628, 2.225), (8.343, 0.953, 0.066), ton, ÉTOFFE)
    for k in (-1, 1):
        m.bloc((k * 4.116, 2.608, 0), (0.193, 2.591, 0.176), NOYER, BOIS)
        m.poutre((k * 4.116, 3.831, 0), (k * 4.116, 3.356, 2.137), 0.146, NOYER, BOIS)
        m.poutre((k * 4.116, 3.831, 0), (k * 4.116, 3.356, -2.137), 0.146, NOYER, BOIS)
        if m.lisible:
            m.bloc((k * 4.139, 2.679, -0.264), (0.141, 1.514, 3.117), ton, ÉTOFFE)
            m.bloc((k * 4.139, 1.941, -0.264), (0.159, 0.113, 3.159), IVOIRE, ÉTOFFE)
            m.bloc((k * 4.174, 0.51, 2.194), (0.24, 1.323, 0.266), NOYER, BOIS)
            m.poutre((k * 4.141, 2.361, 1.866), (k * 3.189, 3.421, 1.877), 0.122, CHENE, BOIS)
            # Fermer le flanc contraint au niveau du pied, en accord avec
            # le volume de collision. La traverse supérieure arrête le drapé.
            m.bloc((k * 4.151, 0.517, 0), (0.149, 1.068, 3.663), CHATAIGNE, BOIS)
            m.bloc((k * 4.158, 1.103, 0), (0.264, 0.129, 3.761), NOYER, BOIS)
            if m.pres:
                for a in range(7):
                    m.bloc(
                        (k * 4.226, 0.553, (a - 3) * 0.49),
                        (0.068, 0.898, 0.452),
                        melange(CHENE, 0.91 + 0.103 * cos(a * 7.122)),
                        BOIS,
                    )
                m.poutre((k * 4.296, 0.173, -1.543), (k * 4.296, 0.917, 1.55), 0.125, NOYER, BOIS)
                m.poutre((k * 4.261, 1.135, -0.886), (k * 4.261, 1.903, -0.886), 0.113, CHENE, BOIS)
    if not m.lisible:
        return
    m.bloc((0, 0.372, 2.276), (8.001, 0.088, 0.049), IVOIRE, ÉTOFFE)
    for i in range(-4, 5):
        m.disque(i * 0.858, 0.737, 2.277, 0.102, OR, LAITON, 8, 0.029)
    if m.pres:
        for i in range(10):
            for j in range(10):
                w = 1.026
                x = -5.131 + (i + 0.5) * w
                z = -2.811 + (j + 0.5) * 1.047
                m.bloc(
                    (x, 0.023, z),
                    (1.003, 0.036, 1.026),
                    melange("dfc294", 0.89 + 0.153 * m.r.random()),
                    GRÈS,
                    dessous=False,
                )
    # Quatre découpes de l'enseigne au-dessus des comptoirs.
    for s in (-1, 1):
        m.poutre((s * 0.631, 3.463, 1.897), (s * 0.631, 2.954, 1.897), 0.043, FER_NOIR, FER)
    m.bloc((0, 2.766, 1.901), (1.984, 0.764, 0.154), NOYER, BOIS)
    m.bloc((0, 2.766, 1.992), (1.858, 0.632, 0.059), ton, BOIS)
    if style == 0:
        for k in (-1, 1):
            m.disque(k * 0.117, 2.719, 2.065, 0.169, IVOIRE, ÉMAIL, 12)
        m.poutre((0, 2.831, 2.085), (0.107, 3.031, 2.085), 0.065, OR, LAITON)
        for k in range(6):
            x = (k - 2.5) * 1.172
            for i in range((3, 2, 1, 3, 2, 2)[k]):
                m.bloc((x, 1.404 + i * 0.471, -1.588), (0.922, 0.329, 0.682), CHATAIGNE, BOIS)
                if m.pres:
                    for j in (-1, 1):
                        m.bloc((x + j * 0.314, 1.407 + i * 0.471, -1.219), (0.081, 0.353, 0.078), NOYER, BOIS)
    elif style == 1:
        m.boule((0, 2.772, 2.081), (0.414, 0.198, 0.077), IVOIRE, ÉMAIL, 10, 5)
        for i in range(6):
            x = (i - 2.5) * 1.216
            m.bloc((x, 1.163, 1.728), (1.107, 0.097, 0.842), "bd8958", BOIS)
            for j in range((4, 2, 4, 3, 4, 1)[i] if m.pres else 1):
                u = x + (0.223 if j % 2 else -0.223) if m.pres else x
                v = 1.727 + (0.194 if j < 2 else -0.194)
                m.boule(
                    (u, 1.337, v),
                    (0.236, 0.183, 0.212) if m.pres else (0.511, 0.287, 0.452),
                    "e3af5b" if i % 2 else "cd823b",
                    PATE,
                    9,
                    5,
                )
                if m.pres:
                    for k in (-1, 1):
                        m.poutre(
                            (u + k * 0.077, 1.472, v - 0.105),
                            (u + k * 0.077, 1.483, v + 0.082),
                            0.042,
                            "f8dca1",
                            PATE,
                        )
            if i % 2 == 0:
                m.boule((x, 1.587, 1.716), (0.336, 0.198, 0.187), "f2bb6a", PATE, 10, 5)
            if m.pres:
                for j in range((1, 2, 3, 1, 3, 2)[i]):
                    m.boule((x, 1.389 + j * 0.471, -1.541), (0.529, 0.169, 0.347), "d6893c", PATE, 10, 5)
    elif style == 2:
        for i in (-1, 0, 1):
            m.bloc((i * 0.244, 2.758, 2.053), (0.164, 0.334, 0.074), IVOIRE if i else OR, ÉTOFFE)
        for i in range(7):
            x = (i - 3) * 1.055
            for j in range(2 + i % 3):
                m.bloc((x, 1.198 + j * 0.153, 1.721), (0.919, 0.156, 0.736), tissus[(i + j) % 7], ÉTOFFE)
                if m.pres:
                    m.bloc((x, 1.198 + j * 0.153, 2.097), (0.77, 0.025, 0.023), OR, ÉTOFFE)
            m.fut(
                (x, 1.213, -1.57),
                (x, 2.943 + 0.178 * sin(i * 3.71), -1.57),
                0.423,
                0.363,
                tissus[(i + 2) % 7],
                ÉTOFFE,
                10,
            )
            m.couronne(x, 2.539, -1.57, 0.412, 0.137, IVOIRE, ÉTOFFE, 10)
        for k in (-1, 1):
            m.banniere(k * 3.254, 3.331, 2.195, 0.961, 1.578, tissus[1 if k == 1 else 3])
    else:
        m.disque(0, 2.716, 2.074, 0.167, IVOIRE, ÉMAIL, 12)
        m.bloc((0, 2.866, 2.103), (0.183, 0.168, 0.061), OR, LAITON)
        for i in range(10):
            x = (i - 4.5) * 0.705
            from bati_comptoirs import cruche

            cruche(m, i, x, tissus[(i + 4) % 7])
            if m.pres:
                for j in range((3, 2, 2, 3, 1)[i % 5]):
                    carafe(
                        m, x, 1.216 + j * 0.471, -1.386, 0.524 + 0.035 * cos(i * 4.71 + j), tissus[(i + j) % 7]
                    )
        for k in (-1, 1):
            for j in range(3):
                x = k * (3.627 - j * 0.782)
                m.fut((x, 3.461, 1.876), (x, 2.928, 1.876), 0.025, 0.025, BRONZE, LAITON, 5)
                m.disque(x, 2.769, 1.881, 0.26, BRONZE, LAITON, 14, 0.146)
                m.disque(x, 2.769, 1.973, 0.217, OR, LAITON, 14, 0.068)
