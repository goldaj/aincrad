"""Taran. Le salon ouvre sur le seul angle du tapis choisi sur la V1."""

from math import sin, cos, pi, tau
from types import SimpleNamespace
from maillage import (
    V,
    X,
    Y,
    Z,
    rotation,
    BLOC,
    BOIS,
    CHAUX,
    GRÈS,
    FER,
    CUIVRE,
    LAITON,
    ARDOISE,
    ÉTOFFE,
    ÉMAIL,
    VITRE,
    PLEIN,
)
from urbus_nef import _solide, _balustre, _arc
from forge_marome import _marteau, _lingot
from ensembles_blender import anneau
import maisons_taran
import enceinte_taran

PIN = "935934"
NOYER = "563429"
MIEL = "c48c50"
CRAIE = "e9c585"
BRONZE = "a87538"
ARDOISE_BLEUE = "34495b"


def p(x, y, z):
    return V((x, y, z))


def _montee(g):
    o = g.lot("TaranDegres", "Taran")
    a, b = p(1167, 3, 7921), p(1167, 9.4, 7909.57)
    giron = (a.z - b.z) / 40
    _solide(g.appuis, a, b, X * 1.07, 0.23, "ffffff", PLEIN)
    _solide(o, a, b, X * 1.07, 0.32, "756453", BLOC)
    for i in range(40):
        v = a.lerp(b, i / 40) - Z * (giron / 2) + Y * 0.16
        o.bloc(
            v - Y * 0.092,
            (2.14, 0.184, giron),
            ("ae8866", "bfa080", "c59d74")[i % 3],
            GRÈS,
        )
        o.bloc(v + Z * 0.129 - Y * 0.028, (2.16, 0.056, 0.075), CRAIE, GRÈS)
        o.bloc(v + Z * 0.078 + Y * 0.002, (2.14, 0.005, 0.022), BRONZE, LAITON)
        if i % 4 == 0:
            for s in (-1, 1):
                o.bloc(
                    v + X * (0.86 * s) + Y * 0.004,
                    (0.118, 0.009, 0.118),
                    "316866",
                    ÉMAIL,
                    rotation(pi / 4),
                )
    for s in (-1, 1):
        q = X * 1.096 * s
        _balustre(o, g.appuis, a + q, b + q)
        # Le dessous de la montée est un massif fermé, sans cul-de-sac.
        for lot in (g.appuis, o):
            r = q * 0.96
            coins = [a + r - Y * 0.1, b + r - Y * 6.49, b + r - Y * 0.111]
            lot.face(coins if s > 0 else coins[::-1], "957553", BLOC)
        o.poutre(a + q - Y * 0.242, b + q - Y * 0.242, 0.273, NOYER, BOIS)
        for i in range(1, 6):
            t = a.lerp(b, i / 6) + q
            o.poutre(t - Y * (6.4 * i / 6), t - Y * 0.118, 0.16, PIN, BOIS)
    g.corps(b - Y * 3.4 - Z * 0.031, (2.13, 6.0, 0.036))
    o.bloc(b - Y * 3.2, (2.13, 6.4, 0.034), "887059", BLOC)


def _soubassement(g):
    o = g.lot("TaranSoubassement", "Taran")
    _, x, z, w, d, a = g.plan["taran"]["batiments"][0]
    u, n, v = rotation(a)
    c = p(x, 3, z)
    # Conserver le plan orienté au sol. Le salon en saillie est de niveau
    # avec le dernier palier et tourne ses baies vers le nord.
    o.bloc(c + Y * 2.99, (w, 6.08, d), "d69f63", CHAUX, (u, n, v))
    g.corps(c + Y * 2.99, (w, 6.08, d), a)
    g.masque(c + Y * 2.84, (w - 0.4, 5.63, d - 0.4), a)
    for h, l, ton, mat in (
        (0.33, 0.68, "ab7951", BLOC),
        (2.93, 0.27, NOYER, BOIS),
        (5.85, 0.3, PIN, BOIS),
    ):
        o.bloc(c + Y * h, (w + 0.103, l, d + 0.106), ton, mat, (u, Y, v))
    for axe, face, L, D in ((u, v, w, d), (v, -u, d, w)):
        for s in (-1, 1):
            t = c + face * (D * 0.5 * s)
            for i in range(-2, 3):
                q = t + axe * (i * (L - 0.23) * 0.25)
                o.bloc(q + Y * 3, (0.184, 6.08, 0.136), NOYER, BOIS, (axe, Y, face))
                if i == 2:
                    continue
                for h in (1.61, 4.27):
                    r = q + axe * ((L - 0.23) * 0.125) + Y * h
                    o.bloc(r, (1.19, 1.538, 0.112), PIN, BOIS, (axe, Y, face))
                    o.bloc(
                        r + face * (s * 0.064),
                        (0.964, 1.294, 0.037),
                        "385459",
                        VITRE,
                        (axe, Y, face),
                    )
                    for f in (-1, 1):
                        o.bloc(
                            r + face * (s * 0.1) + axe * (f * 0.16),
                            (0.041, 1.28, 0.046),
                            MIEL,
                            BOIS,
                            (axe, Y, face),
                        )
                    o.bloc(
                        r + face * (s * 0.096) + Y * 0.056,
                        (1.086, 0.052, 0.061),
                        MIEL,
                        BOIS,
                        (axe, Y, face),
                    )
                    o.bloc(
                        r + face * (s * 0.07) - Y * 0.77,
                        (1.366, 0.092, 0.278),
                        CRAIE,
                        GRÈS,
                        (axe, Y, face),
                    )
    for x, z in [(1166.69, 7908.63), (1175.19, 7908.7), (1175.19, 7905.61)]:
        q = p(x, 3, z)
        o.fut(q, q + Y * 6.26, 0.184, 0.167, NOYER, BOIS, 8)
        g.corps(q + Y * 3, (0.336, 6.0, 0.336))
        for h in (0.28, 3.04, 5.77):
            o.bloc(q + Y * h, (0.465, 0.283, 0.465), MIEL, BOIS)


def _chambre(g):
    _soubassement(g)
    _montee(g)
    o = g.lot("TaranSalon", "Taran")

    def mur(x, y, z, w, h, d, ton=CRAIE, mat=CHAUX):
        v = p(x, y, z)
        o.bloc(v, (w, h, d), ton, mat)
        g.corps(v, (w, h, d))

    # Les quatre points de la V1 sont intérieurs. Le dernier est une
    # hauteur d’œil, le plancher reste partout à 9,40 m.
    mur(1171, 9.185, 7906, 9.12, 0.39, 7.14, NOYER, BOIS)
    g.corps(p(1171, 9.373, 7906), (9.12, 0.054, 7.14))
    for i in range(28):
        z = 7902.505 + (i + 0.5) * 0.25
        o.bloc(
            p(1171, 9.389, z),
            (8.999, 0.022, 0.247),
            (PIN, "995e3c", "a0653a", "ae7445")[i % 4],
            BOIS,
        )
    for x in (1166.5, 1175.5):
        mur(x, 11.31, 7906, 0.16, 3.82, 7.12)
    mur(1171.93, 11.31, 7909.5, 7.14, 3.82, 0.16)
    mur(1167.44, 12.612, 7909.5, 1.84, 1.21, 0.16, NOYER, BOIS)
    for x in (1166.58, 1168.36):
        o.bloc(p(x, 10.64, 7909.5), (0.145, 2.52, 0.341), PIN, BOIS)
    for x in (1167.62, 1174.38):
        mur(x, 11.31, 7902.5, 2.24, 3.82, 0.216)
    mur(1171, 9.764, 7902.5, 4.52, 0.728, 0.224, "cf935b", BLOC)
    mur(1171, 12.792, 7902.5, 4.52, 0.856, 0.233)
    # La croisée garde le tiers central ouvert, depuis le banc et debout.
    o.bloc(p(1171, 10.117, 7902.5), (4.951, 0.134, 0.452), NOYER, BOIS)
    o.bloc(p(1171, 10.192, 7902.5), (4.978, 0.041, 0.448), MIEL, BOIS)
    for s in (-1, 1):
        for d in (1.67, 2.258, 4.379):
            x = 1171 + d * s
            o.bloc(p(x, 11.255, 7902.5), (0.173, 3.74, 0.321), NOYER, BOIS)
            for y in (10.257, 11.994):
                o.bloc(p(x, y, 7902.5), (0.206, 0.083, 0.339), BRONZE, CUIVRE)
        for i in range(8):
            o.bloc(
                p(1171 + 1.958 * s, 10.351 + i * 0.244, 7902.5),
                (0.41, 0.174, 0.059),
                "42827f",
                BOIS,
            )
        for z in (7903.0, 7905.0, 7907.0, 7909.0):
            o.bloc(p(1171 + 4.373 * s, 11.231, z), (0.188, 3.711, 0.183), NOYER, BOIS)
        for h in (9.55, 10.17, 12.84):
            o.bloc(p(1171 + 4.351 * s, h, 7906), (0.201, 0.112, 6.91), PIN, BOIS)
        # Volets rabattus du côté de la place.
        for i in range(6):
            x = 1171 + s * (2.48 + i * 0.269)
            o.bloc(p(x, 11.265, 7902.296), (0.265, 2.217, 0.107), "36716c", BOIS)
        for h in (10.441, 12.021):
            o.bloc(p(1171 + s * 3.157, h, 7902.221), (1.639, 0.121, 0.043), BRONZE, FER)
    _arc(o, p(1171, 11.948, 7902.496), X, 1.58, 0.432, 0.151, 0.337, 17)
    for z in (7902.62, 7904.5, 7906.5, 7908.5, 7909.52):
        o.bloc(p(1171, 12.883, z), (9.498, 0.263, 0.173), NOYER, BOIS)
        for s in (-1, 1):
            t = p(1171 + 4.327 * s, 12.135, z)
            o.poutre(t, t - X * 0.673 * s + Y * 0.719, 0.115, PIN, BOIS)
    o.bloc(p(1171, 13.07, 7906), (9.226, 0.164, 7.39), PIN, BOIS)
    mur(1171, 14.078, 7906, 9.0, 1.881, 7.01, "be804e")
    for s in (-1, 1):
        for d in (0.0, 1.58, 3.166):
            t = p(1171 + s * d, 14.025, 7902.462)
            if d == 0 and s < 0:
                continue
            o.bloc(t, (1.19, 1.16, 0.144), NOYER, BOIS)
            o.bloc(t - Z * 0.077, (0.958, 0.938, 0.023), "336d71", VITRE)
            o.bloc(t - Z * 0.103, (0.078, 0.974, 0.044), MIEL, BOIS)
            o.bloc(t - Z * 0.103, (0.981, 0.075, 0.045), MIEL, BOIS)
        a, b = p(1171, 17.26, 7906), p(1171, 14.894, 7906 + 3.89 * s)
        _solide(g.appuis, a, b, X * 4.697, 0.147, "ffffff", PLEIN)
        _solide(o, a, b, X * 4.697, 0.155, ARDOISE_BLEUE, ARDOISE)
        for i in range(1, 13):
            o.bloc(a.lerp(b, i / 12), (9.436, 0.053, 0.134), "3d5b70", ARDOISE)
        o.bloc(b, (9.489, 0.174, 0.192), BRONZE, CUIVRE)
        t = p(1171 + s * 4.45, 14.874, 7906)
        coins = [t - Z * 3.58, t + Z * 3.58, t + Y * 2.277]
        o.face(coins if s < 0 else coins[::-1], "d9a373", CHAUX)
        g.appuis.face(coins, "ffffff")
    o.fut(a - X * 4.848, a + X * 4.848, 0.129, 0.129, BRONZE, CUIVRE, 10)
    _sieges(g)


def _sieges(g):
    o = g.lot("TaranChaises", "Taran")
    c = p(1172.5, 9.4, 7906.6)
    for h, a, b, r, t in [
        (0.0, 0.36, 0.25, 0.1, NOYER),
        (0.11, 0.18, 0.13, 0.5, PIN),
        (0.57, 0.13, 0.34, 0.139, NOYER),
        (0.708, 0.87, 0.87, 0.062, MIEL),
        (0.771, 0.872, 0.872, 0.031, NOYER),
        (0.802, 0.811, 0.811, 0.012, PIN),
    ]:
        o.fut(c + Y * h, c + Y * (h + r), a, b, t, BOIS, 32)
    g.appuis.fut(c, c + Y * 0.814, 0.846, 0.852, "ffffff", n=18)
    for i in range(32):
        u = X * cos(i * pi / 16) + Z * sin(i * pi / 16)
        o.fut(
            c + u * 0.739 + Y * 0.813,
            c + u * 0.739 + Y * 0.818,
            0.017,
            0.017,
            BRONZE,
            LAITON,
            6,
        )
    for x, z, a in [
        (1172.45, 7907.84, 0.0),
        (1173.78, 7906.51, -pi * 0.5),
        (1169.46, 7903.44, 0.146),
        (1172.54, 7903.61, -0.253),
    ]:
        u, v, w = rotation(a)
        q = p(x, 9.4, z)
        g.corps(q + Y * 0.26, (0.497, 0.52, 0.49), a)
        g.corps(q + Y * 0.73 + w * 0.22, (0.53, 0.59, 0.056), a)
        o.bloc(q + Y * 0.439, (0.547, 0.084, 0.524), NOYER, BOIS, (u, v, w))
        o.taille_douce(
            q + Y * 0.492, (0.49, 0.065, 0.431), "366e6a", ÉTOFFE, (u, v, w), 1, 0.019
        )
        for i in (-1, 1):
            t = q + u * 0.21 * i
            for j in (-1, 1):
                s = t + w * 0.195 * j
                o.fut(
                    s + u * 0.024 * i,
                    s + Y * (1.027 if j == 1 else 0.451),
                    0.038,
                    0.031,
                    PIN,
                    BOIS,
                    7,
                )
                o.fut(s + Y * 0.112, s + Y * 0.155, 0.046, 0.043, BRONZE, LAITON, 7)
            o.poutre(
                t + Y * 0.197 - w * 0.21, t + Y * 0.197 + w * 0.21, 0.04, NOYER, BOIS
            )
        for h in (0.627, 0.837, 0.948):
            o.bloc(q + w * 0.204 + Y * h, (0.468, 0.066, 0.049), MIEL, BOIS, (u, v, w))
        o.bloc(q + w * 0.209 + Y * 0.747, (0.088, 0.363, 0.061), PIN, BOIS, (u, v, w))
        o.bloc(
            q + w * 0.167 + Y * 0.747, (0.064, 0.068, 0.017), BRONZE, LAITON, (u, v, w)
        )


def _tapis(g):
    # L004. Un seul lot démontable, sans scellement dans les pavés.
    o = g.lot("TaranTapis", "Taran")
    c = p(1182, 3.012, 7866)
    a = 0.182
    u, v, w = rotation(a)
    for i, (l, m, t) in enumerate(
        [
            (5.47, 4.52, "692026"),
            (5.36, 4.408, "d49a53"),
            (5.294, 4.345, "286668"),
            (4.861, 3.915, "f1c885"),
            (4.776, 3.836, "67242a"),
            (4.54, 3.60, "8e3434"),
        ]
    ):
        o.bloc(c + Y * (0.002 * i), (l, 0.007, m), t, ÉTOFFE, (u, v, w))
    for j in (-1, 1):
        for i in range(22):
            t = c + u * ((i - 10.5) * 0.229) + Y * 0.012 + w * (2.053 * j)
            o.bloc(t, (0.137, 0.006, 0.137), MIEL, ÉTOFFE, rotation(a + pi / 4))
            o.bloc(
                t + Y * 0.003,
                (0.054, 0.006, 0.054),
                "92362a",
                ÉTOFFE,
                rotation(a + pi / 4),
            )
        for i in range(59):
            t = c + w * ((i - 29) * 0.074) + u * (2.75 * j)
            o.poutre(
                t,
                t + u * (0.139 + 0.021 * sin(i * 1.73)) * j - Y * 0.006,
                0.022,
                "e6bf81",
                ÉTOFFE,
            )
        for i in range(17):
            t = c + w * ((i - 8) * 0.224) + Y * 0.012 + u * (2.534 * j)
            o.bloc(t, (0.13, 0.006, 0.13), "f2d494", ÉTOFFE, rotation(a + pi / 4))
    # Billot cerclé et petite enclume à bigorne conique.
    q = c + u * 0.356 - w * 0.32
    o.fut(q, q + Y * 0.587, 0.346, 0.302, PIN, BOIS, 18)
    for h in (0.133, 0.465):
        o.fut(
            q + Y * h,
            q + Y * (h + 0.052),
            0.365 - 0.072 * h,
            0.36 - 0.072 * h,
            "494144",
            FER,
            18,
        )
    for h, l, d, e in [
        (0.61, 0.55, 0.31, 0.069),
        (0.723, 0.301, 0.172, 0.177),
        (0.873, 0.653, 0.23, 0.124),
        (0.945, 0.692, 0.235, 0.034),
    ]:
        o.taille_douce(
            q + Y * h,
            (l, e, d),
            "8798a0" if h > 0.92 else "41434a",
            FER,
            (u, v, w),
            1,
            0.012,
        )
    o.fut(
        q + Y * 0.883 + u * 0.31,
        q + Y * 0.915 + u * 0.71,
        0.101,
        0.012,
        "727b82",
        FER,
        12,
    )
    g.corps(q + Y * 0.473, (0.715, 0.945, 0.599), a)
    # Outils transportables. Les pieds du tréteau sont chevillés.
    t = c - u * 1.447 - w * 0.141
    for i in (-1, 1):
        for j in (-1, 1):
            v0 = t + u * 0.317 * i + w * 0.813 * j
            o.poutre(v0 + u * 0.082 * i, v0 + Y * 0.757, 0.082, PIN, BOIS)
        o.poutre(
            t + u * 0.327 * i + w * 0.827 + Y * 0.24,
            t + u * 0.327 * i - w * 0.827 + Y * 0.24,
            0.078,
            NOYER,
            BOIS,
        )
    o.taille_douce(t + Y * 0.765, (0.96, 0.122, 2.1), MIEL, BOIS, (u, v, w), 1, 0.038)
    g.corps(t + Y * 0.418, (0.953, 0.82, 2.086), a)
    for i in range(3):
        _marteau(
            SimpleNamespace(u=u, v=w),
            o,
            t + Y * 0.826 - u * 0.116 + w * (0.121 + i * 0.272),
            -1.42 + 0.031 * i,
            0.82 + i * 0.11,
        )
        for j in range(2):
            _lingot(
                o,
                t + Y * 0.826 + u * (j * 0.435 - 0.22) - w * (0.271 + 0.211 * i),
                u,
                w,
                ("abb3b0", "c8804f", "727378")[i],
            )
    # Deux pinces et une lame en train d'être dressée.
    for i in (-1, 1):
        s = q - u * 0.574 + Y * 0.02 + w * i * 0.143
        for j in (-1, 1):
            o.poutre(
                s - u * 0.551 - w * 0.064 * j,
                s + u * 0.041 + w * 0.023 * j,
                0.028,
                "626466",
                FER,
            )
            o.poutre(
                s + u * 0.041 + w * 0.023 * j,
                s + u * 0.151 + w * 0.013 * j,
                0.032,
                "7e7b71",
                FER,
            )
        o.fut(s, s + Y * 0.038, 0.036, 0.035, BRONZE, LAITON, 9)
    o.bloc(q + Y * 0.974, (0.974, 0.021, 0.081), "afbec5", FER, (u, Y, w))
    o.bloc(q + Y * 0.988, (0.969, 0.012, 0.026), "d7e1e4", FER, (u, Y, w))
    for i in range(3):
        t = c + u * 1.912 + w * (0.919 - i * 0.77)
        o.fut(t, t + Y * 0.288, 0.23, 0.31, NOYER, BOIS, 13)
        o.fut(t + Y * 0.271, t + Y * 0.31, 0.31, 0.305, BRONZE, CUIVRE, 13)
        o.fut(t + Y * 0.304, t + Y * 0.311, 0.276, 0.275, "46352a", PLEIN, 13)
        g.appuis.fut(t, t + Y * 0.333, 0.237, 0.313, "ffffff", n=10)
        for j in range(7):
            s = t + Y * 0.312 + u * (0.146 * cos(j)) + w * (0.117 * sin(j))
            o.boule(
                s, (0.106, 0.084, 0.079), ("534042", "987759", "79827e")[i], FER, 6, 3
            )


def _source(g):
    o = g.lot("TaranSource", "Taran")
    c = p(1132, 3.0, 7856)
    g.appuis.fut(c, c + Y * 0.511, 3.28, 3.24, "ffffff", n=32)
    # Petit pavillon adossé au côté ouest. Vasque basse vers la venelle.
    for i in range(36):
        a = i * tau / 36
        u, v, w = rotation(a)
        o.bloc(
            c + u * 3.013 + Y * 0.22,
            (0.475, 0.44, 0.522),
            ("8e7260", "ad8761", "886d58")[i % 3],
            BLOC,
            (u, v, w),
        )
        o.taille_douce(
            c + u * 3.012 + Y * 0.473,
            (0.552, 0.129, 0.538),
            CRAIE,
            GRÈS,
            (u, v, w),
            1,
            0.027,
        )
    o.fut(c, c + Y * 0.341, 2.81, 2.808, "204442", BLOC, 40)
    eau = g.lot("EauSourceTaran", "Taran")
    centre = c + Y * 0.41
    for i in range(60):
        angles = ((i + 1) * tau / 60, i * tau / 60)
        coins = [centre] + [centre + 2.874 * (cos(a) * X + sin(a) * Z) for a in angles]
        eau.face(
            coins,
            "ffffff",
            PLEIN,
            [(q.x - centre.x + 1.453, q.z - centre.z) for q in coins],
        )
    t = c - X * 1.453
    g.appuis.fut(t, t + Y * 1.809, 0.353, 0.579, "ffffff", n=18)
    for h, a, b, k, ton in [
        (0.358, 0.51, 0.28, 0.36, "967963"),
        (0.703, 0.296, 0.211, 0.92, "c3a472"),
        (1.562, 0.267, 0.591, 0.201, "95816b"),
        (1.741, 0.617, 0.613, 0.075, BRONZE),
    ]:
        o.fut(t + Y * h, t + Y * (h + k), a, b, ton, GRÈS, 18)
    for i in range(5):
        a = tau * i / 5
        u = X * cos(a) + Z * sin(a)
        s = t + u * 0.51 + Y * 1.733
        o.fut(s, s + u * 0.309, 0.084, 0.056, BRONZE, CUIVRE, 9)
        points = [
            s + u * (0.294 + 0.576 * j / 10) - Y * (1.38 * (j / 10) ** 2)
            for j in range(11)
        ]
        eau.courbe(points, [0.046 - 0.0028 * j for j in range(11)], "8bc9c2", ÉMAIL, 7)


def _galerie_fenetre(g):
    """Les petites ardoises, les huisseries et la tenture encadrent la trouée."""
    o = g.lot("TaranBaie", "Taran")
    _, x, z, large, prof, a = g.plan["taran"]["batiments"][0]
    u, n, w = rotation(a)
    c = p(x, 9.034, z)
    # La maison tournée porte une terrasse basse. Les rangs s'arrêtent
    # sous la pièce en saillie, laissant le volet central libre.
    for j in range(22):
        for i in range(18):
            r = c + u * ((i - 8.5) * large / 18) + w * ((j - 10.5) * prof / 22)
            if r.z > 7903.0 and r.x > 1167.0 and r.x < 1175.0:
                continue
            if r.z > 7905.0 and r.x < 1168.5:
                continue
            t = ("436768", "38505b", "4c7682", "57787a", "465d6e")[
                (i * 3 + j * j + int(5 * sin(i + 3 * j))) % 5
            ]
            o.bloc(
                r, (large / 18 - 0.007, 0.045, prof / 22 - 0.007), t, ARDOISE, (u, Y, w)
            )
            o.bloc(
                r - w * 0.196 + Y * 0.029,
                (large / 18 - 0.006, 0.048, 0.077),
                t,
                ARDOISE,
                (u, Y, w),
            )
    for k in (-1, 1):
        r = c + w * (prof * 0.5 * k)
        o.bloc(r, (11.17, 0.142, 0.139), BRONZE, CUIVRE, (u, Y, w))
        r = c + u * (large * 0.5 * k)
        o.bloc(r, (0.181, 0.119, 10.03), NOYER, BOIS, (u, Y, w))
        for i in range(17):
            t = r + w * ((i - 8) * 0.608)
            o.bloc(t, (0.196, 0.139, 0.043), BRONZE, CUIVRE, (u, Y, w))
    for x in (1169.355, 1172.645):
        d = p(x, 10.18, 7902.591)
        for v in (0.084, 1.51, 1.751, 1.859):
            o.fut(d + Y * v, d + Y * (v + 0.046), 0.111, 0.108, BRONZE, CUIVRE, 9)
        for s in (-1, 1):
            o.courbe(
                [
                    d
                    + Y * (1.884 - 0.38 * sin(i * pi / 16))
                    + X * (s * 0.265 * sin(i * pi / 8))
                    for i in range(17)
                ],
                0.019,
                NOYER,
                FER,
                6,
            )
    # Les plis sont vus des deux côtés. Le rideau pincé près de l'appui
    # s'ouvre en montant et ne coupe pas la direction du tapis.
    o.fut(
        p(1167.82, 12.631, 7902.816),
        p(1174.18, 12.631, 7902.816),
        0.042,
        0.042,
        BRONZE,
        LAITON,
        10,
    )
    for s in (-1, 1):
        avant = []
        for i in range(16):
            y = i / 15
            ample = 0.291 + 0.857 * abs(y - 0.379) ** 1.43 * 2.0
            ligne = []
            for j in range(25):
                f = j / 24
                t = p(
                    1171 + s * (2.63 + ample * (f - 0.5) - 0.38 * y),
                    9.594 + 3.018 * y + 0.057 * cos(j * pi * 0.43) * (1.0 - y),
                    7902.866
                    + 0.119 * cos(j * pi * 0.43) * ample
                    + 0.085 * sin(pi * i / 15),
                )
                ligne.append(t)
                if i and j:
                    teinte = (
                        "dfae5b"
                        if i in (1, 14) or j in (1, 23)
                        else ("1c4848" if j % 4 else "316565")
                    )
                    face = [avant[j - 1], avant[j], t, ligne[j - 1]]
                    o.face(face if s > 0 else face[::-1], teinte, ÉTOFFE)
            avant = ligne
        d = p(1171 + 2.493 * s, 10.71, 7902.931)
        anneau(o, d, X, Z, 0.228, 0.027, MIEL, LAITON, 16, rayon_v=0.14)
        o.courbe(
            [
                d + Z * 0.107,
                d + Y * 0.05 + Z * 0.137,
                d - Y * 0.182 + Z * 0.178,
                d - Y * 0.32 + Z * 0.157,
            ],
            [0.021, 0.031, 0.023, 0.042],
            MIEL,
            ÉTOFFE,
            6,
        )
        o.fut(
            d - Y * 0.328 + Z * 0.156,
            d - Y * 0.497 + Z * 0.155,
            0.041,
            0.087,
            MIEL,
            ÉTOFFE,
            10,
        )
    for x in (1166.693, 1175.307):
        for j in range(8):
            q = p(x, 10.33, 7902.995 + j * 0.856)
            o.bloc(q, (0.117, 1.827, 0.847), PIN, BOIS)
            o.bloc(q, (0.14, 1.52, 0.724), NOYER, BOIS)
            o.bloc(q, (0.159, 1.41, 0.63), "935330", BOIS)
        for h in (9.535, 11.132, 11.243):
            o.bloc(p(x, h, 7906), (0.181, 0.059, 6.886), MIEL, BOIS)
    o.bloc(p(1171.934, 10.276, 7909.376), (7.086, 1.803, 0.127), PIN, BOIS)
    for j in range(8):
        q = p(1168.861 + j * 0.876, 10.276, 7909.287)
        o.bloc(q, (0.758, 1.57, 0.087), NOYER, BOIS)
        o.bloc(q, (0.671, 1.461, 0.105), PIN, BOIS)
    o.bloc(p(1171.93, 11.224, 7909.37), (7.153, 0.103, 0.313), MIEL, BOIS)
    # Marqueterie sur la table ronde.
    t = p(1172.5, 10.216, 7906.6)
    for r in (0.19, 0.619, 0.792):
        anneau(o, t, X, Z, r, 0.009, MIEL, LAITON, 48)
    for i in range(12):
        u, v, w = rotation(i * pi / 6)
        o.face(
            [
                t + Y * 0.002 + u * 0.173,
                t + Y * 0.002 + u * 0.348 + w * 0.117,
                t + Y * 0.002 + u * 0.574,
                t + Y * 0.002 + u * 0.348 - w * 0.117,
            ],
            MIEL if i % 2 else NOYER,
            BOIS,
        )
    for x in (1167.55, 1170.13, 1172.71, 1174.43):
        for z in (7904.5, 7906.5, 7908.5):
            q = p(x, 12.885, z)
            o.bloc(q, (0.151, 0.287, 0.182), BRONZE, CUIVRE)
            o.boule(q - Y * 0.144, (0.061, 0.026, 0.064), MIEL, LAITON, 7, 3)


def _pied_des_arbres(g):
    o = g.lot("TaranJardins", "Taran")
    for j, (_, x, z, w, _, _) in enumerate(g.plan["taran"]["arbres"]):
        c = p(x, 3, z)
        r = min(w * 0.41, 1.52)
        o.fut(c + Y * 0.006, c + Y * 0.025, r, r, "624838", BLOC, 16)
        for i in range(16):
            a = i * tau / 16
            u, v, n = rotation(a)
            q = c + u * r
            o.bloc(
                q + Y * 0.017,
                (0.239, 0.057, r * 0.374),
                "ab8565" if i % 3 else "836c54",
                BLOC,
                (u, v, n),
            )
            for k in range(2):
                t = c + u * r * (0.56 + 0.214 * k) + n * 0.093 + Y * 0.031
                d = t + u * 0.184 + Y * (0.109 + 0.144 * cos(i + j) ** 2)
                o.poutre(t, d, 0.028, "587444", PLEIN)
                o.boule(
                    d,
                    (0.129, 0.085, 0.148),
                    ("517132", "718740", "44704c")[i % 3],
                    PLEIN,
                    5,
                    3,
                )
                if (i + j + k) % 3 == 0:
                    o.boule(
                        d + Y * 0.113,
                        (0.061, 0.079, 0.061),
                        "ecbd73" if j % 2 else "da6955",
                        ÉTOFFE,
                        6,
                        3,
                    )
    # Goulotte annulaire au pied du bassin, dalles à joints alternés.
    c = p(1132, 3.012, 7856)
    for i in range(72):
        u, v, w = rotation(i * pi / 36)
        for j in range(3):
            r = 3.481 + 0.284 * j
            t = c + u * r
            o.bloc(
                t,
                (0.277, 0.026, 0.0853 * r),
                ("836858", "b69769", "9c7355")[(i + j * 2) % 3],
                BLOC,
                (u, v, w),
            )
    for i in range(5):
        d = c - X * 1.453 + Y * 1.88
        u, v, w = rotation(i * tau / 5)
        o.fut(d + u * 0.28, d + u * 0.523, 0.19, 0.087, BRONZE, CUIVRE, 9)
        o.boule(d + u * 0.519, (0.096, 0.125, 0.095), "468680", ÉMAIL, 9, 4)
    t = c - X * 1.453 + Y * 1.834
    o.fut(t, t + Y * 0.424, 0.202, 0.083, "965838", CUIVRE, 12)
    o.boule(t + Y * 0.452, (0.169, 0.244, 0.169), "477d79", ÉMAIL, 10, 5)
    anneau(o, t + Y * 0.462, X, Z, 0.17, 0.032, MIEL, LAITON, 16)


def installer(g):
    enceinte_taran.installer(g)
    maisons_taran.installer(g)
    _chambre(g)
    _galerie_fenetre(g)
    _pied_des_arbres(g)
    _tapis(g)
    _source(g)
    for x, z in g.plan["taran"]["lanternes"]:
        g.poser("Fanal", p(x, 3, z), 0, 1.31)
        g.corps(p(x, 4.863, z), (0.39, 3.726, 0.39))
    for i, (_, x, z, w, _, _) in enumerate(g.plan["taran"]["arbres"]):
        s = min(1.0, w * 0.179)
        q = p(x, 2.95, z)
        g.poser("Bosquet" + str((0, 2, 4, 1)[i % 4]), q, i * 2.39, (s, s * 1.19, s))
        g.appuis.fut(q, q + Y * (2.623 * s), 0.289 * s, 0.184 * s, "ffffff", n=7)
