"""Travail du bois, du lin et des métaux à l'intérieur des dix maisons.

On travaille dans le repère du menuisier, en mètres. Les pans d'étoffe sont
continus. Leur trame suit l'ourlet, et non le plan de la caméra.
"""

from math import cos, sin, tau, pi
from maillage import (
    V,
    X,
    Y,
    Z,
    BOIS,
    CHAUX,
    ÉTOFFE,
    GRAVURE,
    LAMPE,
    LAITON,
    ÉMAIL,
    FER,
    CUIVRE,
    LIMBE,
    PETALE,
    FRUIT,
    melange,
)
from maisons import CHENE, NOYER, LIN, OR
from sertis import sertir

# Badigeon, doublure, liseré, métal des ferrures, nombre de pétales.
GAMMES = {
    "restaurant": ("f6dcb1", "793236", "ffca74", "c1803e", 5),
    "logement": ("f4e3bf", "577861", "fae0b0", "b77841", 7),
    "armes-h": ("b6beba", "233e56", "ffd17e", "6e7c84", 4),
    "etable": ("ac7851", "644033", "deba75", "584238", 8),
    "maison-ouest": ("efd4b3", "136674", "fee3c3", "499487", 6),
    "maison-sud": ("f4d8ac", "b25d35", "ffd17a", "bf7e44", 8),
    "maison-verger": ("e1dfaf", "667e36", "f9d074", "9c6039", 5),
    "maison-est": ("e9c6bc", "813755", "f9c284", "b17451", 9),
    "objets-h": ("c0daca", "15495e", "fcba63", "bc8735", 8),
    "auberge-h": ("d6d1b4", "1b574f", "ffc276", "965637", 6),
}


# Quatre métiers. Le second motif change d'une pièce à l'autre à l'étage.
# Le tissage partage la géométrie des bordures, même sur un tapis tourné.
FLEUR, LOSANGES, ASTROLABE, ÉPIS = range(4)
TISSAGES = {
    "restaurant": (FLEUR, ÉPIS),
    "logement": (ÉPIS, FLEUR),
    "armes-h": (LOSANGES, LOSANGES),
    "maison-ouest": (FLEUR, FLEUR),
    "maison-sud": (ÉPIS, LOSANGES),
    "maison-verger": (FLEUR, FLEUR),
    "maison-est": (LOSANGES, FLEUR),
    "objets-h": (ASTROLABE, LOSANGES),
    "auberge-h": (ASTROLABE, FLEUR),
}


def parement(logis, u, n, distance, a, b, bas, haut):
    """Peau intérieure séparée de la coque lointaine, aux mêmes ouvertures."""
    p = n * (distance - 0.205)
    coords = [(a, bas), (a, haut), (b, haut), (b, bas)]
    bois = logis.id == "etable"
    logis.salles.face(
        [p + u * x + Y * y for x, y in coords],
        GAMMES[logis.id][0],
        BOIS if bois else CHAUX,
        [(x * 0.374, -y * 0.317) for x, y in coords],
    )


def grille(m, points, uv, ton, mat=ÉTOFFE):
    """Tracer une grille cousue. La normale ne casse pas à chaque pli."""
    h, w = len(points) - 1, len(points[0]) - 1
    normales = []
    for j, rang in enumerate(points):
        ligne = []
        for i, p in enumerate(rang):
            a = rang[min(i + 1, w)] - rang[max(0, i - 1)]
            b = points[min(j + 1, h)][i] - points[max(j - 1, 0)][i]
            ligne.append(a.cross(b).normalized())
        normales.append(ligne)
    for j in range(h):
        for i in range(w):
            coins = [(j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i)]
            m.face(
                [points[r][c] for r, c in coins],
                ton(i, j) if callable(ton) else ton,
                mat,
                uv=[uv[r][c] for r, c in coins],
                normales=[normales[r][c] for r, c in coins],
            )


def tentures(logis, p, n, u, rayon, flanc, f):
    """Deux pans plissés, retenus par des embrasses avec un gland de fil."""
    m = logis.salles
    if logis.id == "etable":
        return
    devant = not flanc and f == logis.f
    haut = p.y > logis.etage
    fenil = logis.id in ("armes-h", "maison-verger", "maison-ouest")
    # Les grandes baies de travail restent franches. Sur les retours étroits,
    # ne pas interférer avec le lit, la cheminée ni la montée au comble.
    if not devant:
        return
    _, doublure, galon, bronze, motif = GAMMES[logis.id]
    teinte = doublure if haut or fenil else logis.ton
    tringle = p - n * 0.355 + Y * 0.831
    m.fut(tringle - u * 0.894, tringle + u * 0.894, 0.019, 0.019, bronze, FER, n=9)
    for s in (-1, 1):
        m.boule(tringle + u * (s * 0.91), (0.047, 0.048, 0.048), OR, LAITON, n=10)
        ancre = tringle + u * s * 0.828
        m.fut(ancre, ancre + 0.16 * n, 0.018, 0.024, bronze, FER)
        m.fut(ancre + 0.149 * n, ancre + 0.167 * n, 0.067, 0.067, bronze, FER)
        largeur = 0.312 if fenil else 0.427
        longueur = 1.493 if fenil else 1.618
        plis = 3 if fenil else 4

        def plier(x, t):
            serre = sin(pi * min(t / 0.68, (1 - t) / 0.32) * 0.5) ** 2
            onde = sin(tau * plis * x + 0.32 * sin(4 * t))
            meche = (x - 0.5) * largeur * (1.0 - 0.682 * serre + 0.11 * t)
            offset = rayon - 0.019 + 0.127 * t + 0.079 * serre
            y = 0.814 - t * longueur + 0.053 * (x - 0.52) * t + 0.019 * t * t * onde
            return (
                p
                + u * s * (offset + meche)
                + Y * y
                - n * (0.38 + 0.042 * onde * (1 - 0.45 * serre) + 0.028 * t + 0.023 * sin(pi * t))
            )

        ts = (
            0,
            0.021,
            0.063,
            0.17,
            0.315,
            0.457,
            0.562,
            0.64,
            0.68,
            0.728,
            0.798,
            0.877,
            0.937,
            0.966,
            0.985,
            1,
        )
        xs = [i / (plis * 6) for i in range(plis * 6 + 1)]

        def fil(i, j):
            if j in (0, 12, 14) or i in (0, len(xs) - 2):
                return galon
            if j in (1, 13) or i in (1, len(xs) - 3):
                return doublure
            return melange(teinte, 1.18 if i % 6 <= 2 else 0.973)

        grille(
            m,
            [[plier(x, t) for x in xs] for t in ts],
            [[(x * largeur * 1.35, t * longueur) for x in xs] for t in ts],
            fil,
        )
        for k in range(plis):
            x = (k + 0.5) / plis
            q = tringle + u * s * (rayon - 0.019 + (x - 0.5) * largeur)
            sertir(
                m,
                [q + 0.037 * (Y * cos(j * tau / 10) + n * sin(j * tau / 10)) for j in range(10)],
                0.0053,
                OR,
                pans=5,
            )
        for t in (0.659, 0.676, 0.693):
            sertir(
                m,
                [
                    p
                    + u * s * (rayon + 0.146 + 0.107 * cos(a * tau / 13))
                    + Y * (0.814 - longueur * t + 0.05 * cos(a * tau / 13))
                    - n * (0.413 + 0.081 * sin(a * tau / 13))
                    for a in range(13)
                ],
                0.009,
                galon,
                ÉTOFFE,
                pans=5,
            )
        q = p + u * s * (rayon + 0.129) + Y * (0.807 - longueur * 0.68) - n * 0.499
        m.boule(q, (0.037, 0.044, 0.037), OR, LAITON)
        m.fut(q - 0.024 * Y, q - 0.108 * Y, 0.012, 0.017, galon, ÉTOFFE)
        m.fut(q - 0.105 * Y, q - 0.217 * Y, 0.017, 0.041, galon, ÉTOFFE, n=13, nuance=0.19)
        m.fut(q - 0.105 * Y, q - 0.124 * Y, 0.023, 0.024, bronze, LAITON)
    if haut or fenil:
        return
    # Lambrequin indépendant des longs côtés. L'appui de la baie reste dégagé.
    xs = [i / 40 for i in range(41)]

    def pli(x, t):
        bord = 0.101 + 0.128 * sin(x * pi) ** 2 + 0.017 * cos(motif * tau * x)
        return (
            p
            + u * 1.543 * (x - 0.5)
            + Y * (0.807 - bord * t)
            - n * (0.459 + 0.019 * sin(x * tau * 9) + 0.055 * t * sin(pi * x))
        )

    ts = (0, 0.2, 0.622, 0.74, 0.89, 1.0)
    grille(
        m,
        [[pli(x, t) for x in xs] for t in ts],
        [[(x * 1.543, t * 0.24) for x in xs] for t in ts],
        lambda i, j: galon if j in (2, 4) else doublure,
    )


def tapis(poste, w, d, ton, passage=False):
    """Le métier garde les dimensions du tapis en UV1 pour tisser la bordure."""
    _, doublure, galon, _, fleurs = GAMMES[poste.l.id]
    # La trame supérieure a sa propre face, sans recouvrir un autre dessus.
    mat = poste.m
    coins = [(-0.5 * w, -0.5 * d), (-0.5 * w, 0.5 * d), (0.5 * w, 0.5 * d), (0.5 * w, -0.5 * d)]
    haut = [poste.p(x, 0.019, z) for x, z in coins]
    bas = [p - Y * 0.016 for p in haut]
    decor = TISSAGES[poste.l.id][int(poste.h > 0.46)]
    if not passage and poste.l.id == "armes-h":
        decor = ASTROLABE
    style = fleurs + 10 * int(passage) + 20 * decor
    mat.face(haut, ton, ÉTOFFE, uv=coins, vent=32 + style)
    mat.face(bas[::-1], doublure, ÉTOFFE)
    for i in range(4):
        mat.face([haut[i - 1], bas[i - 1], bas[i], haut[i]], doublure, ÉTOFFE)
    for s in (-1, 1):
        nombre = round(w / 0.053)
        for i in range(nombre):
            x = w * ((i + 0.5) / nombre - 0.5)
            frange = 0.076 + 0.017 * cos(7.042 * i) + 0.011 * sin(23 * i)
            poste.bois(
                (x, 0.01, s * (d / 2 + frange * 0.437)),
                (0.031, 0.012, frange),
                LIN if (i % 6) in (0, 1, 5) else galon,
                ÉTOFFE,
            )


def lustre(poste, hauteur, plafond):
    """Verre soufflé et cage forgée. Le jour traverse l'espace entre deux pétales."""
    m = poste.m
    id = poste.l.id
    _, doublure, galon, bronze, n = GAMMES[id]
    h = max(hauteur, min(2.154, plafond - 0.255))
    q = poste.p(0, h, 0)
    sommet = poste.p(0, plafond, 0)
    r = 0.173 if id == "etable" else 0.312 if id == "restaurant" and abs(q.x) < 0.1 else 0.219
    m.fut(q + Y * 0.133, sommet, 0.011, 0.016, bronze, FER, n=7)
    m.fut(sommet - Y * 0.049, sommet, 0.042, 0.113, bronze, FER, n=12)
    plafond_bas = plafond - h < 0.39
    if not plafond_bas:
        m.boule(q + Y * 0.254, (0.042, 0.059, 0.042), OR, LAITON, n=10)
    haut = q + Y * (0.177 if plafond_bas else 0.218)
    m.fut(q + 0.121 * Y, haut, r * 0.412, 0.03, bronze, CUIVRE, n=16)
    m.fut(q - 0.141 * Y, q + 0.134 * Y, 0.108, 0.103, "ffdc84", LAMPE, n=16)
    m.boule(q - 0.103 * Y, (0.119, 0.081, 0.119), "ffd296", LAMPE, n=16, etages=6)
    couleur = galon if id in ("maison-est", "restaurant") else OR

    def axe(a):
        return X * cos(a) + Z * sin(a)

    def cercle(h, r, ep, ton, mat=LAITON):
        sertir(m, [q + Y * h + axe(i * tau / (4 * n)) * r for i in range(4 * n)], ep, ton, mat, pans=6)

    equateur = 0.079 if id in ("auberge-h", "maison-sud", "maison-ouest") else -0.027
    cercle(equateur, r, 0.013, bronze, CUIVRE)
    cercle(-0.139, 0.127, 0.009, couleur)
    cercle(0.125, 0.124, 0.009, couleur)
    for i in range(n):
        a, b = i * tau / n, (i + 1) * tau / n
        u = axe(a)
        if id in ("armes-h", "etable"):
            m.courbe(
                [
                    q + 0.132 * Y + 0.124 * u,
                    q + 0.071 * Y + r * u,
                    q - 0.093 * Y + r * u,
                    q - 0.143 * Y + 0.127 * u,
                ],
                0.014,
                bronze,
                FER,
                n=6,
            )
            m.fut(q + 0.064 * Y + r * u, q + 0.133 * Y + (r + 0.045) * u, 0.026, 0.008, couleur, LAITON, n=6)
        else:
            m.courbe(
                [
                    haut,
                    q + 0.165 * Y + u * r * 0.691,
                    q + u * r + Y * equateur,
                    q + u * 0.181 - Y * 0.112,
                    q + 0.121 * u - Y * 0.139,
                ],
                [0.008, 0.015, 0.011, 0.016, 0.009],
                bronze,
                CUIVRE,
                n=6,
            )

            # Pans émaillés en écaille. La pointe pend au centre du feston.
            def ourlet(k, j):
                t = k / 8
                a0 = a + (b - a) * t
                return (
                    q + axe(a0) * (r + 0.008 - 0.039 * j) + Y * (equateur - 0.061 * sin(pi * t) ** 2 + 0.057 * j)
                )

            for k in range(8):
                m.face(
                    [ourlet(k, 0), ourlet(k + 1, 0), ourlet(k + 1, 1), ourlet(k, 1)],
                    doublure if i % 2 else melange(doublure, 1.35),
                    ÉMAIL,
                )
            m.courbe([ourlet(k, 0) for k in range(9)], 0.006, couleur, LAITON, n=5)
            if id in ("restaurant", "maison-est", "objets-h", "maison-verger"):
                bas = ourlet(4, 0)
                m.fut(bas, bas - Y * 0.061, 0.005, 0.004, bronze, LAITON, n=5)
                m.boule(bas - 0.073 * Y, (0.021, 0.038, 0.021), galon, ÉMAIL, n=8)
    m.boule(q - 0.177 * Y, (0.034, 0.046, 0.034), bronze, LAITON, n=9)
    poste.l.lumiere(q, "ffdaaa", 4.93, 0.892 if id != "etable" else 0.823)


def feuille(m, p, u, v, c, petale=False):
    """Limbes relevés à la nervure, appliques de cuivre ou feuilles naturelles."""
    mat = PETALE if petale else LIMBE
    nervure = p + u * 0.481 + u.cross(v).normalized() * v.length * 0.321
    pts = [p, p + u * 0.35 - v * 0.87, p + u * 0.65 - v, p + u, p + u * 0.67 + v, p + u * 0.36 + v * 0.93]
    for i, b in enumerate(pts):
        m.face([pts[i - 1], b, nervure], melange(c, 0.874 if i <= 2 else 1.18), mat)


def guirlande(m, p, q, creux, rng, fleurs=None, pommes=False):
    """Le cordon est accroché à ses deux extrémités, devant une traverse."""
    largeur = (p - q).length

    def point(t):
        return p.lerp(q, t) - Y * creux * 4 * t * (1 - t) + Z * 0.046 * sin(pi * t)

    m.courbe([point(i / 16) for i in range(17)], 0.011, "735435", BOIS, n=6)
    for i in range(1, round(largeur / 0.059)):
        t = i / round(largeur / 0.059)
        a = point(t)
        s = 1 if i % 2 else -1
        for j in (1, -1):
            longueur = rng.uniform(0.093, 0.237)
            d = (X * s * 0.576 - Y * (0.18 + 0.743 * j) + Z * rng.uniform(0.08, 0.72)).normalized()
            feuille(
                m,
                a,
                d * longueur,
                Y.cross(d).normalized() * longueur * 0.285,
                rng.choice(("457841", "97a141", "386b4a", "63984a")),
            )
        if pommes and i % 6 == 2:
            b = a - Y * rng.uniform(0.054, 0.135) + Z * 0.083
            m.fut(a, b, 0.006, 0.003, "5f4526", BOIS, n=5)
            m.boule(
                b - Y * 0.063,
                (0.078, 0.074, 0.076),
                rng.choice(("dc5129", "a6271b", "dea541")),
                FRUIT,
                n=10,
                etages=6,
            )
        elif fleurs and i % 5 == 1:
            b = a + Z * 0.057
            for j in range(5):
                angle = tau * j / 5
                d = Y * cos(angle) + X * sin(angle)
                feuille(m, b, d * 0.062 + Z * 0.018, d.cross(Z) * 0.023, fleurs, True)
            m.boule(b + Z * 0.013, (0.022, 0.023, 0.021), "f4b745", PETALE, n=6, etages=3)


def epis(m, p, rng, n=11):
    for i in range(n):
        d = (Y + 0.758 * X * (i / (n - 1) - 0.5) + Z * rng.uniform(-0.238, 0.197)).normalized()
        q = p + d * rng.uniform(0.31, 0.53)
        m.fut(p - d * 0.146, q, 0.006, 0.004, "c58d3f", ÉTOFFE, n=4)
        teinte = rng.choice(("efb94e", "f7ce79", "f6db88", "cf793d"))
        for j in range(9):
            flanc = X * (1 if j % 2 else -1)
            t = q + d * j * 0.015
            feuille(m, t, d * 0.056 + flanc * (0.031 - 0.002 * j), flanc * 0.017, teinte, True)
        m.fut(q + d * 0.094, q + d * 0.226, 0.004, 0.001, "f9d782", ÉTOFFE, n=4)
    for j in range(3):
        q = p + Y * 0.017 * j
        m.fut(q, q + Y * 0.014, 0.041 + j * 0.002, 0.042 + j * 0.002, "a4522b", ÉTOFFE, n=9)


def tiroirs(m, p, w, h, nx, ny, fond, metal, plateau=0.269):
    """Pannetons et demi-coquilles de métal sur la façade d'un casier."""
    m.taille_douce(p + Z * 0.089, (w, h, 0.172), NOYER, GRAVURE, k=2, coupe=0.019)
    pas = (w - 0.047) / nx
    haut = (h - 0.042) / ny
    for i in range(nx):
        for j in range(ny):
            q = p + X * (i - (nx - 1) * 0.5) * pas + Y * (j - (ny - 1) * 0.5) * haut + Z * 0.184
            m.taille_douce(
                q,
                (pas - 0.016, haut - 0.012, 0.048),
                melange(fond, 1.08 if (i + j) % 3 else 0.903),
                BOIS,
                k=2,
                coupe=0.012,
            )
            m.bloc(q + Z * 0.027, (pas * 0.819, haut * 0.734, 0.013), melange(fond, 0.843), GRAVURE)
            m.fut(q + 0.033 * Z, q + 0.038 * Z, 0.038, 0.035, metal, LAITON, n=8)
            m.fut(q + 0.037 * Z, q + 0.062 * Z, 0.015, 0.013, metal, LAITON, n=7)
            m.boule(q + 0.068 * Z, (0.028, 0.028, 0.019), OR, LAITON, n=8)
    m.taille_douce(
        p + Y * (h / 2 + 0.011) + Z * (plateau / 2 - 0.0175),
        (w + 0.058, 0.044, plateau),
        CHENE,
        BOIS,
        k=0,
        coupe=0.012,
    )


def broches(logis, p):
    m = logis.ornements
    couleurs = ("b73352", "e27269", "e8af76", "84ac97", "4e9e9a", "2d6689", "68557e", "91487c")
    # Une gamme de colorants tendue sous la volée, dans l'ordre des écheveaux.
    m.bloc(p + Y * 0.453 + Z * 0.06, (2.21, 0.974, 0.104), "523144", GRAVURE)
    for i, c in enumerate(couleurs):
        q = p + X * ((i - 3.5) * 0.264) + Z * 0.208
        a = q + Y * (0.911 - 0.066 * cos(i * 0.973))
        m.fut(a - Z * 0.177, a + Z * 0.057, 0.019, 0.016, CHENE, BOIS, n=8)
        m.boule(a + Z * 0.065, (0.028, 0.027, 0.02), OR, LAITON)
        # Deux rangs de fils décalés. La torsade se resserre dans les liens,
        # sans que les boucles voisines se transforment en un tore uniforme.
        longueur = 0.302 + 0.016 * cos(i * 5.17)
        rayon = 0.049 + 0.005 * sin(i * 5.627)
        for k in range(6):

            def boucle(j):
                t = j * tau / 40
                phi = k * tau / 6 + 4 * t + i
                y = cos(t)
                serrage = min(1.0, abs(abs(y) - 0.576) * 4.52)
                x = sin(t) * (0.014 + rayon * serrage)
                x += 0.025 * sin(t * 3) * cos(t) + 0.009 * (1 - y) * sin(1.84 * i)
                z = 0.006 + 0.013 * sin(i + t * 5) * serrage
                return (
                    a
                    + Y * ((longueur + 0.018 * cos(phi)) * y - longueur + 0.021)
                    + X * (x + 0.021 * cos(phi))
                    + Z * (z + 0.022 * sin(phi))
                )

            m.courbe(
                [boucle(j) for j in range(41)],
                0.011 + 0.002 * (k % 2),
                melange(c, 0.844 + 0.077 * k),
                ÉTOFFE,
                n=5,
                cap=False,
                lisser=True,
            )
        for h in (0.424, 1.576):
            b = a - Y * (h * longueur - 0.021) + X * (0.009 * h * sin(1.84 * i)) + Z * 0.006
            m.fut(b - Y * 0.016, b + Y * 0.016, 0.052, 0.053, "f5d6a9", ÉTOFFE, n=12)
            m.fut(b - Y * 0.005, b + Y * 0.005, 0.055, 0.055, "d99739", CUIVRE, n=12)
        # Le bout libre contourne la flasque supérieure du dévidoir.
        b = q - Y * 0.144
        d = X * (1 if i % 2 else -1)
        m.courbe(
            [
                a - Y * (longueur * 2 - 0.023),
                a - Y * (longueur * 2 + 0.021) + Z * 0.058,
                q + Y * 0.13 + Z * 0.113 + 0.046 * d,
                q + Y * 0.047 + Z * 0.082 + 0.062 * d,
                q - Y * 0.051 + Z * 0.025 + 0.059 * d,
            ],
            0.006,
            c,
            ÉTOFFE,
            n=5,
        )
        m.fut(b, b + Y * 0.194, 0.068, 0.068, c, ÉTOFFE, n=12)
        for k in (0, 0.18):
            m.fut(b + k * Y, b + (k + 0.018) * Y, 0.095, 0.095, CHENE, BOIS)
    m.taille_douce(p - Y * 0.168 + Z * 0.153, (2.264, 0.065, 0.331), CHENE, BOIS, k=0, coupe=0.017)


def escalier(logis, rng):
    id = logis.id
    m = logis.ornements
    x, h = logis.demi_volee, logis.etage - 0.45
    p = V((0, 0.45, logis.axe + 0.898))
    _, doublure, orfevre, metal, _ = GAMMES[id]

    # Suivre la pente réelle plutôt qu'un triangle de façade forfaitaire.
    def limon(t):
        return p + X * ((2 * t - 1) * x) + Y * (h * t) + Z * 0.055

    for y, c in [(-0.037, metal), (0.037, OR)]:
        m.poutre(limon(0.038) + Y * y, limon(0.988) + Y * y, 0.014, c, LAITON)
    if id in ("logement", "maison-sud"):
        tiroirs(
            m, p + 0.919 * X + Y * 0.142, 1.986, 0.245, 6, 1, "ad6a3d" if id == "logement" else "9e5831", metal
        )
    if id == "maison-est":
        broches(logis, p + 1.01 * X + Y * 0.354)
    if id == "auberge-h":
        tiroirs(m, p + 1.452 * X + Y * 0.34, 2.218, 0.61, 4, 2, "8e4d35", metal)
    if id == "restaurant":
        tiroirs(m, p + 0.906 * X + Y * 0.142, 2.218, 0.241, 4, 1, "86352a", metal)
    if id in ("maison-est", "auberge-h", "maison-sud", "logement", "restaurant"):
        logis.collision(p + X * 0.927 + Y * 0.201 + Z * 0.12, (2.689, 0.395, 0.331))
    if id in ("restaurant", "logement", "auberge-h"):
        a = limon(0.36) + Z * 0.139
        b = limon(0.96) + Z * 0.139
        for q in (a, limon(0.55) + Z * 0.139, limon(0.798) + Z * 0.139, b):
            m.fut(q - 0.199 * Z, q, 0.014, 0.02, OR, LAITON)
        # Deux bouquets inversés aux extrémités de la rampe.
        guirlande(
            m,
            a,
            limon(0.55) + Z * 0.139,
            0.089,
            rng,
            "fff0d6" if id != "auberge-h" else "e08c47",
            id == "restaurant",
        )
        guirlande(m, limon(0.798) + Z * 0.139, b, 0.113, rng, "f7cf8e", id == "restaurant")
    if id == "maison-sud":
        # La meule à rayons, encadrée de deux gerbes, surmonte le farinier.
        q = p + X * 1.014 + Y * 0.938 + Z * 0.091
        m.fut(q - 0.097 * Z, q, 0.539, 0.494, "d9985c", GRAVURE, n=32)
        m.fut(q - 0.003 * Z, q + 0.041 * Z, 0.478, 0.478, doublure, ÉMAIL, n=32)
        for i in range(8):
            a = tau * i / 8
            u = X * cos(a) + Y * sin(a)
            v = u.cross(Z)
            m.face(
                [
                    q + 0.056 * Z + u * k + v * b
                    for k, b in ((0.079, 0), (0.295, 0.076), (0.456, 0), (0.295, -0.076))
                ],
                orfevre,
                LAITON,
            )
            m.fut(q + 0.278 * u + 0.035 * Z, q + 0.278 * u + 0.072 * Z, 0.023, 0.016, metal, LAITON, n=8)
        m.fut(q + 0.035 * Z, q + 0.097 * Z, 0.107, 0.081, OR, LAITON, n=12)
        for s in (-1, 1):
            a = p + X * (1.0 + s * 0.795) + Y * 0.301 + Z * 0.158
            m.fut(a, a + Y * 0.31, 0.12, 0.17, "9f5532", ÉMAIL, n=12)
            m.fut(a + 0.284 * Y, a + 0.332 * Y, 0.184, 0.174, orfevre, ÉMAIL, n=12)
            epis(m, a + 0.391 * Y, rng)
    if id == "objets-h":
        # Sphère armillaire de bureau, devant le tissu nocturne.
        # Le plateau et ses joues enveloppent le pied de la sphère.
        meuble = p - 0.32 * X
        tiroirs(m, meuble + Y * 0.176, 1.375, 0.341, 3, 1, "773c28", metal, plateau=0.515)
        for cote in (-1, 1):
            cale = meuble + cote * X * 0.684
            m.taille_douce(cale + Y * 0.173 + 0.223 * Z, (0.044, 0.343, 0.447), NOYER, GRAVURE, k=1, coupe=0.01)
            m.poutre(cale + Z * 0.379 + Y * 0.204, cale + Z * 0.481 + Y * 0.356, 0.044, CHENE, BOIS)
        m.bloc(meuble + Y * 0.356 + Z * 0.498, (1.362, 0.012, 0.007), OR, LAITON)
        q = p - 0.151 * X + Y * 0.757 + Z * 0.276
        m.fut(q - 0.381 * Y, q - 0.315 * Y, 0.187, 0.089, metal, LAITON, n=14)
        m.fut(q - 0.326 * Y, q - 0.036 * Y, 0.044, 0.013, metal, LAITON, n=10)
        m.boule(q, (0.089, 0.089, 0.089), "5ebeb8", ÉMAIL, n=14, etages=8)
        for k, theta in enumerate((0, 0.337, 1.239, 2.419)):
            rayon = 0.302 - 0.03 * k
            u = X * cos(theta) + Z * sin(theta)
            v = Y if k != 3 else (Y * 0.231 + u.cross(Y)).normalized()
            sertir(
                m,
                [q + rayon * (cos(i * tau / 32) * u + sin(i * tau / 32) * v) for i in range(32)],
                0.011 if k else 0.018,
                OR if k else metal,
            )
        for i in range(12):
            u = X * cos(tau * i / 12) + Y * sin(tau * i / 12)
            m.fut(q + u * 0.302, q + u * 0.332, 0.011, 0.009, OR, LAITON, n=6)
        logis.collision(p - 0.321 * X + 0.55 * Y + 0.256 * Z, (1.414, 1.105, 0.564))
    # Une lampe chaude détache la pente de la galerie de l'étage.
    q = limon(0.94) + Z * 0.296 - Y * 0.218
    m.courbe([q - 0.387 * Z + Y * 0.211, q - 0.024 * Z + Y * 0.211, q + Y * 0.119], 0.017, metal, FER, n=7)
    m.fut(q - Y * 0.107, q + 0.121 * Y, 0.079, 0.087, "ffca7e", LAMPE, n=8)
    for k in (-0.122, 0.101):
        m.fut(q + Y * k, q + Y * (k + 0.033), 0.107, 0.11, metal, LAITON, n=12)
    m.fut(q + 0.13 * Y, q + 0.192 * Y, 0.107, 0.025, doublure, FER, n=8)
    for i in range(6):
        d = q + 0.087 * (X * cos(tau * i / 6) + Z * sin(tau * i / 6))
        m.fut(d - 0.103 * Y, d + 0.122 * Y, 0.008, 0.008, metal, FER, n=5)
    logis.lumiere(q + 0.126 * Z, "ffc584", 2.84, 0.517)


def fanion(m, p, bleu, liseret):
    """Le pli de la soie se prolonge dans les deux galons et la pointe lestée."""

    def place(x, t):
        bas = 0.579 + 0.184 * (1 - abs(x))
        pli = 0.034 * cos(x * tau - t * 0.384) - 0.011 * cos(x * 3 * tau)
        return p + X * (x * 0.232) - Y * (t * bas) + Z * (0.032 + pli + t * 0.023)

    uv = [[((i - 8) / 8, j / 18) for i in range(17)] for j in range(19)]

    def ton(i, j):
        if i in (0, 15) or j in (0, 15, 17):
            return liseret
        if abs(abs(i - 7.5) + abs(j - 7) - 4.5) < 0.24:
            return OR
        return bleu

    grille(m, [[place(x, t) for x, t in ligne] for ligne in uv], uv, ton)
    for x in (-0.72, 0.72):
        noeud = place(x, 0)
        m.courbe(
            [noeud - 0.06 * Y, noeud + 0.036 * Y, noeud + 0.036 * Y - 0.091 * Z, noeud - 0.064 * Z - 0.067 * Y],
            0.014,
            liseret,
            ÉTOFFE,
            n=6,
        )
    pointe = place(0, 1)
    m.fut(pointe, pointe - Y * 0.101, 0.013, 0.032, liseret, ÉTOFFE, n=7)
    m.boule(pointe, (0.022,) * 3, OR, LAITON, n=8)


def armes(logis):
    """Le soleil du fourreau. Deux lances portent les ailes de cuivre battu."""
    m = logis.ornements
    q = V((-0.366, 3.349, -logis.b + 0.472))
    bleu = "1e425b"
    bronze = "c18a48"
    for s in (-1, 1):
        a, b = q - 3.055 * X + s * 0.185 * Y - 0.09 * Z, q + 3.055 * X - s * 0.185 * Y - 0.09 * Z
        m.fut(a, b, 0.027, 0.02, CHENE, BOIS, n=9)
        u = X * s
        bout = q + u * 3.055 + Y * 0.185 - 0.09 * Z
        fanion(m, bout - u * 0.386 - Y * 0.022, bleu, "ecbc71")
        # Les fers sont limés à quatre pans, avec une douille sous la pointe.
        m.fut(bout - u * 0.149, bout, 0.051, 0.041, bronze, LAITON, n=10)
        m.fut(bout, bout + u * 0.415, 0.091, 0.0, "9bb5bd", FER, n=4)
        for k in range(6):
            # Rang de rémiges à silhouette découpée. Six nervures en laiton.
            longueur = 2.379 - 0.217 * k
            a = q + u * 0.378 + Y * (0.109 - 0.089 * k) + Z * (0.02 * k)
            b = q + u * longueur + Y * (0.517 - 0.117 * k) + Z * (0.02 * k)
            milieu = a.lerp(b, 0.6) - Y * 0.081
            m.face(
                [a + Y * 0.068, milieu + Y * 0.071, b, milieu - Y * 0.034, a - Y * 0.054],
                "c2d5d5" if k % 2 == 0 else "6392a6",
                FER,
            )
            m.courbe(
                [a + 0.017 * Z, milieu + 0.017 * Z, b + 0.017 * Z], (0.019, 0.013, 0.004), bronze, LAITON, n=6
            )
        for i in range(3):
            d = 0.841 + i * 0.687
            a = q + u * d - Z * 0.097 + Y * (0.185 * d / 3.055)
            m.fut(a - 0.197 * Z, a, 0.027, 0.032, NOYER, GRAVURE)
    m.fut(q - 0.274 * Z, q + 0.146 * Z, 0.512, 0.514, NOYER, GRAVURE, n=32)
    m.fut(q + 0.145 * Z, q + 0.184 * Z, 0.479, 0.445, bleu, ÉMAIL, n=32)
    for r, c in ((0.496, bronze), (0.429, OR), (0.214, OR)):
        sertir(
            m, [q + Z * 0.185 + r * (X * cos(i * tau / 32) + Y * sin(i * tau / 32)) for i in range(32)], 0.013, c
        )
    for i in range(12):
        d = X * cos(i * tau / 12) + Y * sin(i * tau / 12)
        u = d.cross(Z)
        p = q + 0.194 * Z
        l = 0.399 if i % 3 == 0 else 0.312
        m.face([p + d * 0.092, p + d * 0.178 + u * 0.066, p + d * l, p + d * 0.178 - u * 0.066], OR, LAITON)
        m.boule(q + 0.186 * Z + d * 0.458, (0.021,) * 3, "b18a57", LAITON, n=8)
    m.boule(q + 0.19 * Z, (0.159, 0.159, 0.124), "1f9498", ÉMAIL, n=16, etages=7)
    logis.lumiere(q + Z * 1.174 - X * 0.923 + Y * 0.429, "f8dfb0", 3.64, 0.381)


def faiences(logis):
    """Trois gammes d'émail avec nervures, lobes ou palmettes, sur une lisse d'atelier."""
    m = logis.ornements
    p = V((1.29, 3.027, -logis.b + 0.41))
    m.taille_douce(p - Z * 0.084, (5.146, 0.245, 0.21), NOYER, GRAVURE, k=0, coupe=0.029)
    for j, couleur in enumerate(("b06534", "137780", "d4a146", "1c688f", "75904d", "943641", "279b91")):
        x = (j - 3) * 0.74
        q = p + X * x
        r = (0.233, 0.294, 0.256, 0.406, 0.277, 0.286, 0.21)[j]
        m.fut(q, q + 0.107 * Z, 0.5 * r, r, couleur, ÉMAIL, n=28)
        a = q + 0.108 * Z
        m.fut(a, a + 0.016 * Z, r * 0.98, r * 0.953, "fbebc1", ÉMAIL, n=28)
        m.fut(a + 0.015 * Z, a + 0.024 * Z, r * 0.767, r * 0.74, couleur, ÉMAIL, n=28)
        sertir(
            m,
            [a + 0.031 * Z + r * 0.826 * (X * cos(i * tau / 32) + Y * sin(i * tau / 32)) for i in range(32)],
            0.008,
            OR,
        )
        n = 6 + j
        for i in range(n):
            angle = tau * i / n
            u = X * cos(angle) + Y * sin(angle)
            v = u.cross(Z)
            m.face(
                [
                    a + r * u * t + 0.034 * Z + v * r * b
                    for t, b in ((0.086, 0.0), (0.381, 0.115), (0.696, 0.0), (0.359, -0.112))
                ],
                "ffe0a6",
                ÉMAIL,
            )
            m.fut(
                a + u * 0.887 * r + 0.011 * Z,
                a + u * 0.887 * r + 0.021 * Z,
                r * 0.047,
                r * 0.039,
                couleur,
                ÉMAIL,
                n=8,
            )
        m.boule(a + 0.035 * Z, (r * 0.146, r * 0.146, 0.027), OR, LAITON)
    logis.lumiere(p + Z * 1.243 + X * 1.017 + Y * 0.681, "ffe5ca", 3.792, 0.337)


def fenil(logis, rng):
    """Conserver les stalles et le passage du milieu, laisser lire la hauteur du fenil."""
    m = logis.ornements
    q = V((0, 3.15, -1.318))
    for s in (-1, 1):
        # Plancher des fagots, appuyé contre les deux grosses traverses.
        milieu = -4.254 if s < 0 else 4.07
        p = q + X * milieu
        for i in range(8):
            m.bloc(
                p - Z * (0.153 + i * 0.342), (3.451, 0.099, 0.336), melange(CHENE, 0.95 + 0.11 * (i % 2)), BOIS
            )
        for i in range(8):
            b = p + X * (i - 3.5) * 0.394 - Z * 0.619
            m.boule(b + Y * 0.183, (0.341, 0.164, 0.41), "b58947", ÉTOFFE, n=9, etages=4)
        for i in range(554):
            a = p + Y * rng.uniform(0.076, 0.29) + X * rng.uniform(-1.622, 1.622) - Z * rng.uniform(0.14, 0.362)
            sens = Z * rng.uniform(0.22, 0.591) + X * rng.uniform(-0.234, 0.251)
            v = a + sens * 0.71 + Y * 0.017
            bout = a + sens - Y * rng.uniform(0.081, 0.266)
            c = rng.choice(("c88c42", "efca69", "a56732", "edb84f", "ebce88"))
            w = X * rng.uniform(0.006, 0.013)
            m.face([a - w, a + w, v + w * 0.71, v - w * 0.71], c, ÉTOFFE)
            m.face([v - w * 0.71, v + w * 0.71, bout], c, ÉTOFFE)
        for i in range(6):
            a = p + X * (i - 2.5) * 0.568 + Z * 0.069
            m.fut(a - Y * 0.014, a + Y * 0.33, 0.039, 0.037, NOYER, BOIS, n=8)
        m.taille_douce(p + Y * 0.284 + Z * 0.068, (3.394, 0.083, 0.061), CHENE, GRAVURE, k=0, coupe=0.016)
    # Poulie et corde de chanvre à gauche, en retrait du marcheur.
    p = q - 1.773 * X + Z * 0.26
    m.courbe([p + 0.454 * Y - 0.244 * Z, p + 0.424 * Y, p + 0.082 * Y], 0.022, "563b2a", FER, n=6)
    m.fut(p - 0.043 * Z, p + 0.058 * Z, 0.151, 0.156, CHENE, BOIS, n=16)
    m.fut(p + 0.042 * Z, p + 0.067 * Z, 0.052, 0.044, OR, LAITON, n=9)
    m.courbe(
        [p - X * 0.152 - Y * 1.602]
        + [p + 0.152 * (Y * sin(i * tau / 22) - X * cos(i * tau / 22)) for i in range(12)]
        + [p + 0.152 * X - Y * 0.548],
        0.018,
        "c0975b",
        ÉTOFFE,
        n=6,
    )
    b = p + X * 0.154 - Y * 0.78
    for i in range(4):
        sertir(
            m,
            [
                b + i * Z * 0.029 + 0.235 * Y * sin(j * tau / 24) + 0.14 * X * cos(j * tau / 24)
                for j in range(24)
            ],
            0.013,
            "d6a461",
            ÉTOFFE,
            pans=5,
        )
    # Garcette de retenue, queue libre et manille du crochet.
    for i in range(4):
        m.fut(
            b + 0.229 * Y + 0.041 * Z + X * (0.016 * i - 0.032),
            b + 0.229 * Y + 0.041 * Z + X * (0.016 * i - 0.0162),
            0.061,
            0.061,
            "774126",
            ÉTOFFE,
            n=9,
        )
    m.courbe(
        [
            b + Y * 0.214 + Z * 0.06,
            b + Y * 0.117 + Z * 0.102,
            b + Y * 0.09 + Z * 0.105 + X * 0.084,
            b + X * 0.14 - Y * 0.059 + Z * 0.076,
            b + X * 0.107 - Y * 0.289 + Z * 0.11,
        ],
        (0.008, 0.008, 0.009, 0.008, 0.005),
        "995934",
        ÉTOFFE,
    )
    bout = p - X * 0.152 - Y * 1.602
    for i in range(6):
        m.fut(
            bout + Y * 0.023 * i,
            bout + Y * (0.023 * i + 0.021),
            0.032,
            0.033,
            "8b512b" if i else OR,
            ÉTOFFE if i else CUIVRE,
            n=9,
        )
    m.fut(bout, bout - Y * 0.047, 0.044, 0.036, "55413a", FER, n=10)
    m.courbe(
        [
            bout,
            bout - 0.151 * Y,
            bout - 0.197 * Y + X * 0.047,
            bout - 0.161 * Y + X * 0.093,
            bout + X * 0.075 - 0.116 * Y,
        ],
        (0.024, 0.024, 0.021, 0.015, 0.006),
        "5e5745",
        FER,
    )
    logis.lumiere(q + 0.437 * Z - Y * 0.16, "ffd18a", 4.214, 0.532)


def cidrerie(logis, rng):
    m = logis.ornements
    q = V((0.411, 2.944, -logis.b + 0.529))
    for s in (-1, 1):
        m.courbe(
            [q + X * 1.791 * s - Z * 0.35, q + X * 1.791 * s, q + X * s * 1.791 + 0.541 * Y],
            0.032,
            NOYER,
            GRAVURE,
        )
        a = q + X * 1.79 * s + Y * 0.521
        m.fut(a - 0.345 * Z, a, 0.024, 0.026, CHENE, BOIS)
    m.taille_douce(q, (3.768, 0.227, 0.157), CHENE, GRAVURE, k=0, coupe=0.024)
    m.fut(q - 0.096 * Z, q + 0.111 * Z, 0.602, 0.536, NOYER, GRAVURE, n=20)
    m.fut(q + Z * 0.103, q + 0.157 * Z, 0.49, 0.449, "456841", ÉMAIL, n=20)
    for s in (-1, 1):
        m.boule(q + X * s * 0.096 - Y * 0.079 + Z * 0.19, (0.169, 0.197, 0.09), "d34e2b", ÉMAIL, n=12, etages=8)
        guirlande(m, q + X * s * 0.492 + Z * 0.101, q + X * s * 1.748 + Z * 0.109, 0.12, rng, "fff0dd", True)
    m.courbe(
        [q + 0.064 * Y + 0.243 * Z, q + 0.192 * Y + Z * 0.222, q + 0.059 * X + 0.32 * Y + 0.177 * Z],
        (0.022, 0.02, 0.012),
        OR,
        LAITON,
    )
    feuille(m, q + Y * 0.192 + Z * 0.219, X * 0.231 + Y * 0.07, X * -0.025 + Y * 0.081, "b9d672")
    logis.lumiere(q + 1.087 * Z - X * 1.044 + Y * 0.590, "ffe0ad", 3.216, 0.32)


def signer(logis):
    """Tous les motifs sont dans le repère du volume actif et partent avec lui."""
    from random import Random

    rng = Random("comptoirs/" + logis.id)
    if logis.haut:
        escalier(logis, rng)
    elif logis.id == "armes-h":
        armes(logis)
    elif logis.id == "maison-ouest":
        faiences(logis)
    elif logis.id == "maison-verger":
        cidrerie(logis, rng)
    elif logis.id == "etable":
        fenil(logis, rng)
    else:
        raise ValueError(f"{logis.id} sans travail de métier")
