"""Petits pains entaillés, feuilles nervurées et coupes des fruits de la pension.

Les dimensions sont en mètres. Chaque pain repose sur une semelle plate.
La profondeur de la grigne disparaît vers ses pointes.
"""

from math import cos, sin, tau, sqrt

from mathutils import Vector as V
from maillage import FRUIT, PATE, melange


def miche(m, g, petite):
    """Tranches transversales avec des sections serrées autour des entailles."""
    longueur = g.uniform(0.068, 0.079) if petite else g.uniform(0.083, 0.092)
    largeur = g.uniform(0.043, 0.051) if petite else g.uniform(0.061, 0.069)
    hauteur = g.uniform(0.068, 0.081) if petite else g.uniform(0.081, 0.096)
    mie = g.choice(("f0dbba", "ecddbc", "f4e3bf"))
    croute = g.choice(("c29e76", "cc9e68", "dfbf83", "cea877", "cfa372", "d5a974"))
    n = g.choice((2, 2, 3, 3, 4))
    ecart = 1.382 / n
    en_biais = g.uniform(-0.234, 0.23)
    deplace = g.uniform(0, tau)
    degre = g.uniform(0.121, 0.191)
    defauts = g.uniform(-0.132, 0.135)
    coupes = [ecart * (j - 0.5 * (n - 1)) + g.uniform(-0.026, 0.026) for j in range(n)]
    sections = [-0.976, -0.91, -0.764, -0.691, 0.691, 0.764, 0.91, 0.976]
    for i, centre in enumerate(coupes):
        de = ecart * g.uniform(0.185, 0.22)
        sections.extend(
            [
                centre - de,
                centre - 0.66 * de,
                centre - 0.16 * de,
                centre + 0.384 * de,
                centre + 0.712 * de,
                centre + de,
            ]
        )
        if i:
            sections.append(0.5 * (centre + coupes[i - 1]))
    sections.sort()
    profil = []
    nx = 18
    for u in sections:
        ligne = []
        r = sqrt(1.0 - u * u)
        for j in range(nx):
            t = tau * j / nx
            s, c = sin(t), cos(t)
            v = s * r
            a = min(abs(u - x) for x in coupes) / ecart
            f = max(0.0, min(1.0, (c - 0.325) * 2.141))
            e = max(0.0, 1.0 - (a / 0.191) ** 2)
            pli = degre * f * e * e * (0.92 + 0.113 * sin(t * 4.25 + u + deplace))
            x = longueur * (u + en_biais * v * r)
            z = largeur * (v * (1.0 + defauts * u) + 0.054 * sin(u * 3.1 + deplace) * r)
            y = hauteur * max(0.0, 0.411 + 0.575 * c * r - pli + 0.025 * sin(deplace + u * 6.0 + t) * r)
            p = V((x, y, z))
            brun = 0.567 + 0.466 * (y / hauteur) + 0.041 * sin(13.0 * u + deplace + t)
            if a < 0.119 and f > 0.181:
                col = melange(mie, (0.653 + 0.261 * f) * (0.73 if a < 0.04 else 1.0))
            elif 0.109 < a < 0.166 and f > 0.261:
                col = melange(croute, 0.57 + 0.146 * c)
            else:
                col = melange(croute, brun)
            ligne.append((p, col))
        profil.append(ligne)

    # La tangente suit la section. La cassure dans le creux reçoit sa propre normale.
    normales = []
    for i, ligne in enumerate(profil):
        ns = []
        for j, (p, _) in enumerate(ligne):
            a = profil[min(i + 1, len(profil) - 1)][j][0] - profil[max(0, i - 1)][j][0]
            b = ligne[(j + 1) % nx][0] - ligne[j - 1][0]
            ns.append(b.cross(a).normalized())
        normales.append(ns)
    for i, (l0, l1) in enumerate(zip(profil, profil[1:])):
        for j in range(nx):
            a, b, c, d = l0[j - 1], l0[j], l1[j], l1[j - 1]
            m.face(
                [a[0], b[0], c[0], d[0]],
                croute,
                PATE,
                tons=[a[1], b[1], c[1], d[1]],
                normales=[normales[i][j - 1], normales[i][j], normales[i + 1][j], normales[i + 1][j - 1]],
            )
    for s, i in [(-1, 0), (1, -1)]:
        for j in range(nx):
            a, b = profil[i][j - 1], profil[i][j]
            m.face([a[0], b[0], (s * longueur, hauteur * 0.431, 0)][::s], melange(croute, 0.832), PATE)


def feuille(m, base, angle, l, w, h, teinte, g):
    """Limbe courbé en deux ailes et changement de teinte le long de la nervure."""
    biais = g.uniform(-0.27, 0.27) * w
    t = V((cos(angle), 0, sin(angle)))
    b = V((-sin(angle), 0, cos(angle)))
    p = V(base)
    sommet = p + l * t + b * biais + V((0, h, 0))
    brins = []
    for f, e in [(0.218, 0.633), (0.481, 1.0), (0.772, 0.845)]:
        v = p.lerp(sommet, f) + V((0, 0.199 * l * sin(f * 3.14), 0))
        bord = v + b * biais * sin(f * 3.15) + V((0, 0.118 * w, 0))
        brins.append([bord - b * (w * e), v, bord + b * (w * e)])
    for k, i in [(0, 0.765), (1, 1.083)]:
        couleur = melange(teinte, i)
        m.face([p, brins[0][k], brins[0][k + 1]], couleur, FRUIT)
        for a, b in zip(brins, brins[1:]):
            m.face([a[k], b[k], b[k + 1], a[k + 1]], couleur, FRUIT)
        m.face([brins[-1][k], sommet, brins[-1][k + 1]], couleur, FRUIT)
    if w > 0.007:
        m.courbe(
            [p, *(a[1] for a in brins), sommet],
            [0.00084, 0.00075, 0.00061, 0.00051, 0.00018],
            melange(teinte, 1.782),
            FRUIT,
            n=3,
            cap=False,
        )


def filet(m, g):
    """Rondelle rosée et garniture, retournées suivant le côté de la table."""
    a = g.uniform(-0.289, 0.313)
    x = g.uniform(0.004, 0.016)
    z = g.uniform(-0.037, -0.025)
    with m.repere(x, 0.021, z, a):
        t = g.choice(("bd6257", "bb545a", "d77e6a", "bd6856"))
        u = g.choice(("dc7c75", "e0907b", "e38977", "e28979"))
        rx = g.uniform(0.079, 0.093)
        rz = g.uniform(0.043, 0.054)
        n = 22
        b = g.uniform(0.0, tau)
        points = []
        for i in range(n):
            angle = tau * i / n
            r = 0.992 + 0.047 * cos(3 * angle + b) + 0.047 * cos(5 * angle + 0.73 * b)
            points.append(V((rx * r * cos(angle), 0.003 * cos(angle + b), rz * r * sin(angle))))

        def couche(p, scale, y):
            return V((p.x * scale, y + p.y * scale, p.z * scale))

        for i in range(n):
            p, q = points[i - 1], points[i]
            for f, h, k, y, c in [
                (0.85, 0.002, 1.0, 0.017, "8b4740"),
                (1.0, 0.017, 0.931, 0.028, t),
                (0.931, 0.028, 0.756, 0.031, "ed9b87"),
                (0.756, 0.031, 0.638, 0.0317, u),
            ]:
                m.face([couche(q, f, h), couche(p, f, h), couche(p, k, y), couche(q, k, y)], c, FRUIT)
            m.face([couche(p, 0.638, 0.0317), (0, 0.0334, 0), couche(q, 0.638, 0.0317)], u, FRUIT)
        for i in range(g.randint(3, 5)):
            a = i * 2.39 + g.uniform(-0.389, 0.285)
            feuille(
                m,
                (0.002, 0.0336, 0),
                a,
                g.uniform(0.032, 0.053),
                g.uniform(0.013, 0.019),
                g.uniform(0.007, 0.018),
                g.choice(("397739", "53913f", "497f45", "427e45")),
                g,
            )
        for i in range(5):
            p = points[(i + 2) % n].lerp(points[(i + 3) % n], 0.5)
            m.boule(couche(p, 0.794, 0.03195), (0.0027, 0.0011, 0.00163), "fac398", FRUIT, 5, 3)

    a = g.uniform(-0.361, 0.411)
    with m.repere(-0.036, 0, 0.052, a):
        encore = g.choice((True, False, False))
        v = g.choice(("61448b", "796098", "664478", "664e8d"))
        for j in range(1 + encore):
            s = 0.665 if encore else 1.0
            l = 0.026 * j
            with m.repere(0.006 * j, 0, l, -0.315 * j):
                m.courbe(
                    [
                        (-0.058, 0.031, -0.018),
                        (-0.038, 0.033, -0.001),
                        (-0.008, 0.036, 0.009),
                        (0.029, 0.034, 0.011),
                        (0.062, 0.029, 0.001),
                    ],
                    [0.007, 0.018 * s, 0.02 * s, 0.018 * s, 0.008],
                    v,
                    FRUIT,
                    n=9,
                    lisser=True,
                )
                m.courbe(
                    [
                        (-0.035, 0.033 + 0.018 * s, -0.002),
                        (-0.023, 0.035 + 0.018 * s, 0.003),
                        (-0.002, 0.036 + 0.019 * s, 0.009),
                    ],
                    [0.0012, 0.0038, 0.001],
                    "c3a3db",
                    FRUIT,
                    n=4,
                    cap=False,
                )
                m.boule((0.039, 0.034 + 0.014 * s, 0.01), (0.008, 0.002, 0.003), "d2bbec", FRUIT, 6, 3)


def verdure(m, g):
    n = g.randint(22, 34)
    phi = g.uniform(0, tau)
    for i in range(n):
        a = phi + i * 2.399963
        k = sqrt((i + 0.3) / n)
        r = 0.061 * k
        p = (cos(a) * r, 0.050 + 0.023 * (1.0 - k), sin(a) * r)
        feuille(
            m,
            p,
            a + g.uniform(-0.88, 0.88),
            g.uniform(0.024, 0.036),
            g.uniform(0.012, 0.019),
            g.uniform(0.014, 0.038),
            g.choice(("92b946", "b1d452", "568138", "97ba42", "c6e176", "538c37")),
            g,
        )
        if i % 2 == 0:
            with m.repere(p[0], 0.06, p[2], a):
                m.boule((0, 0, 0), (0.021, 0.017, 0.015), g.choice(("5c963f", "669f3f", "98c535")), FRUIT, 7, 5)
    for j in range(g.randint(3, 6)):
        a = phi + 2.397 * j
        x, z = 0.057 * cos(a), 0.048 * sin(a)
        with m.repere(x, g.uniform(0.073, 0.089), z, a):
            m.boule((0, 0, 0), (0.016, 0.011, 0.014), g.choice(("be4141", "ab4130", "d76748")), FRUIT, 8, 4)
            m.boule((0.001, 0.008, 0.0), (0.013, 0.0034, 0.009), "ea8663", FRUIT, 7, 3)
            for s in (-1, 1):
                m.boule((s * 0.005, 0.011, 0), (0.002, 0.00085, 0.003), "ffdc92", FRUIT, 6, 3)


def potage(m, g, k):
    for i in range(g.randint(3, 6)):
        a = g.uniform(0, tau)
        r = g.uniform(0.012, 0.047) * k
        with m.repere(r * cos(a), 0.057 * k, r * sin(a), a):
            m.bloc((0, 0, 0), (0.016, 0.006, 0.014), g.choice(("bc5d38", "e77b53", "bc9849")), FRUIT)
    for i in range(g.randint(11, 18)):
        a = g.uniform(0, tau)
        r = g.uniform(0.013, 0.081) * k
        x, z = r * cos(a), r * sin(a)
        if i % 4 == 0:
            feuille(m, (x, 0.0566 * k, z), a + 2.8, 0.013, 0.004, 0.0002, "608136", g)
        else:
            t = g.uniform(0.0018, 0.004)
            m.boule((x, 0.0564 * k, z), (t, 0.00063, t), "d3a158" if i % 2 else "fae7ad", FRUIT, 6, 3)
