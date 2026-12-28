"""Maisons de pierre de Rēzeru. Chaque seuil suit le versant de sa parcelle."""

from math import cos, sin, pi
from maillage import BOIS, BLOC, GRÈS, FER, LAITON, melange
from bati_plan import PIERRES
from bati_formes import CHENE, CHATAIGNE, NOYER, FER_NOIR, ASSISE, BRONZE
from bati_bourgs import lucarne, poulie, souche, toit_contre
from bati_maisons import console

# Élévation à l'égout, hausse du faîte, longueur de croupe, matériau de toiture,
# pierre, taille d'angle, menuiserie, position des fenêtres basses et hautes.
RUE = [
    (5.74, 4.633, 0.0, "ardoise", "958974", "ccbd9c", "455962", [-7, -0.6, 2.4, 6.32], [-6, -2, 2, 6]),
    (3.85, 3.319, 3.8, "pale", "b7a084", "ceb696", "395452", [-6.41, -3.36, 0.41, 7.53], []),
    (
        7.839,
        4.281,
        4.1,
        "ardoise",
        "908577",
        "d7c6a9",
        "7a3a2a",
        [-6.52, 1.08, 4.43, 7.23],
        [-6.42, -3.36, 0.1, 3.68, 6.821],
    ),
    (4.288, 5.208, 0.0, "pots", "a7957c", "d4c3a6", "476365", [-6.518, -3.514, 3.47, 6.752], []),
    (4.867, 3.847, 1.68, "pale", "c2ad8f", "eed5b2", "4a3931", [-6.33, -2.16, 0.464, 6.99], []),
    (
        7.107,
        3.234,
        0.0,
        "pots",
        "a69885",
        "d4c7af",
        "3d5859",
        [-7.39, -1.18, 2.334, 6.268],
        [-6.742, -3.462, 0.513, 4.012, 7.331],
    ),
    (
        6.153,
        3.528,
        3.82,
        "ardoise",
        "9c8b7b",
        "b8a18e",
        "53332d",
        [-6.07, -2.468, 5.629],
        [-6.29, -3.22, 0.11, 3.46, 6.39],
    ),
    (3.754, 4.268, 0.816, "ardoise", "897f72", "cbb49f", "7b5541", [-6.677, 0.035, 3.14, 6.124], []),
]
SEUILS = {i: (x, h, n) for i, x, h, n in PIERRES.values()}


def angle(m, x, z, h, teinte):
    """Chaînage irrégulier alterné avec deux boutisses vues des côtés."""
    if not m.pres:
        m.bloc((x, (h - 1.6) * 0.5, z), (0.691, h + 1.6, 0.718), teinte, GRÈS)
        return
    y = -2.482
    while y < h - 0.077:
        hauteur = min(h - y, m.r.uniform(0.367, 0.576))
        retour = m.r.random() > 0.5
        a, b = (0.983, 0.651) if retour else (0.571, 0.915)
        m.bloc(
            (x, y + 0.5 * hauteur, z), (a, hauteur - 0.017, b), melange(teinte, m.r.uniform(0.77, 1.043)), GRÈS
        )
        y += hauteur


def porte(m, x, y, n, profil, pierre, peint):
    with m.repere(x, y, 5.32):
        # Marches usées en trois pierres de large, appui commun au seuil.
        for j in range(n):
            dessus = -0.137 * j
            z = 0.292 + j * 0.281
            w = 2.173 + 0.119 * j
            m.bloc((0, dessus - 0.891, z), (w, 1.711, 0.538), ASSISE, BLOC)
            if m.lisible:
                for k in (-1, 0, 1):
                    m.bloc(
                        (k * w / 3, dessus - 0.038, z - 0.003),
                        (w / 3 - 0.01, 0.082, 0.534),
                        melange(pierre, 0.861 + 0.094 * sin(3 * k + j)),
                        GRÈS,
                    )
        if not m.lisible:
            m.bloc((0, 1.22, 0.012), (1.91, 2.44, 0.374), NOYER, BOIS)
            return
        m.vantaux(0, -0.164, 1.641 if profil % 2 else 1.916, 2.34, CHENE, pierre)
        # Disposition du linteau, des claveaux et des montants propre à la rue.
        if profil in (0, 2, 5, 6):
            m.arc(0, 2.638, 0.002, 1.049, 0.239, 0.496, pierre, GRÈS, 0.646, 13)
            m.bloc((0, 3.365, 0.191), (0.275, 0.433, 0.289), melange(pierre, 0.833), GRÈS)
        for k in (-1, 1):
            if m.pres:
                for j in range(6):
                    a = 0.4281 * j
                    m.bloc(
                        (k * (1.097 if not profil % 2 else 0.949), 0.189 + a, 0),
                        (0.352 + (0.073 if j % 2 else 0), 0.393, 0.395),
                        melange(pierre, 0.83 + 0.126 * cos(2.84 * j)),
                        GRÈS,
                    )
        m.lanterne(-1.397, 2.417, 0.019, 0.812)
        if profil in (1, 3, 4, 7):
            toit_contre(m, 0, 3.176, 0, 3.921, 1.497, 0.494, "ardoise", NOYER)
            for s in (-1, 1):
                m.bloc((s * 1.899, 2.017, 0.086), (0.224, 0.473, 0.191), CHATAIGNE, BOIS)


def pan(m, x, y, z, w, h, pan, peint, pierre):
    """Pignon transversal en maçonnerie, trappe de grenier et ligne faîtière."""
    with m.repere(x, y, z):
        m.bloc((0, h * 0.45, -3.043), (w, h * 1.13, 6.26), melange(pierre, 0.821), BLOC)
        with m.repere(0, 0, -3.21, pi / 2):
            m.toit(7.573, w + 0.788, h, w * 0.437, pan, tuiles=False)
        if m.lisible:
            for s in (-1, 1):
                m.bloc((s * (w * 0.5 - 0.169), h * 0.492, 0.097), (0.336, h, 0.267), pierre, GRÈS)
                m.poutre((s * (w * 0.5 + 0.28), h, 0.619), (0, h + w * 0.424, 0.619), 0.206, NOYER)
            m.bloc((0, h, 0.612), (w + 0.677, 0.184, 0.198), NOYER, BOIS)
            m.disque(0, h + w * 0.157, 0.632, w * 0.088, pierre, GRÈS, 14, 0.18)
            m.disque(0, h + w * 0.157, 0.747, w * 0.061, peint, BOIS, 14, 0.083)
            m.baie(0, h * 0.541, 0.096, 1.363, 1.422, peint)


def volet_de_pignon(m, profil, pierre, peint):
    """Petite trappe sous le larmier. Diversifier les ferrures et le sens des lames."""
    m.bloc((0, 1.388, 0.026), (1.683, 1.507, 0.105), NOYER, BOIS)
    m.bloc((0, 0.643, 0.049), (1.795, 0.146, 0.299), pierre, GRÈS)
    m.bloc((0, 2.169, 0.052), (1.812, 0.187, 0.174), CHENE, BOIS)
    fer = profil % 3
    for j in range(7):
        x = (j - 3) * 0.212
        ton = melange(peint if fer else CHENE, 0.94 + 0.092 * cos(5 * j + profil))
        if fer == 1:
            m.bloc((0, 1.385 + 0.188 * (j - 3), 0.079), (1.451, 0.18, 0.081), ton, BOIS)
        else:
            m.bloc((x, 1.391, 0.079), (0.203, 1.327, 0.081), ton, BOIS)
    for s in (-1, 1):
        if fer == 1:
            m.bloc((s * 0.533, 1.388, 0.124), (0.116, 1.328, 0.087), NOYER, BOIS)
        else:
            m.bloc((0, 1.389 + 0.465 * s, 0.126), (1.454, 0.118, 0.088), NOYER, BOIS)
        for k in (-1, 1):
            m.disque(s * 0.531, 1.389 + 0.465 * k, 0.169, 0.041, FER_NOIR, FER, 6, 0.039)
    if not fer:
        m.poutre((-0.624, 0.982, 0.129), (0.626, 1.819, 0.129), 0.108, CHATAIGNE, BOIS, 0.084)
    else:
        m.bloc((0, 1.387, 0.126), (0.378, 0.152, 0.073), FER_NOIR, FER)
        m.disque(0, 1.383, 0.168, 0.077, BRONZE, LAITON, 8, 0.058)


def rue(m):
    i = int(m.code[4:])
    seuil, y, n = SEUILS[i]
    h, faîte, coupe, pan_t, ton, pierre, peint, bas, haut = RUE[i]
    # Les fondations atteignent 3,45 m de profondeur près du second dégagement.
    m.bloc((0, (h - 3.45) * 0.5, 0), (17.64, h + 3.45, 10.64), ton, BLOC, dessous=False)
    m.toit(19.397, 12.213, h, faîte, pan_t, coupe)
    # Les plus grandes silhouettes s'identifient aussi depuis le pont.
    for a in ((-6.109, 0.848), (6.319, -1.16)) if i in (0, 6) else (((-1 if i % 2 else 1) * 5.851, 1.092),):
        x, z = a
        souche(
            m,
            x,
            z,
            h + faîte * (0.847 if coupe < 1.6 else 0.69) + 0.992,
            1.479 if i in (3, 6, 7) else 0.956,
            pierre,
        )
    if i == 0:
        lucarne(m, 3.89, h - 0.271, 5.113, 3.44, 2.184, pan_t, peint, pierre, NOYER)
    elif i == 1:
        with m.repere(-4.75, 0, 0.427):
            m.bloc((0, 5.127, 0), (5.539, 8.576, 8.87), ton, BLOC)
            m.bloc((0, 9.391, 0), (5.962, 0.361, 9.195), pierre, GRÈS)
            m.toit(6.656, 10.017, 9.523, 3.257, pan_t, 2.337)
            if m.lisible:
                for a in (0, pi):
                    with m.repere(a=a):
                        for s in (-1, 1):
                            m.baie(s * 1.213, 7.919, 4.444, 0.696, 1.616, None, arc=True)
                for s in (-1, 1):
                    with m.repere(a=s * pi / 2):
                        for j in (-1, 0, 1):
                            m.baie(2.451 * j, 7.627, 2.778, 1.014, 1.725, peint)
    elif i == 3:
        pan(m, 0, h - 0.576, 5.436, 6.211, 3.092, pan_t, peint, pierre)
    elif i == 4:
        for x in (-5.069, 1.623):
            lucarne(m, x, h - 0.213, 5.219, 3.173, 2.77, pan_t, peint, pierre, NOYER)
    elif i == 5:
        pan(m, 4.012, h - 0.531, 5.365, 4.715, 2.634, pan_t, peint, pierre)
    elif i == 7:
        with m.repere(0, 0, -0.179):
            m.bloc((-4.993, 4.828, 0.231), (5.272, 3.947, 10.155), ton, BLOC)
            with m.repere(-4.993, 0, 0.271, pi / 2):
                m.toit(11.754, 6.247, 6.753, 3.318, "pale", 0.542)
            if m.lisible:
                m.baie(-4.99, 5.369, 5.35, 1.18, 1.232, peint)
    for sx in (-1, 1):
        for sz in (-1, 1):
            angle(m, sx * 8.523, sz * 5.061, h - 0.137, pierre)
        rive = sx * 5.278
        m.bloc((0, h - 0.198, rive), (17.756, 0.269, 0.437), NOYER, BOIS)
        if m.lisible:
            m.bloc((0, h - 0.467, rive), (17.794, 0.127, 0.356), pierre, GRÈS)
            if h > 5.34:
                m.bloc((0, h - 2.897, rive), (17.784, 0.209, 0.381), melange(pierre, 0.802), GRÈS)
            if m.pres:
                for j in range(13):
                    m.bloc(((j - 6) * 1.354, h - 0.377, sx * 5.53), (0.162, 0.272, 0.593), CHENE, BOIS)
    porte(m, seuil, y, n, i, pierre, peint)
    if m.lisible and i in (0, 3, 5):
        # Fermes de charpente visibles depuis le portail et le pont. Sous
        # les deux grandes pentes, une trappe fermée remplace le triangle nu.
        for cote in (-1, 1):
            with m.repere(cote * 9.689, h, 0, -cote * pi / 2):
                m.bloc((0, 0.176, 0.02), (10.737, 0.333, 0.274), NOYER, BOIS)
                m.bloc((0, 1.532, 0.051), (0.228, 2.794, 0.225), CHENE, BOIS)
                for k in (-1, 1):
                    m.poutre((k * 4.86, 0.137, 0.085), (k * 0.109, faîte * 0.745, 0.085), 0.177, NOYER, BOIS)
                    m.poutre((k * 3.86, 0.216, 0.135), (k * 2.445, faîte * 0.364, 0.135), 0.151, CHENE, BOIS)
                if m.pres:
                    m.bloc((0, 1.364, 0.135), (1.887, 1.839, 0.144), NOYER, BOIS)
                    for j in range(6):
                        m.bloc(
                            ((j - 2.5) * 0.268, 1.348, 0.247),
                            (0.254, 1.577, 0.077),
                            melange(peint, 0.862 + 0.101 * (j % 3)),
                            BOIS,
                        )
                    for y0 in (0.767, 1.966):
                        m.bloc((0, y0, 0.298), (1.665, 0.098, 0.064), CHENE, BOIS)
                    m.poutre((-0.728, 0.781, 0.311), (0.724, 1.967, 0.311), 0.108, CHENE, BOIS)
                    m.bloc((0, 0.435, 0.229), (2.107, 0.145, 0.559), pierre, GRÈS)
                    m.bloc((0, 2.322, 0.153), (2.006, 0.182, 0.394), NOYER, BOIS)
    if i in (2, 5):
        pres = seuil if i == 5 else 3.01
        if m.lisible:
            console(m, pres, h - 2.723, 5.39, 5.179, 1.166, CHENE)
    if i == 6 and m.lisible:
        poulie(m, -3.217, h - 1.467, 5.346, CHENE)
    for cote, (x, z, a) in enumerate(((0, 5.32, 0), (0, -5.32, pi), (-8.82, 0, pi / 2), (8.82, 0, -pi / 2))):
        with m.repere(x, 0, z, a):
            liste = bas if cote == 0 else [-6.6, -2.156, 2.471, 6.360] if cote == 1 else [-2.336, 2.291]
            etage = haut if cote == 0 else liste if haut else []
            for j, u in enumerate(liste):
                yy = 1.791 + max(-0.39, min(0.378, y)) if cote == 0 else 1.976
                if i == 2 and cote == 0 and u > 2:
                    yy += 0.719
                if i == 3 and cote == 0 and u < 0:
                    yy += 0.362
                if m.lisible:
                    m.baie(
                        u,
                        yy,
                        -0.094,
                        1.011 if j % 2 else 1.217,
                        1.276,
                        peint if j % 3 else None,
                        barres=j % 3 == 0,
                        arc=(i + j) % 3 == 1,
                    )
                else:
                    m.bloc((u, yy, 0.084), (1.014, 1.28, 0.163), "445665", BOIS)
            for j, u in enumerate(etage):
                if i == 6 and cote == 0 and j == 1:
                    continue
                if m.lisible:
                    m.baie(u, h - 1.547, 0.05, 1.165, 1.457, peint, arc=(i + cote) % 3 == 0)
                else:
                    m.bloc((u, h - 1.547, 0.084), (1.087, 1.31, 0.159), "546669", BOIS)
            if m.pres:
                if cote >= 2:
                    # Les petits pignons donnent sur la pente. Larmier et consoles
                    # restent en hauteur pour ne pas déplacer la base de la maison.
                    if i in (0, 1, 2, 4, 6):
                        # Cote relevée sur le côté amont de chaque parcelle.
                        # Les consoles et le bas de la cage restent au-dessus
                        # des yeux en longeant la rue, y compris à contre-pente.
                        hauteur = {0: 3.748, 1: 3.646, 2: 4.29, 4: 3.622, 6: 3.937}[i]
                        # Les deux retombées portent sur les pleins de la trappe.
                        # Même du côté amont, elles restent entre les volets.
                        toit_contre(m, 0, hauteur, 0.024, 2.093, 1.081, 0.343, pan_t, NOYER)
                        for k in (-1, 1):
                            m.bloc((k * 1.013, hauteur - 1.135, 0.073), (0.224, 0.316, 0.174), CHATAIGNE, BOIS)
                            m.disque(k * 1.013, hauteur - 1.244, 0.154, 0.037, FER_NOIR, FER, 6, 0.042)
                        volet_de_pignon(m, i + cote, pierre, peint)
                        m.bloc((0.12, hauteur - 0.337, 0.069), (0.165, 0.51, 0.181), NOYER, BOIS)
                        m.lanterne(0.12, hauteur - 0.901, 0.021, 0.851)
                    for j in range(3):
                        m.bloc((3.945, 1.311 + j * 0.419, 0.076), (0.213, 0.376, 0.204), NOYER, BOIS)
                        m.disque(3.945, 1.311 + j * 0.419, 0.18, 0.038, FER_NOIR, FER, 6, 0.049)
                if cote == 0 and i in (1, 3, 4, 6):
                    # Éclats d'ardoise au-dessus des baies reprises.
                    for j, u in enumerate(liste):
                        if j % 2 == 0:
                            if (i + j) % 3 == 1:
                                continue
                            niveau = 1.791 + max(-0.39, min(0.378, y)) + (0.362 if i == 3 and u < 0 else 0)
                            m.bloc((u, niveau + 0.859, 0.024), (1.724, 0.144, 0.271), pierre, GRÈS)
                            m.bloc((u, niveau + 0.944, 0.063), (1.849, 0.056, 0.264), ASSISE, GRÈS)
                for u in (-7.81, 7.81) if cote < 2 else (-4.221, 4.221):
                    yy = m.r.uniform(2.743, 3.157)
                    for s in (-1, 1):
                        m.poutre(
                            (u + s * 0.156, yy - 0.24, 0.126),
                            (u - s * 0.156, yy + 0.24, 0.126),
                            0.047,
                            FER_NOIR,
                            FER,
                        )
                    m.disque(u, yy, 0.149, 0.071, BRONZE, LAITON, 8)
                # Reprises locales du parement en bas de mur.
                for j in range(12 if cote < 2 else 7):
                    u = m.r.uniform(-7.627, 7.627) if cote < 2 else m.r.uniform(-4.45, 4.45)
                    if cote == 0 and abs(u - seuil) < 1.522:
                        continue
                    v = m.r.uniform(-0.704, 0.562)
                    m.bloc(
                        (u, v, 0.014),
                        (m.r.uniform(0.421, 1.126), 0.203, 0.082),
                        melange(ton, m.r.uniform(0.796, 1.264)),
                        GRÈS,
                    )
