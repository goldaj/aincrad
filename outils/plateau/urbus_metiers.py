"""Vie des façades et du marché avant l'ouverture de la ville habitée.

Motifs originaux de la promenade, indépendants du cheminement et des maisons.
Les marchandises et outils sont fixés au mobilier des six auvents démontables.
"""

from math import cos, sin, pi, tau
from ensembles_blender import anneau, radial
from maillage import (
    X,
    Y,
    Z,
    BOIS,
    LAITON,
    ÉMAIL,
    FER,
    CUIVRE,
    ÉTOFFE,
    TERRE,
    LAMPE,
    melange,
)

OR = "dfa953"
SOMBRE = "574537"


def _balance(o):
    """Petit fléau à deux plateaux suspendu au coin de l'étal rouge."""
    q = Y * 2.174 + Z * 1.466 + X * 1.083
    o.poutre(q + Y * 0.441, q, 0.043, SOMBRE, FER)
    o.poutre(
        q - X * 0.461 - Y * 0.018, q + X * 0.461 + Y * 0.018, 0.053, "a06a34", LAITON
    )
    o.boule(q, (0.081, 0.078, 0.073), OR, LAITON, 8, 4)
    for s in (-1, 1):
        p = q + X * 0.419 * s + Y * 0.017 * s
        b = p - Y * 0.537
        anneau(o, p, X, Y, 0.063, 0.013, "966138", LAITON, 10)
        for k in range(3):
            u = radial(k * tau / 3)
            o.fut(p - Y * 0.048, b + u * 0.247, 0.007, 0.008, OR, LAITON, 5)
        o.fut(b - Y * 0.094, b, 0.106, 0.266, "9c6038", CUIVRE, 14)
        o.fut(b, b + Y * 0.009, 0.268, 0.268, OR, LAITON, 14)
        if s == 1:
            for k in range(3):
                t = b + radial(k * tau / 3) * 0.131
                o.boule(
                    t + Y * 0.084,
                    (0.094, 0.088, 0.085),
                    ("e37936", "a53234", "c8a83d")[k],
                    TERRE,
                    8,
                    5,
                )


def _rotin(o, t, h, r):
    """Panier évasé à double anse. La natte intérieure se referme sur le fond."""
    o.fut(t, t + Y * h * 0.99, r * 0.737, r * 0.989, "8e5c37", BOIS, 14, cap=False)
    o.fut(t, t + Y * 0.027, r * 0.743, r * 0.732, "ac7044", BOIS, 14)
    for j in range(8):
        v = j / 7
        anneau(
            o,
            t + Y * (0.022 + (h - 0.024) * v),
            X,
            Z,
            r * (0.756 + 0.247 * v),
            0.022 if j != 7 else 0.034,
            "b97b42" if j % 2 else "dda95b",
            BOIS,
            14,
        )
    for j in range(12):
        n = radial(tau * j / 12)
        o.poutre(t + n * r * 0.761, t + n * r * 1.023 + Y * h, 0.032, "7e5632", BOIS)
    for s in (-1, 1):
        a = t + Y * h + X * r * s * 0.92
        anneau(o, a, Z, Y, 0.121, 0.023, "b78753", BOIS, 12, 0, pi)


def _comptoir(g):
    for i, couleur in enumerate(("ad4934", "2a756f", "cc8434")):
        o = g.modeles["Marche" + str(i)]
        for s in (-1, 1):
            t = X * (s * 3.411) + Z * 1.51
            for j in range(3):
                b = t + Y * (1.067 + j * 0.261)
                o.fut(b - Y * 0.037, b + Y * 0.037, 0.144, 0.146, "a1794b", CUIVRE, 8)
            # Paniers à l'abri des auvents, sur le côté du comptoir.
            q = X * (3.073 * s) + Z * 1.319 + Y * 0.009
            _rotin(o, q, 0.397, 0.287)
            for k in range(7):
                b = q + (radial(k * tau / 6) * 0.158 if k else Y * 0.091) + Y * 0.357
                ton = (
                    ("bf352c", "e49131"),
                    ("67904d", "8aaf48"),
                    ("b98748", "d8a958"),
                )[i][k % 2]
                o.boule(b, (0.087, 0.092, 0.081), ton, TERRE, 7, 4)
                if i == 0:
                    o.fut(b, b + Y * 0.138, 0.012, 0.007, "5c642e", BOIS, 4)
                if i == 1:
                    o.fut(
                        b,
                        b + Y * (0.247 + 0.034 * k) + radial(k * 2.4) * 0.073,
                        0.022,
                        0.066,
                        "849f49",
                        TERRE,
                        6,
                    )
            # Le bord du tapis est retenu par des ferrures, au-dessus des tiroirs.
            for j in range(6):
                a = t + Y * (0.44 + j * 0.086) - X * 0.086 * s
                o.bloc(a, (0.144, 0.035, 0.206), couleur, ÉTOFFE)
        for j in range(3):
            a = X * (j - 1) * 2.12 + Z * 0.944
            o.bloc(a + Y * 0.069, (1.979, 0.107, 0.116), "805838", BOIS)
            for k in (-1, 1):
                q = a + X * 0.429 * k + Y * 0.514 + Z * 0.059
                o.bloc(q, (0.119, 0.223, 0.053), SOMBRE, FER)
                anneau(o, q - Y * 0.044 + Z * 0.034, X, Y, 0.083, 0.012, OR, LAITON, 10)
        if i == 0:
            _balance(o)
        # Cordage du faîte et passementerie sur les deux retombées.
        for k in (-1, 1):
            p = X * k * 3.774 + Y * 2.43 + Z * 1.974
            o.courbe(
                [
                    p,
                    p - X * k * 0.114 - Y * 0.246,
                    p - X * k * 0.24 - Y * 0.314,
                    p - X * k * 0.312 - Y * 0.57,
                ],
                0.016,
                "dfb973",
                ÉTOFFE,
                5,
            )
            t = p - X * k * 0.312 - Y * 0.57
            o.fut(t - Y * 0.174, t, 0.083, 0.035, couleur, ÉTOFFE, 8)
            o.boule(t, (0.049, 0.057, 0.048), OR, LAITON, 7, 4)


def _patisserie(o):
    # Le ruban borde le comptoir sous les gâteaux. Cinq petites bornes
    # marquent l'emplacement des plateaux quand la boutique est repliée.
    t = X * 6.092
    for j in range(-2, 3):
        q = t + Z * (j * 1.625)
        o.bloc(q + Y * 0.564, (0.084, 1.116, 0.098), "724531", BOIS)
        for h in (0.171, 0.984):
            o.bloc(q + Y * h, (0.143, 0.127, 0.168), "d19b54", LAITON)
    o.bloc(t + Y * 1.042, (0.086, 0.072, 6.792), "ac4341", ÉMAIL)
    for j in range(4):
        q = t + Z * ((j - 1.5) * 1.625)
        for k in range(3):
            p = q + Z * ((k - 1) * 0.233) + Y * 0.583
            p -= X * 0.039
            o.fut(p - X * 0.058, p + X * 0.019, 0.114, 0.11, "e1ac5f", LAITON, 10)
            o.fut(p + X * 0.011, p + X * 0.039, 0.075, 0.069, "813944", ÉMAIL, 10)
        for s in (-1, 1):
            p = q + Z * s * 0.533 - X * 0.04
            o.courbe(
                [
                    p + Y * 0.343,
                    p + Y * 0.537 + Z * 0.149 * s,
                    p + Y * 0.728,
                    p + Y * 0.695 - Z * s * 0.117,
                ],
                0.019,
                OR,
                LAITON,
                6,
            )
    for k in (-1, 1):
        p = X * 5.766 + Z * 3.491 * k + Y * 2.682
        o.fut(p, p - Y * 0.222, 0.017, 0.017, OR, LAITON, 6)
        o.fut(p - Y * 0.211, p - Y * 0.326, 0.063, 0.186, "a34e43", ÉMAIL, 8)
        o.fut(p - Y * 0.326, p - Y * 0.62, 0.147, 0.11, "f9d496", LAMPE, 8)
        for j in range(4):
            u = radial(j * pi / 2) * 0.154
            o.poutre(p - Y * 0.319 + u, p - Y * 0.623 + u * 0.77, 0.021, SOMBRE, FER)
        o.fut(p - Y * 0.613, p - Y * 0.736, 0.142, 0.036, OR, CUIVRE, 8)


def _auberge(o):
    # Au-dessus du pas de porte, un fronton de cuivre et une feuille d'émail
    # à chaque bout du lambrequin. Le croissant se lit dans les deux sens.
    for s in (-1, 1):
        q = Z * 4.211 + X * 0.853 * s
        o.poutre(q + Y * 0.238, q + Y * 2.284, 0.131, "694535", BOIS)
        for h in (0.32, 2.184):
            o.taille_douce(
                q + Y * h, (0.217, 0.158, 0.197), OR, LAITON, k=0, coupe=0.034
            )
        t = X * s * 2.613 + Y * 2.478 + Z * 5.123
        o.poutre(t, t - Y * 0.879, 0.023, OR, LAITON)
        o.boule(t - Y * 0.981, (0.047, 0.113, 0.048), OR, LAITON, 8, 4)
        o.courbe(
            [
                t,
                t - X * 0.098 * s - Y * 0.23,
                t + X * 0.057 * s - Y * 0.515,
                t - Y * 0.919,
            ],
            0.016,
            "385875",
            ÉTOFFE,
            5,
        )
    for j in range(15):
        p = X * (j - 7) * 0.424 + Y * 2.3 + Z * 5.108
        o.boule(
            p,
            (0.211, 0.113, 0.052),
            "37678c" if (j - 7) % 2 else "ffda9d",
            ÉTOFFE,
            8,
            4,
        )
        o.fut(p + Z * 0.031, p + Z * 0.063, 0.038, 0.023, OR, LAITON, 7)
    # Deux épis de part et d'autre d'une gerbe au milieu du battant.
    t = Y * 1.315 + Z * 4.263
    for s in (-1, 0, 1):
        a = t + Y * (0.381 if not s else 0.276) + X * s * 0.248
        o.fut(t, a, 0.014, 0.009, OR, LAITON, 6)
        for k in range(3):
            q = t.lerp(a, 0.56 + 0.187 * k)
            for cote in (-1, 1):
                b = q + X * cote * 0.069 + Y * 0.078
                o.fut(q, b, 0.028, 0.001, OR, LAITON, 6)
    o.fut(t - Z * 0.019, t + Z * 0.032, 0.054, 0.041, "cb8f37", LAITON, 9)
    # Protection de la poignée en forme de coquille.
    anneau(
        o, Z * 4.328 + X * 0.381 + Y * 1.07, X, Y, 0.158, 0.023, "be863c", CUIVRE, 16
    )


def _voile(o, teinte):
    for j in range(6):
        x1, x2 = (j - 3) * 0.293, (j - 2) * 0.293
        a = X * x1
        b = X * x2
        for k in range(10):

            def point(p, rang):
                f = rang * 0.1
                ondulation = (0.137 * sin(p.x * 4.33 + f * 3.81) + 0.216 * f) * f
                return p - Y * f * (3.94 - 0.64 * abs(p.x)) + Z * ondulation

            teinte_bord = "ebb861" if j in (0, 5) else teinte
            ton = "f5d992" if k in (1, 8) else teinte_bord
            if (j in (2, 3) and k in (3, 6)) or (j in (1, 4) and k in (4, 5)):
                ton = "ffe0a2"
            o.face(
                [point(a, k), point(a, k + 1), point(b, k + 1), point(b, k)],
                melange(ton, 1.0 + 0.13 * cos(k * 0.73 + j)),
                ÉTOFFE,
            )
    o.fut(-X * 1.154, X * 1.154, 0.071, 0.071, "7b5334", BOIS, 8)
    for s in (-1, 1):
        p = X * 1.069 * s
        o.boule(p, (0.118, 0.128, 0.127), OR, LAITON, 7, 4)
        o.poutre(p, p - Z * 4.18, 0.098, "745539", FER)
        o.poutre(p, p - Z * 4.138 - Y * 1.774, 0.074, "986d43", CUIVRE)


def installer(g):
    _comptoir(g)
    _patisserie(g.modeles["Echoppe1"])
    _auberge(g.modeles["Echoppe3"])
    for i, col in enumerate(("267874", "ab3e29", "ba752b", "395a87")):
        o = g.modele("Drap" + str(i))
        _voile(o, col)
        a = i * pi / 2
        u = radial(a)
        v = radial(a - pi / 2)
        for s in (-1, 1):
            for face in (-1, 1):
                q = (
                    Y * (16.82 if i == 1 else 19.82)
                    + u * (148 + face * (7.54 if face > 0 else 4.86))
                    + v * s * 7.474
                )
                g.poser("Drap" + str(i), q, a - face * pi / 2)
