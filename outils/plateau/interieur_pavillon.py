"""Les deux niveaux de l'observatoire existent sous la toiture du pavillon de l'îlot ouest."""

from math import sin, cos, tau, pi

from maillage import BOIS, GRÈS, LAITON, ÉMAIL, LAMPE
from profils import cercle, tour
from mobilier_interieur import CHENE, NOYER, OR, BRONZE
from charpente_logis import sol, escalier, suspension
from boutiques import bastingage
from interieurs_001_blender import Interieur
from fenetres_logis import position, repere
from fenetres_eau import paysage
from clepsydre import clepsydre
from observatoire import ameubler
from rive_pavillon import X, Z, DEMI, CAGE, battants, grille, BLEU
from marqueterie_lac import carrelage, NACRE, JADE

# Même trame que bati_pavillon.loge. La passerelle tombe sur l'imposte à 19,637 m.
BASE = 12.496
HAUT = 19.637 - BASE
PLAFOND = 26.134 - BASE
LARGEUR = 20.739
PROFONDEUR = 8.275
DEPART, FIN = 8.062, 14.517
PIED, SOMMET = 4.066, 6.136
MARCHE = 1.926
COLONNES = (-17.231, -11.879, -6.049, 0.0, 6.049, 11.879, 17.231)
MARBRE = ("d5c6a9", "d7ccb7", "cebfa9", "e4d8c1", "d1c5ad")
CUIVRE = "bf693a"
CITRON = "ffd27f"


def vitrage(m, l):
    h = PLAFOND
    w = l - 0.977
    for y, dh, p, c, t in (
        (0.457, 0.916, 0.287, "bdab91", GRÈS),
        (0.176, 0.244, 0.367, NOYER, BOIS),
        (0.819, 0.071, 0.332, BRONZE, LAITON),
        (0.946, 0.111, 0.463, NACRE, GRÈS),
        (0.999, 0.029, 0.48, OR, LAITON),
        (9.377, 0.294, 0.249, NOYER, BOIS),
        (9.428, 0.046, 0.265, OR, LAITON),
        (12.938, 1.496, 0.385, NACRE, GRÈS),
        (12.391, 0.173, 0.417, CHENE, BOIS),
    ):
        m.bloc((0, y, 0), (l, dh, p), c, t)
    for k in (-1, 1):
        m.bloc((k * (l * 0.5 - 0.186), h * 0.5, 0), (0.372, h, 0.373), NACRE, GRÈS)
        m.bloc((k * (w * 0.5 + 0.047), 6.584, 0.137), (0.158, 11.367, 0.189), CHENE, BOIS)
        m.bloc((k * (w * 0.5 + 0.018), 6.584, 0.246), (0.044, 11.367, 0.044), OR, LAITON)
        m.bloc((k * w / 6.0, 6.587, 0.081), (0.097, 11.371, 0.136), NOYER, BOIS)
        m.bloc((k * w / 6.0, 6.587, 0.148), (0.032, 11.37, 0.024), BRONZE, LAITON)
        for t in (3.654, HAUT, 9.403):
            m.bloc((k * w / 6.0, t, 0.157), (0.128, 0.222, 0.09), BRONZE, LAITON)
    for t in (3.654, HAUT):
        m.bloc((0, t, 0), (w, 0.122, 0.167), CHENE, BOIS)
        m.bloc((0, t, 0.085), (w, 0.028, 0.034), OR, LAITON)
    for k in (-1, 0, 1):
        with m.repere(k * w / 3, 10.864, 0.013):
            m.disque(0, 0, 0.082, 0.211, OR, LAITON, 14, 0.109)
            m.disque(0, 0, 0.168, 0.148, "f3bf67", LAMPE, 16, 0.146)
            cercle(m, (0, 0, 0.12), 0.34, 0.028, BRONZE, LAITON, 24)
            for s in (-1, 1):
                for v in (-1, 1):
                    q = (s * (w / 6 - 0.041), v * 1.387, 0.046)
                    m.poutre((0, 0, 0.046), q, 0.068, BRONZE, LAITON)
                    p0 = (0, 0, 0.067)
                    p1 = (s * 0.181, v * 0.574, 0.067)
                    p2 = (0, v * 1.136, 0.067)
                    p3 = (s * 0.34, v * 0.497, 0.067)
                    m.face([p0, p1, p2], JADE, ÉMAIL)
                    m.face([p1, p3, p2], BLEU, ÉMAIL)
                    m.courbe([p0, p3, p2], 0.013, OR, LAITON, 6)
    for i in range(-2, 3):
        m.disque(w * i * 0.184, 0.519, 0.176, 0.147, BLEU, ÉMAIL, 4, 0.079)
        m.disque(w * i * 0.184, 0.519, 0.216, 0.091, OR, LAITON, 4, 0.044)


def ferme(m):
    # Le profil en anse de panier revient dans les membrures du cadran.
    for s in (-1, 1):

        def p(j, v):
            a = pi * 0.5 * j / 23
            return v, 9.462 + 3.546 * sin(a), s * 7.965 * cos(a)

        for j in range(23):
            m.poutre(p(j, 0.0), p(j + 1, 0.0), 0.267, NOYER, BOIS, 0.268)
            for v in (-0.144, 0.144):
                m.poutre(p(j, v), p(j + 1, v), 0.045, OR, LAITON)
            x, y, z = p(j, 0.0)
            if j % 3 == 0:
                m.poutre((0, y, z), (0, PLAFOND - 0.091, z), 0.136, CHENE, BOIS)
                m.boule((0, y - 0.108, z), (0.124, 0.139, 0.136), BRONZE, LAITON, 10, 5)
    m.bloc((0, PLAFOND - 0.191, 0), (0.272, 0.343, 16.414), NOYER, BOIS)
    m.couronne(0, 12.973, 0, 0.231, 0.161, OR, LAITON, 12)


def charpente(d, x, z):
    m = d.lot("Comble")
    for s in (-1, 1):
        for c in (0, 1):
            t = PROFONDEUR if not c else LARGEUR
            n, pas, a = (6, 20.23 / 3, pi if s > 0 else 0.0) if not c else (3, 15.554 / 3, pi * s / 2)
            v = z + s * t if c == 0 else z
            u = x + s * t if c == 1 else x
            l = 2 * (LARGEUR if c == 0 else PROFONDEUR) + 0.141
            d.bloc((u, PLAFOND * 0.5, v), (l, PLAFOND, 0.219) if not c else (0.219, PLAFOND, l))
            for j in range(n):
                b = (j - (n - 1) * 0.5) * pas
                d.serie("Baie" + str(c), (u + b * (not c), 0, v + b * c), a, vitrage, pas)
            for k in (-1, 1):
                with m.repere(u, 0, v, a):
                    g = l * 0.5 - pas * n * 0.5
                    m.bloc((k * (l * 0.5 - g * 0.5), PLAFOND * 0.5, 0), (g, PLAFOND, 0.377), NACRE, GRÈS)
        m.bloc((x, PLAFOND - 0.637, z + s * 7.844), (41.329, 0.343, 0.524), NOYER, BOIS)
    m.bloc((x, PLAFOND + 0.151, z), (41.855, 0.354, 16.839), "335565", BOIS)
    for k in range(-24, 25):
        m.bloc((x + k * 0.827, PLAFOND - 0.041, z), (0.047, 0.096, 16.393), "af7945", BOIS)
    for k in range(-3, 4):
        u = x + k * 20.23 / 3
        d.serie("Ferme", (u, 0, z), 0, ferme)
    for k in (-1, 1):
        for i in range(-2, 3):
            u = x + 6.741 * i
            v = z + 6.25 * k
            suspension(d, u, v, 10.428, PLAFOND, taille=0.719, teinte="ffcb90", niveau=2.027, rayon=7.188)


def chapiteau(m):
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.328),
            (0.161, 0.34),
            (0.263, 0.277),
            (0.379, 0.287),
            (0.492, 0.242),
            (0.527, 0.237),
            (0.591, 0.195),
            (5.827, 0.158),
            (5.931, 0.218),
            (6.024, 0.217),
            (6.168, 0.352),
            (6.218, 0.33),
            (6.317, 0.389),
            (6.431, 0.416),
            (6.721, 0.431),
        ],
        NACRE,
        GRÈS,
        22,
    )
    for t, r in ((0.184, 0.331), (0.316, 0.291), (0.611, 0.229), (5.863, 0.196), (6.241, 0.367), (6.436, 0.422)):
        m.couronne(0, t, 0, r, 0.051, BRONZE, LAITON, 20)
        cercle(m, (0, t + 0.021, 0), r, 0.022, OR, LAITON, 20, frontal=False)
    for i in range(10):
        with m.repere(a=tau * i / 10):
            m.courbe(
                [(0, 0.559, 0.182), (0, 1.136, 0.188), (0, 5.092, 0.166), (0, 5.931, 0.168)],
                0.022,
                "bdad93",
                GRÈS,
                7,
            )
            m.courbe(
                [(0, 5.94, 0.203), (0, 6.02, 0.261), (0, 6.119, 0.423), (0, 6.236, 0.462)],
                0.037,
                BRONZE,
                LAITON,
                7,
            )
            m.disque(0, 0.801, 0.201, 0.061, OR, LAITON, 4, 0.027)
    m.taille_douce((0, 6.648, 0), (0.967, 0.253, 0.852), NOYER, BOIS, coupe=0.054)


def dessus(d, x, z):
    """Coursive continue sur trois côtés et deux volées superposées au sud-est."""
    m = d.lot("Coursives")

    def c(a, b, u, v, y=HAUT):
        sol(d, x + a, x + b, z + u, z + v, y=y)

    def g(a, b, u, v):
        bastingage(
            d,
            x + (a + b) * 0.5,
            z + (u + v) * 0.5,
            max(abs(b - a), abs(v - u)),
            HAUT,
            a=pi * 0.5 if a == b else 0,
        )

    # Dégagement de 3,03 m avant le garde-corps. La rive est se termine devant l'escalier.
    c(-LARGEUR, LARGEUR, -PROFONDEUR, -4.884)
    c(-LARGEUR, -17.224, -4.884, 4.846)
    c(-LARGEUR, DEPART, 4.846, PROFONDEUR)
    c(17.773, LARGEUR, -4.884, PROFONDEUR)
    g(-17.224, 17.773, -4.902, -4.902)
    g(-17.253, -17.253, -4.884, 4.846)
    g(-17.23, DEPART, 4.867, 4.867)
    g(17.81, 17.81, -4.884, PROFONDEUR)
    g(DEPART, DEPART, 4.846, SOMMET - MARCHE * 0.5)
    g(DEPART, DEPART, SOMMET + MARCHE * 0.5, PROFONDEUR)
    for k in (-1, 1):
        for j, v in enumerate(COLONNES):
            if k > 0 and v > DEPART:
                continue
            u = v + x
            w = z + (-5.141 if k < 0 else 5.11)
            d.serie("Porteur", (u, 0, w), 0, chapiteau)
            d.pilier(u, w, 0.32, HAUT, n=13)
            for s in (-1, 1):
                if (j == 0 and s < 0) or (k > 0 and v > 5.99 and s > 0):
                    continue
                m.poutre((u, 5.911, w), (u + s * 1.022, HAUT - 0.367, w), 0.148, CHENE, BOIS)
    for i in (-1, 1):
        u = x + (18.12 if i > 0 else -17.027)
        d.serie("Porteur", (u, 0, z), 0.0, chapiteau)
        d.pilier(u, z, 0.312, HAUT, n=13)
    # Les baies donnent moins de jour sous les volées et dans les deux galeries basses.
    for u, v in ((-19.069, 2.426), (-19.069, -2.411), (19.225, -3.728), (19.225, 3.349)):
        suspension(d, x + u, z + v, 3.246, HAUT - 0.252, taille=0.653, niveau=2.315, rayon=6.131)
    d.lumiere((x + 12.0, 4.688, z + 4.164), "ffd597", 6.576, 2.09)
    d.lumiere((x + 14.768, 7.018, z + 5.734), "ffe1af", 6.18, 1.816)
    # Une seule montée praticable pour relier les deux niveaux.
    etape = HAUT * 0.5
    c(FIN, 16.729, 2.966, 7.243, etape)
    for s in (2.985, 7.219):
        bastingage(d, x + 15.627, z + s, 2.21, etape)
    bastingage(d, x + 16.692, z + 5.109, 4.241, etape, a=pi * 0.5)
    for q, r in (
        (2.966, PIED - MARCHE * 0.5),
        (PIED + MARCHE * 0.5, SOMMET - MARCHE * 0.5),
        (SOMMET + MARCHE * 0.5, 7.243),
    ):
        bastingage(d, x + FIN, z + 0.5 * (q + r), r - q, etape, a=pi * 0.5)
    escalier(d, x + DEPART, x + FIN, z + PIED, MARCHE, etape, n=20, ouvert=False, retour=None, couleur=BLEU)
    escalier(
        d, x + FIN, x + DEPART, z + SOMMET, MARCHE, HAUT, bas=etape, n=20, ouvert=True, retour=None, couleur=BLEU
    )
    for i in (-1, 1):
        u = x + 16.317
        v = z + 5.11 + i * 1.728
        m.couronne(u, etape * 0.5, v, 0.157, etape, NOYER, BOIS, 14)
        for t in (0.201, 2.841, 3.126):
            m.couronne(u, t, v, 0.214, 0.137, BRONZE, LAITON, 14)
        d.pilier(u, v, 0.197, etape, n=11)
    for v in (-6.398, 6.191):
        for u in (-12.611, -5.339, 2.948, 11.787):
            if u > 8 and v > 0:
                continue
            suspension(d, x + u, z + v, 3.516, HAUT - 0.226, taille=0.711, rayon=6.748, niveau=2.275)


def cage(d):
    m = d.lot("Cabine")
    m.bloc((0, 3.187, -CAGE * 0.5), (2 * DEMI, 0.146, CAGE), NOYER, BOIS)
    with m.repere(0, 0, -0.074, pi):
        battants(m)
    with m.repere(0, 0, -CAGE + 0.034):
        battants(m, ouvert=True)
    for k in (-1, 1):
        with m.repere(k * (DEMI - 0.063), 0, -CAGE * 0.5, k * pi / 2):
            grille(m, CAGE)
        d.bloc((k * (DEMI - 0.062), 1.481, -CAGE * 0.5), (0.166, 2.966, CAGE))
        d.bloc((k * 0.938, 1.426, -CAGE + 0.062), (0.394, 2.883, 0.243))
    d.bloc((0, 1.469, -0.113), (2 * DEMI, 3.094, 0.171), plan=False)
    suspension(d, 0, -1.146, 2.734, 3.148, taille=0.464, rayon=3.331, niveau=1.871)


def construire(cle):
    g = position("Pavillon_0", 2694, 3843)
    d = Interieur(
        1020,
        "Observatoire des eaux",
        "Galerie de l’îlot ouest",
        repere(g, X, Z),
        ambiance="boutique",
        recul=3.546,
    )
    x, z = -X, -Z
    d.plan.update(
        court="Pavillon",
        regard=0.147,
        orientation_accueil=-1.324,
        mobilier="pavillon_series",
        superpose=True,
        largeur_entree=1.041,
        largeur_sortie=1.038,
        accueil=3.817,
        porche=47.91,
        axe=[[0.0, 0.0], [0.0, -1.36], [0.0, -4.137], [1.271, -6.14], [6.0, -7.321]],
        eau=[x, z],
    )
    paysage(d, g, BASE)
    sol(
        d,
        x - LARGEUR,
        x + LARGEUR,
        z - PROFONDEUR,
        z + PROFONDEUR,
        teintes=MARBRE,
        mat=GRÈS,
        module=(1.017, 0.648),
        joindre=0.008,
    )
    charpente(d, x, z)
    dessus(d, x, z)
    cage(d)
    clepsydre(d, x, z)
    ameubler(d, x, z, HAUT)
    m = d.lot("Etoile")
    carrelage(m, (x, 0.018, z), 4.576, h=0.016, unique=3)
    d.repere("Maquette", x - 10.107, z + 2.271)
    d.repere("Cuves graduées", x + 10.898, z + 1.319)
    d.repere("Cadran", x - 2.973, z + 5.539, HAUT)
    d.repere("Ciel tournant", x + 2.914, z - 5.572, HAUT)
    d.repere("Cabine", 0.0, -1.356)
    d.repere("Volée basse", x + 7.13, z + PIED)
    d.repere("Palier", x + 15.427, z + 5.137, HAUT * 0.5)
    d.repere("Volée haute", x + 6.948, z + SOMMET, HAUT)
    d.repere("Verrière", x - 18.521, z - 0.491, HAUT)
    d.repere("Passerelles", x + 19.08, z + 0.614, HAUT)
    for nom, u, v, a, b, c, f, bas in (
        ("maquette", -10.109, 2.351, -10.711, 0.873, -0.613, 61, 0.0),
        ("modele", -12.636, 1.816, -12.861, 1.231, -0.312, 45, 0.0),
        ("jauges", 9.804, 1.149, 10.542, 1.794, -1.153, 67, 0.0),
        ("mesure", 12.688, 0.958, 12.773, 1.522, -1.154, 54, 0.0),
        ("lunette", -8.954, -5.684, -11.059, 8.558, -6.98, 61, HAUT),
        ("lustre", -5.737, -5.889, -10.147, 9.816, -0.318, 64, HAUT),
        ("lecture", -7.03, -5.241, -9.421, 1.311, -7.366, 65, 0.0),
        ("salon", -14.271, 5.833, -10.704, 8.075, 7.408, 68, HAUT),
        ("roue", -2.584, 3.132, -0.993, 2.059, 1.573, 62, 0.0),
        ("eau", 2.953, 2.552, 0.993, 1.03, 1.987, 58, 0.0),
        ("ciel", 2.917, -5.407, 0.0, 6.842, 0.0, 72, HAUT),
        ("face", -2.973, 5.409, 0.0, 6.864, 0.0, 72, HAUT),
        ("fontaine", -3.732, 6.777, -0.326, 4.065, 0.843, 71, 0.0),
        ("revers", 5.149, -3.611, 0.521, 4.173, -0.429, 74, 0.0),
        ("loge", -15.714, 3.507, 0.0, 4.631, 0.114, 69, 0.0),
        ("cadran", 1.735, 6.91, 0.074, 5.292, 0.0, 73, 0.0),
        ("rampe", 5.711, 3.624, 12.889, 3.471, 4.102, 69, 0.0),
        ("passage", 15.652, 5.991, 11.316, 6.431, 6.111, 69, HAUT * 0.5),
        ("galerie", 3.42, -6.783, -2.681, 4.217, -0.361, 71, HAUT),
        ("arches", -13.2, -6.495, 3.45, 8.837, -3.711, 66, HAUT),
        ("bassin", 19.16, -0.218, 58.74, 2.33, -2.009, 58, HAUT),
        ("lac", -1.38, 7.193, 1.931, -6.438, 54.0, 69, HAUT),
        ("echelle", 11.502, -2.921, 3.713, 3.061, 0.0, 64, 0.0),
        ("portes", -18.419, 3.542, -18.258, 1.982, 7.386, 63, 0.0),
        ("plafond", -4.716, 0.421, 0.0, 13.512, 0.0, 72, 0.0),
        ("verriere", -9.141, 4.555, 8.162, 5.831, -3.214, 67, 0.0),
    ):
        d.vue(nom, (x + u, bas + 1.67, z + v), (x + a, b, z + c), f)
    return d
