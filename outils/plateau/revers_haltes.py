"""Objets au revers des dix-huit salles de repos.

Ces meubles remplacent le second exemplaire de la signature. L'emprise
reste à l'intérieur de l'appui octogonal existant.
"""

from math import sin, cos, tau, pi
from random import Random

from dais import cloche, tulipe
from ensembles_blender import anneau, radial, limbe
from incrustations import Marqueterie
from maillage import X, Y, Z, GRÈS, LAITON, ÉMAIL, LAMPE, BOIS, FER, TRONC, ÉTOFFE, GRAVURE, melange


def lutrin(o, p, u, v, n, teinte, metal):
    axes = u, Y, v
    for s in (-1, 1):
        a = p + u * 0.631 * s
        o.bloc(a + Y * 0.856, (0.089, 1.836, 0.469), "4d3036", BOIS, axes)
        o.boule(a + Y * 1.798, (0.091, 0.139, 0.091), metal, LAITON, 7, 4)
        o.bloc(a + Y * 1.472, (0.127, 0.074, 0.489), metal, LAITON, axes)
        o.bloc(a + Y * 0.172, (0.147, 0.304, 0.505), "683e29", BOIS, axes)
    for i in range(3):
        q = p + Y * (0.091 + i * 0.532)
        o.bloc(q, (1.397, 0.088, 0.528), "81504a", BOIS, axes)
        o.bloc(q + v * 0.268, (1.334, 0.022, 0.021), metal, LAITON, axes)
        if n == 11:
            # Rouleaux scellés dans le casier bas, dos des ouvrages en haut.
            for j in range(8):
                t = q + u * (j - 3.5) * 0.136
                if i == 0:
                    for k in range(2):
                        a = t + Y * (0.127 + k * 0.145)
                        o.fut(a - v * 0.221, a + v * 0.282, 0.064, 0.064, "dcc596", ÉMAIL, n=8)
                        o.fut(a + v * 0.266, a + v * 0.292, 0.047, 0.021, "963136", ÉMAIL, n=7)
                    continue
                h = 0.325 + 0.063 * cos(j * 71.8 + i * 12.0)
                col = ("673130", "2a4652", "613445", "324236", "855733")[(i + j * 3) % 5]
                o.bloc(t + Y * (0.048 + h * 0.5), (0.122, h, 0.341), col, ÉTOFFE, axes)
                o.bloc(
                    t + Y * (h * 0.5 + 0.053) + v * 0.175,
                    (0.067, 0.089, 0.009),
                    "e1b671" if (i + j) % 3 else "dfcaa3",
                    ÉMAIL,
                    axes,
                )
                o.bloc(t + Y * (h + 0.048) + v * 0.011, (0.097, 0.009, 0.276), "d3c3a9", ÉMAIL, axes)
                for hauteur in (0.116, h - 0.021):
                    o.bloc(t + Y * hauteur + v * 0.177, (0.121, 0.022, 0.018), metal, LAITON, axes)
        elif n == 14:
            for j in range(3):
                t = q + Y * 0.052 + u * (j - 1) * 0.371
                if i < 2:
                    for k in range(1 + (2 + j + 2 * i) % 5):
                        a = t + Y * (k * 0.048)
                        o.fut(a, a + Y * 0.059, 0.087, 0.164, "dde8ef", ÉMAIL, 12)
                        anneau(o, a + Y * 0.059, X, Z, 0.16, 0.011, "36549b", ÉMAIL, 12)
                else:
                    o.boule(t + Y * 0.188, (0.128, 0.175, 0.128), "c9dee0", ÉMAIL, 10, 6)
                    o.fut(t + Y * 0.247, t + Y * 0.396, 0.078, 0.099, "285094", ÉMAIL, n=10)
                    o.fut(t - Y * 0.011, t + Y * 0.059, 0.082, 0.094, "3c5a90", ÉMAIL, 12)
                    anneau(o, t + Y * 0.397, X, Z, 0.099, 0.009, metal, LAITON, 12)
                    for k in range(8):
                        d = radial(k * pi / 4)
                        a = t + Y * 0.189 + d * 0.127
                        b = Y.cross(d) * 0.029
                        o.face((a + b, a + Y * 0.064, a - b, a - Y * 0.064), "285094", ÉMAIL)
        else:
            for j in range(6 - i):
                a = q + Y * 0.051 + u * (j - (5 - i) * 0.5) * 0.191
                h = 0.147 + 0.142 * ((j + 2 * i) % 3) / 2
                o.fut(a, a + Y * h, 0.053, 0.058, "fae0aa", ÉMAIL, n=8)
                o.fut(a - Y * 0.011, a + Y * 0.029, 0.078, 0.061, metal, LAITON, 10)
                o.fut(a + Y * h, a + Y * (h + 0.108), 0.033, 0.006, teinte, LAMPE, 7)
                o.fut(
                    a + Y * (h - 0.086) + v * 0.056,
                    a + Y * (h + 0.017) + v * 0.057,
                    0.007,
                    0.017,
                    "fcebd3",
                    ÉMAIL,
                    6,
                )


def hydraulique(o, p, u, v, n, teinte, metal):
    # Chaque canal aboutit dans une vasque. Les filets sont émaillés.
    niveaux = (0.283, 0.707, 1.154, 1.592) if n == 9 else (0.237, 0.86, 1.464)
    for i, h in enumerate(niveaux):
        s = (-1) ** i
        q = p + u * s * 0.219 + Y * h
        r = 0.513 - i * 0.055
        o.fut(q - Y * 0.224, q, 0.127, r, "306078" if i % 2 else "587687", GRÈS, 12)
        anneau(o, q, X, Z, r, 0.023, metal, LAITON, 16)
        o.fut(q, q + Y * 0.012, r * 0.882, r * 0.882, "50969c", ÉMAIL, n=14)
        # Deux supports, chacun commun aux vasques de son côté.
        o.fut(q - Y * 0.173, q - Y * 0.152, r * 0.44, r * 0.528, metal, LAITON, n=12)
        for j in range(8):
            d = radial(j * pi / 4)
            o.fut(q - Y * 0.193 + d * 0.144, q - Y * 0.037 + d * (r * 0.947), 0.013, 0.018, metal, LAITON, 5)
        if i >= len(niveaux) - 2:
            o.fut(q - v * 0.234, q - Y * h - v * 0.234, 0.091, 0.156, metal, LAITON, n=8)
        if i:
            # La goulotte mord sur la lèvre et déborde, même sur la coupe
            # la plus étroite. Le jet se resserre avant l'écume.
            sortie = (v * 0.72 - u * s * 0.69).normalized()
            b = q + sortie * r
            o.fut(b - sortie * 0.102, b + sortie * 0.071, 0.063, 0.05, metal, LAITON, 8)
            a = p + u * (-s * 0.151) + v * 0.253 + Y * (niveaux[i - 1] + 0.013)
            c = b + sortie * 0.065
            o.courbe(
                [c, c + sortie * 0.057 - Y * 0.035, a + Y * 0.181, a],
                (0.035, 0.032, 0.021, 0.043),
                teinte,
                LAMPE,
                7,
                lisser=True,
            )
            anneau(o, a, X, Z, 0.087, 0.006, "b9e2dc", ÉMAIL, 17)
            o.boule(a, (0.059, 0.032, 0.061), "deeaf6", ÉMAIL, 8, 4)
        if i >= len(niveaux) - 2:
            pied = q - Y * h - v * 0.234
            for y in (0.043, h * 0.566, h - 0.189):
                k = pied + Y * y
                rayon = 0.17 - 0.06 * (y / h)
                o.fut(k, k + Y * 0.047, rayon, rayon + 0.01, "785033", LAITON, 12)
            for j in range(8):
                d = radial(j * pi / 4)
                o.fut(pied + d * 0.154, pied + d * 0.097 + Y * (h - 0.094), 0.012, 0.008, "804a28", LAITON, 5)
    bec = q + Y * 0.209
    o.courbe([q - v * 0.234, bec - v * 0.234, bec - v * 0.109 + Y * 0.083, bec], 0.041, metal, LAITON, 7)
    o.fut(bec, q + Y * 0.009, 0.022, 0.014, teinte, LAMPE, 7)
    o.boule(bec - Y * 0.087, (0.076, 0.103, 0.076), teinte, LAMPE, 8)
    if n == 2:
        anneau(o, p + Y * 1.264 - v * 0.289, u, Y, 0.597, 0.034, metal, LAITON, 24)
        for i in range(7):
            a = p + Y * 1.264 - v * 0.289 + (u * cos(i * pi / 6) + Y * sin(i * pi / 6)) * 0.592
            o.boule(a, (0.058, 0.061, 0.058), teinte, LAMPE, 7)


def engrenages(o, p, u, v, n, teinte, metal):
    a = p + Y * 1.041
    for s in (-1, 1):
        q = p + u * s * 0.575
        o.poutre(q, q + Y * 1.137, 0.103, "513734", BOIS)
        o.poutre(q + Y * 0.379, p + Y * 0.923, 0.066, metal, LAITON)
        for h in (0.027, 0.31, 0.92, 1.116):
            w = 0.18 if h == 0.027 else 0.139
            o.taille_douce(q + Y * h, (w, 0.081, w), metal, LAITON, (u, Y, v), k=1, coupe=0.014)
        for j in (-1, 1):
            pied = q + v * (j * 0.249)
            o.poutre(pied + Y * 0.021, q + Y * 0.357, 0.049, "623634", BOIS)
            o.fut(pied - Y * 0.039, pied + Y * 0.052, 0.074, 0.051, metal, LAITON, 8)
        o.fut(q + Y * 1.127, q + Y * 1.211, 0.056, 0.018, metal, LAITON, 7)
    if n == 7:
        o.poutre(a - u * 0.701 + Y * 0.027, a + u * 0.701 + Y * 0.027, 0.112, "694331", BOIS)
        for i in range(5):
            q = a + u * (i - 2) * 0.215
            b = q + Y * (0.526 + 0.289 * cos(i * 0.87))
            o.fut(q, b, 0.097, 0.097, metal, LAITON, 10, cap=False)
            o.fut(b, b - Y * 0.042, 0.104, 0.104, teinte, LAMPE, 10, cap=False)
            o.fut(b - Y * 0.057, b - Y * 0.111, 0.101, 0.101, "4f3c32", FER, 10, cap=False)
            o.fut(q + Y * 0.112, q + Y * 0.148, 0.102, 0.107, "804432", ÉMAIL, 10, cap=False)
            o.bloc(q + Y * 0.293 + v * 0.097, (0.071, 0.077, 0.016), "493739", FER, (u, Y, v))
            cloche(o, q - Y * (0.326 + 0.113 * i), 0.107, "b58251", metal)
            o.fut(q, q - Y * (0.142 + 0.113 * i), 0.014, 0.016, metal, FER, 6)
        return
    anneau(o, a, u, Y, 0.674, 0.056, metal, LAITON, 36)
    o.fut(a - v * 0.118, a - v * 0.034, 0.634, 0.632, "273158", ÉMAIL, n=32)
    b = Marqueterie(o, a - v * 0.033, metal, u, Y, v)
    b.bague(0.598, 0.013, 1, n=36)
    b.bague(0.438, 0.008, 2, n=36)
    for k in range(48):
        angle = k * tau / 48
        if k % 4:
            b.eclat(b.axe(angle) * 0.561, angle, 0.029, 0.009, metal, 2, LAITON)
    if n == 13:
        for i in range(4):
            q = b.axe(pi * i / 2 + pi / 4) * 0.303
            b.bague(0.107, 0.019, 3, n=14, centre=q, ton="ba9363")
            b.bague(0.027, 0.027, 4, n=9, centre=q, ton=metal)
            for k in range(5):
                d = b.axe(k * tau / 5)
                b.ruban([q + d * 0.01, q + d * 0.132], 0.009, metal, 5, bord=0, mat=LAITON)
    for i in range(12):
        cap = i * tau / 12
        b.eclat(b.axe(cap) * 0.531, cap, 0.076, 0.031, teinte, 3, LAMPE)
    if n == 13:
        for i in (0.534, 2.053):
            b.ruban(
                [u * 0, b.axe(i) * (0.469 if i < 1 else 0.371)],
                0.029,
                metal,
                5 if i < 1 else 7,
                bord=0,
                mat=LAITON,
            )
        o.fut(a - v * 0.061, a + v * 0.178, 0.084, 0.049, metal, LAITON, 10)
        o.fut(a - Y * 0.465, a - Y * 0.976, 0.021, 0.022, metal, LAITON, 7)
        o.fut(p + Y * 0.124 - v * 0.039, p + Y * 0.124 + v * 0.039, 0.109, 0.147, metal, LAITON, 12)
    elif n == 6:
        anneau(o, a, u, v, 0.584, 0.036, metal, LAITON, 24)
        anneau(o, a, (u + Y).normalized(), v, 0.643, 0.032, "6da7b4", ÉMAIL, 24)
        o.boule(a, (0.217, 0.217, 0.217), "ee963f", LAMPE, n=13)
        for j in range(4):
            t = a + u * (0.584 * cos(1.31 * j + 0.823)) + v * (0.584 * sin(1.31 * j + 0.823))
            o.boule(t, (0.087, 0.087, 0.087), ("99dce5", "bd5738", "ebbc71", "508eaf")[j], GRAVURE, 9, 5)
    else:
        o.fut(a - v * 0.057, a + v * 0.062, 0.392, 0.394, "ecaf65", LAMPE, 24)
        for j in range(11):
            a0 = tau * j / 11
            t = a + u * (0.213 * cos(a0)) + Y * (0.293 * sin(a0)) + v * 0.114
            o.fut(t - v * 0.066, t, 0.006, 0.008, metal, LAITON, 5)
            o.boule(t, (0.014, 0.016, 0.014), teinte, GRAVURE, 6, 3)
        o.fut(a + u * 0.086 + v * 0.036, a + u * 0.086 + v * 0.117, 0.374, 0.371, "17172f", ÉMAIL, 24)


def verrerie(o, p, u, v, n, teinte, metal):
    # Verrières, métier, cristaux naturels ou verre de givre.
    r = Random(n * 149)
    if n == 5:
        for i in range(-1, 2):
            q = p + u * i * 0.359
            h = 1.36 if i else 1.793
            pts = [
                q + Y * 0.099 - u * 0.071,
                q + u * 0.099,
                q + u * 0.143 + Y * (h - 0.194),
                q + Y * h,
                q + Y * (h - 0.156) - u * 0.14,
            ]
            centre = q + Y * (h * 0.571) + v * 0.057
            for j in range(len(pts)):
                o.face(
                    [pts[j - 1], pts[j], centre],
                    mat=GRAVURE,
                    tons=("285b78", "5894ad", "caebee"),
                    vent=(0.08, 0.14, 0.82),
                )
            # Tranche et revers bleu nuit visibles depuis la colonne.
            o.face([k - v * 0.029 for k in pts[::-1]], "27415a", ÉMAIL)
            for k in (0, 1):
                a = q + Y * (0.269 + k * 0.077)
                o.poutre(
                    a - u * 0.066 + v * 0.046, a + u * 0.077 + v * 0.047 + Y * 0.157, 0.014, teinte, GRAVURE
                )
            o.taille_douce(q + Y * 0.083, (0.254, 0.166, 0.171), "524459", FER, (u, Y, v), k=1, coupe=0.029)
            for s in (-1, 1):
                # La monture retombe des deux côtés du miroir.
                t = q + v * 0.33 * s
                o.courbe(
                    (t, q + v * s * 0.171 + Y * 0.067, q + Y * 0.205), (0.042, 0.024, 0.019), metal, LAITON, 7
                )
                o.boule(t + Y * 0.011, (0.063, 0.048, 0.061), "5794a8", ÉMAIL, 9, 4)
            o.bloc(q + Y * 0.119, (0.274, 0.029, 0.188), metal, LAITON, (u, Y, v))
            o.courbe([*pts, pts[0]], 0.037, metal, LAITON, 6, cap=False)
            o.poutre(
                q + Y * (h - 0.231) - u * 0.091 + v * 0.025,
                q + Y * (h - 0.433) + u * 0.071 + v * 0.026,
                0.021,
                teinte,
                LAMPE,
            )
        return
    if n in (3, 10, 18):
        for s in (-1, 1):
            pied = p + u * 0.59 * s
            o.fut(pied, pied + Y * 1.826, 0.055, 0.049, metal, LAITON, 10)
            o.fut(pied - Y * 0.01, pied + Y * 0.139, 0.118, 0.072, "623938", BOIS, 9)
            o.boule(pied + Y * 1.837, (0.067, 0.098, 0.067), metal, LAITON, 9, 5)
            for h in (0.139, 0.187, 1.579, 1.636):
                o.fut(pied + Y * h, pied + Y * (h + 0.026), 0.081, 0.082, metal, LAITON, 9)
        o.poutre(p - u * 0.698 + Y * 1.747, p + u * 0.698 + Y * 1.747, 0.085, "6a362d", BOIS)
        for i in (-1, 0, 1):
            a = p + Y * 1.715 + u * i * 0.326
            q = a - Y * (0.476 + 0.218 * abs(i))
            o.fut(a, q, 0.016, 0.018, metal, FER, 6)
            if n != 3:
                for s in (-1, 1):
                    depart = a + u * (0.121 * s) + v * 0.008
                    o.fut(depart, depart - Y * (a.y - q.y + 0.042), 0.008, 0.009, metal, LAITON, 5)
                    anneau(o, depart + Y * 0.039, v, Y, 0.064, 0.014, metal, LAITON, 10)
            if n == 3:
                cloche(o, q - Y * 0.33, 0.186, "712d26", metal)
                tulipe(o, q - Y * 0.598, "ee7632", metal, k=0.636)
            else:
                col = ("876046", "973a33", "472e51", "375d72")
                o.face(
                    [a - u * 0.14, a + u * 0.14, q + u * 0.14, q - Y * 0.247, q - u * 0.14],
                    col[2 + i if n == 18 else 1 + i],
                    ÉTOFFE,
                )
                o.courbe(
                    [q - u * 0.14 + v * 0.018, q - Y * 0.247 + v * 0.018, q + u * 0.14 + v * 0.018],
                    0.023,
                    metal,
                    LAITON,
                    5,
                )
                for k in range(2):
                    b = q + Y * (0.089 + k * 0.169) + v * 0.024
                    o.face([b - u * 0.071, b + Y * 0.071, b + u * 0.071, b - Y * 0.071], teinte, LAMPE)
        if n == 10:
            # Rouleau de tension et navettes de la bannière.
            a = p + Y * 0.261
            o.fut(a - u * 0.652, a + u * 0.652, 0.071, 0.071, "463041", BOIS, 10)
            for j in range(7):
                t = a + u * (j - 3) * 0.153
                o.fut(
                    t - u * 0.071, t + u * 0.071, 0.112, 0.112, ("30527b", "8c3341", "683536")[j % 3], ÉTOFFE, 10
                )
                o.fut(t + u * 0.063, t + u * 0.076, 0.123, 0.123, metal, LAITON, 10)
            for j in (-1, 0, 1):
                b = a + u * j * 0.326
                for m in range(-4, 5):
                    # Chaque fil rejoint le bord en pointe de la bannière.
                    depart = b + u * (m * 0.029) + v * 0.098
                    fil = depart + Y * (0.532 + (0.218 if j == 0 else 0.0) + abs(m) * 0.051)
                    o.courbe(
                        [depart, depart + Y * 0.317 - v * 0.042, fil - v * 0.098],
                        0.007 if not m % 2 else 0.005,
                        ("b78655", "e6d494", "a38c86")[m % 3],
                        ÉTOFFE,
                        4,
                    )
            for s in (-1, 1):
                q = p + Y * 0.534 + v * (s * 0.041)
                o.fut(q - u * 0.646, q + u * 0.646, 0.038, 0.038, "734233", BOIS, 10)
            # Une navette, garnie de fil rouge, repose dans le peigne.
            k = p + Y * 0.588 + v * 0.093 - u * 0.206
            for s in (-1, 1):
                o.courbe(
                    [k - u * 0.182, k - u * 0.069 + v * s * 0.062, k + u * 0.066 + v * s * 0.062, k + u * 0.18],
                    (0.016, 0.028, 0.028, 0.014),
                    metal,
                    LAITON,
                    7,
                )
            o.fut(k - u * 0.077, k + u * 0.071, 0.056, 0.053, "9f352c", ÉTOFFE, 11)
        elif n == 18:
            # La cloche est suspendue entre les montants. Son battant
            # garde du jour au-dessus du reflet sur le bronze.
            montant = p + Y * 0.719
            o.fut(montant - u * 0.642, montant + u * 0.642, 0.042, 0.04, metal, LAITON, 10)
            for s in (-1, 1):
                t = montant + u * s * 0.569
                o.poutre(t - Y * 0.176, t - u * s * 0.175, 0.047, "612f29", BOIS)
                o.courbe(
                    [t, t - u * s * 0.125 - Y * 0.277, montant - u * 0.117 * s - Y * 0.339],
                    0.015,
                    "955625",
                    LAITON,
                    6,
                )
            anneau(o, montant - Y * 0.058, u, Y, 0.069, 0.018, metal, LAITON, 12)
            o.fut(montant - Y * 0.144, montant - Y * 0.107, 0.047, 0.032, metal, LAITON, 10)
            cloche(o, p + Y * 0.184, 0.221, "724434", metal)
            o.fut(p - Y * 0.011, p + Y * 0.059, 0.337, 0.328, "633040", BOIS, 16)
            anneau(o, p + Y * 0.057, X, Z, 0.33, 0.02, metal, LAITON, 18)
            o.fut(p + Y * 0.053, p + Y * 0.066, 0.301, 0.301, "b25c31", LAITON, 18)
        else:
            o.fut(p - Y * 0.016, p + Y * 0.164, 0.292, 0.433, "493744", FER, 12)
            anneau(o, p + Y * 0.161, X, Z, 0.431, 0.027, metal, LAITON, 16)
            for j in range(9):
                t = p + Y * 0.132 + radial(j * 2.39) * (0.279 * j / 9)
                o.boule(t, (0.116, 0.059, 0.089), "b36326" if j % 3 else teinte, GRAVURE, 7, 3)
        return
    # Amas rayonnant de géodes ou éclats bifides de givre, taillés dans un
    # même prisme. Leurs bases plongent réellement dans la roche.
    glace = n == 16
    fond = "295570" if glace else "351e47"
    sombre = "417dae" if glace else "5d327b"
    pointe = "eafaff" if glace else "eddbfd"
    o.fut(p - Y * 0.012, p + Y * 0.092, 0.598, 0.628, fond, GRÈS, 18)
    anneau(o, p + Y * 0.089, X, Z, 0.63, 0.022, metal, LAITON, 18)
    for i in range(32):
        a = i * 2.399
        d = radial(a)
        q = p + d * r.uniform(0.376, 0.57) + Y * 0.083
        k = r.uniform(0.079, 0.16)
        o.boule(q, (k, r.uniform(0.068, 0.203), k), melange(sombre, r.uniform(0.44, 1.362)), GRÈS, 7, 3)
    for i in range(6 if glace else 7):
        a = tau * i / (6 if glace else 7)
        axe = radial(a)
        h = (1.421 + 0.174 * cos(i * pi)) if glace else r.uniform(0.556, 1.418)
        q = p + axe * (0.193 if glace else 0.467) + Y * 0.051
        if glace:
            # La branche double de chaque grand cristal est emboîtée
            # aux deux tiers de sa hauteur, de part et d'autre du méplat.
            sommet = p + axe * 0.484 + Y * h
            cristal(o, q, sommet, 0.131, a, fond, sombre, teinte, pointe)
            for s in (-1, 1):
                k = q.lerp(sommet, 0.631)
                f = k + Y * 0.288 + Y.cross(axe) * (s * 0.198) + axe * 0.062
                cristal(o, k, f, 0.061, a + 0.078 * s, sombre, teinte, "addbf0", pointe)
            cristal(
                o,
                p + axe * 0.421,
                p + axe * 0.621 + Y * r.uniform(0.413, 0.774),
                0.112,
                a,
                sombre,
                "72acd0",
                teinte,
                pointe,
            )
        else:
            cristal(o, q, q + axe * 0.176 + Y * h, 0.176, a, fond, sombre, teinte, pointe)
            for j in range(3):
                d = radial(a + 0.366 + j * 0.121)
                cristal(
                    o,
                    p + d * 0.29,
                    p + d * (0.591 - 0.113 * j) + Y * r.uniform(0.342, 0.977),
                    0.086 + j * 0.013,
                    a + 0.24 * j,
                    fond,
                    "824491",
                    "c787f4",
                    pointe,
                )
    if glace:
        o.boule(p + Y * 0.33, (0.329, 0.398, 0.338), "45b5db", ÉMAIL, 12, 8)
        cristal(o, p + Y * 0.132, p + Y * 1.864, 0.169, 0.028, "31698a", "6db8c0", "b3e4ed", pointe)
        for k in (0.654, 0.938):
            anneau(o, p + Y * k, X, Z, 0.156 - 0.03 * k, 0.019, metal, LAITON, 12)
    else:
        o.boule(p + Y * 0.297, (0.343, 0.384, 0.343), "8052a6", GRAVURE, n=10, etages=5)
        for j in range(11):
            a = j * 2.399
            q = p + radial(a) * 0.109 + Y * 0.421
            cristal(
                o,
                q,
                q + radial(a) * 0.081 + Y * r.uniform(0.318, 0.911),
                0.112,
                a,
                "2e214c",
                "825298",
                teinte,
                pointe,
            )


def cristal(o, p, t, r, a, bas, ombre, ton, haut):
    gorge = p.lerp(t, 0.815)
    pied = [p + radial(a + k * pi / 3) * r for k in range(6)]
    face = [gorge + radial(a + k * pi / 3) * r * 0.713 for k in range(6)]
    for j in range(6):
        milieu = melange(ton, 0.64 + 0.357 * cos(j * 2.41 + a))
        o.face(
            (pied[j - 1], pied[j], face[j], face[j - 1]),
            mat=GRAVURE,
            tons=(bas, ombre, milieu, melange(milieu, 1.24)),
            vent=(0.0, 0.091, 0.58, 0.64),
        )
        o.face((face[j - 1], face[j], t), mat=GRAVURE, tons=(milieu, ton, haut), vent=(0.58, 0.87, 1.0))


# Couleur des feuilles basses, du revers tendre, de la corolle et de sa pointe.
SERRES = {
    4: ("214a38", "88c944", "cccace", "fffff0"),
    12: ("344127", "9fba45", "db6018", "ffd86b"),
    15: ("342338", "ac414a", "9c1029", "fa8890"),
}


def pousse(o, k, angle, taille, port, tons, courbure):
    """Le pli de la nervure varie avec l'inclinaison de la feuille."""
    d = radial(angle) * taille
    w = Y.cross(d) * (0.32 + 0.13 * cos(angle))
    haut = Y * (taille * port)
    c = k + d * 0.521 + haut * 0.63 + Y * courbure
    limbe(
        o,
        (k, c + w, k + d + haut, c - w),
        tons[0],
        coeur=c + Y * 0.027,
        tons=(tons[0], tons[0], tons[1], tons[1]),
        souffle=3.0,
    )


def grappe(o, t, n, a, r):
    bas, fin, chair, eclat = SERRES[n]
    if n == 12:
        for j in range(6):
            e = t + radial(j * 2.37 + a) * (0.073 if j else 0.02) + Y * (0.024 * j - 0.033)
            o.fut(t, e, 0.009, 0.006, bas, TRONC, 4)
            o.boule(
                e,
                (0.059, 0.071, 0.059),
                melange(chair if j < 3 else eclat, r.uniform(0.82, 1.16)),
                GRAVURE,
                7,
                4,
            )
        return
    # Une coupe d'anémones claires ou un bouton carmin à deux rangs.
    for j in range(5 if n == 4 else 9):
        tour = j * tau / 5 + a + 0.48 * (j // 5)
        d = radial(tour) * (0.068 if j > 4 else r.uniform(0.098, 0.149))
        w = Y.cross(d)
        m = t + d * 0.626 + Y * (0.063 if n == 4 else 0.092)
        haut = 0.153 if j > 4 else r.uniform(0.085, 0.142)
        limbe(
            o,
            (t, m + w * 0.531, t + d + Y * haut, m - w * 0.531),
            chair,
            GRAVURE,
            coeur=m - Y * 0.022,
            tons=(bas, chair, eclat, eclat),
            souffle=0.0,
        )
    o.boule(t + Y * 0.041, (0.045, 0.066, 0.045), "f3ab43" if n == 4 else "a53334", ÉMAIL, n=7)


def serre(o, p, u, v, n, teinte, metal):
    tons = SERRES[n]
    pot = {4: "445c5b", 12: "7d4828", 15: "462b42"}[n]
    o.fut(p - Y * 0.015, p + Y * 0.416, 0.361, 0.553, pot, ÉMAIL, 16, nuance=0.093)
    o.fut(p + Y * 0.411, p + Y * 0.441, 0.542, 0.518, "3b2923", GRÈS, 16)
    for h, rayon, ep in ((0.067, 0.392, 0.027), (0.354, 0.526, 0.019), (0.422, 0.547, 0.038)):
        anneau(o, p + Y * h, X, Z, rayon, ep, metal, LAITON, 16)
    r = Random(81 + n)
    for i in range(12):
        a = i * tau / 12
        q = p + radial(a) * 0.379 + Y * 0.054
        o.courbe(
            [q, q + Y * 0.097 + radial(a - 0.126) * 0.072, p + Y * 0.353 + radial(a) * 0.528],
            (0.023, 0.014, 0.019),
            metal,
            LAITON,
            5,
        )
    for i in range(14):
        a = i * 2.399
        d = radial(a)
        q = p + d * (0.229 + 0.145 * sin(a * 2.14)) + Y * 0.411
        t = p + Y * (1.591 - 0.171 * (i % 5) + r.uniform(-0.109, 0.106)) + d * (0.233 + 0.069 * (i % 5))
        c = q.lerp(t, 0.461) + radial(a + 1.912) * 0.202
        f = c.lerp(t, 0.667) - radial(a + 1.331) * 0.139
        o.courbe([q, c, f, t], (0.037, 0.026, 0.018, 0.009), "543631", TRONC, 6)
        for j in range(7):
            k = q.lerp(c, j * 0.31 + 0.33) if j < 3 else c.lerp(f, (j - 3) * 0.327) if j < 6 else f.lerp(t, 0.37)
            azimut = a + j * 2.399
            pousse(
                o, k, azimut, r.uniform(0.176, 0.294), r.uniform(-0.466, 0.903), tons, r.uniform(0.009, 0.067)
            )
            if n == 15 and j % 3 == 2:
                o.fut(k, k - radial(azimut) * 0.092 + Y * 0.13, 0.032, 0.003, "e18871", LAITON, 6)
        grappe(o, t, n, a, r)
    for i in range(5):
        a = i * tau / 5 + n
        k = p + radial(a) * 0.369 + Y * 0.427
        debut = k + Y * 0.112 + radial(a) * 0.204
        fin = p + Y * r.uniform(0.008, 0.228) + radial(a + 0.202) * 0.63
        o.courbe([k, debut, fin], (0.026, 0.016, 0.008), tons[0], TRONC, 5)
        for j in range(7):
            pousse(o, debut.lerp(fin, j * 0.152), a + (-1) ** j * 1.099, 0.164 - j * 0.008, -0.622, tons, 0.038)
    for i in (-1, 1):
        a = p + Y * 0.789
        points = [
            a + u * 0.71 * cos(j * pi / 16) + Y * (0.962 * sin(j * pi / 16)) + v * 0.161 * i for j in range(17)
        ]
        pied = u * 0.683 + v * (0.133 * i)
        o.courbe(
            [p - Y * 0.137 + pied, *points, p - Y * 0.137 - pied + v * 0.266 * i], 0.028, metal, LAITON, n=6
        )
        for j in (0, 4, 8, 12, 16):
            q = points[j]
            if i == 1:
                o.fut(q, q - v * 0.322, 0.019, 0.019, metal, LAITON, 6)
            o.boule(q, (0.047, 0.047, 0.047), metal, LAITON, 7, 4)


# Étoffes du grand et du petit côté. Le numéro choisit la silhouette,
# chaque nuance est décidée pour la lumière de la salle correspondante.
DOSSIERS = (
    (0, "256984", "ac6538"),
    (1, "913b2c", "63344d"),
    (2, "326141", "8b7333"),
    (3, "54477a", "305174"),
    (1, "254f58", "623449"),
    (0, "704749", "24455b"),
    (3, "6c3863", "492d5a"),
    (2, "21757c", "2f3c59"),
    (1, "7d2a37", "374f79"),
    (0, "6c4431", "3e593f"),
    (2, "7a462d", "64702b"),
    (1, "423164", "343557"),
    (3, "3e5384", "e3d6ae"),
    (2, "712940", "4c2b54"),
    (0, "274f70", "637f8d"),
    (1, "7d4627", "804540"),
    (3, "963a32", "532d4a"),
    (2, "313157", "623957"),
)


def siege_du_repos(g, t, q, i):
    from banquettes import siege

    v = (t - q).normalized()
    u = Y.cross(v)
    depart = len(g.decor.sommets)
    forme, principal, second = DOSSIERS[g.p.n - 2]
    siege(
        g.decor,
        q,
        u,
        v,
        principal if i < 2 else second,
        g.metal,
        (forme if i < 2 else forme + (1 if g.p.n % 2 else 2)) % 4,
    )
    for x, z, h in g.decor.sommets[depart:]:
        r = 1.22 - 0.31 * ((h + 0.15) / 1.11)
        if h > 0.96 or (x - q.x) ** 2 + (z + q.z) ** 2 > (r * cos(pi / 7)) ** 2:
            raise ValueError(f"{g.p.id} · gabarit du banc à reprendre ({x - q.x:.3f}, {z + q.z:.3f}, {h:.3f})")


def console_du_repos(g, t, q):
    o, n = g.decor, g.p.n
    v = (t - q).normalized()
    u = Y.cross(v)
    metal = g.metal
    base = len(o.sommets)
    p = q + Y * 0.376
    a = 7 if n in (4, 8, 11, 15, 16) else 12
    o.fut(q - Y * 0.071, q + Y * 0.121, 0.971, 0.906, "33354e", GRÈS, n=a)
    o.fut(q + Y * 0.112, p, 0.851, 0.719, g.ton, GRÈS, n=a)
    # Même départ angulaire que le tronc de cône. Sur un heptagone un
    # quart de tour suffit à décoller la moulure de toutes ses arêtes.
    for y, r, ep in ((0.102, 0.924, 0.036), (0.337, 0.752, 0.027)):
        anneau(o, q + Y * y, Z, X, r, ep, metal, LAITON, n=a)
    for i in range(a):
        angle = pi / 2 - tau * (i + 0.5) / a
        d = radial(angle)
        normal = (d + Y * 0.5 * cos(pi / a)).normalized()
        lat = Y.cross(d)
        haut = normal.cross(lat)
        # Clous en cabochon, filets obliques ou mandorles selon la salle.
        centre = q + d * (0.795 * cos(pi / a)) + Y * 0.232
        large = 0.276 if a == 7 else 0.145
        if n in (3, 6, 9, 10, 14, 18):
            o.fut(centre - normal * 0.02, centre + normal * 0.017, 0.072, 0.056, metal, LAITON, 8)
            o.fut(centre + normal * 0.011, centre + normal * 0.035, 0.043, 0.026, g.col, ÉMAIL, 8)
            for s in (-1, 1):
                k = centre + lat * s * large * 0.717
                o.poutre(k - haut * 0.104, k + haut * 0.103, 0.016, metal, LAITON)
        else:
            bas = centre - haut * 0.106
            sommet = centre + haut * 0.102
            c = centre + normal * 0.021
            for s in (-1, 1):
                k = centre + lat * s * large
                o.poutre(bas, k, 0.013, metal, LAITON)
                o.poutre(k, sommet, 0.013, metal, LAITON)
                face = [k, bas, c] if s < 0 else [bas, k, c]
                o.face(face, g.ton, ÉMAIL)
                o.face([k, sommet, c] if s > 0 else [sommet, k, c], melange(g.col, 0.583), ÉMAIL)
    if n in (11, 14, 17):
        construire = lutrin
    elif n in (2, 9):
        construire = hydraulique
    elif n in (6, 7, 13, 19):
        construire = engrenages
    elif n in (4, 12, 15):
        construire = serre
    else:
        construire = verrerie
    construire(o, p, u, v, n, g.col, metal)
    # Repère horizontal Blender X, -Z, verticale Z. Les entrées et chemins
    # n'ont aucune forme de collision supplémentaire à contourner.
    for x, z, h in o.sommets[base:]:
        r = 1.09 - (h + 0.13) * (0.209 / 2.47)
        if h > 2.34 or (x - q.x) ** 2 + (z + q.z) ** 2 > (r * cos(pi / 8)) ** 2:
            raise ValueError(f"{g.p.id} · gabarit du meuble à reprendre ({x - q.x:.3f}, {z + q.z:.3f}, {h:.3f})")
