"""Combles visitables sous toit à deux pans et poutres d'atelier."""

from math import cos, sin, pi, tau
from maillage import BOIS, LAITON, FER, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, FER_NOIR
from charpente_logis import MERISIER
from profils import cercle


def pignon(m, profondeur, haut, *, jour):
    # Le cercle traverse vraiment le pignon entre les entraits. Une croisée à petits bois le protège.
    p = profondeur * 0.5
    k = haut * 0.402
    r = min(haut * 0.269, 0.731)
    if jour:
        n = 48
        tour = []
        for i in range(n):
            t = tau * i / n
            u, v = cos(t), sin(t)
            den = abs(u) * haut / p + v
            cible = min((-k / v if v < 0 else 1.0e4), ((haut - k) / den if den > 0 else 1.0e4))
            tour.append(((u * r, k + v * r, 0), (u * (cible + 0.08), k + v * (cible + 0.08), 0)))
        for i, (a, b) in enumerate(tour):
            e, f = tour[i - 1]
            m.face([e, f, b, a], melange(MERISIER, 0.996 + 0.037 * sin(i * 0.431)), BOIS)
        for t, ep, c in [(r, 0.079, NOYER), (r + 0.062, 0.024, CHENE), (r - 0.046, 0.017, BRONZE)]:
            cercle(m, (0, k, 0.036), t, ep, c, LAITON if c == BRONZE else BOIS, 36)
        for i in range(-2, 3):
            u = i * r * 0.333
            v = (r * r - u * u) ** 0.5
            m.bloc((u, k, 0.016), (0.028, 2 * v, 0.042), NOYER, BOIS)
            m.bloc((0, k + u, 0.042), (2 * v, 0.027, 0.049), CHENE, BOIS)
        for i in range(10):
            t = tau * i / 10
            m.disque((r + 0.026) * cos(t), k + (r + 0.026) * sin(t), 0.11, 0.032, BRONZE, LAITON, 8, 0.029)
        m.disque(0, k, 0.061, 0.092, BRONZE, LAITON, 12, 0.054)
    else:
        m.face([(-p, -0.09, 0), (p, -0.09, 0), (0, haut + 0.07, 0)], MERISIER, BOIS)
        m.bloc((0, haut * 0.48, 0), (0.137, haut, 0.239), NOYER, BOIS)
    for s in (-1, 1):
        m.poutre((p * 0.81 * s, 0.0, 0.036), (0.031 * s, haut * 0.758, 0.036), 0.13, CHENE)


def comble(d, x0, x1, z0, z1, h, haut, poteaux, *, jour=True, n=12, rehausse=0.0):
    """Entrait au niveau h, faîtage h+haut. Origine du plan au seuil principal."""
    m = d.lot("Comble", "Charpente")
    largeur = x1 - x0
    p = (z1 - z0) * 0.5
    axe = (z0 + z1) * 0.5
    for s in (-1, 1):
        m.bloc(((x0 + x1) * 0.5, h - 0.061, axe + s * p), (largeur + 0.28, 0.317, 0.336), NOYER, BOIS)
        x = x0 if s < 0 else x1
        with m.repere(x, h, axe, s * pi * 0.5):
            pignon(m, p * 2, haut, jour=jour)
        if jour:
            d.lumiere((x - s * 0.31, h + 0.366 * haut, axe), "c9e6ef", 5.631, 1.732)
        # Revers de volige, chaque rang a sa largeur et sa patine.
        for j in range(n):
            t0 = (j - 0.022) / n
            t1 = (j + 1.024) / n
            a = (h + t0 * haut, axe + s * (1 - t0) * p)
            b = (h + t1 * haut, axe + s * (1 - t1) * p)
            m.face(
                [(x0 - 0.076, *a), (x1 + 0.076, *a), (x1 + 0.076, *b), (x0 - 0.076, *b)],
                m.r.choice(("aa6e42", "9f6339", "905332", "995a36", "a46c3a")),
                BOIS,
            )
            m.bloc(
                ((x0 + x1) * 0.5, a[0] - 0.013, a[1]),
                (largeur + 0.167, 0.078 if j % 4 == 0 else 0.024, 0.093 if j % 4 == 0 else 0.017),
                CHENE if j % 4 == 0 else NOYER,
                BOIS,
            )
        m.poutre(
            ((x0 + x1) * 0.5, h + 0.032, axe + s * p),
            ((x0 + x1) * 0.5, h + haut + 0.094, axe),
            0.108,
            NOYER,
            largeur=largeur + 0.107,
        )
    m.bloc(((x0 + x1) * 0.5, h + haut - 0.137, axe), (largeur + 0.086, 0.31, 0.282), NOYER, BOIS)
    # Un entrait retroussé dégage les yeux et la tête dans un comble habitable.
    if not 0 <= rehausse < haut * 0.5:
        raise ValueError("Entrait hors du comble")
    poutre = p * (1.0 - rehausse / haut)
    plan = h + rehausse
    for x in poteaux:
        m.taille_douce((x, plan - 0.078, axe), (0.21, 0.282, 2 * poutre + 0.216), NOYER, BOIS, k=2)
        m.taille_douce(
            (x, plan + 0.447 * (haut - rehausse), axe), (0.179, 0.893 * (haut - rehausse), 0.21), CHENE, BOIS
        )
        for s in (-1, 1):
            m.poutre((x, h - 0.142, axe + s * p), (x, h + haut - 0.132, axe), 0.215, NOYER)
            m.poutre(
                (x, plan - 0.07, axe + s * poutre * 0.669),
                (x, h + haut * 0.715, axe + s * p * 0.175),
                0.133,
                CHENE,
            )
            m.poutre((x, plan + 0.122, axe), (x, h + haut * 0.474, axe + s * p * 0.373), 0.118, CHENE)
        for v in (-p * 0.706, 0.0, p * 0.706):
            m.bloc((x, plan - 0.039, axe + v), (0.243, 0.318, 0.24), FER_NOIR, FER)
            for s in (-1, 1):
                m.fut(
                    (x + s * 0.093, plan - 0.071, axe + v),
                    (x + s * 0.144, plan - 0.071, axe + v),
                    0.051,
                    0.045,
                    BRONZE,
                    LAITON,
                    8,
                )
    d.bloc(((x0 + x1) * 0.5, h + haut + 0.116, axe), (largeur, 0.163, p * 2), plan=False)
