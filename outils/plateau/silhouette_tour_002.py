"""Tour du 002, silhouette extérieure de la V1 pour la vue depuis la lisière.

L012, L021, L022 décrivent en traduction les deux pointes et le relief.
sites.cjs place le parvis au nord-ouest. La courbure en hauteur, les
voussures de pierre et les cuivres patinés sont des propositions du décor.
Aucun sol, contact, passage, ni intérieur de la tour n'est installé ici.
"""

from math import cos, pi, sin, tau

from maillage import BLOC, CUIVRE, GRÈS, LAITON, V, X, Y, Z, melange

_C = V((2320, 0, 8220))
_F = -X * 0.6 - Z * 0.8
_U = X * 0.8 - Z * 0.6
_TRAVEES = 24


def _p(u, h, f):
    return _C + _U * u + Y * h + _F * f


def _fut(o):
    # Le dernier bandeau porte au plafond. Le creux de la frise laisse
    # passer les cornes en avant de la maçonnerie, même de trois quarts.
    profil = (
        # hauteur, rayon, teinte du pan sous cette arête
        (0, 119, None),
        (4, 119, "454756"),
        (7, 115.8, "616473"),
        (25, 115.8, "263345"),
        (27, 122, "242737"),
        (29, 125, "7f8286"),
        (32, 125, "59616d"),
        (33.5, 121, "b18655"),
        (38, 115, "404756"),
        (82, 115, "38435a"),
        (86, 122, "283447"),
        (87.5, 124, "af7843"),
        (91, 124, "565d71"),
        (92, 120, "b0ac91"),
        (94.5, 120, "303748"),
        (97, 125, "666e7d"),
        (100, 125, "87909a"),
    )
    n = 3 * _TRAVEES
    rayons = [_F * cos(tau * i / n) + _U * sin(tau * i / n) for i in range(n)]
    bas = [_C + r * profil[0][1] for r in rayons]
    for h, rayon, couleur in profil[1:]:
        haut = [_C + d * rayon + Y * h for d in rayons]
        for i in range(n):
            ton = melange(couleur, 0.983 + 0.089 * sin(2.4 * i + h * 0.448))
            o.face([bas[i - 1], haut[i - 1], haut[i], bas[i]], ton, BLOC)
        bas = haut
    for i in range(n):
        o.face([_C + Y * 100, bas[i], bas[i - 1]], "5a6171", BLOC)


def _arcade(o, i):
    # L'entrée de plain-pied est alignée sur (2245, 8120). Les autres
    # voussures sont des niches aveugles, en retrait du soubassement.
    a = tau * i / _TRAVEES
    f = _F * cos(a) + _U * sin(a)
    u = _U * cos(a) - _F * sin(a)
    largeur, h = (9.4, 14.5) if i == 0 else (7.2, 13)
    axes = (u, Y, -f)
    if i == 0:
        o.bloc(_C + f * 118.45 + Y * 9.5, (18.7, 19, 3.2), "171725", BLOC, axes)
    pas = 12 if i == 0 else 8
    avant = ()
    for k in range(-1, pas + 2):
        t = pi * (1 - min(1.0, max(0.0, k / pas)))

        def point(r, d):
            y = h + r * sin(t) if 0 <= k <= pas else 0
            return _C + f * d + Y * y + u * (r * cos(t))

        bord = (point(largeur, 114), point(largeur, 124.3), point(largeur + 3.3, 124.3), point(largeur + 3.3, 114))
        if k >= 0:
            ton = "b99665" if i == 0 else ("777985" if k % 2 else "8c8d93")
            for j, c in enumerate(("353949", ton, "4c5265")):
                o.face([avant[j], avant[j + 1], bord[j + 1], bord[j]], c, BLOC)
        avant = bord

    # Clé en saillie et dosseret commun aux deux baies.
    o.bloc(_C + f * 122 + Y * (h + largeur + 1.5), (3.4, 5.2, 5.9), "bb9159", BLOC, axes)
    a += pi / _TRAVEES
    f = _F * cos(a) + _U * sin(a)
    u = _U * cos(a) - _F * sin(a)
    o.bloc(_C + f * 119.5 + Y * 13.45, (5.8, 26.9, 10.8), "616b79", BLOC, (u, Y, -f))
    if min(i, _TRAVEES - 1 - i) < 4:
        return

    # Les nervures ne se poursuivent pas sous le grand relief de façade.
    for j, (y, r, w) in enumerate(((32, 122, 7), (43, 119, 3.3), (77, 119, 3.3), (87, 123, 6))):
        q = _C + Y * y
        bord = [
            q + f * 114 - u * w,
            q + f * (r - 1.4) - u * w,
            q + f * r,
            q + f * (r - 1.4) + u * w,
            q + f * 114 + u * w,
        ]
        if j:
            for k, c in enumerate(("36384b", "697387", "58637b", "353b50")):
                o.face([avant[k], bord[k], bord[k + 1], avant[k + 1]], c, BLOC)
        avant = bord


def _corne(o, signe):
    # Le repère V1 (2348,8110) est sur l'épaisseur de la corne est,
    # non sur l'axe du masque. Les pointes reprennent (±82,-137)
    # sur la coupe en plan. On distingue crête claire et dessous ambré.
    guides = (
        # tangente, élévation, saillie, rayon
        (22, 65, 113, 9.5),
        (44, 64.5, 111.5, 13.4),
        (65, 58, 93, 13.8),
        (79, 55, 81.2, 11.6),
        (91, 58, 77.4, 10.2),
        (99, 67, 82.4, 9.7),
        (100, 79, 100, 8.5),
        (94.5, 89.2, 120, 6.4),
        (87, 95.1, 132, 3.5),
        (82, 98.3, 137, 0.24),
    )
    axe, rayons = [], []
    for i in range(len(guides) - 1):
        a, b, d, e = (V(guides[k]) for k in (max(0, i - 1), i, i + 1, min(i + 2, len(guides) - 1)))
        for j in range(3):
            t = j / 3
            # Catmull-Rom en coordonnées locales, y compris pour le rayon.
            u, h, f, r = b + 0.5 * t * (d - a + t * (2 * a - 5 * b + 4 * d - e + t * (3 * (b - d) + e - a)))
            axe.append(_p(u * signe, h, f))
            rayons.append(r)
    u, h, f, r = guides[-1]
    axe.append(_p(u * signe, h, f))
    rayons.append(r)
    n = 12
    j = Y
    avant = ()
    for i, p in enumerate(axe):
        tangente = (axe[min(i + 1, len(axe) - 1)] - axe[max(0, i - 1)]).normalized()
        k = tangente.cross(j).normalized()
        j = k.cross(tangente)
        # Transport de la nervure le long du profil. Les viroles découpent
        # la naissance de la corne, sans empilement de cylindres coplanaires.
        rayon = rayons[i] * (1.095 if i in (4, 7, 10) else 1)
        bord = []
        for m in range(n):
            angle = tau * m / n
            point = p + (j * cos(angle) * 1.08 + k * sin(angle) * 0.9) * rayon
            bord.append(point)
        if i:
            for m in range(n):
                eclat = 0.79 + 0.39 * cos(tau * (m + 0.5) / n)
                c = "efd098" if i < 17 else "fff0c4"
                mat = GRÈS
                if i in (4, 7, 10):
                    c, mat = "74412e", CUIVRE
                elif i in (5, 8, 11):
                    c, mat = "d89b50", LAITON
                elif i < 4:
                    c, mat = "9a6043", CUIVRE
                b = (m + 1) % n
                o.face([avant[m], avant[b], bord[b], bord[m]], melange(c, eclat), mat)
        avant = bord
    o.face(bord, "ffebb8", GRÈS)


def _masque(o):
    """Relief bovin taillé en grands pans. Le mufle reste au-dessus de l'arc."""
    rangs = (
        # hauteur, demi-largeur, profondeur à la tempe, sur la joue puis au chanfrein
        (30.4, 9.5, 116, 132, 134),
        (33, 14.3, 119, 142, 144),
        (34.5, 15, 121, 142, 145),
        (35.8, 15.6, 123, 146, 148),
        (40.5, 16, 120, 146.5, 149),
        (44.5, 13.5, 118, 141, 146),
        (47.5, 15.5, 118, 135, 141),
        (53, 23.5, 114, 132, 140),
        (59, 27, 115, 131, 139),
        (63.5, 31, 112, 137, 142),
        (70.5, 29, 111, 130, 139),
        (76.5, 17, 114, 123, 130),
        (79.5, 7, 114, 116, 119),
    )
    tons = (
        "5b4947",
        "765449",
        "402d31",
        "875845",
        "b67c52",
        "774235",
        "94583e",
        "9c6041",
        "74473b",
        "b98352",
        "996448",
        "795042",
    )
    avant = ()
    for i, (h, w, dos, joue, centre) in enumerate(rangs):
        bord = [
            _p(-w, h, 107),
            _p(-w, h, dos),
            _p(-0.67 * w, h, joue),
            _p(-0.28 * w, h, centre - 1.7),
            _p(0, h, centre),
            _p(0.28 * w, h, centre - 1.7),
            _p(0.67 * w, h, joue),
            _p(w, h, dos),
            _p(w, h, 107),
        ]
        if i:
            for j in range(len(bord) - 1):
                c = melange(tons[i - 1], (0.32, 0.79, 1, 1.23)[min(j, 7 - j)])
                o.face([avant[j], bord[j], bord[j + 1], avant[j + 1]], c, CUIVRE)
        else:
            o.face(bord, "523733", CUIVRE)
        avant = bord
    o.face(bord[::-1], "ce9b60", CUIVRE)

    def eclat(s, milieu, contour, c, mat=CUIVRE):
        # Arêtes orientées vers l'extérieur sur les deux moitiés réfléchies.
        def m(p):
            x, y, z = p
            return _p(s * x, y, z)

        coeur = m(milieu)
        for k, point in enumerate(contour):
            a, b = m(contour[k - 1]), m(point)
            if (a - coeur).cross(b - coeur).dot(_F) < 0:
                a, b = b, a
            o.face([coeur, a, b], melange(c, 0.94 + 0.27 * sin(k * 1.916)), mat)
            # Rive sombre jusqu’au massif, visible en biais depuis le couloir forestier.
            da = _F * ((a - _C).dot(_F) - 101.5)
            db = _F * ((b - _C).dot(_F) - 101.5)
            o.face([b, a, a - da, b - db], melange(c, 0.47), mat)

    for s in (-1, 1):
        # Oreilles concaves sous les cornes, sourcil saillant, amande et naseau.
        eclat(
            s, (33, 50.5, 122), ((21, 53, 120), (32, 54, 126), (51, 49, 117), (38, 44.5, 118), (27, 46, 124)), "865036"
        )
        eclat(
            s, (20, 64.5, 141), ((7, 61, 138), (23, 68, 127), (31, 64, 117), (25, 61.5, 134), (14, 59, 137)), "dc9f62"
        )
        eclat(s, (18.7, 57, 136.5), ((10, 57, 136), (18, 60.2, 134), (26, 59, 122), (20, 54.3, 134)), "362f35")
        eclat(
            s,
            (18, 57.3, 137.3),
            ((14.6, 57, 136.7), (18, 58.8, 136.2), (22, 58.6, 134.3), (18, 56, 136.2)),
            "dc9952",
            LAITON,
        )
        eclat(
            s, (9.5, 39.9, 147.1), ((5.5, 38.5, 147.6), (7.5, 41.8, 147.2), (12.6, 41, 143.8), (12, 38, 145)), "382f36"
        )

    # Un seul losange de laiton sur le front rappelle les ouvrages d'Urbus.
    eclat(1, (0, 68, 145.7), ((0, 76.5, 130.6), (7.5, 67, 140), (0, 60.4, 140.4), (-7.5, 67, 140)), "f2bc6f", LAITON)


def installer(g):
    o = g.lot("Tour002_Lointaine", "Tour")
    _fut(o)
    for i in range(_TRAVEES):
        _arcade(o, i)
    _masque(o)
    for signe in (-1, 1):
        _corne(o, signe)
