"""Auberge de Tolbana. Seuil brun, salle du repas, couche économique et chambre sous le beffroi."""

from math import cos, sin, pi
from maillage import GRÈS, BOIS, LAITON, ÉMAIL, ÉTOFFE, melange
from profils import tour, cercle
from logis_tilleul import Logis
from mobilier_interieur import (
    CHENE,
    NOYER,
    BRONZE,
    OR,
    carpette,
    pietement,
    lit,
    coffre,
    parchemin,
    cierge,
    bouquet,
    tenture,
)
from charpente_logis import suspension, mur, huis
from objets_logis import sieges, vaisselier, linge, futaille
from hotellerie import comptoir, installer, fauteuil, compagnie, tabouret, clef
from chambres_auberge import demi_ciel, chevet, bassin
from orfevrerie_logis import astre, applique
from plantes_logis import pot
from vaisselle import pain, tasse, bol, gobelet, clochette
from rouages import aiguilles, cadrature
from mobilier_interieur import marqueterie

LAC = "345f61"
CARAMEL = "a35d32"
RUBIS = "903746"
POLI = "ebc06c"
FEUILLE = "577155"
VIN = "672735"


def maillet(m):
    """Petit gong de comptoir, marteau lié par un cordon de cuir."""
    m.taille_douce((0, 0.026, 0), (0.751, 0.052, 0.254), NOYER, BOIS, coupe=0.019)
    for k in (-1, 1):
        tour(
            m,
            (0.291 * k, 0.042, 0),
            [
                (0, 0.047),
                (0.083, 0.039),
                (0.107, 0.048),
                (0.146, 0.027),
                (0.59, 0.023),
                (0.621, 0.046),
                (0.667, 0.023),
            ],
            CHENE,
            BOIS,
            10,
        )
        m.boule((0.291 * k, 0.73, 0), (0.036, 0.054, 0.036), OR, LAITON, 10, 5)
        m.fut((0.136 * k, 0.652, 0), (0.105 * k, 0.52, 0), 0.007, 0.007, VIN, ÉTOFFE, 7)
    m.fut((-0.348, 0.652, 0), (0.348, 0.652, 0), 0.026, 0.026, BRONZE, LAITON, 10)
    m.disque(0, 0.351, 0, 0.21, BRONZE, LAITON, n=28, h=0.034)
    cercle(m, (0, 0.351, 0.019), 0.205, 0.013, OR, LAITON, 32)
    for k in (-1, 1):
        m.boule((0, 0.351, k * 0.018), (0.097, 0.097, 0.038), POLI, LAITON, 17, 8)
    m.fut((0.127, 0.074, 0.107), (-0.214, 0.073, 0.105), 0.012, 0.013, CHENE, BOIS, 8)
    m.boule((-0.232, 0.081, 0.094), (0.054, 0.034, 0.033), RUBIS, ÉTOFFE, 10, 5)


def carillons(m):
    """Trois cloches de timbre distinct au-dessus du registre. Les clefs reprennent les motifs des chambres."""
    m.taille_douce((0, 2.38, 0.034), (2.81, 0.249, 0.319), NOYER, BOIS, coupe=0.018)
    m.bloc((0, 2.394, 0.203), (2.836, 0.038, 0.029), OR, LAITON)
    for i, ton in enumerate((FEUILLE, LAC, RUBIS)):
        u = (i - 1) * 0.821
        with m.repere(u, 0, 0):
            m.taille_douce((0, 1.597, 0.015), (0.751, 1.241, 0.106), CHENE, BOIS, coupe=0.054)
            m.taille_douce((0, 1.617, 0.069), (0.642, 1.127, 0.032), ton, ÉTOFFE, coupe=0.026)
            m.disque(0, 1.93, 0.107, 0.223, NOYER, BOIS, 24, 0.057)
            with m.repere(0, 1.93, 0.148, a=0.0):
                astre(m, 0.174, POLI, n=4 + i)
            for x in (-0.166, 0.0, 0.166):
                m.fut((x, 1.519, 0.069), (x, 1.577, 0.207), 0.013, 0.018, OR, LAITON, 7)
                if i != 1 or x < 0.0:
                    with m.repere(x, 1.516, 0.183):
                        clef(m, 0.232)
            m.fut((0, 2.249, 0.199), (0, 2.627, 0.228), 0.013, 0.014, OR, LAITON, 8)
            h = 0.169 + i * 0.021
            tour(
                m,
                (0, 2.489, 0.206),
                [
                    (0, h * 0.71),
                    (0.018, h * 0.77),
                    (0.03, h * 0.72),
                    (0.081, h * 0.58),
                    (0.176, h * 0.446),
                    (0.202, h * 0.379),
                    (0.234, 0.021),
                ],
                BRONZE,
                LAITON,
                20,
            )
            cercle(m, (0, 2.508, 0.206), h * 0.754, 0.012, POLI, LAITON, 24, frontal=False)
            m.boule((0, 2.458, 0.198), (0.046, 0.052, 0.047), OR, LAITON, 10, 5)
    for s in (-1, 1):
        m.taille_douce((1.347 * s, 1.298, 0.0), (0.148, 2.567, 0.231), NOYER, BOIS, coupe=0.022)
        m.boule((1.347 * s, 2.599, 0.005), (0.089, 0.14, 0.088), BRONZE, LAITON, 10, 5)
    m.taille_douce((0, 0.893, 0.049), (2.641, 0.144, 0.423), CHENE, BOIS, coupe=0.026)
    for k in range(6):
        x = (k - 2.5) * 0.436
        m.bloc((x, 0.461, 0.026), (0.432, 0.831, 0.312), NOYER, BOIS)
        for t in (0.261, 0.666):
            m.taille_douce((x, t, 0.203), (0.393, 0.366, 0.036), CHENE, BOIS, coupe=0.013)
            m.disque(x, t, 0.246, 0.032, OR, LAITON, 8, 0.068)


def garde(m):
    comptoir(m, 4.997, caissons=5, haut=1.097, teinte=LAC)
    with m.repere(-1.851, 1.097, -0.085):
        maillet(m)
    with m.repere(0.034, 1.098, 0.091, 0.171):
        parchemin(m, 0, 0, 0, 0.547, 0.387, ouvert=True, teinte=VIN, enluminure=True)
    with m.repere(-0.961, 1.099, -0.153):
        bouquet(m, 0, 0, 0, h=0.441, teinte="d49e4c", petales=("ffe5c7", "ff9e61", "f3bb64"))
    with m.repere(0.971, 1.098, 0.192):
        clochette(m)
    for i in range(3):
        m.couronne(-0.893 + 0.114 * i, 1.102, 0.213 - 0.067 * i, 0.044, 0.008, OR, LAITON, 12)
    with m.repere(1.913, 1.102, -0.087):
        tonnelet(m)


def soupe(m, k):
    pietement(m, 2.241, 1.047, 0.768, teinte="794323")
    with m.repere(y=0.769):
        m.bloc((0, 0.005, 0), (2.27, 0.011, 0.429), RUBIS if k == 0 else FEUILLE, ÉTOFFE)
        for s in (-1, 1):
            m.bloc((1.132 * s, -0.119, 0), (0.015, 0.241, 0.429), VIN if k == 0 else LAC, ÉTOFFE)
            m.bloc((0, 0.012, 0.182 * s), (2.267, 0.006, 0.014), POLI, ÉTOFFE)
            m.bloc((1.145 * s, -0.196, 0), (0.013, 0.035, 0.429), POLI, ÉTOFFE)
            for t in (-1, 1):
                x = 0.581 * s
                with m.repere(x, 0, t * 0.329, a=pi * 0.5 * t):
                    bol(m, 0.0, 0, m.r, s > 0 if k == 0 else t > 0)
                    gobelet(m, 0.048, 0.282)
                    # Petite cuiller de bois posée au bord de chacun des bols.
                    m.fut((-0.12, 0.009, -0.224), (0.103, 0.012, -0.2), 0.011, 0.009, CHENE, BOIS, 7)
                    m.boule((0.115, 0.015, -0.198), (0.048, 0.014, 0.026), CHENE, BOIS, 10, 4)
        if k:
            with m.repere(0.0, 0.017, 0.03):
                bouquet(m, 0, 0, 0, 0.291)
        else:
            pain(m, -0.047, 0.034, 0.223, m.r)
        for s in (-1, 1):
            cierge(m, s * 0.966, 0.018, -0.015, 0.207, 0.034)


def banc(m):
    sieges(m, 2.325, 0.463, ton="9d5a39")
    m.taille_douce((0, 0.841, -0.182), (2.293, 0.186, 0.096), NOYER, BOIS, coupe=0.013)
    for i in range(11):
        m.disque((i - 5) * 0.201, 0.844, -0.131, 0.013, BRONZE, LAITON, 7, 0.009)


def tonnelet(m):
    """Fût de cidre cerclé et calé sur deux chevalets de bois."""
    for x in (-0.256, 0.256):
        for s in (-1, 1):
            m.poutre((x, 0.013, s * 0.356), (x, 0.429, s * 0.13), 0.077, NOYER, BOIS)
        m.bloc((x, 0.235, 0), (0.096, 0.081, 0.514), CHENE, BOIS)
    m.taille_douce((0, 0.135, 0.252), (0.761, 0.097, 0.074), NOYER, BOIS)
    tour(
        m,
        (0, 0.58, -0.38),
        [
            (0, 0.282),
            (0.027, 0.3),
            (0.217, 0.331),
            (0.381, 0.339),
            (0.524, 0.336),
            (0.733, 0.296),
            (0.766, 0.279),
        ],
        CHENE,
        BOIS,
        22,
        frontal=True,
        boucher=True,
    )
    for z in (-0.327, -0.143, 0.136, 0.324):
        cercle(m, (0, 0.58, z), 0.331 if abs(z) < 0.22 else 0.299, 0.022, "4c3a31", LAITON, 24)
    m.disque(0, 0.588, 0.389, 0.262, "935b32", BOIS, n=20, h=0.025)
    with m.repere(0, 0.648, 0.408):
        astre(m, 0.119, POLI, n=6)
    m.fut((0, 0.469, 0.404), (0, 0.469, 0.567), 0.033, 0.026, BRONZE, LAITON, 9)
    m.bloc((0, 0.526, 0.537), (0.109, 0.019, 0.019), OR, LAITON)


def entree(s):
    d = s.d
    he = s.etage
    m = d.lot("TapisDeTable", "Tapis")
    carpette(m, -0.193, 0.009, -4.225, 1.845, 7.743, "345654", "e1b06f")
    carpette(m, -4.941, 0.013, -3.141, 7.322, 1.234, "95443b", "eed094", False)
    installer(d, "Accueil", (-4.818, 0.0, -5.008), 0, (4.997, 1.097, 0.966), garde)
    installer(d, "Cloches", (-5.029, 0, -7.162), 0, (2.853, 2.624, 0.446), carillons)
    # Le revers du lit de l'escalier forme le mur des clefs, sans empiéter sur les marches.
    d.lot("SousPente").bloc((-5.079, 1.486, -7.377), (3.077, 2.972, 0.106), "856346", BOIS)
    d.bloc((-5.079, 1.486, -7.377), (3.077, 2.972, 0.106))
    for j in range(8):
        x = -6.472 + 0.394 * j
        d.lot("SousPente").bloc(
            (x, 1.475, -7.318), (0.358, 2.921, 0.027), melange("724327", 0.902 + 0.197 * sin(x)), BOIS
        )
    # Le service des bouteilles s'abrite au pied du retour de la baie.
    installer(d, "Vaisselier", (-8.842, 0, -6.766), -pi / 2, (2.136, 2.717, 0.577), vaisselier, 2.136, 2.717)
    for x, z, a in [(-8.589, -8.591, 0.0), (-7.317, -6.913, 0.207)]:
        installer(d, "Reserve", (x, 0.0, z), a, (0.759, 1.041, 0.759), futaille)
    for i, x in enumerate((-7.36, -4.137)):
        z = -1.372
        installer(d, "Soupe" + str(i), (x, 0, z), 0, (2.27, 0.831, 1.052), soupe, i)
        installer(d, "Banc", (x, 0, -0.614), pi, (2.325, 0.887, 0.48), banc)
        for j in (-1, 1):
            installer(d, "Tabouret", (x + 0.692 * j, 0, z - 0.801), j * 0.245, (0.478, 0.769, 0.478), tabouret)
        suspension(d, x + 0.051, z, 2.392, he - 0.221, taille=0.464, rayon=4.97, niveau=1.399)
    # Petit salon côté quai en deux alcôves.
    for i, z in enumerate((-2.592, -6.586)):
        installer(d, "Banquette", (2.381, 0, z), pi / 2, (2.537, 0.983, 0.701), sieges, 2.537, 0.701, LAC)
        installer(d, "Service" + str(i), (1.412, 0, z), pi / 2, (1.632, 0.57, 0.862), compagnie)
        suspension(d, 1.641, z, 2.345, he - 0.22, taille=0.429, teinte="ffc173", niveau=1.277, rayon=4.731)
    for x, z in [(-2.913, -4.96), (-5.916, -4.986), (-8.354, -4.19)]:
        suspension(d, x, z, 2.436, he - 0.246, taille=0.473, niveau=1.683)
    for x, z, k in [(-1.761, -0.898, 1), (2.275, -4.574, 3), (-1.439, -6.999, 0), (2.329, -8.523, 1)]:
        pot(d, x, z, choix=k)
    for z in (-8.731, -0.851):
        d.lumiere((-0.186, 2.797, z), "a2deed", 5.843, 1.361)
    d.lumiere((-7.71, 2.102, -2.974), "d9eabb", 4.786, 1.545)
    # Socle des baies hautes. Retour des appliques et du paysage peint côté quai.
    for u in (-8.539, -6.165, -3.593, -1.62):
        with m.repere(u, 0, -0.353):
            m.taille_douce((0, 1.738, 0.0), (0.122, 3.479, 0.145), NOYER, BOIS, coupe=0.015)
            m.bloc((0, 3.439, 0.0), (0.271, 0.248, 0.251), "96734e", GRÈS)
            m.bloc((0, 1.997, 0.088), (0.063, 2.425, 0.029), CHENE, BOIS)
    with m.repere(2.857, 1.416, -4.611, pi / 2):
        marqueterie(m, 2.07, 0.801, "72668c", "ffcb76", "be7448", "325757", clocher=False)
    for z in (-3.119, -5.612):
        d.serie("Bougie", (2.841, 1.722, z), pi / 2, applique)
    d.repere("Tables", -5.854, -1.331)
    d.repere("Clefs", -4.146, -3.917)
    d.repere("Salon du quai", 1.042, -4.53)
    s.vue("arrivee", 0.015, -1.56, (-4.046, 1.361, -4.362))
    s.vue("tables", -2.152, -2.827, (-7.076, 1.066, -1.38), 62)
    s.vue("porte_brune", -4.987, -3.163, (-9.421, 1.385, -3.19), 60)
    s.vue("cuivres", -5.292, -3.786, (-5.189, 1.651, -6.204), 50)
    s.vue("tablee", -5.905, -1.309, (-7.341, 0.889, -1.172), 59)
    s.vue("quai", -0.539, -7.664, (1.668, 1.201, -4.714))
    s.vue("depuis_ruelle", -7.731, -3.056, (-0.155, 1.181, -3.913))


def panorama(m):
    """Le soleil derrière la vallée. Les pales sont incrustées dans le bois d'un triptyque."""
    marqueterie(m, 2.184, 1.125, "364c66", "f3ae63", "96613e", "32453c", clocher=False)
    for i in range(3):
        x = 0.211 + i * 0.265
        h = 0.237 - i * 0.057
        with m.repere(x, -0.248, 0.175):
            m.face([(-0.095, 0, 0), (0.095, 0, 0), (0.067, h, 0), (-0.067, h, 0)], "e5cc98", ÉMAIL)
            m.face([(-0.1, h, 0.003), (0.1, h, 0.003), (0.0, h + 0.164, 0.003)], "b34a2d", ÉMAIL)
            for k in range(4):
                a = k * pi * 0.5 + 0.321 + 0.35 * i
                m.poutre((0, h, 0.013), (0.188 * cos(a), h + 0.188 * sin(a), 0.013), 0.018, POLI, LAITON)
                m.poutre(
                    (0.106 * cos(a), h + 0.106 * sin(a), 0.021),
                    (0.184 * cos(a), h + 0.184 * sin(a), 0.021),
                    0.036,
                    POLI,
                    LAITON,
                )
            m.disque(0, h, 0.038, 0.033, BRONZE, LAITON, 10, 0.015)


def studieux(m):
    pietement(m, 1.469, 0.736, 0.794)
    parchemin(m, 0, 0.794, 0.031, w=0.496, h=0.351, teinte=VIN, enluminure=True)
    for i in range(3):
        with m.repere(0.512, 0.794 + 0.063 * i, 0.103, 0.08 * i):
            parchemin(m, 0, 0, 0, 0.228, 0.296, ouvert=False, teinte=(LAC, "935233", VIN)[i])
    cierge(m, -0.557, 0.797, -0.219, 0.319)
    with m.repere(0.175, 0.794, -0.231):
        tasse(m, 0, 0, 0.316, True)


def voile(m):
    """Demi-volet persienné pour la couche la moins chère. Un jour subsiste entre chaque lame."""
    for j in range(2):
        x = 0.246 if j else -0.246
        for s in (-1, 1):
            m.bloc((x + 0.229 * s, 0.0, 0.018), (0.057, 1.991, 0.069), NOYER, BOIS)
        for i in range(20):
            y = (i - 9.5) * 0.095
            m.face(
                [
                    (x - 0.235, y - 0.044, 0.063),
                    (x + 0.235, y - 0.044, 0.063),
                    (x + 0.235, y + 0.038, -0.014),
                    (x - 0.235, y + 0.038, -0.014),
                ],
                melange("6f503e", 1 + 0.17 * sin(i)),
                BOIS,
            )
            m.bloc((x, y - 0.041, 0.049), (0.448, 0.016, 0.047), CHENE, BOIS)
        for s in (-1, 1):
            m.bloc((x, s * 0.969, 0.042), (0.478, 0.093, 0.076), CHENE, BOIS)
            m.disque(x + 0.18 * s, 0.962 * s, 0.089, 0.014, OR, LAITON, 8, 0.014)


def chambres(s):
    d, h = s.d, s.etage
    m = d.lot("TapisDeLin", "Tapis")
    # Les portes des trois chambres s'ouvrent toutes sur le même palier.
    for i, (u, v, z, x) in enumerate(
        [(-9.335, -6.518, -4.125, -8.411), (-6.518, -3.132, -5.473, -5.567), (-3.132, 3.051, -6.018, -0.628)]
    ):
        mur(
            d,
            (u + v) * 0.5,
            z,
            v - u,
            3.199,
            y=h,
            baies=[huis(x - (u + v) * 0.5, 1.279 if not i else 1.41, 2.232)],
            ton=("916c50", "cfab81", "d1b481")[i],
            ep=0.169,
            cloison=True,
        )
        with m.repere(x, h + 2.691, z - 0.138, pi):
            m.disque(0, 0, 0.0, 0.213, NOYER, BOIS, 24, 0.046)
            m.disque(0, 0, 0.027, 0.175, (FEUILLE, LAC, RUBIS)[i], ÉMAIL, 24, 0.029)
            with m.repere(z=0.053):
                astre(m, 0.137, POLI, n=4 + i)
    for x, z, ton in [(-6.518, -5.473, "916e51"), (-3.132, -6.018, "d8c59f")]:
        mur(d, x, z * 0.5, -z, 3.196, y=h, a=pi * 0.5, cloison=True, ep=0.163, ton=ton)
    # Couche économique. Lit étroit et coffre, calfeutrage du côté du passage.
    monter = lambda cle, x, z, a, dim, fn, *args: installer(d, cle, (x, h, z), a, dim, fn, *args)
    monter("Couche", -7.284, -1.701, pi, (1.171, 1.087, 2.183), lit, 1.143, 2.16, "52634e")
    monter("Bagage", -7.249, -3.425, -0.128, (0.914, 0.451, 0.532), coffre, 0.914, 0.451, 0.532)
    d.serie("Persienne", (-9.156, h + 1.785, -1.961), -pi / 2, voile)
    d.serie("Bougie", (-6.747, h + 1.694, -1.357), pi / 2, applique)
    d.lumiere((-7.173, h + 1.883, -1.339), "ffb774", 2.247, 0.542, 0.817)
    d.lumiere((-8.533, h + 1.05, -0.413), "b4decd", 2.31, 0.331)
    # Bardeaux sombres et têtes forgées sur la cloison du lit.
    for i in range(16):
        z = -0.396 - 0.229 * i
        c = melange("5b4030", 1.0 + 0.156 * cos(i * 24.319))
        m.bloc((-6.635, h + 1.92, z), (0.054, 2.273, 0.226), c, BOIS)
        for t in (1.002, 2.837):
            m.fut((-6.658, h + t, z), (-6.679, h + t, z), 0.015, 0.013, BRONZE, LAITON, 7)
    for t in (0.938, 2.917):
        m.taille_douce((-6.695, h + t, -2.163), (0.103, 0.087, 3.664), NOYER, BOIS, coupe=0.012)
    with m.repere(-8.468, h + 0.007, -1.806):
        carpette(m, 0, 0, 0, 0.711, 1.841, "786048", "c5955c", False)
    # Chambre des cartes. Les deux jours du pignon superposés restent dégagés.
    monter("Couette", -4.156, -3.94, 0.0, (1.529, 1.153, 2.336), lit, 1.506, 2.294, LAC)
    monter("Livres", -5.337, -0.139, pi, (1.47, 0.814, 0.74), studieux)
    monter("Tabouret", -5.182, -0.879, 0.558, (0.478, 0.769, 0.478), tabouret)
    carpette(m, -4.79, h + 0.008, -2.324, 2.773, 2.453, LAC, "dfc177")
    d.serie("BoisFlotte", (-3.235, h + 1.705, -3.847), pi / 2, panorama)
    d.serie("Bougie", (-6.369, h + 1.566, -3.497), -pi / 2, applique)
    d.lumiere((-5.985, h + 1.75, -3.478), "ffc695", 3.167, 0.98, 0.617)
    d.lumiere((-5.729, h + 1.876, -0.136), "f3dcab", 3.569, 1.189, 0.417)
    suspension(d, -4.735, -2.29, h + 2.434, 6.972, taille=0.38, niveau=0.98, rayon=3.162)
    # La grande chambre s'élève jusqu'à la charpente de la tour.
    monter("Ciel", 1.513, -3.788, pi / 2, (2.287, 2.526, 2.431), demi_ciel, VIN)
    # Le matelas partage déjà le volume de contact de la couche.
    d.serie("Brocarts", (1.515, h, -3.788), pi / 2, lit, 1.939, 2.288, RUBIS)
    monter("Console", 2.29, -2.172, pi / 2, (0.624, 0.75, 0.623), chevet)
    monter("Broc", -2.477, -3.432, -pi / 2, (1.84, 2.37, 0.785), bassin)
    monter("Tete", 1.698, -1.16, pi, (1.631, 0.601, 0.847), compagnie)
    monter("Chaise", 0.644, -1.222, -1.289, (0.813, 1.184, 0.825), fauteuil, "805139")
    monter("Tiroirs", 1.43, -5.411, 0.0, (1.233, 0.69, 0.702), coffre, 1.233, 0.69, 0.702)
    d.serie("Rechange", (1.457, h + 0.692, -5.421), 0.137, linge)
    carpette(m, -0.211, h + 0.017, -3.13, 4.754, 4.723, "853746", "e4bd6f")
    with m.repere(-2.173, h + 2.19, -5.86):
        tenture(m, 1.042, 1.651, VIN, branches=6)
    d.serie("Cadran", (-1.685, 8.393, -7.121), 0.0, cadrature, 0.897, fond="303d48")
    aiguilles(d, "Beffroi", (-1.685, 8.393, -7.121), 0.0, 0.897)
    for i in (-1, 1):
        for j in (-1, 1):
            x = 2.752 * i
            z = -3.738 + 3.163 * j
            with m.repere(x, h, z):
                tour(
                    m,
                    (0, 0, 0),
                    [
                        (0, 0.149),
                        (0.39, 0.19),
                        (0.497, 0.148),
                        (3.134, 0.115),
                        (3.215, 0.153),
                        (3.367, 0.112),
                        (5.774, 0.095),
                        (5.952, 0.164),
                    ],
                    NOYER,
                    BOIS,
                    12,
                )
                for y in (0.463, 3.258, 5.695):
                    cercle(m, (0, y, 0), 0.143, 0.029, OR, LAITON, n=14, frontal=False)
                m.poutre((0, 5.013, 0), (-i * 0.953, 5.951, 0), 0.132, CHENE, BOIS)
                m.poutre((0, 5.013, 0), (0, 5.951, -j * 0.953), 0.132, CHENE, BOIS)
    # Ceinture du beffroi. Épouser les retours du pignon et le décroché au-dessus de la galerie.
    with m.repere(0.197, 5.514, -0.337, pi):
        marqueterie(m, 2.946, 1.203, "49627b", "f7e5a5", "a47645", "4a653e")
    for x in (-1.773, 2.084):
        d.serie("Bougie", (x, h + 1.713, -0.326), pi, applique)
    for x, z, w, a in [(0.0, -7.047, 5.967, 0.0), (-2.836, -3.722, 6.507, -pi / 2), (0.0, -0.415, 5.97, pi)]:
        with m.repere(x, 6.49, z, a):
            m.taille_douce((0, 0.0, 0), (w, 0.181, 0.159), NOYER, BOIS, coupe=0.024)
            m.bloc((0, -0.018, 0.081), (w - 0.073, 0.038, 0.019), OR, LAITON)
            for i in range(19):
                v = (i - 9) * w / 20
                m.disque(v, -0.017, 0.094, 0.049, BRONZE, LAITON, 9, 0.023)
                m.disque(v, -0.017, 0.105, 0.026, "418e8c", ÉMAIL, 9, 0.021)
                m.bloc((v, -0.159, 0.006), (0.115, 0.161, 0.172), CHENE, BOIS)
                m.bloc((v, -0.246, 0.006), (0.144, 0.024, 0.193), NOYER, BOIS)
    # Soubassement sous le tableau. La frise suit la fenêtre voisine sans la masquer.
    with m.repere(0.183, h, -0.349, pi):
        for i in range(16):
            u = (i - 7.5) * 0.251
            m.bloc(
                (u, 0.324, 0.0), (0.248, 0.646, 0.081), melange("765239", 1.097 + 0.135 * cos(i * 2.347)), BOIS
            )
        for t in (0.087, 0.562, 0.662):
            m.taille_douce(
                (0, t, 0.039), (4.044, 0.074, 0.094), NOYER if t != 0.562 else CHENE, BOIS, coupe=0.012
            )
    with m.repere(0.0, 6.814, -6.037):
        m.taille_douce((0, 0.241, 0.0), (6.094, 0.139, 0.329), NOYER, BOIS, coupe=0.026)
        m.bloc((0, 0.136, 0.083), (6.062, 0.081, 0.217), CHENE, BOIS)
        for i in range(18):
            m.bloc(((i - 8.5) * 0.331, 0.066, 0.136), (0.116, 0.083, 0.194), BRONZE, LAITON)
    for x in (-1.331, 1.364):
        suspension(d, x, -3.371, 7.356, 9.713, teinte="ffca86", taille=0.632, rayon=5.694, niveau=2.216)
    for x, z, c in [(-1.35, -1.313, "b9e3ed"), (1.911, -3.021, "ffb67c"), (1.803, -5.123, "fed697")]:
        d.lumiere((x, h + 1.86, z), c, 4.291, 1.164, 0.42)
    # La galerie se termine à l'heure des repas par une banquette sous la dernière croisée.
    monter("Banquette", 2.207, -7.785, pi / 2, (2.537, 0.983, 0.701), sieges, 2.537, 0.701, LAC)
    monter("TableBasse", 1.141, -7.91, pi / 2, (1.631, 0.601, 0.847), compagnie)
    with m.repere(-2.244, 5.713, -6.133, pi):
        marqueterie(m, 1.262, 0.738, "bb7251", "fff1b7", "7e6343", "334a50", clocher=False)
    for x, z in [(-8.31, -5.738), (-4.986, -6.484), (-0.842, -7.221)]:
        suspension(d, x, z, h + 2.43, 6.995, niveau=1.583, rayon=5.078)
    pot(d, 0.583, -8.841, y=h, choix=2, angle=0.743)
    d.repere("Couche", -8.496, -1.937, h)
    d.repere("Cartes", -4.755, -1.974, h)
    d.repere("Cadran", -0.671, -3.271, h)
    s.vue("portes", -0.313, -8.173, (-2.191, 5.401, -5.918), 63, haut=True)
    s.vue("couloir", -8.63, -6.431, (1.211, 5.269, -7.12), haut=True)
    s.vue("couche", -8.466, -3.907, (-7.899, 4.812, -1.054), 68, haut=True)
    s.vue("cartes", -5.621, -4.879, (-4.632, 5.018, -1.432), 69, haut=True)
    s.vue("chambre", -0.871, -5.529, (0.431, 5.662, -2.627), 68, haut=True)
    s.vue("baldaquin", -1.642, -3.795, (1.617, 5.135, -3.39), 65, haut=True)
    s.vue("heure", -0.628, -0.989, (-1.357, 7.738, -7.239), 70, haut=True)
    s.vue("sur_place", -5.524, -1.573, (-6.117, 5.341, 22.298), 38, haut=True)
    s.vue("marqueterie", -5.629, -3.085, (-3.37, 5.651, -3.935), 46, haut=True)


def construire(cle):
    s = Logis(cle)
    s.planchers(sol_rez=("ad8c68", "b19171", "ad8a67", "b09074"))
    entree(s)
    chambres(s)
    return s.d
