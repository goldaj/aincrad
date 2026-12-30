"""Objets réellement posés sur les seuils choisis. Le centre de chaque porte reste dégagé."""

from maillage import BOIS, LAITON, ÉTOFFE, ÉMAIL, PATE, FRUIT
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, pietement, vase, parchemin
from objets_logis import futaille, panier, caissette, sac
from brocante import pile, coffre_tapis, aiguiere
from rouages import cadrature, roue
from rue_commerces import jarre
from profils import tour, cercle


def socle(m, appuis, x, z, ton, haut):
    for v, h, w, t, mat in (
        (0.091, 0.173, 0.763, NOYER, BOIS),
        (0.443, 0.594, 0.66, ton, BOIS),
        (0.734, 0.073, 0.702, BRONZE, LAITON),
        (0.817, 0.117, 0.791, CHENE, BOIS),
    ):
        m.taille_douce((x, v, z), (w, h, w), t, mat, coupe=0.088)
    for k in (-1, 1):
        m.disque(x + k * 0.195, 0.381, z + 0.342, 0.043, OR, LAITON, 4, 0.026)
    appuis.bloc((x, haut * 0.5, z), (0.778, haut, 0.778), NOYER, BOIS)


def horloger(m, appuis):
    for s in (-1, 1):
        x = s * 2.013
        socle(m, appuis, x, 1.187, "2f6663", 1.643)
        with m.repere(x, 1.268, 1.198, 0.176 * s):
            for k in (-1, 1):
                m.poutre((k * 0.321, -0.396, -0.169), (0, 0, -0.071), 0.054, NOYER)
            if s == -1:
                roue(m, 0.364, 24)
            else:
                cadrature(m, 0.321, fond="356569")
                for a, b in ((-0.173, 0.06), (0.212, 0.122)):
                    m.poutre((0, 0, 0.056), (a, b, 0.056), 0.018, OR, LAITON)
    jarre(m, appuis, 7.212, 0.936, "537370", ("e9be87", "fdc661", "ffebc1"))


def boulanger(m, appuis):
    with m.repere(-2.908, 0, 1.161, -0.206):
        pietement(m, 2.025, 0.826, 0.819)
        m.bloc((0.0, 0.834, 0.0), (1.682, 0.024, 0.902), "f0d7b4", ÉTOFFE)
        for k in (-1, 1):
            m.bloc((k * 0.672, 0.852, 0), (0.049, 0.021, 0.891), "ad3d28", ÉTOFFE)
            m.bloc((k * 0.672, 0.761, 0.451), (0.05, 0.186, 0.018), "ad3d28", ÉTOFFE)
        for i in range(3):
            for j in range(2):
                v = (i - 1) * 0.517
                y = 0.949
                z = (j - 0.5) * 0.381
                m.boule((v, y, z), (0.214, 0.121, 0.137), "c57835" if j else "e5a056", PATE, 12, 6)
                for k in range(-1, 2):
                    m.courbe(
                        [
                            (v + k * 0.077 - 0.01, y + 0.092, z - 0.05),
                            (v + k * 0.077, y + 0.124 - 0.009 * abs(k), z - 0.01),
                            (v + k * 0.077 + 0.03, y + 0.097, z + 0.041),
                        ],
                        0.012,
                        "f4c578",
                        PATE,
                        5,
                    )
    appuis.bloc((-2.908, 0.523, 1.161), (2.123, 1.059, 1.205), CHENE, BOIS)
    with m.repere(2.214, 0.0, 1.245):
        sac(m, 0.859, 0.334, "c4a471", ouvert=True)
    appuis.bloc((2.214, 0.426, 1.245), (0.651, 0.853, 0.651), CHENE, BOIS)
    jarre(m, appuis, -6.47, 1.133, "995236", ("ffd781", "fff9c1", "e7854d"))


def drapier(m, appuis):
    with m.repere(2.704, 0.0, 1.32, 0.161):
        coffre_tapis(m, 2)
    appuis.bloc((2.704, 0.907, 1.32), (1.685, 1.824, 1.042), CHENE, BOIS)
    jarre(m, appuis, -2.16, 1.214, "783753", ("edbbcc", "f599a3", "e05e89"))


def potier(m, appuis):
    for k in (-1, 1):
        x = 2.125 * k
        socle(m, appuis, x, 1.124, "814229", 1.719)
        with m.repere(x, 0.877, 1.131, 0.176 * k):
            aiguiere(m, 0.864, "447990" if k < 0 else "b45b32", 0)
        with m.repere(3.017 * k, 0.023, 1.262):
            vase(m, 0, 0, 0, 0.743, "6a734e", anse=True)
        appuis.bloc((3.017 * k, 0.412, 1.262), (0.529, 0.79, 0.508), CHENE, BOIS)


def libraire(m, appuis):
    with m.repere(-2.138, 0.0, 1.132, -0.306):
        caissette(m, 1.128, 0.748, 0.738, teinte=NOYER)
        with m.repere(0.203, 0.759, -0.077):
            pile(m, 4)
        with m.repere(-0.297, 0.759, 0.104):
            pile(m, 2, 1)
    appuis.bloc((-2.138, 0.547, 1.132), (1.227, 1.128, 0.971), NOYER, BOIS)
    with m.repere(1.954, 0, 1.136, 0.302):
        pietement(m, 0.997, 0.673, 0.913, CHENE)
        parchemin(m, 0, 0.922, 0, 0.536, 0.381, enluminure=True)
    appuis.bloc((1.954, 0.488, 1.136), (1.123, 0.974, 0.871), NOYER, BOIS)


def primeur(m, appuis):
    for k in (-1, 1):
        x = k * 1.791
        with m.repere(x, 0.0, 1.133, 0.096 * k):
            caissette(m, 0.936, 0.637, 0.817)
            with m.repere(y=0.639):
                panier(m, 0.287, 0.362)
        appuis.bloc((x, 0.531, 1.133), (0.984, 1.076, 0.897), CHENE, BOIS)
    with m.repere(3.09, 0.0, 1.093):
        futaille(m, 0.597, 0.423)
        for i in range(-1, 2):
            for j in range(-1, 2):
                m.boule((i * 0.167, 0.687, 0.164 * j), (0.084, 0.093, 0.081), "f0ae39", FRUIT, 8, 4)
    appuis.bloc((3.09, 0.381, 1.093), (0.823, 0.768, 0.839), CHENE, BOIS)


def cuivres(m, appuis):
    for k in (-1, 1):
        x = k * 2.118
        socle(m, appuis, x, 1.24, "364752", 1.643)
        with m.repere(x, 0.877, 1.24, 0.106 * k):
            aiguiere(m, 0.76, "b15a34" if k == -1 else "cf8552", 1)


def epices(m, appuis):
    for k in (-1, 1):
        x = k * 2.146
        with m.repere(x, 0, 1.327):
            futaille(m, 0.769, 0.436, cercles=BRONZE)
            for i in range(3):
                u = (i - 1) * 0.227
                v = 0.771
                t = ("b26528", "b33425", "d1991f")[i]
                tour(
                    m,
                    (u, v, 0),
                    [(0, 0.067), (0.104, 0.113), (0.174, 0.112), (0.163, 0.088)],
                    "5f5944",
                    ÉMAIL,
                    12,
                )
                cercle(m, (u, v + 0.177, 0), 0.104, 0.011, OR, n=14, frontal=False)
                m.boule((u, v + 0.154, 0), (0.097, 0.109, 0.097), t, ÉTOFFE, 10, 5)
        appuis.bloc((x, 0.529, 1.327), (0.863, 1.059, 0.863), CHENE, BOIS)
