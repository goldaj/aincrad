"""Bois de chauffe et débit. Les deux prototypes de bûche servent aussi au billot."""

from math import cos, sin, tau, pi
from random import Random

from maillage import X, Y, Z, Lot, BLOC, BOIS, GRAVURE, FER, LAITON, TRONC, melange
from maisons import FONTE, CHENE, NOYER, OR


def buches(mat):
    for nom, n, retrait in [("Rondin", 15, 0.0), ("BoisFendu", 13, 0.49)]:
        rng = Random(nom)
        m = Lot("Modele_" + nom, groupe="Venelles")
        # Unité de base en mètres, coupe avant tournée vers +Z.
        pts = []
        for i in range(n):
            angle = tau * (i + rng.uniform(-0.135, 0.135)) / n
            p = X * cos(angle) + Y * sin(angle)
            if retrait and p.y > 0.366:
                p.y = 0.264 + rng.uniform(-0.037, 0.023)
            pts.append(0.099 * p * rng.uniform(0.917, 1.053))
        couches = []
        for h in range(3):
            layers = []
            for j, a in enumerate(pts):
                k = rng.uniform(0.967, 1.015)
                s = (-0.395, 0, 0.395)[h] + rng.uniform(-0.007, 0.008)
                layers.append(a * k + Z * s + (0.006 if h == 1 else 0) * X)
            couches.append(layers)
        for i in range(n):
            j = (i + 1) % n
            ton = rng.choice(["9a816d", "837667", "a27e5c", "b49677", "92745e"])
            ecorce = not retrait or min(pts[i].y, pts[j].y) < 0.022
            for k in (0, 1):
                u, w = couches[k : k + 2]
                m.face(
                    [u[i], u[j], w[j], w[i]],
                    ton if ecorce else "ebb777",
                    TRONC if ecorce else GRAVURE,
                    [
                        (i * 0.019, 0.24 * k),
                        ((i + 1) * 0.019, 0.24 * k),
                        ((i + 1) * 0.019, 0.24 * (k + 1)),
                        (i * 0.019, 0.24 * (k + 1)),
                    ],
                    vent=6.0 if ecorce else 0.0,
                )
        for signe, face in ((1, couches[2]), (-1, couches[0])):
            o = Y * (-0.019 if retrait else 0.009) - 0.011 * X + Z * 0.398 * signe
            premier = face
            # Cambium puis cernes inégaux et une fente qui ne traverse pas le cœur.
            for f, ton in [
                (0.917, "653f31"),
                (0.844, "ffcd8b"),
                (0.752, "edb872"),
                (0.704, "c18752"),
                (0.478, "eeb379"),
                (0.401, "d79554"),
                (0.349, "f3bb79"),
                (0.131, "dfa16a"),
            ]:
                suivant = [o + (q - o) * f for q in face]
                for i in range(n):
                    j = (i + 1) % n
                    po = [premier[i], premier[j], suivant[j], suivant[i]]
                    m.face(po[::signe], melange(ton, rng.uniform(0.93, 1.055)), GRAVURE)
                premier = suivant
            m.face(premier[::signe], "a76b43", BOIS)
            for i in (0, n - 4):
                a = face[i] - o
                b = a.cross(Z).normalized()
                f = Z * signe * 0.0017 + o
                m.face(
                    [f + a * 0.9, f + a * 0.99 + b * 0.005, f + a * 0.61 + b * 0.004, f + a * 0.28],
                    "4d342c",
                    BOIS,
                )
        m.finir(mat)


def rondin(etal, base, n, u, rayon, longueur, angle, ton, fendu=False):
    a = cos(angle) * u + sin(angle) * n.cross(u)
    v = n.cross(a)
    etal.lot("BoisFendu" if fendu else "Rondin", "bucher").poser(
        base, a * (rayon * 10), v * (rayon * 10), n * (longueur / 0.79), ton
    )


def fendre(rue, p, n, u):
    m = rue.m
    rng = rue.rng
    rondin(rue.etal, p + 0.264 * Y, Y, u, 0.286, 0.601, 0.412, "c7ae93")
    m.obstacle(p + 0.269 * Y, (0.28, 0.558), etiquette="Billot")
    # Hache de coupe, manche en frêne patiné, lame sur le fil et virole derrière l’œil.
    o = p + Y * 0.647 - 0.083 * u
    a = (u + 0.534 * Y).normalized()
    b = n.cross(a)
    assert b.y > 0
    manche = [
        o + a * x + b * y
        for x, y in [
            (-0.066, 0.0),
            (0.081, 0),
            (0.26, -0.006),
            (0.473, -0.031),
            (0.649, -0.033),
            (0.73, -0.023),
            (0.766, -0.004),
        ]
    ]
    m.courbe(manche, [0.029, 0.025, 0.024, 0.021, 0.022, 0.028, 0.032], "ca874d", GRAVURE, 11)
    for x in [0.081, 0.107, 0.166, 0.437, 0.676, 0.704]:
        m.fut(
            o + a * x - b * max(0, min(0.031, (x - 0.18) * 0.1)),
            o + a * (x + 0.021) - b * max(0, min(0.031, (x - 0.18) * 0.1)),
            0.03,
            0.03,
            FONTE if x < 0.11 else "73402e",
            FER if x < 0.11 else BOIS,
            12,
        )
    m.taille_douce(o, (0.176, 0.074, 0.102), "555362", FER, (a, b, n), 0, 0.017)
    for x in (-0.046, 0.003):
        m.fut(
            o + a * x + b * 0.007 - 0.059 * n,
            o + a * x + b * 0.007 + 0.057 * n,
            0.011,
            0.011,
            OR,
            LAITON,
            8,
        )

    def face(k, j, s):
        x = j / 9
        return (
            o
            + a * ((x - 0.5) * [0.121, 0.194, 0.236][k] - 0.028 * k)
            + b * [-0.015, -0.089, -0.119 + ((x - 0.54) ** 2) * 0.054][k]
            + n * (s * [0.034, 0.012, 0.002][k])
        )

    for s in (-1, 1):
        for k in range(2):
            for j in range(9):
                m.face(
                    [face(k, j, s), face(k + 1, j, s), face(k + 1, j + 1, s), face(k, j + 1, s)][::s],
                    "68646a" if k == 0 else "ced1cc",
                    FER,
                )
            j = 9 if s > 0 else 0
            m.face(
                [face(k, j, -1), face(k, j, 1), face(k + 1, j, 1), face(k + 1, j, -1)][::s], "484d53", FER
            )
    # Éclats au sol, les faces montent légèrement hors de la terre.
    for _ in range(47):
        theta = rng.random() * tau
        x = cos(theta) * u + sin(theta) * n
        z = x.cross(Y)
        haut = rng.random() < 0.25
        d = rng.uniform(0.111, 0.244) if haut else rng.uniform(0.357, 0.868)
        q = p + d * x + Y * (0.601 if haut else 0.021)
        m.taille_douce(
            q,
            (rng.uniform(0.042, 0.128), rng.uniform(0.008, 0.025), rng.uniform(0.011, 0.038)),
            rng.choice(["fcc779", "bd8754", "e5b181", "c89460"]),
            BOIS,
            (x, Y, z),
            0,
            0.0036,
        )
    for i in range(3):
        q = p - 0.24 * n - (0.669 + 0.054 * i) * u + Y * (0.094 + 0.062 * i)
        a = (n + u * (0.24 - i * 0.26)).normalized()
        rondin(
            rue.etal, q, a, Y.cross(a), rng.uniform(0.076, 0.097), 0.579, rng.random() * pi, "f2d4b8", True
        )


def reserve(rue, f, x, demi, prof, hauteur, abri=True, billot=False):
    m = rue.m
    rng = rue.rng
    n = f * Z
    u = f * X
    p = n * rue.b + x * X
    if abri:
        rue.rang(p + Y * hauteur, p + n * prof + Y * (hauteur - 0.663), 2 * demi + 0.667, u)
        for s in (-1, 1):
            o = p + u * s * demi + n * (prof - 0.301)
            m.taille_douce(
                o + Y * ((hauteur - 0.627) * 0.5), (0.166, hauteur - 0.527, 0.167), NOYER, GRAVURE
            )
            m.taille_douce(o + Y * 0.156, (0.272, 0.423, 0.271), "b8a29a", BLOC, coupe=0.037)
            m.poutre(o + (hauteur - 0.81) * Y, o + (hauteur - 0.165) * Y - n * (prof - 0.322), 0.143, NOYER)
            m.poutre(o + (hauteur - 1.42) * Y, o + (hauteur - 0.803) * Y - u * 0.612 * s, 0.119, CHENE)
            m.poutre(o + (hauteur - 1.42) * Y, o + (hauteur - 0.562) * Y - n * 0.692, 0.111, CHENE)
            m.obstacle(o + 1.01 * Y, (0.217, 2.1, 0.194), etiquette="Montant")
        q = p + n * (prof - 0.301) + Y * (hauteur - 0.791)
        m.poutre(q - u * (demi + 0.273), q + u * (demi + 0.273), 0.174, CHENE, GRAVURE)
    else:
        for s in (-1, 1):
            for z in (0.52, 1.21):
                q = p + u * s * demi + z * n
                m.taille_douce(q + 0.826 * Y, (0.111, 1.763, 0.111), NOYER, GRAVURE)
    # Cales, bûches irrégulières et couches de bois fendu. Un seul obstacle pour le tas.
    for z in (0.6, 1.194):
        o = p + n * z + Y * 0.091
        m.poutre(o - demi * u, o + demi * u, 0.148, CHENE)
    colonnes = max(3, int((demi - 0.108) * 2 / 0.189))
    pas = 2 * (demi - 0.1) / colonnes
    lignes = min(10, int((hauteur - 1.196) / 0.164))
    for k in range(lignes):
        for i in range(colonnes - k % 2):
            r = pas * 0.532 * rng.uniform(0.925, 1.047)
            dx = (i + 0.5 + 0.5 * (k % 2)) * pas - demi + 0.1
            if k > lignes - 3 and abs(dx + demi * 0.433) < (0.313 + k - lignes + 2) * 0.532:
                continue
            q = (
                p
                + dx * u
                + n * rng.uniform(0.88, 1.039)
                + Y * (0.255 + 0.839 * pas * k + rng.uniform(-0.008, 0.008))
            )
            bout = k == lignes - 1 or (k == lignes - 2 and rng.random() < 0.38)
            rondin(
                rue.etal,
                q,
                n,
                u,
                r,
                rng.uniform(0.758, 0.936),
                rng.uniform(-0.4, 0.4) if bout else rng.random() * tau,
                rng.choice(["e1ba95", "fff6d8", "d7b99f", "efd8c2", "d2b7a7"]),
                bout,
            )
    m.obstacle(p + n * 0.874 + Y * 0.826, (2 * demi, 1.65, 1.19), etiquette="Bûcher")
    if billot:
        fendre(rue, p + n * (prof + 0.458) + 0.831 * u, n, u)
