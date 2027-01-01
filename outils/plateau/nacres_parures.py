"""Objets communs aux Nacres et au porche du nord. L'axe local +Z regarde le marcheur."""

from math import cos, sin, pi, tau
from fabrique_blender import (
    Lot,
    X,
    Y,
    Z,
    disque,
    anneau,
    melange,
    radial,
    cintre,
    BLOC,
    GRÈS,
    FER,
    LAITON,
    ÉMAIL,
    LAMPE,
)
from nacres_plan import TONS
from tours_blender import dalle

ENCRE, BLEU, JADE, OR, LAIT, PERLE = "182c40", "2f5976", "499a92", "d7a455", "ebe4cc", "d6f5ee"
TUILE, ROUGE, ETAIN = "3f8d96", "a14e38", "b7c8cf"


def conque(o, c, u, v, r, fil, masque, verre, n=9):
    """Coquille en éventail. Les plis bombés prennent la lumière au passage."""
    axe = u.cross(v)
    pied = c - v * 0.556 * r
    bord = []
    for i in range(2 * n + 1):
        a = (i / n - 1) * 1.13
        s = sin(a) * u + cos(a) * v
        bras = r * (1.398 - 0.113 * abs(a))
        haut = pied + s * bras + axe * (0.04 * r if i % 2 == 0 else 0.155 * r)
        milieu = pied + s * bras * 0.548 + axe * (0.127 * r if i % 2 == 0 else 0.238 * r)
        if i:
            b, m = bord[-1]
            ton = melange(masque, 0.826 if i % 2 else 1.078)
            o.face([pied, milieu, m], ton, ÉMAIL)
            o.face([milieu, haut, b, m], ton, ÉMAIL)
            o.poutre(b, haut, 0.033 * r, fil, LAITON)
        if i % 2 == 0:
            o.poutre(pied, milieu, 0.031 * r, fil, LAITON)
            o.poutre(milieu, haut, 0.034 * r, fil, LAITON)
        bord.append((haut, milieu))
    z = pied + v * r * 0.151 + axe * (0.168 * r)
    disque(o, z, axe, 0.262 * r, 0.113 * r, fil, LAITON, 11)
    o.boule(z + axe * r * 0.086, (0.172 * r,) * 3, verre, LAMPE, 8, 4)


def feuille(o, p, u, v, r, ton):
    a = p + v * r
    b = p + v * (0.561 * r)
    h = b + u.cross(v) * (0.16 * r)
    for s in (-1, 1):
        z = b + u * (s * 0.29 * r)
        face = [p, z, a, h]
        if s < 0:
            face.reverse()
        o.face(face, melange(ton, 1.0 + s * 0.076), ÉMAIL)


def portique(o, i):
    pierre, verre, fil = TONS[i]
    # Les deux naissances encadrent la baie praticable du noyau tours.
    for s in (-1, 1):
        pied = X * s * 1.374
        o.bloc(pied + Y * 1.297, (0.236, 2.594, 0.419), pierre, BLOC)
        for h, e, t in (
            (0.143, 0.286, fil),
            (0.413, 0.117, ENCRE),
            (2.369, 0.097, OR),
            (2.56, 0.248, pierre),
        ):
            o.bloc(pied + Y * h, (0.32, e, 0.542), t, GRÈS)
        for k in (-1, 1):
            t = pied + Z * k * 0.225
            o.poutre(t + Y * 0.34, t + Y * 2.293, 0.087, fil, LAITON)
            for y in (0.607, 1.496, 2.171):
                disque(o, t + Y * y, Z, 0.099, 0.149, verre, LAMPE, 6)
    # Quatre profils de courbure et de clef.
    h = (1.34, 1.02, 1.22, 1.46)[i]
    cintre(o, Y * 2.551, X, Z, 1.383, h, 0.249, 0.411, pierre, GRÈS, 14)
    for s in (-1, 1):
        t = Y * 2.551 + Z * 0.212 * s
        anneau(o, t, X, Y, 1.396, 0.039, fil, LAITON, 14, fin=pi, rayon_v=h + 0.08)
        conque(o, t + Y * h, X * s, Y, 0.399, fil, BLEU, verre, 5 + i)
    o.bloc(Y * 4.183, (0.37, 0.378, 0.42), fil, GRÈS)
    if i % 2:
        for j in range(5):
            x = 0.48 * (j - 2)
            y = 2.619 + h * (1 - (x / 1.398) ** 2) ** 0.5
            o.poutre(X * x + Y * y, X * x + Y * 4.27, 0.063, fil, LAITON)


def luminaire(o, i):
    _, ton, fil = TONS[i]
    disque(o, Z * 0.071, Z, 0.287, 0.156, ENCRE, FER, 9)
    t = Z * 0.311
    o.boule(t, (0.201, 0.324, 0.194), ton, LAMPE, 8, 4)
    for s in (-1, 1):
        f = t + Y * 0.287 * s
        o.fut(f - Y * 0.085 * s, f + Y * 0.076 * s, 0.227, 0.142, fil, LAITON, 9)
        o.poutre(f, f - Z * 0.334 + Y * 0.184 * s, 0.082, fil, FER)
        disque(o, f + Y * 0.116 * s, Y, 0.056, 0.104, ton, LAMPE, 7)
    for j in range(5):
        d = radial(j * tau / 5)
        o.poutre(t + d * 0.216 - Y * 0.227, t + d * 0.216 + Y * 0.223, 0.023, fil, LAITON)


def porte(o, i):
    _, ton, fil = TONS[i]
    o.bloc(Y * 1.437, (2.207, 2.867, 0.134), ENCRE, BLOC)
    for s in (-1, 1):
        t = X * s * 0.474 + Y * 1.237 + Z * 0.069
        o.taille_douce(t, (0.914, 2.436, 0.154), fil, GRÈS)
        o.bloc(t + Z * 0.082, (0.793, 2.271, 0.084), BLEU, ÉMAIL)
        for y in (-0.934, -0.801, 0.854, 0.984):
            e = t + Y * y + Z * 0.132
            o.poutre(e - X * 0.383, e + X * 0.383, 0.036, fil, LAITON)
        pied = X * s * 1.067
        o.bloc(pied + Y * 1.34, (0.228, 2.75, 0.508), fil, GRÈS)
        o.poutre(pied + Y * 0.187 + Z * 0.261, pied + Y * 2.521 + Z * 0.261, 0.043, ton, LAMPE)
        for y in (0.137, 2.481):
            o.bloc(pied + Y * y, (0.351, 0.206, 0.617), ENCRE, FER)
        poignee = X * 0.214 * s + Y * 0.717 + Z * 0.255
        disque(o, poignee, Z, 0.078, 0.11, OR, LAITON, 9)
        anneau(o, poignee + Z * 0.074 - Y * 0.139, X, Y, 0.122, 0.026, OR, LAITON, 9)
    o.bloc(Y * 2.731, (2.511, 0.521, 0.498), ENCRE, FER)
    o.bloc(Y * 3.017, (2.421, 0.048, 0.539), OR, LAITON)
    conque(o, Y * 1.458 + Z * 0.222, X, Y, 0.774, fil, JADE, ton, 9)


def frise(o, i):
    pierre, verre, fil = TONS[i]
    o.bloc(Y * 0.128 + Z * 0.071, (1.0, 0.254, 0.149), ENCRE, BLOC)
    o.bloc(Y * 0.297 + Z * 0.041, (1.0, 0.147, 0.086), fil, GRÈS)
    o.bloc(Y * 0.423 + Z * 0.078, (1.0, 0.092, 0.166), pierre, GRÈS)
    o.bloc(Y * 0.496 + Z * 0.038, (1.0, 0.037, 0.084), verre, ÉMAIL)


def medaillon(o, i):
    _, verre, fil = TONS[i]
    t = Z * 0.069
    disque(o, t, Z, 0.723, 0.158, ENCRE, ÉMAIL, 16)
    disque(o, t + Z * 0.09, Z, 0.657, 0.079, fil, LAITON, 16)
    disque(o, t + Z * 0.142, Z, 0.588, 0.063, BLEU, ÉMAIL, 16)
    z = t + Z * 0.196
    for j in range(5 + i):
        a = j * tau / (5 + i)
        feuille(o, z, X * cos(a) - Y * sin(a), Y * cos(a) + X * sin(a), 0.561, LAIT if j % 2 else JADE)
    disque(o, z + Z * 0.051, Z, 0.147, 0.081, fil, LAITON, 9)
    disque(o, z + Z * 0.102, Z, 0.099, 0.061, verre, LAMPE, 9)


def parures(mat, rampes):
    objets = []

    def lot(nom):
        obj = Lot(nom, groupe="Ornements")
        objets.append(obj)
        return obj

    for i, (_, verre, fil) in enumerate(TONS):
        for nom, fonction in (
            ("Portique", portique),
            ("Veilleuse", luminaire),
            ("Vantail", porte),
            ("Fleur", medaillon),
            ("Frise", frise),
        ):
            fonction(lot(nom + str(i)), i)
        o = lot(f"Trace{i}")
        t = Y * 0.011
        for s in (-1, 1):
            dalle(o, [t + Z * 0.46, t + X * 0.343 * s - Z * 0.247, t - Z * 0.086], fil, LAITON)
        disque(o, t - Z * 0.311, Y, 0.082, 0.017, verre, ÉMAIL, 8)
        rampes(lot(f"Rampe{i}"), i)
    return [o.finir(mat) for o in objets]
