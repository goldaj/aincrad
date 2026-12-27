"""Le seuil nord, l'abreuvoir, les cultures et la vie matérielle sans personnages."""

import math
from math import cos, sin, tau, pi
import random

from maillage import (
    V,
    Lot,
    X,
    Y,
    Z,
    rotation,
    melange,
    BOIS,
    BLOC,
    CHAUX,
    LAITON,
    TUILE,
    BRANCHE,
    FRUIT,
    FLEUR,
    PLEIN,
    BLANC,
    BLE,
)
from echoppes import ardoise, forge, petit_dejeuner
from maisons import OR, FONTE, LIN, NOYER, CHENE, CHEVRON, POTERIE, OMBRE, BOIS_BLOND, lampe


def voussoir(m, d, ep, angle, n, bas, haut, couleur, chanfrein=0.027):
    """Pierre rayonnante à joint constant et arête biseautée, à hauteur des yeux."""

    def boucle(h, retrait):
        a, b = d - ep * 0.5 + retrait, d + ep * 0.5 - retrait
        demi = pi / n - (0.009 + retrait) / d
        u, v = (rotation(angle + da)[0] for da in (-demi, demi))
        return [a * u + h * Y, a * v + h * Y, b * v + h * Y, b * u + h * Y]

    fond = boucle(bas, 0.0)
    rive = boucle(haut - chanfrein, 0.0)
    table = boucle(haut, chanfrein)
    for i in range(4):
        k = (i + 1) % 4
        m.face([fond[i], fond[k], rive[k], rive[i]], melange(couleur, 0.71), CHAUX)
        m.face([rive[i], rive[k], table[k], table[i]], melange(couleur, 1.08), CHAUX)
    m.face(table, couleur, CHAUX, [(0, 0), (0.72, 0), (0.72, 0.5), (0, 0.5)])


def bassin(profil, mat):
    x, z, r = profil["eau"]
    m = Lot("Bassin", (x, profil["sol"], z), groupe="Place")
    rng = random.Random(2551)
    m.obstacle((0, 0.396, 0), (r + 0.032, 0.8))
    m.fut(-Y * 0.048, Y * 0.611, r, r - 0.098, "e3ceb5", BLOC, 28)
    m.fut(Y * 0.066, Y * 0.219, r + 0.093, r + 0.077, "c4ae8c", CHAUX, 28)
    m.fut(Y * 0.521, Y * 0.582, r, r + 0.018, "e3ceb5", CHAUX, 28)
    for k in range(5):
        d = r - 0.125 if not k else r + 0.105 + 0.676 * (k - 0.5)
        n = 28 if not k else round(tau * d / 0.975)
        for j in range(n):
            angle = tau * (j + (k % 2) / 2) / n
            teinte = melange(
                "fff1d2" if k == 0 else ["c2aa8d", "d7c6a9", "d5c6b0", "e4d1aa"][k - 1],
                rng.uniform(0.81, 1),
            )
            if k == 0:
                voussoir(m, d, 0.464, angle, n, 0.578, 0.805, teinte)
            else:
                voussoir(m, d, 0.664, angle, n, -0.017, rng.uniform(0.028, 0.039), teinte, 0.013)
    # Liseré de métal et médaillons fixés au fût central.
    m.fut(Y * 0.58, Y * 0.607, r + 0.008, r + 0.026, "b5915a", LAITON, 28, False)
    for i in range(12):
        u, y, v = rotation(i * tau / 12)
        m.fut(0.392 * u + Y * 1.122, 0.481 * u + Y * 1.122, 0.082, 0.059, OR, LAITON, 6)
        m.fut(0.475 * u + Y * 1.122, 0.498 * u + Y * 1.122, 0.036, 0.026, "51bfaf", FRUIT, 6)
    m.fut(Y * 0.531, Y * 1.766, 0.58, 0.273, "f7e1bc", BLOC, 12)
    for h, rad in [(1.02, 0.497), (1.212, 0.412), (1.483, 0.453)]:
        m.fut(Y * h, Y * (h + 0.102), rad, rad * 1.07, "e0c290", CHAUX, 12)
    m.fut(Y * 1.507, Y * 1.855, 0.432, 1.044, "eed7ac", CHAUX, 20)
    m.fut(Y * 1.82, Y * 1.926, 1.071, 1.052, "f3e5c4", BLOC, 20)
    m.fut(Y * 1.916, Y * 2.091, 0.403, 0.283, LIN, CHAUX, 16)
    m.fut(Y * 2.078, Y * 2.21, 0.268, 0.102, OR, LAITON, 12)
    m.boule(Y * 2.328, (0.154, 0.183, 0.154), "6be9dd", LAITON, 10, 5)
    for i in range(8):
        v = rotation(i * tau / 8)[0]
        m.fut(v * 0.958 + Y * 1.875, v * 1.182 + Y * 1.897, 0.082, 0.098, OR, LAITON, 8)
        m.fut(v * 1.178 + Y * 1.897, v * 1.184 + Y * 1.898, 0.066, 0.066, OMBRE, PLEIN, 8)
    m.finir(mat)


def table(m, p, a, parasol=False):
    p = V(p)
    u, _, v = rotation(a)
    for i in (-1, 0, 1):
        m.bloc(p + Y * 0.808 + i * 0.267 * v, (1.697, 0.091, 0.251), BOIS_BLOND, BOIS, rotation(a))
    for s in (-1, 1):
        m.bloc(p + Y * 0.477 + 0.836 * s * v, (1.861, 0.087, 0.382), CHENE, BOIS, rotation(a))
        for t in (-1, 1):
            q = p + u * 0.631 * t
            m.poutre(q + 0.437 * s * v, q + 0.207 * s * v + 0.765 * Y, 0.119, CHEVRON)
            m.bloc(q + Y * 0.209 + 0.835 * s * v, (0.188, 0.449, 0.285), CHEVRON, BOIS, rotation(a))
            m.bloc(q + Y * 0.357, (0.127, 0.11, 1.77), NOYER, BOIS, rotation(a))
            centre = p + 0.343 * t * u + 0.203 * s * v + 0.856 * Y
            m.fut(centre, centre + 0.023 * Y, 0.13, 0.157, "ede3c4", n=10)
            m.fut(centre + 0.022 * Y, centre + 0.026 * Y, 0.117, 0.123, "c18e68", n=10)
    m.obstacle(p + 0.39 * Y, (1.739, 0.795, 2.013), a)
    if parasol:
        m.fut(p + 0.72 * Y, p + 3.254 * Y, 0.045, 0.031, CHENE, BOIS, n=8)
        for j in range(16):
            u0 = rotation(tau * j / 16)[0]
            u1 = rotation(tau * (j + 1) / 16)[0]
            t = "b9432b" if j % 2 else LIN
            q0, q1 = (p + 2.464 * Y + 1.623 * v for v in (u0, u1))
            m.face([p + 3.203 * Y, q1, q0], t, CHAUX)
            m.face([q0, q1, (q0 + q1) / 2 - Y * 0.204], t, CHAUX)
            m.poutre(p + Y * 3.16, q0 - 0.023 * Y, 0.028, BOIS_BLOND)
        m.boule(p + 3.24 * Y, (0.066, 0.1, 0.066), OR, LAITON)
    else:
        m.fut(p + 0.847 * Y, p + 1.125 * Y, 0.113, 0.067, POTERIE, CHAUX, 9)
        for i in range(3):
            m.panneau(p + 1.237 * Y, rotation(i * 1.047)[0] * 0.413, 0.393 * Y, LIN, FLEUR, 0.022, True)


def tonneau(m, p, s=1.0):
    p = V(p)
    for h1, r1, h2, r2 in [(0, 0.363, 0.49, 0.448), (0.49, 0.448, 0.991, 0.36)]:
        m.fut(p + Y * h1 * s, p + Y * h2 * s, r1 * s, r2 * s, CHENE, BOIS, n=14, nuance=0.12)
    for h, r in [(0.073, 0.394), (0.283, 0.433), (0.718, 0.424), (0.919, 0.392)]:
        m.fut(p + (h - 0.036) * s * Y, p + (h + 0.036) * s * Y, (r - 0.002) * s, r * s, FONTE, PLEIN, n=14)
    m.fut(p + 0.99 * s * Y, p + s * Y, 0.291 * s, 0.295 * s, BOIS_BLOND, BOIS)
    m.obstacle(p + Y * 0.5 * s, (0.432 * s, s))


def corbeille(m, p, s=1.0, fruits=True):
    rng = random.Random(str(p))
    p = V(p)
    m.fut(p, p + Y * 0.427 * s, 0.28 * s, 0.414 * s, BOIS_BLOND, BOIS, 16, nuance=0.135)
    for i in range(5):
        hauteur = (0.062 + i * 0.089) * s
        r = (0.318 + 0.028 * i) * s
        m.fut(
            p + Y * hauteur, p + Y * (hauteur + 0.028 * s), r, r + 0.003 * s, CHENE, BOIS, n=16, cap=False
        )
    m.fut(p + 0.426 * s * Y, p + 0.43 * s * Y, 0.38 * s, 0.382 * s, OMBRE, n=12)
    if fruits:
        for i in range(21):
            a = (i if i < 14 else i + 0.42) * tau / (14 if i < 14 else 6)
            q = p + s * (Y * (0.456 if i < 14 else 0.516) + rotation(a)[0] * (0.303 if i < 14 else 0.145))
            r = rng.uniform(0.067, 0.088) * s
            m.boule(q, (r, 0.959 * r, r), rng.choice(["c93425", "e64e2a", "ffa13d"]), FRUIT, 6, 4)
            m.poutre(q + Y * 0.04 * s, q + Y * 0.101 * s + X * 0.014, 0.012 * s, NOYER)
        m.boule(p + Y * 0.564 * s, (0.083 * s, 0.078 * s, 0.082 * s), "f58230", FRUIT)
    m.obstacle(p + Y * 0.264 * s, (0.416 * s, 0.543 * s))


def charrette(m, p, angle):
    p = V(p)
    axes = rotation(angle)
    u, _, v = axes
    for j in range(5):
        m.bloc(p + Y * 0.617 + u * ((j - 2) * 0.262), (0.244, 0.119, 1.797), CHENE, BOIS, axes)
    m.poutre(p - 0.99 * u + 0.557 * Y, p + 0.99 * u + 0.557 * Y, 0.094, NOYER)
    for s in (-1, 1):
        q = p + u * 0.819 * s + 0.56 * Y
        m.poutre(
            p + 0.454 * s * u + 0.631 * Y + v * 0.444,
            p + 0.447 * s * u - 0.019 * Y + v * 3.071,
            0.105,
            CHEVRON,
        )
        for i in range(14):

            def cercle(j):
                return q + (Y * cos(j * tau / 14) + v * sin(j * tau / 14)) * 0.52

            m.poutre(cercle(i), cercle(i + 1), 0.096, CHENE, BOIS, 0.115)
            m.poutre(q, cercle(i), 0.052, BOIS_BLOND)
        m.fut(q - 0.083 * u, q + 0.083 * u, 0.126, 0.126, FONTE, n=10)
        for h in (0.774, 0.959, 1.138):
            m.bloc(p + u * 0.629 * s + Y * h, (0.058, 0.146, 1.799), BOIS_BLOND, BOIS, axes)
            m.bloc(p + v * 0.877 * s + Y * h, (1.222, 0.146, 0.074), CHENE, BOIS, axes)
        for t in (-1, 1):
            m.bloc(p + u * 0.662 * s + v * 0.718 * t + Y * 0.926, (0.102, 0.741, 0.093), NOYER, BOIS, axes)
    m.obstacle(p + 0.61 * Y, (1.843, 1.242, 1.867), angle)
    m.obstacle(p + 1.964 * v + 0.214 * Y, (1.047, 0.551, 2.073), angle)
    corbeille(m, p + Y * 0.686 - 0.341 * v, 1.122)
    corbeille(m, p + Y * 0.686 + 0.466 * v, 1.006)


def fleurs(m, p, s, rng):
    p = V(p)
    m.fut(p, p + Y * 0.574 * s, 0.212 * s, 0.323 * s, POTERIE, CHAUX, 10)
    m.fut(p + Y * 0.53 * s, p + Y * 0.616 * s, 0.353 * s, 0.358 * s, "d7784c", CHAUX, 10)
    m.fut(p + Y * 0.611 * s, p + Y * 0.62 * s, 0.302 * s, 0.311 * s, OMBRE, n=10)
    for j in range(4):
        u, y, v = rotation(j * 0.787)
        m.panneau(p + 0.79 * Y * s, u * 0.759 * s, (y * 0.638 + v * 0.34) * s, "ddff8e", BRANCHE, 0.028)
        m.panneau(
            p + 0.916 * Y * s,
            u * 0.768 * s,
            (y * 0.746 - v * 0.293) * s,
            rng.choice([BLANC, LIN, "ffba98"]),
            FLEUR,
            0.031,
            True,
        )
    m.obstacle(p + Y * 0.319 * s, (0.334 * s, 0.646 * s))


def rue(profil, mat):
    rng = random.Random(708)
    for b in profil["batis"]:
        x, z, w, d, angle = b["plan"]
        f = b["facade"]
        m = Lot("Seuil_" + b["id"], (x, b["sol"], z), angle, "Mobilier")
        flanc = d * 0.5 - b.get("retrait", 0.68)
        for i in [-1, 1]:
            fleurs(m, ((w * 0.5 - 1.397) * i, 0, f * (flanc + 0.439)), rng.uniform(0.834, 1.22), rng)
        type_ = b["type"]

        def p(u, v):
            return V((u, 0, f * (flanc + v)))

        if type_ == "restaurant":
            table(m, p(6.056, 2.178), 0.047, True)
            table(m, p(-5.747, 1.975), -0.12)
            petit_dejeuner(m, p(-5.747, 1.975) + Y * 0.856, -0.12)
            petit_dejeuner(m, p(6.056, 2.178) + Y * 0.856, 0.047)
            ardoise(m, p(2.897, 2.382), -0.321, "254343", "cafe")
            tonneau(m, p(3.127, 0.729))
            corbeille(m, p(-3.251, 0.646), 1.214)
        if type_ == "auberge":
            table(m, p(-4.772, 2.073), -0.073, True)
            tonneau(m, p(4.449, 0.636))
            tonneau(m, p(5.465, 0.689), 1.07)
            for s in (-1, 1):
                q = p(3.33 * s, 0.467) + 3.62 * Y
                m.bloc(q, (3.17, 0.216, 0.934), CHENE, BOIS)
                m.bloc(q + 0.987 * Y + 0.427 * Z * f, (3.22, 0.118, 0.145), NOYER, BOIS)
                for i in range(-5, 6):
                    m.bloc(
                        q + 0.293 * i * X + 0.493 * Y + 0.417 * Z * f, (0.075, 0.941, 0.101), CHENE, BOIS
                    )
                for j in [-1, 1]:
                    m.poutre(
                        q + j * 1.301 * X - 0.413 * Y - 0.389 * Z * f,
                        q + j * 1.301 * X + 0.299 * Z * f,
                        0.139,
                        CHEVRON,
                    )
        if type_ == "armes":
            forge(m, flanc)
            tonneau(m, p(-3.72, 0.694))
            tonneau(m, p(-4.615, 0.712), 0.847)
        if type_ == "objets":
            corbeille(m, p(4.438, 1.07))
            corbeille(m, p(3.612, 0.765), 1.118)
            tonneau(m, p(-3.228, 0.792))
        if type_ == "etable":
            charrette(m, p(5.334, 1.404), -0.796)
            tonneau(m, p(-6.332, 1.099))
        m.finir(mat)


def campagne(profil, mat, altitude):
    gx, gz, delta = profil["porte"]
    m = Lot("Porte_du_bois", (gx, altitude(gx, gz), gz), groupe="Paysage")
    for s in (-1, 1):
        p = s * delta * X
        m.obstacle(p + 2.037 * Y, (1.472, 4.13))
        m.fut(p - 0.129 * Y, p + 4.1 * Y, 1.48, 1.23, "e3ccb1", BLOC, n=8, angle=pi / 8)
        for h, r, teinte in [
            (0.21, 1.56, "b19982"),
            (0.693, 1.484, "c1aa8d"),
            (3.275, 1.372, NOYER),
            (3.926, 1.447, CHENE),
        ]:
            m.fut(p + (h - 0.145) * Y, p + h * Y, r, r, teinte, BLOC if h < 1 else BOIS, 8, angle=pi / 8)
        for j in range(8):
            u, _, v = rotation(tau * j / 8)
            m.bloc(p + u * 1.192 + 2.241 * Y, (0.14, 0.965, 0.252), OMBRE, axes=(u, Y, v))
            m.poutre(p + u * 1.157 + Y * 3.543, p + u * 1.766 + Y * 4.095, 0.149, CHEVRON)
            dir1, dir2 = rotation(tau * (j + 0.5) / 8)[0], rotation(tau * (j - 0.5) / 8)[0]
            m.face(
                [p + 2.03 * dir1 + 4.111 * Y, p + 2.03 * dir2 + 4.111 * Y, p + 6.5 * Y],
                "ffd8ba",
                TUILE,
                [(0, 1.4), (0.57, 1.4), (0.285, 0)],
            )
            m.poutre(p + 2.03 * dir1 + 4.111 * Y, p + 6.5 * Y, 0.131, "ae4733")
        m.fut(p + Y * 3.988, p + 4.123 * Y, 1.939, 2.032, CHEVRON, BOIS, 8, angle=pi / 8)
        m.fut(p + Y * 6.375, p + Y * 6.721, 0.123, 0.135, OR, LAITON, 8)
        m.boule(p + Y * 6.753, (0.143, 0.143, 0.143), OR, LAITON)
        lampe(m, p - X * s * 1.587 + Y * 2.39, 1.47)
        m.poutre(p - X * s * 1.04 + Y * 2.929, p - X * s * 1.677 + Y * 2.929, 0.071, FONTE)
        ligne = X * s * (17 - delta) + Z * 4
        m.poutre(p + 1.1 * Y, p + ligne + 1.1 * Y, 0.278, CHENE)
        m.poutre(p + 0.524 * Y, p + ligne + 0.524 * Y, 0.15, CHEVRON)
        for t in (0.31, 0.65, 1):
            m.bloc(p + ligne * t + 0.739 * Y, (0.327, 1.579, 0.327), CHEVRON, BOIS)
        m.obstacle(p + ligne * 0.5 + 0.649 * Y, (ligne.length, 1.348, 0.29), math.atan2(ligne.z, ligne.x))
    m.finir(mat)
    m = Lot("Enclos", groupe="Paysage")
    for ligne in profil["barrieres"]:
        for (x, z), (u, v) in zip(ligne, ligne[1:]):
            a = V((x, altitude(x, z), z))
            b = V((u, altitude(u, v), v))
            d = b - a
            n = math.ceil(d.length / 3.15)
            for i in range(n + 1):
                p = a + d * i / n
                m.bloc(p + Y * 0.687, (0.235, 1.47, 0.235), CHEVRON, BOIS)
                m.bloc(p + Y * 1.382, (0.261, 0.109, 0.263), BOIS_BLOND, BOIS)
            for h in (0.486, 1.099):
                m.poutre(a + Y * h, b + Y * h, 0.167, CHENE, BOIS, 0.114)
            m.obstacle((a + b) * 0.5 + Y * 0.62, (d.length + 0.178, 1.32, 0.195), math.atan2(d.z, d.x))
    for x, z in profil["meules"]:
        p = V((x, altitude(x, z), z))
        m.fut(p - 0.05 * Y, p + 1.189 * Y, 1.26, 1.059, "f3bc61", BOIS, 12, nuance=0.11)
        m.fut(p + 1.189 * Y, p + 1.935 * Y, 1.089, 0.518, "f4c769", BOIS, 12, nuance=0.11)
        m.fut(p + 1.935 * Y, p + 2.105 * Y, 0.518, 0.107, "ffd785", BOIS, 12)
        for h in (0.442, 1.034):
            r = 1.28 - 0.168 * h
            m.fut(p + Y * h, p + Y * (h + 0.042), r, r - 0.004, "8c5c37", n=12, cap=False)
        for i in range(21):
            u, _, v = rotation(i * tau / 21)
            m.panneau(p + u * 1.04 + 0.876 * Y, v * 0.624, Y * 1.758 - u * 0.419, "ffd293", BLE, 0.06, True)
        m.obstacle(p + 0.926 * Y, (1.18, 1.91))
    m.finir(mat)


def amenagements(profil, mat, sol):
    """Des points de repos ponctuels. Les accès restent libres."""
    rng = random.Random(305)
    for i, (x, z, a) in enumerate(
        [
            (-13.94, 8.98, 1.22),
            (-10.61, 12.891, 0.39),
            (12.07, 8.869, 0.32),
            (22.75, -58.72, -0.55),
            (52.67, 7.183, 0.11),
            (-36.27, -45.21, -0.37),
        ]
    ):
        m = Lot(f"Banc_{i}", (x, sol(x, z), z), a, "Mobilier")
        for j in (-1, 0, 1):
            m.bloc((0, 0.452, j * 0.167), (1.953, 0.086, 0.152), CHENE, BOIS)
        for j in (-1, 1):
            for k in (-1, 1):
                m.bloc((j * 0.77, 0.195, 0.181 * k), (0.138, 0.511, 0.12), NOYER, BOIS)
            m.poutre((j * 0.804, 0.36, 0.176), (j * 0.804, 1.017, 0.361), 0.101, CHEVRON)
            m.poutre((j * 0.804, 0.631, -0.247), (j * 0.804, 0.633, 0.31), 0.103, CHENE)
            m.bloc((j * 0.804, 0.561, -0.183), (0.087, 0.228, 0.088), NOYER, BOIS)
            m.fut((j * 0.754, 0.775, 0.208), (j * 0.754, 0.775, 0.183), 0.022, 0.025, OR, LAITON, 6)
        for j in (0, 1):
            m.bloc((0, 0.736 + 0.181 * j, 0.231 + 0.049 * j), (1.993, 0.157, 0.088), CHENE, BOIS)
        m.obstacle((0, 0.426, 0.04), (1.991, 0.945, 0.591))
        if i % 2 == 0:
            fleurs(m, (1.387, 0, 0.041), 0.987, rng)
        m.finir(mat)
    for i, (x, z, a) in enumerate(
        [(-4.12, -67.427, -0.4), (36.913, -84.77, 1.056), (9.145, -102.326, 0.907)]
    ):
        m = Lot(f"Recolte_{i}", (x, sol(x, z), z), a, "Verger")
        for j in range(2):
            corbeille(m, (0.917 * j, 0.004, 0.291 * j), rng.uniform(0.727, 0.988))
        for j in range(5):
            p = V((rng.uniform(-1.27, 1.41), 0.066, rng.uniform(0.722, 1.41)))
            m.boule(p, (0.076, 0.071, 0.074), rng.choice(["dd411b", "ef6233", "c6361c"]), FRUIT, 6, 4)
        m.finir(mat)
    # Petits massifs le long des bordures, sans ajout de nouveaux arbres au plan.
    for i, (x, z, a, n) in enumerate(
        [
            (7.637, 5.703, 0.121, 13),
            (-16.887, -11.67, 1.535, 12),
            (10.372, -16.418, 1.553, 8),
            (-13.32, 14.01, -0.074, 8),
            (21.932, 19.92, -0.071, 5),
            (-36.462, -18.938, -0.403, 9),
            (27.07, -17.28, -0.238, 6),
            (-16.11, -51.47, 0.257, 8),
            (3.903, 37.414, 1.567, 17),
            (53.331, -19.937, 0.393, 13),
            (-19.1, 42.277, 0.112, 17),
        ]
    ):
        m = Lot(f"Massif_{i}", (x, sol(x, z), z), a, "Jardins")
        for j in range(n):
            q = V((j * 0.431, 0.0, rng.uniform(-0.412, 0.412)))
            m.boule(
                q,
                (rng.uniform(0.279, 0.467), rng.uniform(0.145, 0.316), 0.33),
                rng.choice(["8eaf33", "92be48", "56883a", "83ae37"]),
                n=6,
                etages=3,
            )
            for k in range(3):
                u, y, v = rotation(rng.uniform(-pi, pi))
                d = q + u * 0.241 + 0.257 * y
                m.panneau(d, v * 0.732, y * 0.661 + u * 0.225, "e7fa91", BRANCHE, 0.061, True)
                m.panneau(
                    d + 0.076 * y,
                    u * 0.632,
                    y * rng.uniform(0.414, 0.746) + v * 0.189,
                    rng.choice([LIN, BLANC, "ff9783", "ffc299"]),
                    FLEUR,
                    0.086,
                    True,
                )
        m.finir(mat)
