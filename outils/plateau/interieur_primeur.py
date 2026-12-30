"""Des cagettes sous la treille aux conserves du grenier. Les fruits restent identifiables à une brassée."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, ÉTOFFE, FRUIT
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, pietement, bouquet, vase, tenture, marqueterie
from brocante import balance
from ceramiques import tablette, coupe
from hotellerie import comptoir, installer
from plantes_logis import pot
from objets_logis import panier, caissette, futaille, linge
from profils import tour, cercle
from fruiterie import cageot, produit, treille, pressoir, pepins, VARIETES

CITRON = "dfb44c"
LAURIER = "346447"
VIGNE = "7b3b52"


def recolte(d, n, x, y, z, a=0.0):
    d.serie("Cagette" + str(n), (x, y, z), a, cageot, n)


def grappes(d, b):
    m = d.lot("Treille", "Commerce")
    x, z = 0.0, -6.144
    d.repere("Corbeilles sous la treille", 0, -3.49)
    d.repere("Les six récoltes", -3.883, -4.923)
    d.repere("Pesée", 3.418, -5.747)
    with m.repere(x, 0, z):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 1.321),
                (0.131, 1.283),
                (0.171, 1.173),
                (0.729, 1.076),
                (0.76, 1.316),
                (0.853, 1.332),
                (0.892, 1.255),
            ],
            LAURIER,
            BOIS,
            24,
            boucher=True,
        )
        for y, r, t in ((0.14, 1.271, OR), (0.756, 1.303, CHENE), (0.847, 1.342, BRONZE)):
            cercle(m, (0, y, 0), r, 0.027, t, LAITON, 30, frontal=False)
        for i in range(12):
            with m.repere(a=tau * i / 12):
                m.poutre((0, 0.158, 1.195), (0, 0.741, 1.113), 0.06, NOYER, BOIS)
                m.disque(0.0, 0.446, 1.172, 0.081, OR, LAITON, 4, 0.034)
        m.couronne(0, 1.062, 0, 0.497, 0.353, NOYER, BOIS, 21)
        m.couronne(0, 1.281, 0, 0.56, 0.091, CHENE, BOIS, 21)
        with m.repere(0, 1.32, 0, -0.294):
            panier(m, 0.416, 0.481)
        for j in range(7):
            a = tau * j / 7
            t = j % 6
            with m.repere(0.904 * sin(a), 0.894, 0.904 * cos(a), -a):
                panier(m, 0.243, 0.375, anse=False, charge=None, teinte="d29b56" if j % 2 else "966237", n=13)
                m.couronne(0, 0.162, 0, 0.31, 0.069, "604525", BOIS, 15)
            for i in range(13):
                r = 0.226 if i < 9 else 0.105 if i < 12 else 0.0
                rho = tau * i / (9 if i < 9 else 3)
                f = 0.904 + r * cos(rho)
                px = f * sin(a) + r * sin(rho) * cos(a)
                pz = f * cos(a) - r * sin(rho) * sin(a)
                y = 1.148 if i < 9 else 1.213
                d.serie(
                    "Recolte" + str(t),
                    (x + px, y, z + pz),
                    rho,
                    produit,
                    t,
                    0.083 if t != 5 else 0.112,
                    VARIETES[t][2],
                )
    d.pilier(x, z, 1.319, 1.317, n=21)
    # Quatre treillis passent au-dessus de la circulation sans l’abaisser.
    for i in range(4):
        a = tau * i / 4
        x1, z1 = x - 1.889 * sin(a), z + 1.889 * cos(a)
        d.serie("Treille" + str(i % 2), (x1, 3.126, z1), a, treille, 3.777, i % 2)
        with m.repere(x1, 3.126, z1, a):
            m.couronne(1.889, (b.h - 3.361) * 0.5, 0, 0.026, b.h - 3.294, BRONZE, LAITON, 11)
            m.boule((1.889, -0.036, 0), (0.106, 0.124, 0.103), OR, LAITON, 11, 6)
    b.lanterne(x, z, ton="fff2b0", taille=0.637, force=2.813, r=5.769)
    for k in (-1, 1):
        for j in range(2):
            x1 = 5.143 * k
            z1 = -1.928 - 3.892 * j
            if k > 0 and j == 1:
                continue
            if not j:
                with place(d, m, x1, -1.046, 0.0, 2.833, 1.106, 1.297, pi):
                    pietement(m, 2.842, 1.102, 0.743)
                    for i in range(2):
                        recolte(d, (i + j + 3 * (k > 0)) % 6, x1 + (i - 0.5) * 1.311, 0.752, -1.016, pi)
            else:
                for v in range(2):
                    with place(d, m, -5.324 - v * 0.984, -5.839, 0, 3.941, 0.943, 1.045 + v * 0.367, -pi / 2):
                        pietement(m, 3.941, 0.941, 0.631 + v * 0.367)
                        for i in range(3):
                            recolte(
                                d,
                                i + v * 3,
                                -5.324 - v * 0.984,
                                0.639 + 0.367 * v,
                                -5.84 - (i - 1) * 1.283,
                                -pi / 2,
                            )
    with place(d, m, 5.267, -5.916, 0, 3.946, 1.028, 2.107, pi / 2):
        comptoir(m, 3.942, teinte=LAURIER, caissons=5, haut=0.955)
        with m.repere(y=0.961):
            balance(m)
            with m.repere(x=-1.292):
                panier(m)
            with m.repere(x=1.371):
                coupe(m, 0.337, VIGNE)
    pot(d, 2.647, -1.137, choix=0)
    pot(d, -2.681, -1.262, choix=1)
    pot(d, 6.127, -10.711, choix=0)
    for i in range(3):
        x = -1.514 + 1.349 * i
        installer(
            d, "Cidre", (x, 0.0, -9.484), 0.09 * i, (0.865, 1.167, 0.863), futaille, 1.147, 0.427, cercles=BRONZE
        )
        with m.repere(x, 1.152, -9.484):
            if i == 1:
                bouquet(m, 0.0, 0, 0.0, 0.508, teinte=LAURIER)
            else:
                panier(m, 0.231, 0.327)
    for x, z in (
        (-4.483, -2.617),
        (4.178, -3.312),
        (-4.481, -6.425),
        (4.297, -6.024),
        (2.941, -9.618),
        (-3.592, -9.213),
    ):
        b.lanterne(x, z, ton="ffdf99", force=2.247)
    # Même découpe que la toile de rue. Elle ne barre pas les deux fenêtres du flanc.
    with m.repere(-6.793, 0, -5.859, -pi / 2):
        m.taille_douce((0, 3.151, 0), (4.217, 0.137, 0.144), NOYER, BOIS)
        for k in (-1, 1):
            m.taille_douce((k * 2.081, 1.591, 0), (0.108, 3.172, 0.163), CHENE, BOIS)
            m.poutre((k * 2.018, 2.117, 0.02), (k * 2.018, 2.661, 1.241), 0.073, BRONZE, LAITON)
        for j in range(9):
            c = LAURIER if j % 2 == 0 else "f4e3ba"
            x = (j - 4) * 0.468
            m.poutre((x, 3.158, 0), (x, 2.669, 1.414), 0.044, c, ÉTOFFE, 0.469)
            m.bloc((x, 2.551, 1.417), (0.469, 0.263, 0.049), c, ÉTOFFE)
            m.disque(x, 2.427, 1.418, 0.236, c, ÉTOFFE, 17, 0.046)
            m.disque(x, 2.437, 1.461, 0.053, OR, LAITON, 4, 0.02)
    with m.repere(b.b - 0.317, 2.216, -6.391, pi / 2):
        marqueterie(m, 2.456, 1.297, "82baca", "e4ae55", "7fa23e", "385235")
    for k in (-1, 1):
        with m.repere(5.42 + 1.01 * k, 2.164, b.f + 0.347):
            tenture(m, 0.831, 1.874, LAURIER if k > 0 else VIGNE)
    pot(d, -5.987, -8.892, choix=2)
    d.vue("corbeilles", (0, 1.67, -2.211), (0, 1.836, -6.416), 66)
    d.vue("raisins", (-2.187, 1.67, -3.499), (-0.794, 2.747, -4.184), 56)
    d.vue("pommes", (0.857, 1.67, -4.476), (0.1, 1.147, -5.725), 54)
    d.vue("etal", (-2.658, 1.67, -3.812), (-5.726, 1.227, -5.904), 61)
    d.vue("cagettes", (-4.228, 1.67, -5.276), (-5.69, 1.054, -6.133), 52)
    d.vue("pesee", (3.462, 1.67, -5.193), (5.186, 1.479, -5.731), 49)
    d.vue("verger", (3.118, 1.67, -3.873), (2.907, 1.239, -1.849), 62)


def cuisine(d, b):
    h = b.h
    m = d.lot("Grenier", "Cuisine")
    d.repere("Pressoir", -1.673, -4.366, h)
    d.repere("Confitures", 3.669, -2.947, h)
    d.repere("Réserves", 3.497, -8.291, h)
    x, z = -3.174, -6.838
    with place(d, m, x, z, h, 2.833, 1.799, 2.653):
        pressoir(m)
    d.pilier(x, z + 1.433, 0.346, 0.396, h)
    for i in range(3):
        v = x - 1.278 + i * 1.287
        z1 = -8.932
        installer(d, "Caisse", (v, h, z1), 0.061 * i, (1.237, 0.623, 0.828), caissette)
        recolte(d, (i + 1) % 3, v, h + 0.623, z1, 0.061 * i)
    for i in range(2):
        installer(
            d,
            "Cidre",
            (-5.859, h, -5.511 - 1.119 * i),
            0.729 * i,
            (0.865, 1.167, 0.863),
            futaille,
            1.147,
            0.427,
            cercles=BRONZE,
        )
    installer(
        d,
        "Reserve",
        (3.701, h, -1.207),
        pi,
        (3.353, 2.49, 0.829),
        tablette,
        3.349,
        2.481,
        (0.241, 0.759, 1.29, 1.821, 2.334),
    )
    for j in range(4):
        for i in range(8):
            k = (j * 3 + i // 2) % 4
            d.serie(
                "Gelee" + str(k),
                (3.701 + (i - 3.5) * 0.381, h + (0.241, 0.759, 1.29, 1.821)[j], -1.328),
                pi + 0.193 * sin(i + j),
                pepins,
                k,
            )
    with place(d, m, 3.452, -5.951, h, 3.811, 1.327, 1.561):
        pietement(m, 3.811, 1.321, 0.886)
        with m.repere(y=0.895):
            with m.repere(x=-1.387):
                panier(m, 0.263, 0.403)
            with m.repere(x=0.343):
                coupe(m, 0.397, CITRON)
            for i, k in enumerate((-1, 1)):
                with m.repere(1.314, 0, k * 0.273):
                    pepins(m, i)
            m.taille_douce((-0.429, 0.036, 0), (0.819, 0.069, 1.153), CHENE, BOIS, coupe=0.087)
            for i in range(3):
                with m.repere(-0.567, 0.166, 0.081 + i * 0.179, 0.111):
                    produit(m, 2, 0.099, VARIETES[2][i])
            for i in range(3):
                with m.repere(-0.612 + i * 0.061, 0.076 + i * 0.051, -0.359 + i * 0.069):
                    m.couronne(0, 0.026, 0, 0.117, 0.042, "df901c", FRUIT, 13)
                    m.couronne(0, 0.047, 0, 0.1, 0.016, "ffdb78", FRUIT, 14)
                    for j in range(6):
                        with m.repere(a=tau * j / 6):
                            m.bloc((0, 0.058, 0.06), (0.006, 0.006, 0.094), "fbfaa7", ÉTOFFE)
            m.poutre((-0.187, 0.119, -0.452), (-0.187, 0.119, 0.137), 0.026, BRONZE, LAITON, 0.061)
            m.fut((-0.187, 0.119, 0.075), (-0.187, 0.119, 0.369), 0.046, 0.044, NOYER, BOIS, 10)
    with place(d, m, -3.596, -1.373, h, 4.581, 1.048, 1.671, pi):
        pietement(m, 4.576, 1.048, 0.811, CHENE)
        with m.repere(y=0.826):
            with m.repere(x=-1.623):
                linge(m)
            for i in range(3):
                vase(
                    m,
                    0.755 * i - 0.179,
                    0,
                    -0.061,
                    0.547 + 0.134 * cos(i),
                    (VIGNE, "467c6c", "cc8034")[i],
                    anse=True,
                )
            bouquet(m, -0.831, 0, 0.047, 0.496)
    for x, z in ((-5.826, -10.984), (6.007, -8.451), (-6.19, -3.012)):
        pot(d, x, z, y=h, choix=int(x < 0))
    for i in range(2):
        with m.repere(-1.841 + i * 2.013, h + 1.684, b.f + 0.346):
            tenture(m, 0.819, 1.619, LAURIER if i else VIGNE)
    for x, z in (
        (-4.836, -4.647),
        (-1.033, -6.411),
        (2.341, -2.803),
        (4.014, -6.153),
        (-3.419, -9.769),
        (4.227, -9.1),
    ):
        b.lanterne(x, z, 1, ton="ffdda6", force=2.514)
    d.vue("pressoir", (-1.777, h + 1.67, -3.743), (-3.248, h + 1.204, -6.603), 62)
    d.vue("jus", (-2.569, h + 1.67, -4.691), (-3.131, h + 0.649, -5.729), 51)
    d.vue("bocaux", (2.381, h + 1.67, -3.238), (3.73, h + 1.318, -1.219), 58)
    d.vue("etiquettes", (3.462, h + 1.67, -2.16), (3.879, h + 1.491, -1.377), 48)
    d.vue("confiture", (2.073, h + 1.67, -4.323), (3.463, h + 1.146, -5.977), 56)
    d.vue("cuisine", (-1.724, h + 1.67, -3.656), (-3.696, h + 1.132, -1.06), 52)
    d.vue("caisses", (-0.414, h + 1.67, -8.186), (-3.053, h + 0.91, -8.787), 49)


def construire(cle):
    def baie(b, j, i, n, typ):
        if not b and j == 2:
            return None
        if b and j == 0 and i == 3:
            return None
        if not b and j == 0:
            return "vue"
        return typ

    b = Metier(
        cle,
        (-4.737, 3.604, -11.472, 1.761),
        tons=("f0dfa4", "f8e4ba"),
        couleur=LAURIER,
        hublot=baie,
        socle=0.719,
    )
    d = b.d
    d.plan["accueil"] = 1.73
    grappes(d, b)
    cuisine(d, b)
    return d
