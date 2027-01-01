"""Galeries végétales. Une palette, une espèce et une trouvaille pour chaque trouée."""

from math import sin, cos, tau, pi
from random import Random

from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    disque,
    anneau,
    melange,
    feuille,
    corolle,
    ROC,
    MOUSSE,
    BOIS,
    TRONC,
    ÉMAIL,
    LAITON,
    LAMPE,
    GRÈS,
)
from karluin_verger import brassee
from lexio_harin_plan import Y_PIERRE, TEINTES, haltes, reserve, escaliers
from lexio_harin_sentiers import (
    Motif,
    d,
    TONS,
    PIERRES,
    GERMES,
    RAMURES,
    FEUILLES,
    OR,
    BRUN,
    OS,
    VERT,
    SOMBRE,
    MOUSSE as JADE,
)

EAU = 0.55
VERTS = ("347e5f", "3b8971", "296052", "76a04c", "429163")
CLAIR = ("ede289", "b1dc89", "80baa3", "56bf8d")
TRONCS = ("624537", "594234", "665743", "605344", "574540", "534949")
FRONDAISONS = {
    12: ("539456", "72b953", "315e49", "367756", "79ad57"),
    13: ("738829", "b3c953", "528849", "738731", "48734b"),
    14: ("346860", "399274", "76b18c", "7db486", "518c68"),
    15: ("81883a", "a6b936", "498451", "c68b38", "648846"),
}


def volve(o, q, r, h, e, cyan):
    """Une volve ouverte, des lamelles sous le chapeau et un bord lumineux."""
    u = d(r.random() * tau)
    z = u.cross(Y)
    t = q + Y * h + u * h * 0.195
    o.courbe([q, q + Y * h * 0.72 - u * h * 0.146, t], [e * 0.247, e * 0.138, e * 0.199], "bdd6a4", GRÈS, 5)
    o.fut(t - Y * 0.016, t + Y * (0.069 * e), e * 0.76, e, cyan, LAMPE, 9)
    o.fut(t + Y * (0.069 * e), t + Y * 0.582 * e, e, e * 0.41, "5eb285", ÉMAIL, 9, False, 0.19)
    disque(o, t + Y * 0.569 * e, Y, e * 0.399, e * 0.063, cyan, LAMPE, 9)
    if e > 0.152:
        for i in range(6):
            w = d(tau * i / 6.0)
            o.poutre(t - Y * (0.18 * e), t + w * (0.781 * e), 0.061 * e, "cae791", LAITON)
        for i in range(4):
            w = t + (u * cos(i * tau * 0.25) + z * sin(i * tau * 0.25)) * 0.621 * e + Y * 0.389 * e
            o.boule(w, (0.125 * e, 0.111 * e, 0.14 * e), cyan, LAMPE, 5, 2)


def basaltes(g, n, k):
    m = Motif(g, f"Basalte{n}_{k}")
    o, r = m.o, g.r
    teinte = r.choice(TONS)
    for i in range(5 + k):
        u = (i + 1) // 2
        q = p(u * (-1) ** i * r.uniform(1.11, 1.3), r.uniform(-0.57, 0.108), r.uniform(-0.79, 0.65))
        largeur = r.choice((0.25, 0.36, 0.48, 0.56, 0.67))
        if i == 0:
            q = p(0.0, -0.042, 0.0)
            largeur = 0.465
        a = q - Y * r.uniform(3.66, 4.24)
        o.fut(a, q - Y * 0.36, largeur * 0.749, largeur * 0.948, SOMBRE, ROC, 6, False, 0.21)
        o.fut(q - Y * 0.36, q - Y * 0.069, largeur * 0.97, largeur * 1.044, teinte, ROC, 6, False, 0.15)
        o.fut(q - Y * 0.069, q, largeur * 1.044, largeur, TONS[(n + i) % 7], GRÈS, 6)
        m.c.fut(a, q, largeur * 0.931, largeur, teinte, ROC, 6)
        if i % 2 == 0:
            q += d(i + 1.494) * largeur * 0.43
            for j in range(4):
                v = d(j * 2.39)
                feuille(
                    o,
                    q,
                    v * r.uniform(0.213, 0.501) + Y * r.uniform(0.136, 0.391),
                    v.cross(Y) * 0.061,
                    r.choice(VERTS),
                )
    return m.fin()


def champignons(g, n, k):
    m = Motif(g, f"Chapeau{n}_{k}", GERMES)
    o, r = m.o, g.r
    q = p(0.0, -0.043, 0.0)
    for j in range(3 + k):
        v = d(j * 2.39)
        e = 0.219 if j == 0 else r.uniform(0.039, 0.129)
        volve(o, q + v * 0.193, r, e * r.uniform(1.43, 2.7), e, TEINTES[n])
        for i in range(3):
            u = d(2.066 * i + 1.72 * j)
            feuille(
                o,
                q + v * 0.126,
                u * r.uniform(0.153, 0.365) + Y * r.uniform(0.147, 0.288),
                u.cross(Y) * 0.049,
                r.choice(CLAIR),
            )
    return m.fin()


def mare(g, n):
    m = Motif(g, f"Nenuphar{n}", FEUILLES)
    o, r = m.o, g.r
    for i in range(11):
        q = p(r.uniform(-2.2, 2.2), r.uniform(0.012, 0.06), r.uniform(-0.944, 0.88))
        rayon = r.uniform(0.129, 0.48)
        for j in range(7):
            u = d(0.15 + j * 0.741)
            v = d(0.15 + (j + 1) * 0.741)
            o.face([q, q + v * rayon + Y * 0.018, q + u * rayon + Y * 0.014], r.choice(VERTS), MOUSSE)
        if i % 3 == 0:
            corolle(o, q + Y * 0.06, X, Z, rayon * 0.52, "fff4d7", nb=n - 6, bouton=TEINTES[n])
    return m.fin()


def futaie(g, n, k):
    """Troncs opposés, une arche de 30 m, volume des cimes et feuillage à la lisière."""
    m = Motif(g, f"Voute{n}_{k}", RAMURES)
    o, r = m.o, g.r
    ton = TRONCS[(n + k) % len(TRONCS)]
    paille = FRONDAISONS[n]
    # Origine au niveau de l'eau, au pied de la paroi. La galerie est du côté -Z.
    pied = p(0.0, -5.0, 0.53)
    axe = p(r.uniform(-2.0, 1.4), 14.7, r.uniform(-0.7, 2.4))
    coude = p(r.uniform(-2.31, 1.88), 23.6, -2.62)
    voute = p(r.uniform(-4.21, 3.8), 31.94, -14.68)
    o.courbe(
        [pied, pied + Y * 8.0, axe, coude, coude.lerp(voute, 0.59) + Y * 2.31, voute],
        [3.59, 2.31, 1.98, 1.38, 0.789, 0.43],
        ton,
        TRONC,
        9,
    )
    m.c.fut(pied, axe, 2.69, 1.61, ton, ROC, 7)
    for i in range(4):
        u = d(i * 1.61 + 0.62 * k)
        q = pied + Y * r.uniform(11.0, 16.8)
        f = pied + u * r.uniform(5.4, 8.2) + Y * 3.0
        o.courbe(
            [q, q.lerp(f, 0.33) + u, q.lerp(f, 0.81) + Y * 1.56, f],
            [0.76, 1.21, 0.75, 0.22],
            melange(ton, 1.0 + i * 0.095),
            TRONC,
            5,
        )
    for i in range(3):
        q = axe.lerp(coude, r.random())
        v = q + p((-1) ** i * r.uniform(3.3, 9.3), r.uniform(8.4, 14.7), r.uniform(-3.1, 7.8))
        o.courbe([q, q.lerp(v, 0.63) - Y * 1.21, v], [1.13, 0.83, 0.26], ton, TRONC, 6)
        o.boule(v, (8.81, 5.67, 9.23), paille[i], MOUSSE, 6, 3, 0.14)
        brassee(o, v, 7.0, paille, r, 0.68, 11)
    for i in range(4):
        q = coude.lerp(voute, 0.23 + i * 0.229) + p(
            (-1) ** i * r.uniform(1.7, 5.3), r.uniform(1.4, 4.2), 0.0
        )
        o.boule(q, (9.74, 4.36, 6.8), r.choice(paille), MOUSSE, 6, 3, 0.18)
        brassee(o, q - Y * 2.7, 7.2, paille, r, 0.408, 13)
    for i in range(3):
        q = p((-1) ** i * r.uniform(4.6, 9.3), r.uniform(4.3, 17.0), r.uniform(1.94, 4.1))
        o.boule(q, (8.0, 9.1, 4.4), r.choice(paille), MOUSSE, 7, 3, 0.118)
        brassee(o, q - Z * 2.43, 5.3, paille, r, 0.63, 14, True)
    # Des grappes descendent en rideau à la lumière du sous-bois.
    for i in range(4):
        a = coude.lerp(voute, r.uniform(0.22, 0.96))
        b = a - Y * r.uniform(5.2, 15.8) + X * r.uniform(-3.2, 2.1)
        o.courbe([a, a.lerp(b, 0.39) + X * 0.911, b], [0.163, 0.09, 0.033], VERTS[i], TRONC, 5)
        for j in range(7):
            q = a.lerp(b, 0.21 + j * 0.128) + X * (0.75 * sin((0.21 + j * 0.128) * pi))
            v = d(j * 2.39266)
            feuille(o, q, v * 1.632 - Y * 1.8, v.cross(Y) * 0.421, r.choice(paille))
        o.boule(b, (0.25, 0.62, 0.25), TEINTES[n], LAMPE, 5, 3)
    # Feuillage à hauteur d'œil, détaché des grands volumes à la lisière.
    for i in range(12):
        t = p(r.uniform(-8.0, 8.0), r.uniform(-0.63, 2.7), r.uniform(-4.81, -2.131))
        v = d(i * 1.464)
        a = t + Y * r.uniform(2.3, 6.54) + v * 1.625
        o.courbe([t - Y * 2.7, t, a], [0.173, 0.132, 0.031], r.choice(VERTS), TRONC, 5)
        for j in range(11):
            w = d(i + j * 2.394)
            q = t.lerp(a, 0.17 + 0.081 * j)
            feuille(
                o,
                q,
                w * (1.998 - 0.106 * j) + Y * r.uniform(0.641, 1.241),
                w.cross(Y) * (0.353 - 0.011 * j),
                r.choice(CLAIR),
            )
        if i % 2 == 0:
            q = a + Y * 0.037
            o.boule(q, (0.219, 0.371, 0.211), TEINTES[n], LAMPE, 6, 3)
    return m.fin()


def veille(g, n):
    """Lanternes végétales à capsules et tige en crosse."""
    m = Motif(g, f"Crosse{n}", RAMURES)
    o = m.o
    u = p(-0.35, 5.0, -0.47)
    b = p(1.02, 6.45, -1.2)
    a = p(1.27, 5.63, -1.28)
    o.courbe(
        [p(0.09, -4.2, 0.46), p(0.18, 0.65, 0.31), u, p(0.15, 6.13, -1.0), b, a],
        [0.417, 0.356, 0.173, 0.11, 0.08, 0.04],
        "576637",
        TRONC,
        8,
    )
    q = a - Y * 0.78
    o.boule(q, (0.332, 0.64, 0.332), TEINTES[n], LAMPE, 9, 6)
    for i in range(8):
        v = d(i * tau / 8.0)
        o.courbe(
            [a, a + v * 0.296 - Y * 0.36, q + v * 0.366, q - Y * 0.719],
            [0.081, 0.061, 0.035, 0.017],
            "9ab947",
            GRÈS,
            5,
        )
        t = u - Y * (0.213 + i * 0.53)
        feuille(o, t, v * 1.65 + Y * 0.65, v.cross(Y) * 0.452, VERTS[i % 5])
    return m.fin()


def foret(g, plans):
    for n, axe in plans.items():
        r = Random(n * 77771)
        m = [futaie(g, n, k) for k in range(3)]
        ch = [champignons(g, n, k) for k in range(3)]
        b = [basaltes(g, n, k) for k in range(4)]
        fleur = veille(g, n)
        eau = mare(g, n)
        dernier = max(s for s, q in zip(axe.s, axe.points) if q[1] == Y_PIERRE)
        arrets = haltes(axe, n)
        berges = [(s + i, cote, pont) for _, s, cote, pont in escaliers(n, axe) for i in (0.0, 11.0, 22.0)]
        for sens in (-1, 1):
            delta = 0.0 if sens == 1 else pi
            s = 80.0 + r.random() * 17.0
            while s < dernier + 7.0:
                j = 1.0 if not reserve(s, sens, arrets, 16.0) else 2.066
                t = p(*axe.rive(s, sens * j * r.uniform(16.1, 18.3), portee=6.0))
                t.y = EAU
                a = axe.angle(s, 4.0) + delta + r.uniform(-0.175, 0.175)
                r.choice(m).poser(t, a, (r.uniform(0.923, 1.176), r.uniform(0.932, 1.107), 1.0))
                s += r.uniform(14.1, 23.2)
            s = 48.0 + r.random() * 18.0
            k = 0
            while s < dernier - 8.0:
                if not reserve(s, sens, arrets + berges, 5.84):
                    dist = r.uniform(5.8, 9.2) if s < 134.0 else r.uniform(3.69, 6.22)
                    q = p(*axe.rive(s, sens * dist))
                    a = axe.angle(s, 2.67) + delta
                    r.choice(b).poser(q, a, (r.uniform(0.82, 1.091), 1.0, r.uniform(0.87, 1.07)))
                    r.choice(ch).poser(q, a, 1.0, 92)
                    if k % 2 == (n % 2):
                        g.eclairer(q + Y * 0.624, TEINTES[n], 8.23, 1.964)
                    if k % 6 == 1:
                        h = p(*axe.rive(s + 2.0, sens * (dist + 1.6)))
                        fleur.poser(h, a, 1.0, 183)
                        g.eclairer(h + Y * 4.86 + X * 0.21, TEINTES[n], 11.19, 2.38)
                    for i in (-1, 1):
                        z = p(*axe.rive(s + i * 3.1, sens * r.uniform(5.2, 12.41)))
                        z.y = EAU
                        eau.poser(z, a + r.random() * pi, r.uniform(0.84, 1.7), 102)
                    if k % 3:
                        t = p(*axe.rive(s + r.uniform(-1.6, 4.9), sens * r.uniform(9.8, 13.4)))
                        r.choice(b).poser(t, a + r.uniform(-0.4, 0.4), r.uniform(1.0, 1.45), 164)
                    k += 1
                s += r.uniform(6.6, 12.45)


def autel(g, n):
    m = Motif(g, f"FeuDuBosquet{n}", RAMURES)
    o = m.o
    centre = Y * 0.21
    for i, rayon in enumerate((1.36, 1.19, 0.96, 0.8)):
        disque(o, Y * (0.188 + i * 0.242), Y, rayon, 0.363, (SOMBRE, JADE, OR, VERT)[i], GRÈS, 8)
    m.c.fut(-Y * 0.24, Y * 0.991, 1.368, 0.86, SOMBRE, ROC, 8)
    q = centre + Y * 2.886
    if n == 12:
        for i in range(8):
            u = d(i * tau / 8.0)
            o.courbe(
                [Y * 0.947 + u * 0.36, Y * 2.2 + u * 1.471, q + u * 1.212, q + Y * 2.23 + u * 0.15],
                [0.273, 0.147, 0.086, 0.01],
                (OR, OS)[i % 2],
                LAITON,
                6,
            )
            feuille(o, u * 0.878 + Y * 1.996, u * 1.46 + Y * 0.64, u.cross(Y) * 0.54, "8fa548")
        o.boule(q, (0.56, 1.47, 0.56), TEINTES[n], LAMPE, 16, 8)
    elif n == 13:
        o.fut(Y * 0.82, Y * 2.11, 0.491, 0.129, BRUN, BOIS, 10)
        for i in range(4):
            a = i * tau / 11.0
            u = d(a)
            v = u.cross(Y)
            anneau(o, q, u, Y * cos(0.34 * a) + v * sin(0.34 * a), 1.689 - 0.147 * i, 0.067, OR, LAITON, 29)
            o.boule(q + u * (1.689 - 0.147 * i), (0.186, 0.186, 0.186), OS, LAMPE, 8, 4)
        o.boule(q, (0.531, 0.536, 0.531), TEINTES[n], ÉMAIL, 16, 8)
    elif n == 14:
        for i in (-1, 1):
            o.courbe(
                [Y * 0.76 + Z * i * 0.352, q + Z * i * 1.946, q + Y * 2.24 + Z * i * 0.91, q + Y * 2.66],
                [0.387, 0.176, 0.111, 0.066],
                BRUN,
                TRONC,
                8,
            )
        for i in range(-4, 5):
            a = q + Z * i * 0.314 + Y * (1.755 - abs(i) * 0.041)
            o.poutre(a, a - Y * 1.24, 0.037, OR, LAITON)
            o.fut(
                a - Y * 1.216,
                a - Y * (1.614 + cos(i) * 0.5 + abs(i % 3) * 0.51),
                0.112,
                0.156,
                TEINTES[n] if i % 2 else OS,
                LAMPE,
                7,
            )
    else:
        o.fut(Y * 0.731, q, 0.227, 0.162, VERT, GRÈS, 8)
        for j in range(3):
            a = q + Y * (0.381 * j) - Y * 0.89
            for i in range(8):
                u = d(i * tau / 8.0 + j * 0.41)
                feuille(
                    o,
                    a,
                    u * (2.18 - 0.53 * j) + Y * (0.47 + 0.63 * j),
                    u.cross(Y) * (0.58 - 0.061 * j),
                    ("ac5129", "ef913a", "ffe69c")[j],
                )
        o.boule(q + Y * 0.463, (0.531, 0.747, 0.531), OS, LAMPE, 12, 6)
    return m.fin()


def iles(g, points):
    autels = {n: autel(g, n) for n in TEINTES}
    for n, nom, q, a, r in points:
        numero = 0 if nom == "corolle" else (int(nom[-1]) + 1) % 4
        v = d(a + 0.34 * sin(numero))
        e = 1.27 if r > 5.0 else 0.71
        centre = q + v * r * 0.593
        autels[12 + (n + numero) % 4].poser(centre, a, e)
        g.eclairer(centre - v * 1.83 + Y * 3.1 * e, TEINTES[n], 9.42, 2.215)
        for sens in (1, -1):
            gauche = d(a + sens * 1.137)
            h = q + gauche * r * 0.773
            g.pose(GERMES, f"Chapeau{n}_{numero % 3}", h, a + sens, e * 2.0, 104)
            for i in range(3):
                g.pose(
                    PIERRES,
                    f"Basalte{n}_{(numero + i) % 4}",
                    q + d(a + sens * (0.41 + 0.665 * i)) * (r + 2.331),
                    a + sens * 1.85,
                    1.24,
                )
        if r > 5.0:
            for i in range(4):
                g.pose(RAMURES, f"Crosse{n}", q + d(a + 1.93 + i * 2.684) * 5.579, a + i, 1.12)
