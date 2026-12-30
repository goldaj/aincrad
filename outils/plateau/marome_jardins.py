"""La margelle, les jardins et les seuils du bourg. Détails propres à la promenade."""

from math import sin, cos, tau, hypot
from random import Random
from ensembles_blender import anneau
from maillage import (
    Y,
    rotation,
    melange,
    BOIS,
    GRÈS,
    BLOC,
    FER,
    LAITON,
    LAMPE,
    ÉMAIL,
    TUILE,
    LIMBE,
    PETALE,
    TERRE,
)
from cours_marome import passages


def _fleurs(o, p, u, n, r, teinte, nb=8):
    for j in range(nb):
        q = (
            p
            + u * r.uniform(-0.43, 0.43)
            + n * r.uniform(-0.105, 0.105)
            + Y * r.uniform(-0.012, 0.076)
        )
        port = (
            u * r.uniform(-0.059, 0.059)
            + n * r.uniform(0.01, 0.13)
            + Y * r.uniform(0.114, 0.242)
        )
        o.boule(
            q + port * 0.41,
            (0.096, 0.105, 0.112),
            r.choice(["587338", "708741", "335131", "546b36"]),
            LIMBE,
            5,
            3,
        )
        f = q + port
        o.boule(
            f,
            (0.075, 0.064, 0.071),
            melange(teinte, r.uniform(0.79, 1.22)),
            PETALE,
            6,
            3,
        )
        o.boule(
            f + Y * 0.041 + n * 0.027, (0.042, 0.029, 0.039), "ffcd51", PETALE, 5, 2
        )


def fenetre(o, centre, t, b, cle):
    r = Random(56512 + cle)
    m = centre - Y * 0.662 + b * 0.249
    teinte = r.choice(["d9775e", "95402a", "854628", "466567", "734933"])
    o.bloc(m, (1.23, 0.23, 0.413), teinte, TERRE, (t, Y, b))
    o.bloc(m + Y * 0.082, (1.291, 0.08, 0.473), melange(teinte, 1.35), TERRE, (t, Y, b))
    o.bloc(m + Y * 0.121, (1.15, 0.016, 0.323), "523529", TERRE, (t, Y, b))
    _fleurs(
        o,
        m + Y * 0.124,
        t,
        b,
        r,
        r.choice(["fff0bb", "bf2e3e", "fab929", "d9545c", "e5b3e4"]),
        10,
    )


def porte(o, m, t, b, i):
    a = (t, Y, b)
    r = Random(41522 + i)
    s = -1 if i % 2 else 1
    # Lanterne forgée, porte à encadrement de pierre et pattes de fixation.
    for j in [-1, 1]:
        for k in range(3 + i % 2):
            o.bloc(
                m + t * 0.902 * j + b * 0.061 + Y * (0.153 + 0.301 * k),
                (0.206, 0.294, 0.237),
                r.choice(["b28867", "cbac7a", "c49964"]),
                BLOC,
                a,
            )
    p = m + t * 1.034 * s + Y * 2.267
    o.poutre(p, p + b * 0.497, 0.05, "453632", FER)
    o.poutre(p - Y * 0.236, p + b * 0.344, 0.04, "41352e", FER)
    p += b * 0.387
    anneau(o, p - Y * 0.099, t, Y, 0.089, 0.015, "353037", FER, 10)
    p -= Y * 0.352
    o.fut(p - Y * 0.182, p + Y * 0.146, 0.114, 0.149, "ffe4a3", LAMPE, 6)
    o.fut(p + Y * 0.141, p + Y * 0.207, 0.19, 0.069, "5b4a39", FER, 6)
    o.fut(p - Y * 0.223, p - Y * 0.169, 0.069, 0.153, "564334", FER, 6)
    for k in [-1, 1]:
        o.poutre(
            p - Y * 0.188 + t * k * 0.099,
            p + Y * 0.137 + t * k * 0.146,
            0.018,
            "58422c",
            LAITON,
        )
    if i % 3 == 0:
        for j in range(3):
            o.bloc(
                m + b * (0.916 + 0.413 * j) - Y * 0.043,
                (1.35 + r.random() * 0.23, 0.111, 0.387),
                r.choice(["ba9a73", "ab906e", "ba946a"]),
                GRÈS,
                a,
            )


def _puits(g):
    r = Random(61537)
    o = g.lot("MaromePuits", "Marome")
    p = g.sol(2127.5, 2127.65)
    a = -0.66
    u, _, n = rotation(a)
    for j in range(4):
        rayon = 1.171 if j < 3 else 1.235
        for k in range(18):
            t = (k + j * 0.5) * tau / 18
            bord, _, axe = rotation(t)
            q = p + axe * rayon + Y * (0.094 + j * 0.254)
            largeur = 0.414 if j < 3 else 0.445
            o.bloc(
                q,
                (largeur, 0.247, 0.421 if j == 3 else 0.343),
                r.choice(["ab8564", "987456", "ba9c74", "a38769"])
                if j < 3
                else r.choice(["dfbc86", "deb784", "d1ac76"]),
                BLOC if j < 3 else GRÈS,
                (bord, Y, axe),
            )
    g.appuis.fut(p - Y * 0.086, p + Y * 0.98, 1.36, 1.413, "ffffff", n=18)
    o.fut(p + Y * 0.115, p + Y * 0.144, 1.12, 1.12, "305353", ÉMAIL, 26)
    for e in [0.268, 0.37, 0.764]:
        anneau(o, p + Y * 0.151, u, n, e, 0.007, "82b9aa", ÉMAIL, 27)
    for s in [-1, 1]:
        q = p + u * s * 1.592
        o.bloc(q + Y * 1.504, (0.228, 3.396, 0.228), "694535", BOIS, (u, Y, n))
        o.bloc(q + Y * 0.204, (0.361, 0.559, 0.371), "b09770", BLOC, (u, Y, n))
        for y in [0.571, 1.595, 2.045, 2.674]:
            o.bloc(q + Y * y, (0.247, 0.097, 0.247), "56453d", FER, (u, Y, n))
        g.corps(q + Y * 1.579, (0.286, 3.194, 0.286), a)
        o.bloc(q + Y * 2.714, (0.229, 0.177, 2.886), "8d5630", BOIS, (u, Y, n))
        for j in [-1, 1]:
            o.poutre(
                q + Y * 2.156, q + n * 0.867 * j + Y * 2.691, 0.133, "825033", BOIS
            )
            o.poutre(
                q + Y * 3.558, q + n * 1.432 * j + Y * 2.754, 0.154, "724532", BOIS
            )
        # Bacs fleuris de part et d'autre de la margelle.
        for j in [-1, 1]:
            c = q + n * j * 0.681
            o.fut(c - Y * 0.117, c + Y * 0.464, 0.228, 0.373, "984728", TERRE, 10)
            o.fut(c + Y * 0.395, c + Y * 0.512, 0.404, 0.421, "b66336", TERRE, 10)
            _fleurs(o, c + Y * 0.514, u, n * j, r, "e6ab41" if s == j else "e76978", 11)
            g.appuis.fut(c - Y * 0.09, c + Y * 0.54, 0.259, 0.419, "ffffff", n=9)
    for s in [-1, 1]:
        debut = p + Y * 3.681
        rive = p + n * 1.638 * s + Y * 2.695
        pente = (rive - debut).normalized()
        normal = (Y * 0.857 + n * 0.515 * s).normalized()
        o.bloc(
            (debut + rive) / 2 - normal * 0.103,
            (4.434, 0.156, (rive - debut).length),
            "583930",
            BOIS,
            (u * s, normal, pente),
        )
        g.appuis.bloc(
            (debut + rive) / 2 - normal * 0.032,
            (4.454, 0.194, (rive - debut).length),
            "ffffff",
            axes=(u * s, normal, pente),
        )
        for j in range(6):
            for k in range(13):
                q = debut.lerp(rive, (j + 0.46) / 6) + u * (k - 6) * 0.344
                o.bloc(
                    q + normal * 0.026,
                    (0.337, 0.098, 0.341),
                    r.choice(["33636b", "36626a", "346272", "2d585d", "43686d"]),
                    TUILE,
                    (u * s, normal, pente),
                )
    o.fut(
        p + Y * 3.696 - u * 2.311,
        p + Y * 3.696 + u * 2.311,
        0.121,
        0.121,
        "c99c5a",
        LAITON,
        9,
    )
    # Le faîtage relie les rives supérieures des deux pentes.
    g.appuis.bloc(p + Y * 3.707, (4.62, 0.218, 0.221), "ffffff", axes=(u, Y, n))
    m = p + Y * 1.946
    o.fut(m - u * 1.934, m + u * 1.967, 0.124, 0.124, "845338", BOIS, 12)
    for i in range(-9, 10):
        anneau(o, m + u * i * 0.045, n, Y, 0.138, 0.024, "dab579", BOIS, 12)
    o.poutre(m + u * 1.936, m + u * 1.936 - Y * 0.487, 0.096, "494347", FER)
    o.fut(
        m + u * 1.936 - Y * 0.487,
        m + u * 2.319 - Y * 0.487,
        0.048,
        0.048,
        "905834",
        BOIS,
        9,
    )
    o.fut(m + n * 0.141, p + n * 0.141 + Y * 0.136, 0.02, 0.021, "dcb876", BOIS, 6)
    q = p + n * 1.234 + Y * 0.98
    for j in range(13):
        t = tau * j / 13
        v, _, k = rotation(t)
        o.bloc(
            q + k * 0.179 + Y * 0.192, (0.082, 0.384, 0.037), "8e562d", BOIS, (v, Y, k)
        )
    for j in [0.072, 0.313]:
        anneau(o, q + Y * j, n, u, 0.199, 0.023, "444548", FER, 13)
    anneau(o, q + Y * 0.347, u, Y, 0.196, 0.016, "675344", FER, 17)
    o.fut(q + Y * 0.251, q + Y * 0.264, 0.172, 0.172, "44736c", ÉMAIL, 13)


def installer(g, maisons):
    _puits(g)
    distance = passages(g.carte)
    r = Random(601089)
    o = g.lot("MaromeJardins", "Marome")
    arbres = [(x, z) for k, x, z, *_ in g.carte.marome if k == "arbre"]
    poses = []
    for i, (_, x, z, w, d, a) in enumerate(maisons):
        u, _, n = rotation(a)
        p = g.sol(x, z)
        sens = 1 if (2121 - x) * n.x + (2121 - z) * n.z > 0 else -1
        u *= sens
        n *= sens
        f = p + n * d * 0.5
        for s in [-1, 1]:
            # Murets de jardin interrompus devant les accès. Les pierres
            # restent en retrait du gabarit d'une rue, même à son coude.
            est_clos = (i + s) % 3 == 1
            q = f + u * s * (w * 0.5 - 0.25)
            fin = 0
            for j in range(8 if est_clos else 5):
                m = q + n * (0.805 + j * 0.812)
                if (
                    distance(m.x, m.z) < 0.947
                    or any(hypot(m.x - x, m.z - z) < 1.342 for x, z in arbres)
                    or any((m - v).length < 1.46 for v in poses)
                    or any(
                        t != "arbre"
                        and max(
                            abs((m.x - bx) * cos(angle) + (m.z - bz) * sin(angle))
                            - bw * 0.5,
                            abs((m.z - bz) * cos(angle) - (m.x - bx) * sin(angle))
                            - bd * 0.5,
                        )
                        < 1.2
                        for t, bx, bz, bw, bd, angle in g.carte.marome
                        if bx != x
                    )
                ):
                    break
                fin = j + 1
                hauteur = 0.38 if est_clos else 0.64 + sin(j * 3.54) * 0.054
                col = r.choice(["947352", "9a7958", "ad8361", "cd9971"])
                o.bloc(
                    m + Y * (hauteur * 0.5 - 0.067),
                    (0.37, hauteur + 0.134, 0.819),
                    col,
                    BLOC,
                    (u, Y, n),
                )
                o.bloc(
                    m + Y * hauteur,
                    (0.421, 0.11, 0.804),
                    melange(col, 1.31),
                    GRÈS,
                    (u, Y, n),
                )
                if est_clos:
                    o.bloc(
                        m + Y * 0.712, (0.132, 0.92, 0.123), "654630", BOIS, (u, Y, n)
                    )
                    for y in [0.604, 1.044]:
                        o.bloc(
                            m + Y * y + u * 0.077 * s,
                            (0.065, 0.104, 0.83),
                            "945d35",
                            BOIS,
                            (u, Y, n),
                        )
                else:
                    for k in range(3):
                        v = (
                            m
                            + n * r.uniform(-0.34, 0.34)
                            + u * s * r.choice([-1, 1]) * r.uniform(0.246, 0.459)
                        )
                        g.poser(
                            r.choice(
                                [
                                    "HerbesFougeres",
                                    "HerbesFolles",
                                    "HerbesLupin1",
                                    "Herbes5",
                                ]
                            ),
                            v - Y * 0.03,
                            r.uniform(0, tau),
                            r.uniform(0.61, 1.184),
                        )
            if fin:
                m = q + n * (0.399 + 0.406 * fin)
                h = 1.09 if est_clos else 0.676
                g.corps(m + Y * (h * 0.5 - 0.089), (0.423, h + 0.176, 0.812 * fin), a)
                poses.extend([q + n * (0.805 + j * 0.812) for j in range(fin)])
                # Dans les angles les plus abrités, des tuteurs et des rangs
                # de feuilles alternent avec les petites réserves de bois.
                if fin >= 3:
                    for j in range(fin - 1):
                        m = q + n * (0.884 + j * 0.812) - u * s * 0.893
                        if distance(m.x, m.z) < 0.832 or any(
                            hypot(m.x - c, m.z - b) < 1.05 for c, b in arbres
                        ):
                            continue
                        if (i + s) % 4:
                            o.bloc(
                                m - Y * 0.01,
                                (0.836, 0.208, 0.795),
                                "64412b",
                                TERRE,
                                (u, Y, n),
                            )
                            for k in range(4):
                                y = (
                                    m
                                    + Y * 0.174
                                    + u * ((k % 2) * 0.392 - 0.192)
                                    + n * (0.371 * (k // 2) - 0.213)
                                )
                                e = r.uniform(0.101, 0.219)
                                o.boule(
                                    y,
                                    (e, e * 0.87, e),
                                    r.choice(["70813d", "6b8c47", "547352", "87913d"]),
                                    LIMBE,
                                    6,
                                    3,
                                )
                                o.boule(
                                    y + Y * e * 0.53,
                                    (e * 0.733, e * 0.565, e * 0.757),
                                    "9caa4a",
                                    LIMBE,
                                    5,
                                    3,
                                )
                            if j % 3 == 0:
                                o.fut(
                                    m + n * 0.29,
                                    m + n * 0.29 + Y * 1.17,
                                    0.029,
                                    0.021,
                                    "906233",
                                    BOIS,
                                    5,
                                )
                        else:
                            for l in range(3, 0, -1):
                                for k in range(l):
                                    y = (
                                        m
                                        + Y * (0.105 + (3 - l) * 0.189)
                                        + u * (k - (l - 1) * 0.5) * 0.212
                                    )
                                    o.fut(
                                        y - n * 0.391,
                                        y + n * 0.404,
                                        0.098,
                                        0.104,
                                        "644128",
                                        BOIS,
                                        8,
                                    )
                                    o.fut(
                                        y + n * 0.401,
                                        y + n * 0.417,
                                        0.079,
                                        0.081,
                                        "c08649",
                                        BOIS,
                                        8,
                                    )
                            g.corps(m + Y * 0.247, (0.627, 0.539, 0.801), a)
        for t in range(33):
            v = (
                p
                + u * r.uniform(-0.49, 0.49) * w
                + n * r.choice([1, -1]) * (d * 0.5 + r.uniform(0.167, 0.501))
            )
            if distance(v.x, v.z) > 0.343:
                g.poser(
                    r.choice(["HerbesRonces", "Herbes5", "Herbes4", "HerbesFolles"]),
                    v - Y * 0.035,
                    r.random() * tau,
                    r.uniform(0.36, 0.88),
                )
    # Les touffes et les ombres sous la couronne suivent le pied réel.
    for x, z in arbres:
        for i in range(16):
            a = r.random() * tau
            v = g.sol(
                x + cos(a) * r.uniform(0.35, 2.13),
                z + sin(a) * r.uniform(0.35, 2.13),
                -0.033,
            )
            if distance(v.x, v.z) < 0.55 or hypot(v.x - 2121, v.z - 2121) < 12:
                continue
            g.poser(
                r.choice(["HerbesFolles", "HerbesFougeres", "HerbesLupin0", "Herbes1"]),
                v,
                r.random() * tau,
                r.uniform(0.409, 1.31),
            )
