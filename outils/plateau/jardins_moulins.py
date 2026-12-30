"""Petites cours de travail. Les soubassements prennent appui sur la pente réelle du 001."""

from math import sin, cos, pi
from contextlib import contextmanager
from functools import cache

from maillage import V, LIMBE, PETALE, BOIS, BLOC, GRÈS, ÉTOFFE, ÉMAIL, LAITON, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, vase
from plantes_logis import agrume, feuillage
from objets_logis import futaille
from fenetres_logis import repere
from tour_meuniere import ancrage
from terrain import ORIGINE, PAS, grille_exportee, triangle

TERRE = "775533"
LAUZE = "ac9a84"
PIED = "746b62"
TUILE = "ab533a"
OCRE = "dda14e"
EAU = "377879"
LIN = "f6e5bb"


@cache
def sol():
    return grille_exportee()


def cote(point):
    x, z = point
    return float(triangle(sol(), (x - ORIGINE[0]) / PAS, (z - ORIGINE[1]) / PAS))


def recul(k):
    _, _, _, _, g, _, seuil, *_ = ancrage(k)
    return g[7] - cote(seuil)


def bordure(m, l, k, angle):
    """Sauge, soucis, lin et mauve. Les lignes hautes poussent le long du mur."""
    g = m.r
    lot = (int(angle * 16) + k) % 3
    herbes = ("74924e", "819e56", "5a8647", "3f753f", "a2a758")
    tons = (
        (("9a86ce", "ab8ac9", "f2b74e"), ("fdaf32", "ed7939", "ffc648"))
        if k == 1
        else (("649dc9", "6f8abd", "f5e1c4"), ("ce7194", "ad8ece", "ec9e78"))
    )
    for j in range(10):
        u = (j + 0.5) / 10
        x = (l - 0.332) * (u - 0.5)
        z = -0.165 + 0.284 * (j % 2) + 0.066 * cos(j * 1.781 + angle)
        haut = (0.618 + 0.227 * cos(3 * u + angle) + g.uniform(-0.041, 0.182)) * (1 - 0.46 * (j % 2))
        teinte = g.choice(herbes)
        for t in range(7):
            a = 2.406 * t + u * 2.381
            v = V((sin(a), 0, cos(a)))
            w = V((cos(a), 0, -sin(a)))
            base = V((x, -0.037, z)) + g.uniform(0.024, 0.121) * v
            h = haut * g.uniform(0.533, 1.126)
            cible = base + V((0.139 * sin(a), h, 0.126 * cos(a)))
            m.fut(base, cible, 0.013, 0.006, teinte, LIMBE, 4)
            for i in range(4):
                direction = 1.0 if i % 2 else -1.0
                p = base.lerp(cible, 0.21 * i)
                vect = (v if j % 2 else w) * direction
                brin = 0.059 + 0.109 * g.random()
                haut_feuille = V((0, 0.091 + g.uniform(0.017, 0.097), 0))
                q = p + vect * brin + haut_feuille * 0.771
                milieu = (p + q) * 0.5 + haut_feuille * 0.326
                travers = (w if j % 2 else v) * brin * (0.246 if lot else 0.423)
                m.face(
                    [p, milieu - travers, q, milieu + travers],
                    teinte,
                    LIMBE,
                    tons=(melange(teinte, 0.516), teinte, melange(teinte, 1.343), melange(teinte, 1.153)),
                )
            if t % 2 or j % 3 == lot:
                continue
            c = g.choice(tons[lot % 2])
            if lot == 0 and k == 1:
                for i in range(5):
                    p = cible + V((0.013 * sin(i * 1.118), -0.03 * i - 0.003, 0.009 * cos(i * 2.118)))
                    m.boule(p, (0.026, 0.028, 0.023), melange(c, 1.28 - 0.135 * i), PETALE, 5, 3)
            else:
                for i in range(6):
                    a = i * pi / 3
                    v = V((sin(a), 0.438 + 0.352 * sin(a * 2.73), cos(a)))
                    w = V((cos(a), 0, -sin(a)))
                    p = cible + v * 0.046
                    m.face(
                        [cible, p - 0.024 * w, cible + v * 0.069, p + 0.024 * w],
                        c,
                        PETALE,
                        tons=(melange(c, 0.68), c, melange(c, 1.381), c),
                    )
                m.boule(cible + V((0, 0.021, 0)), (0.021, 0.017, 0.021), "e7ae31", PETALE, 7, 3)


@contextmanager
def ados(m, a, k, angle, l, d, h, *, jardin=False):
    """Le couronnement reste horizontal. Ancrer les deux bouts même côté ravin."""
    _, _, _, _, g, s, seuil, *_ = ancrage(k)
    r = 6.362 * s + 0.431 * d

    def monde(x, z):
        return repere(
            g, (x * cos(angle) + (r + z) * sin(angle)) / s, ((r + z) * cos(angle) - x * sin(angle)) / s
        )

    rue = cote(seuil)
    sol_local = [cote(monde(x * l, z * d)) - rue for x in (-0.5, 0, 0.5) for z in (-0.5, 0.5)]
    y = max(sol_local) + h
    ht = y - min(sol_local) + 0.156
    u, v = r * sin(angle), r * cos(angle) - 6.511 * s
    with m.repere(u, y, v, -angle), a.repere(u, y, v, -angle):
        m.bloc((0, -0.5 * ht, 0), (l, ht - 0.046, d), PIED, BLOC)
        if jardin:
            m.bloc((0, -0.051, 0), (l - 0.072, 0.082, d - 0.082), TERRE, GRÈS)
            for i in [-1, 1]:
                m.bloc((i * (l - 0.096) * 0.5, -0.043, 0), (0.125, 0.169, d + 0.048), TUILE, GRÈS)
                m.bloc((0, -0.043, i * (d - 0.079) * 0.5), (l - 0.193, 0.169, 0.103), LAUZE, GRÈS)
            bordure(m, l, k, angle)
        else:
            m.taille_douce((0, -0.065, 0), (l + 0.046, 0.13, d + 0.061), LAUZE, GRÈS, coupe=0.027)
        a.bloc((0, -ht * 0.5, 0), (l, ht, d), PIED)
        yield


def jarres(m, a, rameau):
    """La jarre d'huile porte le même rameau que l'enseigne sur la façade opposée."""
    with ados(m, a, 1, pi, 2.284, 0.916, 0.143):
        a.bloc((0, 0.624, -0.057), (2.201, 1.251, 0.764), LAUZE)
        for k in (-1, 1):
            m.taille_douce((k * 1.009, 1.251, -0.221), (0.14, 2.504, 0.163), NOYER, BOIS, coupe=0.017)
            m.bloc((k * 1.009, 0.143, -0.221), (0.183, 0.114, 0.191), BRONZE, LAITON)
            m.poutre((k * 1.009, 1.821, -0.218), (k * 1.009, 2.302, 0.406), 0.101, NOYER)
            m.poutre((k * 1.009, 2.498, -0.614), (k * 1.009, 2.251, 0.55), 0.099, NOYER)
        for t in (1.104, 1.688, 2.227):
            m.taille_douce((0, t, -0.03), (2.173, 0.094, 0.611), CHENE, BOIS, coupe=0.017)
            m.bloc((0, t, 0.279), (2.161, 0.043, 0.018), EAU, ÉMAIL)
        for i in range(-6, 7):
            x = i * 0.187
            m.poutre(
                (x, 2.558, -0.634), (x, 2.314, 0.619), 0.184, melange(TUILE, 0.919 + 0.14 * sin(i * 1.357)), GRÈS
            )
            m.fut((x - 0.093, 2.65, -0.614), (x - 0.093, 2.411, 0.613), 0.049, 0.051, TUILE, GRÈS, n=7)
        for j in (-1, 0, 1):
            with m.repere(j * 0.663, 0.003, 0.035):
                vase(m, 0, 0, 0, 0.899 if j else 0.982, (EAU, "8d6031", "557243")[j + 1], anse=True)
                h = 0.899 if j else 0.982
                m.couronne(0, 0.216 * h, 0, 0.293 * h, 0.023, OCRE, GRÈS, 21)
            for i in range(2):
                t = 1.154 + i * 0.584
                vase(
                    m,
                    j * 0.611 - 0.137,
                    t,
                    0.012,
                    0.416 - 0.037 * i,
                    (TUILE, LIN, EAU)[(j + i) % 3],
                    anse=i == 0,
                )
                vase(m, j * 0.611 + 0.15, t, 0.088, 0.334 - 0.07 * i, OCRE)
        for k in (-1, 1):
            with m.repere(1.015 * k, 1.652, -0.104, k * 0.697):
                rameau(m)
        for j in range(7):
            m.disque((j - 3) * 0.264, 2.23, 0.292, 0.034, OR, LAITON, 9, 0.023)
    for k in (-1, 1):
        angle = pi + k * 0.311
        with ados(m, a, 1, angle, 0.964, 0.787, 0.161):
            with m.repere(0, 0, 0, 1.693 * k):
                agrume(m, grenade=k < 0)
            a.bloc((0, 0.471, 0), (0.591, 0.942, 0.591), OCRE)
        with ados(m, a, 1, pi + k * 0.577, 1.953, 0.741, 0.114, jardin=True):
            pass
    with ados(m, a, 1, pi * 0.50, 1.847, 0.863, 0.18):
        for k in (-1, 1):
            with m.repere(k * 0.421, 0, 0, k * 0.149):
                futaille(m, 0.819, 0.324)
            if k == -1:
                vase(m, k * 0.429, 0.826, 0, 0.393, OCRE, anse=True)
            else:
                with m.repere(k * 0.421, 0.827, 0):
                    feuillage(m, r=0.213, h=0.326, vif=True)
        a.bloc((0, 0.462, 0), (1.593, 0.951, 0.711), TUILE)
    for angle in (0.892, 2.086, 4.228, 5.196):
        with ados(m, a, 1, angle, 1.731, 0.706, 0.102, jardin=True):
            pass


def feuille(m, x, y, h, s, j):
    """Petit format pincé à deux endroits sur un fil, bas légèrement retroussé."""

    def q(i, v, d=0.0):
        return x + 0.509 * i, y - h * v - s * i, 0.065 * v * v + 0.023 * sin(j + v * 5) * v + 0.043 * i * v + d

    c = (LIN, "f3ddae", "e6c6a9", "eadbc7", "d4e6d4")[j % 5]
    for k in range(5):
        a, b = k / 5, (k + 1) / 5
        m.face([q(-0.5, a), q(0.5, a), q(0.5, b), q(-0.5, b)], melange(c, 1 - 0.043 * cos(k)), ÉTOFFE)
        for i in (-0.441, 0.441):
            m.face(
                [q(i, a, 0.004), q(i + 0.017, a, 0.004), q(i + 0.017, b, 0.004), q(i, b, 0.004)],
                EAU if j % 2 else TUILE,
                ÉTOFFE,
            )
    # Le motif d'aigrette reprend le signe de l'atelier en trois aplats.
    c = EAU if j % 2 else TUILE

    def o(i, v):
        return q(i, v, 0.009)

    if j % 3 != 0:
        m.face([o(-0.386, 0.511), o(0.164, 0.61), o(0.097, 0.498)], c, ÉTOFFE)
        m.face([o(-0.117, 0.261), o(0.036, 0.559), o(0.128, 0.482)], c, ÉTOFFE)
        m.face([o(0.082, 0.534), o(0.21, 0.363), o(0.308, 0.379), o(0.249, 0.406)], c, ÉTOFFE)
    for k in (-1, 1):
        m.bloc((x + k * 0.184, y - 0.012 - k * s * 0.36, 0.009), (0.045, 0.147, 0.044), CHENE, BOIS)
        m.bloc((x + k * 0.184, y - 0.024 - k * s * 0.36, 0.01), (0.052, 0.031, 0.051), BRONZE, LAITON)


def sechoir(m, a):
    with ados(m, a, 2, pi, 3.396, 0.953, 0.133):
        for k in (-1, 1):
            m.taille_douce((k * 1.541, 1.272, -0.041), (0.127, 2.52, 0.144), NOYER, BOIS, coupe=0.019)
            m.bloc((k * 1.541, 0.158, -0.041), (0.181, 0.312, 0.18), EAU, BOIS)
            m.bloc((k * 1.541, 2.322, -0.041), (0.173, 0.072, 0.191), OR, LAITON)
            m.boule((k * 1.541, 2.553, -0.041), (0.101, 0.123, 0.101), EAU, ÉMAIL, 11, 7)
            m.poutre((k * 1.551, 0.048, 0.347), (k * 1.551, 0.754, -0.058), 0.084, CHENE)
            m.bloc((0, 0.229, k * 0.361), (3.174, 0.108, 0.073), EAU, BOIS)
            m.bloc((0, 0.227, k * 0.364), (3.182, 0.034, 0.077), OCRE, BOIS)
        for i in range(-4, 5):
            m.taille_douce((0.348 * i, 0.317, 0), (0.342, 0.082, 0.862), CHENE, BOIS, coupe=0.015)
        a.bloc((0, 1.161, 0), (3.229, 2.322, 0.676), CHENE)
        for row, y0 in enumerate([2.247, 1.313]):

            def ligne(x):
                return (x, y0 + 0.065 * (x / 1.53) ** 2 - 0.074, -0.021)

            for i in range(12):
                m.fut(
                    ligne(-1.54 + 3.08 * i / 12),
                    ligne(-1.54 + 3.08 * (i + 1) / 12),
                    0.013,
                    0.013,
                    OCRE,
                    ÉTOFFE,
                    6,
                )
            for i in range(5):
                if row == 1 and i == 1:
                    continue
                x, y, z = ligne((i - 2) * 0.586)
                with m.repere(0, 0, z):
                    feuille(m, x, y, 0.637 + 0.048 * cos(i + row), -0.027 * x, 5 * row + i)
        with m.repere(-0.568, 0.362, 0.057):
            vase(m, 0, 0, 0, 0.309, "506753")
            for j in range(7):
                m.fut(
                    (0, 0.185, 0),
                    (0.177 * sin(j * 2.396), 0.459 + 0.024 * j, 0.117 * cos(j * 2.396)),
                    0.016,
                    0.009,
                    CHENE,
                    BOIS,
                    6,
                )
    for k in (-1, 1):
        with ados(m, a, 2, pi + k * 0.481, 2.228, 0.721, 0.196, jardin=True):
            pass
    for angle in (0.914, 2.202, 4.173, 5.31):
        with ados(m, a, 2, angle, 1.957, 0.737, 0.208, jardin=True):
            pass
    with ados(m, a, 2, -pi * 0.494, 1.969, 0.943, 0.127):
        for i in range(17):
            t = i % 3
            x = -0.719 + 0.282 * (i % 6) + 0.07 * (i // 6)
            y = 0.126 + 0.243 * (i // 6)
            m.fut(
                (x, y, -0.374),
                (x, y, 0.337 + 0.082 * sin(i)),
                0.122,
                0.094,
                (CHENE, NOYER, "936134")[t],
                BOIS,
                9,
            )
            m.disque(x, y, 0.345 + 0.082 * sin(i), 0.079, "d3b579", BOIS, 9, 0.019)
        for k in (-1, 1):
            m.bloc((k * 0.914, 0.424, 0.134), (0.071, 0.821, 0.101), NOYER, BOIS)
        a.bloc((0, 0.366, 0), (1.916, 0.732, 0.797), CHENE)
