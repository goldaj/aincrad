"""Grès, cuivre et émaux de la place d'Urbus. Les dimensions viennent du plan 002."""

from math import cos, sin, tau, pi

from ensembles_blender import anneau
from maillage import X, Y, Z, BLOC, GRÈS, LAITON, ÉMAIL, GRAVURE, LAMPE, ARDOISE, CUIVRE, rotation


def baies(g):
    """Une baie entière réemployée sur les deux bas-côtés et sur le fronton."""
    o = g.modele("Ogive")
    o.bloc(Y * 5.173 - Z * 0.129, (1.83, 6.968, 0.411), "244057", ÉMAIL)
    for s in (-1, 1):
        col = "6893aa" if s == 1 else "60a49b"
        o.bloc(X * 0.45 * s + Y * 5.19 + Z * 0.094, (0.761, 6.641, 0.043), col, GRAVURE)
        t = X * 0.438 * s + Z * 0.165
        for j in range(5):
            q = t + Y * (2.614 + j * 1.26)
            u = X * 0.33
            v = Y * 0.61
            o.face([q - u, q - v, q + u, q + v], "b1d0b1" if j % 2 else "72a8bd", GRAVURE)
            for k in (-1, 1):
                o.poutre(q + v * k, q - u, 0.043, "d3a656", LAITON)
                o.poutre(q + v * k, q + u, 0.043, "d3a656", LAITON)
        for k in (0.843, 1.006):
            o.bloc(X * k * s + Y * 5.2 + Z * 0.11, (0.121, 7.23, 0.243), "e5bd7b", GRÈS)
        anneau(o, t + Y * 8.373, X, Y, 0.331, 0.059, "e8bb64", LAITON, 12, 0, pi)
    for h in (1.557, 4.87, 8.761):
        o.bloc(Y * h + Z * 0.09, (2.37, 0.19, 0.455), "e6c18a", GRÈS)
    t = Z * 0.125 + Y * 8.812
    for j in range(12):
        a, b = j * pi / 12, (j + 1) * pi / 12
        o.face(
            [t, t + X * cos(a) + Y * sin(a), t + X * cos(b) + Y * sin(b)],
            "6095a8" if j % 2 else "e5b34f",
            GRAVURE,
        )
    anneau(o, t, X, Y, 0.939, 0.069, "d89f43", LAITON, 20, 0, pi)
    o.bloc(Y * 5.209 + Z * 0.173, (0.127, 7.048, 0.13), "c18a42", LAITON)
    o.fut(t - Z * 0.012, t + Z * 0.191, 0.231, 0.173, "ffc56b", LAITON, 10)
    o.fut(t + Z * 0.177, t + Z * 0.23, 0.177, 0.133, "a3f6ea", LAMPE, 10)


def rosace(o, p, r=1.0):
    """Vitrail pris dans une feuillure de pierre, puis meneaux sur le verre."""
    face = p - X * 0.127
    o.fut(p + X * 0.267, face, 2 * r, 1.97 * r, "304554", ÉMAIL, n=32)
    for rayon, ep, ton, mat in [
        (1.99, 0.129, "f4ce90", GRÈS),
        (1.786, 0.067, "db9e4e", LAITON),
        (0.41, 0.069, "fbde8f", LAITON),
    ]:
        anneau(o, face - X * 0.036, Z, Y, rayon * r, ep * r, ton, mat, 32)
    for j in range(12):
        a = tau * j / 12
        u = (Z * sin(a) + Y * cos(a)) * r
        n = (Y * sin(a) - Z * cos(a)) * r
        b = face - X * 0.035
        coins = [b + u * 0.318, b + u * 0.908 + n * 0.243, b + u * 1.589, b + u * 0.908 - n * 0.243]
        col = ["f3b354", "92d8c6", "4a7fa9"][j % 3]
        o.face(coins, col, GRAVURE)
        for k, t in enumerate(coins):
            o.fut(t, coins[k - 1], r * 0.043, r * 0.043, "f9d79c", LAITON, 5, cap=False)
        t = b + u * 1.548 + n * 0.403
        o.fut(t, t - X * 0.093, 0.151 * r, 0.139 * r, "6eccc9" if j % 2 else "ffd682", GRAVURE, 6)
    o.fut(face - X * 0.047, face - X * 0.264, 0.37 * r, 0.214 * r, "9efbff", LAMPE, n=12)


def sanctuaire(g, o, p):
    baies(g)
    q = p - X * 9.71
    rosace(o, q + Y * 9.04)
    # Tympan sous l'arc du portail et main courante des deux vantaux.
    t = q - X * 0.486 + Y * 4.515
    for j in range(14):
        a, b = j * pi / 14, (j + 1) * pi / 14
        u = Z * cos(a) + Y * sin(a)
        v = Z * cos(b) + Y * sin(b)
        o.face([t, t + u * 2.159, t + v * 2.159], "417081" if j % 2 else "38605d", GRAVURE)
        o.fut(t, t + u * 2.178, 0.046, 0.032, "e3b165", LAITON, 5)
    anneau(o, t - X * 0.022, Z, Y, 1.753, 0.069, "dbae62", LAITON, 28, 0, pi)
    for h, large, ep, teinte in (
        (0.49, 0.498, 0.6, "daa86b"),
        (5.15, 0.42, 0.42, "d09045"),
        (10.96, 0.513, 0.599, "d5af6f"),
        (11.25, 0.182, 0.651, "68918e"),
    ):
        if h < 6:
            for s in (-1, 1):
                o.bloc(q + Z * 4.991 * s + Y * h, (ep, large, 3.911), teinte, GRÈS)
        else:
            o.bloc(q + Y * h, (ep, large, 13.89), teinte, GRÈS if h != 11.25 else ÉMAIL)
    # L'entrée de bois doit rester devant la plinthe et les deux bandeaux.
    for s in (-1, 1):
        axe = p + Z * s * 6.19 - X * 8.21
        for k in range(1, 5):
            z = s * 7.215
            g.poser("Ogive", p + Z * z + X * ((k - 2) * 3.38), 0 if s == 1 else pi)
        for k in range(5):
            a = p + Z * s * 7.09 + X * ((k - 1.5) * 3.38)
            o.bloc(a + Y * 4.475, (0.711, 8.951, 1.06), "c79866", BLOC)
            for h in (0.84, 4.661, 8.971):
                o.bloc(a + Y * h, (0.837, 0.261, 1.283), "ebc480", GRÈS)
            o.poutre(a + Y * 9.11 + Z * s * 0.43, a + Y * 10.15 - Z * s * 0.21, 0.48, "d5a261", GRÈS, 0.821)
            g.corps(a + Y * 3.93, (0.796, 8.04, 1.1))
        # Deux baies d'émail sur les écoinçons de la porte.
        t = q + Z * 3.809 * s - X * 0.093
        g.poser("Ogive", t + Y * 0.093, pi / 2, (0.618, 1.041, 0.831))
        for k in (-1, 1):
            a = t + Z * 0.895 * k
            o.fut(a, a + Y * 10.596, 0.211, 0.157, "ebc07f", GRÈS, 9)
            for h in (0.529, 1.18, 5.25, 10.43):
                o.fut(a + Y * h, a + Y * (h + 0.193), 0.248, 0.269, "c59052", LAITON, 8)
        # Ressaut de pierre, abat-sons et couverture à côtes de cuivre.
        g.appuis.fut(axe - Y * 0.126, axe + Y * 14.94, 1.713, 1.579, "ffffff", n=10)
        for h in (1.59, 5.32, 10.94, 11.63, 15.167):
            o.fut(axe + Y * h, axe + Y * (h + 0.126), 1.793, 1.837, "ad7548", CUIVRE, 10)
        for j in range(10):
            u, _, n = rotation(tau * (j + 0.5) / 10)
            o.bloc(axe + u * 1.47 + Y * 13.425, (0.117, 2.13, 0.436), "254659", ÉMAIL, (u, Y, n))
            for k in (-1, 1):
                a = axe + u * 1.547 + n * k * 0.235
                o.fut(a + Y * 12.23, a + Y * 14.502, 0.065, 0.052, "f3c885", GRÈS, 6)
            a = axe + u * 2.07 + Y * 15.464
            o.fut(a, axe + Y * 19.79, 0.075, 0.026, "db9952", CUIVRE, 6)
        o.fut(axe + Y * 19.411, axe + Y * 20.363, 0.11, 0.056, "d29c4d", LAITON, 7)
        o.boule(axe + Y * 19.86, (0.23, 0.259, 0.23), "ffdd89", LAITON, 9, 5)
        for j in range(12):
            b = p + X * (j - 5.5) * 1.78
            o.poutre(b + Y * 15.586, b + Z * (7.68 * s) + Y * 11.667, 0.136, "68949d", ARDOISE)
        u = q + Y * 15.17
        v = q + Z * 7.07 * s + Y * 11.584
        o.poutre(u, v, 0.356, "c48843", CUIVRE, 0.426)
        for j in range(8):
            b = u.lerp(v, (j + 0.36) / 8)
            o.bloc(b - Y * 0.29, (0.473, 0.451, 0.306), "f1c992", GRÈS)
    o.fut(p - X * 10.231 + Y * 15.46, p + X * 10.231 + Y * 15.46, 0.236, 0.237, "9e683d", CUIVRE, 10)
    for j in range(3):
        t = q - X * 0.021 + Y * (12.23 + 0.659 * (j == 1)) + Z * ((j - 1) * 1.249)
        o.fut(t + X * 0.41, t - X * 0.115, 0.487, 0.455, "4a7d84", ÉMAIL, 8)
        anneau(o, t - X * 0.13, Y, Z, 0.461, 0.058, "f9d384", LAITON, 12)
        o.fut(t - X * 0.13, t - X * 0.2, 0.184, 0.107, "9ee5df", GRAVURE, 7)


def arche(o, p):
    """Sept cabochons sur les deux faces, axe de passage laissé libre."""
    for s in (-1, 1):
        face = p + Z * s * 0.871
        a = face + Y * 3.4
        for k in range(56):
            u = pi * (k + 0.5) / 56
            d = X * cos(u) + Y * sin(u)
            v = Y * cos(u) - X * sin(u)
            o.bloc(a + d * 3.021, (0.553, 0.156, 0.066), "336471" if k % 4 else "578388", ÉMAIL, (d, v, Z))
        for k in range(7):
            u = pi * (k + 1) / 8
            d = X * cos(u) + Y * sin(u)
            v = Y * cos(u) - X * sin(u)
            t = a + d * 3.047 + Z * s * 0.081
            anneau(o, t, d, v, 0.281, 0.048, "e5aa54", LAITON, 12, rayon_v=0.221)
            for h in (-1, 1):
                b = t + v * (0.361 * h)
                o.bloc(
                    b, (0.136, 0.129, 0.094), "f5d992", LAITON, ((d + v).normalized(), (v - d).normalized(), Z)
                )
        for k in (-1, 1):
            t = face + X * 3.015 * k
            for z in (-1, 1):
                b = t + X * 0.381 * z
                o.fut(b + Y * 0.292, b + Y * 2.957, 0.079, 0.062, "e3b56c", LAITON, n=7)
            for y in (0.491, 2.724):
                b = t + Y * y
                o.bloc(b, (0.838, 0.247, 0.152), "38657a", ÉMAIL)
                for j in range(5):
                    w = b + X * (j - 2) * 0.164 + Z * 0.096 * s
                    o.bloc(w, (0.079, 0.077, 0.054), "f3c776", LAITON)
        o.bloc(a + Y * 3.386 - Z * 0.121 * s, (1.084, 0.144, 0.372), "b08b58", GRÈS)
        for j in range(7):
            t = a + Y * 3.39 + X * (j - 3) * 0.153
            o.fut(t, t + Y * (0.174 + 0.281 * (1 - abs(j - 3) / 3)), 0.092, 0.036, "e5aa54", LAITON, 6)
