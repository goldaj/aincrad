"""Horloger des rues du 001. La maison du cadran est distincte de la tour de la place."""

from math import pi, cos, sin, tau
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, FER
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, pietement, coffre, carpette, parchemin
from orfevrerie_logis import motif_boiserie, carreaux, astre
from hotellerie import comptoir, lutrin, installer, tabouret
from chambres_auberge import armillaire, poste
from interieur_occasion import rayonnage, pendule, veilleuse
from plantes_logis import pot
from sellerie import alenes
from rouages import IRIS, MINUIT, cadrature, roue, ECUME, aiguilles
from gnomon import tellurium, cadran_haut
from profils import tour, cercle


def montre(m, r, teinte, chaine=False):
    m.disque(0, 0, 0, r, BRONZE, LAITON, 23, r * 0.221)
    m.disque(0, 0, r * 0.101, r * 0.878, teinte, ÉMAIL, 23, r * 0.082)
    cercle(m, (0, 0, r * 0.109), r * 0.934, 0.067 * r, OR, n=23)
    for i in range(12):
        t = tau * i / 12
        m.disque(0.746 * r * sin(t), 0.746 * r * cos(t), r * 0.141, 0.041 * r, ECUME, LAITON, 4, r * 0.062)
    for x, y in ((-0.454, 0.374), (0.641, 0.369)):
        m.poutre((0, 0, r * 0.177), (x * r, y * r, r * 0.177), r * 0.063, OR, LAITON)
    if chaine:
        cercle(m, (0, r * 1.126, 0), r * 0.164, 0.023 * r, OR, n=11)
        m.bloc((0, r * 1.046, 0), (r * 0.14, r * 0.19, r * 0.143), BRONZE, LAITON)


def bourse(m, ton):
    m.taille_douce((0, 0.086, 0.0), (0.828, 0.153, 0.456), NOYER, BOIS)
    m.taille_douce((0, 0.166, 0.0), (0.823, 0.034, 0.443), BRONZE, LAITON)
    m.taille_douce((0, 0.326, -0.147), (0.768, 0.399, 0.087), ton, ÉTOFFE)
    for k in range(3):
        x = (k - 1) * 0.233
        with m.repere(x, 0.307, 0.001):
            montre(m, 0.092, MINUIT if k % 2 else IRIS, True)
        m.fut((x, 0.414, -0.139), (x, 0.414, 0.021), 0.008, 0.009, OR, LAITON, 7)
        m.boule((x, 0.412, 0.028), (0.014, 0.014, 0.014), OR, LAITON, 8, 4)


def longue_vue(m):
    """Trépied en noyer, tubes emboîtés pointant vers la fenêtre nord."""
    for i in range(3):
        t = tau * i / 3
        base = (0.644 * sin(t), 0.047, 0.644 * cos(t))
        m.poutre(base, (0, 1.399, 0), 0.074, CHENE, BOIS)
        m.boule(base, (0.087, 0.052, 0.086), BRONZE, LAITON, 10, 5)
    tour(
        m,
        (0, 1.229, 0),
        [(0, 0.049), (0.067, 0.098), (0.089, 0.164), (0.138, 0.186), (0.217, 0.116), (0.341, 0.084)],
        BRONZE,
        LAITON,
        16,
    )
    for k in (-1, 1):
        m.poutre((0, 1.411, 0.011), (k * 0.143, 1.696, 0), 0.058, NOYER)
        m.disque(k * 0.148, 1.688, 0, 0.063, OR, LAITON, 11, 0.071)

    def p(i):
        return (0, 1.681 - 0.231 * i, i)

    for a, b, r, t in [
        (-0.868, -0.129, 0.128, BRONZE),
        (-0.147, 0.324, 0.113, NOYER),
        (0.306, 0.641, 0.084, OR),
        (0.627, 0.781, 0.056, MINUIT),
    ]:
        m.fut(p(a), p(b), r, r, t, BOIS if t == NOYER else LAITON, 20)
        for k in (a, b - 0.032):
            m.fut(p(k), p(k + 0.032), r + 0.019, r + 0.019, OR, LAITON, 22)
    m.fut(p(-0.899), p(-0.877), 0.103, 0.103, "72a0ac", ÉMAIL, 20)


def construire(cle):
    def baie(b, j, i, n, typ):
        if not b and j == 1 and i == 1:
            return None
        if b and j == 2 and i == 1:
            return None
        return typ

    boutique = Metier(
        cle,
        (4.987, -3.381, -9.788, 1.731),
        jour=(-3.517, 3.517, -7.47, -0.161),
        tons=("c09f69", "a98d71"),
        couleur=IRIS,
        teinte=MINUIT,
        hublot=baie,
    )
    d, h = boutique.d, boutique.h
    d.plan["accueil"] = 1.236
    m = d.lot("Regleurs", "Atelier")
    cadran_haut(d, -6.836)
    tellurium(d, 0, 0, -4.892)
    d.serie("Marqueterie", (0, 0.007, -4.892), 0, carreaux, 2.171, IRIS)
    with m.repere(0, h + 0.058, -0.428, pi):
        motif_boiserie(m, 3.654, 2.761, fond=MINUIT, embleme=False)
        with m.repere(0, 1.37, 0.092):
            astre(m, 1.113, OR, n=14, e=0.083)
            for k in (-1, 1):
                with m.repere(k * 1.336, 0, 0.056):
                    montre(m, 0.279, IRIS)
    for s in (-1, 1):
        for z in (-3.729, -7.932):
            boutique.lanterne(s * 6.811, z, ton="ffcb85", force=2.134)
        for z in (-2.96, -6.811):
            boutique.lanterne(s * 6.317, z, 1, ton="bff4ef" if s == 1 else "ffa963", force=2.419)
        boutique.bras(s * 2.166, 2.453, -0.462, pi, ton="ffdfae")
    d.repere("Sphère solaire", 0, -2.419)
    d.repere("Pendules", 7.126, -3.62)
    d.repere("Montres", -5.946, -3.763)
    # Présentation latérale. La marche devant le cadran reste libre à gauche et à droite.
    for i, x in enumerate((5.159, 6.551, 8.011, 9.418)):
        pendule(d, x, -1.088, i, a=pi + 0.083 * sin(3.1 * i))
    for j in range(3):
        x = 6.028 + j * 1.538
        boutique.socle(x, -5.993, 0.815, 1.026, IRIS)
        d.serie("Boitiers" + str(j), (x, 0.819, -5.931), -0.221 + j * 0.146, bourse, (IRIS, "733324", MINUIT)[j])
    with m.repere(9.941, 1.74, -8.403, pi / 2):
        cadrature(m, 0.849, fond="7b3033")
    aiguilles(d, "PenduleDroite", (9.941, 1.74, -8.403), pi / 2, 0.849)
    pot(d, 9.134, -9.993, choix=0)
    veilleuse(d, 7.618, -9.951, 2)
    with place(d, m, -7.427, -5.602, 0, 4.432, 1.093, 1.143):
        comptoir(m, 4.437, teinte=MINUIT, caissons=4)
        with m.repere(y=1.131):
            for i in range(3):
                with m.repere(-1.689 + i * 0.979, 0.0, 0.096 - i * 0.037, 0.063 * i):
                    bourse(m, (IRIS, "733324", MINUIT)[i])
            with m.repere(1.379, 0, 0.0):
                lutrin(m)
    carpette(m, -7.446, 0.002, -3.463, 4.463, 2.149, "235656", "d9a95c")
    for j, x in enumerate((-8.812, -6.373, -3.973)):
        d.serie(
            "Gousset" + str(j), (x, 2.017, -0.461), pi, cadrature, 0.769, fond=("376358", "70262a", "385269")[j]
        )
        aiguilles(d, "Lunettes", (x, 2.017, -0.461), pi, 0.769)
    rayonnage(d, 3, -8.622, -10.217)
    rayonnage(d, 1, -6.331, -10.17)
    pot(d, -9.275, -1.59, choix=3)
    d.vue("soleil", (0.127, 1.67, -1.206), (0, 3.151, -6.239), 71)
    d.vue("sphere", (2.331, 1.67, -3.318), (-0.16, 1.673, -4.519), 55)
    d.vue("loge", (-2.056, 1.67, -2.451), (-7.448, 1.84, -5.383), 62)
    d.vue("montres", (-7.931, 1.67, -4.417), (-8.196, 1.406, -5.549), 43)
    d.vue("pendules", (4.392, 1.67, -4.186), (7.329, 1.441, -1.188), 56)
    d.vue("retourRue", (0.061, 1.67, -2.648), (0.016, 3.195, -0.159), 71)
    haut(boutique)
    return d


def haut(b):
    h, d = b.h, b.d
    m = d.lot("Observatoire", "Atelier")
    d.repere("Verres de visée", -6.376, -5.891, h)
    d.repere("Atelier des montres", 5.832, -4.191, h)
    installer(d, "Sphere", (-8.434, h, -2.936), -0.24, (1.332, 2.247, 1.354), armillaire)
    installer(d, "Lunette", (-5.41, h, -1.873), pi - 0.17, (1.482, 2.131, 1.607), longue_vue)
    with place(d, m, -9.381, -6.502, h, 2.396, 1.009, 1.293, -pi / 2):
        poste(m, cartes=True)
    carpette(m, -6.026, h + 0.009, -5.664, 3.644, 4.761, MINUIT, "e5c27b")
    rayonnage(d, 0, -6.391, -10.389, y=h)
    m.bloc((-6.321, h + 1.543, -0.323), (2.358, 0.133, 0.234), NOYER, BOIS)
    for j in range(2):
        with m.repere(-7.02 + j * 1.41, h + 1.543, -0.423, pi):
            roue(m, 0.591, 26, OR if j else BRONZE)
    b.lanterne(0.113, -9.288, 1)
    with m.repere(-2.748, h + 1.319, b.f + 0.341):
        motif_boiserie(m, 0.877, 0.983, fond=IRIS)
    with place(d, m, 7.987, -6.352, h, 1.416, 4.16, 1.233, 0):
        with m.repere(a=pi * 0.5):
            pietement(m, 4.164, 1.42, 0.873, NOYER)
            with m.repere(y=0.877):
                m.bloc((0, 0.009, 0), (3.948, 0.019, 1.277), IRIS, ÉTOFFE)
                for k in range(4):
                    u = -1.639 + 0.673 * k
                    with m.repere(u, 0.022, -0.247):
                        if k == 1:
                            alenes(m)
                        elif k == 3:
                            bourse(m, MINUIT)
                        else:
                            coffre(m, 0.603, 0.417, 0.419, teinte=CHENE)
                    with m.repere(u, 0.245, 0.291):
                        m.bloc((0, -0.141, -0.048), (0.239, 0.175, 0.138), NOYER, BOIS)
                        montre(m, 0.093 + 0.012 * k, MINUIT)
                parchemin(m, 1.413, 0.022, 0.184, 0.546, 0.343)
                for i in range(8):
                    x = 0.97 + 0.104 * i
                    m.fut(
                        (x, 0.057, -0.584),
                        (x, 0.057, -0.207),
                        0.013,
                        0.018,
                        BRONZE if i % 2 else "788484",
                        LAITON if i % 2 else FER,
                        7,
                    )
    installer(d, "Tabouret", (6.593, h, -5.818), 0.167, (0.514, 0.789, 0.514), tabouret)
    rayonnage(d, 1, 5.832, -10.226, y=h)
    pot(d, 8.946, -1.883, y=h, choix=1)
    veilleuse(d, 9.449, -9.677, 0, h)
    d.vue("lunette", (-6.627, h + 1.67, -5.482), (-5.386, h + 1.36, -1.842), 56)
    d.vue("anneaux", (-4.033, h + 1.67, -4.46), (-0.386, 2.076, -4.861), 58)
    d.vue("heures", (-4.473, h + 1.67, -3.631), (0.216, 4.434, -6.747), 58)
    d.vue("regleurs", (4.831, h + 1.67, -7.588), (7.925, h + 1.032, -6.289), 59)
    d.vue("aiguilles", (6.719, h + 1.67, -7.11), (7.991, h + 0.951, -7.187), 54)
    d.vue("revers", (-3.713, h + 1.67, -8.174), (0, h + 1.03, -6.747), 63)
