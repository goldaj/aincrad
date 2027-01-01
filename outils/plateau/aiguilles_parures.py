"""Étain, émail et cristal pour les vingt haltes de la tour de l'ouest."""

from math import cos, sin, pi, tau
from fabrique_blender import (
    BLOC,
    BOIS,
    CUIVRE,
    FER,
    GRÈS,
    LAITON,
    LAMPE,
    Lot,
    X,
    Y,
    Z,
    point,
    equerre,
    feuille,
    anneau,
    disque,
    melange,
    radial,
    ÉMAIL,
)
from granit_blender import q
from tours_blender import dalle
from aiguilles_plan import FROID

NOIR, BLEU, ETAIN, JAUNE = "192638", "355268", "8aadb9", "ddba79"
GIVRE, LAIT, OR, OMBRE = "87defe", "f8ecd0", "b3894f", "36495c"


def aiguille(o, centre, u, v, rayon, metal, verre):
    """Le chas en amande sert de repère sur les portes comme sur les clefs de voûte."""
    normal = u.cross(v)
    for cote in (-1, 1):
        courbe = [
            centre + (v * cos(t * pi / 10.0) + u * cote * 0.46 * sin(t * pi / 10.0)) * rayon
            for t in range(11)
        ]
        o.courbe(courbe, 0.078 * rayon, metal, LAITON, 6)
    o.fut(
        centre - v * 0.53 * rayon, centre + v * 0.49 * rayon, 0.112 * rayon, 0.032 * rayon, verre, LAMPE, 6
    )
    disque(o, centre + normal * 0.05 * rayon, normal, rayon * 0.22, 0.133 * rayon, verre, LAMPE, 8)


def arc(o, t):
    n = t["numero"]
    pierre, metal, verre = (t[c] for c in ("pierre", "metal", "lueur"))
    for s in (-1, 1):
        a = X * s * 1.374
        o.bloc(a + Y * 1.298, (0.231, 2.597, 0.432), pierre, BLOC)
        o.bloc(a + Y * 0.151, (0.376, 0.304, 0.569), metal, FER)
        o.bloc(a + Y * 2.351, (0.357, 0.211, 0.61), metal, LAITON)
        for k in (-1, 1):
            t = a + Z * 0.225 * k
            o.poutre(t + Y * 0.38, t + Y * 2.247, 0.053, metal, LAITON)
            o.poutre(t + Y * 0.671 + Z * 0.037 * k, t + Y * 1.824 + Z * 0.037 * k, 0.027, verre, LAMPE)
        courbe = [a + Y * 2.41, a * 0.903 + Y * 2.929, a * 0.577 + Y * 3.304, Y * (3.653 + 0.061 * (n % 4))]
        o.courbe(courbe, [0.189, 0.216, 0.147, 0.117], melange(pierre, 0.763), BLOC, 7)
        for k in (-1, 1):
            o.courbe([x + Z * k * 0.179 for x in courbe], 0.041, metal, LAITON, 6)
            a1 = courbe[1] + Z * k * 0.218
            o.fut(a1, a1 + Z * k * 0.047, 0.104, 0.081, verre, LAMPE, 7)
    for k in (-1, 1):
        aiguille(o, Y * 3.251 + Z * k * 0.229, X * k, Y, 0.347, JAUNE, verre)


def lanterne(o, metal, ton):
    o.bloc(Z * 0.101, (0.27, 1.016, 0.172), NOIR, FER)
    t = Z * 0.382
    for s in (-1, 1):
        o.poutre(Y * 0.431 * s, t + Y * 0.348 * s, 0.079, metal, LAITON, 0.126)
        o.fut(t + Y * 0.463 * s, t + Y * 0.256 * s, 0.044, 0.162, metal, FER, 6)
    o.fut(t - Y * 0.291, t + Y * 0.291, 0.111, 0.111, ton, LAMPE, 6)
    for i in range(4):
        u = radial(i * tau / 4.0)
        o.courbe([t - Y * 0.294, t + u * 0.181, t + Y * 0.294], [0.041, 0.019, 0.036], metal, LAITON, 5)


def banque(mat, lots):
    objets = []

    def lot(nom):
        objet = Lot(nom, groupe="Ornements")
        objets.append(objet)
        return objet

    for i, (pierre, metal) in enumerate(((BLEU, ETAIN), ("6d5f57", OR), ("644c64", "a48976"))):
        o = lot(f"Socle{i}")
        for y, h, prof, ton in (
            (0.108, 0.216, 0.163, pierre),
            (0.348, 0.284, 0.066, metal),
            (0.523, 0.073, 0.105, pierre),
        ):
            o.bloc(Y * y + Z * prof * 0.47, (1.0, h, prof), ton, BLOC if ton == pierre else FER)
        o = lot(f"Frange{i}")
        for y, h, prof, ton in (
            (-0.17, 0.342, 0.21, pierre),
            (-0.39, 0.099, 0.149, metal),
            (-0.54, 0.195, 0.057, pierre),
        ):
            o.bloc(Y * y + Z * prof * 0.47, (1.0, h, prof), ton, BLOC if ton == pierre else FER)
        o = lot(f"Epine{i}")
        o.bloc(Z * 0.059 + Y * 2.0, (0.186, 4.0, 0.123), metal, FER)
        for s in (-1, 1):
            o.poutre(
                X * s * 0.072 + Y * 0.54 + Z * 0.144,
                X * s * 0.072 + Y * 3.57 + Z * 0.144,
                0.042,
                pierre,
                GRÈS,
            )
            o.bloc(Y * (2.0 + 1.561 * s) + Z * 0.134, (0.329, 0.219, 0.254), metal, LAITON)
        o = lot(f"Trace{i}")
        for s in (-1, 1):
            t = Z * 0.32 + Y * 0.009
            dalle(o, [t, t - Z * 0.484 + X * 0.248 * s, t - Z * 0.231], metal, LAITON)
        o.bloc(Y * 0.009 - Z * 0.382, (0.086, 0.011, 0.086), pierre, ÉMAIL)
    for b in lots:
        t = b["plan"]
        n = t["numero"]
        metal, verre = t["metal"], t["lueur"]
        arc(lot(f"Portique{n}"), t)
        lanterne(lot(f"Bougie{n}"), metal, verre)
        o = lot(f"Gemme{n}")
        centre = Z * 0.091
        disque(o, centre, Z, 0.793, 0.121, NOIR, ÉMAIL, 12)
        anneau(o, centre + Z * 0.058, X, Y, 0.729, 0.041, metal, LAITON, 16)
        nb = 4 + n % 7
        for i in range(nb):
            a = i * tau / nb - 0.165 * n
            u = X * cos(a) + Y * sin(a)
            v = Y * cos(a) - X * sin(a)
            t = Z * 0.166
            o.face(
                [t + u * 0.121, t + u * 0.428 - v * 0.084, t + u * 0.69, t + u * 0.439 + v * 0.108],
                verre if i % 2 == 0 else metal,
                ÉMAIL,
            )
        disque(o, Z * 0.176, Z, 0.113, 0.042, verre, LAMPE, 8)
    return [o.finir(mat) for o in objets]


def rosace(o, c, g, nb, r):
    t = c + Y * 0.018
    for i in range(nb):
        u = radial(i * tau / nb)
        v = u.cross(Y)
        couleur = g.metal if i % 2 else BLEU
        a = t + u * 0.487
        b = t + u * r * 0.621
        for s in (-1, 1):
            dalle(o, [a, b + v * (0.219 * s), t + u * r * 0.97], couleur if s > 0 else g.lueur, ÉMAIL)
    for rayon in (0.44, r, r + 0.168):
        anneau(o, t, X, Z, rayon, 0.022, g.metal, LAITON, 36)
    disque(o, c + Y * 0.012, Y, 0.379, 0.033, g.lueur, ÉMAIL, 12)


def musee(g):
    """Objets suspendus à 2,35 m minimum, visibles en marchant sous la chambre."""
    t = g.d["stations"][1]
    c = q(t[1:3])
    o = g.lot("Mobilier")
    teinte, metal = g.lueur, g.metal
    n = g.n
    r = 4.21 + 0.227 * (n % 3)
    nb = 7 + (n * 3) % 9
    rosace(o, c, g, nb, r)
    h = c + Y * (g.h - 0.168)
    anneau(o, h, X, Z, r, 0.087, metal, LAITON, 38)
    for i in range(nb):
        a = tau * i / nb + n * 0.127
        u = radial(a)
        v = u.cross(Y)
        q0 = h + u * r
        x = q0 - Y * (0.911 + 0.341 * sin(i * 1.72))
        o.poutre(q0, x, 0.029, metal, LAITON)
        if n % 4 == 0:
            o.fut(x, x + Y * 0.651, 0.133, 0.163, metal, CUIVRE, 9)
            o.fut(x, x - Y * 0.159, 0.093, 0.017, teinte, LAMPE, 7)
        elif n % 4 == 1:
            aiguille(o, x + Y * 0.256, v, Y, 0.391, metal, teinte)
        elif n % 4 == 2:
            o.boule(x, (0.153, 0.209, 0.153), teinte, LAMPE, 7, 4)
        else:
            o.fut(x + Y * 0.144, x - Y * 0.173, 0.161, 0.021, teinte, LAMPE, 5)
        if i % 3 == 0:
            g.feu(x - Y * 0.281, teinte, 7.291, 1.711)
    # Quatre étapes de cinq motifs. Le dernier objet de chaque groupe reprend le chas.
    milieu = c + Y * 3.351
    if n in (1, 5, 7, 19):
        # Cadran, lunette ou roue selon la position des facettes.
        for i in range(3):
            u = radial(i * 1.785 + n)
            v = u.cross(Y)
            anneau(o, milieu, u, v * 0.957 + Y * 0.29, 2.13 + i * 0.397, 0.06, metal, LAITON, 36)
            o.boule(milieu + u * (2.13 + i * 0.397), (0.191, 0.196, 0.181), teinte, LAMPE, 7, 4)
        for i in range(n + 5):
            u = radial(tau * i / (n + 5))
            o.poutre(milieu + u * 0.413, milieu + u * 2.99, 0.081, metal, FER, 0.223)
        o.fut(milieu - Y * 0.561, milieu + Y * 0.581, 0.423, 0.127, teinte, LAMPE, 11)
    elif n in (2, 3, 6, 8, 14):
        # Navettes et côtes, y compris au-dessus du retour.
        for j in range(11):
            a = milieu + X * (j - 5) * 0.49
            z = 2.03 + 0.712 * cos(j * 0.611 + n * 0.333)
            for s in (-1, 1):
                u = Z * s
                o.courbe(
                    [a + Y * 0.38, a + u * z * 0.479 + Y * 0.611, a + u * z - Y * 0.612],
                    [0.119, 0.161, 0.054],
                    LAIT if n == 3 else metal,
                    GRÈS,
                    7,
                )
                o.fut(a + u * z - Y * 0.612, a + u * z - Y * 0.739, 0.071, 0.122, teinte, LAMPE, 7)
        o.poutre(milieu - X * 2.886 + Y * 0.379, milieu + X * 2.886 + Y * 0.379, 0.189, OR, LAITON)
    elif n in (4, 10, 11, 15, 20):
        for j in range(3):
            r = 1.82 + j * 0.619
            for i in range(nb):
                u = radial(tau * i / nb + j * 0.164)
                v = u.cross(Y)
                t = milieu + Y * (0.381 * j - 0.477)
                a = t + u * r * 0.56
                for s in (-1, 1):
                    b = a + v * 0.328 * s + Y * 0.197
                    o.face([t, b, t + u * r + Y * 0.432], teinte if j % 2 else BLEU, ÉMAIL)
                    o.poutre(b, t + u * r + Y * 0.432, 0.037, OR, LAITON)
        o.boule(milieu, (0.754, 0.692, 0.734), teinte, LAMPE, 13, 6)
    else:
        for i in range(27):
            u = radial(i * 2.399)
            t = h + u * (0.724 + 2.691 * (i / 27) ** 0.5)
            b = t - Y * (0.841 + 0.732 * sin(0.441 * i) ** 2)
            o.poutre(t, b, 0.023, ETAIN, FER)
            o.fut(b + Y * 0.1, b - Y * 0.251, 0.166, 0.024, teinte if i % 2 else GIVRE, LAMPE, 6)
            o.fut(b + Y * 0.341, b + Y * 0.1, 0.076, 0.166, metal, ÉMAIL, 6)
    for s in (-1, 1):
        t = milieu + X * 0.42 * s
        o.poutre(t, c + Y * g.h + X * 0.42 * s, 0.061, metal, LAITON)
    if n == 20:
        for j in range(20):
            v = radial(j * tau / 20.0)
            p = c + v * 5.317 + Y * 2.93
            aiguille(o, p, v.cross(Y), Y, 0.521, OR, teinte)
            o.poutre(p + Y * 0.52, p + Y * 1.52, 0.033, OR, LAITON)
        g.feu(milieu - Y * 0.961, JAUNE, 11.774, 2.911)


def passage_froid(g):
    """Le seuil caché est entrebâillé. Ses joints suivent les lits de pierre."""
    o, c = g.lot("PierreEtGivre"), g.c
    haut = g.h
    valeurs = {n: q((x, z)) for n, x, z, _ in g.d["stations"]}
    refuge = valeurs["Refuge"]
    porte = valeurs["Joint de pierre"]
    disque_central = valeurs["Disque de la salle cachée"]
    # Meuble bas et quatre dés. L'alignement gauche du couloir demeure libre.
    for i in (-1, 1):
        for j in (-1, 1):
            t = refuge + X * (-5.621 if i < 0 else 4.472) + Z * (3.61 * j)
            o.bloc(t + Y * haut * 0.5, (0.932, haut, 0.932), OMBRE, BLOC)
            c.bloc(t + Y * haut * 0.5, (0.932, haut, 0.932), OMBRE, BLOC)
            for h in (0.271, haut - 0.262):
                o.bloc(t + Y * h, (1.187, 0.417, 1.187), ETAIN, GRÈS)
            aiguille(o, t - Z * j * 0.478 + Y * 2.212, X, Y, 0.716, ETAIN, GIVRE)
    t = refuge + X * 3.23 - Z * 2.73
    o.bloc(t + Y * 0.476, (1.137, 0.844, 3.148), "614a3b", BOIS)
    o.bloc(t + Y * 0.948, (1.339, 0.133, 3.292), ETAIN, GRÈS)
    c.bloc(t + Y * 0.491, (1.328, 0.991, 3.2), ETAIN, GRÈS)
    for j in range(3):
        disque(o, t + Y * 1.11 + Z * (j - 1) * 0.84, Y, 0.278, 0.187, GIVRE, ÉMAIL, 10)
    # La coupe transversale au coude se lit dans la pierre, sans cartel au joueur.
    for i in range(12):
        h = 0.337 * i
        for s in (-1, 1):
            a = porte + Z * s * 1.191 + Y * (h + 0.164)
            o.bloc(a, (1.276, 0.322, 0.52), melange(g.pierre, 0.863 + 0.042 * (i % 3)), BLOC)
            if i >= 9 and s == 1:
                o.bloc(porte + Y * (h + 0.164), (1.281, 0.322, 1.954), melange(g.pierre, 0.937), BLOC)
    for s in (-1, 1):
        t = porte + Z * 0.997 * s
        c.bloc(t + Y * 1.51, (1.243, 3.02, 0.244), g.pierre, BLOC)
        o.bloc(t + X * 0.745 + Y * 1.47, (0.132, 2.96, 0.144), NOIR, FER)
    centre = disque_central
    for i in range(16):
        t = radial(tau * i / 16.0)
        v = t.cross(Y)
        a = centre + t * 3.77
        if abs(a.z - centre.z) > 1.361 or a.x > centre.x:
            o.fut(a, a + Y * haut, 0.297, 0.186, OMBRE, GRÈS, 8)
            c.fut(a, a + Y * haut, 0.298, 0.186, NOIR, BLOC, 8)
            for y in (0.22, 0.61, 3.34):
                disque(o, a + Y * y, Y, 0.308, 0.09, ETAIN, FER, 8)
            aiguille(o, a - t * 0.262 + Y * 2.067, v, Y, 0.46, ETAIN, GIVRE)
        for r in (1.42, 2.66):
            a = centre + Y * 0.026 + t * r
            o.poutre(a, a + t * 0.445, 0.032, GIVRE, LAMPE, 0.083)
    for r in (1.24, 2.01, 2.424, 3.367):
        anneau(o, centre + Y * 0.019, X, Z, r, 0.031, GIVRE, LAMPE, 48)
        anneau(o, centre + Y * (haut - 0.183), X, Z, r, 0.086, ETAIN, LAITON, 36)
    disque(o, centre + Y * 0.01, Y, 1.197, 0.02, BLEU, ÉMAIL, 28)
    for i in range(4):
        t = centre + radial(tau * i / 4.0) * 2.447
        g.feu(t + Y * 2.547, GIVRE, 7.99, 2.273)
    g.feu(refuge + Y * 2.56, "dceeff", 10.445, 2.63)


def decoration(g):
    musee(g)
    if g.n == FROID:
        passage_froid(g)
    else:
        cabinet(g)


def cabinet(g):
    """Le sujet de la voûte se lit aussi à hauteur d'œil, dans une niche libre de circulation."""
    x, z, angle = g.b["presentoir"]
    t = point(x, 0.0, z)
    u = radial(angle)
    v = u.cross(Y)
    o = g.lot("Cabinet")
    c = g.c
    teinte, metal = g.lueur, g.metal
    base = equerre(u)
    n = g.n
    disque(o, t + Y * 0.167, Y, 1.311, 0.331, OMBRE, GRÈS, 10)
    disque(o, t + Y * 0.351, Y, 1.211, 0.113, metal, LAITON, 10)
    o.fut(t + Y * 0.379, t + Y * 0.939, 0.751, 0.953, BLEU, ÉMAIL, 10)
    disque(o, t + Y * 0.973, Y, 1.265, 0.188, metal, FER, 10)
    disque(o, t + Y * 1.078, Y, 1.113, 0.046, LAIT, GRÈS, 10)
    c.fut(t, t + Y * 1.104, 1.313, 1.231, BLEU, FER, 10)
    c.bloc(t + Y * 1.932, (2.319, 1.631, 1.211), NOIR, FER, base)
    for i in range(10):
        w = radial(i * tau / 10.0)
        o.poutre(t + w * 0.751 + Y * 0.382, t + w * 0.974 + Y * 0.91, 0.061, OR, LAITON)
        disque(o, t + w * 1.002 + Y * 0.996, w, 0.063, 0.149, teinte, LAMPE, 8)
    q = t + Y * 1.1
    centre = q + Y * 0.835
    if n in (1, 5, 7, 19):
        disque(o, centre - v * 0.087, v, 0.757, 0.196, NOIR, ÉMAIL, 20)
        anneau(o, centre, u, Y, 0.823, 0.077, metal, LAITON, 30)
        for i in range(16):
            w = u * cos(i * tau / 16.0) + Y * sin(i * tau / 16.0)
            h = centre + w * 0.619
            o.poutre(h, h + w * (0.359 if n == 7 else 0.11), 0.116 if n == 7 else 0.035, OR, LAITON)
        if n == 19:
            for i in range(6):
                anneau(
                    o,
                    centre + v * (0.07 * i),
                    u,
                    Y,
                    0.592 - i * 0.073,
                    0.044,
                    OR if i % 2 else teinte,
                    LAITON,
                    18,
                )
            o.boule(centre + v * 0.338, (0.241, 0.241, 0.241), teinte, LAMPE, 9, 5)
        elif n == 1:
            for s in (-1, 1):
                o.poutre(
                    centre + v * 0.1,
                    centre + v * 0.1 + (u * 0.261 + Y * 0.51) * s,
                    0.079,
                    teinte if s == 1 else JAUNE,
                    LAMPE,
                    0.131,
                )
        elif n == 5:
            for i in range(5):
                w = u * cos(i * tau / 5.0) + Y * sin(i * tau / 5.0)
                a = centre + v * 0.063 + w * 0.332
                anneau(o, a, u, Y, 0.174, 0.031, OR, LAITON, 10)
                disque(o, a, v, 0.06, 0.116, teinte, LAMPE, 6)
        else:
            for i in range(6):
                w = u * cos(i * tau / 6.0) + Y * sin(i * tau / 6.0)
                o.poutre(centre + v * 0.046, centre + v * 0.046 + w * 0.65, 0.084, teinte, ÉMAIL, 0.16)
    elif n in (2, 6, 8, 14, 16):
        for i in range(9):
            h = q + u * (i - 4) * 0.213
            haut = h + Y * (1.281 + 0.428 * cos(0.713 * i + n))
            if n == 2:
                o.fut(h, haut, 0.061, 0.041, OR, LAITON, 8)
                o.fut(h + Y * 0.322, h.lerp(haut, 0.731), 0.124, 0.129, teinte, ÉMAIL, 8)
            elif n == 6:
                o.poutre(h, haut, 0.072, metal, BOIS)
                if i < 8:
                    for j in range(6):
                        a = h + Y * (0.109 + j * 0.134)
                        o.poutre(
                            a + v * (-1) ** (i + j) * 0.086,
                            a + u * 0.213 - v * (-1) ** (i + j) * 0.086,
                            0.072,
                            OR,
                            BOIS,
                        )
            elif n == 16:
                a = h.lerp(haut, 0.31)
                o.fut(h, a, 0.083, 0.061, metal, FER, 8)
                for s in (-1, 1):
                    o.poutre(a + u * s * 0.041, haut + u * s * 0.063, 0.024, teinte, LAITON)
            else:
                o.fut(h, haut, 0.098, 0.096, metal, LAITON, 9)
                disque(o, haut, Y, 0.082, 0.021, NOIR, FER, 9)
                for j in range(3 if n == 14 else 1):
                    disque(o, h + Y * (0.422 + j * 0.151), Y, 0.118, 0.074, teinte, ÉMAIL, 8)
    elif n in (3, 4, 11, 15, 20):
        if n == 3:
            o.poutre(q - X * 0.921 + Y * 0.646, q + X * 0.921 + Y * 0.646, 0.171, LAIT, GRÈS)
            for i in range(-4, 5):
                t = q + X * 0.177 * i
                for s in (-1, 1):
                    o.courbe(
                        [t + Y * 0.633, t + Z * s * 0.436 + Y * 0.552, t + Z * s * 0.518 + Y * 0.116],
                        [0.071, 0.044, 0.019],
                        LAIT,
                        GRÈS,
                        6,
                    )
                o.fut(t + Y * 0.644, t + Y * (1.412 - 0.11 * abs(i)) + X * 0.123, 0.117, 0.016, OR, GRÈS, 6)
        elif n == 20:
            for i in range(9):
                w = radial(tau * i / 9.0)
                aiguille(o, q + w * 0.641 + Y * 0.659, w.cross(Y), Y, 0.631, OR, teinte)
            o.boule(centre, (0.327, 0.52, 0.327), LAIT, LAMPE, 10, 6)
        else:
            for i in range(18):
                w = radial(i * 2.399)
                longueur = 0.641 + 0.26 * cos(i * 1.637)
                hauteur = (1.376 if n == 11 else 0.847) - 0.371 * sin(2.17 * i)
                a = q + w * longueur + Y * hauteur
                o.courbe([q, q.lerp(a, 0.63) - Y * 0.16, a], [0.078, 0.054, 0.011], OR, LAITON, 6)
                feuille(
                    o,
                    q + w * 0.174,
                    a - q - w * 0.174,
                    w.cross(Y) * (0.237 if n == 15 else 0.131),
                    LAIT if n == 15 else teinte,
                    vent=0.0,
                    mat=ÉMAIL,
                )
    else:
        for i in range(13):
            w = radial(i * 2.399)
            h = q + w * (0.196 + 0.82 * (i / 13.0) ** 0.5)
            sommet = h + Y * (1.444 - 0.041 * i + 0.229 * sin(i * 0.713))
            if n == 12:
                o.bloc(h.lerp(sommet, 0.5), (0.261, (sommet - h).length, 0.266), LAIT, GRÈS)
            elif n in (9, 13):
                o.fut(h, sommet, 0.036, 0.042, metal, LAITON, 6)
                o.boule(sommet, (0.121, 0.189, 0.121), teinte, LAMPE, 9, 5)
            else:
                o.fut(h, sommet, 0.178, 0.161, metal, ÉMAIL, 6)
                o.fut(sommet, sommet + Y * 0.181, 0.161, 0.031, teinte, LAMPE, 6)
    g.feu(centre + v * 0.991 + Y * 0.73, teinte, 5.25, 1.08)
