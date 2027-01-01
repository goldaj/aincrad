"""Les combles rouges. Chalets, greniers traversants et chevrette du puits."""

from math import ceil, cos, pi, tau
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    equerre,
    disque,
    anneau,
    melange,
    feuille,
    corolle,
    GRÈS,
    BOIS,
    CHAUX,
    LAMPE,
    LAITON,
    ROC,
    ÉMAIL,
    TUILE,
)
from karluin_verger import brassee
from lexio_ville_atelier import toit, croisee, rosace, solide
from lexio_vents_plan import maisons

DETAILS = "vents_atelier"
MATIERE = "vents_arbres"
APPUIS = [MATIERE]
BOIS_ROUGE, HETRE, NOIR, SUCRE, GRIS = "7f4030", "a7673e", "57342c", "fff0c7", "a8a097"
OR, LIN, AGRUME, CENDRE, LUMIERE = "d99e49", "fae4a6", "df8c37", "726360", "ffcc72"
TOITS = ("a92c20", "b0432f", "b44932", "922d2d", "c24d2a", "ab3627")
MURS = ("edd0a3", "e4b782", "f3cd95", "d29968", "dedab6")
VOLETS = ("22605c", "9d3e2d", "314959", "8a4032", "478476", "885d35")


def banque(g):
    r = g.r
    for i, ton in enumerate(VOLETS):
        o = g.lot(DETAILS, f"Croisee{i}", "Balcons de Lexio", modele=True)
        croisee(o, o, Z * 0.047 + Y * 1.738, X, 1.057 + 0.071 * (i % 3), 1.412, ton, i % 3)
        if i % 2 == 0:
            o.bloc(Z * 0.272 + Y * 0.861, (1.449, 0.246, 0.321), HETRE, BOIS)
            for s in (-1, 1):
                o.bloc(X * s * 0.536 + Z * 0.278 + Y * 0.867, (0.061, 0.301, 0.348), NOIR, BOIS)
            for j in range(9):
                q = X * ((j - 4) * 0.154) + Z * 0.296 + Y * 0.971
                feuille(o, q, Z * 0.221 + Y * 0.148, X * 0.123, "699850")
                corolle(
                    o, q + Y * r.uniform(0.087, 0.196), X, Z, 0.119, (LIN, "ce313a", AGRUME)[j % 3], nb=5
                )
        g.ajouter(DETAILS, o)
        o = g.lot(DETAILS, f"Entree{i}", "Portes des combles", modele=True)
        o.bloc(Y * 1.188 + Z * 0.108, (1.732, 2.411, 0.226), NOIR, BOIS)
        for j in range(6):
            o.bloc(
                X * ((j - 2.5) * 0.212) + Z * 0.261 + Y * 1.091,
                (0.207, 2.134, 0.136),
                melange(ton, 1.0 + 0.071 * cos(j * 0.91)),
                BOIS,
            )
        for y in (0.202, 1.697):
            o.bloc(Y * y + Z * 0.337, (1.23, 0.134, 0.093), HETRE, BOIS)
        rosace(o, Y * 1.228 + Z * 0.361, X, 0.349, OR if i % 2 else SUCRE, 6 + i)
        o.fut(
            X * 0.479 + Y * 0.982 + Z * 0.317,
            X * 0.479 + Y * 0.982 + Z * 0.481,
            0.087,
            0.061,
            OR,
            LAITON,
            8,
        )
        o.bloc(Y * 2.581 + Z * 0.432, (2.217, 0.164, 1.206), BOIS_ROUGE, BOIS)
        for s in (-1, 1):
            o.poutre(X * s * 0.871 + Y * 1.951, X * s * 0.871 + Y * 2.534 + Z * 0.732, 0.124, HETRE, BOIS)
        g.ajouter(DETAILS, o)
    for k in range(2):
        o = g.lot(MATIERE, f"Alpage{k}", "Arbres de la combe", modele=True)
        c = g.contact(MATIERE, f"Alpage{k}")
        h = 6.441 + 1.251 * k
        for lot in (o, c):
            lot.fut(-Y * 0.284, Y * h, 0.434, 0.216, HETRE, BOIS, 9)
        for i in range(9):
            v = d(i * 2.394)
            q = Y * (h - 0.947 + i * 0.27) + v * r.uniform(1.56, 2.55)
            o.poutre(Y * (h - 2.18), q, 0.162, HETRE, BOIS)
            brassee(o, q, 2.067, ("426350", "7f9741", "9bb44f"), r, 0.739, 17)
            for j in range(4):
                t = q + v * r.uniform(0.5, 1.161) + v.cross(Y) * r.uniform(-0.857, 0.946) - Y * 0.511
                o.boule(t, (0.141, 0.163, 0.141), AGRUME, ÉMAIL, 7, 4)
        g.ajouter(MATIERE, o, c)


def comble(g, k, t):
    # La ligne de pente et la façade sont celles de la parcelle de l'atlas.
    a = t.angle
    u = d(a)
    v = u.cross(Y)
    q = p(t.x, 20.0, t.z)
    largeur, prof = t.largeur - 0.624, t.epaisseur - 0.546
    w, z = largeur * 0.5, prof * 0.5
    h = 6.22 + (3.079 if k % 4 == 2 else 0.0)
    axes = equerre(u)
    cle = f"vents_comble{int(t.x >= 2950.0)}{int(t.z >= -2110.0)}"
    nom = f"Comble{k}"
    o = g.lot(cle, nom)
    c = g.contact(cle, nom)
    ton = MURS[(k * 7) % len(MURS)]
    grenier = t.sorte == "grenier"
    if grenier:
        h = 6.617
        for i in (-1, 1):
            for j in (-1, 1):
                a0 = q + u * i * (w - 0.61) + v * j * (z - 0.546)
                solide(o, c, a0 + Y * 0.526, (1.243, 1.119, 1.236), GRIS, GRÈS, u)
                disque(o, a0 + Y * 1.117, Y, 0.897, 0.166, CENDRE, ROC, 9)
                solide(o, c, a0 + Y * 2.186, (0.493, 2.218, 0.487), NOIR, BOIS, u)
                for s in (-1, 1):
                    o.poutre(a0 + Y * 2.007, a0 + Y * 3.376 + u * 1.29 * s, 0.148, HETRE, BOIS)
        for s in (-1, 1):
            solide(
                o, c, q + v * s * (z - 0.546) + Y * 2.954, (largeur - 0.537, 0.416, 0.522), NOIR, BOIS, u
            )
        for i in (-1, 1):
            b = q + u * i * w * 0.692
            solide(o, c, b + Y * 0.483, (1.849, 0.953, 3.407), HETRE, BOIS, u)
            for j in range(13):
                t0 = b + v * (j - 6) * 0.241 + Y * 1.137
                o.fut(t0 - u * 0.86, t0 + u * 0.88, 0.119, 0.113, OR, BOIS, 8)
    else:
        solide(o, c, q + Y * 1.517, (largeur, 3.244, prof), ton, CHAUX, u)
        o.bloc(q + Y * 0.329, (largeur + 0.29, 0.728, prof + 0.24), GRIS, GRÈS, axes)
        g.pose(DETAILS, f"Entree{k % 6}", q + v * z, a)
        g.eclairer(q + v * (z + 0.887) + Y * 2.257, LUMIERE, 5.313, 1.084)
    solide(
        o,
        c,
        q + Y * (1.558 + h * 0.5),
        (largeur + 0.353, h - 3.117, prof + 0.376),
        BOIS_ROUGE if k % 3 else HETRE,
        BOIS,
        u,
    )
    for hauteur in (3.17, h):
        o.bloc(q + Y * hauteur, (largeur + 0.686, 0.237, prof + 0.726), NOIR, BOIS, axes)
    for j in range(ceil((h - 3.18) / 0.483)):
        y = 3.423 + j * 0.476
        o.bloc(q + Y * y, (largeur + 0.388, 0.079, prof + 0.411), HETRE, BOIS, axes)
    # Les quatre faces reçoivent leurs propres huisseries.
    for i in range(4):
        direction = a + i * pi / 2
        x = d(direction)
        f = x.cross(Y)
        rayon, ep = (w, z) if i % 2 == 0 else (z, w)
        nombre = max(2, round(rayon * 0.697))
        if i == 0 and nombre % 2 == 0:
            nombre -= 1
        for j in range(nombre):
            p0 = q + x * ((2 * (j + 0.5) / nombre - 1) * rayon) + f * ep
            for niveau in range(3 if h > 8.0 else 2):
                if niveau == 0 and (grenier or i == 0 and j == nombre // 2):
                    continue
                m = p0 + Y * (niveau * 3.021) + f * (0.213 if niveau else 0.014)
                g.pose(DETAILS, f"Croisee{(k + niveau + i) % 6}", m, direction, 0.964, 146)
        for cote in (-1, 1):
            m = q + x * rayon * cote + f * ep
            if not grenier:
                o.bloc(m + Y * 1.611, (0.316, 3.266, 0.331), NOIR, BOIS, equerre(x))
            if i % 2 == 0:
                o.bloc(m + Y * ((3.176 + h) * 0.5), (0.563, h - 3.157, 0.647), NOIR, BOIS, equerre(x))
        if i == 0 or (i == 2 and k % 3 == 1):
            sol = q + f * (ep + 0.619) + Y * 3.167
            portee = rayon - 0.678
            o.bloc(sol, (portee * 2, 0.222, 1.417), NOIR, BOIS, equerre(x))
            c.bloc(sol, (portee * 2, 0.222, 1.417), NOIR, BOIS, equerre(x))
            for y in (0.22, 1.131):
                o.bloc(sol + Y * y + f * 0.654, (portee * 2, 0.122, 0.138), HETRE, BOIS, equerre(x))
            barreaux = round(2 * portee / 0.449)
            for j in range(barreaux + 1):
                t0 = sol + x * (portee * (2 * j / barreaux - 1)) + f * 0.651
                o.bloc(t0 + Y * 0.677, (0.123, 0.915, 0.131), LIN if k % 2 else HETRE, BOIS, equerre(x))
                if j % 5 == 0:
                    o.poutre(t0 - Y * 0.082, t0 - f * 1.329 - Y * 0.251, 0.163, NOIR, BOIS)
                    rosace(o, t0 + Y * 0.712 + f * 0.089, x, 0.138, VOLETS[k % 6], 5)
    hauteur = 2.587 + (k % 4) * 0.281
    toit(
        o,
        o,
        c,
        q + Y * (h + 0.193),
        u,
        largeur + 1.857,
        prof + 1.918,
        hauteur,
        TOITS[k % 6],
        0.916 if k % 3 == 2 else 0.0,
    )
    if not grenier:
        t0 = q + u * w * (0.41 if k % 2 else -0.641) + v * 0.616 + Y * (h + hauteur)
        o.bloc(t0, (0.938, 3.671, 0.887), CENDRE, GRÈS, axes)
        o.bloc(t0 + Y * 1.706, (1.121, 0.177, 1.167), NOIR, BOIS, axes)
        for i in (-1, 1):
            o.fut(
                t0 + Y * 1.787 + u * i * 0.241, t0 + Y * 2.26 + u * i * 0.241, 0.191, 0.161, OR, LAITON, 8
            )
        if k % 3:
            t0 = q + v * prof * 0.289 + Y * (h + 0.926)
            o.bloc(t0, (2.291, 1.916, 2.741), ton, CHAUX, axes)
            toit(o, o, None, t0 + Y * 0.874, v, 3.32, 2.791, 1.113, TOITS[(k + 3) % 6])
            rosace(o, t0 + v * 1.411, u, 0.641, VOLETS[k % 6], 6 + k % 3)
    g.ajouter(cle, o, c)


def ateliers(g):
    """Les wagonnets à claies portent l'alpage jusqu'à la maison."""
    for i, nom in enumerate(("Faneuse", "Pommes", "Buchettes")):
        o = g.lot(MATIERE, nom, "Combles et récolte", modele=True)
        c = g.contact(MATIERE, nom)
        if i == 0:
            # Faucheuse déposée. Les fourches sont liées en éventail sur la caisse.
            solide(o, c, Y * 0.258, (2.374, 0.497, 0.948), HETRE, BOIS, X)
            for s in (-1, 1):
                for h in (0.18, 0.472):
                    o.bloc(Z * 0.494 * s + Y * h, (2.452, 0.064, 0.073), NOIR, BOIS)
            for j in range(7):
                t = X * (j - 3) * 0.295 + Y * 0.494
                for m in (-1, 0, 1):
                    v = d(2.4 * (m + j))
                    feuille(
                        o,
                        t,
                        v * 0.215 + Y * (0.421 + cos(j) * 0.079),
                        v.cross(Y) * 0.119,
                        "90a049" if j % 2 else "587e4b",
                    )
                t1 = t + Y * (0.581 + 0.126 * cos(j))
                o.poutre(t, t1, 0.024, "598155", BOIS)
                corolle(o, t1, X, Z, 0.149, LIN if j % 2 else AGRUME, nb=7)
            for j in (-1, 1):
                f = X * 1.04 * j - Z * 0.43
                z = f + X * 0.161 * j + Y * 1.718
                o.poutre(f, z, 0.061, HETRE, BOIS)
                o.poutre(z - X * 0.19, z + X * 0.19, 0.043, HETRE, BOIS)
                for k in (-1, 0, 1):
                    t = z + X * 0.161 * k
                    o.poutre(t, t + Y * 0.285, 0.036, OR, LAITON)
        if i == 1:
            solide(o, c, Y * 0.584, (2.039, 0.246, 1.121), NOIR, BOIS, X)
            for s in (-1, 1):
                t = Y * 0.456 + Z * 0.649 * s
                anneau(o, t, X, Y, 0.441, 0.067, HETRE, BOIS, 14)
                disque(o, t, Z, 0.113, 0.238, OR, LAITON, 10)
                for j in range(5):
                    w = (X * cos(j * pi / 5) + Y * cos(j * pi / 5 - pi * 0.5)) * 0.413
                    o.poutre(t - w, t + w, 0.062, HETRE, BOIS)
                for y in (0.774, 0.974):
                    o.bloc(Y * y + Z * 0.522 * s, (2.11, 0.151, 0.093), HETRE, BOIS)
                    o.bloc(Y * y + X * 1.018 * s, (0.092, 0.151, 1.031), HETRE, BOIS)
                o.bloc(Y * 0.286 + X * 0.828 * s, (0.114, 0.563, 0.137), NOIR, BOIS)
            c.bloc(Y * 0.478, (1.994, 0.929, 1.19), HETRE, BOIS)
            for j in range(41):
                t = (
                    X * (j % 8 - 3.5) * 0.24
                    + Z * ((j // 8) % 4 - 1.5) * 0.211
                    + Y * (0.909 + 0.133 * (j // 32))
                )
                o.boule(t, (0.128, 0.129, 0.124), ("de6731", "df9731", "be3d26")[j % 3], ÉMAIL, 7, 3)
                o.poutre(t, t + X * 0.051 + Y * 0.157, 0.018, NOIR, BOIS)
        if i == 2:
            for j in range(4):
                for m in range(5 - j):
                    t = X * (m - 2 + 0.5 * j) * 0.424 + Y * (0.221 + j * 0.371)
                    o.fut(t - Z * 0.511, t + Z * (0.467 + 0.069 * cos(j * m)), 0.214, 0.22, HETRE, BOIS, 9)
                    disque(o, t + Z * (0.472 + 0.069 * cos(j * m)), Z, 0.176, 0.023, LIN, BOIS, 9)
                    disque(o, t + Z * (0.493 + 0.069 * cos(j * m)), Z, 0.106, 0.022, AGRUME, BOIS, 9)
            c.bloc(Y * 0.523, (1.762, 1.023, 1.003), HETRE, BOIS)
            for s in (-1, 1):
                o.bloc(X * s * 1.128 + Y * 0.41, (0.11, 0.841, 0.91), NOIR, BOIS)
        g.ajouter(MATIERE, o, c)


def jardin(g, relief):
    """Garder aussi le demi-tour à la porte et l'axe des greniers entre les entassements."""
    from stachion_relais_plan import Recul

    sol = relief.plan
    tracage = Recul(8.0)
    tracage.voie(sol["voies"][4], sol["largeurs"][4])
    for n in range(67, 72):
        tracage.voie(sol["annexes"][n], 5.0)
    liste = maisons(relief)
    tracage.reserver(2950.0, -2110.0, 9.2)
    for t in liste:
        if t.sorte == "arbre":
            tracage.reserver(t.x, t.z, 2.964)
        if t.sorte not in ("grenier", "toit"):
            continue
        demi = t.largeur * 0.5
        a, b = t.decalage(-demi, 0.0), t.decalage(demi, 0.0)
        tracage.voie([a, b], t.epaisseur)
        tracage.voie(
            [
                t.decalage(0.0, -9.5 if t.sorte == "grenier" else 0.0),
                t.decalage(0.0, t.epaisseur * 0.5 + 3.99),
            ],
            2.591,
        )
    # Les quatre arbres repérés sont conservés. Une douzaine de jeunes fruitiers
    # accompagnent la récolte sans fermer ni les lacets ni les porches.
    for lisiere, (r, maximum) in enumerate(((13.26, 3), (32.0, 4), (48.42, 3), (72.23, 2))):
        nb = 0
        for k in range(72):
            a = k * 2.399
            q = p(2950.0, 20.0, -2110.0) + d(a) * r
            if tracage.libre(q.x, q.z, 3.018, retenir=True):
                g.pose(MATIERE, f"Alpage{(k + lisiere) % 2}", q, a, 0.63 + 0.063 * (k % 3))
                for i in range(4):
                    g.pose(
                        "vents_herbes",
                        f"Rocailles{(i + k) % 4}",
                        q + d(a + i * pi * 0.5) * 1.087,
                        a,
                        0.716,
                        86,
                    )
                nb += 1
                if nb == maximum:
                    break
    for i, t in enumerate(liste):
        if t.sorte not in ("grenier", "toit"):
            continue
        for s in (-1, 1):
            # Devanture indépendante de la largeur de la façade.
            x, z = t.decalage(s * t.largeur * 0.289, t.epaisseur * 0.5 + 1.543)
            if tracage.libre(x, z, 1.38, retenir=True):
                nom = ("Faneuse", "Pommes", "Buchettes")[(i + s) % 3]
                g.pose(MATIERE, nom, p(x, 20.0, z), t.angle, 1.0)
        for k in range(9):
            b = t.angle + pi * 0.09 + pi * 0.809 * k / 8.0
            rayon = 0.5 * t.largeur + 2.759 + 1.032 * cos(i + k)
            q = p(t.x, 20.0, t.z) + d(b) * rayon
            if tracage.libre(q.x, q.z, 1.047, retenir=True):
                g.pose("vents_herbes", f"Rocailles{(i + k) % 4}", q, b, 0.758, 105)
    for k in range(36):
        a = k * tau / 36.0
        q = p(2950.0, 20.0, -2110.0) + d(a) * (12.79 + 2.407 * cos(2 * a))
        if tracage.libre(q.x, q.z, 1.402, retenir=True):
            g.pose("vents_herbes", f"Rocailles{k % 4}", q, a, 1.034, 138)


def parvis(o, c, centre):
    # Le dessin laisse la grille et ses anneaux au centre du pavage.
    disque(c, centre - Y * 0.043, Y, 9.21, 0.182, GRIS, ROC, 48)
    nb = 42
    for j in range(9):
        r = 1.518 + j * 0.859
        n = 14 if j < 2 else 28 if j < 5 else nb
        for k in range(n):
            angle = tau * (k + 0.5 * (j % 2)) / n
            a, b = d(angle + 0.011 / r), d(angle + tau / n - 0.011 / r)
            t = centre + Y * (0.051 + 0.004 * cos(j * 2.844))
            ton = (GRIS, "cbb4a8", "e4c59b", "d6b092")[(k + j * 3) % 4]
            if j in (1, 7):
                ton = VOLETS[2] if k % 2 else OR
            o.face([t + a * r, t + b * r, t + b * (r + 0.841), t + a * (r + 0.841)], ton, GRÈS)


def puits(g):
    cle = "vents_puits"
    o = g.lot(cle, "Chevrette")
    c = g.contact(cle, "Chevrette")
    centre = p(2950.0, 20.0, -2110.0)
    parvis(o, c, centre)
    # Un caillebotis affleure la place sous le tambour suspendu.
    disque(o, centre + Y * 0.006, Y, 1.495, 0.021, "254960", ÉMAIL, 28)
    disque(c, centre - Y * 0.053, Y, 1.482, 0.143, GRIS, ROC, 24)
    for i in range(-8, 9):
        z = i * 0.162
        longueur = (1.433**2 - z * z) ** 0.5
        a = centre + Z * z + Y * 0.031
        o.poutre(a - X * longueur, a + X * longueur, 0.041, NOIR, BOIS, 0.079)
    for r in (0.341, 0.681, 1.437):
        anneau(o, centre + Y * 0.043, X, Z, r, 0.032, OR, LAITON, 28)
    sommet = centre + Y * 7.743
    for i, b in enumerate((96.0, 166.0, 308.0)):
        v = d(b * pi / 180.0)
        u = v.cross(Y)
        t = centre + v * 7.77
        solide(o, c, t + Y * 0.61, (1.02, 1.222, 1.096), GRIS, GRÈS, u)
        o.fut(t, t + Y * 4.211, 0.327, 0.218, NOIR, BOIS, 10)
        c.fut(t, t + Y * 4.211, 0.327, 0.218, NOIR, BOIS, 8)
        o.courbe([t + Y * 3.638, t - v * 2.381 + Y * 5.25, sommet], [0.314, 0.211, 0.293], HETRE, BOIS, 8)
        for k in (-1, 1):
            o.poutre(
                t + Y * 2.773 + u * 0.181 * k, t + Y * 4.611 + u * 1.03 * k - v * 1.416, 0.132, NOIR, BOIS
            )
        for j in range(4):
            disque(o, t + Y * (1.293 + j * 0.194), Y, 0.349, 0.067, OR, LAITON, 10)
        rosace(o, t + Y * 2.674 - v * 0.272, u, 0.369, VOLETS[i], i + 6)
        g.eclairer(t - v * 0.619 + Y * 2.754, LUMIERE, 6.83, 1.322)
    for i in range(12):
        v = d(i * tau / 12.0)
        u = d((i + 1) * tau / 12.0)
        a = centre + Y * 6.11 + v * 3.467
        b = centre + Y * 6.11 + u * 3.467
        o.face([a, sommet + Y * 0.616, b], TOITS[i % 6], TUILE)
        o.face([a - Y * 0.097, b - Y * 0.097, sommet + Y * 0.482], HETRE, BOIS)
        o.poutre(a, sommet + Y * 0.571, 0.139, NOIR, BOIS)
        o.poutre(a, b, 0.177, NOIR, BOIS)
        o.fut(a - Y * 0.078, a - Y * 0.723, 0.087, 0.187, OR, LAITON, 7)
        disque(o, a - Y * 0.764, Y, 0.136, 0.083, LIN, LAMPE, 8)
    q = centre + Y * 5.871
    o.fut(q - X * 1.321, q + X * 1.321, 0.394, 0.387, HETRE, BOIS, 12)
    for i in range(-6, 7):
        anneau(o, q + X * i * 0.113, Y, Z, 0.397, 0.047, LIN, BOIS, 14)
    o.poutre(q + Z * 0.391, q + Z * 0.391 - Y * 1.276, 0.082, OR, BOIS)
    o.fut(q + Z * 0.391 - Y * 1.986, q + Z * 0.391 - Y * 1.296, 0.271, 0.348, VOLETS[2], BOIS, 10)
    for y in (1.364, 1.908):
        disque(o, q + Z * 0.391 - Y * y, Y, 0.367, 0.064, OR, LAITON, 10)
    o.fut(sommet, sommet + Y * 1.962, 0.121, 0.071, OR, LAITON, 7)
    g.eclairer(centre + Y * 3.59, LUMIERE, 9.43, 2.4)
    g.ajouter(cle, o, c)


def construire(g, relief):
    banque(g)
    ateliers(g)
    puits(g)
    jardin(g, relief)
    for k, t in enumerate(maisons(relief)):
        if t.sorte in ("toit", "grenier"):
            comble(g, k, t)
        elif t.sorte == "arbre":
            q = p(t.x, 20.0, t.z)
            g.pose(MATIERE, f"Alpage{k % 2}", q, t.angle)
            for i in range(6):
                g.pose("vents_herbes", f"Rocailles{i % 4}", q + d(i * tau / 6.0) * 1.52, i, 0.831, 84)
