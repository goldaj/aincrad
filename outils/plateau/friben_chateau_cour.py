"""Les quatre cloîtres, les buis du mail et les parterres fleuris."""

from math import cos, sin, pi, tau
from random import Random
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    equerre,
    cintre,
    anneau,
    disque,
    melange,
    corolle,
    feuille,
    GRÈS,
    LAITON,
    ÉMAIL,
    FER,
    BOIS,
    TRONC,
    LIMBE,
    ARDOISE,
    LAMPE,
)
from granit_blender import cap
from lexio_ville_atelier import solide, etoile
from friben_chateau_atelier import (
    OBJETS,
    PIERRE,
    NOYER,
    LAIT,
    SABLE,
    OMBRE,
    OR,
    MIEL,
    ENCRE,
    BLEU,
    MER,
    ROUGE,
    VERT,
    LIN,
    FROID,
    blason,
)
from friben_chateau_plan import SOL, CENTRE, hauteur, TOUR_DE_COUR
from stachion_relais_plan import Recul

JARDIN = "cour_allees"
PETIT = "cour_muguet"
APPUIS = [JARDIN]


def arcade(g, k):
    n = f"Portee{k}"
    o = g.lot(JARDIN, n, modele=True)
    c = g.contact(JARDIN, n)
    for s in (-1, 1):
        q = Z * s * 3.411
        t = q - X * 4.0
        for lot in o, c:
            lot.fut(t, t + Y * 5.183, 0.479, 0.341, PIERRE, GRÈS, 9)
            lot.bloc(t + Y * 0.329, (1.187, 0.741, 1.176), SABLE, GRÈS)
        for y in (0.774, 1.134, 4.776):
            disque(o, t + Y * y, Y, 0.527, 0.134, OR if y > 1.0 else LAIT, LAITON, 9)
        cintre(o, q + Y * 5.179, X, Z, 4.0, 2.846, 0.351, 0.668, LAIT, GRÈS, 14, claveaux=True)
        for j in (-1, 1):
            t = q + Y * 5.179 + Z * 0.348 * j
            anneau(o, t, X, Y, 4.061, 0.059, OR, LAITON, 15, fin=pi, rayon_v=2.93)
            if j == s:
                blason(o, q + Y * 8.331 + Z * 0.387 * j, X * j, 0.541, BLEU if k == 1 else ROUGE)
        solide(o, c, q + Y * 8.442, (8.0, 0.671, 0.826), PIERRE, GRÈS)
        a = Y * 8.771 + Z * s * 4.371
        b = Y * (11.086 + k * 0.844)
        o.face(
            [a - X * 4.0, a + X * 4.0, b + X * 4.0, b - X * 4.0][::s], "608fe2" if k else "4b9ace", ARDOISE
        )
        o.poutre(a - X * 4.0, a + X * 4.0, 0.322, OR, LAITON)
        for x in (-4.0, 0.0):
            o.poutre(a + X * x, b + X * x, 0.163, ENCRE, FER)
    solide(o, c, Y * 8.718, (8.0, 0.247, 8.448), OMBRE, GRÈS)
    o.bloc(Y * 8.467, (1.18, 0.377, 7.23), NOYER, BOIS)
    o.poutre(Y * 8.417, Y * 5.44, 0.067, OR, LAITON)
    o.boule(Y * 5.348, (0.248, 0.433, 0.248), MIEL, LAMPE, 8, 4)
    for y in (5.067, 5.63):
        disque(o, Y * y, Y, 0.277, 0.139, OR, LAITON, 9)
    g.ajouter(JARDIN, o, c)


def plantes(g):
    r = Random(8820)
    for k in range(3):
        n = f"If{k}"
        o = g.lot(JARDIN, n, modele=True)
        c = g.contact(JARDIN, n)
        h = 6.126 + k * 1.314
        for lot in o, c:
            lot.fut(-Y * 1.226, Y * h, 0.326, 0.187, NOYER, TRONC, 8)
        for i in range(7):
            t = Y * (1.9 + i * h * 0.123)
            e = 1.521 - i * 0.143
            a = d(i * 3.42)
            teinte = melange(("528263", "71944c", "356852")[k], r.uniform(0.811, 1.166))
            o.boule(t + a * 0.177, (e * 0.884, 1.16, e), teinte, LIMBE, 7, 4, 0.128)
            if i < 5:
                o.poutre(t - Y * 0.673, t + a * 0.971, 0.106, NOYER, TRONC)
                o.boule(t + a * e * 0.973, (e * 0.479, 0.536, e * 0.531), teinte, LIMBE, 7, 3)
        g.ajouter(JARDIN, o, c)
        o = g.lot(PETIT, f"Platebande{k}", modele=True)
        for j in range(7):
            t = X * (j - 3) * 0.361 + Z * r.uniform(-0.255, 0.29)
            o.boule(t + Y * 0.144, (0.489, 0.354, 0.446), VERT, LIMBE, 6, 3)
            for i in range(6):
                a = d(i * 2.39)
                feuille(
                    o, t + Y * 0.163, a * 0.353 + Y * 0.384, a.cross(Y) * 0.172, ("87a74d", "497842")[i % 2]
                )
            t1 = t + Y * r.uniform(0.516, 0.839)
            o.poutre(t + Y * 0.139, t1, 0.024, VERT, BOIS)
            corolle(o, t1, X, Z, 0.149, (ROUGE, MIEL, LIN)[k], nb=7, relief=True)
        g.ajouter(PETIT, o)
    o = g.lot(JARDIN, "Lanternon", modele=True)
    c = g.contact(JARDIN, "Lanternon")
    for lot in (c, o):
        lot.fut(-Y * 0.821, Y * 3.486, 0.214, 0.123, ENCRE, FER, 8)
    o.bloc(Y * 0.264, (0.746, 0.731, 0.771), SABLE, GRÈS)
    for y in (0.611, 2.833, 3.349, 4.266):
        disque(o, Y * y, Y, 0.314, 0.161, OR, LAITON, 9)
    o.fut(Y * 3.457, Y * 4.271, 0.276, 0.406, MIEL, LAMPE, 7)
    for j in range(7):
        a = d(j * tau / 7)
        o.poutre(a * 0.287 + Y * 3.343, a * 0.427 + Y * 4.213, 0.059, ENCRE, FER)
    o.fut(Y * 4.273, Y * 4.939, 0.621, 0.043, BLEU, ÉMAIL, 9)
    g.ajouter(JARDIN, o, c)


def cloitres(g, o, c):
    for k in (0, 1):
        arcade(g, k)
    for s in (-1, 1):
        for i, (z, x, fin, z2) in enumerate(((-232.0, 48.0, 114.0, -276.0), (-385.0, 42.0, 114.0, -346.0))):
            a = p(s * x, SOL, z)
            b = p(s * fin, SOL, z)
            h = p(s * fin, SOL, z2)
            for q, v in ((a, b), (b, h)):
                u = (v - q).normalized()
                w = (v - q).length
                n = round(w / 8.0)
                for j in range(n):
                    t = q + u * (w * (j + 0.5) / n)
                    g.pose(JARDIN, f"Portee{i}", t, cap(u), (w / n * 0.125, 1.0, 1.0))
                    if j % 3 == 1:
                        g.eclairer(t + Y * 4.861, MIEL, 11.284, 1.879)
                o.bloc((q + v) * 0.5 - Y * 0.134, (w, 0.328, 7.166), SABLE, GRÈS, equerre(u))
            # Les jardins des quatre cours s'ouvrent sous les arcades.
            m = p(72.0 * s, SOL, -262.0 if i == 0 else -353.0)
            for j in range(12):
                a = j * tau / 12
                t = m + d(a) * 10.291
                g.pose(PETIT, f"Platebande{j % 3}", t, a + pi * 0.5, 1.821, 173)
            for j in range(4):
                t = m + d(pi * 0.5 * j + 0.785) * 16.88
                g.pose(JARDIN, f"If{j % 3}", t, j, 1.391)
            fontaine(g, o, c, m, 1.211 if i else 0.941)


def fontaine(g, o, c, q, r):
    for lot in o, c:
        lot.fut(q, q + Y * 0.677, 4.833 * r, 4.837 * r, SABLE, GRÈS, 24)
    disque(o, q + Y * 0.691, Y, 4.717 * r, 0.128, MER, ÉMAIL, 32)
    anneau(o, q + Y * 0.817, X, Z, r * 4.733, 0.186, LAIT, GRÈS, 30)
    for lot in o, c:
        lot.fut(q + Y * 0.687, q + Y * 3.24 * r, 0.773 * r, 0.341 * r, PIERRE, GRÈS, 11)
    t = q + Y * 3.19 * r
    o.fut(t - Y * 0.456, t, 0.584 * r, 1.573 * r, OR, LAITON, 12)
    disque(o, t, Y, 1.536 * r, 0.073, MER, ÉMAIL, 16)
    for j in range(8):
        v = d(j * pi / 4.0)
        o.courbe(
            [
                t + v * 1.531 * r,
                t + v * 2.086 * r + Y * 0.107,
                t + v * 2.772 * r - Y * 0.524,
                q + v * 3.129 * r + Y * 0.751,
            ],
            (0.076, 0.053, 0.041, 0.088),
            FROID,
            ÉMAIL,
            5,
        )
    o.boule(t + Y * 0.493, (0.559,) * 3, MIEL, LAMPE, 11, 6)
    g.eclairer(t + Y * 1.043, FROID, 8.742, 2.087)


def jardins(g, o, c, sol):
    # Le grand axe reste lisible de la porte au dernier degré de la nef.
    for s in (-1, 1):
        for i in range(15):
            z = 94.0 - i * 16.0
            x = 22.0 * s
            q = p(x, hauteur(sol, x, z), z)
            g.pose(JARDIN, f"If{i % 3}", q, i * 0.68, (1.673, 1.499 + i % 2 * 0.411, 1.673))
            t = p(9.482 * s, hauteur(sol, 9.482 * s, z), z)
            g.pose(JARDIN, "Lanternon", t, i * 0.67)
            if i % 2 == 0:
                g.eclairer(t + Y * 3.773, MIEL, 11.478, 1.848)
        for i in range(8):
            if i == 5:
                continue
            x = s * (23.0 + i * 11.0)
            for z in (-169.0, -205.0):
                q = p(x, SOL, z)
                g.pose(JARDIN, f"If{i % 3}", q, i * 0.658, 1.29)
                if i % 3 == 1:
                    g.pose(
                        OBJETS, "Banc", q + Z * (3.46 if z == -205.0 else -3.46), 0.0 if z == -205.0 else pi
                    )
                for k in (-1, 1):
                    g.pose(PETIT, f"Platebande{(i + k) % 3}", q + X * k * 3.35, 0.0, 1.364, 167)
        m = p(51.0 * s, SOL, -187.0)
        fontaine(g, o, c, m, 1.783)
        for j in range(22):
            a = tau * j / 22.0
            g.pose(PETIT, f"Platebande{j % 3}", m + d(a) * 12.931, a + pi * 0.5, 1.271, 148)
    q = p(0.0, SOL + 0.035, -186.0)
    disque(o, q, Y, 12.377, 0.042, SABLE, GRÈS, 36)
    for a, r in ((0.058, 10.891), (0.067, 7.419), (0.074, 5.84)):
        etoile(o, p(0.0, SOL + a, -186.0), X, -Z, r, OR if a < 0.061 else BLEU if r > 7.0 else LAIT, 12)
    # Laisser le pont et les sentiers dégagés. La boucle des parterres dessert aussi la face nord.
    pris = Recul(24.0)
    pris.voie(TOUR_DE_COUR, 11.0)
    pris.reserver(*CENTRE, 181.0)
    pris.reserver(-282.0, -304.0, 138.0)
    for i in (1, 2, 4):
        pris.voie(sol.plan["voies"][i], 62.0)
    r = Random(884)
    for j in range(79):
        a = tau * j / 79
        for k in range(3):
            rayon = (211.0, 306.0, 399.0)[k] + r.uniform(-14.0, 13.0)
            t = p(CENTRE[0] + rayon * cos(a), 0.0, CENTRE[1] + rayon * sin(a))
            if not pris.libre(t.x, t.z, 12.1, retenir=True):
                continue
            t.y = hauteur(sol, t.x, t.z)
            if t.y < 7.88:
                continue
            g.pose(JARDIN, f"If{j % 3}", t, a, r.uniform(1.041, 2.249))
            if (j + k) % 2 == 1:
                for s in (-1, 1):
                    q = t + d(a + pi * 0.5 * s) * 5.861
                    q.y = hauteur(sol, q.x, q.z)
                    g.pose(JARDIN, f"If{(j + s) % 3}", q, a, r.uniform(0.79, 1.142))
            else:
                x = t + d(a) * 3.373
                x.y = hauteur(sol, x.x, x.z)
                g.pose(PETIT, f"Platebande{(j + k) % 3}", x, a + pi * 0.5, 1.33, 128)


def construire(g, sol):
    plantes(g)
    cle = "cour_terrasses"
    o = g.lot(cle, "Parterres")
    c = g.contact(cle, "Parterres")
    cloitres(g, o, c)
    jardins(g, o, c, sol)
    g.ajouter(cle, o, c)
