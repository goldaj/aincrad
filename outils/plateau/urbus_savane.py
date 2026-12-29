"""La sortie ouest de la V1, des gerbes aux deux lèvres du vallon."""

import csv
import gzip
from math import atan2, cos, hypot, sin, tau
from random import Random

from maillage import X, Y, Z, rotation
from urbus_lisiere import affleurement
from urbus_plan import DOSSIER, contient, local
import urbus_vallon as vallon


def _rives(g):
    """Parcelles au vent, trouées à l'ombre, sol nu en aval du replat."""
    r = Random(121891)
    for cle, depart in (("herbes", 57), ("vallon", 0), ("desert", 0)):
        voie = g.carte.pistes[cle]
        for (x, z, _), (x1, z1, _) in zip(voie[depart:], voie[depart + 1 :]):
            a = atan2(z1 - z, x1 - x)
            u, _, n = rotation(a)
            p = X * x + Z * z
            aride = min(1.0, max(0.0, (-x - 1020) / 625))
            # Les épis dépassent le regard dans le coude du lieu-dit.
            gerbe = max(0, 1 - abs(x + 585) / 211)
            for s in (-1, 1):
                largeur = 19 + 9 * sin(x * 0.029 + s * 3.2) + 6 * cos(z * 0.099 + s)
                for i in range(47):
                    q = (
                        p
                        + u * r.uniform(-0.74, 5.61)
                        + n * (s * (2.12 + largeur * r.random() ** 1.77))
                    )
                    d = g.carte.mesure(q.x, q.z, g.carte.v)
                    if d < g.carte.largeurs[cle] * 0.5 + 0.31 or not contient(q.x, q.z):
                        continue
                    if q.x < -1600 and q.z < 744:
                        continue
                    j = 0.411 * sin(q.x * 0.134 + q.z * 0.239) + 0.359 * cos(
                        q.x * 0.184 + q.z * 0.068
                    )
                    a = r.random() * tau
                    if aride > 0.13:
                        # Les touffes suivent le lit des eaux anciennes.
                        vague = sin(0.056 * q.x - 0.118 * q.z) + 0.711 * cos(
                            0.442 * q.z + 0.077 * q.x
                        )
                        if r.random() < aride * (0.673 - 0.489 * vague) and d < 8.0:
                            continue
                    if d < 3.1 or i < 10:
                        nom = (
                            "HerbesFolles"
                            if i % 4
                            else "GresEclats" + str(r.randrange(3))
                        )
                        e = r.uniform(0.405, 1.18)
                    elif r.random() > (1.0 - 0.94 * aride) * (
                        0.636 + j * 0.487 + 0.227 * gerbe
                    ):
                        if r.random() > 0.16:
                            continue
                        nom = ("GresEclats" if aride > 0.43 else "Gres") + str(
                            r.randrange(3)
                        )
                        e = r.uniform(0.214, 1.049)
                    elif r.random() < 0.85 - aride * 0.39:
                        nom = "Chaume" + str(
                            min(
                                3,
                                max(0, int(1.874 + j * 1.91 + r.uniform(-0.81, 0.81))),
                            )
                        )
                        e = (
                            (0.827 + gerbe * 0.59 + j * 0.492)
                            * r.uniform(0.764, 1.248)
                            * (1.0 - 0.41 * aride)
                        )
                    else:
                        nom = "Herbes" + str(r.randrange(7))
                        e = r.uniform(0.593, 1.491)
                    g.poser(nom, g.sol(q.x, q.z, -0.035), a, e)
                for _ in range(3):
                    q = p + u * r.uniform(0, 5.0) + n * s * r.uniform(1.01, 2.26)
                    g.poser(
                        "GresEclats" + str(r.randrange(3)),
                        g.sol(q.x, q.z),
                        a,
                        r.uniform(0.38, 0.94),
                    )


def _arbres(g, obstacles):
    # Même graine et même centre que dans la V1. Garder les grands sujets
    # à couronne plate hors du cône de vue de la plate-forme.
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        lignes = csv.reader(f)
        next(lignes)
        for ligne in lignes:
            x, z, rayon, s = map(float, ligne)
            x, z = local(x, z)
            if not (-1840 < x <= -486 and -148 < z < 955):
                continue
            if (not contient(x, z) and x > -1050 and z > 490) or (
                x < -1360 and 675 < z < 813
            ):
                continue
            if g.carte.mesure(x, z, g.carte.v) < 6.6:
                continue
            # Peuplements discontinus. Les hauteurs pierreuses ne doivent
            # pas retrouver la densité du verger ou de la clairière sud.
            p = g.sol(x, z, -0.12)
            if p.y > 10 or p.y < -0.24:
                continue
            taux = (
                0.154
                + 0.092 * cos(x * 0.036 + z * 0.014)
                + 0.116 * sin(z * 0.046 - x * 0.018)
            )
            if abs(x + 585) < 138 and abs(z - 115) < 88:
                taux *= 0.31
            if (s * 13.22154) % 1 > taux or any(
                hypot(x - u, z - v) < d + 2.8 for u, v, d in obstacles
            ):
                continue
            e = min(1.42, max(0.54, rayon * 0.217))
            if (s * 7.167) % 1 < 0.68:
                nom = "BosquetOmbelle" + str(int(s * 37) % 3)
                pied = e * 0.57
            else:
                nom = "Bosquet" + str(int(s * 29) % 5)
                pied = e * 0.33
            g.poser(nom, p, s * 0.391, e)
            if contient(x, z):
                g.appuis.fut(
                    p - Y * 0.72, p + Y * 2.9 * e, pied, 0.58 * pied, "ffffff", n=6
                )


def _gres(g):
    # Des bancs espacés dans la plaine, deux profils de roche distincts
    # au resserrement. Le passage entre les masses reste libre sur la V1.
    r = Random(701220)
    assises = []
    for x, z, largeur, haut in [
        (-539, 132, 4.9, 2.9),
        (-622, 111, 3.1, 1.3),
        (-684, 249, 7.3, 5.4),
        (-784, 223, 4.0, 1.6),
        (-846, 323, 5.4, 2.75),
        (-895, 262, 7.3, 5.4),
        (-1049, 407, 7.3, 4.9),
        (-1078, 357, 6.9, 3.8),
        (-1123, 359, 3.0, 2.4),
        (-1210, 427, 6.0, 3.2),
        (-1293, 542, 8.6, 6.7),
        (-1350, 533, 10.1, 9.0),
        (-1408, 632, 4.3, 3.9),
        (-1515, 632, 11.0, 6.7),
        (-1463, 696, 5.1, 4.7),
        (-1530, 726, 8.1, 8.3),
        (-1578, 675, 9.3, 12.6),
        (-1604, 689, 10.0, 8.3),
        (-1629, 706, 7.9, 8.0),
        (-1578, 786, 6.2, 6.8),
        (-1689, 698, 6.9, 6.2),
        (-1641, 806, 12.7, 11.6),
        (-1715, 780, 4.1, 2.5),
        (-1631, 735, 2.3, 1.6),
    ]:
        o = g.lot("GresSavane_" + str(int(-x // 180)), "Ouest")
        for i in range(12):
            a = r.random() * tau
            d = r.uniform(0.71, 2.26) * largeur if i else 0
            u, v = x + d * cos(a), z + d * sin(a)
            taille = largeur * (r.uniform(0.071, 0.424) if i else 1)
            h = haut if not i else taille * r.uniform(0.28, 1.12)
            if g.carte.mesure(u, v, g.carte.v) < min(13.9, 1.47 * taille + 3.97):
                continue
            if -1684 < u < -1637 and 726 < v < 760:
                continue
            affleurement(g, o, u, v, r, taille, h)
            assises.append((u, v, taille))
    return assises


def installer(g):
    principal = g.appuis
    g.appuis = g.lot("AppuisOuest", "Contacts")
    try:
        _arbres(g, _gres(g))
        _rives(g)
        vallon.installer(g)
    finally:
        g.appuis = principal
