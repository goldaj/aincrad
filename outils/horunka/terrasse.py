"""Mobilier extérieur. Petits services, spécialités du verger et toile sur armature de bois."""

from math import cos, sin, pi, tau, exp

from maisons import FONTE, CHENE, NOYER, CHEVRON, OR, LIN, BOIS_BLOND
from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    BOIS,
    GRAVURE,
    LAITON,
    FER,
    PLEIN,
    ÉMAIL,
    ÉTOFFE,
    FRUIT,
    FLEUR,
    TOILE,
    PATE,
    rotation,
    melange,
)
from echoppes import pichet
from ferronnerie import anneau

IVOIRE = "fff2d6"
TURQUOISE = "398785"
BLEU = "366578"
GOUTTE = "c73d32"
VERT = "579047"


def tourner(m, profil, origine=Y * 0, n=40):
    """Révolution du profil extérieur puis du profil intérieur. Unité en millimètres."""

    def sommet(i, j):
        r, h = profil[j][:2]
        return origine + 0.001 * (rotation(i * tau / n)[0] * r + Y * h)

    def normale(i, j):
        r0, h0 = profil[max(0, j - 1)][:2]
        r1, h1 = profil[min(len(profil) - 1, j + 1)][:2]
        return (rotation(i * tau / n)[0] * (h1 - h0) - Y * (r1 - r0)).normalized()

    for j in range(len(profil) - 1):
        col = profil[j][2]
        mt = LAITON if col == OR else ÉMAIL
        for i in range(n):
            iso = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            m.face(
                [sommet(k, t) for k, t in iso],
                col,
                mt,
                [(k / n, t / len(profil)) for k, t in iso],
                normales=[normale(k, t) for k, t in iso],
            )


def faience(mat):
    m = Lot("Modele_Assiette", groupe="Pépinière")
    tourner(
        m,
        [
            (0.1, 2, IVOIRE),
            (72, 2, IVOIRE),
            (77, 0, TURQUOISE),
            (83, 0, TURQUOISE),
            (86, 5, IVOIRE),
            (118, 12, IVOIRE),
            (143, 22, IVOIRE),
            (151, 26, OR),
            (152, 29, OR),
            (149, 31, TURQUOISE),
            (145, 30, IVOIRE),
            (142, 29, TURQUOISE),
            (134, 25, IVOIRE),
            (127, 22, OR),
            (125, 21, IVOIRE),
            (114, 16, IVOIRE),
            (105, 14, IVOIRE),
            (78, 11, IVOIRE),
            (41, 10, IVOIRE),
            (0.1, 10, IVOIRE),
        ],
        n=48,
    )
    for i in range(32):
        u, _, v = rotation(i * tau / 32)
        q = u * 0.138 + Y * 0.0281
        m.face(
            [q + v * 0.003, q + u * 0.002 + Y * 0.0012, q - v * 0.003, q - u * 0.002 - Y * 0.001],
            IVOIRE,
            ÉMAIL,
        )
    m.finir(mat)
    m = Lot("Modele_Tasse", groupe="Pépinière")
    tourner(
        m,
        [
            (0.1, 1, BLEU),
            (52, 1, IVOIRE),
            (76, 6, IVOIRE),
            (86, 14, TURQUOISE),
            (88, 16, OR),
            (85, 18, TURQUOISE),
            (76, 12, IVOIRE),
            (56, 8, IVOIRE),
            (0.1, 8, IVOIRE),
        ],
    )
    tourner(
        m,
        [
            (34, 8, TURQUOISE),
            (39, 10, TURQUOISE),
            (40, 15, IVOIRE),
            (45, 19, IVOIRE),
            (51, 26, IVOIRE),
            (57, 41, OR),
            (58, 44, TURQUOISE),
            (60, 66, TURQUOISE),
            (62, 84, OR),
            (62, 86, IVOIRE),
            (63, 100, TURQUOISE),
            (64, 106, OR),
            (65, 108, OR),
            (63, 111, IVOIRE),
            (60, 110, IVOIRE),
            (59, 102, IVOIRE),
            (57, 81, IVOIRE),
            (55, 53, IVOIRE),
            (40, 27, IVOIRE),
            (0.1, 18, IVOIRE),
        ],
        n=32,
    )
    for i in range(15):
        u, _, v = rotation(i * tau / 15)
        q = u * 0.0613 + 0.064 * Y
        m.face(
            [q - 0.011 * v, q + 0.0011 * u + 0.014 * Y, q + 0.011 * v, q - 0.0008 * u - 0.013 * Y],
            OR,
            LAITON,
        )
        m.face(
            [
                q - 0.007 * v + u * 0.0003,
                q + 0.0015 * u + Y * 0.009,
                q + 0.007 * v + u * 0.0003,
                q - 0.0007 * u - Y * 0.009,
            ],
            BLEU,
        )
    pts = [
        X * (0.055 + 0.043 * sin(pi * i / 20)) + 0.001 * Y * (64 + 29 * cos(i * pi / 20)) for i in range(21)
    ]
    m.courbe(pts, [0.009 + 0.003 * abs(cos(i * pi / 20)) for i in range(21)], TURQUOISE, ÉMAIL, 10)
    m.fut(0.089 * Y, 0.0925 * Y, 0.058, 0.058, "522617", ÉMAIL, 36)
    anneau(m, 0.093 * Y, X, Z, 0.056, 0.0016, "b47844", ÉMAIL, 32)
    for i in range(8):
        u = rotation(i * 0.208)[0]
        m.boule(0.0925 * Y + u * 0.051, (0.0026, 0.00071, 0.0025), "c89762", ÉMAIL, 7, 4)
    m.finir(mat)
    # Deux couverts aux profils différents. La fourchette a quatre dents séparées.
    m = Lot("Modele_Couvert", groupe="Pépinière")
    acier = "b2c2bf"
    for s in (-1, 1):
        c = X * 0.187 * s
        pts = [
            c + Z * z + Y * y for z, y in ((0.102, 0.008), (0.076, 0.007), (0.013, 0.012), (-0.041, 0.014))
        ]
        m.courbe(pts, [0.009, 0.008, 0.005, 0.0064], acier, FER, 10)
        m.boule(pts[0], (0.011, 0.005, 0.014), acier, FER, 12, 7)
        m.boule(pts[0] + Y * 0.005, (0.005, 0.002, 0.006), OR, LAITON, 10, 5)
        m.fut(pts[2] + Z * 0.005, pts[2] + Z * 0.011, 0.007, 0.007, OR, LAITON, 12)
        if s == 1:
            m.boule(c - Z * 0.063 + Y * 0.01, (0.019, 0.005, 0.035), acier, FER, 19, 8)
        else:
            m.taille_douce(c - Z * 0.048 + Y * 0.011, (0.027, 0.007, 0.023), acier, FER, k=2, coupe=0.003)
            for i in (-3, -1, 1, 3):
                d = c + X * i * 0.00346
                m.poutre(d - Z * 0.055 + Y * 0.009, d - Z * 0.097 + Y * 0.006, 0.0044, acier, FER)
    m.finir(mat)


def viennoiserie(mat):
    m = Lot("Modele_Croissant", groupe="Pépinière")

    # Les stries courent autour de l'axe du feuilletage. Le diamètre diminue aux pointes.
    def couche(k, j):
        a, b = k / 94, tau * j / 24
        z = (a - 0.5) * 2.0
        delta = pi * (a - 0.5) * 0.81
        u = V((sin(delta), 0.0, -cos(delta)))
        centre = 0.122 * u + Z * 0.089
        base = max(0.0, 1 - z * z) ** 0.741 * 0.053 + 0.0035
        enroulement = 2 * pi * (a * 6.873) + 0.231 * sin(b) + 0.179 * cos(b * 2.7)
        pli = (
            0.978
            - 0.172 * exp(-((cos(enroulement * 0.5) * 7) ** 2))
            + 0.055 * cos(enroulement * 3.1)
            + 0.019 * sin(2 * b + 7.0 * a)
        )
        rayon = base * pli
        pos = centre + u * (rayon * cos(b)) + Y * (0.816 * rayon * sin(b) + base * 0.721 + 0.004)
        pos.y = max(0.003, pos.y)
        return pos, pli

    def sommet(k, j):
        return couche(k, j)[0]

    def normal(k, j):
        return (
            (sommet(k, j + 1) - sommet(k, j - 1))
            .cross(sommet(min(k + 1, 94), j) - sommet(max(0, k - 1), j))
            .normalized()
        )

    for k in range(94):
        for j in range(24):
            iso = [(k, j), (k + 1, j), (k + 1, j + 1), (k, j + 1)]
            tons = []
            for a, b in iso:
                q, g = couche(a, b)
                teinte = "ffc16b" if g < 0.91 else "c96820" if q.y > 0.047 else "e29337"
                tons.append(melange(teinte, 0.694 + q.y * 2.981 + 0.086 * sin(a * 1.381 + b * 0.16)))
            m.face(
                [sommet(a, b) for a, b in iso], mat=PATE, tons=tons, normales=[normal(a, b) for a, b in iso]
            )
    m.finir(mat)


def tarte(mat):
    """Rosace de quartiers de pomme, bord festonné et trois groseilles sur le glaçage."""
    m = Lot("Modele_Tartelette", groupe="Pépinière")
    m.fut(0.002 * Y, 0.026 * Y, 0.078, 0.092, "d67d32", PATE, 34)
    m.fut(0.026 * Y, 0.033 * Y, 0.082, 0.081, "db7118", ÉMAIL, 32)
    for j in range(32):
        a = tau * j / 32
        u = rotation(a)[0]
        m.boule(
            0.084 * u + 0.024 * Y,
            (0.011, 0.013, 0.011),
            melange("f5a444", 0.87 + 0.119 * cos(a * 3.57)),
            PATE,
            10,
            6,
        )
    for k, n in enumerate([18, 11]):
        for i in range(n):
            u, _, v = rotation(tau * i / n + k * 0.19)
            o = u * (0.053 - 0.026 * k) + Y * (0.034 + 0.009 * k)

            def point(a, r):
                return (
                    o
                    + v * (0.02 * a)
                    + Y * (0.0031 * a + 0.0025 * cos(a * pi))
                    + u * (0.011 * sin(pi * a) + r)
                )

            for j in range(8):
                t, w = 2 * j / 8 - 1, 2 * (j + 1) / 8 - 1
                m.face(
                    [point(t, -0.024), point(w, -0.024), point(w, 0.023), point(t, 0.023)],
                    "ffd163" if i % 2 else "ffb748",
                    PATE,
                )
                m.face(
                    [
                        point(t, 0.022),
                        point(t, 0.021) + Y * 0.004,
                        point(w, 0.021) + Y * 0.004,
                        point(w, 0.022),
                    ],
                    "b53b22",
                    ÉMAIL,
                )
    for i in range(3):
        q = 0.011 * rotation(tau * i / 3)[0] + Y * 0.049
        m.boule(q, (0.012, 0.013, 0.012), "bd1e28", FRUIT, 13, 9)
        m.boule(q + 0.012 * Y, (0.003, 0.002, 0.003), "57201b", PLEIN)
    m.finir(mat)


def service(mat):
    faience(mat)
    viennoiserie(mat)
    tarte(mat)


def toile(m, p, u, v, c, rng):
    # La pièce de tissu repose sur la table. Le poids du vent augmente seulement sur la retombée.
    a = 0.849
    contour = [
        (-a - 0.026, -0.197),
        (-a - 0.021, -0.118),
        (-a - 0.017, -0.057),
        (-a - 0.014, -0.023),
        (-a - 0.009, -0.007),
        (-a + 0.006, 0.0),
    ]
    contour += [(-a + 0.037 + i * (2 * a - 0.074) / 20, 0.0) for i in range(21)]
    contour += [(-x, k) for x, k in contour[:6][::-1]]

    def bord(i, j):
        x, h = contour[i]
        t = j / 14
        prise = abs(h) / 0.197
        z = (t - 0.5) * 0.298
        ondulation = sin(t * 16.8 + x * 17.216)
        q = (
            p
            + u * (x + 0.021 * ondulation * prise)
            + v * z
            + Y * (0.859 + h + 0.011 * cos(14.381 * t) * prise)
        )
        return q, (abs(h) + x, z), 0.029 * prise

    for i in range(len(contour) - 1):
        for j in range(14):
            pts = [bord(a, b) for a, b in [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]]
            m.face(
                [q[0] for q in pts],
                IVOIRE if j in (0, 13) else c,
                ÉTOFFE if j in (0, 13) else TOILE,
                [q[1] for q in pts],
                [q[2] for q in pts],
            )
    for s in (-1, 1):
        for i in range(20):
            z = (i / 19 - 0.5) * 0.289
            point = p + u * s * (a + 0.028) + v * z + 0.668 * Y
            m.fut(point, point - 0.034 * Y, 0.002, 0.003, LIN, ÉTOFFE, 6)


def repas(m, p, a, etal, parasol):
    place = p + Y * 0.856
    rng = etal.rng
    u, _, v = rotation(a)
    auberge = m.nom == "Seuil_auberge-h"
    nappe = "598f74" if auberge else "d45836" if parasol else "385e73"
    # Deux personnes ont laissé leurs couverts, un troisième service attend au bout de la table.
    # Les objets s'alignent sur les planches et les nappes restent libres aux extrémités.
    for j, k in enumerate((-1, 1)):
        centre = p + v * 0.204 * k
        toile(m, centre, u, v, nappe, rng)
        q = centre + u * 0.318 * k + Y * 0.863
        angle = a + (0.0 if k == 1 else pi)
        w, y, t = rotation(angle)
        assiette = etal.lot("Assiette", "vaisselle")
        assiette.poser(q, w, y, t, "ffffff")
        etal.lot("Couvert", "vaisselle").poser(q, w, y, t, "ffffff")
        pose = rotation(angle + rng.uniform(-0.347, 0.391))
        tasse = q + w * 0.292 + t * rng.uniform(-0.027, 0.007)
        etal.lot("Tasse", "vaisselle").poser(tasse, *pose, "fff9ee")
        # Choix inspiré du verger. Ni recette ni quantité documentée.
        if (j == 1) == parasol:
            etal.lot("Tartelette", "vaisselle").poser(q + Y * 0.011, w, y, t, "fff6e8")
        else:
            ww, _, tt = rotation(angle + rng.uniform(-0.437, 0.487))
            etal.lot("Croissant", "vaisselle").poser(
                q + Y * 0.011, ww * 0.846, Y * 0.91, tt * 0.844, "ffffff"
            )
        for i in range(11):
            angle = rng.uniform(-pi, pi)
            r = rng.uniform(0.069, 0.116)
            d = q + r * (cos(angle) * u + sin(angle) * v) + Y * (0.012 + 0.006 * r / 0.116)
            rayon = rng.uniform(0.001, 0.0048)
            m.boule(d, (rayon, rayon * 0.674, rayon), "c57836", PATE, 6, 3)
    pichet(
        m, place - 0.594 * u + 0.192 * v + 0.008 * Y, a + pi, "247972" if not auberge else "984b2c", 0.802
    )
    o = place + 0.589 * u - 0.192 * v + Y * 0.007
    etal.lot("Assiette", "vaisselle").poser(o, 0.715 * u, Y * 0.88, 0.715 * v, "fff9e2")
    for j in range(3):
        q = o + rotation(j * tau / 3)[0] * 0.046 + Y * 0.049
        etal.fruit(q, 0.041)
    if not parasol:
        tourner(
            m,
            [
                (0.1, 0, BLEU),
                (52, 0, TURQUOISE),
                (74, 18, TURQUOISE),
                (87, 87, BLEU),
                (72, 138, TURQUOISE),
                (38, 183, IVOIRE),
                (32, 204, OR),
                (34, 21 + 202, BLEU),
                (32, 252, OR),
                (41, 257, OR),
                (42, 267, BLEU),
                (32, 268, TURQUOISE),
                (29, 229, BLEU),
                (0.6, 206, BLEU),
            ],
            place,
            n=27,
        )
        for j in range(15):
            direction, _, tr = rotation(j * 2.3999)
            base = place + 0.234 * Y
            sommet = base + Y * rng.uniform(0.097, 0.213) + direction * rng.uniform(0.037, 0.116)
            m.courbe(
                [base, base + 0.049 * Y + direction * 0.019, sommet], [0.004, 0.003, 0.0019], VERT, PLEIN, 5
            )
            if j % 3 != 1:
                for k in range(7):
                    tangent = rotation(tau * k / 7)[0]
                    m.fut(
                        sommet + tangent * 0.001,
                        sommet + tangent * 0.019 + Y * 0.009,
                        0.005,
                        0.008,
                        IVOIRE if j % 3 == 0 else GOUTTE,
                        PLEIN,
                        7,
                    )
                m.boule(sommet + 0.008 * Y, (0.011, 0.009, 0.011), OR, PLEIN, 9, 5)
            m.panneau(
                sommet - 0.044 * Y, tr * 0.174, Y * 0.169 + direction * 0.087, "ffefe2", FLEUR, 0.013, True
            )


def parasol_raye(m, p):
    # Les baleines soulèvent la toile, le feston est cousu à la tranche.
    m.fut(p + 0.72 * Y, p + Y * 3.271, 0.042, 0.034, CHENE, BOIS, 16)
    for h in (0.874, 1.76, 2.035, 2.651, 3.239):
        m.fut(p + Y * h, p + Y * (h + 0.058), 0.054, 0.049, OR, LAITON, 16)
    n = 16
    for j in range(n):

        def canopee(t, h):
            a = (j + t) * tau / n
            u = rotation(a)[0]
            y = 3.271 - 0.339 * h - 0.504 * h * h - 0.053 * h * sin(pi * t)
            return p + u * 1.65 * h + Y * y

        def tomber(t, h):
            u = rotation((j + t) * tau / n)[0]
            hauteur = 0.067 + 0.131 * sin(t * pi) ** 0.75
            return canopee(t, 1.0) + h * (u * (0.025 * cos(t * 4.29)) - Y * hauteur)

        teinte = "bc402f" if j % 2 else "fff1bc"
        for k in range(6):
            a, b = k / 6, (k + 1) / 6
            for i in range(9):
                h, g = i / 9, (i + 1) / 9
                points = [canopee(a, h), canopee(b, h), canopee(b, g), canopee(a, g)]
                m.face(points, teinte, ÉTOFFE, [(a, h), (b, h), (b, g), (a, g)])
            for h, g in [(0, 0.764), (0.764, 0.874), (0.874, 1.0)]:
                m.face(
                    [tomber(a, h), tomber(b, h), tomber(b, g), tomber(a, g)],
                    "e5a041" if h == 0.764 else teinte,
                    ÉTOFFE,
                    [(a, h * 0.11), (b, h * 0.11), (b, g * 0.11), (a, g * 0.11)],
                    [0.034 * h, 0.034 * h, 0.034 * g, 0.034 * g],
                )
        pts = [canopee(0, k / 10) - Y * 0.014 for k in range(11)]
        m.courbe(pts, [0.016] * 11, BOIS_BLOND, GRAVURE, 8)
        m.poutre(p + 2.059 * Y, pts[6], 0.027, CHENE, BOIS)
        m.boule(pts[-1], (0.032, 0.037, 0.031), OR, LAITON, 10, 6)
    m.fut(p + Y * 3.211, p + Y * 3.287, 0.155, 0.095, NOYER, GRAVURE, 16)
    m.boule(p + 3.335 * Y, (0.067, 0.096, 0.067), OR, LAITON, 16, 10)


def table(m, p, a, etal, parasol=False):
    p = V(p)
    u, _, v = rotation(a)
    for i in (-1, 0, 1):
        m.taille_douce(
            p + 0.808 * Y + i * 0.267 * v, (1.697, 0.091, 0.261), BOIS_BLOND, BOIS, rotation(a), 0, 0.014
        )
    for s in (-1, 1):
        for j in (-1, 1):
            m.taille_douce(
                p + Y * 0.477 + (0.836 * s + j * 0.097) * v,
                (1.861, 0.087, 0.187),
                CHENE,
                BOIS,
                rotation(a),
                0,
                0.013,
            )
        for t in (-1, 1):
            q = p + u * 0.631 * t
            m.poutre(q + 0.437 * s * v, q + 0.207 * s * v + 0.765 * Y, 0.119, CHEVRON)
            m.taille_douce(q + Y * 0.209 + 0.835 * s * v, (0.188, 0.449, 0.285), CHEVRON, BOIS, rotation(a))
            m.taille_douce(q + Y * 0.357, (0.127, 0.11, 1.77), NOYER, BOIS, rotation(a), 2, 0.008)
            m.taille_douce(q + Y * 0.717, (0.132, 0.101, 0.769), CHENE, BOIS, rotation(a), 2, 0.019)
            for k in (-1, 1):
                d = q + (0.836 * s + k * 0.098) * v + Y * 0.519
                m.fut(d, d + 0.003 * Y, 0.013, 0.012, FONTE, FER, 10)
            m.taille_douce(
                q + 0.835 * s * v + Y * 0.081, (0.202, 0.044, 0.301), FONTE, FER, rotation(a), coupe=0.016
            )
            m.poutre(
                q + Y * 0.277 + s * 0.34 * v, q + Y * 0.713 - u * t * 0.411 + 0.332 * s * v, 0.075, CHENE
            )
    m.poutre(p + Y * 0.317 - 0.764 * u, p + Y * 0.317 + 0.764 * u, 0.097, NOYER)
    m.obstacle(p + 0.39 * Y, (1.861, 0.84, 2.039), a)
    if parasol:
        parasol_raye(m, p)
    repas(m, p, a, etal, parasol)
