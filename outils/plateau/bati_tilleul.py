"""Calcaire, gaines de buis et maisons du marché de Tolbana. Unités en mètres."""

from math import cos, sin, tau, pi, hypot, sqrt, ceil
from random import Random

from maillage import BLOC, TUILE, BOIS, CHAUX, GRÈS, ÉTOFFE, ÉMAIL, LAITON, FRUIT, PATE, TRONC, melange
from profils import tour, cercle
from lettrage import ligne
from gazon_tilleul import TAPIS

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
    m.bloc((0, 0.925, 0), (4.105, 0.029, 1.148), "b45356", ÉTOFFE)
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
    for i in range(4):
        x = -1.42 + 0.918 * i
        m.bloc((x, 0.31, 0.152), (0.741, 0.56, 0.657), ("624935", "514834", "59412b", "6d5745")[i], BOIS)
        if m.lisible:
            for k in (-1, 1):
                m.bloc((x, 0.31 + k * 0.208, 0.493), (0.743, 0.052, 0.04), "856346", BOIS)
                m.bloc((x + 0.249 * k, 0.31, 0.489), (0.045, 0.569, 0.032), "977754", BOIS)
            m.bloc((x, 0.311, 0.499), (0.135, 0.083, 0.012), "b8a05a", LAITON)
    if not m.lisible:
        return
    g = Random(620)
    for i in range(8):
        x = (i - 3.5) * 0.49
        for j, z in enumerate([-0.296, 0.127]):
            m.bloc(
                (x, 0.949, z), (0.409, 0.019, 0.287), g.choice(["aa5750", "bb6652", "d49677", "ebbc91"]), ÉTOFFE
            )
            if not m.pres:
                continue
            for k in (-1, 0, 1):
                with m.repere(x + k * 0.109, 0.961, z):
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
        for t in (0.071, 0.279, 0.541) if bandeau else (0.105, 0.587):
            m.bloc((x, y + t * (y0 - y), z + 0.093), (w, 0.122, 0.054), bois, BOIS)
        if paire:
            m.bloc((x, y + 0.5 * h, z + 0.092), (0.076, h, 0.042), bois, BOIS)
        if m.lisible:
            for t in (-1, 1) if paire else (1,):
                u = x + 0.083 * t if paire else x + r - 0.171
                m.bloc((u, y + 1.064, z + 0.134), (0.147, 0.631 if bandeau else 0.251, 0.034), "534c35", LAITON)
                m.fut((u, y + 0.831, z + 0.203), (u, y + 1.272, z + 0.203), 0.019, 0.02, "95805c", LAITON, 8)
                for k in (0.833, 1.271):
                    m.fut((u, y + k, z + 0.139), (u, y + k, z + 0.201), 0.035, 0.023, "857550", LAITON, 8)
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
        crepi(m, 5.483, 8.326, 13.269, "ede4c2", 0.89)
        m.bloc((0, 13.389, 0), (5.497, 0.289, 8.627), "edd9b5", GRÈS)
        for k in (-1, 1):
            with m.repere(x=2.743 * k, a=-pi * 0.5 * k):
                for i in range(-1, 2):
                    baie(m, i * 2.381, 10.644, 0.0, 0.409, 0.995, vitre="4c554e")
            with m.repere(z=4.179 * k, a=pi if k < 0 else 0):
                for i in (-1, 1):
                    baie(m, i, 11.31, 0.0, 0.41, 0.917, vitre="51616a")
    with m.repere(x=2.485, z=-0.51):
        m.toit(8.112, 9.98, 7.864, 3.42, (TUILE, "6e554b", "5a4138"))
    for s in (-1, 1):
        with m.repere(x=s * 6.32, z=-0.51, a=-s * pi * 0.5):
            for k in (-1, 1):
                m.poutre((0.0, 10.891, 0.246), (k * 4.29, 7.863, 0.246), 0.14, "b6987e", GRÈS)
                baie(m, 0.19 + k * 1.19, 5.567, 0.015, 0.991, 1.487, 0.453, "404d49")
                baie(m, 0.29 + k * 2.176, 3.579, 0.015, 0.305, 0.598, vitre="4f5953")
            baie(m, 0.27, 9.167, 0.229, 0.477, 0.924, 0.25, "32423f")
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
    for x, z in [(3.492, -1.711), (-4.18, -0.399)]:
        m.bloc((x, 10.824, z), (1.132, 3.472, 1.094), "aa8c79", BLOC)
        m.bloc((x, 12.483, z), (1.224, 0.226, 1.177), "bfa08a", GRÈS)
        m.bloc((x, 12.611, z), (0.706, 0.082, 0.64), "674842", BLOC)


def maison_droite(m):
    # Maison de l'auberge. La tour se dresse en retour d'équerre
    # sur le porche ombragé à l'ouest.
    crepi(m, 12.64, 8.64, 6.818, "99b59e", 1.162, "a5937d")
    # Les deux pans s'arrêtent aux jouées de la tour, sans corniche
    # au travers de sa croisée.
    with m.repere(x=-3.096, a=pi * 0.5):
        m.toit(9.068, 6.929, 6.769, 1.968, (TUILE, "754540", "684539"))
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
            for t in (0.53, -1.647, -4.331):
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
        m.bloc((-2.978, 2.961, 0.063), (2.684, 7.032, 0.257), "d5c9b0", CHAUX)
        m.bloc((-2.979, 0.117, 0.081), (2.697, 2.087, 0.277), "918764", BLOC)
        baie(m, -0.703, 1.741, 0.003, 0.453, 0.568, vitre="77a69e", bois="505041")
        baie(m, 1.411, 0.012, 0.035, 1.916, 2.548, 0.657, "6d4a2d", "484a36", True, True, True)
        m.bloc((0, 3.025, 0.217), (8.691, 0.083, 0.476), "c1afa0", GRÈS)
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

        f, g = (k + 0.007) / n, (k + 0.993) / n
        t = melange(ton, m.r.uniform(0.846, 1.076))
        m.face([p(f, -1, sommet), p(f, 1, sommet), p(g, 1, sommet), p(g, -1, sommet)], t, GRÈS)
        for s in (-1, 1):
            m.face([p(f, s, base), p(f, s, sommet), p(g, s, sommet), p(g, s, base)], t, GRÈS)


def dallage(m):
    # Grande calade suivant les lits des tailleurs de pierre. Les dalles
    # concassées gardent un léger chanfrein autour des joints.
    carreau(m, 182.626, -3081.279, 213.278, -3054.361, 0.0387, "887663")
    g = Random(2611)
    z = -3081.279
    j = 0
    while z < -3054.37:
        v = min(-3054.361, z + g.uniform(0.768, 1.017))
        x = 182.626
        while x < 213.26:
            u = min(213.278, x + (g.uniform(1.043, 1.776) if x > 183.0 or j % 2 else 0.686))
            if u - x > 0.064 and v - z > 0.065:
                ton = melange(
                    g.choice(["dfcbb1", "e5d7b6", "ebdcbf", "d4c6a9", "d5c9b0", "e4d7c0"]),
                    g.uniform(0.873, 1.016),
                )
                h = 0.051 + g.uniform(0.0, 0.005)
                if z > -3067.6 or x < 187.6 or u > 211.6 or v < -3079.93:
                    if m.lisible:
                        s = g.uniform(0.026, 0.068)
                        a, b, c, d = x + 0.013, u - 0.013, z + 0.013, v - 0.013
                        s = min(s, 0.19 * (d - c), 0.19 * (b - a))
                        pol = [
                            (a, c + s),
                            (a, d - s * 0.48),
                            (a + s, d),
                            (b - s, d),
                            (b, d - 0.41 * s),
                            (b, c + 0.88 * s),
                            (b - 0.66 * s, c),
                            (a + s, c),
                        ]
                        for i, q in enumerate(pol):
                            t = pol[(i + 1) % 8]
                            m.face(
                                [((a + b) * 0.5, h, (c + d) * 0.5), (q[0], h, q[1]), (t[0], h, t[1])], ton, GRÈS
                            )
                            if m.pres:
                                m.face(
                                    [(q[0], h, q[1]), (q[0], 0.038, q[1]), (t[0], 0.038, t[1]), (t[0], h, t[1])],
                                    melange(ton, 0.679),
                                    GRÈS,
                                )
                    else:
                        carreau(m, x, z, u, v, h, ton)
            x = u
        z = v
        j += 1
    # Croisement en terre cuite sur le retour oriental.
    carreau(m, 205.56, -3066.742, 213.161, -3061.996, 0.0787, "80563f")
    if m.lisible:
        for i in range(34):
            z = -3066.742 + i * 0.126
            for j in range(26):
                x = 205.49 + 0.311 * j + 0.09 * (i % 3)
                a = max(205.54, x - 0.179)
                b = x + 0.126
                if b - a > 0.023:
                    carreau(
                        m,
                        a,
                        z,
                        b,
                        z + 0.119,
                        0.0829,
                        melange(g.choice(["d7ac72", "bd8542", "af8963"]), g.uniform(0.82, 1.08)),
                    )
        for j in range(19):
            x = 205.546 + j * 0.401
            carreau(m, x, -3062.497, x + 0.386, -3061.996, 0.0841, melange("965d4b", g.uniform(0.87, 1.11)))
    # Les deux bordures d'ocre encadrent la plate-bande au retour.
    for z in (-3056.861, -3055.829):
        rive(m, (191.0, z), (206.569, z + 0.11), 0.154, 0.017, 0.19, "ac6546", 0.54)
    carreau(m, 191.0, -3056.838, 206.566, -3055.83, 0.133, "7a9e3f", PATE)
    rive(m, (206.569, -3056.751), (206.569, -3055.719), 0.167, 0.017, 0.191, "aa5740")
    rive(m, (191.0, -3056.861), (191.0, -3055.829), 0.172, 0.017, 0.191, "91533b")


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
    """Le buis reste bas et s'amincit en allant vers la chaussée."""
    m.fut((x, y, z), (x, y + h * 0.68, z), 0.066, 0.026, "624928", TRONC, 6)
    for i in range(3 if m.lisible else 2):
        cime(
            m,
            g,
            (x - 0.026 * i, y + h * (0.339 + 0.233 * i), z - 0.011 * i),
            (b * (1 - 0.242 * i), h * (0.331 - 0.051 * i), b * (0.927 - 0.229 * i)),
            ("3c5a2c", "4b7033", "698c41")[i],
            int((112 if i == 0 else 89) * (1.0 if h > 0.97 else 0.588)),
        )


def tilleul(m, g):
    # Le tronc et le premier ordre des branches relèvent toujours du semis.
    # Autour du bois existant, limiter les rameaux au pourtour de la couronne.
    with m.repere(193.2, 0, -3074.65):
        for i in range(13):
            a = tau * (i + 0.083 * sin(i * 1.7)) / 13
            c, s = cos(a), sin(a)
            r = 3.951 + 1.403 * abs(c) + 0.93 * sin(7.0 * a)
            y = 8.783 + 0.638 * sin(3.0 * a + 0.5) + 1.23 * abs(c)
            w = 2.184 + 0.428 * sin(i * 4.3)
            bas = (1.34 * c, 4.981 + 0.884 * cos(a * 3.0), 1.34 * s)
            milieu = (0.643 * r * c, y - 2.14, 0.643 * r * s)
            bout = (r * c, y - 0.651, r * s)
            m.fut(bas, milieu, 0.151, 0.099, "665337", TRONC, m.echelle(9, 7, 5))
            m.fut(milieu, bout, 0.105, 0.032, "78674b", TRONC, m.echelle(8, 6, 4))
            cime(
                m,
                g,
                (r * c, y, r * s),
                (w, 2.281, w * 0.804),
                ("547842", "3f662b", "799f4b", "49712e")[i % 4],
                812,
            )
        # Les branches extérieures se divisent en trois bouquets plus
        # clairs. De petites trouées restent entre les ombelles.
        for i in range(23):
            a = tau * (i + 0.38) / 23
            c, s = cos(a), sin(a)
            r = 5.81 + 0.876 * abs(c) + 0.435 * sin(5 * a)
            y = 9.033 + 0.984 * sin(4 * a + 1.0) + 1.264 * abs(c)
            w = 1.169 + 0.243 * sin(i * 2.3)
            bas = (0.644 * r * c, y - 0.27, 0.644 * r * s)
            bout = (r * c, y, r * s)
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
        rive(m, p, q, 0.246, -0.031, 0.126, "e8d8ba")
    g = Random(312)
    tilleul(m, g)
    for x, z, h, r in [
        (189.548, -3067.87, 1.591, 0.553),
        (189.936, -3067.48, 0.802, 0.317),
        (191.83, -3072.04, 0.597, 0.238),
        (196.41, -3065.49, 0.847, 0.327),
        (196.971, -3065.363, 0.464, 0.243),
        (196.618, -3078.33, 0.749, 0.242),
        (197.281, -3078.424, 0.512, 0.179),
        (203.282, -3063.291, 0.256, 0.136),
        (203.895, -3063.241, 0.425, 0.218),
        (204.855, -3063.45, 0.703, 0.328),
        (204.984, -3063.868, 0.369, 0.167),
        (186.813, -3075.321, 1.346, 0.513),
        (187.632, -3075.279, 0.902, 0.359),
        (190.612, -3078.087, 0.977, 0.351),
        (199.371, -3079.165, 1.71, 0.62),
        (200.046, -3079.452, 0.935, 0.444),
    ]:
        panache(m, g, x, z, h, r)
    for x in (202.341, 202.943, 192.716, 192.416):
        panache(m, g, x, -3056.4, 0.63 + 0.341 * sin(x * 2.09), 0.182, 0.13)
    # La caisse de voyage n'a ni état de jeu ni interaction.
    with m.repere(207.321, 0.087, -3065.83, 0.227):
        m.bloc((0, 0.176, 0), (0.601, 0.35, 0.581), "53462d", BOIS)
        for k in (-1, 1):
            m.bloc((0, 0.416, k * 0.261), (0.627, 0.218, 0.048), "5e5436", BOIS)
            m.bloc((0.297 * k, 0.412, 0), (0.051, 0.216, 0.494), "71633e", BOIS)
            for i in (0.086, 0.347):
                m.bloc((0, i, k * 0.29), (0.648, 0.036, 0.034), "988564", LAITON)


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
