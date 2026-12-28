"""Les quatre volées de la falaise et les bouches de la mesa au deuxième plateau."""

from math import cos, sin, pi, tau
from random import Random

from ensembles_blender import anneau, radial
from maillage import (
    X,
    Y,
    Z,
    rotation,
    melange,
    BLOC,
    GRÈS,
    CUIVRE,
    LAITON,
    ÉMAIL,
    ROC,
    MOUSSE,
    PETALE,
    FER,
    LAMPE,
)
from urbus_flore import feuille

PIERRE = "d6b485"
BRONZE = "b37b44"


def claveaux(o):
    """Intrados sous la ligne de pente. Chaque extrémité porte sur une pile."""

    def bas(t):
        return X * (16 * t) - Y * (1.16 + 8 * t + 2.55 * (1.0 - sin(pi * t) ** 0.66))

    for j in range(24):
        t, f = j / 24, (j + 1) / 24
        a, b = X * (16 * t) - Y * (0.421 + 8 * t), X * (16 * f) - Y * (0.421 + 8 * f)
        v, w = bas(t), bas(f)
        teinte = melange("b6986c", 0.981 + 0.112 * sin(j * 3.646))
        o.face([v - Z * 2.016, v + Z * 2.016, w + Z * 2.016, w - Z * 2.016], teinte, BLOC)
        for s in (-1, 1):
            u = Z * 2.016 * s
            o.face([a + u, b + u, w + u, v + u], teinte, BLOC)
            p = (v + w) * 0.5 + u
            d = (w - v).normalized()
            r = Z.cross(d)
            o.bloc(p + r * 0.154, ((w - v).length - 0.015, 0.387, 0.26), PIERRE, GRÈS, (d, r, Z))
            o.poutre(a + u + Z * 0.186 * s - Y * 0.188, b + u + Z * 0.186 * s - Y * 0.188, 0.089, BRONZE, CUIVRE)
            if j in (3, 20):
                q = (a.lerp(v, 0.466) + b.lerp(w, 0.466)) * 0.5 + u + Z * 0.043 * s
                o.fut(q, q + Z * 0.121 * s, 0.531, 0.441, "cbb284", GRÈS, 10)
                o.fut(q + Z * 0.117 * s, q + Z * 0.144 * s, 0.321, 0.218, "38635e", ÉMAIL, 10)
                o.fut(q + Z * 0.14 * s, q + Z * 0.179 * s, 0.176, 0.144, "ebb557", LAITON, 10)
    for x in (0.0, 16.0):
        q = X * x - Y * (x * 0.5 + 2.064)
        o.bloc(q, (0.44, 3.349, 4.031), "ab865b", BLOC)
    # Deux tiges intermédiaires et un losange par travée du garde-corps.
    for s in (-1, 1):
        for j in range(1, 8):
            b = Z * (s * 2.127) + X * (2.0 * j) - Y * j
            for k in (-1, 1):
                q = b + (X - 0.5 * Y) * 0.31 * k
                o.fut(q - Y * 0.097, q + Y * 0.994, 0.034, 0.027, "6b4c37", FER, 6)
            a = b + Y * 0.586
            d = (X - Y * 0.5) * 0.298
            v = Y * 0.247
            for k in (-1, 1):
                o.poutre(a + d * k, a + v, 0.039, "ca904b", LAITON)
                o.poutre(a + d * k, a - v, 0.039, "ca904b", LAITON)
            o.boule(a, (0.087, 0.102, 0.069), "edb561", LAITON, 7, 3)


def lanterne(o):
    o.fut(-Y * 0.141, Y * 0.577, 0.162, 0.126, "81573d", FER, 7)
    o.fut(Y * 0.566, Y * 1.41, 0.138, 0.093, BRONZE, CUIVRE, 8)
    o.fut(Y * 1.35, Y * 1.551, 0.104, 0.304, "865739", FER, 7)
    o.fut(Y * 1.548, Y * 2.086, 0.199, 0.272, "ffd788", LAMPE, 7)
    for j in range(6):
        u = radial(j * tau / 6)
        o.fut(Y * 1.531 + u * 0.224, Y * 2.1 + u * 0.288, 0.027, 0.02, BRONZE, LAITON, 5)
    o.fut(Y * 2.074, Y * 2.411, 0.367, 0.053, "377877", ÉMAIL, 7)
    for h, r in ((0.198, 0.219), (0.518, 0.183), (1.469, 0.259), (2.064, 0.317)):
        o.fut(Y * h, Y * (h + 0.074), r, r, "e1ac58", LAITON, 8)
    o.boule(Y * 2.433, (0.099, 0.123, 0.082), PIERRE, LAITON, 6, 3)


def piles(g, o, t, q, j):
    s = 1 if j % 2 == 0 else -1
    u = X * s
    if not j:
        claveaux(g.modele("VouteRampe"))
        lanterne(g.modele("FeuRampe"))
    g.poser("VouteRampe", t, 0 if s == 1 else pi)
    for k in (-1, 1):
        coin = q - u * 1.934 + Z * k * (1.93 if not j else 5.943)
        if j or k == 1:
            g.poser("FeuRampe", coin, 0, 1.08)
        a = q - u * 1.69 + Z * k * 1.67
        # Coupures de maçonnerie sur les supports extérieurs existants.
        for h in range(1, int(t.y) - 2, 5):
            p = a - Y * (t.y - h)
            o.fut(p, p + Y * 0.29, 0.94, 0.892, "a77951", GRÈS, 10)
        o.fut(a - Y * t.y - Y * 1.2, a - Y * t.y + Y * 0.51, 1.03, 0.916, "9b714c", BLOC, 10)
    # Les appuis se poursuivent réellement de part et d'autre des paliers.
    for k in (0, 1):
        if j == 3 and k == 1:
            continue
        b = t + u * (16.56 if k else -0.56) - Y * 8 * k
        for z in (-1, 1):
            a = b + Z * 1.615 * z
            h = a.y
            d = a - Y * h
            o.bloc(d + Y * (h * 0.5 - 1.11), (1.417, h + 1.141, 1.172), "a58259", BLOC)
            g.corps(d + Y * (h * 0.5 - 1.11), (1.425, h + 1.146, 1.203))
            for y in (0.378, h - 3.61, h - 1.587):
                m = d + Y * y
                o.bloc(m, (1.753, 0.326, 1.513), PIERRE, GRÈS)
                o.bloc(m + Y * 0.234, (1.529, 0.139, 1.292), "ac7145", CUIVRE)
            o.bloc(d + Y * 0.128, (1.613, 1.143, 1.337), "90694d", BLOC)
        o.bloc(b - Y * 2.146, (1.52, 2.788, 4.287), "b49166", BLOC)
        o.bloc(b - Y * 3.591, (1.693, 0.261, 4.459), "d2b288", GRÈS)
        g.corps(b - Y * 2.146, (1.52, 2.77, 4.285))
    # Talon d'arc et sous-face du rampant, y compris au pied de la descente.
    for a in range(8):

        def bas(i):
            return t + u * (i * 2) - Y * (1.096 + i + 2.55 * (1.0 - sin(pi * i / 8) ** 0.66))

        g.appuis.poutre(bas(a) + Y * 0.246, bas(a + 1) + Y * 0.246, 0.43, "ffffff", largeur=3.98)
    if j:
        # Deux consoles reprennent le bord du long retour.
        for k in (-1, 1):
            a = q - u * 1.69 + Z * 1.67 * k
            o.poutre(a - Y * 3.956, a + Z * 3.722 * k - Y * 0.694, 0.611, "b29971", BLOC)
            o.poutre(a - Y * 3.656, a + Z * 3.314 * k + u * 2.524 - Y * 0.651, 0.563, "b08f64", BLOC)


def gorge(g):
    """Les huit fronts en grès suivent le tunnel. Les ouvertures restent libres."""
    o = g.modele("BoucheMesa")
    for j in range(23):
        angle = pi * (j + 0.5) / 23
        u = X * cos(angle) + Y * sin(angle)
        v = Y * cos(angle) - X * sin(angle)
        p = Y * 5.45 + u * 3.782
        o.bloc(
            p,
            (0.947 + (j == 11) * 0.237, 0.547, 1.427),
            melange("e2be86", 1.039 + sin(j * 3.7) * 0.135),
            GRÈS,
            (u, v, Z),
        )
        o.bloc(p + Z * 0.737, (0.438, 0.454, 0.102), "964b32" if j % 2 else "ac7041", CUIVRE, (u, v, Z))
        if j % 2:
            o.fut(p + Z * 0.78, p + Z * 0.866, 0.143, 0.1, "efc474", LAITON, 7)
    for h in (3.398, 4.191):
        anneau(o, Y * 5.45 + Z * 0.725, X, Y, h, 0.099, PIERRE, GRÈS, 29, 0, pi)
    for s in (-1, 1):
        t = X * s * 3.824
        o.bloc(t + Y * 2.129, (1.12, 6.642, 1.553), "bd936e", BLOC)
        for h in (0.271, 0.826, 4.644, 5.21):
            o.bloc(t + Y * h, (1.33, 0.293, 1.762), PIERRE, GRÈS)
        for k in (-1, 1):
            q = t + Z * 0.787 + X * k * 0.319
            o.fut(q + Y * 0.951, q + Y * 4.591, 0.108, 0.107, "b67139", CUIVRE, 8)
        for j in range(4):
            q = t + Y * (1.493 + 0.844 * j) + Z * 0.792
            o.bloc(q, (0.309, 0.309, 0.096), "397774", ÉMAIL, ((X + Y).normalized(), (Y - X).normalized(), Z))
            o.fut(q + Z * 0.04, q + Z * 0.126, 0.077, 0.066, "f1c679", LAITON, 6)
    for i in range(4):
        a = i * pi / 2
        n = radial(a)
        p = n * 148 + Y * (0 if i == 1 else 3.0)
        for k in (-1, 1):
            q = p + n * k * 3.687
            g.poser("BoucheMesa", q, a - pi * 0.5 + (pi if k < 0 else 0.0))
            for s in (-1, 1):
                b = q + radial(a - pi * 0.5) * s * 3.828
                g.corps(b + Y * 2.173, (1.124, 6.674, 1.592), a - pi / 2)


def corniche(g):
    """Strates obliques, arbustes bas et lierre qui suivent les cassures de la roche."""
    for k in range(3):
        r = Random(5659 + k)
        o = g.modele("Corniche" + str(k))
        for j in range(7):
            a = X * (j - 3) * 0.65 + Y * (0.093 * j + sin(j * 1.37) * 0.112)
            b = a + Z * r.uniform(-0.31, 0.681)
            o.boule(b - Y * 0.377, (0.916, 0.617, 1.237), "ac7652" if k else "ac8461", ROC, 8, 4, 0.214)
            o.boule(b + Y * 0.079, (0.822, 0.331, 1.062), "788e41" if k else "819734", MOUSSE, 7, 4, 0.18)
            for i in range(3):
                c = b + X * r.uniform(-0.46, 0.46) + Z * r.uniform(0.047, 0.734) + Y * 0.183
                t = c + Y * r.uniform(0.22, 0.895) + X * r.uniform(-0.41, 0.28)
                o.fut(c, t, 0.032, 0.013, "715738", FER, 4)
                for l in range(7):
                    u, _, n = rotation(l * 2.4 + i)
                    v = c.lerp(t, l / 7)
                    d = v + u * 0.286 + Y * r.uniform(-0.141, 0.249)
                    feuille(o, v, d, n * 0.111, "739739" if (k + l) % 2 else "98aa4f")
                    if k == 1 and l % 3 == 0:
                        o.boule(d, (0.064, 0.073, 0.064), "f6bf66", PETALE, 5, 3)

    def placer(p, a, i, w):
        u, _, n = rotation(a)
        g.poser("Corniche" + str(i % 3), p, a, (w, 0.913, 1.381))
        for j in range(3):
            b = p + u * (j - 1) * 1.129 * w + n * 1.459 + Y * (0.179 + j * 0.167)
            g.poser("Retombee" + str((i + j) % 3), b, a + pi / 2, (0.88, 0.587 + 0.437 * sin(j + i) ** 2, 0.837))

    for i in range(4):
        a = i * pi / 2
        u, _, n = rotation(a - pi / 2)
        y = 0 if i == 1 else 3.0
        for s in (-1, 1):
            for j in range(3):
                p = (
                    n * (151.813 + 0.728 * sin(j + i))
                    + u * s * (4.897 + j * 1.416)
                    + Y * (y + 8.29 + 3.173 * j + sin(i + 2.6 * s))
                )
                placer(p, a - pi / 2, i + j, 0.851 + 0.079 * j)
            # Voir également l'ouverture en revenant depuis la ville.
            placer(n * 145.53 + u * s * 4.97 + Y * (y + 9.593 + s), a + pi * 0.5, i + int(s), 0.919)
        placer(n * 150.433 + Y * (y + 10.438), a - pi / 2, i, 0.932)
    for j in range(18):
        x = 891 + 4.074 * j
        if abs(x - 915) < 6:
            continue
        p = X * x - Z * (407.918 + 0.0033 * (x - 925) ** 2) + Y * (7.891 + 3.247 * (j % 5) + sin(j * 1.29))
        placer(p, 0, j, 1.166)
