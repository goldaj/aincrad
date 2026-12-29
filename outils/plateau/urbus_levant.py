"""Vers Marome. Le tracé se partage entre les pistes des fermes et des terrasses."""

import csv
import gzip
from math import atan2, cos, sin, tau, hypot
from random import Random

from ensembles_blender import anneau
from maillage import X, Y, Z, V, BLOC, LAITON, ÉMAIL, ROC, GRÈS, melange, rotation
from urbus_plan import DOSSIER, contient, local


def _rose(g):
    """Le disque bleu et ses douze traits sont des inventions de la V1."""
    o = g.lot("RoseDesPistes", "Marome")
    p = g.sol(672.0, 695.0, 0.056)
    r = Random(311425)
    g.plan["rose"] = [*p]
    o.fut(p - Y * 0.265, p, 1.488, 1.348, "755942", BLOC, 36)
    o.fut(p - Y * 0.012, p + Y * 0.037, 1.316, 1.275, "385068", ROC, 48)
    o.fut(p + Y * 0.031, p + Y * 0.061, 1.262, 1.223, "2d5a77", ÉMAIL, 48)
    for rayon, ep, ton, mat in [
        (1.317, 0.026, "998064", GRÈS),
        (1.198, 0.014, "e9b64d", LAITON),
        (0.397, 0.019, "c29351", LAITON),
    ]:
        anneau(o, p + Y * 0.059, X, Z, rayon, ep, ton, mat, 48)
    for j in range(12):
        angle = tau * j / 12.0
        u, _, n = rotation(angle)
        d = 1.169 if not j % 3 else 0.998
        q = p + Y * 0.071
        # Pointes biseautées, la lèvre nord se lit dans le sens du nord du plan.
        a, b = q + u * 0.181, q + u * d
        l = q + u * 0.549 - n * 0.08
        rgt = q + u * 0.549 + n * 0.08
        pte = q + u * 0.546 + Y * 0.046
        for i, (c, t) in enumerate([(a, l), (l, b), (b, rgt), (rgt, a)]):
            o.face([c, pte, t], "ebbf58" if i < 2 else "b07832", LAITON)
        if j % 3:
            o.fut(
                q + u * 1.091,
                q + u * 1.091 + Y * 0.019,
                0.046,
                0.039,
                "c99f4f",
                LAITON,
                8,
            )
        q = p + u * 1.5
        o.bloc(
            q - Y * 0.112,
            (0.266, 0.237, 0.701),
            melange("a28869", 0.833 + 0.266 * r.random()),
            GRÈS,
            (u, Y, n),
        )
    o.fut(p + Y * 0.071, p + Y * 0.127, 0.218, 0.193, "ad814b", LAITON, 12)
    o.boule(p + Y * 0.131, (0.15, 0.048, 0.15), "bae3d3", ÉMAIL, 12, 5, 0.029)
    # Le contact suit le dessus, les petites barrettes sont sous le pas.
    g.appuis.fut(p - Y * 0.116, p + Y * 0.081, 1.815, 1.283, "ffffff", n=32)
    for k in range(115):
        a = r.random() * tau
        d = r.uniform(1.862, 4.597)
        q = p + X * (cos(a) * d) + Z * (sin(a) * d)
        if q.z < p.z and abs(q.x - p.x) < 1.405:
            continue
        nom = r.choice(
            ("GresEclats0", "HerbesFolles", "HerbesLupin1", "Herbes4", "Herbes1")
        )
        g.poser(nom, g.sol(q.x, q.z, -0.022), a, r.uniform(0.345, 0.853))


def _approche(g):
    """Fragments affleurant dans la pente et anciens repères en grès bleu."""
    r = Random(541832)
    o = g.lot("RoseDesPistes", "Marome")
    for j in range(14):
        z = 677.9 + j * 1.068
        x = 672.95 - j * 0.068 + 0.23 * (-1) ** j + r.uniform(-0.15, 0.15)
        u, _, n = rotation(r.uniform(-0.225, 0.16))
        longueur = r.uniform(0.253, 0.512)
        largeur = r.uniform(0.172, 0.366)
        pts = []
        for i in range(8):
            a = (i + r.uniform(-0.234, 0.252)) * tau / 8.0
            d = (u * longueur * cos(a) + n * largeur * sin(a)) * r.uniform(0.811, 1.152)
            pts.append(g.sol(x + d.x, z + d.z, r.uniform(0.011, 0.026)))
        ton = r.choice(["727b74", "807d65", "5b7276", "51707c"])
        p = g.sol(x, z, 0.031)
        for a, b in zip(pts[-1:] + pts[:-1], pts):
            o.face([p, a, b], melange(ton, r.uniform(0.881, 1.103)), ROC)
            o.face([a, b, b - Y * 0.098, a - Y * 0.098], "534339", ROC)
    # Trois feuillets brisés dressés derrière le disque. Les couronnes
    # et les pans inclinés ont chacun leur contact dans le jeu.
    for x, z, h, l, a in [
        (667.67, 696.83, 1.62, 1.05, 0.606),
        (668.62, 697.13, 0.91, 0.59, 0.071),
        (675.19, 697.75, 0.65, 0.79, 1.12),
        (676.24, 698.71, 0.39, 0.61, 0.296),
    ]:
        u, _, n = rotation(a)
        p = g.sol(x, z)
        bord = []
        for i in range(11):
            angle = tau * (i + r.uniform(-0.19, 0.25)) / 11.0
            bord.append(
                (u * cos(angle) + n * sin(angle) * 0.531) * l * r.uniform(0.809, 1.109)
            )
        avant = []
        for f, e, ton in [
            (-0.883, 1.27, "544938"),
            (0.18, 1.086, "5b645e"),
            (0.35, 1.008, "6c797a"),
            (0.383, 0.989, "bb9552"),
            (0.416, 1.013, "8e967c"),
            (0.797, 0.931, "40616b"),
            (0.962, 0.679, "899181"),
        ]:
            rang = [
                p
                + Y * (f * h + 0.272 * v.x - 0.116 * v.z)
                + u * (f * h * 0.23)
                + v * e * r.uniform(0.924, 1.039)
                for v in bord
            ]
            if avant:
                for i in range(11):
                    pts = [avant[i - 1], rang[i - 1], rang[i], avant[i]]
                    o.face(pts, melange(ton, r.uniform(0.81, 1.091)), ROC)
                    g.appuis.face(pts)
            avant = rang
        o.face(avant, "9aa37c", ROC)
        g.appuis.face(avant)
        for j in range(38):
            d = u * r.uniform(-1.892, 1.724) + n * r.uniform(-1.093, 1.017)
            q = p + d
            if hypot(q.x - 672, q.z - 695) > 2.101:
                g.poser(
                    r.choice(["GresEclats1", "HerbesFolles", "HerbesLupin0"]),
                    g.sol(q.x, q.z, -0.05),
                    r.uniform(0, tau),
                    r.uniform(0.38, 0.962),
                )


def _versant(g):
    r = Random(948245)
    for cle, depart in (("marome", 32), ("falun", 0), ("dorsale", 1)):
        ligne = g.carte.sillons[cle]
        for i in range(depart, min(len(ligne) - 1, 267) if cle == "marome" else len(ligne) - 1):
            x, z, _ = ligne[i]
            a, b, _ = ligne[i + 1]
            u, _, n = rotation(atan2(b - z, a - x))
            for s in (-1, 1):
                largeur = 12 + 9.16 * cos(x * 0.021 + s) + 6.411 * sin(z * 0.067 + s)
                for k in range(27):
                    distance = 2.61 + max(3.0, largeur) * r.random() ** 1.36
                    q = V((x, 0, z)) + u * r.uniform(-0.619, 5.49) + n * s * distance
                    if g.carte.mesure(q.x, q.z, g.carte.v) < 2.51:
                        continue
                    if hypot(q.x - 672, q.z - 695) < 4.191:
                        continue
                    if abs(q.x - 672) < 1.26 and 670 < q.z < 695:
                        continue
                    champ = 0.39 * cos(q.z * 0.31 + q.x * 0.069) + 0.608 * sin(
                        0.037 * q.x + 0.119 * q.z
                    )
                    if champ < -0.64 and r.random() < 0.674:
                        continue
                    if distance < 3.413:
                        nom = "GresEclats" + str(k % 3) if k % 2 else "HerbesFolles"
                        taille = r.uniform(0.216, 0.64)
                    elif champ > 0.39 and distance > 4.06:
                        nom = r.choice(
                            ("HerbesLupin0", "HerbesLupin1", "Chaume0", "Chaume2")
                        )
                        taille = r.uniform(0.56, 1.151)
                    else:
                        nom = "Herbes" + str(k % 7)
                        taille = r.uniform(0.402, 0.935)
                    g.poser(nom, g.sol(q.x, q.z, -0.022), r.uniform(0, tau), taille)
    # La rangée précédente se termine à z=495. Conserver un pré ouvert
    # au centre du carrefour, et l'allée menant à la rose de pierre.
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        lignes = csv.reader(f)
        next(lignes)
        for ligne in lignes:
            x, z, rayon, s = map(float, ligne)
            x, z = local(x, z)
            if not (81 < x < 1164 and 495 <= z < 1005 and contient(x, z)):
                continue
            if g.carte.mesure(x, z, g.carte.v) < 6.31 or hypot(x - 672, z - 695) < 19.0:
                continue
            if (s * 5.61) % 1 > 0.215 + 0.169 * sin(z * 0.049 + x * 0.037):
                continue
            e = min(1.214, max(0.62, rayon * 0.281))
            p = g.sol(x, z, -0.107)
            g.poser("Bosquet" + str(int(s * 29) % 5), p, s * 0.179, (e, e * 0.852, e))
            g.appuis.fut(
                p - Y * 0.38, p + Y * 1.983, 0.264 * e, 0.202 * e, "ffffff", n=6
            )


def installer(g):
    assert g.carte.pistes["falun"][0][:2] == [673, 670]
    _rose(g)
    _approche(g)
    _versant(g)
