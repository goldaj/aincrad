"""Tours habitables. Plancher rayonnant, trémie et escalier sur le même tracé polaire."""

from math import tau, pi, sin, cos, sqrt
from random import Random
from maillage import BOIS, GRÈS, LAITON, ÉMAIL, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import cercle

N = 64
PAS = tau / N
# Un palier de six secteurs sépare les volées. Les arêtes des marches restent
# directement au-dessus des extrémités de l'appui incliné.
PALIER = 3
MARCHES = N // 2 - 2 * PALIER
LARGEUR = 1.414


def p(a, r, y):
    return r * sin(a), y, r * cos(a)


def secteur(m, ri, re, y, ep, a, b, c, mat=BOIS):
    """Madrier en éventail ou claveau. Tous les chants sont visibles depuis le dessous."""
    bas = y - ep
    l = [p(a, ri, y), p(a, re, y), p(b, re, y), p(b, ri, y)]
    h = [p(a, ri, bas), p(a, re, bas), p(b, re, bas), p(b, ri, bas)]
    m.face(l, c, mat)
    m.face(h[::-1], melange(c, 0.818), mat)
    for i in range(4):
        m.face([h[i - 1], h[i], l[i], l[i - 1]], melange(c, 0.924), mat)


def donnees(n, rayon):
    a = pi * 0.5 + n * pi + PALIER * PAS
    return a, a + MARCHES * PAS, rayon - 0.177 - LARGEUR * 0.5


def trajet(n, rayon, bas, haut, *, pas=2):
    """Ligne de marche au centre réel, pour essais et calcul des points d'étape."""
    a, b, r = donnees(n, rayon)
    v = [p(a - 0.164, r, bas)]
    for i in range(0, MARCHES + 1, pas):
        v.append(p(a + i * PAS, r, bas + (haut - bas) * i / MARCHES))
    v.append(p(b + 0.164, r, haut))
    return v


def degres(d, x, z, bas, haut, n, rayon, ton):
    m = d.lot("Escaliers")
    appuis = d.appuis
    a, b, r = donnees(n, rayon)
    ri, re = r - LARGEUR * 0.5, r + LARGEUR * 0.5
    k = (haut - bas) / MARCHES
    positions = trajet(n, rayon, bas, haut)[1:-1]
    for v, w in zip(positions, positions[1:]):
        d.plan["volees"].append([x + v[0], v[1], z + v[2], x + w[0], w[1], z + w[2], LARGEUR])
    with m.repere(x, bas, z), appuis.repere(x, bas, z):
        # Recouvrement sous les deux raccords. Après conversion en flottants, deux
        # arêtes coïncidentes peuvent laisser passer un rayon au dernier degré.
        for angle, sol in ((a, 0.0), (b, haut - bas)):
            u, v = angle - 0.021, angle + 0.021
            appuis.face(
                [p(u, ri, sol - 0.051), p(u, re, sol - 0.051), p(v, re, sol - 0.051), p(v, ri, sol - 0.051)]
            )
        for i in range(MARCHES):
            u, v = a + i * PAS, a + (i + 1) * PAS
            h = i * k
            # Les triangles des deux bords suivent le même pas angulaire.
            l = [p(u, ri, h), p(u, re, h), p(v, re, h + k), p(v, ri, h + k)]
            appuis.face(l[:3])
            appuis.face([l[0], l[2], l[3]])
            secteur(
                m,
                ri,
                re,
                h + k - 0.007,
                0.079,
                u - 0.0027,
                v - 0.001,
                melange(CHENE, 0.917 + 0.118 * cos(i * 4.227)),
            )
            secteur(m, ri + 0.015, re - 0.015, h + k - 0.061, k - 0.036, u + 0.002, u + 0.011, NOYER)
            m.poutre(
                p(u + 0.005, ri + 0.089, h + k - 0.01),
                p(u + 0.005, re - 0.089, h + k - 0.01),
                0.019,
                BRONZE,
                LAITON,
            )
            for s, t in ((-1, ri), (1, re)):
                # Les montants solides ont la même pente que la main courante.
                appuis.face(
                    [p(u, t, h - 0.181), p(u, t, h + 1.05), p(v, t, h + k + 1.05), p(v, t, h + k - 0.181)]
                )
                for y, e, c in (
                    (-0.075, 0.178, NOYER),
                    (0.114, 0.077, ton),
                    (0.879, 0.051, BRONZE),
                    (0.995, 0.094, ton),
                ):
                    m.poutre(p(u, t, h + y), p(v, t, h + k + y), e, c, BOIS if c != BRONZE else LAITON)
                if i % 2 == 0:
                    m.fut(p(u, t, h - 0.024), p(u, t, h + 1.038), 0.055, 0.046, NOYER, BOIS, 8)
                    m.couronne(*p(u, t, h + 0.774), 0.062, 0.129, BRONZE, LAITON, 8)
                    if i % 6 == 0:
                        m.boule(p(u, t, h + 1.072), (0.071, 0.077, 0.071), OR, LAITON, 7, 4)
                else:
                    m.poutre(p(u, t, h + 0.141), p(u, t, h + 0.911), 0.042, ton)
        for t in (ri, re):
            m.fut(p(b, t, haut - bas - 0.192), p(b, t, haut - bas + 1.03), 0.077, 0.062, NOYER, BOIS, 9)
            m.boule(p(b, t, haut - bas + 1.085), (0.089, 0.094, 0.089), OR, LAITON, 8, 4)


def rambarde(m, l, t, h, y=0.0):
    for k, j in enumerate((0.1, 0.781, 0.934, 1.008)):
        a, b = (l[0], y + j, l[2]), (t[0], y + j, t[2])
        m.poutre(a, b, 0.078 if k != 2 else 0.036, NOYER if k != 2 else BRONZE, BOIS if k != 2 else LAITON)
    if h:
        m.fut(l, (l[0], y + 1.057, l[2]), 0.057, 0.05, CHENE, BOIS, 8)
        m.boule((l[0], y + 1.081, l[2]), (0.072, 0.081, 0.072), BRONZE, LAITON, 8, 4)
    else:
        m.poutre(l, (l[0], y + 1.0, l[2]), 0.052, CHENE)


def assise_plan(d, x, y, z, r, creux=None):
    """Bandes jointives. Affecter à la carte la même demi-couronne vide que dans la salle."""
    nb = 36
    pas = 2 * r / nb
    for j in range(nb):
        q = pas * (j + 0.5) - r
        l = sqrt(max(r * r - q * q, 0.0))
        if creux:
            a, b, u = creux
            # La trémie commence au nord ou au sud, entre les deux paliers.
            cote = -1 if cos((a + b) * 0.5) < 0 else 1
            if q * cote > 0:
                fin = min(l, abs(q) / sin(PALIER * PAS) * cos(PALIER * PAS))
                debut = min(fin, sqrt(max((u - 0.5 * LARGEUR) ** 2 - q * q, 0.0)))
                if debut > 0.012:
                    d.piece(x, z + q, 2 * debut, pas + 0.003, y=y, sol=False)
                if l - fin > 0.013:
                    for s in (-1, 1):
                        d.piece(x + s * 0.5 * (l + fin), z + q, l - fin, pas + 0.003, y=y, sol=False)
                continue
        d.piece(x, z + q, 2 * l, pas + 0.003, y=y, sol=False)


def disque(d, x, z, y, n, rayon, ton):
    """Vide de chaque volée retiré du plancher, des appuis et du tracé de la carte."""
    m = d.lot("Planchers")
    appuis = d.appuis
    trou = donnees(n - 1, rayon) if n else None
    if trou:
        a, b, r = trou
        a, b = a % tau, b % tau
        ri = r - LARGEUR * 0.5 - 0.071
    assise_plan(d, x, y, z, rayon, trou)
    g = Random(139 + n)
    with m.repere(x, y, z), appuis.repere(x, y, z):
        for j in range(N):
            u, v = j * PAS, (j + 1) * PAS
            t = (u + v) * 0.5
            vide = trou and ((a < b and a < t < b) or (a > b and (t > a or t < b)))
            l = ri if vide else rayon + 0.055
            # Continuité du sol jusque sous le pivot.
            appuis.face([(0, 0, 0), p(u, l, 0), p(v, l, 0)])
            c = melange(CHENE if n else "bea986", g.uniform(0.889, 1.147))
            mat = BOIS if n else GRÈS
            f = min(l - 0.481, 1.563 + g.uniform(-0.166, 0.149))
            secteur(m, 0.296, f - 0.002, -0.003, 0.181, u + 0.0003, v - 0.0003, c, mat)
            secteur(m, f, l, -0.003, 0.181, u + 0.0003, v - 0.0003, melange(c, g.uniform(0.797, 1.104)), mat)
            if n and j % 4 == 0:
                m.poutre(p(t, 0.216, -0.26), p(t, l - 0.074, -0.26), 0.201, NOYER)
            if vide:
                # Trace continue de la rampe côté trémie. Le nez reste ouvert.
                l -= 0.013
                e, w = p(u, l, 0), p(v, l, 0)
                rambarde(m, e, w, j % 3 == 0)
                appuis.face([e, p(u, l, 1.036), p(v, l, 1.036), w])
        if trou:
            for j in range(6):
                u = ri + (rayon - ri) * j / 6
                v = ri + (rayon - ri) * (j + 1) / 6
                rambarde(m, p(a, u, 0), p(a, v, 0), j % 3 == 0)
            appuis.face([p(a, ri, 0), p(a, ri, 1.033), p(a, rayon, 1.033), p(a, rayon, 0)])
            m.couronne(*p(b, ri, 0.531), 0.063, 1.103, CHENE, BOIS, 9)
        m.couronne(0, -0.091, 0, 0.298, 0.188, NOYER, BOIS, 24)
        for r in (0.531, 0.678, 1.076):
            cercle(
                m,
                (0, 0.002, 0),
                r,
                0.012,
                BRONZE if r != 0.678 else ton,
                LAITON if r != 0.678 else ÉMAIL,
                40,
                frontal=False,
                pans=4,
            )


def colimacon(d, x, z, etages, rayons, ton):
    if len(etages) != len(rayons) or any(t <= v for v, t in zip(etages, etages[1:])):
        raise ValueError("Cotes du colimaçon incohérentes")
    for n, (y, r) in enumerate(zip(etages, rayons)):
        disque(d, x, z, y, n, r, ton)
        if n:
            degres(d, x, z, etages[n - 1], y, n - 1, r, ton)
