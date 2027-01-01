"""Petites formes de cavité. Les profils et les appuis sont fournis par le lieu."""

from math import cos, sin, pi, tau
from random import Random

from maillage import GRAVURE, LIMBE, ROC, SILEX, Y, melange, rgb


def marier(a, b, t):
    return tuple(x * (1 - t) + y * t for x, y in zip(rgb(a), rgb(b)))


def draperie(o, profil, plis, ampleur, tons, graine, nacre=0.5):
    """Plis traversants, deux peaux réunies par une tranche polie.

    profil(u) donne les deux extrémités d'une génératrice verticale. Le
    dessus entre dans la roche à chaque échantillon, même en voûte oblique.
    Le bord et les deux bandes de croissance suivent la découpe des plis.
    """
    r = Random(graine)
    gangue, ambre, lait, bord = tons
    phase = r.uniform(0, tau)
    n = 6 * plis
    attaches = [profil(i / n) for i in range(n + 1)]
    lignes = [[], []]
    for i in range(n + 1):
        u = i / n
        a, b = attaches[i]
        if a.y <= b.y:
            raise ValueError(f"Draperie {graine} retournée en {u:.3f}")
        gauche, droite = attaches[max(0, i - 1)][0], attaches[min(n, i + 1)][0]
        normale = (droite - gauche).cross(Y).normalized()
        angle = u * tau * plis + 0.62 * cos(4 * pi * u + phase) + phase
        ombre = 0.72 + 0.26 * sin(angle)
        d = ampleur * (0.72 * sin(angle) + 0.43 * cos(phase + 11 * u))
        bordure = sin(2 * angle + 0.44)
        decalage = 0.035 * cos(5 * pi * u + phase)
        f = 0.93 + 0.053 * sin(angle - 0.56) + 0.017 * bordure
        for cote, ligne in zip((-1, 1), lignes):
            rang = []
            for t, ton, verre in (
                (0.0, gangue, 0.0),
                (0.35 + decalage, marier(gangue, ambre, 0.64), 0.0),
                (0.67 + decalage, ambre, 0.16),
                (0.75 + decalage, lait, 0.35),
                (0.80 + decalage, ambre, 0.22),
                (0.94, marier(lait, ambre, 0.26), 0.49),
                (1.0, bord, 0.96),
            ):
                ep = ampleur * (0.38 - 0.319 * t) + 0.004
                p = a.lerp(b, t * f) + normale * (d * (0.57 + t * 0.43) + ep * cote)
                rang.append((p, melange(ton, ombre + t * 0.153), verre * nacre))
            ligne.append(rang)

    def peau(v, mat):
        pts, tons, verre = zip(*v)
        o.face(pts, mat=mat, tons=tons, vent=verre)

    for cote, ligne in enumerate(lignes):
        for i in range(n):
            g, d = ligne[i], ligne[i + 1]
            for j in range(len(g) - 1):
                face = (g[j], g[j + 1], d[j + 1], d[j])
                peau(face if cote else face[::-1], SILEX if j < 2 else GRAVURE)
    for i in range(n):
        a, b = lignes[0][i], lignes[1][i]
        c, d = lignes[0][i + 1], lignes[1][i + 1]
        peau((a[-1], c[-1], d[-1], b[-1]), GRAVURE)
    for i in (0, n):
        a, b = lignes[0][i], lignes[1][i]
        for j in range(len(a) - 1):
            face = (a[j], b[j], b[j + 1], a[j + 1])
            peau(face if i == n else face[::-1], SILEX)


def banc_rocheux(o, sections, u, v, ton, graine, pans=23, eclat=0.16):
    """Construire à la cote finale pour que les normales suivent les pentes.

    Chaque section donne un centre et deux demi-axes portés par u et v.
    v × u pointe dans le sens d'avancement. Les joints irréguliers se
    raccordent d'un anneau au suivant, même dans une strate inclinée.
    """
    r = Random(graine)
    phase = r.uniform(0, tau)
    rangs = []
    for j, (p, rx, rz) in enumerate(sections):
        ligne = []
        for i in range(pans):
            a = tau * i / pans
            cassure = 0.091 * sin(5 * a + phase + 0.31 * j) + 0.058 * cos(9 * a + phase - 0.45 * j)
            distance = (1 + cassure) * r.uniform(0.962, 1.038)
            sommet = p + (u * (rx * cos(a)) + v * (rz * sin(a))) * distance
            sommet += v.cross(u) * r.uniform(-0.081, 0.081) * min(rx, rz, 1.0)
            couleur = melange(
                ton,
                (0.887 + 0.086 * sin(3 * a + phase) + 0.198 * sin(0.61 * j + 0.74 * i))
                * r.uniform(0.896, 1.091),
            )
            ligne.append((sommet, couleur))
        rangs.append(ligne)

    def tangente(j, i):
        return rangs[min(j + 1, len(rangs) - 1)][i][0] - rangs[max(0, j - 1)][i][0]

    for j in range(len(rangs) - 1):
        for i in range(pans):
            coins = ((j, i - 1), (j + 1, i - 1), (j + 1, i), (j, i))
            points, tons = zip(*(rangs[k][m] for k, m in coins))
            normale = (points[1] - points[0]).cross(points[3] - points[0]).normalized()
            direction = []
            for k, m in coins:
                ligne = rangs[k]
                t = ligne[(m + 1) % pans][0] - ligne[m - 1][0]
                n = tangente(k, m).cross(t).normalized()
                direction.append(n.lerp(normale, eclat).normalized())
            o.face(points, mat=ROC, tons=tons, normales=direction)
    for ligne in (rangs[0], rangs[-1][::-1]):
        points, tons = zip(*ligne)
        o.face(points, mat=ROC, tons=tons)


def conque(o, p, avant, rayon, tons, phase, humide=False):
    """Éventail de polypore. Le talon s'enfonce dans la souche."""
    aile = Y.cross(avant)
    culot, brun, nervure, liseré = tons
    k = 12
    a = p + Y * (0.174 * rayon) - avant * rayon * 0.21
    b = p - Y * (0.24 * rayon) - avant * rayon * 0.16
    precedent = None
    for i in range(k + 1):
        alpha = (i / k - 0.5) * pi * 1.17
        u = avant * cos(alpha) + aile * sin(alpha) * 1.19
        t = rayon * (1 + 0.064 * cos(phase + alpha * 5.4) + 0.034 * sin(alpha * 9.0))
        c = p + u * t + Y * (rayon * (0.09 * cos(phase * 2 + alpha * 3) + 0.067 * cos(alpha)))
        anneaux = (a, a.lerp(c, 0.61) + Y * rayon * 0.151, c + Y * rayon * 0.042, c - Y * rayon * 0.051, b)
        if precedent:
            d, e, f = precedent[1:-1]
            h, j, l = anneaux[1:-1]
            o.face((a, d, h), mat=LIMBE, tons=(culot, brun, brun))
            o.face(
                (d, e, j, h),
                mat=GRAVURE if humide else LIMBE,
                tons=(brun, nervure, nervure, brun),
                vent=(0.05, 0.44, 0.44, 0.05),
            )
            o.face((e, f, l, j), liseré, GRAVURE, vent=0.64 if humide else 0.32)
            o.face((f, b, l), mat=LIMBE, tons=(liseré, culot, melange(brun, 1.31 if i % 2 else 0.72)))
        precedent = anneaux


def gerbe(o, p, n, rayon, ton, graine, brins=8):
    """Lames en V rayonnant autour d'une fissure, à double pointe asymétrique."""
    r = Random(graine)
    v = (Y + n * 0.431).normalized()
    u = Y.cross(n).normalized()
    for i in range(brins):
        f = i / max(1, brins - 1)
        w = rayon * r.uniform(0.039, 0.099)
        h = rayon * (0.55 + 0.45 * sin(pi * f)) * r.uniform(0.56, 1.16)
        racine = p + u * (rayon * 0.45 * (f - 0.5)) - Y * 0.083
        d = (v + u * (f - 0.5) * 1.95 + n * r.uniform(-0.524, 0.727)).normalized()
        fil = d.cross(n).normalized()
        joue = d.cross(fil)
        sommet = racine + d * h
        e = sommet - d * (w * 1.57)
        bas = [racine + g * 0.67 * w for g in (fil, joue, -fil, -joue)]
        col = [e + g * w for g in (fil, joue, -fil, -joue)]
        for j in range(4):
            k = r.uniform(0.42, 1.09)
            bord = melange(ton, k)
            pied = marier("203846", bord, 0.17)
            o.face(
                (bas[j - 1], bas[j], col[j], col[j - 1]),
                mat=GRAVURE,
                tons=(pied, pied, bord, bord),
                vent=(0.0, 0.0, 0.87, 0.87),
            )
            o.face(
                (col[j - 1], col[j], sommet),
                mat=GRAVURE,
                tons=(bord, melange(bord, 0.77), marier(ton, "fffdf2", 0.77)),
                vent=(0.67, 0.67, 1.0),
            )
        o.face(bas[::-1], "344954", SILEX)
