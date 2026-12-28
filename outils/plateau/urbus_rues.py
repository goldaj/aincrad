"""Petits ouvrages à hauteur de marche. Les perrons restent dégagés."""

from math import sin, tau
from random import Random

from ensembles_blender import anneau, radial
from maillage import (
    X,
    Y,
    Z,
    rotation,
    melange,
    FER,
    LAITON,
    ÉMAIL,
    BOIS,
    GRÈS,
    ÉTOFFE,
    TERRE,
    LAMPE,
    LIMBE,
    PETALE,
)
from urbus_flore import feuille

BRONZE = "b87939"
MIEL = "e6b869"
FERRE = "493837"


def ferrures(o, i):
    """Platines forgées et galons aux seuils, du côté de la rue comme de la cour."""
    for s in (-1, 1):
        p = Z * s * 4.277
        u = X * s
        n = Z * s
        for h in (0.534, 1.869):
            b = p + Y * h - u * 0.576
            o.bloc(b + u * 0.16, (0.534, 0.076, 0.054), FERRE, FER)
            o.bloc(b, (0.093, 0.218, 0.057), FERRE, FER)
            for x in (0.0, 0.177, 0.345):
                q = b + u * x + n * 0.028
                o.fut(q, q + n * 0.029, 0.024, 0.016, MIEL, LAITON, 5)
            if i % 2 == 0:
                for k in (-1, 1):
                    o.poutre(b + u * 0.183, b + u * 0.344 + Y * 0.116 * k, 0.037, FERRE, FER)
        a = p + Y * 1.07 + u * 0.381
        o.bloc(a, (0.14, 0.367, 0.065), FERRE, FER)
        o.fut(a - Y * 0.129, a - Y * 0.129 + n * 0.047, 0.029, 0.022, MIEL, LAITON, 7)
        for k in (-1, 1):
            t = p + u * 0.755 * k - n * 0.093
            o.bloc(t + Y * 1.279, (0.13, 2.38, 0.171), "7a4831", BOIS)
            for h in (0.46, 2.14):
                o.bloc(t + Y * h, (0.19, 0.113, 0.211), BRONZE, LAITON)
        o.bloc(p + Y * 2.351, (1.89, 0.088, 0.153), "a56941", BOIS)
        for k in (-1, 0, 1):
            b = p + Y * 2.365 + u * k * 0.17 + n * 0.083
            o.bloc(b, (0.074, 0.074, 0.033), MIEL, LAITON, ((X + Y).normalized(), (Y - X).normalized(), Z))
        # Bord de pierre marquant le nez du perron.
        o.bloc(Z * 4.618 * s + Y * 0.18, (1.939, 0.105, 0.093), "e2be86", GRÈS)


def pot(o, i):
    r = Random(1390 + i)
    terre = ["a95636", "396776", "c79551", "915743"][i]
    col = ["82a241", "497945", "45856e", "78a342"][i]
    motif = ["fc925e", "f6c55a", "c5a3f6", "fef3df"][i]
    h = [0.605, 0.411, 0.814, 0.507][i]
    for b, f, r1, r2 in (
        (-0.36, 0.07, 0.155, 0.218),
        (0.07, 0.59, 0.22, 0.337),
        (0.59, 0.87, 0.337, 0.275),
        (0.87, 1.0, 0.303, 0.311),
    ):
        o.fut(Y * b * h, Y * f * h, r1, r2, terre, TERRE if i % 2 == 0 else ÉMAIL, 12)
    for k in (0.116, 0.824):
        anneau(o, Y * (k * h), X, Z, 0.231 if k < 0.5 else 0.287, 0.023, MIEL, LAITON, 12)
    o.fut(Y * 0.918 * h, Y * 1.01 * h, 0.273, 0.273, "5e4132", TERRE, 10)
    p = Y * h
    for j in range(19):
        u, _, n = rotation(j * 2.391)
        b = p + u * r.uniform(0.035, 0.217)
        c = b + Y * r.uniform(0.16, 0.53) + u * 0.128
        if i == 1:
            c += Y * r.uniform(0.27, 0.58)
        o.fut(b - Y * 0.066, c, 0.014, 0.006, col, LIMBE, 4, cap=False)
        for k in range(5):
            q = b.lerp(c, k * 0.18)
            t = q + u * 0.082 + n * 0.143 * (-1) ** k + Y * r.uniform(0.015, 0.183)
            feuille(o, q, t, (u + Y * 0.19) * 0.064, melange(col, r.uniform(0.81, 1.34)))
        if j % 4 == 0:
            continue
        if i == 2:
            for k in range(4):
                t = c + Y * 0.04 * k + u * 0.014 * sin(k)
                o.fut(t, t + Y * 0.05, 0.039, 0.022, motif, PETALE, 5)
        else:
            for k in range(6):
                a, _, v = rotation(k * tau / 6 + j)
                t = c + a * 0.072 + Y * 0.047
                o.face([c, t + v * 0.039, t + a * 0.026, t - v * 0.038], motif, PETALE)
            o.fut(c, c + Y * 0.042, 0.038, 0.026, "edac49", PETALE, 6)


def prevoir(g):
    for i in range(4):
        pot(g.modele("Vase" + str(i)), i)
    # Des tables hautes et leur petit déjeuner sur le parvis de l'auberge.
    o = g.modele("Gueridon")
    t = Y * 0.813
    o.fut(-Y * 0.141, Y * 0.147, 0.417, 0.212, "685039", BOIS, 8)
    o.fut(Y * 0.106, t, 0.106, 0.08, "7e5639", BOIS, 8)
    o.fut(t - Y * 0.091, t, 0.608, 0.618, "b37b44", BOIS, 14)
    anneau(o, t - Y * 0.053, X, Z, 0.616, 0.026, BRONZE, LAITON, 16)
    for s in (-1, 1):
        b = t + X * 0.305 * s + Z * 0.13 * s
        o.fut(b, b + Y * 0.026, 0.157, 0.173, "f4e3ba", ÉMAIL, 12)
        o.fut(b + Y * 0.024, b + Y * 0.139, 0.081, 0.099, "84bdba", ÉMAIL, 10)
        o.fut(b + Y * 0.132, b + Y * 0.144, 0.091, 0.087, "593b28", ÉMAIL, 10)
        anneau(o, b + X * 0.092 * s + Y * 0.087, X, Y, 0.052, 0.014, "f2d394", ÉMAIL, 9)
    b = t + Z * 0.18
    o.fut(b, b + Y * 0.206, 0.118, 0.074, "af542d", TERRE, 9)
    for j in range(5):
        d = b + Y * 0.18
        e = d + radial(j * 2.4) * 0.123 + Y * (0.162 + j * 0.022)
        o.fut(d, e, 0.01, 0.006, "769149", LIMBE, 4)
        o.boule(e, (0.06, 0.067, 0.058), "ffcb4b" if j % 2 else "f3a98e", PETALE, 6, 3)


def libre(g, b, rayon):
    for nom, x, z, w, d, a in g.carte.ouvrages:
        if nom == "portail":
            continue
        u, _, n = rotation(a)
        delta = b - X * x - Z * z
        if abs(delta.dot(u)) < w / 2 + rayon and abs(delta.dot(n)) < d / 2 + rayon:
            return False
    for nom in (
        "Fanal",
        "Vase0",
        "Vase1",
        "Vase2",
        "Vase3",
        "Gueridon",
        "Banc",
        "Parterre",
        "Cave",
        "Charrette",
    ):
        for x, y, z, *_ in g.plan["motifs"].get(nom, ()):
            if (x - b.x) ** 2 + (z - b.z) ** 2 < (
                rayon + (1.71 if nom in ("Charrette", "Parterre", "Banc") else 0.68)
            ) ** 2:
                return False
    return True


def installer(g):
    # Les objets sont toujours placés sur la triangulation de jeu. Un seuil reçoit
    # au plus deux pots et les rangées du marché restent accessibles par les axes.
    r = Random(273193)
    for nom, poses in list(g.plan["motifs"].items()):
        if not nom.startswith(("Maison", "Echoppe")):
            continue
        for x, y, z, a, sx, sy, sz in poses:
            u, _, n = rotation(a)
            p = X * x + Y * y + Z * z
            if nom == "Echoppe3":
                for s in (-1, 1):
                    b = p + u * 3.411 * s + n * 6.616
                    t = g.sol(b.x, b.z)
                    if libre(g, t, 0.72):
                        g.poser("Gueridon", t, s * 0.85)
                        g.appuis.fut(t - Y * 0.17, t + Y * 0.806, 0.535, 0.615, "ffffff", n=9)
                b = p + Y * 2.417 + n * 5.36
                g.plan["lumieres"].append([*b, "ffc583", 4.87, 1.514, 0.0])
            elif nom == "Echoppe1":
                for s in (-1, 1):
                    b = p + X * 5.952 + Y * 2.276 + Z * 1.774 * s
                    g.plan["lumieres"].append([*b, "ffddae", 3.325, 1.344, 0.0])
            for s in (-1, 1):
                if not nom.startswith("Echoppe") and r.random() < 0.473:
                    continue
                b = p + u * s * (0.992 * sx + r.uniform(0.503, 0.699)) + n * (4.0 * sz + 0.721)
                b = g.sol(b.x, b.z)
                if min(abs(b.x), abs(b.z)) < 3.86 or not libre(g, b, 0.522):
                    continue
                k = r.randrange(4)
                scale = r.uniform(0.773, 1.195)
                g.poser("Vase" + str(k), b, r.uniform(0, tau), scale)
                g.appuis.fut(b - Y * 0.167, b + Y * (0.566 * scale), 0.287 * scale, 0.319 * scale, "ffffff", n=6)


def auvent(o, i, col):
    # La tablette tournée vers les visiteurs porte les mêmes produits que le haut de l'étal.
    for j in range(18):
        t = X * ((j - 8.5) * 0.427) + Y * 2.293 + Z * 2.017
        o.boule(t, (0.214, 0.157, 0.045), col if j % 2 == 0 else "ffebba", ÉTOFFE, n=8, etages=4)
        b = t - Y * 0.125
        o.fut(b - X * 0.081, b + X * 0.081, 0.016, 0.016, "edc477", ÉTOFFE, 5)
    for s in (-1, 1):
        p = X * 2.153 * s + Y * 2.543 + Z * 0.965
        o.poutre(p, p + Y * 0.42, 0.038, FERRE, FER)
        o.fut(p - Y * 0.592, p - Y * 0.128, 0.13, 0.159, "ffca7c", LAMPE, 7)
        o.fut(p - Y * 0.159, p, 0.203, 0.041, BRONZE, LAITON, 7)
        o.fut(p - Y * 0.649, p - Y * 0.556, 0.071, 0.165, BRONZE, LAITON, 7)
        for k in range(5):
            b = p + radial(k * 1.257) * 0.146
            o.fut(b - Y * 0.564, b - Y * 0.147, 0.015, 0.013, FERRE, FER, 4)
        for x in (-3.46, 3.46):
            t = X * x + Z * 1.53 * s
            for h in (0.18, 1.053, 2.218):
                o.bloc(t + Y * h, (0.217, 0.092, 0.218), BRONZE, LAITON)
            o.poutre(t + Y * 1.874, t + Y * 2.436 - X * 0.466 * (1 if x > 0 else -1), 0.101, "885b37", BOIS)
        # Cordelettes et bouquets séchés ne pendent qu'à l'arrière.
        for j in range(7):
            a = X * (s * (0.533 + j * 0.367)) + Y * 2.421 - Z * 1.449
            b = a - Y * (0.304 + 0.167 * sin(j * 4.5))
            o.fut(a, b, 0.017, 0.017, MIEL, ÉTOFFE, 4)
            for k in range(6):
                d = radial(k * tau / 6 + j)
                c = b + d * 0.117 - Y * (0.261 + 0.098 * sin(j * 2.39 + k))
                feuille(o, b, c, d.cross(Y) * 0.061, ["8ba244", "73903b", "969c46"][i])
                if k % 2 == 0:
                    o.boule(c, (0.066, 0.093, 0.069), ["d76a34", "ebd092", "f7bd4d"][i], TERRE, 5, 3)
    for j in range(3):
        q = X * (j - 1) * 2.12 + Z * 0.987
        o.bloc(q + Y * 0.865, (1.981, 0.116, 0.067), MIEL, BOIS)
        o.bloc(q + Y * 0.214, (1.981, 0.128, 0.071), "805137", BOIS)
        b = q + Y * 0.731 + Z * 0.089
        o.bloc(b, (0.627, 0.377, 0.067), col, ÉMAIL)
        o.bloc(b + Z * 0.044, (0.543, 0.303, 0.039), "ecc789", BOIS)
        for k in range(3):
            t = b + X * ((k - 1) * 0.142) + Z * 0.093
            o.boule(t, (0.057, 0.069, 0.033), col if k != 1 else "64391e", ÉMAIL, n=6, etages=3)
        for k in (-1, 1):
            t = q + X * 0.771 * k
            o.poutre(t + Y * 0.284, t + Y * 0.772 - X * 0.354 * k, 0.052, "663c2d", BOIS)


def dessert(o, b, j, k):
    """Quatre plateaux différents. La pâtisserie s'ouvre sur le côté est."""
    if j in (0, 2):
        o.fut(b - Y * 0.086, b + Y * 0.036, 0.111, 0.137, "c77736", TERRE, 10)
        o.fut(b + Y * 0.027, b + Y * 0.061, 0.115, 0.122, "fff2ce", ÉMAIL, 10)
        for z in range(6):
            t = b + radial(z * tau / 6 + k) * 0.081 + Y * 0.072
            o.boule(t, (0.042, 0.043, 0.039), "ffefd1", ÉMAIL, 5, 3)
        if j == 0:
            t = b + Y * 0.111
            o.boule(t, (0.061, 0.071, 0.061), "ae2536", ÉMAIL, 7, 4)
            o.fut(t + Y * 0.058, t + Y * 0.139 + X * 0.036, 0.008, 0.006, "769347", BOIS, 4)
        else:
            for t in (b + X * 0.034, b - X * 0.034 + Z * 0.028, b - X * 0.041 - Z * 0.028):
                o.boule(t + Y * 0.113, (0.043, 0.038, 0.041), "514177", ÉMAIL, 6, 3)
    elif j == 1:
        o.boule(b, (0.116, 0.097, 0.149), "dda35b", TERRE, 8, 4)
        for d in (-1, 0, 1):
            o.poutre(
                b + Y * 0.081 - Z * (0.056 * d) - X * 0.054,
                b + Y * 0.087 - Z * (0.058 * d + 0.023) + X * 0.058,
                0.021,
                "f8c56d",
                TERRE,
            )
    else:
        o.taille_douce(b - Y * 0.027, (0.216, 0.143, 0.236), "9e542d", TERRE, coupe=0.034)
        for h in (-0.061, 0.036):
            o.bloc(b + Y * h, (0.219, 0.022, 0.241), "f6d08e", ÉMAIL)
        o.taille_douce(b + Y * 0.062, (0.232, 0.044, 0.243), "532c25", ÉMAIL, coupe=0.023)
        o.boule(b + Y * 0.11, (0.045, 0.055, 0.046), "de4133", ÉMAIL, 6, 4)
        for s in (-1, 1):
            q = b + Y * 0.112
            feuille(o, q, q + X * 0.068 + Z * 0.063 * s + Y * 0.027, Z * 0.026, "749749")
