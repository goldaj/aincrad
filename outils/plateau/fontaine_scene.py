"""Une fontaine adossée au contrefort, côté rue des accessoiristes.

Au centre, un soleil de cuivre en haut-relief et trois becs. La lumière
violette des fleurs et l'émail des frises annoncent les toiles du théâtre.
"""

from math import cos, sin, tau, pi
from random import Random

from atelier_scene import astre
from bati_jardinieres import feuille
from maillage import GRÈS, BLOC, ÉMAIL, LAITON, VITRE, V, Z, PETALE, melange

CRAIE = "f1d8ae"
TERRE = "b1765e"
SABLE = "dbbb8e"
BLEU = "20667a"
CIEL = "5daaad"
LAPIS = "173865"
BRONZE = "885334"
OR = "e9ad5b"


def liseron(m, graine, hauteur, largeur, *, fleur="ac82df", bas=0.0):
    """Les vrilles se répondent sans se répéter. Origine au collet, plan XY."""
    if not m.lisible:
        return
    rng = Random(graine)
    n = max(7, round(10 * hauteur))

    def tige(t):
        return V(
            (
                largeur * (0.83 * t + 0.159 * sin(t * 9.367) + 0.133 * sin(16.7 * t)),
                bas + hauteur * t,
                0.082 + 0.043 * sin(t * 12.23),
            )
        )

    points = [tige(i / n) for i in range(n + 1)]
    m.courbe(points, [0.019 - 0.015 * i / n for i in range(n + 1)], "59472a", GRÈS, 5)
    for i in range(n):
        origine = points[i]
        signe = 1.0 if i % 2 else -1.0
        t = i / n
        bout = origine + V(
            (signe * rng.uniform(0.076, 0.199), rng.uniform(-0.041, 0.133), rng.uniform(0.034, 0.091))
        )
        feuillage = ("2e5134", "39673c", "507541", "688637", "7b9542", "a1b744")
        if m.pres:
            m.fut(origine, bout, 0.007, 0.004, "58713b", GRÈS, 4)
        for j in range(3 if m.pres else 2):
            angle = rng.uniform(-0.5, 0.5) + j * 1.345
            d = (0.153 + 0.077 * rng.random()) * (1.0 - t * 0.404)
            p = bout if m.pres else origine
            q = p + V((signe * d * cos(angle), -d * sin(angle), rng.uniform(-0.004, 0.088)))
            ton = feuillage[min(5, rng.randrange(4) + int(t * 2.7))]
            feuille(m, p, q, Z, d * 0.332, ton, m.pres)
        if i % 4 == 2 and t > 0.16:
            r = rng.uniform(0.051, 0.084)
            c = bout + V((0.031, 0.078, 0.073))
            m.fut(bout, c, 0.006, 0.003, "5e784e", GRÈS, 5)
            n_fleur = 10 if m.pres else 5
            for k in range(n_fleur):

                def petale(j):
                    a = tau * j / n_fleur
                    d = r * (0.87 + 0.13 * cos(a * 5))
                    return c + V((d * cos(a), d * sin(a), 0.044 + 0.011 * sin(3 * a)))

                m.face(
                    [c, petale(k), petale(k + 1)], fleur, PETALE, tons=["fff5cf", fleur, melange(fleur, 1.18)]
                )
            m.boule(c + Z * 0.019, (0.015, 0.014, 0.025), "ffd74c", LAITON, 5, 3)


def frise(m, x, y, z, n, pas, r):
    for i in range(n):
        a = x + pas * (i - (n - 1) * 0.5)
        ton = BLEU if (i % 2) else LAPIS
        m.bloc((a, y, z), (pas - 0.006, 2 * r, 0.035), ton, ÉMAIL)
        if not m.pres:
            continue
        p = (a, y, z + 0.023)
        for k in range(4):

            def coin(j, d):
                t = pi / 2 * j
                return a + pas * 0.43 * d * cos(t), y + r * 0.881 * d * sin(t), z + 0.025

            m.face([p, coin(k, 1), coin(k + 1, 1)], CIEL if k % 2 else "b5e3d8", ÉMAIL)
            if i % 3 == 0:
                m.face([coin(k, 0.55), coin(k + 1, 0.55), (a, y, z + 0.043)], OR if k % 2 else "fceaaa", LAITON)


def voussure(m, y, r, z, s):
    n = m.echelle(19, 13, 9)
    for i in range(n):
        a = pi * (i + 0.022) / n
        b = pi * (i + 0.978) / n
        cle = i == n // 2
        k = s * (1.243 if cle else 1.0)
        ton = CRAIE if cle else melange(SABLE, 1.054 + 0.072 * sin(i * 7.42))

        def p(t, w, d):
            return (cos(t) * w, y + sin(t) * w, d)

        u = r + k
        h = z + 0.044 if cle else z
        m.face([p(a, r, h), p(a, u, h), p(b, u, h), p(b, r, h)], ton, GRÈS)
        for w in [r, u]:
            m.face([p(a, w, 0), p(a, w, h), p(b, w, h), p(b, w, 0)], TERRE if w == r else ton, GRÈS)
        for t in (a, b):
            m.face([p(t, r, 0), p(t, u, 0), p(t, u, h), p(t, r, h)], SABLE, GRÈS)


def bec(m, x, s):
    y = 1.257 + (0.227 if not s else 0)
    # Les lèvres émaillées se terminent juste sous le médaillon.
    m.disque(x, y, 0.109, 0.137, BRONZE, LAITON, 14, 0.118)
    m.disque(x, y, 0.166, 0.11, OR, LAITON, 14, 0.044)
    m.disque(x, y, 0.244, 0.065, BRONZE, LAITON, 13, 0.157)
    m.disque(x, y, 0.342, 0.082, OR, LAITON, 14, 0.065)
    m.disque(x, y, 0.371, 0.051, "30232b", GRÈS, 13, 0.012)
    n = m.echelle(14, 9, 5)
    eau = [(x, y - (y - 0.593) * (i / n) ** 2, 0.356 + 0.264 * i / n) for i in range(n + 1)]
    m.courbe(eau, [0.027 - 0.014 * i / n for i in range(n + 1)], "9bd8ce", VITRE, 7)
    if m.pres:
        for i in range(12):
            r = 0.026 + 0.014 * sin(i * 55.616)
            m.boule(
                (x + 0.073 * cos(i * tau / 12), 0.609, 0.62 + 0.071 * sin(i * tau / 12)),
                (r * 0.89, r * 1.16, r),
                "bee4e1",
                VITRE,
                6,
                3,
            )


def fontaine(m, x, z):
    """Une auge de pierre et de faïence sous les trois becs. Eau à 60 cm."""
    with m.repere(x, 0, z):
        m.bloc((0, 0.199, 0.498), (3.611, 0.581, 0.981), SABLE, BLOC)
        m.bloc((0, 0.132, 0.557), (3.763, 0.184, 1.093), CRAIE, GRÈS)
        m.bloc((0, 0.544, 0.963), (3.571, 0.257, 0.16), TERRE, GRÈS)
        m.bloc((0, 0.68, 0.97), (3.694, 0.096, 0.187), CRAIE, GRÈS)
        m.bloc((0, 0.538, 0.483), (3.311, 0.123, 0.867), "4ea297", VITRE)
        m.bloc((0, 1.127, 0.052), (2.419, 1.662, 0.123), BLEU, ÉMAIL)
        m.disque(0, 1.924, 0.047, 1.218, LAPIS, ÉMAIL, 42, 0.108)
        voussure(m, 1.924, 1.188, 0.24, 0.212)
        for s in (-1, 1):
            m.bloc((s * 1.719, 0.527, 0.444), (0.164, 0.352, 0.878), SABLE, GRÈS)
            m.bloc((s * 1.719, 0.677, 0.444), (0.213, 0.103, 0.921), CRAIE, GRÈS)
            m.bloc((s * 1.297, 1.187, 0.092), (0.219, 1.417, 0.237), SABLE, GRÈS)
            m.bloc((s * 1.297, 1.904, 0.13), (0.365, 0.112, 0.298), CRAIE, GRÈS)
        m.disque(0, 2.104, 0.126, 0.774, CIEL, ÉMAIL, 36, 0.054)
        m.disque(0, 2.104, 0.146, 0.732, BRONZE, LAITON, 36, 0.048)
        m.disque(0, 2.104, 0.178, 0.699, LAPIS, ÉMAIL, 36, 0.043)
        astre(m, 0, 2.104, 0.214, 0.657, 18)
        if not m.lisible:
            return
        for s in (-1, 0, 1):
            bec(m, s * 0.811, s)
        frise(m, 0, 0.852, 0.121, 17, 0.134, 0.101)
        frise(m, 0, 0.393, 1.041, 23, 0.151, 0.118)
        for s in (-1, 1):
            for i in range(3):
                with m.repere(s * (1.762 + 0.12 * i), 0, 0.119):
                    liseron(
                        m,
                        9941 + 17 * s + i,
                        3.124 + 0.452 * i,
                        -s * (0.246 + 0.212 * i),
                        fleur=("ae87de", "e091a5", "736ccc")[i],
                    )
            with m.repere(s * 1.467, 2.277, 0.128):
                liseron(m, 3169 + 7 * s, 1.01, -0.71 * s)
            m.lanterne(s * 1.836, 2.193, 0.365, 0.697)
        if m.pres:
            for j in range(14):
                a = tau * (j + 0.5) / 14
                m.disque(0.745 * cos(a), 2.104 + 0.745 * sin(a), 0.168, 0.025, OR, LAITON, 7, 0.034)
