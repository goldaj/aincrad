"""Ancrer les petits ouvrages des métiers dans la rue et lier leurs appuis au seuil."""

from math import cos, sin
from maillage import BOIS, GRÈS, LAITON, ÉMAIL, ÉTOFFE
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, coffre, bouquet
from jardins_logis import gerbe, repos
from profils import tour, cercle
from objets_logis import futaille, panier
from orfevrerie_logis import croissant, astre, cadran


def jarre(m, appuis, x, z, ton, fleurs):
    with m.repere(x, 0.032, z):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 0.314),
                (0.059, 0.343),
                (0.126, 0.288),
                (0.43, 0.438),
                (0.595, 0.467),
                (0.749, 0.376),
                (0.775, 0.389),
                (0.837, 0.351),
                (0.859, 0.382),
                (0.901, 0.371),
                (0.911, 0.284),
                (0.847, 0.274),
            ],
            ton,
            ÉMAIL,
            23,
            boucher=True,
        )
        for h, r, e in [
            (0.127, 0.296, 0.019),
            (0.463, 0.451, 0.013),
            (0.671, 0.433, 0.014),
            (0.739, 0.39, 0.026),
            (0.887, 0.366, 0.022),
        ]:
            cercle(m, (0, h, 0.0), r, e, OR if h > 0.6 else BRONZE, LAITON, 22, frontal=False)
        m.fut((0, 0.879, 0), (0, 0.887, 0), 0.288, 0.303, "502a20", BOIS, 18)
        for i in range(34):
            r = 0.026 + 0.241 * (i / 34.0) ** 0.5
            a = i * 2.4
            gerbe(
                m,
                (cos(a) * r, 0.863, sin(a) * r),
                fleurs[i % len(fleurs)],
                (0.44 + 0.333 * (1.0 - r / 0.27)) * m.r.uniform(0.594, 1.123),
                m.r.randrange(5, 8),
            )
    appuis.fut((x, 0.025, z), (x, 0.967, z), 0.394, 0.472, ton, GRÈS, 12)


def auberge(m, appuis):
    """La lune du balcon se retrouve dans les deux vasques et sur le livre des hôtes."""
    for s in (-1, 1):
        jarre(m, appuis, s * 2.314, 0.737, "245d61", ("ae3342", "ffd395", "f2e7ce", "cc4552"))
        with m.repere(2.376 * s, 0.007, 0.155):
            m.taille_douce((0, 2.184, 0.011), (0.146, 4.396, 0.191), NOYER, BOIS)
            m.bloc((0, 0.181, 0.039), (0.301, 0.442, 0.316), "b6a281", GRÈS)
            m.bloc((0, 3.994, 0.081), (0.276, 0.261, 0.306), CHENE, BOIS)
            m.poutre((0, 3.122, 0.027), (0, 4.327, 1.311), 0.134, NOYER)
            m.poutre((0, 3.336, 0.0), (s * 0.941, 4.091, 0.011), 0.119, CHENE)
            m.disque(0, 3.164, 0.151, 0.059, BRONZE, LAITON, 9, 0.042)
        with m.repere(5.317 * s, 0.0, 0.795):
            futaille(m, 0.878 if s > 0 else 1.047, 0.368)
            with m.repere(y=0.887 if s > 0 else 1.057):
                if s < 0:
                    panier(m, 0.267, 0.233, anse=True, charge="pommes")
                else:
                    bouquet(m, 0.0, 0, 0.0, 0.316, n=7)
        appuis.fut((5.317 * s, 0, 0.795), (5.317 * s, 1.282, 0.795), 0.392, 0.392, NOYER, BOIS, 12)
        for j in range(4):
            x = s * (2.623 + j * 1.014)
            m.bloc((x, 0.028, 2.313), (0.967, 0.101, 0.532), "caa98a", GRÈS)
        repos(m, appuis, 19.798 * s, 0.042, 0.927, 0, 2.519)
    # La route vers l'entrée reste de plain-pied entre les deux pots.
    m.bloc((0, 3.412, 0.013), (4.931, 0.165, 0.247), NOYER, BOIS)
    with m.repere(0, 3.444, 0.157):
        cadran(m, 0.376)
    for s in (-1, 1):
        for j in range(4):
            with m.repere(s * (0.732 + j * 0.364), 3.411, 0.147):
                astre(m, 0.089 if j % 2 == 0 else 0.054, OR)
    with m.repere(-4.091, 0.041, 1.087):
        coffre(m, 1.142, 0.554, 0.718)
        with m.repere(0.188, 0.561, 0):
            panier(m, 0.26, 0.267, anse=False, charge="linge")
    appuis.bloc((-4.103, 0.337, 1.087), (1.159, 0.733, 0.726), NOYER, BOIS)
    with m.repere(3.783, 0.041, 1.585):
        for s in (-1, 1):
            m.poutre((s * 0.413, 0.0, -0.392), (s * 0.413, 1.429, 0.043), 0.082, CHENE)
            m.poutre((s * 0.413, 0.0, 0.366), (s * 0.413, 1.429, 0.043), 0.082, CHENE)
        m.bloc((0, 0.836, 0.091), (0.881, 1.136, 0.119), NOYER, BOIS)
        m.bloc((0, 0.846, 0.16), (0.794, 1.063, 0.041), "284446", BOIS)
        with m.repere(0, 1.138, 0.19):
            croissant(m, 0.154)
        for i in range(4):
            m.bloc((-0.173, 0.871 - i * 0.119, 0.194), (0.305 + 0.167 * (i % 2), 0.019, 0.02), "f5ddaa", ÉTOFFE)
            m.disque(0.271, 0.874 - i * 0.119, 0.195, 0.037, OR, LAITON, 8, 0.029)
    appuis.bloc((3.783, 0.715, 1.583), (0.978, 1.439, 0.734), NOYER, BOIS)
