"""Le croissant sur l'enseigne se retrouve sur la galerie et sur le petit lanternon."""

from math import cos, sin, pi, tau
import random

from maillage import (
    BOIS,
    GRAVURE,
    GRÈS,
    LAITON,
    ÉMAIL,
    CUIVRE,
    ÉTOFFE,
    CHAUX,
    VITRE,
    Lot,
    X,
    Y,
    Z,
    V,
    rotation,
)
from maisons import lampe, jardiniere, enseigne
from ornements import garde_corps, grappe
from comptoir import macrame

BOIS_NOIR = "492830"
PIN = "8b5134"
BLOND = "ce9458"
OR = "fbd697"
LAQUE = "145354"
FER = "483d42"
CELADON = "378579"
PATINE = "4e9981"
BRUNI = "955537"


def croissant(m, p, r, t=Z):
    """Deux arcs circulaires concaves raccordés aux pointes de la lune."""
    u = Y.cross(t).normalized()

    def point(a, c):
        return p + r * (u * (cos(a) + c) + Y * sin(a))

    for j in range(32):
        a, b = [pi * (0.331 + i * 1.338 / 32) for i in (j, j + 1)]
        x, y = point(a, 0), point(b, 0)
        a, b = [pi * (0.5 + i / 32) for i in (j, j + 1)]
        z, w = point(b, 0.424), point(a, 0.424)
        for k in (-1, 1):
            face = [e + t * (k * 0.071 * r) for e in [x, y, z, w]]
            m.face(face[::k], OR, LAITON)
        for c, d in [(x, y), (z, w)]:
            m.face(
                [c + t * 0.071 * r, c - t * 0.071 * r, d - t * 0.071 * r, d + t * 0.071 * r], BRUNI, CUIVRE
            )
    etoile = p + (u * 0.404 + Y * 0.126 + t * 0.116) * r
    for i in range(8):
        a, b = [tau * j / 8 for j in (i, i + 1)]
        s, h = (0.492, 0.124) if i % 2 == 0 else (0.124, 0.492)
        m.face(
            [
                etoile + t * 0.064 * r,
                etoile + (u * cos(a) + Y * sin(a)) * s * r,
                etoile + (u * cos(b) + Y * sin(b)) * h * r,
            ],
            OR,
            LAITON,
        )


def clocheton(m, h):
    c = Y * h

    def rond(y, z, r, s, ton, mat=GRAVURE):
        m.fut(c + Y * y, c + Y * z, r, s, ton, mat, n=8, angle=pi / 8)

    rond(-1.144, 0.437, 0.981, 0.956, "f9d99d", CHAUX)
    rond(0.332, 0.43, 1.171, 1.24, BOIS_NOIR)
    rond(0.43, 0.468, 1.23, 1.219, OR, LAITON)
    rond(0.472, 0.612, 1.137, 1.107, PIN)
    rond(0.57, 0.646, 1.161, 1.201, CELADON)
    rond(0.64, 1.884, 0.939, 0.947, "385c74", VITRE)
    rond(1.831, 2.038, 1.293, 1.279, BOIS_NOIR)
    rond(1.867, 1.954, 1.333, 1.328, OR, LAITON)
    for i in range(8):
        u, _, v = rotation(tau * i / 8)
        q = c + u * 0.903
        m.bloc(q + 1.23 * Y, (0.062, 1.222, 0.063), BLOND, BOIS)
        for dy in [1.046, 1.559]:
            m.poutre(q + dy * Y - 0.4 * v, q + dy * Y + 0.4 * v, 0.054, OR, LAITON)
        q += 0.392 * v
        m.fut(q + 0.595 * Y, q + 1.85 * Y, 0.092, 0.064, PIN, BOIS, 10)
        for dy, r in [(0.69, 0.146), (0.811, 0.119), (1.644, 0.119), (1.771, 0.141)]:
            m.fut(q + Y * dy, q + (dy + 0.073) * Y, r, r, BLOND, BOIS, 10)
        m.poutre(q + Y * 1.402, q + Y * 1.837 + 0.286 * u + 0.137 * v, 0.069, BLOND)
    profil = [
        (1.983, 1.487),
        (2.097, 1.48),
        (2.149, 1.27),
        (2.303, 1.009),
        (2.548, 0.773),
        (2.97, 0.528),
        (3.451, 0.338),
        (3.824, 0.189),
        (4.113, 0.094),
    ]
    for j, ((h, r), (y, s)) in enumerate(zip(profil, profil[1:])):
        rond(h, y, r, s, [LAQUE, BRUNI, CELADON, PATINE, LAQUE, CELADON, PATINE, LAQUE][j], CUIVRE)
    for i in range(8):
        u = rotation(pi / 8 + tau * i / 8)[0]
        m.courbe([c + u * r + Y * y for y, r in profil], 0.042, BRUNI, LAITON, 8)
    for y, r in [(2.149, 1.307), (2.548, 0.807), (3.451, 0.366), (3.98, 0.166)]:
        rond(y - 0.016, y + 0.026, r, r * 0.974, OR, LAITON)
    m.fut(c + Y * 3.864, c + Y * 4.729, 0.065, 0.028, BRUNI, LAITON, 12)
    m.boule(c + Y * 4.177, (0.121, 0.171, 0.121), OR, LAITON, 16, 10)
    croissant(m, c + Y * 4.922, 0.432)
    # Flamme de tissu au vent sous le fleuron. Poids nul à la hampe.
    for i in range(16):
        for j in range(4):

            def ruban(k, v_coord):
                return c + V(
                    (
                        1.791 * k,
                        4.27 + 0.388 * v_coord * (1.0 - 0.919 * k) - 0.129 * sin(pi * k),
                        0.261 * sin(8.7 * k) * (1.0 + 0.118 * v_coord),
                    )
                )

            a, b = i / 16, (i + 1) / 16
            u, v = j / 4, (j + 1) / 4
            m.face(
                [ruban(a, u), ruban(b, u), ruban(b, v), ruban(a, v)],
                OR if j == 3 else LAQUE,
                ÉTOFFE,
                [(a, u), (b, u), (b, v), (a, v)],
                [0.197 * a, 0.197 * b, 0.197 * b, 0.197 * a],
            )


def colonne(m, pied):
    m.obstacle(pied + Y * 1.807, (0.323, 3.664, 0.323), etiquette="Auberge-pilier")
    m.taille_douce(pied + 0.226 * Y, (0.407, 0.475, 0.407), "ffe5b6", GRÈS, coupe=0.054)
    m.taille_douce(pied + 1.931 * Y, (0.231, 2.987, 0.231), PIN, GRAVURE, coupe=0.043)
    for y, t, e, c in [
        (0.447, 0.381, 0.111, BLOND),
        (0.527, 0.33, 0.06, OR),
        (0.628, 0.304, 0.133, BOIS_NOIR),
        (0.743, 0.266, 0.042, BRUNI),
        (2.57, 0.289, 0.067, BRUNI),
        (2.696, 0.319, 0.14, BOIS_NOIR),
        (2.783, 0.348, 0.053, OR),
        (3.12, 0.391, 0.121, PIN),
        (3.245, 0.456, 0.157, BLOND),
    ]:
        m.taille_douce(pied + y * Y, (t, e, t), c, LAITON if c in [OR, BRUNI] else GRAVURE, coupe=0.035)
    for i in (-1, 1):
        m.poutre(pied + V((0.073 * i, 0.843, 0.113)), pied + V((0.073 * i, 2.526, 0.113)), 0.016, BLOND)
        for y in (0.607, 2.679, 3.227):
            q = pied + Y * y + Z * (0.152 if y < 3 else 0.223)
            m.fut(q, q + 0.021 * Z, 0.033, 0.026, OR, LAITON, 8)
    m.poutre(pied + Y * 2.347, pied + Y * 3.297 - Z * 0.816, 0.13, PIN)
    q = pied + Y * 1.62 + Z * 0.118
    m.taille_douce(
        q,
        (0.119, 0.119, 0.022),
        BRUNI,
        LAITON,
        ((X + Y).normalized(), (Y - X).normalized(), Z),
        k=2,
        coupe=0.013,
    )
    m.boule(q + 0.017 * Z, (0.037, 0.041, 0.018), CELADON, ÉMAIL, 9, 5)


def arcade(m, p, demi):
    def cintre(x):
        return p + X * (demi * x) + Y * (2.371 + 0.88 * max(0.0, 1.0 - x * x) ** 0.57)

    for h, e, c in [(0.0, 0.157, BOIS_NOIR), (-0.082, 0.071, BLOND), (-0.159, 0.022, OR)]:
        points = [cintre(-1.0 + i / 16) + Y * h for i in range(33)]
        m.courbe(points, e * 0.51, c, GRAVURE if c != OR else LAITON, 9)
    for s in (-1, 1):
        q = cintre(0.905 * s)
        m.poutre(q, p + Y * 3.292 + X * (0.793 * s * demi), 0.109, PIN)
        q = cintre(0.699 * s)
        m.poutre(q, p + Y * 3.367 + X * (0.615 * s * demi), 0.071, PIN)
        q = p + Y * 2.997 + X * (s * 0.861 * demi) + Z * 0.101
        m.fut(q, q + Z * 0.024, 0.134, 0.137, BRUNI, CUIVRE, n=16)
        m.fut(q + Z * 0.025, q + Z * 0.032, 0.104, 0.082, CELADON, ÉMAIL, n=12)
    m.courbe([p + 3.217 * Y, p + Y * 3.131, p + Y * 3.023], 0.029, BRUNI, LAITON, 9)
    lampe(m, p + Y * 2.711, 0.884)


def galerie(profil, materiaux):
    plan = next(b for b in profil["batis"] if b["type"] == "auberge")
    x, z, w, d, a = plan["plan"]
    m = Lot("Maisonnee_Croissant", (x, plan["sol"], z), a, "Menuiserie")
    v = Lot("Fleurs_Galerie", m.centre, a, "Jardinières")
    rng = random.Random("bain de lune")
    b = d * 0.5 - plan.get("retrait", 0.68)
    clocheton(m, plan["faite"])
    p = Z * (b + 1.733)
    # Sommier, lambourdes puis planches débordantes. Quatre piliers descendent au sol.
    rangs = [-7.028, -2.163, 2.163, 7.028]
    for pos in rangs:
        colonne(m, p + X * pos)
    for x0, x1 in zip(rangs, rangs[1:]):
        centre = p + X * (x0 + x1) * 0.5
        arcade(m, centre, (x1 - x0) * 0.5)
    for z in (0.092, 0.663, 1.41, 1.803):
        m.taille_douce(p + Y * 3.385 - Z * z, (14.821, 0.198, 0.176), PIN, BOIS, k=0)
    for i in range(-13, 14):
        m.taille_douce(p + X * (0.559 * i) + Y * 3.488 - Z * 0.736, (0.137, 0.16, 2.245), BLOND, BOIS, k=2)
    for i in range(9):
        m.taille_douce(
            p + Z * (0.222 * i - 1.621) + Y * 3.603, (14.828, 0.111, 0.218), PIN, BOIS, k=0, coupe=0.008
        )
    for y, d, c in [
        (3.376, 0.223, BOIS_NOIR),
        (3.503, 0.263, OR),
        (3.576, 0.246, LAQUE),
        (3.681, 0.27, BLOND),
    ]:
        m.taille_douce(p + Z * d + Y * y, (14.952, 0.115, 0.213), c, GRAVURE if c != OR else LAITON, k=0)
    q = p + Y * 3.657 + Z * 0.178
    for i, (gauche, droite) in enumerate(zip(rangs, rangs[1:])):
        garde_corps(
            m, q + X * (gauche + droite) * 0.5, 1, droite - gauche, 1.018, 0.162 if i == 1 else 0.0, i != 1
        )
    for s in (-1, 1):
        u = q + X * 7.028 * s
        m.poutre(u + Y * 1.018, u + Y * 1.018 - Z * 1.899, 0.139, PIN)
        for i in range(7):
            m.poutre(u - Z * (0.236 * i), u + Y * 1.018 - Z * (0.236 * i), 0.087, BLOND)
        u = q + X * (s * 4.52) + Y * 0.672 + Z * 0.198
        for i in (-1, 1):
            jardiniere(m, v, u + X * 0.766 * i, 1, rng)
        grappe(v, u - Y * 0.058 + Z * 0.128, X, Z, rng, 0.837, s < 0)
        grappe(v, u + X * s * 1.562 + Y * 0.129, X, Z, rng, 0.723, s > 0)
        macrame(v, p + X * (s * 6.342) + Y * 3.236 + Z * 0.269, s, rng.uniform(0.904, 1.107), rng)
    q += Y * 0.586 + Z * 0.305
    m.fut(q - Z * 0.077, q + Z * 0.036, 0.614, 0.61, BRUNI, CUIVRE, 40)
    m.fut(q + Z * 0.031, q + Z * 0.068, 0.562, 0.524, LAQUE, ÉMAIL, 40)
    croissant(m, q + Z * 0.09, 0.398)
    for i in range(16):
        u = tau * i / 16
        m.boule(q + V((cos(u) * 0.532, sin(u) * 0.532, 0.073)), (0.026, 0.026, 0.026), OR, LAITON, 7, 5)
    t = p + X * 7.035
    m.poutre(t + Y * 3.093, t + Y * 3.093 + Z * 1.691, 0.128, BOIS_NOIR)
    m.poutre(t + Y * 2.434, t + Y * 3.052 + Z * 0.815, 0.089, BLOND)
    enseigne(m, t + Z * 1.083 + Y * 2.542, "auberge", LAQUE)
    m.finir(materiaux)
    v.finir(materiaux)
