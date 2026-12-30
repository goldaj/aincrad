"""Objets sans propriétaire pour les petites boutiques. Unité en mètre, face vers +z."""

from math import pi, tau, sin, cos
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, LAMPE, CUIVRE
from mobilier_interieur import CHENE, OR, NOYER, BRONZE, rang, vase, pietement, parchemin
from profils import tour, cercle
from hotellerie import clef

VELIN = "d7b889"
GLACURE = ("476d6d", "e5cc98", "a6583c", "638ca0", "657654", "cfaa7f")
ENCRES = ("924632", "315463", "7c2d30", "ae7734", "497368", "513539")
SAUGE = "486359"


def recueil(m, w=0.286, prof=0.374, e=0.061, ton=SAUGE):
    m.taille_douce((0, e * 0.5, 0), (w * 0.92, e * 0.806, prof * 0.963), VELIN, ÉTOFFE, coupe=0.012)
    for y in (0.057 * e, 0.944 * e):
        m.taille_douce((0, y, 0), (w, e * 0.118, prof), ton, BOIS, coupe=0.013)
    m.fut(
        (-w * 0.493, e * 0.5, -prof * 0.49),
        (-w * 0.493, e * 0.5, prof * 0.49),
        0.499 * e,
        0.499 * e,
        ton,
        ÉTOFFE,
        11,
    )
    for t in (-0.43, -0.315, 0.166, 0.447):
        m.fut(
            (-w * 0.493, e * 0.5, (t - 0.012) * prof),
            (-w * 0.493, e * 0.5, (t + 0.012) * prof),
            e * 0.523,
            e * 0.523,
            OR,
            LAITON,
            11,
        )
    for s in (-1, 1):
        m.bloc((s * w * 0.429, e + 0.001, 0), (0.005, 0.003, prof * 0.909), OR, LAITON)
        m.bloc((0, e + 0.001, s * prof * 0.427), (w * 0.901, 0.003, 0.004), OR, LAITON)
    m.couronne(0, e + 0.003, 0.0, 0.068, 0.005, BRONZE, LAITON, 8)
    m.couronne(0, e + 0.006, 0.0, 0.055, 0.005, ton, ÉMAIL, 8)


def pile(m, n, depart=0):
    v = 0
    for i in range(n):
        h = 0.057 + 0.033 * ((i + depart) % 4) * 0.36
        with m.repere(0.021 * sin(i * 3.47), v, 0, pi * 0.5 + 0.188 * sin(i * 1.911)):
            recueil(
                m,
                0.281 + 0.012 * (n - i),
                0.407 + 0.06 * cos(0.41 + i * 1.527),
                h,
                ENCRES[(depart + i) % len(ENCRES)],
            )
        v += h + 0.005


def tapis_roule(m, r, h, ton):
    m.fut((0, 0, 0), (0, h, 0), r, r, ton, ÉTOFFE, 17)
    for k in (0, 1):
        for v, t in ((0.049, VELIN), (0.133, NOYER), (0.191, VELIN)):
            y = v if not k else h - v
            m.couronne(0, y, 0, r + 0.008, 0.034 if t == NOYER else 0.014, t, ÉTOFFE, 17)
        y = 0.282 if not k else h - 0.282
        m.couronne(0, y, 0, r + 0.007, 0.067, CHENE, BOIS, 17)
    for i in range(8):
        t = tau * i / 8
        with m.repere(r * sin(t), h * 0.5, r * cos(t), -t):
            for s in (-1, 1):
                m.face(
                    [(-r * 0.324, 0, 0.006), (0, 0.22 * s, 0.009), (r * 0.324, 0, 0.006), (0, 0.083 * s, 0.017)],
                    VELIN,
                    ÉTOFFE,
                )
    for i in range(3):
        cercle(m, (0, h + 0.003, 0), r * (0.317 + i * 0.264), 0.006, VELIN, ÉTOFFE, n=16, frontal=False, pans=4)
    m.couronne(0, h + 0.003, 0, 0.041, 0.013, NOYER, BOIS, 11)


def coffre_tapis(m, variant):
    for i in range(4):
        for j in range(2):
            h = 1.647 + 0.302 * cos(i * 0.634 + j * 2.761 + variant)
            with m.repere((i - 1.5) * 0.367, 0, (j - 0.5) * 0.366):
                tapis_roule(m, 0.171, h, ENCRES[(i + 3 * j + variant) % 6])
    for s in (-1, 1):
        for v in (0.084, 0.296, 0.511, 0.728):
            m.bloc((0, v, s * 0.382), (1.541, 0.149, 0.046), CHENE, BOIS)
            m.bloc((s * 0.758, v, 0), (0.057, 0.15, 0.781), CHENE, BOIS)
        for k in (-1, 1):
            m.bloc((s * 0.724, 0.433, k * 0.393), (0.068, 0.872, 0.068), NOYER, BOIS)
            m.disque(s * 0.724, 0.756, k * 0.433, 0.019, BRONZE, LAITON, 7, 0.034)


def balance(m):
    """Trébuchet à fléau. Les deux plateaux sont suspendus à leurs trois chaînettes."""
    m.taille_douce((0, 0.047, 0), (1.067, 0.095, 0.462), NOYER, BOIS, coupe=0.059)
    tour(
        m,
        (0, 0.082, 0),
        [
            (0, 0.111),
            (0.062, 0.077),
            (0.102, 0.043),
            (0.569, 0.027),
            (0.644, 0.056),
            (0.684, 0.033),
            (0.737, 0.031),
        ],
        BRONZE,
        LAITON,
        12,
    )
    m.boule((0, 0.846, 0), (0.047, 0.071, 0.047), OR, LAITON, 11, 6)
    m.poutre((-0.431, 0.738, 0), (0.431, 0.706, 0), 0.044, BRONZE, LAITON)
    m.disque(0, 0.727, 0.036, 0.049, OR, LAITON, 11, 0.029)
    for s in (-1, 1):
        x = s * 0.375
        y = 0.287 - 0.019 * s
        tour(
            m,
            (x, y, 0),
            [
                (0, 0.019),
                (0.017, 0.119),
                (0.049, 0.179),
                (0.081, 0.188),
                (0.071, 0.164),
                (0.033, 0.087),
                (0.023, 0.008),
            ],
            OR,
            LAITON,
            22,
        )
        for i in range(3):
            t = tau * i / 3
            rang(
                m,
                (x, 0.726 - 0.015 * s, 0.0),
                (x + 0.177 * cos(t), y + 0.061, 0.177 * sin(t)),
                0.006,
                BRONZE,
                LAITON,
                6,
            )
        for j in range(4):
            u, v = 0.061 * cos(j * 2.41), 0.066 * sin(j * 2.41)
            m.couronne(x + u, y + 0.048, v, 0.038, 0.023, OR if s == 1 else "969788", LAITON, 12)
        cercle(m, (x, 0.714 - 0.016 * s, 0), 0.033, 0.008, OR, n=12)
        m.couronne(s * 0.277, 0.146, -0.137, 0.036, 0.086, BRONZE, LAITON, 10)
        m.couronne(s * 0.277, 0.197, -0.137, 0.022, 0.031, OR, LAITON, 10)


def cles(m):
    m.taille_douce((0, 0.287, 0), (1.089, 0.597, 0.061), SAUGE, BOIS)
    for i in range(7):
        x = (i - 3) * 0.142
        for j in range(2):
            if (i, j) in ((1, 1), (3, 0), (5, 0)):
                continue
            y = 0.247 + j * 0.259
            m.disque(x, y, 0.067, 0.016, BRONZE, LAITON, 7, 0.112)
            with m.repere(x, y - 0.023, 0.102):
                clef(m, 0.148 + 0.034 * sin(i * 2.745 + j))
    for k in (-1, 1):
        m.bloc((k * 0.517, 0.277, 0), (0.057, 0.662, 0.126), CHENE, BOIS)
        m.poutre((k * 0.489, 0.413, -0.019), (k * 0.489, 0.003, -0.197), 0.027, CHENE)
    m.bloc((0, 0.572, 0.013), (1.136, 0.069, 0.096), NOYER, BOIS)


def oiseaux(m, h=0.538):
    """Petit objet de brocante en bronze ajouré, conservé vide."""
    r = h * 0.314
    m.couronne(0, h * 0.053, 0, r * 1.107, h * 0.106, NOYER, BOIS, 18)
    for i in range(13):
        t = tau * i / 13
        x, z = r * sin(t), r * cos(t)
        m.courbe(
            [
                (x, h * 0.077, z),
                (x, h * 0.467, z),
                (x, h * 0.641, z),
                (0.672 * x, h * 0.789, 0.672 * z),
                (0, h * 0.851, 0),
            ],
            h * 0.009,
            BRONZE,
            LAITON,
            5,
            lisser=True,
        )
    for t in (0.086, 0.163, 0.623):
        cercle(m, (0, h * t, 0), r, h * 0.017, OR, n=18, frontal=False, pans=5)
    cercle(m, (0, h * 0.938, 0), h * 0.078, h * 0.014, OR, n=13)
    for k in (-1, 1):
        m.fut((k * r * 0.481, h * 0.841, 0), (k * r * 0.481, h * 0.414, 0), 0.004, 0.004, OR, LAITON, 5)
    m.poutre((-r * 0.577, h * 0.414, 0), (r * 0.577, h * 0.414, 0), 0.011, CHENE)


def aiguiere(m, h, ton, variant):
    """Cuivre au ventre martelé ou faïence à deux anses. Pied et col polis."""
    r = h * (0.291 + 0.045 * (variant % 2))
    mat = CUIVRE if variant % 2 else ÉMAIL
    tour(
        m,
        (0, 0, 0),
        [
            (0, r * 0.604),
            (h * 0.059, r * 0.697),
            (h * 0.137, r * 0.531),
            (h * 0.246, r * 0.842),
            (h * 0.398, r),
            (h * 0.516, r * 0.961),
            (h * 0.687, r * 0.511),
            (h * 0.798, r * 0.423),
            (h * 0.884, r * 0.636),
            (h * 0.965, r * 0.581),
            (h, r * 0.723),
            (h * 0.988, r * 0.6),
            (h * 0.922, r * 0.491),
        ],
        ton,
        mat,
        18,
        nuance=0.077,
    )
    for y, k in ((0.04, 0.677), (0.47, 0.994), (0.713, 0.491), (0.984, 0.679)):
        cercle(m, (0, h * y, 0), r * k, h * 0.017, OR, n=18, frontal=False, pans=5)
    m.couronne(0, 0.945 * h, 0, r * 0.525, 0.019, NOYER, BOIS, 13)
    for s in (-1, 1):
        m.courbe(
            [
                (s * r * 0.574, h * 0.853, 0.0),
                (s * r * 0.977, h * 0.879, 0),
                (s * r * 1.325, h * 0.794, 0),
                (s * r * 1.313, h * 0.614, 0),
                (s * r * 0.949, h * 0.462, 0),
            ],
            0.036 * h,
            BRONZE,
            LAITON,
            7,
            lisser=True,
        )
    for j in range(10):
        t = tau * j / 10
        with m.repere(sin(t) * r, 0.404 * h, cos(t) * r, -t):
            m.disque(0, 0, 0, 0.041 * h, OR, LAITON, 4, h * 0.036)


def atelier_livres(m, mode):
    pietement(m, 3.126, 1.436, 0.883, NOYER)
    with m.repere(0, 0.889, 0):
        m.bloc((0.0, 0.008, 0), (1.479, 0.011, 1.442), ENCRES[mode], ÉTOFFE)
        for k in (-1, 1):
            m.bloc((k * 0.667, 0.019, 0), (0.016, 0.01, 1.446), VELIN, ÉTOFFE)
            m.bloc((0, -0.116, k * 0.719), (1.479, 0.263, 0.019), ENCRES[mode], ÉTOFFE)
            for i in range(3):
                with m.repere((1.077 + 0.137 * cos(i * 7.139)) * k, 0.001, (i - 1) * 0.471):
                    pile(m, 2 + (i * 3 + k + mode) % 5, (i + 2 + mode) % 6)
            with m.repere(0.018 * k, 0.021, 0.339 * k, (-0.113 if k == 1 else pi + 0.079)):
                parchemin(m, 0, 0, 0, 0.498, 0.343, enluminure=True)
        for j in range(4):
            with m.repere(-0.559, 0.033, (j - 1.6) * 0.316):
                recueil(m, 0.219, 0.291, 0.049, ENCRES[j])
        with m.repere(0.453, 0.028, -0.028):
            oiseaux(m)


def cuivres(m, mode):
    pietement(m, 3.089, 1.436, 0.849, CHENE)
    m.taille_douce((0, 0.948, 0), (2.901, 0.179, 0.483), NOYER, BOIS)
    for j in range(5):
        h = 0.374 + 0.39 * (0.48 + 0.515 * sin(j * 2.813 + mode))
        var = (j + mode) % 2
        with m.repere((j - 2) * 0.556, 1.042, 0, 0.1 * cos(j)):
            aiguiere(m, h, "a9572d" if var else GLACURE[j], var)
    for s in (-1, 1):
        for j in range(8):
            x = (j - 3.5) * 0.381
            z = s * 0.469
            v = GLACURE[(j + mode + 2 + s) % 6]
            if j % 3 == 0:
                vase(m, x, 0.852, z, 0.331, v, anse=True, n=11)
            else:
                for i in range((j * 2 + mode) % 4 + 1):
                    y = 0.854 + i * 0.046
                    tour(
                        m,
                        (x, y, z),
                        [
                            (0, 0.06),
                            (0.02, 0.07),
                            (0.046, 0.124),
                            (0.106, 0.151),
                            (0.104, 0.132),
                            (0.051, 0.097),
                            (0.024, 0.03),
                        ],
                        v if i % 2 else VELIN,
                        ÉMAIL,
                        13,
                    )
                    cercle(m, (x, y + 0.107, z), 0.14, 0.005, BRONZE, n=13, frontal=False, pans=4)
                    m.couronne(x, y + 0.031, z, 0.061, 0.013, v, ÉMAIL, 12)


def damier(m):
    """Plateau de bois précieux posé sur sa table. Jeu d'alignement d'atelier, sans interaction."""
    pietement(m, 1.701, 1.462, 0.791, NOYER)
    with m.repere(y=0.798):
        m.taille_douce((0, 0.034, 0), (1.253, 0.074, 1.253), BRONZE, LAITON, coupe=0.056)
        for i in range(8):
            for j in range(8):
                x, z = (i - 3.5) * 0.143, (j - 3.5) * 0.143
                m.bloc((x, 0.081, z), (0.14, 0.039, 0.14), SAUGE if (i + j) % 2 else VELIN, BOIS)
                if (i, j) in (
                    (0, 6),
                    (1, 3),
                    (3, 3),
                    (1, 7),
                    (4, 7),
                    (3, 6),
                    (4, 6),
                    (6, 6),
                    (7, 6),
                    (7, 4),
                    (1, 0),
                    (3, 0),
                    (4, 0),
                    (0, 1),
                    (3, 1),
                    (4, 3),
                    (5, 4),
                    (6, 2),
                    (7, 1),
                    (2, 2),
                ):
                    h = 0.097 + 0.046 * ((i + j) % 4)
                    couleur = "8e3021" if j >= 4 and i != 5 or (i, j) == (1, 3) else "f1d8a1"
                    tour(
                        m,
                        (x, 0.099, z),
                        [
                            (0, 0.043),
                            (h * 0.26, 0.044),
                            (h * 0.46, 0.031),
                            (h * 0.618, 0.022),
                            (h * 0.725, 0.028),
                            (h * 0.827, 0.019),
                        ],
                        couleur,
                        BOIS,
                        9,
                    )
                    m.boule((x, 0.1 + h * 0.876, z), (0.033, 0.041, 0.033), couleur, BOIS, 9, 5)
                    m.couronne(x, 0.106 + h * 0.579, z, 0.027, 0.009, OR, LAITON, 10)
        for s in (-1, 1):
            m.bloc((s * 0.702, 0.009, 0), (0.136, 0.022, 1.116), SAUGE, ÉTOFFE)
            for j in range(6):
                m.couronne(
                    s * 0.704, 0.041, (j - 2.5) * 0.183, 0.044, 0.063, "8e3021" if s == 1 else VELIN, BOIS, 11
                )


def lanterne_pied(m, ton, he=1.657):
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.322),
            (0.049, 0.34),
            (0.104, 0.231),
            (0.244, 0.081),
            (0.41, 0.049),
            (he - 0.691, 0.035),
            (he - 0.336, 0.068),
            (he - 0.181, 0.173),
        ],
        NOYER,
        BOIS,
        14,
    )
    for v in (0.108, 0.223, he - 0.41, he - 0.191):
        m.couronne(0, v, 0, 0.098 if v not in (0.108, he - 0.191) else 0.237, 0.039, BRONZE, LAITON, 14)
    tour(
        m,
        (0, he, 0),
        [(-0.232, 0.189), (-0.143, 0.297), (0.143, 0.297), (0.229, 0.184)],
        ton,
        LAMPE,
        12,
        boucher=True,
    )
    for v, r in ((-0.23, 0.187), (-0.147, 0.301), (0.144, 0.301), (0.23, 0.184)):
        cercle(m, (0, he + v, 0), r, 0.019, BRONZE, n=12, frontal=False)
    for i in range(12):
        t = tau * i / 12
        m.courbe(
            [
                (r * sin(t), he + y, r * cos(t))
                for y, r in ((-0.238, 0.191), (-0.147, 0.296), (0.144, 0.299), (0.233, 0.197))
            ],
            0.012,
            OR,
            LAITON,
            5,
        )
    m.boule((0, he + 0.267, 0), (0.083, 0.138, 0.083), BRONZE, LAITON, 12, 7)


def tapis_mural(m, ton, fil, *, pans=3):
    """Petit tapis noué. Un seul lé avec les coutures et les franges prises sur l'envers."""
    largeur = pans * 0.611 + 0.298
    h = 1.719
    m.fut(
        (-largeur * 0.5 - 0.179, 1.804, -0.021),
        (largeur * 0.5 + 0.179, 1.804, -0.021),
        0.036,
        0.036,
        BRONZE,
        LAITON,
        10,
    )
    for k in (-1, 1):
        m.boule((k * (largeur * 0.5 + 0.197), 1.804, -0.021), (0.083, 0.067, 0.067), OR, LAITON, 10, 5)
        m.bloc((k * (largeur * 0.5 + 0.096), 1.796, -0.128), (0.044, 0.075, 0.248), NOYER, BOIS)
        for t in (0.0, 0.068):
            m.bloc((k * (largeur * 0.5 - 0.039 - t), h * 0.5, 0.014), (0.026, h, 0.009), fil, ÉTOFFE)
            m.bloc((0, h * 0.5 + k * (h * 0.5 - 0.039 - t), 0.014), (largeur, 0.026, 0.009), fil, ÉTOFFE)
    m.bloc((0, h * 0.5, -0.009), (largeur, h, 0.033), ton, ÉTOFFE)
    for i in range(2 * pans + 1):
        x = (i - pans) * (largeur - 0.162) / pans * 0.5
        m.bloc((x, 1.738, 0.009), (0.091, 0.221, 0.029), ton, ÉTOFFE)
        m.bloc((x, 1.84, -0.016), (0.091, 0.027, 0.113), ton, ÉTOFFE)
    for j in range(pans):
        u = (j - (pans - 1) * 0.5) * 0.611
        for k in (-1, 1):
            for i in range(0 if k == 1 else 1, 8):
                x = u + 0.033 * i * k
                e = 0.067 * (8 - i)
                m.bloc((x, 0.836, 0.023), (0.039, e * 2, 0.011), fil, ÉTOFFE)
                if i < 6:
                    m.bloc((x, 0.836, 0.031), (0.039, e * 2 - 0.288, 0.007), ton, ÉTOFFE)
                if i < 3:
                    m.bloc((x, 0.836, 0.037), (0.039, e * 2 - 0.651, 0.008), fil, ÉTOFFE)
            for i in range(5):
                m.disque(u + k * 0.258, 0.38 + i * 0.251, 0.031, 0.039, fil, ÉTOFFE, 4, 0.015)
    for i in range(11 * pans):
        x = largeur * ((i + 0.5) / (11 * pans) - 0.5)
        rang(m, (x, 0.018, 0), (x + 0.013, -0.089 - 0.027 * sin(i * 1.214), 0.022), 0.013, fil, ÉTOFFE, 5)
