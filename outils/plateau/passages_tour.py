"""Premier niveau · ciel de bronze, oratoires en pierre et banquettes de la halte."""

from math import atan2, cos, sin, tau, pi
from random import Random

from ensembles_blender import anneau, radial
from maillage import (
    X,
    Y,
    Z,
    V,
    GRÈS,
    BOIS,
    FER,
    CUIVRE,
    LAITON,
    ÉMAIL,
    ARDOISE,
    ÉTOFFE,
    FRUIT,
    melange,
    rotation,
)

OR = "d5a35b"
CLAIR = "f1ce84"
BRONZE = "93663e"
NUIT = "183655"
CIEL = "3e7297"
MUR = "879cac"
PIERRE = "d1c9b0"
EAU = "70c6cb"


def facette(o, q, u, v, c, mat=ÉMAIL, saillie=Z * 0.039):
    points = [q + u, q + v, q - u, q - v]
    for i, p in enumerate(points):
        o.face([p, points[i - 1], q + saillie], melange(c, (0.82, 1.0, 1.16, 0.94)[i]), mat)


def ciel(o):
    """Sphère armillaire du vestibule. Toutes les suspentes rejoignent l'oculus."""
    t = Y * 3.122
    for i in range(3):
        a = i * 1.1 - 0.27
        u, v = radial(a), radial(a + pi / 2)
        b = 0.45 * i + 0.31
        n = Y * sin(b) + v * cos(b)
        s = u.cross(n)
        rayon = 0.972 - i * 0.156
        for e in (-0.023, 0.023):
            anneau(o, t + s * e, u, n, rayon, 0.018, OR if i != 1 else EAU, LAITON, 42)
        for j in range(32):
            a = j * tau / 32
            r = u * cos(a) + n * sin(a)
            if j % 4 == 0:
                o.boule(t + r * rayon, (0.043, 0.05, 0.043), CLAIR, LAITON, n=6, etages=3)
            else:
                o.poutre(t + r * rayon - s * 0.022, t + r * rayon + s * 0.022, 0.015, BRONZE, CUIVRE)
    for y, r, h, c, mat in [
        (4.007, 0.461, 0.107, OR, LAITON),
        (3.948, 0.316, 0.069, NUIT, ÉMAIL),
        (3.851, 0.235, 0.097, OR, LAITON),
        (3.494, 0.084, 0.431, BRONZE, LAITON),
        (3.441, 0.151, 0.093, CLAIR, LAITON),
        (2.776, 0.143, 0.071, OR, LAITON),
    ]:
        o.fut(Y * y, Y * (y + h), r * 0.84, r, c, mat, 12)
    o.boule(t, (0.318, 0.354, 0.318), "ffda87", FRUIT, n=16, etages=9)
    anneau(o, t, X, Z, 0.332, 0.023, OR, LAITON, 32)
    for i in range(6):
        u = radial(i * pi / 3)
        anneau(o, t, u, Y, 0.328, 0.016, BRONZE, CUIVRE, 16, depart=-pi / 2, fin=pi / 2, rayon_v=0.365)
    for i in range(12):
        u = radial(i * pi / 6)
        n = radial((i + 3) * pi / 6)
        p = Y * 3.505 + u * 1.637
        o.fut(p, p + Y * 0.767 - u * 0.25, 0.015, 0.022, BRONZE, CUIVRE, 6)
        o.fut(p - Y * 0.116, p + Y * 0.061, 0.169, 0.074, OR, LAITON, 8)
        o.boule(p - Y * 0.198, (0.107, 0.194, 0.107), "fff1b1" if i % 2 else "94ebff", FRUIT, n=8)
        o.boule(p - Y * 0.37, (0.055, 0.061, 0.055), OR, CUIVRE, n=6)
        for s in (-1, 1):
            o.courbe(
                [p + n * s * 0.142 - Y * 0.085, p + n * s * 0.127 - Y * 0.237, p - Y * 0.388],
                0.016,
                OR,
                CUIVRE,
                n=5,
            )
        a = p + Y * 0.112
        # Les douze câbles passent de culot en culot, sans extrémité libre.
        b = Y * 3.617 + radial((i + 1) * pi / 6) * 1.637
        o.courbe([a.lerp(b, k / 8) - Y * (sin(pi * k / 8) * 0.183) for k in range(9)], 0.012, OR, LAITON, n=4)
        for j in range(3):
            r = 1.583 + 0.678 * j
            q = u * r + Y * 4.137
            o.fut(q + Y * 0.114, q - Y * 0.044, 0.102, 0.069, BRONZE, CUIVRE, n=6)
            facette(
                o,
                q,
                u * 0.383,
                n * (0.093 + j * 0.057),
                CIEL if j == 1 else OR,
                ÉMAIL if j == 1 else CUIVRE,
                -Y * 0.113,
            )
    for r, e, c in [(1.33, 0.047, BRONZE), (1.652, 0.028, OR), (3.37, 0.029, OR)]:
        anneau(o, Y * 4.134, X, Z, r, e, c, LAITON, 40)


def traverse(o, teinte):
    """Arêtiers au-dessus des passages. Demi-portée nominale de 2,625 m."""
    for s in (-1, 1):
        for j in (-1, 1):
            pts = []
            for h in range(10):
                a = h * pi / 18
                pts.append(X * (cos(a) * 2.617 * s) + Z * (cos(a) * 1.732 * j) + Y * (3.125 + 0.985 * sin(a)))
            o.courbe(pts, 0.117, teinte, GRÈS, 6)
            o.courbe([p - Y * 0.117 for p in pts], 0.026, OR, CUIVRE, 4)
            t = pts[0]
            o.taille_douce(t, (0.56, 0.257, 0.541), NUIT, ÉMAIL, k=1, coupe=0.07)
            o.taille_douce(t + Y * 0.091, (0.646, 0.093, 0.613), OR, LAITON, k=1, coupe=0.077)
            o.fut(t - Y * 0.379, t - Y * 0.106, 0.051, 0.23, teinte, GRÈS, n=6)
        o.poutre(Y * 4.16 + Z * 2.35 * s, Y * 4.16, 0.165, "61778c", ARDOISE, 0.219)
    o.fut(Y * 3.89, Y * 4.273, 0.302, 0.501, NUIT, ÉMAIL, n=8)
    o.fut(Y * 3.857, Y * 3.916, 0.323, 0.314, OR, LAITON, n=8)
    o.fut(Y * 3.794, Y * 3.856, 0.238, 0.253, EAU, FRUIT, n=8)


def claveaux(o):
    """Deux archivoltes, clous et cabochons sur les deux parements de l'arc."""
    for j in (-1, 1):
        p = Y * 2.572 + Z * 0.357 * j
        for r, h, e, t in [
            (2.072, 1.176, 0.031, OR),
            (2.151, 1.247, 0.039, NUIT),
            (2.48, 1.558, 0.026, BRONZE),
        ]:
            anneau(o, p, X, Y, r, e, t, CUIVRE if t != NUIT else ÉMAIL, 28, 0, pi, h)
        for k in range(1, 14):
            if k == 7:
                continue
            a = k * pi / 14
            u = X * cos(a) + Y * sin(a)
            n = Y * cos(a) - X * sin(a)
            q = p + X * (2.297 * cos(a)) + Y * (1.404 * sin(a))
            facette(
                o, q, u * 0.137, n * 0.097, OR if k % 2 else CIEL, LAITON if k % 2 else ÉMAIL, Z * 0.026 * j
            )
        for s in (-1, 1):
            t = X * (2.28 * s) + Z * 0.331 * j
            for y in (0.764, 2.018):
                facette(o, t + Y * y, Y * 0.118, X * 0.073, OR, LAITON, Z * 0.037 * j)
            for k in (-1, 1):
                a = t + X * 0.163 * k - Z * 0.059 * j
                o.fut(a + Y * 0.477, a + Y * 2.32, 0.047, 0.042, "62768c", ARDOISE, n=6)
                o.fut(a + Y * 2.154, a + Y * 2.301, 0.072, 0.062, OR, LAITON, n=6)


def croisee(o, variante):
    """Vitrail aveugle en trois lancettes. Lueurs enchâssées dans un panneau."""
    r = Random(72 + variante)
    fond = [NUIT, "392239", "10393e"][variante]
    gemme = ["79e0ff", "ffb455", "7dd19b"][variante]
    tracery = [CIEL, "993f42", "1b8179"][variante]
    a = Y * 0.868 + Z * 0.183
    for y, w, h, teinte, mat in [
        (0.098, 2.233, 0.153, MUR, GRÈS),
        (0.191, 2.04, 0.082, OR, LAITON),
        (0.256, 1.911, 0.091, "49586b", ARDOISE),
    ]:
        o.taille_douce(a + Y * y, (w, h, 0.426), teinte, mat, coupe=0.046)
    for j in (-1, 0, 1):
        h = 2.633 - abs(j) * 0.542
        t = a + X * 0.578 * j
        o.bloc(t + Y * ((h + 0.273) * 0.5) - Z * 0.064, (0.585, h - 0.273, 0.243), fond, ÉMAIL)
        o.fut(t + Y * h - Z * 0.183, t + Y * h + Z * 0.059, 0.295, 0.295, fond, ÉMAIL, n=12)
        for k in (-1, 1):
            b = t + X * (k * 0.291) + Z * 0.079
            o.fut(b + Y * 0.192, b + Y * h, 0.052, 0.043, PIERRE, GRÈS, n=6)
            o.fut(b + Y * (h - 0.128), b + Y * h, 0.068, 0.075, OR, LAITON, n=6)
            o.poutre(
                t + X * k * 0.196 + Y * 0.277 + Z * 0.065,
                t + X * k * 0.196 + Y * h + Z * 0.065,
                0.036,
                tracery,
                ÉMAIL,
            )
        for rayon, ep, ton, mat in [(0.294, 0.049, PIERRE, GRÈS), (0.211, 0.018, OR, CUIVRE)]:
            anneau(o, t + Y * h + Z * 0.084, X, Y, rayon, ep, ton, mat, 12, 0, pi)
        for m in range(4 + int(j == 0)):
            p = t + Y * (0.573 + m * 0.446) + Z * 0.072
            facette(o, p, X * 0.174, Y * 0.294, tracery, ÉMAIL)
            facette(o, p + Z * 0.049, X * 0.09, Y * 0.17, gemme if m % 2 else OR, FRUIT if m % 2 else LAITON)
        for m in range(11):
            p = t + Y * r.uniform(0.438, h) + X * r.choice((-1, 1)) * r.uniform(0.12, 0.227) + Z * 0.077
            facette(o, p, X * 0.015, Y * 0.031, gemme, FRUIT, Z * 0.011)
        o.boule(t + Y * (h + 0.28) + Z * 0.086, (0.065, 0.108, 0.073), OR, LAITON, n=6, etages=3)


def cadran(o):
    """Astrolabe mural avec deux mobiles ajourés sur un fond de ciel pigmenté."""
    q = Y * 2.35 + Z * 0.153
    o.fut(q - Z * 0.224, q, 0.998, 1.158, "475261", GRÈS, n=32)
    o.fut(q, q + Z * 0.048, 1.073, 0.983, NUIT, ÉMAIL, n=32)
    for r, e, t, z in ((1.124, 0.043, OR, 0.014), (0.938, 0.031, OR, 0.061), (0.616, 0.02, CIEL, 0.06)):
        anneau(o, q + Z * z, X, Y, r, e, t, LAITON, 36)
    rand = Random(87)
    for i in range(32):
        a = i * tau / 32
        u = X * cos(a) + Y * sin(a)
        v = Y * cos(a) - X * sin(a)
        q0 = q + u * 0.851 + Z * 0.069
        if i % 4 == 0:
            facette(o, q0, u * 0.126, v * 0.039, OR, LAITON)
        else:
            o.poutre(q0, q0 + u * 0.081, 0.024, PIERRE, GRÈS)
        t = q + u * rand.uniform(0.133, 0.753) + Z * 0.058
        facette(o, t, u * 0.017, v * 0.017, EAU, FRUIT, Z * 0.008)
    for i in range(2):
        a = 0.37 + 1.173 * i
        u = X * cos(a) + Y * sin(a)
        v = Y * cos(a) - X * sin(a)
        t = q + Z * (0.095 + 0.059 * i)
        anneau(o, t - u * 0.105, u, v, 0.749, 0.017, OR, CUIVRE, 24, rayon_v=0.301)
        o.poutre(t - u * 0.64, t + u * 0.63, 0.041, OR, LAITON)
        o.boule(t - u * 0.741, (0.093, 0.093, 0.083), EAU if i else "ef9159", FRUIT, n=8)
    o.boule(q + Z * 0.157, (0.154, 0.154, 0.083), CLAIR, LAITON, n=10)


def lanterne(o):
    """Une borne à six pans sur console de pierre et cage de métal repoussé."""
    for y, h, rr, r2, c, m in [
        (0.369, 0.079, 0.218, 0.204, CIEL, ÉMAIL),
        (0.449, 0.025, 0.201, 0.198, CLAIR, LAITON),
        (0.722, 0.089, 0.196, 0.183, NUIT, ÉMAIL),
        (0.803, 0.023, 0.191, 0.19, OR, LAITON),
        (1.009, 0.042, 0.237, 0.238, BRONZE, CUIVRE),
        (1.312, 0.044, 0.231, 0.237, BRONZE, CUIVRE),
        (1.449, 0.062, 0.326, 0.298, OR, LAITON),
    ]:
        o.fut(Y * y, Y * (y + h), rr, r2, c, m, n=8)
    for i in range(4):
        u = radial(pi / 4 + i * pi / 2)
        v = Y.cross(u)
        q = u * 0.188 + Y * 0.598
        facette(o, q, Y * 0.153, v * 0.059, OR, LAITON, u * 0.022)
        p = u * 0.18 + Y * 1.181
        for sign in (-1, 1):
            o.poutre(
                p + v * 0.112 * sign - Y * 0.151, p - v * 0.112 * sign + Y * 0.151, 0.017, "513929", CUIVRE
            )
        o.boule(p, (0.039, 0.044, 0.039), CLAIR, LAITON, n=5, etages=3)


def cartouche(o):
    """Mosaïque rectangulaire à pans coupés des bras secondaires."""
    for y, w, d, c, m in [
        (0.009, 4.087, 3.54, BRONZE, CUIVRE),
        (0.012, 4.011, 3.462, "495766", ARDOISE),
        (0.014, 3.841, 3.312, CLAIR, LAITON),
        (0.016, 3.748, 3.25, NUIT, ÉMAIL),
    ]:
        o.taille_douce(Y * (y - 0.039), (w, 0.078, d), c, m, coupe=0.546)
    for i in range(4):
        a = (i + 0.5) * pi / 2
        u = radial(a)
        p = Y * 0.018 + u * 1.765
        for j in range(3):
            facette(
                o,
                p - u * (j * 0.224),
                u * 0.191,
                u.cross(Y) * (0.191 - 0.03 * j),
                OR if j != 1 else CIEL,
                ÉMAIL,
                Y * 0.005,
            )
    for r, e, t in ((0.956, 0.023, OR), (0.825, 0.016, CLAIR), (0.306, 0.019, CIEL)):
        anneau(o, Y * 0.019, X, Z, r, e, t, LAITON, 24)
    for i in range(16):
        u = radial(i * pi / 8)
        facette(
            o,
            Y * 0.022 + u * 0.49,
            u * (0.282 if i % 2 else 0.558),
            u.cross(Y) * 0.087,
            EAU if i % 2 else OR,
            ÉMAIL,
            Y * 0.009,
        )
    o.fut(Y * 0.026, Y * 0.039, 0.217, 0.195, CIEL, ÉMAIL, n=12)


def travee(g, q, yaw, n, choix):
    couleur = int((q.x + q.z * 0.83) // 42 % 3)
    v = choix
    if v < 0.278:
        g.poser("Fanion" + str(couleur), q + Y * 3.756, yaw, 1.138)
    elif v < 0.432:
        g.poser("Niche1", q + Y * 0.412, yaw, 0.973)
    elif v < 0.65:
        g.poser("Lancette" + str(couleur), q, yaw)
    elif v < 0.758:
        g.poser("Cadran", q, yaw, 0.97)
    else:
        return
    g.eclairer(q + n * 1.252 + Y * 2.73, "ffb977" if couleur == 1 else "99c9ea", 5.2, 0.89)


def modeles(modele):
    for i in range(3):
        croisee(modele("Lancette" + str(i)), i)
    ciel(modele("Armillaire"))
    motifs_plafond(modele("Coupole"), True)
    motifs_plafond(modele("Caissons"), False)
    for i in range(3):
        mobilier(modele("Reliquaire" + str(i)), i)
    traverse(modele("Liernes"), "637991")
    cadran(modele("Cadran"))
    cartouche(modele("Medaillon"))


def galerie(g):
    """Rythme des nervures à l'extérieur des emprises des salles."""
    p = g.p
    o = g.lot("Astres")
    for j, (a, b, largeur) in enumerate(p.trajets):
        m = V((a[0], 0, a[1]))
        direction = V((b[0] - a[0], 0, b[1] - a[1]))
        demi = direction.length * 0.5
        u = direction.normalized()
        v = Y.cross(u)
        milieu = m + direction * 0.5
        yaw = atan2(-u.x, u.z)
        principal = j < len(p.axe) - 1
        for s in (-1, 1):
            t = milieu + u * s * (demi * 0.472)
            if any(abs(t.x - x) < w / 2 + 1.67 and abs(t.z - z) < d / 2 + 1.67 for x, z, w, d, _ in p.pieces):
                continue
            g.poser("Liernes", t, yaw, (largeur / 2.625, 1.0, 1.0))
        if not principal and j % 3 == 1:
            g.poser("Liernes", milieu, yaw, (largeur / 2.625, 1.0, 1.0))
        if principal or j % 3 == 0:
            # Laiton filé entre les dés, marqué de losanges en retrait. Ne
            # jamais écraser une rosace ou donner l'illusion d'une marche.
            for s in (-1, 1):
                t = milieu + v * s * (largeur * 0.574)
                longueur = min(6.414, demi * 0.59)
                for k, ep, c in [(-0.079, 0.026, OR), (0, 0.127, CIEL), (0.081, 0.022, BRONZE)]:
                    a = t + Y * 0.002 + v * k
                    o.bloc(a, (ep, 0.008, longueur), c, LAITON if k else ÉMAIL, rotation(yaw))
                for k in (-1, 1):
                    a = t + u * k * longueur * 0.5 + Y * 0.011
                    facette(o, a, u * 0.274, v * 0.165, OR, LAITON, Y * 0.007)
    for i, (x, z, w, d, typ) in enumerate(p.pieces):
        t = g.point(x, z)
        if typ == "vest":
            g.poser("Armillaire", t)
            fond = t - Z * (d * 0.5)
            g.poser("Cadran", fond + Z * 0.02, 0.0, 1.02)
            g.eclairer(fond + Z * 2.07 + Y * 2.584, "93d9ef", 6.73, 2.053)
            for s in (-1, 1):
                g.poser("Lancette0", fond + X * s * 2.282, 0.0, (0.818, 0.99, 0.942))
            g.poser("Flamme", fond + X * 3.8125 + Y * 1.972 - Z * 0.021)
            g.eclairer(fond + X * 3.8125 + Y * 2.252 + Z * 0.943, "ff9e47", 8.53, 2.84, 2.29)
            g.eclairer(t + Y * 2.621, "ffc788", 6.087, 1.397)
        elif typ == "repos":
            halte(g, t)
        elif typ == "up":
            terminal(g, t)
        elif typ == "cul" and i % 3 == 0:
            g.poser("Medaillon", t, i * pi * 0.5, 0.949)
        if typ in ("vest", "rot", "repos", "cul", "halle"):
            courbe = typ in ("vest", "rot", "repos")
            g.poser("Coupole" if courbe else "Caissons", t, 0.0, (w / 12.0, 1.0, d / 12.0))
        if typ == "cul":
            # Une fonction par fond de salle. Seuls les angles morts ont du mobilier.
            recoin(g, t, w, d, i)


def motifs_plafond(o, courbe):
    """Quatre écoinçons liés par des liernes rentrantes, dessinés depuis le sol."""
    q = Y * 4.198
    for i in range(4):
        u = radial(pi * 0.5 * i)
        n = radial(pi * 0.5 * (i + 1))
        t = q + u * 5.715
        for e, ep, h, c, m in [(0, 0.207, 0, "677983", GRÈS), (0.096, 0.049, -0.129, OR, LAITON)]:
            p = t - u * e + Y * h
            o.poutre(p - n * 5.79, p + n * 5.79, ep, c, m, 0.264 if e == 0 else 0.058)
        for k in (-1, 1):
            t = q + u * 5.69 + n * 5.69 * k
            a = t - 2.455 * u
            b = t - n * k * 2.455
            o.poutre(a, b, 0.203, "496179", ARDOISE, 0.201)
            o.poutre(a - Y * 0.114, b - Y * 0.114, 0.027, OR, CUIVRE)
            p = t - (u + n * k) * 0.733
            facette(o, p, u * 0.494, n * 0.494, NUIT, ÉMAIL, -Y * 0.135)
            facette(o, p - Y * 0.163, u * 0.258, n * 0.258, CLAIR, LAITON, -Y * 0.071)
            if k == -1:
                continue
            if courbe:
                a = q + (u + n) * 2.399
                b = q + (u + n) * 4.645
                o.poutre(a, b, 0.183, "566d87", GRÈS, 0.281)
                o.poutre(a - Y * 0.12, b - Y * 0.12, 0.04, OR, LAITON, 0.061)
            else:
                o.poutre(q + u * 2.951 + n * 2.951, q + (u + n) * 4.685, 0.214, "788797", GRÈS, 0.224)
        if courbe:
            for j in range(7):
                a = (j + 0.5) * pi / 14 + i * pi / 2
                p = radial(a)
                v = p.cross(Y)
                t = q + p * 3.243 - Y * 0.113
                o.fut(t - Y * 0.091, t + Y * 0.17, 0.097, 0.171, NUIT, ÉMAIL, n=6)
                facette(o, t, p * 0.312, v * 0.226, NUIT, ÉMAIL, -Y * 0.131)
                facette(o, t - Y * 0.067, p * 0.22, v * 0.061, CLAIR, LAITON, -Y * 0.041)
        else:
            t = q + u * 2.836
            o.poutre(t - n * 2.929, t + n * 2.929, 0.164, NUIT, ÉMAIL, 0.148)
            o.poutre(t - n * 2.929 - Y * 0.083, t + n * 2.929 - Y * 0.083, 0.042, OR, LAITON)
            for s in (-1, 1):
                o.poutre(t + n * 1.333 * s, t + n * 1.333 * s + u * 2.893, 0.141, "576e87", GRÈS, 0.174)
    if courbe:
        for rr in (3.029, 3.456):
            anneau(o, q - Y * 0.111, X, Z, rr, 0.037, OR, CUIVRE, 36)
        for i in range(16):
            u = radial(pi * i / 8)
            o.poutre(q + u * 1.61, q + u * 2.921, 0.078, "546981", GRÈS, 0.157)
            facette(o, q + u * 2.483 - Y * 0.052, u * 0.369, u.cross(Y) * 0.131, CIEL, ÉMAIL, -Y * 0.087)
            facette(o, q + u * 2.483 - Y * 0.102, u * 0.203, u.cross(Y) * 0.074, OR, LAITON, -Y * 0.052)
    else:
        for k in (0, 1):
            t = q - Y * (0.168 + 0.048 * k)
            anneau(
                o,
                t,
                X,
                Z,
                1.816 + 0.114 * k,
                0.052 if not k else 0.022,
                CIEL if k else OR,
                ÉMAIL if k else LAITON,
                16,
            )
        for i in range(8):
            u = radial(i * pi / 4)
            o.fut(q + u * 1.862 + Y * 0.063, q + u * 1.862 - Y * 0.246, 0.112, 0.092, NUIT, ÉMAIL, 8)
            end = 2.822 if i % 2 == 0 else 4.048
            o.poutre(q + u * 1.772, q + u * end, 0.131, "526578", ARDOISE, 0.218)
            o.poutre(q + u * 1.8 - Y * 0.08, q + u * end - Y * 0.08, 0.042, OR, CUIVRE)


def mobilier(o, i):
    """Reliefs latéraux. Trois ateliers de taille pour les petites chambres."""
    for y, h, rr, c, m in [
        (0.133, 0.336, 0.687, "465568", ARDOISE),
        (0.315, 0.134, 0.616, PIERRE, GRÈS),
        (0.389, 0.065, 0.586, OR, LAITON),
        (0.597, 0.388, 0.514, NUIT, ÉMAIL),
        (0.833, 0.101, 0.603, PIERRE, GRÈS),
    ]:
        o.taille_douce(Y * y, (2 * rr, h, rr * 1.53), c, m, coupe=0.084)
    for k in range(3):
        q = Y * 0.601 + Z * 0.398 + X * (k - 1) * 0.321
        facette(o, q, X * 0.109, Y * 0.168, OR, LAITON)
    if i == 0:
        q = Y * 1.796
        o.fut(Y * 0.828, q, 0.211, 0.061, OR, CUIVRE, 8)
        for j in range(3):
            u = radial(j * 0.65)
            n = u.cross(Y)
            anneau(o, q, u, Y, 0.598 + j * 0.086, 0.032, OR if j != 1 else CIEL, LAITON, 24)
            anneau(o, q, u, n, 0.518 + j * 0.074, 0.017, BRONZE, CUIVRE, 20)
        o.boule(q, (0.393, 0.393, 0.393), CIEL, ÉMAIL, n=12, etages=8)
        for j in range(3):
            anneau(o, q, radial(j * 1.11), Y, 0.398, 0.011, EAU, FRUIT, 24)
        o.boule(q + Y * 0.801, (0.072, 0.081, 0.072), EAU, FRUIT, n=8)
    elif i == 1:
        for j in (-1, 0, 1):
            p = X * 0.34 * j + Y * 0.881
            h = 0.643 if j == 0 else 0.422
            for y, r, t, teinte, mat in [
                (0, 0.088, 0.062, OR, LAITON),
                (0.17, 0.072, 0.134, NUIT, ÉMAIL),
                (0.54, 0.154, 0.147, CIEL, ÉMAIL),
                (0.75, 0.144, 0.069, CIEL, ÉMAIL),
                (0.87, 0.077, 0.068, OR, LAITON),
            ]:
                o.fut(
                    p + Y * y * h,
                    p + Y * h * ({0: 0.17, 0.17: 0.54, 0.54: 0.75, 0.75: 0.87, 0.87: 1.0}[y]),
                    r,
                    t,
                    teinte,
                    mat,
                    n=12,
                )
            anneau(o, p + Y * h * 0.491, X, Z, 0.149, 0.007, OR, LAITON, 12)
        for s in (-1, 1):
            o.courbe(
                [
                    Y * 0.944 + Z * 0.284 + X * s * 0.42,
                    Y * 0.98 + Z * 0.321 + X * s * 0.29,
                    Y * 0.897 + Z * 0.33 + X * s * 0.029,
                ],
                0.017,
                OR,
                LAITON,
                n=5,
            )
    else:
        for j in range(-2, 3):
            h = 1.723 - 0.207 * abs(j)
            p = X * 0.172 * j
            o.fut(p + Y * 0.875, p + Y * h, 0.074, 0.057, "759198", FER, 8)
            o.fut(
                p + Y * h,
                p + Y * (h + 0.164),
                0.072,
                0.003,
                EAU if j % 2 else OR,
                FRUIT if j % 2 else LAITON,
                6,
            )
            for y in (0.995, 1.222):
                o.fut(p + Y * y, p + Y * (y + 0.047), 0.086, 0.092, OR, CUIVRE, 8)
        for s in (-1, 1):
            o.fut(X * 0.514 * s + Y * 0.843, X * 0.514 * s + Y * 1.293, 0.036, 0.027, BRONZE, CUIVRE, 7)


def recoin(g, t, w, d, i):
    # Présentation latérale, en retrait des axes, des bornes et des socles.
    choix = (i * 53 + int(t.x + t.z)) % 3
    for j in range(4):
        u = radial((j + i) * pi / 2)
        q = t + u * (abs(u.x) * w * 0.5 + abs(u.z) * d * 0.5 - 1.51)
        if not g.libre(q.x, q.z, 2.088):
            continue
        if any(
            (v[0] - q.x) ** 2 + (v[2] - q.z) ** 2 < 2.31
            for k in ("Borne", "Colonne1", "Arc1")
            for v in g.info["motifs"][k]
        ):
            continue
        g.poser("Reliquaire" + str(choix), q, atan2(u.x, -u.z))
        g.obstacle(q, 0.721, 1.472)
        g.eclairer(q + Y * 2.776 - u * 0.232, ("76ceed", "ffd299", "c3a6ff")[choix], 5.78, 1.79)
        if j > 0 or i % 3:
            break


def halte(g, t):
    """Repos. Un manteau roulé, une besace et des feuilles dans des coins distincts."""
    o = g.lot("Halte")
    for j, (sx, sz) in enumerate([(-1, 1), (1, -1), (1, 1), (-1, -1)]):
        p = t + Z * 5.61 * sz + X * 3.545 * sx + Y * 0.521
        n = -Z * sz
        u = n.cross(Y)
        fond = ["274865", "8a4037", "416a63", "55536c"][j]
        # Le passepoil suit l'arrondi du coussin et les petites boucles de retenue.
        for k in (-1, 1):
            q = p + u * 0.927 * k + n * 0.086
            o.taille_douce(q + Y * 0.046, (1.817, 0.101, 0.716), fond, ÉTOFFE, k=0, coupe=0.041)
            o.taille_douce(q + Y * 0.069, (1.823, 0.014, 0.721), "d6ac74", ÉTOFFE, k=0, coupe=0.004)
            for s in (-1, 1):
                a = p + u * (k * 0.917 + s * 0.518) - n * 0.262 + Y * 0.398
                o.taille_douce(a, (0.416, 0.434, 0.119), "475673", ÉMAIL, k=2, coupe=0.094)
                facette(o, a + n * 0.062, Y * 0.179, u * 0.147, OR, LAITON, n * 0.033)
        o.taille_douce(p - n * 0.387 + Y * 0.674, (3.785, 0.073, 0.197), OR, LAITON, k=0, coupe=0.025)
        for k in range(9):
            q = p + n * 0.365 + u * (k - 4) * 0.391 - Y * 0.322
            facette(o, q, X * 0.071, Y * 0.137, "405268", ÉMAIL, n * 0.026)
        if j == 0 or j == 2:
            q = p + X * (0.842 * sx) + Y * 0.29 + n * 0.071
            teinte = ["985031", "854f3d", "347882"][j]
            o.fut(q - X * 0.522, q + X * 0.522, 0.191, 0.19, teinte, ÉTOFFE, 16)
            for s in (-1, 1):
                for r, teinte2 in [(0.171, "d7ad79"), (0.138, teinte), (0.097, "d7ad79"), (0.061, teinte)]:
                    a = q + X * s * (0.529 + 0.061 * (0.19 - r))
                    o.fut(a - X * s * 0.014, a, r, r * 0.984, teinte2, ÉTOFFE, 12)
                a = q + X * 0.315 * s
                o.fut(a - X * 0.033, a + X * 0.033, 0.207, 0.207, "542f26", BOIS, n=16)
                o.bloc(a + n * 0.2, (0.091, 0.083, 0.032), OR, LAITON)
                o.bloc(a + n * 0.222, (0.047, 0.048, 0.017), "5b4239", BOIS)
        if j == 2:
            q = p - X * 1.25 + Y * 0.103 + n * 0.103
            for y, r, h, rr, c, m in [
                (0, 0.059, 0.046, 0.09, OR, LAITON),
                (0.046, 0.089, 0.125, 0.11, "2c705e", ÉMAIL),
                (0.171, 0.109, 0.089, 0.041, "4c9d89", ÉMAIL),
                (0.261, 0.044, 0.058, 0.044, OR, LAITON),
                (0.319, 0.032, 0.039, 0.037, "966342", BOIS),
            ]:
                o.fut(q + Y * y, q + Y * (y + h), r, rr, c, m, n=10)
        if j == 1:
            q = p + X * 0.917 + Y * 0.104 + n * 0.113
            o.taille_douce(q + Y * 0.251, (0.649, 0.521, 0.309), "66392a", BOIS, k=2, coupe=0.064)
            o.taille_douce(q + Y * 0.393 + n * 0.149, (0.681, 0.284, 0.121), "88452b", BOIS, k=2, coupe=0.068)
            o.courbe(
                [
                    q - X * 0.261 + Y * 0.43,
                    q - X * 0.211 + Y * 0.63,
                    q + Y * 0.714,
                    q + X * 0.216 + Y * 0.636,
                    q + X * 0.259 + Y * 0.451,
                ],
                0.026,
                "5a3329",
                BOIS,
                n=6,
            )
            for s in (-1, 1):
                a = q + X * 0.19 * s + n * 0.211
                o.bloc(a + Y * 0.293, (0.061, 0.451, 0.023), "493329", BOIS)
                o.taille_douce(a + Y * 0.239 + n * 0.029, (0.091, 0.081, 0.017), OR, LAITON, k=2, coupe=0.011)
                o.bloc(a + Y * 0.239 + n * 0.048, (0.058, 0.061, 0.014), "774a37", BOIS)
                for y in (0.346, 0.432):
                    o.boule(a + Y * y + n * 0.021, (0.012, 0.013, 0.012), CLAIR, LAITON, n=6, etages=3)
        if j == 3:
            q = p + u * 0.732 + Y * 0.124 + n * 0.071
            for i in range(3):
                o.taille_douce(
                    q + Y * i * 0.011,
                    (0.717, 0.013, 0.481),
                    ("99724f", "d4ad71", "e6cd92")[i],
                    ÉTOFFE,
                    axes=rotation((i - 2) * 0.173),
                    k=1,
                    coupe=0.021,
                )
            for i in range(3):
                points = [
                    q + X * (k - 4) * 0.07 + Z * (sin(i + 1.225 * k) * 0.043 + (i - 1) * 0.114) + Y * 0.03
                    for k in range(9)
                ]
                o.courbe(points, 0.0034, "78543b", ÉMAIL, n=4)
                o.boule(points[i + 2], (0.017, 0.007, 0.017), "913731", ÉMAIL, n=6, etages=3)
            for s in (-1, 1):
                a = q + X * 0.363 * s + Y * 0.038
                o.fut(a - Z * 0.253, a + Z * 0.253, 0.033, 0.036, "cfb27a", ÉTOFFE, 8)


def terminal(g, t):
    """Palier réel, rampe du grand escalier et subdivisions de la coupole."""
    o = g.lot("Palier")
    centre = t + Y * 8.637
    for i in range(12):
        u = radial(pi * i / 6)
        v = u.cross(Y)
        a = centre + u * 5.83 - Y * 1.301
        for y in (-0.286, 0.266):
            o.fut(a + Y * (y - 0.039), a + Y * (y + 0.047), 0.209, 0.181, OR, LAITON, n=8)
        for k in range(4):
            w = radial(pi * k / 2)
            o.courbe(
                [a + Y * 0.294 + w * 0.137, a + w * 0.24, a - Y * 0.289 + w * 0.148],
                0.022,
                BRONZE,
                CUIVRE,
                n=4,
            )
        for r in (3.712, 5.235):
            q = centre + u * r - Y * 0.197
            facette(o, q, u * 0.411, v * 0.263, NUIT, ÉMAIL, -Y * 0.087)
            facette(o, q - Y * 0.053, u * 0.316, v * 0.086, OR, LAITON, -Y * 0.069)
        p = centre + u * 4.564
        v0 = radial(pi * (i + 0.5) / 6)
        p1 = centre + v0 * 5.711
        p2 = centre + radial(pi * (i + 1) / 6) * 4.564
        o.courbe([p, p1, p2], 0.067, "658398", GRÈS, n=6)
        q0 = centre + v0 * 4.541
        o.fut(q0 + Y * 0.348, q0 - Y * 0.128, 0.143, 0.236, "557898", ÉMAIL, n=8)
        o.poutre(q0 - v0 * 0.969, q0 + v0 * 0.969, 0.171, "607888", ARDOISE)
        facette(o, centre + v0 * 4.541 - Y * 0.083, v0 * 0.966, v0.cross(Y) * 0.421, CIEL, ÉMAIL, -Y * 0.126)
        facette(
            o, centre + v0 * 4.541 - Y * 0.144, v0 * 0.691, v0.cross(Y) * 0.206, CLAIR, LAITON, -Y * 0.103
        )
    for s in (-1, 1):
        a = t + Z * 5.12 + X * 2.355 * s
        b = t - Z * 4.5 + X * 2.355 * s + Y * 4.6
        for j in range(16):
            p = a.lerp(b, (j + 0.5) / 16)
            u = (b - a) / 16
            q = p + Y * 0.706
            o.courbe(
                [q - Y * 0.344, q + u * 0.482, q + Y * 0.344, q - u * 0.482, q - Y * 0.344],
                0.024,
                BRONZE,
                CUIVRE,
                n=5,
            )
            facette(o, q, Y * 0.155, Z * 0.108, CIEL, ÉMAIL, X * s * 0.031)
            o.boule(q, (0.069, 0.072, 0.062), OR, LAITON, n=6)
        for j in (0, 1):
            q = t + X * 2.193 * s + Y * 4.6 - Z * 7.038 + X * (0.158 * j * s)
            o.fut(q, q + Y * 4.11, 0.092, 0.097, OR if j else NUIT, LAITON if j else ÉMAIL, n=8)
            for y in (0.136, 0.791, 3.26, 3.93):
                o.fut(q + Y * y, q + Y * (y + 0.147), 0.128, 0.134, CLAIR, LAITON, n=8)
        for j in range(5):
            q = t + X * 1.829 * s + Y * (5.816 + 0.379 * j) - Z * 7.044
            facette(o, q, X * 0.156, Y * 0.226, OR, LAITON)
            facette(o, q + Z * 0.051, X * 0.078, Y * 0.127, NUIT, ÉMAIL)
