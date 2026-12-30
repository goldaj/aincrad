"""Galerie au vent, avec appui, rebord et tracé issus d'une seule couronne."""

from math import sin, cos, tau, pi, sqrt, atan2
from maillage import BOIS, LAITON, ÉMAIL
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from colimacon import p, secteur


def couronne_plan(d, x, y, z, ri, re):
    n = 48
    dz = 2 * re / n
    for j in range(n):
        q = (j + 0.5) * dz - re
        u = sqrt(max(ri * ri - q * q, 0))
        v = sqrt(max(re * re - q * q, 0))
        if v - u < 0.023:
            continue
        for k in (-1, 1):
            d.piece(x + k * (u + v) * 0.5, z + q, v - u, dz + 0.004, y=y, sol=False)


def ceinture(m, s, ton, porte):
    """Bandeaux de bois sous le toit. Petits goujons et quincaillerie des poteaux."""
    for i in range(32):
        u, v = i * tau / 32, (i + 1) * tau / 32
        a = (v + u) * 0.5
        for k in range(2):
            b = u + (v - u) * k * 0.5
            w = b + (v - u) * 0.5
            for y, ri, l, h, c in ((10.837, 4.479, 4.682, 0.096, NOYER), (8.461, 4.726, 4.893, 0.112, CHENE)):
                if y < 9.0 and abs((a - porte + pi) % tau - pi) < 0.171:
                    continue
                secteur(m, ri * s, l * s, y * s, h * s, b, w, c, BOIS)
        with m.repere(a=-u):
            r = 6.416 * s
            m.taille_douce((0, 8.483 * s, r), (0.217, 0.236, 0.214), NOYER, BOIS, coupe=0.019)
            m.bloc((0, 9.331 * s, r), (0.151, 0.128, 0.156), ton, ÉMAIL)
            m.bloc((0, 9.462 * s, r), (0.162, 0.091, 0.159), BRONZE, LAITON)
            for y in (8.47, 9.337):
                m.disque(0, y * s, r - 0.083, 0.025, OR, LAITON, 7, 0.046)
            if i % 4 == 0:
                m.boule((0, 9.543 * s, r), (0.089, 0.089, 0.089), OR, LAITON, 10, 5)
        if i % 2:
            for j in range(1, 5):
                t = u + j * (v - u) / 5
                m.poutre(p(t, 6.389 * s, 8.371 * s), p(t, 6.389 * s, 9.388 * s), 0.048, CHENE)
        else:
            for k in (-1, 1):
                m.poutre(
                    p(u, 6.41 * s, (9.096 + 0.323 * k) * s),
                    p(v, 6.41 * s, (9.096 - 0.323 * k) * s),
                    0.052,
                    CHENE,
                )


def coursive(b):
    d, s = b.d, b.s
    x, z, r, a, y = d.plan["coursive"]
    couronne_plan(d, x, y, z, 4.878 * s, 6.372 * s)
    m = d.lot("Galerie")
    with m.repere(x, 0, z, b.a):
        ceinture(m, s, b.couleur, a + b.a)
    with d.appuis.repere(x, 0, z):
        for j in range(64):
            u, v = j * tau / 64, (j + 1) * tau / 64
            d.appuis.face([p(u, 4.761 * s, y), p(u, 6.536 * s, y), p(v, 6.536 * s, y), p(v, 4.761 * s, y)])
            d.appuis.face(
                [p(u, 6.378 * s, y), p(u, 6.378 * s, y + 1.151), p(v, 6.378 * s, y + 1.151), p(v, 6.378 * s, y)]
            )
    # Le dernier plancher intérieur et la galerie viennent mourir sous la même marche.
    with m.repere(x, y, z, -a):
        m.bloc((0, 0.018, 4.901 * s), (1.344 * s, 0.082, 0.578 * s), NOYER, BOIS)
        m.bloc((0, 0.061, 4.969 * s), (1.302 * s, 0.009, 0.038), BRONZE, LAITON)

    def pose(nom, angle, decalage, inclinaison, champ=65):
        e = (x + r * sin(angle), y + 1.67, z + r * cos(angle))
        d.vue(
            nom,
            e,
            (e[0] + 23 * sin(angle + decalage), e[1] + inclinaison * 23, e[2] + 23 * cos(angle + decalage)),
            champ,
        )

    b.repere("Galerie", r * sin(a), r * cos(a), 2)
    pose("coursive", a, 1.426, -0.224, 72)
    pose("sous_voiles", -b.a - 0.541, 0.893, 0.615, 72)
    pose("au_vent", -b.a, 0.357, -0.401, 65)
    pose("cote_est", a, -0.015, -0.293, 64)
    pose("cote_ouest", a + pi, -0.043, -0.353, 64)
    pose("retour_galerie", a, pi, -0.086, 82)
    # Reconstituer en coordonnées de la pièce un point du plateau.
    cap = atan2(*d.plan["dehors"])
    for cle, tx, tz, ty in (("vers_place", 3019.0, -3298.0, 14.1), ("passerelle", 3074.0, -3301.0, 14.0)):
        dx, dz = tx - b.g[3], tz - b.g[11]
        u, v = cos(cap) * dx - sin(cap) * dz, sin(cap) * dx + cos(cap) * dz
        t = atan2(u, v)
        d.vue(
            cle,
            (x + r * sin(t), y + 1.67, z + r * cos(t)),
            (x + u, ty - b.g[7], z + v),
            51 if cle == "vers_place" else 45,
        )
