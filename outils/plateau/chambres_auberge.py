"""Aménagements de l'auberge. La rue fixe les baies, la maison décide du reste."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, ÉTOFFE, ÉMAIL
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
    lit,
    tenture,
    marqueterie,
)
from charpente_logis import place, suspension, retombe
from orfevrerie_logis import cadran, astre, motif_boiserie
from objets_logis import glace, linge
from profils import tour, cercle
from salles_eglise import chaise
from vaisselle import tasse
from hotellerie import installer, lutrin, fauteuil, compagnie, GRENAT, LAGON

SAFRAN = "c37b37"
MURE = "70435a"
NORD = "435975"


def bassin(m):
    """Table de toilette, broc de faïence, bassin à filet bleu et miroir biseauté."""
    pietement(m, 1.836, 0.76, 0.841, NOYER)
    with m.repere(0, 1.644, -0.308):
        glace(m, 1.127, 1.268)
    for k in (-1, 1):
        m.bloc((0.614 * k, 1.549, -0.308), (0.132, 1.524, 0.092), NOYER, BOIS)
        m.boule((0.614 * k, 2.351, -0.309), (0.086, 0.119, 0.086), BRONZE, LAITON, 10, 5)
    with m.repere(0, 0.841, 0.044):
        tour(
            m,
            (0, 0.0, 0),
            [
                (0, 0.152),
                (0.029, 0.201),
                (0.094, 0.253),
                (0.163, 0.276),
                (0.17, 0.254),
                (0.046, 0.176),
                (0.041, 0.003),
            ],
            "e5dac0",
            ÉMAIL,
            26,
        )
        for k, r in ((0.133, 0.268), (0.151, 0.276)):
            cercle(m, (0, k, 0), r, 0.009, NORD, ÉMAIL, 28, frontal=False)
        m.couronne(0, 0.126, 0, 0.235, 0.013, "71aaa9", ÉMAIL, 24)
        vase(m, -0.503, 0, 0.064, 0.394, "3e6872", anse=True)
        with m.repere(0.586, 0.0, 0.059):
            linge(m, 0.361, 0.274, 2)
    for k in range(2):
        m.bloc((0.422 * (2 * k - 1), 0.662, 0.326), (0.794, 0.166, 0.074), CHENE, BOIS)
        m.disque(0.422 * (2 * k - 1), 0.662, 0.385, 0.033, OR, LAITON, 10, 0.053)


def poste(m, *, cartes=False):
    pietement(m, 2.044, 0.824, 0.812, CHENE)
    with m.repere(0.0, 0.813, 0.0):
        if cartes:
            itineraire(m)
        else:
            lutrin(m)
        cierge(m, 0.792, 0, -0.116, 0.365)
        vase(m, -0.692, 0, -0.031, 0.368, "397672", anse=True)
        if not cartes:
            tasse(m, 0.611, 0.169, 0.04, True)


def itineraire(m):
    """Papier déroulé et tracé décoratif. Aucune géographie supplémentaire."""
    m.bloc((0, 0.012, 0), (1.016, 0.016, 0.683), "e3cd8d", ÉTOFFE)
    for k in (-1, 1):
        for j in (0, 1):
            m.bloc((0, 0.022, (0.306 - 0.014 * j) * k), (0.928, 0.004, 0.006), NOYER, BOIS)
            m.bloc(((0.454 - 0.014 * j) * k, 0.022, 0.0), (0.007, 0.005, 0.609), NOYER, BOIS)
        rang(m, (k * 0.512, 0.057, -0.351), (k * 0.512, 0.057, 0.351), 0.048, "e5c986", ÉTOFFE, 11)
        rang(m, (k * 0.512, 0.057, -0.395), (k * 0.512, 0.057, 0.395), 0.019, BRONZE, LAITON, 8)
    for j in range(3):
        m.courbe(
            [
                (
                    -0.39 + 0.074 * i,
                    0.026,
                    0.13 * (j - 1) + 0.052 * sin(i * 1.117 + j * 0.772) + 0.037 * cos(i * 0.92 - j),
                )
                for i in range(11)
            ],
            0.005,
            ("5f8c88", "b06441", "7b7250")[j],
            BOIS,
            4,
        )
        for i in range(4):
            m.couronne(
                -0.382 + 0.178 * i + 0.06 * sin(j),
                0.028,
                (j - 1) * 0.172 + 0.045 * cos(i),
                0.022,
                0.008,
                NOYER,
                BOIS,
                5,
            )
    cercle(m, (0.329, 0.029, -0.141), 0.096, 0.006, "725438", BOIS, 24, frontal=False)
    for k in range(8):
        t = k * pi / 4
        rang(
            m,
            (0.329, 0.029, -0.141),
            (0.329 + 0.103 * cos(t), 0.029, -0.141 + 0.103 * sin(t)),
            0.006,
            NOYER,
            BOIS,
            5,
        )


def demi_ciel(m, teinte):
    """Ciel de lit en demi-lune. Crochets de rideau, drapé souple et pendentifs."""
    for k in (-1, 1):
        tour(
            m,
            (1.089 * k, 0.067, -1.154),
            [(0.0, 0.078), (0.463, 0.085), (1.781, 0.048), (2.062, 0.087), (2.323, 0.06), (2.417, 0.091)],
            NOYER,
            BOIS,
            10,
        )
        retombe(m, 1.057 * k, 0.143, 0.622, 2.205, teinte, k, passe=-0.232)
        m.poutre((1.089 * k, 2.407, -1.154), (1.089 * k, 2.407, -0.129), 0.092, CHENE)
        m.poutre((1.089 * k, 1.942, -1.154), (1.089 * k, 2.416, -0.392), 0.047, BRONZE, LAITON)
        for v in (0.0, 0.538):
            m.boule((k * 1.089, 2.414, -0.122 - v), (0.071, 0.098, 0.072), OR, LAITON, 9, 5)
    for k in range(30):
        u = (k - 14.5) / 15
        h = 2.382 - 0.172 * (1.0 - u * u) + 0.019 * cos(u * 34.8)
        m.bloc((1.097 * u, h, -0.675), (0.083, 0.039, 1.091), teinte, ÉTOFFE)
        m.bloc((1.097 * u, h - 0.067, -0.165), (0.082, 0.131, 0.037), teinte, ÉTOFFE)
        m.bloc((1.097 * u, h - 0.128, -0.145), (0.082, 0.014, 0.026), OR, LAITON)
        if k % 3 == 2:
            rang(m, (u * 1.097, h - 0.126, -0.152), (u * 1.097, h - 0.21, -0.152), 0.006, BRONZE, LAITON)
            m.boule((u * 1.097, h - 0.217, -0.152), (0.027, 0.047, 0.027), OR, LAITON, 7, 4)


def armoire(m):
    """Deux portes, dessus à doucine et poignées de cuivre suspendues."""
    m.taille_douce((0, 1.08, -0.028), (1.757, 2.126, 0.571), NOYER, BOIS)
    for v in (0.142, 2.044, 2.181):
        m.taille_douce((0, v, 0), (1.856, 0.109, 0.767), CHENE, BOIS)
    for j in (-1, 1):
        with m.repere(j * 0.412, 0.464, 0.281):
            motif_boiserie(m, 0.819, 1.546, fond="633926", embleme=False)
            with m.repere(0, 0.954, 0.16):
                astre(m, 0.199, n=6)
        m.bloc((0.413 * j, 0.318, 0.316), (0.802, 0.216, 0.063), CHENE, BOIS)
        m.disque(j * 0.406, 0.306, 0.377, 0.039, BRONZE, LAITON, 12, 0.068)
        for y in (0.894, 1.684):
            m.bloc((0.728 * j, y, 0.416), (0.248, 0.064, 0.034), BRONZE, LAITON)
        m.disque(0.161 * j, 1.157, 0.421, 0.084, BRONZE, LAITON, 6, 0.037)
        cercle(m, (0.161 * j, 1.098, 0.464), 0.067, 0.014, OR, LAITON, 15)


def chevet(m):
    pietement(m, 0.627, 0.618, 0.624, NOYER)
    cierge(m, 0.073, 0.624, -0.07, h=0.233)
    with m.repere(-0.096, 0.625, 0.102, a=0.147):
        parchemin(m, 0, 0, 0, 0.25, 0.191, ouvert=False)


def armillaire(m):
    """Sphère de laiton sur pivot. Les cercles de lecture ont trois inclinaisons."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.33),
            (0.063, 0.376),
            (0.091, 0.343),
            (0.154, 0.187),
            (0.242, 0.108),
            (0.522, 0.067),
            (0.798, 0.087),
            (0.94, 0.176),
            (1.006, 0.106),
        ],
        NOYER,
        BOIS,
        17,
    )
    for y, r in ((0.071, 0.358), (0.211, 0.153), (0.664, 0.096), (0.927, 0.156)):
        tour(m, (0, y, 0), [(0, r), (0.028, r + 0.013), (0.058, r - 0.013)], OR, LAITON, 14)
    with m.repere(0, 1.571, 0):
        m.boule((0, 0, 0), (0.183, 0.183, 0.183), "40828c", ÉMAIL, 24, 10)
        m.fut((-0.349, -0.533, 0), (0.349, 0.533, 0), 0.017, 0.015, OR, LAITON, 8)
        for j in range(6):
            a = -0.485 + 0.512 * j
            points = []
            for k in range(41):
                t = k * tau / 40
                r = 0.572 - j * 0.053
                x = r * cos(t)
                z = r * sin(t)
                points.append((x * cos(a), z * sin(a) + x * sin(a) * cos(a), z * cos(a) - x * sin(a) * sin(a)))
            m.courbe(points, 0.016 if j else 0.023, OR if j % 2 == 0 else BRONZE, LAITON, 8)
            if j in (1, 3):
                for i, p in enumerate(points[:-1:4]):
                    k = 0.024 if i % 3 else 0.047
                    m.boule(p, (k, k, k), OR if i % 3 else "a84b37", LAITON, 9, 5)
        for k in (-1, 1):
            m.boule((k * 0.358, k * 0.562, 0), (0.062, 0.066, 0.062), OR, LAITON, 9, 5)


# Chaque entrée correspond à une vraie baie du couloir. Le premier lit est du côté de la cloison du fond.
# Tête de lit, bureau, espace libre à la fenêtre et chemin de service sont contrôlés séparément.
CHAMBRES = (
    ("Les malles", "malles", LAGON, ((14.827, 1.321), (18.138, 1.321))),
    ("La liseuse", "liseuse", MURE, ((19.317, 1.878),)),
    ("La chambre d’ambre", "ambre", SAFRAN, ((17.428, 2.117),)),
    ("Les trois lits", "trois", NORD, ((13.467, 1.321), (16.993, 1.321), (20.524, 1.321))),
    ("Les astres", "astres", NORD, ((14.272, 1.878),)),
    ("Le lit à ciel", "ciel", GRENAT, ((17.368, 2.117),)),
    ("L’alcôve", "alcove", MURE, ((18.754, 2.117),)),
    ("La chambre des cartes", "cartes", LAGON, ((13.749, 1.878),)),
)


def chambres(d, premier, second):
    m = d.lot("Appartements", "Logis")
    for i, (nom, cle, ton, couchages) in enumerate(CHAMBRES):
        h = (premier, second)[i // 4]
        s = 1 if i % 4 >= 2 else -1
        nord = -14.714 if i % 2 else -6.791
        jour = -6.791 if i % 2 else -0.161
        z = -10.54 if i % 2 else -3.537
        t = nord + 1.548
        # À côté du seuil, à plus d'un mètre du battant et à hauteur de marche.
        d.repere(nom, s * 12.367, z + 0.258, h)
        d.vue(cle, (s * 11.117, h + 1.67, z + 0.516), (s * 18.05, h + 1.107, nord + 2.768), 69)
        for j, (u, w) in enumerate(couchages):
            ton_lit = ton if i != 3 or j != 1 else "893f34"
            cle_lit = "Lit" + ton_lit + str(round(w * 1000))
            installer(d, cle_lit, (s * u, h, t), 0, (w + 0.061, 1.141, 2.379), lit, w, 2.351, ton_lit)
            if i in (2, 5):
                d.serie("Ciel" + ton, (s * u, h, t), 0, demi_ciel, ton)
            elif i == 6:
                d.serie(
                    "BroderieMure", (s * u, h + 1.491, nord + 0.34), 0, tenture, 2.449, 1.683, MURE, branches=6
                )
            else:
                d.serie(
                    "Etoile" + ton_lit,
                    (s * u, h + 1.839, nord + 0.205),
                    0,
                    cadran,
                    0.392,
                    fond=ton_lit,
                    variante=i % 2,
                )
            v = s * (u + (0.606 + w * 0.5) * (-1 if i in (1, 6) or i == 3 and j == 2 else 1))
            installer(d, "Chevet", (v, h, nord + 0.858), 0, (0.624, 0.767, 0.613), chevet)
            d.lumiere((v, h + 1.171, nord + 0.89), "ffc680", 3.413, 1.198, 0.791)
        # Reprise de la couleur du fil de la tenture à même le tapis.
        if i in (0, 3):
            d.serie(
                "TapisJumeaux",
                (s * 16.978, h + 0.003, nord + 2.747),
                0,
                carpette,
                0,
                0,
                0,
                8.981,
                2.578,
                "805038",
                OR,
                False,
            )
        else:
            d.serie(
                "Descente" + str(i % 2),
                (s * couchages[0][0], h + 0.003, nord + 2.337),
                0,
                carpette,
                0,
                0,
                0,
                4.627,
                3.319,
                (LAGON, GRENAT)[i % 2],
                OR,
            )
        if i in (0, 2, 5, 6):
            installer(d, "Penderie", (s * 11.255, h, nord + 1.318), -s * pi / 2, (1.853, 2.239, 0.823), armoire)
        if i in (1, 2, 4, 5, 6):
            if i == 1:
                for k in range(2):
                    installer(
                        d,
                        "Rayons",
                        (s * (12.67 + k * 2.466), h, nord + 0.547),
                        0,
                        (2.363, 2.293, 0.627),
                        etagere,
                        2.259,
                        2.246,
                        rayons=4,
                    )
            if i in (2, 5, 6):
                installer(d, "Broc", (s * 14.113, h, nord + 0.617), 0, (1.836, 2.354, 0.794), bassin)
        # Deux fauteuils et une théière ou des malles s'ouvrent vers la vue.
        if i in (1, 2, 6):
            x = s * (16.781 if i == 1 else 21.481)
            q = jour - 2.43 if i == 1 else z + 0.298
            installer(d, "TheSalon", (x, h, q), s * pi / 2, (1.631, 0.601, 0.847), compagnie)
            for k in (-1, 1):
                installer(
                    d,
                    "FauteuilGrenat",
                    (x - 0.471 * s, h, q + k * 1.516),
                    (-s * 0.234 if k < 0 else pi + s * 0.259),
                    (0.865, 1.237, 0.805),
                    fauteuil,
                    GRENAT,
                )
        if i in (0, 3, 7):
            for j in range(3 if not i else 1):
                u = 12.021 + 3.173 * j if i != 7 else 17.658
                installer(
                    d,
                    "Commode",
                    (s * u, h, jour - 0.858),
                    pi + 0.107 * sin(4.18 * j + i),
                    (1.264, 0.633, 0.797),
                    coffre,
                    1.264,
                    0.633,
                    0.797,
                )
                if i == 0 and j == 1:
                    d.serie("Linge", (s * u, h + 0.635, jour - 0.858), pi, linge)
        if i in (0, 1, 3, 5, 7):
            u = (21.535, 13.412, None, 17.474, None, 13.527, None, 17.273)[i]
            fond = i in (0, 7)
            q = nord + 0.751 if fond else jour - 0.752
            a = 0 if fond else pi
            installer(
                d,
                "Cartographe" if i == 7 else "Bureau",
                (s * u, h, q),
                a,
                (2.038, 0.836, 0.831),
                poste,
                cartes=(i == 7),
            )
            installer(
                d,
                "Chaise1",
                (s * u + 0.069, h, q + (0.856 if fond else -0.85)),
                a - 0.122,
                (0.458, 1.045, 0.468),
                chaise,
                True,
            )
            if i in (3, 7):
                with m.repere(s * u, h + 1.768, q + (-0.524 if fond else 0.527), a):
                    marqueterie(m, 2.108, 0.943, "4c6981", "f9d99b", "929150", "42493a", clocher=i != 7)
        if i in (4, 7):
            x = s * 21.659
            q = -1.52 if i == 4 else -12.947
            installer(d, "Armillaire", (x, h, q), 0.469 * s, (0.827, 2.154, 0.827), armillaire)
            if i == 4:
                installer(
                    d, "Cartographe", (s * 18.523, h, nord + 0.741), 0, (2.038, 0.828, 0.836), poste, cartes=True
                )
                installer(d, "Chaise1", (s * 18.35, h, nord + 1.577), 0.107, (0.459, 1.087, 0.471), chaise, True)
                with m.repere(s * 19.107, h + 1.634, nord + 0.213):
                    marqueterie(m, 2.713, 1.179, "41416e", "c0d8ec", "54616b", "304253", clocher=False)
                d.vue("anneaux", (s * 19.648, h + 1.67, q - 0.853), (x, h + 1.443, q), 47)
            else:
                installer(
                    d,
                    "Rayons",
                    (s * 20.982, h, jour - 0.513),
                    pi,
                    (2.363, 2.293, 0.627),
                    etagere,
                    2.259,
                    2.246,
                    rayons=4,
                )
                d.vue("papier", (s * 16.605, h + 1.67, nord + 2.077), (s * u, h + 1.014, nord + 0.75), 52)
        if i == 5:
            installer(
                d,
                "FauteuilGrenat",
                (s * 20.864, h, jour - 1.53),
                -2.298,
                (0.865, 1.237, 0.805),
                fauteuil,
                GRENAT,
            )
            with place(d, m, s * 20.613, jour - 0.657, h, 2.043, 0.688, 0.812, pi):
                pietement(m, 2.043, 0.683, 0.81)
                bouquet(m, 0.55, 0.813, -0.005, 0.517, teinte="446668")
                parchemin(m, -0.391, 0.814, 0.042, 0.431, 0.323)
            d.vue("drapes", (s * 19.546, h + 1.67, nord + 5.046), (s * 17.186, h + 1.232, nord + 1.268), 58)
        suspension(
            d,
            s * 16.55,
            z + 0.426,
            h + 2.239,
            h + 2.899,
            taille=0.464,
            teinte="ffca8d",
            rayon=6.573,
            niveau=2.077,
        )
        d.lumiere((s * 21.989, h + 1.532, z), "c0e0ec", 5.635, 2.182)
        d.lumiere((s * 12.166, h + 2.15, z + 0.594), "ffdfa1", 3.849, 1.348)
        if not i % 2:
            d.lumiere((s * 16.8, h + 1.573, -1.276), "f3e7cb", 4.648, 1.477)


def galeries(d, premier, second):
    # Le bout des deux escaliers reste dégagé. L'office du linge est au premier.
    for i, y in enumerate((premier, second)):
        for s in (-1, 1):
            d.serie(
                "Broderie" + str(i),
                (s * 4.692, y + 1.517, -20.218),
                0,
                tenture,
                1.534,
                1.619,
                [GRENAT, LAGON][i],
                branches=8,
            )
        d.lumiere((0, y + 1.374, -19.552), "f1d8ae", 3.992, 1.328)
        u = 21.51 if i == 0 else -21.382
        q = -15.513 if not i else -19.47
        installer(d, "Commode", (u, y, q), pi * (1 - i), (1.264, 0.633, 0.797), coffre, 1.264, 0.633, 0.797)
        d.serie("Linge", (u, y + 0.635, q), pi * (1 - i), linge)
        d.serie(
            "TapisPalier" + str(i),
            (0.0, y + 0.004, -17.688),
            0,
            carpette,
            0,
            0,
            0,
            8.976,
            1.712,
            (GRENAT, LAGON)[i],
            OR,
        )
        if i:
            installer(
                d,
                "BanquetteSalon",
                (-14.647, y, -15.474),
                pi,
                (2.172, 1.237, 0.831),
                fauteuil,
                LAGON,
                largeur=2.172,
            )
            installer(d, "TheSalon", (-14.647, y, -16.907), pi, (1.631, 0.601, 0.847), compagnie)
            for k in (-1, 1):
                installer(
                    d,
                    "Rayons",
                    (-14.647 + k * 3.32, y, -15.278),
                    pi,
                    (2.363, 2.293, 0.627),
                    etagere,
                    2.259,
                    2.246,
                    rayons=4,
                )
            suspension(d, -14.643, -17.521, second + 2.357, second + 2.902, niveau=2.018, rayon=5.381)
            d.vue("palier", (-10.172, y + 1.67, -18.669), (-15.247, y + 1.523, -15.974), 67)
