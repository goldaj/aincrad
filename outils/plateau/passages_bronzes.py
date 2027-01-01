"""Ferronnerie commune aux torchères, verres filés et émaux des trois passages."""

from math import sin, cos, pi, tau
from random import Random

from ensembles_blender import anneau, radial
from maillage import X, Y, Z, FER, LAITON, CUIVRE, ÉMAIL, FEU, LAMPE, FRUIT, melange

BRONZE = "b27b48"
OR = "e6be78"
NOIR = "40363c"
VERT = "457775"


def pan_cisele(o, bord, arete, vers, teinte, mat):
    """Relier le bord à l'arête une seule fois, sans fermer la demi-feuille.

    Un n-gone concave laisse le choix de la diagonale au triangulateur.
    Les deux versants peuvent alors décrire le même triangle central.
    La direction de la face visible fixe le sens de tous les pans.
    """
    for a, b in zip(bord, bord[1:]):
        if (b-a).cross(arete-a).dot(vers) < 0:
            a, b = b, a
        o.face([a,b,arete],teinte,mat)


def lentille(o, t, axe, r, teinte):
    o.fut(t - axe * 0.018, t + axe * 0.011, r * 1.23, r * 1.12, OR, LAITON, 10)
    o.fut(t + axe * 0.012, t + axe * 0.029, r, r * 0.75, teinte, ÉMAIL, 9)


def applique(o, torche):
    # Le dos du fer est engagé dans la maçonnerie, les attaches et les
    # têtes de clou restent en saillie. Une volute reprend le poids de la coupe.
    for z, b, h, p, c in [
        (0.044, 0.412, 0.95, 0.15, NOIR),
        (0.133, 0.351, 0.844, 0.062, BRONZE),
        (0.168, 0.295, 0.771, 0.055, "335354"),
    ]:
        o.taille_douce(Z * z, (b, h, p), c, FER if c == NOIR else CUIVRE, k=2, coupe=0.139)
    for s in (-1, 1):
        for i in (-1, 1):
            o.fut(
                X * 0.108 * s + Y * 0.297 * i + Z * 0.19,
                X * 0.108 * s + Y * 0.297 * i + Z * 0.216,
                0.023,
                0.017,
                OR,
                LAITON,
                6,
            )
        o.fut(Y * s * 0.377 + Z * 0.107, Y * s * 0.572 + Z * 0.101, 0.091, 0.012, OR, LAITON, 5)
    o.courbe(
        [-Y * 0.022 + Z * 0.09, -Y * 0.081 + Z * 0.24, -Y * 0.081 + Z * 0.472],
        [0.061, 0.051, 0.056],
        NOIR,
        FER,
        8,
    )
    o.courbe(
        [
            -Y * 0.32 + Z * 0.13,
            -Y * 0.218 + Z * 0.23,
            -Y * 0.14 + Z * 0.45,
            -Y * 0.196 + Z * 0.51,
            -Y * 0.251 + Z * 0.447,
            -Y * 0.203 + Z * 0.415,
        ],
        [0.04, 0.037, 0.036, 0.027, 0.022, 0.011],
        BRONZE,
        CUIVRE,
        6,
    )
    q = Z * 0.482
    # Empilement de bronzes et d'émail avec une gorge sombre.
    for a, b, w, e, t, m in [
        (-0.185, -0.09, 0.043, 0.115, OR, LAITON),
        (-0.097, -0.04, 0.121, 0.189, NOIR, FER),
        (-0.052, 0.009, 0.176, 0.238, VERT, ÉMAIL),
        (0.006, 0.038, 0.241, 0.253, OR, LAITON),
        (0.038, 0.075, 0.252, 0.263, NOIR, FER),
        (0.075, 0.101, 0.267, 0.265, BRONZE, CUIVRE),
    ]:
        o.fut(q + Y * a, q + Y * b, w, e, t, m, 16)
    for j in range(10):
        u = radial(j * tau / 10)
        o.courbe(
            [q + u * 0.097 - Y * 0.088, q + u * 0.182 - Y * 0.05, q + u * 0.252 + Y * 0.039],
            0.015,
            BRONZE,
            CUIVRE,
            4,
        )
        o.boule(q + u * 0.25 + Y * 0.053, (0.016, 0.016, 0.016), OR, LAITON, 5, 3)
    if torche:
        brasier(o, q)
        return
    # Verre teinté et sertissage. Une cage à deux fuseaux alternés
    # laisse voir les teintes plus chaudes du coeur.
    for a, b, w, e, c in [
        (0.099, 0.177, 0.167, 0.197, "8ecbcd"),
        (0.177, 0.402, 0.197, 0.191, "b6ece0"),
        (0.402, 0.539, 0.191, 0.132, "9be1e6"),
        (0.539, 0.564, 0.132, 0.095, "609faa"),
    ]:
        o.fut(q + Y * a, q + Y * b, w, e, c, FRUIT, 16, nuance=0.068)
    for h, e in ((0.176, 0.204), (0.409, 0.199), (0.527, 0.153)):
        anneau(o, q + Y * h, X, Z, e, 0.013, BRONZE, CUIVRE, 16)
    for i in range(6):
        u = radial(i * pi / 3)
        v = u.cross(Y)
        o.courbe(
            [
                q + u * 0.219 + Y * 0.093,
                q + u * 0.224 + Y * 0.285,
                q + u * 0.204 + Y * 0.422,
                q + u * 0.137 + Y * 0.551,
            ],
            [0.024, 0.017, 0.016, 0.022],
            NOIR,
            FER,
            5,
        )
        for s in (-1, 1):
            o.courbe(
                [
                    q + u * 0.213 + Y * 0.217,
                    q + u * 0.194 + v * 0.069 * s + Y * 0.32,
                    q + u * 0.201 + Y * 0.422,
                ],
                [0.009, 0.008, 0.01],
                OR,
                LAITON,
                4,
            )
        lentille(o, q + u * 0.218 + Y * 0.208, u, 0.027, "70d0d5")
    for a, b, w, e, c in [
        (0.532, 0.574, 0.158, 0.205, OR),
        (0.574, 0.689, 0.208, 0.072, VERT),
        (0.686, 0.725, 0.083, 0.061, OR),
    ]:
        o.fut(q + Y * a, q + Y * b, w, e, c, CUIVRE, 12)
    o.boule(q + Y * 0.738, (0.062, 0.081, 0.062), BRONZE, CUIVRE, 8)
    anneau(o, q + Y * 0.852, X, Y, 0.068, 0.014, OR, LAITON, 12)


def brasier(o, q):
    r = Random(139)
    o.fut(q + Y * 0.094, q + Y * 0.119, 0.248, 0.232, "632a19", FER, 12)
    for j in range(12):
        u = radial(j * tau / 12)
        p = q + u * 0.239 + Y * 0.065
        o.courbe([p, p + u * 0.024 + Y * 0.106, p + Y * 0.153], [0.018, 0.019, 0.008], BRONZE, CUIVRE, 4)
        o.boule(
            q + u * r.uniform(0.106, 0.182) + Y * 0.125,
            (0.05, 0.061, 0.04),
            r.choice(("f07322", "c13e14", "5c3c28")),
            ÉMAIL,
            6,
            3,
        )
    # Quatre étages de température dans chaque langue de feu. La base
    # reste solidaire de la grille même lorsque l'air anime les pointes.
    for j in range(10):
        u = radial(j * 2.4)
        base = q + u * (0.0 if not j else r.uniform(0.086, 0.181)) + Y * 0.114
        h = r.uniform(0.193, 0.531) if j else 0.682
        ep = r.uniform(0.045, 0.092) if j else 0.135
        penche = radial(j * 1.363)
        avant, c, f = [], "", 0.0
        for i, (y, w, teinte) in enumerate(
            (
                (0.0, 0.61, "c44612"),
                (0.18, 1.08, "ff9d36"),
                (0.43, 0.75, "ffb74c"),
                (0.76, 0.379, "fa6911"),
                (1.0, 0.026, "b82b08"),
            )
        ):
            p = base + Y * (y * h) + penche * (sin(y * 4.0) * 0.044) + u * (y * 0.027)
            points = [p + radial(k * pi / 3) * w * ep for k in range(6)]
            if i:
                for k in range(6):
                    o.face(
                        [avant[k - 1], points[k - 1], points[k], avant[k]],
                        mat=FEU,
                        tons=[c, teinte, teinte, c],
                        vent=[f, y, y, f],
                    )
            avant, c, f = points, teinte, y
    for j in range(7):
        a = q + Y * r.uniform(0.274, 0.854) + radial(1.7 * j) * r.uniform(0.046, 0.247)
        o.face([a - X * 0.011, a + Y * 0.041, a + Z * 0.015], melange("ff9f3b", 0.76), FEU, vent=1.0)


def rose(o, tour):
    """Marqueterie minérale. Les joints en creux découpent les couleurs,
    les pans d'une étoile ou des pétales reçoivent la lumière séparément."""
    r = Random(3145 + tour)
    fond = "24394c" if tour else "294b45"
    emailles = ("436490", "3f7385", "586d9e", "234a71") if tour else ("308775", "3b777c", "6ea68a", "438889")
    o.fut(-Y * 0.091, Y * 0.009, 1.021, 1.0, fond, ÉMAIL, 64)

    def cercle(v):
        return X * cos(v) + Z * sin(v)

    def bande(r1, r2, z, ton, mat, n):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            u, v = cercle(a), cercle(b)
            o.face([u * r1 + Y * z, v * r1 + Y * z, v * r2 + Y * z, u * r2 + Y * z], ton, mat)

    for i, (r1, r2) in enumerate(((0.229, 0.521), (0.528, 0.808), (0.849, 0.947))):
        n = (24, 48, 72)[i]
        for j in range(n):
            a, b = (j + i * 0.39) * tau / n, (j + i * 0.39 + 0.947) * tau / n
            u, v = cercle(a), cercle(b)
            ton = r.choice(emailles) if i < 2 or j % 3 else ("acc3bd" if tour else "b5ba8e")
            if i < 2:
                ton = melange(ton, r.uniform(0.36, 0.54))
            o.face(
                [u * r1 + Y * 0.012, v * r1 + Y * 0.012, v * r2 + Y * 0.012, u * r2 + Y * 0.012], ton, ÉMAIL
            )
    for rad, ep in (
        (0.987, 0.016),
        (0.963, 0.006),
        (0.846, 0.007),
        (0.807, 0.007),
        (0.222, 0.008),
        (0.185, 0.004),
    ):
        anneau(o, Y * 0.015, X, Z, rad, ep, OR if tour else "cca467", LAITON, 64)
    bande(0.128, 0.182, 0.017, "537685" if tour else "478773", ÉMAIL, 32)
    n = 16 if tour else 12
    for i in range(n):
        a = tau * i / n
        u, w = cercle(a), cercle(a + pi / 2)
        long = i % 4 == 0 if tour else i % 2 == 0
        h = (0.793 if long else 0.55) if tour else (0.77 if long else 0.648)
        # Chaque branche possède une nervure, une tranche rehaussée et une
        # pastille de verre. Les deux décors ont un vocabulaire différent.
        centre = u * 0.203 + Y * 0.025
        haut = u * h + Y * 0.021
        milieu = u * 0.376 + Y * 0.035
        e = 0.094 if not tour else (0.072 if long else 0.049)
        for s in (-1, 1):
            t = u * 0.372 + w * e * s + Y * 0.02
            c = (OR if long else "c5dddc") if s > 0 else ("ac703e" if long else "4e959d")
            if tour:
                pan_cisele(o, [centre, t, haut], milieu, Y, c, LAITON if long else ÉMAIL)
                o.poutre(t, haut, 0.009, "f8d58e", LAITON)
            else:
                p = u * (h * 0.77) + w * e * 1.14 * s + Y * 0.024
                pan_cisele(o, [centre, t, p, haut], milieu, Y, c, ÉMAIL)
                o.poutre(t, p, 0.013, BRONZE, LAITON)
                o.poutre(p, haut, 0.013, OR, LAITON)
        if not long:
            o.fut(u * 0.709 + Y * 0.016, u * 0.709 + Y * 0.037, 0.035, 0.025, OR, LAITON, 8)
            o.fut(u * 0.709 + Y * 0.036, u * 0.709 + Y * 0.045, 0.022, 0.015, "97e4d4", ÉMAIL, 8)
        m = u * 0.891 + Y * 0.021
        o.face([m - u * 0.042, m + w * 0.037, m + u * 0.042, m - w * 0.037], "d8b274", LAITON)
    if tour:
        for i in range(60):
            u = cercle(tau * i / 60)
            o.poutre(
                u * (0.769 if i % 5 == 0 else 0.798) + Y * 0.016, u * 0.849 + Y * 0.016, 0.008, OR, LAITON
            )
    o.fut(Y * 0.008, Y * 0.042, 0.132, 0.113, OR, LAITON, 24)
    o.fut(Y * 0.042, Y * 0.069, 0.104, 0.073, "5ebbc2" if tour else "66b498", ÉMAIL, 16)
    o.fut(Y * 0.069, Y * 0.072, 0.062, 0.059, "c5ebce", LAMPE, 16)
