"""Objets à portée de main. Origine au sol, côté visible vers +z, cotes en mètres.

Le mobilier et les appuis sont indépendants. Les pieds, le plateau, les étoffes
et la vaisselle restent des formes modifiables dans Blender. Les modèles peuvent
être posés sous un repère de pièce ou sur un ancien plan existant.
"""

from math import sin, cos, tau, pi, sqrt
from maillage import (
    BOIS,
    GRÈS,
    FER,
    LAITON,
    ÉMAIL,
    PATE,
    ÉTOFFE,
    LAMPE,
    FEU,
    LIMBE,
    PETALE,
    FRUIT,
    PLEIN,
    V,
    melange,
)
from interieurs_001_blender import cadre, losange
from profils import tour, cercle

BOIS_NOIR = "442b24"
CHENE = "8b5938"
NOYER = "61412e"
BRONZE = "b18149"
OR = "dbb872"
FER_NOIR = "39353a"
LIN = "ece0bf"
CIRE = "f6e2b4"
PAGES = "d5bb86"
ENCRES = ("63332d", "374855", "524d34", "833d2c", "4b7158", "503a3b", "845231")
LAINES = ("27495c", "9a5142", "536f64", "455584", "a57743")
GRAIS = ("4b7479", "c47a50", "9b905e", "d6c196", "52667d")


def rang(m, p, q, r, ton, mat=BOIS, n=8):
    m.fut(p, q, r, r, ton, mat, n, cap=False)


def lame(m, p, dimensions, ton, mat=BOIS):
    k = max(range(3), key=lambda j: dimensions[j])
    m.taille_douce(p, dimensions, ton, mat, k=k, coupe=0.014)


def battant(m, w=1.58, h=2.57, *, teinte=NOYER, fer=FER_NOIR, soleil=False):
    """Battants jumelés montés contre une paroi existante."""
    m.bloc((0, h * 0.5, 0.014), (w + 0.11, h + 0.045, 0.089), BOIS_NOIR, BOIS)
    for s in (-1, 1):
        for u, diam, c in [
            (0.5, 0.121, teinte),
            (0.50 + 0.106 / w, 0.081, BOIS_NOIR),
            (0.5 + 0.152 / w, 0.031, teinte),
        ]:
            lame(m, (s * w * u, h * 0.5, 0.116), (diam, h + 0.014, 0.163), c)
        for t in (0.157, h - 0.11):
            m.taille_douce((s * (w * 0.5 + 0.03), t, 0.152), (0.261, 0.154, 0.204), teinte, BOIS)
        x = s * w * 0.249
        for j in range(5):
            u = s * w * (j + 0.5) * 0.1
            m.bloc(
                (u, h * 0.5, 0.07),
                (0.1 * w - 0.005, h - 0.018, 0.076),
                melange(teinte, m.r.uniform(0.864, 1.083)),
                BOIS,
            )
        r = w * 0.424
        for y, ht in [(h * 0.226, h * 0.355), (h * 0.714, h * 0.463)]:
            cadre(m, x, y, 0.113, r, ht, 0.064, melange(teinte, 1.18), BOIS, 0.057)
            cadre(m, x, y, 0.138, r - 0.096, ht - 0.096, 0.019, BOIS_NOIR, BOIS, 0.029)
            if soleil:
                losange(m, x, y, 0.128, 0.184 * r, 0.234 * ht, BRONZE, LAITON, 0.03)
        for t in (0.086, 0.415, 0.883):
            y = t * h
            m.taille_douce((s * w * 0.342, y, 0.178), (w * 0.304, 0.052, 0.045), fer, FER, k=0)
            for u in (0.251, 0.426):
                m.disque(s * w * u, y, 0.206, 0.014, BRONZE, LAITON, 8, 0.014)
            for k in (-1, 1):
                m.courbe(
                    [
                        (s * w * 0.291, y, 0.179),
                        (s * w * 0.184, y + 0.016 * k, 0.18),
                        (s * w * 0.154, y + 0.062 * k, 0.18),
                        (s * w * 0.173, y + 0.084 * k, 0.18),
                    ],
                    0.012,
                    fer,
                    FER,
                    5,
                )
        u = s * min(w * 0.09, 0.134)
        m.disque(u, 1.088, 0.162, 0.065, fer, FER, 14, 0.067)
        cercle(m, (u, 1.019, 0.219), 0.074, 0.013, BRONZE, LAITON, 16)
        m.boule((u, 1.084, 0.204), (0.028, 0.031, 0.047), OR, LAITON)
    lame(m, (0, h + 0.053, 0.129), (w + 0.359, 0.145, 0.206), teinte)
    lame(m, (0, h + 0.171, 0.129), (w + 0.499, 0.079, 0.26), BOIS_NOIR)
    m.bloc((0, 0.026, 0.13), (w + 0.371, 0.062, 0.293), "887663", GRÈS)


def cierge(m, x, y, z, h=0.253, r=0.043, *, allume=True, cire=CIRE, luxe=1):
    """Mèche et trois lobes de flamme, ajout de lumière à la charge de la pièce."""
    with m.repere(x, y, z):
        m.couronne(0, 0.015, 0, r * 1.584, 0.03, BRONZE, LAITON, 10)
        m.fut((0, 0, 0), (0, h, 0), r, r * 0.971, cire, PATE, 10)
        if luxe:
            for a, l in ((0.621, 0.334), (2.143, 0.21), (4.13, 0.53)):
                m.boule(
                    (0.956 * r * sin(a), h - l * h * 0.51, r * 0.936 * cos(a)),
                    (r * 0.128, l * h * 0.527, r * 0.16),
                    cire,
                    PATE,
                    5,
                    3,
                )
        rang(m, (0, h - 0.001, 0), (0.002, h + 0.025, 0), 0.003, BOIS_NOIR, PLEIN, 4)
        if allume:
            k = min(0.153, max(0.061, r * 2.15))
            for u, v, rayon, ton in [
                (0.13, 0.5, 0.192, "ff8b32"),
                (0.486, 0.439, 0.138, "ffc061"),
                (0.865, 0.29, 0.075, "ffefbd"),
            ]:
                m.boule(
                    (k * u**2 * 0.125, h + 0.019 + u * k, 0),
                    (k * rayon, k * v, k * rayon),
                    ton,
                    FEU if u < 0.73 else LAMPE,
                    7,
                    4,
                )


def chandelier(m, x, y, z, h=0.676, n=3):
    with m.repere(x, y, z):
        tour(
            m,
            (0, 0, 0),
            [
                (a * h, b * h)
                for a, b in [
                    (0, 0.207),
                    (0.054, 0.214),
                    (0.096, 0.132),
                    (0.17, 0.089),
                    (0.241, 0.121),
                    (0.293, 0.063),
                    (0.318, 0.041),
                    (0.718, 0.028),
                    (0.739, 0.071),
                    (0.788, 0.071),
                    (0.795, 0.044),
                    (0.9, 0.057),
                    (0.964, 0.139),
                    (1.0, 0.139),
                ]
            ],
            BRONZE,
            LAITON,
            14,
            boucher=True,
        )
        for j in range(n):
            u = (j - (n - 1) * 0.5) * 0.312
            x0 = u * h
            if u:
                pts = [
                    (
                        x0 * (1.0 - cos(i * pi / 12)) * 0.5,
                        h * (0.45 + 0.355 * i / 12 - 0.058 * sin(i * tau / 12)),
                        0.0,
                    )
                    for i in range(13)
                ]
                m.courbe(pts, 0.027 * h, BRONZE, LAITON, 7)
                m.couronne(x0, 0.819 * h, 0, 0.108 * h, 0.054 * h, OR, LAITON, 10)
            cierge(m, x0, h * (0.846 if u else 0.997), 0, m.r.uniform(0.27, 0.466) * h, 0.052 * h)


def vase(m, x, y, z, h, couleur, *, anse=False, n=16, profil=None):
    serie = profil or [
        (0, 0.225),
        (0.061, 0.239),
        (0.087, 0.187),
        (0.215, 0.284),
        (0.379, 0.33),
        (0.52, 0.319),
        (0.74, 0.172),
        (0.815, 0.117),
        (0.923, 0.116),
        (0.964, 0.172),
        (1.0, 0.177),
        (1.0, 0.135),
        (0.91, 0.077),
    ]
    with m.repere(x, y, z):
        tour(m, (0, 0, 0), [(a * h, b * h) for a, b in serie], couleur, ÉMAIL, n, boucher=True, nuance=0.045)
        if not profil:
            for t, r in ((0.088, 0.188), (0.52, 0.323), (0.74, 0.173), (0.787, 0.147), (0.979, 0.177)):
                cercle(m, (0, t * h, 0), r * h, 0.011 * h, OR, LAITON, n, frontal=False, pans=4)
            if anse:
                m.courbe(
                    [
                        (h * (0.112 + 0.342 * sin(i * pi / 15)), h * (0.861 - 0.557 * i / 15), 0)
                        for i in range(14)
                    ],
                    h * 0.042,
                    couleur,
                    ÉMAIL,
                    7,
                    lisser=True,
                )


def bouquet(m, x, y, z, h=0.371, *, teinte="376577", petales=("ffe4a8", "ec995f", "ffc668"), n=8):
    vase(m, x, y, z, h, teinte)
    with m.repere(x, y + h * 0.938, z):
        for j in range(n):
            a = j * 2.4
            r = h * sqrt((j + 0.183) / n) * 0.75
            p = V((r * sin(a), h * m.r.uniform(0.729, 1.443) - 0.52 * r, r * cos(a)))
            rang(m, (0, 0, 0), p, 0.008 * h, "465931", LIMBE, 4)
            for s in (-1, 1):
                o = p * m.r.uniform(0.218, 0.687)
                v = V((0.207 * h * s * cos(a), 0.21 * h, -0.207 * h * s * sin(a)))
                m.face(
                    [
                        o,
                        o + v * 0.625 + V((sin(a) * 0.075 * h, 0.022 * h, cos(a) * 0.075 * h)),
                        o + v,
                        o + v * 0.391 - V((sin(a) * 0.064 * h, 0.027 * h, cos(a) * 0.064 * h)),
                    ],
                    "728a4e",
                    LIMBE,
                )
            ton = m.r.choice(petales)
            u = V((cos(a), 0, -sin(a))) * h
            v = V((sin(a) * 0.528, -0.849, cos(a) * 0.528)) * h
            for i in range(7):
                b = i * tau / 7
                d = u * cos(b) + v * sin(b)
                t = v * cos(b) - u * sin(b)
                m.face(
                    [p, p + 0.113 * d - 0.046 * t, p + 0.134 * d, p + 0.113 * d + 0.046 * t],
                    ton,
                    PETALE,
                    tons=("c69346", ton, melange(ton, 1.32), ton),
                )
            m.boule(p, (0.047 * h,) * 3, "ffca43", FRUIT, 5, 3)


def etagere(m, w=1.67, h=2.48, *, rayons=5, stock="livres", teinte=NOYER):
    m.bloc((0, h * 0.497, -0.176), (w, h, 0.078), BOIS_NOIR, BOIS)
    for s in (-1, 1):
        lame(m, (s * (w - 0.094) / 2, h / 2.0, 0), (0.098, h, 0.441), teinte)
        m.bloc((s * (w - 0.101) / 2, h / 2.0, 0.223), (0.024, h, 0.025), CHENE, BOIS)
    for y, dep in [(0.085, 0.536), (h - 0.026, 0.494), (h + 0.052, 0.579)]:
        lame(m, (0, y, 0), (w + 0.105, 0.107, dep), teinte)
    intervalle = (h - 0.226) / rayons
    for i in range(rayons):
        y = 0.137 + intervalle * i
        lame(m, (0, y, 0.003), (w - 0.119, 0.052, 0.415), teinte)
        debut = 0.156 - 0.5 * w
        fin = w * 0.5 - 0.142
        if stock == "livres" and i or stock == "mixte" and i % 3 == 2:
            while debut < fin - 0.089:
                ep = m.r.uniform(0.046, 0.089)
                e = ep * 0.5
                t = debut + e
                H = m.r.uniform(0.578, 0.889) * intervalle
                soleil = m.r.choice(ENCRES)
                z = m.r.uniform(0.113, 0.184)
                if m.r.random() < 0.111:
                    debut += 0.082
                    continue
                m.bloc((t, y + 0.024 + 0.5 * H, z - 0.124), (ep - 0.003, H, 0.242), soleil, BOIS)
                for hauteur in [0.11, 0.836]:
                    m.bloc((t, y + 0.024 + H * hauteur, z), (0.91 * ep, 0.012, 0.008), BRONZE, LAITON)
                if m.r.random() < 0.618:
                    m.bloc((t, y + 0.024 + H * 0.617, z), (0.733 * ep, 0.045, 0.009), PAGES, PATE)
                debut += ep + 0.003
        elif stock in ("mixte", "officine", "cuisine") and i:
            while debut < fin - 0.172:
                H = min(fin - debut, m.r.uniform(0.572, 0.881) * intervalle)
                t = debut + 0.342 * H
                if stock == "cuisine" and i % 2 == 0:
                    for j in range(5):
                        m.couronne(
                            t, y + 0.042 + j * 0.032, 0.035, 0.373 * H + j * 0.0021, 0.021, LIN, ÉMAIL, 12
                        )
                else:
                    vase(m, t, y + 0.031, 0.021, H, m.r.choice(GRAIS), n=9)
                debut += 0.79 * H + 0.018
        else:
            for s in (-1, 1):
                t = s * w * 0.212
                m.bloc((t, y + 0.372 * intervalle, 0), (0.385 * w, 0.633 * intervalle, 0.341), CHENE, BOIS)
                m.bloc((t, y + 0.627 * intervalle, 0.016), (0.396 * w, 0.074, 0.396), NOYER, BOIS)
                m.bloc((t, y + 0.423 * intervalle, 0.192), (0.121, 0.081, 0.013), PAGES, PATE)


def parchemin(m, x, y, z, w=0.339, h=0.252, *, ouvert=True, teinte="894339", enluminure=False):
    """Couverture sur charnière et feuillets cintrés. Le dessin ne contient aucun texte."""
    with m.repere(x, y, z):
        if not ouvert:
            for t in (0.0, 0.062):
                lame(m, (0, t + 0.006, 0), (w * 0.541, 0.013, h + 0.012), teinte)
            m.bloc((0, 0.038, 0), (w * 0.513, 0.054, h), PAGES, PATE)
            m.fut((-w * 0.262, 0.038, h * 0.515), (-w * 0.262, 0.038, -h * 0.515), 0.035, 0.035, teinte, BOIS, 9)
            losange_horizontal(m, 0, 0.076, 0, w * 0.16, h * 0.392, OR, LAITON)
            return
        for s in (-1, 1):
            m.taille_douce((s * w * 0.253, 0.009, 0), (w * 0.499, 0.019, h + 0.032), teinte, BOIS, coupe=0.008)

            def feuille(t, v):
                return (s * t * w * 0.471, 0.036 + 0.019 * sin(t * pi) + 0.229 * h * (1 - t) * t, v * h)

            for i in range(10):
                a, b = i * 0.1, (i + 1) * 0.1
                m.face([feuille(a, -0.5), feuille(a, 0.5), feuille(b, 0.5), feuille(b, -0.5)], LIN, PATE)
                for k in (-0.5, 0.5):
                    p, q = feuille(a, k), feuille(b, k)
                    m.face([p, q, (q[0], 0.017, q[2]), (p[0], 0.017, p[2])], PAGES, PATE)
            if enluminure:
                _page_ornee(m, s, w, h, feuille)
                continue
            for j in range(14):
                v = j * 0.059 - 0.381
                a, b = (0.12, 0.894 if j % 5 != 4 else 0.551)
                pts = [V(feuille(a + (b - a) * i / 6, v)) + V((0, 0.0013, 0)) for i in range(7)]
                m.courbe(pts, 0.00137, "a45b34" if j == 0 else "735138", PLEIN, 3, cap=False)


def _page_ornee(m, s, w, h, feuille):
    """Encre et or sur feuillet galbé. Motif abstrait, sans texte d'une œuvre."""
    or_mat, bleus, grenat, brun = "c28d33", "2e5362", "90392d", "453431"

    def point(u, v, relief):
        x, y, z = feuille(u if s > 0 else 1 - u, v)
        return x, y + 0.0017 + relief, z

    def bande(u, v, b, t, c, relief=0.0):
        n = max(1, int(b * 15))
        for i in range(n):
            a = u + b * i / n
            k = a + b / n
            m.face(
                [point(a, v, relief), point(k, v, relief), point(k, v + t, relief), point(a, v + t, relief)],
                c,
                PLEIN,
            )

    for k in range(3):
        file = 0.049 + 0.014 * k
        ep = (0.012, 0.003, 0.006)[k]
        ton = (or_mat, grenat, bleus)[k]
        for j in (-1, 1):
            bord = 0.5 + j * (0.5 - file)
            bande(bord, -0.452, ep, 0.909, ton)
            bande(0.048, bord - 0.5, 0.912, ep * 0.776, ton)
    for a, b in [(u, v) for u in (0.054, 0.954) for v in (-0.448, 0.448)]:
        bande(a - 0.017, b - 0.012, 0.034, 0.024, grenat, 0.0008)
    # La lettrine est une roue enluminée avec quatre fleurons.
    bande(0.104, -0.392, 0.217, 0.166, bleus, 0.0003)
    bande(0.119, -0.38, 0.188, 0.142, grenat, 0.0007)
    for j in range(12):

        def etoile(i, r):
            a = i * tau / 12
            return point(0.213 + 0.086 * r * cos(a), -0.309 + 0.062 * r * sin(a), 0.0014)

        m.face([etoile(j, 0.211), etoile(j, 1), etoile(j + 0.5, 0.562), etoile(j + 1, 0.211)], or_mat, PLEIN)
    bande(0.384, -0.379, 0.431, 0.012, grenat)
    bande(0.454, -0.354, 0.311, 0.006, or_mat)
    for i in range(19):
        v = -0.321 + 0.038 * i
        u = 0.356 if i < 3 else (0.148 if i == 10 else 0.109)
        fin = 0.646 if i in (9, 18) else 0.901
        k = 0
        while u < fin - 0.037:
            b = min(0.109 + 0.052 * sin(k * 2.37 + i * 0.97 + s), fin - u)
            t = grenat if (i == 10 and k == 0 or i < 3) else brun
            bande(u, v, b, 0.0051, t)
            # Pattes d'encre discrètes et interruptions entre les mots.
            for j in range(int(b / 0.017)):
                a = u + 0.0062 + 0.0171 * j
                hauteur = 0.009 + 0.007 * sin(1.37 * j + 0.774 * i)
                bande(a, v - hauteur, 0.0042, hauteur + 0.0073, t)
            u += b + 0.025
            k += 1
    bande(0.317, 0.405, 0.374, 0.006, or_mat)
    bande(0.46, 0.395, 0.073, 0.023, grenat, 0.0007)


def losange_horizontal(m, x, y, z, l, p, ton, mat=ÉTOFFE):
    m.face([(x - l, y, z), (x, y, z + p), (x + l, y, z), (x, y, z - p)], ton, mat)


def carpette(m, x, y, z, l, d, teinte="813c3f", bord="dda155", centre=True):
    """Velours à bords cousus, dents tissées et frange sur les petits côtés."""
    with m.repere(x, y, z):
        m.bloc((0, 0.011, 0), (l, 0.022, d), teinte, ÉTOFFE)
        for t, ep, tinte in (
            (0.05, 0.021, bord),
            (0.097, 0.046, melange(teinte, 0.55)),
            (0.174, 0.012, bord),
            (0.206, 0.017, bord),
        ):
            for s in (-1, 1):
                m.bloc((s * (l / 2 - t), 0.021, 0), (ep, 0.011, d - 2 * t + ep), tinte, ÉTOFFE)
                m.bloc((0, 0.021, s * (d / 2 - t)), (l - 2 * t - ep, 0.011, ep), tinte, ÉTOFFE)
        for s in (-1, 1):
            for i in range(max(6, int(l / 0.031))):
                u = (i + 0.5) * l / int(l / 0.031) - l * 0.5
                q = d * 0.5 * s
                rang(
                    m,
                    (u, 0.009, q),
                    (u + m.r.uniform(-0.009, 0.009), 0.004, q + s * m.r.uniform(0.066, 0.118)),
                    0.008,
                    m.r.choice((bord, LIN)),
                    ÉTOFFE,
                    4,
                )
            count = int((d - 0.519) / 0.174)
            for i in range(count):
                v = (i + 0.5) * (d - 0.531) / count - d * 0.5 + 0.2655
                losange_horizontal(m, s * (l * 0.5 - 0.131), 0.028, v, 0.042, 0.076, bord)
        if centre:
            for r, t in (
                (0.353, bord),
                (0.336, melange(teinte, 0.53)),
                (0.302, teinte),
                (0.186, bord),
                (0.175, teinte),
                (0.066, bord),
            ):
                losange_horizontal(m, 0, 0.03 + 0.016 * (0.353 - r), 0, l * r, d * r, t)
            for a in range(8):
                t = a * pi * 0.25
                losange_horizontal(m, 0.239 * l * sin(t), 0.037, 0.239 * d * cos(t), l * 0.037, d * 0.041, bord)


def pietement(m, w, d, h, teinte=NOYER):
    for s in (-1, 1):
        for k in (-1, 1):
            x = s * (w / 2 - 0.121)
            z = k * (d / 2 - 0.13)
            tour(
                m,
                (x, 0, z),
                [
                    (h * e, r)
                    for e, r in [
                        (0, 0.058),
                        (0.083, 0.064),
                        (0.12, 0.038),
                        (0.39, 0.052),
                        (0.49, 0.073),
                        (0.561, 0.036),
                        (0.73, 0.057),
                        (0.769, 0.066),
                        (0.795, 0.058),
                        (0.887, 0.068),
                        (0.934, 0.071),
                    ]
                ],
                teinte,
                BOIS,
                9,
            )
        m.bloc((0, h - 0.178, s * (d / 2 - 0.127)), (w - 0.23, 0.156, 0.051), teinte, BOIS)
        m.bloc((s * (w / 2 - 0.12), h - 0.177, 0), (0.059, 0.157, d - 0.212), teinte, BOIS)
    n = max(3, round(d / 0.228))
    for j in range(n):
        lame(
            m,
            (0, h - 0.052, d * ((j + 0.5) / n - 0.5)),
            (w, 0.104, d / n - 0.0025),
            melange(teinte, m.r.uniform(1.021, 1.129)),
        )


def coffre(m, w=0.953, h=0.498, prof=0.529, teinte=NOYER):
    for s in (-1, 1):
        for k in (-1, 1):
            lame(m, (s * (w * 0.5 - 0.069), 0.071, k * (prof * 0.5 - 0.068)), (0.094, 0.144, 0.084), BOIS_NOIR)
    m.bloc((0, h * 0.48, 0), (w - 0.027, h * 0.69, prof - 0.022), teinte, BOIS)
    for t in (0.172, 0.75, 0.91):
        lame(m, (0, h * t, 0), (w, 0.066, prof), melange(teinte, 1.167))
    for s in (-1, 1):
        m.bloc((s * w * 0.354, 0.52 * h, prof / 2), (0.063, h * 0.736, 0.021), FER_NOIR, FER)
        m.bloc((s * w * 0.354, 0.91 * h + 0.036, 0), (0.063, 0.018, prof + 0.025), FER_NOIR, FER)
        for j in (0.21, 0.68, 0.84):
            m.disque(s * w * 0.354, j * h, prof * 0.5 + 0.018, 0.013, BRONZE, LAITON, 7, 0.009)
        cercle(m, (s * w * 0.497, 0.48 * h, 0.0), 0.064, 0.014, FER_NOIR, FER, 12, frontal=False, pans=4)
    m.bloc((0, 0.713 * h, 0.5 * prof + 0.01), (0.102, 0.133, 0.029), BRONZE, LAITON)
    m.disque(0, 0.71 * h, 0.5 * prof + 0.029, 0.017, FER_NOIR, FER, 9, 0.012)


def lit(m, w=1.309, d=2.132, ton="386275", *, bois=NOYER, coussin=LIN):
    """Le chevet est au nord (-z). Le couvre-lit retombe sur les deux longerons."""
    for s in (-1, 1):
        u = (w - 0.117) * s / 2
        lame(m, (u, 0.299, 0), (0.118, 0.192, d), bois)
        for k in (-1, 1):
            v = (d - 0.08) * k * 0.5
            haut = 0.822 if k > 0 else 1.144
            lame(m, (u, haut * 0.467, v), (0.127, haut * 0.934, 0.123), bois)
            tour(
                m,
                (u, haut * 0.925, v),
                [(0, 0.089), (0.029, 0.086), (0.066, 0.057), (0.081, 0.069), (0.128, 0.049)],
                CHENE,
                BOIS,
                9,
            )
            m.boule((u, haut + 0.079, v), (0.069,) * 3, BRONZE, LAITON, 10, 5)
            if s == 1:
                h = 0.537 if k > 0 else 0.719
                lame(m, (0, h, v), (w - 0.131, haut - 0.44, 0.068), bois)
                cadre(m, 0, h, v + 0.04, w - 0.297, haut - 0.541, 0.034, CHENE, BOIS)
                lame(m, (0, h + (haut - 0.384) / 2, v), (w - 0.082, 0.069, 0.118), CHENE)
    m.taille_douce((0, 0.441, 0), (w - 0.161, 0.211, d - 0.144), LIN, ÉTOFFE, k=2, coupe=0.075)
    for j in range(2 if w > 1.47 else 1):
        x = (j - 0.5) * w * 0.421 if w > 1.47 else 0
        with m.repere(x, 0.551, -d * 0.322, a=m.r.uniform(-0.043, 0.043)):
            m.taille_douce((0, 0.016, 0.0), (0.637, 0.172, 0.408), coussin, ÉTOFFE, k=0, coupe=0.058)
            for k in (-1, 1):
                m.boule((0.319 * k, 0.013, 0), (0.058, 0.073, 0.189), coussin, ÉTOFFE, 8, 4)
            for v in (-0.193, 0.193):
                rang(m, (-0.318, 0.023, v), (0.318, 0.023, v), 0.006, PAGES, ÉTOFFE, 5)
    motif = m.r.uniform(-pi, pi)

    def ligne(t):
        sommets = []
        for i in range(33):
            u = (i - 16) / 16
            pli = max(0.0, (abs(u) - 0.749) / 0.251)
            courbe = sin(pli * pi * 0.5)
            ondulation = 0.027 * sin(t * 24.57 + motif) + 0.011 * cos(t * 46.0 + 0.78 * motif)
            fronce = 0.013 * sin(9.42 * u + 2.218 * t + motif) + 0.016 * cos(t * 14.432 + u * 5.427)
            x = (u / abs(u) if u else 0.0) * (
                (w * 0.5 - 0.132) * min(abs(u) / 0.749, 1.0) + (0.147 + ondulation) * courbe
            )
            v = d * (-0.207 + 0.616 * t) + 0.023 * sin(7.0 * u + motif) * (1.0 - t)
            y = 0.591 + fronce + 0.011 * sin(v * 9.0) - (1.0 - cos(pli * pi * 0.5)) * (0.337 + ondulation)
            sommets.append((x, y, v))
        return sommets

    anneau = ligne(0)
    for i in range(1, 28):
        courant = ligne(i / 27.0)
        c = LIN if i in (1, 2, 4, 24) else melange(ton, 0.621) if i in (3, 25) else ton
        for j in range(32):
            m.face([anneau[j], courant[j], courant[j + 1], anneau[j + 1]], c, ÉTOFFE)
        if i in (1, 4, 24, 27):
            m.courbe(courant, 0.008, BRONZE if i in (4, 24) else PAGES, ÉTOFFE, 5)
        anneau = courant


def tenture(m, w, h, ton, *, bord="d9af65", fleur="f2d896", branches=8, tringle=True):
    """Tenture plissée et broderie appliquée sur son drapé, axe vertical au centre."""

    # Même surface pour le fond, les fils de passementerie et les pendants.
    def point(u, v, sur=0.0):
        retombe = 0.131 * (0.5 - abs(u)) * (0.5 - v)
        pli = sin(u * tau * 3.93 + 0.58 * v) + 0.39 * sin(u * tau * 6.047 - 0.383 * v)
        return w * u, h * (v - retombe), w * 0.017 * pli * (0.76 + 0.451 * v) + sur

    us = [-0.5 + i / 32 for i in range(33)]
    vs = [-0.5, -0.478, -0.467, -0.448, -0.438, -0.274, -0.123, 0.0, 0.14, 0.29, 0.432, 0.445, 0.471, 0.48, 0.5]
    for j, (b, c) in enumerate(zip(vs, vs[1:])):
        for i, (l, r) in enumerate(zip(us, us[1:])):
            fond = bord if j in (1, 3, 10, 12) or i in (1, 30) else ton
            m.face(
                [point(l, b), point(r, b), point(r, c), point(l, c)],
                melange(fond, 0.901 + 0.127 * cos(l * 3.93 * tau + 0.58 * c)),
                ÉTOFFE,
            )

    def fil(p, q, couleur=bord):
        for i in range(len(p) - 1):
            # Aux deux pointes, les deux bords du fil se rejoignent.
            # Un quadrilatère replié donnerait un triangle sans aire.
            bordure = [point(*p[i], 0.006)]
            if max(abs(x - y) for x, y in zip(p[i], q[i])) > 1e-8:
                bordure.append(point(*q[i], 0.006))
            bordure.append(point(*q[i + 1], 0.006))
            if max(abs(x - y) for x, y in zip(p[i + 1], q[i + 1])) > 1e-8:
                bordure.append(point(*p[i + 1], 0.006))
            if len(bordure) >= 3:
                m.face(bordure, couleur, ÉTOFFE)

    def rayon(a, r):
        return r * sin(a), r * cos(a) * w / h

    for r, e in [(0.059, 0.026), (0.309, 0.019), (0.348, 0.006)]:
        angles = [i * tau / 56 for i in range(57)]
        fil([rayon(a, r - e) for a in angles], [rayon(a, r + e) for a in angles])
    for i in range(branches):
        a = i * tau / branches
        n = 8
        petales = []
        for s in (-1, 1):
            petales.append(
                [
                    rayon(a + s * 0.316 * sin(pi * j / n) * (8 / branches), 0.084 + 0.207 * j / n)
                    for j in range(n + 1)
                ]
            )
        fil(*petales, fleur if i % 2 else bord)
    for s in (-1, 1):
        for j in range(-2, 3):
            u, v = s * 0.396, j * 0.156
            fil(
                [(u, v - 0.055), (u - 0.021, v), (u, v + 0.055)],
                [(u, v - 0.055), (u + 0.021, v), (u, v + 0.055)],
                fleur,
            )
        v = s * 0.356
        for j in (-1, 0, 1):
            u = 0.218 * j
            if abs(v) * h > 0.389 * w:
                fil(
                    [(u - 0.091, v), (u, v - 0.028), (u + 0.091, v)],
                    [(u - 0.091, v), (u, v + 0.028), (u + 0.091, v)],
                )
    if not tringle:
        return
    r = min(0.036, w * 0.021)
    rang(m, (-0.61 * w, h * 0.5, 0), (0.61 * w, h * 0.5, 0), r, NOYER, BOIS, 10)
    for s in (-1, 1):
        m.boule((0.61 * s * w, h * 0.5, 0), (2.12 * r, 1.71 * r, 1.71 * r), OR, LAITON, 10, 6)
        rang(m, (s * 0.562 * w, h * 0.5, -0.238), (s * 0.562 * w, h * 0.5, 0.014), r, BRONZE, LAITON)
    for j in range(-5, 6):
        x, y, z = point(j * 0.088, -0.5)
        m.fut((x, y - 0.016, z), (x, y - 0.092 * w, z), 0.01, 0.018 * w, bord, ÉTOFFE, 6)
        m.boule((x, y - 0.013, z), (r * 0.625,) * 3, BRONZE, LAITON, 7, 4)
        m.bloc((x, h * 0.497, 0), (w * 0.035, r * 4.12, r * 2.347), ton, ÉTOFFE)


def marqueterie(m, l, h, ciel, jour, pays, foret, *, clocher=True):
    """Petit paysage composé de filets en relief dans un cadre de noyer, face +z."""
    w = l / 2
    k = h / 2
    m.taille_douce((0, 0, 0.014), (l + 0.147, h + 0.142, 0.116), NOYER, BOIS, coupe=0.052)
    m.bloc((0, 0, 0.076), (l, h, 0.031), ciel, ÉTOFFE)
    for s in (-1, 1):
        m.bloc((w * s, 0, 0.113), (0.026, h, 0.044), OR, LAITON)
        m.bloc((0, k * s, 0.113), (l + 0.027, 0.026, 0.044), OR, LAITON)
        m.bloc((0, s * (k + 0.043), 0.086), (l + 0.107, 0.021, 0.051), CHENE, BOIS)
        for t in (-1, 1):
            m.disque(s * (w + 0.037), t * (k + 0.032), 0.099, 0.028, BRONZE, LAITON, 10, 0.041)
    m.disque(-0.29 * w, 0.183 * k, 0.102, 0.397 * k, jour, ÉTOFFE, 32, 0.012)
    for r in (0.429, 0.489):
        cercle(m, (-0.29 * w, 0.183 * k, 0.116), r * k, 0.005, OR, LAITON, 38)
    for i in range(3):
        q = (-0.172 * i + 0.549) * w
        m.bloc((q, k * (0.709 - i * 0.119), 0.107), (0.381 * w, 0.011, 0.014), jour, ÉTOFFE)
    for j in range(3):
        z = 0.121 + j * 0.008
        top = lambda x: (
            x,
            k * (-0.099 - 0.239 * j + 0.114 * sin(5 * x / w + 2 * j) + 0.121 * cos(8 * x / w - j)),
            z,
        )
        for i in range(52):
            x0 = l * (i / 52 - 0.5)
            x1 = l * ((i + 1) / 52 - 0.5)
            m.face([(x0, -k, z), (x1, -k, z), top(x1), top(x0)], (pays, melange(pays, 0.584), foret)[j], ÉTOFFE)
    for i in range(38):
        x = w * (0.944 - i * 0.051)
        b = 0.139 + 0.546 * abs(x / w) ** 3 + 0.17 * (0.58 + 0.42 * cos(i * 4.951))
        if clocher and 0.087 < x / w < 0.672:
            b *= 0.37
        m.face(
            [(x - 0.047 * w, -k, 0.147), (x + 0.046 * w, -k, 0.147), (x, (-1 + b) * k, 0.147)],
            melange(foret, 1.3 + 0.37 * sin(i * 3.1)),
            ÉTOFFE,
        )
    if clocher:
        for i in range(5):
            x = w * (0.152 + 0.09 * i)
            y = k * (0.589 if i == 2 else 0.156 - 0.081 * abs(2 - i))
            m.bloc(
                (x, (y - 0.531 * k) * 0.5, 0.161), (0.108 * w, y + 0.531 * k, 0.018), melange(foret, 0.82), BOIS
            )
            m.face([(x - 0.066 * w, y, 0.181), (x + 0.066 * w, y, 0.181), (x, y + 0.24 * k, 0.181)], OR, LAITON)
            for s in (-1, 1):
                m.bloc((x + s * 0.021 * w, y - 0.086 * k, 0.177), (0.012 * w, 0.069 * k, 0.012), jour, ÉTOFFE)
    else:
        for s in (-1, 1):
            m.face(
                [(s * 0.219 * w, -k, 0.166), (s * 0.095 * w, -k, 0.166), (0, -0.256 * k, 0.166)], jour, ÉTOFFE
            )
