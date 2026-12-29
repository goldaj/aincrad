"""Prés de l'ouest. Profils effilés à déport variable et pointes de travertin."""

from math import cos, sin, tau, pi, hypot
from random import Random

from maillage import V, Y, LIMBE, GRÈS, FER, CUIVRE, LAITON, melange, PLEIN

# Hauteur sous la lèvre, rayon local, fraction du déport, en repartant de la pointe.
BORDS = (
    (1.0, 0.002, 1.0),
    (0.902, 0.026, 0.967),
    (0.734, 0.067, 0.864),
    (0.559, 0.121, 0.661),
    (0.418, 0.189, 0.443),
    (0.301, 0.286, 0.213),
    (0.217, 0.411, 0.077),
    (0.151, 0.553, 0.027),
    (0.109, 0.741, 0.004),
    (0.068, 0.918, 0.0),
    (0.047, 0.984, 0.0),
    (0.027, 1.0, 0.0),
)


def ossature(o, sol, d, fin):
    """La nervure et les faces utilisent les mêmes anneaux aux deux distances."""
    w, t, h, b = (d[key] for key in ("w", "d", "h", "b"))
    n = 96 if fin else 48

    def point(j, a, saillie=0.0):
        y, r, k = BORDS[j]
        e = (0.74 + 0.26 * cos(a * 3.0 + b)) * (1.0 - r) * r
        return V(
            (
                b * k + w * r * cos(a),
                -h * y - 0.063 * h * e * sin(a * 5.0 + w * 0.8) - saillie,
                -b * k * 0.26 + t * r * sin(a),
            )
        )

    def normale(j, a):
        montant = point(min(len(BORDS) - 1, j + 1), a) - point(max(0, j - 1), a)
        tangente = point(j, a + 0.012) - point(j, a - 0.012)
        return montant.cross(tangente).normalized()

    ton = ("31504d", "393537", "365763", "433a38", "302d32")[d["pres"] - 3]
    bas, avant = [], []
    for j in range(len(BORDS)):
        rang = [point(j, tau * i / n) for i in range(n)]
        norm = [normale(j, tau * i / n) for i in range(n)]
        if j == 0:
            o.face(rang, "b78c5d", LAITON)
        else:
            for i in range(n):
                e = 0.59 + 0.53 * (j / len(BORDS)) + 0.126 * cos(17.0 * (i // (4 if fin else 2)))
                o.face(
                    [bas[i - 1], rang[i - 1], rang[i], bas[i]],
                    melange(ton, e),
                    FER,
                    normales=[avant[i - 1], norm[i - 1], norm[i], avant[i]],
                )
        bas, avant = rang, norm
    # Déport de la pointe continu, sans support fictif jusqu'au sol.
    for i in range(12):
        points = [point(j, tau * i / 12, 0.042) for j in range(1, len(BORDS) - 1)]
        o.courbe(
            points,
            [0.037, 0.048, 0.061, 0.079, 0.084, 0.093, 0.122, 0.127, 0.148, 0.111],
            "cda569" if i % 3 == 0 else "88a18c",
            LAITON if i % 3 == 0 else CUIVRE,
            n=6 if fin else 4,
            lisser=True,
        )
    for j, ep, c in [(4, 0.087, "7c6a4e"), (9, 0.146, "a9804a"), (10, 0.087, "f8d995")]:
        ligne = [point(j, tau * i / n, 0.041) for i in range(n + 1)]
        o.courbe(ligne, ep, c, LAITON, 6 if fin else 4, cap=False, lisser=True)
    # Une assise irrégulière sur le bord empêche de passer de la terrasse au vide.
    # Les joints traversent les deux niveaux, la rugosité s'ajoute en gros plan.
    n = 96

    def bord(i):
        a = tau * i / n
        axe = V((w * cos(a), 0, t * sin(a)))
        r = 0.343 + 0.093 * sin(7.0 * a + w) + 0.078 * cos(17.0 * a)
        cote = 0.235 + 0.068 * cos(9.0 * a + w) + 0.044 * sin(21.0 * a)
        if d["pres"] == 3:
            cote = 0.029 + 0.016 * sin(9.0 * a + w) + 0.013 * sin(21.0 * a)
            r *= 0.364
        return [
            axe - Y * (h * 0.027),
            axe + Y * (0.008 if d["pres"] == 3 else 0.092),
            axe * (1 - r / t * 0.5) + Y * cote,
            axe * (1 - r / t * 1.63) + Y * (cote - 0.069),
            axe * (1 - r / t * 2.08) - Y * 0.051,
        ]

    cercles = [bord(i) for i in range(n)]
    for i in range(n):
        p, q = cercles[i - 1], cercles[i]
        for j, c in enumerate(("9c7951", "cbb279", "c8bd5d", "adaf4f")):
            o.face(
                [p[j], p[j + 1], q[j + 1], q[j]],
                melange(
                    ("877450", "92723b", "899332", "677638")[j] if d["pres"] == 3 else c,
                    0.946 + 0.147 * cos(i * 68.19),
                ),
                GRÈS,
            )
        if fin:
            if d["pres"] != 3:
                o.poutre(p[1], q[1], 0.103, "f3d996", LAITON)
            for k in range(2):
                v = (p[3] + q[3]) * 0.49
                e = 0.169 + 0.053 * cos(i + k)
                if i % 3 == k and d["pres"] != 3:
                    o.boule(v + Y * 0.007, (e * 1.69, e, e * 1.24), "8d9a51", GRÈS, 6, 3)
        if not fin:
            sol.face([V(), q[0] * V((1.0, 0.0, 1.0)), p[0] * V((1.0, 0.0, 1.0))], "edece4", PLEIN)


def aiguille(o, x, z, r, h, indice, fin):
    """Bancs de calcaire interrompus par une veine ocre et de petites cavités."""
    n = 27 if fin else 10
    cols = (
        "be8d6a",
        "ded1bc",
        "e3d3b1",
        "f4e3bf",
        "e4c69f",
        "e4cfad",
        "dfc7a2",
        "f6e5c2",
        "c88b69",
        "dfac79",
        "f6d79d",
        "ffe9bf",
        "decaa8",
        "f1e4c4",
        "fee7bf",
    )
    profil = [
        (-0.103, 1.12),
        (0.018, 1.0),
        (0.116, 0.91),
        (0.142, 1.0),
        (0.194, 0.867),
        (0.236, 0.686),
        (0.263, 0.751),
        (0.297, 0.809),
        (0.337, 0.671),
        (0.49, 0.605),
        (0.545, 0.641),
        (0.613, 0.456),
        (0.782, 0.329),
        (0.89, 0.289),
        (0.995, 0.185),
    ]
    if not fin:
        profil = [profil[i] for i in (0, 3, 5, 8, 12, 14)]
    p = []
    for j, (f, b) in enumerate(profil):
        ligne = []
        for i in range(n):
            a = tau * i / n
            t = indice * 0.432
            rc = (
                b
                * r
                * (
                    1.0
                    + 0.133 * sin(a * 3 + t + f * 8.104)
                    + 0.163 * sin(a * 7 + j * 1.103)
                    + 0.161 * cos(indice + f * 29.0)
                    + 0.036 * sin(a * 13 + t - j * 2.7)
                )
            )
            y = h * (f + min(0.019, b * 0.053) * sin(a * 2 + indice + f * 3.1) + 0.003 * cos(a * 4 + t))
            ligne.append(
                V(
                    (
                        x + rc * cos(a) + r * 0.33 * f * f * cos(indice),
                        y,
                        z + rc * sin(a) + r * 0.338 * f * f * sin(t),
                    )
                )
            )
        if j:
            for i in range(n):
                ton = cols[j] if fin else "ecd6aa"
                if fin and cos(2 * pi * i / n) < -0.31:
                    ton = melange(ton, 1.26)
                if fin and j in (3, 5, 6, 8) and sin(2.0 * pi * i / n * 3 + indice + 0.3 * j) > 0.71:
                    ton = "b28368"
                o.face(
                    [p[i - 1], ligne[i - 1], ligne[i], p[i]],
                    melange(ton, 0.937 + 0.266 * cos(i * 64.12 + j)),
                    GRÈS,
                )
        if fin and j in (3, 5, 6, 8, 10, 11, 12, 13):
            # Croûtes de travertin en surplomb. Elles s'interrompent sous
            # la mousse et rompent le contour régulier des petites cheminées.
            centre = V((x + r * 0.33 * f * f * cos(indice), h * f, z + r * 0.338 * f * f * sin(t)))
            ep = 0.0054 + 0.041 * r * (1.0 - f)
            croute = []
            for k, pt in enumerate(ligne):
                a = tau * k / n
                bossage = 0.132 + 0.193 * sin(a * 3 + indice + 0.3 * j) + 0.097 * sin(13 * a + 0.77 * j)
                croute.append(
                    pt
                    + (pt - centre) * max(0.029, bossage)
                    + Y * (ep * (0.137 + 0.298 * sin(a * 5.0 + 0.86 * j)))
                )
            for k in range(n):
                if sin(k * 0.51 + indice + 0.53 * j) < -0.469:
                    continue
                couleur = ("bd886a", "eccea0", "fff0ce", "b7815e", "ebbb79")[(indice + j + k // 7) % 5]
                a, b0 = ligne[k - 1], ligne[k]
                u, v = croute[k - 1], croute[k]
                o.face([a - Y * ep, u - Y * ep * 0.668, v - Y * ep * 0.633, b0 - Y * ep], "904635", GRÈS)
                o.face([u - Y * ep * 0.668, u, v, v - Y * ep * 0.633], couleur, GRÈS)
                o.face([u, a + Y * ep * 0.31, b0 + Y * ep * 0.31, v], melange(couleur, 1.14), GRÈS)
        p = ligne
    o.face(p[::-1], "f7e7c7", GRÈS)
    if fin:
        rng = Random(31147 + indice)
        for _ in range(29):
            a = rng.uniform(-pi, pi)
            centre = V((x, 0, z)) + V((cos(a), 0, sin(a))) * r * rng.uniform(0.916, 2.344)
            k = r * rng.uniform(0.094, 0.438)
            o.boule(
                centre, (k, k * 0.88, k * 1.3), rng.choice(("d5c38e", "bda276", "877459", "ad9f79")), GRÈS, 6, 3
            )


def sillon(x):
    p = x + 19.8
    return -10.54 + 0.211 * p + 0.225 * sin((p + 0.21) * 2.955)


def prairie(o, sol, nom, d, fin):
    ossature(o, sol, d, fin)
    for i, corne in enumerate(d.get("cornes", [])):
        aiguille(o, *corne, i, fin)
    # Petits éclats de terre et dalles ébréchées du sentier de la corniche.
    if nom == "Corniche" and fin:
        chaumes(o)
        touches_prairie(o)
        r = Random(592)
        for _ in range(438):
            x = r.uniform(-22.8, 14.0)
            if _ < 234:
                x = r.uniform(-22.16, -17.545)
            z = sillon(x) + r.gauss(0, 0.202)
            if (x / 25.3) ** 2 + (z / 23.4) ** 2 > 0.992:
                continue
            e = r.uniform(0.012, 0.063) if _ < 234 else r.uniform(0.027, 0.121)
            o.boule(
                (x, -e * 0.098, z),
                (e, e * 0.27, e * r.uniform(0.411, 1.1)),
                r.choice(("cfab7b", "ac825c", "e5c999", "826445")),
                GRÈS,
                6,
                3,
            )


def astre(o, d):
    """Le soleil et le croissant ont un volume, y compris au survol."""
    x, y, z, r, a, croissant = d["astre"]
    p = V((x, y, z))
    u = V((sin(a), 0, -cos(a)))
    if croissant:
        ligne = []
        ep = []
        for i in range(41):
            t = i / 40
            b = 0.845 + (tau - 1.69) * t
            ligne.append(p + r * (u * cos(b) + Y * sin(b)))
            ep.append(r * (0.016 + 0.217 * sin(pi * t) ** 0.768))
        o.courbe(ligne, ep, "fffbe9", PLEIN, n=12, lisser=True)
        o.boule(p + u * 0.425 * r, (r * 0.408,) * 3, "ffda8b", PLEIN, n=24, etages=12, nuance=0.0)
    else:
        o.boule(p, (r,) * 3, "fff8db", PLEIN, n=32, etages=17, nuance=0.0)


def chaumes(o):
    """Mèches à revers éclairé sur la corniche, avec plus de densité au rebord."""
    r = Random(471)
    for i in range(11180):
        if i < 7350:
            x, z = r.uniform(-23.19, -16.73), r.uniform(-16.88, -8.483)
            if i < 3350:
                x, z = r.uniform(-22.5, -18.132), r.uniform(-13.91, -9.558)
            rho = ((x / 25.3) ** 2 + (z / 23.4) ** 2) ** 0.5
            if rho > 0.992:
                continue
        else:
            a = r.uniform(3.455, 3.989)
            rho = r.uniform(0.947, 0.995)
            x, z = cos(a) * 25.3 * rho, sin(a) * 23.4 * rho
        rebord = max(0.0, min(1.0, (rho - 0.969) / 0.021))
        sentier = z - sillon(x)
        passage = min(1.0, abs(sentier) * 2.26 + rebord)
        if passage < 0.294 and r.random() < 0.924:
            continue
        hauteur = (
            r.uniform(0.036, 0.167)
            * min(1.09, 0.071 + passage * 0.932 + rebord * 0.21)
            * (1.0 - 0.39 * max(0.0, cos(4.09 * x + 1.26 * z)))
        )
        k = (0.802 + 0.221 * sin(x * 2.7 + z * 0.55)) * (0.63 + 0.78 * max(0.0, min(1.0, (z - x - 4.1) / 7.46)))
        hauteur *= 1.0 - 0.127 * rebord + 0.201 * sin(2.12 * x + 0.762 * z) + 0.136 * cos(5.32 * x + 3.222 * z)
        pied = V((x, -0.021 + 0.022 * rebord, z))
        for _ in range(r.randint(3, 5)):
            a = r.uniform(-pi, pi)
            dir = V((sin(a), 0, cos(a)))
            l = dir.cross(Y) * r.uniform(0.00431, 0.0114)
            p = pied + dir * r.uniform(0.003, 0.058)
            h = hauteur * r.uniform(0.451, 1.257)
            bout = dir * h * r.uniform(0.121, 0.772) + V((0.021, 0.008, -0.011))
            q = p + Y * h + bout
            t = p + Y * h * 0.68 + 0.36 * bout
            ton = melange(r.choice(("c5cb40", "bbc244", "9fb32c", "a6ae27", "dabb3d", "f7d954")), k)
            # Normale inclinée vers le ciel, avec un reflet suivant le pli du chaume.
            n0 = (Y * 0.81 - dir * 0.46).normalized()
            n1 = (Y - dir * 0.27).normalized()
            o.face(
                [p - l, p + l, t + 0.6 * l, t - 0.6 * l],
                mat=LIMBE,
                uv=[(0, 0), (1, 0), (1, 0.57), (0, 0.57)],
                vent=15.0,
                tons=["849336", "8ca136", ton, ton],
                normales=[n0, n0, n1, n1],
            )
            o.face(
                [t - 0.6 * l, t + 0.6 * l, q],
                mat=LIMBE,
                uv=[(0, 0.57), (1, 0.57), (0.5, 1.0)],
                vent=15.0,
                tons=[ton, ton, melange(ton, 1.413)],
                normales=[n1, n1, Y],
            )


def touches_prairie(o):
    """Fleurettes à cinq pétales et éclats de tuf posés à plat dans le sentier."""
    r = Random(12965)
    for i in range(151):
        x = r.uniform(-22.09, -18.844)
        z = sillon(x) + r.gauss(0.035, 0.191)
        if hypot(x / 25.3, z / 23.4) > 0.987:
            continue
        d = r.uniform(0.013, 0.113)
        if i % 4 == 0:
            d *= 0.411
        a = r.uniform(-1.73, 1.6)
        u = V((sin(a), 0, cos(a)))
        v = u.cross(Y)
        p = V((x, r.uniform(0.004, 0.012), z))
        ton = r.choice(("f0ca96", "efdca6", "af7959", "b88664", "cdb081", "b5865e", "ae775a", "8d523d"))
        for j in range(7):

            def bord(k):
                t = k * tau / 7
                return p + (0.556 * u * sin(t) + v * cos(t)) * d * (0.843 + 0.118 * cos(73 * i + 3 * k))

            q, s = bord(j), bord(j + 1)
            o.face([p + Y * 0.006, q, s], melange(ton, 1.0 + 0.12 * sin(2 * i + 6 * j)), GRÈS)
            o.face([q - Y * 0.026, s - Y * 0.026, s, q], melange(ton, 0.62), GRÈS)
    for cx, cz, n in [
        (-21.31, -10.318, 28),
        (-20.41, -10.03, 17),
        (-18.934, -12.474, 21),
        (-18.46, -13.3, 25),
        (-21.73, -9.327, 21),
        (-20.27, -12.057, 18),
        (-19.36, -11.826, 11),
        (-20.77, -9.63, 9),
    ]:
        for i in range(n):
            x, z = r.gauss(cx, 0.31), r.gauss(cz, 0.197)
            if hypot(x / 25.3, z / 23.4) > 0.989:
                continue
            p = V((x, 0, z))
            h = r.uniform(0.076, 0.199)
            a = r.uniform(0.0, tau)
            s = p + V((sin(a) * 0.042, h, cos(a) * 0.042))
            o.fut(p, s, 0.0022, 0.0014, "7b8d23", LIMBE, 3, cap=False)
            d = r.uniform(0.009, 0.0216)
            ton = r.choice(("f7d184", "e5bd9b", "ffe3ae", "f7e9ae", "d39daa", "d58874"))
            for k in range(5):
                t = a + k * tau / 5
                q = V((cos(t), 0.163 + 0.2 * cos(5.0 * a + 1.6 * k), sin(t))) * d
                v = Y.cross(q) * 0.413
                o.face([s, s + q * 0.65 - v, s + q, s + q * 0.66 + v], ton, LIMBE)
            o.boule(s + Y * 0.002, (d * 0.274, d * 0.24, d * 0.274), "ffac31", GRÈS, 5, 3)
