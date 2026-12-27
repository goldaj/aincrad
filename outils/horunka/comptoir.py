"""L'étal du marchand d'objets. Les pièces tournées se partagent entre les présentoirs."""

from math import cos, sin, tau, pi
import random

from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    rotation,
    PLEIN,
    BOIS,
    GRAVURE,
    TERRE,
    ÉMAIL,
    LAITON,
    CUIVRE,
    GRÈS,
    ÉTOFFE,
    POMMIER,
    GLYCINE,
    LIERRE,
    BLANC,
    melange,
    rgb,
)
from instances import Serie
from fontaine import volute
from echoppes import pichet
from maisons import lampe

CANNELLE = "966044"
BUIS = "dbb375"
RACINE = "5a3228"
FER = "433945"
LIN = "ffe4b2"
OR = "f4c680"
BRONZE = "b37a46"
CANARD = "12726e"
NUIT = "16374a"
PETALE = "ce4b47"
BOUTEILLES = ("Verre", "Ampoule", "Cruche", "Pot", "Bol")
EMAILS = ("9b332e", "085b55", "438d95", "d48737", "442e5a", "175472", "732f45", "427365")


def tour(m, profil, decoration, n=36):
    """Révolution d’un profil ouvert, col et fond compris. UV continus pour la frise."""
    tours = [rotation(i * tau / n)[0] for i in range(n)]
    bas = profil[decoration[0]][0]
    haut = profil[decoration[1]][0]
    for j, ((h, r), (y, s)) in enumerate(zip(profil, profil[1:])):
        axe = r - s
        decore = decoration[0] <= j < decoration[1]
        ton = BLANC if decore else ("f0ca93" if j < decoration[0] else "fce5b7")
        if j == len(profil) - 2:
            ton = "5b402c"
        a = (h - bas) / (haut - bas)
        b = (y - bas) / (haut - bas)

        def profil_normal(k, w, h=h, y=y, axe=axe, decore=decore):
            normale = (w * (y - h) + axe * Y).normalized()
            if 0 < k < len(profil) - 1 and decore and k not in decoration:
                (h0, r0), (h1, r1) = profil[k - 1], profil[k + 1]
                normale = (w * (h1 - h0) + (r0 - r1) * Y).normalized()
            return normale

        for i, u in enumerate(tours):
            v = tours[(i + 1) % n]
            points = [u * r + h * Y, u * s + y * Y, v * s + y * Y, v * r + h * Y]
            normes = [
                profil_normal(j, u),
                profil_normal(j + 1, u),
                profil_normal(j + 1, v),
                profil_normal(j, v),
            ]
            m.face(
                points,
                ton,
                ÉMAIL,
                [(i / n, a), (i / n, b), ((i + 1) / n, b), ((i + 1) / n, a)],
                4.0 if decore else 0.0,
                normales=normes,
            )
    h, r = profil[-1]
    m.face([u * r + h * Y for u in tours[::-1]], "281923")
    h, r = profil[0]
    m.face([u * r + h * Y for u in tours], "ba8451", TERRE)


def poteries(mat):
    profils = [
        (
            [
                (0, 0.048),
                (0.017, 0.059),
                (0.036, 0.063),
                (0.142, 0.063),
                (0.169, 0.06),
                (0.191, 0.048),
                (0.208, 0.027),
                (0.268, 0.025),
                (0.274, 0.034),
                (0.296, 0.035),
                (0.301, 0.027),
                (0.294, 0.021),
                (0.258, 0.019),
            ],
            (1, 7),
        ),
        (
            [
                (0, 0.041),
                (0.012, 0.049),
                (0.036, 0.078),
                (0.082, 0.091),
                (0.122, 0.088),
                (0.151, 0.073),
                (0.181, 0.032),
                (0.236, 0.027),
                (0.242, 0.032),
                (0.264, 0.032),
                (0.269, 0.025),
                (0.259, 0.018),
                (0.219, 0.017),
            ],
            (1, 7),
        ),
        (
            [
                (0, 0.082),
                (0.017, 0.086),
                (0.035, 0.075),
                (0.057, 0.089),
                (0.102, 0.123),
                (0.181, 0.139),
                (0.25, 0.136),
                (0.306, 0.118),
                (0.343, 0.067),
                (0.391, 0.058),
                (0.414, 0.079),
                (0.437, 0.082),
                (0.442, 0.062),
                (0.418, 0.05),
                (0.357, 0.048),
                (0.278, 0.112),
                (0.173, 0.118),
            ],
            (2, 10),
        ),
        (
            [
                (0, 0.098),
                (0.031, 0.114),
                (0.05, 0.116),
                (0.131, 0.141),
                (0.182, 0.138),
                (0.231, 0.127),
                (0.254, 0.107),
                (0.271, 0.109),
                (0.283, 0.124),
                (0.311, 0.122),
                (0.307, 0.106),
                (0.27, 0.094),
                (0.189, 0.107),
            ],
            (1, 7),
        ),
        (
            [
                (0, 0.071),
                (0.024, 0.077),
                (0.043, 0.106),
                (0.096, 0.147),
                (0.153, 0.166),
                (0.168, 0.168),
                (0.171, 0.15),
                (0.105, 0.136),
                (0.058, 0.093),
                (0.039, 0.062),
            ],
            (1, 5),
        ),
    ]
    for k, (nom, (profil, ornement)) in enumerate(zip(BOUTEILLES, profils)):
        m = Lot("Modele_" + nom, groupe="Pépinière")
        tour(m, profil, ornement, 48 if k > 1 else 28)
        if k < 2:
            h = profil[-3][0]
            m.fut((0, h - 0.039, 0), (0, h + 0.037, 0), 0.018, 0.027, "bc8451", BOIS, 14)
            m.fut((0, h - 0.028, 0), (0, h - 0.014, 0), 0.036, 0.036, OR, LAITON, 20)
            # Une ficelle et une étiquette à fermoir de cire.
            m.fut((0, h - 0.038, 0), (0, h - 0.033, 0), 0.027, 0.028, "b79661", TERRE, 18)
            m.courbe(
                [
                    V((0.001, h - 0.037, 0.028)),
                    V((0.009, h - 0.082, 0.034)),
                    V((0.012, h - 0.131, 0.083 if k else 0.065)),
                ],
                0.0024,
                LIN,
                TERRE,
                6,
            )
            cote = V((0.011, h - 0.144, 0.093 if k else 0.067))
            m.taille_douce(cote, (0.048, 0.062, 0.007), LIN, PLEIN, k=2, coupe=0.008)
            m.fut(cote + Z * 0.003, cote + Z * 0.009, 0.015, 0.013, PETALE, ÉMAIL, 13)
            m.fut(cote + Z * 0.009, cote + Z * 0.01, 0.008, 0.007, OR, LAITON, 5)
        elif k == 2:
            for s in (-1, 1):
                arc = [
                    V((s * r, h, 0.0))
                    for r, h in [
                        (0.053, 0.389),
                        (0.101, 0.397),
                        (0.153, 0.374),
                        (0.164, 0.334),
                        (0.146, 0.273),
                        (0.129, 0.225),
                    ]
                ]
                m.courbe(*volute(arc, [0.017, 0.014, 0.017, 0.021, 0.015, 0.01]), "f9be6b", ÉMAIL, 11)
        elif k == 3:
            m.fut((0, 0.313, 0), (0, 0.337, 0), 0.129, 0.097, "935428", TERRE, 32)
            m.fut((0, 0.337, 0), (0, 0.353, 0), 0.103, 0.067, BRONZE, LAITON, 32)
            m.boule((0, 0.36, 0), (0.026, 0.029, 0.026), OR, LAITON, 16, 10)
        m.finir(mat)


def tablettes(m, b):
    # Deux meubles mal assortis. Portes à panneau fin, clavettes et pieds tournés.
    p = V((-4.39, 0.0, b + 1.903))
    for k in (-1, 1):
        centre = p + X * (k * 0.948)
        for i in (-1, 1):
            for j in (-1, 1):
                q = centre + X * (0.793 * i) + Z * (0.353 * j)
                for bas, haut, r, s, c in [
                    (-0.027, 0.083, 0.086, 0.092, RACINE),
                    (0.083, 0.138, 0.113, 0.095, BUIS),
                    (0.138, 0.24, 0.072, 0.088, CANNELLE),
                ]:
                    m.fut(q + Y * bas, q + Y * haut, r, s, c, BOIS, 10)
        m.bloc(centre + Y * 0.582, (1.846, 0.728, 0.812), RACINE, BOIS)
        for i in (-1, 1):
            q = centre + X * (i * 0.452) + Y * 0.597 + Z * 0.426
            m.taille_douce(q, (0.865, 0.594, 0.056), CANARD if k == 1 else NUIT, BOIS, k=2, coupe=0.021)
            m.taille_douce(q + Z * 0.027, (0.763, 0.475, 0.031), CANNELLE, GRAVURE, k=2, coupe=0.063)
            m.taille_douce(q + Z * 0.044, (0.721, 0.432, 0.019), RACINE, BOIS, k=2, coupe=0.054)
            m.taille_douce(q + Z * 0.054, (0.692, 0.402, 0.021), CANARD, BOIS, k=2, coupe=0.048)
            for s in (-1, 1):
                m.poutre(
                    q - X * 0.376 * i + Y * 0.213 * s + Z * 0.054,
                    q - X * 0.233 * i + Y * 0.213 * s + Z * 0.054,
                    0.034,
                    FER,
                    PLEIN,
                    0.066,
                )
            q += X * (i * 0.268) + Y * 0.043 + Z * 0.07
            m.fut(q, q + Z * 0.03, 0.042, 0.034, BRONZE, LAITON, 12)
            m.boule(q + Z * 0.045, (0.022, 0.023, 0.021), OR, LAITON, 10, 7)
        for y in (0.202, 0.899):
            m.taille_douce(centre + Y * y, (1.903, 0.109, 0.962), BUIS, BOIS, k=0)
        for i in range(-2, 3):
            m.taille_douce(
                centre + Y * 0.982 + Z * (0.212 * i),
                (1.896, 0.071, 0.209),
                CANNELLE if i % 2 else "b17b51",
                BOIS,
                k=0,
                coupe=0.009,
            )
    m.obstacle(p + Y * 0.506, (3.829, 1.076, 1.039), etiquette="Objets-comptoir")
    for s in (-1, 1):
        m.taille_douce(p + X * (1.799 * s) - Z * 0.479 + Y * 1.218, (0.068, 0.527, 0.082), RACINE, BOIS)
    m.taille_douce(p - Z * 0.346 + Y * 1.191, (3.68, 0.321, 0.309), RACINE, BOIS, k=0)
    m.taille_douce(p - Z * 0.364 + Y * 1.362, (3.807, 0.042, 0.374), BUIS, BOIS, k=0)
    for i in range(-7, 8):
        q = p + X * (i * 0.242) + Y * 1.196 - Z * 0.196
        m.taille_douce(q, (0.238, 0.243, 0.112), "ad774a", GRAVURE, k=2, coupe=0.012)
        for j in (-1, 1):
            m.taille_douce(
                q + Y * (0.056 * j) + Z * 0.055, (0.207, 0.099, 0.035), CANNELLE, BOIS, k=2, coupe=0.005
            )
            m.boule(q + Y * (0.056 * j) + Z * 0.078, (0.015, 0.016, 0.018), OR, LAITON, 8, 6)
    return p


def balance(m, p):
    m.taille_douce(p + 0.031 * Y, (0.317, 0.062, 0.214), RACINE, BOIS, coupe=0.048)
    for h, y, r, s, c in [
        (0.053, 0.081, 0.099, 0.098, BRONZE),
        (0.081, 0.127, 0.072, 0.054, OR),
        (0.127, 0.151, 0.049, 0.028, BRONZE),
        (0.151, 0.493, 0.023, 0.014, BRONZE),
        (0.491, 0.551, 0.03, 0.021, OR),
    ]:
        m.fut(p + Y * h, p + Y * y, r, s, c, LAITON, 18)
    pivot = p + Y * 0.518
    m.fut(pivot - 0.024 * Z, pivot + 0.037 * Z, 0.052, 0.04, BRONZE, LAITON, 21)
    m.boule(pivot + 0.037 * Z, (0.031, 0.03, 0.024), "199991", ÉMAIL, 16, 10)
    for s in (-1, 1):
        a = pivot + X * (0.254 * s) - Y * (0.013 * s)
        m.courbe(
            *volute(
                [pivot, pivot + X * 0.082 * s + Y * 0.019, a - X * 0.056 * s - Y * 0.024, a],
                [0.018, 0.012, 0.014, 0.009],
            ),
            OR,
            LAITON,
            9,
        )
        m.boule(a, (0.017, 0.017, 0.017), CANARD, ÉMAIL, 12, 8)
        q = a - 0.319 * Y
        for j in range(3):
            b = q + rotation(0.374 + tau * j / 3)[0] * 0.115
            m.fut(a, b, 0.0024, 0.0024, OR, LAITON, 6)
        for h, y, r, t in [
            (-0.039, -0.026, 0.061, 0.092),
            (-0.026, 0.0, 0.092, 0.116),
            (0.0, 0.013, 0.115, 0.118),
        ]:
            m.fut(q + Y * h, q + Y * y, r, t, BRONZE if y < 0 else OR, LAITON, 24, False)
        m.fut(q - 0.039 * Y, q - 0.037 * Y, 0.062, 0.061, BRONZE, LAITON, 24)
        if s > 0:
            for j in range(7):
                x, z = sin(j * 3.23) * 0.041, cos(j * 1.72) * 0.037
                m.boule(
                    q + V((x, -0.016 + 0.004 * j, z)),
                    (0.018, 0.021, 0.022),
                    "52a08d" if j % 2 else NUIT,
                    ÉMAIL,
                    9,
                    6,
                )


def macrame(m, p, s, taille, rng):
    # La suspension reste lisible de dessous. Les feuilles retombent hors de la poterie.
    m.fut(p, p - Y * 0.368, 0.007, 0.008, BUIS, TERRE, 7)
    q = p - Y * (0.735 * taille)
    for a in range(4):
        t = rotation(a * tau / 4 + 0.547)[0]
        u = q + 0.215 * t
        m.courbe(
            [p - Y * 0.327, u, q + 0.166 * t - Y * 0.111, q + 0.061 * t - 0.216 * Y, q - 0.252 * Y],
            0.006,
            BUIS,
            TERRE,
            6,
        )
    for h, y, r, t, c in [
        (-0.194, -0.167, 0.086, 0.117, RACINE),
        (-0.167, -0.109, 0.117, 0.154, "e2a56d"),
        (-0.109, 0.0, 0.154, 0.206, CANARD),
        (-0.01, 0.021, 0.21, 0.214, OR),
    ]:
        m.fut(q + h * Y, q + y * Y, r, t, c, TERRE if c == RACINE else ÉMAIL, 20)
    for i in range(17):
        u, _, v = rotation(i * 2.39)
        hauteur = rng.uniform(0.22, 0.527)
        a = q + 0.041 * Y + 0.168 * u
        if i % 3 == 1:
            m.panneau(
                a + hauteur * 0.25 * Y, 0.48 * v, hauteur * Y + 0.235 * u, "e8ea98", POMMIER, 0.043, True
            )
        else:
            m.panneau(
                a - 0.316 * hauteur * Y + 0.113 * u,
                0.314 * v + 0.076 * Y,
                -hauteur * Y + 0.114 * u,
                "fff0ed" if i % 3 == 2 else "bae36c",
                GLYCINE if i % 3 == 2 else LIERRE,
                0.045,
                True,
            )


def dais(m, p, rng):
    # Les plis et les coutures suivent une chaîne de points fixes. Les festons seuls
    # portent les grandes amplitudes de vent.
    demi = 2.142
    for s in (-1, 1):
        q = p + X * (s * (demi - 0.103)) + Z * 0.522
        if s < 0:
            m.obstacle(q + Y * 1.397, (0.196, 2.781, 0.196), etiquette="Objets-poteau")
        m.bloc(q + Y * 1.368, (0.117, 2.787, 0.117), CANNELLE, BOIS)
        m.bloc(q + Y * 0.195, (0.246, 0.427, 0.246), "d7bb89", GRÈS)
        for h in (0.442, 0.503, 2.258, 2.627):
            m.taille_douce(q + Y * h, (0.171, 0.064, 0.175), BRONZE, CUIVRE)
        m.poutre(q + Y * 2.199, q + Y * 2.709 - X * s * 0.492, 0.106, BUIS)
        m.poutre(q + Y * 2.233, q + Y * 2.891 - Z * 1.307, 0.104, RACINE)
        m.poutre(q + Y * 2.734 + Z * 0.217, q + Y * 3.562 - Z * 2.42, 0.141, CANNELLE)
        m.fut(q + Y * 2.619, q + Y * 2.978, 0.071, 0.043, BRONZE, LAITON, 14)
        m.boule(q + Y * 3.002, (0.067, 0.106, 0.067), OR, LAITON, 16, 9)
    m.taille_douce(p + Y * 2.706 + Z * 0.526, (4.439, 0.131, 0.119), RACINE, BOIS, k=0)
    m.taille_douce(p + Y * 3.539 - Z * 1.852, (4.216, 0.164, 0.146), CANNELLE, BOIS, k=0)

    def toit(u, r):
        x = demi * (2 * u - 1.0)
        w = sin(pi * r)
        pli = 0.043 * sin(14 * pi * u + 0.3 * cos(5.2 * r)) + 0.006 * sin(42 * pi * u + 6.6 * r)
        return p + V(
            (
                x,
                3.588 - r * 0.808 - w * 0.156 + (pli - 0.069 * sin(pi * u)) * (0.33 + 0.67 * w),
                -1.865 + r * 2.647,
            )
        )

    for piece in range(7):
        ton = [NUIT, CANARD, "e7ba76", CANARD, CANARD, "217370", NUIT][piece]
        for j in range(6):
            a = (piece + j / 6) / 7
            b = a + 1 / 42
            for i in range(10):
                u = i * 0.1
                t = u + 0.1
                m.face(
                    [toit(a, u), toit(a, t), toit(b, t), toit(b, u)],
                    melange(ton, 1.19 if j in (0, 5) else 0.839),
                    ÉTOFFE,
                    [(a * 3.5, u * 2), (a * 3.5, t * 2), (b * 3.5, t * 2), (b * 3.5, u * 2)],
                    [0.023 * sin(pi * u), 0.023 * sin(pi * t), 0.023 * sin(pi * t), 0.023 * sin(pi * u)],
                )

            # Bas festonné avec ganse rapportée, encoche et glands de fil.
            def ourlet(k, e, piece=piece, a=a, b=b):
                c = a if k == 0 else b
                phase = pi * (7 * c - piece)
                return (
                    toit(c, 1.0)
                    - 0.028 * Z
                    + e * (0.181 + 0.129 * sin(phase)) * -Y
                    + e * 0.047 * Z * sin(2 * phase)
                )

            for k, (haut, bas, c) in enumerate(
                [
                    (0, 0.093, OR),
                    (0.093, 0.783, ton),
                    (0.783, 0.86, LIN),
                    (0.86, 0.939, BRONZE),
                    (0.939, 1.0, NUIT),
                ]
            ):
                m.face(
                    [ourlet(0, haut), ourlet(0, bas), ourlet(1, bas), ourlet(1, haut)],
                    c,
                    ÉTOFFE,
                    [(a * 4, haut), (a * 4, bas), (b * 4, bas), (b * 4, haut)],
                    [haut * 0.076, bas * 0.076, bas * 0.076, haut * 0.076],
                )
        q = toit((piece + 0.5) / 7, 1.0) - Y * 0.168 - Z * 0.011
        m.face([q - Y * 0.069, q + X * 0.065, q + Y * 0.069, q - X * 0.065], OR, ÉTOFFE, vent=0.042)
    for i in (-1, 1):
        macrame(m, p + X * (1.567 * i) + Y * 2.629 + Z * 0.612, i, rng.uniform(0.854, 1.067), rng)
    lampe(m, p + Y * 2.381 + Z * 0.474, 0.756)


def affaires(plans, mat, depot):
    poteries(mat)
    section = next(b for b in plans if b["type"] == "objets")
    x, z, w, d, a = section["plan"]
    b = d * 0.5 - section.get("retrait", 0.68)
    origine = (x, section["sol"], z)
    rng = random.Random("bazar d'Horunka")
    m = Lot("Etal_Apothecaire", origine, a, "Mobilier")
    produits = [Serie(depot, nom, "Objets", "marche", origine, a) for nom in BOUTEILLES]

    def objet(p, id, angle, ton, echelle=1.0):
        i, j, k = rotation(angle)
        e = echelle
        produits[id].poser(p, i * e, j * e, k * e, BLANC, (*rgb(ton), rng.randrange(4)))

    p = tablettes(m, b)
    dais(m, p, rng)
    for i in range(-9, 10):
        id = 1 if i % 4 == 0 else 0
        e = rng.uniform(0.786, 1.048)
        q = p + Y * 1.384 + X * (i * 0.188) - Z * rng.uniform(0.313, 0.403)
        if i in (0, 1, 7):
            continue
        objet(q, id, rng.uniform(-0.761, 0.5), rng.choice(EMAILS), e)
    for i in range(3):
        q = p + Y * 1.018 + X * (-1.568 + i * 0.338) + Z * 0.159
        objet(q, [2, 3, 2][i], [0.64, 1.77, -0.329][i], EMAILS[i], rng.uniform(0.874, 1.11))
    for j in range(2):
        for i in range(4):
            q = p + Y * 1.018 + X * (1.171 + 0.18 * i) + Z * (0.017 + j * 0.296)
            objet(q, (i + j) % 2, rng.uniform(-0.736, 0.921), EMAILS[i + j * 4], 0.893 if j == 0 else 0.719)
    balance(m, p + Y * 1.018 + X * 0.114 + Z * 0.197)
    for i in range(4):
        objet(p + Y * (1.018 + i * 0.043) + X * 0.779 + Z * 0.235, 4, 0.1 * i, EMAILS[(i + 3) % 8], 0.86)
    for j in range(2):
        for i in range(3):
            q = p + Y * 1.018 + X * (-0.567 + i * 0.103) + Z * (0.15 + j * 0.11)
            h = rng.uniform(0.017, 0.077)
            m.fut(q, q + Y * h, 0.041, 0.044, "d0a65e", LAITON, 16)
            m.fut(q + Y * h, q + Y * (h + 0.003), 0.033, 0.032, OR, LAITON, 16)
    pichet(m, p + X * 0.517 + Z * 0.022 + Y * 1.018, 0.732, "9d693a", 0.612)
    for i in range(4):
        q = p + X * (-1.624 + 0.446 * i) + Z * (1.006 - 0.107 * i)
        e = rng.uniform(0.776, 1.44)
        objet(q, 2 if i % 2 == 0 else 3, rng.uniform(-1.302, 0.648), EMAILS[i + 1], e)
    m.obstacle(p + V((-1.02, 0.216, 0.859)), (1.848, 0.479, 0.72), etiquette="Objets-pots")
    m.finir(mat)
