"""Volumes clairs de la nef et du transept, ouverts au rez-de-chaussée."""

from math import cos, pi, sin
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    equerre,
    cintre,
    anneau,
    disque,
    GRÈS,
    BLOC,
    LAITON,
    ÉMAIL,
    CHAUX,
)
from lexio_ville_atelier import solide, toit
from friben_chateau_atelier import (
    TOURS,
    CRAIE,
    PIERRE,
    LAIT,
    SABLE,
    OR,
    MIEL,
    ENCRE,
    BLEU,
    MER,
    AZUR,
    ROUGE,
    flanc,
    lanterne,
    blason,
    fleche,
    rose,
)
from friben_chateau_plan import SOL, SUD, NORD, XNEF, EST


def couverture(o, c, q, u, largeur, prof, h, ton, croupe):
    """Réemployer la charpente à croupes de Lexio avec de l'ardoise à la place du canal de tuile rouge."""
    from maillage import ARDOISE, TUILE

    faces, sommets = len(o.types), len(o.uv2)
    toit(o, o, c, q, u, largeur, prof, h, ton, croupe)
    o.types[faces:] = [ARDOISE if t == TUILE else t for t in o.types[faces:]]
    o.uv2[sommets:] = [(ARDOISE if t == TUILE else t, f) for t, f in o.uv2[sommets:]]


def mur(g, o, c, a, b, h, *, interieur=True, fenetres=True):
    """Deux faces garnies indépendamment de part et d'autre d'une même maçonnerie."""
    v = (b - a).normalized()
    u = v.cross(Y)
    w = (b - a).length
    t = (a + b) * 0.5
    axes = equerre(v)
    solide(o, c, t + Y * h * 0.5, (w, h, 1.016), PIERRE, CHAUX, v)
    for y, e, prof, ton in (
        (0.556, 1.165, 1.392, SABLE),
        (1.225, 0.194, 1.58, LAIT),
        (1.419, 0.137, 1.211, OR),
        (h * 0.5, 0.383, 1.489, SABLE),
        (h - 0.722, 0.699, 1.907, LAIT),
        (h - 0.164, 0.284, 2.053, ENCRE),
    ):
        o.bloc(t + Y * y, (w, e, prof), ton, GRÈS, axes)
    nb = max(1, round(w / 7.388))
    for j in range(nb):
        z = a + v * w * ((j + 0.5) / nb)
        for s in (-1, 1):
            q = z + u * s * 0.509
            if fenetres:
                flanc(g, f"Lancette{(j + int(s < 0)) % 3}", q + Y * 2.176, u * s, 1.421)
                if h > 14.177:
                    flanc(g, f"Lancette{(j + 1) % 3}", q + Y * (h * 0.5 + 0.887), u * s, 1.819)
            elif w > 7.0:
                flanc(g, "Armes1", q + Y * 4.838, u * s, 1.462)
        if j == 0:
            continue
        z = a + v * w * j / nb
        o.bloc(z + Y * h * 0.5, (0.823, h, 1.817), LAIT, GRÈS, axes)
        for y in (0.491, h * 0.5, h - 0.946):
            o.bloc(z + Y * y, (1.081, 0.449, 2.113), SABLE, GRÈS, axes)
        if interieur and j % 2 == 1:
            lanterne(g, z - u * 0.941 + Y * 2.146, -u)


def voussure(o, c, t, u, r, h, levee, prof, ton):
    v = u.cross(Y)
    base = t + Y * h
    cintre(o, base, u, v, r, levee, 0.786, prof, ton, GRÈS, 21, claveaux=True, cle=0.159)
    cintre(c, base, u, v, r, levee, 0.782, prof, PIERRE, GRÈS, 14)
    for s in (-1, 1):
        centre = base + v * s * (prof * 0.5 + 0.087)
        anneau(o, centre, u, Y, r + 0.096, 0.088, OR, LAITON, 17, fin=pi, rayon_v=levee + 0.099)
        for i in range(-5, 6):
            a = i * pi / 12
            x = r * sin(a)
            y = levee * cos(a)
            z = centre + u * x + Y * y - v * s * 0.157
            o.poutre(z, z + Y * (levee + 0.77 - y), 0.441, SABLE, GRÈS, prof * 0.914)
    for s in (-1, 1):
        t0 = t + u * s * (r + 0.256)
        solide(o, c, t0 + Y * h * 0.5, (0.977, h, prof), ton, GRÈS, u)
        for y, e in ((0.491, 1.013), (1.254, 0.166), (h - 0.274, 0.566)):
            o.bloc(t0 + Y * y, (1.234, e, prof + 0.474), SABLE, GRÈS, equerre(u))


def portail(g, o, c):
    q = p(0.0, SOL, SUD)
    voussure(o, c, q, X, 8.243, 8.131, 6.818, 2.989, PIERRE)
    solide(o, c, q + Y * 20.452, (18.412, 9.593, 1.881), LAIT, GRÈS)
    for s in (-1, 1):
        mur(g, o, c, q + X * 9.137 * s, q + X * XNEF * s, 25.24)
        t = q + X * 9.426 * s + Z * 2.027
        for lot in o, c:
            lot.fut(t, t + Y * 27.37, 2.78, 2.221, PIERRE, GRÈS, 10)
        for y, r in ((0.71, 2.862), (1.295, 2.971), (7.91, 2.873), (19.32, 2.686), (26.42, 2.939)):
            disque(o, t + Y * y, Y, r, 0.423, OR if r > 2.91 else SABLE, GRÈS, 10)
        flanc(g, "Lancette1", t + Y * 9.379 + Z * 2.472, Z, 2.113)
        flanc(g, "Armes0", t + Y * 4.637 + Z * 2.748, Z, 1.566)
        fleche(o, c, t + Y * 27.234, 2.787, 15.863, 10, 1)
        lanterne(g, t + Z * 2.831 + Y * 2.36, Z)
        # Portes ouvertes rabattues de chaque côté du porche.
        v = Z * s
        a = q + X * 7.884 * s - Z * 3.911
        solide(o, c, a + Y * 4.173, (7.854, 8.317, 0.446), ENCRE, BLOC, v)
        for k in range(7):
            t0 = a + Z * (k - 3) * 1.043 - X * 0.236 * s
            o.bloc(t0 + Y * 4.216, (0.147, 7.828, 0.941), BLEU if k % 2 else MER, ÉMAIL)
        for y in (0.52, 1.28, 5.697, 7.755):
            o.bloc(a + Y * y - X * 0.344 * s, (0.229, 0.234, 7.641), OR, LAITON)
        blason(o, a + Y * 3.478 - X * 0.551 * s, v, 1.736, ROUGE)
    for v in (Z, -Z):
        rose(o, q + Y * 20.399 + v * 1.127, Y.cross(v), 4.161, AZUR)
    g.eclairer(q + Y * 8.367 + Z * 3.79, MIEL, 19.36, 3.862)
    g.eclairer(q + Y * 7.567 - Z * 3.79, MIEL, 17.36, 3.452)


def clocher(g):
    # La pointe la plus haute reste sous le passage de la tour du nord à Y 113.
    g.pose(TOURS, "Poivriere2", p(0.0, 56.837, -323.0), pi * 0.083, (2.673, 1.224, 2.673))
    for s in (-1, 1):
        for j, (x, z, r, h) in enumerate(
            (
                (39.2, -234.0, 1.68, 1.186),
                (39.7, -279.0, 1.37, 1.219),
                (39.0, -343.0, 1.748, 1.672),
                (35.0, -382.0, 1.236, 1.313),
                (98.0, -339.0, 1.438, 1.233),
                (98.0, -281.0, 1.432, 1.121),
                (117.0, -232.0, 1.166, 0.958),
                (115.0, -386.0, 1.038, 0.981),
            )
        ):
            g.pose(TOURS, f"Poivriere{(j + 1) % 3}", p(x * s, SOL, z), j * 0.378, (r, h, r))


def construire(g):
    cle = "cour_nef"
    o = g.lot(cle, "Basilique")
    c = g.contact(cle, "Basilique")
    portail(g, o, c)
    # Le transept reste libre entre −324 et −296. Il donne à l'ouest sur le bassin.
    for s in (-1, 1):
        v = X * s
        x = s * XNEF
        for a, b in ((NORD, -324.0), (-296.0, SUD)):
            mur(g, o, c, p(x, SOL, a), p(x, SOL, b), 25.24)
        q = p(x, SOL, -310.0)
        solide(o, c, q + Y * 19.874, (28.0, 10.734, 1.016), PIERRE, BLOC, Z)
        for k in (-1, 1):
            flanc(g, "Rose0", q + v * k * 0.901 + Y * 19.611, v * k, 4.181)
    mur(g, o, c, p(-XNEF, SOL, NORD), p(XNEF, SOL, NORD), 25.24)
    z = (SUD + NORD) * 0.5
    solide(o, c, p(0.0, SOL + 25.172, z), (53.492, 0.446, 164.117), ENCRE, GRÈS)
    couverture(o, c, p(0.0, SOL + 25.491, z), Z, 166.78, 55.632, 12.436, "548ee2", 18.028)
    for s in (-1, 1):
        for z in (-262.0, -302.0, -364.0):
            q = p(20.614 * s, SOL + 30.471, z)
            o.bloc(q, (8.112, 6.937, 9.141), PIERRE, GRÈS)
            flanc(g, "Rose1", q + X * s * 4.14, X * s, 2.576)
            couverture(o, c, q + Y * 3.421, X, 9.417, 10.034, 5.187, "5998df", 2.7)
    # Le fronton passe devant le versant sud. Deux petits clochers en cantonnent la rose.
    sommet = p(0.0, SOL + 25.25, SUD + 0.84)
    t = sommet + Y * 12.049
    avant = [sommet + X * 14.77, t, sommet - X * 14.77]
    o.face(avant, LAIT, GRÈS)
    o.face([q - Z * 0.75 for q in reversed(avant)], SABLE, GRÈS)
    for s in (-1, 1):
        a = sommet + X * 14.79 * s
        o.poutre(a, t, 0.811, OR, LAITON, 0.763)
        o.face([a, t, t - Z * 22.4], AZUR, GRÈS)
        v = p(13.612 * s, SOL + 23.471, -227.0)
        for lot in o, c:
            lot.fut(v, v + Y * 11.21, 2.978, 2.331, LAIT, GRÈS, 10)
        fleche(o, c, v + Y * 10.51, 2.957, 15.684, 10, 2)
        flanc(g, "Lancette1", v + Y * 3.175 + Z * 2.568, Z, 1.636)
        a = p(12.786 * s, SOL + 30.161, -267.0)
        for lot in o, c:
            lot.fut(a, a + Y * 14.22, 4.728, 4.29, CRAIE, GRÈS, 10)
        fleche(o, c, a + Y * 13.993, 4.648, 19.372, 12, 1)
        for k in (-1, 1):
            flanc(g, "Lancette2", a + Y * 6.37 + Z * k * 4.371, Z * k, 1.744)
            flanc(g, "Lancette1", a + Y * 6.37 + X * k * 4.371, X * k, 1.744)
    flanc(g, "Armes1", sommet + Y * 3.851 + Z * 0.137, Z, 3.389)
    g.ajouter(cle, o, c)
    for s in (-1, 1):
        cle = f"cour_aile{int(s > 0)}"
        o = g.lot(cle, f"Aile{int(s > 0)}")
        c = g.contact(cle, f"Aile{int(s > 0)}")
        for z in (-324.0, -296.0):
            mur(g, o, c, p(s * XNEF, SOL, z), p(s * EST, SOL, z), 14.45)
        q = p(s * EST, SOL, -310.0)
        for k in (-1, 1):
            mur(g, o, c, q + Z * k * 6.221, q + Z * k * 14.0, 14.45)
        voussure(o, c, q, Z, 5.886, 5.623, 4.851, 1.641, CRAIE)
        solide(o, c, q + Y * 12.761, (13.0, 3.623, 1.016), PIERRE, GRÈS, Z)
        flanc(g, "Armes2", q + X * s * 0.579 + Y * 12.623, X * s, 1.348)
        g.eclairer(q - X * s * 4.913 + Y * 4.621, MIEL, 10.613, 2.288)
        z = p(s * 70.0, SOL + 14.391, -310.0)
        solide(o, c, z, (89.0, 0.382, 29.064), ENCRE, GRÈS)
        couverture(o, c, z + Y * 0.211, X, 90.667, 30.553, 8.171, "448eed" if s == 1 else "5594ce", 11.115)
        g.ajouter(cle, o, c)
    clocher(g)
