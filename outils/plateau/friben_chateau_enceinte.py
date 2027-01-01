"""Barbacane sud, courtines de la couronne et tours de veille."""

from math import sin, cos, tau, pi
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    equerre,
    cintre,
    anneau,
    disque,
    GRÈS,
    BLOC,
    LAITON,
    ÉMAIL,
    FER,
)
from lexio_ville_atelier import solide
from friben_chateau_atelier import (
    TOURS,
    PIERRE,
    LAIT,
    SABLE,
    OMBRE,
    OR,
    ENCRE,
    BLEU,
    AZUR,
    ROUGE,
    flanc,
    lanterne,
    blason,
    fleche,
)
from friben_chateau_plan import CENTRE, RAYON, hauteur


def porte(g, sol):
    cle = "cour_porte"
    o = g.lot(cle, "Barbacane")
    c = g.contact(cle, "Barbacane")
    base = p(0.0, 10.0, 130.0)
    # Le portail indiqué sur le plan mesure 25,65 m entre les axes des montants.
    demi = 12.825
    for s in (-1, 1):
        pilier = base + X * demi * s
        large = pilier + X * s * 5.617
        solide(o, c, large + Y * 8.46, (9.126, 18.617, 5.691), PIERRE, BLOC)
        solide(o, c, pilier + Y * 8.052, (2.187, 17.432, 5.911), LAIT, GRÈS)
        for k in (-1, 1):
            t = pilier + Z * (3.174 * k)
            for i in (-1, 1):
                q = t + X * 0.691 * i
                o.fut(q - Y * 0.817, q + Y * 15.32, 0.587, 0.443, PIERRE, GRÈS, 9)
                for y, e in ((0.443, 0.698), (1.389, 0.628), (6.843, 0.573), (14.311, 0.642)):
                    disque(o, q + Y * y, Y, e, 0.271, OR if i == 1 else SABLE, LAITON, 10)
            blason(o, t + Z * (k * 0.549) + Y * 4.186, X * k, 1.076, BLEU)
            lanterne(g, t + Z * k * 0.629 + Y * 2.293, Z * k)
            for h in (2.183, 9.026):
                flanc(g, "Lancette1", large + Z * (2.827 * k) + Y * h, Z * k, 1.73)
        x, z = 24.681 * s, 127.883
        g.pose(TOURS, "Poivriere2", p(x, hauteur(sol, x, z), z), s * 0.269, (1.452, 1.196, 1.452))
        q = pilier + Y * 15.496
        for lot in o, c:
            lot.fut(q, q + Y * 7.891, 2.447, 2.371, LAIT, GRÈS, 10)
        fleche(o, c, q + Y * 7.57, 2.691, 10.431, 10, 1)
    # Naissance haute et travées en retrait pour voir l'axe du mail à hauteur de marche.
    q = base + Y * 7.034
    cintre(o, q, X, Z, 11.741, 8.269, 1.176, 5.449, PIERRE, GRÈS, 31, claveaux=True, cle=0.22)
    cintre(c, q, X, Z, 11.741, 8.269, 1.153, 5.427, PIERRE, GRÈS, 20)
    solide(o, c, base + Y * 17.248, (26.318, 3.456, 5.589), PIERRE, GRÈS)
    for k in (-1, 1):
        t = q + Z * (2.816 * k)
        for r, h, ton in ((11.833, 8.346, OR), (12.462, 8.978, ENCRE)):
            anneau(o, t, X, Y, r, 0.137, ton, LAITON, 28, fin=pi, rayon_v=h)
        for i in range(-5, 6):
            a = i * pi / 12
            x = 11.844 * sin(a)
            y = 8.332 * cos(a)
            z = t + X * x + Y * y
            o.poutre(z, z + Y * (8.714 - y), 0.32, SABLE, GRÈS, 0.546)
        z = base + Z * (2.882 * k) + Y * 17.147
        o.bloc(z, (24.597, 1.823, 0.312), ENCRE, BLOC)
        for i in range(-3, 4):
            blason(
                o,
                z + X * i * 3.397 + Z * 0.218 * k,
                X * k,
                1.349 if i == 0 else 0.719,
                BLEU if i % 2 else ROUGE,
            )
    o.bloc(base + Y * 19.047, (26.741, 0.379, 6.574), SABLE, GRÈS)
    for i in range(-5, 6):
        for k in (-1, 1):
            z = base + Y * 19.871 + X * i * 2.12 + Z * k * 2.642
            o.bloc(z, (1.071, 1.393, 0.78), LAIT, GRÈS)
            o.bloc(z + Y * 0.714, (1.201, 0.164, 0.911), AZUR, ÉMAIL)
    g.ajouter(cle, o, c)


def courtines(g, sol):
    # Chaque travée s'appuie sur le disque. Les raccords changent de hauteur sous les tourelles.
    n = 144

    def pose(i):
        a = tau * i / n
        x, z = RAYON * sin(a), CENTRE[1] + RAYON * cos(a)
        return p(x, hauteur(sol, x, z), z)

    for j in range(12):
        cle = f"cour_mur{j:02}"
        o = g.lot(cle, f"Courtine{j:02}")
        c = g.contact(cle, f"Courtine{j:02}")
        for i in range(max(j * 12, 1), min((j + 1) * 12, n - 1)):
            a, b = pose(i), pose(i + 1)
            u = b - a
            u.y = 0.0
            r = u.length
            u.normalize()
            v = u.cross(Y)
            t = (a + b) * 0.5
            sol_t = hauteur(sol, t.x, t.z)
            sommet = max(a.y, b.y, sol_t) + 12.791
            bas = min(a.y, b.y, sol_t) - 3.457
            t.y = sommet
            solide(o, c, t - Y * (sommet - bas) * 0.5, (r + 0.358, sommet - bas, 3.641), PIERRE, BLOC, u)
            for y, e, prof, ton in (
                (-3.046, 0.381, 3.956, SABLE),
                (-1.912, 0.135, 4.031, OR),
                (-0.876, 0.712, 4.256, LAIT),
                (-0.236, 0.539, 4.632, OMBRE),
            ):
                o.bloc(t + Y * y, (r + 0.421, e, prof), ton, GRÈS, equerre(u))
            for k in range(7):
                m = t + u * (k - 3) * (r / 7)
                for sign in (-1, 1):
                    q = m + v * (1.576 * sign) + Y * 0.687
                    o.bloc(q, (1.482, 1.512, 1.326), LAIT, GRÈS, equerre(u))
                    o.bloc(q + Y * 0.745, (1.657, 0.248, 1.471), BLEU, ÉMAIL, equerre(u))
            for sign in (-1, 1):
                q = t + v * (1.921 * sign) - Y * 5.473
                for m in (-1, 1):
                    t0 = q + u * 5.229 * m
                    o.bloc(t0, (0.214, 2.112, 0.224), ENCRE, FER, equerre(u))
                    o.bloc(t0 - Y * 1.126, (0.841, 0.241, 0.426), SABLE, GRÈS, equerre(u))
                flanc(g, f"Armes{i % 3}", q + Y * 0.111 + v * 0.071 * sign, v * sign, 1.423, 263)
            h = sommet - bas + 0.192
            q = a + Y * (sommet - a.y)
            if i % 6 == 0:
                g.pose(
                    TOURS,
                    f"Poivriere{(i // 6) % 2}",
                    a,
                    tau * i / n,
                    (1.131, 0.869 + (0.17 if i % 12 == 0 else 0.0), 1.131),
                )
            else:
                solide(o, c, q - Y * h * 0.5, (1.828, h, 4.89), SABLE, GRÈS, u)
                o.bloc(q, (2.245, 0.641, 5.261), PIERRE, GRÈS, equerre(u))
        g.ajouter(cle, o, c)
