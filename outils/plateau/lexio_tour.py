"""Tour des aiguilles, coupole basse et enveloppe cylindrique de l'ouest."""

from math import pi, tau, cos
from fabrique_blender import (
    Fabrique,
    X,
    Y,
    Z,
    point as p,
    radial as d,
    anneau,
    equerre,
    disque,
    melange,
    cintre,
    GRÈS,
    FER,
    BLOC,
    BOIS,
    LAITON,
    ÉMAIL,
    LAMPE,
    ROC,
)
from ensembles_blender import SCENES
from relief_jeu import Relief
from aiguilles_plan import CENTRE
from lexio_tour_plan import ANGLE, SOL, routes
from aiguilles_parures import NOIR, BLEU, JAUNE, ETAIN, GIVRE, OR, aiguille
import lexio_tour_pitons as roc

BASE = p(CENTRE[0], SOL, CENTRE[1])
CORPS = "lexio_fut"
BAIES = "lexio_ogives"
PIERRE, GRIS, BRUN, LAIT = "9ba8ac", "677589", "60392f", "e2d4ac"
PANS = 48
ARC = tau / PANS


def fut(g):
    """Le dernier chemin passe entre les deux vantaux. Le fût reste inscrit dans le rayon 52."""
    cle = "lexio_ouest"
    o = g.lot(cle, "Courtine")
    c = g.contact(cle, "Courtine")
    anneaux = [
        (-0.72, 50.4),
        (1.2, 50.4),
        (2.3, 49.12),
        (14.0, 49.12),
        (15.1, 50.3),
        (16.4, 50.3),
        (17.1, 49.12),
        (41.0, 49.12),
        (42.7, 50.21),
        (43.61, 50.21),
        (44.29, 49.12),
        (72.33, 49.12),
        (73.41, 50.41),
        (75.06, 50.41),
        (76.0, 49.12),
        (94.0, 49.12),
        (96.2, 51.48),
        (99.11, 51.48),
        (100.0, 52.0),
    ]
    for i in range(PANS):
        a, b = d(ANGLE + i * ARC), d(ANGLE + (i + 1) * ARC)
        seuil = i in (0, PANS - 1)
        for k, ((y, r), (h, t)) in enumerate(zip(anneaux, anneaux[1:])):
            if seuil and h <= 9.4:
                continue
            y = max(y, 9.4) if seuil else y
            haut = BASE + Y * h
            bas = BASE + Y * y
            facette = [bas + a * r, haut + a * t, haut + b * t, bas + b * r]
            mat, ton = (BLOC, PIERRE) if h - y > 3.0 else (GRÈS, GRIS)
            if k in (3, 7, 9, 11, 15, 17):
                mat, ton = FER, BLEU
            o.face(facette, melange(ton, 1.0 + 0.083 * cos(i * 2.411 + k)), mat)
            c.face(facette, GRIS, ROC)
        if not seuil:
            face = [
                BASE + b * 45.82 - Y,
                BASE + b * 45.82 + Y * 12.0,
                BASE + a * 45.82 + Y * 12.0,
                BASE + a * 45.82 - Y,
            ]
            o.face(face, GRIS, BLOC)
            c.face(face, GRIS, ROC)
        else:
            dessous = [
                BASE + b * 45.82 + Y * 9.4,
                BASE + b * 49.12 + Y * 9.4,
                BASE + a * 49.12 + Y * 9.4,
                BASE + a * 45.82 + Y * 9.4,
            ]
            bande = [
                BASE + b * 45.82 + Y * 9.4,
                BASE + b * 45.82 + Y * 12.0,
                BASE + a * 45.82 + Y * 12.0,
                BASE + a * 45.82 + Y * 9.4,
            ]
            for panneau in (dessous, bande):
                o.face(panneau, GRIS, BLOC)
                c.face(panneau, GRIS, ROC)
            u = a if i == PANS - 1 else b
            face = [
                BASE + u * 45.82 - Y,
                BASE + u * 50.4 - Y,
                BASE + u * 50.4 + Y * 9.4,
                BASE + u * 45.82 + Y * 9.4,
            ]
            if i == 0:
                face.reverse()
            o.face(face, GRIS, BLOC)
            c.face(face, GRIS, ROC)
        # Dôme à trois portées couronnant le vestibule.
        for r, y, t, h in ((45.82, 12.0, 31.0, 14.2), (31.0, 14.2, 13.4, 18.0), (13.4, 18.0, 2.9, 21.0)):
            u = BASE + Y * y
            v = BASE + Y * h
            face = [u + b * r, v + b * t, v + a * t, u + a * r]
            o.face(face, BLEU if i % 2 else GRIS, BLOC)
            c.face(face, GRIS, ROC)
            if i % 3 == 0:
                o.poutre(u + a * r - Y * 0.189, v + a * t - Y * 0.227, 0.33, ETAIN, FER)
        v = d(ANGLE + (i + 0.5) * ARC)
        for j in range(20):
            if j < 2 and seuil:
                continue
            n = 0 if j % 5 == 2 else 1 if j in (3, 8, 14, 18) else 2 if (i + j) % 3 else 3
            g.pose(
                BAIES,
                f"Ogive{n}",
                BASE + v * 49.0 + Y * (j * 4.771 + 1.93),
                ANGLE + (i + 0.5) * ARC - pi * 0.5,
            )
        if not seuil or i == 0:
            g.pose(BAIES, "Eperon", BASE + b * 49.16, ANGLE + (i + 1) * ARC - pi * 0.5)
    disque(o, BASE + Y * 99.87, Y, 51.99, 0.26, PIERRE, BLOC, PANS)
    disque(c, BASE + Y * 99.87, Y, 51.99, 0.26, PIERRE, ROC, PANS)
    disque(o, BASE + Y * 21.0, Y, 2.994, 0.131, GIVRE, LAMPE, 24)
    for h, r, e in (
        (1.24, 50.22, 0.173),
        (15.61, 50.338, 0.179),
        (42.94, 50.27, 0.138),
        (73.81, 50.32, 0.293),
        (96.7, 51.51, 0.211),
        (98.88, 51.51, 0.217),
    ):
        if h > 2.0:
            anneau(o, BASE + Y * h, X, Z, r, e, OR, LAITON, PANS, ANGLE, tau + ANGLE)
        else:
            anneau(o, BASE + Y * h, X, Z, r, e, OR, LAITON, PANS - 2, ANGLE + ARC, ANGLE + tau - ARC)
    g.ajouter(cle, o, c)


def facade(g):
    for k in range(4):
        o = g.lot(BAIES, f"Ogive{k}", "Arcatures occidentales", modele=True)
        a = Y * 1.72 + Z * 0.288
        lum = (GIVRE, BLEU, JAUNE, NOIR)[k]
        o.bloc(a, (2.097, 2.911, 0.354), GRIS, BLOC)
        o.bloc(a + Z * 0.239, (1.637, 2.528, 0.21), lum, LAMPE if k in (0, 2) else ÉMAIL)
        o.bloc(a + Z * 0.361, (0.147, 2.612, 0.144), OR, LAITON)
        for s in (-1, 1):
            t = X * (s * 0.989) + Z * 0.384
            o.bloc(t + Y * 1.747, (0.274, 2.69, 0.418), LAIT, GRÈS)
            o.poutre(t + Y * 3.0, Z * 0.465 + Y * (3.92 - 0.09 * k), 0.294, LAIT, GRÈS, 0.47)
        o.bloc(Y * 0.298 + Z * 0.338, (2.761, 0.331, 0.894), GRIS, BLOC)
        if k == 1:
            aiguille(o, a + Z * 0.499, X, Y, 0.896, OR, GIVRE)
        if k == 3:
            for j in range(4):
                o.bloc(Y * (1.03 + 0.438 * j) + Z * 0.655, (1.676, 0.273, 0.167), BLEU, FER)
        g.ajouter(BAIES, o)
    o = g.lot(BAIES, "Eperon", "Nervures de grès", modele=True)
    for h, t, r, e in (
        (0.0, 13.0, 1.62, 1.22),
        (13.0, 42.0, 1.23, 0.66),
        (42.0, 74.0, 1.05, 0.73),
        (74.0, 96.0, 1.32, 0.81),
    ):
        a, b = Y * h + Z * 0.831, Y * t + Z * 0.873
        o.fut(a, b, r, e, GRIS, GRÈS, 7, True, 0.132)
        disque(o, a + Y * 0.736, Y, r * 1.122, 0.754, ETAIN, FER, 8)
        o.poutre(a + Z * r, b + Z * e, 0.154, OR, LAITON)
        for s in (-1, 1):
            o.poutre(a + X * r * s, b + X * e * s, 0.121, LAIT, GRÈS)
        if t == 96.0:
            o.fut(a + Z * 1.431 + Y * 1.271, b + Z * 0.962, 0.316, 0.043, GIVRE, LAMPE, 7)
    g.ajouter(BAIES, o)


def portail(g):
    cle = "lexio_ouest"
    o = g.lot(cle, "PorcheDuChas")
    c = g.contact(cle, "PorcheDuChas")
    v = d(ANGLE)
    u = Y.cross(v)
    q = BASE + v * 49.06
    for s in (-1, 1):
        a = q + u * 5.736 * s
        o.bloc(a + Y * 3.771, (1.427, 7.636, 2.34), BLEU, BLOC, equerre(u))
        c.bloc(a + Y * 3.771, (1.427, 7.636, 2.34), BLEU, ROC, equerre(u))
        for h in (0.561, 1.441, 6.17, 7.03):
            o.bloc(a + Y * h, (1.714, 0.555, 2.72), OR, LAITON, equerre(u))
        aiguille(o, a + Y * 3.791 + v * 1.281, u, Y, 1.666, LAIT, GIVRE)
        # Deux vantaux repoussés le long des joues.
        t = q + u * 5.02 * s - v * 2.166 + Y * 3.56
        o.bloc(t, (0.392, 7.048, 4.118), BRUN, BOIS, equerre(u))
        c.bloc(t, (0.417, 7.048, 4.118), BRUN, ROC, equerre(u))
        for k in range(7):
            h = t + v * ((k - 3) * 0.569) - u * 0.201 * s
            o.bloc(h, (0.141, 6.799, 0.536), melange(BRUN, 1.08 + 0.07 * cos(k)), BOIS, equerre(u))
        for h in (-2.964, 0.0, 2.964):
            z = t + Y * h - u * 0.273 * s
            o.bloc(z, (0.132, 0.311, 4.181), OR, LAITON, equerre(u))
            for k in range(8):
                disque(o, z + v * ((k - 3.5) * 0.49) - u * 0.107 * s, u, 0.087, 0.114, LAIT, LAITON, 7)
        g.eclairer(a - u * 1.279 * s + Y * 3.561 + v * 1.886, GIVRE, 11.772, 3.319)
    for r, e, m in ((4.11, 0.381, GRIS), (4.63, 0.197, LAIT), (4.97, 0.168, OR)):
        cintre(
            o,
            q + Y * 6.37 + v * 0.241,
            u,
            v,
            r,
            3.396 + 0.66 * (r - 4.11),
            e,
            1.67,
            m,
            GRÈS,
            24,
            claveaux=True,
            cle=0.04,
        )
    o.bloc(q + Y * 10.166 + v * 0.591, (14.14, 1.682, 1.662), BLEU, BLOC, equerre(u))
    anneau(o, q + Y * 10.863 + v * 1.848, u, Y, 2.489, 0.229, OR, LAITON, 28)
    disque(o, q + Y * 10.863 + v * 1.381, v, 2.497, 0.366, NOIR, ÉMAIL, 28)
    aiguille(o, q + Y * 10.863 + v * 1.783, u, Y, 1.962, JAUNE, GIVRE)
    g.ajouter(cle, o, c)


def vestibule(g):
    cle = "lexio_ouest"
    o = g.lot(cle, "VestibuleDeLaVallee")
    c = g.contact(cle, "VestibuleDeLaVallee")
    for r, k, h in ((13.4, 8, 18.0), (31.0, 16, 14.2), (44.92, 24, 12.0)):
        for i in range(k):
            a = ANGLE + tau * (i + 0.5) / k
            v = d(a)
            u = Y.cross(v)
            t = BASE + v * r
            o.fut(t, t + Y * h, 1.138, 0.719, ETAIN, GRÈS, 12)
            c.fut(t, t + Y * h, 1.164, 0.88, GRIS, ROC, 9)
            for y, e in ((0.33, 1.343), (0.844, 1.218), (h - 0.648, 1.226), (h - 1.11, 1.148)):
                disque(o, t + Y * y, Y, e, 0.413, OR if e < 1.22 else BLEU, LAITON, 12)
            for j in range(6):
                w = d(j * tau / 6.0)
                o.poutre(t + Y * 1.166 + w * 1.09, t + Y * (h - 1.327) + w * 0.781, 0.117, BLEU, FER)
            aiguille(o, t - v * 1.176 + Y * 3.48, -u, Y, 1.144, JAUNE, GIVRE)
            g.eclairer(t - v * 1.691 + Y * 3.41, GIVRE, 11.44, 2.61)
            b = d(a + tau / k)
            p0 = BASE + (v + b) * 0.5 * r + Y * (h - 4.03)
            portee = (b - v).length * r * 0.5
            w = (b - v).normalized()
            cintre(o, p0, w, w.cross(Y), portee, 3.763, 0.584, 0.589, PIERRE, GRÈS, 16)
    for r in (3.17, 4.6, 8.04, 11.46, 15.0, 25.86, 33.0, 39.71):
        anneau(o, BASE + Y * 0.018, X, Z, r, 0.037, OR, LAITON, 72)
    # Une lentille de métal suspendue au centre rappelle l'oculus de la sortie.
    for i in range(16):
        u = d(tau * i / 16.0)
        v = u.cross(Y)
        t = BASE + u * 3.18 + Y * 0.028
        o.face([t, t + u * 3.0 + v * 0.674, t + u * 7.31, t + u * 3.0 - v * 0.674], ETAIN, ÉMAIL)
        o.courbe(
            [
                BASE + Y * 5.35,
                BASE + u * 5.12 + Y * 10.11,
                BASE + Y * 17.78 + u * 3.15,
                BASE + Y * 20.921 + u * 2.761,
            ],
            [0.076, 0.248, 0.096, 0.073],
            OR,
            LAITON,
            6,
        )
        o.boule(BASE + u * 5.12 + Y * 10.11, (0.482, 0.479, 0.48), GIVRE, LAMPE, 8, 4)
        if i % 4 == 0:
            g.eclairer(BASE + u * 3.92 + Y * 7.74, JAUNE, 16.45, 3.93)
    o.boule(BASE + Y * 11.74, (2.891, 4.35, 2.89), JAUNE, LAMPE, 18, 8)
    g.ajouter(cle, o, c)


def construire(racine, nom="TourLexio", *, sol=None):
    SCENES[nom] = "lexio"
    g = Fabrique(nom, "lexio", racine)
    relief = sol or Relief(racine, "lexio")
    plans = routes(relief)
    facade(g)
    fut(g)
    portail(g)
    vestibule(g)
    roc.construire(g, relief, plans)
    cases = {}
    for cle in sorted(g.banques):
        for o in g.lots[cle]:
            base = o.name.removeprefix("Appuis")
            i = cases.setdefault(base, len(cases))
            o.location = (-3527.0 + 55.0 * (i % 8), -421.0 - 55.0 * (i // 8), 0.0)
    g.finir(BASE + Y * 46.0, 141.0, appuis=roc.APPUIS)
