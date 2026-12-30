"""Ourlets de prairie et sous-bois clairs du 002. Unités du plan local.

Les taches de floraison et les plantes de pied sont du décor. La trouée vers la
lueur filtre le semis de la V1 sans déplacer les arbres ni modifier le terrain.
"""

from math import cos, sin, tau, hypot
from random import Random

from maillage import X, Y, LIMBE, TRONC, melange, rotation
from urbus_flore import feuille
from urbus_plan import contient


def _rosette(o, r, p, a, h, ton):
    """Fougère à cinq frondes, non un disque de feuilles horizontal."""
    for k in range(5):
        u, _, d = rotation(k * 2.4 + a)
        e = h * r.uniform(0.58, 1.18)
        t = p + (u * 0.27 + Y * 0.64) * e
        b = p + (u * 0.81 + Y * 0.93) * e
        c = b + (u * 0.33 - Y * 0.09) * e
        for m, n in ((p, t), (t, b), (b, c)):
            o.face(
                [m - d * 0.012, m + d * 0.012, n + d * 0.008, n - d * 0.008],
                "a4ad54",
                LIMBE,
            )
        for j in range(6):
            f = (j + 0.13) / 6
            q = t.lerp(b, f)
            for s in (-1, 1):
                v = (
                    q
                    + (u * 0.18 + d * s * (0.26 - 0.16 * f) + Y * (0.115 - 0.07 * f))
                    * e
                )
                feuille(
                    o,
                    q,
                    v,
                    (u - Y * 0.21) * (0.055 * e),
                    melange(ton, 0.72 + 0.58 * f + 0.08 * s),
                )
        feuille(o, b, c, d * (0.052 * e), melange(ton, 1.25))


def _ronce(o, r, i):
    """Bas buissons de lisière et bois retombant dans le creux d’ombre."""
    for k in range(7):
        a = k * 2.39 + i
        u, _, v = rotation(a)
        p = u * r.uniform(0.21, 0.41) - Y * 0.117
        m = p + Y * r.uniform(0.43, 0.64) + u * 0.28
        b = m + u * r.uniform(0.14, 0.46) + Y * r.uniform(0.11, 0.47)
        t = b + u * r.uniform(0.12, 0.34) - Y * 0.182
        o.courbe(
            [p, m, b, t], [0.039, 0.021, 0.014, 0.006], "63522f", TRONC, 4, cap=False
        )
        for j in range(14):
            rac = m.lerp(b, j / 9) if j < 9 else b.lerp(t, (j - 9) / 5)
            d = v * (-1 if j % 2 else 1)
            c = (
                rac
                + d * r.uniform(0.113, 0.25)
                + u * 0.115
                + Y * r.uniform(-0.041, 0.168)
            )
            ton = ("43804a", "81a83b", "528542", "96ac4c")[(k + j + i) % 4]
            feuille(o, rac, c, (u + Y * 0.213) * 0.084, ton)
            feuille(
                o,
                rac,
                c - u * 0.134 + d * 0.058 - Y * 0.082,
                (u - Y * 0.17) * 0.078,
                melange(ton, 0.79),
            )


def _touffe(o, r):
    """Tiges basses courbées et graines argentées, mêlées au gazon."""
    for i in range(63):
        a = i * 2.399
        u, _, n = rotation(a)
        p = u * r.random() ** 0.61 - Y * 0.096
        h = r.uniform(0.176, 0.43)
        m = p + Y * h * 0.71 + u * 0.063
        b = p + Y * h + u * 0.213 + X * 0.124
        w = n * r.uniform(0.016, 0.043)
        ton = r.choice(("73a432", "9dac4b", "597c2d", "85ae47", "a6b855"))
        o.face([p - w, p + w, m + w * 0.723, m - w * 0.723], melange(ton, 0.76), LIMBE)
        o.face([m - w * 0.723, m + w * 0.723, b], ton, LIMBE)
        if i % 7 == 1:
            e = b + X * 0.075 + Y * 0.156
            o.face([m - n * 0.008, m + n * 0.008, e], ton, LIMBE)
            feuille(o, e, e + Y * 0.117 + X * 0.065, n * 0.021, "f9e3a8")


def _sous_bois(g):
    r = Random(48511)
    arbres = [
        (k, p)
        for k, ps in g.plan["motifs"].items()
        if k.startswith("Bosquet")
        for p in ps
    ]
    for nom, (x, y, z, angle, e, hauteur, _) in arbres:
        # Garder le domaine de tirage de la première vallée. Les nouvelles
        # rives ont leur propre suite, sans redistribuer le sous-bois d'Urbus.
        if z >= 419 or (z >= 293 and abs(x) > 135):
            continue
        if x < -389 or (x < -244 and not -85 <= z < 195):
            continue
        if not contient(x, z) or hypot(x, z) < 172 or z < -333.0 or x > 944:
            continue
        if abs(y - g.carte.mesure(x, z)) > 0.43 or r.random() < 0.188:
            continue
        humidite = (
            0.5 + 0.21 * sin(x * 0.05 - z * 0.017) + 0.26 * cos(z * 0.14 + x * 0.021)
        )
        sec = x < -205 and -55 < z < 167
        # Une direction dominante par pied maintient des trouées à longueur’échelle
        # du bosquet. La végétation basse se concentre du côté frais.
        for j in range(r.randint(2, 7)):
            a = angle + r.uniform(-1.671, 1.671)
            dist = e * r.uniform(0.72, 2.1)
            u, v = x + dist * cos(a), z + dist * sin(a)
            if g.carte.mesure(u, v, g.carte.v) < 3.63 or (
                v > 156 and g.carte.mesure(u, v, g.carte.sud) < 4.87
            ):
                continue
            q = g.sol(u, v)
            pente = max(
                abs(g.sol(u + dx, v + dz).y - q.y)
                for dx, dz in ((0.79, 0), (-0.79, 0), (0, 0.79), (0, -0.79))
            )
            if pente > 0.36:
                continue
            taille = min(1.27, 0.736 + 0.29 * e) * r.uniform(0.57, 1.23) / (1.0 + pente)
            q -= Y * (0.31 * pente)
            if sec or humidite < 0.286:
                plante = "HerbesFolles"
            elif j == 0 or (j == 2 and nom.endswith("4")):
                plante = "HerbesRonces"
            else:
                plante = "HerbesFougeres" if j % 2 else "HerbesFolles"
            g.poser(plante, q, a, (taille, taille * r.uniform(0.73, 1.31), taille))


def _lisiere(g):
    # La densité et la couleur varient sur des longueurs indépendantes.
    # Les tirages botaniques ne décalent pas le flux aléatoire du bâti.
    r = Random(954071)
    chemin = g.carte.routes["prairie"]
    for a, b in zip(chemin, chemin[1:]):
        x, z, _ = a
        dx, dz = b[0] - x, b[1] - z
        longueur = hypot(dx, dz)
        if longueur < 0.01:
            continue
        for s in (-1, 1):
            for _ in range(15):
                f = r.random()
                d = r.uniform(2.42, 11.67) if _ % 3 else r.uniform(2.16, 4.73)
                u, v = (
                    x + dx * f - s * dz * d / longueur,
                    z + dz * f + s * dx * d / longueur,
                )
                if hypot(u, v) < 158 or g.carte.mesure(u, v, g.carte.v) < 2.06:
                    continue
                feu = (
                    0.5
                    + 0.24 * sin(0.197 * u + 0.274 * v)
                    + 0.19 * cos(0.61 * v - 0.139 * u)
                    + 0.12 * sin(0.08 * u - 0.11 * v)
                )
                if feu < r.uniform(-0.26, 0.98):
                    continue
                h = r.uniform(0.58, 1.23) * min(1.0, d * 0.195)
                g.poser(
                    "HerbesFolles",
                    g.sol(u, v),
                    r.uniform(0, tau),
                    (h * 1.53, h, h * 1.37),
                )


def trouee(x, z):
    """Fenêtre depuis le pied des marches vers la lueur d’Urbus, L030."""
    if not (627.0 < x < 878.0 and -372.0 < z < -214.0):
        return False
    # Distance le long de la visée depuis (917,-368) et écart latéral.
    d = hypot(917.0, 368.0)
    r = d - (x * 917.0 - z * 368.0) / d
    cote = (x * 368.0 + z * 917.0) / d
    if not 54.0 < r < 288.0:
        return False
    # L'entrée de la clairière est large. Ses bords irréguliers se
    # rejoignent derrière les derniers houppiers qui masquaient le ciel.
    marge = 11.84 + 2.26 * sin(0.086 * r) + 1.85 * cos(0.134 * r)
    marge *= min(1.0, (288.0 - r) / 49.0)
    return abs(cote - 1.6 * sin(0.041 * r)) < marge


def clairiere(g):
    # Garder le sous-bois généré sur les mêmes graines avant d'écarter le
    # bois haut. Seuls les semis de la première vallée peuvent être dans
    # cette bande. Les appuis ont été écartés avec la même fonction.
    for i in range(5):
        lot = g.plan["motifs"]["Bosquet" + str(i)]
        lot[:] = [p for p in lot if not trouee(p[0], p[2])]
    r = Random(170131)
    d = hypot(917.0, 368.0)
    for j in range(92):
        l = r.uniform(12.0, 143.0)
        a = r.uniform(-9.0, 13.0) + 4.8 * sin(l * 0.127)
        x = 917.0 + (-917.0 * l + 368.0 * a) / d
        z = -368.0 + (368.0 * l + 917.0 * a) / d
        f = r.choice(("Herbes6", "HerbesFolles", "Herbes1", "Herbes2", "HerbesFolles"))
        for k in range(r.randint(7, 16)):
            u, v = r.gauss(x, 1.66), r.gauss(z, 1.197)
            if (
                v < -364.0
                or g.carte.mesure(u, v, g.carte.v) < 3.15
                or hypot(u - 917.0, v + 368.0) < 7.0
            ):
                continue
            h = r.uniform(0.58, 1.097)
            g.poser(
                f if k % 4 else "HerbesFolles",
                g.sol(u, v),
                r.uniform(0.0, tau),
                (1.19 * h, h, h),
            )


def installer(g):
    r = Random(170132)
    o = g.modele("HerbesFougeres")
    for j in range(2):
        _rosette(
            o,
            r,
            X * ((j - 0.5) * 0.51) - Y * 0.084,
            j * 2.4,
            r.uniform(0.36, 0.697),
            ["549246", "81af42"][j],
        )
    _ronce(g.modele("HerbesRonces"), r, 2)
    _touffe(g.modele("HerbesFolles"), r)
    _sous_bois(g)
    _lisiere(g)
    clairiere(g)


def bouquet(g, p, dir_, indice, angle, e):
    """Répartition non uniforme des sept touffes existantes sur la route est."""
    feu = (
        sin(0.123 * p.x - 0.24 * p.z)
        + 0.58 * cos(0.044 * p.x + 0.132 * p.z)
        + 0.49 * sin(0.079 * p.x + 0.051 * p.z)
    )
    limite = 0.48 + 0.37 * feu
    if indice < 4 and cos(4.91 * angle) > limite:
        # Sortir une partie des fleurs de la bordure, maintenir des creux
        # de graminées sur les deux rives, y compris au pied de la falaise.
        if sin(angle * 6.97) > 0.16:
            p += dir_ * (4.4 + 5.4 * (1.0 + cos(angle * 4.283)))
        else:
            indice = 6
            e *= 0.78
    if indice < 4:
        x, z = p.x, p.z
        teinte = (
            sin(0.044 * x + 0.075 * z)
            + 0.61 * cos(0.082 * x - 0.064 * z)
            + 0.14 * sin(angle * 4.61)
        )
        if sin(angle * 9.531) < 0.78:
            indice = (
                1
                if teinte > 0.78
                else (2 if teinte < -0.79 else (3 if teinte < -0.118 else 0))
            )
        e *= 0.771 + 0.156 * (1.0 + sin(0.073 * x - 0.17 * z))
    if hypot(p.x, p.z) < 154 or g.carte.mesure(p.x, p.z, g.carte.v) < 2.426:
        return
    g.poser("Herbes" + str(indice), g.sol(p.x, p.z), angle, e)
