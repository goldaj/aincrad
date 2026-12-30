"""Plantations du deuxième plateau. Même charpente pour la promenade et l'horizon."""

from math import cos, sin, tau
from random import Random

from ensembles_blender import radial
from maillage import X, Y, Z, LIMBE, PETALE, TRONC, rotation, melange


def feuille(o, a, b, demi, c, mat=LIMBE):
    """Deux pans non coplanaires et nervure plus claire à la pointe."""
    p = a.lerp(b, 0.46)
    h = p + (b - a).cross(demi).normalized() * (0.32 * demi.length)
    o.face([a, p + demi, b, h], c, mat)
    o.face([a, h, b, p - demi], melange(c, 0.79), mat)


def couronne(o, p, a, port, col, phase, fin):
    """Le cœur ombré garde une découpe irrégulière, également à longue distance."""
    x, y, z = port
    # La même masse décentrée se lit de loin. De près, deux rives
    # décalées donnent un volume arrondi aux bouquets extérieurs.
    tige = radial(a + 0.65)
    centre = p + (Y * 0.923 + tige * 0.103) * y
    pied = p - (Y * 0.671 + tige * 0.134) * y
    if not fin and x > 0.53:
        tour = []
        for j in range(7):
            t = a + tau * j / 7
            r = 1.07 + 0.121 * sin(3 * t + phase)
            tour.append(
                p
                + (X * (cos(t) * x) + Z * (sin(t) * z)) * r
                + Y * (y * 0.128 * sin(2 * t + a))
            )
        for j, b in enumerate(tour):
            c = tour[j - 1]
            o.face([centre, b, c], col, LIMBE, tons=[melange(col, 1.31), col, col])
            o.face([pied, c, b], col, LIMBE, tons=[melange(col, 0.614), col, col])
        return
    m = 9 if fin else 5

    def pan(points):
        ns = []
        tons = []
        for q in points:
            u = q - p
            ns.append((X * (u.x / x) + Y * (u.y / y) + Z * (u.z / z)).normalized())
            tons.append(
                melange(
                    col,
                    0.915
                    + 0.381 * u.y / y
                    + 0.086 * sin(phase + u.x * 6.7 + u.z * 3.4),
                )
            )
        o.face(points, col, LIMBE, tons=tons, normales=ns)

    bas, haut = [], []
    for j in range(m):
        t = a + tau * j / m
        r = 1.0 + 0.112 * sin(3 * t + phase) + 0.063 * sin(5 * t - phase)
        haut.append(
            p
            + (X * (cos(t) * x) + Z * (sin(t) * z)) * 0.909 * r
            + Y * y * (0.414 + 0.103 * sin(2 * t + a))
        )
        t += 0.32 * tau / m
        bas.append(
            p
            + (X * (cos(t) * x) + Z * (sin(t) * z)) * 0.981 * r
            - Y * y * (0.238 + 0.093 * sin(3 * t - a))
        )
    for j in range(m):
        pan([centre, haut[j], haut[j - 1]])
        pan([haut[j - 1], haut[j], bas[j], bas[j - 1]])
        pan([pied, bas[j - 1], bas[j]])


def arbre(g, i):
    # Chêne à plateau, verger, bouleau, érable ambré, saule.
    # Les graines séparées protègent l'implantation des autres plantations.
    r = Random(48580 + i)
    o = g.modele("Bosquet" + str(i))
    loin = g.modele("Cime" + str(i))
    col, bois, h, envergure, vertical, largeur = [
        ("63913d", "685337", 5.2, 2.4, 0.28, 1.24),
        ("92b44b", "855641", 4.4, 1.86, 0.39, 1.09),
        ("508663", "d2bf92", 6.13, 1.46, 0.73, 0.887),
        ("c18a37", "79513a", 4.86, 2.08, 0.52, 1.13),
        ("56854c", "624738", 5.97, 2.13, 0.41, 1.27),
    ][i]
    tronc = [
        Y * h * k * 0.18
        + X * (0.218 * sin(1.37 * k + i))
        + Z * (0.244 * sin(0.95 * k - i))
        for k in range(6)
    ]
    tronc[0] = -Y * 0.66
    tronc[1] *= 0.83
    souche = Random(9348 + i)
    # Les axes des deux distances passent par le pied réel. Quelques torsades
    # de l'écorce s'évasent et se divisent en racines en touchant le sol.
    gabarit = [0.46, 0.293, 0.222, 0.183, 0.124, 0.054]
    axe = [tronc[0], Y * 0.079, tronc[1].lerp(Y * 0.081, 0.42), tronc[1], *tronc[2:]]
    o.courbe(
        axe, [gabarit[0], 0.385, 0.328, *gabarit[1:]], bois, TRONC, n=11, lisser=True
    )
    loin.fut(tronc[0], tronc[5], 0.327, 0.158, bois, TRONC, 6)
    for k in range(7):
        u, _, n = rotation(tau * k / 7 + i)
        longueur = r.uniform(0.58, 1.02)
        nuance = melange(bois, souche.uniform(0.74, 1.33))
        pied = tronc[1] + u * 0.24
        coude = u * 0.514 + Y * 0.194 + n * souche.uniform(-0.17, 0.17)
        bout = u * longueur + Y * 0.064
        fin = u * (longueur * 1.52) - Y * 0.239 + n * 0.191
        o.courbe(
            [
                pied - u * 0.105 + Y * 0.191,
                pied - Y * 0.114,
                u * 0.348 + Y * 0.345,
                coude,
                bout,
                fin,
            ],
            [0.041, 0.087, 0.134, 0.125, 0.061, 0.008],
            nuance,
            TRONC,
            n=6,
            lisser=True,
        )
        o.courbe(
            [coude, bout + n * 0.233, bout + n * 0.385 + u * 0.247 - Y * 0.252],
            [0.061, 0.043, 0.007],
            nuance,
            TRONC,
            5,
        )
        sommet = tronc[3] + u * 0.144
        t = tronc[2].lerp(tronc[3], 0.33) + u * 0.188 + n * 0.046
        o.courbe(
            [pied - Y * 0.076, tronc[1] + u * 0.284, tronc[2] + u * 0.211, t, sommet],
            [0.066, 0.048, 0.033, 0.026, 0.008],
            nuance,
            TRONC,
            5,
            lisser=True,
        )
        if k == 1 + i % 3 and i in (0, 3):
            q = tronc[1].lerp(tronc[2], 0.54)
            # Une ancienne branche rompue, cerne de bois clair au cœur.
            c = q + u * 0.327 + Y * 0.093
            o.fut(q, c, 0.139, 0.108, bois, TRONC, 8)
            o.fut(c - u * 0.047, c + u * 0.024, 0.087, 0.077, "c89661", TRONC, 8)
            o.fut(c, c + u * 0.029, 0.055, 0.047, "7e4c27", TRONC, 8)
        if i == 2:
            for a in range(4):
                t = tronc[a + 1].lerp(tronc[a + 2], r.uniform(0.13, 0.74)) + u * (
                    0.249 - 0.04 * a
                )
                o.face(
                    [t - n * 0.093, t + Y * 0.038, t + n * 0.107, t - Y * 0.047],
                    "50392a",
                    TRONC,
                )
    # Des charpentières de tailles inégales ouvrent des fenêtres de ciel.
    for j in range(12):
        a = i + 2.4 * j + r.uniform(-0.305, 0.31)
        u, _, n = rotation(a)
        etage = j / 11
        cote = (1 - etage**1.65) * envergure * r.uniform(0.81, 1.16)
        p = Y * (h * (0.798 + vertical * etage) + r.uniform(-0.38, 0.22)) + u * cote
        p += u * (0.53 * sin(i * 1.67 + j * 2.381)) + Y * (
            0.365 * sin(j * 2.731 + i * 1.457)
        )
        if i == 2:
            p += X * (0.51 * etage)
        base = tronc[2 + j // 4]
        coude = (
            base.lerp(p, 0.46) + n * r.uniform(-0.51, 0.55) - Y * r.uniform(0.13, 0.46)
        )
        raccord = coude.lerp(p, 0.58) + Y * 0.136
        o.courbe(
            [base, base.lerp(coude, 0.23) + Y * 0.17, coude, raccord, p],
            [0.139, 0.145, 0.096, 0.054, 0.021],
            bois,
            TRONC,
            n=6,
            lisser=True,
        )
        loin.fut(base, p, 0.103, 0.045, bois, TRONC, n=4, cap=False)
        taille = largeur * r.uniform(0.815, 1.163)
        ton = melange(col, 0.67 + 0.53 * etage + r.uniform(0, 0.29))
        fruit = i == 1 and j % 3 != 1
        if fruit:
            ton = melange("de9790" if j % 2 else "efc8b3", 0.792 + 0.321 * etage)
        port = (taille, taille * (0.68 + vertical * 0.36), taille * 0.947)
        for lot in (loin, o):
            couronne(lot, p, a, port, ton, j, lot == o)
        # Rameaux décentrés : les bouquets se détachent devant le ciel.
        for k in range(12):
            angle = a + 2.397 * k
            d, _, t = rotation(angle)
            dy = sin(k * 2.69 + j) * 0.58
            q = p + (d * (0.786 - 0.417 * dy * dy) + Y * dy) * taille
            nu = melange(ton, r.uniform(0.81, 1.31) + 0.336 * dy)
            if k % 3 == 0:
                o.courbe(
                    [coude, raccord.lerp(q, 0.51) - Y * 0.12, q],
                    [0.058, 0.031, 0.011],
                    bois,
                    TRONC,
                    n=4,
                    cap=False,
                )
            couronne(o, q, angle, (0.396, 0.345, 0.373), nu, k, False)
            for foliole in range(7):
                e, _, m = rotation(angle + foliole * 2.26)
                s = q + d * .144 + Y * (.174 * sin(1.61 * foliole + k))
                c = s + e*r.uniform(.18,.309)+Y*r.uniform(-.135,.121)+d*.102
                demi = m * r.uniform(.054,.103)+Y*.022
                ton = melange(nu,r.uniform(.79,1.33))
                # Feuilles courtes, arrondies et rabattues sur le bord du bouquet.
                centre = s.lerp(c,.56)+Y*.033
                bout = c-Y*.046
                o.face([s,centre-demi,bout+e*.046,centre+demi],ton,LIMBE)
                if fruit and foliole in (0, 2, 4):
                    # Le cœur commun empêche les pétales de flotter dans les trouées.
                    for z in range(5):
                        b = radial(z * tau / 5 + angle)
                        aile = b.cross(Y)*.05
                        v = bout + b * .098 + Y * .039
                        o.face([bout, v+aile, v+b*.031, v-aile],
                               "fff4de" if z % 2 else "f9bdd2", PETALE)
            if i in (2, 4) and k % 3 == 0 and dy < 0.38:
                # Chute continue, reprise sur la silhouette pour ne pas escamoter le port du saule.
                b = q + d * 0.17
                longueur = min(
                    b.y - 2.28, r.uniform(0.74, 1.24) * (1.60 if i == 4 else 0.85)
                )
                if longueur < 0.36:
                    continue
                fin = b - Y * longueur + d * 0.14
                loin.face([b - t * 0.29, b + t * 0.29, fin], nu, LIMBE)
                o.fut(b, fin, 0.026, 0.008, bois, TRONC, n=3, cap=False)
                for rang in range(8):
                    s = b.lerp(fin, rang / 8)
                    feuille(
                        o,
                        s,
                        s - Y * 0.399 + t * (0.234 * (-1) ** rang) + d * 0.124,
                        (d + t * 0.35) * 0.105,
                        melange(nu, 1.21 - 0.071 * rang),
                    )
    return o


def fleurs(o, i, p, u, n, j):
    """Campanules, pavots, marguerites, bleuets et épis sur des tiges arquées."""
    a = p + Y * (0.313 + 0.067 * sin(2.404 * j + i)) + u * 0.089
    c = a + Y * (0.175 + 0.077 * cos(1.405 * j)) + u * 0.084
    for b, f in ((p, a), (a, c)):
        o.face([b - n * 0.009, b + n * 0.009, f + n * 0.007, f - n * 0.007], "53712a", LIMBE)
        o.face([b - u * 0.007, b + u * 0.007, f + u * 0.006, f - u * 0.006], "638733", LIMBE)
    for s in (-1, 1):
        m = p.lerp(a, 0.43 + 0.214 * s)
        feuille(o, m, m + u * s * 0.165 + Y * 0.128, n * 0.046, "73a345")
    if i >= 4:
        for k in range(5):
            s = c + Y * (0.038 * k)
            t = u * ((-1) ** k)
            o.face(
                [s, s + t * 0.048 - n * 0.013, s + t * 0.052 + Y * 0.101, s + t * 0.048 + n * 0.013],
                "d7b462" if k % 2 else "f1d387",
                PETALE,
            )
        return
    if i == 2:
        c += u * 0.041
    v = [Y + u * 0.23, Y + u * 0.64, u * 0.684 - Y * 0.735, Y + n * 0.41][i].normalized()
    x = n.cross(v).normalized()
    z = x.cross(v)
    m = [9, 5, 6, 8][i]
    for k in range(m):
        angle = k * tau / m + 1.723 * j
        t = x * cos(angle) + z * sin(angle)
        d = t.cross(v)
        r = [0.081, 0.092, 0.051, 0.069][i] * (1 + 0.17 * sin(j + k))
        q = c + t * r + v * [0.016, 0.053, 0.098, 0.047][i]
        l = [0.021, 0.064, 0.03, 0.021][i]
        ton = ["fff6dd", "ff7154", "c2a4ff", "80aeff"][i]
        o.face(
            [c, q - d * l, q + t * 0.027 + v * 0.011, q + d * l], melange(ton, 0.935 + 0.147 * cos(k)), PETALE
        )
    coeur = "773429" if i == 1 else ("364f98" if i == 3 else "ffb42c")
    o.fut(c - v * 0.007, c + v * 0.038, 0.034, 0.021, coeur, PETALE, n=6)


def garenne(o, i):
    """Bordures des grès, du thym au genêt sans envahir le chemin."""
    r = Random(235 + i)
    for k in range(9):
        u, _, n = rotation(2.39 * k + i)
        p = u * 0.698 + Y * 0.018
        h = r.uniform(0.198, 0.469) * (1 if i != 1 else 1.56)
        t = p + Y * h + u * 0.173
        o.fut(p - Y * 0.095, t, 0.017, 0.007, "767039", TRONC, 4)
        for l in range(7):
            a = p.lerp(t, l / 7)
            b = a + n * ((-1) ** l * 0.216) + Y * 0.173 + u * 0.07
            feuille(o, a, b, u * 0.074, ["659044", "7b983d", "89a175"][i])
            if i and l >= 4:
                o.boule(b, (0.039, 0.061, 0.042), "f7cc63" if i == 1 else "cbc3ff", PETALE, 4, 3)


def rideau(g, i):
    """Le même tracé sert à dessiner les brins lointains et leurs feuilles proches."""
    r = Random(471 + i)
    o = g.modele("Retombee" + str(i))
    loin = g.modele("Liane" + str(i))
    col = ["6d9236", "8c9f39", "5b883c"][i]
    for j in range(7):
        u = radial(r.uniform(-0.187, 0.176))
        b = Z * (j - 3) * 0.258
        n = r.randint(5, 17)
        pts = [
            b + u * (0.275 * sin(0.31 * x) + 0.154) - Y * 0.271 * x + Z * 0.121 * sin(j + x * 0.64)
            for x in range(n)
        ]
        o.courbe(pts, 0.022, "675333", TRONC, 4)
        for k, q in enumerate(pts):
            e = 1 - 0.594 * k / n
            teinte = melange(col, r.uniform(0.64, 1.18) * (0.761 + 0.451 * e))
            if k % 3 == 0:
                a = pts[min(k + 3, n - 1)] - Y * 0.291
                for d in (Z, X):
                    loin.face(
                        [q - d * 0.242 * e, q + d * 0.242 * e, a + d * 0.111 * e, a - d * 0.134 * e],
                        teinte,
                        LIMBE,
                    )
            for l in range(5):
                d, _, t = rotation(l * 2.4 + j + k * 0.92)
                f = q + d * r.uniform(0.28, 0.39) * e - Y * r.uniform(0.144, 0.386)
                feuille(o, q, f, t * (0.142 * e), melange(teinte, 0.924 + 0.331 * cos(l)))
            if i != 2 and j % 2 and k % 4 == 1:
                a = q + u * 0.223
                for l in range(3):
                    t = a - Y * (0.069 * l)
                    o.fut(t, t - Y * 0.104, 0.038, 0.071, "f8c56d" if i == 0 else "cdb1ea", PETALE, 5)
