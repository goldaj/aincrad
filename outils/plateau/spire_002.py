"""Spire orientale. Relief inventé pour le plateau 002, repère local d'Urbus.

La V1 réunit 16 triplets d'empreintes et n'impose aucune cote de sommet.
Les deux aiguilles qui chevauchent la voie de brume se rejoignent en hauteur.
Les appuis et les faces visibles sont émis par les mêmes triangles.
"""

from math import cos, hypot, sin, tau
from random import Random

from maillage import LIMBE, MOUSSE, PETALE, ROC, TRONC, V, X, Y, Z, melange

CENTRE = (4450.0, 5090.0)
# sites.cjs, poste spire 31, graine 2007 + 257 * 31, angle global déjà appliqué.
# X et Z relatifs puis trois profils (rayon, direction, rapport des axes).
_EMPREINTES = (
    (-21.08951, 24.50561, (4.5958, 0.9582, 0.8874), (3.4374, -0.0029, 0.6504), (2.0115, -0.0928, 0.9116)),
    (23.42594, 27.91990, (5.2231, 1.0217, 0.6276), (3.8561, 0.4640, 0.6169), (2.3731, -0.4930, 0.9327)),
    (-22.37280, -27.17293, (5.7209, 0.0306, 0.6045), (4.2266, -0.7284, 0.8014), (2.0331, -0.1889, 0.8117)),
    (17.53830, 11.92312, (4.7403, 0.2165, 0.7583), (3.3200, 0.3837, 0.8174), (2.5063, 1.0020, 0.7022)),
    (-19.17102, -17.57218, (5.9288, 0.0633, 0.8679), (3.6331, 0.1067, 0.9684), (2.4401, 1.0173, 0.8561)),
    (16.22084, -5.27953, (4.4954, 0.7797, 0.7171), (3.3589, 0.2373, 0.7533), (2.0110, 0.0169, 0.9585)),
    (-27.92392, 20.45432, (5.5470, 0.5350, 0.6520), (3.6158, -0.2948, 0.8897), (2.1807, 0.3087, 0.6881)),
    (16.79289, -5.79558, (5.7508, -0.0806, 0.9124), (3.8886, 0.2236, 0.7811), (2.0357, 0.6214, 0.7861)),
    (-33.22524, 18.66262, (4.4444, 0.7757, 0.9720), (3.5606, -0.0406, 0.6628), (2.5995, 0.2034, 0.8836)),
    (19.00232, 30.28372, (4.7242, 0.7707, 0.9907), (3.9700, -0.6673, 0.7639), (2.4281, 0.4214, 0.6904)),
    (-24.27581, 6.76915, (5.9452, 0.1439, 0.6096), (4.0354, 0.3813, 0.8616), (2.0486, 0.5237, 0.7199)),
    (27.02298, -2.86439, (4.8265, 1.0882, 0.6824), (3.9743, -0.4893, 0.6827), (2.4751, 0.8274, 0.8762)),
    (-26.38615, -9.77215, (5.5372, -0.4930, 0.9428), (3.4535, -0.2451, 0.9312), (2.4088, 0.9008, 0.6399)),
    (22.94114, 16.11720, (5.9522, 0.6880, 0.8437), (3.9262, 0.5739, 0.6297), (2.0140, -0.6896, 0.7851)),
    (-22.98368, 24.59509, (5.5154, -0.5507, 0.9298), (3.7847, -0.0958, 0.6718), (2.3475, -0.2897, 0.6191)),
    (19.18769, 11.61005, (5.4189, -0.5725, 0.8688), (3.7035, 0.2946, 0.7011), (2.3268, 0.7334, 0.6883)),
)
# Hauteur en mètres au-dessus de la terre locale et déport des racines.
# Les deux éventails ont leur plus haute dent en retrait du point de bifurcation.
_COTES = (12.8, 11.8, 16.9, 17.4, 27.8, 11.4, 13.3, 21.7, 7.7, 6.1, 14.4, 12.05, 22.7, 25.4, 18.3, 9.3)
_CIMES = (4, 13, 7, 14, 2, 10, 12, 11)


def sommets(g):
    """Points XYZ de réception en vol, dans l’ordre des huit têtes dégagées."""
    res = []
    for j in _CIMES:
        x, z = _EMPREINTES[j][:2]
        x, z = x + CENTRE[0], z + CENTRE[1]
        res.append((x, g.sol(x, z).y + _COTES[j], z))
    return res


def _normale(g, nom):
    # brume est parcourue depuis la mare, flanc depuis la spire.
    # L'orientation du demi-axe sortant se lit dans la trentaine de mètres voisine.
    chemin = g.carte.routes[nom]
    points = reversed(chemin) if nom == "brume" else iter(chemin)
    for x, z, *_ in points:
        dx, dz = x - CENTRE[0], z - CENTRE[1]
        d = hypot(dx, dz)
        if 28 < d < 43:
            s = 1 if nom == "brume" else -1
            return V((s * dz / d, 0, -s * dx / d))
    raise ValueError(f"Tracé incomplet au raccord de la spire, piste {nom}")


def _axe(a):
    return cos(a) * X + sin(a) * Z


def _triangle(o, c, a, b, d, ton, mousse=False):
    points = [a, b, d]
    o.face(points, ton, MOUSSE if mousse else ROC)
    c.face(points)


def _colerette(o, p, r, taille, fleur=False):
    """Petits buissons ouverts sur la lumière. Une nervure donne le pli de chaque feuille."""
    for k in range(7):
        a = k * 2.4 + r.uniform(-0.11, 0.11)
        u, w = _axe(a), _axe(a + tau / 4)
        longueur = r.uniform(0.53, 1.08) * taille
        base = p - Y * 0.067
        pointe = p + u * longueur * 0.69 + Y * longueur * r.uniform(0.22, 1.0)
        milieu = base.lerp(pointe, 0.48) + Y * 0.168 * longueur
        teinte = r.choice(("52853d", "729242", "426a3c", "87a348", "95ae4a"))
        for s in (-1, 1):
            bord = milieu + w * s * 0.126 * longueur - Y * 0.097 * longueur
            o.face(
                [base, bord, pointe, milieu][::s],
                melange(teinte, 1.0 + s * 0.117),
                LIMBE,
                vent=[1, 0.72, 0.28, 0.66][::s],
            )
    if fleur:
        for i in range(3):
            u = _axe(2.4 * i)
            centre = p + Y * taille * (0.68 + 0.21 * sin(i)) + u * taille * 0.31
            o.poutre(p - Y * 0.01, centre, 0.013, "55702e", TRONC)
            for k in range(5):
                t = _axe(tau * k / 5)
                bout = centre + t * 0.109 + Y * 0.057
                w = Y.cross(t) * 0.044
                o.face(
                    [centre, bout - w, bout + Y * 0.018 + t * 0.04, bout + w], ("f2bb4d", "f6e5bb", "e28964")[i], PETALE
                )


def _liane(o, p, w, r, taille):
    """Un bouquet à la tête de la faille et des rameaux inégalement retombants."""
    u = w.cross(Y)
    _colerette(o, p, r, r.uniform(0.48, 0.84))
    for j in (-1, 1):
        biais = r.uniform(0.09, 0.23)
        n = r.randint(6, 10)
        ancre = p - w * 0.24 - Y * 0.126
        ligne = [ancre, p + w * 0.16 + Y * 0.053]
        for k in range(n):
            t = (k + 1) / n
            q = (
                p
                + w * (0.23 + biais * t)
                + u * (0.128 * sin(4 * t + j) + j * (0.132 + biais * t))
                - Y * (taille * t * (1 if j < 0 else 0.569))
            )
            ligne.append(q)
            a = u * (0.24 if k % 2 else -0.24) + w * 0.134
            v = q + a - Y * (0.257 - 0.16 * t)
            b = w.cross(v - q).normalized() * (0.126 - 0.07 * t)
            o.face([q, q.lerp(v, 0.46) - b, v, q.lerp(v, 0.46) + b], "6c933e" if k % 3 else "417333", LIMBE)
        o.courbe(ligne, [0.037 * (1.0 - i / (n + 2)) + 0.006 for i in range(n + 2)], "5c6135", TRONC, n=4, cap=False)


def _lit(j, h, maitre):
    """Profil de résistance des couches. Une corniche sombre précède le banc dur."""
    if not maitre:
        return [
            (0.0, 1.09, "805645"),
            (0.16, 0.97, "a47651"),
            (0.49, 0.81, "be8759"),
            (0.59, 0.84, "8c5744"),
            (0.94, 0.74, "cc9864"),
            (1.0, 0.51, "d5a774"),
        ]
    # Les joints visibles au pied sont à taille humaine quelle que soit la flèche.
    a = 1.16 + 0.54 * sin(3.9 * j)
    b = max(0.344 + 0.061 * cos(2.1 * j), (a + 0.256) / h + 0.025)
    d = max(0.634 + 0.117 * sin(2.8 * j), b + 0.163)
    e = 0.79 + 0.08 * cos(4.4 * j)
    talon = 0.062 * cos(5.11 * j)
    bec = 0.097 * sin(1.84 * j)
    return [
        (0.0, 1.053, "7a5042"),
        (a * 0.47 / h, 1.016, "935e49"),
        (a * 0.81 / h, 0.914, "b87b4e"),
        (a / h, 0.938, "754936"),
        ((a + 0.256) / h, 0.967, "d2a66f"),
        (b, 0.827 + talon, "ae7047"),
        (b + 0.031, 0.751 + talon, "996043"),
        (b + 0.057, 0.821 + talon, "82513f"),
        (d - 0.079, 0.871, "bd8059"),
        (d, 0.709, "d29c71"),
        (d + 0.023, 0.704, "7d483d"),
        (d + 0.064, 0.847 + bec, "a06549"),
        (max(d + 0.11, e), 0.838 + bec, "cb8659"),
        (0.916, 0.772 + bec * 0.67, "b87b56"),
        (0.943, 0.81 + bec * 0.84, "965e44"),
        (0.977, 0.714 + bec * 0.67, "dfa16a"),
        (1.0, 0.596, "deb37a"),
    ]


def _piton(g, o, plantes, j, m, normales):
    dx, dz, *tailles = _EMPREINTES[j]
    r = Random(674503 + 173 * j + 4021 * m)
    rayon, angle, facteur = tailles[m]
    x = CENTRE[0] + dx + m * (-0.9 * cos(0.22) + 0.63 * sin(0.22))
    z = CENTRE[1] + dz + m * (-0.9 * sin(0.22) - 0.63 * cos(0.22))
    pied = g.sol(x, z)
    maitre = m == 0
    h = _COTES[j] * (1 if maitre else r.uniform(0.28, 0.65) if m == 1 else r.uniform(0.126, 0.296))
    # Les petits éclats se dégagent de la roche mère à la faveur d'un joint.
    # Le point de retombée des grandes têtes reste le centre de leur empreinte.
    u, w = _axe(angle), _axe(angle + tau / 4)
    renfort = _axe(angle + m * 2.35) * (0.89 * m)
    bord = 17 if maitre else 9
    # Faille longitudinale entre deux pans francs, plus fine au revers.
    coins = []
    clivage = r.randrange(bord)
    for k in range(bord):
        f = (k - clivage) % bord
        a = tau * (k + r.uniform(-0.135, 0.135)) / bord
        e = r.uniform(0.841, 1.022)
        if f == 0 or (maitre and f == 9):
            e *= 0.596 if f == 0 else 0.719
        v = (u * cos(a) + w * facteur * sin(a)) * e * rayon
        coins.append((v, r.uniform(-0.089, 0.096), f))
    largeur = V((dx, 0, dz)).normalized()
    devers = largeur * (-min(2.42, 0.101 * h)) + renfort
    # La route est taillée dans la masse et non masquée par un contact rectangulaire.
    # Projeter les piédroits sur le demi-plan réservé, puis réunir les deux épaules.
    racine = X * 0.0
    if j in (0, 6, 8, 14, 5, 7, 11):
        n = normales[0 if j in (0, 6, 8, 14) else 1]
        if j in (6, 8, 14):
            n = -n
        t = n.dot(pied - V((CENTRE[0], 0, CENTRE[1])))
        penetration = max(-n.dot(v) * 1.107 for v, _, _ in coins)
        racine = n * max(0.0, 3.38 + penetration - t - n.dot(devers))
    bas = pied + racine + devers
    sol = min(g.sol(bas.x + v.x, bas.z + v.z).y for v, _, _ in coins)
    dessous = min(sol, pied.y) - 0.91
    precedent = [V((bas.x + v.x, dessous, bas.z + v.z)) for v, _, _ in coins]
    fond = V((bas.x, dessous, bas.z))
    for k in range(bord):
        _triangle(o, g.appuis, fond, precedent[k - 1], precedent[k], "835743")
    niveaux = _lit(j, h, maitre)
    for idx, (t, ep, ton) in enumerate(niveaux):
        ligne = []
        # Réserver toute la hauteur des six premiers mètres, même sous la rive
        # la plus basse du pan oblique. Les deux piédroits ne bougent qu'au-dessus.
        voute = max(0.0, min(1.0, (t * h - 6.64) / 3.35))
        if idx == 0:
            deplacement = devers + racine
        else:
            deplacement = devers * (1.0 - t) + racine * (1.0 - voute) + renfort * t
        centre = pied + deplacement
        for k, (v, pente, f) in enumerate(coins):
            # Pendage diagonal cohérent sur les deux lèvres de la cassure.
            plan = pente * h * 0.24 - 0.093 * v.x - 0.07 * v.z
            alt = h * t + max(-0.19 * h, min(0.19 * h, plan)) * sin(t * tau * 0.5)
            if t == 1.0:
                alt = h
            decoupe = 0.048 * sin(0.723 * k + 7.13 * t + j) + 0.046 * cos(1.353 * k + 8.9 * t)
            if f == 0:
                decoupe += 0.085 * cos(t * 16.89 + j)
            if maitre:
                # Un même front d'érosion ouvre une joue et épargne l'autre.
                decoupe += 0.096 * sin(2.71 * j + tau * k / bord) * sin(t * tau * 0.5)
            q = centre + v * (ep + decoupe) + Y * alt
            ligne.append(q)
        for k, (v, _, f) in enumerate(coins):
            a, b, c, d = precedent[k], precedent[k - 1], ligne[k - 1], ligne[k]
            nuance = 0.69 if f in (0, 1) else 0.839 if f in (9, 10) else 1.0
            couleur = melange(ton, nuance * (1.0 + 0.135 * cos(2.41 * k + j) + 0.04 * sin(7 * k + 3 * idx)))
            herbe = idx == len(niveaux) - 1 and sin(j + 1.6 * k) > 0.65
            # Mêmes diagonales à l'affichage, sous les pieds et sous le surplomb.
            if (k + j + idx) % 2:
                _triangle(o, g.appuis, a, b, c, couleur, herbe)
                _triangle(o, g.appuis, c, d, a, melange(couleur, 1.061), herbe)
            else:
                _triangle(o, g.appuis, b, c, d, couleur, herbe)
                _triangle(o, g.appuis, d, a, b, melange(couleur, 0.949), herbe)
        if maitre and idx in (8, 12) and (j + idx) % 3:
            k = (clivage + 4 + idx) % bord
            p = ligne[k]
            v = coins[k][0].normalized()
            _liane(plantes, p, v, r, min(3.62, h * 0.231))
        precedent = ligne
    sommet = centre + Y * h
    for k in range(bord):
        mousse = maitre and (j % 3 != 1 or k % 5 > 1)
        _triangle(o, g.appuis, sommet, ligne[k], ligne[k - 1], melange("cea373", 1.0 + 0.072 * cos(k)), mousse)
        if maitre and k % 4 == j % 4:
            q = sommet.lerp(ligne[k], 0.849)
            if (q - sommet).length > 1.31:
                _colerette(plantes, q, r, r.uniform(0.36, 1.02), fleur=(k + j) % 5 == 0)


def _abords(g, o, plantes, normales):
    """Les six bouquets du dessin et leurs éclats de terre. Garder la piste dégagée."""
    r = Random(3534)
    for j in range(0, 16, 3):
        dx, dz = _EMPREINTES[j][:2]
        x = dx + 4 * cos(0.22) - 5 * sin(0.22)
        z = dz + 4 * sin(0.22) + 5 * cos(0.22)
        n = normales[0 if dx < 0 else 1]
        q = V((x, 0, z))
        if abs(q.dot(n)) < 4.4:
            q += n * (4.4 - abs(q.dot(n))) * (1 if q.dot(n) > 0 else -1)
        p = g.sol(CENTRE[0] + q.x, CENTRE[1] + q.z)
        _colerette(plantes, p, r, r.uniform(0.79, 1.19), True)
        for k in range(5):
            a = k * 2.39
            v = q + _axe(a) * r.uniform(0.56, 2.52)
            if abs(v.dot(n)) < 3.28:
                continue
            b = g.sol(CENTRE[0] + v.x, CENTRE[1] + v.z)
            if k % 2 == 0:
                _colerette(plantes, b, r, r.uniform(0.38, 0.74))
            rayon = r.uniform(0.231, 0.589)
            u, w = _axe(a) * rayon, _axe(a + tau / 4) * rayon * 0.631
            socle = []
            for i in range(6):
                t = tau * i / 6
                socle.append(b + (u * cos(t) + w * sin(t)) * r.uniform(0.79, 1.12) - Y * 0.136)
            saillie = b + Y * rayon * 0.671 + u * 0.247
            for i in range(6):
                _triangle(o, g.appuis, saillie, socle[i], socle[i - 1], r.choice(("bf8d5f", "bd8b5a", "ad764f")))
                _triangle(o, g.appuis, b - Y * 0.238, socle[i - 1], socle[i], "8b583f")


def installer(g):
    o = g.lot("GresSpire", "Spire")
    plantes = g.lot("SpirePlantes", "Spire")
    normales = (_normale(g, "brume"), _normale(g, "flanc"))
    for j in range(len(_EMPREINTES)):
        for m in range(3):
            _piton(g, o, plantes, j, m, normales)
    _abords(g, o, plantes, normales)
