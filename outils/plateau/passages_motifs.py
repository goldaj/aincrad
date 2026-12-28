"""Pierres, mousses, appareillage et luminaires originaux des trois galeries."""

from math import cos, sin, tau, pi
from random import Random

from ensembles_blender import anneau, limbe, radial
from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    rotation,
    melange,
    FER,
    CUIVRE,
    GRÈS,
    LAITON,
    LAMPE,
    TERRE,
    ÉMAIL,
    ARDOISE,
    ROC,
    SILEX,
    MOUSSE,
    PLEIN,
    FEU,
    LIMBE,
)


def profils(o, profils, n, ton, r, mat=ROC, sommet=True):
    """Concrétions lobées. Les nervures suivent la forme jusqu'à la pointe."""
    contours = []
    a = r.random() * tau
    lobes = [r.uniform(0.82, 1.14) for _ in range(n)]
    for j, (p, rayon) in enumerate(profils):
        contour = [
            p + radial(i * tau / n + a) * rayon * k * r.uniform(0.94, 1.06) for i, k in enumerate(lobes)
        ]
        if j:
            for i in range(n):
                t = (1.0 + 0.117 * sin(i * 7.0 + a)) * 0.82 + j * 0.047
                o.face(
                    [contours[-1][i - 1], contour[i - 1], contour[i], contours[-1][i]],
                    melange(ton, t * r.uniform(0.9, 1.1)),
                    mat,
                )
        contours.append(contour)
    o.face(contours[0], ton, mat)
    if sommet:
        o.face(contours[-1][::-1], melange(ton, 1.24), mat)


def calcaire(o, r, pend, teinte):
    d = -Y if pend else Y
    for j in range(4):
        p = Y * 0.0 if not j else radial(2.4 * j) * 0.68
        a = radial(r.random() * tau)
        h = 1.0 if not j else r.uniform(0.22, 0.69)
        k = 1.0 if not j else r.uniform(0.25, 0.43)
        courbe = [
            (-0.12, 1.18),
            (0.135, 0.82),
            (0.31, 0.67),
            (0.39, 0.651),
            (0.44, 0.476),
            (0.624, 0.367),
            (0.725, 0.322),
            (0.846, 0.173),
            (0.934, 0.153),
            (1.0, 0.04),
        ]
        if pend:
            courbe = [(-0.19, 1.1), (0.26, 0.65), (0.27, 0.58), (0.6, 0.336), (0.81, 0.125), (1.0, 0.022)]
        profils(
            o,
            [(p + d * (h * y) + a * (y * k * 0.22), b * k) for y, b in courbe],
            11 if not j else 7,
            melange(teinte, 0.82 + j * 0.066),
            r,
            SILEX,
        )
        if not j:
            for i in range(4):
                u = radial(i * 1.52)
                o.courbe(
                    [p + d * (y * h) + a * (y * k * 0.22) + u * (b * k * 0.994) for y, b in courbe[:-1]],
                    [0.078 * (1.0 - 0.75 * y) for y, _ in courbe[:-1]],
                    "d5bf98",
                    SILEX,
                    5,
                )


def calcite(o, r):
    for i in range(13):
        a = i * 2.4
        t = r.uniform(0.46, 0.93)
        q = radial(a) * t * 0.26
        n = radial(a) * t * 0.29 + Y * r.uniform(0.23, 0.72)
        b = r.uniform(0.041, 0.114)
        o.fut(q - Y * 0.09, q + n, b * 0.83, b, "56abba", ÉMAIL, n=5)
        o.fut(q + n, q + n * 1.24, b, 0.005, "96ecff", LAMPE, n=5)
        o.fut(q + n * 0.8, q + n * 0.85, b * 1.01, b * 1.02, "90bacc", ÉMAIL, n=5)
    o.boule(Y * 0.03, (0.38, 0.17, 0.367), "778d82", ROC)


def fougere(o, r, roux):
    for j in range(9):
        a = 2.4 * j
        direction = radial(a)
        flanc = radial(a + pi / 2)
        h = r.uniform(0.53, 1.1)
        longueur = r.uniform(0.48, 0.89)

        def axe(k):
            return direction * (longueur * k) + Y * (h * k * (2.0 - 1.64 * k) - 0.072)

        o.courbe([axe(i / 6) for i in range(7)], 0.009, "ac9848" if roux else "6b9448", LIMBE, 4)
        teinte = r.choice(["c68a41", "b15734", "d9a14a"] if roux else ["609657", "7bb94e", "49925d"])
        for i in range(6):
            k = 0.215 + i * 0.123
            base = axe(k)
            for s in (-1, 1):
                u = flanc * s * (0.071 + 0.142 * sin(k * pi))
                v = axe(k + 0.12) - base
                limbe(
                    o,
                    [base, base + u * 0.48 - v * 0.12, base + u + v * 0.74, base + v * 0.554 + u * 0.492],
                    melange(teinte, 0.72 + k * 0.67),
                    LIMBE,
                )


def mycenes(o, r):
    o.boule(Y * 0.032, (0.638, 0.17, 0.452), "637348", MOUSSE)
    for i in range(9):
        q = radial(2.41 * i) * r.uniform(0.07, 0.55)
        a = q + Y * r.uniform(0.17, 0.55) + q * 0.32
        rayon = r.uniform(0.055, 0.166)
        o.courbe([q, a * 0.61 + q * 0.5, a], [0.028, 0.02, 0.018], "e9cda6", SILEX, 5)
        couleur = r.choice(["de8f43", "dd6140", "f0b857"])
        o.fut(a, a + Y * rayon * 0.53, rayon, rayon * 0.52, couleur, TERRE, n=8)
        o.boule(a + Y * 0.53 * rayon, (0.55 * rayon, 0.16 * rayon, 0.55 * rayon), couleur, TERRE)
        o.fut(a - Y * 0.014, a, rayon * 0.92, rayon, "ffcf86", LAMPE, n=8)


def gravats(o, r, pierre):
    for i in range(13):
        q = radial(i * 2.412) * r.uniform(0.135, 0.874)
        k = r.uniform(0.052, 0.198) * (1.0 if i else 1.9)
        t = melange(
            r.choice(["637375", "b4b1a3", "647c81"] if pierre else ["928271", "ad9983", "7e7b73"]),
            r.uniform(0.9, 1.14),
        )
        if pierre:
            o.taille_douce(
                q + Y * 0.36 * k,
                (k * 2.31, k * 1.19, k * 1.72),
                t,
                GRÈS,
                rotation(r.random() * tau),
                coupe=k * 0.13,
            )
        else:
            o.boule(q + Y * 0.15 * k, (k, k * 0.63, k * 0.88), t, ROC, n=5, etages=3)


def lanterne(o, torche):
    # Brasero mural posé sur un jambage. L'axe Z sort du mur.
    o.taille_douce(Z * 0.073, (0.34, 0.83, 0.174), "40485d", FER, coupe=0.07)
    q = Z * 0.376 - Y * 0.084
    o.poutre(-Y * 0.29, q, 0.093, "88684d", CUIVRE)
    o.fut(q - Y * 0.15, q, 0.079, 0.26, "5f4e3b", FER, 10)
    o.fut(q, q + Y * 0.068, 0.269, 0.253, "d09d52", LAITON, 10)
    if torche:
        for i in range(6):
            a = radial(i * 2.4) * 0.123 if i else X * 0.0
            p = a + q
            o.courbe(
                [p, p + Y * 0.213, p + Y * (0.423 if i else 0.715) + a * 0.88 + X * 0.041],
                [0.094, 0.083, 0.002],
                "ff9d49" if i else "fff3b1",
                FEU,
                6,
            )
    else:
        o.boule(q + Y * 0.285, (0.206, 0.321, 0.206), "93ecff", LAMPE, 9, 5)
        for i in range(6):
            d = radial(i * pi / 3)
            o.courbe(
                [q + d * 0.157, q + d * 0.254 + Y * 0.302, q + Y * 0.655],
                [0.028, 0.029, 0.017],
                "e8c477",
                LAITON,
                5,
            )
        o.fut(q + Y * 0.603, q + Y * 0.776, 0.108, 0.012, "b27a4b", CUIVRE, 8)
    for y in (-0.34, 0.34):
        o.boule(Y * y + Z * 0.16, (0.048, 0.048, 0.045), "d7bb72", LAITON)


def borne(o):
    o.taille_douce(Y * 0.11, (0.56, 0.26, 0.56), "504954", GRÈS, coupe=0.071)
    o.fut(Y * 0.24, Y * 0.98, 0.211, 0.157, "747981", GRÈS, 8)
    for y in (0.29, 0.91, 1.38):
        o.fut(Y * y, Y * (y + 0.075), 0.24, 0.232, "d7ad69", LAITON, 8)
    o.fut(Y * 0.966, Y * 1.39, 0.169, 0.169, "ffd790", LAMPE, 8)
    for i in range(4):
        d = radial(i * pi / 2) * 0.185
        o.fut(d + Y * 0.949, d + Y * 1.41, 0.03, 0.025, "604c44", CUIVRE, 5)
    o.fut(Y * 1.44, Y * 1.67, 0.31, 0.027, "69887e", CUIVRE, 8)
    o.boule(Y * 1.68, (0.06, 0.08, 0.06), "edbf72", LAITON)


def pilier(o, casse, tour):
    pierre = "b9c9d2" if tour else "83a49e"
    mat = "718697" if tour else "5c7779"
    for h, rayon, haut, t in (
        (-0.17, 0.899, 0.47, mat),
        (0.3, 0.769, 0.147, pierre),
        (0.447, 0.631, 0.25, mat),
    ):
        o.taille_douce(Y * (h + 0.5 * haut), (rayon * 2, haut, rayon * 2), t, GRÈS, coupe=0.117)
    o.fut(Y * 0.63, Y * 0.911, 0.735, 0.568, pierre, GRÈS, 12)
    if casse:
        r = Random(534)
        pos = [radial(i * pi / 6) * 0.573 for i in range(12)]
        sommet = [p + Y * (1.97 + 0.925 * p.z + r.uniform(-0.272, 0.261)) for p in pos]
        for i in range(12):
            o.face([pos[i - 1] + Y * 0.86, sommet[i - 1], sommet[i], pos[i] + Y * 0.86], pierre, GRÈS)
            o.face([sommet[i], sommet[i - 1], Y * 1.72], "93b5ac", ROC)
        return
    o.fut(Y * 0.873, Y * 4.227, 0.557, 0.494, pierre, GRÈS, 12)
    for i in range(8):
        v = radial(i * pi / 4)
        o.fut(
            v * 0.537 + Y * 0.919, v * 0.48 + Y * 4.169, 0.077, 0.058, "90a4ae" if tour else "78948a", GRÈS, 6
        )
    for y, t in ((0.766, "bd9656"), (1.113, mat), (3.921, mat), (4.108, "c3a472")):
        o.fut(Y * y, Y * (y + 0.107), 0.649, 0.631, t, LAITON if t != mat else ARDOISE, 12)
    o.fut(Y * 4.176, Y * 4.65, 0.589, 0.88, mat, GRÈS, 12)
    for i in range(8):
        v = radial(i * pi / 4)
        o.fut(v * 0.56 + Y * 4.25, v * 0.819 + Y * 4.617, 0.097, 0.171, pierre, GRÈS, 6)
    o.taille_douce(Y * 4.81, (1.89, 0.38, 1.89), pierre, GRÈS, coupe=0.169)


def rosace(o, tour):
    orfin = "dcb574" if tour else "c59e65"
    fond = "385b76" if tour else "2c6e71"
    o.fut(Y * -0.043, Y * 0.011, 1.0, 1.0, fond, ÉMAIL, 40)
    for r, e in ((0.989, 0.018), (0.888, 0.011), (0.319, 0.021), (0.159, 0.019)):
        anneau(o, Y * 0.019, X, Z, r, e, orfin, LAITON, 40)
    for i in range(12):
        a = i * tau / 12
        u, w = radial(a), radial(a + pi / 2)
        q = Y * 0.024
        longueur = 0.855 if i % 3 == 0 else 0.652
        o.face(
            [q + u * 0.247, q + u * 0.5 + w * 0.093, q + u * longueur, q + u * 0.5 - w * 0.093],
            "8bd3d9" if tour else "a4cbb6",
            ÉMAIL,
        )
        o.face(
            [q + Y * 0.002 + u * 0.246, q + Y * 0.002 + u * 0.5 + w * 0.093, q + Y * 0.002 + u * longueur],
            orfin,
            LAITON,
        )
        if i % 3:
            o.boule(q + u * 0.761, (0.038, 0.017, 0.038), "81cbdb", LAMPE if tour else ÉMAIL, 6)
    o.boule(Y * 0.027, (0.123, 0.042, 0.123), "a0ecf7" if tour else "c7dcc2", LAMPE if tour else ÉMAIL, 12)


def arcade(o, r, tour):
    """Arc surbaissé de 5,2 m. Des claveaux à joints rayonnants."""
    pierre = "afc1cb" if tour else "9fbab0"
    ombre = "546b85" if tour else "617b79"
    ton = "d4a263" if tour else "a7a994"
    for s in (-1, 1):
        p = X * 2.28 * s
        for y, w, h, t in [
            (0.156, 0.723, 0.44, ombre),
            (0.415, 0.661, 0.128, pierre),
            (1.392, 0.502, 1.83, pierre),
            (2.31, 0.733, 0.119, ton),
            (2.494, 0.863, 0.271, ombre),
        ]:
            o.taille_douce(p + Y * y, (w, h, w * 1.1), t, GRÈS, coupe=w * 0.12)
        for z in (-0.258, 0.258):
            o.taille_douce(p + Y * 1.394 + Z * z, (0.185, 1.599, 0.094), ombre, ARDOISE, coupe=0.03)
            o.bloc(p + Y * 1.394 + Z * z * 1.199, (0.031, 1.215, 0.024), ton, LAITON)

    def clef(t, k):
        return X * ((2.0 + 0.622 * k) * cos(t)) + Y * (2.573 + (1.116 + 0.54 * k) * sin(t))

    for j in range(15):
        a, b = (j + 0.016) * pi / 15, (j + 0.984) * pi / 15
        k = -0.312 if j == 7 else 0.0
        contour = [clef(a, k), clef(a, 1.0), clef(b, 1.0), clef(b, k)]
        dz = Z * (0.481 if j == 7 else 0.35)
        t = melange(ton if j == 7 else pierre, r.uniform(0.857, 1.063))
        for s in (-1, 1):
            o.face([p + dz * s for p in contour[::s]], t, GRÈS)
        for i, p in enumerate(contour):
            q = contour[i - 1]
            o.face([q - dz, p - dz, p + dz, q + dz], melange(t, 0.88), GRÈS)
    for s in (-1, 1):
        q = Y * 3.822 + Z * s * 0.496
        o.boule(q, (0.128, 0.175, 0.057), "82bcd7" if tour else "33878c", ÉMAIL, 8)


def motifs():
    r = Random(884)
    lots = []

    def modele(nom):
        o = Lot(nom, (-12 + (len(lots) % 7) * 6, 0, -12 + (len(lots) // 7) * 7), groupe="Motifs")
        lots.append(o)
        return o

    for j, c in enumerate(("c3b39b", "978270", "aab0a6")):
        calcaire(modele("Aiguille" + str(j)), r, False, c)
        calcaire(modele("Draperie" + str(j)), r, True, c)
    calcite(modele("FleurDeSel"), r)
    mycenes(modele("Mycenes"), r)
    for i in range(2):
        fougere(modele("Fronde" + str(i)), r, i)
        gravats(modele("Eclats" + str(i)), r, i)
    lanterne(modele("Flamme"), True)
    lanterne(modele("Lanterne"), False)
    borne(modele("Borne"))
    pilier(modele("FutBrise"), True, False)
    for i in range(2):
        pilier(modele("Colonne" + str(i)), False, i)
        rosace(modele("Boussole" + str(i)), i)
        arcade(modele("Arc" + str(i)), r, i)
    for i in range(3):
        fanion(modele("Fanion" + str(i)), i)
        crete(modele("Crete" + str(i)), r)
        druse(modele("Druse" + str(i)), r, ["91d6db", "adadf6", "dfb374"][i])
    for i in range(2):
        pampres(modele("Liane" + str(i)), r)
        bas_relief(modele("Niche" + str(i)), i)
    consoles(modele("Traverse"))
    return lots


def crete(o, r):
    """Cassures communes à un banc incliné de calcaire, petit éclat à sa base."""
    for i in range(5):
        h = r.uniform(0.48, 1.26) if i else 1.36
        k = r.uniform(0.32, 0.68) if i else 0.89
        p = X * (i * 0.425 - 0.825) + Z * r.uniform(-0.25, 0.25)
        ton = r.choice(["957d70", "7a7573", "9e9184", "ac957d"])
        profils(
            o,
            [
                (p + Y * t * h + X * t * 0.183 + Z * (0.27 * sin(t * 3.1)), w * k)
                for t, w in [(-0.28, 1.0), (0.219, 1.09), (0.57, 0.84), (0.86, 0.75), (1.0, 0.51)]
            ],
            7,
            ton,
            r,
        )
        for j in range(3):
            q = p + Z * (0.52 + j * 0.132) + X * r.uniform(-0.27, 0.27) + Y * 0.065
            o.boule(q, (0.27, 0.17, 0.22), "60665e" if j else "786853", ROC, 6, 3)


def druse(o, r, teinte):
    for i in range(11):
        u = radial(i * 2.39)
        q = u * (0.11 + 0.018 * i)
        k = r.uniform(0.43, 0.88)
        a = q + Y * k + u * r.uniform(0.09, 0.4)
        b = r.uniform(0.06, 0.172)
        o.fut(q - Y * 0.097, a, b, b * 0.6, "628b90", SILEX, 6)
        o.fut(a, a + Y * b + u * 0.049, b * 0.6, 0.005, teinte, LAMPE, 6)
    o.boule(Y * 0.03, (0.43, 0.166, 0.44), "89908a", ROC, 8)


def pampres(o, r):
    """Lianes du haut mur. Les tiges secondaires quittent le cordeau de pierre."""
    for j in range(5):
        x = -0.885 + j * 0.436
        longueur = r.uniform(0.923, 2.44)
        tige = []
        for i in range(13):
            q = (
                X * (x + 0.138 * sin(0.68 * i + j * 2.5))
                + Y * (0.109 - longueur * i / 12)
                + Z * (0.092 + 0.061 * cos(i * 0.813 - j))
            )
            tige.append(q)
            if i == 0:
                continue
            s = 1 if i % 2 else -1
            u = X * s * r.uniform(0.079, 0.173) + Z * 0.072 - Y * 0.062
            b = Y * 0.073 + Z * 0.046
            teinte = r.choice(["739547", "5b8753", "a5ba5d", "a5ac4b", "45906d"])
            contour = [
                q,
                q + u * 0.383 + b,
                q + u * 1.173 + b * 0.431,
                q + u * 1.66 - b * 0.81,
                q + u * 0.915 - b * 1.174,
                q + u * 0.226 - b,
            ]
            limbe(o, contour, teinte, LIMBE)
            if i % 4 == 1:
                o.boule(q + Z * 0.056, (0.039, 0.065, 0.044), "e9af31", TERRE, 6)
        o.courbe(tige, 0.014, "64653d", LIMBE, n=5)


def bas_relief(o, type_pierre):
    # Un tympan de pierre autour d'une niche sombre et de trois petites baies.
    ton = "7e959b" if type_pierre else "a4b8aa"
    bronze = "be9855" if type_pierre else "948a62"
    o.taille_douce(Y * 1.361, (2.456, 2.772, 0.228), "425561", ARDOISE, k=2, coupe=0.19)
    for s in (-1, 1):
        p = X * 1.18 * s
        o.taille_douce(p + Y * 1.33, (0.266, 2.624, 0.467), ton, GRÈS, coupe=0.048)
        for h in (0.2, 2.534):
            o.taille_douce(p + Y * h, (0.39, 0.245, 0.609), bronze, GRÈS, coupe=0.051)
    for y, h, d in ((0.1, 0.243, 0.64), (0.254, 0.111, 0.52), (2.661, 0.224, 0.682)):
        o.taille_douce(Y * y, (2.821, h, d), ton, GRÈS, k=0, coupe=0.064)
    for i in range(3):
        q = X * (i - 1) * 0.625 + Z * 0.138
        hauteur = 1.723 if i == 1 else 1.376
        o.bloc(q + Y * (0.369 + hauteur * 0.5), (0.492, hauteur, 0.125), "22353b", FER)
        anneau(o, q + Y * (0.365 + hauteur) + Z * 0.068, X, Y, 0.268, 0.046, ton, GRÈS, 10, 0, pi)
        o.fut(
            q + Y * (0.366 + hauteur), q + Y * (0.366 + hauteur) + Z * 0.053, 0.243, 0.242, "22353b", FER, 12
        )
        for s in (-1, 1):
            o.poutre(
                q + X * s * 0.269 + Y * 0.343 + Z * 0.067,
                q + X * s * 0.269 + Y * (hauteur + 0.412) + Z * 0.067,
                0.085,
                ton,
                GRÈS,
            )
            o.poutre(
                q + X * s * 0.092 + Y * 0.343 + Z * 0.087,
                q + X * s * 0.092 + Y * (hauteur + 0.199) + Z * 0.087,
                0.032,
                bronze,
                CUIVRE,
            )
        for h in (0.188, 0.689):
            o.bloc(q + Y * (0.431 + hauteur * h) + Z * 0.114, (0.471, 0.049, 0.043), bronze, CUIVRE)
    for s in (-1, 1):
        o.poutre(X * s * 1.338 + Y * 2.87, Y * 3.513, 0.206, ton, GRÈS, 0.438)
    o.fut(Y * 2.95, Y * 2.95 + Z * 0.245, 0.234, 0.234, bronze, LAITON, 10)
    o.boule(Y * 2.95 + Z * 0.25, (0.146, 0.146, 0.066), "48919b", ÉMAIL, 9)


def fanion(o, variante):
    """Pli cousu sous une tringle. Le compas ajouré reste indépendant du pan de tissu."""
    fond = ["336688", "963f3e", "326566"][variante]
    orfin = "f1c674"
    o.fut(X * -0.857 + Z * 0.153, X * 0.857 + Z * 0.153, 0.056, 0.055, orfin, LAITON, 8)
    for s in (-1, 1):
        q = X * 0.744 * s
        o.fut(q - Z * 0.057, q + Z * 0.186, 0.07, 0.07, "526477", FER, 8)
        o.boule(q + Z * 0.21, (0.077, 0.077, 0.05), orfin, LAITON, 7)

    def pli(i, k):
        x = (i - 8) * 0.076
        a = 1.0 - abs(x / 0.608)
        return V(
            (x, -k * (1.807 + 0.441 * a) + 0.027, 0.158 + 0.059 * sin(1.465 * i + 0.251 * k) + 0.12 * k * k)
        )

    for j, k in enumerate([0.033, 0.821, 0.865, 0.947, 1.0]):
        u = [0.0, 0.033, 0.821, 0.865, 0.947][j]
        for i in range(16):
            ton = orfin if j in (0, 2, 4) or i in (0, 15) else fond
            o.face([pli(i, u), pli(i, k), pli(i + 1, k), pli(i + 1, u)], ton, PLEIN)
    q = -Y * 0.923 + Z * 0.276
    for i in range(4):
        a = i * pi / 2
        u, w = X * cos(a) + Y * sin(a), Y * cos(a) - X * sin(a)
        o.face(
            [
                q + u * 0.064,
                q + u * 0.202 - w * 0.103,
                q + u * (0.363 if not i % 2 else 0.557),
                q + u * 0.201 + w * 0.103,
            ],
            orfin,
            LAITON,
        )
    anneau(o, q, X, Y, 0.252, 0.021, orfin, LAITON, 24)
    o.boule(q, (0.086, 0.086, 0.057), "8de2ef", ÉMAIL, 8)


def consoles(o):
    # Nervures formant un petit berceau à chaque travée du canal.
    for s in (-1, 1):
        o.taille_douce(X * 4.183 * s - Y * 0.107, (1.278, 0.609, 0.941), "869b90", GRÈS, coupe=0.142)
        a = X * 4.19 * s - Y * 0.315
        b = X * 2.371 * s + Y * 0.86
        o.poutre(a, b, 0.49, "85968c", GRÈS, 0.689)
        o.poutre(a - Y * 0.181, b - Y * 0.18, 0.179, "657775", ARDOISE, 0.79)
    o.taille_douce(Y * 1.061, (8.57, 0.733, 0.77), "708582", GRÈS, k=0, coupe=0.108)
    o.taille_douce(Y * 0.641, (5.31, 0.173, 0.816), "b3ab8d", GRÈS, k=0, coupe=0.041)
    for i in range(7):
        o.taille_douce(
            X * (i - 3) * 0.715 + Y * 0.457, (0.377, 0.212, 0.586), "809188", GRÈS, k=1, coupe=0.05
        )
