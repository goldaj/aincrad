"""Petite salle haute d'Urbus (002 V1, nef). X est, Z sud, Y altitude en mètres.

L006, L013 et C036 pour la vue vers l'arche. Escaliers et positions d'après
interieurs.json. Le décor intérieur et les choix de construction sont proposés.
Principe d'arc entre deux profils étudié sur https://cgian.com/blender-arch/.
"""

from math import ceil, cos, pi, sin

from maillage import X, Y, Z, BLOC, BOIS, CHAUX, CUIVRE, GRÈS, LAITON, LAMPE, PLEIN, ÉMAIL, melange
from urbus_plan import lire, local

PIERRE = "d1aa79"
IVOIRE = "f1d6a5"
TERRE = "b47c53"
BRONZE = "b67b45"
OR = "e9bf69"
PIN = "74503e"
NOYER = "4e3431"
CIEL = "598e99"
NUIT = "28475f"
JADE = "45817d"
CRAIE = "f0dcb9"


def _p(x, y, z):
    return X * x + Y * y + Z * z


def _solide(o, a, b, demi, ep, ton, mat):
    """Prisme, bord supérieur entre a et b, épaisseur mesurée verticalement."""
    if (b - a).cross(demi).y < 0:
        demi = -demi
    haut = [a - demi, b - demi, b + demi, a + demi]
    bas = [p - Y * ep for p in haut]
    o.face(haut, ton, mat)
    o.face(bas[::-1], ton, mat)
    for i in range(4):
        o.face([bas[i - 1], bas[i], haut[i], haut[i - 1]], ton, mat)


def _boite(o, appuis, p, taille, ton, mat):
    o.bloc(p, taille, ton, mat)
    appuis.bloc(p, taille, "ffffff")


def _arc(o, p, u, r, h, large, ep, n=15):
    """Arc surbaissé à claveaux. L'axe u est horizontal dans le plan de la face."""
    axe = u.cross(Y)
    for i in range(n):
        cle = i == n // 2
        a, b = pi * (i + 0.008) / n, pi * (i + 0.992) / n

        def bord(t, d):
            return p + u * ((r + d) * cos(t)) + Y * ((h + d) * sin(t))

        d = large * (1.42 if cle else 1)
        cadre = [bord(a, 0), bord(a, d), bord(b, d), bord(b, 0)]
        ton = OR if cle else (PIERRE if i % 3 == 1 else IVOIRE)
        dos = [q - axe * (ep * 0.5) for q in cadre]
        face = [q + axe * (ep * (0.73 if cle else 0.5)) for q in cadre]
        o.face(face, ton, GRÈS)
        o.face(dos[::-1], ton, GRÈS)
        for j in range(4):
            o.face([dos[j - 1], dos[j], face[j], face[j - 1]], melange(ton, 0.84), GRÈS)


def _rose(o, p, u, v, r, n):
    """Rosace découpée dans le parement, les axes u × v visent le promeneur."""
    normale = u.cross(v)
    for i in range(2 * n):
        a, b = i * pi / n, (i + 1) * pi / n
        d = u * cos(a) + v * sin(a)
        e = u * cos(b) + v * sin(b)
        teinte = NUIT if i % 2 else JADE
        o.face([p, p + d * r, p + e * r], teinte, ÉMAIL)
        o.face([p + d * r, p + d * (r * 1.074), p + e * (r * 1.074), p + e * r], OR, LAITON)
        if i % 2:
            continue
        t = p + normale * 0.004
        cote = normale.cross(d) * (r * 0.153)
        pied, pointe = t + d * (r * 0.14), t + d * (r * 0.94)
        q = t + d * (r * 0.59)
        o.face([pied, q - cote, pointe], IVOIRE, GRÈS)
        o.face([pied, pointe, q + cote], OR, LAITON)
    o.fut(p - normale * 0.008, p + normale * 0.014, r * 0.181, r * 0.155, OR, LAITON, n)


def _murs(o, appuis):
    # Le parement extérieur occupe les quatorze premiers centimètres.
    # La salle haute doit laisser 36 cm jusqu'au pied du visiteur en x=34.
    for s in (-1, 1):
        _boite(o, appuis, _p(43, 8.6, s * 6.784), (18.72, 11.32, 0.17), CRAIE, CHAUX)
        for h, ep, col in ((3.48, 0.91, TERRE), (4.013, 0.135, IVOIRE), (12.967, 0.226, PIERRE)):
            o.bloc(_p(43, h, s * 6.628), (18.68, ep, 0.164), col, GRÈS)
    _boite(o, appuis, _p(52.273, 8.6, 0), (0.182, 11.32, 13.42), "dfc5a0", CHAUX)
    for y0, y1, demi in ((2.95, 7.50, 2.10), (7.50, 11.76, 0), (11.76, 13.55, 1.32), (13.55, 14.26, 0)):
        for s in (-1, 1) if demi else (0,):
            largeur = 6.72 - demi if s else 13.44
            p = _p(33.654, (y0 + y1) / 2, s * (6.72 + demi) / 2)
            o.bloc(p, (0.034, y1 - y0, largeur), "ecd4aa", CHAUX)
    # Appui continu sous la baie, y compris devant le vide de l'étage.
    for s in (-1, 1):
        appuis.bloc(_p(33.56, 5.225, s * 4.405), (0.112, 4.55, 4.61), "ffffff")
        o.bloc(_p(33.737, 5.23, s * 2.223), (0.25, 4.55, 0.243), PIERRE, GRÈS)
        for h in (3.17, 7.43):
            o.bloc(_p(33.764, h, s * 2.23), (0.346, 0.21, 0.32), IVOIRE, GRÈS)
    appuis.bloc(_p(33.56, 10.88, 0), (0.112, 6.76, 13.42), "ffffff")
    o.bloc(_p(33.659, 7.597, 0), (0.239, 0.193, 4.234), PIN, BOIS)
    o.bloc(_p(33.787, 7.608, 0), (0.066, 0.049, 4.246), OR, LAITON)
    _arc(o, _p(33.712, 7.51, 0), -Z, 2.10, 1.57, 0.236, 0.188, 17)
    _rose(o, _p(33.679, 8.144, 0), -Z, Y, 0.601, 7)
    # Panneaux azur des travées, alignés sur les ouvertures latérales.
    for s in (-1, 1):
        for i in range(4):
            x = 43 + (i - 1) * 3.38
            p = _p(x, 10.24, s * 6.66)
            u = -s * X
            o.bloc(p, (1.72, 4.19, 0.101), NUIT, ÉMAIL)
            for k in (-1, 1):
                o.bloc(p + u * (k * 0.917), (0.159, 4.27, 0.19), PIERRE, GRÈS)
            for k in (-1, 0, 1):
                t = p + Y * (k * 1.307) - Z * (s * 0.063)
                a, b = u * 0.723, Y * 0.64
                o.face([t - b, t + a, t + b, t - a], CIEL if (i + k) % 2 else JADE, ÉMAIL)
                _rose(o, t - Z * (s * 0.014), u, Y, 0.294, 6)
            _arc(o, _p(x, 12.32, s * 6.58), u, 0.847, 0.52, 0.144, 0.196, 9)


def _voute(o, appuis):
    # Intrados d'un seul tenant, avec doubleaux, bandeau bleu et clefs.
    def profil(x, i):
        a = i * pi / 20
        return _p(x, 13.281 + 0.907 * sin(a), 6.717 * cos(a))

    travees = (33.65, 36.87, 40.09, 43.36, 46.74, 50.12, 52.22)
    for i in range(20):
        a, b = profil(travees[0], i), profil(travees[-1], i)
        c, d = profil(travees[-1], i + 1), profil(travees[0], i + 1)
        appuis.face([d, c, b, a], "ffffff")
        for j, (x0, x1) in enumerate(zip(travees, travees[1:])):
            fond = NUIT if i in (9, 10) else ("e8c599" if (i // 2 + j) % 2 else "edd2a6")
            o.face([profil(x0, i + 1), profil(x1, i + 1), profil(x1, i), profil(x0, i)], fond, CHAUX)
    # Une moulure continue par doubleau. Les facettes adjacentes se
    # rejoignent sur le même profil sans multiplier les abouts de poutres.
    moulure = [
        X * dx + Y * dy
        for dx, dy in (
            (-0.121, 0.011),
            (-0.121, -0.109),
            (-0.091, -0.164),
            (-0.037, -0.164),
            (0.037, -0.164),
            (0.091, -0.164),
            (0.121, -0.109),
            (0.121, 0.011),
        )
    ]
    for x in travees[1:-1]:
        for i in range(20):
            a, b = profil(x, i), profil(x, i + 1)
            for k, (u, v) in enumerate(zip(moulure, moulure[1:])):
                ton = (NOYER, PIN, NOYER, OR, NOYER, PIN, NOYER)[k]
                o.face([a + u, b + u, b + v, a + v], ton, LAITON if k == 3 else BOIS)
        for s in (-1, 1):
            o.bloc(_p(x, 13.139, 6.53 * s), (0.48, 0.265, 0.419), PIERRE, GRÈS)
    for s in (-1, 1):
        o.bloc(_p(42.935, 14.119, s * 1.038), (18.56, 0.094, 0.098), OR, LAITON)
    for x0, x1 in zip(travees, travees[1:]):
        _rose(o, _p((x0 + x1) / 2, 14.128, 0), X, Z, 0.708, 7)


def _balustre(o, appuis, a, b):
    # La main courante et les montants ont une seule surface d'arrêt continue.
    trajet = b - a
    n = trajet.cross(Y).normalized()
    _solide(appuis, a + Y * 1.027, b + Y * 1.027, n * 0.042, 1.077, "ffffff", PLEIN)
    o.poutre(a + Y * 0.98, b + Y * 0.98, 0.106, NOYER, BOIS, 0.127)
    o.poutre(a + Y * 0.884, b + Y * 0.884, 0.044, OR, LAITON, 0.092)
    o.poutre(a + Y * 0.144, b + Y * 0.144, 0.106, PIN, BOIS, 0.096)
    nb = max(1, ceil(trajet.length / 1.26))
    for i in range(nb + 1):
        p = a + trajet * (i / nb)
        o.bloc(p + Y * 0.482, (0.093, 1.038, 0.093), PIN, BOIS)
        for h in (0.214, 0.793):
            o.bloc(p + Y * h, (0.121, 0.073, 0.121), BRONZE, CUIVRE)
        if i in (0, nb):
            o.fut(p + Y * 1.015, p + Y * 1.105, 0.096, 0.056, OR, LAITON, 7)
        if i == nb:
            continue
        m = p + trajet * (0.5 / nb)
        d = trajet * (0.346 / nb)
        # Chaque losange épouse la pente, les barres restent verticales.
        for s in (-1, 1):
            t = m + d * s + Y * 0.509
            o.poutre(m + Y * 0.168, t, 0.043, BRONZE, CUIVRE)
            o.poutre(t, m + Y * 0.897, 0.043, BRONZE, CUIVRE)
        o.poutre(m + Y * 0.176, m + Y * 0.89, 0.038, OR, LAITON)
        o.fut(m + Y * 0.509 - n * 0.047, m + Y * 0.509 + n * 0.047, 0.091, 0.091, JADE, ÉMAIL, 7)


def _volee(o, appuis, a, b, large, n, retour):
    d = b - a
    u = (d - Y * d.y).normalized()
    lateral = u.cross(Y)
    pas = d / n
    giron = pas.dot(u)
    # La capsule suit le plan exact des nez de marche entre les paliers.
    # Les joues descendent sous les contremarches sur toute la volée.
    _solide(appuis, a, b, lateral * (large / 2), 0.317, "ffffff", PLEIN)
    _solide(o, a - Y * 0.018, b - Y * 0.018, lateral * (large / 2), 0.303, TERRE, BLOC)
    for i in range(n):
        p = a + pas * i + Y * pas.y + u * (0.5 * giron)
        ton = melange(PIERRE, 1 + 0.061 * sin(i * 7.121))
        o.bloc(p - Y * 0.096, (giron, 0.192, large), ton, GRÈS)
        # Nez, contre-filet en laiton et cabochons latéraux.
        v = p - u * (0.5 * giron)
        o.bloc(v + u * 0.036 - Y * 0.029, (0.119, 0.063, large + 0.025), IVOIRE, GRÈS)
        o.bloc(v + u * 0.111 + Y * 0.003, (0.019, 0.009, large - 0.123), BRONZE, CUIVRE)
        if i % 2 == 0:
            for s in (-1, 1):
                o.bloc(p + lateral * (s * (large / 2 - 0.112)) + Y * 0.003, (0.106, 0.009, 0.106), JADE, ÉMAIL)
    for s in (-1, 1):
        v = lateral * (s * (large / 2 + 0.064))
        _solide(o, a + v + Y * 0.082, b + v + Y * 0.082, lateral * 0.079, 0.461, PIERRE, GRÈS)
        o.poutre(a + v + Y * 0.082, b + v + Y * 0.082, 0.045, OR, LAITON, 0.134)
        # Au départ, libérer l'arrivée transversale. Sur la première
        # volée elle vient du nord, sur la seconde elle vient du sud.
        libre = s < 0
        debut = a + d * (1.09 / abs(d.x)) if libre else a
        fin = b - d * (1.09 / abs(d.x)) if libre else b
        _balustre(o, appuis, debut + v, fin + v)
    if not retour:
        # Socle maçonné de la volée basse. Evite les culs-de-sac sous la pente.
        for lot in (o, appuis):
            for s in (-1, 1):
                bord = Z * (s * 0.784)
                coins = [a + bord - Y * 0.04, b + bord - Y * 4.04, b + bord - Y * 0.13]
                lot.face(coins if s > 0 else coins[::-1], "ae7958", BLOC)
            lot.bloc(b - Y * 2.114, (0.12, 3.8, 1.568), TERRE, BLOC)
        for i in range(4):
            q = a + X * (3.52 + 2.123 * i) + Y * 0.126 - Z * 0.796
            h = 0.389 + i * 0.499
            o.bloc(q + Y * (h / 2), (1.618, h, 0.064), PIN, BOIS)
            o.bloc(q + Y * (h / 2) - Z * 0.041, (1.485, h - 0.106, 0.057), JADE, ÉMAIL)
            if i:
                _rose(o, q + Y * (h / 2) - Z * 0.081, -X, Y, min(0.543, h * 0.323), 7)
    else:
        for x in (41.35, 45.46):
            t = a + d * ((x - a.x) / d.x)
            _pilier(o, appuis, x, a.z, t.y - 0.279, 0.229)


def _palier(o, appuis, x0, x1, z0, z1, h, bois=False):
    p = _p((x0 + x1) / 2, h, (z0 + z1) / 2)
    taille = (x1 - x0, 0.327, z1 - z0)
    appuis.bloc(p - Y * 0.1635, taille, "ffffff")
    o.bloc(p - Y * 0.198, (taille[0], 0.268, taille[2]), NOYER if bois else TERRE, BLOC)
    if bois:
        n = ceil((z1 - z0) / 0.31)
        pas = (z1 - z0) / n
        for i in range(n):
            col = melange("a47452", 1.01 + 0.127 * cos(i * 19.31))
            o.bloc(_p(p.x, h - 0.033, z0 + (i + 0.5) * pas), (x1 - x0, 0.066, pas - 0.008), col, BOIS)
    else:
        nx, nz = ceil((x1 - x0) / 0.858), ceil((z1 - z0) / 0.895)
        dx, dz = (x1 - x0) / nx, (z1 - z0) / nz
        for i in range(nx):
            for j in range(nz):
                t = _p(x0 + (i + 0.5) * dx, h - 0.033, z0 + (j + 0.5) * dz)
                o.bloc(t, (dx - 0.009, 0.066, dz - 0.009), PIERRE if (i + j) % 2 else "e5bb8c", GRÈS)


def _pilier(o, appuis, x, z, h, r):
    p = _p(x, 3, z)
    q = _p(x, h, z)
    appuis.fut(p - Y * 0.045, q, 1.28 * r, 1.28 * r, "ffffff", n=8)
    o.fut(p, q, r, 0.888 * r, PIERRE, GRÈS, 10, nuance=0.079)
    for s in (-1, 1):
        t = p if s == 1 else q
        for a, b, w, e, ton in (
            (0, 0.25, 1.49, 1.43, TERRE),
            (0.24, 0.31, 1.55, 1.55, IVOIRE),
            (0.30, 0.51, 1.38, 1.05, PIERRE),
            (0.50, 0.58, 1.19, 1.19, BRONZE),
        ):
            o.fut(t + Y * (s * a), t + Y * (s * b), r * w, r * e, ton, GRÈS if ton != BRONZE else CUIVRE, 8)


def _galerie(o, appuis):
    # Palier V1 de 4 x 12 m centré sur (49,0.5), entaillé aux deux volées.
    _palier(o, appuis, 47, 51, -3.17, 4.17, 7)
    _palier(o, appuis, 49, 51, 4.17, 6.50, 7)
    _palier(o, appuis, 49, 51, -5.50, -3.17, 7)
    for x in (47.061, 50.943):
        _balustre(o, appuis, _p(x, 7, -3.127 if x < 49 else -5.417), _p(x, 7, 4.118 if x < 49 else 6.298))
    for z in (-5.411, 6.287):
        _balustre(o, appuis, _p(49, 7, z), _p(50.96, 7, z))
    for x in (47.39, 50.681):
        for z in (-2.648, 3.605):
            _pilier(o, appuis, x, z, 6.729, 0.248)
        o.bloc(_p(x, 6.594, 0.5), (0.426, 0.254, 7.292), PIN, BOIS)
    _arc(o, _p(47.365, 5.096, 0.478), Z, 2.932, 1.265, 0.214, 0.423, 17)
    # Grand panneau sur le mur du levant, face au visiteur qui monte.
    o.bloc(_p(52.123, 9.638, 0.1), (0.143, 4.409, 6.151), NUIT, ÉMAIL)
    for h in (7.482, 11.798):
        o.bloc(_p(52.026, h, 0.1), (0.161, 0.164, 6.303), BRONZE, CUIVRE)
    for z in (-2.89, 3.09):
        o.bloc(_p(52.026, 9.638, z), (0.167, 4.32, 0.144), IVOIRE, GRÈS)
    _rose(o, _p(52.044, 9.637, 0.1), Z, Y, 1.697, 7)
    _rose(o, _p(52.041, 9.637, -2.208), Z, Y, 0.409, 7)
    _rose(o, _p(52.041, 9.637, 2.408), Z, Y, 0.409, 7)


def _fenetre(o):
    # Vue libre depuis (34,11,0) à hauteur d'œil. Pas de verre opaque,
    # pas de traverse entre le visiteur et l'arche de la place.
    for s in (-1, 1):
        p = _p(33.692, 11.76, 1.327 * s)
        o.bloc(p + Y * 0.881, (0.169, 1.836, 0.113), PIERRE, GRÈS)
        o.fut(p + X * 0.068, p + X * 0.068 + Y * 1.785, 0.062, 0.049, BRONZE, CUIVRE, 8)
        for h in (0.067, 1.715):
            o.bloc(p + Y * h, (0.232, 0.094, 0.193), IVOIRE, GRÈS)
        # Volets rabattus. Le fil du bois suit les montants.
        for j in range(5):
            q = _p(33.711, 12.658, s * (1.569 + 0.168 * j))
            o.bloc(q, (0.107, 1.793, 0.16), PIN if j % 2 else "8a6245", BOIS)
        for h in (11.98, 13.32):
            q = _p(33.776, h, s * 1.902)
            o.bloc(q, (0.058, 0.117, 0.852), NOYER, BOIS)
            for k in (-1, 1):
                a = q + Z * k * 0.299
                o.fut(a, a + X * 0.056, 0.041, 0.036, OR, LAITON, 6)
    o.bloc(_p(33.594, 11.697, 0), (0.176, 0.122, 2.966), IVOIRE, GRÈS)
    o.bloc(_p(33.592, 11.591, 0), (0.173, 0.079, 2.765), PIN, BOIS)
    o.bloc(_p(33.727, 13.602, 0), (0.271, 0.149, 2.985), PIN, BOIS)
    _arc(o, _p(33.734, 13.345, 0), -Z, 1.268, 0.305, 0.121, 0.124, 13)
    for k in range(-3, 4):
        t = _p(33.674, 11.316, 0.36 * k)
        _rose(o, t, -Z, Y, 0.114, 7)


def _chambre(o, appuis):
    # Le seuil V1 du vestibule est à x=30 sur le parvis. Le mur de
    # façade, plus en retrait, est bien celui de l'implantation du temple.
    _palier(o, appuis, 33.646, 39.86, -2.5, 2.5, 11, True)
    _palier(o, appuis, 36.821, 38, -5.015, -2.5, 11, True)
    _palier(o, appuis, 38, 39.137, -3.17, -2.5, 11, True)
    for z in (-2.44, 2.44):
        _pilier(o, appuis, 39.562, z, 10.741, 0.266)
        o.bloc(_p(36.688, 10.513, z), (6.114, 0.373, 0.341), PIN, BOIS)
    o.bloc(_p(39.562, 10.574, 0), (0.391, 0.318, 4.981), PIN, BOIS)
    _arc(o, _p(39.555, 8.554, 0), Z, 2.217, 1.678, 0.253, 0.371, 17)
    _boite(o, appuis, _p(39.743, 12.60, 0), (0.222, 3.26, 5.00), CRAIE, CHAUX)
    _boite(o, appuis, _p(36.73, 12.60, 2.409), (6.199, 3.26, 0.191), CRAIE, CHAUX)
    for a, b in ((33.65, 37.012), (39.011, 39.858)):
        _boite(o, appuis, _p((a + b) / 2, 12.60, -2.408), (b - a, 3.26, 0.19), CRAIE, CHAUX)
        for x in (a + 0.064, b - 0.064):
            o.bloc(_p(x, 12.5, -2.424), (0.122, 3.02, 0.233), PIN, BOIS)
    _boite(o, appuis, _p(38.01, 13.841, -2.414), (2.01, 0.785, 0.194), PIN, BOIS)
    _arc(o, _p(38.01, 13.076, -2.302), X, 0.941, 0.332, 0.109, 0.158, 11)
    _balustre(o, appuis, _p(36.888, 11, -4.951), _p(36.888, 11, -2.536))
    _balustre(o, appuis, _p(36.886, 11, -4.951), _p(38.064, 11, -4.951))
    _balustre(o, appuis, _p(39.051, 11, -3.123), _p(39.051, 11, -2.53))
    for h in (11.167, 13.817):
        o.bloc(_p(36.667, h, 2.269), (6.034, 0.17, 0.147), PIN, BOIS)
        o.bloc(_p(39.581, h, 0), (0.142, 0.17, 4.557), PIN, BOIS)
    o.bloc(_p(39.892, 12.475, 0), (0.104, 2.491, 3.799), JADE, ÉMAIL)
    _rose(o, _p(39.955, 12.475, 0), -Z, Y, 1.015, 7)
    for i in range(6):
        o.bloc(_p(34.15 + 1.019 * i, 10.603, 0), (0.192, 0.263, 4.891), NOYER, BOIS)
    _fenetre(o)
    # Banc étroit le long de la paroi méridionale, hors de l'axe du regard.
    p = _p(36.67, 11, 1.892)
    appuis.bloc(p + Y * 0.243, (2.75, 0.486, 0.568), "ffffff")
    for s in (-1, 1):
        q = p + X * (s * 1.136)
        o.bloc(q + Y * 0.215, (0.14, 0.449, 0.494), NOYER, BOIS)
        o.bloc(q + Z * 0.226 + Y * 0.481, (0.125, 0.96, 0.124), PIN, BOIS)
        o.fut(q + Y * 0.907 + Z * 0.226, q + Y * 1.038 + Z * 0.226, 0.092, 0.029, OR, LAITON, 8)
    for j in range(3):
        o.bloc(p + Y * 0.463 + Z * (0.183 * (j - 1)), (2.732, 0.104, 0.175), PIN, BOIS)
    o.bloc(p + Y * 0.791 + Z * 0.226, (2.48, 0.189, 0.089), "935c3f", BOIS)


def _suspension(g, o, p, sommet, teinte, rayon, energie):
    o.fut(p + Y * 0.532, _p(p.x, sommet, p.z), 0.026, 0.018, BRONZE, CUIVRE, 6)
    o.fut(p - Y * 0.306, p + Y * 0.247, 0.223, 0.267, teinte, LAMPE, 8)
    for a, b, r0, r1 in (
        (-0.534, -0.307, 0.034, 0.297),
        (-0.318, -0.264, 0.313, 0.313),
        (0.212, 0.306, 0.354, 0.351),
        (0.291, 0.594, 0.324, 0.068),
    ):
        o.fut(p + Y * a, p + Y * b, r0, r1, BRONZE if a > 0 else OR, CUIVRE, 8)
    for i in range(8):
        d = X * cos(i * pi / 4) + Z * sin(i * pi / 4)
        o.fut(p - Y * 0.301 + d * 0.231, p + Y * 0.285 + d * 0.28, 0.026, 0.022, PIN, BOIS, 5)
    g.plan["lumieres"].append([round(float(c), 4) for c in p] + [teinte, rayon, energie, 0.0])


def installer(g):
    """Lot unique de contacts en coordonnées locales, sans dupliquer le sol à +3."""
    plan = lire("interieurs.json")["interiors"]["nef"]
    axe = [_p(x, h, z) for a, b, h in plan["spine"] for x, z in [local(a, b)]]
    assert [tuple(p) for p in axe] == [
        (30, 3, 0),
        (37, 3, 0),
        (37, 3, 5),
        (49, 7, 5),
        (49, 7, -4),
        (38, 11, -4),
        (38, 11, 0),
        (34, 11, 0),
    ]
    assert plan["stairs"] == [[2, 3, 23], [4, 5, 23]] and plan["width"] == 1.66
    appuis = g.lot("AppuisNef", "Contacts")
    murs = g.lot("NefParements", "Nef")
    _murs(murs, appuis)
    _voute(g.lot("NefVoute", "Nef"), appuis)
    escalier = g.lot("NefDegres", "Nef")
    for i, j, n in plan["stairs"]:
        _volee(escalier, appuis, axe[i], axe[j], plan["width"], n, i == 4)
    _galerie(g.lot("NefPalier", "Nef"), appuis)
    _chambre(g.lot("NefChambre", "Nef"), appuis)
    o = g.lot("NefOrnements", "Nef")
    _rose(o, _p(43.384, 3.017, 0.345), X, -Z, 2.526, 7)
    _rose(o, _p(49, 7.011, 0.274), X, -Z, 1.273, 7)
    _suspension(g, o, _p(36.656, 6.859, 0), 10.687, "ffd995", 5.2, 1.46)
    _suspension(g, o, _p(44.989, 8.815, 0.055), 14.18, "ffda9d", 7.36, 2.012)
    _suspension(g, o, _p(49.234, 10.964, 1.204), 14.166, "ffdc99", 4.214, 1.412)
    _suspension(g, o, _p(38.99, 13.462, 1.486), 14.139, "ffddaa", 2.89, 0.836)
