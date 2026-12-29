"""Petites formes tournées pour les intérieurs du premier plateau.

Les silhouettes se lisent à quelques centimètres. Les profils reviennent
sous la lèvre, y compris pour les tasses et les bols déjà remplis.
"""

from math import sin, cos, pi
from random import Random

from maillage import BOIS, FER, LAITON, ÉMAIL, TERRE, ÉTOFFE, PATE, TOILE, FRUIT, melange, rgb
from profils import tour, cercle
from garnitures import miche, filet as tranche, verdure, potage
from service_repas import RAYON, service, place_cuillere

PORCELAINE = "fffcf0"
FILET = "958a75"
DESSOUS = "633f2e"
SOUCOUPE = "f1eee1"


def filet(m, x, y, z, r, c=FILET, e=0.0016):
    if m.pres:
        cercle(m, (x, y, z), r, e, c, LAITON, m.echelle(28, 14, 9), frontal=False, pans=4)


def tasse(m, x, z, a, remplie):
    n = m.echelle(26, 12, 8)
    with m.repere(x, 0, z, a):
        tour(
            m,
            (0, 0, 0),
            [(0.001, 0.041), (0.004, 0.045), (0.017, 0.087), (0.022, 0.086), (0.012, 0.06), (0.006, 0.026)],
            SOUCOUPE,
            ÉMAIL,
            n,
            boucher=True,
        )
        filet(m, 0, 0.021, 0, 0.086)
        pr = [
            (0.006, 0.029),
            (0.009, 0.032),
            (0.014, 0.028),
            (0.021, 0.033),
            (0.042, 0.046),
            (0.067, 0.051),
            (0.076, 0.056),
            (0.078, 0.055),
            (0.077, 0.053),
            (0.063, 0.048),
            (0.039, 0.042),
            (0.019, 0.024),
        ]
        if not m.pres:
            pr = [(0.007, 0.03), (0.035, 0.041), (0.079, 0.056), (0.073, 0.051), (0.026, 0.023)]
        tour(m, (0, 0, 0), pr, PORCELAINE, ÉMAIL, n, boucher=True)
        filet(m, 0, 0.076, 0, 0.0557)
        if remplie:
            m.couronne(0, 0.067, 0, 0.048, 0.002, "854333", TERRE, n)
        if m.pres:
            pts = [
                (-0.046 - 0.037 * sin(pi * i / 14), 0.046 + 0.021 * cos(pi * i / 14), -0.006) for i in range(15)
            ]
            pts[-1] = (-0.032, 0.023, -0.006)
            m.courbe(pts, 0.0045, PORCELAINE, ÉMAIL, n=6, lisser=True)
            m.fut((0.011, 0.019, 0.036), (0.077, 0.022, 0.063), 0.0025, 0.0017, "b2ae99", FER, 6)
            m.boule((0.077, 0.022, 0.063), (0.005, 0.0019, 0.004), FILET, FER, 6, 3)


def verseuse(m):
    """Pied, ventre, col, couvercle, poucier, bec ouvert et anse en ruban."""
    n = m.echelle(42, 17, 9)
    profil = [
        (0.002, 0.043),
        (0.007, 0.053),
        (0.014, 0.054),
        (0.017, 0.049),
        (0.026, 0.059),
        (0.053, 0.081),
        (0.084, 0.087),
        (0.102, 0.087),
        (0.138, 0.078),
        (0.165, 0.064),
        (0.196, 0.054),
        (0.221, 0.053),
        (0.246, 0.058),
        (0.253, 0.062),
        (0.259, 0.062),
        (0.261, 0.059),
        (0.259, 0.056),
    ]
    tour(m, (0, 0, 0), profil, PORCELAINE, ÉMAIL, n, boucher=True)
    filet(m, 0, 0.011, 0, 0.0535)
    filet(m, 0, 0.257, 0, 0.062)
    pr = [
        (0.261, 0.061),
        (0.267, 0.063),
        (0.271, 0.061),
        (0.272, 0.053),
        (0.284, 0.044),
        (0.29, 0.026),
        (0.292, 0.007),
    ]
    tour(m, (0, 0, 0), pr, SOUCOUPE, ÉMAIL, n, boucher=True)
    m.boule((0, 0.301, 0), (0.012, 0.019, 0.012), PORCELAINE, ÉMAIL, 16, 7)
    anse = [
        (0.054, 0.22, 0.0),
        (0.068, 0.244, 0.0),
        (0.094, 0.257, 0.0),
        (0.115, 0.249, 0.0),
        (0.119, 0.229, 0.0),
        (0.117, 0.196, 0.0),
        (0.109, 0.143, 0.0),
        (0.092, 0.12, 0.0),
        (0.076, 0.119, 0.0),
    ]
    m.courbe(
        anse, [0.016, 0.013, 0.012, 0.012, 0.013, 0.011, 0.01, 0.011, 0.015], SOUCOUPE, ÉMAIL, n=9, lisser=True
    )
    bec = [
        (-0.06, 0.107, 0.041),
        (-0.084, 0.124, 0.056),
        (-0.101, 0.157, 0.066),
        (-0.113, 0.196, 0.079),
        (-0.126, 0.229, 0.098),
        (-0.137, 0.249, 0.112),
        (-0.147, 0.257, 0.124),
    ]
    m.courbe(
        bec, [0.03, 0.024, 0.016, 0.013, 0.012, 0.014, 0.017], PORCELAINE, ÉMAIL, n=12, cap=False, lisser=True
    )
    m.fut((-0.144, 0.253, 0.119), (-0.148, 0.258, 0.125), 0.012, 0.013, "574334", TERRE, 10)


def bougeoir(m):
    patine = "b3904d"
    tour(
        m,
        (0, 0, 0),
        [
            (0.0, 0.068),
            (0.009, 0.072),
            (0.017, 0.061),
            (0.026, 0.036),
            (0.049, 0.021),
            (0.076, 0.016),
            (0.113, 0.015),
            (0.129, 0.021),
            (0.141, 0.02),
            (0.153, 0.012),
            (0.38, 0.011),
            (0.392, 0.027),
            (0.424, 0.034),
            (0.432, 0.017),
            (0.452, 0.013),
        ],
        patine,
        LAITON,
        18,
        boucher=True,
    )
    for s in (-1, 0, 1):
        a = 0.481 if s == 0 else 0.426
        if s:
            m.courbe(
                [
                    (s * 0.011, 0.331, 0),
                    (s * 0.039, 0.309, 0),
                    (s * 0.058, 0.306, 0),
                    (s * 0.076, 0.318, 0),
                    (s * 0.111, 0.362, 0),
                    (s * 0.111, 0.4, 0),
                ],
                0.0052,
                patine,
                LAITON,
                n=7,
                lisser=True,
            )
        m.moulure(0.111 * s, a, 0, 0.031, 0.061, patine, LAITON, 9)
        tour(
            m,
            (0.111 * s, a, 0),
            [
                (0.021, 0.017),
                (0.054, 0.019),
                (0.148, 0.017),
                (0.188, 0.019),
                (0.201, 0.016),
                (0.193, 0.011),
                (0.19, 0.006),
            ],
            "dfd9c5",
            PATE,
            12,
            boucher=True,
        )
        for j in range(3):
            ang = 2.4 * j + s
            m.boule(
                (0.111 * s + 0.017 * sin(ang), a + 0.177 - 0.011 * j, 0.017 * cos(ang)),
                (0.004, 0.012 + 0.004 * j, 0.0035),
                "f3eddc",
                PATE,
                7,
                5,
            )
        cercle(m, (0.111 * s, a + 0.016, 0), 0.032, 0.00356, "ae8d54", LAITON, 14, frontal=False, pans=5)
        m.fut((0.111 * s, a + 0.201, 0.0), (0.111 * s + 0.004, a + 0.216, 0.003), 0.003, 0.002, "413220", FER, 5)


def the(m):
    with m.repere(-10.172, 0.787, 4.679, -0.779):
        verseuse(m)
    with m.repere(y=0.787):
        for x, z, a, k in [
            (-10.0, 4.46, 0.0, True),
            (-10.598, 3.892, 0.51, True),
            (-10.751, 4.938, -0.198, False),
            (-11.573, 4.41, 2.241, True),
            (-11.177, 3.68, 1.71, True),
        ]:
            tasse(m, x, z, a, k)


def gobelet(m, x, z):
    profil = [
        (0.0001, 0.032),
        (0.007, 0.036),
        (0.111, 0.046),
        (0.114, 0.047),
        (0.115, 0.042),
        (0.102, 0.041),
        (0.016, 0.03),
    ]
    with m.repere(x, 0, z):
        tour(m, (0, 0, 0), [(h * 1.186, r * 1.191) for h, r in profil], "528ece", TOILE, 22, boucher=True)
        m.couronne(0, 0.0996, 0, 0.0481, 0.002, "81c6fa", TOILE, 20)
        cercle(m, (0, 0.103, 0), 0.0482, 0.0014, "91c8e8", TOILE, 20, frontal=False, pans=4)
        cercle(m, (0, 0.134, 0), 0.0526, 0.0022, FILET, FER, 22, frontal=False, pans=4)


def bol(m, x, z, g, salade, grand=False):
    a = 1.316 if grand else 1.0
    with m.repere(x, 0, z):
        tour(
            m,
            (0, 0, 0),
            [
                (a * h, a * r)
                for h, r in [
                    (0.0001, 0.043),
                    (0.006, 0.053),
                    (0.018, 0.064),
                    (0.056, 0.097),
                    (0.068, 0.102),
                    (0.071, 0.098),
                    (0.051, 0.091),
                    (0.021, 0.055),
                ]
            ],
            g.choice(("743d32", "674036", "734034", "6d3935")),
            TERRE,
            22,
            boucher=True,
        )
        if salade:
            m.boule((0, 0.042, 0), (0.079, 0.016, 0.076), "46682d", FRUIT, 13, 6)
            verdure(m, g)
        else:
            m.couronne(0, 0.055 * a, 0, 0.09 * a, 0.003, g.choice(("f0cf9a", "ebc396", "f6d794")), FRUIT, 21)
            potage(m, g, a)


def pain(m, x, z, a, g, double=False):
    with m.repere(x, 0.021 if double else 0.0, z, a):
        miche(m, g, double)


def entree(m, duo, cuillere, g):
    """Assiette brune. Le motif bleu revient sur les gobelets."""
    with m.repere(a=g.uniform(-0.017, 0.017)):
        tour(
            m,
            (0, 0, 0),
            [(0.0001, 0.084), (0.009, 0.113), (0.028, 0.167), (0.033, 0.17), (0.038, 0.166), (0.018, 0.105)],
            DESSOUS,
            TERRE,
            25,
            boucher=True,
        )
        m.couronne(0, 0.019, 0, 0.139, 0.003, "794b44", TERRE, 24)
        # Tranche, quartier violet, un bouquet de feuilles.
        if duo:
            pain(m, -0.041, -0.044, -0.826 + g.uniform(-0.091, 0.084), g, True)
            pain(m, 0.042, 0.047, -0.748 + g.uniform(-0.116, 0.124), g, True)
        else:
            tranche(m, g)
        cercle(m, (0, 0.03774, 0), 0.1656, 0.00188, "a57356", TERRE, 28, frontal=False, pans=4)
        cercle(m, (0, 0.0218, 0), 0.113, 0.00132, "512b26", TERRE, 28, frontal=False, pans=4)
        if cuillere is not None:
            m.fut((cuillere, 0.011, -0.076), (cuillere - 0.004, 0.013, 0.087), 0.0042, 0.0053, "c0b392", FER, 6)
            m.boule((cuillere, 0.009, -0.092), (0.019, 0.007, 0.029), "a39c90", FER, 10, 5)
            m.boule((cuillere, 0.015, -0.09), (0.014, 0.002, 0.023), "7f7877", FER, 8, 4)
            m.boule((cuillere - 0.004, 0.013, 0.085), (0.008, 0.003, 0.012), "c8b07c", FER, 6, 3)


def chemin(m, x, w, prof, places):
    """Les plis et les occlusions suivent le service de la table, y compris au retour."""
    g = Random(round(1357 * x))
    larg = w * 0.467
    marge = prof * 0.5 - 0.041
    teinte = g.choice(("f0de92", "f9e89e", "eae6a1", "fff1b7"))
    couleur = rgb(teinte)
    if not m.pres:
        m.face(
            [
                (x - larg, 0.0045, marge),
                (x + larg, 0.0045, marge),
                (x + larg, 0.0045, -marge),
                (x - larg, 0.0045, -marge),
            ],
            teinte,
            ÉTOFFE,
        )
        return
    ombres = []
    for typ, px, pz, _, _ in places:
        r = RAYON[typ]
        if abs(px - x) > larg + 1.6 * r:
            continue
        rayon = r * (0.928 if typ != "coupe" else 1.004)
        ombres.append((px - 0.019 * r, pz + 0.081 * r, rayon))

    def ombre(u, v):
        f = 1.0
        for a, b, r in ombres:
            q = ((a - u) / r) ** 2 + (0.919 * (b - v) / r) ** 2
            if q < 2.78:
                k = max(0.0, min(1.0, (q - 0.412) / 1.562))
                f = min(f, 0.091 + 0.909 * k * k * (3.0 - 2 * k))
        return f

    # Une douzaine de points sur le diamètre d'un couvert. Les déformations
    # restent sous le bord des pieds. Aucun disque d'ombre ajouté au plateau.
    nx = round(2 * larg / 0.031)
    nz = round(2 * marge / 0.031)
    plis = g.uniform(1.0, 6.0)
    grille = []
    for i in range(nx + 1):
        col = []
        for j in range(nz + 1):
            u, v = 2 * i / nx - 1, 2 * j / nz - 1
            avance = sin(plis + v * 7.0 + u * 2.0)
            bord = (1.0 - abs(u)) ** 2
            multiple = sin(u * 2.7 + v * 3.1 + plis)
            a = x + larg * u + avance * 0.005
            b = marge * v + 0.009 * multiple
            h = 0.00438 + 0.00031 * multiple + 0.00026 * avance
            pli = sin(9 * u + 3 * v + plis) * sin(11 * v + u * 6.0 + plis)
            h += max(0.0, abs(v) - 0.847) * 0.022 * pli * pli
            ombrage = (0.979 + 0.049 * multiple + 0.029 * pli + 0.035 * bord) * ombre(a, b)
            if i in (0, nx) or j in (0, nz):
                ombrage *= 0.877
            col.append(((a, h, b), melange(couleur, ombrage)))
        grille.append(col)
    for a, b in zip(grille, grille[1:]):
        for j in range(nz):
            face = [a[j], a[j + 1], b[j + 1], b[j]]
            m.face([p for p, t in face], teinte, ÉTOFFE, tons=[t for p, t in face])
    for s, j in ((-1, 0), (1, nz)):
        m.courbe([col[j][0] for col in grille], 0.0012, "dabe73", ÉTOFFE, n=4, cap=False)


def tabler(m, largeur, prof, k):
    n = round(largeur / 0.8)
    d = largeur / n
    places = list(service(k))
    for j in range(n):
        chemin(m, (j + 0.5 - n * 0.5) * d, d, prof, places)
    if not m.pres:
        return
    for typ, x, z, a, i in places:
        g = Random(311 * i + 1274 * k + 513)
        with m.repere(x, 0.00414, z, a):
            if typ in ("assiette", "duo"):
                entree(m, typ == "duo", place_cuillere(k, places, i), g)
            elif typ == "coupe":
                gobelet(m, 0, 0)
            elif typ in ("soupe", "salade", "soupiere"):
                bol(m, 0, 0, g, typ == "salade", typ == "soupiere")
            elif typ == "panier":
                corbeille(m, g)
            elif typ == "pain":
                pain(m, 0.0, 0.0, g.uniform(-pi, pi), g)
            elif typ == "clochette":
                clochette(m)
            else:
                raise ValueError(typ)


def corbeille(m, g):
    """Assiette de petits pains entre deux rangées de couverts."""
    tour(
        m,
        (0, 0, 0),
        [(0.002, 0.119), (0.026, 0.181), (0.054, 0.192), (0.051, 0.183), (0.014, 0.116)],
        "99643e",
        BOIS,
        24,
        boucher=True,
    )
    for i in range(4):
        a = i * pi / 2 + 0.427
        with m.repere(y=0.004 + g.random() * 0.007):
            pain(m, 0.084 * cos(a), 0.084 * sin(a), a + pi * 0.43, g, True)
    with m.repere(y=0.065):
        pain(m, 0.002, -0.004, 1.661, g, True)


def clochette(m):
    # Une petite suspension de table à deux montants.
    m.bloc((0, 0.006, 0), (0.153, 0.012, 0.124), "56412e", BOIS)
    m.bloc((0, 0.019, 0.0), (0.14, 0.026, 0.118), "70563d", BOIS)
    m.bloc((0, 0.029, 0), (0.146, 0.004, 0.119), "92734e", LAITON)
    m.bloc((0, 0.035, 0), (0.138, 0.009, 0.114), "89634a", BOIS)
    tour(
        m,
        (0, 0.213, 0),
        [(0, 0.023), (0.004, 0.0235), (0.009, 0.015), (0.023, 0.011), (0.027, 0.005)],
        "b8924c",
        LAITON,
        14,
    )
    for s in (-1, 1):
        for d in (-1, 1):
            m.fut((s * 0.062, 0.023, d * 0.049), (0, 0.258, d * 0.021), 0.004, 0.003, "6f5939", FER, 5)
    m.fut((0, 0.257, -0.027), (0, 0.257, 0.027), 0.004, 0.005, FILET, FER, 6)
    m.boule((0, 0.232, 0.0), (0.007, 0.029, 0.007), FILET, LAITON, 6, 4)
