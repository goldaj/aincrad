"""La nef du midi et le balcon royal. Les deux volées redescendent sur le transept."""

from math import pi, tau, sin, ceil
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    cintre,
    anneau,
    disque,
    melange,
    GRÈS,
    BLOC,
    LAITON,
    ÉMAIL,
    ÉTOFFE,
    LAMPE,
)
from lexio_ville_atelier import solide, etoile
from passerelles_plan import Axe
from lexio_harin_sentiers import joint
from friben_chateau_atelier import (
    OBJETS,
    PIERRE,
    LAIT,
    SABLE,
    OMBRE,
    OR,
    MIEL,
    ENCRE,
    BLEU,
    MER,
    AZUR,
    ROUGE,
    NOYER,
    CIEL,
    LIN,
    FROID,
    lanterne,
    blason,
    rose,
)
from friben_chateau_plan import SOL, SUD, NORD, AILE, BALCON, DEMARCHE, volee
from friben_chateau_bassin import garde

MOTIFS = "cour_nef_banque"


def modeles(g):
    o = g.lot(MOTIFS, "Dallage", modele=True)
    t = Y * 0.007
    etoile(o, t, X, -Z, 0.389, OR, 8)
    etoile(o, t + Y * 0.006, X, -Z, 0.227, ENCRE, 8)
    for s in (-1, 1):
        for k in (-1, 1):
            o.face(
                [t + X * s * 0.426, t + Z * k * 0.426, t + X * s * 0.427 + Z * k * 0.426],
                MER if k == s else SABLE,
                ÉMAIL,
            )
    g.ajouter(MOTIFS, o)
    o = g.lot(MOTIFS, "Lustre", modele=True)
    for r, y in ((1.914, 0.138), (1.132, 1.623), (0.546, 3.124)):
        anneau(o, Y * y, X, Z, r, 0.087, OR, LAITON, 21)
        for i in range(8):
            v = d(tau * i / 8)
            t = Y * y + v * r
            o.poutre(t, Y * 4.631, 0.044, OR, LAITON)
            o.fut(t, t + Y * 0.521, 0.078, 0.152, FROID, LAMPE, 8)
            disque(o, t + Y * 0.481, Y, 0.173, 0.089, OR, LAITON, 9)
            o.boule(t - Y * 0.309, (0.091, 0.346, 0.092), CIEL, ÉMAIL, 7, 3)
    o.boule(Y * 1.122, (0.638, 0.949, 0.639), MIEL, LAMPE, 11, 6)
    o.poutre(Y * 0.551, Y * 4.856, 0.074, OR, LAITON)
    g.ajouter(MOTIFS, o)
    for k in range(2):
        o = g.lot(MOTIFS, f"Fût{k}", modele=True)
        for y, r, t, ton in (
            (0.361, 1.561, 0.721, SABLE),
            (0.86, 1.416, 0.292, LAIT),
            (1.124, 1.238, 0.177, OR),
            (3.351, 1.147, 0.167, ENCRE),
            (8.616, 1.093, 0.261, OR),
            (10.313, 1.328, 0.497, LAIT),
            (10.663, 1.419, 0.179, OR),
            (11.277, 1.578, 0.634, SABLE),
        ):
            disque(o, Y * y, Y, r, t, ton, GRÈS, 11)
        o.fut(Y * 0.63, Y * 11.412, 1.06, 0.874, PIERRE if k == 0 else LAIT, GRÈS, 11)
        for i in range(9):
            v = d(i * tau / 9.0)
            o.poutre(Y * 1.153 + v * 1.055, Y * 10.486 + v * 0.872, 0.092, OR if i % 2 else ENCRE, LAITON)
        blason(o, Y * 2.345 + Z * 1.106, X, 0.71, BLEU if k == 0 else ROUGE)
        g.ajouter(MOTIFS, o)


def sol(o, c, g, centre, w, prof):
    # Des carreaux légèrement nuancés ferment les joints du tapis en rive.
    c.bloc(centre - Y * 0.11, (w, 0.278, prof), PIERRE, GRÈS)
    nx, nz = ceil(w / 4.44), ceil(prof / 4.44)
    for i in range(nx):
        for j in range(nz):
            t = centre + X * w * ((i + 0.5) / nx - 0.5) + Z * prof * ((j + 0.5) / nz - 0.5)
            o.bloc(
                t - Y * 0.036,
                (w / nx - 0.021, 0.129, prof / nz - 0.021),
                melange(LAIT, 0.861 + 0.147 * sin(i * 2.37 + j * 4.613)),
                GRÈS,
            )
            if i and j and (i + j) % 2 == 0:
                g.pose(MOTIFS, "Dallage", t - X * w * 0.5 / nx - Z * prof * 0.5 / nz + Y * 0.029)


def nef(g):
    cle = "cour_ogives"
    o = g.lot(cle, "Nef")
    c = g.contact(cle, "Nef")
    sol(o, c, g, p(0.0, SOL, (NORD + SUD) * 0.5), 51.0, SUD - NORD)
    t = p(0.0, SOL + 0.054, -297.0)
    o.bloc(t, (7.021, 0.018, 144.0), ROUGE, ÉTOFFE)
    for s in (-1, 1):
        for w in (3.116, 3.363):
            o.bloc(t + X * w * s + Y * 0.017, (0.079, 0.012, 143.98), OR, ÉMAIL)
    # Quatre travées dissymétriques de part et d'autre du passage transversal.
    sections = (-242.0, -259.0, -276.0, -293.0, -327.0, -344.0, -361.0, -378.0)
    for j, z in enumerate(sections):
        t = p(0.0, SOL, z)
        for s in (-1, 1):
            q = t + X * s * 12.586
            g.pose(MOTIFS, f"Fût{j % 2}", q, s * pi * 0.5)
            c.fut(q, q + Y * 11.557, 1.381, 1.187, PIERRE, GRÈS, 10)
            o.fut(q + Y * 11.326, q + Y * 24.986, 0.872, 0.643, LAIT, GRÈS, 10)
            lanterne(g, q - X * s * 1.132 + Y * 3.823, -X * s)
            q1 = q - X * s * 1.236 + Y * 10.494
            if j % 2 == 0:
                o.poutre(q1 - Z * 1.827, q1 + Z * 1.827, 0.114, OR, LAITON)
                o.bloc(q1 - Y * 2.722, (0.094, 5.437, 2.966), BLEU, ÉTOFFE)
                blason(o, q1 - Y * 2.716 - X * 0.069 * s, Z * s, 1.212, ROUGE)
            # Ogives des bas-côtés.
            cintre(o, q + Y * 11.427 + X * s * 6.342, X, Z, 6.324, 6.97, 0.329, 0.751, PIERRE, GRÈS, 15)
            if j and j != 4:
                cintre(o, q + Y * 11.49 + Z * 8.5, Z, -X, 8.5, 6.449, 0.516, 0.776, SABLE, GRÈS, 16)
                if z > -300.0:
                    g.pose(OBJETS, "Banc", q + X * s * 2.761 + Z * 6.13, -s * pi * 0.5)
                    g.pose(OBJETS, "Banc", q + X * s * 2.761 + Z * 10.94, -s * pi * 0.5)
        cintre(
            o, t + Y * 11.661, X, Z, 12.58, 11.704, 0.608, 1.16, PIERRE, GRÈS, 22, claveaux=True, cle=0.15
        )
        anneau(o, t + Y * 11.699, X, Y, 12.521, 0.105, OR, LAITON, 23, fin=pi, rayon_v=11.573)
        if j == 0 or j == 7:
            continue
        pied = t + Y * (11.61 if j % 2 else 13.471)
        g.pose(MOTIFS, "Lustre", pied, pi * j * 0.126, 1.412)
        o.poutre(pied + Y * 6.331, t + Y * 24.361, 0.116, OR, LAITON)
        g.eclairer(pied - Y * 0.642, MIEL, 19.767, 4.717)
        g.eclairer(t + Y * 4.583, LIN, 11.64, 1.522)
    # Fenêtre suspendue au-dessus du cœur de la croisée.
    t = p(0.0, SOL, -310.0)
    for i in range(3):
        anneau(
            o,
            t + Y * (24.341 - 0.314 * i),
            X,
            Z,
            6.327 + 2.336 * i,
            0.151,
            OR if i % 2 else AZUR,
            LAITON,
            42,
        )
    g.pose(MOTIFS, "Lustre", t + Y * 11.915, 0.47, 2.415)
    g.eclairer(t + Y * 10.767, FROID, 29.383, 6.471)
    g.eclairer(t + Y * 4.659, MIEL, 15.777, 2.288)
    g.ajouter(cle, o, c)


def montee(o, c, g, s):
    a, b = volee(s)
    axe = Axe([a, b])
    # La collision est une pente continue, chaque nez reste dans un demi-pas du contact.
    joint(o, c, axe, 0.0, axe.fin, 2.27, OMBRE, GRÈS, 0.016, 0.41)
    n = DEMARCHE
    for i in range(n):
        q = p(*axe.position(axe.fin * (i + 0.5) / n))
        if i == 0:
            q -= Y * 0.051
        o.bloc(q - Y * 0.116, (4.557, 0.242, axe.fin / n - 0.007), LAIT, GRÈS)
        o.bloc(q - Y * 0.039, (2.981, 0.106, axe.fin / n), ROUGE, ÉTOFFE)
        for k in (-1, 1):
            o.bloc(q + X * k * 1.314 + Y * 0.024, (0.078, 0.011, axe.fin / n), OR, ÉMAIL)
    for k in (-1, 1):
        for j in range(6):
            w = p(*axe.rive(axe.fin * j / 6.0, 2.167 * k))
            z = p(*axe.rive(axe.fin * (j + 1) / 6.0, 2.167 * k))
            garde(o, c, w, z, nombre=5)
            if j % 2 == 0:
                disque(o, w + Y * 1.217, Y, 0.183, 0.327, MIEL, LAMPE, 8)
                g.eclairer(w + Y * 1.694, MIEL, 6.138, 1.179)
            if j > 1:
                h = w.y - SOL
                for lot in o, c:
                    lot.fut(w - Y * h, w - Y * 0.297, 0.352, 0.272, PIERRE, GRÈS, 8)
    x = AILE * s
    solide(o, c, p(x, BALCON - 0.23, -355.7), (5.618, 0.46, 15.416), SABLE, GRÈS)
    for k in (-1, 1):
        for j in range(3):
            a = p(x + 2.511 * k, BALCON, -348.0 - 5.063 * j)
            garde(o, c, a, a - Z * 5.063, nombre=5)
    for z in (-351.0, -358.0, -366.0):
        q = p(x, SOL, z)
        for lot in o, c:
            lot.fut(q, q + Y * 4.533, 0.719, 0.524, PIERRE, GRÈS, 9)
        for y in (0.363, 3.937):
            disque(o, q + Y * y, Y, 0.817, 0.264, OR, LAITON, 9)


def galerie(g):
    cle = "cour_tribune"
    o = g.lot(cle, "Tribune")
    c = g.contact(cle, "Tribune")
    for s in (-1, 1):
        montee(o, c, g, s)
    solide(o, c, p(0.0, BALCON - 0.221, -366.547), (45.632, 0.442, 6.33), SABLE, GRÈS)
    solide(o, c, p(0.0, BALCON - 0.276, -375.531), (16.47, 0.552, 11.716), SABLE, GRÈS)
    for s in (-1, 1):
        for j in range(3):
            q = p((5.741 * j) * s, BALCON, -363.626)
            pa, pb = q, q + X * 5.741 * s
            garde(o, c, *((pa, pb) if s > 0 else (pb, pa)), nombre=6)
        for j in range(2):
            q = p((8.036 + 7.13 * j) * s, BALCON, -369.457)
            garde(o, c, q, q + X * 7.13 * s, nombre=7)
            q = p(7.941 * s, BALCON, -369.53 - 5.7 * j)
            garde(o, c, q, q - Z * 5.7, nombre=6)
        q = p(22.541 * s, BALCON, -363.466)
        garde(o, c, q, q - Z * 5.94, nombre=6)
        for x in (4.363, 13.011):
            q = p(s * x, SOL, -366.741)
            for lot in o, c:
                lot.fut(q, q + Y * 4.527, 0.63, 0.512, PIERRE, GRÈS, 9)
        for z in (-372.0, -379.961):
            q = p(6.934 * s, SOL, z)
            for lot in o, c:
                lot.fut(q, q + Y * 4.431, 0.896, 0.647, PIERRE, GRÈS, 9)
    trone(g, o, c)
    g.ajouter(cle, o, c)


def trone(g, o, c):
    centre = p(0.0, BALCON, -376.0)
    t = centre
    o.bloc(t + Y * 0.017 + Z * 2.587, (6.714, 0.037, 10.997), ROUGE, ÉTOFFE)
    o.bloc(t + Z * 2.117 + Y * 7.449, (11.384, 0.451, 8.611), ENCRE, BLOC)
    for s in (-1, 1):
        for z in (-1.872, 6.024):
            pied = t + Z * z + X * 5.186 * s
            for lot in o, c:
                lot.fut(pied, pied + Y * 7.349, 0.274, 0.221, PIERRE, GRÈS, 10)
            for h in (0.271, 0.623, 1.143, 5.914, 6.884):
                disque(o, pied + Y * h, Y, 0.347, 0.183, OR, LAITON, 10)
            lanterne(g, pied + Z * 0.291 + Y * 2.651, Z)
        u = t + X * 1.442 * s
        o.fut(u, u + Y * 4.621, 0.207, 0.141, OR, LAITON, 9)
        o.fut(u + Y * 4.567, u + Y * 5.113, 0.241, 0.017, MIEL, LAITON, 8)
        o.taille_douce(u + Y * 1.112 + Z * 0.727, (0.414, 0.247, 1.983), OR, LAITON, k=2, coupe=0.088)
        o.boule(u + Y * 1.264 + Z * 1.639, (0.167,) * 3, MIEL, ÉMAIL, 8, 4)
        o.fut(u + Z * 1.442, u + Z * 1.442 + Y * 1.161, 0.186, 0.114, OR, LAITON, 9)
        o.bloc(t + X * s * 3.861 + Y * 3.471 - Z * 1.483, (2.336, 6.887, 0.213), BLEU, ÉTOFFE)
        blason(o, t + X * s * 3.861 + Y * 3.694 - Z * 1.33, X, 1.012, ROUGE)
    solide(o, c, t + Z * 0.826 + Y * 0.394, (3.119, 0.714, 1.916), NOYER, BLOC)
    solide(o, c, t + Y * 2.207, (3.019, 4.389, 0.419), ENCRE, GRÈS)
    o.taille_douce(t + Y * 0.794 + Z * 0.826, (2.621, 0.289, 1.629), ROUGE, ÉTOFFE, coupe=0.099)
    for i in range(11):
        q = t + X * 0.224 * (i - 5) + Z * 0.193
        o.taille_douce(q + Y * 2.627, (0.21, 3.481, 0.293), ROUGE, ÉTOFFE, coupe=0.076)
    blason(o, t + Y * 3.286 + Z * 0.449, X, 1.261, BLEU)
    rose(o, t + Y * 5.994 + Z * 6.532, X, 1.114, MER)
    g.eclairer(t + Z * 2.672 + Y * 3.473, LIN, 8.36, 2.871)
