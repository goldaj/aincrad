"""Rebord rocheux de Taran. Les deux rues passent à Y=3 sous la mesa.

L001 et L021 établissent la mesa évidée et l'arrivée par la forêt.
Le tracé, les 95 m et les portes viennent de bourgs.cjs et de la V1.
Les hauteurs, galeries, nervures de l'intrados et ornements sont proposés.
"""

from math import asin, cos, pi, sin, tau
from random import Random

from maillage import BLOC, BOIS, CUIVRE, GRÈS, LAITON, LAMPE, LIMBE, ROC, V, X, Y, Z, ÉMAIL, melange

_C = V((1160, 3, 7880))
_NORD = 1.5 * pi
_DEMI = 4.65
_ANGLE = asin(_DEMI / 90)
# Hauteur type, retrait de la face et ocre de la strate qui la précède.
# Les deux joints minces ne sont pas des cartes plaquées sur la roche.
_LITS = (
    (-0.13, 0.13, "916248"),
    (0.85, 0.28, "88583f"),
    (1.42, 0.05, "b67e50"),
    (2.59, 0.12, "c89262"),
    (2.73, 0.20, "f1ca8c"),
    (3.88, 0.42, "b68156"),
    (4.11, 0.45, "73503e"),
    (4.43, -0.23, "7a4e39"),
    (6.42, -0.12, "bd8a58"),
    (6.77, 0.04, "b0764a"),
    (8.94, 0.22, "cb9965"),
    (9.63, 0.18, "ba784b"),
    (10.02, 0.06, "946044"),
    (12.52, -0.05, "b98353"),
    (12.65, 0.11, "d99f68"),
    (12.94, 0.58, "7f5039"),
    (13.33, -0.23, "80543b"),
    (15.24, -0.28, "c88752"),
    (17.59, 0.05, "bf8453"),
    (19.34, 0.21, "b57b4e"),
    (19.60, 0.14, "e7ba76"),
    (20.28, -0.13, "915e3c"),
    (22.74, -0.20, "c99661"),
    (23.81, 0.24, "b58354"),
    (24.13, 0.45, "815740"),
    (24.68, -0.16, "916644"),
)


def _joint(o, appuis, points, c, mat=ROC):
    # Même diagonale au rendu et à l'atterrissage, y compris sur les pans gauches.
    for i in range(2, len(points)):
        t = [points[0], points[i - 1], points[i]]
        o.face(t, c, mat)
        appuis.face(t, "ffffff")


def _sommet(a):
    return 26.65 + 1.49 * cos(3 * a - 0.23) + 0.78 * sin(5 * a + 0.9) + 0.49 * cos(11 * a) + 0.23 * sin(21 * a)


def _profil(a, ouverture=None):
    """Coupe d'une assise à l'autre, de la ville à la forêt."""
    pivot = min((0, _NORD, tau), key=lambda t: abs(a - t))
    angle = a - pivot
    radiale = X * cos(a) + Z * sin(a)
    face = X * cos(pivot) + Z * sin(pivot)
    lateral = Z * cos(pivot) - X * sin(pivot)
    t = min(1.0, max(0.0, (abs(angle) - 0.073) / 0.123))
    t = t * t * (3 - 2 * t)
    sommet = _sommet(a)
    pli = 0.68 * sin(7 * a - 0.39) + 0.48 * sin(13 * a) + 0.26 * sin(23 * a + 1.23)
    faille = 0.295 * sin(29 * a + 0.54) + 0.195 * sin(47 * a - 0.693) + 0.093 * cos(71 * a)
    u = 90 * sin(angle)
    cotes = []
    for s in (-1, 1):
        plat = 94.24 if s == 1 else 85.88
        bord = []
        if ouverture is not None:
            bord.append(_C + face * plat + lateral * u + Y * ouverture)
        for h, retrait, _ in _LITS:
            if ouverture is not None and h < 10:
                continue
            # Au droit des portails les parois s'aplatissent sur une assise taillée.
            # L'ondulation reprend au-dessus des clés, sans changer l'axe des rues.
            k = max(t, min(1.0, max(0.0, (h - 10.02) / 5.7)))
            bruit = faille + 0.229 * sin(17 * a + 0.71 * h + s) + 0.113 * sin(43 * a + 0.84 * h)
            relief = retrait + bruit
            rayon = min(94.99, max(85.26, 90 + s * (4.03 - relief)))
            y = h if h < 0 else h + (sommet - 26.65) * max(0, (h - 10.02) / 16.63)
            if h > 0:
                y += k * (pli * sin(h * 0.244) + 0.374 * sin(19 * a + 0.383 * h)) * min(1, h / 3, (26 - h) / 4.3)
            q = (face * plat + lateral * u).lerp(radiale * rayon, k)
            bord.append(_C + q + Y * y)
        bord.append(_C + radiale * (90 + s * (3.46 - 0.52 * faille)) + Y * (sommet - 0.71 + 0.121 * sin(22 * a + s)))
        cotes.append(bord)
    chemin = [
        cotes[0][-1],
        _C + radiale * (87.52 + 0.147 * sin(25 * a)) + Y * (sommet - 0.083 + 0.106 * sin(27 * a)),
        _C + radiale * 89.41 + Y * (sommet + 0.049 * sin(24 * a)),
        _C + radiale * 91.64 + Y * (sommet + 0.034 * cos(17 * a)),
        _C + radiale * (92.63 + 0.176 * sin(34 * a)) + Y * (sommet + 0.112 * sin(38 * a)),
        cotes[1][-1],
    ]
    return a, cotes, chemin


def _relier(o, appuis, gauche, droite, baie=False):
    a, ga, c = gauche
    b, dr, d = droite
    for j in (0, 1):
        r, s = ga[j], dr[j]
        decal = len(_LITS) + 1 - len(r)
        for i in range(1, len(r)):
            k = i + decal
            teinte = _LITS[k][2] if k < len(_LITS) else "a88b53"
            nuance = 0.87 + 0.15 * sin(11 * a + 1.17) + 0.091 * sin(43 * b + 0.47 * k + j) + 0.08 * cos(71 * b - j)
            if not j:
                nuance *= 1.073
            if k in (4, 14, 20):
                nuance *= 0.875 + 0.24 * sin(9 * a + 0.87 * k)
            if not j and baie and k in (10, 18):
                if _retrait(o, appuis, [r[i - 1], s[i - 1], s[i], r[i]], (a + b) / 2, sin(a * 11 + k) > 0):
                    continue
            points = [r[i - 1], r[i], s[i], s[i - 1]]
            _joint(o, appuis, points if j else points[::-1], melange(teinte, nuance))
    for k, ton in enumerate(("a0a054", "96a052", "99934e", "849246", "a39651")):
        nuance = 1 + 0.144 * sin(16 * b - k) + 0.141 * cos(6 * a + 0.3 * k)
        _joint(o, appuis, [c[k], d[k], d[k + 1], c[k + 1]], melange(ton, nuance), LIMBE)


def _portail(g, o, roche, a):
    """Les parements raccordent l'intrados à la paroi taillée aux deux bouts."""
    nord = a == _NORD
    hauteur, fleche = (4.11, 3.54) if nord else (3.88, 3.95)
    f = X * cos(a) + Z * sin(a)
    u = Z * cos(a) - X * sin(a)
    axes = (u, Y, -f)
    patine = "34736c" if nord else "446678"
    pierre = "ceb079" if nord else "d6aa70"
    appuis = g.appuis

    def p(x, y, d):
        return _C + u * x + Y * y + f * d

    def bloc(x, y, d, w, h, ep, c, mat, porteur=False):
        q = p(x, y, d)
        o.bloc(q, (w, h, ep), c, mat, axes)
        if porteur:
            appuis.bloc(q, (w, h, ep), "ffffff", axes=axes)

    guide = []
    avant = None
    pas = 16
    for i in range(pas + 1):
        angle = pi * (i / pas - 0.5)
        x = _DEMI * sin(angle)
        y = hauteur + fleche * cos(angle)
        # Chaque voussoir prolonge exactement une colonne de la coque.
        apres = _profil(a + asin(x / 90), y)
        if avant is not None:
            _relier(roche, appuis, avant, apres)
        guide.append((x, y, sin(angle), cos(angle)))
        avant = apres
    for i in range(1, 6):
        y = hauteur * (1 - i / 5) - (0.13 if i == 5 else 0)
        guide.insert(0, (-_DEMI, y, -1, 0))
        guide.append((_DEMI, y, 1, 0))

    def pose(indice, largeur, d):
        x, y, v, w = guide[indice]
        return p(x + v * largeur, y + w * largeur, d)

    for i in range(1, len(guide)):
        # Joints des claveaux, bandeau de céramique et dosseret en grès.
        for s, plan in ((-1, 85.88), (1, 94.24)):
            c = melange(pierre, 0.89 + 0.12 * cos(i * 2.15))
            profil = (
                (0, 0),
                (0, 0.257),
                (0.116, 0.39),
                (0.32, 0.39),
                (0.37, 0.303),
                (0.96, 0.303),
                (1.054, 0.201),
                (1.26, 0.19),
                (1.26, -0.032),
            )
            couleurs = ("85603e", "d7a268", patine, "a87742", c, "8c643e", "d0a165", "966c49")
            for j, ton in enumerate(couleurs):
                e, saillie = profil[j]
                q, autre = profil[j + 1]
                d1, d2 = plan + s * saillie, plan + s * autre
                face = [pose(i - 1, e, d1), pose(i - 1, q, d2), pose(i, q, d2), pose(i, e, d1)]
                _joint(o, appuis, face[::s], ton, ÉMAIL if j == 2 else GRÈS)
        # Le cintre est sans marche. Une seule peau pour le passage et les appuis.
        trav = (85.88, 87.32, 89.17, 90.88, 92.61, 94.24)
        for k in range(len(trav) - 1):
            d1, d2 = trav[k : k + 2]
            c = melange("a27650", 0.804 + 0.141 * cos(3.21 * i + 1.94 * k))
            _joint(o, appuis, [pose(i - 1, 0, d1), pose(i - 1, 0, d2), pose(i, 0, d2), pose(i, 0, d1)], c, BLOC)
        if 5 < i <= 5 + pas:
            for d in (87.32, 92.61):
                profil = ((0, -0.247), (-0.177, -0.11), (-0.177, 0.11), (0, 0.247))
                for k, ton in enumerate(("836143", pierre, "805739")):
                    e, s1 = profil[k]
                    q, s2 = profil[k + 1]
                    _joint(
                        o,
                        appuis,
                        [pose(i - 1, e, d + s1), pose(i - 1, q, d + s2), pose(i, q, d + s2), pose(i, e, d + s1)],
                        ton,
                        GRÈS,
                    )

    for s in (-1, 1):
        # Deux bornes de la V1 adossées aux piédroits intérieurs, hors du gabarit.
        x = s * 5.40
        for y0, y1, r0, r1, c, mat in (
            (-0.08, 0.30, 0.547, 0.527, "78533f", BLOC),
            (0.30, 0.51, 0.527, 0.41, "dfbe85", GRÈS),
            (0.51, 1.63, 0.39, 0.32, pierre, GRÈS),
            (1.63, 1.78, 0.36, 0.42, "87563b", CUIVRE),
            (1.78, 2.01, 0.414, 0.389, patine, ÉMAIL),
            (2.01, 2.09, 0.406, 0.405, "d29c50", LAITON),
            (2.09, 2.34, 0.402, 0.221, patine, ÉMAIL),
        ):
            q, v = p(x, y0, 85.59), p(x, y1, 85.59)
            o.fut(q, v, r0, r1, c, mat, 10)
            appuis.fut(q, v, r0, r1, "ffffff", n=10)
        for d in (87.32, 92.61):
            bloc(s * 4.604, hauteur - 0.111, d, 0.329, 0.227, 0.684, "c39866", GRÈS, True)
            bloc(s * 4.616, hauteur - 0.338, d, 0.197, 0.23, 0.47, patine, ÉMAIL, True)
            bloc(s * 4.565, hauteur - 0.651, d, 0.18, 0.401, 0.267, "ffc26d", LAMPE)
            bloc(s * 4.607, hauteur - 0.891, d, 0.256, 0.083, 0.34, "986241", CUIVRE)

    # Disque émaillé suspendu à la clé. Feuilles de la forêt au nord,
    # rayons de la rosace de la route du labyrinthe sur la sortie orientale.
    for s, plan in ((-1, 85.88), (1, 94.24)):
        y = hauteur + fleche + 0.941
        q = p(0, y, plan)
        m = f * s
        o.fut(q - m * 0.13, q + m * 0.424, 0.689, 0.624, "af7542", CUIVRE, 16)
        o.fut(q + m * 0.41, q + m * 0.473, 0.552, 0.527, patine, ÉMAIL, 16)
        appuis.fut(q, q + m * 0.454, 0.665, 0.58, "ffffff", n=12)
        nombre = 5 if nord else 8
        for k in range(nombre):
            t = k * tau / nombre
            v = u * sin(t) + Y * cos(t)
            w = (u * cos(t) - Y * sin(t)) * (0.101 if nord else 0.073)
            centre = q + m * 0.482
            a1 = centre + v * 0.269
            bout = centre + v * 0.476
            nerf = a1 + m * 0.097
            o.face([centre, a1 - w, bout, nerf][::s], "f8cc77", LAITON)
            o.face([centre, nerf, bout, a1 + w][::s], "d99042", LAITON)
        o.fut(q + m * 0.47, q + m * 0.594, 0.149, 0.109, "e2a353", LAITON, 10)


def _retrait(o, appuis, cadre, a, variante):
    """Prendre la place d'un pan de roche pour une petite baie de la paroi."""
    v = X * cos(a) + Z * sin(a)
    u = Z * cos(a) - X * sin(a)
    bas = max(cadre[0].y, cadre[1].y) + 0.167
    haut = min(cadre[2].y, cadre[3].y) - 0.165
    x = min(abs((q - _C).dot(u)) for q in cadre) * 0.756
    if haut - bas < 1.17 or x < 0.88:
        return False
    centre = _C + v * 85.78 + Y * ((haut + bas) * 0.5 - _C.y)
    h = (haut - bas) * 0.5

    def contour(p, largeur, demi):
        return [p + u * (s * largeur) + Y * (t * demi) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]

    for b, c in (
        (contour(centre, x, h), "ddb783"),
        (contour(centre + v * 0.117, x - 0.155, h - 0.117), "b58656"),
        (contour(centre + v * 0.878, x - 0.155, h - 0.117), "76543c"),
    ):
        for i in range(4):
            _joint(o, appuis, [cadre[i - 1], cadre[i], b[i], b[i - 1]], melange(c, 1.19 if i == 1 else 0.928), GRÈS)
        cadre = b
    _joint(o, appuis, cadre, "405653" if variante else "523e37", BOIS)
    bois = "774a32" if variante else "53372d"
    for j in (-1, 0, 1):
        p = centre + u * (j * x * 0.573) + v * 0.841
        o.bloc(p, (0.103, 2 * h - 0.205, 0.12), bois, BOIS, (u, Y, -v))
    barre = centre + v * 0.293 - Y * (h * 0.436)
    o.bloc(barre, (2 * x - 0.237, 0.119, 0.128), bois, BOIS, (u, Y, -v))
    for j in range(-3, 4):
        p = barre + u * (j * x * 0.218) - Y * (h * 0.254)
        o.bloc(p, (0.047, h * 0.504, 0.054), "995931", BOIS, (u, Y, -v))
    if variante:
        o.bloc(centre + v * 0.727 + Y * (h * 0.483), (0.237, 0.223, 0.109), "eea557", LAMPE, (u, Y, -v))
    return True


def _herbe(o, appuis, gauche, droite, r):
    # La bande médiane, entre les rayons 88.4 et 91.6, reste nue.
    # Chaque ancrage est interpolé sur une arête de la crête portante.
    a, c, d = gauche[0], gauche[2], droite[2]
    k = 1 if r.random() < 0.45 else 4
    q = c[k].lerp(d[k], r.uniform(0.27, 0.73))
    if r.random() < 0.35:
        profil = []
        p = q + Y * r.uniform(0.19, 0.385)
        for j in range(6):
            t = a + tau * j / 6
            v = (X * cos(t) + Z * sin(t)) * r.uniform(0.231, 0.495)
            profil.append((q + v - Y * 0.298, p + v * 0.72 + Y * r.uniform(-0.141, -0.063)))
        for j, (bas, haut) in enumerate(profil):
            b, h = profil[j - 1]
            _joint(o, appuis, [b, h, haut, bas], "856742")
            _joint(o, appuis, [p, haut, h], "bb9a64")
    for j in range(r.randrange(4, 8)):
        p = c[k].lerp(d[k], r.uniform(0.115, 0.892)) - Y * 0.028
        ton = r.choice(("94a34d", "b8b658", "6e8d42", "bdad68"))
        for touffe in range(4):
            t = j + 2.42 * touffe + r.random()
            v = X * cos(t) + Z * sin(t)
            n = (Z * cos(t) - X * sin(t)) * r.uniform(0.024, 0.058)
            bout = p + Y * r.uniform(0.16, 0.457) + v * r.uniform(0.08, 0.291)
            o.face([p - n, p + n, bout], ton, LIMBE, tons=[melange(ton, 0.48), melange(ton, 0.63), ton])


def installer(g):
    roche = g.lot("TaranEnceinte_Paroi", "Taran")
    portes = g.lot("TaranEnceinte_Portes", "Taran")
    r = Random(260032)
    for a, b, n in ((0, _NORD, 88), (_NORD, tau, 28)):
        _portail(g, portes, roche, a)
        gauche = _profil(a + _ANGLE)
        for i in range(n):
            j = i + 1
            coupe = j if j == n else j + 0.125 * sin(2.42 * j) + 0.089 * sin(0.82 * j)
            angle = a + _ANGLE + coupe * (b - a - 2 * _ANGLE) / n
            droite = _profil(angle)
            # Des ouvertures groupées près des maisons, entrecoupées de longs pans nus.
            baie = i in (5, 6, 7, 16, 17, 28, 29, 30, 31, 45, 46, 57, 58, 66, 67, 68, 77, 78)
            _relier(roche, g.appuis, gauche, droite, baie)
            _herbe(roche, g.appuis, gauche, droite, r)
            gauche = droite
