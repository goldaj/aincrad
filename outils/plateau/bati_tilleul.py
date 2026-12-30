"""Calcaire, gaines de buis et maisons du marché de Tolbana. Unités en mètres."""

from math import cos, sin, tau, pi, hypot, sqrt, ceil
from random import Random

from maillage import BLOC, TUILE, BOIS, CHAUX, GRÈS, ÉTOFFE, ÉMAIL, LAITON, FRUIT, PATE, TRONC, melange
from profils import tour, cercle
from lettrage import ligne
from gazon_tilleul import TAPIS, PETIT, LISIERE, LARGEUR, BUIS, BORD_DROIT, CAISSE

GRIS = "ada88b"
CRAIE = "f1e5c4"
MORTIER = "cabda1"
ACANTHE = "455539"
OLIVE = "747451"
MÉLÈZE = "674c36"
DORMANT = "4f5549"
ARGILE = "ab5648"


def fontaine(m):
    """Deux vasques ouvertes. La cote intérieure sert aussi à l'eau animée."""
    n = m.echelle(80, 48, 20)
    haut = m.echelle(56, 32, 16)
    o = (0, 0, 0)
    tour(
        m,
        o,
        [
            (-0.39, 4.145),
            (0.17, 4.145),
            (0.235, 4.07),
            (0.285, 4.01),
            (0.325, 4.0),
            (0.362, 4.05),
            (0.39, 4.04),
            (0.418, 3.966),
            (0.915, 3.966),
            (0.943, 4.08),
            (1.003, 4.14),
            (1.14, 4.14),
            (1.187, 4.08),
            (1.187, 3.89),
            (1.157, 3.852),
            (0.287, 3.852),
            (0.278, 1.281),
        ],
        "ded4af",
        GRÈS,
        n,
        doux=0.85,
    )
    tour(
        m,
        o,
        [
            (0.22, 1.34),
            (0.88, 1.34),
            (1.174, 1.28),
            (1.232, 1.18),
            (1.274, 0.865),
            (1.48, 0.797),
            (1.53, 0.769),
            (1.882, 0.682),
            (2.081, 0.579),
            (2.173, 0.575),
            (2.203, 0.659),
            (2.287, 0.659),
            (2.332, 0.574),
            (2.419, 0.574),
            (2.596, 0.654),
            (2.818, 0.704),
            (2.904, 0.617),
            (2.962, 0.584),
            (3.027, 0.612),
            (3.093, 0.736),
            (3.29, 0.934),
            (3.524, 1.127),
            (3.61, 1.201),
            (3.694, 1.237),
            (3.714, 1.304),
            (3.805, 1.321),
            (3.836, 1.306),
            (3.84, 1.213),
            (3.77, 1.183),
            (3.617, 1.066),
            (3.56, 0.23),
        ],
        "c4c6a9",
        GRÈS,
        haut,
        doux=0.84,
    )
    tour(
        m,
        o,
        [
            (3.48, 0.294),
            (3.873, 0.295),
            (3.954, 0.257),
            (4.13, 0.221),
            (4.173, 0.183),
            (4.248, 0.215),
            (4.297, 0.214),
            (4.476, 0.131),
            (4.702, 0.092),
            (4.762, 0.148),
            (4.819, 0.129),
            (4.914, 0.10),
        ],
        "8d9982",
        ÉMAIL,
        m.echelle(36, 24, 12),
    )
    if m.lisible:
        for y, r, t, ton in [
            (0.313, 4.003, 0.033, GRIS),
            (0.899, 3.975, 0.031, "a69b83"),
            (1.185, 1.228, 0.054, CRAIE),
            (1.326, 0.851, 0.037, GRIS),
            (2.197, 0.648, 0.051, CRAIE),
            (2.366, 0.615, 0.033, GRIS),
            (2.855, 0.655, 0.047, OLIVE),
            (3.025, 0.619, 0.053, "e3dabe"),
            (3.704, 1.222, 0.038, CRAIE),
            (4.248, 0.203, 0.031, OLIVE),
        ]:
            cercle(m, (0, y, 0), r, t, ton, GRÈS, n if r > 2 else haut, frontal=False, pans=m.echelle(6, 4, 3))
        for i in range(16):
            with m.repere(a=i * tau / 16):
                if not i % 2:
                    # Le fruit de la paroi est interrompu par les contreforts plats.
                    m.bloc((0, 0.647, 4.02), (0.617, 0.626, 0.114), "cabd9c", GRÈS)
                    m.bloc((0, 1.05, 4.034), (0.768, 0.301, 0.283), "efe4c0", GRÈS)
                    m.bloc((0, 0.284, 4.044), (0.679, 0.197, 0.191), "d9cda6", GRÈS)
                    m.fut((0, 3.714, 1.19), (0, 3.708, 1.412), 0.085, 0.061, "8ba092", LAITON, 10)
                if m.pres:
                    m.panneau((0.0, 0.676, 3.967), (0.016, 0, 0), (0, 0.48, 0), GRIS, GRÈS)
                    m.panneau((0.0, 1.092, 4.141), (0.014, 0, 0), (0, 0.186, 0), GRIS, GRÈS)
                # Feuilles nervurées et cuillerons sous le jet.
                for k, lignees in enumerate(
                    (
                        [
                            (1.36, 0.826, 0.045),
                            (1.57, 0.807, 0.099),
                            (1.95, 0.681, 0.071),
                            (2.075, 0.591, 0.015),
                        ],
                        [
                            (2.997, 0.631, 0.02),
                            (3.17, 0.878, 0.139),
                            (3.419, 1.12, 0.153),
                            (3.666, 1.235, 0.018),
                        ],
                    )
                ):
                    for (y, r, w), (v, s, b) in zip(lignees, lignees[1:]):
                        for t in [-1, 1]:
                            ton = ("dfdabe", "a1aa94")[(t + 1) // 2] if k else ("dfd9b7", "adb099")[(t + 1) // 2]
                            pts = [
                                (0, y, r + 0.042),
                                (w * t, y, r - 0.021),
                                (b * t, v, s - 0.021),
                                (0, v, s + 0.042),
                            ]
                            m.face(pts if t == 1 else pts[::-1], ton, GRÈS)
        for i in range(8):
            with m.repere(a=tau * i / 8):
                m.fut((0, 4.26, 0.158), (0, 4.58, 0.087), 0.065, 0.024, "bdd4b7", LAITON, 6)
    # Fond d'eau visible derrière les remous si le courant passe hors portée.
    for y, r in ((0.987, 3.861), (3.709, 1.18)):
        m.fut((0, y - 0.045, 0), (0, y, 0), r, r, "617d76", ÉMAIL, n)


def tablier(m):
    """Pli tombant de la nappe et bords dentelés, prix en petites cases."""
    for s in (-1, 1):
        for j in (-1, 1):
            m.bloc((s * 1.912, 0.422, j * 0.47), (0.093, 1.004, 0.095), "56442e", BOIS)
        m.bloc((s * 1.912, 0.205, 0), (0.07, 0.135, 1.012), "655133", BOIS)
        m.poutre((s * 1.91, 0.754, 0.441), (s * 1.46, 0.5, 0.456), 0.06, "544833", BOIS)
    m.bloc((0, 0.862, 0), (4.065, 0.108, 1.083), "705134", BOIS)
    m.bloc((0, 0.925, 0), (4.105, 0.029, 1.148), "bf5555", ÉTOFFE)
    for s in (-1, 1):
        for trans in (True, False):
            with m.repere(a=(pi / 2 if trans else 0) + (pi if s < 0 else 0)):
                w, d = (1.143, 2.053) if trans else (4.108, 0.574)

                def point(t, k):
                    r = 0.027 + 0.031 * cos(t * tau * 5.2) + 0.012 * sin(t * 24)
                    return (t, 0.939 - (0.217 + 0.033 * cos(t * 6.2)) * k, d + r * k)

                n = ceil(w * m.echelle(21, 8, 2))
                for i in range(n):
                    a, b = w * (i / n - 0.5), w * ((i + 1) / n - 0.5)
                    m.face(
                        [point(a, 1), point(b, 1), point(b, 0), point(a, 0)],
                        melange("a14751", 0.96 + 0.12 * cos(5.2 * 31 * (a + b) / 10)),
                        ÉTOFFE,
                    )
                    if m.pres:
                        x0, y0, z0 = point(a, 0.87)
                        x1, y1, z1 = point(b, 0.87)
                        m.face(
                            [
                                (x0, y0, z0 + 0.005),
                                (x1, y1, z1 + 0.005),
                                (x1, y1 + 0.008, z1 + 0.005),
                                (x0, y0 + 0.008, z0 + 0.005),
                            ],
                            "d29153",
                            ÉTOFFE,
                        )
    for i, (x, angle) in enumerate(
        [(-1.551, -0.027), (-0.831, 0.04), (0.028, -0.083), (0.864, 0.0), (1.485, 0.073)]
    ):
        with m.repere(x, 0.064, 0.149 if i in (0, 2, 4) else 0.031, angle):
            ton = ("617442", "5c5634", "534b2f", "31502b", "52622c")[i]
            m.bloc((0, 0.091, 0), (0.578, 0.122, 0.703), ton, BOIS)
            for s in (-1, 1):
                m.bloc((s * 0.277, 0.288, 0), (0.041, 0.524, 0.726), ton, BOIS)
                m.bloc((0, 0.293, s * 0.356), (0.534, 0.482, 0.04), melange(ton, 0.851), BOIS)
                m.bloc((0, 0.541, s * 0.357), (0.589, 0.038, 0.052), melange(ton, 1.671), BOIS)
                if m.pres:
                    for k in (-1, 1):
                        m.bloc((k * 0.251, 0.286, s * 0.38), (0.031, 0.507, 0.015), melange(ton, 1.262), BOIS)
                        for y in (0.072, 0.503):
                            m.disque(k * 0.252, y, s * 0.393, 0.014, "a68a58", LAITON, 7, 0.01)
            if i % 2:
                m.bloc((0, 0.539, 0), (0.55, 0.029, 0.692), melange(ton, 0.881), BOIS)
    if not m.lisible:
        return
    g = Random(620)
    for i in range(10):
        x = (i - 4.5) * 0.391
        for j, z in enumerate([-0.296, 0.127]):
            m.bloc(
                (x, 0.949, z), (0.348, 0.019, 0.286), g.choice(["aa5750", "bb6652", "d49677", "ebbc91"]), ÉTOFFE
            )
            if not m.pres:
                continue
            for k in (-1, 0, 1):
                with m.repere(x + k * 0.105, 0.961, z):
                    teinte = g.choice(("4c9f96", "cd8b52", "956786", "a4393c", "81ac7a", "f4bf52", "bdd3d9"))
                    if (i + j) % 3:
                        m.fut((0, 0, 0), (0, 0.02, 0), 0.044, 0.039, "eccb75", LAITON, 8)
                        m.boule((0, 0.019, 0), (0.035, 0.025, 0.042), teinte, ÉMAIL, 6, 3)
                    else:
                        m.poutre((0, 0.01, -0.109), (0, 0.01, 0.093), 0.023, "caa755", LAITON)
                        m.boule((0, 0.02, 0.055), (0.039, 0.032, 0.039), teinte, FRUIT, 6, 3)
            m.bloc((x - 0.063, 0.953, z + 0.18), (0.167, 0.021, 0.054), "f9dfa5", ÉTOFFE)


def baie(m, x, y, z, w, h, haut=0.0, vitre="446d71", bois=DORMANT, porte=False, paire=False, bandeau=False):
    """Tableau creux avec claveaux, croisée et linteau, ou deux vantaux."""
    r = 0.5 * w
    y0 = y + h - haut
    fin = 0.081 if porte else 0.047
    chaine = 0.168 if porte else 0.087
    m.bloc((x, (y + y0) / 2, z + 0.021), (w + 0.018, y0 - y, 0.032), "292e2c", BOIS)
    if haut:
        n = m.echelle(16, 12, 8)
        m.arc(x, y0, z + 0.079, r, chaine, 0.161, MORTIER, GRÈS, haut / r, segments=n)
        # Remplir les tympans jusqu'à la vraie ellipse.
        for j in range(n):
            a = pi * j / n
            b = pi * (j + 1) / n
            m.face(
                [
                    (x, y0 - 0.003, z + 0.043),
                    (x + r * cos(a), y0 + haut * sin(a), z + 0.043),
                    (x + r * cos(b), y0 + haut * sin(b), z + 0.043),
                ],
                vitre,
                BOIS if porte else ÉMAIL,
            )
        if m.lisible:
            m.arc(x, y0, z + 0.067, r - 0.045, 0.044, 0.094, bois, BOIS, haut / r, segments=n)
    else:
        m.bloc((x, y + h + 0.038, z + 0.07), (w + 2 * chaine, 0.114, 0.146), MORTIER, GRÈS)
    if porte:
        n = m.echelle(14, 6, 2)
        for i in range(n):
            u = (i + 0.5) * w / n - r
            a = y0 + haut * sqrt(max(0.0, 1.0 - (u / r) ** 2))
            m.bloc(
                (x + u, (y + a) * 0.5, z + 0.054),
                (w / n * 0.976, a - y, 0.024),
                melange(vitre, 0.974 + 0.05 * sin(14 * i)),
                BOIS,
            )
        for t in (0.037, 0.641) if bandeau else (0.105, 0.587):
            m.bloc((x, y + t * (y0 - y), z + 0.093), (w, 0.122, 0.054), bois, BOIS)
        if paire:
            m.bloc((x, y + 0.5 * h, z + 0.092), (0.076, h, 0.042), bois, BOIS)
        if m.lisible:
            for t in (-1, 1) if paire else (1,):
                u = x + 0.083 * t if paire else x + r - 0.171
                prise = y + (0.149 if bandeau else 0.0)
                m.bloc(
                    (u, prise + 1.064, z + 0.134), (0.147, 0.638 if bandeau else 0.251, 0.034), "534c35", LAITON
                )
                m.fut(
                    (u, prise + 0.831, z + 0.203),
                    (u, prise + 1.272, z + 0.203),
                    0.023,
                    0.022,
                    "b9ac85" if bandeau else "95805c",
                    LAITON,
                    10,
                    cap=True,
                )
                for k in (0.833, 1.271):
                    m.fut(
                        (u, prise + k, z + 0.139), (u, prise + k, z + 0.201), 0.035, 0.023, "857550", LAITON, 8
                    )
    else:
        m.bloc((x, 0.5 * (y + y0), z + 0.052), (w - 0.027, y0 - y, 0.024), vitre, ÉMAIL)
        if m.lisible:
            m.bloc((x, 0.5 * (y + y0), z + 0.092), (0.052, y0 - y, 0.044), bois, BOIS)
            m.bloc((x, y + (y0 - y) * 0.51, z + 0.088), (w, 0.046, 0.039), bois, BOIS)
            if haut:
                m.bloc((x, y0, z + 0.081), (w, 0.078, 0.052), bois, BOIS)
        m.bloc((x, y - 0.052, z + 0.118), (w + 2 * chaine + 0.063, 0.097, 0.241), MORTIER, GRÈS)
    if m.lisible:
        for t in (-1, 1):
            m.bloc((x + t * (r - fin * 0.5), (y + y0) / 2, z + 0.094), (fin, y0 - y, 0.081), bois, BOIS)
            m.bloc((x + t * (r + chaine * 0.5), (y + y0) / 2, z + 0.079), (chaine, y0 - y, 0.162), MORTIER, GRÈS)
            if m.pres and porte:
                for k in range(1, ceil((y0 - y) / 0.28)):
                    m.panneau(
                        (x + t * (r + chaine * 0.5), y + k * 0.28, z + 0.162),
                        (chaine, 0, 0),
                        (0, 0.009, 0),
                        "85735c",
                        GRÈS,
                    )


def enseigne(m, x, y, z, w, h, rouge, texte):
    ton = "90314a" if rouge else "f4c754"
    m.bloc((x, y, z + 0.142), (w, h, 0.148), ton, ÉTOFFE)
    for k in (-1, 1):
        m.bloc((x, y + k * (0.5 * h - 0.017), z + 0.215), (w + 0.037, 0.054, 0.03), CRAIE, GRÈS)
    if m.pres:
        ligne(
            m,
            lambda u, v, d: (u, v, z + 0.219 + d),
            texte,
            (x, y),
            0.86 * w,
            0.448 * h,
            "fff3bc",
            "906933" if not rouge else "64353e",
            1.24,
        )


def crepi(m, w, d, h, ton, socle=0.987, base=GRIS):
    m.bloc((0, h / 2 - 0.601, 0), (w, h + 1.206, d), ton, CHAUX)
    m.bloc((0, socle * 0.5 - 0.512, 0), (w + 0.056, socle + 1.024, d + 0.06), base, BLOC)
    if m.lisible:
        for t in (-1, 1):
            for s in (-1, 1):
                for i in range(ceil((h - socle) * 0.627)):
                    y = socle + 0.481 + i * 1.58 + (1.54 if t * s < 0 else 0)
                    if y > h - 0.4:
                        break
                    teinte = melange(ton, 0.803 + 0.172 * m.r.random())
                    m.bloc((t * (w * 0.5 - 0.212), y, s * (d * 0.5 - 0.176)), (0.462, 0.22, 0.405), teinte, GRÈS)
                    m.bloc(
                        (t * (w * 0.5 - 0.109), y - 0.224, s * (d * 0.5 - 0.111)),
                        (0.263, 0.201, 0.27),
                        melange(teinte, 1.064),
                        GRÈS,
                    )


def maison_gauche(m):
    # La rue aborde la face orientale du logis. Le faîte se termine
    # au-dessus de la baie étroite de la soupente.
    crepi(m, 12.64, 8.64, 7.914, "ebe4c2", 1.071, "928a79")
    # Maison mitoyenne en retrait et loggia couverte sur le flanc.
    with m.repere(x=-3.535, z=-0.117):
        crepi(m, 5.483, 8.326, 11.795, "ede4c2", 0.89)
        m.bloc((0, 11.858, 0), (5.497, 0.289, 8.627), "edd9b5", GRÈS)
        # Murs mitoyens en gradins, visibles de profil au-dessus des pans rouges.
        # Les hauteurs décroissent vers le rebord sans fermer les fenêtres.
        for j, (u, v, l, d, h) in enumerate(
            (
                (-1.171, -1.621, 2.966, 4.982, 2.638),
                (1.496, -2.671, 2.211, 2.877, 1.482),
                (-1.425, 2.508, 2.492, 3.051, 0.938),
            )
        ):
            with m.repere(u, 11.876, v):
                m.bloc((0, h * 0.5, 0), (l, h, d), ("e9debd", "efdbbe", "e3dcb7")[j], CHAUX)
                m.bloc((0, h, 0), (l + 0.142, 0.148, d + 0.169), "cfc4aa", GRÈS)
                with m.repere(z=d * 0.5):
                    baie(
                        m, 0.13, 0.286 if j else 0.982, 0.018, 0.446, 0.754 if j != 2 else 0.418, vitre="475150"
                    )
                if j == 0:
                    with m.repere(x=l * 0.5, a=-pi * 0.5):
                        baie(m, -0.625, 1.716, 0.029, 0.407, 0.575, vitre="524b4b")
                        baie(m, 0.718, 1.716, 0.029, 0.407, 0.575, vitre="524b4b")
        if m.lisible:
            for i in range(7):
                m.bloc((2.72, 11.641, -3.734 + i * 1.251), (0.351, 0.218, 0.193), "ac9981", GRÈS)
        for k in (-1, 1):
            with m.repere(x=2.743 * k, a=-pi * 0.5 * k):
                for i in range(-1, 2):
                    baie(m, i * 2.381, 10.644, 0.0, 0.409, 0.995, vitre="4c554e")
            with m.repere(z=4.179 * k, a=pi if k < 0 else 0):
                for i in (-1, 1):
                    baie(m, i, 10.468, 0.0, 0.41, 0.917, vitre="51616a")
    with m.repere(x=2.485, z=-0.747):
        m.toit(8.112, 9.98, 7.864, 3.42, (TUILE, "6e554b", "5a4138"))
    for s in (-1, 1):
        with m.repere(x=s * 6.32, z=-0.747 if s == 1 else -0.117, a=-s * pi * 0.5):
            if s == 1:
                for k in (-1, 1):
                    # Le nu du tympan de toit est à 22,1 cm de la façade.
                    m.poutre((0.0, 11.285, 0.302), (k * 4.989, 7.864, 0.302), 0.212, "80624c", BOIS)
                    m.poutre((0.0, 10.944, 0.271), (k * 4.476, 7.859, 0.271), 0.147, "f3e5cb", GRÈS)
                    if m.lisible:
                        for j in range(9):
                            a = (j + 0.5) / 9
                            m.poutre(
                                (k * 4.901 * a, 11.285 - 3.361 * a, 0.157),
                                (k * 4.901 * a, 11.285 - 3.361 * a, 0.351),
                                0.108,
                                "614037",
                                BOIS,
                            )
            m.bloc((0, 7.922, 0.159), (9.423 if s == 1 else 8.67, 0.117, 0.386), "c9b797", GRÈS)
            for k in (-1, 1):
                baie(m, 0.194 + k * 1.201, 5.172, 0.015, 1.066, 1.921, 0.513, "404d49")
                baie(m, 0.29 + k * 2.176, 3.579, 0.015, 0.305, 0.598, vitre="4f5953")
            baie(m, 0.174, 8.682, 0.257 if s == 1 else 0.019, 0.625, 1.337, 0.291, "233635")
            baie(m, 0.211, 3.532, 0.018, 0.337, 0.706, vitre="3f4136")
            if m.lisible and s == 1:
                for k in (-1, 1):
                    m.bloc((0.174 + k * 0.391, 9.18, 0.316), (0.124, 1.187, 0.158), "ccba92", GRÈS)
                    for x in (-0.96, 1.369):
                        m.bloc((x + k * 0.431, 6.014, 0.099), (0.058, 1.54, 0.075), "69573c", BOIS)
                        if k > 0:
                            m.bloc((x, 5.189, 0.109), (1.412, 0.124, 0.227), "b1a589", GRÈS)
            baie(m, 0.18, 0.036, 0.034, 1.996, 2.1, vitre="3b89bb", bois="426775", porte=True, paire=True)
            baie(m, -2.208, 0.46, 0.033, 0.516, 1.93, vitre="76ac9e", bois="647663")
            enseigne(m, 0.19, 2.749, 0.0, 2.337, 0.683, False, "LUEURS")
            m.bloc((0, 2.824, 0.019), (8.64, 0.042, 0.071), "b39f83", GRÈS)
    for s in (-1, 1):
        with m.repere(z=s * 4.32, a=0 if s == 1 else pi):
            for k in range(5):
                x = (k - 2) * 2.505
                baie(
                    m,
                    x,
                    0.435 if k % 2 else 0.076,
                    0.036,
                    0.889 if k % 2 else 1.236,
                    1.658 if k % 2 else 2.231,
                    vitre="7a9a94",
                    bois="495853",
                    porte=k % 2 == 0,
                )
                baie(m, x, 3.231, 0.0, 0.892, 1.333, 0.0, "6996af")
            m.bloc((0, 4.899, 0.557), (12.66, 0.136, 1.154), "764c3b", BOIS)
            m.face(
                [(-6.544, 4.761, 1.376), (6.487, 4.761, 1.376), (6.487, 6.817, 0.01), (-6.544, 6.817, 0.01)],
                "b06955",
                TUILE,
            )
            if m.lisible:
                for i in range(39):
                    x = -6.435 + i * 0.338
                    m.fut((x, 4.804, 1.404), (x, 6.838, 0.014), 0.044, 0.044, "8d4636", TUILE, 6)
    # Les souches se détachent sur le ciel de la place. Coiffe et
    # rangs de brique à lire depuis la rue, même de profil.
    for x, z in [(4.298, -1.837), (-4.18, -0.399)]:
        m.bloc((x, 10.824, z), (1.132, 3.472, 1.094), "aa8c79", BLOC)
        m.bloc((x, 12.483, z), (1.224, 0.226, 1.177), "bfa08a", GRÈS)
        m.bloc((x, 12.611, z), (0.706, 0.082, 0.64), "674842", BLOC)
        if m.lisible:
            for j in range(7):
                m.bloc((x, 10.501 + j * 0.281, z), (1.149, 0.033, 1.112), "876956", BLOC)
            m.taille_douce((x, 12.259, z), (1.208, 0.128, 1.183), "80665d", GRÈS, coupe=0.062)


def retour_vert(m):
    """Le petit pignon devant la toiture de l'auberge. La ruelle reste au nu de la façade ouest."""
    with m.repere(x=-2.526, z=4.32):
        # Surplomb au-dessus de la devanture. L'aile s'arrête avant le beffroi.
        m.bloc((0, 4.918, 0.295), (4.187, 3.346, 0.648), "92a38e", CHAUX)
        m.bloc((0, 3.281, 0.356), (4.297, 0.14, 0.798), "716955", BOIS)
        for k in (-1, 1):
            m.face(
                [
                    (k * 2.091, 6.53, 0.614),
                    (k * 2.091, 6.53, -0.33),
                    (k * 2.091, 6.754, -0.33),
                    (k * 2.091, 6.654, 0.614),
                ],
                "a2b3a1",
                CHAUX,
            )
            for s in (-0.324, 0.62):
                m.face([(0.0, 8.122, s), (k * 2.092, 6.573, s), (0.0, 6.573, s)], "9db19a", CHAUX)
            m.face(
                [(0, 8.193, 0.871), (k * 2.314, 6.531, 0.871), (k * 2.314, 6.531, -1.647), (0, 8.193, -1.647)],
                "534649",
                TUILE,
                [(0.0, 0.0), (1.6, 0.0), (1.6, 1.3), (0, 1.3)],
            )
            m.poutre((0, 8.177, 0.872), (k * 2.327, 6.518, 0.872), 0.153, "4b3932", BOIS)
            m.poutre((0, 7.976, 0.771), (k * 2.094, 6.496, 0.771), 0.089, "b6aa80", GRÈS)
            m.poutre((k * 1.683, 2.476, 0.131), (k * 1.683, 3.236, 0.67), 0.124, "705644", BOIS)
            m.bloc((k * 1.68, 3.162, 0.491), (0.159, 0.153, 0.989), "513d33", BOIS)
            if m.lisible:
                for i in range(9):
                    u = (i + 0.28) / 9.0
                    h = 8.209 - 1.651 * u
                    m.fut((k * 2.314 * u, h, -1.54), (k * 2.314 * u, h, 0.88), 0.032, 0.046, "6c504a", TUILE, 5)
        baie(m, 0.167, 4.678, 0.623, 0.796, 1.303, 0.094, "3c4a4b")
        baie(m, 0.167, 3.703, 0.623, 0.393, 0.544, vitre="435355")
        if m.lisible:
            # Volets rabattus et ferrures de la petite baie.
            for k in (-1, 1):
                m.taille_douce(
                    (0.167 + 0.688 * k, 5.308, 0.697), (0.369, 1.213, 0.081), "72735f", BOIS, coupe=0.012
                )
                for t in (4.883, 5.731):
                    m.bloc((0.167 + 0.702 * k, t, 0.743), (0.327, 0.041, 0.013), "494039", BOIS)
            for i in range(7):
                x = (i - 3) * 0.527
                m.bloc((x, 3.206, 0.518), (0.119, 0.129, 0.728), "62483d", BOIS)
    # La seconde pente décroche vers les trois baies de la ruelle.
    with m.repere(x=-5.41, z=4.32):
        m.face(
            [(-0.918, 5.418, 0.616), (0.876, 5.418, 0.616), (0.876, 6.567, -1.772), (-0.918, 6.567, -1.772)],
            "874638",
            TUILE,
        )
        m.poutre((-0.933, 5.39, 0.609), (0.899, 5.39, 0.609), 0.139, "674331", BOIS)
        baie(m, 0.064, 3.911, 0.019, 0.626, 1.067, 0.14, "435756")
        if m.lisible:
            for j in range(9):
                x = -0.901 + j * 0.216
                m.fut((x, 5.442, 0.651), (x, 6.621, -1.852), 0.053, 0.043, "934e44", TUILE, 6)
    # Des piédroits plaqués et un dessous de bois donnent une profondeur
    # au comptoir fermé sans ajouter de pied saillant sur les dalles.
    for x in (-5.977, -3.228, -0.692):
        m.bloc((x, 1.436, 4.459), (0.208, 2.913, 0.329), "676150", BOIS)
        m.bloc((x, 0.197, 4.475), (0.298, 0.547, 0.371), "817968", GRÈS)
        m.bloc((x, 2.877, 4.52), (0.321, 0.243, 0.492), "95816d", BOIS)
    m.bloc((-3.355, 3.039, 4.621), (5.744, 0.184, 0.692), "66503b", BOIS)


def croisee_de_l_auberge(m):
    """Quatre vitres à feuillure. Le dormant est inclus dans la cote hors tout."""
    with m.repere(-0.692, 2.012, 0.003):
        # Tableau à l'ombre côté haut. La traverse centrale reste fine.
        m.bloc((0, 0, 0.027), (0.532, 0.6, 0.051), "382e28", BOIS)
        for k in (-1, 1):
            for j in (-1, 1):
                m.bloc(
                    (k * 0.114, j * 0.127, 0.06), (0.212, 0.251, 0.023), "7fa2ae" if j < 0 else "7c968b", ÉMAIL
                )
            m.taille_douce((k * 0.237, 0, 0.087), (0.048, 0.583, 0.074), "594c41", BOIS, coupe=0.008)
            m.taille_douce((0, k * 0.27, 0.087), (0.529, 0.047, 0.083), "615645", BOIS, k=0, coupe=0.006)
        m.bloc((0, 0.0, 0.087), (0.045, 0.519, 0.058), "635441", BOIS)
        m.bloc((0, 0.0, 0.087), (0.444, 0.038, 0.049), "524a44", BOIS)
        # Rejet d'eau et larmier. Cotes réduites pour dégager le haut des vitres.
        m.bloc((0, -0.294, 0.099), (0.553, 0.049, 0.166), "89745b", GRÈS)
        m.bloc((0, 0.292, 0.082), (0.548, 0.036, 0.164), "5f564d", GRÈS)
        if m.pres:
            for k in (-1, 1):
                for i in (-1, 1):
                    m.disque(k * 0.235, i * 0.242, 0.126, 0.008, "967955", LAITON, n=8, h=0.008)
            m.bloc((0.0, -0.269, 0.142), (0.536, 0.014, 0.06), "ad9276", GRÈS)
            m.bloc((0.0, 0.267, 0.128), (0.507, 0.011, 0.036), "392b24", BOIS)


def maison_droite(m):
    # Maison de l'auberge. La tour se dresse en retour d'équerre
    # sur le porche ombragé à l'ouest.
    crepi(m, 12.64, 8.64, 6.818, "99b59e", 1.162, "a5937d")
    retour_vert(m)
    # Les deux pans s'arrêtent aux jouées de la tour, sans corniche
    # au travers de sa croisée.
    with m.repere(x=-3.096, a=pi * 0.5):
        m.toit(9.068, 6.929, 6.769, 1.074, (TUILE, "754540", "684539"))
    x = 3.17
    z = 0.976
    w = 6.328
    with m.repere(x=x, z=z):
        m.bloc((0, 7.797, 0), (w, 3.387, w + 0.535), "9fbeac", CHAUX)
        m.bloc((0, 9.344, 0), (w + 0.19, 0.207, w + 0.711), "a69c86", GRÈS)
        # Croupe carrée légèrement concave, chaque pan reçoit des tiges.
        for k in range(4):
            with m.repere(a=k * pi / 2):
                r = 3.537
                f = 9.468
                h = 4.198
                m.face([(-r, f, r), (r, f, r), (0, f + h, 0)], "662833", TUILE, [(0, 1.7), (2.4, 1.7), (1.2, 0)])
                m.poutre((-r, f, r), (r, f, r), 0.109, "503538", BOIS)
                if m.lisible:
                    for i in range(-13, 14):
                        m.fut(
                            (i * 0.259, f - 0.08, r + 0.112),
                            (0.0, f + h, 0.097),
                            0.073,
                            0.028,
                            "a2626b",
                            TUILE,
                            m.echelle(7, 4, 4),
                        )
                baie(m, 0.0, 6.518, 3.444 if k % 2 == 0 else 3.183, 0.88, 1.53, 0.031, "5f9588")
        m.fut((0, 13.553, 0), (0, 14.163, 0), 0.078, 0.011, "67645c", LAITON, 8)
    for s in (-1, 1):
        with m.repere(z=s * 4.32, a=0 if s == 1 else pi):
            baie(m, x * s, 0.041, 0.046, 1.938, 3.18, 0.905, "558786", "476664", True, True)
            enseigne(m, x * s, 3.802, 0.0, 2.646, 0.621, True, "AUBERGE")
            for t in (0.53,) if s == 1 else (0.53, -1.647, -4.331):
                baie(m, t * s, 4.217, 0, 0.871, 1.354, 0.0, "65929a")
            for u in (-4.541, -1.754):
                baie(m, u * s, 0.352, 0.032, 1.301, 2.012, 0.539, "567975")
            m.bloc((4.923 * s, 2.651, 0.132), (0.419, 1.427, 0.161), "833448", ÉTOFFE)
            if m.lisible:
                for i in range(4):
                    m.disque(4.923 * s, 2.208 + 0.291 * i, 0.226, 0.069, "d6bba1", ÉMAIL, n=8, h=0.009)
    with m.repere(x=-6.32, a=pi * 0.5):
        # AJ02-0030000. Fenêtre à quatre carreaux, renfoncement
        # dissymétrique, deux poignées centrées et soubassement de brique.
        m.bloc((-2.978, 2.961, 0.085), (2.684, 7.032, 0.281), "d5c9b0", CHAUX)
        m.bloc((-2.979, 0.117, 0.107), (2.697, 2.087, 0.301), "918764", BLOC)
        croisee_de_l_auberge(m)
        baie(m, 1.482, 0.012, 0.035, 1.858, 2.492, 0.679, "61442f", "58533c", True, True, True)
        m.bloc((0, 3.196, 0.217), (8.691, 0.083, 0.476), "c1afa0", GRÈS)
        for i in (-1, 0, 1):
            baie(m, 2.584 * i, 4.251, 0.0, 0.913, 1.791, 0.362, "728483")
    with m.repere(x=6.32, a=-pi * 0.5):
        for u in (-2.681, -0.47, 2.061):
            baie(m, u, 1.841, 0.0, 1.161, 1.255, 0.101, "5a806e")
            baie(m, u, 4.946, 0.0, 0.972, 1.241, 0.0, "719c91")


def ruelle(m, loin):
    # Les différentes pentes de couverture laissent voir les attiques
    # et des pans de pignon en profondeur derrière la place.
    tons = ("e7e1ca", "df9866", "e2ba80") if not loin else ("f2ebd5", "ddc9ac", "efd8ca")
    for j in range(3):
        w = 4.553
        d = 8.522 if loin else 7.676
        h = (11.63, 14.173, 12.019)[j] if loin else (5.827, 6.526, 7.264)[j]
        with m.repere(x=(j - 1) * 4.597, z=(j - 1) * 0.063):
            crepi(m, w, d, h, tons[j], 1.017, "989275" if j == 1 else "b09c7f")
            if j == 2 or loin and not j:
                with m.repere(a=pi / 2):
                    m.toit(
                        d + 0.403, w + 0.369, h - 0.053, 2.026, (TUILE, "98574b" if j else "71514c", "533b34")
                    )
            elif j == 1:
                m.toit(w + 0.205, d + 0.78, h - 0.035, 1.912, (TUILE, "bc6752", "834a38"))
            else:
                m.bloc((0, h - 0.05, 0), (w + 0.219, 0.178, d + 0.369), "bc6c4a", GRÈS)
            m.bloc((1.275, h - 0.012, -0.671), (0.661, 3.322, 0.719), "cfb9a2", BLOC)
            for s in (-1, 1):
                with m.repere(z=s * d * 0.5, a=pi if s < 0 else 0):
                    if j:
                        baie(
                            m,
                            -0.961,
                            0,
                            0.034,
                            1.492,
                            2.732,
                            0.064,
                            "6c9eb3" if j == 2 else "527d79",
                            "3c5a54",
                            True,
                            True,
                        )
                        baie(m, 1.107, 1.264, 0, 0.44, 0.878, 0.081, "675846")
                    else:
                        for k in (-1, 1):
                            baie(m, k * 1.026, 0.321, 0.032, 1.495, 2.284, 0.661, "3f7666")
                    for k in range(int(h / 3) - 1 if h > 8 else 1):
                        for u in (-0.99, 1.043):
                            baie(
                                m,
                                u,
                                3.591 + 2.641 * k,
                                0.01,
                                0.87 if j else 0.523,
                                1.29,
                                0.0,
                                "539285" if j else "4c514e",
                            )
            if j != 1:
                s = j - 1
                with m.repere(x=s * w * 0.5, a=-s * pi * 0.5):
                    for u in (-2.238, 0.08, 2.211):
                        baie(m, u, 1.805, 0.0, 0.873, 1.186, 0.0, "588080")
                        baie(m, u, 4.05, 0.0, 0.587, 0.782, 0.0, "717663")


def carreau(m, x, z, u, v, y, ton, mat=GRÈS):
    m.face([(x, y, z), (x, y, v), (u, y, v), (u, y, z)], ton, mat)


def rive(m, a, b, largeur, base, sommet, ton, unit=0.526):
    x, z = a
    dx, dz = b[0] - x, b[1] - z
    l = hypot(dx, dz)
    ux, uz = dz * largeur * 0.5 / l, -dx * largeur * 0.5 / l
    n = ceil(l / unit) if m.lisible else max(1, ceil(l / 3.0))
    for k in range(n):

        def p(t, s, y):
            return (x + t * dx + s * ux, y, z + t * dz + s * uz)

        f, g = (k + 0.015) / n, (k + 0.985) / n
        t = melange(ton, m.r.uniform(0.723, 1.071))
        if m.pres:
            # Remplir le joint de mortier sous le lit des pierres.
            for s in (-1, 1):
                m.face(
                    [
                        p(k / n, 0.911 * s, 0.025),
                        p(k / n, 0.911 * s, sommet - 0.017),
                        p((k + 1) / n, 0.911 * s, sommet - 0.017),
                        p((k + 1) / n, 0.911 * s, 0.025),
                    ],
                    "6f523d",
                    GRÈS,
                )
        m.face([p(f, -1, sommet), p(f, 1, sommet), p(g, 1, sommet), p(g, -1, sommet)], t, GRÈS)
        for s in (-1, 1):
            m.face([p(f, s, base), p(f, s, sommet), p(g, s, sommet), p(g, s, base)], t, GRÈS)


def couronnement(m, contour, i, largeur, sommet, ton, pas=0.502):
    """Bordure coudée. Réunir les deux demi-largeurs à la bissectrice.

    Les pierres des deux tronçons d'un virage partagent la même coupe.
    Les joints en creux reposent sur une semelle continue de mortier.
    """

    def normale(k):
        x, z = contour[k % len(contour)]
        u, v = contour[(k + 1) % len(contour)]
        l = hypot(u - x, v - z)
        return (v - z) / l, (x - u) / l

    def raccord(k):
        x, z = normale(k - 1)
        u, v = normale(k)
        rapport = 1.0 / (1.0 + x * u + z * v)
        return (x + u) * rapport, (z + v) * rapport

    x, z = contour[i]
    u, v = contour[(i + 1) % len(contour)]
    debut, fin = raccord(i), raccord(i + 1)
    perpendiculaire = normale(i)
    longueur = hypot(u - x, v - z)
    rayon = largeur * 0.5
    k = max(1, round(longueur / pas)) if m.lisible else 1

    def bord(t, r, h, coupe):
        a, b = coupe
        return (x + (u - x) * t + a * r, h, z + (v - z) * t + b * r)

    def rangee(g, d, r, h, coupe_g, coupe_d):
        return [
            bord(g, -r, h, coupe_g),
            bord(d, -r, h, coupe_d),
            bord(d, r, h, coupe_d),
            bord(g, r, h, coupe_g),
        ]

    def chants(a, b, teinte, tranches=(0, 1, 2, 3)):
        for t in tranches:
            j = (t + 1) % 4
            m.face([a[t], a[j], b[j], b[t]], teinte, GRÈS)

    mortier = rangee(0.0, 1.0, rayon - 0.002, sommet - 0.013, debut, fin)
    assise = rangee(0.0, 1.0, rayon - 0.002, -0.027, debut, fin)
    m.face(mortier, "87614a", GRÈS)
    chants(assise, mortier, "825d44", (0, 2))
    for j in range(k):
        coupe_g = debut if not j else perpendiculaire
        coupe_d = fin if j == k - 1 else perpendiculaire
        joint = 0.0061 / longueur if m.lisible else 0.0
        g, d = j / k + joint, (j + 1) / k - joint
        teinte = melange(ton, 0.907 + 0.116 * sin(i * 13.47 + j * 7.095))
        if m.lisible:
            # Deux millimètres de jeu, arête reprise sur huit millimètres.
            soubassement = rangee(g, d, rayon, 0.022, coupe_g, coupe_d)
            flanc = rangee(g, d, rayon, sommet - 0.009, coupe_g, coupe_d)
            recul = 0.011 / longueur
            lit = rangee(g + recul, d - recul, rayon - 0.008, sommet, coupe_g, coupe_d)
            chants(soubassement, flanc, melange(teinte, 0.781))
            chants(flanc, lit, melange(teinte, 1.046))
        else:
            lit = rangee(g, d, rayon, sommet, coupe_g, coupe_d)
            chants(assise, lit, teinte, (0, 2))
        m.face(lit, teinte, GRÈS)


def quart(m, g, x, z, u, v, h, ton, *, retrait=0.013, nu=0.031, bas=0.038):
    """Pierre ébréchée. Les bandes du biseau accrochent la lumière rasante."""
    if not m.lisible:
        carreau(m, x, z, u, v, h, ton)
        return
    a, b, c, d = x + retrait, u - retrait, z + retrait, v - retrait
    e = min(nu, 0.192 * (d - c), 0.19 * (b - a))

    def polygone(q):
        return [
            (a + q, c + e),
            (a + q, d - e * 0.48),
            (a + e, d - q),
            (b - e, d - q),
            (b - q, d - 0.41 * e),
            (b - q, c + 0.88 * e),
            (b - 0.66 * e, c + q),
            (a + e, c + q),
        ]

    bord = polygone(0.0)
    table = polygone(min(0.006, 0.281 * e))
    milieu = ((a + b) * 0.5, h, (c + d) * 0.5)
    ombre = melange(ton, 0.423)
    for i, p in enumerate(bord):
        j = (i + 1) % 8
        q = bord[j]
        r, t = table[i], table[j]
        haut = (r[0], h, r[1])
        fin = (t[0], h, t[1])
        m.face([milieu, haut, fin], ton, GRÈS)
        if not m.pres:
            continue
        creux = h - 0.0036
        m.face([haut, (p[0], creux, p[1]), (q[0], creux, q[1]), fin], melange(ton, g.uniform(0.71, 1.121)), GRÈS)
        m.face([(p[0], creux, p[1]), (p[0], bas, p[1]), (q[0], bas, q[1]), (q[0], creux, q[1])], ombre, GRÈS)


def dallage(m):
    # Le grand côté des assises vise le fond de la contre-allée.
    carreau(m, 182.626, -3081.279, 213.278, -3054.361, 0.0387, "756352")
    g = Random(2611)
    x = 182.626
    j = 0
    while x < 213.211:
        u = min(213.278, x + g.uniform(0.591, 0.813))
        z = -3081.279
        while z < -3054.421:
            v = min(-3054.361, z + (g.uniform(1.026, 1.658) if z > -3081.1 or j % 2 else 0.716))
            if u - x > 0.064 and v - z > 0.065:
                ton = melange(
                    g.choice(["dfcbb1", "e5d7b6", "ebdcbf", "d4c6a9", "d5c9b0", "e4d7c0", "cec4b1"]),
                    g.uniform(0.777, 1.036),
                )
                h = 0.051 + g.uniform(0.0, 0.005)
                if z > -3068.6 or x < 187.6 or u > 211.6 or v < -3079.93:
                    quart(m, g, x, z, u, v, h, ton, nu=g.uniform(0.026, 0.071), retrait=0.011)
            z = v
        x = u
        j += 1
    # Pavés d'ocre étirés longitudinalement et premier cours transversal
    # en terre cuite. Le tapis de gazon passe au-dessus du retour.
    carreau(m, 205.56, -3066.742, 213.161, -3061.972, 0.0657, "76472f")
    if m.lisible:
        for i in range(33):
            z = -3066.742 + i * 0.126
            for j in range(26):
                x = 205.49 + 0.311 * j + 0.09 * (i % 3)
                a = max(205.54, x - 0.179)
                b = min(213.152, x + 0.126)
                if b - a > 0.046:
                    ton = melange(
                        g.choice(["deb97e", "bc854e", "997654", "d8b683", "e8d28f"]), g.uniform(0.731, 1.138)
                    )
                    quart(
                        m,
                        g,
                        a,
                        z,
                        b,
                        z + 0.123,
                        0.075 + g.uniform(0.0, 0.004),
                        ton,
                        retrait=0.0045,
                        nu=0.021,
                        bas=0.0642,
                    )
        for j in range(25):
            x = 205.546 + j * 0.304
            quart(
                m,
                g,
                x,
                -3062.576,
                x + 0.296,
                -3061.972,
                0.0821,
                melange("96624b", g.uniform(0.687, 1.14)),
                retrait=0.004,
                nu=0.018,
                bas=0.065,
            )
    # Les deux bordures d'ocre suivent le même contour que le semis.
    for (x, z), (u, v) in zip(LISIERE, LISIERE[1:]):
        for d in (0.0, LARGEUR):
            rive(m, (x, z + d), (u, v + d), 0.162, 0.017, 0.171 if d == 0.0 else 0.217, "aa5c3c", 0.517)
        m.face([(x, 0.145, z), (x, 0.145, z + LARGEUR), (u, 0.145, v + LARGEUR), (u, 0.145, v)], "81a041", PATE)
    for x, z in (LISIERE[0], LISIERE[-1]):
        rive(m, (x, z), (x, z + LARGEUR), 0.168, 0.017, 0.184, "a25538")


def cime(m, g, centre, rayons, teinte, densite):
    # Trois échelles de détail. Coque irrégulière, bouquets emboîtés
    # puis petites feuilles disposées suivant une spirale de Fibonacci.
    x, y, z = centre
    r, h, b = rayons
    m.boule(
        centre,
        (r * 0.786, h * 0.843, b * 0.788),
        melange(teinte, 0.891),
        FRUIT,
        m.echelle(8, 7, 5),
        m.echelle(6, 4, 3),
        0.14,
    )
    n = m.echelle(19, 11, 4)
    for i in range(n):
        t = 2.0 * (i + 0.51) / n - 1.0
        a = 2.399963 * i
        c = sqrt(1.0 - t * t)
        p = x + 0.68 * r * c * cos(a), y + 0.702 * h * t, z + 0.694 * b * c * sin(a)
        q = g.uniform(0.291, 0.445)
        m.boule(
            p,
            (q * r, q * 0.887 * h, q * b),
            melange(teinte, 0.956 + 0.152 * t + g.uniform(-0.135, 0.098)),
            FRUIT,
            m.echelle(5, 5, 4),
            m.echelle(3, 3, 2),
            0.169,
        )
    if not m.lisible:
        return
    n = densite if m.pres else densite // 4
    for i in range(n):
        t = g.uniform(-0.942, 0.992)
        a = i * 2.399963
        k = sqrt(1.0 - t * t)
        c, s = cos(a), sin(a)
        j = g.uniform(0.854, 1.089)
        X, Y, Z = x + j * r * c * k, y + j * h * t, z + j * b * s * k
        q = min(0.153, 0.165 * r) * g.uniform(0.408, 1.307)
        dc = q * (0.184 + 0.471 * t)
        ton = melange(teinte, 0.911 + 0.309 * t + g.uniform(-0.319, 0.486))
        m.face(
            [
                (X - s * q * 0.754, Y, Z + c * q * 0.754),
                (X + q * c * 0.491, Y + q + dc, Z + q * s * 0.491),
                (X + s * q * 0.724, Y + dc, Z - c * q * 0.724),
                (X - c * 0.371 * q, Y - q * 0.481, Z - s * q * 0.371),
            ],
            ton,
            FRUIT,
        )


def panache(m, g, x, z, h, b, y=0.063):
    """Sujets libres taillés en éventail. Les jets proviennent de plusieurs rameaux."""
    deux = h > 0.84
    nb = 7 if deux else 4
    with m.repere(x, y, z, g.uniform(-pi, pi)):
        # Petites pousses et litière à l'ombre du premier rang. Les rameaux
        # reprennent le contact de terre du tronc sous les bouquets principaux.
        if 203.0 < x < 207.0 and -3064.21 < z < -3062.76:
            m.boule((0, 0.042, 0), (0.829 * b, 0.066, 0.738 * b), "464321", TRONC, m.echelle(9, 7, 5), 4, 0.174)
            bas = Random(f"pied-de-buis/{x}/{z}")
            for j in range(m.echelle(7, 5, 3)):
                angle = j * 2.399963
                rayon = bas.uniform(0.294, 0.727) * b
                u, v = rayon * cos(angle), rayon * sin(angle)
                hauteur = min(0.126, 0.271 * h)
                m.fut((0, 0.056, 0), (u, hauteur + 0.033, v), 0.018, 0.009, "705238", TRONC, 5)
                m.boule(
                    (u, hauteur + 0.021, v),
                    (0.557 * b, hauteur * 0.734, 0.613 * b),
                    ("414d2b", "40622c", "687939", "364c23")[j % 4],
                    FRUIT,
                    m.echelle(7, 6, 5),
                    m.echelle(5, 4, 3),
                    0.279,
                )
                if m.pres:
                    for k in range(7):
                        a = bas.uniform(0, tau)
                        q = bas.uniform(0.019, 0.059)
                        xc, zc = u + q * cos(a), v + q * sin(a)
                        y0 = hauteur * 1.592 + bas.uniform(-0.031, 0.037)
                        m.face(
                            [
                                (xc, y0, zc),
                                (xc + 0.043, y0 + 0.041, zc - 0.027),
                                (xc + 0.071, y0 + 0.056, zc + 0.023),
                                (xc + 0.022, y0 + 0.038, zc + 0.043),
                            ],
                            "80993d",
                            FRUIT,
                        )
        # Tronc court, échancrure entre deux volées de feuilles.
        m.fut((0, -0.076, 0), (0.02, h * 0.715, 0), min(0.071, 0.21 * b), 0.026, "624928", TRONC, 7)
        for i in range(nb):
            angle = 2.399963 * i
            t = i / (nb - 1)
            r = b * (0.672 - 0.436 * t)
            a = r * cos(angle)
            c = r * sin(angle)
            y0 = h * (0.236 + 0.489 * t) + 0.031
            u = b * (0.687 - 0.168 * t)
            v = h * (0.251 + 0.013 * t)
            if m.lisible:
                m.fut((0, max(0.012, y0 - 0.275 * h), 0), (a, y0, c), 0.024, 0.011, "746043", TRONC, 5)
            cime(
                m,
                g,
                (a, y0, c),
                (u, v, u * 0.83),
                ("476228", "47753a", "345e2b", "659239")[i % 4],
                52 if deux else 31,
            )
        if not m.pres:
            return
        # Les brindilles fleuries dessinent le flanc exposé sans recouvrir les joints.
        n = 81 if deux else 52
        for i in range(n):
            angle = i * 2.399963
            t = g.uniform(0.13, 0.928)
            r = b * (0.926 - 0.431 * t + 0.114 * sin(5 * angle))
            c, s = cos(angle), sin(angle)
            v = h * t
            x0, z0 = r * c, r * s
            l = g.uniform(0.052, 0.109) if deux else g.uniform(0.039, 0.071)
            col = g.choice(("719543", "85a745", "85ae5d", "598331", "7c9a41", "aaca68"))
            for k in range(5):
                a = angle + k * 2.47
                u = l * g.uniform(0.49, 0.892)
                t0 = cos(a) * u
                t1 = sin(a) * u
                ax = x0 + 0.413 * u * c
                az = z0 + 0.414 * u * s
                p = (ax, v, az)
                b0 = (ax + 0.51 * t0 - 0.31 * t1, v + u * 0.396, az + 0.51 * t1 + 0.31 * t0)
                q = (ax + t0, v + u * (0.667 + 0.383 * sin(1.716 * k)), az + t1)
                b1 = (ax + 0.56 * t0 + 0.317 * t1, v + u * 0.363, az + 0.56 * t1 - 0.317 * t0)
                m.face([p, b0, q, b1], col, FRUIT, tons=[melange(col, 0.482), col, melange(col, 1.311), col])


def tilleul(m, g):
    # Le tronc et le premier ordre des branches relèvent toujours du semis.
    # Autour du bois existant, limiter les rameaux au pourtour de la couronne.
    with m.repere(193.2, 0, -3074.65):
        fourches = []
        for i in range(13):
            a = tau * (i + 0.083 * sin(i * 1.7)) / 13
            c, s = cos(a), sin(a)
            r = 3.951 + 1.403 * abs(c) + 0.93 * sin(7.0 * a)
            y = 8.783 + 0.638 * sin(3.0 * a + 0.5) + 1.23 * abs(c)
            # Éclaircie entre la pointe du pignon et le dessous de la ramure.
            if c < -0.42:
                y += (-c - 0.42) * 2.12
                r *= 1.0 - 0.41 * (-c - 0.42)
            w = 2.184 + 0.428 * sin(i * 4.3)
            bas = (1.739 * c + 0.895, 4.981 + 0.884 * cos(a * 3.0), 1.739 * s - 0.196)
            milieu = (0.643 * r * c + 0.468, y - 2.14, 0.643 * r * s - 0.134)
            bout = (r * c, y - 0.651, r * s)
            fourches.extend([milieu, bout])
            m.fut(bas, milieu, 0.151, 0.099, "665337", TRONC, m.echelle(9, 7, 5))
            m.fut(milieu, bout, 0.105, 0.032, "78674b", TRONC, m.echelle(8, 6, 4))
            cime(
                m,
                g,
                (r * c, y, r * s),
                (w, 2.371, w * 0.795),
                ("547842", "3f662b", "799f4b", "49712e")[i % 4],
                812,
            )
        # Les branches extérieures se divisent en trois bouquets plus
        # clairs. De petites trouées restent entre les ombelles.
        for i in range(27):
            a = tau * (i + 0.38) / 27
            c, s = cos(a), sin(a)
            r = 5.394 + 1.193 * abs(c) + 0.817 * sin(5 * a)
            y = 7.832 + 0.789 * sin(4 * a + 1.0) + 1.228 * abs(c) - 0.864 * max(0.0, c)
            w = 1.284 + 0.234 * sin(i * 2.3)
            if c < -0.24:
                r *= 1.0 - 0.289 * (-c - 0.24)
                y += 1.601 * (-c - 0.24)
                w *= 0.817
            if c > 0.41 and s > 0.14:
                y += 0.692 * c
                w *= 1.024
            bout = (r * c, y, r * s)
            bas = min(fourches, key=lambda p: sum((v - w) ** 2 for v, w in zip(p, bout)))
            m.fut(bas, bout, 0.076, 0.026, "61553c", TRONC, m.echelle(8, 5, 4))
            cime(m, g, bout, (w, 1.027, w * 0.809), ("77ab58", "6c923e", "587a31", "a7bf5e")[i % 4], 244)
        for i in range(6):
            a = tau * i / 6
            cime(
                m,
                g,
                (4.36 * cos(a), 11.383 + sin(i * 4.0) * 0.569, 4.41 * sin(a)),
                (2.626, 2.029, 2.471),
                "87a84a",
                344,
            )


def pelouse(m):
    for i, p in enumerate(TAPIS):
        q = TAPIS[(i + 1) % len(TAPIS)]
        # Rejoindre à niveau la motte autour des racines sans enfoncer
        # le pied du tilleul dans les triangles de l'îlot.
        n = max(1, ceil(hypot(q[0] - p[0], q[1] - p[1]) / 3.261))

        def ruban(a):
            x = p[0] + (q[0] - p[0]) * a
            z = p[1] + (q[1] - p[1]) * a
            d = hypot(x - 193.2, z + 3074.65)
            return (x, 0.087, z), (193.2 + 0.765 * (x - 193.2) / d, 0.087, -3074.65 + 0.765 * (z + 3074.65) / d)

        for j in range(n):
            a, b = ruban(j / n)
            c, d = ruban((j + 1) / n)
            m.face([b, a, c, d], "b0d862", PATE)
            m.face([b, d, (d[0], 0.046, d[2]), (b[0], 0.046, b[2])], "78904a", PATE)
        couronnement(m, TAPIS, i, 0.242, 0.141, "ebd69f")
    # Même découpe au sol et dans le semis pour le petit parterre des Lueurs.
    centre = (177.624, 0.087, -3072.487)
    for i, p in enumerate(PETIT):
        q = PETIT[(i + 1) % len(PETIT)]
        m.face([centre, (p[0], 0.087, p[1]), (q[0], 0.087, q[1])], "afe05b", PATE)
        couronnement(m, PETIT, i, 0.148, 0.113, "daceb2")
    g = Random(312)
    tilleul(m, g)
    for i, (x, z, h, r) in enumerate(BUIS):
        # Quelques rameaux bas relient les bouquets sans élargir les troncs.
        ampleur = 1.132 if i in (0, 1, 2, 4, 5, 14, 15) else 1.023
        if i in (7, 8, 9, 10, 11):
            ampleur = (0.734, 0.861, 0.883, 0.829, 0.857)[i - 7]
        panache(m, Random(1734 + i), x, z, h, r * ampleur)
        if i in (0, 4):
            g = Random(f"motte/{i}")
            for j in range(5):
                a = tau * (j + g.uniform(-0.28, 0.28)) / 5
                q = r * g.uniform(0.92, 1.261)
                cime(
                    m,
                    g,
                    (x + q * cos(a), 0.175 + 0.12 * r, z + q * sin(a)),
                    (0.32 * r + 0.069, 0.185 + 0.09 * r, 0.366 * r + 0.041),
                    ("588232", "78953a", "657b34")[j % 3],
                    18,
                )
    for x in (202.534, 203.148, 192.716, 192.416):
        z = next(v + (b - v) * (x - u) / (a - u) for (u, v), (a, b) in zip(LISIERE, LISIERE[1:]) if u <= x <= a)
        panache(m, Random(round(x * 274)), x, z + 0.55, 0.633 + 0.326 * sin(x * 2.09), 0.204, 0.145)
    petite_tenture(m)
    # La caisse de voyage n'a ni état de jeu ni interaction.
    with m.repere(CAISSE[0], 0.087, CAISSE[1], 0.227):
        m.bloc((0, 0.176, 0), (0.601, 0.35, 0.581), "53462d", BOIS)
        for k in (-1, 1):
            m.bloc((0, 0.416, k * 0.261), (0.627, 0.218, 0.048), "5e5436", BOIS)
            m.bloc((0.297 * k, 0.412, 0), (0.051, 0.216, 0.494), "71633e", BOIS)
            for i in (0.086, 0.347):
                m.bloc((0, i, k * 0.29), (0.648, 0.036, 0.034), "988564", LAITON)


def petite_tenture(m):
    """Étal en retour, sur le bord oriental de la place."""
    with m.repere(BORD_DROIT[0], 0.0, BORD_DROIT[1]):
        m.bloc((0, 0.864, 0), (1.212, 0.096, 0.716), "765434", BOIS)
        for s in (-1, 1):
            for t in (-1, 1):
                m.bloc((s * 0.491, 0.429, t * 0.281), (0.067, 0.834, 0.075), "4e452f", BOIS)
            m.bloc((0, 0.239, s * 0.281), (1.054, 0.058, 0.066), "554936", BOIS)
        m.bloc((0, 0.926, 0), (1.232, 0.026, 0.754), "b44f50", ÉTOFFE)
        for j in range(4):
            with m.repere(a=j * 0.5 * pi):
                w, d = (0.62, 0.381) if not j % 2 else (0.381, 0.62)

                def point(f, t):
                    u = sin(f * 36 + 0.2)
                    return (w * f, 0.937 - t * (0.263 + 0.028 * sin(11 * f)), d + t * (0.039 + 0.014 * u))

                for i in range(24):
                    a = i / 12 - 1.0
                    b = a + 1 / 12
                    m.face(
                        [point(a, 0), point(a, 1), point(b, 1), point(b, 0)],
                        melange("bd4056", 0.879 + 0.218 * sin(i * 1.786)),
                        ÉTOFFE,
                    )
        if m.pres:
            for j in (-1, 1):
                for i in range(4):
                    m.bloc(((i - 1.5) * 0.291, 0.948, 0.184 * j), (0.244, 0.021, 0.273), "e4b075", ÉTOFFE)
                    for k in (-1, 1):
                        m.boule(
                            ((i - 1.5) * 0.291 + k * 0.046, 0.981, 0.18 * j),
                            (0.044, 0.033, 0.059),
                            ["669584", "ab8651", "6a6438", "995f4a"][i],
                            FRUIT,
                            8,
                            4,
                        )


def boulange(m):
    # Four en retour du moulin. Corniche de terre cuite et trois vitrines.
    crepi(m, 8.44, 5.156, 5.73, "e8e4d7", 0.835, "b8b8ad")
    m.bloc((0, 5.746, 0), (8.64, 0.263, 5.477), "b8714e", BLOC)
    m.bloc((0, 5.925, 0), (8.813, 0.105, 5.632), "da9976", TUILE)
    for k in (-1, 0, 1):
        baie(m, k * 2.519, 0.379, 2.617, 1.864, 2.231, 0.785, "619277" if k else "4c8066", "4c6455")
        baie(m, k * 2.411, 3.988, 2.58, 0.413, 0.952, vitre="545856")
    with m.repere(x=-4.22, a=pi * 0.5):
        baie(m, 0.433, 0.138, 0.047, 1.294, 2.291, 0.373, "865943", "62402e", True, True)
        baie(m, -1.272, 3.447, 0.0, 0.721, 1.262, vitre="638079")
    if m.lisible:
        for i in range(2):
            m.bloc((-3.05 + i * 0.61, 6.212, 1.092), (0.461, 1.616 - 0.469 * i, 0.489), "d8bd94", BLOC)


def loge_haute(m):
    """Galerie entre deux pâtés de maisons. Le jour de la rue reste libre."""
    with m.repere(z=0.71):
        m.bloc((1.006, 9.118, 0.0), (10.084, 0.358, 3.546), "977460", BOIS)
        # Des bandeaux de bois sombres découpent les façades du haut
        # lorsque la lumière tombe sur le fond du bourg.
        m.bloc((0.827, 9.457, 1.951), (9.724, 0.167, 0.176), "726154", BOIS)
        for i in range(8):
            m.bloc((-3.581 + i * 1.26, 9.128, 1.917), (0.143, 0.663, 0.162), "665745", BOIS)
        if m.lisible:
            for i in range(9):
                m.bloc((-3.996 + i * 1.185, 8.993, 1.827), (0.246, 0.125, 0.417), "987657", BOIS)
        for k in (-1, 1):
            m.poutre((-3.9, 8.851, 1.58 * k), (6.072, 8.851, 1.58 * k), 0.227, "795346", BOIS)
            m.poutre((-3.667, 6.937, 1.42 * k), (-0.773, 8.937, 1.42 * k), 0.169, "71523e", BOIS)
            m.poutre((5.911, 6.937, 1.42 * k), (3.017, 8.937, 1.42 * k), 0.169, "76543b", BOIS)
        for i in range(-3, 6):
            m.bloc((0.245 + i, 8.898, 0), (0.173, 0.252, 3.728), "af714d", BOIS)
        for x, w, h, d, p, ton in [
            (-1.823, 4.244, 3.627, 3.715, 0.0, "d9d3b6"),
            (1.526, 2.371, 5.726, 3.579, -0.296, "f4e3cf"),
            (4.326, 3.147, 3.954, 4.087, -0.177, "ede1c5"),
        ]:
            with m.repere(x, 9.284, p):
                m.bloc((0, h * 0.5, 0), (w, h, d), ton, CHAUX)
                m.bloc((0, h - 0.101, 0), (w + 0.087, 0.249, d + 0.079), "c5b39a", GRÈS)
                if x < 0 or x > 3:
                    with m.repere(a=pi / 2):
                        m.toit(d + 0.338, w + 0.179, h - 0.091, 1.117, (TUILE, "76514a", "56444a"))
                else:
                    m.bloc((0, h + 0.124, 0), (w + 0.246, 0.267, d + 0.184), ton, CHAUX)
                    m.bloc((0.48, h - 0.591, -0.88), (0.53, 2.587, 0.54), "ba997b", BLOC)
                for k in (-1, 1):
                    with m.repere(z=d * k * 0.5, a=pi if k < 0 else 0):
                        for t in [-0.923, 0.651] if x < 0 else [0.0]:
                            baie(m, t, 1.142, 0, 0.435, 0.966, vitre="494e4e")
                        if x > 0 and x < 3:
                            baie(m, 0.11, 3.691, 0, 0.484, 0.881, 0.14, "554747")
    # Le bâti du versant est porte-à-faux uniquement au-dessus de la rue.
    for i, (x, w, h, z) in enumerate(
        [(6.356, 2.18, 13.114, 1.137), (9.679, 4.423, 12.611, -0.918), (13.136, 2.397, 11.771, 0.413)]
    ):
        with m.repere(x=x, z=z):
            m.bloc((0, (h + 5.342) * 0.5, 0), (w, h - 5.342, 4.634), "e5d6bc", CHAUX)
            if i == 1:
                with m.repere(a=pi / 2):
                    m.toit(5.411, w + 0.353, h - 0.084, 1.635, (TUILE, "75514a", "60474b"))
            else:
                m.bloc((0, h, 0), (w + 0.155, 0.277, 4.808), "d2c0a3", GRÈS)
            for k in (-1, 1):
                with m.repere(z=k * 2.318, a=pi if k < 0 else 0):
                    for u in (-0.975, 1.117) if i == 1 else (0.0,):
                        baie(m, u, 10.122, 0, 0.498, 0.894, vitre="63564d")


def lieu(m):
    if m.code == "FontaineTilleul":
        fontaine(m)
    elif m.code == "Verger":
        with m.repere(-204, 0, 3073):
            dallage(m)
            pelouse(m)
    elif m.code == "ToileCarmin":
        tablier(m)
    elif m.code == "LogeHaute":
        loge_haute(m)
    elif m.code == "PainChaud":
        boulange(m)
    elif m.code == "TolPignon":
        maison_gauche(m)
    elif m.code == "TolBeffroi":
        maison_droite(m)
    elif m.code in ("LogisTerrasse", "Cantons"):
        ruelle(m, m.code == "Cantons")
    else:
        raise KeyError(m.nom)
