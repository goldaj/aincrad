"""Les deux chemins de Marome. Ouvrages et couleurs propres à la promenade."""

from math import cos, sin, tau
from random import Random

from ensembles_blender import anneau
from maillage import X, Y, Z, BOIS, GRÈS, ROC, ÉMAIL, LAITON, melange, rotation


def _médaillon(o, p, u, n, ton, taille):
    """Petit soleil ajouré à facettes. Le centre porte les deux voies d'Urbus."""
    t = taille
    o.fut(p - n * t * 0.086, p + n * t * 0.034, t, t * 0.953, "ad854c", LAITON, 24)
    o.fut(p + n * t * 0.032, p + n * t * 0.094, t * 0.903, t * 0.831, ton, ÉMAIL, 24)
    anneau(o, p + n * t * 0.096, u, Y, t * 0.766, t * 0.031, "edc468", LAITON, 30)
    for i in range(12):
        a = tau * i / 12
        v = u * cos(a) + Y * sin(a)
        w = u * sin(a) - Y * cos(a)
        m = p + n * t * 0.102
        q = m + v * t * 0.582
        r = m + v * t * (0.743 if i % 3 == 0 else 0.701)
        o.face([q + w * t * 0.073, r, q - w * t * 0.073], "eac686", LAITON)
    h = p + n * t * 0.123
    for s in [-1, 1]:
        o.fut(
            h - Y * t * 0.316,
            h + u * t * 0.341 * s + Y * t * 0.361,
            0.034 * t,
            0.064 * t,
            "f4c161",
            LAITON,
            7,
        )
    o.boule(
        h - Y * t * 0.332, (0.116 * t, 0.116 * t, 0.105 * t), "ceefe6", ÉMAIL, 10, 5
    )


def _murets(g, o, r, p, u, n, segments):
    """Le profil reste franchissable par les côtés. Les assises suivent la courbe."""
    for s in (-1, 1):
        precedent = None
        for j in range(segments):
            v = (
                p
                - n * (1.09 + j * 0.976)
                + u * (0.65 + j * 0.312 + 0.137 * sin(j * 0.634)) * s
            )
            sol = g.sol(v.x, v.z)
            if precedent is None:
                precedent = sol
                continue
            if g.carte.mesure(sol.x, sol.z, g.carte.v) < 3.54:
                precedent = sol
                continue
            h = (sol - precedent).length
            axe = (sol - precedent).normalized()
            l = axe.cross(Y).normalized()
            milieu = (sol + precedent) * 0.5
            nb = 4 if j < 5 else 3 if j < 10 else 1 + j % 2
            c = milieu - Y * 0.32
            haut = milieu + Y * (0.203 * nb - 0.084)
            g.appuis.poutre(c, haut, 0.51, "ffffff", largeur=0.56)
            # Une seconde forme assure le contact le long des arases.
            g.appuis.poutre(
                precedent + Y * (nb * 0.102 - 0.106),
                sol + Y * (nb * 0.102 - 0.106),
                0.203 * nb + 0.051,
                "ffffff",
                largeur=0.553,
            )
            for k in range(nb + 1):
                m = milieu + Y * (k * 0.203 - 0.187)
                division = (
                    [0.0, 1.0] if (j + k) % 3 else [0.0, r.uniform(0.33, 0.56), 1.0]
                )
                for a, b in zip(division, division[1:]):
                    q = m + axe * ((a + b - 1) * 0.5 * h) + l * r.uniform(-0.041, 0.041)
                    longueur = h * (b - a)
                    o.bloc(
                        q,
                        (longueur - 0.018, 0.191, 0.61 + r.uniform(-0.019, 0.051)),
                        melange(
                            r.choice(["a18e64", "c3a97b", "898366", "bc9059"]),
                            r.uniform(0.857, 1.123),
                        ),
                        GRÈS,
                        (axe, l.cross(axe), l),
                    )
                if k == nb and j % 2 == 1:
                    o.boule(
                        m + Y * 0.093, (0.321, 0.068, 0.236), "7a893b", ROC, 9, 3, 0.237
                    )
            precedent = sol


def _jonction(g):
    r = Random(321938)
    o = g.lot("PierreDeuxPortes", "Marome")
    p = g.sol(1086.32, 937.51)
    u, _, n = rotation(-0.621)
    _murets(g, o, r, p, u, n, 17)
    for j in range(3):
        q = p + Y * (j * 0.233 - 0.102)
        o.bloc(
            q,
            (3.83 - 0.417 * j, 0.236, 1.492 - j * 0.176),
            ["6f624e", "b49465", "b3996b"][j],
            GRÈS,
            (u, Y, n),
        )
        g.corps(q, (3.82 - 0.417 * j, 0.236, 1.491 - j * 0.176), -0.621)
    for s in [-1, 1]:
        base = p + u * 0.921 * s + Y * 0.482
        ton = "21667b" if s == 1 else "964a2d"
        for k in range(6):
            o.fut(
                base + Y * (k * 0.306),
                base + Y * (k * 0.306 + 0.301),
                0.446 - k * 0.015,
                0.437 - k * 0.015,
                melange("c4905b", r.uniform(0.812, 1.179)),
                GRÈS,
                9,
            )
        o.fut(base + Y * 1.795, base + Y * 1.975, 0.39, 0.538, "94754c", ROC, 9)
        o.fut(base + Y * 1.969, base + Y * 2.166, 0.537, 0.514, ton, ÉMAIL, 9)
        for k in [0.0, 0.154, 0.302, 1.501, 1.799, 1.971, 2.142]:
            anneau(
                o,
                base + Y * k,
                u,
                n,
                0.518 if k > 1.91 else (0.418 if k < 1.5 else 0.371),
                0.038,
                "dca752",
                LAITON,
                18,
            )
        o.fut(base + Y * 2.16, base + Y * 2.277, 0.551, 0.421, "daaa66", GRÈS, 9)
        o.boule(base + Y * 2.343, (0.237, 0.327, 0.237), ton, ÉMAIL, 9, 6)
        g.appuis.fut(base, base + Y * 2.64, 0.452, 0.399, "ffffff", n=9)
        for v in [n, -n, u * s]:
            _médaillon(o, base + Y * 1.019 + v * 0.407, Y.cross(v), v, ton, 0.341)
    # Le linteau reste sur le terre-plein, jamais en travers du chemin.
    o.bloc(p + Y * 1.374, (1.243, 1.823, 0.441), "867054", GRÈS, (u, Y, n))
    g.corps(p + Y * 1.374, (1.223, 1.823, 0.441), -0.621)
    for cote in [-1, 1]:
        a = p + Y * 0.801 + n * cote * 0.238
        o.fut(a, a + Y * 0.465, 0.043, 0.053, "db9744", LAITON, 8)
        for s in [-1, 1]:
            o.fut(
                a + Y * 0.461,
                a + u * 0.415 * s + Y * 0.988,
                0.049,
                0.043,
                "db9744",
                LAITON,
                8,
            )
            o.boule(
                a + u * 0.414 * s + Y * 0.989,
                (0.104, 0.104, 0.104),
                "e9af4c",
                LAITON,
                7,
                5,
            )
    q = p + Y * 2.378
    o.bloc(q, (1.563, 0.405, 0.462), "6e4132", BOIS, (u, Y, n))
    g.corps(q, (1.53, 0.39, 0.444), -0.621)
    for face in [-1, 1]:
        _médaillon(o, q + n * 0.248 * face, u * face, n * face, "327f80", 0.444)
    for i in range(347):
        b = r.uniform(-18.0, 2.8)
        m = p + n * b + u * r.uniform(-3.0, 3.0) * (1 + max(0.0, -b) * 0.131)
        if g.carte.mesure(m.x, m.z, g.carte.v) < 3.07:
            continue
        g.poser(
            r.choice(
                ["GresEclats0", "HerbesLupin1", "HerbesLupin0", "Herbes5", "Chaume0"]
            ),
            g.sol(m.x, m.z, -0.027),
            r.random() * tau,
            r.uniform(0.465, 1.05),
        )

    # Dégager l'emmarchement, les cabochons et les pierres du couronnement
    # sans changer les tirages de la prairie ou la position des arbres.
    def libre(pose):
        dx, dz = pose[0] - p.x, pose[2] - p.z
        a, b = abs(dx * u.x + dz * u.z), dx * n.x + dz * n.z
        if -1.64 < b < 2.67 and a < 2.19:
            return False
        return not (-17.81 < b < -1.1 and abs(a - (0.32 - 0.319 * b)) < 0.636)

    for nom, lot in g.plan["motifs"].items():
        if nom.startswith(("Herbes", "Chaume", "GresEclats")):
            lot[:] = [pose for pose in lot if libre(pose)]


def _affleurements(g):
    r = Random(31183)
    # La lèvre du petit plateau se lit de biais, à travers les clairières.
    for i in range(25):
        x = 495.0 + i * 5.31
        z = 252.0 + 0.469 * (x - 556.0) + 3.1 * cos(i * 0.7)
        p = g.sol(x, z)
        if g.carte.mesure(x, z, g.carte.v) < 9.0:
            continue
        o = g.lot("GresBoucles" + str(i // 9), "Marome")
        u, _, n = rotation(0.426 + r.uniform(-0.234, 0.112))
        largeur = r.uniform(2.6, 4.27)
        profondeur = r.uniform(1.33, 3.257)
        cime = r.uniform(1.63, 3.428) + 1.62 * cos(i * 0.977)
        base = []
        for j in range(12):
            a = (j + r.uniform(-0.22, 0.19)) * tau / 12
            base.append(
                (u * cos(a) * largeur + n * sin(a) * profondeur)
                * r.uniform(0.802, 1.05)
            )
        avant = []
        for f, e, ton in [
            (-10.0, 1.24, "784934"),
            (-2.0, 1.051, "835439"),
            (-1.36, 1.032, "a86740"),
            (-1.23, 1.068, "d2965b"),
            (-0.9, 1.03, "a66b3c"),
            (-0.244, 0.961, "a2764d"),
            (-0.106, 0.905, "c5a669"),
            (0.0, 0.739, "81832b"),
        ]:
            rang = [
                p
                + Y * (cime + f + 0.23 * v.z - 0.043 * v.x)
                + v * e * r.uniform(0.953, 1.048)
                + n * 0.176 * f
                for v in base
            ]
            if avant:
                for j in range(12):
                    pts = [avant[j - 1], rang[j - 1], rang[j], avant[j]]
                    o.face(pts, melange(ton, r.uniform(0.81, 1.164)), ROC)
                    g.appuis.face(pts)
            avant = rang
        o.face(avant, "9b933f", ROC)
        g.appuis.face(avant)
    # Groupes ouverts de petites pierres et de panicules sur le talus.
    for j in range(903):
        x = r.uniform(474, 654)
        z = 247.0 + 0.44 * (x - 556.0) + r.uniform(-14.0, 49.0)
        if g.carte.mesure(x, z, g.carte.v) < 3.19:
            continue
        g.poser(
            r.choice(
                ["HerbesFolles", "GresEclats0", "Herbes6", "Chaume0", "HerbesLupin0"]
            ),
            g.sol(x, z, -0.038),
            r.random() * tau,
            r.uniform(0.63, 1.197),
        )


def _jalon(g):
    # La branche nord-est garde un profil minéral et des pierres basses.
    r = Random(432829)
    o = g.lot("GresBouclesFalun", "Marome")
    for x, z, h, e in [
        (932.0, 449.5, 2.4, 1.603),
        (933.7, 449.98, 1.41, 0.951),
        (932.74, 447.4, 0.849, 1.074),
        (911.3, 445.9, 0.934, 1.75),
        (909.88, 445.1, 0.48, 1.06),
    ]:
        p = g.sol(x, z)
        avant = []
        for t, rayon, ton in [
            (-0.6, 0.865, "7a5646"),
            (0.06, 1.08, "8e5840"),
            (0.39, 0.904, "af7957"),
            (0.456, 0.943, "e1ac6c"),
            (0.556, 0.839, "9d6742"),
            (0.891, 0.752, "aec2a0"),
            (1.0, 0.643, "e2c47e"),
        ]:
            rang = []
            for j in range(9):
                a = tau * j / 9 + 0.12 * t
                d = rayon * e * r.uniform(0.916, 1.041)
                rang.append(
                    p
                    + X * (cos(a) * d + 0.174 * h * t)
                    + Z * (0.73 * sin(a) * d)
                    + Y * (h * t + 0.135 * cos(a) * d)
                )
            if avant:
                for j in range(9):
                    points = [avant[j - 1], rang[j - 1], rang[j], avant[j]]
                    o.face(points, melange(ton, r.uniform(0.85, 1.074)), ROC)
                    g.appuis.face(points)
            avant = rang
        o.face(avant, "bdac6b", ROC)
        g.appuis.face(avant)
        for j in range(38):
            q = p + X * r.uniform(-2.51, 2.617) + Z * r.uniform(-2.278, 2.109)
            if g.carte.mesure(q.x, q.z, g.carte.v) < 3.4:
                continue
            g.poser(
                r.choice(["GresEclats0", "Herbes4", "HerbesFolles"]),
                g.sol(q.x, q.z, -0.022),
                r.random() * tau,
                r.uniform(0.39, 1.18),
            )


def installer(g):
    _affleurements(g)
    _jalon(g)
    _jonction(g)
