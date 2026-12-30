"""Petites strates de sous-bois. Les deux lectures sont à l'échelle du mètre."""

from math import cos, sin, pi
from random import Random

from maillage import V, Y, LIMBE, PLEIN, PETALE, melange


def limbe(m, p, d, b, ton, pres):
    # Le sillon et les deux pans exploitent les deux côtés du papier végétal.
    u = d.cross(Y).normalized()
    bout = p + d
    base = melange(ton, 0.716)
    pointe = melange(ton, 1.138)
    if not pres:
        axe = p + 0.424 * d + Y * b * 0.53
        m.face(
            [p, axe + u * b, bout, axe - u * b],
            mat=LIMBE,
            tons=[base, ton, pointe, ton],
            uv=[(0.5, 0), (1, 0.42), (0.5, 1), (0, 0.42)],
        )
        return
    pli = p + d * 0.458 + Y * b * 0.68
    for s in (-1, 1):
        a = p + d * 0.329 + u * b * 0.96 * s + Y * b * 0.268
        c = p + d * 0.697 + u * b * 0.753 * s + Y * b * 0.15
        x = 1.0 if s > 0 else 0.0
        m.face([p, a, pli], mat=LIMBE, tons=[base, ton, ton], uv=[(0.5, 0), (x, 0.33), (0.5, 0.46)])
        m.face(
            [pli, a, c, bout],
            mat=LIMBE,
            tons=[ton, ton, ton, pointe],
            uv=[(0.5, 0.46), (x, 0.33), (x, 0.7), (0.5, 1.0)],
        )


def scolopendre(m, r, pres):
    for i in range(25 if pres else 14):
        a = i * 2.39 + r.uniform(-0.19, 0.19)
        axe = V((cos(a), 0, sin(a)))
        cote = axe.cross(Y)
        p = axe * r.uniform(0.018, 0.085) - Y * 0.042
        h = r.uniform(0.347, 0.688)
        long = r.uniform(0.264, 0.682) * (0.765 if pres else 1.0)
        largeur = r.uniform(0.025, 0.069) * (1.0 if pres else 1.679)
        ton = r.choice(("73aa42", "81b44a", "96bf56", "669342", "4d8c47"))
        etages = 9 if pres else 4
        dernier = None
        avant = ton
        for j in range(etages + 1):
            t = j / etages
            centre = p + Y * h * (1.414 * t - 1.11 * t * t) + axe * long * t**1.25
            centre += cote * (0.031 * t * sin(5.0 * t + a))
            l = largeur * (0.09 + 0.91 * sin(pi * t) ** 0.761) * (1.0 + 0.16 * cos(26.0 * t + i))
            e = melange(ton, 0.431 + t * 0.799)
            pts = [
                centre + cote * l * k + Y * ((0.39 if k == 0 else 0.14 * sin(23 * t + i)) * l)
                for k in (-1, 0, 1)
            ]
            if dernier:
                pans = [(0, 1), (1, 2)] if pres else [(0, 2)]
                for b, c in pans:
                    m.face(
                        [dernier[b], dernier[c], pts[c], pts[b]],
                        mat=LIMBE,
                        tons=[avant, avant, e, e],
                        uv=[(b * 0.5, t - 1 / etages), (c * 0.5, t - 1 / etages), (c * 0.5, t), (b * 0.5, t)],
                    )
            dernier = pts
            avant = e


def rejet(m, nom, pres):
    """Fût grêle du troène, port plus étalé de la myrtille, frondes ondulées."""
    r = Random("001/" + nom)
    if nom == "Scolopendre":
        scolopendre(m, r, pres)
        return
    etroit = nom == "Troene"
    couleurs = (
        ("406b34", "6ba03c", "59833d", "7aa452", "7dae46")
        if etroit
        else ("579344", "76ab4b", "709e3b", "56853f", "4e8d55")
    )
    for i in range(8 if etroit else 9):
        a = i * 2.395 + r.uniform(-0.193, 0.193)
        axe = V((cos(a), 0.0, sin(a)))
        cote = axe.cross(Y)
        h = r.uniform(0.677, 1.046) if etroit else r.uniform(0.469, 0.746)
        long = r.uniform(0.173, 0.433) if etroit else r.uniform(0.277, 0.694)
        pied = axe * r.uniform(0.01, 0.089) - Y * 0.084
        bois = r.choice(("674526", "5c5332", "64733d"))
        q = pied + axe * long * 0.757 + Y * (h * 0.478)
        pointe = pied + axe * long + Y * h
        m.fut(pied, q, 0.014, 0.0086, bois, PLEIN, 4 if pres else 3, cap=False)
        m.fut(q, pointe, 0.0097, 0.003, bois, PLEIN, 4 if pres else 3, cap=False)
        n = 8 if pres else 4
        for j in range(n):
            t = 0.227 + 0.731 * j / (n - 1)
            p = pied.lerp(q, 2 * t) if t <= 0.5 else q.lerp(pointe, 2 * t - 1.0)
            pivot = r.uniform(-0.5, 0.57) + j * 2.77
            for signe in (-1, 1):
                u = axe * 0.434 + cote * (signe * cos(pivot)) + axe * (signe * sin(pivot))
                trans = 1.0 if pres else 1.41
                d = u * r.uniform(0.121, 0.215) * trans + Y * (0.061 + 0.04 * t + r.uniform(-0.044, 0.067))
                ton = melange(r.choice(couleurs), 0.819 + 0.35 * t)
                limbe(m, p, d, (0.042 if etroit else 0.054) * trans, ton, pres)
        if pres and (i + 1) % 3 == 0:
            # Deux grappes très discrètes au-dessus des feuilles.
            for j in range(3):
                u = axe * cos(j * 2.391) + cote * sin(j * 2.391)
                sommet = pointe + u * 0.046 + Y * (0.027 if etroit else -0.026)
                m.fut(pointe, sommet, 0.004, 0.002, "709044", PLEIN, 3, cap=False)
                m.boule(sommet, (0.018, 0.021, 0.018), "f7efb1" if etroit else "4b5c8a", PETALE, 5, 3)
