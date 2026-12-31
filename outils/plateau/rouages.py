"""Petite mécanique d'horlogerie en volume. Les pièces ne mesurent pas l'heure du PC.
Cadran dans le plan xy, z vers le lecteur. Les rotations continues utilisent des tours entiers par heure.
"""

from math import sin, cos, pi, tau
from maillage import BOIS, FER, LAITON, ÉMAIL, LAMPE
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, rang
from orfevrerie_logis import astre, croissant
from profils import cercle, tour, lame_pliee

MINUIT = "203441"
ECUME = "e2d9af"
ROUILLE = "914231"
LAIT = "fae3aa"
PLOMB = "465255"
IRIS = "416c6e"


def roue(m, r, dents=24, ton=BRONZE):
    """Le pas angulaire est conservé jusqu'au cercle primitif. Addendum à 0,7 module."""
    module = 2 * r / dents
    ep = 0.085 * r
    if dents < 12 or dents % 2:
        raise ValueError("Nombre de dents pair attendu")
    tour(
        m,
        (0, 0, 0),
        [(-ep, 0.657 * r), (-ep, r - module * 0.96), (ep, r - module * 0.96), (ep, 0.657 * r), (-ep, 0.657 * r)],
        ton,
        LAITON,
        dents * 2,
        frontal=True,
    )
    for i in range(dents):
        t = tau * i / dents
        h = tau / dents
        q = []
        for a, b in ((-0.327, -1.031), (-0.176, 0.72), (0.176, 0.72), (0.327, -1.031)):
            q.append(((r + module * b) * cos(t + h * a), (r + module * b) * sin(t + h * a)))
        v = [[(x, y, j * ep * 0.917) for x, y in q] for j in (-1, 1)]
        m.face(v[0], ton, LAITON)
        m.face(v[1][::-1], ton, LAITON)
        for k in range(3):
            m.face([v[0][k], v[1][k], v[1][k + 1], v[0][k + 1]], ton, LAITON)
    for s in (-1, 1):
        cercle(m, (0, 0, s * ep), r * 0.733, r * 0.018, OR, n=dents * 2, pans=5)
    for i in range(6):
        a = tau * i / 6
        m.poutre(
            (0.148 * r * sin(a), 0.148 * r * cos(a), 0),
            (0.705 * r * sin(a), 0.705 * r * cos(a), 0),
            0.087 * r,
            ton,
            LAITON,
        )
        m.disque(0.765 * r * sin(a), 0.765 * r * cos(a), 0, 0.048 * r, OR, LAITON, 8, 2.411 * ep)
    m.disque(0, 0, 0, 0.224 * r, ton, LAITON, 17, 0.331 * r)
    m.disque(0, 0, 0, 0.118 * r, PLOMB, FER, 10, 0.352 * r)
    m.disque(0, 0, 0, 0.077 * r, OR, LAITON, 8, 0.411 * r)


def repere(m, x, y, z, t, g, r, ton):
    """Chiffres romains de la lunette, avec quatre bâtons à quatre heures."""
    chiffre = ("XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI")[g]
    c, s = cos(t), sin(t)

    def p(i, u, v):
        a = (i - (len(chiffre) - 1) * 0.5) * 0.068 + u
        return x + r * (a * c + v * s), y + r * (v * c - a * s), z

    for i, q in enumerate(chiffre):
        for u, v in (
            ((0, 0),)
            if q == "I"
            else ((-0.027, 0.026), (0.027, -0.026))
            if q == "X"
            else ((-0.034, 0), (0.034, 0))
        ):
            m.poutre(p(i, u, 0.072), p(i, v, -0.071), 0.0138 * r, ton, LAITON)
        if q == "I":
            for k in (-0.069, 0.069):
                m.poutre(p(i, -0.021, k), p(i, 0.021, k), 0.011 * r, ton, LAITON)


def cadrature(m, r=1.041, *, fond=MINUIT, texte=ECUME, jour=False):
    """Face du cadran à z = 0. Le boîtier principal se place derrière la lunette."""
    m.disque(0, 0, -0.071, r * 1.066, NOYER, BOIS, 60, 0.134)
    m.disque(0, 0, -0.016, r, fond, ÉMAIL, 60, 0.038)
    for a, b, v, ton in (
        (1.046, 0.026, -0.031, BRONZE),
        (0.995, 0.019, 0.008, OR),
        (0.909, 0.007, 0.012, OR),
        (0.71, 0.011, 0.014, OR),
        (0.678, 0.005, 0.014, texte),
        (0.437, 0.009, 0.014, BRONZE),
    ):
        cercle(m, (0, 0, v), a * r, b * r, ton, n=60, pans=7)
    for i in range(60):
        t = tau * i / 60
        s, c = sin(t), cos(t)
        if i % 5 == 0:
            m.disque(
                s * r * 0.951,
                c * r * 0.951,
                0.016 * r,
                0.026 * r,
                texte,
                LAMPE if jour else LAITON,
                4,
                0.028 * r,
            )
            repere(m, 0.807 * s * r, 0.807 * c * r, 0.018, t, i // 5, r, texte)
        else:
            m.poutre(
                (s * r * 0.962, c * r * 0.962, 0.008),
                (s * r * 0.939, c * r * 0.939, 0.009),
                0.009 * r,
                OR,
                LAITON,
            )
        if i % 2 == 0:
            a = 0.391 if i % 4 == 0 else 0.521
            m.poutre(
                (s * r * a, c * r * a, 0.013), (s * r * 0.649, c * r * 0.649, 0.012), r * 0.0064, BRONZE, LAITON
            )
    with m.repere(0, 0, 0.018):
        astre(m, r * 0.401, OR, n=12, e=r * 0.025)
    cercle(m, (0, -0.503 * r, 0.02), 0.113 * r, r * 0.01, OR, n=20)
    with m.repere(0, -0.503 * r, 0.023):
        croissant(m, r * 0.087, ton=texte, ep=0.007, n=16)


def aiguille(m, l, ton, large=False):
    """Origine au canon. Pointe et contrepoids dans deux demi-plans opposés."""
    w = l * (0.072 if large else 0.041)
    m.disque(0, 0, 0, w * 1.441, OR, LAITON, 16, 0.049)
    m.poutre((0, -0.201 * l, 0), (0, 0.807 * l, 0), 0.679 * w, ton, LAITON)
    cercle(m, (0, l * 0.688, 0), w * 0.911, w * 0.231, ton, n=12, pans=5)
    m.disque(0, -0.219 * l, 0, w * 0.82, BRONZE, LAITON, 10, w * 0.436)
    m.disque(0, -0.219 * l, 0.284 * w, w * 0.512, "76daca", ÉMAIL, 9, w * 0.227)
    for s in (-1, 1):
        lame_pliee(
            m,
            (0, 0.837 * l, -w * 0.141),
            (0, l, 0),
            (s * w, 0.871 * l, 0),
            (0, 0.871 * l, 0.456 * w),
            ton,
            LAITON,
            s,
        )
        if large:
            lame_pliee(
                m,
                (0, 0.133 * l, 0),
                (0, 0.627 * l, 0),
                (s * w, 0.415 * l, 0),
                (0, 0.412 * l, 0.432 * w),
                ton,
                LAITON,
                s,
            )


def balancier(m, l, r):
    for k in (-1, 1):
        rang(m, (k * 0.023 * l, 0, 0), (k * 0.065 * l, -l, 0), l * 0.009, BRONZE, LAITON, 7)
    rang(m, (0, 0, 0), (0, -l - r * 1.171, 0), l * 0.014, OR, LAITON, 10)
    for j in (0.261, 0.611):
        m.bloc((0, -j * l, 0), (l * (0.09 + 0.085 * j), 0.025, 0.032), OR, LAITON)
    m.disque(0, -l, 0, r, BRONZE, LAITON, 36, r * 0.364)
    cercle(m, (0, -l, r * 0.167), 0.944 * r, 0.045 * r, OR, n=36)
    for s in (-1, 1):
        with m.repere(0, -l, r * 0.212 * s, 0 if s == 1 else pi):
            m.disque(0, 0, 0, r * 0.831, IRIS, ÉMAIL, 29, r * 0.123)
            with m.repere(z=0.063 * r):
                astre(m, 0.742 * r, LAIT, n=8, e=0.18 * r)
            m.boule((0, 0, r * 0.172), (r * 0.185, r * 0.185, r * 0.127), OR, LAITON, 13, 6)
    m.boule((0, -l - r * 1.171, 0), (0.126 * r, 0.166 * r, 0.126 * r), BRONZE, LAITON, 9, 5)


def aiguilles(d, serie, position, a, r):
    x, y, z = position
    # Une minute du décor dure cinq secondes. Le temps de départ du cadran est 10 h 09.
    for j, (tours, debut, l, ton) in enumerate(
        (
            (-1, 60.0 - (10 + 9 / 60 + 17 / 3600) * 5, 0.676, ECUME),
            (-12, -9 - 17 / 60, 0.873, "ad4831"),
            (-720, -17, 0.911, "e6b673"),
        )
    ):
        decalage = 0.075 + 0.051 * j
        d.mouvement(
            serie + "Aiguille" + str(j),
            (x - sin(a) * decalage, y, z + cos(a) * decalage),
            a,
            (tours, 0, tau * debut / 60, "cadran" if "moulin" in d.plan else "z"),
            aiguille,
            l * r,
            ton,
            j == 0,
        )


def horloge(d, z, demi):
    """Cadran à deux faces suspendu entre les coursives. Les deux trains de côté sont solidaires."""
    y = 5.159
    r = 1.173
    m = d.lot("Horloge", "Orfèvrerie")
    for s in (-1, 1):
        a = 0 if s == 1 else pi
        u = z + 0.354 * s
        with m.repere(0, y, u, a):
            cadrature(m, r, jour=s == 1)
        aiguilles(d, "Beffroi", (0, y, u), a, r)
        m.disque(0, y, u + s * 0.229, 0.087, OR, LAITON, 17, 0.079)
        d.lumiere((2.066 * s, y + 0.613, z + 1.604 * s), "fce9a5", 5.269, 1.018)
    m.disque(0, y, z, r * 1.061, MINUIT, BOIS, 60, 0.559)
    cercle(m, (0, y, z), r * 1.073, 0.056, OR, n=60)
    with m.repere(0, y, z):
        for s in (-1, 1):
            # Les pignons ont le même pas. 36 et 24 dents à entraxe de 1,01 m.
            for j, (x, rayon, dents, rotation) in enumerate(((1.928, 0.603, 36, 90), (2.941, 0.402, 24, -135))):
                decalage = 0 if j == 0 else pi / dents
                d.mouvement(
                    "Satellite" + str(j),
                    (s * x, y - 0.047, z),
                    0,
                    (s * rotation, 0, decalage, "z"),
                    roue,
                    rayon,
                    dents,
                    OR if j else BRONZE,
                )
                m.disque(s * x, -0.047, 0, 0.045, PLOMB, FER, 10, 0.733)
                for k in (-1, 1):
                    m.disque(s * x, -0.047, k * 0.362, 0.106, BRONZE, LAITON, 10, 0.074)
                    m.disque(s * x, -0.047, k * 0.399, 0.062, OR, LAITON, 7, 0.053)
                    for signe in (-1, 1):
                        m.poutre(
                            (s * x, -0.047, k * 0.336),
                            (s * (x + 0.156 * signe), 1.525 if signe == 1 else -1.031, k * 0.336),
                            0.034,
                            PLOMB,
                            FER,
                        )
            for k in (-1, 1):
                m.poutre(
                    (s * 0.631, 1.242, k * 0.336), (s * (demi + 0.068), 1.242, k * 0.336), 0.067, BRONZE, LAITON
                )
                m.poutre((s * 0.776, -1.03, k * 0.336), (s * demi, -1.03, k * 0.336), 0.091, BRONZE, LAITON)
                for i in range(13):
                    x = s * (1.093 + i * (demi - 1.189) / 12)
                    m.disque(x, -1.032, k * 0.394, 0.03, OR, LAITON, 7, 0.028)
                m.courbe(
                    [
                        (s * 0.721, 1.031, k * 0.232),
                        (s * 1.379, 0.687, k * 0.232),
                        (s * 1.994, 0.79, k * 0.232),
                        (s * 2.489, 0.962, k * 0.232),
                        (s * 3.212, 0.647, k * 0.232),
                        (s * 3.542, 0.776, k * 0.232),
                    ],
                    0.041,
                    OR,
                    LAITON,
                    7,
                    lisser=True,
                )
            m.taille_douce((s * (demi - 0.27), -0.414, 0), (0.244, 4.234, 0.351), CHENE, BOIS, coupe=0.041)
            for v in (-1.077, 0.91, 1.493):
                m.taille_douce((s * (demi - 0.27), v, 0), (0.308, 0.088, 0.397), BRONZE, LAITON, coupe=0.038)
            for k in (-1, 1):
                # Attaches aux deux traverses sans barre dans la course du balancier.
                m.courbe(
                    [
                        (s * (demi + 0.19), -2.536, k * 0.236),
                        (s * 2.977, -1.821, k * 0.236),
                        (s * 2.047, -1.419, k * 0.236),
                        (s * 0.672, -1.022, k * 0.236),
                    ],
                    0.112,
                    NOYER,
                    BOIS,
                    9,
                    lisser=True,
                )
                m.courbe(
                    [
                        (s * (demi + 0.19), -2.697, k * 0.294),
                        (s * 2.977, -1.975, k * 0.294),
                        (s * 2.047, -1.556, k * 0.294),
                        (s * 0.927, -1.211, k * 0.294),
                    ],
                    0.022,
                    OR,
                    LAITON,
                    6,
                    lisser=True,
                )
            for i in range(4):
                x = s * (1.423 + i * 0.552)
                m.fut((x, 1.212, 0), (x, 1.657, 0), 0.035, 0.035, OR, LAITON, 8)
                m.boule((x, 1.411, 0), (0.066, 0.099, 0.063), BRONZE, LAITON, 10, 6)
            m.poutre((s * 0.384, 1.056, 0), (s * 0.661, 1.613, 0), 0.118, BRONZE, LAITON)
        m.bloc((0, 1.569, 0), (2 * demi + 0.425, 0.239, 0.943), NOYER, BOIS)
        for k in (-1, 1):
            m.bloc((0, 1.611, k * 0.481), (2 * demi + 0.439, 0.04, 0.031), OR, LAITON)
            with m.repere(0, 1.418, k * 0.356, 0 if k == 1 else pi):
                astre(m, 0.244, OR, e=0.043)
    d.mouvement("Poids", (0, 4.214, z), 0, (1800, 0.289, 0.0, "z"), balancier, 1.261, 0.263)


def comtoise(m, ton=IRIS, ouverte=True):
    """Pendule à caisse à poser sur le sol. La masse mobile s'installe sur son axe à 1,924 m."""
    m.taille_douce((0, 0.091, 0), (0.957, 0.182, 0.593), NOYER, BOIS, coupe=0.057)
    m.taille_douce((0, 0.361, 0), (0.881, 0.384, 0.536), ton, BOIS, coupe=0.043)
    m.taille_douce((0, 0.591, 0), (0.921, 0.071, 0.587), CHENE, BOIS, coupe=0.043)
    m.bloc((0, 1.381, -0.154), (0.696, 1.549, 0.214), MINUIT, BOIS)
    for k in (-1, 1):
        m.bloc((k * 0.329, 1.331, -0.009), (0.079, 1.528, 0.471), ton, BOIS)
        tour(
            m,
            (k * 0.341, 0.613, 0.232),
            [(0, 0.073), (0.101, 0.071), (0.198, 0.049), (1.144, 0.041), (1.247, 0.071), (1.447, 0.066)],
            CHENE,
            BOIS,
            10,
        )
        m.fut((k * 0.187, 1.001, 0.053), (k * 0.187, 1.826, 0.053), 0.008, 0.008, BRONZE, LAITON, 6)
        tour(
            m,
            (k * 0.187, 1 + 0.126 * k, 0.053),
            [(-0.052, 0.014), (0.006, 0.041), (0.241, 0.037), (0.27, 0.019)],
            BRONZE,
            LAITON,
            10,
        )
    m.taille_douce((0, 2.273, 0), (0.889, 0.891, 0.574), ton, BOIS, coupe=0.049)
    m.disque(0, 2.475, 0, 0.467, ton, BOIS, 26, 0.534)
    for v in (0.23, 0.489, 0.607, 1.861, 2.649):
        m.bloc((0, v, 0.29), (0.885, 0.028, 0.039), BRONZE, LAITON)
    with m.repere(0, 2.288, 0.336):
        cadrature(m, 0.349, fond="e8d4a9", texte=PLOMB)
        for k in (-1, 1):
            m.poutre((0, 0, 0.079), (k * 0.184, 0.109, 0.079), 0.021, PLOMB, FER)
        m.disque(0, 0, 0.093, 0.037, OR, LAITON, 8, 0.028)
    if not ouverte:
        with m.repere(0, 1.924, 0.146):
            balancier(m, 0.951, 0.14)
    with m.repere(z=0.286, y=0.364):
        astre(m, 0.157, OR, e=0.036)
