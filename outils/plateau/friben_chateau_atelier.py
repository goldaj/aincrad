"""Appareil de pierre, lancettes, fleurons et flèches du domaine de Friben."""

from math import cos, sin, tau
from fabrique_blender import (
    X,
    Y,
    Z,
    radial as d,
    anneau,
    equerre,
    disque,
    melange,
    cintre,
    GRÈS,
    FER,
    BLOC,
    LAITON,
    ÉMAIL,
    LAMPE,
    ROC,
    ARDOISE,
    VITRE,
)
from granit_blender import cap
from lexio_ville_atelier import solide

PIERRE, LAIT, CRAIE, OMBRE = "e4d8c3", "f7eac5", "eae6d9", "988f84"
SABLE, OR, MIEL, ENCRE = "baa993", "cf9642", "ffdf81", "203558"
ROUGE, VERT, MER, BLEU, AZUR, CIEL = "983445", "3e7973", "508caa", "2456a1", "316db4", "a7dce9"
NOYER, LIN, ROSE, FROID = "654534", "ffddc3", "bc5f54", "c2effa"
VITRAUX = "cour_verre"
TOURS = "cour_fleches"
OBJETS = "cour_objets"
APPUIS = [TOURS, OBJETS]


def blason(o, p, u, r, ton=BLEU, centre=MIEL):
    v = u.cross(Y)
    # Trois pétales enchâssés autour d'une amande, sous une triple couronne.
    points = [
        p + u * r * x + Y * r * h
        for x, h in ((-0.719, 0.78), (-0.661, -0.197), (0.0, -0.987), (0.661, -0.197), (0.719, 0.78))
    ]
    for a, b in zip(points, points[1:] + points[:1]):
        o.face([p + v * 0.193 * r, a, b], ton, ÉMAIL)
        o.poutre(a, b, 0.099 * r, OR, LAITON)
    z = p + v * 0.21 * r
    for s in (-1, 0, 1):
        a = u * s * 0.468 + Y * (1.0 - abs(s) * 0.188)
        w = a.cross(v)
        q = z - Y * 0.334 * r
        b = q + a * (0.917 * r)
        c = q + a * (0.477 * r)
        o.face([q, c + w * 0.146 * r, b, c - w * 0.146 * r], centre, LAITON)
        o.boule(b, (0.072 * r,) * 3, LAIT, ÉMAIL, 6, 3)
    disque(o, z - Y * 0.276 * r, v, 0.162 * r, 0.119 * r, centre, LAMPE, 9)


def rose(o, p, u, r, ton):
    v = u.cross(Y)
    disque(o, p, v, r, 0.168 * r, ENCRE, ÉMAIL, 24)
    z = p + v * 0.11 * r
    anneau(o, z, u, Y, r, 0.061 * r, OR, LAITON, 26)
    for i in range(12):
        a = tau * i / 12
        h = Y * cos(a) + u * sin(a)
        w = h.cross(v)
        q = z + h * 0.236 * r
        t = z + h * 0.93 * r
        for s in (-1, 1):
            o.face([q, z + h * 0.709 * r + w * 0.141 * s * r, t], ton if i % 2 else FROID, VITRE)
        o.poutre(z + h * 0.137 * r, z + h * r, 0.024 * r, OR, LAITON)
    disque(o, z + v * 0.017 * r, v, 0.212 * r, 0.071 * r, OR, LAITON, 12)
    disque(o, z + v * 0.064 * r, v, 0.169 * r, 0.064 * r, MIEL, LAMPE, 11)


def lancette(o, teinte):
    o.bloc(Y * 1.163, (1.247, 2.362, 0.137), ENCRE, BLOC)
    for s in (-1, 1):
        t = X * s * 0.667
        o.bloc(t + Y * 1.178, (0.149, 2.441, 0.284), LAIT, GRÈS)
        o.bloc(X * s * 0.286 + Y * 1.177 + Z * 0.074, (0.479, 2.061, 0.069), teinte, VITRE)
        for j in range(4):
            q = Y * (0.404 + j * 0.457) + X * s * 0.293 + Z * 0.119
            o.poutre(q - X * 0.24 - Y * 0.233, q + X * 0.24 + Y * 0.233, 0.021, OR, LAITON)
            o.poutre(q + X * 0.24 - Y * 0.233, q - X * 0.24 + Y * 0.233, 0.021, OR, LAITON)
        for y in (0.16, 2.213):
            o.bloc(t + Y * y, (0.296, 0.151, 0.41), SABLE, GRÈS)
    t = Y * 2.293
    disque(o, t, Z, 0.639, 0.161, ENCRE, ÉMAIL, 14)
    cintre(o, t, X, Z, 0.661, 0.734, 0.137, 0.327, PIERRE, GRÈS, 11)
    for i in range(3):
        q = t + X * 0.297 * (i - 1) + Y * (0.426 if i == 1 else 0.166) + Z * 0.098
        disque(o, q, Z, 0.146, 0.069, teinte, LAMPE if i == 1 else VITRE, 8)
    o.bloc(Y * 0.006, (1.843, 0.159, 0.616), SABLE, GRÈS)
    o.bloc(Y * 1.114 + Z * 0.106, (0.063, 2.065, 0.083), OR, LAITON)


def fleche(o, c, q, r, h, n=12, style=0):
    """Égout bleu, profil brisé, joints saillants et poinçon de cuivre."""
    profil = [
        (0.0, 1.099),
        (0.058, 1.128),
        (0.094, 0.989),
        (0.327, 0.704),
        (0.35, 0.717),
        (0.711, 0.288),
        (0.746, 0.296),
        (0.919, 0.074),
    ]
    for j in range(n):
        v = d(j * tau / n)
        u = d((j + 1) * tau / n)
        for i, ((ya, ra), (yb, rb)) in enumerate(zip(profil, profil[1:])):
            a, b = q + Y * (h * ya), q + Y * (h * yb)
            t = [a + v * (r * ra), b + v * (r * rb), b + u * (r * rb), a + u * (r * ra)]
            ton = (
                OR
                if i in (0, 5)
                else melange(
                    ("458adb", "62aeec", "366dc9")[(style + j % 2) % 3], 1.0 + 0.139 * cos(j * 2.387)
                )
            )
            o.face(t, ton, LAITON if i in (0, 5) else ARDOISE)
            if j % 2 == 0:
                o.poutre(t[0], t[1], r * 0.026, OR if style else ENCRE, FER)
            if c is not None:
                c.face(t, BLEU, ROC)
    o.fut(q + Y * (h * 0.894), q + Y * h, r * 0.088, r * 0.009, OR, LAITON, 10)
    o.boule(q + Y * (h * 0.931), (r * 0.077,) * 3, MIEL, LAITON, 8, 4)
    disque(o, q, Y, r * 1.087, h * 0.029, OMBRE, GRÈS, n)


def tour(g, k):
    nom = f"Poivriere{k}"
    o = g.lot(TOURS, nom, modele=True)
    c = g.contact(TOURS, nom)
    # Rayon six, corniche à vingt-quatre, girouette à quarante-quatre mètres.
    for lot in (o, c):
        lot.fut(-Y * 7.0, Y * 24.0, 6.0, 6.0, (CRAIE, PIERRE, LAIT)[k], BLOC, 12)
    for h, r, e, ton in (
        (0.49, 6.41, 1.31, SABLE),
        (1.376, 6.25, 0.214, OR),
        (6.169, 6.163, 0.473, PIERRE),
        (12.861, 6.212, 0.77, SABLE),
        (13.348, 6.34, 0.173, OR),
        (21.843, 6.313, 0.749, SABLE),
        (22.616, 6.552, 0.713, PIERRE),
        (23.424, 6.686, 0.924, LAIT),
    ):
        disque(o, Y * h, Y, r, e, ton, GRÈS, 12)
    for j in range(12):
        f = d(tau * j / 12)
        v = d(tau * (j + 0.5) / 12)
        u = Y.cross(v)
        o.fut(f * 5.907 - Y * 0.676, f * 5.907 + Y * 22.411, 0.331, 0.174, LAIT, GRÈS, 7)
        for i, h in enumerate((3.574, 9.087, 17.433)):
            z = v * 5.806 + Y * h
            o.bloc(z, (1.098, 2.896, 0.128), ENCRE, BLOC, equerre(u))
            o.bloc(
                z + v * 0.093,
                (0.818, 2.637, 0.092),
                MIEL if (i + j + k) % 5 == 0 else MER,
                VITRE,
                equerre(u),
            )
            o.bloc(z + v * 0.176, (0.067, 2.728, 0.083), OR, LAITON, equerre(u))
            o.bloc(z - Y * 1.483, (1.536, 0.186, 0.586), SABLE, GRÈS, equerre(u))
            if i == 2:
                cintre(o, z + Y * 1.341, u, v, 0.541, 0.549, 0.156, 0.286, OR, GRÈS, 7)
        if k and j % 2 == 0:
            z = f * 6.128 + Y * 21.368
            o.fut(z - Y * 2.991, z + Y * 1.051, 0.174, 0.913, PIERRE, GRÈS, 9)
            o.fut(z + Y * 1.051, z + Y * (4.026 + k), 1.142, 0.047, AZUR, ARDOISE, 8)
            disque(o, z + Y * 1.118, Y, 1.18, 0.144, OR, LAITON, 8)
    fleche(o, c, Y * 23.831, 6.471, 20.169, style=k)
    g.ajouter(TOURS, o, c)


def banque(g):
    for k, ton in enumerate((MER, MIEL, FROID)):
        o = g.lot(VITRAUX, f"Lancette{k}", modele=True)
        lancette(o, ton)
        g.ajouter(VITRAUX, o)
        o = g.lot(VITRAUX, f"Rose{k}", modele=True)
        rose(o, Y * 0.0, X, 1.0, ton)
        g.ajouter(VITRAUX, o)
        o = g.lot(VITRAUX, f"Armes{k}", modele=True)
        blason(o, Y * 0.0, X, 1.0, (BLEU, ROUGE, VERT)[k])
        g.ajouter(VITRAUX, o)
        tour(g, k)
    o = g.lot(VITRAUX, "Torche", modele=True)
    o.bloc(Z * 0.099, (0.249, 1.117, 0.171), ENCRE, FER)
    o.poutre(Z * 0.136 - Y * 0.453, Z * 0.626 + Y * 0.053, 0.065, OR, LAITON)
    t = Z * 0.611 + Y * 0.167
    o.fut(t, t + Y * 0.511, 0.156, 0.23, MIEL, LAMPE, 7)
    for y, r in ((0.038, 0.179), (0.463, 0.253)):
        disque(o, t + Y * y, Y, r, 0.087, OR, LAITON, 7)
    o.fut(t + Y * 0.509, t + Y * 0.812, 0.314, 0.043, ENCRE, FER, 7)
    g.ajouter(VITRAUX, o)
    o = g.lot(OBJETS, "Banc", modele=True)
    c = g.contact(OBJETS, "Banc")
    for s in (-1, 1):
        t = X * 1.116 * s
        o.bloc(t + Y * 0.272, (0.212, 0.493, 0.789), SABLE, GRÈS)
        o.bloc(t + Y * 0.651 - Z * 0.264, (0.169, 0.791, 0.189), ENCRE, FER)
        o.bloc(t + Y * 0.635, (0.158, 0.198, 0.842), OR, LAITON)
    solide(o, c, Y * 0.491, (2.842, 0.189, 0.779), LAIT, GRÈS)
    solide(o, c, Y * 0.897 - Z * 0.336, (2.716, 0.392, 0.148), NOYER, BLOC)
    c.bloc(Y * 0.256, (2.627, 0.512, 0.728), SABLE, GRÈS)
    g.ajouter(OBJETS, o, c)


def flanc(g, nom, p, face, e=1.0, distance=0):
    g.pose(VITRAUX, nom, p, cap(Y.cross(face)), e, distance)


def lanterne(g, p, face):
    flanc(g, "Torche", p, face)
    g.eclairer(p + face * 0.924 + Y * 0.42, MIEL, 7.36, 1.42)
