"""De la route des provisions au filon. Coordonnées locales du plateau 002."""

import csv
import gzip
from math import atan2, cos, sin, tau, hypot
from random import Random

from ensembles_blender import anneau
from maillage import (
    X,
    Y,
    Z,
    BOIS,
    GRÈS,
    ROC,
    TUILE,
    CHAUX,
    LAITON,
    BLOC,
    VITRE,
    FER,
    melange,
    rotation,
)
from urbus_plan import DOSSIER, local, contient
import forge_marome
import marome_halle


def _maison(g, i, t):
    _, x, z, w, d, a = t
    r = Random(60190 + i * 7)
    o = g.lot(f"MaromeMaison{i:02}", "Marome")
    u, _, n = rotation(a)
    p = g.sol(x, z)
    assert abs(p.y - 4.0) < 0.003
    haut = 3.31 + r.uniform(-0.13, 0.24)
    etage = i % 4 != 3
    h = haut + (r.uniform(2.81, 3.124) if etage else 0.0)
    direc = 1.0 if n.x * (2121 - x) + n.z * (2121 - z) > 0 else -1.0
    enduit = r.choice(
        ["dfbb89", "ecd9ac", "d79163", "dcad76", "f0c797", "dda282", "e3d6aa"]
    )
    teinte = r.choice(["35585b", "782d21", "395454", "6d3930", "5b6848", "9f4b24"])
    poutre = r.choice(["6e4533", "754333", "643533", "765039"])
    tuiles = r.choice(
        ["995037", "a0412d", "45545a", "733725", "986037", "41686c", "b66a40"]
    )
    o.bloc(
        p + Y * (h * 0.5 - 0.16),
        (w - 0.11, h + 0.32, d - 0.11),
        enduit,
        CHAUX,
        (u, Y, n),
    )
    o.bloc(
        p + Y * 0.326,
        (w + 0.08, 0.825, d + 0.08),
        r.choice(["806953", "9c7854", "876142"]),
        BLOC,
        (u, Y, n),
    )
    g.masque(p + Y * h * 0.5, (w - 0.21, h - 0.12, d - 0.21), a)
    g.corps(p + Y * (h * 0.5 - 0.15), (w + 0.19, h + 0.3, d + 0.19), a)
    for y, ep, ton, mat in [
        (0.721, 0.119, "cb9961", GRÈS),
        (0.831, 0.153, poutre, BOIS),
        (haut - 0.165, 0.269, poutre, BOIS),
        (h - 0.121, 0.254, poutre, BOIS),
    ]:
        if not etage and y == haut - 0.165:
            continue
        o.bloc(p + Y * y, (w + 0.245, ep, d + 0.245), ton, mat, (u, Y, n))

    def fenetre(m, t, b, volets):
        o.bloc(m, (1.135, 1.545, 0.119), poutre, BOIS, (t, Y, b))
        o.bloc(m + b * 0.075, (0.915, 1.349, 0.062), "578182", VITRE, (t, Y, b))
        for k in (-1, 0, 1):
            o.bloc(
                m + b * 0.119 + t * (k * 0.459),
                (0.054, 1.376, 0.057),
                "57382b",
                BOIS,
                (t, Y, b),
            )
            o.bloc(
                m + b * 0.121 + Y * (k * 0.512),
                (0.932, 0.069, 0.061),
                "624331",
                BOIS,
                (t, Y, b),
            )
        o.bloc(
            m - Y * 0.824 + b * 0.108, (1.352, 0.156, 0.354), "cfad7a", GRÈS, (t, Y, b)
        )
        if volets:
            for s in (-1, 1):
                q = m + t * s * 0.827
                o.bloc(q, (0.46, 1.435, 0.099), teinte, BOIS, (t, Y, b))
                for j in range(5):
                    o.bloc(
                        q + Y * (j - 2) * 0.24 + b * 0.059,
                        (0.398, 0.086, 0.055),
                        melange(teinte, 1.246),
                        BOIS,
                        (t, Y, b),
                    )

    for j in range(4):
        t, b, largeur, prof = [
            (u, n, w, d),
            (-n, u, d, w),
            (-u, -n, w, d),
            (n, -u, d, w),
        ][j]
        axe = (t, Y, b)
        f = p + b * (prof * 0.5 + 0.047)
        nb = max(3, round(largeur / 2.98))
        facade = (j == 0 and direc > 0) or (j == 2 and direc < 0)
        entree = nb // 2 if i % 3 else nb // 2 - 1
        for k in range(nb):
            bord = f + t * ((k / nb - 0.5) * largeur)
            m = bord + t * (largeur * 0.5 / nb)
            o.bloc(bord + Y * h * 0.5, (0.214, h, 0.232), poutre, BOIS, axe)
            if facade and k == entree:
                o.bloc(m + Y * 1.27, (1.592, 2.553, 0.156), poutre, BOIS, axe)
                for l in range(6):
                    o.bloc(
                        m + t * (l - 2.5) * 0.216 + b * 0.108 + Y * 1.172,
                        (0.207, 2.27, 0.064),
                        melange(teinte, 0.88 + r.random() * 0.24),
                        BOIS,
                        axe,
                    )
                for dy in [0.428, 1.871]:
                    o.bloc(
                        m + b * 0.169 + Y * dy, (1.337, 0.119, 0.06), "464247", FER, axe
                    )
                    for dx in [-0.544, 0.544]:
                        o.boule(
                            m + t * dx + b * 0.212 + Y * dy,
                            (0.04, 0.04, 0.039),
                            "b7894d",
                            LAITON,
                            6,
                            3,
                        )
                anneau(
                    o,
                    m + Y * 1.189 + t * 0.439 + b * 0.208,
                    t,
                    Y,
                    0.091,
                    0.022,
                    "d2a951",
                    LAITON,
                    12,
                )
                o.bloc(
                    m + b * 0.298 + Y * 0.049, (1.76, 0.098, 0.711), "c3a882", GRÈS, axe
                )
                g.appuis.bloc(
                    m + b * 0.298 + Y * 0.046, (1.728, 0.092, 0.691), "ffffff", axes=axe
                )
                o.bloc(
                    m + Y * 2.664 + b * 0.319, (2.112, 0.141, 0.931), tuiles, TUILE, axe
                )
                for s in [-1, 1]:
                    o.poutre(
                        m + t * 0.878 * s + Y * 2.169,
                        m + t * 0.878 * s + Y * 2.629 + b * 0.619,
                        0.112,
                        poutre,
                        BOIS,
                    )
            elif (j + k + i) % 5:
                fenetre(m + Y * 1.834, t, b, facade and largeur / nb > 2.51)
            else:
                o.poutre(
                    bord + Y * 0.933,
                    m + t * (largeur * 0.5 / nb) + Y * (haut - 0.32),
                    0.163,
                    poutre,
                    BOIS,
                )
            if etage:
                if (i + j + k) % 4:
                    fenetre(
                        m + Y * (haut + 1.462),
                        t,
                        b,
                        (k + i) % 2 == 0 and largeur / nb > 2.51,
                    )
                else:
                    for s in [-1, 1]:
                        o.poutre(
                            m - t * 1.013 * s + Y * (haut + 0.065),
                            m + t * 1.013 * s + Y * (h - 0.258),
                            0.146,
                            poutre,
                            BOIS,
                        )
                if facade and i % 3 == 0:
                    o.bloc(
                        m + b * 0.307 + Y * haut,
                        (largeur / nb, 0.142, 0.842),
                        poutre,
                        BOIS,
                        axe,
                    )
                    for y in [0.224, 0.938]:
                        o.bloc(
                            m + b * 0.702 + Y * (haut + y),
                            (largeur / nb, 0.095, 0.086),
                            poutre,
                            BOIS,
                            axe,
                        )
                    for l in range(6):
                        o.bloc(
                            m
                            + t * ((l - 2.5) / 6 * largeur / nb)
                            + b * 0.7
                            + Y * (haut + 0.57),
                            (0.082, 0.693, 0.076),
                            teinte,
                            BOIS,
                            axe,
                        )
                    g.appuis.bloc(
                        m + b * 0.31 + Y * (haut + 0.404),
                        (largeur / nb, 0.957, 0.816),
                        "ffffff",
                        axes=axe,
                    )
    # Deux pans en petites tuiles décalées, rives de bois sombre.
    faitage = h + r.uniform(2.093, 3.697)
    for s in (-1, 1):
        m = p + u * s * (w * 0.5 - 0.047)
        o.face(
            [
                m + n * d * 0.5 + Y * (h - 0.097),
                m + Y * faitage,
                m - n * d * 0.5 + Y * (h - 0.097),
            ],
            enduit,
            CHAUX,
        )
        g.appuis.face(
            [
                m + n * d * 0.5 + Y * (h - 0.105),
                m + Y * faitage,
                m - n * d * 0.5 + Y * (h - 0.105),
            ]
        )
        o.bloc(
            m + Y * ((faitage + h) * 0.5),
            (0.217, faitage - h, 0.236),
            poutre,
            BOIS,
            (u, Y, n),
        )
        sommet = p + Y * faitage
        bord = p + Y * (h - 0.043) + n * ((d * 0.5 + 0.56) * s)
        pente = (bord - sommet).normalized()
        longueur = (bord - sommet).length
        normale = pente.cross(u) * s
        axes = (u * s, normale, pente)
        centre = (sommet + bord) * 0.5
        o.bloc(
            centre - normale * 0.044, (w + 1.16, 0.172, longueur), poutre, BOIS, axes
        )
        g.appuis.bloc(centre, (w + 1.12, 0.154, longueur), "ffffff", axes=axes)
        for signe in (-1, 1):
            o.bloc(
                centre + u * (w * 0.5 + 0.527) * signe,
                (0.183, 0.298, longueur + 0.162),
                poutre,
                BOIS,
                axes,
            )
        nb = max(9, round(longueur / 0.435))
        m = max(14, round((w + 0.921) / 0.536))
        for k in range(nb):
            for j in range(m + k % 2):
                gauche = max(0.0, j - (k % 2) * 0.5)
                droite = min(m, j + 1.0 - (k % 2) * 0.5)
                a0 = (w + 0.94) * (gauche / m - 0.5)
                b0 = (w + 0.94) * (droite / m - 0.5)
                q = (
                    sommet
                    + normale * (0.077 + r.uniform(-0.003, 0.009))
                    + pente * (k * longueur / nb)
                )
                l = q + u * (a0 + 0.004)
                pte = q + u * (b0 - 0.004)
                v = pente * (longueur / nb + 0.047) + normale * 0.049
                o.face(
                    [l, pte, pte + v, l + v],
                    melange(tuiles, r.uniform(0.824, 1.207)),
                    TUILE,
                )
                o.face(
                    [
                        l + v,
                        pte + v,
                        pte + v - normale * 0.062,
                        l + v - normale * 0.062,
                    ],
                    melange(tuiles, 0.643),
                    TUILE,
                )
        o.bloc(bord, (w + 1.213, 0.152, 0.19), poutre, BOIS, (u, Y, n))
    o.fut(
        p - u * (0.5 * w + 0.677) + Y * faitage,
        p + u * (0.5 * w + 0.677) + Y * faitage,
        0.17,
        0.17,
        melange(tuiles, 0.69),
        TUILE,
        9,
    )
    # La cheminée garde le même arrêt de caméra que sa couronne.
    q = p + u * (w * 0.317 * (-1 if i % 2 else 1)) - n * 0.942 + Y * faitage
    o.bloc(q, (0.818, 2.433, 0.781), "957052", BLOC, (u, Y, n))
    o.bloc(q + Y * 1.169, (1.004, 0.244, 1.022), "593d34", GRÈS, (u, Y, n))
    g.corps(q + Y * 0.044, (0.84, 2.493, 0.79), a)
    for s in [-1, 1]:
        o.fut(
            q + Y * 1.27 + u * 0.204 * s,
            q + Y * 1.55 + u * 0.204 * s,
            0.155,
            0.184,
            tuiles,
            TUILE,
            8,
        )


def _campagne(g):
    r = Random(344203)
    for k, i in (("marome", 267), ("mine", 0), ("relais", 0)):
        v = g.carte.sillons[k]
        for (x, z, _), (a, b, _) in zip(v[i:], v[i + 1 :]):
            u, _, n = rotation(atan2(b - z, a - x))
            centre = X * x + Z * z
            for j in range(47):
                s = 1 if j % 2 else -1
                q = (
                    centre
                    + u * r.uniform(-1.0, 6.1)
                    + s
                    * n
                    * (
                        2.45
                        + r.random() ** 1.41
                        * (15.64 + 9.26 * cos(0.038 * x - 0.074 * z + s))
                    )
                )
                if (
                    hypot(q.x - 2121, q.z - 2121) < 99.0
                    or g.carte.mesure(q.x, q.z, g.carte.v) < 2.57
                ):
                    continue
                if k == "mine":
                    nom = r.choice(
                        [
                            "GresEclats0",
                            "GresEclats1",
                            "HerbesFolles",
                            "Herbes5",
                            "Herbes6",
                            "Herbes2",
                        ]
                    )
                elif sin(0.019 * q.x + 0.048 * q.z) + cos(0.41 * q.z) > 0.624:
                    nom = r.choice(
                        ["Chaume0", "HerbesLupin0", "HerbesLupin1", "HerbesFolles"]
                    )
                else:
                    nom = "Herbes" + str(j % 7)
                g.poser(
                    nom,
                    g.sol(q.x, q.z, -0.022),
                    r.random() * tau,
                    r.uniform(0.36, 1.187),
                )
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        it = csv.reader(f)
        next(it)
        for t in it:
            x, z, d, s = map(float, t)
            x, z = local(x, z)
            if z <= 1004 or x < 1019 or not contient(x, z):
                continue
            if (
                hypot(x - 2121, z - 2121) < 119
                or g.carte.mesure(x, z, g.carte.v) < 6.13
            ):
                continue
            if x > 2300 and abs(z - 2395) < 93:
                continue
            if (s * 5.61) % 1 > 0.43 + 0.241 * sin(0.069 * x + 0.028 * z):
                continue
            p = g.sol(x, z, -0.11)
            e = min(1.37, max(0.66, d * 0.267))
            g.poser(
                "Bosquet" + str(int(s * 29) % 5),
                p,
                s * 0.179,
                (e, e * (0.788 + 0.15 * sin(s)), e),
            )
            g.appuis.fut(p - Y * 0.4, p + Y * 2.7, 0.299 * e, 0.248 * e, "ffffff", n=7)


def _mine(g):
    r = Random(425127)
    o = g.lot("MaromeFilon", "Marome")
    # Bord vif du filon au nord de la piste. Chaque dalle a une face
    # de coupe un peu différente, les veinules se prolongent sur la suivante.
    for i in range(-10, 11):
        x = 2540 + 3.777 * i
        z = 2411.0 - 0.031 * i**2 + 0.631 * sin(i * 0.88)
        p = g.sol(x, z)
        h = 6.9 + 3.04 * cos(i * 0.46) + 1.62 * sin(i * 0.97) + r.uniform(-0.524, 0.914)
        avant = []
        a = 0.31 * cos(i * 0.235)
        u, _, n = rotation(a)
        for k, (y, c, ton) in enumerate(
            [
                (-2.51, 0.236, "6b4a39"),
                (0.0, 0.159, "9a6748"),
                (0.616, 0.207, "b18053"),
                (0.89, 0.016, "654738"),
                (1.301, -0.137, "74614d"),
                (1.52, -0.168, "425150"),
                (1.818, -0.086, "707c75"),
                (1.95, -0.043, "a1aca2"),
                (2.054, -0.031, "40514e"),
                (2.636, -0.14, "735544"),
                (3.0, -0.17, "925c3e"),
                (h * 0.21 + 2.42, -0.49, "b87c53"),
                (h * 0.55 + 1.79, -0.67, "9e6843"),
                (h * 0.8 + 1.09, -0.94, "d59663"),
                (h + 1.0, -1.6, "c39d64"),
            ]
        ):
            y = y if k < 11 else max(3.0 + (k - 10) * 0.36, y)
            ligne = []
            for j, (du, dv) in enumerate(
                [
                    (-2.51, -0.6),
                    (-1.834, 0.067),
                    (-0.389, 0.22),
                    (1.717, 0.047),
                    (2.39, -0.56),
                    (2.443, -5.11),
                    (0.3, -6.37),
                    (-2.337, -5.34),
                ]
            ):
                v = u * (du + r.uniform(-0.103, 0.103)) + n * (
                    dv + c + r.uniform(-0.062, 0.062)
                )
                q = (
                    p
                    + v
                    + Y
                    * (
                        y
                        + 0.107 * du
                        + 0.209 * sin(0.367 * (x + du))
                        + 0.349 * sin(i * 0.52)
                    )
                )
                ligne.append(q)
            if avant:
                for j in range(len(ligne)):
                    pts = [avant[j - 1], ligne[j - 1], ligne[j], avant[j]]
                    o.face(pts, melange(ton, r.uniform(0.831, 1.123)), ROC)
                    g.appuis.face(pts)
            avant = ligne
        o.face(avant, "9e9957", ROC)
        g.appuis.face(avant)
        for j in range(25):
            q = p + u * r.uniform(-1.971, 1.979) + n * r.uniform(0.525, 3.719)
            pied = g.sol(q.x, q.z)
            e = r.uniform(0.049, 0.286)
            o.boule(
                pied + Y * 0.016,
                (e, 0.758 * e, 0.842 * e),
                r.choice(["616664", "856348", "997145", "695441"]),
                ROC,
                6,
                3,
                0.238,
            )
    # Trois étais indiquent le front de taille encore ouvert sur le ciel.
    for x in [2535.92, 2543.62, 2550.51]:
        p = g.sol(x, 2413.2)
        fin = p + Y * 3.93 - Z * 1.73
        o.poutre(p - Y * 0.35, fin, 0.231, "704632", BOIS)
        g.appuis.poutre(p - Y * 0.35, fin, 0.224, "ffffff")
        for t in [0.076, 0.183, 0.856]:
            q = p.lerp(fin, t)
            o.fut(q, q + (fin - p) * 0.023, 0.197, 0.191, "45464a", FER, 8)
        o.poutre(fin - X * 1.976, fin + X * 1.962, 0.256, "734332", BOIS)


def installer(g):
    maisons = [v for v in g.carte.marome if v[0] == "marome-maison"]
    assert len(maisons) == 22
    for i, t in enumerate(maisons):
        _maison(g, i, t)
    for i, (k, x, z, w, _, _) in enumerate(g.carte.marome):
        if k != "arbre":
            continue
        p = g.sol(x, z, -0.07)
        e = w * 0.167
        g.poser("Bosquet" + str(i % 5), p, 0.387 * i, (e, e * 0.921, e))
        g.appuis.fut(p - Y * 0.39, p + Y * 2.1, e * 0.296, e * 0.242, "ffffff", n=7)
    forge_marome.installer(g)
    marome_halle.installer(g)
    _campagne(g)
    _mine(g)
