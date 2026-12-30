"""Objets d'hôtel et de commerce. Les mesures d'appui suivent le même repère que le meuble."""

from math import cos, sin, pi
from maillage import BOIS, LAITON, ÉTOFFE, ÉMAIL, CUIVRE
from mobilier_interieur import (
    CHENE,
    NOYER,
    BRONZE,
    OR,
    rang,
    vase,
    bouquet,
    carpette,
    pietement,
    coffre,
    cierge,
    etagere,
    parchemin,
    chandelier,
    marqueterie,
)
from charpente_logis import place, suspension, mur, huis, CIDRE
from orfevrerie_logis import cadran, croissant, motif_boiserie, applique
from objets_logis import linge, panier, caissette, futaille, foyer, vaisselier
from profils import tour, cercle
from salles_eglise import chaise
from vaisselle import bol, tasse, verseuse, gobelet, pain, clochette, entree, corbeille

GRENAT = "823544"
LAGON = "29625f"
FICELLE = "ddc79f"
FONCE = "37222a"


def installer(d, cle, position, angle, taille, objet, *args, **kw):
    """Série réutilisée et emprise orientée, origine à la base. Dimensions largeur, hauteur, profondeur."""
    x, y, z = position
    w, h, t = taille
    s, c = abs(sin(angle)), abs(cos(angle))
    d.bloc((x, y + h * 0.5, z), (w * c + t * s, h, w * s + t * c))
    d.serie(cle, position, angle, objet, *args, **kw)


def lutrin(m, *, registre=True):
    """Livre réellement ouvert sur son buvard, encrier de cuivre et plume taillée."""
    m.taille_douce((0, 0.012, 0), (0.844, 0.024, 0.493), "4a302a", BOIS, coupe=0.019)
    m.bloc((-0.007, 0.027, 0), (0.758, 0.009, 0.434), LAGON, ÉTOFFE)
    for s in (-1, 1):
        m.bloc((-0.007, 0.036, 0.189 * s), (0.711, 0.006, 0.007), OR, LAITON)
        m.bloc((0.344 * s, 0.036, 0), (0.007, 0.006, 0.397), OR, LAITON)
    with m.repere(-0.062, 0.034, -0.012, -0.072):
        parchemin(m, 0, 0, 0, 0.406, 0.314, ouvert=registre, teinte="9a452f", enluminure=True)
    tour(
        m,
        (0.27, 0.032, -0.089),
        [
            (0, 0.067),
            (0.012, 0.067),
            (0.021, 0.055),
            (0.048, 0.061),
            (0.094, 0.049),
            (0.108, 0.029),
            (0.127, 0.03),
        ],
        "6f3829",
        CUIVRE,
        12,
    )
    tour(m, (0.27, 0.146, -0.089), [(0, 0.039), (0.011, 0.042), (0.019, 0.032)], OR, LAITON, 13)
    rang(m, (0.27, 0.155, -0.089), (0.381, 0.485, -0.134), 0.004, OR, LAITON, 6)
    for j in range(24):
        t = j / 23
        x, y, z = 0.304 + t * 0.075, 0.257 + t * 0.218, -0.103 - t * 0.03
        a = 0.031 * (1 - t * t) ** 0.54 * (0.833 + 0.137 * sin(6.51 * t))
        for s in (-1, 1):
            rang(
                m,
                (x, y, z),
                (x + s * a + 0.011, y + 0.025 - 0.009 * s, z - 0.008),
                0.006,
                "ffebc3" if s < 0 else "b68353",
                ÉTOFFE,
                4,
            )


def clef(m, l=0.186):
    """Panneton à deux dents et anneau en huit dans le plan du tableau."""
    cercle(m, (0, 0, 0.0), 0.035, 0.007, OR, LAITON, 13)
    cercle(m, (0, -0.041, 0.0), 0.014, 0.006, BRONZE, LAITON, 8)
    rang(m, (0, -0.056, 0), (0, -l, 0), 0.008, OR, LAITON, 6)
    for y in (-l + 0.017, -l + 0.046):
        m.bloc((0.016, y, 0), (0.035, 0.015, 0.013), OR, LAITON)
    m.bloc((0.032, -l + 0.026, 0.0), (0.012, 0.026, 0.014), BRONZE, LAITON)


def comptoir(m, w, *, caissons=5, haut=1.124, teinte=LAGON, ecusson=True):
    """Façade à moulures, plateau usé, retour de cuivre et repose-pieds. Profondeur totale 1,02 m."""
    m.bloc((0, haut * 0.48, 0), (w - 0.116, haut * 0.904, 0.718), FONCE, BOIS)
    for v, l, h, t, c, mat in (
        (0.091, w - 0.057, 0.152, 0.812, NOYER, BOIS),
        (0.172, w - 0.073, 0.026, 0.831, BRONZE, LAITON),
        (haut - 0.167, w - 0.093, 0.087, 0.835, CHENE, BOIS),
        (haut - 0.121, w - 0.068, 0.024, 0.872, OR, LAITON),
    ):
        m.taille_douce((0, v, 0), (l, h, t), c, mat, coupe=0.027)
    m.taille_douce((0, haut - 0.056, 0), (w, 0.112, 0.944), NOYER, BOIS, coupe=0.048)
    pas = (w - 0.233) / caissons
    for i in range(caissons):
        with m.repere((i + 0.5 - 0.5 * caissons) * pas, 0.172, 0.349):
            milieu = i == caissons // 2 and caissons % 2
            motif_boiserie(m, pas - 0.008, haut - 0.387, fond=teinte, embleme=not milieu)
            if milieu and ecusson:
                with m.repere(0, (haut - 0.387) * 0.5, 0.116):
                    croissant(m, min(0.24, pas * 0.229), n=21)
    rang(m, (-w * 0.5 + 0.042, 0.206, 0.564), (w * 0.5 - 0.042, 0.206, 0.564), 0.031, BRONZE, LAITON, 9)
    for k in range(caissons + 1):
        x = (k - 0.5 * caissons) * pas
        m.fut((x, 0.206, 0.345), (x, 0.206, 0.578), 0.027, 0.023, BRONZE, LAITON, 7)
        m.boule((x, 0.206, 0.577), (0.044, 0.045, 0.045), OR, LAITON, 8, 4)
        m.bloc((x, haut - 0.105, 0), (0.052, 0.009, 0.939), BRONZE, LAITON)


def tableau(m):
    """Deux rangs de quatre patères, à lire depuis le comptoir et à portée de main côté service."""
    m.taille_douce((0, 1.52, -0.082), (1.403, 1.412, 0.172), NOYER, BOIS, k=2, coupe=0.044)
    motif = 1.29
    with m.repere(0, 0.881, 0.018):
        motif_boiserie(m, motif, 1.279, fond=FONCE, embleme=False)
    for j in range(2):
        for i in range(4):
            x = (i - 1.5) * 0.241
            h = 1.279 + 0.653 * j
            with m.repere(x, h, 0.116):
                m.disque(0.0, 0.077, 0.0, 0.061, GRENAT if not j else LAGON, ÉMAIL, 16, 0.049)
                for k in range(i + 1):
                    m.disque(0.022 * (k - 0.5 * i), 0.079, 0.024, 0.009, OR, LAITON, 4, 0.013)
                m.fut((0, 0, 0.011), (0, 0.006, 0.096), 0.015, 0.009, BRONZE, LAITON, 7)
                if i + 4 * j not in (2, 5):
                    with m.repere(0, -0.025, 0.073):
                        clef(m)
    for y in (0.831, 1.543, 2.214):
        m.bloc((0, y, 0.009), (1.46, 0.042, 0.376), CHENE, BOIS)
        m.bloc((0, y, 0.202), (1.46, 0.018, 0.024), BRONZE, LAITON)
    with m.repere(0, 2.734, -0.076):
        cadran(m, 0.458, fond=GRENAT, variante=0)


def fauteuil(m, teinte=LAGON, *, largeur=0.865):
    l = largeur
    for s in (-1, 1):
        for v in (-0.329, 0.318):
            tour(
                m,
                (s * (l * 0.5 - 0.11), 0.014, v),
                [(0, 0.066), (0.085, 0.069), (0.18, 0.041), (0.274, 0.056), (0.337, 0.091)],
                NOYER,
                BOIS,
                9,
            )
        m.taille_douce(
            (s * (l * 0.5 - 0.075), 0.512, 0.021), (0.157, 0.461, 0.727), NOYER, BOIS, k=0, coupe=0.067
        )
        m.taille_douce(
            (s * (l * 0.5 - 0.073), 0.756, 0.047), (0.166, 0.098, 0.768), teinte, ÉTOFFE, k=0, coupe=0.044
        )
        rang(
            m,
            (s * (l * 0.5 - 0.145), 0.702, -0.317),
            (s * (l * 0.5 - 0.145), 0.702, 0.391),
            0.01,
            BRONZE,
            LAITON,
            7,
        )
    m.taille_douce((0, 0.309, 0.0), (l, 0.115, 0.808), NOYER, BOIS, coupe=0.051)
    m.taille_douce((0, 0.417, 0.059), (l - 0.284, 0.173, 0.706), teinte, ÉTOFFE, k=0, coupe=0.059)
    m.taille_douce((0, 0.774, -0.367), (l, 0.966, 0.156), NOYER, BOIS, k=2, coupe=0.123)
    m.taille_douce((0, 0.831, -0.253), (l - 0.113, 0.755, 0.147), teinte, ÉTOFFE, k=2, coupe=0.128)
    n = round(l / 0.2)
    for i in range(n):
        for j in range(3):
            m.disque(
                (i - 0.5 * (n - 1)) * (l - 0.26) / n, 0.682 + j * 0.209, -0.179, 0.022, BRONZE, LAITON, 8, 0.024
            )
    rang(m, (-l * 0.5 + 0.084, 0.307, 0.404), (l * 0.5 - 0.084, 0.307, 0.404), 0.014, OR, LAITON, 7)


def accueil(d):
    m = d.lot("Comptoir", "Réception")
    d.repere("Réception", 0.073, -15.149)
    with place(d, m, 0, -16.903, 0, 6.097, 1.126, 1.124):
        comptoir(m, 6.097)
        with m.repere(0.202, 1.124, 0.043, pi + 0.102):
            lutrin(m)
        with m.repere(-0.447, 1.124, 0.19):
            clochette(m)
        with m.repere(-1.497, 1.124, -0.082, 0.04):
            parchemin(m, 0, 0, 0, 0.341, 0.268, ouvert=False, teinte="485e52")
            parchemin(m, 0.021, 0.088, 0.015, 0.296, 0.183, ouvert=False, teinte="89382e")
        bouquet(m, 2.426, 1.124, -0.154, 0.658, teinte="4b775f", n=13)
        chandelier(m, -2.564, 1.125, 0.001, 0.823, n=3)
    with place(d, m, 0, -19.945, 0, 1.52, 0.604, 3.319):
        tableau(m)
        m.taille_douce((0, 0.419, -0.013), (1.473, 0.827, 0.582), NOYER, BOIS)
        for k in (-1, 1):
            with m.repere(k * 0.358, 0.071, 0.302):
                motif_boiserie(m, 0.699, 0.676, fond=GRENAT)
    for k in (-1, 1):
        installer(
            d,
            "Archives",
            (4.586 * k, 0, -19.938),
            0,
            (2.038, 2.786, 0.604),
            etagere,
            1.954,
            2.604,
            rayons=6,
            stock="mixte",
        )
        d.lumiere((2.61 * k, 1.773, -18.956), "ffe5c4", 4.457, 1.712)
        suspension(d, k * 2.319, -16.917, 2.735, 3.969, taille=0.596, niveau=2.541)
    d.lumiere((0.0, 2.117, -18.536), "ffc078", 3.138, 2.635, 1.412)
    carpette(m, 0, 0.002, -15.438, 4.775, 1.473, GRENAT, OR, False)
    # Deux paysages en vis-à-vis de l'arrivée. La bibliothèque basse laisse la place aux fenêtres.
    for s, tons in (
        (-1, ("543949", "ef9747", "bd6757", "623433")),
        (1, ("446075", "e7c779", "719c89", "31534a")),
    ):
        with m.repere(s * 4.388, 2.183, -0.331, pi):
            marqueterie(m, 2.247, 1.398, *tons, clocher=s > 0)
        with place(d, m, s * 4.374, -0.777, 0, 2.379, 0.736, 0.831, pi):
            pietement(m, 2.383, 0.722, 0.812, CHENE)
            if s < 0:
                parchemin(m, -0.465, 0.812, 0.011, 0.429, 0.355)
                cierge(m, 0.13, 0.812, 0.003, 0.348)
                vase(m, 0.823, 0.812, -0.121, 0.487, "69432e", anse=True)
            else:
                bouquet(m, 0.539, 0.812, -0.038, 0.434, n=7)
                parchemin(m, -0.498, 0.812, 0.086, 0.328, 0.277, ouvert=False)
        d.lumiere((s * 4.308, 2.837, -2.241), "ffc88a", 4.78, 1.957)
    d.vue("registre", (-0.699, 1.67, -15.411), (0.162, 1.441, -17.796), 59)
    d.vue("clefs", (0.036, 1.67, -18.477), (0, 1.637, -20.061), 59)


def compagnie(m):
    """Petit service sur une étoffe à deux liserés."""
    pietement(m, 1.63, 0.843, 0.563, CHENE)
    with m.repere(0, 0.564, 0):
        m.bloc((0.0, 0.008, 0), (1.733, 0.012, 0.563), FICELLE, ÉTOFFE)
        for k in (-1, 1):
            m.bloc((0, 0.016, 0.234 * k), (1.728, 0.007, 0.024), LAGON, ÉTOFFE)
            m.bloc((0.834 * k, -0.152, 0), (0.026, 0.335, 0.566), FICELLE, ÉTOFFE)
        with m.repere(-0.572, 0.019, -0.046):
            verseuse(m)
        with m.repere(0.075, 0.019, 0.016):
            tasse(m, 0.024, 0.024, 0.9, True)
            tasse(m, 0.445, -0.138, -0.471, False)
            pain(m, 0.398, 0.147, 0.0, m.r)


def salon(d):
    m = d.lot("Fumoir", "Réception")
    d.repere("Salon du feu", -13.619, -10.492)
    with m.repere(-22.978, 0, -10.311, -pi / 2):
        foyer(m, 3.186, 3.817, ferme=True)
        with m.repere(0, 2.809, 0.683):
            cadran(m, 0.502, fond=LAGON, variante=1)
    d.bloc((-22.238, 1.921, -10.311), (1.469, 3.841, 3.498))
    d.lumiere((-21.308, 0.724, -10.348), "ff9953", 5.176, 4.263, 1.951)
    carpette(m, -17.498, 0.001, -10.39, 7.171, 6.658, "953938", OR, False)
    installer(d, "TheSalon", (-17.456, 0, -10.384), -pi / 2, (1.611, 0.599, 0.83), compagnie)
    for x, z, a in (
        (-19.39, -12.117, -0.691),
        (-17.449, -12.292, 0.017),
        (-19.494, -8.722, -2.392),
        (-17.41, -8.611, 3.276),
    ):
        installer(d, "FauteuilGrenat", (x, 0, z), a, (0.865, 1.238, 0.805), fauteuil, GRENAT)
    installer(
        d, "BanquetteSalon", (-15.403, 0, -10.322), pi / 2, (2.172, 1.237, 0.831), fauteuil, LAGON, largeur=2.172
    )
    # À gauche de la cheminée, juste avant le pied des marches, une corbeille de linge et du bois sec.
    for r in (-1, 1):
        installer(
            d,
            "Commode",
            (-22.366, 0, -10.31 + 2.406 * r),
            -pi / 2,
            (1.264, 0.633, 0.797),
            coffre,
            1.264,
            0.633,
            0.797,
        )
        with m.repere(-22.366, 0.635, -10.31 + 2.406 * r, -pi / 2):
            if r == 1:
                panier(m, h=0.275, r=0.286, charge="linge")
            else:
                for i in range(6):
                    y = 0.093 if i < 4 else 0.264
                    z = (i % 4 - 1.5 + (1 if i >= 4 else 0)) * 0.188
                    m.fut((-0.503, y, z), (0.519, y, z + 0.016), 0.108, 0.091, CIDRE, BOIS, 9)
                    m.fut((0.521, y, z + 0.016), (0.524, y, z + 0.016), 0.074, 0.074, "e6bb76", BOIS, 9)
    for x, z in ((-17.443, -10.383), (-13.564, -3.762), (-8.907, -9.41), (-9.374, -16.781), (-19.475, -4.331)):
        suspension(d, x, z, 2.869, 3.949, niveau=2.633, rayon=6.264)
    # Courte halte pour les arrivées. Les bagages et les livres gardent une allée à 2 m du comptoir.
    installer(d, "Bibliotheque", (-22.571, 0, -5.127), -pi / 2, (2.437, 2.993, 0.605), etagere, 2.316, 2.898)
    installer(
        d, "BanquetteSalon", (-17.773, 0, -0.856), 0.0, (2.172, 1.235, 0.831), fauteuil, LAGON, largeur=2.172
    )
    installer(d, "TheSalon", (-17.873, 0, -2.569), 0.0, (1.713, 0.632, 0.857), compagnie)
    installer(d, "FauteuilGrenat", (-16.29, 0, -3.471), 2.061, (0.865, 1.237, 0.805), fauteuil, GRENAT)
    carpette(m, -17.889, 0.002, -2.471, 5.67, 3.663, "276d68", OR)
    with place(d, m, -11.647, -1.239, 0, 3.748, 1.183, 1.127):
        coffre(m, 1.609, 0.645, 0.731)
        with m.repere(-1.413, 0, 0.078, 0.297):
            coffre(m, 0.965, 0.484, 0.644, teinte=CHENE)
            with m.repere(y=0.486):
                linge(m, 0.665, 0.459, 4)
        with m.repere(1.295, 0, 0.162, -0.116):
            caissette(m, 0.808, 0.812, 0.725)
        with m.repere(0.148, 0.656, 0.003, -0.171):
            coffre(m, 0.842, 0.388, 0.471, teinte="994331")
    d.vue("feu", (-13.639, 1.67, -7.351), (-20.522, 1.405, -10.487), 65)
    d.vue("livres", (-13.153, 1.67, -4.273), (-18.848, 1.213, -1.496), 62)


def banquet(m):
    """Plateau de la table d'hôtes. La vaisselle se recharge indépendamment."""
    pietement(m, 5.886, 1.534, 0.852, CHENE)
    m.bloc((0, 0.857, 0), (5.926, 0.011, 0.562), LAGON, ÉTOFFE)
    for s in (-1, 1):
        m.bloc((2.953 * s, 0.625, 0), (0.026, 0.473, 0.565), LAGON, ÉTOFFE)
        for t in (0.184, 0.228):
            m.bloc((0, 0.867, s * t), (5.919, 0.008, 0.021), OR, ÉTOFFE)
    with m.repere(0, 0.873, 0):
        chandelier(m, 0, 0, 0, 0.679, n=3)
    for k in (-1, 1):
        with m.repere(k * 1.593, 0.871, -0.031):
            bol(m, 0, 0, m.r, k > 0, True)
        with m.repere(k * 2.554, 0.871, 0.011, k * 1.84):
            verseuse(m)
        with m.repere(k * 0.866, 0.872, 0.013):
            pain(m, 0, 0, k * 0.3, m.r, True)


def couvert(m, froid):
    entree(m, froid, -0.233, m.r)
    gobelet(m, 0.257, -0.106)


def tabouret(m):
    """Siège garni en cuir. Quatre pieds divergents, deux traverses et un anneau pour les pieds."""
    tour(m, (0, 0.59, 0), [(0, 0.239), (0.027, 0.25), (0.064, 0.254), (0.103, 0.227)], NOYER, BOIS, 18)
    tour(
        m,
        (0, 0.661, 0),
        [(0, 0.228), (0.052, 0.251), (0.091, 0.232), (0.108, 0.177), (0.113, 0.004)],
        GRENAT,
        ÉTOFFE,
        19,
    )
    cercle(m, (0, 0.704, 0), 0.247, 0.01, OR, LAITON, 21, frontal=False)
    cercle(m, (0, 0.249, 0), 0.214, 0.018, BRONZE, LAITON, 15, frontal=False)
    for i in range(4):
        t = i * pi * 0.5 + 0.7854
        p, q = cos(t), sin(t)
        m.fut((0.239 * p, 0.022, 0.239 * q), (0.164 * p, 0.614, 0.164 * q), 0.033, 0.046, CHENE, BOIS, 8)
        m.fut((0.239 * p, 0.004, 0.239 * q), (0.228 * p, 0.078, 0.228 * q), 0.043, 0.044, BRONZE, LAITON, 8)


def treille(m):
    """Casseroles en cuivre martelé suspendues à la barre d'une étagère."""
    m.taille_douce((0, 2.218, 0.169), (3.18, 0.075, 0.476), CHENE, BOIS)
    for s in (-1, 1):
        m.poutre((s * 1.29, 1.694, 0.001), (s * 1.29, 2.174, 0.389), 0.069, NOYER)
        m.poutre((s * 1.29, 1.801, 0), (s * 1.29, 1.941, 0.271), 0.052, BRONZE, LAITON)
    rang(m, (-1.481, 1.941, 0.239), (1.481, 1.941, 0.239), 0.022, OR, LAITON, 10)
    for i in range(5):
        x = (i - 2) * 0.451
        r = (0.134, 0.167, 0.195, 0.184, 0.146)[i]
        with m.repere(x, 1.942, 0.239, m.r.uniform(-0.207, 0.182)):
            cercle(m, (0, -0.041, 0.001), 0.049, 0.011, BRONZE, LAITON, 16)
            m.bloc((0, -0.202, 0), (0.053, 0.276, 0.021), NOYER, BOIS)
            m.bloc((0, -0.292, 0), (0.074, 0.131, 0.028), BRONZE, LAITON)
            for k in range(3):
                m.disque(
                    0,
                    -0.34 - r,
                    0.018 + 0.022 * k,
                    r * (1.0 - k * 0.094),
                    ["77402d", "bc7141", "d7965d"][k],
                    CUIVRE,
                    22,
                    0.087,
                )
            cercle(m, (0, -0.34 - r, 0.102), 0.854 * r, 0.006, OR, LAITON, 21)
            vase(m, 0, 2.261 - 1.942, 0.0, 0.253 + 0.149 * (i % 2), ("558269", "c89257", "773738")[i % 3])


def repas(d):
    m = d.lot("TableHotes", "Réception")
    x, z = 14.861, -9.438
    d.repere("Table d’hôtes", 10.258, z)
    installer(d, "Banquet", (x, 0, z), 0, (5.876, 0.855, 1.525), banquet)
    for j in range(6):
        for s in (-1, 1):
            u = x + (j - 2.5) * 0.949
            t = (j + int(s == 1)) % 3 == 0
            d.serie("Service" + str(int(t)), (u, 0.853, z + s * 0.515), 0 if s == 1 else pi, couvert, t)
            installer(
                d,
                "Chaise" + str(int(t)),
                (u, 0, z + s * (1.051 + 0.127 * sin(1.386 * j + s))),
                (0.073 * sin(j + 1.73) if s == 1 else pi + 0.079 * cos(5.899 * j)),
                (0.459, 1.029, 0.469),
                chaise,
                t,
            )
    carpette(m, x, 0.002, z, 7.143, 3.825, GRENAT, OR, False)
    for j in (-1, 1):
        suspension(d, x + j * 1.684, z, 2.644, 3.934, niveau=2.856, rayon=5.266)
    mur(d, 16.608, -13.351, 13.114, 3.914, baies=[huis(0.13, 2.364, 2.739)], ton="c7a466", cloison=True)
    for i in (-1, 1):
        with m.repere(16.617 + 3.846 * i, 2.107, -13.166):
            marqueterie(
                m,
                2.577,
                1.237,
                *[("576882", "e6bd77", "64847d", "344243"), ("885756", "f3cd81", "c27458", "634033")][
                    int(i > 0)
                ],
                clocher=i < 0,
            )
        d.serie("AppliqueHall", (16.67 + i * 1.997, 2.138, -13.151), 0.0, applique)
        d.lumiere((16.67 + i * 1.997, 2.067, -12.646), "ffd58e", 4.512, 1.844, 1.413)
    # Dessert en bordure des baies.
    with place(d, m, 14.187, -2.61, 0, 5.761, 1.144, 1.092, pi):
        comptoir(m, 5.727, haut=1.092, teinte=GRENAT)
        with m.repere(0, 1.093, 0):
            panier(m, 0.194, 0.233, anse=False)
            for i in range(3):
                with m.repere(-2.123 + i * 0.257, 0, 0.138 - 0.248 * (i % 2)):
                    vase(m, 0, 0, 0, 0.433 - 0.047 * i, ["41616a", "966444", "7e352c"][i], anse=True)
                tasse(m, 0.841 + i * 0.289, 0.027, 0.316, False)
            with m.repere(-0.873, 0, 0.076):
                corbeille(m, m.r)
            chandelier(m, 2.283, 0, 0, 0.725)
    for j in range(4):
        installer(
            d,
            "Tabouret",
            (12.044 + j * 1.18, 0, -3.726 + 0.073 * cos(j)),
            0.058 * (j - 1),
            (0.461, 0.758, 0.461),
            tabouret,
        )
    for j in (-1, 1):
        installer(d, "Tonneau", (10.091, 0, -2.186 + j * 0.484), j * 0.172, (0.736, 1.033, 0.736), futaille)
        installer(
            d,
            "BanquetteSalon",
            (22.364, 0, -7.54 + j * 2.045),
            pi / 2,
            (2.172, 1.237, 0.831),
            fauteuil,
            LAGON,
            largeur=2.172,
        )
        installer(d, "TheSalon", (20.972, 0, -7.54 + j * 2.045), pi / 2, (1.649, 0.622, 0.859), compagnie)
    for u, v in ((14.36, -2.931), (20.49, -4.997), (19.758, -17.096), (12.614, -16.717)):
        suspension(d, u, v, 2.825, 3.982, niveau=2.731, rayon=6.338)
    # Cuisine, réserve et ouverture de service derrière les deux tableaux.
    with m.repere(19.643, 0.0, -13.528, pi):
        treille(m)
    with m.repere(22.973, 0, -15.491, pi / 2):
        foyer(m, 2.854, 3.819)
    d.bloc((22.327, 1.904, -15.491), (1.389, 3.808, 3.187))
    d.lumiere((21.381, 1.107, -15.759), "ff9828", 5.873, 3.767, 1.872)
    installer(d, "Faience", (12.694, 0, -13.909), pi, (2.501, 2.81, 0.626), vaisselier)
    for i in range(2):
        installer(d, "Tonneau", (8.764 + 0.925 * i, 0, -19.679), 0, (0.786, 1.059, 0.787), futaille)
    with place(d, m, 13.048, -17.368, 0, 3.977, 1.451, 0.851, -0.0):
        pietement(m, 3.967, 1.424, 0.852, CHENE)
        with m.repere(0.0, 0.853, 0):
            m.bloc((-0.351, 0.025, 0.165), (1.131, 0.049, 0.794), CIDRE, BOIS)
            with m.repere(-0.342, 0.052, 0.17, -0.159):
                pain(m, 0, 0, 0, m.r, True)
            with m.repere(-1.415, 0, 0.002):
                panier(m, 0.268, 0.321, anse=True)
            bol(m, 0.974, 0.194, m.r, True, True)
            vase(m, 1.376, 0.0, -0.222, 0.473, "386e73", anse=True)
            vase(m, 1.553, 0.0, 0.119, 0.351, "af724f")
    with place(d, m, 19.718, -19.688, 0, 4.366, 0.969, 0.852):
        pietement(m, 4.339, 0.951, 0.851)
        with m.repere(-1.254, 0.851, 0):
            linge(m)
        for i in range(2):
            with m.repere(0.412 + i * 0.931, 0.852, 0):
                panier(m, 0.264, 0.321, charge="pommes" if i else "linge")
    d.vue("cuivre", (18.581, 1.67, -16.327), (19.926, 1.53, -13.693), 58)
    d.repere("Cuisine", 17.481, -16.758)
    d.vue("banquet", (10.248, 1.67, -7.346), (15.614, 1.313, -9.362), 63)
    d.vue("service", (13.136, 1.67, -7.413), (14.879, 0.959, -9.491), 51)
    d.vue("buffet", (18.651, 1.67, -5.644), (13.036, 1.421, -2.211), 58)
    d.vue("fourneau", (16.792, 1.67, -15.504), (22.402, 1.538, -16.983), 68)
