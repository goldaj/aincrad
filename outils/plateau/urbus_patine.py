"""Petits ouvrages de la maison du nord. Les sept côtés font écho aux ponts."""

from math import cos, sin, tau
from random import Random

from ensembles_blender import anneau
from maillage import (
    X,
    Y,
    Z,
    V,
    BLOC,
    BOIS,
    CUIVRE,
    FER,
    LAITON,
    ÉMAIL,
    TERRE,
    GRÈS,
    VITRE,
    LAMPE,
    melange,
    rotation,
)


def _jarre(o, p, r, s, ton, cassee=False):
    # Profil du pied à l'intérieur du col. La lèvre a une vraie épaisseur.
    profil = [
        (0.741, 0),
        (0.782, 0.07),
        (0.708, 0.117),
        (0.901, 0.457),
        (1.0, 0.823),
        (0.972, 1.016),
        (0.737, 1.259),
        (0.482, 1.361),
        (0.441, 1.59),
        (0.518, 1.62),
        (0.498, 1.719),
        (0.402, 1.719),
        (0.386, 1.54),
        (0.72, 0.79),
        (0.62, 0.27),
        (0.02, 0.22),
    ]
    for i in range(16):
        for j in range(len(profil) - 1):
            if cassee and j >= (
                3 + (i * 17 + i * i) % 4 if 4 < i < 14 else 8 + (i % 3)
            ):
                continue

            def point(k, t):
                rho, h = profil[t]
                a = k * tau / 16
                return p + (X * cos(a) + Z * sin(a)) * rho * r + Y * h * s

            email = j in (2, 5, 8, 9, 10)
            col = "ceb17a" if j in (2, 8, 10) else ("2a6768" if email else ton)
            o.face(
                [point(i, j), point(i, j + 1), point(i + 1, j + 1), point(i + 1, j)],
                melange(col, 0.482 if j >= 11 else 1.0),
                ÉMAIL if email else TERRE,
            )
    if not cassee:
        for i in (-1, 1):
            anneau(
                o,
                p + Y * s * 1.333 + X * 0.703 * i * r,
                X,
                Y,
                r * 0.221,
                r * 0.073,
                ton,
                TERRE,
                10,
                rayon_v=s * 0.277,
            )


def _mobilier(o, a):
    r = Random(28461)
    # Dressoir, assiettes ébréchées et jarres, dans le renfoncement de gauche.
    p = V((-54.135, 3.0, -94.417))
    a.bloc(p + Y * 0.891, (2.06, 1.78, 0.612), "ffffff")
    for s in (-1, 1):
        o.bloc(p + X * s * 0.961 + Y * 0.915, (0.107, 1.831, 0.547), "65432b", BOIS)
        for t in (-1, 1):
            q = p + X * s * 0.957 + Z * 0.248 * t
            o.bloc(q + Y * 0.953, (0.109, 1.927, 0.119), "7b4e2e", BOIS)
            o.fut(q + Y * 1.904, q + Y * 2.013, 0.115, 0.041, "ba8845", CUIVRE, 7)
    for i in range(14):
        o.bloc(
            p + X * (0.143 * (i - 6.5)) + Y * 0.915 - Z * 0.238,
            (0.137, 1.809, 0.054),
            melange("65412b", r.uniform(0.61, 1.141)),
            BOIS,
        )
    for i, h in enumerate((0.21, 0.711, 1.242, 1.771)):
        q = p + Y * h
        o.bloc(q, (2.053, 0.066, 0.671), "784627", BOIS)
        o.bloc(q + Z * 0.318, (2.123, 0.086, 0.061), "9d6336", BOIS)
        if i == 0:
            _jarre(o, q - X * 0.57 + Y * 0.034, 0.213, 0.25, "ba724a")
            _jarre(o, q - X * 0.081 + Y * 0.034, 0.171, 0.221, "b7713e", True)
        elif i == 1:
            for j in range(6):
                b = (
                    q
                    + X * 0.522
                    + Y * (0.039 + 0.05 * j)
                    + Z * (0.068 * sin(j * 0.137))
                )
                o.fut(b, b + Y * 0.052, 0.102, 0.164, "a9c5a1", ÉMAIL, 16)
                anneau(o, b + Y * 0.05, X, Z, 0.16, 0.009, "bc823e", LAITON, 16)
        elif i == 2:
            _jarre(o, q - X * 0.378 + Y * 0.034, 0.139, 0.149, "a75c33")
    _jarre(o, p + Z * 0.81 - X * 0.52, 0.31, 0.327, "ab593b", True)
    _jarre(o, p + Z * 0.757 + X * 0.308, 0.356, 0.449, "a86f49")
    a.bloc(p + Z * 0.79 - X * 0.064 + Y * 0.224, (1.519, 0.463, 0.611), "ffffff")
    # Une croisée obturée par des lames mal jointes laisse entrer le jour.
    q = V((-55.494, 4.76, -92.21))
    o.bloc(q, (0.071, 1.711, 2.087), "263949", VITRE)
    for i in (-1, 1):
        o.bloc(q + Z * i * 1.083, (0.165, 1.912, 0.133), "603e29", BOIS)
        o.bloc(q + Y * i * 0.907, (0.171, 0.119, 2.374), "936f4e", BOIS)
    for i in range(9):
        u = q + Z * ((i - 4) * 0.223)
        o.bloc(u + X * 0.053, (0.039, 1.611, 0.188), "4b8284", ÉMAIL)
        o.bloc(
            u + X * 0.098,
            (0.102, 1.718, r.uniform(0.153, 0.215)),
            melange("8b613d", r.uniform(0.634, 1.213)),
            BOIS,
        )
    for s in (-1, 1):
        o.poutre(
            q + X * 0.171 + Y * s * 0.61 - Z * 0.988,
            q + X * 0.171 + Y * s * 0.414 + Z * 0.974,
            0.111,
            "593a2c",
            BOIS,
        )
        for j in range(3):
            p = q + X * 0.214 + Y * s * (0.589 - 0.071 * j) + Z * (0.704 * j - 0.676)
            o.fut(p, p + X * 0.065, 0.029, 0.026, "50483e", FER, 6)
    o.bloc(q - Y * 0.989, (0.523, 0.083, 2.518), "af8a5a", GRÈS)
    # Rail et marques d'usure de l'ancienne trappe. Garder le jour entièrement libre.
    p = V((-50.0, 3.0, -94.71))
    for h in (0.014, 1.063):
        o.bloc(p - X * 0.456 + Y * h, (1.976, 0.021, 0.063), "66543b", FER)
        for i in range(8):
            b = p - X * (i * 0.247 - 0.384) + Y * h + Z * 0.032
            o.fut(b, b + Z * 0.027, 0.013, 0.012, "b4773d", CUIVRE, 6)
    for s in (-1, 1):
        for j in range(8):
            q = p + X * (s * 0.427) + Y * (0.141 + 0.121 * j)
            o.bloc(q, (0.044, 0.076, 0.033), "b28957", LAITON)
    for j in range(18):
        x = r.uniform(-1.1, 0.19)
        z = r.uniform(0.09, 0.478)
        o.bloc(
            p + X * x + Z * z + Y * 0.004,
            (r.uniform(0.096, 0.486), 0.004, 0.016),
            "754530",
            BOIS,
            rotation(0.121 * sin(j)),
        )


def _reperes(o):
    r = Random(19751)
    for i, (x, z, u, n) in enumerate(
        [
            (-54.0, -101.0, X, Z),
            (-60.0, -108.0, Z, X),
            (-57.0, -112.0, X, -Z),
            (-55.0, -119.0, Z, -X),
            (-51.0, -125.0, X, Z),
            (-46.0, -133.0, Z, X),
        ]
    ):
        p = V((x, -1.0, z))
        for t in (-1, 1):
            q = p + n * 0.643 * t
            if (x + z) % 4:
                o.bloc(
                    p + n * 0.694 * t + Y * 1.197, (0.151, 2.393, 0.151), "724523", BOIS
                )
            for j, h in enumerate((0.113, 1.987)):
                o.bloc(q + Y * h, (0.212, 0.159, 0.217), "654731", FER)
                for k in (-1, 1):
                    b = q + Y * (h + k * 0.039) - n * t * 0.097
                    o.fut(b, b - n * t * 0.042, 0.022, 0.021, "ca9755", LAITON, 6)
            # Une séquence de un à six clous d'ambre repère le coude.
            for j in range(i + 1):
                q = p + n * 0.613 * t + Y * (1.191 + 0.094 * j)
                o.fut(q, q - n * 0.037 * t, 0.043, 0.039, "d79659", CUIVRE, 7)
            for k in range(9):
                q = p + n * r.uniform(0.491, 0.621) * t + u * r.uniform(-1.627, 1.754)
                e = r.uniform(0.032, 0.077)
                o.boule(
                    q,
                    (e, e * 0.685, e * 0.791),
                    r.choice(("825a45", "b38854", "735547")),
                    BLOC,
                    5,
                    3,
                    0.18,
                )
        if (x + z) % 4:
            o.poutre(
                p + Y * 2.369 - n * 0.793,
                p + Y * 2.369 + n * 0.793,
                0.18,
                "754a32",
                BOIS,
            )
        if i in (0, 3, 5):
            q = p + Y * 2.104
            o.fut(q + Y * 0.006, q + Y * 0.191, 0.098, 0.086, "ffcc72", LAMPE, 8)
            anneau(o, q, u, n, 0.121, 0.011, "bd884c", LAITON, 10)
            for j in range(6):
                v = (u * cos(j * tau / 6) + n * sin(j * tau / 6)) * 0.111
                o.fut(q + v, q + Y * 0.166 + v, 0.011, 0.014, "643c24", FER, 5)


def patiner(g):
    o = g.lot("GalerieNord", "Passage de la maison")
    a = g.lot("AppuisGalerie", "Contacts")
    _mobilier(o, a)
    _reperes(o)
