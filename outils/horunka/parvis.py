"""Les deux plantations et le calepinage de la place sont des propositions de décor."""

from math import cos, sin, pi, tau, hypot
import random
import zlib

import numpy as np
from maillage import (
    Lot,
    BLANC,
    Y,
    X,
    V,
    rotation,
    melange,
    GRÈS,
    LAITON,
    MOUSSE,
    FLORAISON,
    HETRE_VERT,
    LIERRE,
    LUPIN,
    POMMIER,
    FLEURS_SAUVAGES,
)
from instances import Serie
from arbres import arbre
from fontaine import voussoir

ROSE = (0.167, 2.419, 3.349)
CHAUX = "d1b894"
FROID = "9a9d99"
DORE = "c19762"
CHAUD = "cba675"
SABLE = "cbbfa5"
FLAMME = "934f31"
PLUIE = "5b625e"
BRONZE = "b69a66"
IVOIRE = "f7deb7"


def tour_des_arbres(profil, mat, depot):
    fleurs = []
    arbre("Aubepine", 2.464, 1.215, 0.088, 0.315, FLORAISON, "fff7ec", 149, mat, fleurs)
    floraison(fleurs, profil, mat, depot)
    arbre("Tilleul", 2.249, 1.18, 0.098, 0.339, HETRE_VERT, "f2fea1", 642, mat)
    for k, (x, z, nom, echelle, a) in enumerate(profil["parvis"]):
        p = V((x, profil["sol"], z))
        plantation = Serie(depot, nom, "Place", "arbre")
        u, _, v = rotation(a)
        plantation.poser(p, u * echelle, Y * echelle, v * echelle, BLANC)
        m = Lot("Tour_" + nom, p, groupe="Place")
        rng = random.Random(nom)
        d = 1.332 if not k else 1.57
        n = 22 if not k else 27
        # Un banc de pierre bas sur le côté ombragé, une deuxième souche en pleine terre.
        m.obstacle(Y * 0.27, (d + 0.163, 0.627 if not k else 0.514))
        m.fut(-Y * 0.045, Y * 0.093, d * 0.94, d * 0.917, "80573d", MOUSSE, 36)
        for i in range(n):
            angle = tau * i / n
            u, _, v = rotation(angle)
            ton = melange(rng.choice([CHAUX, FROID, SABLE, CHAUD]), rng.uniform(0.752, 1.067))
            if k:
                if (3 <= i < 13) or i > 22:
                    continue
                voussoir(m, d, 0.348, angle, n, -0.052, rng.uniform(0.077, 0.151), ton, 0.021, GRÈS)
                continue
            voussoir(m, d, 0.369, angle, n, -0.042, 0.157, ton, 0.014)
            voussoir(m, d, 0.314, angle + pi / n, n, 0.154, 0.356, melange(ton, 0.891), 0.012)
            voussoir(m, d, 0.437, angle, n, 0.353, 0.474 if i % 7 else 0.468, melange(ton, 1.183), 0.022)
            if i % 4 == 0:
                q = u * (d + 0.167) + 0.247 * Y
                m.fut(q, q + u * 0.026, 0.048, 0.041, BRONZE, LAITON, 13)
        for j in range(34 if not k else 57):
            u, _, v = rotation(rng.uniform(0.0, tau))
            longueur = rng.uniform(0.702, 1.184) if not k else rng.uniform(0.719, 1.678)
            q = u * longueur
            h = rng.uniform(0.347, 0.876) if k else rng.uniform(0.524, 1.004)
            if not k and j % 5 == 1:
                q += Y * 0.441
                m.panneau(q + u * 0.226, v * 0.557, -Y * 0.629 + u * 0.574, "f0ffce", LIERRE, 0.033, True)
            else:
                q += Y * (h * 0.48 + 0.061)
                m.panneau(
                    q, v * rng.uniform(0.39, 0.762), h * Y + u * 0.297, "ffecba", POMMIER, 0.036, True
                )
                m.panneau(
                    q + 0.063 * Y,
                    v * rng.uniform(0.355, 0.595),
                    h * Y + 0.286 * u,
                    rng.choice(["fff0dc", "fee8f2", "fffcea"]),
                    LUPIN if j % 4 else FLEURS_SAUVAGES,
                    0.061,
                    True,
                )
        m.finir(mat)


def pave(nom, coins, mat):
    """Le dessous s’enfonce dans le lit de pose. Les sommets hauts épousent un plan bombé."""
    m = Lot("Modele_" + nom, groupe="Pépinière")
    sommets = []
    # Valeurs en fraction de largeur et de profondeur de bloc. Y est en mètres.
    for i, (x, z) in enumerate(coins):
        y = 0.012 + 0.0024 * sin(i * 7.31)
        sommets.append([V((x, -0.029, z)), V((x, y - 0.012, z)), V((x * 0.928, y, z * 0.919))])
    c = Y * 0.015
    for i, r in enumerate(sommets):
        s = sommets[(i + 1) % len(sommets)]
        for a, b, nuance in [(0, 1, 0.43), (1, 2, 0.812)]:
            p = [r[a], s[a], s[b], r[b]]
            m.face(
                p, melange(BLANC, nuance), GRÈS, [(x * 0.112, z * 0.084 - y * 0.16) for x, y, z in p], 6.0
            )
        p = [r[2], s[2], c]
        m.face(p, BLANC, GRÈS, [(x * 0.112, z * 0.084) for x, y, z in p], 6.0, normales=[Y, Y, Y])
    m.finir(mat)


def calepinage(profil, mat, monde, sol, depot):
    pave(
        "Gres",
        [
            (-0.494, 0.312),
            (-0.384, 0.479),
            (0.387, 0.494),
            (0.492, 0.383),
            (0.481, -0.375),
            (0.399, -0.477),
            (-0.351, -0.489),
            (-0.484, -0.361),
        ],
        mat,
    )
    pave(
        "GresBrise",
        [
            (-0.482, 0.327),
            (-0.304, 0.475),
            (0.413, 0.492),
            (0.49, 0.413),
            (0.45, 0.034),
            (0.47, -0.233),
            (0.263, -0.481),
            (-0.413, -0.481),
            (-0.48, -0.332),
        ],
        mat,
    )
    n = profil["masque"]
    sol_pave = np.frombuffer(zlib.decompress((monde / "sol.bin").read_bytes()), "u1").reshape(n, n, 4)
    fac = n / profil["etendue"]
    rng = random.Random("le parvis")
    blasons = []
    for b in profil["batis"]:
        x, z, w, d, a = b["plan"]
        blasons.append((x, z, cos(a), sin(a), w * 0.5 - 0.433, d * 0.5 - 0.514))

    def pierre(x, z):
        if hypot(x - profil["eau"][0], z - profil["eau"][1]) < 5.636:
            return False
        if hypot(x - ROSE[0], z - ROSE[1]) < ROSE[2] - 0.043:
            return False
        for px, pz, *_ in profil["parvis"]:
            if hypot(x - px, z - pz) < 1.399:
                return False
        for u, v, c, s, w, d in blasons:
            if abs((x - u) * c + (z - v) * s) < w and abs((z - v) * c - (x - u) * s) < d:
                return False
        route, ville, _, _ = sol_pave[round(z * fac + n / 2), round(x * fac + n / 2)]
        if ville < 127 or route < 174:
            return False
        return True

    groupes = {}
    j = 0
    z = -48.0
    while z < 43:
        pas = rng.uniform(0.211, 0.283)
        x = -52.0 - rng.random() * 0.438
        while x < 53.0:
            largeur = rng.uniform(0.286, 0.436)
            dx = x + largeur * 0.5
            x += largeur
            dz = z + 0.5 * pas + 0.08 * sin(0.277 * dx) + 0.023 * sin(0.978 * dx + j * 0.081)
            if not pierre(dx, dz):
                continue
            # Rattrapage des raccords dans la terre. Les petites brèches restent visibles.
            if rng.random() < 0.028 + 0.127 * max(0.0, min(1.0, (abs(dx) + abs(dz) - 12.0) / 36.0)):
                continue
            fissure = rng.random() < 0.129
            modele = "GresBrise" if fissure else "Gres"
            lot = (int((dx + 60.0) // 15), int((dz + 60.0) // 15), modele)
            if lot not in groupes:
                groupes[lot] = Serie(depot, modele, "Dalles_%d_%d" % lot[:2], "rue")
            p = V((dx, sol(dx, dz) + rng.uniform(-0.0021, 0.003), dz))
            a = 0.021 * cos(dx * 0.277) + 0.019 * cos(dx * 0.978 + j * 0.081) + rng.uniform(-0.019, 0.019)
            u, _, v = rotation(a + (pi if rng.random() < 0.463 else 0.0))
            ton = melange(
                rng.choice(["bdb5a8", "beb298", "b7aa90", "b2aa9a", "b8b2a1", "aeaa9f"]),
                rng.uniform(0.74, 1.12),
            )
            groupes[lot].poser(
                p,
                u * largeur,
                Y * rng.uniform(0.86, 1.23),
                v * pas,
                ton,
                (rng.random(), rng.random(), 0.0, 0.0),
            )
        j += 1
        z += pas


def rosace(profil, mat):
    """La boussole de la place reste à niveau, sans marche ni collision rapportée."""
    x, z, d = ROSE
    m = Lot("Rose_des_chemins", (x, profil["sol"], z), groupe="Place")
    rng = random.Random(599)
    for j in range(11):
        r = d - 0.151 - j * 0.287
        n = (11 - j) * 8
        for i in range(n):
            a = tau * (i + (j % 2) * 0.497) / n
            nuance = i % (n // 8)
            debut = nuance == 0 and j >= 3
            if j in [0, 2, 9]:
                teinte = DORE if j != 2 else PLUIE
            elif debut:
                teinte = CHAUD
            else:
                teinte = rng.choice([SABLE, CHAUX, "dfcbad", "c5b697"])
            voussoir(
                m,
                r,
                0.287,
                a,
                n,
                -0.027,
                rng.uniform(0.014, 0.019),
                melange(teinte, rng.uniform(0.721, 1.012)),
                0.011,
            )
    m.fut(0.0 * Y, 0.026 * Y, 0.198, 0.198, BRONZE, LAITON, n=40)
    m.fut(0.024 * Y, 0.027 * Y, 0.149, 0.143, "836748", GRÈS, n=32)
    for i in range(8):
        u, _, v = rotation(i * pi / 4 + 0.181)
        longueur = 2.547 if not i % 2 else 1.857
        w = 0.238 if not i % 2 else 0.162
        o = Y * 0.023 + u * 0.071
        pointe = Y * 0.022 + u * longueur
        pli = Y * 0.024 + u * 0.621
        for s in (-1, 1):
            t = pli + v * w * s
            for j in range(5):
                a = j / 5
                b = (j + 1) / 5
                coins = [o.lerp(pointe, a), o.lerp(pointe, b)]

                def bord(k, t=t):
                    return o.lerp(t, k / 0.247) if k < 0.247 else t.lerp(pointe, (k - 0.247) / 0.753)

                coins.extend([bord(b), bord(a)])
                if j == 0:
                    coins = coins[:-1]
                if j == 4:
                    coins.pop(2)
                m.face(coins[::-s], "d5ad76" if s == 1 else "725339", GRÈS)
    m.finir(mat)


def parvis(profil, mat, monde, sol, depot):
    tour_des_arbres(profil, mat, depot)
    calepinage(profil, mat, monde, sol, depot)
    rosace(profil, mat)


def lobe(m, u, v, ampleur, couleur):
    points = [
        (0.002, 0, 0.0),
        (0.012, -0.008, 0.003),
        (0.023, -0.010, 0.007),
        (0.03, -0.004, 0.012),
        (0.027, 0.0, 0.009),
        (0.029, 0.006, 0.012),
        (0.021, 0.011, 0.007),
        (0.009, 0.007, 0.003),
    ]
    bord = [ampleur * (u * x + v * y + Y * z) for x, y, z in points]
    for i, a in enumerate(bord):
        b = bord[(i + 1) % len(bord)]
        m.face([b, a, ampleur * (u * 0.015 + Y * 0.002)], couleur, tons=[couleur, couleur, "ffc790"])
        # Une seconde courbure sous le pétale. La lèvre reste commune sur
        # ses huit arêtes, y compris pour les pétales retombés sur les pavés.
        m.face([a, b, ampleur * (u * 0.015 + Y * 0.0007)], couleur, tons=[couleur, couleur, "eb937b"])


def floraison(fleurs, profil, mat, depot):
    # Quelques corolles indépendantes à observer en vol ou depuis le pied du tronc.
    m = Lot("Modele_Corolle", groupe="Pépinière")
    for j in range(5):
        u, _, v = rotation(j * tau / 5)
        lobe(m, u, v, 1.0 if j % 2 else 1.08, BLANC)
    m.boule(Y * 0.004, (0.006, 0.007, 0.006), "efb049", n=5, etages=3)
    m.finir(mat)
    m = Lot("Modele_Petale", groupe="Pépinière")
    u, _, v = rotation(0.226)
    lobe(m, u, v, 1.132, BLANC)
    m.finir(mat)
    x, z, _, echelle, a = profil["parvis"][0]
    p = V((x, profil["sol"], z))
    couronne = Serie(depot, "Corolle", "Aubepine", "floraison", p, a)
    vent = Serie(depot, "Petale", "Aubepine", "chute", p, a)
    sol = Serie(depot, "Petale", "Aubepine", "jonchee", p)
    rng = random.Random("mai dans la cour")
    for q, n, poids in fleurs:
        centre = q * echelle
        face = n.normalized()
        if face.dot(q - Y * 1.826) < 0.0:
            face = -face
        u = face.cross(Y if abs(face.y) < 0.96 else X).normalized()
        v = u.cross(face)
        taille = rng.uniform(0.814, 1.823)
        teinte = rng.choice(["ffdfd3", "ffeeee", "ffcfca", "fff2e1", "ffffff"])
        couronne.poser(
            centre, u * taille, face * taille, v * taille, teinte, (poids * echelle, 0.0, 0.0, 0.0)
        )
    for j in range(185):
        q, _, _ = rng.choice(fleurs)
        u, _, v = rotation(rng.uniform(0.0, tau))
        centre = q * echelle
        taille = rng.uniform(0.761, 1.62)
        vent.poser(
            centre,
            u * taille,
            Y * taille,
            v * taille,
            "ffdfd6",
            (centre.y, rng.random(), rng.random(), rng.random()),
        )
    for i in range(817):
        t = rng.uniform(0.0, tau)
        r = rng.uniform(1.621, 4.416) * rng.uniform(0.934, 1.631)
        q = rotation(t)[0] * r + X * 0.527
        d = hypot(q.x + x + 8.0, q.z + z - 7.0)
        if q.length < 1.574 or d < 3.12:
            continue
        q += Y * (0.043 if d < 5.64 else 0.021)
        u, _, v = rotation(rng.uniform(0.0, tau))
        e = rng.uniform(0.789, 1.72)
        sol.poser(q, u * e, Y * e, v * e, rng.choice(["f9d1c5", "e1b4a9", "f7e3cf", "f0c98c", "d3bc68"]))
