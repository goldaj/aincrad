"""Galerie du jardin, branches et lumière des bouches sur le plateau 002.

L'union des couloirs et des neuf poches donne les deux parois de la voûte.
Sous le rocher, la marche utilise les vrais triangles du sol de la mesa.
"""

from math import hypot, sin, cos, tau
from random import Random

import numpy as np
from maillage import V, Y, ROC, GRÈS, LIMBE, melange
from karst_002 import chemins, section, rampe


def voute(g):
    # La découpe de chaque triangle reprend les intersections des deux
    # triangles voisins, sans une couture différente dans le modèle de contact.
    x, z = np.meshgrid(np.arange(-798.0, -409.0, 1.4), np.arange(8045.0, 8366.0, 1.4))
    y, _, bord = section(x, z)
    plis = np.sin(x * 0.31 + 1.794 * z) + 0.61 * np.cos(z * 1.214 - x * 0.946)
    onde = (
        1.2 * np.sin(0.13 * x + 0.31 * z)
        + 0.78 * np.cos(0.071 * z - 0.214 * x)
        + 0.22 * plis
    )
    entree = z - 8071.0 + 0.117 * (x + 740.0)
    issue = -(x + 451.0) * 0.729 - (z - 8329.0) * 0.684
    seuil = np.minimum(entree, issue)
    pente = bord + 0.137 * onde
    # Un dos large coiffe le réseau. Aux deux bouches, les épaulements
    # avancent au-delà du courant et rejoignent le vrai terrain de la mesa.
    from urbus_plan import EST, SUD

    i, j = EST.searchsorted(x) - 1, SUD.searchsorted(z) - 1
    dx, dz = (x - EST[i]) / (EST[i + 1] - EST[i]), (z - SUD[j]) / (SUD[j + 1] - SUD[j])
    h = g.carte.h
    sol = np.where(
        dx + dz <= 1.0,
        (1.0 - dx - dz) * h[j, i] + dx * h[j, i + 1] + dz * h[j + 1, i],
        (dx + dz - 1.0) * h[j + 1, i + 1]
        + (1.0 - dx) * h[j + 1, i]
        + (1.0 - dz) * h[j, i + 1],
    )
    cirque = rampe((pente - 0.45) / 11.0)
    roc = (
        2.3 * np.sin(0.157 * x + 0.183 * z)
        + 1.62 * np.cos(0.24 * x - 0.129 * z)
        + 0.61 * onde
    )
    marge = np.minimum(29.5 + roc - pente, seuil + 0.54 * onde + cirque * (4.8 + roc))

    plafond = y + 4.384 + np.clip(-0.39 * pente, -0.45, 3.8) + 0.614 * onde
    plafond -= rampe((pente - 0.831) / 2.19) * 10.4
    plafond = np.maximum(y - 3.1, plafond)
    hauteur = (
        y
        + 10.92
        + 1.08 * onde
        + 7.13 * rampe((z - 8100.0) / 116.0)
        + 3.46 * rampe((x + 626.0) / 104.0)
    )
    plafond += np.minimum(0.0, sol - 1.6 - plafond) * rampe((pente - 2.6) / 1.8)
    sommet = hauteur + 2.24 * rampe((seuil - 4.0) / 19.0) + roc * 0.63
    pente_haut = rampe((pente - 6.1 - 0.81 * roc) / 21.0)
    toit = sommet + (sol - 2.1 - sommet) * pente_haut
    toit -= 4.2 * (1.0 - rampe((seuil + 2.0) / 7.0)) * (1.0 - 0.55 * cirque)
    toit = np.maximum(toit, plafond + 1.27)
    # Les deux seuils offrent une vue continue depuis le sentier.
    _, colonnes = x.shape
    valeurs = [a.reshape(-1) for a in (x, z, plafond, toit, marge, onde)]

    def lire(i):
        return tuple(float(v[i]) for v in valeurs)

    pts = {}

    def point(a, b=None):
        k = (a, b)
        if k not in pts:
            v = lire(a)
            if b is not None:
                w = lire(b)
                t = v[4] / (v[4] - w[4])
                v = [c + (d - c) * t for c, d in zip(v, w)]
            px, pz, h1, h2, _, pli = v
            pts[k] = (V((px, h1, pz)), V((px, h2, pz)), pli)
        return pts[k]

    bas = g.lot("SousLaMesa", "Passage")
    haut = g.lot("DosDeLaMesa", "Passage")
    c = g.appuis

    def dedans(u):
        return valeurs[4][u] > 0.0

    def triangle(indices):
        face = []
        coupes = []
        for i, b in enumerate(indices):
            a = indices[i - 1]
            if dedans(a) != dedans(b):
                p = point(min(a, b), max(a, b))
                coupes.append(p)
                face.append(p)
            if dedans(b):
                face.append(point(b))
        if not face:
            return
        if coupes:
            a, b = coupes
            pan = [a[0], a[1], b[1], b[0]]
            haut.face(pan, melange("a2704e", 0.92 + 0.113 * a[2]), GRÈS)
            c.face(pan)
        for i in range(1, len(face) - 1):
            t = [face[0], face[i], face[i + 1]]
            if (t[0][0] - t[1][0]).cross(t[0][0] - t[2][0]).length < 0.00003:
                continue
            plafond_face = [p[0] for p in reversed(t)]
            cap = [p[1] for p in t]
            bas.face(plafond_face, melange("8b6d59", 0.823 + 0.122 * t[0][2]), ROC)
            haut.face(cap, melange("b1754a", 1.0 + 0.086 * t[-1][2]), GRÈS)
            c.face(plafond_face)
            c.face(cap)

    possibles = (
        (marge[:-1, :-1] > 0)
        | (marge[:-1, 1:] > 0)
        | (marge[1:, 1:] > 0)
        | (marge[1:, :-1] > 0)
    )
    for j, i in np.argwhere(possibles):
        a = int(j * colonnes + i)
        b = a + colonnes
        triangle((a, b, a + 1))
        triangle((b + 1, a + 1, b))


def _ruisseau(g):
    # La polyligne centrale devient un filet courant. La lèvre gauche se prolonge
    # à l'air libre selon les deux courbes du dessin, sans modifier la voie sèche.
    voie = [t[:2] for t in chemins()["eau"]]
    for a, b, c in [
        ((-450.0, 8330.0), (-459.0, 8340.0), (-442.0, 8345.0)),
        ((-442.0, 8345.0), (-425.0, 8350.0), (-429.0, 8351.0)),
    ]:
        for i in range(1, 11):
            t = i / 10.0
            voie.append(
                [
                    (1 - t) ** 2 * u + 2.0 * (1 - t) * t * v + t * t * w
                    for u, v, w in zip(a, b, c)
                ]
            )
    eau = g.lot("CourantMesa", "Passage")
    bords = g.lot("LiseresDuCourant", "Passage")
    r = Random(83008070)
    fil = []
    for (x, z), (u, v) in zip(voie, voie[1:]):
        n = int(np.ceil(hypot(x - u, z - v) / 1.07))
        fil.extend([(x + (u - x) * i / n, z + (v - z) * i / n) for i in range(n)])
    fil.append(voie[-1])
    s = old = 0.0
    avant = []
    for i, (x, z) in enumerate(fil):
        px, pz = fil[max(0, i - 1)]
        qx, qz = fil[min(len(fil) - 1, i + 1)]
        dx, dz = qx - px, qz - pz
        l = hypot(dx, dz)
        if l < 0.02:
            continue
        s += hypot(x - px, z - pz)
        dx, dz = dx / l, dz / l
        a = min(1.0, 0.51 + s * 0.09)
        rayon = (0.92 + 0.19 * cos(s * 0.27) + 0.14 * sin(s * 0.87)) * a
        if s > 460.0:
            rayon = 1.28
        for u, v in ((-600.0, 8170.0), (-554.0, 8244.0), (-466.0, 8315.0)):
            rayon += 1.46 * max(0.0, 1.0 - hypot(x - u, z - v) * 0.079)

        # L'axe de marche reste au centre du karst. Décaler le lit dans
        # ses berges par petites anses indépendantes sur chaque rive.
        retrait = min(1.0, s * 0.18, max(0.0, (463.0 - s) * 0.14))
        coude = retrait * (0.221 * sin(0.247 * s + 0.85) + 0.098 * sin(0.713 * s))
        gauche = 1.0 + retrait * (0.162 * sin(0.819 * s) + 0.066 * cos(1.927 * s))
        droite = 1.0 + retrait * (0.143 * cos(0.646 * s) + 0.087 * sin(1.23 * s))
        vase_g = 0.255 + retrait * (0.131 * sin(0.67 * s) + 0.075 * sin(1.83 * s))
        vase_d = 0.267 + retrait * (0.137 * cos(0.81 * s) + 0.073 * cos(1.61 * s))

        def rive(k):
            d = rayon * (k + coude)
            return g.sol(x - dz * d, z + dx * d, 0.076)

        suivant = [
            rive(k)
            for k in (
                -gauche - vase_g,
                -gauche,
                -gauche * 0.51,
                0.0,
                droite * 0.51,
                droite,
                droite + vase_d,
            )
        ]
        if avant:
            for j in range(6):
                pan = [avant[j], suivant[j], suivant[j + 1], avant[j + 1]]
                if j in (0, 5):
                    pan = [
                        q - Y * (0.044 if (j == 0) == (t < 2) else 0.018)
                        for t, q in enumerate(pan)
                    ]
                    bords.face(pan, melange("54847c", r.uniform(0.73, 1.08)), ROC)
                else:
                    t, u = (j - 1) * 0.25, j * 0.25
                    eau.face(
                        pan,
                        "a9e3dd",
                        LIMBE,
                        uv=[(t, old * 0.4), (t, s * 0.4), (u, s * 0.4), (u, old * 0.4)],
                    )
        avant = suivant
        old = s
        if s > 461.0 or s < 4.0:
            continue
        # Galets aplatis et petits éclats. Le côté abrité de chaque
        # anse retient plus de gravier. Le roseau pousse sur le bord sec.
        for signe, largeur in ((-1, gauche), (1, droite)):
            tas = 0.51 + 0.29 * sin(0.44 * s + 1.68 * signe) + 0.18 * cos(0.251 * s)
            if r.random() > 0.17 + 0.79 * tas:
                continue
            d = largeur * r.uniform(0.88, 1.18)
            for k in range(2 + round(tas * 5)):
                l = d + r.uniform(-0.135, 0.24)
                q = rive(signe * l)
                u = r.uniform(-0.546, 0.546)
                e = r.uniform(0.066, 0.198) if k else r.uniform(0.171, 0.274)
                a, b = q.x + u * dx, q.z + u * dz
                bords.boule(
                    g.sol(a, b, 0.041),
                    (e, e * r.uniform(0.44, 0.77), e * r.uniform(0.73, 1.27)),
                    r.choice(
                        ("566265", "618986", "745941", "9b8067", "93836d", "536e5e")
                    ),
                    ROC,
                    n=6,
                    etages=2,
                )
            if tas > 0.71:
                q = rive(signe * (largeur + 0.46))
                g.poser(
                    "HerbesFougeres",
                    g.sol(q.x, q.z),
                    r.random() * tau,
                    r.uniform(0.36, 0.74),
                )


def decor(g):
    # L'alternance de corniches et de pendants matérialise les élargissements.
    from karst_002 import pieces

    r = Random(404230781)
    o = g.lot("CalciteMesa", "Passage")
    for x, z, w, d in pieces():
        for i in range(66):
            a = i * tau / 66
            u, v = x + 0.48 * w * cos(a), z + 0.48 * d * sin(a)
            if (
                z + 0.48 * d * sin(a) < 8076.0
                or (u + 451.0) * 0.729 + (v - 8329.0) * 0.684 > -5.0
            ):
                continue
            sol = g.sol(u, v)
            h = r.uniform(0.41, 2.51)
            # Sous la masse supérieure, avec une racine engagée dans la roche.
            p = sol + Y * 8.86
            h += 2.67
            teinte = r.choice(("916642", "cd9a65", "ddb47d", "897765"))
            o.fut(p, p - Y * h, r.uniform(0.22, 0.74), 0.03, teinte, ROC, n=7)
            if i % 5 == 1 and g.carte.mesure(u, v, g.carte.v) > 4.47:
                for j in range(4):
                    q = sol + V((r.uniform(-0.38, 0.38), -0.21, r.uniform(-0.38, 0.38)))
                    o.fut(
                        q, q + Y * r.uniform(0.37, 0.95), 0.226, 0.042, teinte, ROC, n=6
                    )
    _ruisseau(g)
    _bouches(g, g.lot("DefilesMesa", "Passage"), Random(424862))


def _faille(g, o, r, x, z, a, rx, rz, h):
    """Assises irrégulières et larges pans obliques. Les mêmes faces portent la marche."""
    from pierres_falun import _pierre
    from maillage import rotation

    u, _, v = rotation(a)
    ang = [tau * (j + r.uniform(-0.26, 0.26)) / 9 for j in range(9)]
    vect = [
        u * rx * cos(t) * r.uniform(0.82, 1.06)
        + v * rz * sin(t) * r.uniform(0.89, 1.04)
        for t in ang
    ]
    p = g.sol(x, z)
    b = p + Y * (min(g.sol(x + t.x, z + t.z).y for t in vect) - p.y - 0.86)
    s = p + Y * h + v * 0.49
    lits = []
    for f, m, col in (
        (0.0, 1.04, "684431"),
        (0.31, 1.06, "89583c"),
        (0.48, 0.92, "ad7950"),
        (0.54, 0.915, "90553b"),
        (0.86, 0.95, "a97144"),
        (1.0, 0.772, "b7996a"),
    ):
        q = b.lerp(s, f)
        ligne = [
            q
            + w * m
            + Y
            * h
            * f
            * (w.dot(u) * 0.102 / rx + w.dot(v) * 0.089 / rz + r.uniform(-0.022, 0.022))
            for w in vect
        ]
        lits.append((ligne, melange(col, r.uniform(0.79, 1.11))))
    _pierre(o, g.appuis, b, s, lits, "a6845a", ROC)


def _feuillage(o, r, p, e):
    from maillage import rotation

    # Fougères. Chaque fronde arquée porte deux rangs de folioles.
    for i in range(7):
        a = i * 2.39 + r.uniform(-0.15, 0.18)
        u, _, v = rotation(a)
        long = e * r.uniform(0.61, 1.17)

        def tige(t):
            return p + long * (u * t * 0.78 + Y * (1.9 * t - 1.42 * t * t))

        ton = r.choice(("78a327", "417336", "699824", "9eae46"))
        for j in range(7):
            t = 0.23 + j * 0.103
            b = tige(t)
            q = tige(t + 0.104)
            o.face([b - v * 0.009, b + v * 0.009, q], ton, LIMBE)
            for cote in (-1, 1):
                d = ((0.119 - 0.051 * t) * cote * v + u * 0.094) * long
                o.face(
                    [b, tige(t + 0.032) + d * 0.901, b + d + u * 0.038, q],
                    melange(ton, 0.677 + 0.482 * t),
                    LIMBE,
                )


def _bouches(g, o, r):
    from maillage import rotation

    for x, z, a in ((-740.0, 8070.0, -0.121), (-450.0, 8330.0, 2.325)):
        u, _, v = rotation(a)
        origine = g.sol(x, z)
        for cote in (-1, 1):
            for j in range(7):
                decal = (7.8 + j * 4.29 + r.uniform(-0.41, 0.63)) * cote
                fond = r.uniform(-4.0, 2.0) + max(0.0, j - 2.0) * 0.79
                q = origine + u * decal + v * fond
                _faille(
                    g,
                    o,
                    r,
                    q.x,
                    q.z,
                    a + r.uniform(-0.21, 0.21),
                    3.28 if j == 0 else r.uniform(3.21, 6.53),
                    r.uniform(2.79, 4.7),
                    r.uniform(5.71, 12.72) if j < 5 else r.uniform(2.8, 7.56),
                )
            for j in range(19):
                t = r.uniform(-15.0, -0.89)
                q = origine + u * cote * r.uniform(4.55, 18.6) + v * t
                if g.carte.mesure(q.x, q.z, g.carte.v) < 3.52:
                    continue
                _faille(
                    g,
                    o,
                    r,
                    q.x,
                    q.z,
                    a,
                    r.uniform(0.55, 1.37),
                    r.uniform(0.42, 1.45),
                    r.uniform(0.214, 1.28),
                )
            for j in range(14):
                s = (
                    origine
                    + u * cote * r.uniform(4.17, 24.6)
                    + v * r.uniform(-22.0, 0.2)
                )
                for k in range(14):
                    q = s + u * r.uniform(-1.86, 1.86) + v * r.uniform(-1.44, 1.44)
                    if g.carte.mesure(q.x, q.z, g.carte.v) < 3.12:
                        continue
                    p = g.sol(q.x, q.z, -0.069)
                    if k == 1:
                        _feuillage(o, r, p, r.uniform(0.59, 1.07))
                    g.poser(
                        "HerbesFolles" if k % 4 else "HerbesLupin1",
                        p,
                        r.random() * tau,
                        r.uniform(0.66, 1.61),
                    )
    for j, (x, z, _) in enumerate(chemins()["eau"][2:-3]):
        if j % 3 == 2:
            continue
        for cote in (-1, 1):
            a = r.random() * tau
            u, _, v = rotation(a)
            q = g.sol(x, z) + u * cote * r.uniform(2.96, 5.51)
            if g.carte.mesure(q.x, q.z, g.carte.v) < 2.13:
                continue
            p = g.sol(q.x, q.z, -0.038)
            if j % 4:
                _feuillage(o, r, p, r.uniform(0.43, 0.88))
            for i in range(5):
                s = g.sol(
                    q.x + r.uniform(-0.311, 0.312),
                    q.z + r.uniform(-0.311, 0.312),
                    -0.14,
                )
                o.boule(
                    s,
                    (
                        r.uniform(0.17, 0.46),
                        r.uniform(0.167, 0.556),
                        r.uniform(0.179, 0.48),
                    ),
                    r.choice(("59553f", "4c6453", "524c3e", "796547")),
                    ROC,
                    6,
                    3,
                    0.19,
                )
