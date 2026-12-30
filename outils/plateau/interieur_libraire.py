"""Librairie des feuilles d’or. Exèdre, galerie des relieurs et table de lecture dans une seule maison."""

from math import sin, cos, pi
from maillage import BOIS, LAITON, ÉTOFFE
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import (
    CHENE,
    NOYER,
    BRONZE,
    OR,
    pietement,
    parchemin,
    chandelier,
    carpette,
    bouquet,
    tenture,
    marqueterie,
)
from brocante import recueil, pile, ENCRES, VELIN
from hotellerie import fauteuil, comptoir, lutrin, installer, tabouret
from chambres_auberge import armillaire, poste
from interieur_occasion import rayonnage, veilleuse
from plantes_logis import pot
from sellerie import fuseau
from orfevrerie_logis import carreaux
from reliure import travee, presse, fers, echelle, lustre, NUIT, ROUGE

Z = -4.914


def salle(d, b):
    m = d.lot("Rotonde", "Commerce")
    d.repere("Feuilles d’or", 0.132, -3.211)
    d.repere("Échelle roulante", -2.161, -4.636)
    d.serie("Soleil", (0, 0.013, Z), -0.259, carreaux, 2.351, NUIT)
    # Le fond des dos vient juste à l'intérieur du garde-corps. La face arrière est également finie.
    for i, mode in enumerate((0, 2, 1, 3, 2, 0, 1)):
        a = (i - 3) * 0.405
        x, z = 2.785 * sin(a), Z - 2.785 * cos(a)
        installer(d, "Travee" + str(mode), (x, 0, z), a, (1.13, 6.873, 0.438), travee, mode)
        with m.repere(x, 0, z, a):
            m.fut((-0.503, 3.019, 0.389), (0.503, 3.019, 0.389), 0.029, 0.029, OR, LAITON, 11)
            for k in (-1, 1):
                m.fut((k * 0.463, 3.019, 0.146), (k * 0.463, 3.019, 0.388), 0.035, 0.035, BRONZE, LAITON, 9)
            if i == 1:
                with m.repere(0, 0, 0.346):
                    echelle(m)
            for k in (-1, 1):
                m.poutre((k * 0.41, 6.768, -0.096), (k * 0.411, b.h + b.t - 0.143, -0.096), 0.101, NOYER, BOIS)
        if i == 1:
            d.bloc((x - 0.789 * sin(a), 1.566, z + 0.789 * cos(a)), (1.121, 3.163, 1.176))
    lustre(d, 0, 4.389, Z, b.e - 0.134)
    with place(d, m, 0.042, -4.659, 0.032, 2.358, 1.116, 1.346):
        pietement(m, 2.348, 1.117, 0.897)
        with m.repere(0, 0.904, 0.0):
            m.bloc((0, 0.009, 0), (1.322, 0.023, 1.146), ROUGE, ÉTOFFE)
            for k in (-1, 1):
                m.bloc((0, -0.139, k * 0.558), (1.323, 0.319, 0.032), ROUGE, ÉTOFFE)
                m.bloc((k * 0.569, 0.021, 0), (0.022, 0.007, 1.122), OR, LAITON)
            with m.repere(-0.062, 0.019, 0.093, -0.126):
                parchemin(m, 0, 0, 0, 0.932, 0.709, teinte=NUIT, enluminure=True)
            with m.repere(0.866, 0.001, 0.038):
                pile(m, 4)
            chandelier(m, -0.854, 0.001, -0.203, 0.55)
    d.lumiere((-0.821, 1.596, -4.732), "ffcc84", 2.166, 1.477, 1.351)
    for k in (-1, 1):
        for v in (1.937, 5.437):
            b.bras(k * 2.813, -5.27, v, k * 0.53, ton="ffcc8f", force=1.647)
    d.vue("rotonde", (0.042, 1.67, -1.062), (0, 2.821, -5.429), 69)
    d.vue("couronne", (0.324, 1.67, -2.083), (-0.319, 5.24, -5.247), 69)
    d.vue("enluminure", (-0.337, 1.67, -3.616), (-0.043, 1.012, -4.644), 57)
    d.vue("echelle", (1.661, 1.67, -5.668), (-1.891, 2.056, -6.736), 51)
    d.vue("dos", (1.768, 1.67, -5.806), (1.319, 1.526, -7.071), 47)
    d.vue("revers", (-5.239, 1.67, -8.697), (-1.472, 2.063, -7.377), 61)


def salon(d, b):
    m = d.lot("Librairie", "Commerce")
    d.repere("Salon de lecture", -4.414, -4.841)
    d.repere("Libraire", 5.572, -3.416)
    d.repere("Sphère céleste", 5.734, -6.77)
    for j in range(2):
        rayonnage(d, 0 if not j else 1, 4.098 + 2.403 * j, -0.849, a=pi)
        rayonnage(d, j, -7.583, -8.79 + j * 2.417, a=-pi / 2)
    rayonnage(d, 0, -3.428, -0.91, a=pi)
    carpette(m, -5.709, 0.014, -3.943, 3.682, 4.086, ROUGE, "d9b469")
    for j in range(2):
        installer(
            d,
            "Lecteur",
            (-6.919, 0, -3.686 + j * 1.464),
            -1.727 - 0.171 * j,
            (1.03, 1.261, 0.938),
            fauteuil,
            ROUGE,
        )
    with place(d, m, -5.396, -3.246, 0.029, 2.262, 0.863, 0.961, pi / 2):
        pietement(m, 2.263, 0.863, 0.584, CHENE)
        with m.repere(y=0.59):
            parchemin(m, -0.549, 0.007, -0.009, 0.619, 0.461, enluminure=True)
            with m.repere(0.436, 0, 0.015):
                pile(m, 4, 3)
    veilleuse(d, -7.416, -4.937, 1)
    pot(d, -5.571, -1.121, choix=0)
    with place(d, m, 6.564, -4.79, 0, 3.581, 1.099, 1.526, pi / 2):
        comptoir(m, 3.582, caissons=4, teinte=NUIT)
        with m.repere(y=1.126):
            lutrin(m)
            with m.repere(1.183, 0, 0.033):
                pile(m, 5, 4)
            bouquet(m, -1.326, 0, -0.103, 0.44, teinte=ROUGE)
    installer(d, "Astrolabe", (7.024, 0, -7.991), -0.521, (1.452, 2.027, 1.431), armillaire)
    for k in (-1, 1):
        with m.repere(k * 4.706, 2.156, b.f + 0.343):
            tenture(m, 1.022, 2.404, ROUGE if k < 0 else NUIT)
    for x, z in ((-5.449, -3.008), (-5.141, -7.244), (5.482, -2.982), (5.777, -6.382)):
        b.lanterne(x, z, force=2.578)
    d.vue("lecture", (-4.196, 1.67, -5.523), (-6.527, 1.011, -3.085), 57)
    d.vue("libraire", (4.392, 1.67, -3.567), (6.747, 1.23, -4.923), 55)
    d.vue("sphere", (5.138, 1.67, -7.002), (7.137, 1.243, -8.146), 51)


def atelier(d, b):
    m = d.lot("Relieurs", "Atelier")
    h = b.h
    d.repere("Presse à relier", -4.637, -5.244, h)
    d.repere("Décor à la feuille", -5.608, -2.841, h)
    d.repere("Galerie", 0.068, -1.333, h)
    d.repere("Cartes", 5.576, -5.439, h)
    with place(d, m, -6.431, -5.466, h, 3.911, 1.311, 2.426, -pi / 2):
        pietement(m, 3.911, 1.304, 0.828, CHENE)
        with m.repere(y=0.834):
            presse(m)
            for k in (-1, 1):
                with m.repere(1.379 * k, 0, 0.148, -0.247 * k):
                    pile(m, 6, int(k == 1))
                    with m.repere(0, 0, -0.453):
                        pile(m, 4, 2)
    with place(d, m, -6.168, -1.267, h, 3.62, 1.137, 1.811, pi):
        pietement(m, 3.617, 1.131, 0.893)
        with m.repere(y=0.903):
            fers(m)
            with m.repere(1.303, 0, 0.087, 0.163):
                recueil(m, 0.538, 0.712, 0.116, ROUGE)
                with m.repere(y=0.118):
                    recueil(m, 0.463, 0.611, 0.096, NUIT)
            for i in range(6):
                with m.repere(-1.383 + 0.297 * (i % 2), 0, (i // 2 - 1) * 0.349):
                    fuseau(m, ENCRES[i % 6], 0.122, 0.336)
    installer(d, "Siege", (5.411, h, -3.562), pi * 0.5, (0.932, 1.195, 0.91), fauteuil, NUIT)
    installer(d, "Cartographie", (6.646, h, -3.614), pi / 2, (2.044, 1.249, 0.927), poste, cartes=True)
    for i in range(2):
        rayonnage(d, i, 4.413 + i * 2.444, -10.545, y=h)
    with place(d, m, 5.875, -7.494, h, 3.038, 1.551, 1.35):
        pietement(m, 3.041, 1.523, 0.926)
        with m.repere(y=0.938):
            lutrin(m)
            for i, k in enumerate((-1, 1)):
                with m.repere(0.984 * k, 0, -0.219):
                    pile(m, 3 + i, i * 3)
                for j in range(3):
                    x = k * (0.709 + 0.211 * j)
                    m.fut((x, 0.081, 0.05), (x, 0.081, 0.572), 0.074, 0.074, VELIN, ÉTOFFE, 13)
                    m.fut((x, 0.081, 0.227), (x, 0.081, 0.267), 0.079, 0.079, ROUGE, ÉTOFFE, 13)
    installer(d, "Tabouret", (5.621, h, -8.747), -0.276, (0.475, 0.773, 0.485), tabouret)
    with m.repere(-5.647, h + 1.655, b.f + 0.346):
        marqueterie(m, 2.315, 1.332, "a1c8cc", "f9c178", "b88343", "764c2a")
    pot(d, -7.357, -8.968, y=h, choix=0)
    pot(d, 7.308, -1.468, y=h, choix=3)
    veilleuse(d, -7.342, -3.121, 0, h)
    for x, z in (
        (-5.451, -2.47),
        (-5.887, -6.391),
        (-5.184, -9.736),
        (5.476, -3.239),
        (6.067, -6.388),
        (5.366, -9.414),
    ):
        b.lanterne(x, z, 1, force=2.479, ton="ffdda9")
    d.vue("relieur", (-4.496, h + 1.67, -7.427), (-6.557, h + 1.456, -5.092), 64)
    d.vue("presse", (-4.918, h + 1.67, -5.091), (-6.289, h + 1.469, -5.407), 56)
    d.vue("fers", (-5.658, h + 1.67, -2.979), (-6.171, h + 1.173, -1.363), 47)
    d.vue("galerie", (-1.215, h + 1.67, -1.459), (0.184, h + 0.363, -5.682), 63)
    d.vue("plongee", (3.867, h + 1.67, -3.263), (-0.551, h - 1.482, -4.891), 65)
    d.vue("cartes", (5.743, h + 1.67, -5.299), (6.615, h + 0.914, -3.542), 55)
    d.vue("rouleaux", (4.386, h + 1.67, -6.117), (5.755, h + 1.137, -7.421), 59)
    d.vue("recueil", (0.329, 1.67, -6.557), (0.012, 1.297, -4.761), 52)


def construire(cle):
    def baie(b, j, i, n, typ):
        if j == 2 and (b and i in (0, 3) or not b and i in (1, 2)):
            return None
        if not b and (j == 0 and i > 1 or j == 3 and i == 0):
            return None
        return typ

    b = Metier(
        cle,
        (5.288, -3.477, -10.016, 1.737),
        jour=(-3.477, 3.477, -8.119, -1.996),
        tons=("e5be94", "f6dfb4"),
        couleur=ROUGE,
        hublot=baie,
        socle=0.863,
    )
    d = b.d
    d.plan["accueil"] = 1.093
    salle(d, b)
    salon(d, b)
    atelier(d, b)
    return d
