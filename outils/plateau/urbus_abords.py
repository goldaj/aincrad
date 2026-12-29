"""À deux pas d'Urbus. Les constructions champêtres sont des choix de décor.

Les trois directions du poteau, le sens des clôtures et les pentes viennent
des pistes du plan. Toutes les cotes sont locales, en mètres, Y vers le haut.
"""

from math import atan2, cos, sin, tau, pi, hypot
from random import Random

from ensembles_blender import anneau, radial
from urbus_plan import contient
from maillage import (
    X,
    Y,
    Z,
    BLOC,
    BOIS,
    CUIVRE,
    FER,
    GRÈS,
    LAITON,
    LAMPE,
    LIMBE,
    PETALE,
    PLEIN,
    ÉMAIL,
    melange,
    rotation,
)
import urbus_lisiere as lisiere


POTEAU = (3.86, 326.15)
SOURCE = (-5.53, 327.55)
SECHOIR = (41.56, 334.69)
LAIT = "f9d189"
VERT = "29736d"
BRONZE = "a26039"
PATINE = "396559"


def reserve(x, z, graine):
    """Éviter une seconde souche dans la maçonnerie, les talus et les clôtures."""
    if not lisiere.bosquet(x, z, graine):
        return True
    if x < -205 and -55 < z < 147:
        return any(hypot(x - a, z - b) < rayon for a, b, rayon in lisiere.ROCHERS + lisiere.ARBRES)
    if -55 < x < 146 and 228 < z < 430:
        if hypot(x - SECHOIR[0], z - SECHOIR[1]) < 4.9:
            return True
        if hypot(x - SOURCE[0], z - SOURCE[1]) < 12 or hypot(x - POTEAU[0], z - POTEAU[1]) < 6:
            return True
        if any(hypot(x - a, z - b) < r for a, b, r in lisiere.ARBRES):
            return True
        return any(
            min(ax, bx) - 2 < x < max(ax, bx) + 2 and min(az, bz) - 2 < z < max(az, bz) + 2
            for (ax, az), (bx, bz), *_ in CLOTURES
        )
    return False


def fleche(o, p, a, variante):
    """Deux joues gravées, pour reconnaître le même motif en revenant."""
    u, _, n = rotation(a)
    bord = [
        (-0.27, -0.093),
        (-0.21, -0.162),
        (1.05, -0.162),
        (1.27, 0),
        (1.05, 0.162),
        (-0.21, 0.162),
        (-0.27, 0.093),
    ]
    for k, (x, y) in enumerate(bord):
        xx, yy = bord[k - 1]
        q, b = p + u * x + Y * y, p + u * xx + Y * yy
        o.face([q - n * 0.064, b - n * 0.064, b + n * 0.064, q + n * 0.064], "b5824a", BOIS)
    for s in (-1, 1):
        m = p + n * (s * 0.064)
        o.face([m + u * x + Y * y for x, y in bord[::s]], "6d4126", BOIS)
        m += n * (s * 0.004)
        o.face(
            [m + u * (0.04 + 0.9 * x) + Y * (y * 0.81) for x, y in bord[::s]],
            ["24736b", "923f2e", "3c5e87"][variante],
            ÉMAIL,
        )
        m += n * (s * 0.009)
        for k in (-1, 1):
            o.fut(
                m - u * 0.102 + Y * k * 0.062,
                m - u * 0.102 + Y * k * 0.062 + n * s * 0.019,
                0.026,
                0.017,
                LAIT,
                LAITON,
                7,
            )
            o.poutre(m + u * 0.88 + Y * k * 0.086, m + u * 1.022, 0.025, LAIT, LAITON)
        # Arche à sept pétales, brèche entre les mesas et petit marteau.
        t = m + u * 0.442
        if variante == 0:
            anneau(o, t - Y * 0.06, u, Y, 0.105, 0.017, LAIT, LAITON, 12, 0, pi)
            for k in (-1, 1):
                o.poutre(t + u * 0.105 * k - Y * 0.06, t + u * 0.105 * k - Y * 0.091, 0.033, LAIT, LAITON)
            for k in range(7):
                b = t - Y * 0.063 + (u * cos(k * pi / 6) + Y * sin(k * pi / 6)) * 0.155
                o.boule(b, (0.016, 0.016, 0.016), LAIT, LAITON, 5, 3)
        elif variante == 1:
            for k in (-1, 1):
                for b, c in [
                    ((0.203, -0.078), (0.145, 0.065)),
                    ((0.145, 0.065), (0.049, 0.065)),
                    ((0.049, 0.065), (0.023, -0.082)),
                ]:
                    o.poutre(t + u * k * b[0] + Y * b[1], t + u * k * c[0] + Y * c[1], 0.023, LAIT, LAITON)
        else:
            o.poutre(t - u * 0.102 - Y * 0.092, t + u * 0.056 + Y * 0.078, 0.033, LAIT, LAITON)
            o.poutre(t - u * 0.034 + Y * 0.108, t + u * 0.127 - Y * 0.026, 0.057, LAIT, LAITON)
        for k in (0.175, 0.708):
            o.boule(m + u * k, (0.037, 0.023, 0.037), "f9da8d", LAITON, 5, 3)


def eclairer(g, o, p):
    """Un fanal fixe sous un chapeau en cuivre ajouré."""
    o.fut(p - Y * 0.29, p - Y * 0.222, 0.126, 0.238, BRONZE, CUIVRE, 8)
    o.fut(p - Y * 0.23, p + Y * 0.164, 0.144, 0.184, "ffcc76", LAMPE, 8)
    for i in range(8):
        u = radial(tau * (i + 0.5) / 8)
        o.poutre(p - Y * 0.241 + u * 0.16, p + Y * 0.172 + u * 0.204, 0.024, "374445", FER)
        o.poutre(
            p + Y * 0.111 + u * 0.2,
            p + Y * 0.026 + radial(tau * (i + 1.5) / 8) * 0.194,
            0.012,
            BRONZE,
            CUIVRE,
        )
    for a, r in ((-0.205, 0.167), (0.142, 0.219), (0.178, 0.273)):
        anneau(o, p + Y * a, X, Z, r, 0.023, "ce8b41", LAITON, 12)
    o.fut(p + Y * 0.181, p + Y * 0.31, 0.302, 0.117, PATINE, ÉMAIL, 8, nuance=0.14)
    o.fut(p + Y * 0.31, p + Y * 0.402, 0.117, 0.035, BRONZE, CUIVRE, 8)
    o.boule(p + Y * 0.408, (0.058, 0.083, 0.058), LAIT, LAITON, 8, 4)
    g.plan["lumieres"].append([*p, "ffc480", 5.5, 1.52, 0.0])


def carrefour(g):
    o = g.lot("Poteau_patures", "Patures")
    p = g.sol(*POTEAU)
    for h, haut, r, R, col, m in (
        (-0.19, 0.28, 0.531, 0.39, "988265", BLOC),
        (0.28, 0.44, 0.397, 0.287, "e3c194", GRÈS),
        (0.4, 3.221, 0.158, 0.113, "92522c", BOIS),
        (3.10, 3.23, 0.193, 0.151, VERT, ÉMAIL),
    ):
        o.fut(p + Y * h, p + Y * haut, r, R, col, m, 9, nuance=0.14)
    for h, r in ((0.445, 0.164), (0.574, 0.161), (1.79, 0.141), (3.048, 0.135), (3.203, 0.163)):
        anneau(o, p + Y * h, X, Z, r, 0.026, BRONZE if h < 1.0 else LAIT, CUIVRE, 12)
    for i, (_, _, u, v) in enumerate(g.carte.rayons):
        fleche(o, p + Y * (2.851 - i * 0.408), atan2(v, u) + (pi if not i else 0.0), i)
    eclairer(g, o, p + Y * 3.48)
    g.appuis.fut(p - Y * 0.2, p + Y * 0.434, 0.51, 0.288, "ffffff", n=8)
    g.appuis.fut(p + Y * 0.4, p + Y * 3.64, 0.169, 0.149, "ffffff", n=8)


def profil(o, p, u, v, coupes, n=20):
    """Vasque ovale taillée d'un seul bloc, y compris la face interne."""
    bas = None
    for h, rayon, ton, mat in coupes:
        haut = [
            p + Y * h + u * (cos(i * tau / n) * rayon * 0.748) + v * (sin(i * tau / n) * rayon * 1.583)
            for i in range(n)
        ]
        if bas:
            for i in range(n):
                o.face(
                    [bas[i], bas[i - 1], haut[i - 1], haut[i]], melange(ton, 1 + 0.07 * sin(62.1 * i)), mat
                )
        bas = haut


def abreuvoir(g):
    """Vasque et borne à rosette avec bec de cuivre. Les filets utilisent leur propre UV."""
    o = g.lot("Abreuvoir", "Patures")
    eau = g.lot("EauAbreuvoir", "Patures")
    angle = 0.451
    u, _, v = rotation(angle)
    p = g.sol(*SOURCE)
    profil(
        o,
        p,
        u,
        v,
        [
            (-0.17, 1.05, "998569", BLOC),
            (0.086, 1.05, "978069", BLOC),
            (0.157, 0.973, "c9b18a", GRÈS),
            (0.209, 0.928, "776554", BLOC),
            (0.526, 0.975, "c7a781", GRÈS),
            (0.572, 1.02, "83684f", BLOC),
            (0.608, 1.033, "548580", ÉMAIL),
            (0.646, 1.064, "b78756", CUIVRE),
            (0.707, 1.04, "dbc092", GRÈS),
            (0.742, 1.008, "f2d9a8", GRÈS),
            (0.742, 0.88, "ead2ac", GRÈS),
            (0.692, 0.839, "c7a481", GRÈS),
            (0.211, 0.77, "786650", BLOC),
            (0.205, 0.01, "5e6042", BLOC),
        ],
        32,
    )
    for h, r in ((0.191, 0.936), (0.596, 1.03)):
        anneau(o, p + Y * h, u, v, r * 0.748, 0.018, BRONZE, CUIVRE, 48, rayon_v=r * 1.583)
    for i in range(16):
        t = tau * i / 16
        b = p + Y * 0.368 + u * (0.732 * cos(t)) + v * (1.555 * sin(t))
        a = (-u * 0.748 * sin(t) + v * 1.583 * cos(t)).normalized()
        m = Y.cross(a)
        o.bloc(b, (0.161, 0.161, 0.046), BRONZE, CUIVRE, ((a + Y).normalized(), (a - Y).normalized(), m))
        o.bloc(
            b + m * 0.024, (0.122, 0.122, 0.041), VERT, ÉMAIL, ((a + Y).normalized(), (a - Y).normalized(), m)
        )
        o.boule(b + m * 0.051, (0.025, 0.025, 0.025), LAIT, LAITON, 7, 3)
    g.appuis.fut(p - Y * 0.151, p + Y * 0.732, 0.69, 0.78, "ffffff", n=12)
    # Inclure dans l'appui les deux extrémités, en laissant arrondis les bouts.
    for s in (-1, 1):
        b = p + v * s * 0.82
        g.appuis.fut(b - Y * 0.16, b + Y * 0.735, 0.655, 0.661, "ffffff", n=12)
    g.corps(p + Y * 0.28, (1.28, 0.884, 1.77), angle)

    q = p + v * 1.585
    for h, w, d, H, ton in [
        (0.15, 1.21, 0.776, 0.554, "93826a"),
        (1.02, 0.755, 0.468, 1.382, "c4a478"),
        (1.695, 0.961, 0.68, 0.155, "ebc990"),
        (1.834, 0.802, 0.521, 0.15, VERT),
    ]:
        o.taille_douce(q + Y * h, (w, H, d), ton, GRÈS if ton != VERT else ÉMAIL, (u, Y, v), 1, 0.081)
    g.corps(q + Y * 0.94, (0.798, 1.89, 0.542), angle)
    o.fut(q + Y * 1.901, q + Y * 2.091, 0.378, 0.251, "bb7d44", CUIVRE, 8)
    o.boule(q + Y * 2.161, (0.17, 0.23, 0.17), "70bbb1", ÉMAIL, 10, 6)
    for s in (-1, 1):
        b = q + v * s * 0.239 + Y * 1.224
        o.fut(b - v * s * 0.049, b + v * s * 0.037, 0.331, 0.289, "30655b", ÉMAIL, 14)
        anneau(o, b + v * s * 0.045, u, Y, 0.286, 0.024, "f0ac51", LAITON, 22)
        for i in range(7):
            a = u * cos(i * tau / 7) + Y * sin(i * tau / 7)
            c = b + v * s * 0.055
            o.fut(c + a * 0.102, c + a * 0.246, 0.054, 0.008, LAIT, LAITON, 6)
        o.fut(b + v * s * 0.031, b + v * s * 0.123, 0.124, 0.105, "dfb875", CUIVRE, 12)
    bec = q + Y * 1.224 - v * 0.307
    points = [bec - v * 0.28 * k / 4 for k in range(4)]
    points += [
        bec - v * (0.28 + 0.138 * sin(i * pi / 10)) - Y * (0.138 * (1 - cos(i * pi / 10))) for i in range(6)
    ]
    o.courbe(points, 0.075, BRONZE, CUIVRE, 12, lisser=True)
    b = points[-1]
    o.fut(b + Y * 0.057, b - Y * 0.048, 0.085, 0.109, "c18547", LAITON, 12)
    o.fut(b - Y * 0.04, b - Y * 0.051, 0.082, 0.08, "413225", FER, 12)
    for k in (0, 2, 4):
        anneau(o, points[k], u, Y, 0.077, 0.014, LAIT, LAITON, 12)

    surface = p + Y * 0.634
    impact = b - Y * (b.y - surface.y)
    contour = [surface + u * (0.626 * cos(i * tau / 32)) + v * (1.339 * sin(i * tau / 32)) for i in range(32)]
    for i in range(32):
        triangle = [impact, contour[i], contour[i - 1]]
        eau.face(triangle, "66c3b9", PLEIN, uv=[((a - impact).dot(u), (a - impact).dot(v)) for a in triangle])
    bas = None
    for j in range(9):
        haut = impact + Y * ((b.y - impact.y - 0.045) * j / 8)
        e = 0.034 + 0.015 * (j / 8) ** 2 + 0.018 * max(0.0, 1 - j)
        cercle = [haut + radial(tau * i / 9) * e for i in range(9)]
        if bas:
            for i in range(9):
                eau.face(
                    [bas[i], bas[i - 1], cercle[i - 1], cercle[i]],
                    "b0e8e4",
                    ÉMAIL,
                    uv=[
                        (i / 9, (j - 1) / 8),
                        ((i - 1) / 9, (j - 1) / 8),
                        ((i - 1) / 9, j / 8),
                        (i / 9, j / 8),
                    ],
                )
        bas = cercle
    return p


# De courtes sections interrompues. On peut en faire le tour et rejoindre
# la prairie latéralement. Les ouvertures sont ménagées face aux chemins.
CLOTURES = [
    ((-8, 238), (-11, 255), 6),
    ((-11, 255), (-23, 260), 4),
    ((7.5, 274), (11.5, 290), 5),
    ((11.5, 290), (32, 298), 7),
    ((-9, 307), (-12, 321), 5),
    ((-12, 321), (-28, 318), 5),
    ((12, 324), (34, 327), 7),
    ((47, 334), (75, 342), 9),
    ((69, 358), (81, 365), 4),
    ((81, 365), (84, 376), 4),
    ((-15, 345), (-24, 365), 7),
    ((-27, 373), (-35, 392), 7),
    ((0.5, 353), (-6, 370), 6),
    ((-6, 370), (5, 382), 5),
]


def clotures(g):
    r = Random(7029)
    o = g.lot("Lisses_clairiere", "Patures")
    poteaux = set()
    for (x, z), (b, c), nb in CLOTURES:
        a = atan2(c - z, b - x)
        u, _, n = rotation(a)
        avant = None
        for k in range(nb + 1):
            t = k / nb
            q = g.sol(x + (b - x) * t, z + (c - z) * t)
            if (q.x, q.z) not in poteaux:
                poteaux.add((q.x, q.z))
                h = r.uniform(0.97, 1.29)
                p = q + Y * h + u * r.uniform(-0.046, 0.046)
                o.fut(
                    q - Y * 0.27,
                    p,
                    0.115,
                    0.086,
                    r.choice(["936745", "845635", "734527"]),
                    BOIS,
                    7,
                    nuance=0.104,
                )
                o.fut(p, p + Y * 0.102, 0.086, 0.029, "c49459", BOIS, 7)
                if k == 0 or k == nb:
                    anneau(o, p - Y * 0.086, X, Z, 0.089, 0.015, "574539", FER, 8)
                for s in (0.362, 0.777):
                    o.fut(q + Y * s + n * 0.146, q + Y * s + n * 0.176, 0.026, 0.021, "52402d", FER, 6)
            if avant is not None:
                for s in (0.367, 0.78):
                    d = q - avant
                    o.poutre(
                        avant + Y * s + n * 0.112 - u * 0.068,
                        q + Y * s + n * 0.112 + u * 0.068,
                        0.147,
                        r.choice(["946338", "a67b4e", "966d46", "836142"]),
                        BOIS,
                        0.087,
                    )
                if k in (1, nb) and nb > 4:
                    o.poutre(avant + Y * 0.287 - n * 0.103, q + Y * 0.871 - n * 0.103, 0.114, "865729", BOIS)
                g.corps(q.lerp(avant, 0.5) + Y * 0.407, (hypot(d.x, d.z) + 0.037, 1.063, 0.237), a)
            avant = q


def borne(g, cle):
    """Petit échalier en bout d'étude. Il reste visible au-delà de la dernière cote de marche."""
    # Toujours le premier échantillon après le dernier pas testé.
    indice = len(g.carte.pistes[cle])
    o = g.lot("Echalier_" + cle, "Limites")
    x, z, _ = g.carte.sillons[cle][indice]
    ax, az, _ = g.carte.sillons[cle][indice - 1]
    a = atan2(z - az, x - ax)
    u, _, n = rotation(a)
    p = g.sol(x, z)
    g.plan["abords"]["barrieres"].append([x, z, a, g.carte.largeurs[cle] + 1.12])
    demi = g.carte.largeurs[cle] * 0.5 + 0.56
    for s in (-1, 1):
        if not contient(x + n.x * demi * s, z + n.z * demi * s):
            raise ValueError(f"Échalier hors de la zone de marche · {cle} au point {indice}")
        q = p + n * demi * s
        o.fut(q - Y * 0.26, q + Y * 0.341, 0.294, 0.209, "be9e72", GRÈS, 8)
        o.fut(q + Y * 0.23, q + Y * 1.257, 0.138, 0.117, "8b5337", BOIS, 8)
        o.fut(q + Y * 1.257, q + Y * 1.476, 0.171, 0.025, VERT, ÉMAIL, 8)
        for h in (0.38, 0.956, 1.219):
            anneau(o, q + Y * h, X, Z, 0.147, 0.019, "bc8544", LAITON, 10)
        o.poutre(q + Y * 0.289, p + Y * 0.874, 0.11, "98653d", BOIS)
    for h in (0.32, 0.908):
        o.bloc(p + Y * h, (0.156, 0.136, 2 * demi), "a47342", BOIS, (u, Y, n))
    for j in (-1, 0, 1):
        q = p + n * j * demi * 0.571 + Y * 0.892
        o.bloc(q, (0.189, 0.237, 0.301), VERT, ÉMAIL, (u, Y, n))
        o.bloc(q - u * 0.101, (0.039, 0.042, 0.237), LAIT, LAITON, (u, Y, n))
    g.corps(p + Y * 0.53, (0.251, 1.267, 2 * demi + 0.184), a)


def seau(g, p):
    """Douelles, frettes décalées, anses mobiles et poignée polie."""
    o = g.lot("Seau_sources", "Patures")
    u, _, v = rotation(-0.22)
    for k in range(13):
        a, b = [u * cos(tau * (k + i) / 13) + v * sin(tau * (k + i) / 13) for i in (0.015, 0.99)]
        base = p - Y * 0.031
        haut = p + Y * (0.37 + 0.005 * cos(6.7 * k))
        ton = melange("a57142", 1 + 0.149 * sin(11 * k))
        o.face([base + a * 0.196, haut + a * 0.235, haut + b * 0.235, base + b * 0.196], ton, BOIS)
        o.face([base + b * 0.17, haut + b * 0.207, haut + a * 0.207, base + a * 0.17], "5c3a26", BOIS)
        o.face([haut + b * 0.235, haut + a * 0.235, haut + a * 0.207, haut + b * 0.207], "d09250", BOIS)
        o.face([haut + a * 0.235, base + a * 0.196, base + a * 0.17, haut + a * 0.207], ton, BOIS)
    o.fut(p - Y * 0.01, p + Y * 0.032, 0.182, 0.176, "473624", BOIS, 13)
    for h, r in ((0.058, 0.205), (0.281, 0.23)):
        o.fut(p + Y * (h - 0.026), p + Y * (h + 0.021), r, r + 0.006, "45433c", FER, 13, False)
        for k in range(7):
            o.boule(p + Y * h + radial(k * tau / 7) * r, (0.012, 0.013, 0.012), "d3a561", LAITON, 6, 3)
    b = p + Y * 0.284
    anneau(o, b, u, Y * 0.89 + v * 0.45, 0.246, 0.012, "554944", FER, 17, 0, pi)
    for k in (-1, 1):
        o.fut(b + u * 0.215 * k, b + u * 0.265 * k, 0.038, 0.027, BRONZE, CUIVRE, 8)
    q = b + Y * 0.213 + v * 0.11
    o.fut(q - u * 0.086, q + u * 0.086, 0.027, 0.027, "925530", BOIS, 8)


def dalle(g, o, q, taille, a, r):
    """Pierres d'approche presque affleurantes. L'épaisseur reste sous la semelle."""
    u, _, v = rotation(a)
    p = g.sol(q.x, q.z, -0.016)
    o.taille_douce(
        p,
        (taille, 0.089, taille * r.uniform(0.491, 0.782)),
        r.choice(["af9973", "c3ab84", "d0b38b", "aa8e6e"]),
        GRÈS,
        (u, Y, v),
        1,
        taille * r.uniform(0.147, 0.32),
    )


def fourrage(g):
    """Quatre brassées sur une seule traverse. Pieds posés de part et d'autre du faîte."""
    o = g.lot("Sechoir", "Patures")
    r = Random(39627)
    a = 0.233
    u, _, v = rotation(a)
    p = g.sol(*SECHOIR)
    faitage = p + Y * 1.624
    o.fut(faitage - u * 2.36, faitage + u * 2.36, 0.096, 0.082, "a57043", BOIS, 9)
    for s in (-1, 1):
        m = p + s * u * 1.929
        for c in (-1, 1):
            pied = m + v * c * 0.754 + u * c * 0.074
            bas = g.sol(pied.x, pied.z, -0.141)
            haut = m + Y * 1.973 - v * c * 0.151 + u * c * 0.074
            o.fut(bas, haut, 0.089, 0.073, "895b37", BOIS, 8, nuance=0.14)
            o.fut(haut, haut + Y * 0.013, 0.072, 0.062, "dabe8a", BOIS, 8)
            q = bas.lerp(haut, 0.294)
            o.fut(q - u * 0.123, q + u * 0.124, 0.021, 0.022, "41362e", FER, 6)
            g.appuis.fut(bas, haut, 0.095, 0.073, "ffffff", n=6)
        o.poutre(m + Y * 0.482 + v * 0.621, m + Y * 0.482 - v * 0.621, 0.087, "a97745", BOIS)
        for k in range(5):
            anneau(o, m + Y * (1.538 + 0.031 * k), u, v, 0.181, 0.019, LAIT, BOIS, 11, rayon_v=0.137)
    for cote in (-1, 1):
        q = p + Y * 0.671 + v * cote * 0.494
        o.fut(q - u * 2.097, q + u * 2.097, 0.058, 0.061, "945c41", BOIS, 7)
    for k in range(4):
        b = faitage + u * ((k - 1.5) * 0.844)
        largeur = r.uniform(0.329, 0.432)
        ton = ["c39848", "d7b86f", "be8c45", "d4b14e"][k]
        for cote in (-1, 1):
            n = v * cote
            # Couronne repliée sur le rondin. La brassée s'évase sous la ligature.
            ligne = [
                b + Y * r.uniform(0.19, 0.274) - n * 0.09,
                b + Y * 0.198 + n * 0.224,
                b + n * 0.353,
                b + n * 0.456 - Y * r.uniform(0.19, 0.41),
                b + n * 0.611 - Y * 0.708,
                b + n * 0.749 - Y * r.uniform(0.889, 1.14),
            ]
            o.courbe(ligne, [0.18, 0.181, 0.17, 0.139, 0.176, 0.176], melange(ton, 0.593), LIMBE, n=9)
            for i in range(148):
                cle = i * 2.399
                t = cos(cle) * largeur
                recul = sin(cle) * r.uniform(0.184, 0.373)
                glisse = r.uniform(-0.035, 0.035)
                nuance = melange(ton, r.uniform(0.394, 1.31))
                points = []
                for j, q in enumerate(ligne):
                    taille = [0.787, 0.812, 0.818, 0.606, 0.95, 1.1][j]
                    q = (
                        q
                        + u * (t * taille + glisse * (j - 3) + r.uniform(-0.011, 0.011))
                        + recul * (Y if j == 0 else (Y + n) * 0.771 if j == 1 else n) * taille
                    )
                    if j == 5:
                        q += n * r.uniform(0.022, 0.172) - Y * r.uniform(-0.105, 0.451)
                    points.append(q)
                for j in range(1, len(points)):
                    q, h = points[j - 1 : j + 1]
                    bord = u * r.uniform(0.007, 0.021) + n * r.uniform(-0.01, 0.01)
                    if j == 5:
                        o.face([q - bord, q + bord, h], nuance, PETALE)
                    else:
                        o.face([q - bord, q + bord, h + bord, h - bord], nuance, PETALE)
            for j in (-1, 0, 1):
                anneau(
                    o,
                    ligne[3] + Y * 0.025 * j,
                    u,
                    v + Y * (0.17 * cote),
                    0.271,
                    0.016,
                    "87512e" if j else "bd8855",
                    BOIS,
                    18,
                    rayon_v=0.218,
                )
            noeud = ligne[3] + n * 0.214 + Y * 0.037
            o.boule(noeud, (0.043, 0.05, 0.038), "ae7841", BOIS, 6, 3)
            for s in (-1, 1):
                o.courbe(
                    [
                        noeud,
                        noeud + n * 0.035 - Y * 0.047,
                        noeud + n * 0.083 - Y * r.uniform(0.11, 0.189) + u * 0.037 * s,
                    ],
                    [0.011, 0.012, 0.007],
                    "724428",
                    BOIS,
                    5,
                )
    # Poser un râteau sur le chevalet côté aval.
    q = p + u * 1.713 + v * 1.218
    pied = g.sol(q.x, q.z, 0.107)
    o.taille_douce(pied, (0.659, 0.065, 0.093), "b68549", BOIS, (u, Y, v), 0, 0.017)
    for j in range(11):
        b = pied + u * (j - 5) * 0.056
        o.fut(b, b - Y * 0.113 + v * 0.051, 0.015, 0.008, "895730", BOIS, 6)
    haut = p + u * 2.087 + Y * 1.861 + v * 0.143
    o.fut(pied, haut, 0.031, 0.023, "c28b49", BOIS, 9)
    o.fut(pied, pied.lerp(haut, 0.096), 0.042, 0.039, "6a5441", FER, 8)
    for s in (-1, 1):
        o.fut(pied.lerp(haut, 0.134), pied + u * 0.212 * s, 0.017, 0.011, "8b6334", BOIS, 5)
    g.corps(p + Y * 0.93, (3.668, 1.956, 1.361), a)
    for i in range(221):
        q = p + v * r.uniform(-1.3, 1.52) + u * r.uniform(-2.01, 2.4)
        b = g.sol(q.x, q.z, 0.008)
        d = radial(r.random() * tau)
        o.face(
            [b - d * 0.076, b + d.cross(Y) * 0.013 + Y * 0.012, b + d * r.uniform(0.089, 0.206)],
            r.choice(["deb957", "c89944", "c78727", "e3c997"]),
            PETALE,
        )


def installer(g):
    g.plan["abords"] = {
        "abreuvoir": SOURCE,
        "poteau": POTEAU,
        "sechoir": SECHOIR,
        "clotures": CLOTURES,
        "gres": lisiere.ROCHERS,
        "barrieres": [],
    }
    fourrage(g)
    carrefour(g)
    p = abreuvoir(g)
    seau(g, g.sol(-4.307, 326.42))
    clotures(g)
    o = g.lot("Margelle", "Patures")
    r = Random(43081)
    for i in range(13):
        a = i * 2.39
        q = p + X * (1.02 + 0.144 * i) + Z * (1.811 * sin(a))
        if (q.x + 4.307) ** 2 + (q.z - 326.42) ** 2 < 0.162:
            continue
        dalle(g, o, q, r.uniform(0.36, 0.79), r.uniform(-0.59, 0.671), r)
    for cle in ("desert", "traverse", "ouest-haut", "falun", "rouge", "vergers"):
        borne(g, cle)
    lisiere.installer(g)
