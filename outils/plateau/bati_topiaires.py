"""Jardins d'architecture. Noyaux feuillus, pousses nervurées et tiges en volume."""

from math import sin, cos, tau, pi, sqrt
from random import Random

from maillage import V, Y, Z, TRONC, PLEIN, BOIS, FER, LAITON, GRÈS, melange
from bati_formes import IVOIRE, BRONZE, OR, FER_NOIR
from bati_jardinieres import feuille
from bati_relief import chanfrein, cabochon, palmette


def couronne_verte(m, centre, rayons, teinte, graine, densite=42):
    """Houppier fermé à contre-plongée. Conserver les mêmes pousses entre les relais."""
    r = Random(graine)
    rx, ry, rz = rayons
    p = V(centre)

    def bout(a, h):
        f = sqrt(max(0, 1 - h * h))
        x, z = f * cos(a), f * sin(a)
        k = 1 + 0.088 * sin(5 * a + 4 * h) * f + 0.068 * cos(7 * a - 5 * h) * f
        t = p + V((x * rx, h * ry, z * rz)) * k
        N = V((x / rx, h / ry, z / rz)).normalized()
        return t, N, melange(teinte, (0.85 + 0.255 * h) * r.uniform(0.704, 1.173))

    n = m.echelle(12, 9, 7)
    pas = m.echelle(7, 5, 4)
    pre = []
    for i in range(pas + 1):
        rang = [bout(tau * (j + (i % 2) * 0.45) / n, cos(pi * i / pas)) for j in range(n)]
        if i:
            for j in range(n):
                e = (j + 1) % n
                q = [pre[j], pre[e], rang[e], rang[j]]
                if i == 1:
                    q = q[1:]
                if i == pas:
                    q = q[:-1]
                for b in [q[:3], [q[0], q[2], q[3]]] if len(q) == 4 else [q]:
                    m.face([t[0] for t in b], mat=PLEIN, tons=[t[2] for t in b], normales=[t[1] for t in b])
        pre = rang
    r = Random(graine + "/pousses")
    for j in range(m.echelle(densite, densite // 3, 0)):
        a = 2.39996 * j + r.uniform(-0.305, 0.305)
        h = r.uniform(-0.78, 0.999)
        bord, u, c = bout(a, h)
        k = min(rx, ry, rz) * r.uniform(0.237, 0.438)
        direction = V((cos(a), r.uniform(-0.521, 0.525) + h * 0.65, sin(a))).normalized()
        p0 = bord - u * (0.104 * k + 0.026)
        q = p0 + direction * k
        feuille(m, p0, q, (u * 0.33 + Y).normalized(), k * r.uniform(0.247, 0.398), melange(c, 1.357), m.pres)
        if m.pres:
            lat = Y.cross(direction)
            feuille(m, p0, q + (Y * 0.413 + lat * 0.465) * k, u + Y, 0.246 * k, melange(c, 1.244))


def courtine(m, x, y, z, largeur, hauteur, graine):
    """Souches sur la corniche, tresses de longueurs inégales, boutures côté lumière."""
    r = Random(graine)
    n = max(3, round(largeur / 0.66))
    for j in range(n):
        origine = V(
            (x + largeur * ((j + 0.5 + r.uniform(-0.214, 0.214)) / n - 0.5), y, z + r.uniform(0.133, 0.39))
        )
        h = hauteur * r.uniform(0.38, 0.922)
        dr = r.uniform(-0.331, 0.331)
        k = r.uniform(0.11, 0.362)
        teinte = r.choice(("7eab37", "4c7e37", "648d34", "62883e", "a1bc42", "66953b"))
        phase = r.uniform(0, tau)

        def tete(t):
            return origine + V(
                (
                    dr * t + 0.113 * sin(4 * t + phase),
                    -h * t,
                    0.145 * cos(6 * t + phase) - 0.65 * max(0.0, 1 - t * 6.0),
                )
            )

        p = m.echelle(14, 9, 5)
        m.courbe(
            [tete(i / p) for i in range(p + 1)],
            [k * (1.091 - 0.99 * i / p) for i in range(p + 1)],
            melange(teinte, 0.684),
            PLEIN,
            m.echelle(6, 5, 4),
            lisser=True,
        )
        if not m.lisible:
            continue
        rng = Random(graine + str(j))
        long = round(h * 3.312)
        for i in range(long):
            t = (i + 0.5) / long
            a = i * 2.399 + j
            d = V((cos(a), -0.56 - 0.36 * t, sin(a) * 0.717))
            taille = (1.03 - 0.651 * t) * rng.uniform(0.446, 0.988)
            c = melange(teinte, rng.uniform(0.691, 1.336))
            if not m.pres and i % 3:
                continue
            base = tete(t)
            feuille(m, base, base + taille * d, Z * 0.459 + Y, 0.32 * taille, c, m.pres)
            if m.pres:
                feuille(m, base, base + taille * (0.71 * d + 0.321 * Y + 0.336 * Z), Z + Y, 0.284 * taille, c)
        if j % 2 == 0:
            couronne_verte(m, origine, (0.73, 0.65, 0.636), teinte, graine + "tete" + str(j), 14)


def arbre_du_parvis(m):
    """Deux fourches se rejoignent dans une couronne arrondie sur le bac axial."""
    r = Random("Parvis/fer/001")
    chanfrein(m, (0, 0.516, 0), (6.12, 1.647, 3.951), "b6a384", GRÈS, 0, 0.177)
    chanfrein(m, (0, 0.135, 0), (6.377, 0.342, 4.104), "d3c09d", GRÈS, 0, 0.071)
    chanfrein(m, (0, 1.295, 0), (6.28, 0.232, 4.09), IVOIRE, GRÈS, 0, 0.066)
    m.bloc((0, 1.408, 0), (5.72, 0.079, 3.46), "48382a", PLEIN)
    if m.lisible:
        for i in range(4):
            w = 6.12 if i % 2 == 0 else 3.951
            d = (3.951 if i % 2 == 0 else 6.12) / 2
            with m.repere(a=i * pi / 2):
                m.bloc((0, 0.738, d), (w - 0.587, 0.696, 0.071), "cdb899", GRÈS)
                for k in (-1, 1):
                    m.bloc((0, 0.736 + k * 0.377, d + 0.024), (w - 0.427, 0.061, 0.092), BRONZE, LAITON)
                    m.bloc((k * (w / 2 - 0.241), 0.737, d + 0.04), (0.131, 0.858, 0.094), BRONZE, LAITON)
                if m.pres:
                    for j in range(-2, 3):
                        x = j * (w - 0.938) / 5
                        m.disque(x, 0.737, d + 0.043, 0.209, FER_NOIR, FER, 12, 0.052)
                        for k in range(5):
                            palmette(m, (x, 0.737, d + 0.069), 0.187, 0.076, 0.031, tau * k / 5, OR, LAITON)
                        cabochon(m, (x, 0.737, d + 0.096), 0.067, OR)
        for s in (-1, 1):
            for k in (-1, 1):
                m.bloc((s * 2.967, 0.795, k * 1.871), (0.348, 2.184, 0.345), "bd8952", BOIS)
                m.bloc((s * 2.967, 1.908, k * 1.871), (0.422, 0.113, 0.433), OR, LAITON)
    pied = V((-0.238, 1.366, -0.11))
    fourche = V((0.141, 4.53, 0.182))
    m.courbe(
        [
            pied,
            pied + 0.931 * Y,
            V((0.089, 3.036, 0.14)),
            fourche,
            V((-0.24, 5.201, -0.16)),
            V((-0.03, 6, 0.037)),
        ],
        [0.431, 0.274, 0.243, 0.218, 0.153, 0.092],
        "775135",
        TRONC,
        m.echelle(12, 8, 6),
        lisser=True,
    )
    for j in range(11):
        a = j * 2.39996
        u = V((cos(a), 0, sin(a)))
        rayon = r.uniform(1.377, 1.918)
        p = fourche + u * (1.752 if j < 7 else 1.192)
        p.y = r.uniform(4.72, 5.828) if j < 7 else r.uniform(7.135, 8.19)
        m.courbe(
            [fourche - 0.947 * Y, fourche + 0.689 * u - 0.239 * Y, p], [0.145, 0.123, 0.064], "825d34", TRONC, 6
        )
        c = (
            r.choice(("73a33c", "5e942f", "729e38", "87ae39"))
            if j < 7
            else r.choice(("94bc38", "a3c53c", "92b841"))
        )
        couronne_verte(m, p, (rayon, 1.147 * rayon, 0.97 * rayon), c, "bosquet" + str(j), 72)
        if m.lisible:
            m.courbe(
                [pied + Y * 0.582, pied + u * 0.631 + Y * 0.16, pied + u * 1.212 + 0.024 * Y],
                [0.122, 0.086, 0.038],
                "675034",
                TRONC,
                5,
            )
            if j < 8:
                couronne_verte(
                    m,
                    (2.21 * cos(a), 1.551, 1.155 * sin(a)),
                    (0.622, 0.397, 0.482),
                    "53722d",
                    "buis" + str(j),
                    23,
                )
