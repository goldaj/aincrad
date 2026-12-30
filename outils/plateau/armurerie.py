"""Objets de l'armurerie de la Cité. Les modèles s'emploient sur un mur ou un présentoir.
La face visible est +z. Les armes et protections sont des décors, sans équipement en jeu.
"""

from math import sin, cos, pi, tau, sqrt
from maillage import BOIS, FER, LAITON, ÉMAIL, ÉTOFFE, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, rang
from orfevrerie_logis import astre
from profils import tour, cercle

NUIT = "213243"
AZUR = "324e61"
GRIS = "61747f"
PIERRE = "c5b798"
FERME = "303439"
ROUX = "8d462e"
ETAIN = "8b9aaa"
POINT = "d4e4e6"


def lame(m, longueur, largeur, *, variante=0, garde=BRONZE, pierre="4eb3bf"):
    """Fourreau absent. La pointe regarde vers le sol, l'origine est au milieu de la garde."""
    r = largeur * 0.5

    def bande(u, t):
        e = longueur
        x = (0.148 * t * t + 0.004 * sin(t * pi)) * e if variante % 3 == 1 else 0
        f = 1 - 0.172 * t
        if variante % 3 == 2:
            f *= 1.0 - 0.278 * sin(pi * t) ** 2
        if t > 0.823:
            f *= max(0.014, (1.0 - t) / 0.177) ** 0.826
        ep = (0.116 + (0.239 if variante % 3 == 2 else 0.126) * (1.0 - t)) * r * f
        v = abs(u)
        return x + r * f * u, -t * e, ep * (1.17 - 0.978 * v)

    nervures = [-1.0, -0.678, -0.161, 0.0, 0.161, 0.678, 1.0]
    lignes = [0.0, 0.046, 0.169, 0.341, 0.503, 0.689, 0.823, 0.921, 0.997]
    for i, (u, v) in enumerate(zip(nervures, nervures[1:])):
        ton = [POINT, GRIS, ETAIN, AZUR, "a7c0cc", POINT][i]
        for j, (a, b) in enumerate(zip(lignes, lignes[1:])):
            pan = [bande(u, a), bande(u, b), bande(v, b), bande(v, a)]
            m.face(pan, melange(ton, 1.0 + 0.054 * sin(1.711 * j)), FER)
            m.face([(x, y, -z) for x, y, z in reversed(pan)], GRIS if i in (0, 5) else ETAIN, FER)
            if i in (0, 5):
                p, q = pan[:2] if i == 0 else pan[-2:]
                m.face([p, q, (q[0], q[1], -q[2]), (p[0], p[1], -p[2])], POINT, FER)
    for k in (-1, 1):
        depart = [
            (0.0, 0.006),
            (0.529, 0.021 if variante % 2 else 0.006),
            (1.261, 0.387 if variante % 2 else -0.147),
            (1.561, 0.282 if variante % 2 else -0.071),
            (1.706, -0.01 if variante % 2 else 0.126),
        ]
        m.courbe(
            [(k * s * largeur, v * largeur, 0.0) for s, v in depart],
            [largeur * a for a in (0.27, 0.203, 0.146, 0.11, 0.152)],
            garde,
            LAITON,
            9,
        )
        m.boule(
            (k * 1.704 * largeur, depart[-1][1] * largeur, 0),
            (0.169 * largeur, 0.17 * largeur, 0.141 * largeur),
            OR,
            LAITON,
            8,
            4,
        )
        rang(
            m,
            (k * 0.512 * r, -0.012 * longueur, 0.196 * r),
            (k * 0.349 * r, -0.115 * longueur, 0.176 * r),
            0.022 * r,
            OR,
            LAITON,
            5,
        )
    # Pommeau, poignée gainée et petite pierre à facettes.
    l = longueur * 0.254
    m.fut((0, 0, 0), (0, l, 0), 0.467 * r, 0.347 * r, "442529", BOIS, 10)
    for j in range(10):
        y = l * (j + 0.16) * 0.095
        tour(
            m,
            (0, y, 0),
            [
                (0, r * (0.492 - 0.008 * j)),
                (0.014 * l, r * (0.524 - 0.008 * j)),
                (0.05 * l, r * (0.481 - 0.008 * j)),
            ],
            garde if j in (0, 9) else ROUX,
            LAITON if j in (0, 9) else BOIS,
            9,
        )
    m.disque(0, 0.0, 0, 0.837 * r, garde, LAITON, 7, 0.903 * r)
    m.disque(0, 0.0, 0.511 * r, 0.514 * r, OR, LAITON, 8, 0.183 * r)
    m.boule((0, 0.0, 0.614 * r), (0.376 * r, 0.455 * r, 0.237 * r), pierre, ÉMAIL, 7, 3)
    m.disque(0, l, 0.0, 0.733 * r, garde, LAITON, 11, 0.571 * r)
    m.disque(0, l, 0.329 * r, 0.46 * r, pierre, ÉMAIL, 6, 0.193 * r)


def croisees(m, r):
    """Deux lames diagonales d'enseigne avec une pointe à chaque angle bas."""
    for k in (-1, 1):
        # Déplacer les profils dans leur plan sans déformer la section.
        with m.repere(0, 0, 0.081 * r * k):
            m.poutre((-0.709 * r * k, 0.67 * r, 0), (0.724 * r * k, -0.703 * r, 0), 0.094 * r, ETAIN, FER)
            m.poutre(
                (-0.709 * r * k, 0.67 * r, 0.049 * r),
                (0.724 * r * k, -0.703 * r, 0.049 * r),
                0.037 * r,
                POINT,
                FER,
            )
            m.poutre((-0.912 * k * r, 0.872 * r, 0.0), (-0.533 * k * r, 0.504 * r, 0), 0.088 * r, ROUX, BOIS)
            m.poutre((-0.879 * k * r, 0.366 * r, 0.0), (-0.362 * k * r, 0.861 * r, 0), 0.083 * r, OR, LAITON)
            for x, y in ((-0.922, 0.884), (-0.879, 0.366), (-0.362, 0.864)):
                m.boule((x * k * r, y * r, 0.0), (0.073 * r,) * 3, BRONZE, LAITON, 9, 5)
            m.face(
                [
                    (0.598 * r * k, -0.704 * r, 0.0),
                    (0.847 * r * k, -0.842 * r, 0.0),
                    (0.706 * r * k, -0.597 * r, 0.0),
                ],
                POINT,
                FER,
            )


def ecu(m, r=0.472, *, champ=AZUR, decor=1, bord=BRONZE):
    """Bouclier à bord riveté. Le galbe garde son épaisseur de trois quarts."""
    tour(
        m,
        (0, 0, 0),
        [
            (v * r, k * r)
            for v, k in [
                (0, 0.911),
                (0.048, 0.998),
                (0.137, 1.0),
                (0.155, 0.983),
                (0.151, 0.826),
                (0.246, 0.556),
                (0.284, 0.351),
                (0.291, 0.063),
            ]
        ],
        champ,
        FER,
        36,
        frontal=True,
        boucher=True,
    )
    for u, v, e, t in (
        (0.986, 0.118, 0.049, bord),
        (0.886, 0.162, 0.014, OR),
        (0.516, 0.264, 0.017, bord),
        (0.29, 0.289, 0.027, OR),
    ):
        cercle(m, (0, 0, r * v), u * r, e * r, t, LAITON, 36)
    for j in range(20):
        a = j * tau / 20
        x, y = cos(a) * r, sin(a) * r
        m.disque(0.884 * x, 0.884 * y, 0.174 * r, 0.034 * r, OR if j % 5 == 0 else bord, LAITON, 7, 0.038 * r)
        if decor and j % 2 == 0:
            s = 0.086 if j % 5 else 0.114
            m.face(
                [
                    (0.32 * x, 0.32 * y, 0.304 * r),
                    (0.48 * x - s * y, 0.48 * y + s * x, 0.287 * r),
                    (0.799 * x, 0.799 * y, 0.196 * r),
                    (0.48 * x + s * y, 0.48 * y - s * x, 0.287 * r),
                ],
                bord,
                LAITON,
            )
    if decor == 2:
        with m.repere(0, 0, 0.282 * r):
            croisees(m, 0.814 * r)
    elif decor == 3:
        with m.repere(0, 0, 0.298 * r):
            astre(m, 0.634 * r, OR, n=7)
    m.boule((0, 0, 0.325 * r), (0.253 * r, 0.253 * r, 0.179 * r), ETAIN, FER, 22, 8)
    m.disque(0, 0, 0.493 * r, 0.093 * r, bord, LAITON, 8, 0.059 * r)


def pavois(m, h=1.04, champ="952f3b", bord=BRONZE):
    """Écu en bois cintré avec filets, amande et chevrons."""
    contour = [
        (-0.411, 0.413),
        (-0.191, 0.482),
        (0, 0.513),
        (0.191, 0.482),
        (0.411, 0.413),
        (0.387, 0.0),
        (0.321, -0.162),
        (0.18, -0.348),
        (0, -0.518),
        (-0.18, -0.348),
        (-0.321, -0.162),
        (-0.387, 0),
    ]

    def pt(x, y, k=1.0, v=0.0):
        return h * x * k, h * y * k, h * (0.146 - 0.517 * (x * k) ** 2 + v)

    for a, b in zip(contour, contour[1:] + contour[:1]):
        p, q = pt(*a), pt(*b)
        x, y = pt(*a, v=-0.078), pt(*b, v=-0.078)
        m.face([p, q, pt(0, 0)], champ, BOIS)
        m.face([y, x, pt(0, 0, v=-0.078)], NOYER, BOIS)
        m.face([p, q, y, x], bord, LAITON)
        rang(m, p, q, 0.027 * h, bord, LAITON)
        rang(m, pt(*a, k=0.829, v=0.024), pt(*b, k=0.829, v=0.024), 0.014 * h, OR, LAITON)
    for s in (-1, 1):
        for j in (0, 1):
            rang(
                m,
                pt(0, 0.243 - 0.264 * j, v=0.029),
                pt(s * 0.259, 0.051 - 0.241 * j, v=0.027),
                h * 0.031,
                OR,
                LAITON,
            )
    m.disque(0, 0.238 * h, 0.194 * h, 0.083 * h, ETAIN, FER, 4, 0.034 * h)


def casque(m, r=0.19, *, fer=GRIS, cimier=False):
    """Calotte rivetée sur pied, garniture faciale en T et couvre-nuque."""
    tour(
        m,
        (0, 0, 0),
        [
            (a * r, b * r)
            for a, b in (
                (0.0, 0.968),
                (0.118, 1.015),
                (0.411, 0.983),
                (0.72, 0.821),
                (0.949, 0.587),
                (1.049, 0.329),
                (1.121, 0.019),
            )
        ],
        fer,
        FER,
        24,
    )
    cercle(m, (0, 0.117 * r, 0), r, 0.043 * r, BRONZE, LAITON, 26, frontal=False)
    m.courbe(
        [(0, sin(a) * 1.102 * r + 0.047 * r, cos(a) * r) for a in (k * pi / 16 for k in range(17))],
        0.059 * r,
        BRONZE,
        LAITON,
        8,
    )
    for k in (-1, 1):
        m.courbe(
            [(k * cos(a) * r, 0.047 * r + sin(a) * 1.119 * r, 0) for a in (j * pi / 12 for j in range(7))],
            0.052 * r,
            ETAIN,
            FER,
            7,
        )
    for i in range(-8, 8):

        def q(j, y, s):
            a = pi + j * pi * 0.102
            return r * sin(a) * s, r * y, r * cos(a) * s

        if -8 <= i <= 7:
            m.face(
                [q(i, 0.0, 0.961), q(i + 1, 0.0, 0.961), q(i + 1, -0.614, 1.04), q(i, -0.614, 1.04)], fer, FER
            )
            rang(m, q(i, -0.614, 1.04), q(i + 1, -0.614, 1.04), 0.024 * r, BRONZE, LAITON, 6)
    m.bloc((0, -0.317 * r, 0.981 * r), (0.153 * r, 0.883 * r, 0.109 * r), BRONZE, LAITON)
    m.disque(0, 0.153 * r, 1.023 * r, 0.154 * r, OR, LAITON, 4, 0.086 * r)
    if cimier:
        for i in range(15):
            a = 0.68 + i * 0.124
            m.fut(
                (0, (0.07 + 1.084 * sin(a)) * r, cos(a) * r),
                (0, (0.036 + 1.578 * sin(a)) * r, cos(a) * 1.591 * r),
                0.079 * r,
                0.142 * r,
                melange("a52a28", 1.0 + 0.314 * sin(i * 1.98)),
                ÉTOFFE,
                7,
            )


def presentoir(m, variante=0):
    """Quatre armes suspendues sur une traverse. Laisser les lames détachées du fond."""
    m.taille_douce((0, 0.109, 0.0), (2.414, 0.217, 0.617), NOYER, BOIS, coupe=0.062)
    for k in (-1, 1):
        m.taille_douce((k * 1.082, 0.972, -0.113), (0.127, 1.951, 0.149), CHENE, BOIS, k=1, coupe=0.023)
        m.boule((k * 1.082, 1.984, -0.113), (0.079, 0.111, 0.077), BRONZE, LAITON, 10, 5)
        m.poutre((k * 1.07, 0.488, -0.12), (k * 0.73, 0.211, -0.108), 0.077, NOYER)
        m.poutre((k * 1.073, 0.519, -0.165), (k * 1.073, 0.23, 0.22), 0.068, BRONZE, LAITON)
        for t in (1.51, 0.488):
            m.disque(k * 1.09, t, 0.017, 0.041, OR, LAITON, 7, 0.037)
    for y in (0.489, 1.507):
        m.bloc((0, y, -0.087), (2.274, 0.086, 0.129), CHENE, BOIS)
        m.bloc((0, y + 0.021, -0.021), (2.273, 0.021, 0.027), BRONZE, LAITON)
    for j in range(4):
        x = (j - 1.5) * 0.49
        l = (0.897, 1.137, 1.165, 0.971)[(j + variante) % 4]
        with m.repere(x, 1.583, 0.104, 0.09 * (j % 3 - 1)):
            for k in (-1, 1):
                m.fut((0.091 * k, -0.078, -0.147), (0.091 * k, -0.064, 0.051), 0.021, 0.018, BRONZE, LAITON, 8)
                m.boule((0.091 * k, -0.053, 0.066), (0.023, 0.037, 0.023), OR, LAITON, 7, 3)
            lame(
                m,
                l,
                0.116 + 0.012 * (j % 2),
                variante=(j + variante) % 3,
                garde=BRONZE if (j + variante) % 2 else GRIS,
                pierre=("e18a3d", "43c7be", "a4343a", "425979")[(j + variante) % 4],
            )


def harnois(m, champs=AZUR, cuivre=BRONZE):
    """Cuirasse ouverte, posée sur une potence de bois. Aucun mannequin."""
    m.taille_douce((0, 0.079, 0), (0.953, 0.162, 0.683), NOYER, BOIS, coupe=0.091)
    m.taille_douce((0, 0.19, 0), (0.792, 0.077, 0.541), CHENE, BOIS, coupe=0.048)
    tour(
        m,
        (0, 0.211, -0.118),
        [
            (0.0, 0.141),
            (0.103, 0.134),
            (0.183, 0.092),
            (0.858, 0.063),
            (1.267, 0.067),
            (1.401, 0.092),
            (1.489, 0.054),
        ],
        CHENE,
        BOIS,
        10,
    )
    m.poutre((-0.464, 1.491, -0.119), (0.463, 1.491, -0.119), 0.077, NOYER)
    for k in (-1, 1):
        m.poutre((0, 1.081, -0.114), (k * 0.392, 1.494, -0.115), 0.052, CHENE)
        m.courbe(
            [
                (k * 0.223, 1.408, 0.138),
                (k * 0.239, 1.548, 0.077),
                (k * 0.265, 1.586, -0.057),
                (k * 0.225, 1.526, -0.221),
                (k * 0.203, 1.306, -0.224),
            ],
            0.034,
            ROUX,
            BOIS,
            7,
        )
    for j in range(4):
        y = 0.566 + j * 0.089
        tour(
            m,
            (0, y, 0),
            [(0, 0.321 - j * 0.016), (0.049, 0.305 - j * 0.016), (0.131, 0.264 - j * 0.016)],
            champs if j % 2 == 0 else GRIS,
            FER,
            18,
        )
        cercle(m, (0, y, 0), 0.317 - j * 0.016, 0.013, cuivre, LAITON, 19, frontal=False)
    for j in range(16):

        def courbe(i):
            t = (i - 8) / 8
            return [
                (t * 0.228, 0.829, 0.226 * sqrt(1.09 - 0.899 * t * t)),
                (t * 0.317, 1.214, 0.289 * sqrt(1.032 - 0.856 * t * t)),
                (t * 0.358, 1.363 - 0.092 * t * t, 0.243 * sqrt(1.031 - 0.877 * t * t)),
                (t * 0.274, 1.39 + 0.135 * t * t, 0.166 * sqrt(1.177 - 0.743 * t * t)),
            ]

        g, d = courbe(j), courbe(j + 1)
        for i in range(3):
            m.face([g[i], d[i], d[i + 1], g[i + 1]], champs if i != 1 else GRIS, FER)
        for k in (0, 3):
            rang(m, g[k], d[k], 0.013, cuivre, LAITON, 6)
    for s in (-1, 1):
        for j in range(3):
            y = 1.145 + j * 0.116
            x = s * (0.448 - 0.036 * j)
            r = 0.139 + 0.012 * j
            tour(
                m,
                (x, y, 0),
                [(0, r), (0.092, r * 0.943), (0.129, 0.835 * r), (0.199, 0.326 * r)],
                GRIS if j == 2 else champs,
                FER,
                14,
            )
            cercle(m, (x, y + 0.026, 0), r, 0.013, cuivre, LAITON, 17, frontal=False)
            m.disque(x, y + 0.075, r, 0.021, OR, LAITON, 7, 0.036)
        m.poutre((0, 1.016, 0.303), (s * 0.241, 1.224, 0.208), 0.024, cuivre, LAITON)
    with m.repere(0, 1.242, 0.306):
        astre(m, 0.123, OR, n=7)


def enseigne(m, r):
    ecu(m, r, champ=AZUR, decor=1, bord=BRONZE)
    with m.repere(0, 0, r * 0.579):
        croisees(m, r * 1.106)
        m.disque(0, 0.0, r * 0.118, 0.261 * r, BRONZE, LAITON, 15, r * 0.161)
        with m.repere(0, 0, r * 0.219):
            astre(m, 0.183 * r, OR, n=8, e=0.033)
    for a in range(8):
        t = tau * (a + 0.5) * 0.125
        m.disque(r * 1.114 * cos(t), r * 1.114 * sin(t), 0, r * 0.047, OR, LAITON, 7, 0.112 * r)


def rondache(m, mode):
    """Un râtelier sur pied présente trois écus différents."""
    m.taille_douce((0, 0.111, 0), (3.534, 0.214, 0.872), NOYER, BOIS, coupe=0.085)
    for k in range(3):
        x = (k - 1) * 1.107
        m.bloc((x, 0.714, -0.083), (0.127, 1.076, 0.155), CHENE, BOIS)
        m.poutre((x, 0.712, -0.114), (x, 0.217, -0.37), 0.091, CHENE)
        m.poutre((x, 0.511, -0.051), (x, 0.224, 0.36), 0.086, CHENE)
        with m.repere(x, 1.082 + (k % 2) * 0.173, 0.026):
            if (k + mode) % 3 == 1:
                pavois(m, 1.299, "793a31" if not mode else AZUR)
            else:
                ecu(
                    m,
                    0.473 if k != 1 else 0.58,
                    champ=(GRIS, NUIT, "457370", "94452f")[k + mode],
                    decor=(k + mode + 1) % 4,
                )
        m.bloc((x, 0.246, 0.296), (0.379, 0.071, 0.151), BRONZE, LAITON)
        m.bloc((x, 0.269, 0.391), (0.317, 0.093, 0.025), "dfcca7", ÉTOFFE)
