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


def armurerie(m, appuis):
    from armurerie import casque, ecu, pavois
    from outils_atelier import tas
    from maillage import FER

    # Espace dégagé sur l'axe du double vantail.
    for s in (-1, 1):
        with m.repere(s * 1.631, 0, 1.034):
            m.taille_douce((0, 0.348, 0), (0.489, 0.707, 0.488), NOYER, BOIS, coupe=0.084)
            m.taille_douce((0, 0.724, 0), (0.611, 0.076, 0.539), CHENE, BOIS, coupe=0.069)
            for y in (0.142, 0.632):
                m.taille_douce((0, y, 0), (0.514, 0.056, 0.517), "3a4046", FER, coupe=0.084)
            with m.repere(0, 0.914, 0, -0.394 * s):
                casque(m, 0.214, fer="818789", cimier=s == 1)
        appuis.bloc((s * 1.631, 0.601, 1.036), (0.592, 1.206, 0.586), NOYER, BOIS)
        for k in range(3):
            m.taille_douce(
                (s * (2.008 + k * 0.539), 0.028, 2.139), (0.528, 0.082, 0.574), "b3a78a", GRÈS, coupe=0.054
            )
    with m.repere(-8.746, 0, 1.136, -0.436):
        tas(m)
    appuis.bloc((-8.781, 0.534, 1.16), (1.136, 1.063, 0.865), NOYER, BOIS)
    with m.repere(-2.379, 0.0, 1.578, -0.39):
        m.poutre((-0.187, 0.0, 0), (0.0, 1.352, -0.048), 0.064, CHENE)
        m.poutre((0.187, 0.0, 0), (0.0, 1.352, -0.048), 0.064, CHENE)
        m.poutre((0, 0.0, -0.348), (0, 1.352, -0.048), 0.064, CHENE)
        with m.repere(0.0, 0.712, 0.0):
            pavois(m, 1.066, "364c62")
    appuis.bloc((-2.379, 0.693, 1.567), (0.938, 1.392, 0.519), NOYER, BOIS)
    with m.repere(11.733, 0.0, 0.965, 0.088):
        coffre(m, 1.704, 0.637, 0.766)
        with m.repere(0.0, 0.934, 0.436):
            ecu(m, 0.399, champ="7e3738", decor=3)
    appuis.bloc((11.733, 0.584, 0.965), (1.781, 1.169, 0.957), NOYER, BOIS)
    m.bloc((0, 2.928, 1.379), (2.776, 0.185, 0.092), "25374a", FER)
    for k in range(9):
        m.disque((k - 4) * 0.281, 2.913, 1.436, 0.052, BRONZE if k % 2 else OR, LAITON, 4, 0.036)


def occasion(m, appuis):
    from math import pi
    from objets_logis import caissette
    from mobilier_interieur import vase, parchemin
    from rouages import roue
    from bati_maisons import FRONTS

    # Les vitrines restent à la charge de la façade. Les deux dépôts sont décalés de l'allée.
    with m.repere(-1.912, 0.004, 1.152, -0.139):
        coffre(m, 0.974, 0.549, 0.693, teinte=NOYER)
        with m.repere(0.0, 0.941, 0.067):
            roue(m, 0.411, 24, BRONZE)
        m.poutre((-0.291, 0.53, -0.196), (0.0, 1.216, 0.001), 0.065, CHENE)
        m.poutre((0.291, 0.53, -0.196), (0.0, 1.216, 0.001), 0.065, CHENE)
    appuis.bloc((-1.912, 0.711, 1.152), (1.016, 1.424, 0.781), NOYER, BOIS)
    with m.repere(1.988, 0, 1.149, 0.159):
        caissette(m, 1.043, 0.651, 0.723, teinte=CHENE)
        vase(m, 0.209, 0.657, -0.079, 0.535, "528f90", anse=True)
        parchemin(m, -0.231, 0.656, 0.134, 0.374, 0.25, ouvert=False)
    appuis.bloc((1.988, 0.602, 1.149), (1.094, 1.207, 0.832), CHENE, BOIS)
    jarre(m, appuis, -9.471, 1.168, "406869", ("ffecb3", "ff9e56", "e7854d"))
    jarre(m, appuis, 14.211, 1.143, "975135", ("f3ded8", "e87967", "b65146"))
    profondeur = FRONTS["Occasion"][2] - 1.36
    with m.repere(0, 0, -profondeur, pi), appuis.repere(0, 0, -profondeur, pi):
        for k in (-1, 1):
            # Reprise du seuil dans la terre. Les traverses de chargement s'usent au milieu.
            for j in range(3):
                x = k * (0.267 + j * 0.549)
                m.taille_douce(
                    (x, 0.023, 0.852), (0.537, 0.079, 1.308 - abs(x) * 0.119), "ac9671", GRÈS, coupe=0.053
                )
            for x in (1.472, 2.117):
                m.bloc((k * x, 0.831, 0.226), (0.109, 1.662, 0.109), NOYER, BOIS)
                m.couronne(k * x, 1.617, 0.226, 0.103, 0.071, BRONZE, LAITON, 9)
            for j in range(4):
                m.bloc((k * 1.791, 0.439 + j * 0.279, 0.188), (0.814, 0.216, 0.072), CHENE, BOIS)
        with m.repere(-2.307, 0, 0.814, -0.12):
            caissette(m, 1.412, 0.724, 0.792, teinte="8b603f")
            with m.repere(-0.139, 0.736, 0.037, 0.139):
                caissette(m, 0.94, 0.523, 0.632, teinte="946b47")
        appuis.bloc((-2.307, 0.649, 0.814), (1.49, 1.271, 0.917), NOYER, BOIS)
        for i in range(2):
            x = 1.975 + i * 0.826
            with m.repere(x, 0.013, 1.036 - i * 0.066):
                futaille(m, 0.847 + i * 0.257, 0.381, bois="725035")
            appuis.bloc((x, 0.513, 1.036 - i * 0.066), (0.75, 1.01, 0.75), CHENE, BOIS)
        for j in range(4):
            m.disque((j - 1.5) * 0.436, 2.827, 0.164, 0.063, OR, LAITON, 4, 0.098)
