"""Passerelles des pierres mouvantes. X longitudinal, Y debout, Z transversal."""

from itertools import pairwise
from math import ceil, sin, cos, tau, sqrt
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    disque,
    anneau,
    melange,
    GRÈS,
    BOIS,
    ROC,
    LAITON,
    ÉMAIL,
    LAMPE,
    PLEIN,
)
from lexio_harin_plan import Y_PIERRE, RAYON, TEINTES, detours, escaliers

PIERRES = "harin_pierres"
GERMES = "harin_lucioles"
RAMURES = "harin_feuillage"
FEUILLES = "harin_epiphytes"
TONS = ("9baf97", "6d9293", "b2b58b", "76978a", "73998d", "98aa96", "81a299")
SOMBRE, MOUSSE, OR, OS, VERT = "304445", "406562", "b78545", "efcf7e", "307677"
BRUN, OCRE, NOIR = "683f2b", "a77041", "423332"
R = 0.594
PAS = sqrt(3.0) * R


def d(a):
    return X * cos(a) + Z * sin(a)


class Motif:
    def __init__(self, g, nom, banque=PIERRES):
        self.g, self.nom, self.banque = g, nom, banque
        self.o = g.lot(banque, nom, "Harin · " + banque[6:], modele=True)
        self.c = g.contact(banque, nom)

    def fin(self):
        self.g.ajouter(self.banque, self.o, self.c)
        return self

    def poser(self, q, a=0.0, e=1.0, loin=0):
        self.g.pose(self.banque, self.nom, q, a, e, loin)


def alveoles(g, k):
    m = Motif(g, f"Prismes{k}")
    o, r = m.o, g.r
    for i in range(-2, 3):
        for j in range(4):
            q = p((j - 1.75 + 0.5 * (i % 2)) * PAS, r.uniform(-0.011, 0.003), 1.5 * R * i)
            teinte = melange(TONS[(j + k + i + r.randrange(5)) % len(TONS)], r.uniform(0.95, 1.05))
            # Les prismes latéraux descendent dans l'eau, la chaussée masque ceux du milieu.
            profondeur = r.uniform(3.84, 4.14) if abs(i) == 2 else 0.124
            rayon = R - r.uniform(0.012, 0.024)
            o.fut(
                q - Y * profondeur,
                q - Y * 0.038,
                rayon * 0.94,
                rayon,
                melange(teinte, 0.65),
                ROC,
                6,
                False,
                0.12,
            )
            o.fut(q - Y * 0.038, q, rayon, rayon - 0.033, teinte, GRÈS, 6, False, 0.12)
            o.face([q + d(tau / 4 - jauge * tau / 6) * (rayon - 0.033) for jauge in range(6)], teinte, GRÈS)
            if (i == 0 and j == 2 and k % 3 == 0) or (abs(i) == 2 and r.random() < 0.24):
                t = q + Y * 0.006
                o.face([t - X * 0.23, t + Z * 0.087, t + X * 0.23, t - Z * 0.087], OR, LAITON)
                o.face(
                    [
                        t + Y * 0.004 - X * 0.17,
                        t + Y * 0.004 + Z * 0.061,
                        t + Y * 0.004 + X * 0.17,
                        t + Y * 0.004 - Z * 0.061,
                    ],
                    VERT,
                    ÉMAIL,
                )
    return m.fin()


def margelle(g, k):
    m = Motif(g, f"Marche{k}")
    o = m.o
    for j in range(3):
        z = (-1.0 + j) * 1.5 * R
        for i in range(4):
            q = p((i - 1.75 + 0.5 * (j % 2)) * PAS, g.r.uniform(-0.14, -0.018), z)
            r = R - g.r.uniform(0.012, 0.02)
            o.fut(q - Y * 3.93, q, r * 0.93, r, TONS[(j + k + i) % len(TONS)], ROC, 6, True, 0.15)
    return m.fin()


def joint(o, c, axe, a, b, r, couleur, mat, haut=0.044, fond=0.38):
    """Le ruban de contact est indépendant des joints visibles et des croisements."""

    def coupe(s):
        return [p(*axe.rive(s, t)) - Y * haut for t in (r, -r)]

    x, y = coupe(a)
    z, w = coupe(b)
    if c is not None:
        c.face([x, z, w, y], SOMBRE, PLEIN)
    # Répéter les UV à chaque mètre pour éviter d'étirer les dalles dans les courbes.
    o.face([x, z, w, y], couleur, mat, [(a, 0.0), (b, 0.0), (b, 2 * r), (a, 2 * r)])
    f = Y * fond
    for u, v in ((x, z), (w, y)):
        o.face([u, u - f, v - f, v], melange(couleur, 0.67), mat)
    o.face([y - f, w - f, z - f, x - f], SOMBRE, mat)


def parois(g, n, axe):
    """Culées mixtes, du plateau aux collines hors d'eau."""
    debut = RAYON - 1.0
    fin = max(s for s, q in zip(axe.s, axe.points) if q[1] == Y_PIERRE)
    longueur = fin - RAYON - 0.83
    blocs = round(longueur / (4.0 * PAS))
    pas = longueur / blocs
    for j in range(blocs):
        s = RAYON + 0.51 + pas * (j + 0.5)
        v = g.r.randrange(8)
        g.pose(
            PIERRES,
            f"Prismes{v}",
            p(*axe.position(s)),
            axe.angle(s, pas / 2),
            (pas / (4.0 * PAS), 1.0, 1.0),
        )
        if s < 132.0:
            for sens in (-1, 1):
                q = p(*axe.rive(s, sens * 4.5 * R))
                g.pose(PIERRES, f"Marche{v % 3}", q, axe.angle(s, pas / 2), (pas / (4.0 * PAS), 1.0, 1.0))
    for j in range(ceil((axe.fin - debut) / 206.0)):
        a = debut + 206.0 * j
        b = min(axe.fin, a + 206.0)
        cle = f"harin_{n}_{j:02}"
        titre = f"Passage{n}_{j:02}"
        o = g.lot(cle, titre)
        c = g.contact(cle, titre)
        mesures = list(axe.decoupe(a, b, 7.0))
        for t, u in pairwise(mesures):
            pave = t < fin - 0.001
            joint(
                o,
                c,
                axe,
                t,
                u,
                1.975 if pave else 2.19,
                SOMBRE if pave else OCRE,
                ROC if pave else BOIS,
                haut=0.036 if pave else 0.012,
            )
            if pave:
                continue
            for cote in (-1, 1):
                q, pied = (p(*axe.rive(h, 1.94 * cote)) for h in (t, u))
                o.poutre(q - Y * 0.03, pied - Y * 0.03, 0.077, OR, LAITON, 0.23)
                o.poutre(q - Y * 0.34, pied - Y * 0.34, 0.23, BRUN, BOIS, 0.48)
        if b > fin:
            h = max(a, fin)
            for s in axe.decoupe(h, b, 0.418):
                u, v = (p(*axe.rive(s, r)) for r in (-1.84, 1.84))
                o.poutre(
                    u - Y * 0.024,
                    v - Y * 0.024,
                    0.052,
                    g.r.choice((OCRE, "945933", "b97c42", "78492f")),
                    BOIS,
                    0.287,
                )
            for s in axe.decoupe(h, b, 5.4):
                if s > axe.fin - 1.6:
                    continue
                q = p(*axe.position(s))
                for cote in (-1, 1):
                    u = p(*axe.rive(s, 1.923 * cote))
                    o.fut(u - Y * 17.0, u + Y * 1.17, 0.23, 0.153, BRUN, BOIS, 8)
                    o.fut(u + Y * 1.13, u + Y * 1.305, 0.183, 0.041, OR, LAITON, 8)
                    o.poutre(u - Y * 2.35, q - Y * 0.36, 0.24, BRUN)
            for cote in (-1, 1):
                ligne = [p(*axe.rive(s, 1.92 * cote)) for s in axe.decoupe(h, b, 4.0)]
                for y, e in ((1.02, 0.079), (0.49, 0.049)):
                    o.courbe([q + Y * y for q in ligne], e, OCRE, BOIS, 7)
                c.courbe([q + Y * 0.505 for q in ligne], 0.49, BRUN, PLEIN, 4)
        g.ajouter(cle, o, c)


def passerelle(g, n, k, pont, rayon):
    """Arc bas de bois clair à double main courante et petit théâtre sur prismes."""
    t = f"Belvedere{n}_{k}"
    cle = "harin_iles" if k == "corolle" else f"harin_{n}_{k}"
    o, c = g.lot(cle, t), g.contact(cle, t)
    r = g.r
    special = rayon > 5.0
    debut = 1.1 if not special else 2.8
    fin = pont.fin - rayon + 0.62
    largeur = 1.63 if special else 1.49
    for a, b in pairwise(pont.decoupe(debut, fin, 1.72)):
        joint(o, c, pont, a, b, largeur, BRUN, BOIS, 0.021, 0.286)
    for s in pont.decoupe(debut, fin, 0.476):
        a, b = (p(*pont.rive(s, t * largeur * 0.965)) for t in (1, -1))
        o.poutre(
            a - Y * 0.027, b - Y * 0.027, 0.059, r.choice((OCRE, "945933", "b97c42", "78492f")), BOIS, 0.37
        )
    for signe in (-1, 1):
        a = debut + (2.95 if special else 3.32)
        b = fin - 0.31
        if b - a < 2.8:
            continue

        def repere(s):
            return p(*pont.rive(s, (largeur - 0.044) * signe))

        ligne = [repere(s) for s in pont.decoupe(a, b, 1.13)]
        for y, e in ((1.02, 0.072), (0.38, 0.036), (-0.21, 0.17)):
            o.courbe([q + Y * y for q in ligne], e, OCRE if y > 0.0 else NOIR, BOIS, 6)
        c.courbe([q + Y * 0.544 for q in ligne], 0.418, BRUN, PLEIN, 4)
        nb = ceil((b - a) / 3.2)
        for i in range(nb + 1):
            s = a + i * (b - a) / nb
            q = repere(s)
            o.fut(q - Y * 0.43, q + Y * 1.139, 0.093, 0.074, BRUN, BOIS, 7)
            o.fut(q + Y * 1.116, q + Y * 1.265, 0.113, 0.025, OR, LAITON, 6)
            if i % 3 == 0:
                u = q - Y * 5.0
                o.fut(u, q - Y * 0.23, 0.337, 0.179, SOMBRE, ROC, 6)
                o.fut(q - Y * 0.44, q - Y * 0.241, 0.327, 0.352, OR, LAITON, 7)
    q = p(*pont.points[-1])
    o.fut(q - Y * 4.29, q - Y * 0.14, rayon * 0.862, rayon - 0.15, SOMBRE, ROC, 16)
    o.fut(q - Y * 0.222, q + Y * 0.009, rayon - 0.082, rayon, TONS[n % 7], GRÈS, 24)
    disque(c, q - Y * 0.248, Y, rayon, 0.52, SOMBRE, PLEIN, 24)
    for i in range(24):
        a = i * tau / 24.0
        v = d(a)
        h = q + v * rayon * 0.945
        if v.dot((p(*pont.position(pont.fin - rayon)) - q).normalized()) < 0.78:
            o.fut(h - Y * 4.29, h + Y * 0.24, 0.569, 0.62, TONS[(n + i) % 7], ROC, 6, True, 0.11)
            disque(o, h + Y * 0.247, Y, 0.493, 0.05, OR, LAITON, 6)
    for r0 in (0.32, 0.48, rayon * 0.74, rayon * 0.78):
        anneau(o, q, X, Z, r0, 0.023, OR, LAITON, 32)
    for i in range(12):
        v = d(i * tau / 12.0)
        u = v.cross(Y)
        t = q + Y * 0.012
        o.face(
            [t + v * 0.63, t + v * 1.17 + u * 0.181, t + v * 2.33, t + v * 1.17 - u * 0.181],
            TEINTES[n] if (n + i) % 3 == 0 else VERT,
            ÉMAIL,
        )
    g.ajouter(cle, o, c)
    return q, pont.angle(pont.fin - rayon, 3.0)


def retourne(g, n, axe):
    """Tailler un escalier dans les prismes, avec une seule pente de collision."""
    for nom, s, sens, trace in escaliers(n, axe):
        cle = f"harin_{n}_{int((s - RAYON + 1.0) // 206.0):02}"
        t = f"Ressaut{n}_{nom}"
        o = g.lot(cle, t)
        c = g.contact(cle, t)
        for a, b in pairwise(trace.decoupe(1.42, trace.fin, 1.083)):
            joint(o, c, trace, a, b, 1.161, MOUSSE, GRÈS, 0.019, 0.286)
        # 48 nez de marche peu saillants. Le retour depuis l'eau ne suppose aucun saut.
        for i in range(48):
            t = trace.s[4] + (trace.fin - trace.s[4]) * (i + 0.5) / 48.0
            q = p(*trace.position(t))
            u = d(trace.angle(t))
            o.bloc(q - Y * 0.064, (0.464, 0.162, 2.24), TONS[(i + n) % 7], GRÈS, (u, Y, u.cross(Y)))
            if i % 7 == 0:
                for cote in (-1, 1):
                    a = q + u.cross(Y) * 1.233 * cote
                    if i == 0 and cote == sens:
                        g.pose(GERMES, f"Chapeau{n}_2", a + Y * 0.321, 0.0, 0.771, 86)
                    o.fut(a - Y * 4.0, a + Y * 0.23, 0.347, 0.296, TONS[i % 7], ROC, 6, True, 0.11)
                    disque(o, a + Y * 0.251, Y, 0.226, 0.069, TEINTES[n], LAMPE, 6)
                    if (i, cote) in ((21, 1), (42, -1)):
                        g.eclairer(a + Y * 0.987, TEINTES[n], 8.31, 2.46)
        g.ajouter(cle, o, c)
        q = p(*trace.points[4])
        g.eclairer(q + Y * 0.932, TEINTES[n], 7.24, 1.616)


def chemins(g, plans):
    for k in range(8):
        alveoles(g, k)
    for k in range(3):
        margelle(g, k)
    for n, axe in plans.items():
        parois(g, n, axe)
        retourne(g, n, axe)
        for nom, s, sens, pont, rayon in detours(n, axe):
            q, a = passerelle(g, n, nom, pont, rayon)
            yield n, nom, q, a, rayon
