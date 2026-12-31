"""Gradins, orchestre et front de scène de Tolbana. Les angles suivent le spectateur.

Le visiteur arrive par les coulisses (+Z). Toutes les cotes, y compris celles
de la ligne des sièges, restent communes à l'export et aux appuis de marche.
"""

from math import ceil, cos, pi, sin, sqrt, tau
from random import Random

from bati_plan import (
    ACCÈS,
    COIN_SCENE,
    LIMITE,
    PASSAGE,
    RIVE,
    SCENE,
    LOGE,
    PORTE,
    LINTEAU,
    degres,
    hauteur_degre,
)
from maillage import BLOC, BOIS, GRÈS, ÉMAIL, melange
from profils import tour
from fontaine_scene import fontaine, liseron
from coulisses_plan import TOURELLES, DECALAGE, abscisse
from bati_coulisses import aile_ouverte, portique, passage_de_loge, retour_gradins

CREME = "f1e4be"
OMBRE = "645c42"
GREGE = "d1c28e"
PIERRE = "e8cdb5"
GORGES = "b9ac8a"
NOIR = "292635"


def socle(m, x, z, profil, teinte=GREGE, n=8, fermer=True):
    tour(m, (x, 0, z), profil, teinte, GRÈS, n, boucher=fermer, nuance=0.024)


def echine(m, k):
    """Deux rouleaux. Le canal décroît vers l'œil de la volute et rentre dans la tranche."""
    for s in (-1, 1):
        m.fut(
            (0.242 * k * s, -0.202 * k, -0.347 * k),
            (0.242 * k * s, -0.202 * k, 0.347 * k),
            0.105 * k,
            0.105 * k,
            GORGES,
            GRÈS,
            m.echelle(16, 9, 6),
        )
    if not m.pres:
        return
    for s in (-1, 1):
        for face in (-1, 1):
            chemin = []
            rayons = []
            for i in range(25):
                f = i / 24
                a = pi * 0.5 - f * 2.71 * pi
                r = 0.100 * (1.0 - 0.884 * f)
                chemin.append(
                    (s * (0.242 + cos(a) * r) * k, (-0.202 + sin(a) * r) * k, (0.364 - 0.008 * f) * face * k)
                )
                rayons.append((0.023 - 0.011 * f) * k)
            m.courbe(chemin, rayons, CREME, GRÈS, 5, lisser=True)
            m.boule(chemin[-1], (0.019 * k, 0.019 * k, 0.028 * k), GREGE, GRÈS, 7, 4)
        m.bloc((0, -0.097 * k, 0.346 * k * s), (0.491 * k, 0.041 * k, 0.044 * k), CREME, GRÈS)


def tailloir(m, k, graine):
    """Coiffe ébréchée à huit pans. Une diagonale de rupture plus longue sur une des arêtes."""
    rng = Random(graine)
    b = [0.023 + 0.025 * rng.random() for _ in range(4)]
    if graine % 3 or graine in (10, 12):
        b[graine % 4] += 0.172
    if graine in (10, 11) and k > 0.98:
        b[0] += 0.149
        b[2] += 0.106
    trace = [
        (-0.36 + b[0], -0.39),
        (0.36 - b[1], -0.39),
        (0.36, -0.39 + b[1]),
        (0.36, 0.39 - b[2]),
        (0.36 - b[2], 0.39),
        (-0.36 + b[3], 0.39),
        (-0.36, 0.39 - b[3]),
        (-0.36, -0.39 + b[0]),
    ]

    def assise(h, s):
        return [(x * s * k, h * k, z * s * k) for x, z in trace]

    bas, levre, dessus = assise(-0.11, 0.94), assise(-0.038, 1.0), assise(0.0, 0.986)
    for i in range(8):
        for p, q, teinte in ((bas, levre, "d3c7a6"), (levre, dessus, CREME)):
            m.face([p[i - 1], q[i - 1], q[i], p[i]], teinte, GRÈS)
    m.face(dessus[::-1], "f5ebc7", GRÈS)
    if m.pres and (graine % 5 or (k > 0.98 and graine == 10)):
        j = (2 * graine + 1) % 8
        u, v = dessus[j - 1], dessus[j]
        p, q = (t * k for t in (rng.uniform(-0.191, 0.191), rng.uniform(-0.145, 0.145)))
        u0 = (u[0] * 0.482 + v[0] * 0.518, 0.002 * k, u[2] * 0.482 + v[2] * 0.518)
        u1 = (p * 0.577 + u0[0] * 0.423, 0.002 * k, q * 0.344 + u0[2] * 0.656)
        u2 = (p, 0.002 * k, q)
        m.courbe([u0, u1, u2], [0.011 * k, 0.006 * k, 0.0014 * k], "85734f", GRÈS, 4)
    m.face(bas, GORGES, GRÈS)


def ionique(m, pied, tete, k, graine):
    """Le profil de chaque cannelure est creusé dans le tambour. Le fût a une légère entase."""
    a, b = pied + 0.258 * k, tete - 0.321 * k
    if not m.lisible:
        m.fut((0, pied, 0), (0, tete, 0), 0.223 * k, 0.173 * k, PIERRE, GRÈS, 8)
        m.bloc((0, tete - 0.112 * k, 0), (0.712 * k, 0.224 * k, 0.74 * k), CREME, GRÈS)
        return
    m.bloc((0, pied + 0.052 * k, 0), (0.681 * k, 0.122 * k, 0.631 * k), GORGES, GRÈS)
    socle(
        m,
        0,
        0,
        [
            (pied + h * k, r * k)
            for h, r in (
                (0.112, 0.293),
                (0.14, 0.306),
                (0.173, 0.297),
                (0.198, 0.244),
                (0.214, 0.246),
                (0.245, 0.263),
                (0.261, 0.217),
            )
        ],
        CREME,
        m.echelle(20, 12, 8),
        False,
    )
    if m.pres:
        n = 16
        sections = ((0.0, 0.224), (0.36, 0.213), (0.665, 0.196), (1.0, 0.181))
        # Un listel étroit sépare deux éléments concaves. L'ocre du calcin reste au fond.
        coupe = ((0, 0.989), (0.166, 0.991), (0.416, 0.912), (0.75, 0.922), (1.0, 0.989))
        for i in range(n):
            for j, ((u, r), (v, s)) in enumerate(zip(coupe, coupe[1:])):
                t, w = (i + u) * tau / n, (i + v) * tau / n
                for l, ((y0, r0), (y1, r1)) in enumerate(zip(sections, sections[1:])):

                    def pt(angle, g, y, f):
                        return (cos(angle) * g * f * k, a + (b - a) * y, -sin(angle) * g * f * k)

                    c = melange(
                        ("efdfc0", "ccb697", "b69f81", "efddbe")[j], 0.991 + 0.04 * cos(i * 67 + l * 1.14)
                    )
                    m.face([pt(t, r, y0, r0), pt(w, s, y0, r0), pt(w, s, y1, r1), pt(t, r, y1, r1)], c, GRÈS)
        for t, r in sections[1:-1]:
            m.couronne(0, a + (b - a) * t, 0, r * k * 1.015, 0.009 * k, "90816a", GRÈS, 20)
    else:
        m.fut((0, a - 0.002, 0), (0, b + 0.002, 0), 0.221 * k, 0.182 * k, PIERRE, GRÈS, 14)
    socle(
        m,
        0,
        0,
        [
            (tete + h * k, r * k)
            for h, r in (
                (-0.335, 0.186),
                (-0.31, 0.203),
                (-0.28, 0.189),
                (-0.265, 0.221),
                (-0.207, 0.235),
                (-0.157, 0.266),
                (-0.092, 0.27),
            )
        ],
        "e4d7b6",
        m.echelle(24, 12, 8),
        False,
    )
    with m.repere(y=tete):
        echine(m, k)
        tailloir(m, k, graine)


def assise(m, ri, re, bas, h, a, b, ton, voie, indice):
    """Giron, biseau et contremarche séparés. Pas de face intérieure entre deux quartiers."""

    def pt(t, r, y):
        return abscisse(t, r), y, -r * cos(t)

    bord = 0.017 if voie else 0.035
    tranches = [
        (re, h, ton),
        (ri + bord, h, melange(ton, 1.053)),
        (ri, h - bord * 0.62, melange(ton, 0.792)),
        (ri, bas, ton),
    ]
    if not m.lisible:
        tranches = [(re, h, ton), (ri, h, melange(ton, 0.79)), (ri, bas, ton)]
    n = m.echelle(ceil((b - a) * ri / 0.62), 2, 1)
    for i in range(n):
        t = a + (b - a) * i / n
        u = a + (b - a) * (i + 1) / n
        for (r, y, c), (s, z, _) in zip(tranches, tranches[1:]):
            m.face([pt(t, r, y), pt(u, r, y), pt(u, s, z), pt(t, s, z)], c, GRÈS)
    if not voie:
        for t, f in ((a, 1), (b, -1)):
            if not ((indice == 0 and f == 1) or (indice == 28 and f == -1) or indice % 6 == 2 + f):
                continue
            pied = -0.27 if indice == 28 and f == -1 else bas
            m.face(
                [pt(t, ri, pied), pt(t, re, pied), pt(t, re, h), pt(t, ri, h)][::f], melange(ton, 0.802), GRÈS
            )


def hemicycle(m):
    from bati_places import voussoir

    retour_gradins(m)
    for ri, re, h, a, b, i, j, voie in degres():
        base = -0.72 if j == 0 else h - hauteur_degre(voie)
        c = "c9b779" if voie else "dacc91"
        assise(m, ri, re, base, h, a, b, melange(c, 0.972 + 0.032 * sin(1.46 * i - 5.73 * j)), voie, i)
    n = m.echelle(104, 52, 32)
    for i in range(n):
        a, b = (i / n - 0.5) * pi, ((i + 1) / n - 0.5) * pi
        voussoir(m, 21.14, 21.633, -0.81, 5.32, a, b, GREGE, BLOC)
        voussoir(m, 21.064, 21.748, 5.316, 5.56, a, b, CREME)
    for i in range(-10, 14):
        a = (-18.96 + 7.52 * i) * pi / 180
        # Le premier plan est dissymétrique, les quatre colonnes
        # reprennent les descentes des dalles les plus proches.
        a += {1: 0.001118, 0: 0.01552, -1: 0.020124, -2: 0.032015}.get(i, 0.0)
        with m.repere(a=a):
            m.bloc((0, 2.38, -21.481), (0.78, 6.09, 0.92), GREGE, BLOC)
            m.bloc((0, 5.496, -21.481), (0.894, 0.154, 1.014), PIERRE, GRÈS)
            with m.repere(z=-21.38):
                hauteur = {1: 10.6768, 0: 10.5015, -1: 10.394, -2: 10.4586}.get(i, 10.48 + 0.071 * sin(i * 31.7))
                ionique(m, 5.57, hauteur, 1.0, i + 11)


def orchestre(m):
    """Lames de bois aux joints décalés contre trois anneaux de pierre gravée."""

    def pt(t, r, y):
        return r * sin(t), y, -r * cos(t)

    rng = Random(87)
    anneaux = [(7.41, 0.054), (7.63, 0.068), (7.855, 0.068), (8.075, 0.068), (8.94, 0.053)]
    for j, ((ri, y), (re, h)) in enumerate(zip(anneaux, anneaux[1:])):
        n = m.echelle((36, 31, 34, 27)[j], 26, 17)
        for i in range(n):
            a, b = (i / n - 0.5) * pi, ((i + 1) / n - 0.5) * pi
            pro = 0.00087 if m.lisible else 0.0
            ton = melange("dfd6a5", rng.uniform(0.941, 1.04))
            for u, v in ((a + pro, (a + b) * 0.5), ((a + b) * 0.5, b - pro)):
                m.face(
                    [pt(u, ri + 0.011, y), pt(u, re - 0.009, h), pt(v, re - 0.009, h), pt(v, ri + 0.011, y)][
                        ::-1
                    ],
                    ton,
                    GRÈS,
                )
    n = m.echelle(70, 48, 30)
    for i in range(n):
        a, b = (i / n - 0.5) * pi, ((i + 1) / n - 0.5) * pi
        m.face(
            [pt(a, 7.36, 0.039), pt(a, 9.21, 0.039), pt(b, 9.21, 0.039), pt(b, 7.36, 0.039)][::-1], OMBRE, GRÈS
        )
        m.face([(0, 0.017, 0.24), pt(b, 7.49, 0.017), pt(a, 7.49, 0.017)], "584b33", GRÈS)
    pas = 14.82 / 29
    for i in range(29):
        x = -7.41 + i * pas
        ton = melange("e2d79c", rng.uniform(0.954, 1.039))

        def longueur(a):
            return -sqrt(max(0.0, 7.41**2 - a * a))

        u, v = x + 0.008, x + pas - 0.008
        # Le bord du croissant reste circulaire jusque sur les deux lames extrêmes.
        n = 7 if i in (0, 28) else (3 if i < 6 or i > 22 else 1)
        for j in range(n):
            a, b = u + (v - u) * j / n, u + (v - u) * (j + 1) / n
            m.face(
                [(a, 0.041, 0.09), (b, 0.041, 0.09), (b, 0.041, longueur(b)), (a, 0.041, longueur(a))], ton, BOIS
            )
        if m.pres and i not in (0, 28):
            for a in (u + 0.069, v - 0.068):
                m.couronne(a, 0.043, longueur(a) + 0.082, 0.014, 0.006, "695034", ÉMAIL, 6)
            if i % 4 == 0:
                a = u + 0.111
                m.face(
                    [
                        (a, 0.044, longueur(a) + 0.045),
                        (a + 0.024, 0.044, longueur(a) + 0.044),
                        (a + 0.035, 0.044, longueur(a) + rng.uniform(0.32, 0.68)),
                    ],
                    "69583a",
                    GRÈS,
                )


def estrade(m):
    u, v = COIN_SCENE
    for a, b, fin in ((-LIMITE, u, v), (u, -PASSAGE, 4.69), (PASSAGE, LIMITE, 4.69)):
        m.bloc(
            ((a + b) / 2, (SCENE - 0.135) / 2, (fin + RIVE) / 2),
            (b - a, SCENE + 0.06, fin - RIVE),
            "bc936b",
            BLOC,
        )
    a, b = ACCÈS[0][1], ACCÈS[1][1]
    m.bloc((0, 0.318, (a + b) * 0.5), (2 * PASSAGE, 0.784, b - a), "bf9c72", BLOC)
    for a, b in ACCÈS:
        for i in range(5):
            y = (i + 1) * SCENE / 5
            m.bloc(
                (0, (y - 0.131) / 2, a + (b - a) * (i + 0.5) / 5),
                (2 * PASSAGE, y + 0.131, abs(b - a) / 5 - 0.002),
                "dfcc9f",
                GRÈS,
            )
            if m.lisible:
                m.bloc((0, y - 0.029, a + (b - a) * i / 5), (2 * PASSAGE + 0.005, 0.066, 0.095), "ecd8ac", GRÈS)
    for i in range(-18, 19):
        # Joint d'about et flanc des planches visibles depuis le rang d'en face.
        z = ACCÈS[0][1] if abs(i) < 2 else RIVE - 0.061
        x = i * 0.52
        largeur = 0.505
        if abs(i) == 2:
            largeur = 1.292 - PASSAGE
            x = (1 if i > 0 else -1) * (PASSAGE + largeur / 2)
        elif abs(i) < 2:
            largeur = 2 * PASSAGE / 3 - 0.015
            x = i * 2 * PASSAGE / 3
        fin = v if x < u else 4.679
        m.bloc(
            (x, SCENE - 0.02, (fin + z) / 2),
            (largeur, 0.083, fin - z),
            melange("ddd1ae", 1.0 + 0.04 * sin(8.271 * i)),
            BOIS,
        )
        if m.pres and i % 3 != 1:
            for d in (-0.166, 0.164):
                m.couronne(x + d * largeur / 0.505, SCENE + 0.022, z + 0.14, 0.016, 0.005, OMBRE, GRÈS, 7)
    for i in range(-6, 7):
        if not i or i in (-4, 2):
            continue
        x = 1.285 * i + (0.418 if i > 0 else 0.0)
        m.bloc((x, 0.249, RIVE - 0.211), (0.519, 0.952, 0.47), "c89a64", GRÈS)
        m.bloc((x, 0.702, RIVE - 0.206), (0.573, 0.094, 0.544), "e4be85", GRÈS)
    for x in (-5.14, 2.988):
        eboulis(m, x, 0.052, -0.837, 18)
        for j in range(3):
            m.bloc(
                (x + 0.087 * sin(j * 4.0), 0.153 + 0.209 * j, -0.715),
                (0.58 - j * 0.148, 0.191, 0.262 - j * 0.043),
                ("a07752", "e0b372", "b58a62")[j],
                BLOC,
            )


def eboulis(m, x, y, z, n):
    if not m.lisible:
        return
    rng = Random(round(x * 1291))
    for j in range(n if m.pres else min(n, 5)):
        r = rng.uniform(0.028, 0.114) if j >= 4 else rng.uniform(0.097, 0.168)
        k = 0.48 if j < 5 else 1.0
        with m.repere(
            x + rng.uniform(-0.863, 0.863) * k,
            y + r * 0.168,
            z + rng.uniform(-0.54, 0.22) * k,
            rng.random() * tau,
        ):
            m.boule(
                (0, 0, 0),
                (r, 0.666 * r, r * 0.742),
                rng.choice((PIERRE, "bd9676", "f1d7ad", "996a56")),
                GRÈS,
                5,
                3,
            )


def avancée(m, x, z, écart):
    """Avant-corps à pans coupés, galerie de cinq colonnes détachées et double corniche."""
    with m.repere(x, 0, z):
        # Huit sommets avec un pan, et non une pointe, du côté de l'assemblée.
        with m.repere(a=pi / 8):
            socle(m, 0, 0, [(0.727, 1.702), (1.034, 1.702), (1.095, 1.731), (1.139, 1.713)], "b9af8a")
            socle(m, 0, 0, [(1.122, 1.173), (4.182, 1.168)], "d5b29a")
            socle(
                m,
                0,
                0,
                [(3.686, 1.647), (3.785, 1.676), (3.882, 1.817), (4.04, 1.836), (4.131, 1.887), (4.192, 1.837)],
                "e5cead",
            )
            socle(
                m,
                0,
                0,
                [(4.167, 1.236), (6.886 + écart, 1.217), (6.984 + écart, 1.283), (7.123 + écart, 1.298)],
                "dfbea9",
            )
            socle(m, 0, 0, [(7.107 + écart, 1.096), (7.402 + écart, 1.09), (7.492 + écart, 1.192)], "d4b99e")
        for j, t in enumerate((-0.41, -0.251, -0.119, 0.119, 0.251, 0.41)):
            with m.repere(a=t * pi):
                with m.repere(z=-1.426):
                    ionique(m, 1.132, 3.689, 0.557, round(16 * x) + j)
        for i in range(-1, 2):
            with m.repere(z=0, a=i * pi / 4):
                if not i or m.lisible:
                    fente(m, 0, 4.699, -1.143, 0.357, 0.981)
                    if m.lisible:
                        m.bloc((0, 4.693, -1.155), (0.52, 0.086, 0.165), PIERRE, GRÈS)
        if m.pres:
            for j in range(-3, 4):
                with m.repere(a=j * pi / 8):
                    m.bloc((0, 3.849, -1.628), (0.128, 0.148, 0.113), GORGES, GRÈS)


def fente(m, x, h, z, w, t):
    """Soupirail noir, avec tableaux, linteau, ombre de seuil et archivolte."""
    m.bloc((x, h + t * 0.481, z), (w, t * 0.98, 0.057), NOIR, ÉMAIL)
    if not m.lisible:
        return
    m.disque(x, h + t * 0.964, z, w * 0.497, NOIR, ÉMAIL, 16, 0.051)
    m.arc(x, h + t * 0.964, z - 0.02, w * 0.511, w * 0.121, 0.092, PIERRE, GRÈS)
    for s in (-1, 1):
        m.bloc((x + s * w * 0.56, h + t * 0.45, z - 0.044), (w * 0.093, t, 0.111), PIERRE, GRÈS)
    m.bloc((x, h - 0.023, z - 0.033), (w * 1.451, 0.064, 0.186), CREME, GRÈS)


def aile(m, gauche):
    """Des assises effondrées descendent de chaque côté des deux loges."""
    if gauche:
        x0, x1, z, h = 6.861, 14.11, 0.725, 5.48
    else:
        x0, x1, z, h = -15.78, -8.077, 0.095, 4.87
    w = x1 - x0
    d = 5.277 - z
    if gauche:
        # Accès latéral sous la tribune depuis la rue, libre de part en part.
        for a, b in ((x0, LOGE - 1.616), (LOGE + 1.616, x1)):
            m.bloc(((a + b) / 2, (h - 0.51) / 2, (z + 5.277) / 2), (b - a, h + 0.51, d), "dfbda5", BLOC)
        with m.repere(LOGE, 0, (z + 5.277) / 2):
            m.voute(3.232, 1.796, PORTE, 0.82, h, d, PIERRE, BLOC)
    else:
        aile_ouverte(m)
        # Reprise de l'angle détruit, en marches de pierre à décrochements irréguliers.
        for j in range(13):
            b = 0.296 + 0.285 * j
            with m.repere(-8.36 + 0.128 * j, 0, b, -0.391):
                haut = 5.433 + 0.184 * j + 0.225 * sin(j * 1.6)
                m.bloc((0, haut / 2, 0), (1.09, haut, 0.405), "b69386", BLOC)
                m.bloc((0, haut + 0.121, 0), (1.14, 0.202, 0.32), PIERRE, GRÈS)
                if m.lisible and j % 4:
                    m.boule((0.033, haut + 0.245, -0.02), (0.274, 0.189, 0.084), GREGE, GRÈS, 5, 3)
    x = x0 if gauche else x1
    s = 1 if gauche else -1
    rng = Random(8319 if gauche else 9263)
    for j in range(7 if gauche else 3):
        y = h + j * 0.382
        n = 8 - j
        for k in range(n):
            a, b = w * k / 8, w * (k + 1) / 8
            if (k > n - 3 and rng.random() < 0.297) or (not gauche and k > 2 - j):
                break
            c = x + s * (a + b) * 0.5
            with m.repere(c, y + 0.192, z + d * 0.5, rng.uniform(-0.036, 0.036)):
                m.bloc(
                    (0, 0, 0),
                    (b - a - 0.006, 0.379, d + rng.uniform(0.002, 0.149)),
                    melange(PIERRE, rng.uniform(0.851, 1.01)),
                    BLOC,
                )
                if m.pres and k == n - 1:
                    m.bloc((0.29, 0.24, -d * 0.397), (0.386, 0.185, 0.445), PIERRE, GRÈS)
    if gauche:
        passage_de_loge(m, LOGE, PORTE)
        with m.repere(LOGE, 0, -0.077):
            m.voute(3.232, 1.796, PORTE, 0.82, 3.346, 1.599, GREGE, BLOC)

    if gauche:
        # Quelques percements au revers, derrière la retombée.
        if m.lisible:
            for j in range(2):
                fente(m, 9.317 + 2.891 * j, 4.094, 0.71, 0.467, 0.791)
            m.bloc((10.42, 3.717, 0.633), (6.731, 0.156, 0.237), GREGE, GRÈS)
            for x in (8.416, 10.116, 11.413, 13.139):
                m.bloc((x, 3.578, 0.621), (0.189, 0.167, 0.187), PIERRE, GRÈS)
        # Gradins de rive au-dessus de la baie, à l'extrémité de l'anneau.
        m.bloc((16.34, 1.258, 1.478), (4.476, 3.41, 3.583), GREGE, BLOC)
        # Mur portant la niche et deux larmiers. Le dos du bassin
        # reste en contact avec les montants jusqu'en haut de l'arc.
        m.bloc((16.34, 2.973, 2.729), (4.458, 1.226, 1.083), "ceb491", BLOC)
        m.bloc((16.34, 3.546, 2.782), (4.502, 0.126, 1.225), GREGE, GRÈS)
        m.bloc((16.34, 3.633, 2.776), (4.586, 0.105, 1.328), CREME, GRÈS)
        fontaine(m, 16.34, 3.268)
        from bati_plan import tribune_laterale

        for coins, bas, haut in tribune_laterale():

            def dessus(h):
                return [(x, h, z) for x, z in coins]

            m.face(dessus(haut)[::-1], "eee2b8" if bas > 0 else "e5d897", GRÈS)
            if bas > 0:
                m.face(dessus(bas), "bca886", GRÈS)
            for (x, z), (u, v) in zip(coins, coins[1:] + coins[:1]):
                # Les chants affleurent la pierre de dessous, y compris les
                # deux raccords triangulaires au début et à la fin de chaque lit.
                h = max(bas, haut - 0.035)
                m.face([(x, bas, z), (x, h, z), (u, h, v), (u, bas, v)], "a39666", BLOC)
                m.face([(x, h, z), (x, haut, z), (u, haut, v), (u, h, v)], "dacc9a", GRÈS)
        m.bloc((12.984, 1.146, -0.053), (1.344, 3.662, 1.642), GREGE, BLOC)
    else:
        with m.repere(-7.421, 0, 2.13, -0.39):
            for j in range(3):
                with m.repere(-0.04, 0, 0, pi / 2):
                    m.bloc(
                        (0, 2.016 + j * 1.127, -0.417), (0.631, 0.473 if j < 2 else 1.224, 0.269), NOIR, ÉMAIL
                    )
        eboulis(m, -8.156, SCENE + 0.028, 0.272, 27)
        with m.repere(-8.448, SCENE, 0.062, pi):
            liseron(m, 412, 1.341, -0.349, fleur="e0dbb1")
            liseron(m, 435, 1.09, 0.487, fleur="f1ce7b")
        if m.lisible:
            for j in range(24):
                t = (j % 7) * 0.227
                h = 6.079 - 0.327 * t + rng.uniform(-0.041, 0.118)
                with m.repere(-8.217 - t, h, rng.uniform(0.09, 3.994), rng.random() * pi):
                    m.bloc((0, 0, 0), (0.422, 0.167, 0.355), rng.choice((PIERRE, CREME, GREGE)), BLOC)
            for j in range(14):
                with m.repere(
                    -8.302 + rng.uniform(-0.46, 0.17), 0.959 + j * 0.097, 0.103 + rng.uniform(-0.078, 0.047), 0.7
                ):
                    m.bloc((0, 0, 0), (0.237, 0.322, 0.37), rng.choice((PIERRE, "845e4e", "ba8c77")), BLOC)
    if not gauche:
        for j in range(4):
            t = x + s * (1.185 + 1.452 * j)
            fente(m, t, 4.885, z - 0.019, 0.311, 0.521)
    if not gauche:
        with m.repere(x=x, z=z + 1.398, a=pi * 0.5 * s):
            for j in range(3):
                m.bloc((0, 2.0 + j * 0.998, 0), (0.779, 0.523 if j < 2 else 0.932, 0.037), NOIR, ÉMAIL)
    eboulis(m, x + 0.133 * -s, SCENE + 0.027, 0.891 + z, 12)


def seuil_calcaire(m):
    """Retours de l'assise octogonale et tableau du passage de scène."""
    for s, bord in ((-1, 3.282), (1, 2.468)):
        # Laisser libre la largeur de la volée. L'assise se perd dans le
        # premier pan de la loge, derrière le collet des colonnes.
        largeur = bord - PASSAGE
        if largeur > 0:
            with m.repere(s * (PASSAGE + largeur * 0.5), 0, 3.136):
                m.bloc((0, 0.862, 0), (largeur, 0.231, 1.659), "9caa87", BLOC)
                m.bloc((0, 1.009, -0.015), (largeur, 0.079, 1.714), "dfd1af", GRÈS)
                if m.lisible:
                    for j in range(3):
                        x = (1 - j) * largeur / 3
                        m.bloc(
                            (x, 0.861, -0.837),
                            (largeur / 3 - 0.01, 0.224, 0.079),
                            melange("a99f83", 1.0 - 0.027 * j),
                            GRÈS,
                        )
        # Doubler les pierres du piédroit en conservant la baie à plein
        # passage. Le seuil des deux marches hautes reste dégagé.
        a = 0.036 + s * 1.052
        m.bloc((a, 1.847, 3.839), (0.328, 2.238, 0.412), "ccb49c", GRÈS)
        if m.lisible:
            for j in range(6):
                m.bloc(
                    (a, 0.932 + j * 0.36, 3.642),
                    (0.34, 0.35, 0.11),
                    melange(PIERRE, 0.85 + 0.106 * sin(j * 3.661 + s)),
                    BLOC,
                )
            m.bloc((a, 2.952, 3.707), (0.399, 0.088, 0.261), CREME, GRÈS)


def scene(m):
    with m.repere(DECALAGE, 0, 0):
        orchestre(m)
    seuil_calcaire(m)
    estrade(m)
    for x0, x1 in ((COIN_SCENE[0], -1.105), (1.291, 6.93)):
        m.bloc(((x0 + x1) / 2, 3.928, 4.52), (x1 - x0, 8.868, 1.49), PIERRE, BLOC)
    m.bloc((0.093, (8.36 + LINTEAU) / 2, 4.52), (2.396, 8.36 - LINTEAU, 1.49), PIERRE, BLOC)
    if m.lisible:
        for i in range(3):
            with m.repere(6.809, SCENE, 0.868 + i * 0.273, pi * 0.5):
                liseron(m, 265 + i, 0.392 + 0.263 * i, 0.148 + i * 0.042, fleur="e1cd93")
        with m.repere(6.835, 0, 1.711, -pi * 0.5):
            for j in range(3):
                fente(m, 0, 2.822 + j * 1.418, 0, 0.297, 0.329)
        # Broder les pierres près des tours par quelques départs d'éboulis.
        eboulis(m, 5.756, SCENE + 0.022, 3.021, 12)
        eboulis(m, -5.88, SCENE + 0.018, 3.054, 9)
    portique(m)
    for s in (-1, 1):
        # L'épaisseur des piédroits porte les tablettes et les feuillures en retrait.
        m.bloc((0.093 + s * 1.207, 2.056, 4.122), (0.213, 2.918, 0.839), "ac856d", GRÈS)
        m.bloc((0.093 + s * 1.197, 2.971, 3.739), (0.34, 0.155, 0.159), PIERRE, GRÈS)
    for y, h, d in ((3.533, 0.139, 1.894), (6.174, 0.111, 1.732), (6.431, 0.157, 1.802), (8.405, 0.189, 1.93)):
        borne = COIN_SCENE[0] if y < 4.4 else -9.358
        m.bloc(((borne + 7.038) / 2, y, 4.52), (7.038 - borne, h, d), CREME, GRÈS)
    for j in (-1, 0, 1):
        if j == 0:
            fente(m, 0, 4.67, 3.758, 0.446, 0.754)
        elif m.pres:
            m.bloc((j * 0.751, 4.987, 3.717), (0.156, 0.148, 0.151), "89685f", GRÈS)
            m.bloc((j * 0.751, 5.093, 3.678), (0.221, 0.051, 0.23), PIERRE, GRÈS)

    # Dalles tournantes de plain-pied entre les bancs et l'arc. Aucun
    # ressaut ne ferme le passage en venant de la loge.
    def rive(t, s, h):
        a = 0.89 * t
        return (10.731 - 1.144 * t * t + s * cos(a), h, -0.736 - 2.096 * t - s * sin(a))

    for j in range(5):
        a, b = j / 5, (j + 1) / 5
        m.face(
            [rive(a, -0.68, 0.016), rive(a, 0.68, 0.016), rive(b, 0.68, 0.016), rive(b, -0.68, 0.016)],
            "957f64",
            GRÈS,
        )
        if m.lisible:
            for i in range(-2, 3):
                u, v = 0.263 * i - 0.128, 0.263 * i + 0.128
                m.face(
                    [
                        rive(a + 0.003, u, 0.025),
                        rive(a + 0.003, v, 0.025),
                        rive(b - 0.003, v, 0.025),
                        rive(b - 0.003, u, 0.025),
                    ],
                    melange("c8af85", 0.952 + 0.126 * sin(0.6 * i + j)),
                    GRÈS,
                )
    # Le seuil découvert se prolonge sous la travée couverte.
    m.bloc((LOGE, -0.073, 2.18), (1.424, 0.214, 6.177), "9e966c", BLOC)
    if m.lisible:
        for i in range(-4, 5):
            m.bloc((0.093 + i * 0.269, 3.103, 3.743), (0.264, 0.352, 0.22), PIERRE, GRÈS)
        for s in (-1, 1):
            m.bloc((0.093 + 1.106 * s, 1.841, 3.916), (0.174, 2.296, 0.508), PIERRE, GRÈS)
    for s in (-1, 1):
        m.bloc((0.093 + 0.981 * s, 1.854, 4.36), (0.213, 2.18, 1.279), "a77757", BLOC)
        if m.pres:
            for j in range(6):
                m.bloc(
                    (0.093 + 0.975 * s, 0.929 + j * 0.357, 3.743),
                    (0.242, 0.342, 0.085),
                    melange(PIERRE, 0.91 + 0.091 * cos(j * 56.1)),
                    GRÈS,
                )
    for i in range(-5, 5):
        if abs(i) > 1 and i not in (-3, 2):
            with m.repere(x=i * 1.341, y=0, z=5.29, a=pi):
                fente(m, 0, 4.228, 0, 0.443, 1.34)
    for cote in (False, True):
        aile(m, cote)
    for x, z, ecart in TOURELLES:
        avancée(m, x, z, ecart)
    for x, z in ((-6.46, 3.297), (4.84, 2.888), (-7.31, 0.43), (6.25, 1.32)):
        eboulis(m, x, 0.774, z, 8)
