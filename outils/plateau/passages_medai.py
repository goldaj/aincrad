"""Ruines de Medai · galeries de l'eau, voûtes rompues et tapis de végétation."""

from math import atan2, cos, sin, tau, pi
from random import Random

from ensembles_blender import anneau, limbe, radial
from maillage import (
    X,
    Y,
    Z,
    V,
    GRÈS,
    FER,
    CUIVRE,
    ÉMAIL,
    ARDOISE,
    LAITON,
    ROC,
    MOUSSE,
    LIMBE,
    PETALE,
    rotation,
    melange,
)

from passages_bronzes import pan_cisele

PIERRE = "94aea4"
VERT = "36817a"
OR = "bc945b"


def palmette(o, q, u, n, large, ton):
    """Petit éventail en relief dont les nervures se poursuivent vers la clef."""
    for j in range(7):
        a = (j - 3) * 0.396
        d = u * sin(a) + Y * cos(a)
        v = u * cos(a) - Y * sin(a)
        p = q + d * large * 0.421
        t = q + d * large * (1.0 - abs(j - 3) * 0.073)
        for k in (-1, 1):
            pan_cisele(o, [q, p + v * k * large * 0.119, t], p + n*0.044, n,
                        ton if k > 0 else melange(ton, 0.62), ÉMAIL)
        o.poutre(q + n * 0.029, t + n * 0.009, 0.019, "d7b572", CUIVRE)
    o.fut(q, q + n * 0.062, 0.098, 0.07, "bf9c55", LAITON, 8)


def rinceau(o, r, k):
    """Racines en travers des assises, liserons et grappes en suspension."""
    for i in range(4):
        tige = []
        a = r.uniform(-0.75, 0.75)
        h = r.uniform(0.87, 2.4)
        for j in range(11):
            f = j / 10.0
            d = sin(f * 6.28 + i) * 0.232
            p = (
                X * (a * 0.59 + f * a * 0.74 + d)
                + Y * (0.25 - h * f)
                + Z * (0.045 + 0.08 * sin(i + j * 0.51))
            )
            tige.append(p)
            if j < 2:
                continue
            u = X * (0.13 if j % 2 else -0.13) + Z * 0.131 - Y * 0.156
            v = Y.cross(u).normalized() * 0.071
            teinte = r.choice(
                ("486e36", "6c993d", "3c7b55", "9bac4a") if k == 0 else ("3d7661", "61884f", "568d69")
            )
            limbe(
                o,
                [p, p + u * 0.396 - v, p + u * 0.8 - v * 0.64, p + u, p + u * 0.48 + v * 1.1],
                teinte,
                coeur=p + u * 0.51 + Z * 0.038,
                tons=["395637", teinte, teinte, "b2c178", teinte],
            )
        o.courbe(tige, [0.058 * (1.0 - j / 11.0) for j in range(11)], "745e40", ROC, 5)
        if i % 2 == k:
            depart = tige[5] + Z * 0.047
            o.courbe([tige[5], depart, depart - Y * 0.62], [0.014, 0.012, 0.006], "8c9e58", LIMBE, 4)
            for j in range(15):
                f = j / 15.0
                d = radial(j * 2.39)
                p = depart - Y * (0.06 + j * 0.038) + d * (1.0 - f) * 0.077
                a = p + d * 0.067 - Y * 0.079
                c = "ceb5ff" if k == 0 else "ffb95d"
                b = "6f5bad" if k == 0 else "bb4934"
                limbe(
                    o,
                    [p, p + X * 0.069 - Y * 0.047, a, p - X * 0.041 + Z * 0.058],
                    c,
                    PETALE,
                    tons=[b, c, "f7edd1", c],
                )


def racine(o, r):
    """Contrefort végétal adossé au mur, ramifié vers la terre."""
    for i in range(5):
        d = (i - 2) * 0.61
        p = X * d * 0.048 + Z * 0.098
        points = [
            p - Z * 0.299 + Y * 4.29,
            p + Y * 3.26 + Z * 0.062,
            p + X * d * 0.32 + Y * 2.48 + Z * 0.13,
            p + X * (d * 0.61 - 0.279) + Y * 1.54,
            p + X * d * 0.732 + Y * 0.666 + Z * 0.21,
            p + X * d + Y * 0.161 + Z * 0.37,
            p + X * (d + 0.132) + Y * 0.073 + Z * 0.725,
            p + X * (d * 0.763) + Z * 1.167 - Y * 0.11,
        ]
        o.courbe(
            points,
            [0.239, 0.19, 0.156, 0.118, 0.098, 0.083, 0.05, 0.016],
            "74593b" if i % 2 else "705039",
            ROC,
            8,
            lisser=True,
        )
        for j in range(2, 7):
            a = points[j] + Z * 0.068
            d1 = X * r.uniform(-0.254, 0.224) - Y * 0.33
            o.courbe(
                [a, a + d1 * 0.6 + Z * 0.071, a + d1 * 1.41 - Z * 0.16],
                [0.029, 0.018, 0.006],
                "87694c",
                ROC,
                5,
            )
            if j % 2:
                for k in range(4):
                    v = radial(k * 1.63) * 0.224 + Y * r.uniform(-0.16, 0.22)
                    z = Y.cross(v).normalized() * 0.097
                    limbe(o, [a, a + v * 0.49 - z, a + v, a + v * 0.49 + z], "779b44", LIMBE)


def moulure(o, r, k):
    """Frise à palmettes. Certains claveaux manquent, d'autres ont basculé."""
    o.taille_douce(Y * -0.016, (2.842, 0.618, 0.205), "495952", ARDOISE, k=0, coupe=0.048)
    for i in range(11):
        q = X * (i - 5) * 0.255
        if k and i in (0, 5, 6, 9):
            continue
        for s in (-1, 1):
            t = q + Y * (0.278 * s) + Z * 0.097
            o.taille_douce(
                t, (0.246, 0.092, 0.218), melange(PIERRE, r.uniform(0.81, 1.08)), GRÈS, k=0, coupe=0.025
            )
        o.bloc(q + Z * 0.096, (0.249, 0.41, 0.068), r.choice(("487e72", "3b685f", "325d56", "5a8b7b")), ÉMAIL)
        p = q + Z * 0.143
        d = X * 0.115
        v = Y * 0.187
        o.face([p + d, p + v, p - d, p - v], OR, LAITON)
        o.face(
            [
                p + d * 0.66 + Z * 0.005,
                p + v * 0.69 + Z * 0.005,
                p - d * 0.66 + Z * 0.005,
                p - v * 0.69 + Z * 0.005,
            ],
            "97c1a6",
            ÉMAIL,
        )
    if k == 0:
        q = Z * 0.26 - Y * 0.162
        o.fut(q - Z * 0.144, q, 0.473, 0.394, PIERRE, GRÈS, 12)
        palmette(o, q - Y * 0.172 + Z * 0.011, X, Z, 0.479, VERT)


def eboulis(o, r, k):
    """Parement effondré, claveau en biais et tessons de terre cuite."""
    for i in range(12):
        q = radial(i * 2.4) * r.uniform(0.12, 0.76)
        t = r.uniform(0.214, 0.617) if i < 4 else r.uniform(0.065, 0.204)
        h = t * r.uniform(0.54, 1.08)
        a, b, d = rotation(i * 1.73 + 0.113)
        angle = r.uniform(-0.49, 0.51)
        axes = (a, b * cos(angle) + d * sin(angle), d * cos(angle) - b * sin(angle))
        o.taille_douce(
            q + Y * (h * 0.318),
            (t * 1.38, h, t),
            r.choice(("769389", "7b8986", "93a298", "968876")),
            GRÈS,
            axes,
            k=0,
            coupe=0.051,
        )
    for i in range(3):
        q = radial(i * 2.1) * 0.41
        o.boule(q, (0.398, 0.227, 0.259), "687d3b", MOUSSE, 6, 3)
    if k:
        # Bloc d'angle fendu avec sa rainure d'écoulement.
        u, v, w = rotation(0.47)
        for i in range(3):
            t = -Z * 0.32 + X * 0.08 + Y * (0.161 + i * 0.293) + u * (0.11 * i)
            o.taille_douce(
                t, (0.894, 0.318, 0.57), PIERRE if i % 2 else "577c70", GRÈS, (u, v, w), k=0, coupe=0.046
            )
            o.poutre(t - u * 0.374 + w * 0.273, t + u * 0.389 + w * 0.273, 0.045, VERT, ÉMAIL)
    else:
        for i in range(7):
            q = radial(i * 2.47) * 0.877
            a = r.uniform(0.093, 0.178)
            for j in range(2):
                u = radial(i) * a
                v = u.cross(Y)
                o.face(
                    [q - Y * 0.03, q + u + Y * 0.041, q + u + v + Y * 0.077, q + v + Y * 0.015],
                    "b46744",
                    GRÈS,
                )
                q += v


def prise(o):
    """Chute d'eau sculptée dans le fronton d'une ancienne prise devenue sèche."""
    o.taille_douce(Y * 1.66, (2.51, 3.54, 0.34), "58736f", GRÈS, k=2, coupe=0.304)
    o.taille_douce(Y * 1.83 + Z * 0.181, (2.089, 3.128, 0.104), "2f514e", ÉMAIL, k=2, coupe=0.244)
    centre = Y * 2.27 + Z * 0.282
    for rayon, ep, teinte in ((0.965, 0.11, PIERRE), (0.829, 0.046, OR), (0.533, 0.019, "8eccc4")):
        anneau(o, centre, X, Y, rayon, ep, teinte, GRÈS if ep > 0.1 else CUIVRE, 24)
    palmette(o, centre - Y * 0.207 + Z * 0.044, X, Z, 0.794, "7fc0b6")
    q = centre - Y * 0.439
    o.fut(q, q + Z * 0.505, 0.249, 0.197, OR, CUIVRE, 10)
    o.fut(q + Z * 0.489, q + Z * 0.525, 0.231, 0.22, VERT, CUIVRE, 10)
    o.fut(q + Z * 0.521, q + Z * 0.529, 0.172, 0.181, "1d2525", FER, 10)
    for j in range(14):
        a = j * pi / 14
        u = radial(a)
        t = Y * 0.719 + u * 1.076
        o.taille_douce(t, (0.289, 0.321, 0.368), PIERRE, GRÈS, rotation(a + pi / 2), k=0, coupe=0.046)
        o.fut(t - Y * 0.714, t - Y * 0.135, 0.157, 0.129, "6c877b", GRÈS, 6)
    o.fut(Y * 0.24, Y * 0.628, 1.076, 0.956, "4d6559", ROC, 16)


def modeles(modele):
    r = Random(6619)
    for i in range(2):
        rinceau(modele(f"Rinceau{i}"), r, i)
        eboulis(modele(f"Eboulis{i}"), r, i)
        moulure(modele(f"Frise{i}"), r, i)
    racine(modele("Racine"), r)
    prise(modele("VasqueSeche"))


def travée(g, q, d, n, yaw, j, r):
    """Le mur est celui du plan découpé, y compris dans les galeries latérales."""
    choix = int(q.x * 0.47 + q.z * 0.38 + j * 1.6) % 11
    if choix in (0, 7) and g.libre(q.x + n.x, q.z + n.z, 1.53):
        g.poser("VasqueSeche", q, yaw)
        g.obstacle(q + n * 0.379, 0.82, 0.863)
        g.poser("Rinceau1", q + Y * 3.489 + d * 0.911 + n * 0.41, yaw, 0.972)
        for k in (-1, 1):
            t = q + d * k * 0.917 + n * 0.827
            g.poser("Fleurs0", t, yaw, 0.917)
            g.poser("Mousse0", t, yaw, 1.117)
        g.eclairer(q + Y * 2.39 + n * 1.16, "82ece5", 4.8, 0.851)
        return
    if choix in (1, 3, 6, 9):
        g.poser("Racine", q + n * 0.135, yaw, 1.17)
        g.poser("Rinceau0", q + Y * 4.167 + n * 0.277, yaw, 1.127)
    else:
        g.poser("Niche0", q + Y * 0.441, yaw, (1.243, 1.301, 1.0))
        g.poser("Rinceau" + str(choix % 2), q + Y * 4.677 + n * 0.38 + d * 0.853, yaw, 1.287)
    if choix % 3:
        g.poser("Frise" + str(choix % 2), q + Y * 4.997 + n * 0.043, yaw, (1.527, 0.94, 1.23))
    g.poser("Eboulis" + str(int(choix == 4)), q + n * 0.718 + d * 0.789, yaw, r.uniform(0.748, 1.168))
    g.poser("Fronde0", q + n * 0.774 - d * 1.31, yaw, 1.528)
    g.poser("Mousse" + str(choix % 2), q + n * 0.966 - d * 0.05, j, 1.811)
    if choix % 2:
        g.poser("Fleurs1", q + n * 1.14 - d * 0.774, j, 1.491)


def nervures(g):
    r = Random(8924)
    o = g.lot("Dentelles")
    for x, debut, fin, y1, y2, _, largeur in g.p.volees:
        a, b = V((x, y1, debut)), V((x, y2, fin))
        for s in (-1, 1):
            paroi = X * s * (largeur * 0.5 - 0.066)
            n = -X * s
            # Gouttière bleue parallèle à la pente sous un parapet de calcaire.
            for hauteur, ep, ton, mat in (
                (0.346, 0.111, "b8b68d", GRÈS),
                (0.447, 0.088, "38685e", ÉMAIL),
                (0.54, 0.096, "8b9784", GRÈS),
                (1.098, 0.089, "759687", GRÈS),
                (1.176, 0.059, "c29861", CUIVRE),
                (4.726, 0.261, "527071", GRÈS),
                (4.901, 0.114, "9b9274", GRÈS),
            ):
                t = paroi + Y * hauteur
                o.poutre(a + t, b + t, ep, ton, mat, ep + 0.136)
            for i in range(1, 9):
                q = a.lerp(b, (i - 0.411) / 9.0) + paroi
                if i % 2 == 1:
                    g.poser(
                        "Rinceau" + str(int(i % 3 != 1)),
                        q + Y * 4.886 + n * 0.14,
                        s * pi * 0.5,
                        r.uniform(0.57, 1.173),
                    )
                if i in (2, 6, 8):
                    g.poser("Mousse0", q + n * 0.319 + Y * 0.071, s * pi * 0.5, 0.786)
                    g.poser("Fleurs0", q + n * 0.591 + Y * 0.116, i, 0.819)
                if i % 2 and debut - fin > 16:
                    o.taille_douce(q + Y * 2.68, (0.371, 5.67, 0.497), "74847b", GRÈS, k=1, coupe=0.07)
                    for h in (0.56, 1.084, 4.633):
                        o.taille_douce(q + Y * h, (0.452, 0.164, 0.571), "c1a977", GRÈS, k=1, coupe=0.061)
            fond = paroi + n * 0.071 + Y * 0.815
            o.poutre(a + fond, b + fond, 0.468, "557e77", GRÈS, 0.112)
            for h in (0.617, 1.016):
                u = paroi + n * 0.151 + Y * h
                o.poutre(a + u, b + u, 0.025, "d7b379", LAITON, 0.034)
            for j in range(1, 22):
                q = a.lerp(b, j / 22) + paroi + n * 0.164 + Y * 0.818
                p = Z * 0.22
                v = Y * 0.164
                o.face([q + p, q - v, q - p, q + v], VERT, ÉMAIL)
                t = q + n * 0.011
                o.face([t + p * 0.606, t - v * 0.61, t - p * 0.606, t + v * 0.61], OR, CUIVRE)
        for k in range(2 if debut - fin < 15 else 3):
            t = a.lerp(b, (k + 0.5) / (2 if debut - fin < 15 else 3))
            o.taille_douce(t + Y * 5.863, (6.31, 0.41, 0.437), "769695", GRÈS, k=0, coupe=0.086)
            for s in (-1, 1):
                u = t + X * s * 3.14
                o.taille_douce(u + Y * 4.344, (0.521, 0.396, 0.514), "7f9986", GRÈS, coupe=0.056)
                o.taille_douce(u + Y * 4.17, (0.579, 0.102, 0.573), "bdba92", GRÈS, coupe=0.022)
                o.poutre(u + Y * 4.32, t + X * s * 1.951 + Y * 5.92, 0.309, "90a99c", GRÈS, 0.426)
                o.poutre(u + Y * 4.16, t + X * s * 1.836 + Y * 5.77, 0.07, OR, CUIVRE, 0.433)
    # Les ruines changent d'état autour des anciennes prises d'eau.
    for i, (x, z, w, d, typ) in enumerate(g.p.pieces):
        p = g.point(x, z)
        if typ == "pile" and w > d:
            canal(g, x, z, w, d, o, r)
            continue
        v = g.p.plafond(x, z)
        for j in range(8):
            a = tau * j / 8
            y = p + Y * (v - 0.181) + radial(a) * min(w, d) * 0.207
            if (i + j) % 3 and j % 2 == 0:
                g.poser("Rinceau" + str(i % 2), y - Y * 0.19, a + pi * 0.5, r.uniform(1.171, 1.99))
            if i % 2 == 0:
                # Claveaux suspendus au puits de jour.
                o.taille_douce(
                    y - Y * 0.176,
                    (min(w, d) * 0.155, 0.592, 0.571),
                    "839585",
                    GRÈS,
                    rotation(a + pi * 0.5),
                    0,
                    0.072,
                )
        for j, (sx, sz) in enumerate(((-1, -1), (-1, 1), (1, 1), (1, -1))):
            a = g.point(x + sx * w * 0.386, z + sz * d * 0.379)
            if not g.libre(a.x, a.z, 1.73):
                continue
            t = atan2(sx, -sz)
            g.poser("Eboulis" + str((j + i) % 2), a, t, r.uniform(1.29, 1.95))
            g.poser("Mousse" + str((i + j) % 2), a - Z * 0.83 * sz, t, 1.99)
            g.poser("Fleurs" + str(j % 2), a - X * sx * 0.42 - Z * sz * 0.88, t, r.uniform(1.06, 1.68))
            if (i + j) % 3 == 0:
                # Demi-tambour renversé, taillé dans un grès plus clair.
                axe = radial(t) * 0.518
                u = a + Y * 0.577
                o.fut(u - axe, u + axe, 0.613, 0.564, "7e9986", GRÈS, 12, nuance=0.14)
                o.fut(u + axe, u + axe * 1.369, 0.646, 0.704, "b8b696", GRÈS, 12)
                o.fut(u + axe * 1.377, u + axe * 1.391, 0.398, 0.423, VERT, ÉMAIL, 12)
                palmette(o, u + axe * 1.4 - Y * 0.147, radial(t + pi * 0.5), axe.normalized(), 0.471, OR)
                g.obstacle(g.point(u.x, u.z), 0.705, 1.033)
    for k, t in enumerate(g.info["motifs"]["FutBrise"]):
        q = V(t[:3])
        for j in range(12):
            u = radial(j * pi / 6)
            a = q + u * 0.556
            v = Y.cross(u)
            haut = 1.617 + u.z * 0.469 + r.uniform(-0.082, 0.182)
            o.fut(a + Y * 0.876, a + Y * haut, 0.064, 0.043, "708b82", GRÈS, n=6)
            b = a + Y * 1.014 + u * 0.055
            o.face([b + v * 0.083, b + Y * 0.108, b - v * 0.083, b - Y * 0.113], "d1b473", CUIVRE)
            o.face(
                [
                    b + v * 0.042 + u * 0.009,
                    b + Y * 0.066 + u * 0.009,
                    b - v * 0.042 + u * 0.009,
                    b - Y * 0.068 + u * 0.009,
                ],
                "397166",
                ÉMAIL,
            )
        o.fut(q + Y * 0.837, q + Y * 0.899, 0.64, 0.656, "b19867", CUIVRE, 12)
        o.fut(q + Y * 1.109, q + Y * 1.163, 0.633, 0.617, "607b71", GRÈS, 12)
        g.poser("Rinceau1", q + X * 0.396 - Z * 0.361 + Y * 1.679, pi * 0.783, 0.794)
        g.poser("Fleurs1", q - Z * 0.741 + Y * 0.431, 1.732, 0.83)
        # Une lèvre de fracture irrégulière rejoint les pans du fût.
        for j in range(9):
            u = radial(j * 2.4) * r.uniform(0.13, 0.402)
            p = q + u + Y * (1.799 + u.z * 0.838)
            o.boule(
                p,
                (0.237, r.uniform(0.143, 0.334), 0.188),
                r.choice(("6f857b", "b3bb9b", "9b9b81")),
                ROC,
                6,
                4,
            )
        g.poser("Rinceau" + str(k % 2), q + Z * 0.13 + Y * 2.181, (k % 3 - 1) * 0.84, 0.687)
        g.poser("Mousse0", q + Y * 1.835 + Z * 0.137, 1.122, 0.886)
        for j in range(3):
            d = radial(j * 2.41 + k)
            g.poser("Eboulis" + str(int(j == 1)), q + d * 0.961, k + j, 0.69)
            g.poser("Fleurs1", q + d * 1.177, k + j, 1.11)
    for i, t in enumerate(g.info["motifs"]["Colonne0"]):
        q = V(t[:3])
        h = t[5] * 5.0
        if i % 4 != 3:
            d = radial(i * 2.414)
            g.poser("Rinceau" + str(i % 2), q + d * 0.594 + Y * h * 0.837, atan2(-d.x, d.z), 1.479)
        if i % 3 == 0:
            for j in range(2):
                k = i * 1.72 + j * 2.24
                s = 1.493
                pts = [
                    q + radial(k + f * 0.23) * (0.671 + 0.069 * cos(f)) + Y * (0.416 + f * (h - 0.93) / 10.0)
                    for f in range(11)
                ]
                o.courbe(pts, [0.131 - 0.008 * f for f in range(11)], "755638", ROC, 6)
                g.poser("Mousse0", q + radial(k) * 0.932, k, s)


def canal(g, x, z, w, d, o, r):
    """Le canal reste à sec. Lit de schiste et écoulements, pas d'eau courante."""
    m = max(3, round(w / 6.62))
    for j in range(m):
        u = x + (j - (m - 1) * 0.5) * w / m
        p = g.point(u, z)
        h = g.p.plafond(u, z)
        # Cintrage de pierre. Certains voussoirs manquent près du canal le plus ancien.
        for i in range(13):
            if w > 40 and j % 4 == 1 and i in (2, 3, 4, 10):
                continue

            def extremite(a, k):
                return p + Z * (cos(a) * (d * 0.301 + k)) + Y * (h - 3.601 + sin(a) * (2.91 + k))

            a = i * pi / 13 + 0.004
            b = (i + 1) * pi / 13 - 0.004
            aa, bb = extremite(a, 0), extremite(b, 0)
            aa1, bb1 = extremite(a, 0.484), extremite(b, 0.484)
            ton = melange(PIERRE, r.uniform(0.723, 1.17))
            for s in (-1, 1):
                t = X * s * 0.36
                o.face([aa + t, bb + t, bb1 + t, aa1 + t], ton, GRÈS)
                o.poutre(aa + t, bb + t, 0.069, OR if i % 3 == 1 else VERT, CUIVRE)
            o.face([aa - X * 0.36, aa + X * 0.36, bb + X * 0.36, bb - X * 0.36], "65837a", GRÈS)
            o.face([aa1 - X * 0.36, aa1 + X * 0.36, bb1 + X * 0.36, bb1 - X * 0.36], ton, GRÈS)
            for v, v1 in ((aa, aa1), (bb, bb1)):
                o.face([v - X * 0.36, v + X * 0.36, v1 + X * 0.36, v1 - X * 0.36], "517069", GRÈS)
        for s in (-1, 1):
            k = p + Z * d * 0.305 * s
            if j % 2 == 0 or s == -1:
                g.poser(
                    "Rinceau" + str(j % 2),
                    k - Z * 0.59 * s + Y * (h - 3.154),
                    pi * 0.5,
                    (1.51, r.uniform(1.071, 1.65), 1.15),
                )
            for a in range(3):
                q = g.point(u + (a - 1) * 0.83, z + s * (d * 0.305 - 0.929))
                g.poser("Mousse" + str((j + a) % 2), q, 0.28 * j, r.uniform(0.99, 1.51))
                if (a + j) % 3 == 1:
                    g.poser("Fleurs0", q - Z * s * 0.277, j, 1.68)
        if w > 40 and j in (2, 6):
            # Racines débordant d'un angle brisé, suspendues depuis la clé.
            g.poser("Rinceau0", p + Y * (h - 0.743) - Z * 1.532, pi * 0.5, 1.691)
    for j in range(round(w / 1.26)):
        p = g.point(x + (j + 0.53) * w / round(w / 1.26) - w * 0.5, z)
        if j % 5 == 1:
            for k in (-1, 1):
                t = p + Z * k * 0.64
                g.poser("Mousse" + str(j % 2), t, j, 0.469)
        if j % 3 != 1:
            for i in range(r.randrange(4, 9)):
                t = g.point(p.x + r.uniform(-0.581, 0.523), z + r.uniform(-0.546, 0.546), 0.033)
                k = r.uniform(0.047, 0.151)
                o.boule(
                    t,
                    (k, k * 0.563, k * 0.883),
                    r.choice(("95836d", "766856", "737566", "504c48")),
                    ROC,
                    6,
                    3,
                )
        for s in (-1, 1):
            t = p + Z * s * 0.812 + Y * 0.024
            o.taille_douce(t, (0.772, 0.082, 0.173), VERT if j % 2 else "819783", GRÈS, k=0, coupe=0.024)
            for k in (-1, 1):
                o.bloc(t + X * k * 0.312 + Y * 0.046, (0.063, 0.028, 0.157), OR, CUIVRE)
