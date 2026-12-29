"""Église du district oriental. La croisée et l'aile partagent les mêmes murs.

L'enveloppe respecte l'empreinte du plan de la Cité. Toutes les valeurs en
élévation, le dessin des arrières et les accès viennent du relevé de projet.
"""

from math import cos, sin, tau, pi

from maillage import BOIS, BLOC, GRÈS, TERRE, LAITON, TUILE, CUIVRE, FER, PATE, melange
from eglise_plan import SOL, COTES, VESTIBULE, PREMIERE, MARCHES
from profils import voussure, cercle, cintre
from remplage import PALE, BLANC, CENDRE, rose, fond, demi_porte, chanfrein, fenetre

ROUX = "b46c53"
PAREMENT = "eee3c6"
PIGNON = "d48667"
TOIT = "915548"
JOINT = "988369"
BOIS_BLOND = "926a42"
SOMBRE = "533931"


def appentis(m, x0, h0, x1, h1, debut, fin, ton=TOIT, *, faitiere=True):
    """Versant de pierre sous un toit de tuiles. Les rives ferment les pignons."""
    base = min(h0, h1)
    for z in (debut, fin):
        p = [(x0, h0, z), (x1, h1, z), (x0 if h0 > h1 else x1, base, z)]
        m.face(p if (h0 > h1) == (z == debut) else p[::-1], ROUX, TERRE)
    pan = [(x0, h0, debut - 0.37), (x0, h0, fin + 0.037), (x1, h1, fin + 0.037), (x1, h1, debut - 0.37)]
    m.face(pan if x1 > x0 else pan[::-1], ton, TUILE)
    k = 1 if h0 < h1 else 0
    x, h = ((x0, h0), (x1, h1))[1 - k]
    m.bloc((x, h - 0.179, (debut + fin) * 0.5 - 0.14), (0.335, 0.389, fin - debut + 0.52), JOINT, GRÈS)
    if m.lisible:
        m.bloc((x, h - 0.52, (debut + fin) * 0.5), (0.472, 0.298, fin - debut + 0.217), PALE, GRÈS)
        if faitiere:
            m.fut((x0, h0 + 0.051, debut - 0.46), (x0, h0 + 0.051, fin + 0.091), 0.158, 0.158, TOIT, TUILE, 9)
        for z in [debut - 0.242, fin - 0.05]:
            m.poutre((x0, h0 + 0.074, z), (x1, h1 + 0.074, z), 0.369, PALE, GRÈS, 0.668)


def fleuron(m, x, z, y, d):
    with m.repere(x, y, z):
        m.bloc((0, d * 0.492, 0), (0.156 * d, 0.984 * d, 0.154 * d), CENDRE, FER)
        cercle(m, (0, d * 0.686, 0), 0.269 * d, 0.043 * d, CENDRE, FER, 18, pans=5)
        for s in (-1, 1):
            m.poutre((0, d * 0.867, 0), (0.164 * d * s, d * 1.012, 0), d * 0.06, CENDRE, FER)


def beffroi(m, x, z, y, w, couronne, h):
    """Contrefort à larmiers, étage à claire-voie et toiture à quatre pans."""
    d = 1.437 if w > 2.6 else 1.746
    with m.repere(x, 0, z):
        m.bloc((0, 0.5 * y - 0.35, 0), (w, y + 0.7, d), PAREMENT, BLOC)
        m.bloc((0, 0.479, 0.038), (w + 0.28, 1.083, d + 0.178), PALE, GRÈS)
        couches = ((1.113, 0.213, 0.16), (y - 0.368, 0.388, 0.162), (y - 0.114, 0.172, 0.252))
        if w > 2.6:
            couches += (
                (12.023, 0.361, 0.305),
                (12.391, 0.248, 0.232),
                (16.123, 0.351, 0.226),
                (16.584, 0.551, 0.161),
            )
        if m.lisible:
            for a, b, v in couches:
                m.bloc((0, a, 0.063), (w + v * 1.86, b, d + v * 1.8), PALE, GRÈS)
                if m.pres:
                    m.bloc((0, a - b * 0.57, 0.071), (w + v * 1.219, b * 0.176, d + v * 1.23), CENDRE, GRÈS)
            for s in (-1, 1):
                m.bloc((s * (w * 0.5 - 0.147), y * 0.5, d * 0.5 + 0.011), (0.207, y, 0.058), BLANC, GRÈS)
            for j in range(5):
                with m.repere(w * 0.176 * (j - 2), y - 1.947, d * 0.5):
                    p = demi_porte(m, w * 0.068, 0.877, 0.282)
                    fond(m, p, 0.014, "ccbfa0", GRÈS)
                    voussure(m, p, 0.063, 0.045, PALE, n=5)
        m.bloc((0, y + 0.397, 0), (w * 0.953, 0.858, d * 1.267), PALE, GRÈS)
        with m.repere(0, y + 0.771, 0):
            r = couronne * 0.291
            f = h * 0.584
            if m.lisible:
                p = demi_porte(m, r, f, r * 1.348)
                cintre(m, p, couronne, h * 0.893, couronne * 0.31, -couronne * 0.31, PALE, GRÈS, voute=CENDRE)
                for s in (-1, 1):
                    voussure(m, p, s * couronne * 0.309, 0.063, BLANC, n=6)
                    m.bloc(
                        (s * couronne * 0.398, h * 0.422, 0.0),
                        (0.12, h * 0.841, couronne * 0.781),
                        PAREMENT,
                        BLOC,
                    )
            else:
                m.bloc((0, h * 0.424, 0), (couronne, h * 0.861, couronne * 0.6), PAREMENT, GRÈS)
                m.panneau((0, h * 0.362, couronne * 0.319), (2 * r, 0, 0), (0, h * 0.718, 0), SOMBRE, PATE)
            m.bloc((0, h * 0.876, 0), (couronne + 0.266, 0.413, couronne + 0.153), BLANC, GRÈS)
            r = couronne * 0.528
            for i in range(4):
                x0, z0 = [(-r, -r), (r, -r), (r, r), (-r, r)][i]
                x1, z1 = [(r, -r), (r, r), (-r, r), (-r, -r)][i]
                m.face(
                    [(x1, h * 0.908, z1), (x0, h * 0.908, z0), (0.0, h * 1.416, 0.0)],
                    melange(TOIT, [0.673, 0.741, 0.971, 1.025][i]),
                    TUILE,
                )
            if m.pres:
                m.boule((0, h * 1.409, 0), (0.061, 0.155, 0.061), "ac8a67", CUIVRE, 8, 4)


def pignon(m, petit=False):
    """Les arcatures aveugles prolongent la pierre claire sous les rampants."""
    if petit:
        axe, h0, h1, fin = 11.481, 27.416, 19.77, 20.781
        bas = 15.884
    else:
        axe, h0, h1, fin = 0.0, 41.603, 30.571, 10.782
        bas = 25.522

    def haut(x):
        return h0 + (h1 - h0) * (x - axe) / (fin - axe)

    for s in (-1, 1):
        depart = axe + (0.67 if petit else 3.141)
        m.face(
            [(s * axe, h0, 0.039), (s * axe, bas, 0.039), (s * fin, bas, 0.039), (s * fin, h1, 0.039)][::s],
            PIGNON,
            TERRE,
        )
        for z, dy, w, ton in [
            (0.181, 0.251, 0.814, PALE),
            (0.269, 0.625, 0.234, BLANC),
            (0.104, -0.317, 0.217, CENDRE),
        ]:
            m.poutre((s * axe, h0 + dy, z), (s * fin, h1 + dy, z), w, ton, GRÈS, 0.443)
        if petit:
            m.bloc((s * 11.229, 27.571, 0.166), (1.974, 0.842, 0.64), PALE, GRÈS)
            fleuron(m, s * 11.696, 0.133, 27.989, 2.214)
        if not m.lisible:
            continue
        n = 8 if petit else 6
        for i in range(n):
            x = depart + (fin - depart) * (i + 0.5) / n
            w = (fin - depart) / n
            a, b = x - w * 0.5, x + w * 0.5
            m.face(
                [
                    (s * a, haut(a), 0.068),
                    (s * a, haut(a) - 4.235, 0.068),
                    (s * b, haut(b) - 4.235, 0.068),
                    (s * b, haut(b), 0.068),
                ][::s],
                PALE,
                GRÈS,
            )
            with m.repere(s * x, haut(x) - 3.627, 0.081):
                p = demi_porte(m, w * 0.438, 1.851, 0.678)
                fond(m, p, 0.007, "e0d4b8", GRÈS)
                voussure(m, p, 0.021, 0.058, CENDRE, n=5)
                voussure(m, p, 0.065, 0.044, BLANC, n=5)
            if m.pres:
                u = haut(a) + 0.673
                m.bloc((s * a, u, 0.252), (0.287, 0.442, 0.565), PALE, GRÈS)
                m.bloc((s * a, u + 0.23, 0.266), (0.421, 0.118, 0.673), BLANC, GRÈS)
    if not petit:
        for i, (b, h, w) in enumerate(
            [(41.418, 1.276, 1.783), (42.68, 0.741, 1.264), (43.404, 1.914, 0.698), (45.14, 0.298, 0.928)]
        ):
            m.bloc((0, b + h * 0.5, 0.135), (w, h, w), PALE, GRÈS)
        m.fut((0, 45.21, 0.061), (0, 46.469, 0.061), 0.18, 0.108, CENDRE, LAITON, 8)
        for s in (-1, 1):
            m.poutre((-1.091 * s, 46.24, 0.099), (1.091 * s, 48.879, 0.099), 0.136, "806853", CUIVRE)
            if m.lisible:
                m.boule((1.096 * s, 48.853, 0.11), (0.171, 0.235, 0.208), CENDRE, LAITON, 7, 4)
                m.poutre((0.676 * s, 48.671, 0.109), (1.177 * s, 48.197, 0.109), 0.094, CENDRE, LAITON)


def chene(m, reg, guichet):
    """Vantaux à panneaux embrevés et menuiserie rayonnante au tympan."""
    r, depart, h = reg
    a = demi_porte(m, r, depart, h, 0.0)
    fond(m, a, 0.031, SOMBRE, BOIS)
    for s in (-1, 1):
        m.bloc((s * r * 0.491, depart * 0.5, 0.087), (r * 0.969, depart, 0.082), BOIS_BLOND, BOIS)
        if r < 2.1:
            if m.lisible:
                for j in range(4):
                    m.bloc(
                        (s * r * (0.153 + 0.229 * j), depart * 0.499, 0.128),
                        (r * 0.22, depart * 0.984, 0.045),
                        ("87715a", "967f66", "8f755b", "9c886f")[j],
                        BOIS,
                    )
                if s == guichet:
                    a = s * r * 0.448
                    m.bloc((a, depart * 0.829, 0.161), (0.867, 0.594, 0.083), SOMBRE, BOIS)
                    for e in (-1, 1):
                        m.bloc((a, depart * 0.829 + e * 0.297, 0.194), (0.941, 0.061, 0.12), BOIS_BLOND, BOIS)
                        m.bloc((a + e * 0.419, depart * 0.829, 0.193), (0.074, 0.538, 0.119), "b39a69", BOIS)
                    for x in (-0.139, 0.0, 0.139):
                        m.bloc((a + x * 1.41, depart * 0.829, 0.211), (0.034, 0.576, 0.041), "675639", FER)
                m.bloc((s * r * 0.044, depart * 0.5, 0.164), (0.114, depart, 0.061), JOINT, BOIS)
                for y in (0.276, 2.176, depart - 0.227):
                    m.bloc((s * r * 0.491, y, 0.152), (r * 0.835, 0.132, 0.034), "735739", BOIS)
                    if m.pres:
                        for l in range(3):
                            m.disque(s * r * (0.119 + 0.364 * l), y, 0.174, 0.027, SOMBRE, FER, 7, 0.015)
                for j in range(3):
                    m.poutre(
                        (s * 0.062, depart + 0.054, 0.122),
                        (s * r * (0.321 + 0.234 * j), depart + h * (0.651 - j * 0.215), 0.122),
                        0.084,
                        "775333",
                        BOIS,
                    )
                m.bloc((s * r * 0.078, 1.814, 0.173), (0.08, 0.347, 0.054), "876a41", FER)
            continue
        for i in range(3):
            y = (0.132, 0.577, 0.841)[i] * depart
            d = (0.139, 0.166, 0.136)[i] * depart
            w = r * 0.673
            m.bloc((s * r * 0.491, y, 0.133), (w, d, 0.041), "422e23", BOIS)
            if not m.lisible:
                continue
            for k in (-1, 1):
                m.bloc((s * r * 0.491 + k * w * 0.5, y, 0.163), (0.076, d, 0.087), "9d8269", BOIS)
                m.bloc((s * r * 0.491, y + k * d * 0.5, 0.161), (w + 0.059, 0.075, 0.091), CENDRE, BOIS)
            m.bloc((s * r * 0.491, y, 0.172), (w * 0.738, d * 0.694, 0.041), "b69978", BOIS)
            if m.pres:
                # Feuillures opposées et têtes des chevilles des panneaux.
                for k in (-1, 1):
                    m.bloc((s * r * 0.491 + k * 0.343 * w, y, 0.193), (0.034, d * 0.591, 0.024), "927148", BOIS)
                    m.bloc((s * r * 0.491, y + k * 0.309 * d, 0.192), (w * 0.691, 0.042, 0.024), "927148", BOIS)
                    for a in (-1, 1):
                        m.disque(
                            s * r * 0.491 + k * w * 0.491,
                            y + a * 0.466 * d,
                            0.214,
                            0.027,
                            "775536",
                            LAITON,
                            7,
                            0.009,
                        )
        if not m.lisible:
            continue
        m.bloc((s * r * 0.045, depart * 0.5, 0.193), (0.087, depart, 0.089), JOINT, BOIS)
        m.bloc((s * 0.19, 2.124, 0.226), (0.154, 0.548, 0.055), SOMBRE, FER)
        cercle(m, (s * 0.19, 2.115, 0.298), 0.102, 0.021, "c19851", LAITON, 13, pans=5)
        for j in range(3):
            m.poutre(
                (0.091 * s, depart + 0.11, 0.139),
                ((0.36 + j * 0.205) * r * s, depart + h * (0.712 - j * 0.148), 0.139),
                0.027,
                BOIS_BLOND,
                BOIS,
            )
    m.bloc((0, depart - 0.044, 0.156), (r * 2.013, 0.185, 0.196), JOINT, BOIS)
    if m.pres:
        for i in range(-4, 5):
            f = i / 5
            m.fut(
                (r * f, depart + 0.071, 0.091),
                (r * f, depart + h * (1.0 - abs(f)) * 0.928, 0.092),
                0.038,
                0.017,
                "674631",
                BOIS,
                7,
            )
        m.bloc((0, depart - 0.197, 0.112), (r * 2.067, 0.048, 0.253), SOMBRE, FER)


def porte(m, x, y, z, k, principale=False):
    with m.repere(x, y, z):
        r, d, h = k * 2.678, k * 6.266, k * 5.774
        chene(m, (r, d, h), -1 if x > 0 else 1)
        dernier = demi_porte(m, r, d, h)
        q = 0.237
        for j, (ep, dep, ton) in enumerate(
            [(0.143, 0.293, CENDRE), (0.201, 0.373, BLANC), (0.126, 0.445, JOINT), (0.308, 0.592, PALE)]
        ):
            a = ep * k
            r += a
            h += a * 1.237
            p = demi_porte(m, r, d, h)
            v = 0.202 + k * (dep - 0.202)
            chanfrein(m, dernier, p, q, v, ton)
            if m.lisible:
                voussure(m, p, v, 0.053 * k, ton, n=6)
            dernier, q = p, v
        if not principale:
            return
        m.face([(-5.141, 11.331, 0.11), (5.141, 11.331, 0.11), (0.0, 18.423, 0.11)], PAREMENT, BLOC)
        for s in (-1, 1):
            x = s * 4.426
            m.bloc((x, 5.673, 0.336), (1.452, 11.347, 0.614), PALE, BLOC)
            m.bloc((x, 5.712, 0.711), (0.762, 10.965, 0.253), PAREMENT, GRÈS)
            m.bloc((x, 10.832, 0.557), (1.326, 1.712, 0.617), PALE, GRÈS)
            if m.lisible:
                for t in (1, -1):
                    m.bloc((x + t * 0.297, 5.652, 0.876), (0.087, 8.514, 0.111), BLANC, GRÈS)
                for j, ton in enumerate([CENDRE, BLANC, PALE]):
                    for y in (0.882, 9.863, 11.672):
                        m.bloc(
                            (x, y + 0.133 * j, 0.694), (1.346 + 0.083 * j, 0.137, 0.742 + 0.057 * j), ton, GRÈS
                        )
                m.disque(x, 10.922, 0.894, 0.352, JOINT, GRÈS, 8, 0.112)
                for j in range(8):
                    a = tau * j / 8
                    m.disque(x + 0.227 * sin(a), 10.922 + 0.227 * cos(a), 0.977, 0.087, PALE, GRÈS, 7, 0.073)
            for j, (ton, a, t) in enumerate(
                [(CENDRE, 5.35, 0.233), (BLANC, 5.091, 0.331), (JOINT, 4.802, 0.242), (PALE, 4.486, 0.481)]
            ):
                m.poutre(
                    (a * s, 11.326, 0.246 + j * 0.11),
                    (0, 18.877 - 0.437 * j, 0.246 + j * 0.11),
                    t,
                    ton,
                    GRÈS,
                    0.982 - j * 0.031,
                )
        for e, c, z in [(1.116, JOINT, 0.612), (0.996, BLANC, 0.68), (0.83, PALE, 0.736)]:
            m.face([(-e, 14.412, z), (0, 14.412 - e, z), (e, 14.412, z), (0, 14.412 + e, z)], c, GRÈS)


def abords(m):
    """Socle, perron, reprises de l'autre côté du transept."""
    for k, (z, b, w) in enumerate(MARCHES):
        # Cinq nez adoucis en montant vers les panneaux. L'allée reste libre.
        m.bloc((0, b * 0.5 - 0.093, z - 0.181), (w, b + 0.186, 0.359), PAREMENT, GRÈS)
        if m.lisible:
            m.bloc((0, b - 0.035, z - 0.011), (w + 0.026, 0.07, 0.067), BLANC, GRÈS)
            if m.pres:
                for i in range(-7, 8):
                    m.bloc(
                        (1.066 * (i + 0.33 * (k % 2)), b + 0.002, z - 0.189), (0.005, 0.007, 0.356), CENDRE, GRÈS
                    )
    for s in (-1, 1):
        m.bloc((s * 14.432, 0.175, 21.741), (11.611, 0.428, 0.431), PALE, GRÈS)
        m.bloc((s * 14.432, 0.01, 22.079), (11.717, 0.214, 0.337), PAREMENT, GRÈS)
        porte(m, s * 14.998, 0.387, 21.583, 0.593)
    porte(m, 0, 0.573, 22.347, 1.0, True)
    with m.repere(0, 0, -30.236, pi):
        pignon(m)
        for k in (-1, 1):
            m.bloc((k * 9.29, 14.611, 0.273), (1.621, 29.872, 0.797), PAREMENT, BLOC)
            if m.lisible:
                fenetre(m, k * 6.137, 3.338, 0.032, 2.382, 7.396, barreaux=2)
                fenetre(m, k * 2.914, 3.338, 0.032, 2.382, 7.396, barreaux=2)
        rose(m, 0, 21.341, 0.021, 5.676, 12, petite=True)


def nef(m):
    m.bloc((0, 14.867, -3.989), (21.8, 31.315, 52.422), PAREMENT, BLOC)
    m.bloc((-15.948, 8.981, 3), (10.1, 19.079, 36.996), PAREMENT, BLOC)
    # L'aile est a un vrai volume intérieur et un passage sur son long côté.
    x = 15.944
    m.bloc((x, 11.589, 3.0), (10.088, 13.814, 36.998), PAREMENT, BLOC)
    m.bloc((x, 0.5 * SOL - 0.213, 3.0), (10.084, SOL + 0.426, 36.998), "9c9480", GRÈS)
    for z, b in ((-15.484, COTES[0]), (COTES[1], 21.498)):
        m.bloc((x, 2.102, 0.5 * (z + b)), (10.089, 5.188, b - z), PAREMENT, BLOC)
    for z, b in ((COTES[0], VESTIBULE[0]), (VESTIBULE[1], COTES[1])):
        m.bloc((20.833, 2.12, 0.5 * (z + b)), (0.309, 5.148, b - z), PAREMENT, BLOC)
    with m.repere(20.952, 0, sum(VESTIBULE) * 0.5, -pi * 0.5):
        d = (VESTIBULE[1] - VESTIBULE[0]) * 0.5
        a = demi_porte(m, d - 0.296, 2.697, 1.601, -0.298)
        cintre(m, a, d * 2, 4.686, 0.047, -0.285, PAREMENT, GRÈS)
        voussure(m, a, 0.061, 0.126, CENDRE)
        voussure(m, a, 0.109, 0.089, PALE)
        if m.lisible:
            for s in (-1, 1):
                m.lanterne(s * 1.852, 2.521, 0.176, 0.873)
                m.bloc((1.398 * s, 0.346, 0.113), (0.416, 0.72, 0.554), PALE, GRÈS)
            m.bloc((0, 0.02, 0.307), (2.723, 0.124, 0.618), BLANC, GRÈS)
    for s in (-1, 1):
        appentis(m, 0, 41.603, s * 10.91, 30.571, -30.217, PREMIERE, faitiere=s > 0)
        appentis(m, s * 10.87, 27.786, s * 20.969, 18.469, -15.473, 21.497)
        m.bloc((s * 15.819, 14.712, 21.503), (10.31, 7.767, 0.107), ROUX, TERRE)
        m.bloc((s * 15.891, 10.447, 21.649), (10.531, 0.616, 0.492), PALE, GRÈS)
        if m.lisible:
            m.bloc((s * 15.896, 10.083, 21.577), (10.526, 0.117, 0.287), CENDRE, GRÈS)
        # Reprise du triangle plein sous la partie haute des rampants.
        m.face(
            [(10.89 * s, 18.457, 21.556), (20.98 * s, 18.457, 21.556), (10.89 * s, 27.791, 21.556)][::s],
            ROUX,
            TERRE,
        )
    m.bloc((0, 23.646, 22.221), (21.675, 13.948, 0.09), ROUX, TERRE)
    m.bloc((0, 16.237, 22.427), (21.695, 0.941, 0.466), PALE, GRÈS)
    m.bloc((0, 15.711, 22.365), (21.541, 0.169, 0.453), CENDRE, GRÈS)
    with m.repere(z=22.245):
        pignon(m)
    with m.repere(z=21.53):
        pignon(m, True)
    for s in (-1, 1):
        beffroi(m, s * 9.156, 22.551, 35.206, 2.986, 2.168, 6.423)
        beffroi(m, s * 20.116, 21.672, 19.907, 2.15, 1.78, 4.187)
        with m.repere(s * 20.995, 0, 3, -pi * s * 0.5):
            for z in (-14.416, -8.664, -4.393, 2.637, 8.677, 12.493, 16.393, 20.182):
                a = (3.0 - z) * s
                m.bloc((a, 8.735, 0.214), (0.615, 18.546, 0.622), PAREMENT, BLOC)
                for t in (1.147, 5.871, 12.943, 17.386):
                    m.bloc((a, t, 0.223), (0.713, 0.23, 0.724), PALE, GRÈS)
            if m.lisible:
                for z in (-11.531, -6.499, -1.029, 5.651, 10.626, 14.451, 18.171):
                    fenetre(m, (3.0 - z) * s, 6.737, 0.015, 2.11, 8.541)
                for z in (
                    (6.652, 10.557, 14.457, 18.369)
                    if s == 1
                    else (-11.379, -6.301, -1.072, 5.572, 10.557, 14.457, 18.369)
                ):
                    fenetre(m, (3.0 - z) * s, 0.819, 0.011, 2.436, 3.426, barreaux=3, ep=0.06)
            m.bloc((0.0, 17.577, 0.091), (36.973, 0.376, 0.189), PALE, GRÈS)
        with m.repere(10.92 * s, 0.0, 0.0, -pi * s * 0.5):
            for z in (-27.596, -22.536, -17.463):
                m.bloc((-s * z, 14.78, 0.194), (0.747, 30.13, 0.718), PALE, BLOC)
                if m.lisible:
                    fenetre(m, -s * (z + 2.464), 9.749, 0.038, 2.978, 13.249, barreaux=3)
            for i in range(7):
                if m.lisible:
                    fenetre(m, (i - 3) * 4.842, 28.001, 0.032, 1.032, 1.885, barreaux=1)
        with m.repere(s * 15.889, 0, -15.529, pi):
            for x in (-2.237, 2.237):
                if m.lisible:
                    fenetre(m, x, 5.491, 0.022, 2.652, 8.287, barreaux=3)
            m.bloc((0, 1.136, 0.069), (10.238, 0.413, 0.225), PALE, GRÈS)
    abords(m)


def verrieres(m):
    rose(m, 0, 25.374, 22.327, 6.563, 24)
    rose(m, 0, 36.354, 22.387, 1.267, 7, petite=True)
    for s in (-1, 1):
        rose(m, s * 14.405, 15.768, 21.692, 3.245, 20)


def edifice(m):
    if m.code == "Eglise":
        nef(m)
    elif m.code == "Rosaces":
        verrieres(m)
    elif m.code == "Cypres":
        from clos_eglise import arbres

        arbres(m)
    elif m.code == "Pension":
        from salles_eglise import maison

        maison(m)
    else:
        raise KeyError(m.code)
