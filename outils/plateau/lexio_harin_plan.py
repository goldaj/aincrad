"""Galeries rayonnantes et ponts latéraux de Harin, carte 007 V1 en mètres."""

from math import cos, sin, pi
from passerelles_plan import Axe, rampe

CENTRE = (-145.0, 5.0)
Y_PIERRE = 3.55
RAYON = 35.0
TEINTES = {12: "90f4d0", 13: "b7e556", 14: "8adfed", 15: "efd0a0"}


def axes(terrain):
    v = terrain.plan["voies"]
    if any(tuple(v[i][-1 if i == 12 else 0]) != CENTRE for i in TEINTES):
        raise ValueError("Changement au pied de Harin")
    return {
        12: rampe(
            v[12][::-1],
            v[11][-2:-5:-1],
            [(-49.0, Y_PIERRE), (0.0, 10.39), (12.0, 10.39), (17.96, 10.36)],
            sol=Y_PIERRE,
        ),
        13: rampe(
            v[13],
            v[16][-2:-8:-1],
            [(-39.0, Y_PIERRE), (26.0, 11.06), (34.0, 11.36), (42.2, 11.44)],
            sol=Y_PIERRE,
        ),
        14: rampe(v[14], 94.0, [(-17.0, Y_PIERRE), (82.0, 17.04), (94.0, 17.18)], sol=Y_PIERRE),
        15: rampe(v[15], 97.0, [(-12.0, Y_PIERRE), (89.0, 17.92), (97.0, 18.64)], sol=Y_PIERRE),
    }


def detours(n, axe):
    """Le dernier point occupe le centre du palier. Le dessous reste ouvert à l'eau."""
    a = axe.angle(30.0, 3.0)
    x, z = CENTRE
    ligne = []
    for i in range(25):
        t = i / 24
        r = 31.0 + 35.0 * t
        b = a + 0.211 + 0.429 * t * t * (3.0 - 2.0 * t)
        y = Y_PIERRE - 0.029 + 1.24 * sin(pi * min(1.0, max(0.0, (t - 0.125) / 0.71))) ** 2
        ligne.append((x + r * cos(b), y, z + r * sin(b)))
    yield "corolle", 43.0, 1, Axe(ligne), 7.0
    s = 211.0 + (n - 12) * 54.0
    for i in range(4):
        if s > axe.fin - 138:
            break
        cote = 1 if (n + i) % 2 == 0 else -1
        courbe = []
        for k in range(17):
            t = k / 16.0
            x, y, z = axe.rive(s + 8.0 * t + 2.0 * sin(pi * t), cote * 18.0 * t, portee=5.0)
            courbe.append((x, y - 0.031 + 0.36 * sin(pi * min(1.0, max(0.0, (t - 0.21) / 0.52))) ** 2, z))
        yield f"halte{i}", s, cote, Axe(courbe), 4.4
        s += 385.0 + ((n + i * 13) % 7) * 13.0


def haltes(axe, n):
    return [(s, cote, pont) for nom, s, cote, pont, r in detours(n, axe) if nom != "corolle"]


def reserve(s, cote, halte, marge):
    return any(s0 - 3.0 - marge < s < s0 + 11.0 + marge and cote == sens for s0, sens, _ in halte)


def escaliers(n, axe):
    """Les descentes vers les eaux peu profondes sont ouvertes dans les deux sens."""
    for numero, s in enumerate((424.0, 967.0, 1429.0)):
        if s > axe.fin - 178.0:
            break
        sens = (-1) ** (n + numero)
        # Éviter la double réservation d'un escalier et d'un pont annexe.
        if any(cote == sens and abs(s - v) < 45.0 for v, cote, _ in haltes(axe, n)):
            s -= 62.0
        trace = []
        for t, dist in ((0.0, 0.0), (0.0, 0.88), (0.15, 2.77), (0.92, 4.14)):
            x, _, z = axe.rive(s + t, sens * dist)
            trace.append((x, 3.519, z))
        for i in range(25):
            t = i / 24.0
            x, _, z = axe.rive(s + 2.06 + 22.1 * t, sens * (4.814 + 2.51 * t), portee=5.0)
            trace.append((x, 3.519 - 3.432 * t, z))
        yield f"escalier{numero}", s, sens, Axe(trace)
