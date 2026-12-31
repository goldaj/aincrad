"""Les deux accès aux loges de Tolbana et l'atelier des toiles, en continuité avec la rue."""

from math import cos, pi, sin, tau

from atelier_scene import (
    CADRE,
    CUIVRE_VIEUX,
    FILET,
    GARANCE,
    INDIGO,
    MIEL,
    astre,
    castelet,
    feston,
    fond,
    galon,
    pigments,
    prisme,
    rouleaux,
    tenture,
)
from bati_plan import RANGS, HAUT_COLONNADE
from coulisses_plan import OUEST, EST, SUD, NORD, HAUT, MUR, HUIS, OCULUS, TRETEAUX, abscisse
from maillage import BLOC, BOIS, CUIVRE, GRÈS, LAITON, LAMPE, ÉTOFFE, melange

CHAUX = "f3d9b4"
ROSE = "dcb6a1"
TRANCHE = "b18569"
VERT = "376970"
ROUGE = "ad4535"


def retour_gradins(m):
    """La dernière trame de sièges ferme deux murs de soutènement sur les rues."""
    for s, limite in [(-1, 15.683), (1, 18.479)]:
        for i in range(RANGS):
            x0 = max(limite, s * abscisse(s * pi / 2, 8.94 + 12.18 * i / RANGS))
            x1 = s * abscisse(s * pi / 2, 8.94 + 12.18 * (i + 1) / RANGS)
            if x1 <= x0:
                continue
            h = HAUT_COLONNADE * (i + 1) / RANGS
            x = s * (x0 + x1) / 2
            m.bloc((x, (h - 0.44) / 2, -0.107), (x1 - x0, h + 0.404, 0.229), "ad976b", BLOC)
            m.bloc((x, h - 0.093, 0.027), (x1 - x0 - 0.006, 0.163, 0.167), "d2bb82", GRÈS)
            if m.lisible:
                m.bloc((x, 0.231, 0.074), (x1 - x0, 0.548, 0.147), TRANCHE, BLOC)
                m.bloc((x, 0.521, 0.098), (x1 - x0, 0.093, 0.198), CHAUX, GRÈS)
                if i % 2 == 0:
                    m.bloc((x, h * 0.43, 0.142), (0.347, h * 0.89, 0.263), "d1ae84", BLOC)
                    m.bloc((x, h * 0.876, 0.162), (0.411, 0.136, 0.343), CHAUX, GRÈS)
            # Une seconde assise à joints croisés ferme le retour des bancs.
            haut = HAUT_COLONNADE + (i + 7 - RANGS) * 0.158 if s > 0 else h
            m.bloc((x, (haut - 0.51) / 2, -0.212), (x1 - x0 + 0.033, haut + 0.46, 0.344), "af9776", BLOC)
        # Chaînage à l'angle du parapet.
        m.bloc((s * 21.37, 2.526, 0.014), (0.539, 5.917, 0.532), ROSE, BLOC)
        m.bloc((s * 21.37, 5.49, 0.014), (0.65, 0.209, 0.639), CHAUX, GRÈS)


def seuil(m, r, base, fleche, d, *, teinte=CHAUX, decor=True):
    """Chacune des deux retombées suit l'intrados de la voûte, y compris côté rue."""
    for s in (-1, 1):
        m.arc(
            0,
            base,
            s * (d / 2 + 0.033),
            r,
            0.204,
            0.176,
            teinte,
            GRÈS,
            ovale=fleche / r,
            segments=m.echelle(19, 13, 9),
        )
        if m.lisible:
            m.arc(0, base, s * (d / 2 + 0.064), r + 0.212, 0.041, 0.188, TRANCHE, GRÈS, ovale=fleche / r)
        for k in (-1, 1):
            x = k * (r + 0.108)
            z = s * (d / 2 + 0.047)
            m.bloc((x, base * 0.478, z), (0.216, base * 0.983, 0.158), teinte, GRÈS)
            for y, h, b in (
                (0.176, 0.382, 0.327),
                (0.383, 0.079, 0.306),
                (base - 0.085, 0.151, 0.353),
                (base + 0.012, 0.064, 0.408),
            ):
                m.bloc((x, y, z), (b, h, b * 0.663), melange(teinte, 0.819 if h > 0.211 else 0.959), GRÈS)
            if m.pres:
                for i in range(5):
                    m.bloc(
                        (x, 0.53 + (base - 0.587) * i / 5, z + s * 0.079),
                        (0.18, 0.176, 0.027),
                        melange(teinte, 0.907 + 0.12 * sin(2.42 * i)),
                        GRÈS,
                    )
        if decor and m.lisible:
            m.bloc((0, base + fleche + 0.129, s * (d * 0.5 + 0.09)), (0.268, 0.366, 0.202), CHAUX, GRÈS)
            astre(m, 0, base + fleche + 0.128, s * (d * 0.5 + 0.213), 0.116, 8)


def jour_huit_branches(m):
    """Œil de toiture carré à joues octogonales. Les fuseaux ajourés projettent leur ombre."""
    x, z, r = OCULUS
    y = HAUT - 0.237
    for a, b, n, s in (
        (OUEST, x - r, SUD, NORD),
        (x + r, EST, SUD, NORD),
        (x - r, x + r, SUD, z - r),
        (x - r, x + r, z + r, NORD),
    ):
        m.bloc(((a + b) / 2, y, (s + n) / 2), (b - a, 0.474, s - n), ROSE, BLOC)
    for i in range(4):
        with m.repere(x, HAUT, z, i * pi / 2):
            m.bloc((0, -0.389, r + 0.061), (2 * r + 0.128, 0.278, 0.148), CADRE, BOIS)
            m.bloc((0, 0.047, r + 0.072), (2 * r + 0.143, 0.136, 0.151), CHAUX, GRÈS)
            for a, b in ((-1, 1), (1, -1)):
                for h in (-0.456, 0.025):
                    m.face([(r * a, h, r), (r * 0.44 * a, h, r), (r * a, h, 0.44 * r)], TRANCHE, GRÈS)
            m.fut((-r * 0.41, 0.018, r), (r * 0.41, 0.018, r), 0.071, 0.071, MIEL, LAITON, 7)
            m.fut((r * 0.41, 0.018, r), (r, 0.018, r * 0.41), 0.066, 0.066, MIEL, LAITON, 7)
    for i in range(8):
        with m.repere(x, HAUT - 0.113, z, i * pi / 4):
            m.fut((0, 0, 0.108), (0, 0, r), 0.017, 0.041, CUIVRE_VIEUX, CUIVRE, 7)
            if m.lisible:
                for sign in (-1, 1):
                    galon(
                        m,
                        [(sign * 0.196 * sin(pi * j / 10), 0.027, 0.239 + 0.774 * j / 10) for j in range(11)],
                        0.014,
                        MIEL,
                    )
                    m.boule(
                        (sign * 0.111, 0.015, 0.611),
                        (0.061, 0.039, 0.127),
                        VERT if i % 2 else ROUGE,
                        LAITON,
                        8,
                        4,
                    )
    m.couronne(x, HAUT - 0.114, z, 0.167, 0.172, FILET, LAITON, 12)
    m.couronne(x, HAUT - 0.209, z, 0.106, 0.093, "ffe190", LAMPE, 12)


def mosaique(m, x, z):
    """Marqueterie de l'axe du théâtre miniature. Les fuseaux sont découpés dans trois bois."""
    for i in range(12):
        with m.repere(x, 0.048, z, tau * i / 12):

            def p(a, b):
                return (b * sin(a), 0, b * cos(a))

            u = pi / 12
            for r, t, c in ((0.884, 0.914, FILET), (0.913, 0.971, INDIGO), (0.971, 0.988, MIEL)):
                for k in range(3):
                    a, b = -u + 2 * u * k / 3, -u + 2 * u * (k + 1) / 3
                    m.face([p(a, r), p(b, r), p(b, t), p(a, t)], c, BOIS)
            for sign in (-1, 1):
                m.face(
                    [p(0, 0.189), p(sign * 0.216, 0.449), p(0, 0.811 if i % 2 else 0.883)],
                    CHAUX if sign == 1 else MIEL,
                    BOIS,
                )
    m.couronne(x, 0.047, z, 0.183, 0.017, MIEL, LAITON, 16)
    m.couronne(x, 0.057, z, 0.137, 0.009, INDIGO, BOIS, 16)


def aile_ouverte(m):
    x = (OUEST + EST) / 2
    z = (SUD + NORD) / 2
    w, d = EST - OUEST, NORD - SUD
    m.bloc((x, 2.033, SUD + MUR / 2), (w, 4.728, MUR), "dfbda5", BLOC)
    m.bloc((EST - MUR / 2, 2.033, z), (MUR, 4.728, d - 2 * MUR), ROSE, BLOC)
    for u, v, angle, largeur, r, h, f in HUIS:
        with m.repere(u, 0, v, angle):
            m.voute(largeur, h, r, f, HAUT - 0.474, MUR, ROSE, BLOC, pied=-0.371)
            seuil(m, r, h, f, MUR)
            if m.pres:
                for s in (-1, 1):
                    with m.repere(s * (r + 0.176), 0, MUR * 0.5 + 0.156):
                        m.lanterne(s * 0.406, 2.185, 0, 0.731)
                        m.bloc((s * 0.401, 2.514, -0.121), (0.124, 0.229, 0.257), CADRE, BOIS)
    if not m.lisible:
        m.bloc((x, HAUT - 0.236, z), (w, 0.472, d), ROSE, BLOC)
        return
    jour_huit_branches(m)
    # La rue se prolonge exactement au niveau du plancher.
    m.bloc((x, -0.065, z), (w, 0.147, d), "543527", BOIS)
    for i in range(17):
        m.bloc(
            (x, 0.022, SUD + (i + 0.5) * d / 17),
            (w - 0.008, 0.034, d / 17 - 0.004),
            melange("a06340", 1 + 0.052 * sin(51.11 * i)),
            BOIS,
        )
    mosaique(m, -11.45, 3.346)
    for y, h, t in ((0.246, 0.476, 0.063), (0.527, 0.107, 0.116), (3.568, 0.194, 0.081), (4.254, 0.342, 0.303)):
        l = EST - OUEST - 0.78
        m.bloc((x, y, SUD + MUR + t * 0.5), (l, h, t), CADRE, BOIS)
        m.bloc((EST - MUR - t * 0.5, y, z), (t, h, d - 2 * MUR), CADRE, BOIS)
        if y > 3.32:
            m.bloc((x, y, NORD - MUR - t * 0.5), (l, h, t), CADRE, BOIS)
            m.bloc((OUEST + MUR + t * 0.5, y, z), (t, h, d - 2 * MUR), CADRE, BOIS)
    for u in (-15.166, -11.986, -10.51, -8.708):
        m.bloc((u, 4.281, z), (0.19, 0.254, d - 2 * MUR), CADRE, BOIS)
        for j in (1, -1):
            m.fut((u, 4.207, z + j * 1.286), (u, 3.532, z + j * 2.087), 0.078, 0.081, MIEL, BOIS, 8)
    for j in range(2):
        u = -14.472 + j * 4.793
        m.lanterne(u, 3.517, SUD + MUR, 0.761)
    # Grand fronton et tenture haute sur le mur du castelet.
    with m.repere(-12.077, 0, SUD + MUR + 0.097):
        for i in (-1, 1):
            tenture(m, 1.11 * i, 0.33, 0.182, i, 3.352, 0.519, INDIGO)
            feston(m, 0.652 * i, 3.608, 0.216, 1.307, 0.593, INDIGO)
        m.bloc((0, 3.695, 0.116), (2.912, 0.151, 0.144), CUIVRE_VIEUX, LAITON)
        astre(m, 0, 3.248, 0.379, 0.412, 16)
        m.bloc((0, 2.514, 0.053), (1.691, 0.293, 0.074), INDIGO, BOIS)
        for i in range(-3, 4):
            astre(m, i * 0.231, 2.514, 0.099, 0.106 if not i else 0.071, 8)
    for i, (u, v, _, _, _, a) in enumerate(TRETEAUX):
        with m.repere(u, 0, v, a):
            if i == 0:
                castelet(m)
            elif i in (1, 2):
                prisme(m, i - 1)
            elif i == 3:
                pigments(m)
            else:
                rouleaux(m)
    # Étude au-dessus du poste des pigments et perches du décorateur.
    with m.repere(EST - MUR - 0.051, 0, 3.384, pi / 2):
        m.bloc((0, 2.361, 0), (2.321, 1.376, 0.098), CADRE, BOIS)
        fond(m, 0, 1.759, 0.054, 2.149, 1.206, 0, m.pres)
        for s in (-1, 1):
            m.bloc((0, 2.361 + s * 0.626, 0.069), (2.202, 0.038, 0.057), FILET, LAITON)
            m.bloc((s * 1.084, 2.361, 0.07), (0.038, 1.231, 0.053), FILET, LAITON)
    if m.pres:
        for i in range(6):
            v = 1.521 + i * 0.491
            m.fut((-9.627, 4.076, v), (-9.627, 3.493, v), 0.018, 0.018, "ebc589", BOIS, 7)
            m.fut((-9.946, 3.519, v), (-9.308, 3.519, v), 0.039, 0.039, FILET, LAITON, 9)
            if i in (0, 5):
                m.bloc((-9.624, 4.19, v), (0.296, 0.469, 0.165), CADRE, BOIS)
        for j in range(3):
            u = -9.859 + j * 0.233
            m.fut((u, 3.59, 1.33), (u, 3.59, 4.21), 0.074, 0.074, (GARANCE, CHAUX, VERT)[j], ÉTOFFE, 14)
            for v in (1.471, 4.023):
                m.fut((u, 3.59, v), (u, 3.59, v + 0.073), 0.083, 0.083, FILET, LAITON, 14)
    perron(m)


def perron(m):
    # Le soleil et la lune servent d'enseigne au petit théâtre.
    x = HUIS[0][0]
    for s in (-1, 1):
        m.bloc((x + s * 3.578, 2.185, NORD + 0.073), (0.373, 4.716, 0.278), TRANCHE, BLOC)
        m.bloc((x + s * 3.578, 4.476, NORD + 0.123), (0.543, 0.152, 0.373), CHAUX, GRÈS)
        m.bloc((x + s * 3.578, 0.251, NORD + 0.136), (0.552, 0.546, 0.431), CHAUX, GRÈS)
        with m.repere(x + 2.568 * s, 0, NORD + 0.067):
            m.bloc((0, 2.163, 0), (1.236, 2.467, 0.119), CADRE, BOIS)
            fond(m, 0, 1.027, 0.073, 1.082, 2.238, 0 if s < 0 else 1, m.pres)
            for k in (-1, 1):
                m.bloc((0, 2.15 + k * 1.162, 0.109), (1.294, 0.099, 0.206), CHAUX, GRÈS)
                m.bloc((k * 0.562, 2.165, 0.094), (0.043, 2.295, 0.083), FILET, LAITON)
            feston(m, 0, 3.319, 0.219, 1.16, 0.335, INDIGO)
    for t in (OUEST - 0.141, EST - 0.213):
        m.bloc((t, 4.636, 2.726), (0.419, 0.186, 5.417), CHAUX, GRÈS)
    m.bloc((x, 4.619, NORD + 0.174), (7.98, 0.241, 0.439), CHAUX, GRÈS)
    m.bloc((x, 4.403, NORD + 0.11), (7.932, 0.199, 0.298), TRANCHE, GRÈS)
    for i in range(-10, 11):
        m.bloc((x + 0.337 * i, 4.251, NORD + 0.116), (0.114, 0.112, 0.196), CHAUX, GRÈS)
    m.disque(x, 3.845, NORD + 0.089, 0.395, INDIGO, BOIS, 24, 0.185)
    astre(m, x, 3.845, NORD + 0.205, 0.292, 16)
    for i in (-1, 1):
        feston(m, x + i * 1.842, 4.14, NORD + 0.261, 2.91, 0.56, VERT)


def lanterne(m, x, y, z, k):
    """Cage à six pans. Le point d'attache est le sommet de la suspension."""
    with m.repere(x, y, z):
        m.fut((0, 0, 0), (0, -0.268 * k, 0), 0.018 * k, 0.019 * k, MIEL, LAITON, 7)
        m.fut((0, -0.212 * k, 0), (0, -0.386 * k, 0), 0.052 * k, 0.242 * k, CADRE, CUIVRE, 6)
        m.fut((0, -0.391 * k, 0), (0, -0.764 * k, 0), 0.196 * k, 0.136 * k, "ffd789", LAMPE, 6)
        m.fut((0, -0.755 * k, 0), (0, -0.921 * k, 0), 0.176 * k, 0.019 * k, MIEL, LAITON, 6)
        if m.pres:
            for i in range(6):
                with m.repere(a=tau * i / 6):
                    m.fut(
                        (0.196 * k, -0.369 * k, 0),
                        (0.137 * k, -0.78 * k, 0),
                        0.014 * k,
                        0.014 * k,
                        MIEL,
                        LAITON,
                        6,
                    )
            for a, r in ((0.389, 0.217), (0.746, 0.166)):
                m.couronne(0, -a * k, 0, r * k, 0.041 * k, FILET, LAITON, 6)


def passage_de_loge(m, x, r):
    """La galerie latérale conserve sa section utile. Les décors suivent son cintre."""
    z0, z1 = -0.872, 5.277
    d = z1 - z0
    with m.repere(x, 0, (z1 + z0) / 2):
        seuil(m, r, 1.796, 0.82, d, teinte="d3b88a", decor=False)
    if not m.lisible:
        return
    for i in range(13):
        v = z0 + (i + 0.5) * d / 13
        for sign in (-1, 1):
            m.bloc((x + sign * 0.581, 0.037, v), (0.231, 0.013, d / 13 - 0.007), ROSE if i % 2 else VERT, GRÈS)
        m.bloc(
            (x, 0.037, v), (0.921, 0.013, d / 13 - 0.007), melange(CHAUX, 0.821 + 0.106 * cos(4.44 * i)), GRÈS
        )
    for i in range(5):
        v = z0 + 0.237 + i * 1.401
        m.arc(x, 1.796, v, r - 0.047, 0.068, 0.134, TRANCHE, GRÈS, ovale=1.169)
        for s in (-1, 1):
            u = x + s * (r - 0.022)
            m.bloc((u, 0.923, v), (0.071, 1.82, 0.136), TRANCHE, GRÈS)
            m.bloc((u, 1.761, v), (0.112, 0.138, 0.212), CHAUX, GRÈS)
            if i < 4 and m.pres:
                with m.repere(x + s * (r - 0.036), 0, v + 0.699, s * pi / 2):
                    m.bloc((0, 1.242, 0), (0.706, 0.731, 0.057), VERT, BOIS)
                    for k in (-1, 1):
                        m.bloc((k * 0.358, 1.242, 0.039), (0.04, 0.794, 0.043), MIEL, LAITON)
                        m.bloc((0, 1.242 + k * 0.384, 0.039), (0.756, 0.038, 0.043), MIEL, LAITON)
                    astre(m, 0, 1.242, 0.044, 0.289, 8 + 2 * i)
        if i in (1, 3):
            lanterne(m, x, 2.616, v, 0.459)


def dessous_de_scene(m):
    """Décors de la distribution. Les panneaux ne dépassent pas la face des poteaux."""
    from mobilier_interieur import bouquet

    for j, u in enumerate((-4.688, -2.412, 3.012, 4.804)):
        with m.repere(u, 0, 5.318):
            m.bloc((0, 1.672, 0), (1.237, 1.444, 0.091), CADRE, BOIS)
            if j < 3:
                fond(m, 0, 1.028, 0.051, 1.131, 1.296, (j + 2) % 3, m.pres)
            else:
                m.bloc((0, 1.681, 0.067), (1.091, 1.318, 0.038), INDIGO, ÉTOFFE)
                astre(m, 0, 1.681, 0.098, 0.437, 12)
                for k in range(5):
                    m.disque((k - 2) * 0.184, 1.164, 0.106, 0.019, MIEL, LAITON, 8, 0.014)
            for s in (-1, 1):
                m.bloc((s * 0.583, 1.671, 0.081), (0.046, 1.432, 0.031), FILET, LAITON)
                m.bloc((0, 1.671 + s * 0.691, 0.084), (1.193, 0.046, 0.039), FILET, LAITON)
                m.bloc((0, 1.671 + s * 0.748, 0.051), (1.386, 0.067, 0.135), CUIVRE_VIEUX, BOIS)
            if m.pres:
                for s in (-1, 1):
                    galon(m, [(s * 0.497, 2.411, 0.038), (0, 2.764, 0.039)], 0.011, CUIVRE_VIEUX)
                m.disque(0, 2.754, 0.044, 0.038, MIEL, LAITON, 10, 0.065)
    # La suspension porte le petit soleil à l'entrée de la galerie.
    for s in (-1, 1):
        m.fut(
            (1.195 + s * 4.426, 3.194, 6.949), (1.195 + s * 4.664, 2.955, 6.949), 0.018, 0.016, MIEL, LAITON, 8
        )
    for i in range(2):
        u = -2.488 + i * 7.287
        for s in (-1, 1):
            m.bloc((u + s * 0.501, 1.241, 9.558), (0.067, 0.098, 0.443), CUIVRE_VIEUX, BOIS)
            m.fut((u + s * 0.501, 0.917, 9.319), (u + s * 0.501, 1.195, 9.661), 0.026, 0.028, CADRE, BOIS, 7)
        m.bloc((u, 1.328, 9.559), (1.257, 0.137, 0.427), VERT, BOIS)
        m.bloc((u, 1.422, 9.557), (1.284, 0.049, 0.454), MIEL, LAITON)
        if m.pres:
            for j in range(3):
                bouquet(
                    m,
                    u + (j - 1) * 0.349,
                    1.446,
                    9.542,
                    0.182 + 0.037 * sin(i * 3 + j),
                    teinte="d67b48" if j % 2 else "338389",
                    petales=("ffa759", "e7823c", "ffe49a") if i else ("cc4047", "df7588", "ffb990"),
                    n=9 + j,
                )

    for x, z, d in ((-6.137, 5.278, 0.789), (8.449, 5.293, 0.572), (12.787, 5.297, 0.641)):
        with m.repere(x, 0, z):
            m.bloc((0, 0.241, 0.077), (d + 0.268, 0.381, 0.227), ROSE, BLOC)
            m.bloc((0, 0.451, 0.141), (d + 0.338, 0.101, 0.312), CHAUX, GRÈS)
            m.bloc((0, 1.53, 0.031), (0.179, 2.137, 0.132), TRANCHE, BLOC)
            m.lanterne(0, 2.168, 0.035, 0.817)
            if m.pres:
                for i in (-1, 1):
                    bouquet(m, i * d * 0.32, 0.506, 0.18, 0.217, teinte="397973", n=9)

    # La porte centrale est plus sombre que les tableaux. Les courtines
    # sont retenues à leurs crochets à l'extérieur des deux joues.
    with m.repere(0.093, 0, 5.377):
        for s in (-1, 1):
            tenture(m, 1.189 * s, 0.859, 0.088, s, 2.046, 0.283, GARANCE)
        m.fut((-1.37, 2.99, 0.052), (1.37, 2.99, 0.052), 0.037, 0.037, MIEL, LAITON, 10)
        for j in (-1, 1):
            feston(m, j * 0.626, 2.992, 0.077, 1.25, 0.331, GARANCE)


def portique(m):
    """Les coulisses du milieu traversent le mur de scène et débouchent au sommet de l'estrade."""
    a, b = -3.314, 5.704
    x = (a + b) * 0.5
    w = b - a
    z = 8.944
    # Fenêtres sur la rue. Un soubassement continu reprend les poussées des arcs.
    m.bloc((x, 0.228, z), (w, 1.236, 0.741), TRANCHE, BLOC)
    m.bloc((x, 3.39, 7.127), (9.035, 0.187, 3.832), "b39474", GRÈS)
    m.bloc((x, 3.552, 7.286), (9.29, 0.138, 4.13), TRANCHE, GRÈS)
    # Le toit se termine vraiment contre le mur, des deux côtés.
    m.bloc((x, 3.637, 7.288), (9.371, 0.092, 4.209), CHAUX, GRÈS)
    for i in range(5):
        u = a + w * (i + 0.5) / 5
        with m.repere(u, 0, z):
            if i == 1:
                # Écran de fond entre le soleil de la rue et l'ouverture de scène.
                m.bloc((0, 2.19, 0), (w / 5, 2.748, 0.741), ROSE, BLOC)
                for s in (-1, 1):
                    with m.repere(0, 0, s * 0.419, pi if s < 0 else 0):
                        m.disque(0, 1.984, 0, 0.681, INDIGO, BOIS, 24, 0.135)
                        astre(m, 0, 1.984, 0.081, 0.575, 16)
            else:
                m.voute(w / 5, 2.001, 0.626, 0.729, 3.563, 0.741, ROSE, BLOC, pied=0.828)
                for s in (-1, 1):
                    m.arc(0, 2.001, s * 0.37, 0.626, 0.101, 0.136, CHAUX, GRÈS, ovale=1.165)
                    m.bloc((0, 0.846, s * 0.396), (w / 5, 0.139, 0.191), CHAUX, GRÈS)
                    if m.lisible:
                        for k in (1, -1):
                            m.bloc((0.687 * k, 1.453, s * 0.411), (0.143, 1.184, 0.138), CHAUX, GRÈS)
                if m.lisible:
                    for k in range(-3, 4):
                        m.fut(
                            (k * 0.172, 0.857, 0.194), (k * 0.172, 1.239, 0.194), 0.023, 0.024, MIEL, LAITON, 7
                        )
                    m.bloc((0, 1.238, 0.191), (1.29, 0.059, 0.059), FILET, LAITON)
        if m.lisible:
            # La frise suit les arcs, avec reprises aux piliers.
            if i != 1:
                feston(m, u, 3.082, 9.409, w / 5, 0.391, VERT if i % 2 else GARANCE, reprise=i > 2)
            for t in (-1, 1):
                with m.repere(u + t * 0.862, 0, 9.351):
                    m.bloc((0, 1.756, 0), (0.129, 3.554, 0.121), TRANCHE, BLOC)
        if i % 2 == 0:
            lanterne(m, u, 3.267, 7.29, 0.827)
    m.bloc((x, 0.096, 9.39), (w + 0.123, 0.292, 0.207), TRANCHE, BLOC)
    m.bloc((x, 3.365, 9.349), (w + 0.176, 0.152, 0.348), CHAUX, GRÈS)
    m.bloc((x, -0.074, 7.595), (9.033, 0.22, 1.954), "bca992", BLOC)
    if not m.lisible:
        return
    dessous_de_scene(m)
    for i in range(6):
        u = a + i * w / 5
        m.bloc((u, 3.183, 7.025), (0.203, 0.229, 3.694), CADRE, BOIS)
        for j in (5.437, 8.471):
            if not (j < 6 and abs(u) < 1.483):
                m.bloc((u, 1.531, j), (0.151, 3.095, 0.162), CADRE, BOIS)
                m.fut(
                    (u, 3.128, j + (0.722 if j < 6 else -0.722)),
                    (u, 2.615, j),
                    0.059,
                    0.084,
                    CUIVRE_VIEUX,
                    BOIS,
                    7,
                )
                for y in (0.212, 2.947):
                    m.bloc((u, y, j), (0.256, 0.228, 0.247), TRANCHE, GRÈS)
    for s in (-1, 1):
        u = x + s * 4.426
        with m.repere(u, 0, 6.949, -s * pi / 2):
            feston(m, 0, 3.14, 0.174, 3.012, 0.539, GARANCE)
            astre(m, 0, 2.899, 0.225, 0.188)
    for i in range(23):
        u = a + (i + 0.5) * w / 23
        for j in range(4):
            v = 6.886 + j * 0.471
            m.bloc(
                (u, 0.041, v),
                (w / 23 - 0.006, 0.011, 0.467),
                (VERT if (i + j) % 2 else TRANCHE)
                if j == 3
                else melange(CHAUX, 0.836 + 0.088 * cos(i * 0.927 + j)),
                GRÈS,
            )
    for v in (6.691, 8.418):
        m.bloc((x, 0.049, v), (w, 0.009, 0.031), MIEL, LAITON)
