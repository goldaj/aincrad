"""Prés de l'ouest. Profils effilés à déport variable et pointes de travertin."""

from math import cos, sin, tau, pi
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

    ton = ("31504d", "485e5c", "365763")[d["pres"] - 3]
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
        r = 0.371 + 0.093 * sin(7.0 * a + w) + 0.078 * cos(17.0 * a)
        cote = 0.569 + 0.131 * cos(9.0 * a + w) + 0.062 * sin(21.0 * a)
        if d["pres"] == 3:
            cote = 0.188 + 0.046 * sin(9.0 * a + w) + 0.03 * sin(21.0 * a)
            r *= 0.364
        return [
            axe - Y * (h * 0.027),
            axe + Y * 0.092,
            axe * (1 - r / t * 0.5) + Y * cote,
            axe * (1 - r / t * 1.63) + Y * (cote - 0.069),
            axe * (1 - r / t * 2.08) - Y * 0.051,
        ]

    cercles = [bord(i) for i in range(n)]
    for i in range(n):
        p, q = cercles[i - 1], cercles[i]
        for j, c in enumerate(("9c7951", "cbb279", "c8bd5d", "adaf4f")):
            o.face([p[j], p[j + 1], q[j + 1], q[j]], melange(c, 0.946 + 0.147 * cos(i * 68.19)), GRÈS)
        if fin:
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
    n = 15 if fin else 6
    cols = (
        "a49075",
        "ded1bc",
        "e3d3b1",
        "f4e3bf",
        "d49b6a",
        "e4cfad",
        "dfc7a2",
        "f6e5c2",
        "ebdaba",
        "e9d8bd",
        "ead6b0",
        "fff2c7",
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
        (0.995, 0.112),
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
                    + 0.126 * sin(a * 3 + t + f)
                    + 0.102 * sin(a * 7 + j * 0.724)
                    + 0.086 * cos(indice + f * 16.0)
                )
            )
            y = h * (f + min(0.019, b * 0.053) * sin(a * 2 + indice + f * 3.1) + 0.003 * cos(a * 4 + t))
            ligne.append(
                V(
                    (
                        x + rc * cos(a) + r * 0.62 * f * f * cos(indice),
                        y,
                        z + rc * sin(a) + r * 0.549 * f * f * sin(t),
                    )
                )
            )
        if j:
            for i in range(n):
                ton = cols[j] if fin else "ecd6aa"
                if fin and j in (3, 5, 6, 8) and sin(2.0 * pi * i / n * 3 + indice + 0.3 * j) > 0.71:
                    ton = "bf8167"
                o.face(
                    [p[i - 1], ligne[i - 1], ligne[i], p[i]],
                    melange(ton, 0.939 + 0.187 * cos(i * 64.12 + j)),
                    GRÈS,
                )
        p = ligne
    o.face(p[::-1], "f7e7c7", GRÈS)
    if fin:
        rng = Random(31147 + indice)
        for _ in range(12):
            a = rng.uniform(-pi, pi)
            centre = V((x, 0, z)) + V((cos(a), 0, sin(a))) * r * rng.uniform(0.928, 2.139)
            k = r * rng.uniform(0.042, 0.267)
            o.boule(
                centre, (k, k * 0.88, k * 1.3), rng.choice(("d5c38e", "bda276", "877459", "ad9f79")), GRÈS, 6, 3
            )


def prairie(o, sol, nom, d, fin):
    ossature(o, sol, d, fin)
    for i, corne in enumerate(d.get("cornes", [])):
        aiguille(o, *corne, i, fin)
    # Petits éclats de terre et dalles ébréchées du sentier de la corniche.
    if nom == "Corniche" and fin:
        chaumes(o)
        r = Random(592)
        for _ in range(177):
            x = r.uniform(-22.8, 14.0)
            z = -6.5 + (x + 18) * 0.333 + 0.45 * sin((x + 18) * 0.81) + r.gauss(0, 0.554)
            e = r.uniform(0.018, 0.169)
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
    for i in range(4860):
        if i < 3550:
            x, z = r.uniform(-25.2, -14.8), r.uniform(-13.61, -1.7)
            rho = ((x / 25.3) ** 2 + (z / 23.4) ** 2) ** 0.5
            if rho > 0.992:
                continue
        else:
            a = r.uniform(3.12, 3.876)
            rho = r.uniform(0.97, 0.994)
            x, z = cos(a) * 25.3 * rho, sin(a) * 23.4 * rho
        rebord = max(0.0, min(1.0, (rho - 0.969) / 0.021))
        sentier = z + 6.5 - (x + 18) * 0.333 - 0.45 * sin((x + 18) * 0.81)
        passage = min(1.0, abs(sentier) * 1.04 + rebord)
        if passage < 0.294 and r.random() < 0.924:
            continue
        hauteur = r.uniform(0.139, 0.364) * min(1.09, 0.071 + passage * 0.932 + rebord * 0.21)
        k = 0.939 + 0.17 * sin(x * 2.7 + z * 0.55)
        pied = V((x, -0.025 + 0.097 * rebord, z))
        for _ in range(r.randint(4, 7)):
            a = r.uniform(-pi, pi)
            dir = V((sin(a), 0, cos(a)))
            l = dir.cross(Y) * r.uniform(0.0051, 0.018)
            p = pied + dir * r.uniform(0.01, 0.132)
            h = hauteur * r.uniform(0.451, 1.257)
            bout = dir * h * r.uniform(0.121, 0.772) + V((0.098, 0.035, -0.028))
            q = p + Y * h + bout
            t = p + Y * h * 0.68 + 0.36 * bout
            ton = melange(r.choice(("d3d651", "c3d662", "89b64e", "bccc36", "edd16e", "efdb83")), k)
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
