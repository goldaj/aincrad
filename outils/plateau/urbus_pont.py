"""Pâtures de Rondo, faille et double surface du pont naturel du plateau 002."""

import csv
import gzip
from math import atan2, cos, sin, sqrt, tau, hypot
from random import Random

from maillage import X, Y, Z, V, ROC, MOUSSE, PLEIN, melange, rotation
from urbus_plan import DOSSIER, contient, local, lire
from urbus_vallon import _joint
import urbus_fourche

O = V((-830.0, 0.0, 1130.0))
U = (Z - X) / sqrt(2.0)
N = (Z + X) / sqrt(2.0)


def _poser(g, o, quad, ton, mat=ROC):
    o.face(quad, ton, mat)
    g.appuis.face(quad)


def _coupe(t):
    # La voûte est irrégulière sur son intrados. Les deux assises
    # externes se rapprochent à la clé puis s'enfoncent dans les rives.
    u = t * 21.5
    flute = sin(1.47 * u) * 0.19 + cos(u * 0.487) * 0.27
    dessous = max(
        -5.3,
        3.376 - 9.74 * (abs(t) * 1.294) ** 3.21 + 0.218 * cos(0.53 * u) + flute * 0.49,
    )
    points = []
    for s in (-1, 1):
        largeur = (
            5.86
            + 0.427 * sin(0.296 * u + s * 2.83)
            + 0.42 * cos(0.981 * u + s * 1.72)
            + 0.18 * flute
        )
        bord = (
            6.063
            + 0.187 * cos(0.79 * u + s)
            + 0.123 * sin(1.5 * u + s)
            + 0.249 * abs(t)
        )
        lit = []
        for i, (k, e) in enumerate(
            [
                (0, 0.746),
                (0.132, 0.872),
                (0.171, 0.893),
                (0.342, 0.932),
                (0.438, 0.921),
                (0.497, 0.882),
                (0.612, 0.946),
                (0.786, 0.914),
                (0.813, 1.0),
                (0.945, 0.989),
                (1.0, 0.876),
            ]
        ):
            h = dessous + (bord - dessous) * k + 0.051 * sin(u + 2.406 * i)
            v = s * (largeur * e + 0.089 * sin(i + u * 0.779))
            lit.append(O + u * U + h * Y + v * N)
        points.append(lit)
    haut = [points[0][-1]]
    for v in [-3.61, -2.698, -1.815, -0.914, 0.0, 0.914, 1.815, 2.698, 3.61]:
        h = 6.0 if abs(v) < 3.0 else 6.046 + 0.142 * sin(u + v)
        haut.append(O + u * U + Y * h + N * v)
    haut.append(points[1][-1])
    bas = [points[0][0]]
    for v in (-3.81, -2.78, -1.75, -0.655, 0.47, 1.59, 2.96, 3.77):
        bas.append(
            O
            + u * U
            + Y * (dessous + 0.11 * cos(0.44 * u + v) + 0.16 * sin(v * 1.61))
            + N * v
        )
    bas.append(points[1][0])
    return haut, bas, points


def _voute(g):
    r = Random(93288)
    o = g.lot("GresSud_Intrados", "Pont naturel")
    terre = g.lot("TablierSud", "Pont naturel")
    vieux = None
    for i in range(55):
        t = i / 27.0 - 1.0
        haut, bas, faces = _coupe(t)
        if vieux:
            dessus, dessous, lits = vieux
            for j in range(len(haut) - 1):
                q = [dessus[j], haut[j], haut[j + 1], dessus[j + 1]]
                if j == 0 or j == len(haut) - 2:
                    _poser(g, o, q, "b59b4f", MOUSSE)
                else:
                    # Même chemin, même matériau et même largeur que sur la rive.
                    uv = [((p - O).dot(N), 1.0 - abs((p - O).dot(N))) for p in q]
                    terre.face(q, "ffffff", PLEIN, uv)
                    g.appuis.face(q)
            for j in range(len(bas) - 1):
                q = [dessous[j + 1], bas[j + 1], bas[j], dessous[j]]
                _poser(g, o, q, melange("87523a", r.uniform(0.798, 1.18)))
            for cote, (a, b) in enumerate(zip(lits, faces)):
                for j, ton in enumerate(
                    [
                        "81412d",
                        "c57949",
                        "ac5534",
                        "be744b",
                        "7e4635",
                        "9e5633",
                        "b97449",
                        "653827",
                        "c68455",
                        "e1ad75",
                    ]
                ):
                    q = [a[j], b[j], b[j + 1], a[j + 1]]
                    if cote:
                        q.reverse()
                    _poser(
                        g, o, q, melange(ton, 1.0 + 0.117 * sin(i * 0.81 + j * 1.417))
                    )
                if r.random() < 0.573:
                    _joint(o, a[-1], i, r, r.uniform(0.175, 0.531))
                if i % 7 in (1, 2, 6):
                    for k in range(r.randrange(2, 7)):
                        p = a[7].lerp(b[7], r.random())
                        _racine(o, p, 1 if cote else -1, i + k, r)
        vieux = (haut, bas, faces)


def _racine(o, p, s, a, r):
    # Herbes sèches et courtes mèches de feuilles contre la roche.
    p += N * s * 0.38
    for k in range(r.randrange(3, 9)):
        q = (
            p
            + N * s * r.uniform(0.01, 0.147)
            + U * r.uniform(-0.135, 0.135)
            - Y * r.uniform(0.12, 0.286)
        )
        o.fut(p, q, 0.021, 0.014, "5a4822", ROC, 5)
        o.boule(
            q + U * (0.107 * sin(a + k)),
            (0.132, 0.093, 0.104),
            r.choice(["708129", "849324", "988737", "af963c"]),
            MOUSSE,
            5,
            3,
            0.214,
        )
        p = q


def _rives(g):
    r = Random(882090)
    for s in (-1, 1):
        for cote in (-1, 1):
            o = g.lot("GresSud_Rive" + str((s + 1) + (cote + 1) // 2), "Faille")
            precedent = None
            for i in range(158):
                v = cote * (4.15 + 1.178 * i)
                talus = 1.27 * cos(0.156 * v) + 0.71 * sin(0.41 * v + 1.45 * s)
                recul = (
                    1.079 * sin(0.519 * v)
                    + 0.49 * cos(0.71 * v + s)
                    + 0.561 * sin(0.211 * v)
                )
                hauteur = 6.0 + 0.242 * cos(0.649 * v) + 0.347 * sin(0.691 * v + s)
                lit = []
                for j, (k, e) in enumerate(
                    [
                        (0, 8.35),
                        (0.11, 9.17),
                        (0.249, 10.06),
                        (0.26, 10.78),
                        (0.461, 10.24),
                        (0.48, 10.73),
                        (0.693, 10.94),
                        (0.766, 11.31),
                        (0.827, 11.83),
                        (0.864, 11.47),
                        (0.967, 11.81),
                        (1.0, 12.39),
                        (1.0, 15.25),
                        (1.0, 18.5),
                        (1.0, 21.94),
                    ]
                ):
                    h = -5.4 + (hauteur + 5.4) * k + 0.083 * sin(v + 0.62 * j)
                    if 1 <= j < 11:
                        h += (
                            0.536 * sin(0.139 * v + 0.61 * s)
                            + 0.322 * sin(0.317 * v + k)
                            + 0.241 * cos(0.612 * v + 0.46 * k)
                            + 0.108 * sin(2.88 * v + 0.914 * j)
                        )
                        e += 0.451 * cos(0.37 * v + j * 0.22) + 0.152 * sin(
                            0.77 * v + j
                        )
                    if j >= 12:
                        h = 6.01 + 0.047 * sin(v * 0.875 + j)
                    if j == 14:
                        h = 5.81
                    u = s * (e - talus + recul + 0.23 * sin(1.38 * v + j * 0.75))
                    p = O + U * u + N * v + Y * h
                    lit.append(p)
                if precedent:
                    for j, ton in enumerate(
                        [
                            "864429",
                            "ad714b",
                            "dc935b",
                            "9b5535",
                            "bb6a39",
                            "8b4222",
                            "bf7f3b",
                            "9f4d2a",
                            "683524",
                            "b06f4a",
                            "cf8454",
                            "cf9953",
                            "af9053",
                            "bc974a",
                        ]
                    ):
                        a, b = precedent[j : j + 2]
                        c, d = lit[j : j + 2]
                        q = [a, c, d, b]
                        if s * cote > 0:
                            q.reverse()
                        _poser(
                            g,
                            o,
                            q,
                            melange(ton, 0.85 + 0.237 * r.random()),
                            MOUSSE if j >= 12 else ROC,
                        )
                    # Lits anciens délités en plaques sous les deux corniches.
                    erode = Random(1654 + 17 * i + 647 * s + 11791 * cote)
                    for j in (3, 8, 10):
                        if erode.random() > 0.369 + 0.234 * cos(v * 0.59 + j):
                            continue
                        q = lit[j].lerp(precedent[j], 0.48)
                        e = erode.uniform(0.52, 1.22)
                        o.boule(
                            q,
                            (0.516 * e, 0.117 * e, 0.571 * e),
                            erode.choice(("bb7946", "a65c31", "864122", "ae6e3f")),
                            ROC,
                            7,
                            3,
                            0.28,
                        )
                        if j == 3 and erode.random() < 0.54:
                            _joint(o, q, v, erode, erode.uniform(0.11, 0.386))
                    if r.random() < 0.54:
                        _joint(o, lit[11], v, r, r.uniform(0.153, 0.737))
                    if r.random() < 0.13:
                        _racine_rive(o, lit[10], s, v, r)
                precedent = lit
            for i in range(162):
                v = cote * r.uniform(4.5, 166.0)
                k = r.uniform(5.3, 9.0)
                q = O + U * s * k + N * v
                e = 0.226 + 1.61 * r.random() ** 3
                p = g.sol(q.x, q.z, -0.124 * e)
                o.boule(
                    p,
                    (0.76 * e, 0.67 * e, e),
                    r.choice(["985539", "bf7147", "d09367", "7e4333"]),
                    ROC,
                    7,
                    4,
                    0.214,
                )
                if e > 0.61:
                    g.appuis.boule(
                        p, (0.71 * e, 0.631 * e, 0.91 * e), "ffffff", ROC, 6, 3
                    )


def _racine_rive(o, p, s, a, r):
    for k in range(r.randrange(2, 8)):
        q = (
            p
            - U * s * r.uniform(0.039, 0.24)
            + N * r.uniform(-0.135, 0.135)
            - Y * r.uniform(0.12, 0.286)
        )
        o.fut(p, q, 0.021, 0.014, "5a4822", ROC, 5)
        o.boule(
            q + N * (0.103 * sin(a + k)),
            (0.154, 0.151, 0.117),
            r.choice(["728123", "748938", "afb73c"]),
            MOUSSE,
            5,
            3,
            0.214,
        )
        p = q


def _paturages(g):
    r = Random(215374)
    for cle, debut in (("ravin", 22), ("pont", 0), ("creux", 0), ("liaison", 0), ("couloir", 0), ("bassin", 0), ("ouest-haut", 0)):
        voie = g.carte.pistes[cle]
        for (x, z, _), (a, b, _) in zip(voie[debut:], voie[debut + 1 :]):
            u, _, n = rotation(atan2(b - z, a - x))
            p = X * x + Z * z
            if abs((p - O).dot(U)) < 27 and abs((p - O).dot(N)) < 17:
                continue
            for s in (-1, 1):
                largeur = 20.0 + 12.0 * sin(0.037 * z + s) + 4.0 * sin(0.157 * x)
                for k in range(31):
                    d = 2.63 + r.random() ** 1.762 * largeur
                    q = p + u * r.uniform(-1.64, 6.27) + s * n * d
                    if g.carte.mesure(q.x, q.z, g.carte.v) < 2.57:
                        continue
                    if abs((q - O).dot(U)) < 25 and abs((q - O).dot(N)) < 87:
                        continue
                    j = 0.497 * sin(q.x * 0.142 + q.z * 0.079) + 0.389 * cos(
                        q.z * 0.316 - q.x * 0.133
                    )
                    if j < -0.33 and r.random() < 0.91:
                        continue
                    a = r.random() * tau
                    if d < 3.8:
                        nom = "GresEclats" + str(k % 3) if k % 2 else "HerbesFolles"
                        e = r.uniform(0.287, 0.891)
                    elif r.random() < 0.474 + j * 0.291 and cle == "ravin":
                        nom = "Chaume" + str(int((j + 0.99) * 1.99))
                        e = r.uniform(0.48, 0.91)
                    elif cle in ["creux", "liaison"] and r.random() < 0.34:
                        nom = "HerbesRonces" if k % 2 else "HerbesFougeres"
                        e = r.uniform(0.71, 1.31)
                    else:
                        nom = "Herbes" + str(k % 7)
                        e = r.uniform(0.63, 1.141)
                    g.poser(nom, g.sol(q.x, q.z, -0.023), a, e)
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        lignes = csv.reader(f)
        next(lignes)
        for ligne in lignes:
            x, z, rayon, s = map(float, ligne)
            x, z = local(x, z)
            if not (-1310 < x < 1019 and 495 <= z < 2599 and contient(x, z)):
                continue
            if (z < 1500 and x >= 80) or (abs((z - 1130)-(x+830)-62.2)<110 and 322<(z-1130)+(x+830)<890):
                continue
            if x < -486 and z < 955:
                continue
            if g.carte.mesure(x, z, g.carte.v) < 6.31:
                continue
            if abs((z - 1130) - (x + 830)) < 52.0 and abs((z - 1130) + (x + 830)) < 333:
                continue
            creux = hypot(x + 1110, z - 1380)
            taux = 0.237 + 0.217 * cos(0.038 * x - 0.027 * z)
            if creux < 146:
                taux = 0.825 if creux > 31 else 0.024
            if (s * 17.513) % 1 > taux:
                continue
            e = min(1.19, max(0.53, rayon * 0.277))
            p = g.sol(x, z, -0.112)
            nom = "Bosquet" + str(int(s * 29) % 5)
            if creux < 146:
                g.poser(nom, p, s * 0.291, (0.821 * e, 0.516 * e, 0.86 * e))
            else:
                g.poser(nom, p, s * 0.291, e)
            g.appuis.fut(
                p - Y * 0.37, p + Y * 1.83 * e, 0.319 * e, 0.246 * e, "ffffff", n=6
            )


def _bosquet(g):
    """Le texte place les houppiers contre le petit creux, bien avant la forêt V1."""
    r = Random(1605273)
    arbres = []
    reserve = g.carte.routes["ouest-haut"][:17]

    def distance(x, z):
        return min(
            g.carte.mesure(x, z, g.carte.v),
            min(hypot(x - a, z - b) for a, b, _ in reserve) - 0.61,
        )

    # Le passage au sud reste dégagé. Les touffes ont des silhouettes et
    # des âges mélangés, deux couronnes ne partagent jamais le même tronc.
    for dx, dz, taille in [
        (-12, -7, 7),
        (-8, 11, 6),
        (8, 9, 5),
        (5, -13, 6),
        (27, -6, 9),
        (-24, 17, 6),
        (-16, -28, 11),
        (37, -21, 6),
        (-2, 31, 9),
        (24, 26, 10),
        (-39, -6, 11),
        (8, -39, 8),
        (45, 14, 9),
        (-29, 35, 8),
    ]:
        for i in range(taille * 8):
            if taille <= 0:
                break
            a = r.random() * tau
            d = 2.2 + 10.0 * r.random() ** 0.754
            x, z = -1110 + dx + cos(a) * d, 1380 + dz + sin(a) * d
            if (
                hypot(x + 1110, z - 1380) < 8.7
                or distance(x, z) < 6.31
                or any(hypot(x - t.x, z - t.z) < 4.39 for t in arbres)
            ):
                continue
            p = g.sol(x, z, -0.064)
            arbres.append(p)
            taille -= 1
            hauteur = r.uniform(0.321, 0.587)
            largeur = 0.646 + r.random() * 0.411
            nom = r.choice(
                ("Bosquet0", "Bosquet1", "Bosquet1", "Bosquet3", "Bosquet4", "Bosquet4")
            )
            g.poser(nom, p, a, (largeur, hauteur, largeur * r.uniform(0.848, 1.12)))
            g.appuis.fut(
                p - Y * 0.388,
                p + Y * hauteur * 3.13,
                0.297 * largeur,
                0.216 * largeur,
                "ffffff",
                n=6,
            )
            for k in range(19):
                angle = tau * r.random()
                q = p + (X * cos(angle) + Z * sin(angle)) * r.uniform(0.375, 4.52)
                if distance(q.x, q.z) < 2.78:
                    continue
                nom = r.choice(
                    (
                        "HerbesFougeres",
                        "HerbesRonces",
                        "HerbesFolles",
                        "HerbesLupin1",
                        "HerbesLupin0",
                        "GresEclats1",
                    )
                )
                g.poser(nom, g.sol(q.x, q.z, -0.016), angle, r.uniform(0.483, 1.105))
    assert 52 < len(arbres) < 121, len(arbres)
    g.plan["faille"]["arbres_bas"] = len(arbres)


def _alluvions(g):
    """Deux bandes d'éboulis interrompues, des bancs de graviers et des ajoncs."""
    r = Random(586617)
    for s in (-1, 1):
        for i in range(61):
            v = r.uniform(-151, 151)
            u = s * r.uniform(2.257, 6.53)
            for j in range(24):
                t = v + r.uniform(-4.83, 4.83)
                q = O + U * (u + r.uniform(-1.01, 1.01) + 0.59 * sin(0.49 * t)) + N * t
                if abs((q - O).dot(U)) < 1.244:
                    continue
                choix = r.random()
                if choix < 0.24 and abs(u) > 4.12 and abs(t) > 8.0:
                    nom = "HerbesFolles" if j % 3 else "HerbesRonces"
                    e = r.uniform(0.247, 0.673)
                else:
                    nom = "GresEclats" + str(j % 3)
                    e = r.uniform(0.123, 0.584)
                g.poser(
                    nom, g.sol(q.x, q.z, -0.012), r.random() * tau, (e, e * 0.742, e)
                )
        # Au bord supérieur, quelques bouquets tournés vers la fracture.
        for i in range(74):
            v = r.uniform(-156, 156)
            u = s * r.uniform(21.0, 30.0)
            for j in range(13):
                q = (
                    O
                    + U * (u + r.uniform(-2.01, 2.01))
                    + N * (v + r.uniform(-3.96, 3.96))
                )
                if g.carte.mesure(q.x, q.z, g.carte.v) < 3.41:
                    continue
                nom = r.choice(
                    (
                        "HerbesFolles",
                        "Herbes4",
                        "Herbes2",
                        "Chaume0",
                        "Chaume2",
                        "GresEclats1",
                    )
                )
                g.poser(
                    nom,
                    g.sol(q.x, q.z, -0.014),
                    r.random() * tau,
                    r.uniform(0.355, 0.977),
                )


def installer(g):
    pont = lire("traces.json")["ponts"][0]
    assert pont == [-1830, -2820, 43, 12, -45]
    g.plan["faille"] = {
        "centre": [-830, 1130],
        "haut": 6.0,
        "bas": -4.0,
        "longueur": pont[2],
        "largeur": pont[3],
    }
    principal = g.appuis
    g.appuis = g.lot("AppuisSud", "Contacts")
    try:
        _voute(g)
        _rives(g)
        _paturages(g)
        _bosquet(g)
        _alluvions(g)
        urbus_fourche.installer(g)
    finally:
        g.appuis = principal
