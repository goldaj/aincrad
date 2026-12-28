"""Devantures de la Cité, mesurées depuis le nu extérieur de la façade.

Le rez-de-chaussée des commerces est en retrait de 41 cm. Les étagères
et les produits occupent cette profondeur sans modifier les emprises de rue.
"""

from math import cos, sin, pi, tau
from typing import NamedTuple

from maillage import BOIS, GRÈS, ÉTOFFE, ÉMAIL, LAITON, FER, PATE, FRUIT, VITRE, melange
from bati_formes import CALCAIRE, CHENE, CHATAIGNE, NOYER, OMBRE, BRONZE, OR, IVOIRE, FER_NOIR
from bati_maisons import console, store, enseigne
from bati_bourgs import carafe, lucarne, toit_contre
from bati_terrasse import volumes

RETRAIT = 0.41


class Rue(NamedTuple):
    metier: str
    niveaux: int
    toit: str
    hausse: float
    coupe: float
    rez: float
    enduit: str
    peinture: str
    volets: str
    toile: str
    # Position en travées depuis la porte, nombre de travées et
    # contenu des vitrines. Les travées inutilisées gardent leurs volets.
    boutiques: tuple
    # Modèle de couverture de chaque boutique en partant de la gauche.
    auvents: tuple


# Les adresses nommées ont une largeur, un toit et une parcelle spécifiques.
# Les teintes et associations de métiers sont des choix de l'atelier.
RUES = (
    Rue(
        "Cadran",
        2,
        "ardoise",
        4.66,
        0,
        3.98,
        "f6dfa6",
        "2b7471",
        "347669",
        "287777",
        ((-1.5, 2, "Cadran"), (1, 1, "Cuivre")),
        ("ardoise", "toile"),
    ),
    Rue(
        "Pain",
        3,
        "rouge",
        4.19,
        3.669,
        3.739,
        "fce1c3",
        "943b24",
        "b45041",
        "be4830",
        ((1.5, 2, "Pain"),),
        ("toile",),
    ),
    Rue(
        "Drap",
        2,
        "pots",
        3.688,
        1.76,
        3.822,
        "f7dbb2",
        "524865",
        "774354",
        "935272",
        ((-2, 1, "Drap"), (1.5, 2, "Drap")),
        ("nu", "toile"),
    ),
    Rue(
        "Poterie",
        3,
        "pale",
        4.49,
        0,
        3.855,
        "f4e3bf",
        "9f4f34",
        "476968",
        "c27038",
        ((-1.5, 2, "Poterie"), (1.5, 2, "Poterie")),
        ("pots", "nu"),
    ),
    Rue(
        "Livre",
        2,
        "rouge",
        5.121,
        0,
        3.955,
        "f7cfa0",
        "742f31",
        "99473c",
        "784744",
        ((-1, 1, "Livre"), (1.5, 2, "Livre")),
        ("nu", "ardoise"),
    ),
    Rue(
        "Fruit",
        2,
        "pots",
        4.094,
        3.916,
        3.941,
        "ffe3ab",
        "3b6544",
        "6b8641",
        "699642",
        ((-1.5, 2, "Fruit"), (2, 1, "Fruit")),
        ("toile", "toile"),
    ),
    Rue(
        "Cuivre",
        3,
        "ardoise",
        3.962,
        2.788,
        3.743,
        "e2d5bf",
        "3b5055",
        "365065",
        "457482",
        ((1.5, 2, "Cuivre"),),
        ("ardoise",),
    ),
    Rue(
        "Epices",
        2,
        "rouge",
        4.627,
        3.411,
        4.114,
        "f6d69d",
        "8e463b",
        "566b55",
        "9c3d2c",
        ((-1.5, 2, "Epices"), (1, 1, "Poterie")),
        ("toile", "nu"),
    ),
)
PRINCIPAUX = {
    "Armes": Rue(
        "Armes",
        2,
        "ardoise",
        5.33,
        0,
        3.94,
        "d7bf96",
        "32485c",
        "3d535e",
        "384f66",
        ((-1, 1, "Armes"), (1.5, 2, "Bouclier")),
        ("nu", "ardoise"),
    ),
    "Auberge": Rue(
        "Auberge",
        3,
        "rouge",
        6.35,
        10.34,
        4.21,
        "f4dfbb",
        "78372a",
        "9d5542",
        "993f32",
        ((-2.5, 2, "Auberge"), (2.5, 2, "Auberge")),
        ("toile", "toile"),
    ),
    "Occasion": Rue(
        "Occasion",
        2,
        "pots",
        4.29,
        7.99,
        3.87,
        "f5d9bb",
        "7b5734",
        "596d5b",
        "558276",
        ((-3, 1, "Cadran"), (-1, 1, "Livre"), (1.5, 2, "Cuivre"), (4, 1, "Poterie")),
        ("nu", "toile", "pots", "nu"),
    ),
}


def dessin(code):
    return RUES[int(code[3:])] if code.startswith("Rue") else PRINCIPAUX.get(code)


def seuil(m, largeur, rang, teinte=CALCAIRE):
    """Un seuil en pierre et un rang de dalles. Le dévers V3 reste inférieur à 2 cm."""
    larg = largeur + 0.791 + 0.071 * (rang % 3)
    m.bloc((0, -0.021, 0.294), (larg, 0.193, 1.082), teinte, GRÈS, dessous=False)
    if not m.pres:
        return
    m.bloc((0, 0.052, 0.779), (larg + 0.082, 0.067, 0.175), melange(teinte, 0.918), GRÈS)
    n = 3 + rang % 2
    for i in range(n):
        u = (i + 0.5 - n * 0.5) * larg / n
        m.bloc(
            (u, -0.026, 1.093),
            (larg / n - 0.018, 0.136, 0.501),
            melange(teinte, 0.878 + 0.098 * cos(i * 8.15 + rang)),
            GRÈS,
            dessous=False,
        )
    if rang % 3 != 1:
        for i in (-1, 1):
            m.bloc(
                (i * (largeur * 0.5 + 0.152), 0.169, 0.101), (0.37, 0.404, 0.489), melange(teinte, 0.784), GRÈS
            )


def baies_occupees(profil):
    """Indices entiers des baies remplacées par une devanture."""
    return {int(a + i - (n - 1) * 0.5) for a, n, _ in profil.boutiques for i in range(n)}


def couverture(m, profil, x, z, h, bois):
    """Traiter la lucarne à toutes les distances pour garder le même profil."""
    motif = profil.metier
    if motif == "Cadran":
        formes = ((0.0, 4.301, 2.57),)
    elif motif == "Pain":
        formes = ((-3.44, 2.532, 1.873), (3.44, 2.532, 1.873))
    elif motif == "Poterie":
        formes = ((x * 0.369, 3.799, 2.667),)
    elif motif == "Livre":
        formes = ((x * 0.597, 3.071, 2.251),)
    elif motif == "Epices":
        formes = ((-1.707, 3.735, 2.402),)
    elif motif == "Armes":
        formes = ((0.0, 6.913, 3.44),)
    elif motif == "Auberge":
        formes = ((-9.536, 4.123, 2.705), (0.0, 5.46, 3.17), (9.536, 4.123, 2.705))
    elif motif == "Occasion":
        formes = ((-8.72, 4.375, 2.711), (5.173, 3.673, 2.348))
    else:
        return
    for u, w, hausse in formes:
        lucarne(m, u, h - 0.304, z + 0.178, w, hausse, profil.toit, profil.volets, profil.enduit, bois)


def cadran(m, x, y, z, r, ton):
    """Petit garde-temps ouvragé, uniquement ornemental."""
    n = 18 if m.pres else 10
    m.disque(x, y, z, r, BRONZE, LAITON, n, r * 0.273)
    m.disque(x, y, z + r * 0.144, r * 0.852, ton, ÉMAIL, n, r * 0.099)
    for a, longueur in ((2.621, 0.509), (0.712, 0.778)):
        m.poutre(
            (x, y, z + r * 0.241),
            (x + r * longueur * cos(a), y + r * longueur * sin(a), z + r * 0.241),
            r * 0.107,
            OR,
            LAITON,
        )
    if m.pres:
        for j in range(12):
            a = tau * j / 12
            m.disque(
                x + r * 0.702 * cos(a),
                y + r * 0.702 * sin(a),
                z + r * 0.227,
                r * (0.087 if j % 3 == 0 else 0.038),
                IVOIRE,
                ÉMAIL,
                5,
                r * 0.072,
            )
        m.disque(x, y, z + r * 0.289, r * 0.094, IVOIRE, ÉMAIL, 6, r * 0.053)


def ecu(m, x, y, z, r, teinte):
    with m.repere(x, y, z):
        m.disque(0, 0, 0, r, BRONZE, LAITON, 14, r * 0.169)
        m.disque(0, 0, r * 0.103, r * 0.847, teinte, BOIS, 14, r * 0.08)
        if m.pres:
            m.boule((0, 0, r * 0.157), (r * 0.229, r * 0.229, r * 0.147), OR, LAITON, 8, 4)
            for i in range(7):
                a = tau * (i + 0.25) / 7
                m.poutre(
                    (r * 0.204 * cos(a), r * 0.204 * sin(a), r * 0.149),
                    (r * 0.837 * cos(a), r * 0.837 * sin(a), r * 0.149),
                    r * 0.036,
                    BRONZE,
                    LAITON,
                )
                m.disque(
                    r * 0.919 * cos(a), r * 0.919 * sin(a), r * 0.091, r * 0.038, FER_NOIR, FER, 6, r * 0.049
                )


def pavois(m, ton, largeur, hauteur):
    """Écu de bois haut et cerclé. Le pied du support est masqué par la pointe."""
    m.bloc((0, 0.301, -0.087), (0.216, 0.599, 0.227), NOYER, BOIS)
    m.bloc((0, 0.057, -0.011), (0.631, 0.114, 0.302), CHATAIGNE, BOIS)
    points = [(-0.49, 0.89), (0, 1.0), (0.49, 0.89), (0.418, 0.319), (0, 0), (-0.418, 0.319)]
    with m.repere(0, 0.087, 0.03):
        for k, z, t, matiere in ((1.0, 0.012, BRONZE, LAITON), (0.875, 0.039, ton, BOIS)):
            m.face([(x * largeur * k, (y * k + (1 - k) * 0.58) * hauteur, z) for x, y in points], t, matiere)
        for (x, y), (xx, yy) in zip(points, points[1:] + points[:1]):
            m.poutre(
                (x * largeur, y * hauteur, 0.007), (xx * largeur, yy * hauteur, 0.007), 0.053, BRONZE, LAITON
            )
        for j in (0.32, 0.57):
            for s in (-1, 1):
                m.poutre(
                    (s * 0.282 * largeur, j * hauteur, 0.062),
                    (0, (j + 0.161) * hauteur, 0.062),
                    0.046,
                    IVOIRE,
                    ÉMAIL,
                )
        m.disque(0, 0.844 * hauteur, 0.068, 0.079, OR, LAITON, 6, 0.04)


def lame(m, x, y, z, longueur, ton):
    """Lame exposée sur râtelier, garde de cuivre, poignée gainée."""
    with m.repere(x, y, z):
        m.fut((0, 0, 0), (0, 0.241 * longueur, 0), 0.041 * longueur, 0.048 * longueur, ton, BOIS, 7)
        m.couronne(0, 0.057 * longueur, 0, 0.067 * longueur, 0.064 * longueur, BRONZE, LAITON, 7)
        m.bloc((0, 0.251 * longueur, 0), (0.279 * longueur, 0.048 * longueur, 0.127 * longueur), OR, LAITON)
        for k in (-1, 1):
            m.face(
                [
                    (0, 0.264 * longueur, 0.037 * longueur),
                    (k * 0.051 * longueur, 0.264 * longueur, 0),
                    (k * 0.027 * longueur, 0.864 * longueur, 0),
                    (0, longueur, 0),
                ],
                "becfd4" if k == 1 else "7798a2",
                FER,
            )
        m.poutre((0, 0.303 * longueur, 0), (0, 0.792 * longueur, 0), 0.018 * longueur, FER_NOIR, FER)


def reserves(m, ton, largeur, rang):
    """Petit coffre sur un comptoir, cerclé de cuivre."""
    m.bloc((0, 0.139, 0), (largeur, 0.278, 0.377), ton, BOIS)
    m.bloc((0, 0.281, 0), (largeur + 0.023, 0.074, 0.407), melange(ton, 1.116), BOIS)
    for k in (-1, 1):
        m.bloc((k * largeur * 0.326, 0.191, 0), (0.039, 0.261, 0.421), BRONZE, LAITON)
    if m.pres:
        m.disque(0, 0.194, 0.201, 0.065, OR, LAITON, 7, 0.032)
        if rang % 2:
            m.bloc((0, 0.342, 0.026), (0.294, 0.049, 0.069), BRONZE, LAITON)


def panneau_livre(m, ton, i):
    tons = (ton, "c87530", "344e4f", "784339", "9c9150", "405970")
    if i % 2:
        volumes(m, 0.181, 0, 0.003, 0.519, 4, tons)
        volumes(m, -0.271, 0, -0.034, 0.299, 2, tons[::-1])
        return
    for s in (-1, 1):
        m.bloc((s * 0.423, 0.123, 0), (0.064, 0.245, 0.331), NOYER, BOIS)
    for k in range(7):
        u = (k - 3) * 0.111
        h = 0.367 + 0.078 * cos(k * 4.183 + i)
        m.bloc((u, h * 0.5, -0.007), (0.106, h, 0.291), tons[(k + i) % 6], ÉTOFFE)
        m.bloc((u, h - 0.017, -0.015), (0.077, 0.038, 0.235), IVOIRE, ÉTOFFE)
        for t in (0.157, 0.712):
            m.bloc((u, h * t, 0.143), (0.089, 0.013, 0.033), OR, LAITON)


def paniere(m, choix, i):
    """Une corbeille basse. La marchandise reste dans la découpe des vitres."""
    m.bloc((0, 0.046, 0), (1.122, 0.093, 0.396), CHENE, BOIS)
    m.bloc((0, 0.128, 0.189), (1.165, 0.112, 0.052), CHATAIGNE, BOIS)
    for s in (-1, 1):
        m.bloc((s * 0.552, 0.14, 0), (0.048, 0.145, 0.419), NOYER, BOIS)
    if choix == "Pain":
        for j in range(3):
            u = (j - 1) * 0.339
            v = 0.042 * sin(i * 7.14 + j)
            m.boule((u, 0.184, v), (0.167, 0.123, 0.136), "dc9452" if (j + i) % 2 else "efb66a", PATE, 8, 4)
            for k in (-1, 1):
                m.poutre(
                    (u + k * 0.043 - 0.025, 0.297, v - 0.051),
                    (u + k * 0.043 + 0.026, 0.293, v + 0.048),
                    0.023,
                    "ffe4ad",
                    PATE,
                )
    else:
        ton = ("bc3728", "91af4d", "d7b349", "80424a", "cb6141", "df8930")[i % 6]
        for j in range(15):
            u = (j % 5 - 2) * 0.191 + (0.076 if j >= 10 else 0)
            v = (j // 5 - 0.5) * 0.162 if j < 10 else 0.006
            h = 0.183 if j < 10 else 0.313
            m.boule(
                (u, h + 0.015 * sin(4.44 * j), v),
                (0.098, 0.096, 0.094),
                melange(ton, 1 + 0.119 * cos(j * 2.83)),
                FRUIT,
                6,
                3,
            )


def metier(m, quoi, ton, i, cote):
    """Un groupe de produits. Varier hauteurs et rythmes depuis le seuil."""
    tons = ("367579", "be7739", "e4b75c", "984437", "5d6389", "e8d29a", "65885b")
    if not m.pres:
        m.bloc((0, 0.138, 0), (0.86 if i % 2 else 1.08, 0.263 if i % 2 else 0.368, 0.27), tons[i % 7], BOIS)
        return
    if quoi == "Cadran":
        if i % 3 == 2:
            reserves(m, NOYER, 0.788, i)
        else:
            r = 0.368 if i % 2 else 0.283
            m.bloc((0, 0.079, 0), (0.867, 0.158, 0.333), CHENE, BOIS)
            m.bloc((0, 0.34, 0), (0.459, 0.479, 0.211), NOYER, BOIS)
            cadran(m, 0, r + 0.1, 0.084, r, ton)
    elif quoi in ("Pain", "Fruit"):
        paniere(m, quoi, i + 3 * (cote > 0))
    elif quoi == "Drap":
        if i % 3 == 2:
            for j in range(5):
                x = (j - 2) * 0.205
                h = 0.477 + 0.101 * sin(5.15 * j)
                m.couronne(x, h * 0.5, 0, 0.105, h, tons[(i + j) % 7], ÉTOFFE, 8)
                m.couronne(x, h * 0.5, 0, 0.111, 0.074, IVOIRE, ÉTOFFE, 8)
                m.couronne(x, h + 0.014, 0, 0.044, 0.069, NOYER, BOIS, 7)
        else:
            for j in range(3 + i % 2):
                with m.repere(0.03 * cos(2.81 * j), 0.069 + j * 0.131, 0, 0.052 * sin(i + j * 3.53)):
                    m.bloc((0, 0, 0), (0.894, 0.136, 0.345), tons[(i + j + 3 * (cote > 0)) % 7], ÉTOFFE)
                    m.bloc((0.149, 0, 0), (0.055, 0.142, 0.357), IVOIRE, ÉTOFFE)
    elif quoi in ("Poterie", "Epices"):
        if i % 3 == 1:
            for j in (-1, 0, 1):
                k = 1.041 if j == 0 else 0.643
                carafe(m, j * 0.326, 0, -0.023 if j == 0 else 0.055, k, tons[(2 * i + j) % 7])
        elif quoi == "Epices":
            for j in (-1, 1):
                x = j * 0.268
                m.fut((x, 0, 0), (x, 0.184, 0), 0.123, 0.221, CHATAIGNE, BOIS, 8)
                m.fut(
                    (x, 0.178, 0),
                    (x + 0.02 * j, 0.314, 0),
                    0.201,
                    0.048,
                    ("c06522", "dca328", "834526", "97a245")[(i + j) % 4],
                    PATE,
                    8,
                )
                m.couronne(x, 0.118, 0, 0.193, 0.033, BRONZE, LAITON, 8)
        else:
            for j in (-1, 1):
                x = j * 0.245
                for a in range((5 if j == 1 else 2) if i % 2 else 3):
                    m.fut(
                        (x, 0.067 * a, 0),
                        (x, 0.12 + 0.067 * a, 0),
                        0.118,
                        0.211,
                        tons[(2 * i + j) % 7],
                        ÉMAIL,
                        9,
                    )
                    m.couronne(x, 0.121 + 0.067 * a, 0, 0.216, 0.016, IVOIRE, ÉMAIL, 9)
    elif quoi == "Livre":
        panneau_livre(m, ton, i)
    elif quoi in ("Cuivre", "Bouclier"):
        if quoi == "Bouclier" and i in (0, 4):
            pavois(m, "913831" if i == 0 else "325351", 0.938 if i == 0 else 0.811, 1.154 if i == 0 else 0.978)
        elif quoi == "Bouclier" and i == 2:
            reserves(m, NOYER, 0.98, i)
            for j in (-1, 1):
                lame(m, j * 0.191, 0.246, 0, 0.752 if j == 1 else 0.583, ton)
        elif quoi == "Bouclier" or i % 2:
            m.bloc((0, 0.344, -0.051), (0.443, 0.688, 0.146), NOYER, BOIS)
            m.bloc((0, 0.059, 0), (0.584, 0.113, 0.279), CHENE, BOIS)
            ecu(m, 0, 0.537, 0.052, 0.451 if i % 3 == 0 else 0.381, ("783b2c", ton, "876132")[i % 3])
        else:
            for j in (-1, 1):
                x = j * 0.261
                m.fut((x, 0, 0), (x, 0.253, 0), 0.118, 0.182, BRONZE, LAITON, 10)
                m.fut((x, 0.247, 0), (x, 0.367, 0), 0.182, 0.103, "bb7437", LAITON, 10)
                m.couronne(x, 0.376, 0, 0.133, 0.055, OR, LAITON, 10)
                m.disque(x, 0.175, 0.153, 0.061, OR, LAITON, 7, 0.04)
    elif quoi == "Armes":
        m.bloc((0, 0.127, 0), (1.024, 0.254, 0.336), NOYER, BOIS)
        for j in (-1, 0, 1):
            lame(m, j * 0.325, 0.132, -0.012, 1.176 if j == 0 else 0.853 + 0.12 * (i % 2), ton)
    elif quoi == "Auberge":
        if i % 2:
            carafe(m, 0.067, 0, 0, 0.837, ton)
            for j in (-1, 1):
                m.fut((j * 0.307, 0, 0), (j * 0.307, 0.198, 0), 0.082, 0.116, IVOIRE, ÉMAIL, 9)
                m.couronne(j * 0.307, 0.198, 0, 0.121, 0.026, OR, LAITON, 9)
        else:
            paniere(m, "Pain", i)


def sigle(m, quoi, ton):
    """Emblèmes en relief, sans texte ni signe de quête."""
    if quoi == "Cadran":
        cadran(m, 0, 0, 0.027, 0.311, "214449")
    elif quoi == "Pain":
        m.boule((0, 0, 0.051), (0.37, 0.179, 0.064), OR, PATE, 10, 5)
        for i in (-1, 0, 1):
            m.poutre((i * 0.16 - 0.037, 0.083, 0.113), (i * 0.16 + 0.037, -0.041, 0.113), 0.033, IVOIRE, ÉMAIL)
    elif quoi == "Fruit":
        for s in (-1, 1):
            m.disque(s * 0.079, -0.056, 0.056, 0.191, IVOIRE, ÉMAIL, 10, 0.054)
        m.poutre((0, 0.05, 0.076), (0.087, 0.251, 0.057), 0.041, OR, LAITON)
        m.boule((-0.057, 0.168, 0.074), (0.105, 0.056, 0.029), OR, LAITON, 7, 3)
    elif quoi == "Livre":
        for s in (-1, 1):
            m.bloc((s * 0.17, 0, 0.06), (0.303, 0.421, 0.053), IVOIRE, ÉMAIL)
            for i in range(-1, 2):
                m.bloc((s * 0.17, 0.081 * i, 0.097), (0.188, 0.019, 0.044), ton, BOIS)
        m.bloc((0, -0.09, 0.084), (0.039, 0.423, 0.049), OR, LAITON)
    elif quoi == "Drap":
        for j in (-1, 0, 1):
            m.bloc((j * 0.169, 0.053 * j, 0.064), (0.101, 0.363, 0.085), IVOIRE if j == 0 else OR, ÉMAIL)
            m.bloc((j * 0.169, 0.053 * j, 0.111), (0.111, 0.063, 0.032), ton, BOIS)
    elif quoi == "Cuivre":
        ecu(m, 0, 0, 0.054, 0.299, "5e675d")
    else:
        m.disque(0, -0.063, 0.059, 0.205, IVOIRE, ÉMAIL, 14, 0.041)
        m.bloc((0, 0.154, 0.069), (0.133, 0.166, 0.059), IVOIRE, ÉMAIL)
        m.bloc((0, 0.227, 0.067), (0.237, 0.057, 0.084), OR, LAITON)
        m.disque(0, -0.071, 0.105, 0.071, ton, BOIS, 6, 0.032)


def potence(m, profil, x, h):
    """Enseigne d'angle lue dans les deux sens de circulation."""
    if profil.metier in PRINCIPAUX:
        enseigne(m, x, h, 0.011, profil.metier)
        return
    ton = profil.peinture
    rond = profil.metier in ("Cadran", "Fruit", "Cuivre")
    with m.repere(x, h, 0.023):
        m.poutre((0, 0, -0.21), (0, 0, 1.683), 0.088, FER_NOIR, FER)
        m.bloc((0, 0.043, -0.084), (0.181, 0.614, 0.424), NOYER, BOIS)
        m.poutre((0, 0.332, -0.104), (0, 0, 0.788), 0.067, FER_NOIR, FER)
        if m.pres:
            m.boule((0, 0, 1.634), (0.091, 0.088, 0.092), OR, LAITON, 7, 3)
        for t in (-1, 1):
            p = 0.981 + t * (0.239 if rond else 0.398)
            m.poutre((0, 0, p), (0, -0.479, p), 0.033, BRONZE, LAITON)
        for s in (-1, 1):
            with m.repere(0, -0.633, 0.981, -s * pi / 2):
                if rond:
                    if s == 1:
                        m.disque(0, 0, 0, 0.492, CHENE, BOIS, 14, 0.141)
                    m.disque(0, 0, 0.072, 0.435, ton, BOIS, 14, 0.064)
                else:
                    if s == 1:
                        m.bloc((0, 0, 0), (1.224, 0.871, 0.156), NOYER, BOIS)
                    m.bloc((0, 0, 0.077), (1.118, 0.728, 0.063), ton, BOIS)
                    if m.pres:
                        for k in (-1, 1):
                            m.disque(k * 0.476, 0.273, 0.117, 0.034, OR, LAITON, 6, 0.054)
                if m.pres:
                    with m.repere(z=0.091):
                        sigle(m, profil.metier, ton)


def comptoir(m, profil, u, w, quoi, auvent):
    """Étal de rue abrité, du soubassement à la traverse supérieure."""
    ton = profil.peinture
    # Avant le premier relais, le grand pan de tissu et le bandeau sous
    # la poutre marquent la silhouette sans les produits ni les ferrures.
    if not m.lisible:
        m.panneau((u, 1.691, 0.07), (w, 0, 0), (0, 2.821, 0), "37484d", GRÈS)
        m.panneau((u, 0.637, 0.101), (w, 0, 0), (0, 0.892, 0), ton, BOIS)
        if auvent != "nu":
            t = profil.toile if auvent == "toile" else NOYER
            m.face(
                [
                    (u - w * 0.5, 3.376, 0),
                    (u + w * 0.5, 3.376, 0),
                    (u + w * 0.5, 2.878, 1.878),
                    (u - w * 0.5, 2.878, 1.878),
                ],
                t,
                ÉTOFFE if auvent == "toile" else BOIS,
            )
            m.panneau((u, 2.801, 1.881), (w, 0, 0), (0, 0.171, 0), t, BOIS)
        return
    with m.repere(u, 0, 0):
        m.bloc((0, 1.819, -0.386), (w, 2.618, 0.098), OMBRE, BOIS)
        m.bloc((0, 0.499, -0.011), (w, 0.983, 0.296), NOYER, BOIS)
        m.bloc((0, 0.991, -0.037), (w + 0.199, 0.131, 0.638), CHATAIGNE, BOIS)
        m.bloc((0, 3.129, -0.115), (w + 0.153, 0.223, 0.633), ton, BOIS)
        m.bloc((0, 3.261, -0.066), (w + 0.333, 0.096, 0.698), NOYER, BOIS)
        m.panneau((0, 2.735, -0.327), (w - 0.191, 0, 0), (0, 0.573, 0), "79a7b3", VITRE)
        m.bloc((0, 2.439, -0.198), (w, 0.089, 0.342), NOYER, BOIS)
        n = max(2, int((w - 0.243) / 1.271))
        pas = (w - 0.303) / n
        for s in (-1, 1):
            x = s * (w * 0.5 - 0.051)
            m.bloc((x, 1.674, -0.185), (0.174, 3.329, 0.637), ton, BOIS)
            m.bloc((x, 0.241, -0.085), (0.221, 0.589, 0.644), CALCAIRE, GRÈS)
            if m.pres:
                for y in (0.573, 2.637, 2.952):
                    m.bloc((x, y, -0.072), (0.202, 0.066, 0.634), BRONZE, LAITON)
        for i in range(n):
            x = (i - (n - 1) * 0.5) * pas
            m.bloc((x, 0.552, 0.146), (pas - 0.099, 0.614, 0.07), ton, BOIS)
            if m.pres:
                m.bloc(
                    (x, 0.555, 0.183), (pas - 0.231, 0.488, 0.032), melange(ton, 1.143 - 0.14 * (i % 2)), BOIS
                )
                if quoi in ("Armes", "Bouclier", "Livre", "Occasion"):
                    m.disque(x, 0.547, 0.211, 0.113, BRONZE, LAITON, 6, 0.053)
                    m.disque(x, 0.547, 0.241, 0.051, OR, LAITON, 4, 0.022)
            if i:
                m.bloc((x - pas * 0.5, 1.827, -0.263), (0.081, 2.361, 0.16), NOYER, BOIS)
            if m.pres:
                m.bloc((x, 2.729, -0.258), (0.057, 0.611, 0.139), NOYER, BOIS)
            idx = i + (2 if u < 0 else 0)
            with m.repere(x, 1.056, -0.054):
                metier(m, quoi, ton, idx, u)
        if m.pres and quoi not in ("Armes", "Bouclier"):
            m.bloc((0, 1.942, -0.184), (w - 0.206, 0.081, 0.387), CHENE, BOIS)
            for i in range(n):
                x = (i - (n - 1) * 0.5) * pas
                if (i % 2 == 0) == (u < 0):
                    with m.repere(x, 1.984, -0.154):
                        if quoi in ("Drap", "Livre"):
                            volumes(m, 0, 0, 0, 0.511, 3, (ton, BRONZE, profil.toile))
                        else:
                            reserves(m, NOYER, 0.673, i)
                elif quoi in ("Epices", "Auberge", "Poterie"):
                    for k in (-1, 0, 1):
                        carafe(
                            m,
                            x + k * 0.237,
                            1.982,
                            -0.143,
                            0.668 if k == 0 else 0.547,
                            profil.toile if k == 0 else IVOIRE,
                        )
                elif quoi == "Drap":
                    m.bloc((x, 2.192, -0.074), (0.499, 0.438, 0.202), profil.toile, ÉTOFFE)
            if quoi == "Cadran":
                m.bloc((0, 1.836, 0.018), (w - 0.113, 0.034, 0.041), BRONZE, LAITON)
        if m.pres and quoi in ("Armes", "Bouclier"):
            for i in range(1, n):
                x = (i - n * 0.5) * pas
                m.bloc((x, 1.757, 0.153), (0.067, 1.445, 0.089), FER_NOIR, FER)
                for h in (1.223, 2.447):
                    m.disque(x, h, 0.221, 0.044, BRONZE, LAITON, 6, 0.051)
            m.bloc((0, 1.223, 0.157), (w, 0.057, 0.092), FER_NOIR, FER)
            m.bloc((0, 2.447, 0.061), (w, 0.084, 0.288), FER_NOIR, FER)
        if auvent == "toile":
            store(m, 0, 3.398, -0.114, w + 0.279, 2.233, profil.toile)
        elif auvent != "nu":
            toit_contre(m, 0, 3.519, -0.183, w + 0.299, 2.073, 0.564, auvent, NOYER)
        elif m.pres:
            # Au-dessus des vitrines sans store, retour de bois au profil de corniche.
            m.bloc((0, 3.357, 0.027), (w + 0.393, 0.14, 0.913), ton, BOIS)
            for i in range(n + 1):
                m.bloc(((i - n * 0.5) * pas, 3.174, 0.097), (0.084, 0.271, 0.604), NOYER, BOIS)


def devanture(m, profil, pas, largeur):
    """Entrée, étalages, enseigne et premier étage lus ensemble depuis la chaussée."""
    motif = profil.metier
    porte = 2.636 if motif == "Auberge" else 2.157 if motif in ("Armes", "Occasion", "Cuivre") else 1.858
    ton = profil.peinture
    for (a, n, quoi), auvent in zip(profil.boutiques, profil.auvents, strict=True):
        comptoir(m, profil, a * pas, n * pas - 0.498, quoi, auvent)
    if not m.lisible:
        return
    m.bloc((0, 1.614, -0.216), (pas - 0.036, 3.892, 0.383), profil.enduit, GRÈS)
    m.vantaux(0, -0.215, porte, 2.669, NOYER if motif in ("Cuivre", "Auberge") else ton, CALCAIRE)
    seuil(m, porte, len(motif))
    signe = 1 if motif in ("Cadran", "Drap", "Armes", "Epices", "Auberge") else -1
    # Décaler la platine vers le vantail pour la placer hors du store voisin.
    attache = {"Armes": 1.883, "Livre": 1.521, "Fruit": 1.502}.get(motif, porte * 0.5 + 0.453)
    m.lanterne(-signe * attache, 2.446, 0.051, 0.894)
    if m.pres:
        m.bloc((-signe * attache, 2.851, -0.077), (0.126, 0.278, 0.351), BRONZE, LAITON)
    potence(m, profil, signe * attache, 3.664)
    if m.pres:
        for i in (-1, 1):
            u = i * (porte * 0.5 + 0.123)
            m.bloc((u, 1.106, 0.063), (0.224, 0.097, 0.077), BRONZE, LAITON)
            m.disque(u, 1.106, 0.106, 0.043, OR, LAITON, 6, 0.031)
        if motif in ("Armes", "Cuivre", "Cadran"):
            for i in range(-2, 3):
                m.disque(i * 0.301, 2.863, 0.153, 0.057, BRONZE, LAITON, 7, 0.048)
    if motif in ("Epices", "Livre", "Auberge", "Pain"):
        r = porte * 0.5 + 0.088
        m.arc(0, 2.924, 0.114, r, 0.203, 0.427, CALCAIRE, GRÈS, 0.377, 13 if m.pres else 7)
        m.bloc((0, 2.973 + r * 0.392, 0.254), (0.251, 0.329, 0.223), BRONZE, LAITON)
    if motif == "Armes":
        # Deux rangées de consoles métalliques portent la marquise au-dessus du seuil.
        toit_contre(m, 0, 3.601, -0.176, 2.918, 1.622, 0.513, "ardoise", FER_NOIR)
        for k in (-1, 1):
            m.bloc((k * 1.262, 0.481, 0.062), (0.299, 0.77, 0.47), FER_NOIR, FER)
            m.poutre((k * 1.299, 2.619, 0.131), (k * 1.299, 3.057, 1.339), 0.073, BRONZE, LAITON)
        m.bloc((0, profil.rez + 1.564, 0.137), (0.934, 1.523, 0.331), NOYER, BOIS)
        ecu(m, 0, profil.rez + 1.564, 0.28, 1.113, ton)
        if m.pres:
            for k in (-1, 1):
                m.poutre(
                    (k * 0.764, profil.rez + 0.958, 0.547),
                    (-k * 0.796, profil.rez + 2.271, 0.547),
                    0.081,
                    IVOIRE,
                    FER,
                )
                m.poutre(
                    (k * 0.741, profil.rez + 1.379, 0.596),
                    (k * 0.324, profil.rez + 0.851, 0.596),
                    0.093,
                    OR,
                    LAITON,
                )
    elif motif == "Auberge":
        console(m, 0, profil.rez + 0.268, -0.053, 11.765, 1.745, NOYER)
        for s in (-1, 1):
            m.banniere(s * 3.614 * pas, profil.rez + 5.416, 0.494, 1.419, 4.663, ton)
            m.lanterne(s * pas, 2.843, 0.168, 1.084)
        if m.pres:
            m.bloc((0, profil.rez + 0.896, 1.706), (3.097, 0.658, 0.141), NOYER, BOIS)
            m.bloc((0, profil.rez + 0.894, 1.788), (2.916, 0.566, 0.079), ton, BOIS)
            m.disque(0, profil.rez + 0.886, 1.857, 0.218, OR, LAITON, 16, 0.071)
            m.disque(0.081, profil.rez + 0.954, 1.909, 0.168, ton, BOIS, 14, 0.046)
            for s in (-1, 1):
                for i in range(3):
                    m.disque(s * (0.483 + i * 0.324), profil.rez + 0.898, 1.848, 0.102, OR, LAITON, 4, 0.063)
    elif motif == "Cadran":
        m.bloc((0, profil.rez + 1.589, 0.079), (2.192, 2.703, 0.358), NOYER, BOIS)
        cadran(m, 0, profil.rez + 1.621, 0.353, 1.097, ton)
        for k in (-1, 1):
            m.bloc((k * 1.058, profil.rez + 1.611, 0.278), (0.066, 2.505, 0.165), BRONZE, LAITON)
        if m.pres:
            m.bloc((0, profil.rez + 0.309, 0.18), (2.447, 0.147, 0.593), NOYER, BOIS)
    elif motif in ("Drap", "Poterie", "Occasion"):
        cote = 1 if motif == "Drap" else -1
        largeur_balcon = largeur * (0.387 if motif != "Occasion" else 0.273)
        console(m, cote * largeur * 0.231, profil.rez + 0.476, 0.003, largeur_balcon, 1.099, NOYER)
        if m.pres and motif == "Drap":
            for j in range(3):
                x = cote * largeur * 0.231 + (j - 1) * 1.216
                h = 1.217 + 0.153 * cos(j * 2.88)
                m.bloc(
                    (x, profil.rez + 1.467 - h * 0.5, 1.102),
                    (0.957, h, 0.041),
                    (profil.toile, IVOIRE, OR)[j],
                    ÉTOFFE,
                )
                m.bloc((x, profil.rez + 1.56 - h, 1.123), (0.957, 0.071, 0.043), ton, ÉTOFFE)
    elif motif == "Livre":
        toit_contre(m, 0, 3.627, -0.11, 2.639, 1.437, 0.469, profil.toit, NOYER)
    elif motif == "Cuivre":
        for s in (-1, 1):
            m.bloc((s * 1.269, 1.451, -0.077), (0.156, 2.924, 0.403), FER_NOIR, FER)
            m.bloc((s * 1.268, 2.978, 0.088), (0.292, 0.166, 0.456), BRONZE, LAITON)
    elif motif == "Fruit":
        store(m, 0, 3.149, -0.011, 2.441, 1.243, profil.toile)
