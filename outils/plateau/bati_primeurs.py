"""Petits métiers du marché. Des contenants creux, une manche de vannerie
et des compositions de fruits sur les deux faces de la rue.
"""

from math import sqrt, cos, sin, pi, tau
from random import Random

from bati_halle import niveau
from halle_plan import ETALS, POTERIES, MOBILIER
from maillage import BOIS, FER, LAITON, FRUIT, PATE, ÉMAIL, ÉTOFFE, GRÈS, melange
from profils import tour, cercle

POMMES = ("c6322a", "ab231f", "b83522", "ba3e23")
COINGS = ("e0ab36", "eaba26", "e87924", "f38b27", "d8862c")
FIGUES = ("62315e", "422649", "86518c")
POIRES = ("bba347", "bcc855", "9ea948")
PEAUX = ("347997", "c98038", "b04e30", "83944e", "94b4a1", "d1b553")
TERRE = ("785a45", "7c947b", "a48666", "7c4c34", "555440", "997357", "493e37")
VANNERIE = "95784d"


def fruit(m, x, y, z, r, tons, g, k):
    col = melange(g.choice(tons), g.uniform(0.889, 1.119))
    m.boule((x, y, z), (r, r * (1.171 if tons == POIRES else 0.989), r * 0.947), col, FRUIT, 8, 5)
    if k % 4 == 0:
        q = (x + 0.014, y + r * 1.194, z - 0.008)
        m.fut((x, y + r * 0.73, z), q, 0.004, 0.002, "594526", BOIS, 4, cap=False)
        if k % 8 == 0:
            m.face(
                [
                    q,
                    (q[0] + r * 0.21, q[1] + r * 0.19, q[2] + r * 0.41),
                    (q[0] + r * 0.82, q[1] + r * 0.08, q[2] + r * 0.93),
                    (q[0] + r * 0.59, q[1] - 0.023, q[2] + r * 0.37),
                ],
                "71813e",
                PATE,
            )


def recolte(m, x, y, z, w, d, tons, g):
    if not m.pres:
        m.boule((x, y, z), (w * 0.477, 0.117, d * 0.45), tons[0], FRUIT, 7)
        return
    r = 0.059 if w > 0.45 else 0.047
    n, p = int(w / (2.0 * r)), max(1, int(d / (2.0 * r)))
    for l in range(2 if p < 4 else 3):
        for i in range(n - l):
            for j in range(p - l):
                a = (i - 0.5 * (n - l - 1)) * 2.002 * r + g.uniform(-0.01, 0.01)
                b = (j - 0.5 * (p - l - 1)) * 1.933 * r + g.uniform(-0.01, 0.01)
                if l and g.random() < 0.204:
                    continue
                fruit(
                    m,
                    x + a,
                    y + r * l * 1.443 + g.uniform(-0.013, 0.018),
                    z + b,
                    r * g.uniform(0.92, 1.08),
                    tons,
                    g,
                    i + j + 2 * l,
                )


def cage(m, x, y, z, w, h, d, c, *, ouvert=True):
    """Quatre cornières, des planchettes et un fond. Y désigne la base."""
    if not m.pres:
        m.bloc((x, y + h * 0.5, z), (w, h, d), c, BOIS)
        return
    a = min(h * 0.202, 0.043)
    m.bloc((x, y + h * 0.453, z), (w - 0.052, h * 0.892, d - 0.052), melange(c, 0.68), BOIS)
    n = max(2, round(h / 0.072))
    for k in (-1, 1):
        for t in (-1, 1):
            m.bloc((x + k * (w - a) * 0.5, y + h * 0.5, z + t * (d - a) * 0.5), (a, h + 0.009, a), c, BOIS)
        for i in range(n):
            col = melange(c, 0.885 + 0.153 * cos(i * 4.12))
            m.bloc(
                (x, y + h * ((i + 0.5) / n), z + k * (d * 0.5 - 0.017)),
                (w - 2 * a, h / n - 0.006, 0.028),
                col,
                BOIS,
            )
            m.bloc(
                (x + k * (w * 0.5 - 0.019), y + h * ((i + 0.5) / n), z),
                (0.034, h / n - 0.006, d - 2 * a),
                col,
                BOIS,
            )
        if h > 0.22:
            for t in (-1, 1):
                m.boule(
                    (x + k * (w - a) * 0.5, y + h * 0.842, z + t * d * 0.5),
                    (0.006, 0.006, 0.003),
                    "735641",
                    FER,
                    6,
                    3,
                )
    if not ouvert:
        m.bloc((x, y + h - 0.014, z), (w - 0.077, 0.028, d - 0.056), melange(c, 0.883), BOIS)


def comptoir(m, n, s, front, a, b, w, g):
    y = 0.935 if n > 3 else 0.742 if n in (0, 1, 3) else 0.839
    z = (a + b) * 0.5
    L = b - a
    # On peut longer l'éventaire, de vrais retours sont visibles de côté.
    x = s * (front - w * 0.5)
    c = ("a57748", "765439", "966445", "917048", "7f4e3b", "785538", "92774d")[n]
    with m.repere(x, 0, z, s * pi * 0.5):
        h = w * 0.5
        if n == 3 and m.lisible:
            # La coupe longitudinale ménage une interruption devant les deux récipients.
            m.bloc((0, y - 0.06, -0.25), (L, 0.12, w - 0.48), c, BOIS)
            for x1, x2 in ((-0.5 * L, -1.288), (-0.703, 0.5 * L)):
                m.bloc(((x1 + x2) * 0.5, y - 0.06, h - 0.234), (x2 - x1, 0.12, 0.517), c, BOIS)
                for x0 in (x1 + 0.054, x2 - 0.054):
                    m.bloc((x0, y * 0.42, h - 0.147), (0.079, y - 0.132, 0.103), melange(c, 0.764), BOIS)
                m.bloc(((x1 + x2) * 0.5, y - 0.115, h + 0.029), (x2 - x1, 0.033, 0.026), "a08151", BOIS)
        else:
            m.bloc((0, y - 0.061, 0), (L, 0.121, w + 0.035), c, BOIS)
        ajoure = n in (0, 1, 2, 3)
        if not ajoure:
            m.bloc((0, y * 0.42, 0), (L - 0.037, y - 0.115, w - 0.051), melange(c, 0.717), BOIS)
        if not m.lisible:
            return
        for i in (-1, 1):
            for j in (-1, 1):
                m.bloc((i * (L * 0.5 - 0.037), y * 0.42, j * (h - 0.059)), (0.091, y - 0.107, 0.104), c, BOIS)
            m.bloc((i * (L * 0.5 - 0.035), y * 0.249, 0), (0.067, 0.051, w - 0.057), melange(c, 0.689), BOIS)
        if m.pres:
            if ajoure:
                for s in (-1, 1):
                    m.poutre(
                        (s * (L * 0.5 - 0.166), 0.104, h * 0.33),
                        (s * (L * 0.5 - 0.914), y - 0.138, h * 0.33),
                        0.066,
                        c,
                        BOIS,
                    )
                m.bloc((0, 0.176, 0), (L - 0.093, 0.094, 0.084), c, BOIS)
            else:
                N = round(L / 0.151)
                for j in range(N):
                    m.bloc(
                        (L * ((j + 0.5) / N - 0.5), y * 0.43, h - 0.019),
                        (L / N - 0.006, y - 0.125, 0.041),
                        melange(c, g.uniform(0.791, 1.082)),
                        BOIS,
                    )
                m.bloc((0, y - 0.131, h - 0.034), (L, 0.052, 0.109), melange(c, 0.693), BOIS)
                for t in range(int(L // 1.17)):
                    m.bloc(((t + 0.5) * 1.17 - L * 0.5, 0.436, h - 0.019), (0.092, y - 0.117, 0.069), c, BOIS)
        if n == 2:
            if m.pres:
                bouteilles(m, 0.738, y + 0.012, h - 0.348)
            # Sur le seul plan libre une balance. Les pieds du tréteau
            # restent visibles derrière la charrette.
            m.bloc((-0.293, y + 0.066, 0), (0.618, 0.127, 0.391), "543625", BOIS)
            m.fut((-0.28, y + 0.079, 0), (-0.28, y + 0.587, 0), 0.038, 0.021, "ad8849", LAITON, 10)
            m.poutre((-0.663, y + 0.552, 0), (0.13, y + 0.552, 0), 0.021, "c5993e", LAITON, 0.027)
            for u in (-0.615, 0.096):
                for s in (-1, 1):
                    m.fut((u, y + 0.558, 0), (u + s * 0.106, y + 0.213, 0), 0.006, 0.006, "baa071", LAITON, 5)
                tour(
                    m,
                    (u, y + 0.209, 0),
                    [(0, 0.077), (0.032, 0.128), (0.053, 0.151)],
                    "c99a48",
                    LAITON,
                    14,
                    boucher=True,
                )
            return
        nb = int(L / 0.77)
        choix = [COINGS, POMMES, POIRES, FIGUES]
        for j in range(nb):
            x = (j + 0.5) * L / nb - L * 0.5
            if (n, j) in ((1, 1), (3, 1), (5, 2), (6, 0), (6, 1), (6, 4)):
                continue
            if n == 6:
                x = [0.0, -0.713, 0.656, 1.338, 1.871][j]
            if n == 3 and j == 0:
                x = -1.613
            if n == 3 and j == 2:
                x = -0.296
            ouvert = j % 4 != 1 or n == 6
            H = (0.438 if j == 0 else 0.282) if n == 3 else 0.22 if ouvert else 0.327
            k = choix[((j + 2 * n) % 4)] if n != 6 else (POMMES if j > 2 else COINGS)
            if n == 3:
                k = (COINGS, COINGS, FIGUES, POIRES, COINGS)[j]
            teinte = ["af8459", "ab844c", "ba935e", "bea064", "907048", "a58456"][(n + j) % 6]
            l = 0.619 if n == 3 and j == 0 else 0.731 if n != 6 else 0.649
            zz = h - (0.348 if n != 3 else 0.332 + 0.061 * cos(j * 2.52))
            cage(m, x, y, zz, l, H, 0.523, teinte, ouvert=ouvert)
            if n == 3 and j in (2, 3) and m.pres:
                m.bloc((x, y + 0.035, zz + 0.088), (l + 0.046, 0.049, 0.635), "b49670", BOIS)
            if ouvert:
                recolte(m, x, y + H - 0.023, zz, l - 0.081, 0.443, k, g)
                if m.pres and (j % 2 == 0 or n == 6 and j == 3):
                    m.panneau(
                        (x - 0.125, y + H + 0.085, zz - 0.153),
                        (0.173, 0, 0),
                        (0, 0.249, -0.081),
                        "f9ecd4",
                        ÉTOFFE,
                    )
            if m.pres and (n + j) % 3 == 1 and n not in (3, 5, 6):
                cage(m, x - 0.095, y, zz - 0.635, 0.623, 0.601, 0.539, teinte, ouvert=False)


def osier(m, x, y, z, r, h, g, tons):
    n = m.echelle(28, 14, 7)
    a = "796345"
    tour(
        m,
        (x, y, z),
        [
            (0, r * 0.752),
            (0.079, r * 0.867),
            (h * 0.576, r * 0.972),
            (h * 0.954, r),
            (h, r * 0.987),
            (h - 0.004, r * 0.914),
            (h - 0.12, r * 0.897),
        ],
        a,
        BOIS,
        n,
    )
    m.couronne(x, h + y - 0.082, z, r * 0.903, 0.027, "554734", BOIS, n)
    if m.pres:
        # Deux rangs décalés entrelacent les brins, au-dessus du corps opaque.
        for j in range(28 if h > 0.756 else 18):
            v = (j + 0.5) / (28 if h > 0.756 else 18)
            t = h * (0.05 + 0.916 * v)
            rr = [r * k for k in (0.806, 0.889, 0.979, 0.998)]
            if t < 0.079:
                R = rr[1] + (rr[0] - rr[1]) * (1.0 - t / 0.079)
            elif t < h * 0.576:
                R = rr[1] + (rr[2] - rr[1]) * (t - 0.079) / (h * 0.576 - 0.079)
            else:
                R = rr[2] + (rr[3] - rr[2]) * (t / h - 0.576) / 0.38

            def lien(i, d):
                b = tau * i / 48.0
                rayon = R + 0.004 + 0.005 * cos((i + j) * pi)
                return (x + cos(b) * rayon, y + t + d, z + sin(b) * rayon)

            for i in range(48):
                dh = h * (0.014 if h > 0.756 else 0.019)
                m.face(
                    [lien(i, -dh), lien(i, dh), lien(i + 1, dh), lien(i + 1, -dh)],
                    melange(VANNERIE, 0.9 + 0.114 * sin(i * 7.42 + j * 1.81)),
                    BOIS,
                )
        cercle(m, (x, h + y, z), r * 0.966, 0.018, "886f48", BOIS, 28, frontal=False)
    if h < 0.2:
        for i in range(75):
            a = sqrt(i / 75) * r * 0.829
            fruit(
                m,
                x + a * cos(i * 2.399),
                y + h - 0.076 + g.uniform(-0.021, 0.009),
                z + a * sin(i * 2.399),
                g.uniform(0.022, 0.036),
                tons,
                g,
                i,
            )
        return
    recolte(m, x, y + h - 0.066, z, r * 1.457, r * 1.471, tons, g)


def desserte(m, g):
    """La paire de roulettes partage un moyeu. Le tréteau reste sous le comptoir."""
    c = "755134"
    with m.repere(-1.996, niveau(13.479), 13.479, -pi * 0.5):
        m.bloc((0, 0.584, 0), (1.83, 0.098, 0.646), c, BOIS)
        for s in (-1, 1):
            m.bloc((0, 0.493, 0.241 * s), (1.81, 0.137, 0.077), "55351e", BOIS)
            m.bloc((-0.728, 0.228, s * 0.212), (0.067, 0.465, 0.079), c, BOIS)
            m.bloc((-0.748, 0.215, s * 0.214), (0.104, 0.029, 0.119), "34373b", FER)
            # Une roue à tenons au premier plan et une au revers.
            with m.repere(0.473, 0.337, s * 0.354):
                m.disque(0, 0, 0, 0.085, c, BOIS, 14, 0.118)
                m.disque(0, 0, s * 0.062, 0.048, "b58c53", LAITON, 10, 0.041)
                cercle(m, (0, 0, 0), 0.298, 0.035, "af8250", BOIS, 26, frontal=True)
                cercle(m, (0, 0, 0), 0.327, 0.012, "554838", FER, 26, frontal=True)
                for i in range(10):
                    a = i * tau / 10.0
                    m.poutre(
                        (0.057 * cos(a), 0.057 * sin(a), 0),
                        (0.281 * cos(a), 0.281 * sin(a), 0),
                        0.025,
                        "aa7842",
                        BOIS,
                        0.021,
                    )
        m.fut((0.473, 0.337, -0.413), (0.473, 0.337, 0.413), 0.025, 0.025, "51392b", FER, 10)
        m.bloc((-0.049, 0.714, -0.037), (1.651, 0.208, 0.559), "8b673e", BOIS)
        for t in range(9):
            m.bloc((-0.772 + t * 0.181, 0.716, 0.254), (0.141, 0.212, 0.049), "bc9264", BOIS)
        recolte(m, 0.317, 0.808, -0.042, 0.782, 0.446, POIRES, g)
        m.bloc((-0.443, 0.891, -0.041), (0.734, 0.158, 0.516), "294976", PATE)
        for i, col in enumerate(("435c8a", "496689", "395380", "bcd1dd")):
            m.bloc(
                (-0.446 - i * 0.013, 0.975 + i * 0.047, -0.044), (0.721 - 0.027 * i, 0.046, 0.521), col, ÉTOFFE
            )
            if m.pres:
                m.bloc((-0.458, 0.978 + 0.047 * i, 0.217), (0.667, 0.012, 0.013), "afbccc", ÉTOFFE)
        for s in (-1, 1):
            m.fut((-0.401, 0.57, s * 0.178), (-1.294, 0.477, s * 0.201), 0.037, 0.028, c, BOIS, 8)


def bouteilles(m, x, y, z):
    for i, teinte in enumerate(("754320", "2e593d", "98713d")):
        k = (1.0, 0.693, 0.821)[i]
        profil = [
            (h * k, r * k)
            for h, r in (
                (0, 0.074),
                (0.044, 0.075),
                (0.216, 0.069),
                (0.27, 0.036),
                (0.372, 0.029),
                (0.376, 0.04),
                (0.401, 0.041),
            )
        ]
        tour(m, (x + i * 0.172, y, z + (i % 2) * 0.08), profil, teinte, ÉMAIL, 16, boucher=True)
        m.bloc(
            (x + i * 0.172, y + 0.419 * k, z + (i % 2) * 0.08), (0.054 * k, 0.036 * k, 0.049 * k), "b88659", BOIS
        )


def corbeille_penchee(m, x, y, z, r, g):
    """La corbeille de bout d'étal repose sur une cale de chêne."""
    a = 0.387
    h = 0.153
    c, s = cos(a), sin(a)
    k = len(m.sommets)
    osier(m, x, y, z, r, 0.163, g, ("557043", "63774d", "849048"))

    def tourner(u, v, w):
        return c * u - s * w, v, s * u + c * w

    for j in range(k, len(m.sommets)):
        u, v, w = m.sommets[j]
        dx, dy, dz = tourner(u - x, v + z, w - y)
        m.sommets[j] = (x + dx, -z + dy, y + h + dz)
    for j in m.normales:
        if j >= k:
            m.normales[j] = [tourner(*n) for n in m.normales[j]]
    for t in (-1, 1):
        m.poutre(
            (x - 0.312, y + 0.031, z + t * 0.15),
            (x + 0.25, y + 0.253, z + t * 0.15),
            0.049,
            "715235",
            BOIS,
            0.065,
        )
        m.bloc((x + 0.225, y + 0.112, z + t * 0.15), (0.057, 0.238, 0.052), "886241", BOIS)


def jarre(m, x, z, r, k, g):
    y = niveau(z) - 0.021
    if k == 7:
        corbeille_penchee(m, x, y, z, r, g)
        return
    if k == 1 and x > 0:
        osier(m, x, y, z, r, 0.863, g, COINGS)
        return
    if k in (3, 5) and x < 0 or k == 5:
        osier(m, x, y, z, r, r * 1.831, g, POIRES if x < 0 else POMMES)
        return
    h = r * (
        2.992
        if x < 0 and z > 19.0
        else 2.31
        if x < 0 and z > 18.0
        else 1.991
        if x < 0
        else 2.565
        if k == 0
        else 2.946
        if k == 6
        else 2.201
        if k != 4
        else 1.631
    )
    n = m.echelle(28, 14, 7)
    if not m.lisible:
        m.boule((x, y + 0.475 * h, z), (r, 0.5 * h, r), TERRE[k], PATE, 7)
        return
    t = "34362b" if k == 4 else "646555" if k in (0, 6) else TERRE[k]
    profil = [
        (0.002, 0.646),
        (0.04, 0.691),
        (0.083, 0.649),
        (0.206, 0.893),
        (0.36, 0.995),
        (0.54, 1.0),
        (0.671, 0.93),
        (0.782, 0.762),
        (0.906, 0.745),
        (0.954, 0.815),
        (0.994, 0.817),
        (1.0, 0.769),
        (0.996, 0.693),
        (0.966, 0.681),
        (0.778, 0.658),
        (0.56, 0.793),
    ]
    tour(m, (x, y, z), [(a * h, b * r) for a, b in profil], t, ÉMAIL, n, doux=0.597)
    m.couronne(x, y + 0.601 * h, z, r * 0.751, 0.032, "3f322f", GRÈS, n)
    if m.pres:
        for i, col in ((0.987, "cfa86f"), (0.902, "a06f3c")):
            cercle(
                m, (x, y + h * i, z), r * (0.806 if i > 0.96 else 0.733), 0.011, col, LAITON, n, frontal=False
            )
        if k not in (0, 1, 2):
            for j in range(8):
                with m.repere(x, y + h * 0.477, z, j * tau / 8):
                    m.boule((0, 0, r * 0.991), (0.037, 0.068, 0.011), "aa7448", LAITON, 6)
    if (k == 0 or k == 1) and x < 0:
        recolte(
            m,
            x,
            y + h - (0.068 if z > 19 else 0.026),
            z,
            r * 1.198,
            r * 1.293,
            POMMES if k == 1 else FIGUES if z > 19 else COINGS,
            g,
        )
        if m.pres and k == 0 and z < 19.0:
            m.panneau(
                (x + 0.113, y + h - 0.124, z + 0.833 * r), (0.178, 0, 0), (0, 0.174, -0.021), "e9d7b6", ÉTOFFE
            )
        return
    if k > 0 and k not in (4, 6) and z < 16.0:
        return
    # Motifs en spirale visibles à l'extrémité des coupons.
    for i in range(7 if k == 0 else 3 if k == 4 else 4):
        a = i * tau / (3 if k == 4 else 7 if k == 0 else 4) + 0.61
        D = 0.48 * r
        L = (
            h * g.uniform(0.359, 0.471)
            if k == 6
            else h * g.uniform(1.012, 1.316)
            if k == 4
            else h * g.uniform(0.372, 0.481)
        )
        p, q = (
            (x + 0.024 * cos(a), y + 0.601 * h, z + 0.024 * sin(a)),
            (
                x + (1.113 if k == 0 else 1.31) * D * cos(a) + (0.362 if k == 4 else 0.0),
                y + h + L,
                z + (1.047 if k == 0 else 1.21) * D * sin(a),
            ),
        )
        col = PEAUX[(i + k) % 6] if k not in (4, 6) else ("403a2e" if i % 2 else "69543a")
        r0 = r * 0.049 if k == 4 else r * (0.078 if k == 0 else 0.089)
        m.fut(p, q, r0, r0 * 1.116, col, ÉTOFFE if k != 4 else BOIS, 10)
        if m.pres:
            e = 0.068
            coude = tuple(qi * 0.973 + pi * 0.027 for qi, pi in zip(q, p))
            t = tuple((1.0 - e) * qi + e * pi for qi, pi in zip(q, p))
            m.fut(t, coude, r0 * 1.133, r0 * 1.133, "c1965d", LAITON, 8)
            m.fut(
                coude,
                tuple(qi * 1.005 - pi * 0.005 for qi, pi in zip(q, p)),
                r0 * 0.537,
                r0 * 0.559,
                "574234",
                BOIS,
                8,
            )


def boutiques(m):
    g = Random(1271968)
    for n, (s, f, a, b, w) in enumerate(ETALS):
        comptoir(m, n, s, f, a, b, w, g)
    if m.lisible:
        for x, z, r, k in POTERIES:
            jarre(m, x, z, r, k, g)
        for i, (x, z, w, d, h) in enumerate(MOBILIER):
            if i == 0:
                desserte(m, g)
                continue
            with m.repere(x, niveau(z), z, -pi * 0.5 if x < 0 else pi * 0.5):
                n = 2 if i < 2 else 3 if i == 2 else 2
                for j in range(n):
                    w0 = w - 0.013 * j
                    d0 = d - 0.018 * j
                    with m.repere(-0.016 * sin(j), j * h / n, -0.017 * j, 0.012 * cos(i * 3.0 + 4.0 * j)):
                        cage(m, 0, 0, 0, d0, h / n - 0.006, w0, "857149" if i < 2 else "ad935d", ouvert=False)

                if i == 2:
                    cage(m, 0.003, h, -0.086, d - 0.074, 0.061, w - 0.085, "a78755", ouvert=False)
        for i, (x, z) in enumerate(((-1.589, 12.213), (-1.701, 11.726))):
            osier(m, x, niveau(z), z, 0.244, 0.49 + 0.113 * i, g, (POMMES, COINGS, POIRES)[i])
