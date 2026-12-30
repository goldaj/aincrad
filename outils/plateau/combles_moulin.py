"""Travail au rez-de-chaussée, outils, matières, livraisons et horlogerie des paliers."""

from math import sin, cos, tau, pi, sqrt
from random import Random
from maillage import BOIS, GRÈS, LAITON, ÉMAIL, FER, ÉTOFFE, FRUIT, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, bouquet, vase, marqueterie, tenture
from perrons_moulins import paillasse, pliage, rameau, BLEU, ROSE, LINGE, OLIVE, emblème
from transmission_moulin import cheville, BOULEAU, CHAINE, PIN, ROUILLE
from interieur_boulanger import gerbe
from profils import tour, cercle
from tour_meuniere import CENDRE, POUTRE, AVOINE, FERS
from objets_logis import futaille, sac, caissette, panier, linge
from hotellerie import lutrin
from metiers_moulin import ouverture
from fournil import pain_rond, tresse
from plantes_logis import feuillage


def palan(m, h, ton):
    """Deux poulies à réa prises sous la poutre, cordages de suspension et crochet forgé."""
    for k in (-1, 1):
        m.bloc((0.17 * k, h - 0.153, 0), (0.096, 0.331, 0.143), NOYER, BOIS)
        m.disque(0.17 * k, h - 0.281, 0.011, 0.187, BRONZE, LAITON, 18, 0.079)
        for t in (1, -1):
            m.disque(0.17 * k, h - 0.281, t * 0.055, 0.212, CHENE, BOIS, 24, 0.038)
            m.disque(0.17 * k, h - 0.281, t * 0.084, 0.047, OR, LAITON, 9, 0.113)
            cercle(m, (0.17 * k, h - 0.281, 0.078 * t), 0.179, 0.014, ton, ÉMAIL, 20)
        m.couronne(0.339 * k, h * 0.469, 0, 0.027, h - 0.349, CHAINE, ÉTOFFE, 9)
        m.fut((0.339 * k, 0.301, 0), (0, 0.148, 0), 0.026, 0.028, CHAINE, ÉTOFFE, 9)
        m.bloc((0.337 * k, 0.302, 0), (0.078, 0.103, 0.071), BRONZE, LAITON)
    m.fut((0, 0.176, 0), (0, 0.057, 0), 0.041, 0.039, FERS, FER, 9)
    m.courbe(
        [(0.097 * sin(i * 0.398), 0.012 + 0.103 * cos(i * 0.398), 0) for i in range(13)],
        [0.034 - 0.0019 * i for i in range(13)],
        FERS,
        FER,
        8,
    )
    m.couronne(0, 0.154, 0, 0.062, 0.047, BRONZE, LAITON, 10)


def paniere(m):
    panier(m, 0.219, 0.31, anse=False, charge="")
    m.couronne(0, 0.16, 0, 0.261, 0.027, OLIVE, GRÈS, 18)
    g = Random(9473)
    for i in range(98):
        r = sqrt((i + 0.1) / 98) * 0.253
        a = i * 2.399
        m.boule(
            (r * sin(a), 0.31 - r * 0.42 + g.uniform(-0.041, 0.013), r * cos(a)),
            (0.032, 0.032, 0.047),
            g.choice(("759430", "435029", "281f31", "aba623")),
            FRUIT,
            7,
            5,
        )
    with m.repere(0.002, 0.317, -0.049, 1.076):
        rameau(m, fruit=False)


def etagere(m, k, ton):
    for j in (-1, 1):
        x = j * 0.863
        m.bloc((x, 1.063, -0.042), (0.145, 2.139, 0.537), NOYER, BOIS)
        m.bloc((x, 0.128, -0.042), (0.183, 0.217, 0.582), PIN, BOIS)
        for y in (0.31, 1.884):
            m.bloc((x, y, -0.021), (0.165, 0.102, 0.573), BRONZE, LAITON)
            cheville(m, (x, y, 0.269))
    for j in range(9):
        m.bloc(
            ((j - 4) * 0.183, 1.04, -0.273), (0.18, 1.976, 0.064), melange(POUTRE, 0.991 + 0.123 * cos(j)), BOIS
        )
    for i, y in enumerate((0.163, 0.742, 1.368, 1.932)):
        m.taille_douce((0, y, 0.006), (1.872, 0.068, 0.59), CHENE, BOIS, coupe=0.019)
        m.bloc((0, y, 0.311), (1.606, 0.061, 0.041), ton, ÉMAIL)
        with m.repere(0, y + 0.038, 0.007):
            if k == 1:
                for j in range(5):
                    a = (-2 + j) * 0.31
                    h = 0.372 + 0.084 * sin(4.671 * j + i)
                    couleur = (OLIVE, "b38147", LINGE, "864030", "537443")[(i - j) % 5]
                    vase(m, a, 0, 0.054 * cos(j), h, couleur, anse=j % 2 == 0)
                    m.couronne(a, h + 0.011, 0.054 * cos(j), 0.197 * h, 0.076, NOYER, BOIS, 9)
                    cercle(m, (a, h + 0.014, 0.054 * cos(j)), 0.212 * h, 0.014, OR, LAITON, 12, frontal=False)
            elif k == 2:
                for j in (-1, 0, 1):
                    with m.repere(0.491 * j, 0, 0):
                        if (j + i) % 3:
                            ramette(m, 0.409, 0.444, 13 + (j + i) % 5, ton)
                            if i in (0, 2):
                                with m.repere(0, 0.269, 0.053, 0.477 * j):
                                    pliage(m, ROSE if j else BLEU)
                        else:
                            for t in range(4):
                                h = 0.283 + 0.036 * (t % 3)
                                x = 0.076 * (t - 1.5)
                                m.couronne(x, h * 0.5, 0.051 * sin(t), 0.047, h, AVOINE, ÉTOFFE, 15)
                                m.couronne(x, h * 0.637, 0.051 * sin(t), 0.052, 0.065, ROSE, ÉTOFFE, 15)
            else:
                if i % 2:
                    for j in (-1, 1):
                        with m.repere(0.371 * j, 0, 0):
                            tresse(m, 0.563)
                else:
                    for j in range(4):
                        with m.repere((j - 1.5) * 0.371, 0, 0.017 * cos(j)):
                            if not i:
                                sac(m, 0.397, 0.153, "c29e76")
                            else:
                                pain_rond(m, 0.167, j, "c9812e")
    m.taille_douce((0, 2.163, -0.014), (2.012, 0.141, 0.656), NOYER, BOIS, coupe=0.031)
    m.bloc((0, 2.137, 0.329), (1.997, 0.034, 0.027), BRONZE, LAITON)
    with m.repere(0.642, 2.239, -0.031):
        feuillage(m, h=0.266, r=0.237, vif=k == 1)


def ramette(m, w, l, n, ton):
    m.bloc((0, 0.077, 0), (w, 0.154, l), LINGE, ÉTOFFE)
    for j in range(n):
        with m.repere(0.016 * cos(j * 2.19), 0.151 + 0.005 * j, 0.016 * sin(j * 0.736), 0.049 * sin(j * 0.831)):
            m.bloc((0, 0, 0), (w, 0.006, l), melange(AVOINE if j % 3 else LINGE, 0.89 + 0.117 * sin(j)), ÉTOFFE)
    m.bloc((0, 0.11, 0), (0.063, 0.22, l + 0.011), ton, ÉTOFFE)
    m.bloc((0, 0.109, 0), (w + 0.013, 0.218, 0.048), ton, ÉTOFFE)
    m.couronne(0, 0.226, 0, 0.051, 0.041, ROSE, ÉMAIL, 12)


def presse(m, ton, huile=False):
    """Presse à vis, filetage taillé et traverses boulonnées, cuvette à bec ou entretoises de papier."""
    for k in (-1, 1):
        m.taille_douce((0.776 * k, 1.203, 0), (0.213, 2.406, 0.278), CHENE, BOIS, coupe=0.047)
        m.bloc((0.776 * k, 0.142, 0), (0.306, 0.284, 1.072), NOYER, BOIS)
        for t in (-1, 1):
            m.poutre((0.776 * k, 0.167, 0.446 * t), (0.776 * k, 0.729, 0), 0.124, PIN)
        for h in (0.611, 1.974, 2.264):
            m.bloc((0.776 * k, h, 0), (0.241, 0.137, 0.321), BRONZE, LAITON)
            cheville(m, (0.776 * k, h, 0.159))
        m.taille_douce((0, 0.524 + 0.911 * (1 + k), 0), (1.857, 0.291, 0.494), NOYER, BOIS, coupe=0.039)
        m.taille_douce(
            (0, 0.689 + 0.663 * (1 + k), 0), (1.303, 0.128, 1.173 if k < 0 else 0.447), PIN, BOIS, coupe=0.026
        )
        m.bloc((0.973 * k, 0.522, 0), (0.114, 0.129, 0.221), ton, ÉMAIL)
    m.couronne(0, 1.989, 0, 0.131, 1.503, NOYER, BOIS, 19)
    for t in (1.376, 1.961, 2.533):
        tour(
            m,
            (0, t, 0),
            [(-0.104, 0.169), (-0.082, 0.203), (0.044, 0.203), (0.093, 0.165)],
            BRONZE,
            LAITON,
            19,
            boucher=True,
        )
    filets = []
    for i in range(142):
        t = i * tau / 15
        filets.append((0.133 * sin(t), 1.457 + i * 0.00639, 0.133 * cos(t)))
    m.courbe(filets, 0.029, BOULEAU, BOIS, 7)
    for k in (-1, 1):
        m.fut((0, 1.735, 0), (0.834 * k, 1.735, 0.283 * k), 0.029, 0.041, BRONZE, LAITON, 9)
        m.boule((0.839 * k, 1.735, 0.286 * k), (0.095, 0.095, 0.095), ton, ÉMAIL, 12, 7)
    m.taille_douce((0, 1.251, 0), (1.245, 0.164, 1.071), CHENE, BOIS, coupe=0.021)
    if huile:
        for i in range(5):
            m.couronne(0, 0.801 + i * 0.083, 0, 0.503, 0.072, "9b733b", ÉTOFFE, 29)
            cercle(m, (0, 0.817 + i * 0.083, 0), 0.498, 0.021, AVOINE, ÉTOFFE, 31, frontal=False)
        for k in (-1, 1):
            m.poutre((k * 0.543, 0.771, 0), (k * 0.097, 0.749, 0.492), 0.061, OR, LAITON)
        m.bloc((0, 0.742, 0.574), (0.153, 0.026, 0.354), OLIVE, ÉMAIL)
        m.poutre((0, 0.753, 0.505), (0, 0.683, 0.791), 0.073, BRONZE, LAITON)
        vase(m, 0, 0, 0.794, 0.601, "766937", anse=True)
    else:
        for i in range(21):
            m.bloc(
                (0.052 * sin(i * 1.939), 0.766 + i * 0.019, 0.041 * cos(i)),
                (1.002, 0.016, 0.845),
                LINGE if i % 2 else "cdbb94",
                ÉTOFFE,
            )


def chassis(m, ton):
    """Forme, vergeures, chaînettes et marque de fabrique."""
    for k in (-1, 1):
        m.bloc((0.416 * k, 0, 0), (0.062, 0.066, 0.619), CHENE, BOIS)
        m.bloc((0, 0, 0.286 * k), (0.831, 0.069, 0.056), NOYER, BOIS)
        for j in (-1, 1):
            m.bloc((k * 0.407, 0.032, j * 0.279), (0.071, 0.018, 0.069), OR, LAITON)
    for j in range(28):
        x = (j - 13.5) * 0.028
        m.bloc((x, 0, 0), (0.006, 0.008, 0.562), ton, ÉTOFFE)
    for j in range(5):
        m.bloc((0, 0.009, (j - 2) * 0.116), (0.819, 0.007, 0.012), AVOINE, ÉTOFFE)
    cercle(m, (0, 0.018, 0), 0.127, 0.011, OR, LAITON, 16, frontal=False)
    m.poutre((-0.084, 0.019, 0.071), (0, 0.019, -0.102), 0.016, OR, LAITON)
    m.poutre((0, 0.019, -0.102), (0.092, 0.019, 0.071), 0.016, OR, LAITON)


def table_tri(m, k, ton):
    paillasse(m, 0, 0, 0, ton)
    with m.repere(0, 0.831, 0):
        if not k:
            m.bloc((0, 0.012, 0), (1.211, 0.023, 0.579), AVOINE, ÉTOFFE)
            for i in (-1, 0, 1):
                with m.repere(i * 0.337, 0.021, 0, 0.651 * i):
                    pain_rond(m, 0.153, i + 2, "b56828")
        elif k == 1:
            with m.repere(0.203, 0, 0.026):
                paniere(m)
            vase(m, -0.306, 0, -0.157, 0.454, OLIVE, anse=True)
            vase(m, -0.449, 0, 0.069, 0.277, AVOINE)
            vase(m, -0.232, 0, 0.207, 0.19, ROSE)
        else:
            with m.repere(0.067, 0.041, 0, 0.037):
                chassis(m, ton)
            with m.repere(-0.425, 0.304, -0.074, 0.47):
                pliage(m, "ac402c")
    with m.repere(0, 0.265, 0):
        linge(m, 0.678, 0.397, n=3)


def etuve(m, ton):
    """Séchage sur fils décalés. La gravure des feuilles n'est pas une page reproduite."""
    for k in (-1, 1):
        m.bloc((k * 1.039, 1.168, 0), (0.113, 2.336, 0.137), NOYER, BOIS)
        m.bloc((k * 1.039, 0.094, 0), (0.173, 0.174, 0.519), CHENE, BOIS)
        m.bloc((k * 1.039, 2.147, 0), (0.14, 0.153, 0.168), BRONZE, LAITON)
        cheville(m, (k * 1.039, 2.378, 0), OR, 0.087)
    for i in range(3):
        y = 0.798 + i * 0.651

        def fil(t):
            return 1.029 * t, y - 0.082 * (1.0 - t * t), 0.0

        m.courbe([fil(j / 6) for j in range(-6, 7)], 0.013, CHAINE, ÉTOFFE, 6)
        for j in range(4):
            x, h, z = fil(0.469 * (j - 1.5))
            with m.repere(x, h, z, 0.089 * sin(i + j)):

                def q(k, v):
                    return k * 0.194, -0.534 * v, 0.076 * sin(v * 4.143 + cos(i + j)) + 0.039 * k * v

                for l in range(7):
                    c = melange(LINGE if j % 2 else AVOINE, 0.99 + 0.051 * sin(i * 5.26 + j))
                    m.face([q(-1, l / 7), q(1, l / 7), q(1, (l + 1) / 7), q(-1, (l + 1) / 7)], c, ÉTOFFE)
                for k in (-1, 1):
                    m.bloc((k * 0.141, -0.017, 0.02), (0.036, 0.103, 0.15), CHENE, BOIS)
                if (i + j) % 3 == 0:
                    m.disque(0.101, -0.129, 0.119, 0.042, ton, ÉMAIL, 15, 0.013)
                    for k in range(3):
                        m.bloc(
                            (-0.14 + 0.057 * k, -0.131, 0.109),
                            (0.014, 0.089 + 0.047 * sin(k * 2), 0.017),
                            BLEU,
                            ÉTOFFE,
                        )


def grelot(m, r, ton):
    """Profil de cloche à lèvres, doublure, joug et battant sur axe."""
    values = [
        (0, 0.961),
        (0.043, 1),
        (0.141, 0.939),
        (0.227, 0.787),
        (0.468, 0.666),
        (0.784, 0.576),
        (1.069, 0.553),
        (1.204, 0.501),
        (1.301, 0.368),
        (1.368, 0.121),
    ]
    profil = (
        [(y * r, u * r) for y, u in values]
        + [(y * r, (u - 0.076) * r) for y, u in reversed(values[:-1])]
        + [(0, 0.961 * r)]
    )
    tour(m, (0, 0, 0), profil, BRONZE, LAITON, 36)
    for y, v in ((0.123, 0.952), (0.275, 0.777), (0.881, 0.577), (0.951, 0.567), (1.198, 0.512)):
        cercle(m, (0, r * y, 0), v * r, r * 0.029, OR, LAITON, 32, frontal=False)
    m.fut((0, -0.074 * r, 0), (0, 1.495 * r, 0), r * 0.043, r * 0.092, FERS, FER, 10)
    m.boule((0, -0.091 * r, 0), (0.171 * r, 0.23 * r, 0.171 * r), OR, LAITON, 12, 8)
    for j in range(12):
        with m.repere(a=tau * j / 12):
            m.disque(0, 0.556 * r, 0.643 * r, 0.084 * r, ton, ÉMAIL, 9, 0.044 * r)
            cheville(m, (0, 0.556 * r, 0.666 * r), OR, 0.022 * r)
    m.couronne(0, 1.378 * r, 0, 0.259 * r, 0.13 * r, POUTRE, BOIS, 14)


def campanile(b):
    # L'axe de la sonnerie traverse le mur. La cloche extérieure reste sur son berceau d'origine.
    # Les deux timbres plus petits et leur clavier mécanique sont une interprétation.
    m = b.d.lot("Carillon")
    y = b.ys[4]
    x, _, z = b.coord(3.169, 0, 0)
    a = b.a + pi * 0.5
    with m.repere(x, y, z, a), b.d.appuis.repere(x, y, z, a):
        for k in (-1, 1):
            m.taille_douce((k * 1.122, 1.497, 0), (0.224, 2.994, 0.239), CHENE, BOIS, coupe=0.037)
            m.bloc((1.122 * k, 0.152, 0), (0.327, 0.301, 1.035), NOYER, BOIS)
            m.bloc((1.122 * k, 2.414, 0), (0.257, 0.151, 0.268), BRONZE, LAITON)
            for v in (-1, 1):
                m.poutre((k * 1.122, 0.16, v * 0.476), (k * 1.122, 0.742, 0), 0.121, POUTRE)
        for t in (1.056, 2.867):
            m.taille_douce((0, t, 0), (2.581, 0.215, 0.267), NOYER, BOIS, coupe=0.024)
            for k in (-1, 1):
                m.disque(1.122 * k, t, 0.167, 0.063, OR, LAITON, 9, 0.044)
        m.fut((0, 2.839, -2.047), (0, 2.839, 0.062), 0.136, 0.119, BRONZE, LAITON, 14)
        for j, r in enumerate((0.47, 0.36)):
            t = (2 * j - 1) * 0.517
            with m.repere(t, 2.816 - 1.387 * r, 0):
                grelot(m, r, b.couleur)
        for i in range(14):
            x1 = (i - 6.5) * 0.136
            m.bloc((x1, 1.222, 0.233), (0.124, 0.09, 0.523), LINGE if i % 2 else AVOINE, BOIS)
            if i % 3:
                m.bloc((x1 - 0.06, 1.287, 0.127), (0.072, 0.094, 0.291), NOYER, BOIS)
            m.couronne(x1, 0.708, 0.073, 0.031, 0.801, BRONZE, LAITON, 8)
        m.bloc((0, 0.441, 0.08), (1.99, 0.366, 0.547), CHENE, BOIS)
        b.d.appuis.bloc((0, 1.492, 0), (2.439, 2.981, 0.938), CENDRE)
    # Tringle au-dessus du passage jusqu'aux deux marteaux.
    m.poutre(b.coord(0, 18.733, -0.185), b.coord(3.309, 18.733, 0), 0.074, BRONZE, LAITON)
    with m.repere(*b.coord(0, 18.735, -0.163), b.a):
        m.disque(0, 0, 0, 0.201, CHENE, BOIS, 15, 0.168)
    for j in range(2):

        def marteau(m):
            m.bloc((0, -0.446, 0), (0.068, 0.935, 0.081), NOYER, BOIS)
            m.boule((0, -0.883, 0), (0.119, 0.141, 0.129), BRONZE, LAITON, 11, 7)
            m.disque(0, 0, 0.02, 0.114, OR, LAITON, 12, 0.163)

        u = (2 * j - 1) * 0.519
        b.d.mouvement("Marteau" + str(j), b.coord(2.612, 18.656, u), a, ((3, 4)[j], 0.257, j * pi, "z"), marteau)
    b.d.vue("carillon", b.coord(1.122, y + 1.67, -0.729), b.coord(3.134, 17.625, 0.119), 69)


def dimensions(b, n, angle, r, base):
    return (b.x + sin(angle) * r, b.ys[n] + base, b.z + cos(angle) * r), pi - angle


def poser(b, n, angle, r, nom, taille, f, *args, base=0.0, **kw):
    d = b.d
    q, a = dimensions(b, n, angle, r, base)
    d.serie(nom, q, a, f, *args, **kw)
    if taille:
        w, h, l = taille
        with d.appuis.repere(*q, a):
            d.appuis.bloc((0, 0.5 * h, 0), (w, h, l), CENDRE)
        # Tracer l'emprise par travées pour conserver son biais sur le plan.
        k = 4 if w > 1.3 and abs(sin(a) * cos(a)) > 0.161 else 1
        for j in range(k):
            dx = ((j + 0.5) / k - 0.5) * w
            u, v = abs(cos(a)), abs(sin(a))
            d.plan["murs"].append(
                [q[0] + dx * cos(a), q[2] + dx * sin(a), u * w / k + v * l, v * w / k + u * l, q[1], h]
            )
    return q, a


def pile(m, k, ton):
    if not k:
        for i in range(3):
            with m.repere(0.617 * (i - 1), 0, 0.072 * cos(i), 0.59 * i):
                sac(m, 0.779 + 0.071 * i, 0.266, (AVOINE, LINGE, "af7957")[i], ouvert=i == 1)
        with m.repere(0, 0.837, 0.013, -0.6):
            gerbe(m)
    elif k == 1:
        for i in range(3):
            with m.repere(0.606 * (i - 1), 0, 0.092 * cos(i), 0.071 * i):
                futaille(m, 0.805 + 0.079 * sin(i * 1.561), 0.284, bois=PIN if i != 1 else NOYER)
                if i == 1:
                    with m.repere(0, 0.892, 0):
                        paniere(m)
                else:
                    vase(m, 0, 0.806 + 0.079 * sin(i * 1.561), 0.033, 0.314, ton, anse=True)
    else:
        for k in (-1, 1):
            with m.repere(k * 0.447, 0.006, 0.064 * k, 0.085 * k):
                caissette(m, 0.863, 0.573, 0.739)
                with m.repere(0, 0.589, 0.006, 0.106 * k):
                    ramette(m, 0.646, 0.483, 12, ton)
                if k == 1:
                    with m.repere(0.063, 0.917, 0.029, -0.893):
                        pliage(m, ROSE)
                else:
                    with m.repere(0, 0.829, 0, -0.17):
                        ramette(m, 0.617, 0.453, 12, ROSE)


def etabli(m, ton):
    paillasse(m, 0, 0, 0, ton)
    with m.repere(-0.191, 0.841, 0.012):
        lutrin(m)
    bouquet(m, 0.431, 0.843, -0.047, 0.36, teinte=ton)


def grenier(m, ton):
    # Trémie chargée sur deux essieux et son volant de dosage.
    for k in (-1, 1):
        m.bloc((k * 0.548, 0.801, 0), (0.15, 1.602, 0.201), NOYER, BOIS)
        m.bloc((k * 0.548, 0.071, 0), (0.212, 0.142, 0.818), CHENE, BOIS)
        m.bloc((k * 0.548, 1.431, 0), (0.211, 0.126, 0.229), BRONZE, LAITON)
    ouverture(m, 0.551, 1.623, 0.147, 0.604, ton)
    m.couronne(0, 1.522, 0, 0.524, 0.033, "d9a24b", GRÈS, 12)
    m.bloc((0, 0.557, 0.093), (0.361, 0.112, 0.607), PIN, BOIS)
    m.disque(0, 0.551, 0.434, 0.091, OR, LAITON, 17, 0.156)
    for i in range(5):
        t = tau * i / 5
        m.poutre((0, 0.551, 0.473), (0.232 * sin(t), 0.551 + 0.232 * cos(t), 0.473), 0.045, BRONZE, LAITON)
    cercle(m, (0, 0.551, 0.473), 0.232, 0.026, BRONZE, LAITON, 21)
    with m.repere(0, 0.011, 0.061):
        panier(m, 0.311, 0.284, anse=False, charge="")


def bourg_en_chene(m, k):
    # Marqueterie et moulins miniatures dans la loge du mécanicien.
    marqueterie(m, 1.756, 1.022, ("416e83", "965f44", "56757e")[k], "efd09a", "65894a", "284b40", clocher=False)
    for i in range(3):
        with m.repere((i - 1) * 0.349 + 0.119, -0.216, 0.196):
            h = 0.249 + 0.064 * (i % 2)
            m.fut((0, 0, 0), (0, h, 0), 0.087, 0.049, CENDRE, GRÈS, 14)
            m.fut((0, h, 0), (0, h + 0.113, 0), 0.086, 0.0, ROUILLE, BOIS, 14)
            for l in range(4):
                t = l * pi / 2 + 0.726 * i
                m.poutre((0, h * 0.847, 0.08), (0.127 * sin(t), h * 0.847 + 0.127 * cos(t), 0.081), 0.021, LINGE)
            cheville(m, (0, h * 0.847, 0.097), OR, 0.022)


def levage(m, k, ton):
    """Machine de levage avec palan, cordage enroulé et sa charge sanglée."""
    for v in (-1, 1):
        m.bloc((v * 0.762, 1.704, 0), (0.163, 3.407, 0.176), NOYER, BOIS)
        m.bloc((v * 0.762, 0.114, 0), (0.227, 0.227, 1.068), CHENE, BOIS)
        m.poutre((v * 0.762, 2.597, 0), (v * 0.214, 3.264, 0), 0.165, CHENE)
        for t in (2.441, 3.237):
            m.bloc((v * 0.762, t, 0), (0.227, 0.139, 0.235), BRONZE, LAITON)
        for s in (-1, 1):
            m.poutre((v * 0.762, 0.217, s * 0.434), (v * 0.762, 0.73, 0), 0.121, CHENE)
    m.taille_douce((0, 3.342, 0), (1.892, 0.203, 0.248), CHENE, BOIS, coupe=0.041)
    with m.repere(y=1.583):
        palan(m, 1.673, ton)
    with m.repere(y=0.277):
        m.taille_douce((0, 0.042, 0), (1.177, 0.093, 0.847), NOYER, BOIS, coupe=0.032)
        if k == 1:
            with m.repere(y=0.09):
                futaille(m, 0.883, 0.317)
        elif k == 2:
            with m.repere(y=0.091):
                caissette(m, 0.94, 0.642, 0.743)
                with m.repere(y=0.652):
                    ramette(m, 0.611, 0.545, 11, ton)
        else:
            for i in (-1, 1):
                with m.repere(0.267 * i, 0.092, 0, 0.261 * i):
                    sac(m, 0.737, 0.252, AVOINE)
    for v in (-1, 1):
        for k in (-1, 1):
            m.fut((0, 1.52, 0), (0.571 * k, 0.327, 0.403 * v), 0.014, 0.028, CHAINE, ÉTOFFE, 8)
            m.bloc((0.558 * k, 0.343, 0.412 * v), (0.061, 0.119, 0.039), BRONZE, LAITON)


def cornes(m, ton):
    """Poulie à gorge, réserve de câble et levier de frein."""
    for u in (-1, 1):
        m.bloc((0.541 * u, 0.521, 0), (0.151, 1.053, 0.221), CHENE, BOIS)
        m.bloc((0.541 * u, 0.092, 0), (0.221, 0.182, 0.716), NOYER, BOIS)
        m.bloc((0.541 * u, 0.915, 0), (0.201, 0.146, 0.271), BRONZE, LAITON)
    with m.repere(y=0.863, a=pi * 0.5):
        m.disque(0, 0, 0, 0.171, NOYER, BOIS, 24, 1.497)
        for v in (-1, 1):
            m.disque(0, 0, 0.372 * v, 0.37, ton, ÉMAIL, 26, 0.094)
            cercle(m, (0, 0, 0.426 * v), 0.318, 0.023, OR, LAITON, 28)
            for i in range(7):
                t = i * tau / 7
                m.disque(0.251 * sin(t), 0.251 * cos(t), v * 0.426, 0.031, OR, LAITON, 8, 0.021)
        pts = [(0.233 * sin(t * 0.247), 0.233 * cos(t * 0.247), (t / 268 - 0.5) * 0.587) for t in range(269)]
        m.courbe(pts, 0.028, CHAINE, ÉTOFFE, 6)
        m.poutre((0, 0, 0.737), (0.311, 0.216, 0.737), 0.076, BRONZE, LAITON)
        m.disque(0.311, 0.216, 0.885, 0.061, CHENE, BOIS, 13, 0.291)


def equiper(b):
    s, ton, d, k = b.s, b.couleur, b.d, b.k
    g = Random(31129 + k)

    # Les rangements sous la volée sont ajustés à la hauteur du limon.
    def poste(n, deg, rayon, nom, w, h, prof, f, *args, start=0.0):
        return poser(b, n, deg * pi / 180, rayon * s, nom, (w, h, prof) if w else (), f, *args, base=start)

    poste(0, 228, 4.496, "Recolte", 1.779, 1.1, 0.763, pile, k, ton)
    if not k:
        poste(0, -51, 4.969, "Paniers", 1.936, 2.272, 0.668, etagere, k, ton)
        poste(0, 3, 5.069, "PetitsPains", 1.237, 1.084, 0.689, table_tri, k, ton)
        poste(0, -16, 5.049, "Sacs", 1.746, 1.002, 0.717, pile, k, ton)
        poste(0, -82, 4.984, "Reception", 1.292, 1.309, 0.664, etabli, ton)
        poste(0, 73, 4.863, "Reserve", 1.65, 1.054, 0.729, pile, k, ton)
    else:
        poste(0, -52 if k == 2 else -76, 4.918, "Paniers", 1.924, 2.273, 0.668, etagere, k, ton)
        poste(0, -28, 5.04, "Tri", 1.278, 1.088, 0.681, table_tri, k, ton)
        poste(0, 36 if k == 2 else 43, 5.018, "Stock", 1.778, 1.209, 0.803, pile, k, ton)
        if k == 2:
            poste(0, -89, 4.887, "Feuillets", 2.189, 2.208, 0.338, etuve, ton)
            poste(0, 69, 4.947, "Reception", 1.241, 1.161, 0.668, etabli, ton)
        else:
            poste(0, -47, 4.826, "Reservation", 1.759, 1.187, 0.729, pile, k, ton)
            poste(0, 76, 4.921, "Reception", 1.261, 1.132, 0.681, etabli, ton)
    # Identité lisible dès la première volée. Panneau de marqueterie sous un linteau, deux tapisseries.
    poste(
        0,
        -34 if k == 1 else (-83 if k == 0 else 70),
        5.231,
        "BoisGrave",
        0,
        0,
        0,
        bourg_en_chene,
        k,
        start=1.992 if k != 2 else 2.194,
    )
    angle = -84 if k == 1 else -53
    for v in (angle - 12, angle + 13):
        poste(0, v, 5.344, "Etoffe", 0, 0, 0, tenture, 0.776, 1.442, ton, start=2.144 * s)
    poste(0, 78 if k == 1 else (-28 if k == 2 else 77), 5.309, "Ecusson", 0, 0, 0, emblème, k, start=2.327 * s)
    # Paliers des meules, des cordages et du monte-charge.
    if not k:
        poste(1, 182, 2.849, "Ble", 1.882, 1.177, 0.689, pile, k, ton)
        poste(1, 1, 2.518, "Calibre", 1.221, 1.638, 1.166, grenier, ton)
        b.vue("ble", -2.214, -0.569, 1, (-0.362, b.ys[1] + 1.063, -2.899), 65)
    else:
        poste(1, 181, 2.344, "Presse", 1.784, 2.437, 1.104, presse, ton, k == 1)
        if k == 1:
            poste(1, 0, 2.269, "Quarts", 1.792, 1.132, 0.713, pile, k, ton)
        else:
            poste(1, 1, 2.344, "Claies", 2.198, 2.284, 0.572, etuve, ton)
        b.vue("presse", -1.642, -0.487, 1, (0, b.ys[1] + 1.316, -2.297 * s), 66)
    for n, theta in ((1, pi), (3, 0)):
        # De larges suspentes au-dessus des meules et en dessous des sablières.
        m = d.lot("Assemblages")
        h = b.ys[n + 1] - 0.373
        with m.repere(b.x, h, b.z, theta):
            for i in range(6):
                a = tau * i / 6
                r = b.rs[n + 1] - (1.884 if cos(theta + a) > 0.23 else 0.044)
                with m.repere(a=a):
                    m.bloc((0, -0.061, 0.511 + r * 0.415), (0.204, 0.143, r - 0.692), NOYER, BOIS)
                    m.poutre((0, -0.071, r * 0.472), (0, -0.684, r), 0.109, PIN)
                    for w in (0.311 * r, 0.591 * r, r * 0.773):
                        m.bloc((0, -0.118, w), (0.226, 0.104, 0.121), BRONZE, LAITON)
                        cheville(m, (0, -0.181, w))
    # La trémie du second palier regarde le sud et la porte de galerie reste à l'est.
    poste(2, -88, 3.937, "Treuil", 1.879, 1.226, 0.712, cornes, ton)
    if k == 2:
        poste(2, 7, 1.983, "Grues", 1.742, 1.124, 0.746, pile, k, ton)
        for i in range(16):
            t = tau * i / 16
            u, v = (1.056 + 0.132 * sin(i)) * sin(t), (1.181 + 0.127 * cos(i)) * cos(t)
            q = (b.x + u, b.ys[2] + g.uniform(1.973, 2.073), b.z + v)
            m = d.lot("Plis")
            m.fut(q, (q[0], b.ys[3] - 0.199, q[2]), 0.004, 0.005, CHAINE, ÉTOFFE, 5)
            d.serie("Vol" + str(i % 3), q, -t, pliage, (LINGE, ROSE, BLEU)[i % 3])
    else:
        poste(2, 4, 1.963, "Accompagnement", 1.251, 1.088, 0.737, table_tri, k, ton)
    poste(2, 182, 1.814, "Coffre", 1.201, 0.641, 0.716, caissette)
    poste(3, 180, 1.539, "Palan", 1.723, 3.477, 1.026, levage, k, ton)
    b.vue("treuil", -1.621, -0.124, 3, (0, b.ys[3] + 1.719, -1.554 * s), 66)
    if k == 2:
        poste(3, 2, 1.631, "Claies", 2.198, 2.288, 0.521, etuve, ton)
    elif k == 1:
        poste(3, -1, 1.734, "Alcuza", 1.873, 2.233, 0.636, etagere, k, ton)
    else:
        poste(3, 1, 1.747, "Sacs", 1.842, 1.218, 0.732, pile, k, ton)
    if k == 0:
        campanile(b)
    else:
        poste(4, 180, 3.27, "Etabli", 1.288, 1.171, 0.703, etabli, ton)
        poste(4, -131, 3.182, "Devidoir", 1.864, 1.212, 0.764, cornes, ton)
        poste(4, 135, 3.168, "Cordages", 1.199, 0.654, 0.751, caissette)
    # Un point de contrôle supplémentaire sur les objets que l'on peut approcher.
    b.vue("reserve", -2.493, 1.012, 0, (-4.627, 1.344, 1.802), 68)
    b.vue("pignon", 0.994, -1.317, 4, (-1.791, b.ys[4] + 1.666, -1.172), 69)
