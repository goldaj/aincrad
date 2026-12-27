"""Appentis du marchand d’armes. Le foyer repère les effets de lumière et de chaleur."""

from math import cos, sin, tau, pi
from random import Random
from maillage import (
    X,
    Y,
    Z,
    Lot,
    rotation,
    melange,
    BOIS,
    BLOC,
    TRONC,
    LAITON,
    PLEIN,
    ARDOISE,
    GRÈS,
    GRAVURE,
    CUIVRE,
    ÉMAIL,
    FEU,
    FER,
)
from maisons import OR, FONTE, LIN, NOYER, CHENE, BOIS_BLOND, lampe
from instances import Serie
from toits import versant
from ferronnerie import anneau

BRONZE = "b27946"
ACIER = "9cb6bb"
FER_NOIR = "363743"
TREMPE = "5b656e"


def ecu(m, p, u, f, couleur, rayon=0.526):
    """Rondache à umbo bombé et clous de cuivre."""
    a = p + Y * 0.012
    m.fut(a - 0.068 * f, a + 0.008 * f, rayon, rayon, NOYER, GRAVURE, 28)
    m.fut(a, a + 0.041 * f, rayon * 1.012, rayon * 0.99, ACIER, FER, 28)
    m.fut(a + 0.041 * f, a + 0.069 * f, rayon * 0.847, rayon * 0.806, couleur, GRAVURE, 28)
    m.fut(a + 0.066 * f, a + 0.196 * f, rayon * 0.344, rayon * 0.109, BRONZE, CUIVRE, 12)
    for j in range(12):
        t = tau * j / 12.0
        q = a + 0.046 * f + rayon * 0.924 * (u * cos(t) + Y * sin(t))
        m.boule(q, (0.026, 0.028, 0.027), OR, LAITON, 6, 3)
        if j % 3 == 0:
            s = a + 0.074 * f
            m.face(
                [
                    s + 0.74 * rayon * (cos(t) * u + sin(t) * Y),
                    s + 0.31 * rayon * (cos(t - 0.467) * u + sin(t - 0.467) * Y),
                    s + 0.31 * rayon * (cos(t + 0.467) * u + sin(t + 0.467) * Y),
                ],
                LIN,
                GRAVURE,
            )


def forge(m, b, mat, depot):
    """Halle latérale, feu de forge, enclume et râtelier. Façade locale vers -Z."""
    rng = Random(606)
    f = -Z
    c = X * 4.864 + f * b
    # Appentis gris sur consoles, équerres rivetées et ferrures.
    pente = (Z + 0.247 * Y).normalized()
    haut = pente.cross(X)
    axe = (X, haut, pente)
    m.bloc(c + f * 1.651 + Y * 3.176, (4.67, 0.168, 3.664), NOYER, GRAVURE, axe)
    m.bloc(c + f * 1.674 + Y * 3.271, (4.859, 0.089, 3.776), "7d9bac", ARDOISE, axe)
    for i in range(-4, 5):
        a = c + X * i * 0.508
        m.poutre(a + Y * 3.536, a + 3.606 * f + 2.663 * Y, 0.108, CHENE)
    m.bloc(c + f * 3.511 + Y * 2.789, (4.968, 0.244, 0.145), FONTE, GRAVURE)
    for s in (-1, 1):
        p = c + X * 2.112 * s + f * 3.147
        m.bloc(p + 1.345 * Y, (0.204, 2.786, 0.198), NOYER, GRAVURE)
        m.taille_douce(p + 0.327 * Y, (0.399, 0.67, 0.398), "a59889", GRÈS, coupe=0.063)
        for h in (0.612, 2.246, 2.619):
            m.bloc(p + h * Y, (0.264, 0.139, 0.264), FONTE, PLEIN)
            m.boule(p + h * Y + 0.14 * f, (0.028, 0.028, 0.024), BRONZE, CUIVRE)
        m.poutre(p + 1.975 * Y, p - X * 0.664 * s + 2.653 * Y, 0.148, CHENE)
        m.poutre(p + 1.975 * Y, p - f * 0.822 + 2.931 * Y, 0.158, CHENE)
        m.obstacle(p + 1.333 * Y, (0.322, 2.726, 0.322))
        for i in range(4):
            m.bloc(p + X * 0.167 * s + Y * (i * 0.025 + 2.53), (0.291, 0.016, 0.281), ACIER, FER)
    # Même cadence d'ardoises que le versant principal.
    pente = Serie(depot, "Ecaille", "Appentis", "toit", m.centre, m.angle)
    versant(
        pente,
        None,
        c + 0.131 * Z + Y * 3.743,
        c + 3.492 * f + Y * 2.85,
        -X,
        2.447,
        2.447,
        ARDOISE,
        "819ab1",
        rng,
        0.12,
    )
    for i in range(-7, 8):
        rivet(m, c + X * (i * 0.319) + f * 3.583 + Y * 2.762, f, 0.024)
    four = c + X * 1.018 + f * 0.711
    atre = Lot("Atre", m.monde(four), m.angle, "Mobilier")
    fourneau(atre, rng)
    atre.finir(mat)
    enclume(m, c + 0.263 * X + f * 2.506, rng)
    ratelier(m, c, rng)
    lampe(m, c + 2.115 * Y + f * 3.157 - 1.773 * X, 0.776)
    m.poutre(c + 2.386 * Y + f * 3.157 - 1.773 * X, c + 2.764 * Y + f * 3.157 - 1.773 * X, 0.032, FONTE)
    etau(m, c - 1.715 * X + f * 1.894)
    m.obstacle(c - 1.715 * X + f * 1.894 + Y * 0.341, (0.354, 0.724))


def rivet(m, p, d, r, ton=BRONZE):
    m.fut(p - d * 0.002, p + d * r * 0.417, r, r * 0.973, "4c4043", FER, 10)
    m.fut(p + d * r * 0.396, p + d * r * 0.714, r * 0.89, r * 0.539, ton, LAITON, 10)


def fourneau(m, rng):
    # L'origine du maillage correspond aussi à l'origine de la fumée et des flammes.
    f = -Z
    m.obstacle(1.038 * Y, (1.681, 2.139, 1.416))
    m.taille_douce(0.376 * Y, (1.581, 0.816, 1.284), "8e7568", BLOC, coupe=0.063)
    for j in range(5):
        h = 0.084 + j * 0.151
        for k in range(5 + j % 2):
            pas = 1.589 / 5
            a = max(-0.797, -0.797 + pas * (k - 0.5 * (j % 2)))
            b = min(0.797, -0.797 + pas * (k + 1 - 0.5 * (j % 2)))
            q = Y * h + (a + b) * 0.5 * X + f * (0.619 + rng.uniform(-0.003, 0.009))
            m.taille_douce(
                q,
                (b - a - 0.008, 0.143, 0.144),
                rng.choice(["a58f7f", "8e7463", "bd9d85", "ac836c"]),
                GRÈS,
                k=0,
                coupe=0.012,
            )
    m.taille_douce(0.819 * Y, (1.739, 0.151, 1.545), "63535a", GRÈS, coupe=0.109)
    m.taille_douce(0.871 * Y, (1.752, 0.071, 1.538), "4a3d3f", FER, coupe=0.111)
    for i in range(12):
        rivet(m, X * (i - 5.5) * 0.117 + f * 0.77 + Y * 0.862, f, 0.017)
    # Clapet inférieur et traverses ajourées.
    trappe = f * 0.705 + Y * 0.465
    m.taille_douce(trappe, (0.751, 0.407, 0.066), FER_NOIR, FER, k=2, coupe=0.03)
    m.taille_douce(trappe + 0.03 * f, (0.684, 0.329, 0.038), "160f11", PLEIN, k=2, coupe=0.038)
    for j in range(-4, 5):
        m.taille_douce(
            trappe + 0.037 * f + X * j * 0.071, (0.032, 0.294, 0.046), "56484b", FER, coupe=0.009
        )
    for k in (-1, 1):
        m.taille_douce(
            trappe + 0.043 * f + Y * k * 0.151, (0.732, 0.041, 0.046), "4a3c3b", FER, k=0, coupe=0.011
        )
        for t in (-1, 1):
            rivet(m, trappe + 0.067 * f + Y * k * 0.151 + X * t * 0.327, f, 0.021)
    m.taille_douce(1.401 * Y + Z * 0.486, (1.495, 1.112, 0.224), "39262b", BLOC)
    for j in range(7):
        for i in range(4):
            q = Z * 0.384 + Y * (0.962 + j * 0.116) + X * (i - 1.5) * 0.287
            m.taille_douce(
                q,
                (0.279, 0.108, 0.073),
                melange("874639", 0.66 + 0.21 * sin(i * 10.278 + j * 2.117)),
                GRÈS,
                k=0,
                coupe=0.006,
            )
    for s in (-1, 1):
        base = X * s * 0.694
        m.bloc(base + 1.303 * Y, (0.246, 0.791, 1.148), "754e44", BLOC)
        for j in range(6):
            extr = 0.639
            for i in range(4 + j % 2):
                k = -0.5 if j % 2 else 0
                a = max(-0.566, (i + k) * 0.301 - 0.566)
                b = min(extr, (i + 1 + k) * 0.301 - 0.566)
                teinte = rng.choice(["ae6147", "804339", "8a5244", "bd7952", "754537", "975442"])
                m.taille_douce(
                    base + Y * (0.972 + j * 0.132) + f * ((a + b) / 2),
                    (0.292, 0.126, b - a - 0.006),
                    teinte,
                    GRÈS,
                    k=2,
                    coupe=0.01,
                )
        m.taille_douce(base + Y * 1.692, (0.342, 0.111, 1.414), "c19072", GRÈS, coupe=0.036)
        for h in (0.963, 1.542, 1.709):
            m.taille_douce(base + f * 0.681 + Y * h, (0.294, 0.047, 0.096), FONTE, FER, k=0, coupe=0.009)
            for i in (-1, 1):
                rivet(m, base + f * 0.726 + Y * h + X * i * 0.096, f, 0.019)
    # Voussoirs biseautés sous le manteau métallique.
    n = 13
    for j in range(n):

        def bloc(theta, u, q):
            return X * (u * cos(theta)) + Y * (1.331 + (u - 0.222) * sin(theta)) + q * f

        a, b = pi * j / n + 0.004, pi * (j + 1) / n - 0.004
        r0 = 0.547 if j != n // 2 else 0.534
        r1 = 0.701 if j != n // 2 else 0.729
        front = 0.737 if j != n // 2 else 0.792
        profil = [(r0, 0.51), (r0, front - 0.016), (r0 + 0.017, front), (r1, front), (r1, 0.51)]
        c = melange("c49164", rng.uniform(0.743, 1.172))
        for (r, g), (t, h) in zip(profil, profil[1:]):
            m.face([bloc(a, r, g), bloc(a, t, h), bloc(b, t, h), bloc(b, r, g)], c, GRÈS)
        for theta in (a, b):
            m.face([bloc(theta, r, g) for r, g in profil], c, GRÈS)
    m.taille_douce(1.885 * Y, (1.846, 0.241, 1.519), FER_NOIR, FER, coupe=0.147)
    for h in (1.783, 1.963):
        m.taille_douce(h * Y, (1.861, 0.049, 1.556), BRONZE, CUIVRE, coupe=0.143)
    for j in range(-5, 6):
        rivet(m, Y * 1.891 + f * 0.761 + X * (j * 0.141), f, 0.027)
    # Le capot est plié sur ses quatre arêtes, avec des bandes de cuivre aux jonctions.
    for j in range(4):
        u, _, v = rotation(j * pi / 2)
        a, b = (0.83, 0.729) if j % 2 == 0 else (0.729, 0.83)
        bas = Y * 1.991 + u * a
        haut = Y * 2.747 + u * 0.36
        m.face([bas - b * v, bas + b * v, haut + 0.36 * v, haut - 0.36 * v], "55545c", FER)
        m.poutre(bas + b * v, haut + 0.36 * v, 0.058, BRONZE, CUIVRE)
        for s in (-1, 1):
            for k in range(4):
                t = 0.117 + k * 0.235
                point = bas.lerp(haut, t) + s * v * (b * (1 - t) + 0.36 * t - 0.069)
                rivet(m, point, (u + Y * (a - 0.36) / 0.75).normalized(), 0.022)
    m.fut(Y * 2.731, Y * 5.741, 0.453, 0.361, FONTE, FER, 18)
    for h in (2.736, 3.636, 4.608, 5.384, 5.588):
        r = 0.464 - (h - 2.731) * 0.027
        m.fut(Y * h, Y * (h + 0.077), r, r + 0.021, BRONZE, CUIVRE, 18)
        for i in range(12):
            u = rotation(i * pi / 6)[0]
            rivet(m, Y * (h + 0.036) + u * (r + 0.009), u, 0.018)
    m.fut(5.701 * Y, 5.768 * Y, 0.419, 0.443, FER_NOIR, FER, 24)
    m.fut(5.766 * Y, 5.779 * Y, 0.352, 0.35, "151417", PLEIN, 24)
    for i in range(8):
        u = rotation(i * pi / 4)[0]
        m.poutre(u * 0.388 + Y * 5.758, u * 0.389 + Y * 6.124, 0.043, FONTE, FER)
    m.fut(6.104 * Y, 6.159 * Y, 0.568, 0.571, BRONZE, CUIVRE, 12)
    m.fut(6.153 * Y, 6.426 * Y, 0.569, 0.071, TREMPE, FER, 12)
    m.boule(6.448 * Y, (0.076, 0.103, 0.076), OR, LAITON, 12, 8)
    # Charbons. Les braises les plus lumineuses restent au centre de la cuvette.
    for j in range(17):
        for i in range(12):
            x = (j - 8) * 0.061 + rng.uniform(-0.022, 0.022)
            profondeur = (i - 4.1) * 0.067 + rng.uniform(-0.033, 0.025)
            t = (x / 0.511) ** 2 + ((profondeur - 0.092) / 0.541) ** 2
            y = 0.923 + 0.076 * max(0.0, 1 - t) + rng.uniform(-0.021, 0.044)
            r = rng.uniform(0.041, 0.083)
            p = Y * y + f * profondeur + X * x
            chaud = rng.random() > 0.114 + 0.626 * t and i < 10
            ton = (
                rng.choice(["ff5b0d", "f43309", "ffa01f", "da3205", "b62400"])
                if chaud
                else rng.choice(["473133", "302123", "22191c", "3d3230"])
            )
            m.boule(
                p,
                (r, r * rng.uniform(0.44, 0.974), r * rng.uniform(0.638, 1.146)),
                ton,
                FEU if chaud else GRÈS,
                7,
                4,
                0.21,
            )
    # Fer chauffé en dégradé et pinces croisées à la sortie du four.
    for i in range(2):
        c = X * (0.208 - 0.379 * i) + Y * 1.061 + f * 0.174
        direction = (f + X * (0.116 if i == 0 else -0.158) - 0.159 * Y).normalized()
        matieres = [
            ("ffc242", FEU),
            ("ff7e11", FEU),
            ("ff4607", FEU),
            ("c8380d", FEU),
            ("a33c23", FER),
            ("794039", FER),
            ("625257", FER),
            ("6b696d", FER),
        ]
        for j, (teinte, mt) in enumerate(matieres):
            m.poutre(
                c + direction * (j * 0.096 - 0.104),
                c + direction * (j * 0.096 - 0.008),
                0.041,
                teinte,
                mt,
                0.063,
            )
        charniere = c + direction * 0.721
        for k in (-1, 1):
            m.courbe(
                [
                    c + direction * 0.509 + X * k * 0.049,
                    charniere - direction * 0.121 + X * k * 0.073,
                    charniere - 0.014 * k * Y,
                    charniere + direction * 0.091 - X * k * 0.036,
                    charniere + direction * 0.411 - X * k * 0.054,
                ],
                [0.023, 0.022, 0.026, 0.017, 0.021],
                TREMPE,
                FER,
                9,
            )
        rivet(m, charniere + Y * 0.025, Y, 0.027)


def gorge(m, centre, u, v, axe, sections, ton, mat=FER):
    """Profil continu de fer ciselé. Les angles suivent chaque rétrécissement."""
    precedente = None
    for z, a, b, d in sections:
        p = centre + axe * z
        contours = [
            (a, b - d),
            (a - d, b),
            (-a + d, b),
            (-a, b - d),
            (-a, -b + d),
            (-a + d, -b),
            (a - d, -b),
            (a, -b + d),
        ]
        ring = [p + x * u + y * v for x, y in contours]
        if precedente is None:
            m.face(ring[::-1], ton, mat)
        else:
            for i in range(8):
                j = (i + 1) % 8
                m.face(
                    [precedente[i], precedente[j], ring[j], ring[i]],
                    melange(ton, 1.31 if i % 2 == 0 else 0.972),
                    mat,
                )
        precedente = ring
    m.face(precedente, ton, mat)


def enclume(m, p, rng):
    # Billot galbé avec cerclage, clous, pattes de fixation et copeaux de calamine.
    m.obstacle(p + 0.509 * Y, (0.426, 1.1))
    m.fut(p - 0.067 * Y, p + 0.58 * Y, 0.409, 0.353, "a27e61", TRONC, 17, nuance=0.17)
    m.fut(p + 0.577 * Y, p + 0.602 * Y, 0.354, 0.342, BOIS_BLOND, BOIS, 24)
    for i in range(25):
        a = tau * i / 25
        u, _, v = rotation(a)
        r = 0.365 + rng.uniform(-0.015, 0.009)
        m.courbe(
            [
                p + 0.392 * u - 0.034 * Y,
                p + 0.375 * u + 0.153 * Y,
                p + u * r + 0.418 * Y,
                p + 0.334 * u + 0.568 * Y,
            ],
            [0.033, 0.027, 0.02, 0.014],
            rng.choice([NOYER, CHENE, "5e4337", "97684c"]),
            TRONC,
            6,
        )
    for h in (0.113, 0.46):
        r = 0.427 - 0.104 * h
        m.fut(p + h * Y, p + Y * (h + 0.074), r, r - 0.007, TREMPE, FER, 26)
        for i in range(14):
            u = rotation(i * tau / 14)[0]
            rivet(m, p + u * (r - 0.006) + Y * (h + 0.036), u, 0.018)
    gorge(
        m,
        p,
        X,
        -Z,
        Y,
        [
            (0.598, 0.283, 0.176, 0.027),
            (0.621, 0.286, 0.179, 0.023),
            (0.649, 0.262, 0.158, 0.028),
            (0.685, 0.192, 0.119, 0.024),
            (0.735, 0.151, 0.093, 0.027),
            (0.793, 0.138, 0.078, 0.017),
            (0.826, 0.147, 0.089, 0.023),
            (0.857, 0.181, 0.112, 0.018),
            (0.889, 0.274, 0.14, 0.014),
            (0.913, 0.341, 0.148, 0.018),
            (0.931, 0.348, 0.151, 0.014),
            (0.966, 0.348, 0.152, 0.013),
        ],
        TREMPE,
    )
    gorge(
        m,
        p,
        X,
        -Z,
        Y,
        [(0.954, 0.359, 0.155, 0.018), (0.989, 0.36, 0.158, 0.013), (0.996, 0.351, 0.149, 0.011)],
        "8d989a",
    )
    # Bigorne aplatie à l'extérieur du plateau.
    for a, b, ra, rb in [
        (0.311, 0.384, 0.151, 0.142),
        (0.383, 0.437, 0.141, 0.121),
        (0.436, 0.584, 0.119, 0.071),
        (0.583, 0.749, 0.07, 0.009),
    ]:

        def centre(t, r):
            return p + t * X + Y * (0.992 - r * 0.755 + 0.104 * max(0.0, t - 0.65))

        def tour(c, r, i):
            angle = i * tau / 24
            return c + r * (Y * (sin(angle) * 0.732) + Z * cos(angle))

        for i in range(24):
            c, d = centre(a, ra), centre(b, rb)
            m.face([tour(c, ra, i), tour(c, ra, i + 1), tour(d, rb, i + 1), tour(d, rb, i)], "8c9b9e", FER)
    m.fut(p + 0.739 * X + 0.995 * Y, p + 0.751 * X + 0.997 * Y, 0.009, 0.006, ACIER, FER, 12)
    # Poinçon et œil près du talon.
    m.taille_douce(
        p - X * 0.277 + 0.996 * Y + Z * 0.069, (0.058, 0.002, 0.058), "19191a", PLEIN, coupe=0.008
    )
    m.fut(
        p - X * 0.269 + Y * 0.996 - Z * 0.062,
        p - X * 0.269 + Y * 0.999 - Z * 0.062,
        0.031,
        0.028,
        "1e2226",
        PLEIN,
        16,
    )
    for s in (-1, 1):
        for k in (-1, 1):
            t = p + s * X * 0.174 + k * Z * 0.203
            m.taille_douce(t + 0.636 * Y, (0.073, 0.052, 0.137), "4a4755", FER, k=2, coupe=0.009)
            rivet(m, t + Y * 0.663 + k * Z * 0.017, Y, 0.027)
    # Marteau à double table, poignée baguée et petit câble de cuir.
    u, _, v = rotation(-0.527)
    q = p + 0.043 * X + 1.062 * Y + 0.047 * Z
    gorge(
        m,
        q,
        Y,
        v,
        u,
        [
            (-0.147, 0.038, 0.041, 0.009),
            (-0.142, 0.052, 0.054, 0.01),
            (-0.118, 0.052, 0.054, 0.01),
            (-0.103, 0.048, 0.048, 0.008),
            (-0.059, 0.047, 0.048, 0.008),
            (-0.044, 0.061, 0.063, 0.01),
            (0.057, 0.061, 0.063, 0.01),
            (0.102, 0.039, 0.049, 0.006),
            (0.164, 0.019, 0.053, 0.005),
            (0.17, 0.013, 0.046, 0.006),
        ],
        "66707a",
    )
    for s in (-1, 1):
        m.taille_douce(
            q + s * 0.052 * u, (0.019, 0.129, 0.135), BRONZE, LAITON, (u, Y, v), k=0, coupe=0.026
        )
        rivet(m, q + s * 0.069 * Y, Y * s, 0.019)
    d = (-v - 0.12 * Y).normalized()
    m.fut(q + 0.081 * v, q + 0.561 * d, 0.028, 0.022, CHENE, GRAVURE, 12)
    for i in range(16):
        t = 0.296 + i * 0.0163
        r = 0.0245 + 0.003 * cos(i * 0.356)
        m.fut(q + d * t, q + d * (t + 0.0149), r, r, NOYER, GRAVURE, 12)
    for h in (0.084, 0.271, 0.555):
        m.fut(q + h * d, q + (h + 0.018) * d, 0.029, 0.03, BRONZE, LAITON, 14)
    anneau(m, q + d * 0.58, d, Y, 0.029, 0.005, NOYER, GRAVURE)
    # Débris sous le billot.
    for i in range(37):
        a = rotation(rng.uniform(-pi, pi))[0]
        r = rng.uniform(0.005, 0.031)
        m.boule(
            p + a * rng.uniform(0.398, 0.713) + Y * 0.016, (r, r * 0.334, r * 0.827), "484249", FER, 6, 3
        )


def etau(m, p):
    """Seau cerclé et tablier suspendu au bout du râtelier."""
    m.fut(p, p + Y * 0.554, 0.258, 0.321, NOYER, BOIS, 16, False, 0.12)
    m.fut(p + Y * 0.028, p + Y * 0.527, 0.238, 0.292, "574238", GRAVURE, 16, False)
    m.fut(p + Y * 0.407, p + Y * 0.417, 0.287, 0.287, "285261", ÉMAIL, 26)
    for j in range(16):
        u, _, v = rotation((j + 0.5) * tau / 16)
        m.poutre(
            p + 0.244 * u,
            p + 0.301 * u + 0.547 * Y,
            0.024,
            melange(CHENE, 0.79 + 0.19 * sin(j * 6.9)),
            BOIS,
            0.105,
        )
    for h in (0.081, 0.454, 0.545):
        r = 0.265 + h * 0.117
        m.fut(p + h * Y, p + (h + 0.027) * Y, r, r + 0.003, FER_NOIR, FER, 24, False)
        if h > 0.5:
            anneau(m, p + 0.574 * Y, X, Z, 0.309, 0.021, BRONZE, LAITON, 32)
    m.courbe(
        [
            p + X * cos(i * pi / 20) * 0.322 + Y * (0.469 + 0.296 * sin(i * pi / 20)) + 0.027 * Z
            for i in range(21)
        ],
        [0.01] * 21,
        BRONZE,
        LAITON,
        8,
    )
    for s in (-1, 1):
        rivet(m, p + s * X * 0.324 + Y * 0.466 + Z * 0.027, s * X, 0.038)


def ratelier(m, c, rng):
    f = -Z
    # Rondaches aux fixations de cuir.
    for i, col in enumerate(("9f452d", "365e76")):
        o = c + X * (-1.415 + 0.921 * i) + Y * (2.007 + 0.439 * i) + 0.291 * f
        ecu(m, o, X, f, col, 0.483)
        for s in (-1, 1):
            m.poutre(
                o + 0.251 * X * s + 0.316 * Y - f * 0.097, o + 0.663 * Y - f * 0.157, 0.027, NOYER, GRAVURE
            )
        rivet(m, o + 0.663 * Y - f * 0.119, f, 0.036)
        anneau(m, o + f * 0.08, X, Y, 0.406, 0.011, OR, LAITON, 32)
    p = c - X * 1.194 + f * 0.713
    m.obstacle(p + Y * 0.684, (1.631, 1.496, 0.697))
    for k in (-1, 1):
        a = p + 0.749 * k * X
        m.taille_douce(a + Y * 0.68, (0.117, 1.398, 0.12), NOYER, GRAVURE)
        m.taille_douce(a + Y * 0.069, (0.169, 0.151, 0.674), CHENE, GRAVURE, k=2, coupe=0.022)
        m.fut(a + 1.349 * Y, a + 1.40 * Y, 0.111, 0.109, BRONZE, LAITON, 8)
        m.fut(a + 1.398 * Y, a + 1.466 * Y, 0.09, 0.033, FER_NOIR, FER, 8)
        m.boule(a + Y * 1.466, (0.037, 0.044, 0.037), OR, LAITON, 10, 6)
        for h in (0.151, 0.918, 1.198):
            m.taille_douce(a + Y * h, (0.155, 0.061, 0.151), FER_NOIR, FER, coupe=0.019)
            rivet(m, a + Y * h + f * 0.074, f, 0.018)
        for s in (-1, 1):
            m.poutre(a + 0.318 * Y, a + 0.295 * f * s + 0.097 * Y, 0.073, CHENE, GRAVURE)
    for h in (0.813, 0.147, 1.137):
        m.taille_douce(p + Y * h, (1.577, 0.117, 0.142), CHENE, GRAVURE, k=0)
        m.taille_douce(p + Y * (h + 0.057) + 0.07 * f, (1.568, 0.019, 0.011), OR, LAITON, k=0, coupe=0.004)
    m.taille_douce(p + 0.168 * Y + 0.211 * f, (1.464, 0.093, 0.172), NOYER, GRAVURE, k=0)
    for j in range(5):
        h = [0.779, 0.877, 1.027, 0.894, 0.696][j]
        x = (j - 2) * 0.272
        q = p + X * x + Y * 0.179 + 0.219 * f
        couleur = ["693f2c", "254d60", "733839", "315d51", "402a40"][j]
        for k in (-1, 1):
            m.taille_douce(
                p + X * (x + k * 0.059) + Y * 0.813 + 0.094 * f,
                (0.034, 0.051, 0.172),
                NOYER,
                GRAVURE,
                k=2,
                coupe=0.01,
            )
            rivet(m, p + X * (x + k * 0.059) + Y * 0.813 + 0.178 * f, f, 0.014)
        lame(m, q, h, j, couleur)


def lame(m, q, h, j, couleur):
    """Objets de vitrine. Nervure centrale et pans de deux nuances pour la lecture du profil."""
    axe = (Y + 0.114 * Z).normalized()
    n = axe.cross(X)
    u = X
    r = [0.033, 0.043, 0.053, 0.041, 0.045][j]
    cols = ["d1dbdc", "8d9fa6", "536778", "a9c2c8", "5d6e7c", "8e9da2", "d7e3de"]
    lignes = [
        (0.0, 0.04),
        (0.129, 0.62),
        (0.719, 0.943),
        (0.904, 1.0),
        (0.925, 0.876),
        (0.973, 1.116),
        (1.0, 1.04),
    ]
    for s in (-1, 1):
        precedent = None
        for a, b in lignes:
            centre = q + axe * a * h
            profil = [
                (-1.0, 0),
                (-0.744, 0.128),
                (-0.219, 0.237),
                (-0.101, 0.17),
                (0.101, 0.17),
                (0.219, 0.237),
                (0.744, 0.128),
                (1.0, 0),
            ]
            ring = [centre + u * x * b * r + n * s * r * t * b for x, t in profil]
            if precedent:
                for k, ton in enumerate(cols):
                    m.face([precedent[k], precedent[k + 1], ring[k + 1], ring[k]], ton, FER)
            precedent = ring
    haut = q + axe * h
    if j in (1, 2, 4):
        for i in range(3):
            o = haut - axe * (0.149 + i * 0.052) + n * 0.011
            m.face([o - 0.021 * axe, o - 0.009 * u, o + 0.014 * axe, o + 0.009 * u], OR, LAITON)
    metal = BRONZE if j % 2 else "b6c1ca"
    mat = LAITON if j % 2 else FER
    portee = [0.117, 0.12, 0.143, 0.122, 0.11][j]
    m.fut(haut - 0.016 * axe, haut + 0.038 * axe, 0.053, 0.043, metal, mat, 12)
    for k in (-1, 1):
        bras = [haut + Y * 0.018 + u * k * 0.023]
        for i in range(1, 8):
            t = i / 7
            bras.append(
                haut
                + axe * (0.018 + (0.034 * t * t if j in (0, 3) else -0.043 * t * t))
                + u * (0.02 + t * (portee - 0.02)) * k
            )
        m.courbe(bras, [0.024, 0.023, 0.02, 0.018, 0.017, 0.015, 0.013, 0.012], metal, mat, 8)
        m.boule(bras[-1], (0.016, 0.017, 0.017), OR, LAITON, 10, 5)
    rivet(m, haut + 0.008 * axe + 0.042 * n, n, 0.033, OR)
    m.boule(haut + 0.009 * axe + 0.065 * n, (0.017, 0.02, 0.013), couleur, ÉMAIL, 12, 7)
    bout = [0.226, 0.251, 0.298, 0.249, 0.223][j]
    m.fut(haut + axe * 0.036, haut + axe * bout, 0.024, 0.021, couleur, GRAVURE, 12)
    spire = []
    for i in range(121):
        d = i / 120
        a = d * 20 * pi
        spire.append(
            haut + axe * (0.059 + (bout - 0.081) * d) + (u * cos(a) + n * sin(a)) * (0.024 - 0.002 * d)
        )
    m.courbe(spire, [0.0034] * len(spire), melange(couleur, 1.926), GRAVURE, 5)
    for t in (0.033, 0.047, bout - 0.024, bout - 0.012):
        m.fut(haut + t * axe, haut + (t + 0.01) * axe, 0.029, 0.028, OR, LAITON, 12)
    m.boule(haut + axe * (bout + 0.019), (0.041, 0.045, 0.04), metal, mat, 14, 9)
    m.boule(haut + axe * (bout + 0.019) + n * 0.037, (0.019, 0.017, 0.011), couleur, ÉMAIL, 11, 6)
    if j == 2:
        # Deux arcs avec léger déport vers la vue extérieure du râtelier.
        for k in (-1, 1):
            t = [
                haut
                + u * k * (0.069 + 0.045 * sin(i * pi / 16)) * (1 - i / 16)
                + axe * (0.023 + 0.18 * i / 16)
                + n * 0.041 * sin(i * pi / 16)
                for i in range(17)
            ]
            m.courbe(t, [0.009] * len(t), OR, LAITON, 8)
