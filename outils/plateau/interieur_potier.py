"""Des émaux à la terre crue, dans l’atelier à balcon du district ouest."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, ÉMAIL, TERRE, BLOC, GRÈS, FER
from charpente_logis import place
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, carpette, pietement, bouquet, tenture, marqueterie
from maisons_metiers import Metier
from sellerie import teinture
from hotellerie import installer, tabouret
from plantes_logis import pot
from objets_logis import linge, caissette
from orfevrerie_logis import carreaux
from profils import tour, cercle
from ceramiques import (
    four,
    jarre,
    coupe,
    chariot,
    support,
    tablette,
    ARGILE,
    BLANC,
    JADE,
    INDIGO,
    PRUNE,
    OCRE,
    POTS,
)


def collection(d, x, z, *, y=0.0, a=0.0, mode=0):
    """Deux niveaux de coupes, deux d'aiguières. Les pièces ne sont pas soudées au bois."""
    niveaux = (0.241, 0.893, 1.507, 2.067)
    installer(d, "Dressoir", (x, y, z), a, (3.363, 2.47, 0.819), tablette, 3.349, 2.477, niveaux)
    for j in range(4):
        for i in range(5):
            k = (i + j * 3 + mode) % 7
            t = POTS[k] if mode != 2 else ARGILE
            px = (i - 2) * 0.616
            u = 0.044 * sin(i * 1.52 + j)
            p = (x + px * cos(a) - u * sin(a), y + niveaux[j], z + u * cos(a) + px * sin(a))
            if j in (1, 3):
                d.serie("Coupe" + t, p, a + 0.289 * i, coupe, 0.257, t, terre=mode == 2, n=21)
            else:
                f = (k + j) % 3
                g = mode != 2
                d.serie(
                    "Cruche" + t + str(f),
                    p,
                    a + 0.194 * i,
                    jarre,
                    0.544 if f == 1 else 0.466,
                    f,
                    t,
                    decore=g,
                    anses=f == 0,
                    n=22,
                )


def salle(d, b):
    m = d.lot("Comptoir", "Vente")
    z = -4.246
    d.repere("Vase aux huit fleurs", 0.043, -2.047)
    d.repere("Cuisson", 5.966, -3.491)
    d.repere("Coupes", -5.732, -3.132)
    d.serie("Rosace", (0, 0.009, z), 0.349, carreaux, 2.135, INDIGO)
    with m.repere(z=z):
        tour(
            m,
            (0, 0.031, 0),
            [
                (0, 1.436),
                (0.096, 1.432),
                (0.143, 1.355),
                (0.224, 1.341),
                (0.247, 1.29),
                (0.263, 1.283),
                (0.264, 0.78),
                (0.299, 0.743),
                (0.567, 0.642),
                (0.602, 0.819),
                (0.711, 0.798),
            ],
            "a8774e",
            GRÈS,
            42,
            boucher=True,
        )
        for y, r in ((0.131, 1.432), (0.285, 1.287), (0.338, 0.739), (0.685, 0.816), (0.737, 0.802)):
            cercle(m, (0, y, 0), r, 0.017, OR, LAITON, 42, frontal=False)
        for j in range(12):
            with m.repere(a=tau * j / 12):
                m.disque(0, 0.204, 1.365, 0.044, INDIGO if j % 2 else PRUNE, ÉMAIL, 4, 0.033)
                with m.repere(0, 0.299, 1.037):
                    coupe(m, 0.22, (INDIGO, OCRE, BLANC, PRUNE)[j % 4], n=23)
        with m.repere(y=0.743):
            jarre(m, 1.561, 0, JADE, anses=True, n=57)
    d.pilier(0, z, 1.417, 0.548, n=28)
    d.pilier(0, z, 0.813, 2.315, n=19, plan=False)
    # Les plats d’essai suivent le triangle de la cage, sans couper les marches.
    for i, teinte in enumerate((OCRE, JADE, INDIGO, PRUNE, JADE, INDIGO)):
        x = -2.132 + 0.7 * i
        v = 0.914 + i * 0.336
        with m.repere(x, v, -6.354):
            m.disque(0, 0, -0.013, 0.301, teinte, ÉMAIL, 26, 0.093)
            cercle(m, (0, 0, 0.043), 0.279, 0.022, BLANC, ÉMAIL, 27)
            for k in range(8):
                a = tau * k / 8
                m.poutre(
                    (0.066 * sin(a), 0.066 * cos(a), 0.052),
                    (0.213 * sin(a), 0.213 * cos(a), 0.052),
                    0.026,
                    OR,
                    LAITON,
                )
            m.disque(0, 0, 0.064, 0.073, OR, LAITON, 10, 0.041)
    for k in (-1, 1):
        b.lanterne(k * 1.684, z - 0.527, ton="ffdead", taille=0.461, force=1.766)
    with m.repere(4.571, 1.899, b.f + 0.363):
        marqueterie(m, 2.116, 1.338, "6295b3", "f4bf80", "8f964e", "597259")
    for k in (-1, 1):
        for j in range(2):
            x = k * (3.627 + 3.474 * j)
            collection(d, x, -0.932, a=pi, mode=int(k > 0) ^ j)
    with place(d, m, 8.225, -4.454, 0, 2.48, 2.85, b.h - 0.246, pi / 2):
        four(m, b.h - 0.241)
    d.lumiere((6.642, 0.913, -4.453), "ff731d", 3.951, 2.119, 1.652)
    d.plan["eclats"]["foyer"] = [6.879, 0.926, -4.453]
    for i, k in enumerate((-1, 1)):
        x = -5.216 - k * 1.615
        b.socle(x, -4.484, 0.813 + 0.164 * k, 1.114, INDIGO)
        with m.repere(x, 0.813 + 0.164 * k, -4.484, -0.204 * k):
            jarre(m, 0.946 + 0.117 * k, 1 + i, (PRUNE, "335886")[i], n=41)
    for j in range(3):
        z = -4.394 + (j - 1) * 1.733
        b.socle(-8.81, z, 0.736, 0.831, NOYER)
        with m.repere(-8.81, 0.739, z, -1.099):
            coupe(m, 0.471, POTS[j + 2], n=34)
    pot(d, -1.974, -1.034, choix=3)
    pot(d, 8.685, -7.277, choix=1)
    pot(d, -8.591, -7.542, choix=0)
    for x, z in ((-6.417, -2.71), (-5.527, -5.411), (4.967, -2.475), (5.244, -6.281)):
        b.lanterne(x, z, ton="ffddad", force=2.59)
    for k in (-1, 1):
        b.bras(k * 2.169, -0.36, 2.543, pi, ton="ffcb8b", force=1.614)
    d.vue("vase", (-0.319, 1.67, -1.168), (0.116, 1.374, -4.221), 59)
    d.vue("rosace", (2.118, 1.67, -3.173), (0.077, 1.019, -4.413), 52)
    d.vue("vitrine", (-4.097, 1.67, -2.527), (-5.633, 1.19, -0.996), 54)
    d.vue("galets", (-2.866, 1.67, -2.681), (-6.631, 1.063, -4.627), 61)
    d.vue("coupes", (-7.849, 1.67, -3.173), (-8.907, 0.863, -4.456), 57)
    d.vue("cuisson", (4.521, 1.67, -3.796), (7.941, 1.612, -4.371), 64)


def conduit(d, b, h, g):
    m = d.lot("Conduit", "Atelier")
    with m.repere(8.225, h, -4.454):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 0.594),
                (0.13, 0.617),
                (0.273, 0.529),
                (0.372, 0.468),
                (g - 0.26, 0.468),
                (g - 0.171, 0.548),
                (g, 0.556),
            ],
            "b66947",
            BLOC,
            24,
        )
        for v in (0.284, g - 0.267):
            cercle(m, (0, v, 0), 0.501, 0.051, BRONZE, LAITON, 27, frontal=False)
        for k in range(9):
            cercle(m, (0, (k + 1) * g / 10, 0), 0.473, 0.014, "d68e5f", BLOC, 25, frontal=False)
    d.pilier(8.225, -4.454, 0.545, g, h)


def outils(m):
    """Fil à couper la terre, mirettes en boucle, estèques et motte fraîche."""
    for j in range(3):
        with m.repere((j - 1) * 0.177, 0.066, 0.136, -0.134 + j * 0.134):
            m.fut((0, 0, -0.153), (0, 0, 0.136), 0.026, 0.018, CHENE, BOIS, 10)
            m.fut((0, 0, 0.096), (0, 0, 0.139), 0.027, 0.023, BRONZE, LAITON, 10)
            m.courbe(
                [(0, 0, 0.127), (-0.043, 0, 0.236), (0.006, 0, 0.281), (0.049, 0, 0.237), (0, 0, 0.127)],
                0.006,
                "827157",
                FER,
                6,
            )
    with m.repere(-0.811, 0.034, -0.021, 0.339):
        m.taille_douce((0, 0.026, 0), (0.725, 0.061, 0.798), CHENE, BOIS)
        for i in range(3):
            m.boule(
                (0.137 * sin(i * 3.483), 0.137 + i * 0.147, 0.087 * cos(i * 3.87)),
                (0.281 - 0.021 * i, 0.131, 0.217),
                ARGILE,
                TERRE,
                16,
                8,
            )
    for k in (-1, 1):
        m.fut((-0.116, 0.033, -0.31 + 0.084 * k), (0.273, 0.033, -0.31 + 0.126 * k), 0.022, 0.03, NOYER, BOIS, 9)
    m.courbe(
        [(-0.054, 0.031, -0.226), (-0.393, 0.017, -0.273), (-0.396, 0.019, -0.37), (0.231, 0.039, -0.441)],
        0.007,
        BRONZE,
        FER,
        6,
    )
    with m.repere(0.801, 0.012, 0):
        coupe(m, 0.353, INDIGO)


def tourneur(d, b):
    h = b.h
    conduit(d, b, h, b.t - 0.251)
    m = d.lot("Tourneur", "Atelier")
    d.repere("Tour du potier", -0.872, -3.491, h)
    d.repere("Argile et outils", 5.131, -3.578, h)
    d.repere("Terres crues", -5.369, -3.774, h)
    x, z = -1.783, -4.851
    installer(d, "Etabli", (x, h, z), 0.087, (1.667, 1.67, 1.514), support)
    d.mouvement("Girelle", (x, h, z), 0.087, (477, 0.0, 0.61, "y"), chariot)
    installer(d, "Tabouret", (x - 0.163, h, z + 1.414), -0.234, (0.479, 0.824, 0.475), tabouret)
    with place(d, m, 3.719, -4.984, h, 3.483, 1.224, 1.441):
        pietement(m, 3.48, 1.221, 0.843, CHENE)
        with m.repere(-0.037, 0.847, 0.049):
            outils(m)
        with m.repere(1.412, 0.854, 0.018):
            linge(m, 0.426, 0.513, n=3)
    collection(d, -8.818, -3.427, y=h, a=-pi / 2, mode=2)
    with place(d, m, -5.796, -1.276, h, 3.461, 1.248, 1.772, pi):
        pietement(m, 3.456, 1.246, 0.796)
        for i in range(5):
            with m.repere((i - 2) * 0.667, 0.797, 0.084, 0.257 * sin(i)):
                jarre(m, 0.534 + 0.081 * cos(i * 8.46), i % 3, "af6951", decore=False)
    for i in range(2):
        installer(d, "Decuvage", (-6.279, h + 0.624 * i, -5.281), 0.102 * i, (1.241, 0.624, 0.794), caissette)
    for k in (-1, 1):
        u = -5.983 + k * 0.861
        with m.repere(u, h + 1.413, b.f + 0.346):
            tenture(m, 0.94, 1.616, PRUNE if k > 0 else JADE)
    pot(d, 8.503, -6.895, y=h, choix=2)
    d.vue("tour", (-0.157, h + 1.67, -3.23), (x, h + 1.041, z), 52)
    d.vue("cru", (-3.178, h + 1.67, -3.651), (x, h + 1.238, z), 48)
    d.vue("mirettes", (3.789, h + 1.67, -3.927), (3.675, h + 0.947, -4.986), 52)
    d.vue("modelage", (-4.145, h + 1.67, -4.174), (-8.989, h + 1.241, -3.165), 62)
    d.vue("sechage", (-6.657, h + 1.67, -3.116), (-5.59, h + 1.197, -1.346), 52)


def pinceaux(m):
    with m.repere(-1.102, 0, 0.191):
        jarre(m, 0.417, 2, JADE)
        for j in range(10):
            a = tau * j / 10
            x, z = 0.194 * cos(a), 0.177 * sin(a)
            y = 0.653 + 0.084 * sin(j * 6.017)
            m.fut((0, 0.119, 0), (x, y, z), 0.014, 0.016, CHENE, BOIS, 8)
            m.fut((x * 0.92, y - 0.061, z * 0.92), (x, y, z), 0.021, 0.022, BRONZE, LAITON, 8)
            m.fut((x, y, z), (x * 1.14, y + 0.089, z * 1.14), 0.023, 0.009, POTS[j % 7], TERRE, 7)
    for i in range(7):
        with m.repere(-1.422 + 0.431 * i, 0, -0.364):
            teinture(m, POTS[i])
            m.couronne(0, 0.202, 0, 0.081, 0.013, POTS[i], ÉMAIL, 17)
    with m.repere(0.134, 0, 0.211):
        coupe(m, 0.349, BLANC)
    with m.repere(1.021, 0, 0.146):
        jarre(m, 0.581, 0, INDIGO, anses=True)


def peinture(d, b):
    h = b.e
    conduit(d, b, h, b.t - 0.147)
    d.repere("Pinceaux et émaux", 2.117, -3.429, h)
    d.repere("Décoration", -6.321, -2.771, h)
    m = d.lot("Emaillage", "Atelier")
    with place(d, m, 2.911, -5.283, h, 3.736, 1.58, 1.597):
        pietement(m, 3.736, 1.571, 0.882)
        with m.repere(y=0.887):
            pinceaux(m)
    installer(d, "Tabouret", (3.807, h, -3.947), -0.831, (0.479, 0.824, 0.475), tabouret)
    collection(d, 5.527, -7.678, y=h, mode=1)
    carpette(m, -4.917, h + 0.013, -4.162, 5.227, 4.051, INDIGO, "daa460")
    with place(d, m, -5.464, -4.217, h, 2.913, 1.344, 1.797):
        pietement(m, 2.917, 1.344, 0.81)
        for j in range(3):
            with m.repere((j - 1) * 0.894, 0.817, 0.054, -0.714 * j):
                jarre(m, 0.759 + 0.189 * sin(j * 4.413), j, POTS[j + 2], n=39)
    with m.repere(-4.176, h + 1.721, b.f + 0.302):
        marqueterie(m, 2.938, 1.486, "8db6cd", "f4bf80", "949d5d", "48654e")
    with place(d, m, -6.33, -1.267, h, 4.132, 1.071, 1.537, pi):
        pietement(m, 4.131, 1.067, 0.874)
        for j in range(3):
            bouquet(m, (j - 1) * 1.253, 0.883, 0, 0.583 + 0.138 * cos(j), teinte=POTS[j + 3])
    pot(d, -8.631, -6.783, y=h, choix=0)
    pot(d, 8.431, -1.372, y=h, choix=1)
    d.vue("email", (0.438, h + 1.67, -3.393), (3.336, h + 1.171, -5.019), 59)
    d.vue("pinceaux", (2.029, h + 1.67, -4.079), (2.652, h + 1.21, -5.183), 56)
    d.vue("glaises", (-2.178, h + 1.67, -5.831), (-5.783, h + 1.24, -3.791), 53)
    d.vue("fleurs", (-5.374, h + 1.67, -2.899), (-5.918, h + 1.45, -1.221), 58)


def construire(cle):
    def baie(b, j, i, n, typ):
        if not b and j == 2 and i in (1, 2):
            return None
        if b == 1 and j == 2 and i in (2, 3):
            return None
        if b == 2 and j == 2 and i == 0:
            return None
        if b == 1 and j == 0 and i == 1:
            return "rideau"
        return typ

    b = Metier(
        cle,
        (-5.83, 1.963, -7.209, 1.712),
        haut=(5.793, -0.471, -1.526, 1.639),
        tons=("eed3b2", "ddb18b", "ead4ad"),
        carrelage=("ab7659", "a9684e", "ab795e", "a86853"),
        couleur=JADE,
        hublot=baie,
    )
    d = b.d
    d.plan["accueil"] = 1.309
    salle(d, b)
    tourneur(d, b)
    peinture(d, b)
    for n in (1, 2):
        for x, z in ((-6.356, -2.882), (-5.17, -6.373), (-0.817, -4.689), (3.034, -4.254), (6.811, -6.26)):
            b.lanterne(x, z, n, ton="ffdfa8", force=2.416, taille=0.461)
    return d
