"""Magasin d'occasion du district est 5. Son contenu et son agencement relèvent du projet."""

from math import pi, tau, cos, sin
from maillage import BOIS, LAITON, ÉTOFFE, GRÈS, FER
from profils import cercle
from quartiers_logis import Adresse, contour, vue_rue
from boutiques import galerie, pilier, bastingage, pendants
from charpente_logis import place, sol, suspension
from hotellerie import comptoir, lutrin, installer, fauteuil, compagnie, tabouret
from chambres_auberge import armillaire, armoire
from orfevrerie_logis import applique, carreaux, cadran
from mobilier_interieur import (
    CHENE,
    NOYER,
    BRONZE,
    OR,
    carpette,
    coffre,
    etagere,
    pietement,
    vase,
    parchemin,
    marqueterie,
)
from plantes_logis import pot
from objets_logis import caissette, futaille, vaisselier, linge, glace
from vaisselle import tasse
from rouages import roue, balancier, comtoise, horloge
from brocante import (
    SAUGE,
    ENCRES,
    GLACURE,
    atelier_livres,
    cuivres,
    lanterne_pied,
    aiguiere,
    oiseaux,
    pile,
    coffre_tapis,
    tapis_mural,
    damier,
    balance,
    cles,
)

ADRESSE = Adresse(
    1009,
    "Occasion",
    3929,
    3395,
    "Magasin d’occasion du district est 5",
    "Occasion",
    "Étal du cadran",
    recul=3.176,
)
B, F, R = ADRESSE.emprise
H = ADRESSE.front.rez
P = 4.301
DEVANT = -2.938
ARRIERE = -11.842
PONT = -9.526
ESC = -13.446
GRENAT = "713133"
EBENE = "462d22"
AMBRE = "a35a33"


def pendule(d, x, z, mode=0, *, y=0.0, a=0.0):
    nom = "Comtoise" + str(mode)
    installer(d, nom, (x, y, z), a, (0.973, 2.964, 0.685), comtoise, (SAUGE, AMBRE, GRENAT, EBENE)[mode])
    d.mouvement(
        "Balancier",
        (x - sin(a) * 0.143, y + 1.924, z + cos(a) * 0.143),
        a,
        (1800, 0.139, 0.879 * x, "z"),
        balancier,
        0.951,
        0.14,
    )


def veilleuse(d, x, z, couleur=0, y=0.0):
    ton = ("ffca73", "f8ceaf", "9ed7d5")[couleur]
    installer(d, "Lampadaire" + str(couleur), (x, y, z), 0, (0.682, 2.062, 0.682), lanterne_pied, ton)
    d.lumiere((x, y + 1.637, z), ton, 3.813, 1.173, 0.422)


def structure(d):
    def hublot(b, j, i, n, typ):
        if not b and j == 2 and i in (0, 1, 7, 8):
            return None
        if not b and j == 3 and i != 1:
            return None
        if not b and j == 1 and i == 1:
            return None
        if b and j == 3 and i == 1:
            return None
        if b and j == 2 and i in (0, 7):
            return None
        if not b and j == 0:
            return "jour"
        return typ

    contour(d, ADRESSE, hublot=hublot, tons=("e4c69a", "d7b783"), couleur=SAUGE)
    vue_rue(d, ADRESSE, porche="occasion")
    for a, b in ((-B, -P), (P, B)):
        sol(d, a, b, F, R, teintes=("794230", "8a5336", "9f6b49", "804634"), module=(2.998, 0.279))
    sol(d, -P, P, F, R, mat=GRÈS, teintes=("bda678", "b29a6c", "ae8858"), module=(0.723, 0.633), joindre=0.008)
    galerie(d, ADRESSE, (18.877, 10.691, ESC, 1.868), jour=(-P, P, ARRIERE, DEVANT))
    m = d.lot("Galeries")
    bastingage(d, 0, ARRIERE, 2 * P, H)
    bastingage(d, 0, DEVANT, 2 * P, H, a=pi)
    for k in (-1, 1):
        bastingage(d, k * P, (DEVANT + ARRIERE) / 2, DEVANT - ARRIERE, H, a=k * pi * 0.5)
        for i, z in enumerate((ARRIERE, PONT, -6.178, DEVANT)):
            x = P * k
            d.serie("Piliers", (x, 0, z), 0, pilier, H - 0.273, teinte=EBENE, socle="8e7765", fer=BRONZE)
            d.bloc((x, 1.787, z), (0.47, 3.58, 0.47))
            d.bloc((x, 0.231, z), (0.63, 0.487, 0.63), plan=False)
            if i in (0, 3):
                d.serie("Applique", (x - k * 0.262, 2.441, z), k * pi * 0.5, applique)
                d.lumiere((x - k * 0.648, 2.657, z), "ffd18a", 4.193, 1.382, 0.907)
        m.bloc(
            (k * P, H - 0.25, (DEVANT + ARRIERE) * 0.5), (0.438, 0.286, DEVANT - ARRIERE + 0.284), EBENE, BOIS
        )
        for z in (DEVANT - 0.131, ARRIERE + 0.131):
            x = k * (P - 0.137)
            m.taille_douce((x, 5.167, z), (0.292, 3.277, 0.296), CHENE, BOIS)
            m.poutre((x, 5.522, z), (k * 2.365, 6.693, z), 0.164, NOYER, BOIS)
            for y in (4.146, 4.817, 5.556, 6.509):
                m.taille_douce((x, y, z), (0.341, 0.084, 0.331), BRONZE, LAITON)
        for z in (-4.209, -9.443):
            d.serie(
                "Piliers", (k * 13.623, 0, z), 0, pilier, H - 0.273, teinte=EBENE, socle="8e7765", fer=BRONZE
            )
            d.bloc((k * 13.623, 1.799, z), (0.541, 3.601, 0.541))
            d.serie("Applique", (k * 13.623, 2.497, z + 0.217), 0, applique)
            d.lumiere((k * 13.568, 2.581, z + 0.811), "ffcb89", 5.339, 1.616, 0.727)
    for z in (DEVANT - 0.131, ARRIERE + 0.131):
        m.bloc((0, 6.641, z), (8.766, 0.317, 0.348), EBENE, BOIS)
    horloge(d, PONT, P)
    for k in (-1, 1):
        d.serie("Mosaique", (0, 0.004, -5.117 if k < 0 else -10.593), 0, carreaux, 2.097, SAUGE)
        d.serie("Applique", (k * 1.759, 2.254, F + 0.228), 0, applique)
        d.lumiere((k * 1.715, 2.297, F + 0.689), "ffc995", 3.2, 0.914, 0.527)
        for z in (-4.266, -10.669):
            x = k * 3.161
            with place(d, m, x, z, 0, 1.086, 0.976, 0.691):
                m.taille_douce((0, 0.131, 0), (1.091, 0.262, 0.959), NOYER, BOIS, coupe=0.084)
                m.taille_douce((0, 0.392, 0), (0.917, 0.391, 0.823), SAUGE, BOIS, coupe=0.051)
                m.taille_douce((0, 0.609, 0), (1.047, 0.149, 0.966), CHENE, BOIS, coupe=0.062)
                m.taille_douce((0, 0.538, 0), (1.016, 0.031, 0.913), OR, LAITON, coupe=0.051)
            if z < -7:
                with m.repere(x, 0.692, z, 0.173 * k):
                    oiseaux(m, 1.137)
            else:
                d.serie(
                    "Verseau" + str(k + 2),
                    (x, 0.692, z),
                    k * 0.173,
                    aiguiere,
                    1.088,
                    GLACURE[k + 2],
                    1 if k == 1 else 0,
                )
            d.bloc((x, 1.112, z), (0.707, 1.318, 0.64), plan=False)
    # Tons froids sur la porte de service, plus sombre sous la galerie.
    for k in (-1, 1):
        with m.repere(k * 3.018, 0.976, F + 0.322):
            tapis_mural(m, SAUGE if k < 0 else GRENAT, "dbb26e", pans=2)
    with m.repere(4.057, 2.369, -0.422, pi):
        marqueterie(m, 2.486, 1.017, "d6a283", "efdcb1", "b65c39", "683637", clocher=False)
    for i, x in enumerate((7.14, 11.771, 16.663, -11.823)):
        with m.repere(x, H + 0.826, -0.456, pi):
            tapis_mural(m, ENCRES[i], "dcb781" if i % 2 else "dab776", pans=3 if i % 2 else 2)
    d.lumiere((0, 2.291, F + 1.582), "9bcfd5", 4.319, 1.242)
    pendants(d, 0, F + 0.268, 3.211, 3.551, couleur=SAUGE)
    for x in (-17.896, -10.3, -1.974, 1.974, 9.79, 17.332):
        for z in (-1.837,) if abs(x) < 4 else (-4.713, -10.137):
            suspension(
                d,
                x,
                z,
                2.687,
                H - 0.286,
                taille=0.464,
                teinte="fbe5af" if x < 0 else "ffbc83",
                rayon=6.487,
                niveau=2.208,
            )
    d.repere("Balancier", 0, -6.118)
    d.repere("Accès au terrain vague", 0, -13.194)
    d.vue("arcade", (0, 1.67, -1.837), (0, 3.315, PONT), 64)
    d.vue("rouages", (-2.167, 1.67, -5.218), (0.321, 4.965, -9.156), 52)
    d.vue("revers", (1.166, 1.67, -13.653), (0.061, 4.161, -9.758), 63)
    d.vue("terrain", (-0.049, 1.67, -10.148), (0, 1.577, F), 61)
    d.vue("bronzes", (-1.309, 1.67, -3.1), (-3.306, 1.247, -4.291), 47)
    d.vue("passage", (0.517, 1.67, -7.497), (0, 1.333, -0.619), 67)


def rayonnage(d, mode, x, z, *, y=0.0, a=0.0):
    if mode == 2:
        installer(d, "Faiences", (x, y, z), a, (2.527, 2.833, 0.731), vaisselier, 2.42, 2.627)
    elif mode == 3:
        installer(d, "Armoire", (x, y, z), a, (1.866, 2.316, 0.828), armoire)
    else:
        installer(
            d,
            "Rayons" + str(mode),
            (x, y, z),
            a,
            (2.226, 2.634, 0.642),
            etagere,
            2.112,
            2.514,
            stock="livres" if not mode else "mixte",
            teinte=NOYER if not mode else EBENE,
        )


def librairie(d):
    m = d.lot("Librairie", "Commerce")
    d.repere("Livres et gravures", -9.367, -4.191)
    d.repere("Pendules", -15.464, -8.182)
    for i, x in enumerate((-5.791, -13.908, -17.824)):
        rayonnage(d, (0, 3, 1)[i], x, -1.007, a=pi)
    for i, z in enumerate((-2.326, -4.891, -10.433, -13.446)):
        rayonnage(d, (0, 1, 1, 0)[i], -20.481, z, a=-pi * 0.5)
    for j in range(5):
        pendule(d, -19.638 + 1.398 * j, -14.648, j % 4, a=(2 - j) * 0.079)
    pendule(d, -12.068, -1.171, 1, a=pi + 0.132)
    for i, (x, z) in enumerate(((-9.633, -6.339), (-16.947, -5.736))):
        installer(
            d,
            "Papeterie" + str(i),
            (x, 0, z),
            0.073 if not i else -0.163,
            (3.166, 1.596, 1.468),
            atelier_livres,
            i,
        )
        carpette(m, x, 0.014, z, 4.943, 3.349, SAUGE if i else GRENAT, "cfab67", centre=False)
    for i, x in enumerate((-14.976, -18.48)):
        installer(d, "Sphere", (x, 0, -10.691), 0.376 * i, (1.244, 2.224, 1.228), armillaire)
    with place(d, m, -8.371, -11.573, 0, 4.317, 1.113, 1.167, -0.037):
        comptoir(m, 4.278, caissons=4, teinte=SAUGE)
        with m.repere(y=1.135):
            with m.repere(0.964, 0, 0):
                balance(m)
            with m.repere(-1.027, 0, 0.146):
                lutrin(m)
            with m.repere(-1.796, 0, -0.121):
                pile(m, 4)
            with m.repere(-0.09, 0.0, -0.104, 0.097):
                cles(m)
    installer(d, "Tabouret", (-8.96, 0, -12.83), 0.2, (0.528, 0.773, 0.528), tabouret)
    rayonnage(d, 1, -7.139, -14.877)
    veilleuse(d, -5.602, -11.886)
    veilleuse(d, -16.861, -10.621, 2)
    pot(d, -11.368, -14.125, choix=0)
    pot(d, -18.951, -1.942, choix=3)
    with m.repere(-15.965, 2.032, -0.414, pi):
        cadran(m, 0.642, fond=SAUGE)
    with m.repere(-4.071, 2.369, -0.422, pi):
        marqueterie(m, 2.486, 1.017, "86b5c5", "eecb97", "78955b", "32545f")
    d.vue("livres", (-6.109, 1.67, -3.596), (-11.478, 1.274, -6.547), 64)
    d.vue("reliures", (-9.336, 1.67, -4.994), (-9.477, 1.008, -6.232), 54)
    d.vue("liseuse", (-16.64, 1.67, -8.413), (-20.317, 1.389, -6.667), 61)
    d.vue("comptoir", (-6.188, 1.67, -8.072), (-8.491, 1.377, -11.311), 60)
    d.vue("poids", (-7.448, 1.67, -10.231), (-7.412, 1.374, -11.51), 48)
    d.vue("roues", (-12.088, 1.67, -10.107), (-16.41, 1.631, -14.601), 59)
    d.vue("pendule", (-17.51, 1.67, -12.61), (-18.12, 1.668, -14.669), 61)


def depot(d):
    m = d.lot("Cuivres", "Commerce")
    d.repere("Poterie et cuivre", 10.042, -8.881)
    d.repere("Objets en dépôt", 6.173, -13.233)
    for i, x in enumerate((6.477, 10.312, 17.989)):
        rayonnage(d, (2, 1, 2)[i], x, -1.063, a=pi)
    rayonnage(d, 3, 20.309, -7.769, a=pi * 0.5)
    with m.repere(8.323, 2.189, -0.451, pi):
        glace(m, 1.27, 1.126)
    for j, x in enumerate((9.357, 16.913)):
        z = -5.533 - j * 1.117
        installer(d, "Service" + str(j), (x, 0, z), 0.143 - 0.281 * j, (3.098, 1.874, 1.456), cuivres, j)
        carpette(m, x, 0.012, z, 4.913, 3.176, "795735" if j else SAUGE, "d8b27b", centre=False)
        for k in (-1, 1):
            with place(d, m, x + k * 1.967, z, 0, 0.517, 0.587, 1.392):
                m.taille_douce((0, 0.348, 0), (0.491, 0.692, 0.552), NOYER, BOIS, coupe=0.047)
                m.taille_douce((0, 0.719, 0), (0.527, 0.063, 0.583), BRONZE, LAITON, coupe=0.038)
                with m.repere(y=0.75):
                    aiguiere(m, 0.645, GLACURE[j * 2 + k + 1], 0)
    pot(d, 19.614, -10.784, choix=1)
    pot(d, 6.273, -2.46, choix=2)
    with place(d, m, 15.92, -10.482, 0, 3.78, 1.074, 0.943):
        pietement(m, 3.778, 1.073, 0.932, CHENE)
        with m.repere(y=0.936):
            for i in range(5):
                x = (i - 2) * 0.691
                vase(m, x, 0.0, -0.066, 0.57 + 0.242 * cos(i * 2.347), GLACURE[i], anse=i % 2 == 0)
            for i in range(7):
                x = (i - 3) * 0.417
                tasse(m, x, 0.293, 0.386 * i, i % 2 == 1)
    for j in range(3):
        x = 6.231 + 1.401 * j
        for i in range(2 if j == 0 else 1):
            installer(
                d,
                "Emballage" + str(i),
                (x, i * 0.637, -14.59),
                0.041 * i,
                (1.248, 0.638, 0.812),
                caissette,
                1.245,
                0.636,
                0.809,
                teinte=CHENE if not i else NOYER,
            )
        if j == 1:
            with m.repere(x, 0.643, -14.663):
                oiseaux(m, 0.736)
    for i in range(2):
        installer(d, "Fut", (6.473 + i, 0, -10.463), 0, (0.826, 1.141, 0.804), futaille, h=1.138, r=0.386)
    for k in range(4):
        with m.repere(11.947 + k * 1.857, 1.191 + 0.253 * k, ESC + 1.032):
            cadran(m, 0.338, fond=ENCRES[k], variante=k)
    veilleuse(d, 11.149, -10.118, 1)
    d.vue("cuivres", (5.618, 1.67, -7.33), (10.967, 1.329, -5.506), 67)
    d.vue("pots", (10.153, 1.67, -4.099), (9.311, 1.263, -5.438), 47)
    d.vue("faiences", (19.137, 1.67, -4.821), (17.497, 1.275, -0.671), 56)
    d.vue("depot", (5.346, 1.67, -12.676), (7.186, 0.951, -14.42), 57)
    d.vue("gres", (14.619, 1.67, -8.362), (15.813, 1.176, -10.378), 54)


def haut(d):
    m = d.lot("Galerie", "Dépôt")
    for x in (-17.226, -9.116, 9.338, 17.619):
        for z in (-4.571, -10.492):
            suspension(d, x, z, H + 2.251, H + 2.822, taille=0.483, teinte="ffca91", rayon=6.881, niveau=2.233)
    for z in (-1.423, -13.492):
        for k in (-1, 1):
            suspension(
                d, 3.027 * k, z, H + 2.261, H + 2.822, taille=0.376, teinte="ffbb77", rayon=5.348, niveau=2.066
            )
    d.repere("Roue des heures", 0, -1.611, H)
    d.repere("Étoffes", 14.183, -7.968, H)
    d.repere("Table du damier", -15.37, -7.389, H)
    d.repere("Horlogerie", -7.216, -11.584, H)
    # La galerie est aménagée en salon d'un côté, en atelier de restauration de l'autre.
    for i, x in enumerate((6.101, 9.111, 13.377, 17.948)):
        if i % 2 == 0:
            installer(d, "Tapis" + str(i), (x, H, -1.087), pi - 0.042, (1.574, 1.975, 0.849), coffre_tapis, i)
        else:
            with place(d, m, x, -1.167, H, 1.742, 0.784, 1.176):
                coffre(m, 1.731, 0.729, 0.743, teinte=CHENE)
                with m.repere(0.327, 0.736, 0):
                    linge(m)
                with m.repere(-0.388, 0.736, 0, 0.053):
                    linge(m, n=3)
    rayonnage(d, 3, 20.352, -7.63, y=H, a=pi * 0.5)
    installer(d, "Tapis0", (19.844, H, -4.158), pi * 0.5 - 0.098, (1.574, 1.975, 0.849), coffre_tapis, 0)
    installer(d, "Tapis2", (19.923, H, -10.67), pi * 0.5 + 0.006, (1.574, 1.975, 0.849), coffre_tapis, 2)
    for i, x in enumerate((8.952, 15.633)):
        with place(d, m, x, -6.162, H, 3.139, 1.347, 1.474):
            pietement(m, 3.139, 1.345, 0.831, NOYER)
            for k in range(7):
                u = (k - 3) * 0.417
                r = 0.132 + 0.032 * sin(1.34 * k)
                m.fut((u, 0.832 + r, -0.517), (u, 0.832 + r, 0.481), r, r, ENCRES[(i * 3 + k) % 6], ÉTOFFE, 17)
                for v in (0.274, -0.283):
                    m.fut((u, 0.832 + r, v), (u, 0.832 + r, v + 0.031), r + 0.004, r + 0.004, BRONZE, LAITON, 15)
                m.fut((u, 0.832 + r, 0.48), (u, 0.832 + r, 0.491), r * 0.482, r * 0.482, "a58659", BOIS, 14)
            for k in range(3):
                with m.repere((k - 1) * 0.719, 0.037, 0.13):
                    linge(m, n=3)
        carpette(m, x, H + 0.013, -6.116, 4.846, 4.219, GRENAT if i else SAUGE, "daae77", centre=False)
    for j in range(3):
        with place(d, m, 6.211 + j * 1.467, -14.351, H, 1.314, 0.939, 0.933):
            coffre(m, 1.314, 0.783, 0.93, teinte=NOYER if j else CHENE)
            if j:
                with m.repere(y=0.785):
                    linge(m)
    with m.repere(6.78, H + 1.958, -15.253):
        marqueterie(m, 2.356, 1.247, "e6bb99", "d58253", "854535", "483337", clocher=False)
    pot(d, 16.963, -10.377, y=H, choix=0)
    veilleuse(d, 6.827, -10.359, 0, H)
    # Du côté des horloges, l'établi reste dégagé devant les boîtes ouvertes.
    with place(d, m, -8.981, -14.296, H, 4.445, 1.326, 1.096):
        pietement(m, 4.445, 1.324, 0.908, CHENE)
        with m.repere(y=0.911):
            m.bloc((0, 0.017, 0), (2.661, 0.024, 1.121), SAUGE, ÉTOFFE)
            for j in range(6):
                x = (j % 3 - 1) * 0.527
                v = -0.261 if j < 3 else 0.286
                # Roues couchées sur le feutre, axes déposés à droite.
                r = 0.153 + 0.073 * sin(j * 2.381)
                for k in range(12):
                    t = tau * k / 12
                    m.poutre((x, 0.069, v), (x + r * sin(t), 0.069, v + r * cos(t)), 0.014, OR, LAITON)
                    m.taille_douce(
                        (x + (r + 0.013) * sin(t), 0.071, v + (r + 0.013) * cos(t)),
                        (0.044, 0.045, 0.043),
                        BRONZE,
                        LAITON,
                        coupe=0.008,
                    )
                cercle(m, (x, 0.068, v), r, 0.019, BRONZE, n=24, frontal=False)
                m.couronne(x, 0.084, v, 0.044, 0.069, OR, LAITON, 10)
            for j in range(5):
                x = 0.897 + 0.084 * j
                m.fut((x, 0.066, -0.244), (x, 0.066, 0.148 + 0.072 * j), 0.018, 0.018, "717378", FER, 8)
            with m.repere(-1.796, 0, -0.015, 0.031):
                coffre(m, 0.659, 0.391, 0.526)
                with m.repere(y=0.438, z=0.016):
                    roue(m, 0.174, 16)
            with m.repere(1.742, 0, -0.329):
                cles(m)
            parchemin(m, 1.638, 0.012, 0.279, 0.349, 0.26, ouvert=True)
    installer(d, "Tabouret", (-9.037, H, -13.011), 0.0, (0.528, 0.773, 0.528), tabouret)
    pendule(d, -12.219, -14.389, 3, y=H)
    pendule(d, -13.616, -14.37, 1, y=H)
    rayonnage(d, 3, -16.824, -14.642, y=H)
    rayonnage(d, 1, -20.4, -7.784, y=H, a=-pi * 0.5)
    installer(d, "Tapis0", (-19.819, H, -11.73), -pi * 0.5, (1.574, 1.975, 0.849), coffre_tapis, 0)
    installer(d, "Sphere", (-19.826, H, -4.156), -0.28, (1.244, 2.224, 1.228), armillaire)
    rayonnage(d, 0, -7.117, -1.029, y=H, a=pi)
    with place(d, m, -9.776, -1.426, H, 1.733, 0.73, 0.886):
        coffre(m, 1.722, 0.717, 0.72)
        with m.repere(-0.447, 0.722, 0):
            pile(m, 2)
    with place(d, m, -10.149, -6.361, H, 1.705, 1.46, 1.076):
        damier(m)
    carpette(m, -10.147, H + 0.007, -6.33, 5.092, 4.796, "5d3437", "b99862", centre=False)
    installer(d, "Compagnie", (-16.614, H, -6.17), -0.059, (1.736, 0.969, 0.871), compagnie)
    carpette(m, -16.598, H + 0.004, -6.15, 3.766, 5.968, SAUGE, "dfa961")
    for k in (-1, 1):
        for i, x in enumerate((-16.66, -10.16)):
            installer(
                d,
                "Fauteuil" + str(i),
                (x, H, -6.226 + k * (1.818 - 0.387 * i)),
                (pi if k == 1 else 0) + 0.057 * k,
                (0.894, 1.191, 0.863),
                fauteuil,
                GRENAT if not i else SAUGE,
            )
    veilleuse(d, -17.817, -7.919, 0, H)
    veilleuse(d, -11.615, -5.496, 1, H)
    pot(d, -14.022, -1.753, choix=1, y=H)
    pot(d, -4.97, -13.993, choix=2, y=H)
    d.vue("retour", (3.639, H + 1.67, -13.473), (0, H + 0.604, -8.268), 67)
    d.vue("cadran", (0.481, H + 1.67, -1.193), (0.184, 4.87, PONT), 43)
    d.vue("mecanisme", (-5.631, H + 1.67, -5.941), (-1.779, 4.949, -9.529), 56)
    d.vue("hauteurs", (5.23, H + 1.67, -7.682), (2.392, 4.347, -9.573), 63)
    d.vue("regleur", (-6.416, H + 1.67, -11.908), (-9.191, H + 1.077, -14.336), 61)
    d.vue("outils", (-8.098, H + 1.67, -13.041), (-8.644, H + 0.834, -14.18), 51)
    d.vue("salon", (-14.158, H + 1.67, -3.512), (-16.267, H + 1.044, -6.523), 62)
    d.vue("damier", (-8.778, H + 1.67, -6.051), (-10.001, H + 0.873, -6.453), 54)
    d.vue("tentures", (6.243, H + 1.67, -8.239), (14.126, H + 1.005, -5.845), 62)
    d.vue("soie", (16.044, H + 1.67, -4.628), (15.51, H + 0.95, -6.371), 54)
    d.vue("draps", (9.45, H + 1.67, -4.608), (12.133, H + 1.401, -1.314), 59)
    d.vue("tapis", (10.712, H + 1.67, -3.749), (13.345, H + 0.95, -1.219), 58)


def construire(cle):
    d = ADRESSE.ouvrir(porche=29.0)
    d.plan["mobilier"] = cle + "_series"
    structure(d)
    librairie(d)
    depot(d)
    haut(d)
    return d
