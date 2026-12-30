"""Après les dernières tables de la V1 du 002, du grès à la forêt.

Les lianes de roche, le couvert humide et la trouée sont fondés sur L021
traduit. Azimut, palette, densités et plantes de sous-bois sont nos choix.
"""

from math import sin, cos, tau, hypot, atan2
import csv
import gzip
from random import Random
from maillage import ROC, TRONC, LIMBE, X, Y, Z, V, melange
from urbus_flore import feuille
from urbus_plan import DOSSIER, local, contient
import entree_tour_002
import parvis_002
import marome_blender


def _trouee(x, z, r):
    # Regard depuis le sol vers le haut du fût, à 2,14 km. Préserver
    # aussi la lumière à droite aux premiers mètres de la chaussée.
    u, v = x - 460.0, z - 7170.0
    if hypot(u, v) < 23.0 + r:
        return True
    t = (u * 1860.0 + v * 1050.0) / 2135.9
    return (
        0 < t < 685.0 and abs(u * 1050.0 - v * 1860.0) / 2135.9 < 5.36 + 0.080 * t + r
    )


def brume(g):
    _sous_bois(g, _couvert(g, brume=True))


def _couvert(g, brume=False):
    # La V1 donne des centres et une emprise. Le relief de la lèvre,
    # les seuils et les chemins laissent localement tomber les semis.
    import arche_ouest
    cases = {}
    pris = []
    taillis = {}
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        lignes = csv.reader(f)
        next(lignes)
        for ligne in lignes:
            x, z, rayon, s = map(float, ligne)
            x, z = local(x, z)
            if not (4540.0 < z and x < 4650.0):
                continue
            if (x >= 3280. and (z < 6870. or x >= 3760.)) != brume:
                continue
            if not contient(x, z):
                continue
            # Un seul arbre dans la clairière. Écarter aussi les arbres des
            # volumes visitables sous la table et de leurs deux bouches.
            if -843.<x< -262. and 8004.<z<8454.:
                continue
            if x <= -204.:
                if (x< -3630. and abs(z-5395.)<65.) or (abs(x+3382.)<41. and abs(z-4798.)<77.):
                    continue
                if hypot(x+2136.,z-6949.)<23. or hypot(x+1375.,z-5474.)<26.:
                    continue
                if x < -900. and arche_ouest.sur_roche(x,z):
                    continue
            if brume and (hypot(x-4081.,z-5508.)<70. or hypot(x-3886.,z-6091.)<90.
                          or hypot(x-4450.,z-5090.)<55.):
                continue
            if x>3260. and hypot(x-3470.,z-7050.) < 152.:
                continue
            if (x>2860. and hypot(x-2950.,z-7353.)<38.):
                continue
            if x>3380. and 6970.<z<7220.:
                import mare_plan
                if any(mare_plan.ecart(x,z,chemin)<5.4 for chemin in g.plan["mare"]["sentes"].values()):
                    continue
            if x > 1400 and z > 7870 and parvis_002.reserve(x, z):
                continue
            if (hypot(x - 2320, z - 8220) < 140. + rayon
                    or hypot(x - 2140, z - 8060) < 24. + rayon):
                continue
            if hypot(x - 1160.0, z - 7880.0) < 108.0:
                continue
            # Maintenir la percée sur le masque entre les deux cornes.
            if 2140. < x < 2245. and 8022. < z < 8125.:
                axe = (x - 2140.) * .86824 + (z - 8060.) * .49614
                ecart = abs((z - 8060.) * .86824 - (x - 2140.) * .49614)
                if 0. < axe < 122. and ecart < max(11. + rayon, 41. - .372 * axe):
                    continue
            # Le semis de Marome et le grand couvert utilisent le même CSV.
            # Un centre ne porte qu’un seul tronc. Garder les feuillus isolés.
            if (x >= 1019 and marome_blender.taillis(s, x, z)
                    and g.carte.mesure(x, z, g.carte.v) >= 6.13):
                taillis[x, z] = (rayon, s)
            if (s * 0.137 + sin(0.034 * x + 0.123 * z)) % 1 > min(
                0.895,
                0.10
                + max(0.0, z - 5480.0) * 0.000765
                + 0.114 * cos(0.061 * z + 0.033 * x),
            ):
                continue
            pres = g.carte.mesure(x, z, g.carte.v)
            if pres < 4.64 or _trouee(x, z, rayon):
                continue
            p = g.sol(x, z, -0.139)
            if (
                max(
                    abs(g.carte.mesure(x + u, z + v) - p.y)
                    for u, v in ((1.38, 0.0), (-1.38, 0.0), (0.0, 1.38), (0.0, -1.38))
                )
                > 1.17
            ):
                continue
            if z < 5795.0 and 6.0 < p.y < 25.0:
                continue
            m = int(x // 8)
            n = int(z // 8)
            e = min(1.69, max(0.7, rayon * 0.247))
            if any(
                (x - a) ** 2 + (z - b) ** 2 < (2.04 + 1.04 * (k + e)) ** 2
                for u in range(m - 1, m + 2)
                for v in range(n - 1, n + 2)
                for a, b, k in cases.get((u, v), ())
            ):
                continue
            cases.setdefault((m, n), []).append((x, z, e))
            taillis.pop((x, z), None)
            h = e * (
                1.15
                + 0.595 * min(1.0, max(0.0, z - 5920.0) * 0.0013)
                + 0.34 * sin(x * 0.047 - z * 0.017 + s)
            )
            espece = (0, 2, 4, 0, 1, 2, 4)[int(s) % 7]
            haut = z > 5940.0 and (int(s) + int(x)) % 5 != 0
            nom = (
                "BosquetForet" + str(int(x + s) % 3)
                if haut
                else "Bosquet" + str(espece)
            )
            if haut:
                h *= 0.841
            g.poser(nom, p, s * 0.319, (e, h, e))
            g.plan["motifs"][nom][-1].append(6)
            if 6200.0 < z < 7748.0 and pres < 13.9:
                pris.append((p, s, e, h))
    for (x, z), (rayon, s) in taillis.items():
        marome_blender.feuillu(g, x, z, rayon, s)
    return pris


def _sous_bois(g, pris):
    r = Random(17041621)
    for p, s, e, h in pris:
        for i in range(14):
            a = s + i * 2.391
            q = p + V((cos(a), 0.0, sin(a))) * r.uniform(0.56, 2.4) * e
            if g.carte.mesure(q.x, q.z, g.carte.v) < 3.1:
                continue
            g.poser(
                r.choice(["HerbesFougeres", "HerbesFolles", "HerbesRonces"]),
                g.sol(q.x, q.z, -0.051),
                a,
                r.uniform(0.79, 1.43),
            )
        if s % 3 == 0 and (int(s) + int(p.x)) % 5 == 0:
            g.poser(
                "Retombee" + str(int(s * 0.63) % 3),
                p + Y * 3.47 * h,
                s * 0.319,
                (e, 0.74 * h, e),
            )
    # Les trouées dans le feuillage déplacent les plages de fougères
    # d’un côté du sentier à l'autre. Protéger le couloir de marche.
    for i, (x, z, _) in enumerate(g.carte.pistes["defile"][304:]):
        if _trouee(x, z, 1.0):
            continue
        for j in range(32):
            a = tau * r.random()
            q = X * (x + cos(a) * r.uniform(2.84, 16.3)) + Z * (
                z + sin(a) * r.uniform(2.84, 16.3)
            )
            if g.carte.mesure(q.x, q.z, g.carte.v) < 2.477:
                continue
            t = sin(0.139 * q.x + 0.184 * q.z) + 0.548 * cos(0.37 * q.z - 0.384 * q.x)
            nom = (
                r.choice(["HerbesFougeres", "HerbesRonces", "HerbesFolles"])
                if t > -0.18
                else "GresEclats" + str(j % 3)
            )
            g.poser(
                nom, g.sol(q.x, q.z, -0.052), r.random() * tau, r.uniform(0.59, 1.444)
            )


def _roc(g, o, p, u, n, large, epais, h, r):
    # Table érodée à tête plate. Faces irrégulières et pied continu,
    # les lianes s'enracinent en haut de la face qui regarde le chemin.
    anneau = [
        (tau * i / 11 + r.uniform(-0.09, 0.084), r.uniform(0.873, 1.14))
        for i in range(11)
    ]
    precedent = []
    for y, k, ton in [
        (-0.56, 1.25, "474034"),
        (0.11, 1.06, "544c41"),
        (0.15, 0.923, "735939"),
        (0.49, 0.84, "8b664b"),
        (0.56, 0.91, "775342"),
        (0.87, 1.08, "937056"),
        (0.984, 1.094, "846850"),
        (1.0, 0.945, "45583a"),
    ]:
        ligne = [
            p
            + u * (large * v * k * cos(a))
            + n * (epais * v * k * sin(a))
            + Y * (h * y + 0.29 * cos(a * 3.23 + p.x))
            for a, v in anneau
        ]
        if precedent:
            for j in range(len(anneau)):
                pts = [precedent[j - 1], precedent[j], ligne[j], ligne[j - 1]]
                if (pts[1] - pts[0]).cross(pts[2] - pts[1]).dot(pts[1] - p) < 0.0:
                    pts.reverse()
                o.face(pts, melange(ton, r.uniform(0.849, 1.092)), ROC)
                g.appuis.face(pts)
        precedent = ligne
    if (ligne[1] - ligne[0]).cross(ligne[2] - ligne[1]).y < 0.0:
        ligne.reverse()
    o.face(ligne, "57663a", ROC)
    g.appuis.face(ligne)
    for i in range(8):
        a = -1.52 + r.uniform(-0.95, 0.95)
        t = (
            p
            + u * (large * 0.91 * cos(a))
            + n * (epais * 1.04 * sin(a))
            + Y * (h * 0.945 + 0.11)
        )
        g.poser(
            "Retombee" + str(i % 3),
            t,
            atan2(-n.z, -n.x),
            (0.8, r.uniform(0.84, 1.6) * h / 6.0, 1.4),
        )


def _rideau(g):
    r = Random(210648)
    route = g.carte.pistes["defile"]
    for i in [
        338,
        359,
        375,
        392,
        421,
        433,
        457,
        467,
        473,
        477,
        481,
        484,
        486,
        488,
        495,
        500,
        509,
    ]:
        x, z, y = route[i]
        p = V((x, y, z))
        a, b, _ = route[i + 1]
        u = (X * (a - x) + Z * (b - z)).normalized()
        n = (X * u.z - Z * u.x) * (
            -1 if i in (433, 457, 473, 477, 481, 484, 486, 488, 495) else 1
        )
        largeur = r.uniform(5.1, 10.345)
        epais = r.uniform(3.41, 5.87)
        hauteur = r.uniform(5.87, 13.512)
        base = p + n * (epais * 1.41 + r.uniform(4.735, 8.314))
        # La silhouette du rideau traverse la lumière, ses racines restent
        # à l'extérieur des 3,60 m de chaussée.
        if (
            min(hypot(q[0] - base.x, q[1] - base.z) for q in route[i - 4 : i + 5])
            < epais * 1.48 + 3.68
        ):
            continue
        o = g.lot("GresSud_Rideau" + str(i // 36), "Roches")
        _roc(g, o, base, u, n, largeur, epais, hauteur, r)
        rideau = g.lot("Rideau_Lianes" + str(i // 24), "Sous-bois")
        for j in range(6):
            pos = (
                base
                - u * (largeur * 0.865)
                + u * (j * largeur * 0.315)
                + Y * hauteur * 0.978
            )
            port = pos - n * epais * (0.789 if j in (0, 5) else 1.108)
            # Une racine suit la corniche, le brin descend en torsion.
            points = [pos, port + Y * 0.283]
            pas = r.randint(8, 21)
            for k in range(pas):
                q = (
                    port
                    - Y * (k * 0.048 * hauteur)
                    + u * 0.217 * sin(k * 0.574 + j)
                    + n * (0.231 * cos(0.631 * k) - 0.391)
                )
                points.append(q)
                if k % 2 == 0:
                    t = u * (0.32 if k % 4 else -0.297) - n * 0.168
                    feuille(rideau, q, q + t - Y * 0.34, n * 0.087, "5b923b", LIMBE)
            rideau.courbe(
                points,
                [0.083, 0.057] + [0.053 * (1.0 - k / pas) + 0.009 for k in range(pas)],
                "584336",
                TRONC,
                5,
            )
            for k in range(8):
                t = (
                    base
                    + u * r.uniform(-largeur, largeur)
                    - n * r.uniform(epais, epais + 3.65)
                )
                if g.carte.mesure(t.x, t.z, g.carte.v) < 2.78:
                    continue
                g.poser(
                    r.choice(["HerbesFougeres", "HerbesRonces"]),
                    g.sol(t.x, t.z, -0.107),
                    r.random() * tau,
                    r.uniform(0.89, 2.104),
                )


def installer(g):
    g.appuis = g.lot("AppuisForet", "Contacts")
    troncs = _couvert(g)
    _sous_bois(g, troncs)
    import mare_blender
    mare_blender.plantations(g)
    # Les 128 arbres dessinés autour du bassin priment sur le semis de forêt.
    for i, (x,z,largeur) in enumerate(g.carte.arbres_mare):
        e = min(1.81, max(.61, largeur*.138))
        p=g.sol(x,z,-.11)
        g.poser("BosquetForet"+str(i%3),p,i*2.39,(e,e*(1.09+.18*sin(i)),e))
        g.appuis.fut(p-Y*.62,p+Y*2.65*e,.351*e,.248*e,"ffffff",n=7)
    _rideau(g)
    parvis_002.installer(g)
    entree_tour_002.installer(g)


def modeles(g):
    """Fûts et grands houppiers étagés. Même ligne de tronc dans les deux portées."""
    from urbus_flore import couronne

    for i, tons in enumerate(
        [
            ("3a4936", "315139", "568046", "759243"),
            ("414231", "275249", "426641", "629047"),
            ("544533", "3e6432", "516e34", "80a449"),
        ]
    ):
        r = Random(170701 + i)
        o = g.modele("BosquetForet" + str(i))
        loin = g.modele("CimeForet" + str(i))
        h = [10.16, 12.41, 9.73][i]
        direction = X * cos(1.471 * i) + Z * sin(1.471 * i)

        def axe(y, u=direction, hauteur=h):
            return Y * y + u * (0.21 * y / hauteur + 0.09 * sin(y * 0.88))

        p = [
            axe(y) for y in [-0.54, 0.034, 0.31, 1.26, h * 0.375, h * 0.56, h * 0.75, h]
        ]
        o.courbe(
            p,
            [0.482, 0.403, 0.296, 0.257, 0.244, 0.191, 0.132, 0.066],
            tons[0],
            TRONC,
            n=10,
            lisser=True,
        )
        loin.fut(p[0], p[-1], 0.296, 0.115, tons[0], TRONC, n=5)
        for j in range(7):
            a = j * tau / 7 + r.random() * 0.259
            u = X * cos(a) + Z * sin(a)
            o.courbe(
                [
                    p[2],
                    u * 0.436 + Y * 0.212,
                    u * 0.864 + Y * 0.056,
                    u * r.uniform(1.08, 1.87) - Y * 0.14,
                ],
                [0.185, 0.135, 0.056, 0.018],
                tons[0],
                TRONC,
                n=5,
            )
        for j in range(22):
            y = (0.207 + j * 0.035) * h
            t = axe(y)
            a = i + j * 2.412 + r.uniform(-0.135, 0.135)
            u = X * cos(a) + Z * sin(a)
            b = X * -sin(a) + Z * cos(a)
            d = r.uniform(1.26, 2.51) * (
                0.27 if j < 4 else (1.43 if 11 < j < 18 else 1.0)
            )
            q = t + u * d + Y * r.uniform(-0.08, 0.61)
            coude = t.lerp(q, 0.51) - Y * 0.17
            o.courbe([t, coude, q], [0.087, 0.047, 0.012], tons[0], TRONC, n=5)
            if j < 4:
                continue
            w = 0.43 if j < 9 else 1.0
            for k in (-1, 1):
                m = coude + u * (d * 0.27) + b * (k * 0.391)
                v = m + b * k * r.uniform(0.29, 0.83)
                o.fut(coude, v, 0.041, 0.018, tons[0], TRONC, n=4)
                couronne(
                    o,
                    m + Y * 0.09,
                    a,
                    (0.644 * w, 0.269 * w, 0.761 * w),
                    tons[1 + j // 9],
                    j + k,
                    True,
                )
                for t in (v, q):
                    for z in range(3):
                        f = t + u * 0.121 * z
                        feuille(
                            o,
                            f,
                            f + u * 0.41 + b * (k * 0.31) + Y * (0.089 * z),
                            b * 0.14,
                            tons[2],
                        )
        for j in range(11):
            a = i + j * 2.391
            w = 1.99 if j < 8 else 1.11
            d = 1.63 if j < 8 else 0.847
            v = axe(h * (0.713 + j * 0.031)) + (X * cos(a) + Z * sin(a)) * d
            for lot, fin in ((o, True), (loin, False)):
                couronne(
                    lot,
                    v,
                    a,
                    (w, r.uniform(0.849, 1.113), w * 0.82),
                    tons[2 + j // 7],
                    i + j,
                    fin,
                )
