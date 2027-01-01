"""Les deux ailes accessibles. Cabinet des cartes, table dressée et galerie d'astronomie."""

from math import cos, sin, pi, tau
from random import Random
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    cintre,
    anneau,
    disque,
    GRÈS,
    BLOC,
    LAITON,
    ÉMAIL,
    FER,
    BOIS,
    LAMPE,
)
from lexio_ville_atelier import solide
from friben_chateau_atelier import (
    OBJETS,
    PIERRE,
    LAIT,
    SABLE,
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
    VERT,
    blason,
    fleche,
)
from friben_chateau_plan import SOL
from friben_chateau_salle import sol, MOTIFS


def modeles(g):
    r = Random(8808)
    o = g.lot(OBJETS, "Archives", modele=True)
    c = g.contact(OBJETS, "Archives")
    c.bloc(Y * 1.713, (4.466, 3.447, 0.796), ENCRE, BLOC)
    o.bloc(Y * 1.686 - Z * 0.343, (4.399, 3.434, 0.086), NOYER, BOIS)
    for k in (-1, 0, 1):
        t = X * k * 2.091
        o.bloc(t + Y * 1.633, (0.119, 3.311, 0.796), NOYER, BOIS)
        for h in (0.244, 2.911):
            o.bloc(t + Y * h + Z * 0.386, (0.17, 0.084, 0.093), OR, LAITON)
    for j in range(6):
        t = Y * (0.171 + j * 0.618)
        o.bloc(t, (4.453, 0.118, 0.838), NOYER, BOIS)
        if j == 5:
            break
        for k in (-1, 1):
            for i in range(10):
                h = r.uniform(0.287, 0.517)
                z = t + X * k * (0.19 + 0.184 * i) + Y * (h * 0.5 + 0.066) + Z * r.uniform(0.047, 0.16)
                ton = r.choice((ENCRE, ROUGE, VERT, NOYER, AZUR, SABLE))
                o.bloc(z, (0.154, h, 0.392), ton, BLOC)
                for y in (0.22, 0.73):
                    o.bloc(z + Y * h * (y - 0.5) + Z * 0.202, (0.143, 0.017, 0.024), OR, LAITON)
    o.bloc(Y * 3.381, (4.647, 0.198, 0.913), OR, LAITON)
    g.ajouter(OBJETS, o, c)
    o = g.lot(MOTIFS, "Couvert", modele=True)
    disque(o, Y * 0.026, Y, 0.284, 0.037, LAIT, ÉMAIL, 13)
    anneau(o, Y * 0.051, X, Z, 0.241, 0.011, OR, LAITON, 15)
    for k in (-1, 1):
        t = X * 0.341 * k + Y * 0.037
        o.poutre(t - Z * 0.119, t + Z * 0.194, 0.024, OR, LAITON, 0.03)
        o.boule(t - Z * 0.164, (0.036, 0.024, 0.081), MIEL, ÉMAIL, 6, 3)
    t = X * 0.217 - Z * 0.353
    disque(o, t + Y * 0.033, Y, 0.082, 0.026, OR, LAITON, 9)
    o.fut(t, t + Y * 0.16, 0.023, 0.019, OR, LAITON, 7)
    o.fut(t + Y * 0.144, t + Y * 0.31, 0.041, 0.087, OR, LAITON, 10)
    disque(o, t + Y * 0.311, Y, 0.069, 0.018, ROUGE, ÉMAIL, 9)
    g.ajouter(MOTIFS, o)
    o = g.lot(MOTIFS, "Compotier", modele=True)
    o.fut(Y * 0.02, Y * 0.228, 0.244, 0.438, OR, LAITON, 11)
    for i in range(13):
        t = d(i * 2.39) * r.uniform(0.101, 0.371) + Y * (0.33 if i < 9 else 0.46)
        o.boule(t, (0.128, 0.134, 0.121), r.choice((ROUGE, "df8d3f", "f1c74c", VERT)), ÉMAIL, 7, 4)
        o.poutre(t, t - X * 0.046 + Y * 0.166, 0.024, NOYER, BOIS)
    g.ajouter(MOTIFS, o)


def cabinet(g, o, c):
    # La table ovale reprend le lac annulaire et les deux chaussées sans tracer de raccourci.
    t = p(-65.0, SOL, -302.5)
    disque(c, t + Y * 0.572, Y, 3.371, 1.093, ENCRE, FER, 24)
    disque(o, t + Y * 0.958, Y, 3.453, 0.292, NOYER, BOIS, 32)
    for i in range(8):
        f = t + d(i * tau / 8.0) * 2.711
        o.fut(f, f + Y * 1.039, 0.264, 0.197, OR, LAITON, 8)
    q = t + Y * 1.109
    disque(o, q, Y, 3.209, 0.027, VERT, ÉMAIL, 36)
    disque(o, q + Y * 0.018, Y, 2.497, 0.033, MER, ÉMAIL, 36)
    disque(o, q + Y * 0.057, Y, 1.891, 0.081, VERT, ÉMAIL, 36)
    for i in range(4):
        anneau(o, q + Y * 0.049, X, Z, 1.943 + i * 0.168, 0.013, CIEL, ÉMAIL, 31)
    for k in (-1, 1):
        o.bloc(q + Z * k * 2.227 + Y * 0.124, (0.118, 0.088, 0.866), LAIT, GRÈS)
    for i in range(9):
        a = i * tau / 9
        z = q + d(a) * 0.481 + Y * 0.087
        o.fut(z, z + Y * 0.237, 0.081, 0.074, LAIT, GRÈS, 7)
        o.fut(z + Y * 0.236, z + Y * 0.418, 0.102, 0.016, BLEU, ÉMAIL, 7)
    disque(o, q - Z * 2.817 + Y * 0.223, Y, 0.118, 0.388, LAIT, GRÈS, 11)
    disque(o, q + Z * 2.683 + Y * 0.154, Y, 0.322, 0.236, SABLE, GRÈS, 11)
    for j in range(6):
        for x in (-102.0, -42.0):
            g.pose(OBJETS, "Archives", p(x + (j - 2.5) * 4.848, SOL, -297.136), pi)
    for x in (-47.0, -85.0):
        g.pose(OBJETS, "Banc", p(x, SOL, -301.32), pi)
    g.eclairer(t + Y * 3.961, FROID, 7.399, 1.837)
    # Grande table, service et candélabres dans l'autre moitié du cabinet.
    table = p(-70.0, SOL, -317.397)
    solide(o, c, table + Y * 0.918, (22.44, 0.199, 2.834), NOYER, BOIS)
    for i in range(-4, 5):
        a = table + X * 2.436 * i
        for k in (-1, 1):
            g.pose(OBJETS, "Banc", a + Z * 2.241 * k, pi if k == 1 else 0.0, 0.771)
            for x in (-0.516, 0.516):
                g.pose(
                    MOTIFS, "Couvert", a + X * x + Z * 0.973 * k + Y * 1.026, 0.0 if k == 1 else pi, 1.0, 86
                )
            if i % 2 == 0:
                solide(o, c, a + Y * 0.448 + Z * 0.841 * k, (0.329, 0.889, 0.316), NOYER, BOIS)
        if i % 2:
            g.pose(MOTIFS, "Compotier", a + Y * 1.021, 0.0, 1.0, 88)
        else:
            t = a + Y * 1.017
            o.fut(t, t + Y * 0.683, 0.108, 0.031, OR, LAITON, 8)
            for k in (-1, 0, 1):
                q = t + Y * 0.68 + X * 0.296 * k
                o.poutre(t + Y * 0.454, q, 0.044, OR, LAITON)
                o.fut(q, q + Y * 0.313, 0.062, 0.054, LAIT, GRÈS, 8)
                o.boule(q + Y * 0.362, (0.048, 0.109, 0.047), MIEL, LAMPE, 6, 3)
            g.eclairer(t + Y * 1.303, MIEL, 5.166, 1.344)


def observatoire(g, o, c):
    t = p(73.0, SOL, -321.129)
    # Les trois buffets font face à la porte du transept. Les tuyaux sont fixes.
    solide(o, c, t + Y * 1.011, (22.147, 2.011, 2.748), NOYER, BOIS)
    for i in range(-21, 22):
        h = 6.872 + 2.748 * cos(i * pi / 8.0) - 0.061 * abs(i)
        z = t + X * i * 0.474 + Y * 1.952
        o.fut(z, z + Y * h, 0.207, 0.207, OR if i % 4 == 0 else SABLE, LAITON, 10)
        o.fut(z - Y * 0.631, z, 0.063, 0.193, OR, LAITON, 9)
        for y in (0.488, h - 0.193):
            disque(o, z + Y * y, Y, 0.235, 0.118, MIEL, LAITON, 10)
        o.bloc(z + Y * 0.779 + Z * 0.206, (0.199, 0.263, 0.049), ENCRE, FER)
    for i in (-1, 0, 1):
        q = t + X * i * 7.592
        for k in (-1, 1):
            a = q + X * k * 3.42 + Z * 0.472
            o.fut(a, a + Y * 9.39, 0.319, 0.276, NOYER, BOIS, 9)
            fleche(o, None, a + Y * 9.291, 0.681, 2.193, 8, 1)
        cintre(o, q + Z * 0.589 + Y * 8.789, X, Z, 3.469, 2.817, 0.411, 0.682, NOYER, BOIS, 16)
        blason(o, q + Y * 9.633 + Z * 0.886, X, 0.831, BLEU)
        g.eclairer(q + Y * 5.113 + Z * 2.779, MIEL, 9.917, 1.941)
    pupitre = t + Z * 2.37
    solide(o, c, pupitre + Y * 0.618, (3.586, 1.203, 1.083), NOYER, BOIS)
    for i in range(32):
        a = pupitre + X * 0.091 * (i - 15.5) + Y * 1.262
        o.bloc(a, (0.087, 0.076, 0.466), LIN, GRÈS)
        if i % 7 not in (2, 6):
            o.bloc(a + X * 0.044 + Y * 0.067 - Z * 0.083, (0.054, 0.073, 0.237), ENCRE, FER)
    g.pose(OBJETS, "Banc", pupitre + Z * 1.347, pi)
    globe = p(76.0, SOL, -302.633)
    for lot in o, c:
        lot.fut(globe, globe + Y * 1.331, 2.047, 1.779, PIERRE, GRÈS, 14)
    c.fut(globe + Y * 1.167, globe + Y * 7.041, 2.432, 2.671, SABLE, GRÈS, 10)
    z = globe + Y * 4.242
    for i in range(4):
        v = d(i * pi / 4.0)
        anneau(o, z, v, Y, 2.878 - 0.146 * i, 0.078, OR, LAITON, 36)
    anneau(o, z, X, Y * 0.516 + Z * 0.864, 3.071, 0.175, ENCRE, FER, 39)
    for j in range(19):
        t = z + (X * cos(j * tau / 19.0) + (Y * 0.516 + Z * 0.864) * sin(j * tau / 19.0)) * 3.071
        o.boule(t, (0.134,) * 3, MIEL, LAMPE, 7, 4)
    o.boule(z, (1.226,) * 3, MER, ÉMAIL, 18, 8)
    o.poutre(globe + Y * 1.097, globe + Y * 7.411, 0.118, OR, LAITON)
    g.eclairer(z - Z * 1.917, FROID, 11.774, 2.467)


def construire(g):
    modeles(g)
    for s in (-1, 1):
        cle = f"cour_cabinet{int(s > 0)}"
        o = g.lot(cle, "Buffets" if s == 1 else "Cartes")
        c = g.contact(cle, "Buffets" if s == 1 else "Cartes")
        sol(o, c, g, p(s * 70.0, SOL, -310.0), 89.0, 26.976)
        for i in range(5):
            r = p(s * (33.0 + 17.0 * i), SOL, -310.0)
            cintre(o, r + Y * 6.166, Z, -X, 13.246, 7.33, 0.342, 0.806, SABLE, GRÈS, 18)
            t = r + Y * 8.691
            g.pose(MOTIFS, "Lustre", t, 0.0, 1.074)
            o.poutre(t + Y * 4.846, t + Y * 5.651, 0.131, OR, LAITON)
            g.eclairer(t - Y * 0.854, LIN, 19.65, 4.249)
            g.eclairer(t - Y * 5.461, LIN, 10.481, 1.524)
        if s == 1:
            observatoire(g, o, c)
        else:
            cabinet(g, o, c)
        g.ajouter(cle, o, c)
