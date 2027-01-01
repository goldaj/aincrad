"""Marqueteries d'Horunka. Les vues des artisans sont des compositions du projet."""

from math import cos, sin, tau
from random import Random

from maillage import ÉTOFFE, GRAVURE, LAITON, melange
from maisons import NOYER, OR
from sertis import sertir

# Ciel, horizon, ligne de crête, coteaux, dernier plan et reflet.
HEURES = (
    ("768eb1", "f4ca90", "a18a90", "4d7486", "225064", "ffd980"),
    ("729ca2", "f1e2b8", "909bae", "478184", "285f59", "f9efcc"),
    ("172451", "495481", "353d68", "23365c", "122246", "ffedb9"),
    ("b8554e", "ffd080", "b6523d", "974240", "392e41", "ffe6a1"),
    ("68aecc", "f6efbc", "6a97a9", "51848a", "26524a", "ffeead"),
)


def paysage(poste, largeur, base, saison=0):
    """Étager les plans sur 35 mm. Le cadre et sa feuillure débordent de la scène."""
    m = poste.m
    h = largeur * 0.536
    w = largeur / (2 * h)
    ciel, horizon, lointain, cote, ton, soleil = HEURES[saison]
    r = Random(f"{poste.l.id}/{saison}/{largeur}")
    poste.bois((0, base, 0), (largeur + 0.175, h + 0.178, 0.083), NOYER, GRAVURE, 2)
    poste.bois((0, base, 0.051), (largeur + 0.044, h + 0.045, 0.032), ton, GRAVURE)
    for decal, relief, ep, c in (
        (0.024, 0.071, 0.011, OR),
        (0.047, 0.054, 0.006, "ae7443"),
        (0.065, 0.05, 0.009, "c68546"),
    ):
        coins = [
            poste.p(s * (largeur * 0.5 + decal), base + t * (h * 0.5 + decal), relief)
            for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        ]
        sertir(m, coins, ep, c, pans=6)
    for s in (-1, 1):
        for t in (-1, 1):
            q = poste.p(s * (largeur * 0.5 + 0.042), base + t * (h * 0.5 + 0.04), 0.073)
            m.fut(q, q + poste.v * 0.009, 0.019, 0.016, OR, LAITON, n=8)

    def p(x, y, z):
        return poste.p(x * h, base + y * h, 0.069 + z * 0.001)

    def bande(x0, x1, y0, y1, z, c):
        if x1 <= x0 or y1 <= y0:
            return
        m.face([p(x0, y0, z), p(x1, y0, z), p(x1, y1, z), p(x0, y1, z)], c, ÉTOFFE)

    def disque(x, y, a, b, z, c, n=18):
        m.face([p(x + a * cos(i * tau / n), y + b * sin(i * tau / n), z) for i in range(n)], c, ÉTOFFE)

    def trait(x0, y0, x1, y1, g, z, teinte):
        a, b = p(x0, y0, z), p(x1, y1, z)
        cote = poste.v.cross(b - a).normalized() * h * g * 0.5
        m.face([a - cote, b - cote, b + cote, a + cote], teinte, ÉTOFFE)

    m.face(
        [p(-w, -0.5, 0), p(w, -0.5, 0), p(w, 0.5, 0), p(-w, 0.5, 0)],
        ciel,
        ÉTOFFE,
        tons=[horizon, horizon, ciel, ciel],
    )
    x0 = (-0.427, 0.395, -0.48, -0.357, 0.432)[saison]
    disque(x0, 0.249, 0.161, 0.161, 1, melange(horizon, 1.14), 32)
    disque(x0, 0.249, 0.134, 0.134, 2, soleil, 32)
    if saison == 2:
        disque(x0 + 0.052, 0.279, 0.125, 0.125, 3, ciel, 32)
        astres = [(0.062, 0.253), (0.163, 0.308), (0.252, 0.269), (0.327, 0.379), (0.421, 0.331), (0.564, 0.36)]
        for a, b in zip(astres, astres[1:]):
            trait(*a, *b, 0.004, 3, soleil)
        for i, (x, y) in enumerate(astres):
            disque(x, y, 0.012 + i % 2 * 0.008, 0.012 + i % 2 * 0.008, 4, soleil, 8)
    for i in range(10):
        x = r.uniform(-0.731, 0.731)
        y = r.uniform(0.09, 0.439)
        d = r.uniform(0.055, 0.175)
        disque(
            x, y, d, 0.006 + i % 3 * 0.004, 4.2 + i * 0.29, melange(horizon, 0.82 if saison == 2 else 1.09), 10
        )
    # Trois plans de bois teinté à main levée. L'horizon descend vers le point d'eau.
    for j, c in enumerate((lointain, cote, ton)):

        def colline(i):
            x = (2 * i / 42 - 1) * w
            y = (
                0.052
                - 0.156 * j
                + 0.122 * abs(x)
                - 0.096 * cos(5.5 * x + saison + j)
                + 0.041 * sin(i * 0.88 + j)
                + 0.016 * sin(i * 1.94)
            )
            if saison == 3:
                y -= 0.054
            return x, y

        bas = -0.475
        for i in range(42):
            x, y = colline(i)
            a, b = colline(i + 1)
            y = max(y, bas + 0.021)
            b = max(b, bas + 0.021)
            z = 8 + 4 * j
            m.face(
                [p(x, bas, z), p(a, bas, z), p(a, b, z), p(x, y, z)],
                c,
                ÉTOFFE,
                tons=[melange(c, 0.793)] * 2 + [melange(c, 1.115)] * 2,
            )
            trait(x, y, a, b, 0.006, z + 1, melange(c, 1.55))
    # Reflet du lac ou brume de la vallée. Le placage inférieur passe sous les montants.
    bande(-w, w, -0.5, -0.455, 18, ton)
    for i in range(19):
        v = i / 18
        y = -0.433 + v * 0.283
        x = (0.279 - 0.034 * v) * cos(v * 5.7 + saison)
        demi = 0.467 * (1 - v) + 0.014
        dx = x + r.uniform(-0.05, 0.05)
        disque(dx, y, demi, 0.0096, 18.3 + i * 0.193, cote if i % 3 else horizon, 10)
        disque(dx + 0.026, y + 0.003, demi * r.uniform(0.09, 0.53), 0.003, 18.47 + i * 0.193, soleil, 10)
    if saison in (0, 4):
        # Une table d'eau en équilibre et le mince filet de sa chute.
        for j, (x, y, d) in enumerate(
            [(-0.434, 0.207, 0.28), (-0.097, 0.105, 0.139)] if saison == 4 else [(0.403, 0.155, 0.249)]
        ):
            m.face([p(x - d, y, 23), p(x + d, y, 23), p(x - 0.34 * d, y - 0.687 * d, 23)], lointain, ÉTOFFE)
            disque(x, y, d, 0.052 * d, 24, soleil)
            if not j:
                for i in range(4):
                    m.face(
                        [
                            p(x - 0.261 * d + 0.013 * i, y, 25),
                            p(x - 0.254 * d + 0.013 * i, y, 25),
                            p(x - 0.25 * d + 0.016 * i, -0.232, 25),
                            p(x - 0.261 * d + 0.016 * i, -0.232, 25),
                        ],
                        horizon,
                        ÉTOFFE,
                    )
    elif saison in (1, 3):
        for j in range(4):
            x = 0.219 + 0.134 * j if saison == 3 else -0.59 + 0.115 * j
            y = -0.193 + 0.036 * cos(j + 0.3)
            d = 0.084 if j == 1 else 0.043
            top = y + d * (2.63 if j == 1 else 1.38)
            z = 23 + j * 1.5
            bande(x - d, x + d, y, top, z, horizon)
            bande(x + 0.012, x + d, y, top, z + 0.2, lointain)
            m.face(
                [
                    p(x - 1.21 * d, top, z + 0.3),
                    p(x + 1.23 * d, top, z + 0.3),
                    p(x - 0.239 * d, top + d * 1.264, z + 0.3),
                ],
                ton,
                ÉTOFFE,
            )
            bande(x - 0.021, x - 0.007, top - 0.051, top - 0.021, z + 0.5, ton)
            if j == 1:
                for k in range(4):
                    a = tau * (0.08 + k / 4)
                    trait(x, top, x + 0.128 * cos(a), top + 0.128 * sin(a), 0.019, 29, soleil)
                disque(x, top, 0.019, 0.019, 30, ton, 10)
    for j in range(12):
        s = 1 if j < 6 else -1
        x = s * (0.841 - 0.065 * (j % 6))
        bas = -0.46 + 0.085 * r.random()
        d = r.uniform(0.216, 0.537)
        if saison == 3 and s > 0 or saison == 1 and s < 0:
            d *= 0.671
        for k in range(4):
            t = 0.143 * k
            a = d * (0.135 - 0.017 * k)
            z = 31 + j * 0.25 + k * 0.05
            m.face(
                [p(x - a, bas + d * t, z), p(x + a, bas + d * t, z), p(x, bas + d * (t + 0.431), z)],
                melange(ton, 0.734 + k * 0.059),
                ÉTOFFE,
            )
