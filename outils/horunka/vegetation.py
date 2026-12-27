"""Les modèles sont centrés au pied. Un rayon de houppier vaut une unité."""

from math import tau
import random

from maillage import (
    Lot,
    X,
    Y,
    Z,
    rotation,
    TRONC,
    FRUIT,
    PLEIN,
    BRANCHE,
    TOUFFE,
    FEUILLE,
    FLEUR,
    BLANC,
    BLE,
    CHAUX,
)

TEINTES = ["5b903d", "649434", "629842", "52863a", "599044"]
SOLEIL = ["daff8f", "eeffb2", "e5ff86", "e9ffad"]
FRAIS = ["c2db81", "b6df94", "b4de92", "a6d485"]
ECORCE = "e0c3ad"


def lot(nom):
    return Lot("Modele_" + nom, groupe="Pépinière")


def arbre(nom, hauteur, rng, mat, fruit=False):
    m = lot(nom)
    pied = -Y * 0.068
    genou = 0.62 * Y + 0.039 * X
    cime = Y * (hauteur - 0.569) + Z * 0.036
    m.fut(pied, 0.202 * Y, 0.163, 0.101, ECORCE, TRONC, 9, False, 0.15)
    m.fut(0.184 * Y, genou, 0.103, 0.091, ECORCE, TRONC, 9, False, 0.13)
    m.fut(genou - 0.019 * Y, cime, 0.096, 0.035, ECORCE, TRONC, 8, False, 0.134)
    for i in range(6):
        u, y, v = rotation(i * tau / 6 + rng.uniform(-0.3, 0.3))
        m.fut(
            0.231 * Y + 0.063 * u,
            u * rng.uniform(0.229, 0.392) - 0.038 * Y,
            0.071,
            0.018,
            ECORCE,
            TRONC,
            5,
            False,
            0.089,
        )
    centres = []
    for j in range(7):
        a = j * 2.39
        u, _, v = rotation(a + rng.uniform(-0.154, 0.154))
        racine = genou.lerp(cime, 0.18 + j * 0.069)
        point = u * rng.uniform(0.478, 0.656) + Y * (
            hauteur - 1.024 + rng.uniform(-0.048, 0.142) + j * 0.048
        )
        noeud = racine.lerp(point, 0.607) + v * 0.062 - Y * 0.079
        m.fut(racine, noeud, 0.064, 0.038, ECORCE, TRONC, 6, False)
        m.fut(noeud - 0.009 * u, point, 0.039, 0.017, ECORCE, TRONC, 5, False)
        m.fut(noeud, point + 0.217 * v - 0.098 * Y, 0.025, 0.009, ECORCE, TRONC, 4, False)
        centres.append((point + 0.046 * Y, rng.uniform(0.369, 0.473)))
    centres.append((Y * (hauteur - 0.46), 0.561))
    for j, (p, r) in enumerate(centres):
        # Cœur dense et rameaux orientés en volume. Les plans restent fixes en stéréo.
        m.boule(p, (r * 0.863, r * 0.694, r * 0.854), rng.choice(TEINTES), n=6, etages=3, nuance=0.11)
        for k in range(13):
            h = rng.uniform(-0.78, 0.836)
            i, y, z = rotation(k * 2.4 + 0.12 * j)
            direction = i * (1 - h * h) ** 0.5 + y * h
            q = p + direction * r * 0.778
            a = z + Y * rng.uniform(-0.471, 0.471)
            b = (y - i * h * 0.761 + z * rng.uniform(-0.12, 0.12)).normalized()
            couleur = rng.choice(SOLEIL if h > -0.15 else FRAIS)
            m.panneau(
                q,
                a * r * rng.uniform(1.46, 1.913),
                b * r * rng.uniform(1.22, 1.69),
                couleur,
                FEUILLE if k % 4 else BRANCHE,
                0.73,
            )
        if fruit and j != 7:
            for k in range(3):
                u, y, v = rotation(j * 2.39 + rng.uniform(-0.98, 0.98))
                q = p + u * r * rng.uniform(0.518, 0.82) - Y * r * rng.uniform(0.58, 0.889)
                m.fut(q + Y * 0.006, q + Y * 0.113, 0.0034, 0.0057, "583423", n=4, cap=False)
                m.boule(
                    q,
                    (0.027, 0.029, 0.028),
                    rng.choice(["e93827", "ff6931", "c51f18"]),
                    FRUIT,
                    n=5,
                    etages=3,
                )
    m.finir(mat)


def distance(mat):
    m = lot("Bois")
    m.fut(-Y * 0.091, 1.577 * Y, 0.113, 0.051, "82583f", TRONC, 5, False)
    for j in range(5):
        u, _, v = rotation(j * 2.399)
        p = 0.467 * u + Y * (1.331 + j * 0.162)
        m.fut(0.763 * Y, p, 0.053, 0.02, "705541", PLEIN, n=3, cap=False)
        m.boule(p, (0.54, 0.481, 0.523), TEINTES[j], n=4, etages=2)
        for k in range(4):
            i, y, z = rotation(k * 1.56 + j)
            m.panneau(p + 0.385 * i, z * 1.273, (Y - 0.188 * i) * 1.134, SOLEIL[k], FEUILLE, 0.47)
    m.finir(mat)
    m = lot("Loin")
    m.fut(-0.097 * Y, 1.479 * Y, 0.131, 0.053, "725f45", n=3, cap=False)
    m.boule(1.673 * Y, (0.949, 0.813, 0.965), "629537", n=5, etages=3)
    m.finir(mat)


def prairie(mat, rng):
    for nom, hauteur, largeur, code, ton in [
        ("Herbe", 0.388, 0.726, TOUFFE, "c1ff7f"),
        ("Fleurs", 0.471, 0.565, FLEUR, BLANC),
        ("Ble", 1.237, 0.798, BLE, "ffe69a"),
        ("Culture", 0.683, 0.751, BRANCHE, "dbfd8b"),
    ]:
        m = lot(nom)
        for i in range(2 if nom != "Ble" else 3):
            u, _, v = rotation(i * 1.517)
            m.panneau(
                Y * (hauteur * 0.431) + v * 0.029,
                u * largeur,
                Y * hauteur + v * 0.083,
                ton,
                code,
                hauteur * 0.19,
                True,
            )
        if nom == "Ble":
            for j in range(3):
                u, _, v = rotation(j * 2.32)
                p = u * 0.273 + Y * rng.uniform(0.791, 1.077)
                m.face([u * 0.14, u * 0.195, p], "dcad5a")
                m.boule(p, (0.032, 0.139, 0.032), "f8c667", n=3, etages=2)
        m.finir(mat)
    m = lot("Buisson")
    for j in range(7):
        u, y, v = rotation(j * 2.399)
        p = u * rng.uniform(0.18, 0.64) + Y * 0.312
        m.boule(p, (0.413, 0.375, 0.427), rng.choice(TEINTES), n=5, etages=3)
        for k in range(3):
            a, _, b = rotation(j + k * 2.11)
            m.panneau(p + a * 0.283, b * 0.917, Y * 0.737 - a * 0.157, rng.choice(SOLEIL), BRANCHE, 0.058)
    m.finir(mat)
    m = lot("Rocher")
    for i in range(4):
        u, _, v = rotation(i * 2.399)
        r = 1 / (1 + 0.985 * i)
        m.boule(
            u * (1 - r),
            (r * 0.74, r * 0.687, r * 0.912),
            rng.choice(["bdbca9", "acaf9d", "ada991"]),
            CHAUX,
            6,
            4,
            0.21,
        )
    m.finir(mat)


def pepiniere(mat):
    rng = random.Random(2174)
    arbre("Chene", 2.612, rng, mat)
    arbre("Hetre", 2.946, rng, mat)
    arbre("Pommier", 2.337, rng, mat, True)
    distance(mat)
    prairie(mat, rng)
