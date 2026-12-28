"""Objets du marché, arrière-boutique de la Cité et bois de marine des lacs."""

from math import cos, sin, tau

from maillage import BOIS, FER, FRUIT, ÉMAIL, LAITON, GRÈS, ÉTOFFE, melange
from bati_formes import CHENE, NOYER, CHATAIGNE, OR, IVOIRE, FER_NOIR, BRONZE


def baril(m):
    # Le numéro se rattache à la place du fût dans le groupe de cinq.
    i = int(m.code[5:] or 0)
    h = (1.002, 0.918, 1.103, 0.963, 1.057)[i]
    r = (0.542, 0.554, 0.501, 0.514, 0.556)[i]
    teinte = ("a55e34", "955839", "c18751", "895039", "ae7645")[i]
    n = m.echelle(28 + 2 * i, 18, 10)

    def rayon(t):
        return r * (0.858 + 0.142 * sin(t * 3.14159265))

    def point(t, a, recul=0):
        d = rayon(t) - recul
        return d * sin(a), t * h - 0.013, d * cos(a)

    tours = m.echelle(8, 4, 2)
    for j in range(n):
        a, b = j * tau / n, (j + 1) * tau / n
        c = melange(teinte, 0.97 + 0.114 * cos(j * 22.891 + i))
        for t in range(tours):
            u, v = t / tours, (t + 1) / tours
            m.face(
                [point(u, a), point(u, b), point(v, b), point(v, a)],
                c,
                BOIS,
                [(0, u * 1.3), (0.147, u * 1.3), (0.147, v * 1.3), (0, v * 1.3)],
            )
            if m.pres and not j % 2:
                m.poutre(point(u, a), point(v, a), 0.009, NOYER, BOIS)
        m.face([point(1, a), point(1, b), point(1, b, 0.048), point(1, a, 0.048)], "d5a467", BOIS)
        m.face(
            [point(1, a, 0.048), point(1, b, 0.048), point(0.883, b, 0.048), point(0.883, a, 0.048)],
            NOYER,
            BOIS,
        )
    m.couronne(0, h * 0.88 - 0.008, 0, rayon(0.885) - 0.043, 0.027, NOYER, BOIS, n)
    for t in (0.124, 0.305, 0.827, 0.938) if i in (0, 3) else (0.09, 0.73, 0.917):
        y = t * h - 0.013
        d = rayon(t) + 0.018
        m.couronne(0, y, 0, d, 0.064, FER_NOIR, FER, n)
        if m.pres:
            for j in range(10):
                a = tau * j / 10 + 1.32 * t
                m.boule((d * sin(a), y, d * cos(a)), (0.015,) * 3, BRONZE, LAITON, 5, 3)
    palette = (
        ("cb3932", "e57738"),
        ("a2b14a", "e2be49"),
        ("925475", "673556"),
        ("ffa747", "e67428"),
        ("b33932", "e6c03d"),
    )[i]
    hauteur = (0.217, 0.122, 0.286, 0.185, 0.161)[i]
    # Les couches de fruits restent visibles au-dessus de la lèvre à moyenne distance.
    for j in range(m.echelle(64, 29, 1)):
        a = j * 2.399963 + 1.84 * i
        d = (rayon(1) - 0.087) * (j / m.echelle(64, 29, 1)) ** 0.5
        t = d / (rayon(1) - 0.087)
        y = h * 0.984 + hauteur * (1.0 - t * t)
        b = m.echelle(0.055, 0.078, 0.405) * (0.94 + 0.113 * sin(j * 9.14)) if m.lisible else 0.394
        pt = (d * cos(a), y + 0.025 * sin(4.53 * j) if m.lisible else h, d * sin(a))
        m.boule(
            pt,
            (b, b * (1.17 if i == 1 else 0.943) if m.lisible else hauteur, b),
            melange(palette[j % 2], 0.96 + 0.088 * cos(j * 5.61)),
            FRUIT,
            m.echelle(8, 5, 8),
            m.echelle(5, 3, 3),
        )
        if m.pres and j % 4 == 0:
            x, y, z = pt
            m.poutre((x, y + 0.035, z), (x + 0.012, y + 0.084, z), 0.009, NOYER, BOIS)
            m.face(
                [
                    (x, y + 0.074, z),
                    (x + 0.049, y + 0.095, z + 0.022),
                    (x + 0.072, y + 0.096, z - 0.011),
                    (x + 0.052, y + 0.075, z - 0.023),
                ],
                "6f913c",
                FRUIT,
            )


def cruche(m, i, x, ton):
    """Quatre profils, une lèvre émaillée et des anses réellement ajourées."""
    q = i % 4
    h = (0.497, 0.723, 0.356, 0.598)[q]
    r = (0.217, 0.172, 0.249, 0.206)[q]
    col = (0.58, 0.294, 1.02, 0.468)[q]
    n = m.echelle(20, 10, 6)
    with m.repere(x, 1.121, 1.724 + sin(i * 4.12) * 0.136, 0.473 * cos(i * 3.79)):
        formes = [
            (0, 0.59),
            (0.08, 0.734),
            (0.38, 0.998),
            (0.608, 1.0),
            (0.769, 0.816),
            (0.845, col),
            (0.964, col),
            (1, col + 0.09),
        ]
        if q == 2:
            formes = [(0, 0.577), (0.172, 0.707), (0.59, 0.98), (0.956, col), (1, col + 0.092)]
        for j, ((y, d), (v, b)) in enumerate(zip(formes, formes[1:])):
            m.fut((0, h * y, 0), (0, h * v, 0), d * r, b * r, ton if v < 1 else IVOIRE, ÉMAIL, n, cap=False)
        m.couronne(0, 0.962 * h, 0, r * col, 0.012, "4b3935", GRÈS, n)
        if m.pres:
            m.couronne(0, h * 0.503, 0, r * 1.018, 0.024, OR, LAITON, n)
            for s in (-1, 1) if q == 0 else (1,) if q != 2 else ():
                m.courbe(
                    [
                        (s * r * d, h * t, 0)
                        for d, t in (
                            (col, 0.85),
                            (1.074, 0.89),
                            (1.31, 0.824),
                            (1.357, 0.659),
                            (1.22, 0.458),
                            (0.945, 0.398),
                        )
                    ],
                    0.022,
                    ton,
                    ÉMAIL,
                    n=6,
                )


def service(m, largeur, rez):
    """Porche du magasin. La saillie du toit reste au-dessus du passage."""
    with m.repere(y=3.12, z=0.153):
        m.toit(4.198, 1.442, 0, 0.412, "ardoise", tuiles=False)
        for k in (-1, 1):
            m.poutre((k * 1.279, -0.692, 0.109), (k * 1.279, -0.082, 0.77), 0.123, NOYER, BOIS)
        m.bloc((0, -0.076, 0.69), (4.227, 0.162, 0.196), CHENE, BOIS)
    for i in range(-4, 5):
        x = i * largeur / 9
        if not i:
            continue
        if i in (-4, -1, 2, 4):
            m.bloc((x, rez + 0.588, 0.25), (2.117, 0.344, 0.431), "75422a", BOIS)
            m.bloc((x, rez + 0.756, 0.26), (2.096, 0.113, 0.463), BRONZE, LAITON)
            for t in range(13):
                u = x + (t - 6) * 0.144
                y = rez + 0.854 + 0.092 * sin(t * 1.96 + i)
                m.boule((u, y, 0.295), (0.169, 0.192, 0.189), "4a7240" if t % 2 else "6a873e", FRUIT, 7, 4)
                for k in (-1, 1):
                    m.boule(
                        (u + k * 0.063, y + 0.157, 0.361),
                        (0.074, 0.076, 0.067),
                        ("ffca6c", "e57657", "eadfb8")[(t + i) % 3],
                        FRUIT,
                        6,
                        3,
                    )
        if m.pres:
            for j in range(6):
                m.bloc(
                    (x + (j - 2.5) * 0.711, 0.27 + 0.026 * cos(j + i), 0.09),
                    (0.687, 0.476, 0.164),
                    melange("b5a28a", 0.982 + 0.119 * sin(i * 7.385 + j * 3.51)),
                    GRÈS,
                )


def remise(m, j, largeur):
    """Boiserie grise du hangar aux avirons et parements verts du séchoir."""
    cabane = m.code == "Remise1"
    poix = "286961" if cabane else "44556c"
    m.bloc((0, 3.682, 0.098), (largeur, 0.213, 0.206), poix, BOIS)
    m.bloc((0, 0.776, 0.074), (largeur, 0.182, 0.176), NOYER, BOIS)
    if m.pres:
        for i in range(1, int(largeur / 0.296)):
            x = i * 0.296 - largeur * 0.5
            if j or abs(x) > 2.0:
                m.bloc(
                    (x, 2.186, 0.026), (0.034, 2.745, 0.061), melange(poix, 1 + 0.164 * cos(i * 3.87)), BOIS
                )
    if j % 2 == 0:
        for s in (-1, 1):
            m.poutre(
                (s * (largeur * 0.5 - 0.178), 0.93, 0.115),
                (s * (largeur * 0.5 - 2.116), 3.566, 0.115),
                0.182,
                poix,
                BOIS,
            )
    # Outils suspendus sur le pignon aveugle ou sur l'arrière.
    if j == 2 or j % 2:
        if cabane:
            for t in range(-3, 4):
                x = t * 0.834
                m.bloc(
                    (x, 1.91, 0.222),
                    (0.649, 1.52 + 0.117 * cos(t), 0.077),
                    ("3d837b", "d1b472", "795242")[(t + 3) % 3],
                    ÉTOFFE,
                )
            m.bloc((0, 2.754, 0.24), (5.898, 0.123, 0.119), NOYER, BOIS)
        else:
            for t in range(-1, 2):
                y = 1.38 + t * 0.34
                m.poutre((-1.518, y, 0.221), (1.681, y + 0.087, 0.221), 0.077, CHENE, BOIS)
                m.boule(
                    (-1.772, y - 0.014, 0.221),
                    (0.548, 0.112, 0.053),
                    "b8593b" if t == 0 else "ecbb69",
                    BOIS,
                    9,
                    4,
                )
            for x in (-1.097, 1.097):
                m.bloc((x, 1.48, 0.296), (0.117, 1.344, 0.119), poix, BOIS)
