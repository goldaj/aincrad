"""Vasque à pétales. Chacun des huit ajutages rejoint le jet mesuré dans fontaine.gd."""

from math import cos, sin, tau, pi
import random

from maillage import (
    Y,
    Lot,
    rotation,
    melange,
    GRÈS,
    BLOC,
    CUIVRE,
    LAITON,
    ÉMAIL,
    PLEIN,
    LIERRE,
    MOUSSE,
    POMMIER,
    FLEURS_SAUVAGES,
)

IVOIRE = "f3d9ae"
SABLE = "c8af89"
BRONZE = "b1874b"
BLEU = "29656b"
VERT = "328e7d"
OR = "f4c572"
OMBRE = "302633"


def voussoir(m, d, ep, angle, n, bas, haut, couleur, chanfrein=0.027, materiau=GRÈS):
    """Pierre rayonnante à joint constant et arête biseautée, à hauteur des yeux."""

    def boucle(h, retrait):
        a, b = d - ep * 0.5 + retrait, d + ep * 0.5 - retrait
        demi = pi / n - (0.006 + retrait) / d
        u, v = (rotation(angle + da)[0] for da in (-demi, demi))
        return [a * u + h * Y, a * v + h * Y, b * v + h * Y, b * u + h * Y]

    fond = boucle(bas, 0.0)
    rive = boucle(haut - chanfrein, 0.0)
    table = boucle(haut, chanfrein)
    for i in range(4):
        k = (i + 1) % 4
        m.face([fond[i], fond[k], rive[k], rive[i]], melange(couleur, 0.78), materiau)
        m.face([rive[i], rive[k], table[k], table[i]], melange(couleur, 1.04), materiau)
    x, z = cos(angle) * d, sin(angle) * d
    uv = [(x + p.x * 0.39, z + p.z * 0.39) for p in table]
    m.face(table, couleur, materiau, uv)


def potier(m, profil, ton, matiere=GRÈS, n=56):
    # Anneaux de révolution. Toute épaisseur se lit de près jusque sous le surplomb.
    for i, ((h, r), (y, s)) in enumerate(zip(profil, profil[1:])):
        for j in range(n):
            u, v = (rotation(t * tau / n)[0] for t in (j, j + 1))
            p = [u * r + h * Y, v * r + h * Y, v * s + y * Y, u * s + y * Y]
            nu, nv = (d * (y - h) + Y * (r - s) for d in (u, v))
            nu, nv = nu.normalized(), nv.normalized()
            longueur = max(r, s) * 0.43 * tau
            a, b = j * longueur / n, (j + 1) * longueur / n
            u0, v0 = 0.39 * (h + r), 0.39 * (y + s)
            m.face(p[::-1], ton, matiere, [(a, v0), (b, v0), (b, u0), (a, u0)], normales=[nu, nv, nv, nu])


def cerclage(m, r, h, ep, ton, matiere=LAITON, n=56):
    potier(
        m,
        [
            (h - ep, r),
            (h - ep * 0.63, r + 0.82 * ep),
            (h, r + ep),
            (h + ep * 0.63, r + 0.82 * ep),
            (h + ep, r),
        ],
        ton,
        matiere,
        n,
    )


def petale(m, points, largeurs, axe, ton, matiere, bosse):
    precedent = None
    for i, (p, w) in enumerate(zip(points, largeurs)):
        ligne = [p - w * axe, p + bosse * sin(pi * i / (len(points) - 1)), p + w * axe]
        if i:
            for j in (0, 1):
                m.face(
                    [precedent[j], ligne[j], ligne[j + 1], precedent[j + 1]],
                    melange(ton, 1.0 - 0.218 * j),
                    matiere,
                )
        precedent = ligne


def mosaique(m, rng):
    # Tesselles d'émail avec un motif de pétales qui part du centre et rejoint les huit jets.
    tons = ["c8edcf", "85bfac", "41959a", "146e83", "305477", "244665"]
    m.fut(0.289 * Y, 0.324 * Y, 2.569, 2.56, "294d50", PLEIN, 64)
    for i in range(15):
        a = 0.574 + 0.124 * i
        n = 8 * (5 + i)
        for j in range(n):
            t = (j + i * 0.5) * tau / n
            x = abs(cos(4 * t))
            y = 0.584 + 0.339 * sin(0.789 * i) + 0.121 * cos(1.51 * i)
            ton = tons[1 if x > y else 4 if x < y - 0.31 else 2]
            if abs(x - y) < 0.079 or i in (0, 12, 14):
                ton = "ffe0a2" if (j // 3) % 2 else "e3c18d"
            if i == 13:
                ton = tons[5]
            haut = 0.338 + rng.uniform(-0.002, 0.003)
            u, v = (rotation(t + s * (pi / n - 0.0034 / a))[0] for s in (-1, 1))
            m.face(
                [
                    u * a + haut * Y,
                    v * a + haut * Y,
                    v * (a + 0.116) + haut * Y,
                    u * (a + 0.116) + haut * Y,
                ],
                melange(ton, rng.uniform(0.661, 1.099)),
                ÉMAIL,
            )


def volute(points, sections, pas=3):
    """Petit congé entre les points de forge, tangent aux deux tronçons voisins."""
    p = [points[0]] + points + [points[-1]]
    trajectoire, profils = [], []
    for i in range(len(points) - 1):
        a, b, c, d = p[i : i + 4]
        for j in range(pas):
            t = j / pas
            trajectoire.append(
                b + 0.5 * t * ((c - a) + t * ((2 * a - 5 * b + 4 * c - d) + t * (3 * (b - c) + d - a)))
            )
            profils.append((1 - t) * sections[i] + t * sections[i + 1])
    return trajectoire + [points[-1]], profils + [sections[-1]]


def becs(m):
    # Des becs de bronze cannelés alignés sur les origines physiques des jets.
    for i in range(8):
        u, _, v = rotation(i * tau / 8)
        centre = Y * 1.899

        def bague(a, b, r, s, ton, mat=LAITON):
            m.fut(centre + u * a, centre + u * b, r, s, ton, mat, 32)

        bague(0.924, 1.037, 0.154, 0.118, BRONZE, CUIVRE)
        bague(1.021, 1.035, 0.132, 0.145, BRONZE)
        bague(1.035, 1.045, 0.145, 0.143, OR)
        bague(1.045, 1.064, 0.143, 0.113, BRONZE)
        bague(1.064, 1.075, 0.113, 0.107, OR)
        bague(1.066, 1.157, 0.101, 0.079, "946137", CUIVRE)
        bague(1.133, 1.144, 0.081, 0.096, "db9856")
        bague(1.144, 1.159, 0.096, 0.096, "eeaf60")
        bague(1.159, 1.171, 0.096, 0.084, "efc981")
        bague(1.169, 1.174, 0.069, 0.069, OMBRE, PLEIN)
        bague(1.174, 1.175, 0.057, 0.058, "428385", ÉMAIL)
        for k in range(8):
            b = v * cos(tau * k / 8) + Y * sin(tau * k / 8)
            m.fut(
                centre + u * 1.045 + b * 0.104, centre + u * 1.149 + b * 0.078, 0.014, 0.006, OR, LAITON, 5
            )
        for s in (-1, 1):
            arc = [
                (0.974, 0.162, 1.882),
                (1.069, 0.153, 1.915),
                (1.116, 0.122, 1.992),
                (1.091, 0.081, 2.061),
                (1.024, 0.047, 2.078),
                (0.983, 0.042, 2.039),
            ]
            m.courbe(
                *volute(
                    [u * x + s * z * v + y * Y for x, z, y in arc],
                    [0.03, 0.024, 0.021, 0.021, 0.019, 0.012],
                ),
                BRONZE,
                CUIVRE,
                7,
            )


def pomme_de_verre(m):
    # Le creux du pédoncule et les cinq lobes modifient aussi les reflets.
    def point(a, t):
        h = cos(t)
        r = 0.211 * sin(t) * (1.0 + 0.139 * h) * (1.0 + 0.025 * cos(5 * a))
        y = 2.329 + 0.211 * h - h * (abs(h) ** 12) * 0.058 + sin(t) * cos(a * 5) * h * h * 0.012
        return Y * y + rotation(a)[0] * r

    def normale(a, t):
        if t < 0.001:
            return Y
        if t > pi - 0.001:
            return -Y
        u = point(a + 0.001, t) - point(a - 0.001, t)
        v = point(a, t + 0.001) - point(a, t - 0.001)
        return u.cross(v).normalized()

    n, etages = 48, 24
    ligne = None
    for j in range(etages + 1):
        t = pi * j / etages
        suivante = [(point(i * tau / n, t), normale(i * tau / n, t)) for i in range(n)]
        if ligne:
            for i in range(n):
                b = (i + 1) % n
                coin = [ligne[i], ligne[b], suivante[b], suivante[i]]
                if j == 1:
                    coin.pop(1)
                if j == etages:
                    coin.pop()
                m.face(
                    [p for p, normal in coin],
                    melange("37c8bc", 0.858 + 0.271 * cos(t)),
                    ÉMAIL,
                    normales=[normal for p, normal in coin],
                )
        ligne = suivante


def coupe(m):
    potier(
        m,
        [
            (0.309, 0.649),
            (0.442, 0.633),
            (0.526, 0.54),
            (0.605, 0.53),
            (0.676, 0.61),
            (0.733, 0.612),
            (0.809, 0.513),
            (0.947, 0.436),
            (1.199, 0.391),
            (1.358, 0.437),
            (1.414, 0.478),
            (1.499, 0.462),
            (1.591, 0.528),
            (1.764, 0.876),
            (1.833, 1.03),
            (1.921, 1.027),
            (1.957, 1.058),
            (1.978, 1.044),
            (1.974, 0.973),
            (1.932, 0.937),
            (1.812, 0.873),
            (1.741, 0.669),
            (1.706, 0.232),
        ],
        IVOIRE,
        n=64,
    )
    for r, h, e in [
        (0.6, 0.713, 0.029),
        (0.457, 0.917, 0.031),
        (0.411, 1.165, 0.019),
        (0.463, 1.426, 0.036),
        (0.461, 1.482, 0.017),
        (0.479, 1.534, 0.016),
        (0.996, 1.839, 0.025),
        (1.033, 1.953, 0.018),
    ]:
        cerclage(m, r, h, e, BRONZE)
    potier(m, [(1.026, 0.452), (1.184, 0.419)], BLEU, ÉMAIL)
    for r, h in [(0.452, 1.026), (0.415, 1.18)]:
        cerclage(m, r, h, 0.015, OR)
    for j in range(24):
        u, _, v = rotation(j * tau / 24)
        fleur = j % 2 == 0
        # Volutes sous le rebord et cannelures du pied.
        teinte = IVOIRE if fleur else SABLE
        petale(
            m,
            [
                u * x + Y * y
                for x, y in [
                    (0.413, 1.277),
                    (0.483, 1.512),
                    (0.557, 1.567),
                    (0.785, 1.682),
                    (0.929, 1.734),
                    (0.993, 1.804),
                    (1.03, 1.857),
                ]
            ],
            [0.004, 0.045, 0.076, 0.095, 0.086, 0.041, 0.002],
            v,
            teinte,
            GRÈS,
            0.046 * u - 0.032 * Y,
        )
        if fleur:
            arc = [
                u * r + h * Y
                for r, h in [
                    (0.445, 1.351),
                    (0.53, 1.512),
                    (0.633, 1.572),
                    (0.833, 1.647),
                    (0.968, 1.746),
                    (1.018, 1.801),
                ]
            ]
            m.courbe(arc, [0.024, 0.026, 0.031, 0.024, 0.018, 0.01], BRONZE, CUIVRE, 7)
        m.courbe(
            [u * r + Y * y for r, y in [(0.56, 0.721), (0.531, 0.81), (0.462, 0.925), (0.431, 1.04)]],
            [0.052, 0.043, 0.039, 0.037],
            teinte,
            GRÈS,
            8,
        )
        centre = u * 0.452 + Y * 1.102
        m.face([centre + Y * 0.081, centre + v * 0.051, centre - Y * 0.076, centre - v * 0.051], OR, LAITON)
        if fleur:
            m.boule(centre + u * 0.013, (0.024, 0.041, 0.024), VERT, ÉMAIL, 8, 5)
    potier(
        m,
        [
            (1.667, 0.378),
            (1.978, 0.324),
            (2.042, 0.193),
            (2.061, 0.235),
            (2.126, 0.21),
            (2.146, 0.146),
            (2.194, 0.153),
        ],
        IVOIRE,
        n=32,
    )
    cerclage(m, 0.231, 2.066, 0.022, OR)
    # Pomme de verre et ses feuilles. C'est l'emblème proposé pour le village du verger.
    for j in range(8):
        u, _, v = rotation(j * tau / 8)
        petale(
            m,
            [u * 0.123 + Y * 2.117, u * 0.223 + Y * 2.176, u * 0.196 + Y * 2.242, u * 0.147 + Y * 2.283],
            [0.022, 0.097, 0.068, 0.001],
            v,
            OR,
            LAITON,
            0.028 * u,
        )
    pomme_de_verre(m)
    m.courbe(
        [Y * 2.461, Y * 2.539, Y * 2.613 + rotation(0.1)[0] * 0.036],
        [0.025, 0.018, 0.013],
        BRONZE,
        CUIVRE,
        8,
    )
    for j in range(3):
        u, _, v = rotation(j * 2.39)
        petale(
            m,
            [Y * 2.535, Y * 2.591 + 0.065 * u, Y * 2.598 + 0.129 * u, Y * 2.568 + 0.19 * u],
            [0.004, 0.047, 0.061, 0.001],
            v,
            "5ba375",
            ÉMAIL,
            0.024 * Y,
        )
    becs(m)


def joints(m, rng):
    for j in range(61):
        a = rng.uniform(-pi, pi)
        u, _, v = rotation(a)
        r = 2.86 + 0.676 * rng.randrange(5)
        q = u * r + 0.025 * Y
        s = rng.uniform(0.41, 1.14)
        if j % 3 != 2:
            for k in range(3):
                x, _, z = rotation(a + k * 2.399)
                m.panneau(
                    q + Y * 0.047 * s + x * 0.039,
                    z * 0.173 * s,
                    Y * 0.156 * s + x * 0.053,
                    "f6f89a",
                    POMMIER if j % 2 else FLEURS_SAUVAGES,
                    0.013,
                    True,
                )
        else:
            m.boule(q, (0.083 * s, 0.017 * s, 0.073 * s), "8a9848", MOUSSE, 7, 4)
        if j < 9:
            for k in range(5):
                p = u * 2.86 + v * 0.103 * k + Y * 0.153
                m.panneau(p, v * 0.246, -Y * 0.31 + u * 0.16, "95b673", LIERRE, 0.018, True)


def bassin(profil, mat):
    x, z, r = profil["eau"]
    m = Lot("Bassin", (x, profil["sol"], z), groupe="Place")
    rng = random.Random(2551)
    m.obstacle((0, 0.396, 0), (r + 0.032, 0.8))
    # Les côtés du réservoir restent creux pour voir les tesselles à travers l'eau.
    m.fut(-Y * 0.048, Y * 0.611, r, r - 0.098, "cebfa6", BLOC, 56, False)
    m.fut(Y * 0.066, Y * 0.219, r + 0.093, r + 0.077, "c4ae8c", GRÈS, 56, False)
    m.fut(Y * 0.521, Y * 0.582, r, r + 0.018, "e3ceb5", GRÈS, 56, False)
    m.fut(Y * 0.318, Y * 0.651, 2.419, 2.458, "397576", ÉMAIL, 56, False)
    mosaique(m, rng)
    for k in range(5):
        d = r - 0.125 if not k else r + 0.105 + 0.676 * (k - 0.5)
        n = 42 if not k else round(tau * d / rng.uniform(0.754, 1.067))
        for j in range(n):
            angle = tau * (j + (k % 2) / 2) / n
            teinte = melange(
                IVOIRE if not k else ["c2aa8d", "d7c6a9", "d5c6b0", "e4d1aa"][k - 1],
                rng.uniform(0.726, 1.012),
            )
            if k == 0:
                voussoir(m, d, 0.464, angle, n, 0.578, 0.805, teinte, 0.022)
                u, _, v = rotation(angle)
                q = u * (d + 0.231) + Y * 0.687
                if j % 3 == 0:
                    m.fut(q, q + u * 0.019, 0.08, 0.063, BRONZE, LAITON, 12)
                    m.fut(q + u * 0.019, q + u * 0.028, 0.052, 0.04, BLEU, ÉMAIL, 8)
            else:
                voussoir(m, d, 0.664, angle, n, -0.017, rng.uniform(0.027, 0.043), teinte, 0.013)
    for h, e in [(0.204, 0.018), (0.548, 0.026), (0.582, 0.013)]:
        cerclage(m, 2.871 if h < 0.3 else 2.797, h, e, BRONZE, n=84)
    for j in range(64):
        u, _, v = rotation(j * tau / 64)
        q = u * 5.601 + Y * 0.035
        w = 0.075 if j % 4 else 0.164
        m.face([q - u * w, q + v * 0.045, q + u * w, q - v * 0.045], BRONZE, LAITON)
    coupe(m)
    joints(m, rng)
    m.finir(mat)
