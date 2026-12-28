"""Débouchés du pont suspendu, jardins clos et cour de ferme."""

from functools import cache
import json
from math import ceil, cos, floor, sin, tau
import zlib

import numpy as np
from maillage import BOIS, BLOC, GRÈS, LAITON, FER, ÉMAIL, LAMPE, GRAVURE, melange
from bati_formes import CHENE, NOYER, CHATAIGNE, ASSISE, CALCAIRE, OR, BRONZE, FER_NOIR
from bati_jardinieres import jardiniere
from bati_charroi import chariot, paille

from bati_plan import OFF, RACINE, RANGS_CULEES, SOLS


@cache
def sol_perron():
    """Ne lire que le relief du jeu, sans dépendance d'imagerie dans Blender."""
    monde = RACINE / "jeu/monde"
    meta = json.loads((monde / "plateau.json").read_text(encoding="utf-8"))
    n = meta["n"] + 1
    brut = zlib.decompress((monde / "plateau_sol.bin").read_bytes())
    grille = np.frombuffer(brut, "<f4").reshape(n, n)
    pas = meta["pas"]
    # La pose Court1 est à l'est du pont, avec les axes de la carte.
    u = (279 + OFF[0] - meta["origine"][0]) / pas
    v = (-3084 + OFF[1] - meta["origine"][1]) / pas
    a, b = floor(u) - 10, floor(v) - 10
    return (a - u) * pas, (b - v) * pas, pas, grille[b : b + 22, a : a + 22].astype(float)


def projeter(m, x0, x1, z0, z1, h, ton, mat):
    """Découper chaque dalle par les faces du terrain. Les joints suivent la pente."""
    ox, oz, pas, g = sol_perron()
    for i in range(floor((x0 - ox) / pas), ceil((x1 - ox) / pas)):
        x = ox + i * pas
        a, b = max(x0, x), min(x1, x + pas)
        for j in range(floor((z0 - oz) / pas), ceil((z1 - oz) / pas)):
            z = oz + j * pas
            c, d = max(z0, z), min(z1, z + pas)
            if min(b - a, d - c) < 0.0001:
                continue
            rectangle = [(a, c), (a, d), (b, d), (b, c)]
            for signe in (1, -1):
                points, uv = [], []

                def ajouter(r, s):
                    f, t = (r - x) / pas, (s - z) / pas
                    if signe > 0:
                        y = (1 - f - t) * g[j, i] + f * g[j, i + 1] + t * g[j + 1, i]
                    else:
                        y = (f + t - 1) * g[j + 1, i + 1] + (1 - f) * g[j + 1, i] + (1 - t) * g[j, i + 1]
                    points.append((r, y - 13.40 + h, s))
                    uv.append(((s - z0) / 2.7, -(r - x0) / 2.7))

                for (u, v), (r, s) in zip(rectangle, rectangle[1:] + rectangle[:1]):
                    avant, apres = signe * (pas + x + z - u - v), signe * (pas + x + z - r - s)
                    if avant >= -0.00001:
                        ajouter(u, v)
                    if min(avant, apres) < -0.00001 and max(avant, apres) > 0.00001:
                        t = avant / (avant - apres)
                        ajouter(u + (r - u) * t, v + (s - v) * t)
                if len(points) >= 3:
                    m.face(points, ton, mat, uv=uv)


def seuil_pont(m):
    """Petits pavés alternés. Leur tête se détache de 6 mm sur le mortier."""
    x0, x1 = -16.02, -7.87
    z0, z1 = -1.05, 3.05
    projeter(m, x0, x1, z0, z1, 0.006, "99795c" if m.lisible else "ba9166", GRÈS)
    if not m.lisible:
        return
    n = 14 if m.pres else 10
    for i in range(n):
        x = x0 + (x1 - x0) * i / n
        y = x0 + (x1 - x0) * (i + 1) / n
        joints = [z0] + [z0 + (z1 - z0) * (j + 0.41 * (i % 2)) / 10 for j in range(1, 10)] + [z1]
        for j, (a, b) in enumerate(zip(joints, joints[1:])):
            couleur = "a7754a" if j in (0, 9) else "e5c290" if i in (0, n - 1) else "c59b72"
            ton = melange(couleur, 1 + 0.126 * sin(0.875 + i * 19.7 + j * 7.7))
            projeter(m, x + 0.009, y - 0.009, a + 0.009, b - 0.009, 0.0125, ton, GRÈS)


def bande(m, x0, x1, z0, z1, h, ton, mat=GRÈS):
    if m.code == "Court1" and x0 < -7.98:
        projeter(m, x0, x1, z0, z1, h, ton, mat)
        return
    m.face([(x0, h, z0), (x0, h, z1), (x1, h, z1), (x1, h, z0)], ton, mat)


def parvis(m):
    """Lit d'ocre et dalles décalées, joints en retrait. Les routes restent libres."""
    limites = RANGS_CULEES.get(m.code, SOLS[m.code])
    ferme = m.code == "Court2"
    if m.code == "Court1":
        seuil_pont(m)
    if m.code == "Court0":
        # Tilleul de la V2 à 193,20 et -3 074,65, entre la place et la rue.
        with m.repere(-9.8, 0, 4.35):
            for i in range(24):
                with m.repere(a=tau * i / 24):
                    m.bloc(
                        (0, -0.013, 1.411),
                        (0.355, 0.179, 0.324),
                        melange(CALCAIRE, 0.823 + 0.142 * sin(i * 1.791)),
                        GRÈS,
                    )
    if m.code == "Venelle" and m.lisible:
        # La calade s'organise autour du puits, puis devient une ligne de
        # grès gris qui mène aux anciennes portes de la boutique.
        with m.repere(-10, 0, 2):
            for r, largeur, ton, n in [
                (3.692, 0.499, "93735b", 32),
                (4.264, 0.418, "4c726e", 36),
                (4.639, 0.212, "ce9764", 40),
            ]:
                for i in range(n):
                    with m.repere(a=tau * (i + 0.1) / n):
                        bande(
                            m,
                            -0.483 * tau * r / n,
                            0.483 * tau * r / n,
                            r - largeur * 0.5,
                            r + largeur * 0.5,
                            0.047,
                            melange(ton, 1.0 + 0.105 * cos(i * 13.364)),
                        )
        for i in range(32):
            x = -4.5 + 0.799 * i
            z = -0.66 - 0.107 * x
            for d, ton in [(-0.686, "57847b"), (0.683, "9c7245")]:
                with m.repere(x, 0, z + d, -0.1066):
                    bande(m, -0.39, 0.39, -0.114, 0.114, 0.044, melange(ton, 1.0 + 0.109 * sin(1.838 * i)))
            if i % 4 == 0:
                with m.repere(x, 0, z, 0.6788):
                    bande(m, -0.253, 0.253, -0.253, 0.253, 0.047, "a47642")
                    bande(m, -0.169, 0.169, -0.169, 0.169, 0.054, "658880")
    fond = "b7895e" if ferme else "a88b6d"
    ton = "d2ab81" if ferme else "e5cda9" if m.code == "Venelle" else "dfbd99"
    for (a, x, y), (b, u, v) in zip(limites, limites[1:]):
        n = ceil((b - a) / (0.923 if ferme else 0.703))
        for j in range(n):
            t = (j + 0.5) / n
            i = x + (u - x) * t
            k = y + (v - y) * t
            z = a + (b - a) * j / n
            q = a + (b - a) * (j + 1) / n
            # Les deux bordures sont à l'aplomb des murs de soutènement.
            i += m.r.uniform(0, 0.176)
            k -= m.r.uniform(0.045, 0.337)
            bande(m, i, k, z, q, 0.017, fond if m.lisible else ton)
            if not m.lisible:
                continue
            w = (1.87 if ferme else 1.117) * m.r.uniform(0.87, 1.14)
            pas = (k - i) / max(1, round((k - i) / w))
            joints = [i] + [i + pas * (p + 0.463 * (j % 2)) for p in range(1, round((k - i) / pas))] + [k]
            for t, (x0, x1) in enumerate(zip(joints, joints[1:])):
                marge = 0.009 + m.r.random() * 0.009
                bord = t in (0, len(joints) - 2)
                pierre = melange("bd996a" if bord else ton, m.r.uniform(0.879, 1.067))
                bande(m, x0 + marge, x1 - marge, z + 0.011, q - 0.012, 0.028 + m.r.uniform(0.0, 0.004), pierre)
                if m.pres and bord and not (m.code == "Court1" and x0 < -7.98):
                    m.bloc(
                        ((x0 + x1) * 0.5, 0.008, (z + q) * 0.5),
                        (x1 - x0 - 0.04, 0.062, q - z - 0.036),
                        pierre,
                        GRÈS,
                        dessous=False,
                    )


def fanal(m, x, y, z, k, bleu=False):
    """Fût octogonal, vasque à facettes et flèche de cuivre."""
    with m.repere(x, y, z):
        n = m.echelle(8, 8, 6)
        for h, t, r, s, ton, mat in [
            (-0.08, 0.12, 0.343, 0.315, FER_NOIR, FER),
            (0.12, 1.693, 0.163, 0.096, FER_NOIR, FER),
            (1.623, 1.782, 0.262, 0.256, BRONZE, LAITON),
            (1.754, 1.928, 0.168, 0.397, FER_NOIR, FER),
            (1.921, 2.638, 0.327, 0.441, "99ece9" if bleu else "ffce7e", LAMPE),
            (2.637, 2.735, 0.53, 0.532, FER_NOIR, FER),
            (2.726, 3.027, 0.509, 0.111, "48837c", FER),
            (3.027, 3.392, 0.105, 0.006, OR, LAITON),
        ]:
            m.fut((0, k * h, 0), (0, k * t, 0), r * k, s * k, ton, mat, n, cap=True)
        if m.lisible:
            for i in range(8):
                x0, z0 = cos(tau * i / 8), sin(tau * i / 8)
                m.poutre(
                    (x0 * 0.34 * k, 1.878 * k, z0 * 0.34 * k),
                    (x0 * 0.463 * k, 2.667 * k, z0 * 0.463 * k),
                    0.044 * k,
                    FER_NOIR,
                    FER,
                )
            m.boule((0, 3.059 * k, 0), (0.116 * k,) * 3, OR, LAITON, 8, 4)
        if m.pres:
            for h in (0.24, 0.315, 1.458, 1.512):
                m.couronne(0, h * k, 0, 0.177 * k, 0.04 * k, BRONZE, LAITON, 10)


def paroi(m):
    quai = m.code.startswith("Quai")
    if m.code in ("Quai2", "Pilastre"):
        m.bloc((0, -0.329, 0), (0.884, 3.006, 0.886), "d3b798", BLOC)
        m.bloc((0, 1.142, 0), (1.139, 0.231, 1.135), CALCAIRE, GRÈS)
        m.bloc((0, 0.851, 0), (0.958, 0.096, 0.953), ASSISE, GRÈS)
        fanal(m, 0, 1.25, 0, 0.935 if quai else 0.723)
        if m.code == "Pilastre":
            from bati_medai import pied_de_fanal

            pied_de_fanal(m)
        return
    bois = m.code in ("Muret1", "Claie")
    h = 0.442 if bois else 0.548 if m.code in ("Quai0", "Quai1") else 0.856
    m.bloc(
        (0, (h - 2.861) * 0.5, 0),
        (8.013, h + 2.861, 0.596),
        "d8c0a3" if quai else "cdb799",
        BLOC,
        dessous=False,
    )
    m.bloc((0, h + 0.065, 0), (8.017, 0.143, 0.756), CALCAIRE, GRÈS)
    if m.lisible:
        m.bloc((0, h - 0.107, 0), (8.002, 0.154, 0.648), ASSISE, GRÈS)
        for i in range(8):
            m.bloc(
                (i - 3.5, h + 0.141, 0),
                (0.98, 0.096, 0.784),
                melange(CALCAIRE, m.r.uniform(0.871, 1.094)),
                GRÈS,
            )
    if m.code == "Quai1":
        return
    if h < 0.7:
        n = 4 if bois else 3
        for i in range(-n, n + 1):
            u = i * 3.917 / n
            m.bloc((u, h + 0.389, 0), (0.144, 0.831, 0.16), NOYER, BOIS)
            if m.lisible:
                m.bloc((u, h + 0.812, 0), (0.202, 0.111, 0.201), CHATAIGNE, BOIS)
        for i in range(-n, n):
            u = i * 3.917 / n
            m.poutre((u, h + 0.157, 0), (u + 3.917 / n, h + 0.688, 0), 0.095, CHENE)
            if m.lisible:
                m.poutre((u, h + 0.688, 0.062), (u + 3.917 / n, h + 0.157, 0.062), 0.099, CHENE)
        m.bloc((0, h + 0.736, 0), (8.01, 0.128, 0.18), NOYER, BOIS)
    else:
        for i in (-1, 1):
            m.bloc((i * 3.783, 0.318, 0), (0.458, 1.723, 0.737), ASSISE, BLOC)
            m.bloc((i * 3.783, 1.241, 0), (0.593, 0.157, 0.899), CALCAIRE, GRÈS)
        if m.lisible:
            for i in (-1, 1):
                jardiniere(m, i * 1.584, h + 0.369, -0.158, 2.913, "c2263b" if quai else "b24971")
    if not quai and bois and m.lisible:
        if m.code == "Claie":
            from bati_medai import claire_voie

            claire_voie(m)
        for i in (-2, 1):
            with m.repere(i * 1.32, h + 0.59, -0.137):
                jardiniere(m, 0, 0, 0.043, 1.739, "bd344d" if m.code == "Muret1" else "edac25")


def huches(m):
    for i, (u, v, t, w, d, h) in enumerate(
        [
            (-0.6, 0.02, -0.04, 1.481, 1.409, 0.877),
            (0.765, 0.06, 0.113, 1.191, 1.186, 0.712),
            (-0.57, 0.097, 0.192, 1.243, 1.148, 0.788),
        ]
    ):
        with m.repere(u, 0.883 if i == 2 else 0.0, v, t):
            m.bloc((0, h * 0.45, 0), (w, h * 1.086, d), CHATAIGNE, BOIS)
            if m.lisible:
                for s in (-1, 1):
                    for k in (-1, 1):
                        m.bloc((k * w * 0.47, h * 0.51, s * d * 0.473), (0.185, h + 0.078, 0.181), CHENE, BOIS)
                    for y in (0.072, h - 0.074):
                        m.bloc((0, y, s * d * 0.51), (w, 0.14, 0.123), NOYER, BOIS)
                    m.poutre(
                        (-w * 0.456, 0.065, s * d * 0.529),
                        (w * 0.453, h - 0.062, s * d * 0.529),
                        0.127,
                        CHENE,
                        BOIS,
                    )
                if m.pres:
                    for s in (-1, 1):
                        m.bloc((w * 0.344 * s, h * 0.997, 0), (0.094, 0.074, d * 0.986), NOYER, BOIS)
                    m.bloc((0, h * 0.521, d * 0.524), (w * 0.368, 0.263, 0.052), CALCAIRE, GRAVURE)


def objet_cour(m):
    if m.code in SOLS:
        parvis(m)
    elif m.code.startswith(("Quai", "Muret")) or m.code in ("Pilastre", "Claie"):
        paroi(m)
    elif m.code == "Huche":
        huches(m)
    elif m.code == "Meule":
        paille(m)
    elif m.code == "Bac":
        m.bloc((0, 0.239, 0), (3.616, 0.859, 0.906), ASSISE, BLOC)
        m.bloc((0, 0.637, 0), (3.721, 0.173, 1.057), CALCAIRE, GRÈS)
        jardiniere(m, 0, 0.878, -0.392, 3.38, "d52f34")
        jardiniere(m, 0, 0.849, 0.005, 3.17, "cc4273")
    elif m.code == "Abreuvoir":
        m.bloc((0, 0.224, 0), (4.133, 0.714, 1.377), "bca084", BLOC)
        for s in (-1, 1):
            m.bloc((0, 0.713, s * 0.646), (4.209, 0.482, 0.191), CALCAIRE, GRÈS)
            m.bloc((s * 2.045, 0.713, 0), (0.175, 0.483, 1.268), CALCAIRE, GRÈS)
        m.bloc((0, 0.732, 0), (4.068, 0.086, 1.245), "569493", ÉMAIL)
        m.bloc((0.703, 0.914, -0.714), (0.274, 2.282, 0.268), CHENE, BOIS)
        m.bloc((0.703, 1.607, -0.414), (0.166, 0.181, 0.761), NOYER, BOIS)
    elif m.code == "Roulotte":
        chariot(m)
    else:
        return False
    return True
