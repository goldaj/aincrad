"""Banquettes et assises cousues dans le repère du meuble. Longueurs en mètres."""

from math import sin, cos, copysign, pi, tau

from maillage import BOIS, LAITON, ÉTOFFE, Y, melange


def coussin(o, p, u, v, ra, rb, h, ton, galon, pans=20):
    """Quatre coutures arrondies. Les deux coques se referment sous le passepoil."""
    haut = v.cross(u).normalized()

    def arrondi(x):
        return copysign(abs(x) ** 0.483, x)

    contour = [
        u * (ra * arrondi(cos(i * tau / pans))) + v * (rb * arrondi(sin(i * tau / pans))) for i in range(pans)
    ]
    bord = [p + d for d in contour]
    for s in (-1, 1):
        precedent = bord
        for f, y in ((0.943, 0.644), (0.692, 0.928), (0.3, 1.0)):
            pts = [p + d * f + haut * (s * y * h) for d in contour]
            for i, a in enumerate(pts):
                points = [precedent[i - 1], precedent[i], a, pts[i - 1]]
                if s > 0:
                    points.reverse()
                o.face(points, melange(ton, 0.74 + 0.28 * y), ÉTOFFE)
            precedent = pts
        sommet = p + haut * (s * h * 0.764)
        for i, a in enumerate(precedent):
            o.face([a, precedent[i - 1], sommet] if s > 0 else [precedent[i - 1], a, sommet], ton, ÉTOFFE)
    o.courbe(bord + [bord[0]], 0.008, galon, ÉTOFFE, 5, cap=False, lisser=True)
    o.fut(p + haut * h * 0.711, p + haut * h * 0.922, 0.024, 0.02, galon, ÉTOFFE, 8)


def ferrure(o, p, u, v, bois, metal, courbe):
    """Deux traverses consoles ou quatre pieds tournés et deux montants évasés."""
    for s in (-1, 1):
        a = p + u * (s * 0.631)
        if courbe:
            pts = [
                a + v * (0.272 * cos(pi * j / 10)) + Y * (0.269 - 0.236 * sin(pi * j / 10)) for j in range(11)
            ]
            o.courbe(pts, 0.046, bois, BOIS, 7, lisser=True)
            o.taille_douce(a + Y * 0.024, (0.194, 0.071, 0.318), metal, LAITON, (u, Y, v), k=2, coupe=0.019)
        else:
            for j in (-1, 1):
                pied = a + v * 0.194 * j
                o.fut(pied - Y * 0.021, pied + Y * 0.281, 0.078, 0.045, bois, BOIS, 8)
                for hauteur in (0.032, 0.199):
                    q = pied + Y * hauteur
                    o.fut(q, q + Y * 0.022, 0.088, 0.084, metal, LAITON, 9)
        for j in (-1, 1):
            o.poutre(
                a + Y * (0.067 if courbe else 0.146) + v * (0.0 if courbe else 0.197 * j),
                a + v * 0.241 * j + Y * 0.303,
                0.039,
                metal if courbe else bois,
                LAITON if courbe else BOIS,
            )
        # Joue d'accoudoir. Les deux attaches rejoignent la ceinture.
        for j in (-1, 1):
            b = a + u * (0.067 * s) + v * (0.214 * j)
            o.fut(b + Y * 0.291, b + Y * 0.547, 0.043, 0.027, metal, LAITON, n=8)
        g = a + u * (0.067 * s) + Y * 0.561
        o.fut(g - v * 0.263, g + v * 0.254, 0.069, 0.073, bois, BOIS, 11)
        o.fut(g + v * 0.231, g + v * 0.269, 0.082, 0.062, metal, LAITON, 11)
        o.boule(g + v * 0.266, (0.04, 0.04, 0.04), metal, LAITON, 7, 4)


def dossier(o, p, u, v, bois, ton, metal, forme):
    """La crête et les découpes se lisent aussi depuis le revers de la galerie."""
    dessus = []
    pieds = []
    b = p - v * 0.249
    for i in range(21):
        f = i * 0.1 - 1.0
        h = 0.749 + 0.092 * (1.0 - f * f) + 0.054 * cos((forme + 1) * pi * f)
        q = b + u * f * 0.672 + v * (f * f * 0.069)
        a = q + Y * h
        z = q + Y * 0.41
        dessus.append(a)
        pieds.append(z)
        if i % 2 == 0:
            o.fut(q + Y * 0.32, a, 0.03, 0.021, bois, BOIS, n=7)
            k = q + Y * (h - 0.073)
            o.fut(k, k + Y * 0.043, 0.033, 0.026, metal, LAITON, 7)
        if i and forme != 2:
            o.face([pieds[i - 1], z, a, dessus[i - 1]], melange(ton, 0.693 + 0.162 * cos(i * pi * 0.5)), ÉTOFFE)
    o.courbe(dessus, 0.029, bois, BOIS, 8, lisser=True)
    o.courbe([a + Y * 0.023 for a in dessus], 0.013, metal, LAITON, 6)
    for i in range(1, 20, 2):
        pointe = dessus[i] - Y * 0.112
        # Clou losangé traversant le tissu ou serti entre les deux croisillons.
        bord = (pointe - Y * 0.063, pointe - u * 0.039, pointe + Y * 0.065, pointe + u * 0.039)
        for signe in (-1, 1):
            q = pointe + v * (signe * 0.022)
            for j in range(4):
                face = (bord[j - 1], bord[j], q)
                o.face(face if signe == -1 else face[::-1], metal, LAITON)
        if forme == 2:
            o.poutre(dessus[i - 1] - Y * 0.207, pointe, 0.022, metal, LAITON)
            o.poutre(dessus[i + 1] - Y * 0.207, pointe, 0.022, metal, LAITON)


def siege(o, p, u, v, ton, metal, style):
    bois = ("613438", "4e3130", "402d32", "85472b")[style]
    ferrure(o, p, u, v, bois, metal, style in (1, 3))
    o.taille_douce(p + Y * 0.303, (1.59, 0.131, 0.643), bois, BOIS, (u, Y, v), k=0, coupe=0.034)
    for s in (-1, 1):
        q = p + Y * 0.304 + v * (0.327 * s)
        o.bloc(q, (1.54, 0.026, 0.019), metal, LAITON, (u, Y, v))
        for i in range(-4, 5):
            a = q + u * 0.166 * i
            o.fut(a, a + v * 0.029 * s, 0.034, 0.023, metal, LAITON, n=7)
    if style != 3:
        dossier(o, p, u, v, bois, ton, metal, style)
    if style in (0, 2):
        coussin(o, p + Y * 0.438 + v * 0.024, u, v, 0.633, 0.248, 0.085, ton, "ebca84", 24)
    else:
        for i in (-1, 1):
            coussin(o, p + Y * 0.442 + u * (0.329 * i) + v * 0.042, u, v, 0.319, 0.228, 0.085, ton, "e4b575")
    if style == 3:
        # Deux rouleaux de soie sur les côtés, l'assise se prend des deux côtés.
        for s in (-1, 1):
            q = p + u * (s * 0.549) + Y * 0.617
            o.fut(q - v * 0.21, q + v * 0.21, 0.119, 0.119, ton, ÉTOFFE, 12)
            for i in (-1, 1):
                b = q + v * (0.157 * i)
                o.fut(b - v * 0.013, b + v * 0.014, 0.124, 0.121, metal, LAITON, 12)
                o.boule(q + v * (0.211 * i), (0.047, 0.046, 0.023), metal, LAITON, 9, 5)
    elif style in (0, 1):
        # Un coussin souple incliné contre le dossier.
        couchage = (v * 0.193 - Y).normalized()
        coussin(
            o,
            p + Y * 0.691 - u * 0.299 - v * 0.108,
            u,
            couchage,
            0.238,
            0.179,
            0.067,
            melange(ton, 1.46) if style == 1 else "cf9964",
            metal,
        )
