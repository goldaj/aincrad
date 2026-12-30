"""Petites ramées pour des silhouettes identifiables aux trois distances.

Coordonnées en mètres dans le repère du tronc. L'auteur dessine les
branches maîtresses. Les pousses secondaires dépendent de la branche et
du rang, jamais de la caméra ni du nombre de feuilles de la voisine.
"""

from math import cos, sin, tau, sqrt
from random import Random

from mathutils import Vector as V

from arbre_du_puits import feuille
from maillage import PLEIN, TRONC, melange


def gerbe(m, pied, milieu, rayon, teinte, cle, densite):
    """Un bouquet étalé. Le cœur est plus petit que l'enveloppe des dernières feuilles."""
    g = Random(cle)
    r = rayon
    if not m.lisible:
        m.boule(milieu, (r * 0.871, r * 0.552, r * 0.769), melange(teinte, 0.792), PLEIN, 7, 5)
        return
    m.fut(pied, milieu, 0.063 * r, 0.014 * r, "53472c", TRONC, 6, cap=False)
    if m.pres:
        m.boule(milieu, (0.491 * r, 0.279 * r, 0.428 * r), melange(teinte, 0.523), PLEIN, 7, 4)
    else:
        m.boule(milieu, (0.756 * r, 0.434 * r, 0.682 * r), melange(teinte, 0.711), PLEIN, 8, 5)
    n = m.echelle(8, 4, 0)
    for k in range(n):
        a = k * 2.399963 + g.uniform(-0.24, 0.24)
        y = g.uniform(-0.391, 0.54)
        d = g.uniform(0.374, 0.792) * r
        p = milieu + V((d * cos(a), r * y * 0.662, d * sin(a)))
        col = melange(teinte, g.uniform(0.693, 1.234) + 0.27 * y)
        if not m.pres:
            m.boule(p, (0.318 * r, 0.213 * r, 0.314 * r), col, PLEIN, 5, 4)
            continue
        m.fut(milieu, p, 0.012 * r, 0.004 * r, "695334", TRONC, 4, cap=False)
        if k % 3 != 1:
            m.boule(p, (0.223 * r, 0.166 * r, 0.231 * r), melange(col, 0.858), PLEIN, 6, 4)
        # Chaque extrémité porte un éventail irrégulier alternant
        # limbes couchés et contre-jours sur la tranche.
        for j in range(densite):
            v = 2.399963 * j + a + 0.15 * g.random()
            t = g.uniform(-0.98, 0.98)
            e = sqrt(1.0 - t * t)
            q = p + V((e * cos(v), 0.626 * t, e * sin(v))) * g.uniform(0.105, 0.337) * r
            ton = melange(col, g.uniform(0.724, 1.179) + t * 0.215)
            l = g.uniform(0.086, 0.172) * min(1.539, r + 0.12)
            for s in (-0.844, 0.231, 1.577):
                feuille(m, q, v + s + g.uniform(-0.237, 0.287), l * g.uniform(0.683, 1.204), g, ton)


def ramure(m, tronc, cimes, rayon, gamme, cle, *, densite=15):
    """Chaque entrée décrit l'attache au tronc, le bout et la taille d'un bouquet.

    Les attaches utilisent les indices de la liste de points du tronc.
    Le raccord au pied ne dépend donc ni de la courbure ni de la hauteur.
    """
    for j, (indice, x, y, z, r) in enumerate(cimes):
        g = Random(cle + 73 * j)
        pied = V(tronc[indice])
        fin = V((x, y, z))
        biais = V((z * 0.059, g.uniform(0.181, 0.591), -x * 0.059))
        arc = [pied, pied.lerp(fin, 0.361) + biais, pied.lerp(fin, 0.712) + biais * 0.601, fin]
        if m.lisible:
            m.courbe(
                arc,
                [rayon * 0.376, rayon * 0.216, rayon * 0.079, rayon * 0.031],
                "524934",
                TRONC,
                n=m.echelle(8, 5, 4),
                lisser=True,
            )
        col = g.choice(gamme)
        # Une forme maîtresse et des touffes en porte-à-faux.
        gerbe(m, arc[-2], fin, r, col, cle + 19 * j, densite)
        for k in range(3):
            a = tau * k / 3.0 + j * 1.178 + g.uniform(-0.419, 0.519)
            d = g.uniform(0.528, 0.914) * r
            q = fin + V((d * cos(a), r * g.uniform(-0.466, 0.481), d * sin(a)))
            gerbe(
                m,
                arc[-1 - k % 2],
                q,
                r * g.uniform(0.531, 0.792),
                melange(col, 0.884 + (q.y - y) * 0.157),
                cle + 991 * j + 27 * k + 431,
                densite - 3,
            )
