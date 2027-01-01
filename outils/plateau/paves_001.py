"""Incrustations des dix-huit repos de la tour du 001.

La mosaïque commune reste à l'arrivée, les chevrons d'axe encadrent la
nouvelle pierre. La rose est dessinée à même la banque du niveau concerné.
"""

from math import sin, cos, pi, tau

from incrustations import Marqueterie
from maillage import X, Y, Z, ÉMAIL, LAITON, LAMPE, melange


def lame(m, q, a, l, w, teinte, lit=3):
    """Deux pans de nacre et leur nervure."""
    u, v = m.axe(a), m.axe(a + pi / 2)
    a0 = q + u * 0.026
    b = q + u * l
    c = q + u * (l * 0.358)
    for s in (-1, 1):
        m.facette([a0, c + v * s * w, b], melange(teinte, 0.834 + s * 0.244), lit)
    m.ruban([a0, b], 0.011, m.orfin, lit + 1, mat=LAITON, bord=0)


def nautiles(m, teinte, n):
    # Deux rouleaux brisés sous la marée, une seule conque dans les citernes.
    count = 2 if n == 2 else 1
    for s in range(count):
        cap = s * pi + 0.183
        trait = []
        largeurs = []
        for i in range(81):
            t = i / 80
            a = cap + (0.997 if n == 2 else 1.997) * tau * t
            r = 0.133 + 2.056 * t
            trait.append(m.axe(a) * r)
            largeurs.append((0.023 + 0.271 * t) * (0.677 + 0.323 * cos(4.5 * a)))
            if i >= 40 and i % 3 == 0:
                u = m.axe(a)
                m.eclat(u * (r - 0.379), a + 0.47, 0.111, 0.044, m.orfin, 5, LAITON)
        m.ruban(trait, largeurs, teinte, 3, bord=0.027)
        m.bague(0.112, 0.112, 5, centre=trait[-1], n=12, ton="d9f9ee", mat=LAMPE)
    if n == 9:
        for i in range(3):
            m.bague(0.29 + 0.132 * i, 0.045, 6, arc=(0.63, 3.126), n=17)
        m.bague(0.133, 0.133, 5, ton="bff4ef", mat=LAMPE, n=20)


def herbier(m, teinte, n):
    if n == 12:
        # Rayons d'ambre sous le rayon suspendu.
        for j in range(-2, 3):
            for i in range(-2, 3):
                if abs(i + j) > 2:
                    continue
                q = X * 0.761 * (i + 0.5 * j) + Z * 0.659 * j
                ton = teinte if (i + j) % 3 else "df8133"
                m.bague(0.413, 0.413, 2, centre=q, n=6, ton=melange(ton, 0.57 + 0.149 * (i + 2)), mat=ÉMAIL)
                m.bague(0.413, 0.046, 3, centre=q, n=6)
                m.eclat(q, pi / 3, 0.285, 0.108, "fbd672", 4)
        return
    for i in range(3 if n == 4 else 5):
        a = i * tau / (3 if n == 4 else 5)
        tige = [m.axe(a + j * 0.103) * (0.143 + j * 0.131) for j in range(17)]
        m.ruban(tige, 0.029, m.orfin, 6, bord=0, mat=LAITON)
        for j in range(5, 16, 2):
            s = (-1) ** ((j - 3) // 2)
            longueur = 0.732 if j < 13 else 0.368
            q = tige[j]
            if n == 4 or s == 1:
                lame(
                    m, q, a + j * 0.103 + 1.1 * (1 + s), longueur, 0.18 if j < 13 else 0.092, teinte, 2 + (s + 1)
                )
            else:
                m.eclat(q + m.axe(a) * 0.143, a, 0.238, 0.099, "ebbd66", 3, LAITON)
        m.bague(0.081, 0.081, 5, centre=tige[-1], n=8, ton="ffd8c6", mat=LAMPE)
    m.bague(0.417, 0.417, 7, n=12, ton="282841", mat=ÉMAIL)
    m.bague(0.438, 0.04, 8, n=12)
    m.bague(0.314, 0.314, 9, n=6, ton=teinte, mat=ÉMAIL)


def spherique(m, teinte, n):
    # Positions des lunes, bras du pendule ou éclipse.
    if n == 13:
        for i in range(3):
            m.bague(2.172 - i * 0.193, 0.05, 2, arc=(0.574, pi - 0.574), n=38)
        for i in range(13):
            a = pi * 0.2 + i * pi * 0.05
            m.eclat(m.axe(a) * 2.192, a, 0.176 if i % 3 == 0 else 0.094, 0.038, teinte, 3)
        p = -Z * 1.584
        for i in range(3):
            q = m.axe(1.199 + i * 0.48) * (1.943 - abs(i - 1) * 0.497)
            m.ruban([p, q], 0.068 if i == 0 else 0.023, teinte, 4 + i, bord=0.024)
            m.bague(
                0.342,
                0.342 if i == 0 else 0.052,
                5 + i,
                centre=q,
                n=24,
                ton=teinte if i == 0 else m.orfin,
                mat=ÉMAIL,
            )
        m.bague(0.373, 0.373, 7, centre=p, n=24)
        m.bague(0.288, 0.288, 8, centre=p, n=24, ton="23435a", mat=ÉMAIL)
        m.bague(0.106, 0.106, 9, centre=p, n=12, ton=teinte, mat=LAMPE)
        return
    if n == 6:
        for i in range(3):
            a = i * pi / 3 + 0.372
            u, v = m.axe(a), m.axe(a + pi / 2)
            pts = [u * 2.15 * cos(j * tau / 56) + v * 1.017 * sin(j * tau / 56) for j in range(57)]
            m.ruban(pts, 0.028, teinte if i == 0 else m.orfin, 1 + i, bord=0, mat=LAITON)
            m.bague(0.171, 0.171, 5, centre=pts[26], n=16, ton=teinte, mat=ÉMAIL)
            m.bague(0.193, 0.028, 6, centre=pts[26], n=16)
        m.bague(0.717, 0.717, 4, ton="275e6a", mat=ÉMAIL)
        m.bague(0.781, 0.064, 5)
        for i in range(8):
            a = i * tau / 8
            lame(m, m.axe(a) * 0.16, a, 0.477, 0.121, "fecd59", 5)
        m.bague(0.162, 0.162, 7, n=16, ton="f5bb55", mat=LAMPE)
        return
    for i in range(32):
        a = tau * i / 32
        m.eclat(m.axe(a) * 1.59, a, 0.639 if i % 2 else 0.482, 0.089, teinte if i % 2 else m.orfin, 3)
    m.bague(1.21, 1.21, 4, ton="f1cc86", mat=ÉMAIL)
    m.bague(1.21, 0.04, 5, ton="ffd691", mat=LAMPE)
    m.bague(1.119, 1.119, 6, centre=X * 0.234 - Z * 0.12, ton="14152f", mat=ÉMAIL)
    for i in range(7):
        a = tau * i / 7 - 0.35
        m.eclat(X * 0.12 + m.axe(a) * 0.785, a, 0.061, 0.037, "dce8f1", 7, LAMPE)


def ailes(m, teinte, n):
    if n == 11:
        # Page ouverte avec initiale et tranches.
        for s in (-1, 1):
            u = X * s
            for k in range(3):
                q = u * (0.115 - k * 0.053) + Z * 0.072 * k
                m.facette(
                    [q - Z * 0.991, q + u * 1.467 - Z * 1.274, q + u * 1.467 + Z * 0.997, q + Z * 1.22],
                    ["f3deb1", "956248", "482835"][k],
                    4 - k,
                )
            for i in range(8):
                if s < 0 and i < 3:
                    continue
                q = u * 0.352 + Z * (-0.733 + i * 0.219)
                m.ruban([q, q + u * (0.677 if i % 3 == 1 else 1.091) - Z * 0.168], 0.036, "5b3e39", 5, bord=0)
        m.eclat(-X * 0.826 - Z * 0.639, 0.655, 0.361, 0.184, "ad3926", 5)
        m.eclat(-X * 0.826 - Z * 0.639, 0.655, 0.173, 0.089, m.orfin, 6, LAITON)
        m.ruban([-Z * 1.511, Z * 1.775], 0.045, "b54533", 7)
        m.eclat(Z * 1.831, pi / 2, 0.32, 0.151, "d57f5d", 7)
    elif n == 10:
        for i in range(3):
            p = X * ((i - 1) * 1.038)
            z = 0.72 if i != 1 else 1.235
            m.facette(
                [
                    p - X * 0.435 - Z * 1.256,
                    p + X * 0.435 - Z * 1.256,
                    p + X * 0.435 + Z * z,
                    p + Z * (z + 0.547),
                    p - X * 0.435 + Z * z,
                ],
                teinte if i == 1 else "385782",
                2,
            )
            for j in range(3):
                a = p + Z * (z - j * 0.394)
                m.ruban(
                    [a - X * 0.387 - Z * 0.313, a + Z * 0.054, a + X * 0.387 - Z * 0.313],
                    0.053,
                    m.orfin,
                    3,
                    bord=0,
                    mat=LAITON,
                )
            m.eclat(p - Z * 0.812, pi / 2, 0.298, 0.186, "ffe38b", 4)
        m.ruban([-X * 1.713 - Z * 1.297, X * 1.713 - Z * 1.297], 0.062, m.orfin, 4, mat=LAITON, bord=0)
    else:
        z = -1.95 if n == 18 else -0.736
        p = Z * z
        count = 15 if n == 18 else 7
        for i in range(count):
            a = pi * 0.17 + pi * 0.66 * i / (count - 1)
            long = 3.97 if n == 18 else (2.628 if i % 2 else 1.898)
            lame(
                m,
                p + m.axe(a) * 0.448,
                a,
                long - 0.448,
                0.109 if n == 18 else 0.192,
                teinte if i % 2 == 0 else m.orfin,
            )
            if n == 7:
                t = p + m.axe(a) * long
                m.bague(0.163, 0.163, 7, centre=t, n=12, ton="dfa637", mat=ÉMAIL)
        m.bague(0.544, 0.544, 6, centre=p, n=24, ton=teinte, mat=ÉMAIL)
        m.bague(0.554, 0.04, 7, centre=p, n=24)
        if n == 18:
            m.bague(2.51, 0.1, 8, arc=(1.03, 2.104), n=20, centre=p)
        else:
            for i in range(3):
                m.bague(1.09 + i * 0.18, 0.052, 3, arc=(pi * 1.321, pi * 1.679), n=16, centre=p)


def rosace(m, teinte, n):
    if n in (3, 17):
        # Brasier à quatre flammes ou guirlande de sept lanternes.
        count = 4 if n == 3 else 7
        for j in range(count):
            a = j * tau / count + 0.38
            u = m.axe(a)
            if n == 3:
                points = [m.axe(a + 0.207 * sin(k * 0.371)) * ((k + 4) * 0.122) for k in range(16)]
                m.ruban(points, [0.037 + 0.316 * sin((k + 0.02) * pi / 15) for k in range(16)], teinte, 3)
                m.ruban(points[2:10], 0.084, "ffd487", 4, bord=0)
            else:
                q = u * 1.46
                m.ruban([q - u * 0.767, q + u * 0.779], 0.027, m.orfin, 2, bord=0)
                for k, r in enumerate([0.469, 0.388, 0.133]):
                    m.bague(r, r, 3 + k, centre=q, n=8, ton=[m.orfin, teinte, "ffc16f"][k], mat=ÉMAIL)
                m.eclat(q + u * 0.676, a, 0.142, 0.077, teinte, 3)
        m.bague(0.556, 0.556, 6, ton="672e27", mat=ÉMAIL, n=20)
        m.bague(0.556, 0.042, 7, n=20)
        m.eclat(X * 0, pi / 2, 0.363, 0.198, "f6a149", 8, LAMPE)
        return
    count = {5: 4, 8: 7, 14: 8, 16: 6}[n]
    for j in range(count):
        a = tau * j / count + (0.782 if n == 5 else 0.0)
        u, v = m.axe(a), m.axe(a + pi / 2)
        if n == 16:
            m.ruban([u * 0.17, u * 2.286], 0.058, teinte, 3)
            for i in range(2):
                q = u * (0.973 + i * 0.568)
                m.ruban([q + u * 0.446 + v * 0.349, q, q + u * 0.446 - v * 0.349], 0.065, teinte, 4, bord=0.018)
            m.eclat(2.238 * u, a, 0.127, 0.057, "eff3ff", 5, LAMPE)
        elif n == 14:
            lame(m, u * 0.32, a, 1.738, 0.322, teinte)
            m.bague(0.116, 0.116, 4, centre=u * 2.169, n=10, ton="efe8dd", mat=ÉMAIL)
            m.eclat(m.axe(a + pi / count) * 1.363, a + pi / count, 0.728, 0.228, "5aa4a9", 5)
        else:
            q = u * (1.343 if n == 5 else 1.309)
            m.eclat(q, a, 1.042, 0.674 if n == 5 else 0.516, m.orfin, 4, LAITON)
            m.eclat(q, a, 0.903, 0.558 if n == 5 else 0.415, teinte, 5)
            m.eclat(q + v * 0.048, a, 0.491, 0.219, "253254" if n == 5 else "6b448f", 6)
            m.eclat(q + 0.353 * u, a, 0.235, 0.062, "eddef3", 7, LAMPE)
            w = m.axe(a + pi / count)
            m.eclat(w * 1.898, a + pi / count, 0.457, 0.164, teinte, 3)
    m.bague(0.401, 0.401, 8, ton=m.orfin, mat=LAITON, n=count * 2)
    m.bague(0.322, 0.322, 9, ton=teinte, mat=ÉMAIL, n=count)


# Fond d'émail, verre coloré, dessin, nombre de claveaux de la bordure.
PIERRES = {
    2: ("123c57", "8bd7c5", nautiles, 24),
    3: ("60232a", "ed7631", rosace, 12),
    4: ("153e38", "99ce67", herbier, 9),
    5: ("142f51", "779bdd", rosace, 8),
    6: ("153447", "2f919e", spherique, 36),
    7: ("592b29", "e48c41", ailes, 14),
    8: ("372849", "ac8bc8", rosace, 14),
    9: ("173653", "69b9df", nautiles, 22),
    10: ("312d46", "cd4939", ailes, 8),
    11: ("353445", "d78349", ailes, 16),
    12: ("342b2e", "f6c966", herbier, 12),
    13: ("172b4e", "70cacc", spherique, 24),
    14: ("1d425e", "b6ddd9", rosace, 16),
    15: ("502241", "e76b8c", herbier, 10),
    16: ("23334b", "afd9ff", rosace, 12),
    17: ("672b28", "ed854d", rosace, 14),
    18: ("642a46", "f38737", ailes, 24),
    19: ("151b37", "7998cd", spherique, 32),
}


def pierre_du_repos(g, t):
    n = g.p.n
    fond, teinte, tracer, count = PIERRES[n]
    m = Marqueterie(g.decor, t + Y * 0.021, g.metal)
    taille = 2.633
    g.decor.fut(t + Y * 0.001, m.centre, taille, taille, fond, ÉMAIL, 48, cap=False)
    m.bague(taille, taille, 0, ton=fond, mat=ÉMAIL, n=48)
    m.bague(2.622, 0.039, 1, n=48)
    for i in range(count):
        a = tau * i / count
        r = tau * (0.5 - 0.032) / count
        m.bague(
            2.563, 0.139, 2, n=4, arc=(a - r, a + r), ton=melange(teinte, 0.318 if i % 2 else 0.473), mat=ÉMAIL
        )
        m.eclat(m.axe(a) * 2.493, a, 0.053, 0.141, g.metal, 3, LAITON)
    m.bague(2.413, 0.028, 1, n=48)
    tracer(m, teinte, n)
