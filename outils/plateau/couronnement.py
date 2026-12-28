"""Interprétation du dernier niveau. Les géométries, entrelacs et vitraux sont originaux."""

from math import cos, sin, tau, pi

from ensembles_blender import anneau, radial
from maillage import (
    V,
    X,
    Y,
    Z,
    rotation,
    melange,
    GRÈS,
    FER,
    BOIS,
    CUIVRE,
    ÉMAIL,
    ÉTOFFE,
    LAITON,
    LAMPE,
    ARDOISE,
    BLOC,
    FEU,
    PLEIN,
)
from ascension_plan import RAYON, MARCHES

NUIT = "363651"
ARGENT = "aaaed4"
OR = "dfb476"
ACIER = "636885"
BRONZE = "b57b45"


def v(x, y, z):
    return V((x, y, z))


def battants(g, o, z, large, hauteur, base):
    grand = large > 2
    origine = v(0, base, z)
    q = origine + Y * hauteur
    rayon = large * 0.5
    # Portes posées ouvertes. Les battants laissent l'axe entièrement libre.
    for s in (-1, 1):
        a = (-1.953 if grand else -0.94) * s
        u, _, n = rotation(a)
        u *= s
        pied = origine + X * rayon * s
        angle = rotation(a)
        centre = pied + u * rayon * 0.5 + Y * hauteur * 0.5
        o.bloc(centre, (rayon, hauteur, 0.243), "61617a", GRÈS, angle)
        for k in (-1, 1):
            t = centre + n * k * 0.143
            for b in (-1, 1):
                o.bloc(t + u * b * (rayon * 0.5 - 0.122), (0.186, hauteur, 0.094), "ab987e", LAITON, angle)
                o.bloc(t + Y * b * (hauteur * 0.5 - 0.143), (rayon, 0.197, 0.09), "8d8078", LAITON, angle)
            for i in range(5):
                m = t + Y * (i - 2) * hauteur * 0.176
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        o.poutre(
                            m + u * sx * rayon * 0.298 + n * k * 0.088,
                            m + Y * sy * hauteur * 0.088 + n * k * 0.088,
                            0.067,
                            "cfad79",
                            LAITON,
                        )
                o.boule(m + n * k * 0.078, (0.107, 0.197, 0.109), "7ea9ce", ÉMAIL, n=8, etages=4)
        t = pied + X * s * 0.315
        o.fut(t, t + Y * hauteur, 0.274, 0.247, ACIER, GRÈS, 12)
        for k in range(5):
            r = t + Y * hauteur * k / 4
            o.fut(r, r + Y * 0.119, 0.365, 0.36, OR, LAITON, 12)
        g.contact.bloc(centre, (rayon, hauteur, 0.28), "ffffff", PLEIN, angle)
        if grand:
            t = origine + X * s * 2.174 + Z * 1.418
            o.fut(t, t + Y * 1.285, 0.463, 0.218, NUIT, FER, 10)
            o.fut(t + Y * 1.104, t + Y * 1.617, 0.187, 0.589, OR, CUIVRE, 12)
            anneau(o, t + Y * 1.533, X, Z, 0.547, 0.085, OR, LAITON, 16)
            for i in range(11):
                m = t + Y * 1.57 + radial(i * 2.39) * 0.258
                o.courbe(
                    [m, m + Y * 0.522, m + Y * g.r.uniform(0.73, 1.34) + Z * 0.13],
                    [0.141, 0.163, 0.012],
                    "ff8127" if i % 2 else "ffd66b",
                    FEU,
                    n=7,
                )
            g.contact.fut(t - Y * 0.09, t + Y * 1.96, 0.417, 0.499, "ffffff", n=8)
            g.eclairer(t + Y * 2.458, "ff9b40", 9.68, 6.24, 2.1)
    o.bloc(q + Y * 0.183, (large + 1.66, 0.541, 1.03), ACIER, GRÈS)
    o.bloc(q + Y * 0.517, (large + 1.88, 0.166, 1.23), OR, LAITON)
    if grand:
        g.decor.bloc(q + Y * 3.1, (19.94, 5.86, 0.391), NUIT, BLOC)
        portail(o, origine)
    else:
        # Deux jambages hauts masquent les côtés du couloir. Les battants
        # s'ouvrent en arrière du nu de maçonnerie, vers la cage d'escalier.
        for s in (-1, 1):
            t = origine + X * 1.956 * s + Z * 0.291
            o.bloc(t + Y * 2.35, (1.844, 4.71, 0.518), "474d70", GRÈS)
            g.contact.bloc(t + Y * 2.35, (1.831, 4.71, 0.518), "ffffff")
            for dx in (1.36, 2.52):
                a = origine + X * dx * s + Z * 0.602
                o.fut(a, a + Y * 6.574, 0.188, 0.161, ACIER, GRÈS, 10)
                for h in (0.287, 4.016, 6.239):
                    o.fut(a + Y * h, a + Y * (h + 0.16), 0.241, 0.258, ARGENT, GRÈS, 10)
            a = t + Z * 0.348
            o.bloc(a + Y * 3.227, (0.612, 6.455, 0.161), NUIT, ARDOISE)
            for k in range(10):
                b = a + Y * (0.078 + k * 0.633) + Z * 0.115
                for d in (-1, 1):
                    o.poutre(b, b + X * d * 0.192 + Y * 0.311, 0.061, ARGENT, LAITON)
                    o.poutre(b + X * d * 0.192 + Y * 0.311, b + Y * 0.611, 0.061, ARGENT, LAITON)
        o.bloc(q + Y * 0.409 + Z * 0.346, (5.522, 0.476, 0.791), ACIER, GRÈS)
        o.bloc(q + Y * 1.331 + Z * 0.142, (4.113, 1.446, 0.318), NUIT, ARDOISE)
        for k in range(3):
            anneau(
                o, q + Y * 1.398 + Z * 0.342, X, Y, 0.781 - 0.231 * k, 0.044, OR if k == 1 else ACIER, LAITON, 22
            )
        for s in (-1, 1):
            a = origine + X * s * 3.644 + Z * 0.191
            o.fut(a, a + Y * 9.878, 0.318, 0.268, ACIER, GRÈS, 12)
            g.poser("Lanterne", a + Y * 2.444 + Z * 0.312, 0.0, 0.974)
            g.eclairer(a + Y * 3.05 + Z * 1.682, "99bdef", 7.88, 2.563)
        for k in range(3):
            a = origine - Z * (1.894 + k * 2.05)
            g.poser("Liernes", a, 0, (1.11, 1.06, 1.0))
        g.eclairer(origine - Z * 3.858 + Y * 2.718, "f8c492", 7.12, 2.28)
    for i in range(9):
        x = (i - 4) * (large + 0.48) * 0.103
        o.boule(q + Y * 0.168 + X * x + Z * 0.557, (0.062, 0.121, 0.076), "e8ce93", LAITON, 6, 3)


def portail(o, p):
    """Intrados lisible depuis le seuil, en retrait des deux braseros."""
    for s in (-1, 1):
        biais = X * s
        # Nef au sud des piliers. Les membrures s'arrêtent aux deux
        # piédroits de la porte, sans entrer dans le passage central.
        for i in range(3):
            t = p + Z * (0.25 + 5.86 * i)
            q = t + biais * 2.757
            o.bloc(q + Y * 3.625, (0.29, 7.36, 0.497), "48506b", GRÈS)
            for h in (0.279, 1.21, 4.013, 5.626, 7.24):
                o.taille_douce(q + Y * h, (0.471, 0.235, 0.651), ARGENT, GRÈS, coupe=0.055)
                o.bloc(q + Y * (h + 0.092), (0.488, 0.031, 0.675), OR, LAITON)
            o.bloc(q - biais * 0.153 + Y * 3.437, (0.059, 4.167, 0.167), NUIT, ARDOISE)
            a = q - biais * 0.163 + Y * 5.614
            b = t + Y * 7.42 + biais * 0.946
            o.poutre(a, b, 0.344, ACIER, GRÈS, 0.414)
            o.poutre(a - Y * 0.179, b - Y * 0.176, 0.083, OR, LAITON)
            for d in (-1, 1):
                u = a + (b - a) * 0.53 + Z * 0.216 * d
                o.fut(u, u + Z * 0.047 * d, 0.183, 0.131, OR, LAITON, 8)
            if s == 1:
                o.bloc(t + Y * 7.511, (5.83, 0.354, 0.444), NUIT, GRÈS)
                o.bloc(t + Y * 7.32, (5.83, 0.039, 0.488), OR, LAITON)
        for k in range(2):
            q = p + Z * (3.174 + 5.86 * k) + biais * 2.866
            o.bloc(q + Y * 3.59, (0.143, 6.99, 5.177), "383f62", ARDOISE)
            for j in range(3):
                u = q + Z * ((j - 1) * 1.58) - biais * 0.098
                for d in (-1, 1):
                    a = u + Z * d * 0.689 + Y * 4.594
                    o.poutre(a, u + Y * 5.775, 0.092, ARGENT, GRÈS)
                    o.poutre(a, u + Z * d * 0.689 + Y * 0.42, 0.09, ARGENT, GRÈS)
                for h in (0.472, 1.128):
                    o.bloc(u + Y * h, (0.116, 0.099, 1.382), OR, LAITON)
                anneau(o, u + Y * 3.248, Z, Y, 0.456, 0.034, OR, LAITON, 24, rayon_v=1.04)
                a = u + Y * 3.248
                o.fut(a, a - biais * 0.062, 0.172, 0.143, "87ccec", ÉMAIL, 8)
        q = p + X * s * 0.387 + Z * 0.687 + Y * 6.811
        for d in (-1, 1):
            o.poutre(q - X * 0.174 * d - Y * 0.217, q + X * 0.174 * d + Y * 0.217, 0.058, "fae6af", LAMPE)
        # Feu latéral, pétales en cuivre et coupes serties.
        q = p + biais * 2.174 + Z * 1.418
        for i in range(10):
            u = radial(tau * i / 10)
            o.courbe(
                [q + Y * 0.93 + u * 0.181, q + Y * 1.492 + u * 0.575, q + Y * 1.882 + u * 0.673],
                [0.078, 0.065, 0.016],
                OR,
                LAITON,
                n=5,
            )
        for h, r in ((0.114, 0.473), (0.88, 0.342), (1.318, 0.432)):
            anneau(o, q + Y * h, X, Z, r, 0.042, "be844b", CUIVRE, 16)


def ruban(o, points, epaisseur, ton, bord):
    """Sertir une bande d'émail à plat, avec deux filets sur les rives."""
    n = len(points)
    profils = []
    for j, p in enumerate(points):
        u = Y.cross(points[(j + 1) % n] - points[j - 1]).normalized()
        profils.append([p + u * e * epaisseur for e in (-1.0, -0.76, 0.76, 1.0)])
    for i, b in enumerate(profils):
        a = profils[i - 1]
        for j in range(3):
            o.face([a[j], b[j], b[j + 1], a[j + 1]], ton if j == 1 else bord, ÉMAIL if j == 1 else LAITON)


def entrelacs(o):
    # Chaque nœud se referme. Aux passages croisés, la branche du dessus
    # garde un filet de métal continu. Hauteur maximale de l'insert 21 mm.
    for j in range(11):
        q = v(0, 0.014, 39.12 - j * 6.92)
        for s in (-1, 1):
            pts = []
            for k in range(120):
                t = tau * k / 120
                x = s * (0.847 + 1.452 * sin(2 * t) + 0.243 * cos(t))
                z = 2.851 * cos(t) + 0.112 * sin(3 * t)
                pts.append(q + X * x + Z * z + Y * (0.0028 * sin(t) + s * 0.0017))
            ruban(o, pts, 0.173, "a15348" if s == 1 else "88483f", "f6dfb6")
        for s in (-1, 1):
            # Deux anses rabattues. Les bandes traversent les boucles
            # précédentes mais s'effacent devant la pierre de taille.
            pts = []
            for k in range(64):
                t = tau * k / 64
                x = 2.225 * cos(t)
                z = s * (1.316 + 0.799 * sin(t) + 0.367 * cos(2 * t))
                pts.append(q + X * x + Z * z + Y * (0.0038 * cos(2 * t) - 0.0006))
            ruban(o, pts, 0.107, "626579", "ddd9c8")
        for s in (-1, 1):
            b = q + Z * s * 3.14
            o.face([b + Z * 0.255, b + X * 0.191, b - Z * 0.255, b - X * 0.191], "e3c289", LAITON)
            o.face(
                [
                    b + Y * 0.002 + Z * 0.174,
                    b + Y * 0.002 + X * 0.103,
                    b + Y * 0.002 - Z * 0.174,
                    b + Y * 0.002 - X * 0.103,
                ],
                "68474b",
                ÉMAIL,
            )
        o.fut(q + Y * 0.004, q + Y * 0.007, 0.281, 0.281, "f6d79d", LAITON, 16)
        o.fut(q + Y * 0.007, q + Y * 0.009, 0.207, 0.19, "537887", ÉMAIL, 12)
        for s in (-1, 1):
            a = q + X * s * 2.713
            for d in (-1, 1):
                c = a + Z * 3.486 * d
                b = a + Z * 0.784 * d - X * 0.128 * s
                o.face([a + X * 0.032, c + X * 0.032, c - X * 0.032, a - X * 0.032], "ddc3a2", LAITON)
                o.face([b + Z * 0.412, b + X * 0.132, b - Z * 0.412, b - X * 0.132], "b6926a", LAITON)


def colonnade(g, o, ailes):
    # Base carrée, trois tronçons de fût et pierre de couronnement. Entre les
    # deux files, la bande de marqueterie reste libre sur les cent mètres.
    for i in range(10):
        z = 38.2 - i * 9.94
        assise = 1.8 if z <= -42 else 0
        for s in (-1, 1):
            t = v(6.71 * s, assise, z)
            h = 11.94 - assise
            g.contact.bloc(t + Y * (h * 0.5), (1.45, h, 1.45), "ffffff")
            for y, d, w, c, mat in (
                (0.119, 0.272, 1.97, "484869", ARDOISE),
                (0.311, 0.146, 1.77, ARGENT, GRÈS),
                (0.483, 0.238, 1.511, ACIER, GRÈS),
                (h - 0.202, 0.41, 1.948, NUIT, GRÈS),
                (h - 0.716, 0.713, 1.603, ARGENT, GRÈS),
            ):
                o.bloc(t + Y * y, (w, d, w), c, mat)
            for k, (a, b, co, r0, r1) in enumerate(
                (
                    (0.527, 1.39, NUIT, 0.766, 0.602),
                    (1.39, h * 0.51, ACIER, 0.566, 0.488),
                    (h * 0.51, h - 0.97, "a6abc8", 0.492, 0.531),
                )
            ):
                o.fut(t + Y * a, t + Y * b, r0, r1, co, GRÈS, n=16, nuance=0.165)
                for j in range(8):
                    u = radial(j * pi / 4)
                    o.fut(t + Y * a + u * r0, t + Y * b + u * r1, 0.038, 0.024, melange(co, 1.23), GRÈS, 6)
            for y, ray, col in [
                (0.666, 0.793, OR),
                (1.331, 0.687, ACIER),
                (h * 0.51, 0.557, OR),
                (h * 0.51 + 0.127, 0.557, NUIT),
                (h - 1.144, 0.74, ARGENT),
                (h - 0.902, 0.76, OR),
            ]:
                o.fut(t + Y * y, t + Y * (y + 0.123), ray, ray * 1.01, col, LAITON if col == OR else GRÈS, n=16)
            a = t + Y * (h - 1.29)
            for dx in (-1, 1):
                o.poutre(a, a + Y * 1.091 + X * dx * 2.13, 0.442, "686782", ARDOISE, 0.523)
            if i < 9:
                q = v(9.934 * s, 0.0, z - 4.97)
                u = Z * 4.86
                base = 5.59 if i == 8 else 4.82
                # Soubassement opaque en pierre à joints fins. La couleur des verrières
                # s'arrête aux impostes, au-dessus du regard et des chapiteaux bas.
                for h, ep, w, teinte in (
                    (base, 0.194, 0.437, ACIER),
                    (base - 0.17, 0.073, 0.345, OR),
                    (0.58, 0.51, 0.243, NUIT),
                ):
                    o.bloc(q + Y * h, (w, ep, 9.94), teinte, LAITON if teinte == OR else GRÈS)
                for k in range(3):
                    a = q + Z * ((k - 1) * 3.11) - X * s * 0.105 + Y * (1.8 if i == 8 else 0.164)
                    hauteur = base - a.y - 0.42
                    o.bloc(a + Y * (hauteur * 0.526), (0.196, hauteur, 2.994), "434662", ARDOISE)
                    for signe in (-1, 1):
                        b = a + Z * 1.392 * signe - X * 0.111 * s
                        o.bloc(b + Y * (hauteur * 0.474), (0.103, hauteur * 0.937, 0.149), ACIER, GRÈS)
                        o.poutre(
                            b + Y * (hauteur * 0.728),
                            a + Y * (hauteur * 0.982) - X * s * 0.111,
                            0.164,
                            ACIER,
                            GRÈS,
                        )
                    o.fut(
                        a + Y * hauteur * 0.625 - X * 0.12 * s,
                        a + Y * hauteur * 0.625 - X * 0.168 * s,
                        0.526,
                        0.49,
                        "575f85",
                        GRÈS,
                        8,
                    )
                    anneau(o, a + Y * hauteur * 0.625 - X * 0.171 * s, Y, Z, 0.422, 0.033, ACIER, LAITON, 12)
                ailes.face(
                    [q - u + Y * base, q + u + Y * base, q + u + Y * 11.83, q - u + Y * 11.83],
                    "bdd6f0",
                    uv=[(0, 0), (1, 0), (1, 1), (0, 1)],
                )
                for dx in (-1, 1):
                    o.bloc(q + Z * dx * 4.91 + Y * 5.81, (0.293, 11.86, 0.336), NUIT, ARDOISE)
                    b = q + Z * dx * 4.655 + Y * 7.9 - X * s * 0.13
                    o.poutre(b, b - Z * dx * 3.08 + Y * 3.31, 0.298, "535477", GRÈS)
            if i % 2 == 0:
                g.eclairer(t - X * s * 1.236 + Y * 4.17, "7799e6" if (i + s) % 3 else "cd8cfa", 12.1, 3.8)
        o.bloc(v(0, 11.695, z), (19.95, 0.669, 0.738), NUIT, ARDOISE)
        o.bloc(v(0, 11.347, z), (19.88, 0.104, 0.129), OR, LAITON)
    for i in range(10):
        z = 38.0 - i * 10.0
        q = v(0, 12.148, z)
        ailes.face(
            [q - 10 * X - 5 * Z, q + 10 * X - 5 * Z, q + 10 * X + 5 * Z, q - 10 * X + 5 * Z],
            "d8ccff",
            uv=[(0, 0), (2, 0), (2, 1), (0, 1)],
        )
        g.eclairer(q - Y * 2.393, ["95b2ff", "ae88dd", "86c6ea"][i % 3], 15.7, 3.14)
    for s in (-1, 1):
        o.bloc(v(6.7 * s, 11.92, -7), (0.476, 0.517, 100), NUIT, ARDOISE)
        for k in (-1, 1):
            t = v(s * 2.868 + k * 0.045, 0.008, 3.0)
            o.bloc(t, (0.042, 0.005, 79.8), OR if k == 1 else "6578a0", LAITON)
    o.bloc(v(0, 0.002, 3.0), (5.831, 0.007, 79.87), "3e4659", ÉMAIL)
    entrelacs(o)
    for j in range(1, 11, 2):
        g.eclairer(v(0, 2.452, 39.12 - j * 6.92), "ada4de", 9.56, 1.42)


def ciselure(o, t):
    """Le fauteuil se lit aussi de profil et de dos en prenant la petite porte."""
    # Velours bombé au-dessus du seuil en pierre et bourrelet de passementerie.
    o.taille_douce(t + Y * 1.381 + Z * 0.218, (2.12, 0.302, 1.936), "823650", ÉTOFFE, k=0, coupe=0.129)
    for s in (-1, 1):
        p = t + X * 0.997 * s + Y * 1.417
        o.fut(p - Z * 0.771, p + Z * 1.27, 0.025, 0.026, "edb667", LAITON, 6)
        for k in range(8):
            b = t + X * s * (0.124 + 0.244 * k) + Y * 0.259 + Z * 1.73
            o.bloc(b, (0.111, 0.044, 0.036), OR, LAITON)
        for d in (-1, 1):
            q = t + X * s * 1.693 + Y * 1.162 + Z * 0.574 * d
            o.taille_douce(q, (0.081, 1.402, 0.927), "28304b", ARDOISE, k=2, coupe=0.027)
            a = q + X * s * 0.051
            anneau(o, a, Y, Z, 0.551, 0.03, OR, LAITON, 24, rayon_v=0.377)
            for x in (-1, 1):
                for y in (-1, 1):
                    o.poutre(a + Y * x * 0.396, a + Z * y * 0.268, 0.048, OR, LAITON)
            o.boule(a, (0.087, 0.266, 0.144), "416473", ÉMAIL, 9, 5)
        for j in range(4):
            q = t + X * (0.417 + 0.477 * j) * s - Z * 1.345
            h = 6.01 - j * 0.541
            for z in (-1, 1):
                p = q + Z * z * 0.262
                o.bloc(p + Y * h * 0.556, (0.197, h * 0.851, 0.041), "434667", GRÈS)
                for k in (-1, 1):
                    o.bloc(p + X * k * 0.164 + Y * h * 0.553, (0.04, h * 0.856, 0.063), "b79361", LAITON)
            for y in (0.63, h - 0.147, h + 0.059):
                o.bloc(q + Y * y, (0.56, 0.087, 0.58), OR, LAITON)
        # Nervures de feuille sous les cabochons des accoudoirs.
        c = t + X * 1.371 * s + Z * 1.219 + Y * 2.087
        for j in range(7):
            u = radial(j * tau / 7)
            o.courbe(
                [c + u * 0.121, c + u * 0.346 + Y * 0.151, c + u * 0.263 + Y * 0.437],
                [0.093, 0.052, 0.009],
                OR,
                LAITON,
                5,
            )
        for z in (-0.717, -1.689):
            q = t + Z * z + Y * 2.612 + X * s * 1.084
            o.bloc(q, (0.082, 4.418, 0.099), OR, LAITON)
    u = t - Z * 1.69 + Y * 3.47
    o.bloc(u, (2.18, 3.892, 0.055), "492d49", ÉMAIL)
    for k in (0, 1, 2):
        anneau(
            o,
            u - Z * 0.037,
            X,
            Y,
            0.672 + k * 0.108,
            0.039,
            "d1b37c" if k != 1 else "495173",
            LAITON,
            32,
            rayon_v=1.29 + k * 0.161,
        )
    for k in range(8):
        a = tau * k / 8
        d = X * cos(a) + Y * 1.75 * sin(a)
        n = X * sin(a) - Y * 1.75 * cos(a)
        p = u - Z * 0.047
        o.face(
            [p + d * 0.078, p + d * 0.366 + n * 0.123, p + d * 0.642, p + d * 0.366 - n * 0.123],
            "ddb574" if k % 2 else "91acc9",
            ÉMAIL,
        )
    o.boule(u - Z * 0.058, (0.196, 0.293, 0.123), "72aeeb", LAMPE, 9, 4)


def fut_helicoidal(o, axe):
    # Le noyau se couvre d'un filet qui monte parallèlement à l'escalier.
    for j in range(2):
        ligne = []
        for i in range(121):
            a = tau * i / 60
            h = i * 0.09 + 0.886 + j * 0.291
            if h > 10.39:
                break
            r = 1.46 - h * 0.006
            ligne.append(axe + Y * h + (X * sin(a) + Z * cos(a)) * r)
        o.courbe(ligne, 0.028 if j else 0.049, "ddbc83", LAITON, 6)
    for j in range(12):
        n, _, u = rotation(j * pi / 6)
        for k in range(6):
            h = 1.57 + 1.46 * k
            r = 1.449 - 0.006 * h
            p = axe + n * r + Y * h
            o.bloc(
                p - n * 0.047, (0.433, 1.262, 0.103), "334269" if (k + j) % 3 else "526083", ARDOISE, (u, Y, -n)
            )
            for s in (-1, 1):
                for t in (-1, 1):
                    o.poutre(
                        p + u * s * 0.18 + n * 0.022, p + Y * t * 0.496 + n * 0.022, 0.041, "ab9e8c", LAITON
                    )
            if (k + j) % 4 == 0:
                o.boule(p + n * 0.018, (0.083, 0.179, 0.083), "8ec4ec", LAMPE, 8, 4)


def estrade(g, o):
    a = v(0, 0, -37)
    b = v(0, 1.8, -42)
    aile = X * 5.5
    g.contact.face([a - aile, a + aile, b + aile, b - aile])
    for i in range(10):
        q = a.lerp(b, (i + 0.5) * 0.1)
        o.bloc(v(0, (q.y + 0.074) / 2, q.z), (11.0, q.y + 0.074, 0.505), "8794ac", GRÈS)
        o.bloc(q + Y * 0.046 + Z * 0.231, (11.0, 0.068, 0.064), ARGENT, GRÈS)
    for s in (-1, 1):
        g.contact.face([a + aile * s, b + aile * s, b + aile * s - Y * 1.91])
        o.poutre(a + aile * s, b + aile * s, 0.179, OR, LAITON)
    # Le couloir de service est sur le même palier que le trône.
    for q, taille in [
        (v(0, 0.897, -49.5), (19.985, 1.806, 15.0)),
        (v(0, 0.897, -60.75), (5.797, 1.806, 7.5)),
        (v(0, 0.897, -70), (10.995, 1.806, 11.0)),
    ]:
        o.bloc(q, taille, "7b819a", BLOC)
        g.contact.bloc(q, taille, "ffffff")
    t = v(0, 1.8, -48.3)
    ciselure(o, t)
    g.contact.bloc(t + Y * 1.73, (3.574, 3.61, 3.379), "ffffff")
    for h, w, d, k, col in (
        (0.112, 4.353, 3.88, 0.224, ACIER),
        (0.297, 3.845, 3.461, 0.151, ARGENT),
        (0.571, 3.444, 3.058, 0.44, NUIT),
        (1.03, 3.114, 2.88, 0.697, "714352"),
    ):
        o.bloc(t + Y * h, (w, k, d), col, GRÈS if h < 0.7 else ÉMAIL)
    for s in (-1, 1):
        q = t + X * 1.371 * s
        o.bloc(q + Y * 1.28, (0.598, 1.465, 2.989), ACIER, ARDOISE)
        o.bloc(q + Y * 2.06, (0.699, 0.213, 3.131), OR, LAITON)
        o.boule(q + Y * 2.274 + Z * 1.219, (0.316, 0.432, 0.341), "80b4d7", ÉMAIL, 12, 6)
        for j in range(4):
            q = t + X * (0.417 + 0.477 * j) * s
            o.bloc(q + Y * (3.46 - j * 0.27) - Z * 1.345, (0.495, 5.29 - 0.539 * j, 0.497), NUIT, ARDOISE)
            o.fut(
                q + Y * (5.904 - 0.541 * j) - Z * 1.343,
                q + Y * (7.03 - 0.715 * j) - Z * 1.343,
                0.285,
                0.019,
                OR,
                LAITON,
                7,
            )
    o.bloc(t + Y * 3.086 - Z * 1.014, (2.435, 4.045, 0.479), "713650", ÉMAIL)
    for rx, ry, col in [(1.031, 1.717, OR), (0.838, 1.397, "ba987a")]:
        anneau(o, t + Y * 3.47 - Z * 0.738, X, Y, rx, 0.053, col, LAITON, 38, rayon_v=ry)
    for j in range(8):
        a = tau * j / 8
        u = X * cos(a) + Y * sin(a)
        q = t + Y * 3.47 - Z * 0.689
        o.poutre(q + u * 0.155, q + u * 0.72, 0.112, OR, LAITON)
    o.boule(t + Y * 3.47 - Z * 0.596, (0.297, 0.338, 0.238), "7bd4ff", LAMPE, 12, 6)
    g.eclairer(t + Z * 3.997 + Y * 4.72, "ffe3a0", 11.0, 4.02)
    g.eclairer(t - Z * 4.084 + Y * 4.8, "949dfa", 9.0, 2.79)
    for s in (-1, 1):
        a = t + X * s * 1.367
        for z in (-1, 1):
            q = a + Z * 1.221 * z
            o.fut(q + Y * 0.354, q + Y * 1.965, 0.267, 0.194, "626782", GRÈS, 9)
            for h in (0.611, 1.66, 1.838):
                o.fut(q + Y * h, q + Y * (h + 0.104), 0.267, 0.29, OR, LAITON, 12)
        for i in range(6):
            q = a + Z * 1.516 + Y * (0.796 + i * 0.177)
            for k in (-1, 1):
                o.poutre(q - X * 0.156 * k, q + X * 0.021 * k + Y * 0.187, 0.049, OR, LAITON)
        for j in range(3):
            q = t + X * (0.533 + j * 0.392) * s + Z * 1.477 + Y * 0.954
            o.boule(q, (0.122, 0.145, 0.074), OR, LAITON, 9, 5)
        for j in range(7):
            a = pi * 0.17 + j * 0.342
            q = t + Y * 3.47 - Z * 0.761 + X * (1.142 * sin(a) * s) + Y * 1.88 * cos(a)
            o.boule(q, (0.084, 0.093, 0.076), OR, LAITON)
    # Repère discret à droite de l'estrade et chemin de retour par le même côté.
    for q, u in ((v(3.43, 1.805, -43.1), -Z), (v(3.43, 1.805, -50.6), -Z), (v(2.23, 1.805, -54.4), -X)):
        g.chevron(q, u)
    g.eclairer(v(3.74, 4.91, -49.0), "a5baff", 10.0, 3.12)


def dernier_seuil(o, p):
    """Le soleil levant, au niveau des mains, puis les deux cornes vers la vallée."""
    for s in (-1, 1):
        u = X * s
        # Panneaux embrevés, moulures et cabochon de l'anneau.
        for h, haut in ((0.809, 0.727), (2.768, 0.267)):
            a = p + Y * h + u * 0.749 + Z * 0.219
            o.taille_douce(a, (1.107, haut, 0.061), "754433", BOIS, k=2, coupe=0.047)
            for k in (-1, 1):
                o.bloc(a + X * 0.561 * k, (0.043, haut + 0.042, 0.082), BRONZE, CUIVRE)
                o.bloc(a + Y * (haut * 0.5 * k), (1.136, 0.043, 0.081), BRONZE, CUIVRE)
            o.bloc(
                a + Z * 0.051,
                (haut * 0.42, haut * 0.42, 0.071),
                "386f79",
                ÉMAIL,
                ((X + Y).normalized(), (Y - X).normalized(), Z),
            )
            o.fut(a + Z * 0.083, a + Z * 0.121, haut * 0.138, haut * 0.076, OR, LAITON, 8)
        b = p + u * 0.352 + Y * 1.259 + Z * 0.237
        o.fut(b, b + Z * 0.051, 0.194, 0.169, NUIT, FER, 12)
        anneau(o, b + Z * 0.073, X, Y, 0.166, 0.019, OR, LAITON, 14)
        o.fut(b + Z * 0.099, b + Z * 0.169, 0.069, 0.056, OR, LAITON, 9)
        for h in (0.48, 2.369, 2.814):
            a = p + u * 1.346 + Y * h + Z * 0.254
            o.fut(a - Y * 0.128, a + Y * 0.126, 0.058, 0.056, ACIER, FER, 8)
            o.bloc(a - u * 0.082, (0.227, 0.061, 0.034), BRONZE, CUIVRE)
        # Socles et cannelures. Le fanal est fixé au fût, en retrait du chemin.
        a = p + u * 1.616
        for h in (0.166, 0.881, 2.661, 2.979):
            o.fut(a + Y * (h - 0.083), a + Y * (h + 0.081), 0.261, 0.254, "bb8847", LAITON, 10)
        o.fut(a - Y * 0.037, a + Y * 0.49, 0.301, 0.238, NUIT, BLOC, 10)
        for k in (-1, 0, 1):
            t = a + X * 0.107 * k + Z * (0.191 - 0.036 * abs(k))
            o.fut(t + Y * 0.511, t + Y * 2.613, 0.028, 0.026, ACIER, FER, 5)
        t = a + Z * 0.305 + Y * 1.933
        o.bloc(t - Z * 0.116, (0.185, 0.196, 0.24), ACIER, FER)
        o.fut(t - Y * 0.219, t + Y * 0.227, 0.101, 0.142, "a5ecea", LAMPE, 7)
        o.fut(t - Y * 0.346, t - Y * 0.204, 0.061, 0.172, OR, LAITON, 7)
        o.fut(t + Y * 0.223, t + Y * 0.37, 0.186, 0.018, OR, LAITON, 7)
        for j in range(5):
            n = radial(j * tau / 5)
            o.fut(t - Y * 0.207 + n * 0.114, t + Y * 0.241 + n * 0.15, 0.013, 0.012, "70472c", FER, 4)
        # Demi-soleil par battant, aucun relief ne traverse la feuillure.
        t = p + Y * 1.989 + Z * 0.276 + u * 0.057
        for j in range(7):
            a = pi * (j + 0.5) / 7
            d = Y * cos(a) + u * sin(a)
            b = t + d * (0.411 if j % 2 else 0.323)
            f = d.cross(Z)
            o.face([t + d * 0.181 + f * 0.044, b, t + d * 0.181 - f * 0.044], OR, LAITON)
        for r in (0.135, 0.179):
            anneau(o, t, Y, u, r, 0.026, OR, LAITON, 12, 0, pi)
        for j in range(12):
            a, b = j * pi / 12, (j + 1) * pi / 12
            o.face(
                [t, t + (Y * cos(a) + u * sin(a)) * 0.149, t + (Y * cos(b) + u * sin(b)) * 0.149],
                "ffcb70",
                LAMPE,
            )
        # Bordures du palier et entretoises sous les deux mains courantes.
        o.bloc(p + Z * 1.607 + u * 1.374 + Y * 0.004, (0.116, 0.012, 2.491), "345476", ÉMAIL)
        o.bloc(p + Z * 1.607 + u * 1.474 + Y * 0.008, (0.029, 0.012, 2.491), OR, LAITON)
        for k in range(4):
            q = p + u * 1.72 + Z * (0.294 + 0.681 * k) + Y * 0.716
            for z in (-1, 1):
                e = q + Y * 0.34 * z
                o.poutre(e, q + Z * 0.234, 0.044, OR, LAITON)
                o.poutre(e, q - Z * 0.234, 0.044, OR, LAITON)
    # Rose de seuil en retrait des anneaux. Les filets affleurent sans relief de marche.
    q = p + Z * 1.539 + Y * 0.011
    for r in (0.323, 0.904, 1.04):
        anneau(o, q, X, Z, r, 0.013, OR, LAITON, 40)
    for k in range(12):
        u, _, n = rotation(k * tau / 12)
        a = q + u * 0.349
        b = q + u * 0.852
        c = q + u * 0.552
        o.face([a, c + n * 0.13, b, c - n * 0.13], "365476" if k % 2 else "8a4037", ÉMAIL)
        o.face([a + Y * 0.003, c + n * 0.036 + Y * 0.002, b + Y * 0.002, c - n * 0.036 + Y * 0.002], OR, LAITON)
    o.fut(q - Y * 0.006, q + Y * 0.003, 0.262, 0.256, "4e7683", ÉMAIL, n=20)


def spirale(g, o):
    axe = v(0, 1.8, -70)
    fut_helicoidal(o, axe)

    # Deux tours de trente marches. La ligne de foulée suit le même rayon
    # dans le plan, dans le maillage de marche et dans le contrôle du moteur.
    def marche(i, r):
        a = tau * i / 30
        return axe + v(r * sin(a), 10.8 * i / MARCHES, r * cos(a))

    o.fut(axe, axe + Y * 10.47, 1.452, 1.389, ACIER, BLOC, 24)
    g.contact.fut(axe, axe + Y * 10.467, 1.51, 1.47, "ffffff", n=20)
    for j in range(7):
        anneau(o, axe + Y * (1.46 * j + 0.843), X, Z, 1.443, 0.132, OR, LAITON, 28)
    for i in range(4):
        u, _, n = rotation(pi * 0.5 * i)
        t = axe - n * 5.396
        for h in (0.82, 5.336, 10.736, 13.964):
            if i == 2 and h < 4.56:
                continue
            o.bloc(t + Y * h, (10.898, 0.208, 0.276), ACIER, GRÈS, (u, Y, n))
            o.bloc(t + Y * (h - 0.139), (10.921, 0.061, 0.274), OR, LAITON, (u, Y, n))
        for s in (-1, 1):
            b = t + u * 2.894 * s
            for j in range(2 if i or s > 0 else 1):
                q = b + Y * (2.936 + j * 5.4)
                for r in (0.711, 0.939):
                    anneau(o, q + n * 0.119, u, Y, r, 0.054, ARGENT if r > 0.9 else OR, LAITON, 20)
                for a in range(4):
                    direction = u * cos(pi * 0.5 * a) + Y * sin(pi * 0.5 * a)
                    o.poutre(q + direction * 0.149, q + direction * 0.992, 0.071, OR, LAITON)
                o.boule(q, (0.181, 0.181, 0.181), "83abc9", LAMPE, 9, 4)
        g.eclairer(t + n * 1.721 + Y * (8.799 if i % 2 else 4.93), "89b2ea", 9.113, 2.339)
    for i in range(MARCHES):
        passe = [marche(i, 1.482), marche(i, 4.633), marche(i + 1, 4.633), marche(i + 1, 1.482)]
        g.contact.face(passe)
        h = axe.y + (i + 0.73) * 0.18
        haut = [v(t.x, h, t.z) for t in passe]
        bas = [t - Y * 0.368 for t in haut]
        o.face(haut, "9daccb", GRÈS)
        o.face(list(reversed(bas)), NUIT, GRÈS)
        for k in range(4):
            o.face([haut[k - 1], haut[k], bas[k], bas[k - 1]], "63708a", GRÈS)
        o.poutre(haut[0] - Y * 0.032, haut[1] - Y * 0.032, 0.079, OR if i % 5 == 0 else ARGENT, LAITON)
        if i % 5 == 1:
            centre = (haut[0] + haut[1] + haut[2] + haut[3]) * 0.25 + Y * 0.019
            u = (haut[2] - haut[1]).normalized()
            n = u.cross(Y)
            for s in (-1, 1):
                a = centre + u * 0.124
                b = centre - u * 0.131 + n * 0.273 * s
                o.face([a, b, b - u * 0.084, a - u * 0.084], "f3cf96", LAITON)
        for r in (RAYON - 1.33, RAYON + 1.289):
            if (r < 2 and i >= 57) or (r > 4 and i < 3):
                continue
            t = marche(i, r)
            b = marche(i + 1, r)
            o.fut(t - Y * 0.09, t + Y * 1.058, 0.064, 0.043, NUIT, FER, 8)
            o.poutre(t + Y * 1.01, b + Y * 1.01, 0.108, OR, LAITON)
            o.poutre(t + Y * 0.42, b + Y * 0.42, 0.068, ACIER, FER)
            g.contact.face([t - Y * 0.171, b - Y * 0.171, b + Y * 1.08, t + Y * 1.08])
            if i % 4 == 0:
                o.boule(t + Y * 1.12, (0.115, 0.165, 0.117), "89d7ee", LAMPE)
        if i % 8 == 4:
            g.eclairer(marche(i, 3.98) + Y * 2.166, "ffcb81" if i % 16 == 4 else "8ecafa", 6.73, 2.18)
    # Le repère épouse la première marche et l'ouverture du garde-corps.
    g.chevron(axe + Z * 3.189 + X * 0.063, X)
    t = axe + Y * 10.8
    for q, taille in [
        (t + Z * 1.606 + X * 1.065 - Y * 0.186, (2.142, 0.372, 5.992)),
        (t - Y * 0.186, (3.587, 0.372, 3.258)),
    ]:
        o.bloc(q, taille, "c0bea8", BLOC)
        g.contact.bloc(q, taille, "ffffff")
    # Vue de sortie dans l'axe du passage nord. Le plan du 002 rétablit le sud.
    # Parapet autour du palier avec retour jusqu'à la main courante.
    for a, b in [
        (v(-1.72, 0, -1.34), v(-1.72, 0, 1.536)),
        (v(-1.72, 0, 1.536), v(-0.736, 0, 1.536)),
        (v(1.727, 0, -1.34), v(1.727, 0, 1.512)),
        (v(1.727, 0, 1.512), v(2.058, 0, 1.512)),
        (v(2.058, 0, 1.512), v(2.058, 0, 4.422)),
        (v(0.017, 0, 4.422), v(2.058, 0, 4.422)),
    ]:
        a += t
        b += t
        g.contact.face([a - Y * 0.257, b - Y * 0.257, b + Y * 1.137, a + Y * 1.137])
        for h in (0.338, 1.087):
            o.poutre(a + Y * h, b + Y * h, 0.129, OR, LAITON)
        for p in (a, b, (a + b) * 0.5):
            o.fut(p, p + Y * 1.148, 0.082, 0.069, ACIER, FER, 8)
            o.boule(p + Y * 1.184, (0.078, 0.101, 0.079), "92cee4", LAMPE, 7, 3)
    g.chevron(t + Z * 1.703 + X * 0.413, -Z)
    t -= Z * 1.215
    o.bloc(t + Y * 1.527, (3.234, 3.114, 0.213), "485870", BLOC)
    g.contact.bloc(t + Y * 1.527, (3.234, 3.114, 0.213), "ffffff")
    for s in (-1, 1):
        for i in range(5):
            o.bloc(
                t + X * s * (0.163 + 0.288 * i) + Y * 1.499 + Z * 0.141,
                (0.269, 2.971, 0.108),
                "8f5536" if i % 2 else "814831",
                BOIS,
            )
        for j in range(3):
            o.bloc(t + X * s * 0.78 + Y * (0.318 + 1.106 * j) + Z * 0.197, (1.542, 0.099, 0.098), OR, LAITON)
        o.fut(t + X * 1.62 * s, t + X * 1.62 * s + Y * 3.397, 0.23, 0.184, ARGENT, GRÈS, 10)
        o.courbe(
            [
                t + Y * 1.874 + Z * 0.266 + X * s * 0.251,
                t + Y * 1.781 + Z * 0.289 + X * s * 0.439,
                t + Y * 1.736 + Z * 0.313 + X * s * 0.592,
                t + Y * 1.791 + Z * 0.333 + X * s * 0.781,
                t + Y * 1.958 + Z * 0.363 + X * s * 1.026,
                t + Y * 2.252 + Z * 0.39 + X * s * 1.15,
            ],
            [0.043, 0.103, 0.128, 0.089, 0.064, 0.011],
            OR,
            LAITON,
            n=9,
        )
    for s in (-1, 1):
        for h in (0.319, 1.426, 2.534):
            for j in range(5):
                o.boule(
                    t + Z * 0.255 + Y * h + X * s * (0.161 + 0.298 * j),
                    (0.047, 0.048, 0.048),
                    "eac68c",
                    LAITON,
                    6,
                    3,
                )
        c = t + Z * 0.312 + X * 0.352 * s + Y * 1.256
        o.boule(c, (0.144, 0.128, 0.077), NUIT, FER, 8, 4)
        anneau(o, c + Z * 0.092 - Y * 0.112, X, Y, 0.123, 0.032, OR, LAITON, 15)
    o.bloc(t + Y * 3.273, (3.756, 0.316, 0.514), ACIER, GRÈS)
    for h in (3.119, 3.456):
        o.bloc(t + Y * h, (3.934, 0.069, 0.624), OR, LAITON)
    for j in range(12):
        b = t + Y * 3.289 + X * (j - 5.5) * 0.274 + Z * 0.27
        o.boule(b, (0.062, 0.088, 0.043), OR, LAITON, 6, 3)
    o.bloc(t + Z * 0.226 + Y * 1.483, (0.019, 2.928, 0.076), "fff0a3", LAMPE)
    o.bloc(t + Z * 0.187 + Y * 3.0, (3.045, 0.046, 0.112), "ffe798", LAMPE)
    dernier_seuil(o, t)
    g.eclairer(t + Z * 0.863 + Y * 2.852 - X * 0.855, "ffe0ac", 5.84, 1.097)
    g.eclairer(t + Z * 1.211 + Y * 1.841 + X * 1.36, "ace5ff", 4.643, 0.84)


def grande_salle(g):
    o = g.lot("Sanctuaire")
    vitrail = g.lot("Vitraux")
    battants(g, o, 43.0, 5.42, 6.51, 0.0)
    colonnade(g, o, vitrail)
    estrade(g, o)
    battants(g, o, -57.0, 2.0, 3.91, 1.8)
    spirale(g, o)
