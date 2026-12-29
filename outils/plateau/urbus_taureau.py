"""Porte au taureau du palier 002. Unités locales en mètres, face visible vers +Z.

Le texte transmis situe un relief bovin sur le battant. La fonderie, les
ornements, les couleurs et la construction du battant sont propres au projet.
"""

from math import cos, exp, pi, sin, tau

from ensembles_blender import anneau
from maillage import X, Y, Z, V, BLOC, BOIS, CUIVRE, FER, GRÈS, LAITON, ÉMAIL, melange

OR = "cf9651"
BORD = "eabe75"
BRONZE = "975730"
PATINE = "326058"
OMBRE = "33252a"
DORURE = "dda85b"


def point(c, x, y, z):
    return c + X * x + Y * y + Z * z


def rive(o, pts, largeur, ton=OR, mat=LAITON, n=7):
    o.courbe(pts, largeur, ton, mat, n=n, lisser=True)


def feuille(o, q, bout, largeur, relief, ton, mat, sens=1):
    """Fibre centrale saillante, deux rives cambrées et pointe rabattue."""
    dir_ = bout - q
    v = Z.cross(dir_).normalized() * largeur
    dernier = []
    for i, t in enumerate((0.0, 0.19, 0.47, 0.74, 0.94, 1.0)):
        a = sin(pi * t)
        p = q + dir_ * t + v * (sens * 0.37 * a) + Z * (relief * 0.49 * a)
        tr = v * (0.023 + a**0.72)
        profil = [p - tr, p + Z * (relief * a), p + tr]
        if i:
            for j in range(2):
                o.face(
                    [dernier[j], profil[j], profil[j + 1], dernier[j + 1]],
                    melange(ton, 1.076 if j else 0.78),
                    mat,
                )
        dernier = profil


# Profils verticaux de la pièce coulée. Cote, demi-largeur, saillie
# centrale, profondeur à la joue et force du chanfrein entre les yeux.
PROFILS = [
    (-1.347, 0.213, 0.38, 0.165, 0.0),
    (-1.318, 0.348, 0.50, 0.143, 0.0),
    (-1.219, 0.421, 0.566, 0.095, 0.0),
    (-1.153, 0.45, 0.605, 0.071, 0.0),
    (-1.100, 0.461, 0.576, 0.051, 0.012),
    (-1.018, 0.498, 0.607, 0.043, 0.033),
    (-0.913, 0.494, 0.594, 0.024, 0.061),
    (-0.794, 0.472, 0.526, 0.012, 0.073),
    (-0.602, 0.536, 0.446, 0.004, 0.102),
    (-0.459, 0.614, 0.412, 0.001, 0.111),
    (-0.328, 0.699, 0.437, 0.0, 0.118),
    (-0.154, 0.752, 0.438, 0.012, 0.134),
    (0.008, 0.804, 0.449, 0.026, 0.126),
    (0.136, 0.863, 0.48, 0.052, 0.111),
    (0.258, 0.828, 0.498, 0.022, 0.078),
    (0.429, 0.764, 0.459, 0.026, 0.053),
    (0.576, 0.667, 0.405, 0.034, 0.047),
    (0.699, 0.478, 0.308, 0.041, 0.037),
    (0.779, 0.273, 0.241, 0.088, 0.027),
    (0.813, 0.08, 0.184, 0.137, 0.012),
]


def contour(x, y, largeur, avant, dos, crete):
    """Chanfrein médian, relief des pommettes et creux des deux orbites."""
    a = min(1.0, abs(x) / largeur)
    z = dos + (avant - dos) * max(0.0, 1.0 - a**2.5) ** 0.585
    z += crete * (exp(-((a / 0.38) ** 2)) - 1) * (1.0 - a**5)
    z += 0.076 * exp(-(((a - 0.74) / 0.2) ** 2) - ((y + 0.376) / 0.132) ** 2)
    z -= 0.099 * exp(-(((a - 0.681) / 0.24) ** 2) - ((y + 0.104) / 0.123) ** 2)
    z -= 0.026 * exp(-(((a - 0.398) / 0.080) ** 2) - ((y + 0.34) / 0.51) ** 2)
    return z


def visage(o, c):
    # Peau d'une seule pièce avec des normales communes aux arêtes de chaque
    # rangée. Les rives, la nuque et le bas reviennent jusqu'au médaillon.
    grille = []
    n = 36
    for y, demi, av, dos, cr in PROFILS:
        ligne = []
        for j in range(n + 1):
            x = demi * sin(pi * (j / n - 0.5))
            ligne.append(point(c, x, y, contour(x, y, demi, av, dos, cr)))
        grille.append(ligne)
    normales = []
    for i, ligne in enumerate(grille):
        rang = []
        for j in range(n + 1):
            dx = ligne[min(n, j + 1)] - ligne[max(0, j - 1)]
            dy = grille[min(i + 1, len(grille) - 1)][j] - grille[max(i - 1, 0)][j]
            rang.append(dx.cross(dy).normalized())
        normales.append(rang)

    for i in range(len(grille) - 1):
        for j in range(n):
            indices = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            pts = [grille[a][b] for a, b in indices]
            ns = [normales[a][b] for a, b in indices]
            tons = [
                melange("ac6d43", 0.71 + 0.33 * sin(b * pi / n) ** 0.75 + 0.051 * sin(a * 1.12 + b * 0.21))
                for a, b in indices
            ]
            o.face(pts, BRONZE, CUIVRE, tons=tons, normales=ns)
    bord = (
        grille[0]
        + [ligne[-1] for ligne in grille[1:]]
        + grille[-1][-2::-1]
        + [ligne[0] for ligne in grille[-2:0:-1]]
    )
    for a, b in zip(bord, bord[1:] + bord[:1]):
        o.face([a, a - Z * ((a - c).z + 0.085), b - Z * ((b - c).z + 0.085), b], "674033", CUIVRE)


def museau(o, c):
    """Mufle modelé, deux narines creuses et passage de l'anneau."""

    # Profondeur interpolée sur plusieurs lèvres. La nappe se rabat dans
    # la tête aux quatre bords, sans deux billes collées sur le nez.
    def forme(u, v):
        x = 0.540 * u * (1 - 0.12 * v * v)
        y = -1.034 + 0.253 * v * (1.0 - 0.24 * u * u) + 0.056 * u * u
        d = ((abs(u) - 0.566) / 0.217) ** 2 + ((v - 0.072 - abs(u) * 0.143) / 0.417) ** 2
        creux = exp(-d * 1.74)
        z = (
            0.585
            + 0.169 * (1.0 - u * u) * (1.0 - v * v)
            + 0.039 * exp(-((d - 1.42) ** 2) * 0.866)
            - 0.163 * creux
        )
        z -= 0.215 * u**8 + 0.098 * v**8
        return point(c, x, y, z), d

    n, m = 60, 26
    grille = [[forme(2 * i / n - 1, 2 * j / m - 1) for i in range(n + 1)] for j in range(m + 1)]
    normales = []
    for j in range(m + 1):
        ligne = []
        for i in range(n + 1):
            dx = grille[j][min(i + 1, n)][0] - grille[j][max(i - 1, 0)][0]
            dy = grille[min(j + 1, m)][i][0] - grille[max(j - 1, 0)][i][0]
            ligne.append(dx.cross(dy).normalized())
        normales.append(ligne)
    for j in range(m):
        for i in range(n):
            indices = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            ps, ds = zip(*(grille[b][a] for a, b in indices))
            ns = [normales[b][a] for a, b in indices]
            tons = [
                melange(
                    "a8623f",
                    0.068 + 1.036 * (1 - exp(-d * d * 0.673)) + 0.246 * exp(-((d - 1.6) ** 2) / 0.39),
                )
                for d in ds
            ]
            # Au fond de la cavité la patine mate coupe le reflet du ciel.
            mat = FER if max(ds) < 0.88 else CUIVRE
            o.face(ps, "8c5641", mat, tons=tons, normales=ns)
    for s in (-1, 1):
        # Courte cicatrice et bord externe du cartilage.
        ligne = [
            forme(s * t, -0.742 + 0.046 * sin(t * 4))[0] + Z * 0.006
            for t in (0.0, 0.16, 0.33, 0.53, 0.68, 0.77, 0.9)
        ]
        rive(o, ligne, [0.016, 0.015, 0.013, 0.012, 0.014, 0.008, 0.001], OMBRE, FER)
        ligne = [
            forme(s * t, 0.62 + 0.091 * sin(t * 4))[0] + Z * 0.008
            for t in (0.027, 0.21, 0.33, 0.47, 0.62, 0.76, 0.9)
        ]
        rive(o, ligne, [0.006, 0.013, 0.018, 0.02, 0.018, 0.008, 0.002], "bf8453", CUIVRE)
    # Passant épais serti dans la lèvre, anneau forgé à section variable.
    p = c - Y * 1.181 + Z * 0.701
    o.fut(p - X * 0.103, p + X * 0.103, 0.094, 0.094, "9d653b", CUIVRE, 16)
    for s in (-1, 1):
        q = p + X * (s * 0.081)
        anneau(o, q, Y, Z, 0.087, 0.013, BORD, LAITON, 18)
    an = p - Y * 0.296 + Z * 0.037
    anneau(o, an, X, Y, 0.296, 0.046, "eeb655", LAITON, 48)
    for x in (-0.032, 0.0, 0.032):
        q = an - Y * 0.294 + X * x
        anneau(o, q, Y, Z, 0.046, 0.006, "9e5628", CUIVRE, 14)


def oeil(o, c, s):
    # Orbite étirée en amande, verre sombre et ligne de lumière dans l'iris.
    # Chaque paupière enveloppe le même volume que le verre.
    def p(x, y, z):
        return point(c, s * x, y, z)

    q = p(0.502, -0.100, 0.298)
    o.boule(q, (0.177, 0.081, 0.079), "37261d", FER, 16, 8, nuance=0.025)
    o.boule(q + Z * 0.057, (0.098, 0.070, 0.041), "b57728", CUIVRE, 14, 7, nuance=0.01)
    o.boule(q + Z * 0.086, (0.065, 0.047, 0.021), "1b1715", ÉMAIL, 16, 7, nuance=0.015)
    o.boule(q + Z * 0.104 + Y * 0.019 - X * 0.024, (0.011, 0.010, 0.008), "e2c58a", LAITON, 7, 4)
    for haut in (False, True):
        ps = []
        for i in range(13):
            t = i / 12
            a = sin(t * pi)
            ps.append(
                p(
                    0.32 + 0.366 * t,
                    -0.14 + 0.09 * t + (0.068 if haut else -0.061) * a,
                    0.362 - 0.091 * t + 0.076 * a,
                )
            )
        rive(o, ps, [0.011 + 0.016 * sin(i * pi / 12) for i in range(13)], "522f22", CUIVRE)
        rive(
            o,
            [v + Y * (0.033 if haut else -0.031) for v in ps],
            [0.005 + 0.016 * sin(i * pi / 12) for i in range(13)],
            "cf8a48" if haut else "ad6641",
            CUIVRE,
        )
    sourcil = [
        p(x, y, z)
        for x, y, z in [
            (0.118, -0.108, 0.408),
            (0.227, -0.042, 0.388),
            (0.397, 0.083, 0.392),
            (0.523, 0.157, 0.373),
            (0.694, 0.204, 0.299),
            (0.784, 0.142, 0.222),
            (0.831, 0.071, 0.149),
        ]
    ]
    rive(o, sourcil, [0.011, 0.056, 0.091, 0.115, 0.098, 0.061, 0.008], "9f582c", CUIVRE, 12)
    rive(
        o,
        [v + Z * h + Y * 0.027 for v, h in zip(sourcil, [0.009, 0.057, 0.086, 0.108, 0.095, 0.053, 0.0])],
        [0.004, 0.011, 0.018, 0.021, 0.014, 0.006, 0.003],
        BORD,
    )
    for j in range(3):
        q = p(0.665 - j * 0.054, -0.218 - j * 0.048, 0.31 + 0.03 * j)
        bout = p(0.311 - j * 0.05, -0.684 - j * 0.067, 0.412 + 0.033 * j)
        feuille(o, q, bout, 0.048 if j == 0 else 0.03, 0.045, "c88649", CUIVRE, -s)
    # Pli de joue, interrompu aux attaches du museau.
    rive(
        o,
        [
            p(0.698, -0.238, 0.251),
            p(0.61, -0.374, 0.317),
            p(0.50, -0.476, 0.316),
            p(0.402, -0.581, 0.331),
            p(0.32, -0.809, 0.462),
        ],
        [0.012, 0.033, 0.039, 0.025, 0.004],
        "854e2f",
        CUIVRE,
        8,
    )


def oreille(o, c, s):
    # Les conques, repliées sous les cornes, sont creusées en leur milieu.
    a = point(c, s * 0.748, 0.018, 0.062)
    pr = [
        (0.0, 0.0, 0.118, 0.043),
        (0.174, 0.011, 0.185, 0.054),
        (0.337, 0.023, 0.222, 0.056),
        (0.50, -0.042, 0.19, 0.031),
        (0.632, -0.114, 0.132, 0.029),
        (0.754, -0.208, 0.058, 0.011),
        (0.812, -0.224, 0.013, 0.004),
    ]
    dernier = []
    for i, (dx, dy, w, dz) in enumerate(pr):
        q = a + X * (dx * s) + Y * dy + Z * dz
        section = [
            q + Y * (j * w) + Z * (k * w)
            for j, k in [
                (-0.98, 0.01),
                (-0.78, 0.44),
                (-0.51, 0.19),
                (0.0, 0.04),
                (0.58, 0.27),
                (0.87, 0.64),
                (1.0, 0.51),
                (0.77, -0.54),
                (-0.75, -0.53),
            ]
        ]
        if i:
            for j in range(len(section)):
                k = (j + 1) % len(section)
                vs = [dernier[j], section[j], section[k], dernier[k]]
                o.face(
                    vs if s > 0 else vs[::-1],
                    [
                        "a25934",
                        "bf8343",
                        "78422b",
                        "663626",
                        "ac6538",
                        "dfa455",
                        "8c4732",
                        "814e33",
                        "875236",
                    ][j],
                    CUIVRE,
                )
        dernier = section
    o.face(dernier if s < 0 else dernier[::-1], BRONZE, CUIVRE)


def corne(o, c, s):
    """Cornes balayées vers le haut et l'avant, collerettes dans l'axe du profil."""

    def p(x, y, z):
        return point(c, x * s, y, z)

    controle = [
        (0.533, 0.394, 0.071, 0.248),
        (0.703, 0.457, 0.097, 0.263),
        (0.946, 0.506, 0.129, 0.229),
        (1.273, 0.602, 0.175, 0.185),
        (1.552, 0.768, 0.249, 0.14),
        (1.739, 0.984, 0.271, 0.102),
        (1.828, 1.203, 0.262, 0.064),
        (1.875, 1.403, 0.213, 0.023),
        (1.902, 1.509, 0.172, 0.003),
    ]
    profils = [V(t) for t in controle]
    axe = []
    r = []
    for k in range(len(profils) - 1):
        a, b, d, e = profils[max(0, k - 1)], profils[k], profils[k + 1], profils[min(k + 2, len(profils) - 1)]
        for i in range(5):
            t = i / 5
            v = 0.5 * (
                (2 * b)
                + (-a + d) * t
                + (2 * a - 5 * b + 4 * d - e) * t * t
                + (-a + 3 * b - 3 * d + e) * t * t * t
            )
            axe.append(p(v[0], v[1], v[2]))
            r.append(v[3])
    axe.append(p(*controle[-1][:3]))
    r.append(0.002)
    rive(o, axe, r, "f4d7a2", GRÈS, 16)
    for i in (2, 4, 7, 9, 13, 16, 20, 23, 26):
        u = (axe[i + 1] - axe[i - 1]).normalized()
        v = Z.cross(u).normalized()
        w = u.cross(v)
        metal = i < 10
        anneau(
            o,
            axe[i],
            v,
            w,
            r[i] + (0.003 if metal else -0.003),
            (0.029 if i in (2, 9) else 0.012) if metal else 0.005,
            BORD if metal else "b18b5c",
            LAITON if metal else GRÈS,
            18,
        )
    rive(o, axe[2:10], [j + 0.009 for j in r[2:10]], PATINE, ÉMAIL, 16)
    for i in range(7):
        a = i * pi / 7
        u = (axe[6] - axe[4]).normalized()
        v = Z.cross(u).normalized()
        q = axe[5] + (cos(a) * v + sin(a) * u.cross(v)) * (r[5] + 0.009)
        o.boule(q, (0.022, 0.023, 0.021), BORD, LAITON, 7, 4)


def masque(o, c):
    visage(o, c)
    museau(o, c)
    for s in (-1, 1):
        oreille(o, c, s)
        oeil(o, c, s)
        corne(o, c, s)
        for i in range(3):
            a = point(c, s * (0.064 + 0.127 * i), 0.639 - 0.042 * i, 0.339 - 0.004 * i)
            b = point(c, s * (0.086 + 0.164 * i), 0.286 + 0.047 * i, 0.48 - 0.075 * i)
            feuille(o, a, b, 0.081, 0.106, "b77341", CUIVRE, s)
        ps = [
            point(c, s * x, y, z)
            for x, y, z in [
                (0.025, 0.631, 0.364),
                (0.141, 0.465, 0.472),
                (0.199, 0.322, 0.48),
                (0.165, 0.214, 0.469),
                (0.08, 0.142, 0.482),
                (0.017, 0.068, 0.459),
            ]
        ]
        rive(o, ps, [0.005, 0.014, 0.016, 0.018, 0.015, 0.005], DORURE)
    # Une petite pierre sertie en losange réunit les deux arcades.
    losange(o, point(c, 0.0, 0.321, 0.50), 0.100, 0.158)


def losange(o, q, w, h):
    cadre = [q + X * w, q + Y * h, q - X * w, q - Y * h]
    for i in range(4):
        t = cadre[i - 1]
        u = cadre[i]
        o.face([q + Z * 0.054, t, u], ["397d75", "549881", "1f514e", "367166"][i], ÉMAIL)
        o.fut(t, u, 0.012, 0.012, BORD, LAITON, 6)


def blason(o, p):
    # La plaque est fixée sur un unique battant. La rainure centrale,
    # interrompue sous le bronze, n’est pas une ligne d’ouverture.
    a = p + Y * 2.995 + Z * 0.376
    r = 1.465
    o.fut(a - Z * 0.143, a - Z * 0.023, r, r, "322528", FER, 48)
    o.fut(a - Z * 0.086, a, r - 0.047, r - 0.047, "244644", ÉMAIL, 48)
    for rayon, ep, ton in [(r, 0.034, OR), (1.372, 0.013, BORD), (1.203, 0.017, OR), (1.158, 0.006, BORD)]:
        anneau(o, a, X, Y, rayon, ep, ton, LAITON, 60)
    for k in range(48):
        angle = tau * k / 48
        u = X * cos(angle) + Y * sin(angle)
        v = Y * cos(angle) - X * sin(angle)
        q = a + u * 1.287 + Z * 0.003
        if k % 4 == 0:
            o.boule(q, (0.032, 0.032, 0.018), BORD, LAITON, 8, 4)
        else:
            o.face([q - u * 0.065, q - v * 0.032, q + u * 0.065, q + v * 0.032], "b48752", LAITON)
        if k % 2 == 1:
            feuille(o, a + u * 0.838 + Z * 0.002, a + u * 1.137 + Z * 0.003, 0.073, 0.026, "4e8977", ÉMAIL)
    masque(o, a + Z * 0.054)


def rosace(o, p):
    """Imposte ajourée sur fond de tôle émaillée et voussoirs en éventail."""
    q = p + Y * 4.871
    o.bloc(q - Y * 0.033 + Z * 0.129, (4.65, 0.22, 0.38), "4c3830", FER)
    for i in range(32):
        a, b = pi * i / 32, pi * (i + 1) / 32
        u, v = X * cos(a) + Y * sin(a), X * cos(b) + Y * sin(b)
        o.face([q + Z * 0.138, q + u * 2.345 + Z * 0.138, q + v * 2.345 + Z * 0.138], "1c4442", ÉMAIL)
    for i in range(17):
        angle = i * pi / 16
        u = X * cos(angle) + Y * sin(angle)
        d = Z.cross(u)
        a = q + Z * 0.182 + u * 0.58
        b = q + Z * 0.165 + u * 2.22
        o.fut(a, b, 0.055, 0.039, "885735", CUIVRE, 8)
        if i not in (0, 16):
            for v in (1, -1):
                feuille(
                    o,
                    a + u * 0.232 + Z * 0.023,
                    b - d * v * 0.064 - u * 0.19 + Z * 0.018,
                    0.135,
                    0.034,
                    "bb954f" if i % 2 else "609688",
                    LAITON if i % 2 else ÉMAIL,
                    v,
                )
    for ray, ep, ton in [
        (0.49, 0.049, OR),
        (0.625, 0.068, BORD),
        (1.961, 0.033, OR),
        (2.142, 0.022, BORD),
        (2.225, 0.059, OR),
    ]:
        anneau(o, q + Z * 0.197, X, Y, ray, ep, ton, LAITON, 40, 0.0, pi)
    for i in range(25):
        a, b = (i + 0.020) * pi / 25, (i + 0.98) * pi / 25
        u, v = X * cos(a) + Y * sin(a), X * cos(b) + Y * sin(b)
        y = 2.98 + (0.181 if i == 12 else 0)
        f = 0.518 + (0.105 if i == 12 else 0.034 * cos(i * 2.41))
        devant = [q + Z * f + u * 2.29, q + Z * f + u * y, q + Z * f + v * y, q + Z * f + v * 2.29]
        fond = [v - Z * (f + 0.58) for v in devant]
        o.face(devant, melange("c9ac85", 0.94 + 0.117 * sin(i * 7.7)), GRÈS)
        for j in range(4):
            o.face([devant[j - 1], fond[j - 1], fond[j], devant[j]], "9b7c58", BLOC)
        direction = (u + v).normalized()
        t = q + direction * 2.62 + Z * (f + 0.009)
        if i == 12:
            losange(o, t, 0.136, 0.293)
        elif i % 2 == 0:
            o.fut(t - Z * 0.012, t + Z * 0.037, 0.075, 0.059, OR, CUIVRE, 8)
    for r in [2.302, 2.911]:
        anneau(o, q + Z * 0.545, X, Y, r, 0.043, "d8b27f", GRÈS, 54, 0.0, pi)


def vantail(o, p):
    # Le veinage du chêne court dans le sens des planches. La planche du
    # centre est entière, la barre sous le masque traverse tout le vantail.
    o.bloc(p + Y * 2.427, (4.67, 4.858, 0.29), "322627", FER)
    for j in range(-8, 9):
        a = point(p, j * 0.26, 2.411, 0.202)
        o.taille_douce(
            a, (0.257, 4.811, 0.152), melange("703620", 0.965 + 0.095 * cos(j * 2.481)), BOIS, coupe=0.012
        )
    for j, (h, ep) in enumerate(((0.168, 0.233), (0.974, 0.154), (4.663, 0.202))):
        q = p + Y * h + Z * 0.319
        o.taille_douce(q, (4.507, ep, 0.095), "725043", FER, k=0, coupe=0.019)
        for s in (-1, 1):
            o.taille_douce(
                q + Z * 0.049 + Y * (s * (ep / 2 - 0.022)),
                (4.427, 0.024, 0.024),
                OR,
                LAITON,
                k=0,
                coupe=0.005,
            )
        for i in range(13):
            r = q + X * ((i - 6) * 0.342) + Z * 0.047
            o.fut(r, r + Z * 0.033, 0.057, 0.046, "965525", CUIVRE, 8)
            o.fut(r + Z * 0.031, r + Z * 0.053, 0.036, 0.027, BORD, LAITON, 7)
    for s in (-1, 1):
        a = point(p, s * 2.193, 2.466, 0.296)
        o.taille_douce(a, (0.182, 4.854, 0.123), "874726", CUIVRE, coupe=0.023)
        o.fut(
            a + X * (s * 0.064) - Y * 2.426 + Z * 0.063,
            a + X * (s * 0.064) + Y * 2.427 + Z * 0.063,
            0.017,
            0.017,
            BORD,
            LAITON,
            7,
        )
        for i in range(10):
            q = point(p, s * 2.184, 0.407 + 0.435 * i, 0.365)
            o.fut(q, q + Z * 0.031, 0.042, 0.034, OR, LAITON, 8)
        for h in (1.42, 3.124, 4.157):
            # Les attaches sur les montants se terminent en volute.
            q = point(p, s * 2.181, h, 0.343)
            for sign in (-1, 1):
                pts = [
                    q - X * (s * x) + Y * (sign * y)
                    for x, y in [
                        (0.0, 0.0),
                        (0.163, 0.0),
                        (0.35, 0.069),
                        (0.402, 0.148),
                        (0.381, 0.202),
                        (0.303, 0.222),
                        (0.277, 0.175),
                        (0.313, 0.147),
                    ]
                ]
                rive(o, pts, [0.042, 0.042, 0.028, 0.021, 0.022, 0.021, 0.019, 0.012], "aa6c37", CUIVRE)
                q2 = q + Y * (sign * 0.135) - X * (s * 0.127)
                o.fut(q2 - Z * 0.07, q2 + Z * 0.04, 0.043, 0.028, DORURE, LAITON, 7)
            o.fut(q - Y * 0.222, q + Y * 0.222, 0.092, 0.092, "825038", CUIVRE, 10)
            for y in (-0.194, 0.194):
                anneau(o, q + Y * y, X, Z, 0.093, 0.017, BORD, LAITON, 14)
    blason(o, p)
    rosace(o, p)


def pilier(o, p, s):
    t = p + X * (s * 3.149) - Z * 0.38
    # Au-dessus du premier giron, les deux fûts prennent appui sur
    # une console ancrée à la falaise, en retrait du garde-corps.
    for y, w, d, h, ton in [
        (-1.68, 1.061, 1.044, 0.836, "8b7861"),
        (-1.09, 1.225, 1.358, 0.363, "927957"),
        (-0.716, 1.395, 1.581, 0.402, "967551"),
        (-0.432, 1.548, 1.77, 0.223, "c7a773"),
        (-0.119, 1.613, 1.84, 0.439, "8c735a"),
        (0.168, 1.685, 1.886, 0.151, "d4b68e"),
        (0.433, 1.471, 1.72, 0.39, "a88465"),
        (0.731, 1.512, 1.79, 0.215, "cbae80"),
    ]:
        o.taille_douce(t + Y * y, (w, h, d), ton, GRÈS, coupe=0.073)
    for i in range(7):
        o.taille_douce(
            t + Y * (1.145 + 0.614 * i),
            (1.312, 0.607, 1.107),
            melange("9e805e", 0.94 + 0.09 * sin(i * 3.83)),
            BLOC,
            coupe=0.062,
        )
    for y, ep, w, ton in [
        (4.7, 0.231, 1.47, "d2b07f"),
        (4.892, 0.149, 1.676, "a26d37"),
        (5.091, 0.284, 1.773, "d6b788"),
    ]:
        o.taille_douce(t + Y * y, (w, ep, 1.823), ton, GRÈS, coupe=0.076)
    for dx in (-0.37, 0.37):
        a = t + X * dx + Z * 0.714
        o.fut(a + Y * 0.886, a + Y * 4.565, 0.119, 0.101, "986034", CUIVRE, 14)
        for i in range(5):
            n = X * cos(i * pi / 4) + Z * sin(i * pi / 4)
            o.fut(a + Y * 1.155 + n * 0.115, a + Y * 4.206 + n * 0.102, 0.009, 0.009, BORD, LAITON, 5)
        for y in (0.89, 4.57):
            u = Y if y < 2.0 else -Y
            b = a + Y * y
            o.fut(b - u * 0.062, b + u * 0.132, 0.207, 0.158, "734934", CUIVRE, 12)
            o.fut(b + u * 0.126, b + u * 0.269, 0.153, 0.119, PATINE, ÉMAIL, 12)
            for h, r in ((0.034, 0.201), (0.108, 0.177), (0.19, 0.149), (0.255, 0.131)):
                anneau(o, b + u * h, X, Z, r, 0.019, BORD, LAITON, 16)
    for i in range(5):
        a = t + Z * 0.576 + Y * (1.319 + 0.666 * i)
        losange(o, a, 0.132, 0.231)
    for h in (0.399, 4.66):
        a = t + Y * h + Z * 0.921
        o.fut(a - Z * 0.11, a + Z * 0.013, 0.117, 0.103, "9d5a30", CUIVRE, 12)
        o.fut(a + Z * 0.008, a + Z * 0.048, 0.065, 0.052, DORURE, LAITON, 8)


def installer(g, p):
    o = g.lot("Porte", "Falaise")
    pied = p - X * 1.93 - Z * 2.39
    # La collision utilise la pierre, le vantail et le relief effectivement exportés.
    o.bloc(pied - Z * 2 + Y * 3.47, (10.6, 8.7, 3.8), "837157", BLOC)
    for s in (-1, 1):
        pilier(o, pied, s)
    vantail(o, pied)
    for y, ep, d, ton in ((7.836, 0.251, 1.616, "b9a17c"), (8.037, 0.167, 1.994, "d6c69d")):
        o.taille_douce(pied + Y * y - Z * 0.333, (9.096, ep, d), ton, GRÈS, k=0, coupe=0.063)
    # Torche de teinte chaude réfléchie par le métal du seuil.
    g.plan["lumieres"].append([pied.x, 35.9, -402.78, "ffd5a1", 6.4, 0.61, 0.0])
