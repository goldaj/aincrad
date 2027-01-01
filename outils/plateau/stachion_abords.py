"""Les interstices de Stachion. Inventés pour le trajet place – auberge.

Les toits restent plats. Les couleurs viennent des émaux, des textiles,
des agrumes et des petites terrasses hors des voies de la carte 006.
Les seuils, les chambres et le dessin de la place ne changent pas.
"""
from math import cos, sin, tau, pi
from random import Random

from fabrique_blender import (
    losange_creux,
    Fabrique, point, X, Y, Z, pale, disque, anneau, lanterne, radial, equerre,
    feuille, PLEIN, BOIS, FER, LAITON, ÉMAIL, ÉTOFFE, GRÈS, TERRE, TRONC,
    TOILE, FRUIT, CUIVRE, ROOT,
)
from karluin_rue import pot, gerbe
from karluin_verger import brassee
from stachion_abords_plan import VARIANTES, implantation
from stachion_parcelles import X0, Z0

BANQUE = "abords_treilles"
FIN = "abords_email"
ZERO = point(0., 0., 0.)
LIN, MIEL, BRIQUE, CHENE = "f4e3b9", "dbaa67", "a3553e", "89513c"
NOYER, FERME, OR, CUIVRE_VIEUX = "553331", "373041", "e6b461", "b16b43"
CRAIE, CALCAIRE, FROID = "dfd6bd", "b7ad9c", "787884"
VERTS = ("567532", "679935", "9fb44c", "395f38", "708338")
TONS = (
    ("27677b", "469e94", "e7ad37"),
    ("ae4339", "d37143", "e7b958"),
    ("306b45", "8ba443", "b1455b"),
    ("6e3955", "ba455e", "e5b54e"),
    ("315384", "6e91b1", "c74b48"),
)


def bloc(o, c, t, taille, ton, mat=GRÈS, u=X):
    o.bloc(t, taille, ton, mat, equerre(u))
    if c is not None:
        c.bloc(t, taille, ton, PLEIN, equerre(u))


def dallette(o, p, l, e, ton):
    pale(o, p + Y * .014, X, -Z, l, e, ton, GRÈS)


def seuil(o, d, l, e, couleurs):
    a, b, t = couleurs
    dallette(o, ZERO, l, e, CALCAIRE)
    pale(o, Y * .021, X, -Z, l - .52, e - .52, "bea68a", GRÈS)
    for s in (-1, 1):
        for u, v, w, h in ((X, Z, l, e), (Z, -X, e, l)):
            p = v * ((h * .5 - .127) * s)
            pale(o, p + Y * .023, u, -v, w - .264, .135, a, ÉMAIL)
            for k in range(-2, 3):
                q = p + u * (k * .232) + Y * .029
                disque(d, q, Y, .118 if not k else .096, .012, t if k % 2 else LIN, ÉMAIL, 4)
    for i in (-1, 1):
        for j in (-1, 1):
            t0 = X * ((l * .5 - .145) * i) + Z * ((e * .5 - .145) * j)
            disque(o, t0 + Y * .026, Y, .139, .029, b, ÉMAIL, 8)


def bord(o, d, c, k, couleurs, r):
    # Une frise mesure deux groupes de neuf pas de vingt centimètres.
    a, b, t = couleurs
    dallette(o, ZERO, 3.592, .756, "c4b598")
    for s in (-1, 1):
        pale(o, Z * (.278 * s) + Y * .022, X, -Z, 3.592, .044, a, ÉMAIL)
    for j in range(18):
        t0 = X * (.2 * (j - 8.5))
        pale(o, t0 + Y * .023, X, -Z, .191, .392, a if j % 3 else b, ÉMAIL)
        if j in (3, 5, 12, 14):
            pale(d, t0 + Y * .027, X, -Z, .113, .118, LIN, ÉMAIL)
        if j in (4, 13):
            disque(o, t0 + Y * .03, Y, .186, .009, OR, ÉMAIL, 4)
            disque(d, t0 + Y * .039, Y, .091, .009, t, ÉMAIL, 6)


def support(o, d, c, q, h, ton, ep=.204):
    c.bloc(q + Y * (h * .5), (ep * 1.382, h, ep * 1.382), CRAIE)
    for y, t, a, b, col, mat in (
            (.214, .454, .254, .235, CALCAIRE, GRÈS), (.504, .163, .248, .187, CRAIE, GRÈS),
            ((.54 + h) * .5, h - .54, ep * .708, ep * .577, ton, BOIS),
            (h - .265, .183, .133, .232, MIEL, BOIS), (h - .101, .183, .217, .235, ton, BOIS)):
        o.fut(q + Y * (y - t * .5), q + Y * (y + t * .5), a, b, col, mat, 8)
    for y in (.306, .651, h - .393, h - .097):
        disque(d, q + Y * y, Y, .256 if y < .41 or y > h - .2 else .162, .045, OR, LAITON, 8)


def demi_lune(o, d, c, q, u, t):
    # Deux crochets courbes se rejoignent sous chaque lanterne.
    v = u.cross(Y)
    anneau(o, q, u, Y, .462, .045, t, FER, 12, -pi / 2, pi / 2)
    d.poutre(q + v * .087, q + u * .321 + Y * .337, .041, OR, LAITON)
    o.poutre(q + Y * .45, q + Y * .45 + u * .923, .08, NOYER)
    a = q + u * .771
    d.fut(a + Y * .46, a + Y * .272, .021, .021, FERME, FER, 6)
    lanterne(o, a, u, 1.098, "ffde92", FERME)


def aiguille(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    seuil(o, d, 1.68, 1.68, couleurs)
    h = 4.77 if k else 4.21
    support(o, d, c, ZERO, h, a, .261)
    for s in (-1, 1):
        demi_lune(o, d, c, Y * (h - 1.111), X * s, b)
    for y, r0, r1, col in ((h, .211, .408, a), (h + .392, .408, .054, t)):
        o.fut(Y * y, Y * (y + .392), r0, r1, col, ÉMAIL, 6)
    anneau(d, Y * (h + .399), X, Y, .566, .042, OR, LAITON, 4)
    disque(o, Y * (h + .82), Y, .086, .124, OR, LAITON, 8)


def vase(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    seuil(o, d, 2.141, 2.141, couleurs)
    disque(o, Y * .126, Y, .887, .261, CALCAIRE, GRÈS, 8)
    disque(o, Y * .304, Y, .841, .116, CRAIE, GRÈS, 8)
    c.fut(-Y * .018, Y * 1.527, .831, .646, a, PLEIN, 8)
    pot(o, Y * .361, .786, 1.196, a, True, 12)
    disque(o, Y * 1.539, Y, .514, .051, NOYER, TERRE, 12)
    for j in range(12):
        u = radial(tau * (j + .5) / 12)
        q = u * .767 + Y * .954
        disque(d, q, u, .154, .054, OR, LAITON, 4)
        disque(d, q + u * .034, u, .088, .041, b, ÉMAIL, 4)
    for i in range(7):
        u = radial(i * 2.4)
        q = Y * 1.55 + u * .286
        gerbe(d, q, r, 1.139, True, VERTS, 6)
        o.fut(q, q + Y * (.687 + .169 * cos(i * 4.004)) + u * .124, .029, .014, VERTS[0], TRONC, 5)
        for j in range(3):
            extr = q + Y * (.294 + .129 * j) + u * (.074 + .123 * sin(j * 3.14))
            feuille(o, extr, u * .452 + Y * (.341 - .118 * j), u.cross(Y) * .162,
                    r.choice(VERTS), 14.)
        o.boule(q + Y * (.697 + .169 * cos(i * 4.004)) + u * .124, (.143, .143, .143),
                t if i % 2 else "f1b666", FRUIT, 6, 4)


def bosquet(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    seuil(o, d, 5.583, 5.274, couleurs)
    for y, h, r0, r1, col, mat in (
            (.006, .189, 2.237, 2.237, CALCAIRE, GRÈS), (.195, .473, 2.101, 2.053, a, ÉMAIL),
            (.668, .123, 2.209, 2.176, CRAIE, GRÈS), (.789, .031, 1.79, 1.79, NOYER, TERRE)):
        o.fut(Y * y, Y * (y + h), r0, r1, col, mat, 12)
    c.fut(-Y * .01, Y * .791, 2.218, 2.199, NOYER, PLEIN, 12)
    c.fut(Y * .77, Y * 3.529, .369, .206, NOYER, PLEIN, 8)
    h = (4.337, 5.044, 3.754, 4.62)[k]
    q = Y * h + X * .083
    o.courbe([Y * .782, Y * 1.492, Y * 2.409 - X * .267, q], [.496, .338, .237, .113],
             NOYER, TRONC, 8, lisser=True)
    tons = (("417744", "5a944c", "73ae43", "89a442"), ("607c26", "779b31", "aab246"),
            ("924854", "b44c56", "d67f7c", "cb594f"), ("39705f", "599969", "8bab49"))[k]
    for i in range(11):
        u = radial(i * 2.399 + k)
        p0 = (Y * 2.409 - X * .267).lerp(q, .09 * i)
        b0 = q + u * (1.846 - .109 * i) + Y * (.194 * i - .713)
        o.courbe([p0, p0.lerp(b0, .641) + u * .249 - Y * .228, b0],
                 [.162, .091, .023], CHENE, TRONC, 6)
        brassee(o, b0, .95, tons, r, .696, 12)
        for j in range(3):
            u0 = radial(2.404 * j + i)
            p0 = b0 + u0 * .416 - Y * .388
            o.fut(b0, p0, .034, .012, NOYER, TRONC, 5, cap=False)
            d.boule(p0, (.109, .134, .109), ("e79129","d5442e","f9c1a6","df9e29")[k], FRUIT, 6, 4)
            feuille(d, p0 + Y * .064, u0 * .342 + Y * .133, u0.cross(Y)*.131, r.choice(tons))
    for j in range(12):
        u = radial((j + .5) * tau / 12)
        q = u * 2.021 + Y * .413
        disque(o, q, u, .171, .038, t if j % 3 else b, ÉMAIL, 4)
        gerbe(d, u * 1.437 + Y * .814, r, 1.318, True, VERTS, 5)


def banc(o, d, c, q, l, col):
    c.bloc(q + Y * .267, (l, .531, .78), CHENE)
    for i in (-1, 0, 1):
        o.bloc(q + Z * (.257 * i) + Y * .483, (l, .111, .239), CHENE if i else col, BOIS)
    for s in (-1, 1):
        a = q + X * ((l * .5 - .248) * s)
        o.bloc(a + Y * .214, (.198, .426, .714), CALCAIRE, GRÈS)
        o.bloc(a + Y * .359, (.265, .079, .82), col, ÉMAIL)
        for t in (-1, 1):
            disque(d, a + Y * .547 + Z * (.257 * t), Y, .038, .017, OR, LAITON, 6)


def repos(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    seuil(o, d, 5.174, 2.171, couleurs)
    banc(o, d, c, Z * .479, 3.064, a)
    bloc(o, c, Y * .517 - Z * .431, (4.706, 1.041, .857), b, ÉMAIL)
    o.bloc(Y * .944 - Z * .431, (4.832, .162, 1.027), CRAIE, GRÈS)
    for j in range(-5, 6):
        q = X * (.394 * j) - Z * .431
        disque(d, q + Y * .643 + Z * .438, Z, .189, .032, OR, LAITON, 4)
        gerbe(o, q + Y * 1.027, r, 1.137 if j % 2 else 1.47, True, VERTS, 7)
    for s in (-1, 1):
        q = X * (2.136 * s) + Z * .524
        pot(d, q, .324, .475, t, False, 8)
        gerbe(d, q + Y * .467, r, 1.16, True)
        c.fut(q, q + Y * .52, .314, .277, CHENE, PLEIN, 8)


def comptoir(o, d, c, q, k, couleurs, r):
    a, b, t = couleurs
    bloc(o, c, q + Y * .567, (3.712, 1.134, 1.062), a, BOIS)
    o.bloc(q + Y * 1.121, (3.906, .153, 1.176), CHENE, BOIS)
    for i in range(-4, 5):
        h = q + X * (.395 * i) + Y * .589 + Z * .539
        disque(o, h, Z, .249, .067, t if i % 2 else b, ÉMAIL, 4)
        disque(d, h + Z * .046, Z, .127, .043, OR, LAITON, 4)
    for s in (-1, 1):
        for i in range(-2, 3):
            h = q + Y * 1.199 + X * (.681 * i) + Z * (.247 * s)
            if k == 0:
                haut = r.uniform(.286, .587)
                pot(o, h, r.uniform(.149, .229), haut, r.choice(couleurs), i == 0, 7)
                if i % 3 == 1:
                    gerbe(d, h + Y * haut, r, .921, True, VERTS, 5)
            elif k == 1:
                if s < 0:
                    continue
                q0 = h - Z * .251
                col = (a, BRIQUE, b, OR, t)[i + 2]
                for j in range(3):
                    o.taille_douce(q0 + Y * (.078 + .139*j), (.624, .143, .818),
                                   col if j != 1 else LIN, ÉTOFFE, k=2, coupe=.044)
                d.bloc(q0 + Y * .431, (.106, .024, .828), NOYER, BOIS)
                d.bloc(q0 + Z * .416 + Y * .209, (.106, .439, .019), NOYER, BOIS)
                disque(d, q0 + Z * .438 + Y * .226, Z, .086, .024, OR, LAITON, 4)
            else:
                o.fut(h, h + Y * .196, .165, .251, MIEL, BOIS, 8)
                for j in range(5):
                    a0 = h + radial(j * 2.4) * .126 + Y * (.218 + .03 * cos(j))
                    d.boule(a0, (.093, .109, .093), ("eb9f31", "c14532", "95b148")[i % 3], FRUIT, 5, 3)


def toiture(o, d, c, largeur, ep, h, fleche, couleurs, k):
    """Toile à neuf lés sur arceaux parallèles. Les deux flancs restent ouverts."""
    a, b, t = couleurs
    def noeud(i, j):
        x, z = (i / 9 - .5), (j / 8 - .5)
        return X * (x * largeur) + Z * (ep * z) + Y * (h + fleche * cos(z * pi))
    for j in range(8):
        c.face([noeud(0, j), noeud(0, j+1), noeud(9, j+1), noeud(9, j)], NOYER)
        for i in range(9):
            ton = a if i % 2 == 0 else LIN if (k + i) % 4 else t
            o.face([noeud(i, j), noeud(i, j+1), noeud(i+1, j+1), noeud(i+1, j)], ton, TOILE)
        for i in (0, 3, 6, 9):
            o.poutre(noeud(i, j), noeud(i, j + 1), .101, b)
    for j in (0, 8):
        o.poutre(noeud(0, j), noeud(9, j), .116, NOYER)
        for i in range(9):
            p0, p1 = noeud(i, j), noeud(i + 1, j)
            m = (p0 + p1) * .5
            v = (p1 - p0) * .5
            for z in range(6):
                u0, u1 = (z - 3) / 3., (z - 2) / 3.
                a0, a1 = m + v*u0, m + v*u1
                q = a0 - Y * (.234 + .203 * cos(u0 * 1.571))
                w = a1 - Y * (.234 + .203 * cos(u1 * 1.571))
                o.face([a0, q, w, a1], b if i % 2 else a, ÉTOFFE)
                d.poutre(q, w, .032, OR, LAITON)
            disque(d, m - Y * .241, Z, .121, .051, LIN if i % 2 else t, ÉMAIL, 4)


def loge(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    seuil(o, d, 7.663, 4.437, couleurs)
    h = (3.625, 4.031, 3.926)[k]
    z = 1.763
    for s in (-1, 1):
        q = s * X * 3.218
        for sign in (-1, 1):
            t0 = q + Z * (z * sign)
            support(o, d, c, t0, h, a)
            o.poutre(t0 + Y * (h - .751), t0 - sign * Z * .722 + Y * h, .126, MIEL)
        o.poutre(q + Y*h - Z * z, q + Y*h + Z*z, .178, NOYER)
        o.poutre(X * 3.44 + Y*h - Z * (z*s), -X * 3.44 + Y*h - Z * (z*s), .187, CHENE)
    toiture(o, d, c, 7.51, 4.263, h+.166, (.378, .953, 1.31)[k], couleurs, k)
    if k == 2:
        comptoir(o, d, c, -Z * .719, 1, couleurs, r)
    else:
        banc(o, d, c, -Z * .721, 4.008, b)
        for s in (-1, 1):
            p0 = X * (2.51 * s) - Z * .679
            pot(o, p0, .402, .765, b, True, 9)
            gerbe(d, p0 + Y * .759, r, 1.654, True)
            c.fut(p0, p0 + Y * .792, .386, .337, b, PLEIN, 8)
    # Panneaux ajourés au fond, joints des pots hors de l'assise.
    for j in (-1, 1):
        t0 = X * (2.387 * j) - Z * 1.745
        c.bloc(t0 + Y * (h * .5), (1.641, h, .099), NOYER)
        for i in range(-3, 4):
            q = t0 + X * (.221 * i)
            o.poutre(q, q + Y*h, .079, CHENE)
            for l in range(2):
                disque(d, q + Y * (1.681 + l * .37 - .189 * (i % 2)), Z, .158, .124, t, ÉMAIL, 4)
        for x in range(-2, 3):
            q = t0 + Y * .695 + X * (x * .319)
            gerbe(d, q, r, 1.428, True, VERTS, 5)
        bloc(o, c, t0 + Y * .344, (1.716, .694, .412), b, BOIS)
    lanterne(o, Y * (h - .282) - Z * z, X, 1.21)


def halle(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    h = 4.092 + .14 * k
    seuil(o, d, 10.214, 6.688, couleurs)
    for i in (-1, 1):
        for j in (-1, 1):
            q = X * (i * 4.476) + Z * (j * 2.739)
            support(o, d, c, q, h, CHENE if k == 1 else a, .319)
            o.poutre(q + Y * (h - 1.034), q - i * X * .861 + Y * h, .184, CHENE)
            o.poutre(q + Y * (h - 1.034), q - j * Z * .861 + Y * h, .184, CHENE)
        u = Z * (i * 2.739) + Y * h
        o.poutre(u - X * 4.841, u + X * 4.841, .32, a)
        u = X * (i * 4.476) + Y * h
        o.poutre(u - Z * 3.27, u + Z * 3.27, .32, b)
    toiture(o, d, c, 10.176, 6.515, h + .176, 1.226 + .137 * k, couleurs, k)
    comptoir(o, d, c, -Z * 1.33, k, couleurs, r)
    for j in (-1, 1):
        bac = X * (j * 3.882) - Z * 1.56
        bloc(o, c, bac + Y * .39, (1.321, .781, 1.556), b, BOIS)
        for i in range(-1, 2):
            q = bac + Y * .787 + Z * (.433 * i)
            for s in (-1, 1):
                gerbe(d, q + X * (.287 * s), r, 1.618, True, VERTS, 7)
        q = X * (j * 2.919) + Y * (h-.503) + Z * 2.739
        o.fut(q, q + Y * .457, .026, .026, FERME, FER, 6)
        lanterne(o, q - Y * .241, X, 1.219)
    # Les étoffes se relèvent derrière l'étal pour ménager une sortie de côté.
    for j in range(-3, 4):
        q = X * (.681 * j) - Z * 2.738 + Y * h
        w = q - Y * (2.562 - .252 * abs(j))
        col = (b, a, LIN)[j % 3]
        o.face([q - X * .322, w - X * .322, w + X * .322, q + X * .322], col, ÉTOFFE)
        for i in (0, 1, 2):
            disque(d, w + Y * (.151 + .283*i), Z, .138, .026, OR, ÉMAIL, 4)
    c.bloc(Y * (h - 1.256) - Z * 2.739, (4.72, 2.511, .069), NOYER)


def rosace(o, d, c, k, couleurs, r):
    a, b, t = couleurs
    h0 = 4.641 + .223 * k
    disque(o, Y * .019, Y, 3.039, .039, CALCAIRE, GRÈS, 16)
    anneau(o, Y * .037, X, Z, 2.772, .028, a, ÉMAIL, 24)
    support(o, d, c, ZERO, h0, NOYER, .31)
    for i in range(12):
        u, v = radial(i*tau/12), radial((i+1)*tau/12)
        q, w = u * 2.958 + Y * 3.455, v * 2.958 + Y * 3.455
        m, n = u * 1.236 + Y * (h0 - .758), v * 1.236 + Y * (h0 - .758)
        p0 = Y * h0
        o.face([q, m, n, w], (a, LIN, b)[i%3], TOILE)
        o.face([m, p0, n], b if i%2 else a, TOILE)
        c.face([q, p0, w], a)
        o.poutre(p0, m, .079, CHENE)
        o.poutre(m, q, .079, t)
        o.poutre(q, w, .081, a)
        if i % 2 == 0:
            o.poutre(Y * 2.89, m, .073, CHENE)
        bout = (q + w) * .5 - Y * .473
        o.face([q, w, bout], b if i%3 else t, ÉTOFFE)
        disque(d, bout - Y * .068, Y, .086, .158, OR, LAITON, 8)
    o.fut(Y * (h0 - .203), Y * (h0 + .443), .247, .083, t, ÉMAIL, 8)
    o.boule(Y * (h0 + .442), (.209, .237, .209), OR, LAITON, 8, 4)
    disque(o, Y * .468, Y, 1.151, .869, a, GRÈS, 12)
    disque(o, Y * .961, Y, 1.314, .129, CHENE, BOIS, 12)
    c.fut(ZERO, Y * 1.039, 1.249, 1.301, a, PLEIN, 12)
    for i in range(8):
        q = radial(i*tau/8) * .876 + Y * 1.024
        pot(d, q, .214, .42, (a, t, b, LIN)[i%4], False, 7)
        gerbe(d, q + Y * .411, r, .986, True, VERTS, 5)


def corniche(o, d, c, k, couleurs, r):
    # La rangée extérieure prend seulement 15 cm sur la terrasse plate.
    a, b, t = couleurs
    bloc(o, c, Y * .087 + Z * .289, (12., .192, .859), a, ÉMAIL)
    o.bloc(Y * .201 + Z * .304, (12.07, .069, .926), CALCAIRE, GRÈS)
    o.bloc(Y * .064 + Z * .738, (12., .06, .058), OR, LAITON)
    if k % 2:
        for i in range(-4, 5):
            q = X * (1.284 * i) + Z * .421
            o.bloc(q + Y*.619, (.108, .886, .115), b, BOIS)
            disque(d, q + Y*.966, Y, .116, .117, OR, LAITON, 6)
            if i < 4:
                h = .756 - .089 * (i % 2)
                losange_creux(d, q + X*.642 + Y*.623, X, Y, Z,
                              (.589, .431), (.481, .351), .032, t, ÉMAIL)
                disque(o, q + X*.642 + Y*h, Z, .171, .069, a, ÉMAIL, 4)
        o.bloc(Y * 1.074 + Z * .423, (10.511, .093, .163), a, BOIS)
        c.bloc(Y * .643 + Z * .439, (10.434, .931, .103), NOYER)
    else:
        for s in (-1, 1):
            q = X * (4.34 * s) + Z * .261
            bloc(o, c, q + Y * .454, (2.116, .48, .577), b, ÉMAIL)
            for i in (-1, 0, 1):
                gerbe(d, q + Y * .686 + X * (.572 * i), r, 1.318, True)
            o.bloc(q + Y * .577, (2.204, .093, .622), OR, LAITON)
    for i in range(-6, 7):
        a0 = X * (i * .908) - Y * .117
        o.poutre(a0, a0 + Z * .629, .128, CHENE)
        if i % 2:
            d.poutre(a0 - Y * .327, a0 + Z * .623, .064, b)
        else:
            disque(d, a0 + Z * .651, Z, .079, .054, OR, LAITON, 6)


def cypres(o, d, c, k, couleurs, r):
    # Le port des arbres en bac varie avec trois tailles de couronne.
    a, b, t = couleurs
    seuil(o, d, 2.296, 2.296, couleurs)
    for y, h, ra, rb, col, mat in (
            (.023, .16, 1.048, 1.025, CRAIE, GRÈS), (.183, .784, .774, .913, a, ÉMAIL),
            (.967, .177, 1.007, .984, CALCAIRE, GRÈS), (1.143, .016, .764, .764, NOYER, BOIS)):
        o.fut(Y*y, Y*(y+h), ra, rb, col, mat, 8)
    c.fut(ZERO, Y * 1.157, .962, 1., a, PLEIN, 8)
    for j in range(8):
        u = radial((j + .5)*tau/8)
        q = u * .783 + Y * .574
        disque(d, q, u, .239, .051, t, ÉMAIL, 4)
        disque(d, q + u * .044, u, .131, .053, b, ÉMAIL, 6)
        gerbe(d, Y * 1.154 + u * .521, r, .826, True, VERTS, 4)
    h = (4.38, 5.341, 6.427)[k]
    o.fut(Y * 1.11, Y * h, .226, .068, NOYER, TRONC, 8)
    c.fut(Y * 1.11, Y * h, .229, .073, NOYER, PLEIN, 8)
    tons = (("417130", "638936", "9ea53b"), ("285956", "4d7263", "7caa8a"),
            ("356f54", "609441", "8ba13d"))[k]
    for j in range(22):
        f = j / 21
        q = Y * (1.849 + (h - 1.91) * f)
        u = radial(k + j * 2.4)
        rayon = .712 * (1. - .887 * f**1.56)
        t = q + u * rayon + Y * .447
        o.fut(q, t, .059, .023, CHENE, TRONC, 5, cap=False)
        brassee(o, t - u * .278, .242 + .326 * rayon, tons, r, 1.58, 9)
        for i in range(4):
            w = radial(j + i * 1.57)
            feuille(d, t, w * .12 + Y * r.uniform(.23, .418), w.cross(Y) * .087, r.choice(tons))


def fontaine(o, d, c, k, couleurs, r):
    """Les neuf becs en cuivre. L'eau est représentée au repos."""
    a, b, t = couleurs
    for y, h, rayon, col, mat in (
            (.01, .148, 2.716, CALCAIRE, GRÈS), (.158, .372, 2.426, a, ÉMAIL),
            (.528, .169, 2.519, CRAIE, GRÈS), (.697, .018, 2.128, "368c97", ÉMAIL),
            (.716, .194, .832, MIEL, GRÈS), (.91, .978, .684, b, ÉMAIL),
            (1.888, .145, .984, CRAIE, GRÈS), (2.033, .187, .863, t, ÉMAIL)):
        disque(o, Y * (y + .5*h), Y, rayon, h, col, mat, 18)
    c.fut(ZERO, Y * .706, 2.582, 2.508, CALCAIRE, PLEIN, 18)
    c.fut(Y * .701, Y * 2.244, .877, .963, CALCAIRE, PLEIN, 12)
    anneau(o, Y * .724, X, Z, 2.123, .064, OR, LAITON, 24)
    for j in range(9):
        u = radial(j*tau/9)
        q = Y * 1.432 + u * .641
        disque(o, q, u, .249, .079, OR, LAITON, 4)
        o.fut(q, q + u * .311, .099, .072, CUIVRE_VIEUX, CUIVRE, 7)
        disque(d, q + u * .327, u, .091, .064, OR, LAITON, 8)
        disque(d, q + u * .363, u, .055, .029, FERME, FER, 8)
        o.courbe([q + u * (.372 + .088*i) - Y * (.722*(i/6)**2) for i in range(7)],
                 .041, "86cdd1", ÉMAIL, 6, lisser=True)
        for k0 in range(2):
            anneau(d, Y * .734 + u * 1.54, X, Z, .147 + .111*k0, .011, "b8e4de", ÉMAIL, 12)
        disque(o, u * 2.384 + Y * .361, u, .184, .067, t if j%2 else b, ÉMAIL, 4)
    for u in (X, Z):
        anneau(o, Y * 2.896, u, Y, .789, .048, OR, LAITON, 4 if k else 16)
    o.fut(Y * 2.207, Y * 2.849, .332, .103, a, ÉMAIL, 8)
    o.boule(Y * 2.891, (.271, .271, .271), "bfe3d6", ÉMAIL, 9, 6)


FABRIQUES = {"Cypres": cypres, "Fontaine": fontaine, "Halle": halle, "Rosace": rosace, "Loge": loge, "Bosquet": bosquet, "Repos": repos,
             "Vase": vase, "Aiguille": aiguille, "Bord": bord, "Corniche": corniche}
VUE = {"Fontaine": 95., "Cypres": 81., "Halle": 127., "Rosace": 94., "Loge": 133., "Bosquet": 77., "Repos": 87.,
       "Vase": 61., "Aiguille": 85., "Bord": 55., "Corniche": 105.}


def construire(racine, nom="AbordsStachion"):
    g = Fabrique(nom, "stachion", racine)
    poses, toits = implantation(ROOT)
    for indice, (famille, nb) in enumerate({**VARIANTES, "Corniche": 5}.items()):
        for k in range(nb):
            cle = "Abri" + famille + str(k)
            o, d = (g.lot(BANQUE, cle, "Abords", modele=True),
                    g.lot(FIN, "Proche" + cle, "Décor fin", modele=True))
            c = g.contact(BANQUE, cle)
            FABRIQUES[famille](o, d, c, k, TONS[(k + indice) % len(TONS)], Random(6409 + indice*89 + k))
            g.ajouter(BANQUE, o, c)
            g.ajouter(FIN, d)

    def placer(famille, k, q, angle, echelle=1.):
        cle = "Abri" + famille + str(k)
        g.pose(BANQUE, cle, q, angle, echelle, 176 if famille == "Bord" else 0)
        g.pose(FIN, "Proche" + cle, q, angle, echelle, VUE[famille])

    for famille, k, x, z, a in poses:
        q = point(X0 + x, 15., Z0 + z)
        placer(famille, k, q, a * pi/2)
        if famille == "Halle":
            for s in (-1, 1):
                g.eclairer(q + radial(a*pi/2)*2.919*s + radial((a+1)*pi/2)*2.739 + Y*3.217,
                           "ffcb83", 5.611, 1.27, .019)
        if famille in ("Aiguille", "Loge"):
            g.eclairer(q + Y * 2.98, "ffdb9d", 5.434, 1.116, .017)
    for x, y, z, l, e, n, i in toits:
        q = point(X0 + x, y + 4.203 + 3.2*(n-1), Z0 + z)
        # Relever les deux façades donnant sur les rues les plus proches.
        for a in ((0 if z < 0 else 2), (1 if x > 0 else 3)):
            largeur, prof = (l, e) if a % 2 == 0 else (e, l)
            t = q + radial((a+1)*pi/2) * (prof * .5)
            placer("Corniche", (i + a) % 5, t, a*pi/2, ((largeur-.61)/12., 1., 1.))

    # Origines d'édition séparées. Les appuis partagent le repère du modèle.
    for objets in g.lots.values():
        for o in objets:
            cle = o.name.removeprefix("Appuis").removeprefix("Proche").removeprefix("Abri")
            o.location = (14 * int(cle[-1]), -10 * list(FABRIQUES).index(cle[:-1]), 0)
    g.finir(point(X0, 15., Z0), 67., appuis=[BANQUE])
