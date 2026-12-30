"""Petites récoltes, paniers et presse à fruits. Variantes de cagettes pour les étals."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, LIMBE, FRUIT, ÉMAIL, ÉTOFFE, melange
from mobilier_interieur import NOYER, CHENE, BRONZE, OR
from profils import tour, cercle
from objets_logis import caissette, futaille

TIGES = ("276239", "528336", "739b42", "abc657")
VARIETES = (
    ("981f22", "bf3433", "e15127", "ae3426"),
    ("62812d", "a6af23", "a4c838", "d1c848"),
    ("d96f15", "d79924", "e6a530", "f2b945"),
    ("433755", "642f52", "704260", "3a3448"),
    ("68953d", "82a32d", "91c350", "608447"),
    ("d64114", "e57221", "ee8a22", "ca4915"),
)


def feuille(m, p, a, l, releve, ton):
    """Limbes en trois sections, nervure vive et revers clair, de la poire à la treille."""
    x, y, z = p

    def point(v, s):
        u = sin(pi * v) * l * 0.288 * s
        return (
            x + l * v * cos(a) + u * sin(a),
            y + releve * v + l * 0.134 * sin(pi * v) - abs(u) * 0.347,
            z + l * v * sin(a) - u * cos(a),
        )

    for k in (-1, 1):
        for i in range(4):
            q, v = i / 4, (i + 1) / 4
            pts = [point(q, 0), point(v, 0)]
            if i < 3:
                pts.append(point(v, k))
            if i > 0:
                pts.append(point(q, k))
            if k < 0:
                pts.reverse()
            m.face(pts, melange(ton, 1.0 + k * 0.156), LIMBE)
    m.poutre(p, point(0.734, 0), max(0.003, l * 0.021), TIGES[3], LIMBE)


def produit(m, i, r, ton):
    if i == 1:
        tour(
            m,
            (0, -0.766 * r, 0),
            [
                (v * r, x * r)
                for v, x in (
                    (0, 0.553),
                    (0.234, 0.927),
                    (0.51, 1.044),
                    (0.832, 0.964),
                    (1.344, 0.484),
                    (1.865, 0.343),
                    (1.924, 0.068),
                )
            ],
            ton,
            FRUIT,
            10,
            boucher=True,
            nuance=0.105,
        )
    elif i in (0, 2, 3):
        m.boule((0, 0, 0), (r, 0.882 * r if not i else r, 0.962 * r), ton, FRUIT, 10, 6)
    elif i == 4:
        m.boule((0, -0.03 * r, 0), (r, r * 0.861, r * 0.981), ton, FRUIT, 11, 6)
        for k in range(8):
            with m.repere(a=tau * k / 8):
                m.courbe(
                    [
                        (0, -0.641 * r, 0.119 * r),
                        (0, -0.41 * r, 0.73 * r),
                        (0, 0.277 * r, r * 0.814),
                        (0, 0.947 * r, 0.454 * r),
                    ],
                    [0.184 * r, 0.409 * r, 0.428 * r, 0.083 * r],
                    TIGES[k % 4],
                    FRUIT,
                    7,
                )
    else:
        for j in range(3):
            with m.repere((j - 1) * r * 0.603, 0, 0.065 * r * cos(j), -0.137 + 0.144 * j):
                m.fut((0, 0, 0.967 * r), (0, 0, -0.633 * r), 0.062 * r, 0.331 * r, ton, FRUIT, 9)
                m.boule((0, 0, -0.59 * r), (0.304 * r, 0.329 * r, 0.207 * r), ton, FRUIT, 8, 4)
                for k in range(3):
                    feuille(m, (0, 0, -0.622 * r), -1.566 + 0.419 * (k - 1), 0.896 * r, 0.543 * r, TIGES[k])
    if i < 4:
        y = (1.143 if i == 1 else 0.813) * r
        m.fut((0, y * 0.834, 0), (0.017, y + 0.036, 0), 0.007, 0.005, NOYER, BOIS, 6)
        if i != 3:
            feuille(m, (0.011, y + 0.017, 0), m.r.uniform(0, tau), r * 0.871, r * 0.183, m.r.choice(TIGES))


def cageot(m, mode):
    w, p = 1.179, 0.847
    caissette(m, w, 0.386, p, ferme=False, croisillon=False)
    m.bloc((0, 0.241, 0), (w - 0.113, 0.068, p - 0.116), NOYER, BOIS)
    nx, nz, r = (
        (4, 3, 0.119)
        if mode == 4
        else (3, 2, 0.157)
        if mode == 5
        else (6, 4, 0.083)
        if mode != 3
        else (7, 5, 0.071)
    )
    for k in range(2 if mode < 5 else 1):
        for i in range(nx - k):
            for j in range(nz - k):
                x = ((i + 0.5 + k * 0.5) / nx - 0.5) * (w - 0.116)
                z = ((j + 0.5 + k * 0.5) / nz - 0.5) * (p - 0.119)
                y = 0.262 + r * (0.907 + 1.238 * k) + 0.009 * cos(i * 3.13 + j)
                if mode == 5:
                    y = 0.328
                a = m.r.uniform(-0.046, 0.046) if mode == 5 else m.r.uniform(0, tau)
                with m.repere(x, y, z, a):
                    produit(m, mode, r * m.r.uniform(0.917, 1.033), m.r.choice(VARIETES[mode]))


def grappe(m, ton):
    """Trajectoire depuis le crochet, grappillon décentré, pointe de la grappe."""
    m.courbe(
        [(0, 0, 0), (-0.035, -0.107, -0.017), (0.036, -0.236, 0.051), (0.057, -0.446, 0.036)],
        [0.011, 0.014, 0.013, 0.007],
        "647335",
        BOIS,
        6,
    )
    for j in range(3):
        feuille(m, (-0.036, -0.091, -0.017), j * tau / 3, 0.214, -0.089, TIGES[j + 1])
    for i, n in enumerate((5, 7, 6, 5, 4, 3, 1)):
        for j in range(n):
            a = tau * j / n + i * 2.35
            u = (0.078 + 0.026 * sin(pi * i / 4)) * (0.0 if n == 1 else 1.0)
            m.boule(
                (u * cos(a) + 0.008 * i, -0.192 - i * 0.06, u * sin(a) + 0.026),
                (0.052, 0.059, 0.054),
                melange(ton, 0.783 + 0.349 * m.r.random()),
                FRUIT,
                9,
                5,
            )


def treille(m, w, v):
    """Un tronçon de vigne. Les vrilles passent autour de la perche, les fruits pendent sous les feuilles."""
    m.fut((-w * 0.5, 0, 0), (w * 0.5, 0, 0), 0.032, 0.032, NOYER, BOIS, 10)
    qq = []
    for i in range(67):
        a = tau * i / 21 + 0.421 * v
        x = (i / 66 - 0.5) * w
        p = (x, 0.094 * sin(a), 0.106 * cos(a))
        qq.append(p)
        if i % 2 == 0:
            s = -1 if i % 4 == 0 else 1
            r = m.r.uniform(0.157, 0.285)
            feuille(m, p, s * 1.41 + m.r.uniform(-1.074, 1.041), r, m.r.uniform(-0.22, 0.241), m.r.choice(TIGES))
    m.courbe(qq, 0.022, "675333", BOIS, 8, lisser=True)
    for k in (-1, 1):
        m.boule((k * w * 0.5, 0, 0), (0.073, 0.074, 0.071), BRONZE, LAITON, 10, 5)
    for i in (9, 29, 53):
        with m.repere(*qq[i]):
            grappe(m, "57365c" if (v + i) % 3 else "acc24d")


def pepins(m, mode):
    """Bocal serti, couvercle de toile et fruit dans un filet de miel."""
    ton = VARIETES[mode][2]
    tour(
        m,
        (0, 0, 0),
        [(0, 0.138), (0.033, 0.15), (0.271, 0.15), (0.307, 0.106), (0.346, 0.107)],
        ton,
        ÉMAIL,
        16,
        boucher=True,
    )
    for v in (0.068, 0.239):
        cercle(m, (0, v, 0), 0.15, 0.011, "e7ba77", LAITON, 18, frontal=False)
    m.couronne(0, 0.333, 0, 0.131, 0.054, "ecdbac", ÉTOFFE, 14)
    m.couronne(0, 0.326, 0, 0.132, 0.013, BRONZE, LAITON, 14)
    for i in range(12):
        with m.repere(a=tau * i / 12):
            m.face([(-0.037, 0.313, 0.126), (0, 0.253, 0.164), (0.037, 0.313, 0.126)], "e2c29a", ÉTOFFE)
    m.disque(0, 0.152, 0.151, 0.078, "ebd6a8", ÉTOFFE, 4, 0.009)
    m.disque(0, 0.148, 0.157, 0.041, ton, ÉMAIL, 13, 0.009)
    m.poutre((0, 0.192, 0.163), (0.026, 0.211, 0.163), 0.013, TIGES[0], LIMBE)


def pressoir(m):
    """Double montant, plateau de serrage et rigole vers le seau."""
    for k in (-1, 1):
        m.taille_douce((k * 1.104, 0.176, 0), (0.446, 0.351, 1.779), NOYER, BOIS, coupe=0.084)
        m.taille_douce((k * 1.117, 1.174, -0.094), (0.266, 2.351, 0.366), CHENE, BOIS)
        for v in (0.289, 0.852, 2.186):
            m.taille_douce((k * 1.117, v, -0.093), (0.31, 0.123, 0.446), BRONZE, LAITON)
        for j in (-1, 1):
            m.poutre((k * 1.128, 0.311, 0.749 * j), (k * 1.128, 0.877, 0.005), 0.143, NOYER, BOIS)
    m.taille_douce((0, 0.348, -0.082), (2.575, 0.199, 1.163), CHENE, BOIS, coupe=0.07)
    m.couronne(0, 0.542, -0.063, 0.947, 0.201, NOYER, BOIS, 34)
    cercle(m, (0, 0.637, -0.063), 0.921, 0.034, BRONZE, LAITON, 35, frontal=False)
    m.taille_douce((0, 2.131, -0.073), (2.842, 0.306, 0.507), NOYER, BOIS, coupe=0.07)
    for k in (-1, 1):
        m.disque(k * 1.131, 2.127, 0.211, 0.106, BRONZE, LAITON, 8, 0.074)
        m.disque(k * 1.131, 2.127, 0.243, 0.054, OR, LAITON, 6, 0.053)
        m.poutre((k * 0.093, 0.677, 0.759), (k * 0.093, 0.439, 1.451), 0.051, NOYER, BOIS, 0.073)
    m.poutre((0, 0.643, 0.773), (0, 0.401, 1.454), 0.049, CHENE, BOIS, 0.183)
    m.poutre((0, 0.664, 0.676), (0, 0.421, 1.454), 0.021, "d89032", ÉMAIL, 0.103)
    m.fut((0, 0.43, 1.432), (0, 0.227, 1.468), 0.031, 0.022, "e19c47", ÉMAIL, 10)
    with m.repere(0, 0, 1.453):
        futaille(m, 0.379, 0.326, ferme=False)
    m.couronne(0, 0.274, 1.453, 0.269, 0.039, "d89644", ÉMAIL, 23)
    with m.repere(z=-0.063):
        for i in range(29):
            with m.repere(a=tau * i / 29):
                m.taille_douce(
                    (0, 1.037, 0.753),
                    (0.151, 0.799, 0.062),
                    melange(CHENE, 0.774 + 0.237 * cos(i)),
                    BOIS,
                    coupe=0.009,
                )
        for v in (0.749, 1.192, 1.34):
            m.couronne(0, v, 0, 0.794, 0.059, BRONZE, LAITON, 34)
        for i in range(34):
            t = 2.49 * i
            r = 0.624 * (i / 34) ** 0.5
            m.boule(
                (r * sin(t), 1.299 + 0.077 * cos(t), r * cos(t)),
                (0.108, 0.077, 0.124),
                VARIETES[i % 2][i % 3],
                FRUIT,
                10,
                5,
            )
        m.couronne(0, 1.508, 0, 0.662, 0.151, NOYER, BOIS, 29)
        m.couronne(0, 1.547, 0, 0.66, 0.041, BRONZE, LAITON, 29)
        m.couronne(0, 2.055, 0, 0.114, 1.026, BRONZE, LAITON, 17)
        m.courbe(
            [
                (0.119 * cos(tau * i / 17), 1.581 + 0.997 * i / 172, 0.119 * sin(tau * i / 17))
                for i in range(173)
            ],
            0.019,
            OR,
            LAITON,
            6,
        )
        for v in (1.589, 2.342, 2.538):
            m.couronne(0, v, 0, 0.17, 0.092, NOYER, BOIS, 17)
        m.fut((-0.939, 2.442, -0.353), (0.939, 2.442, 0.353), 0.052, 0.052, CHENE, BOIS, 12)
        for k in (-1, 1):
            m.boule((k * 0.94, 2.443, k * 0.353), (0.099, 0.098, 0.091), BRONZE, LAITON, 9, 6)
