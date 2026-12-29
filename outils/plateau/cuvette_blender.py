"""Pâtures centrales et ovale du 002. L020, puis implantation de la V1.

Le sommet boisé et le défilé lisse ont deux silhouettes différentes.
Le gros du modelé vient de relief_cuvette ; les parements et leurs contacts
sont construits dans le même repère. Aucun fond plaqué sur la vue.
"""

import csv
import gzip
from math import cos, sin, tau, hypot
from random import Random

from maillage import ROC, X, Y, Z, V, melange
from urbus_plan import DOSSIER, contient, local
import broussailles_mesa


def _arbres(g):
    """Les 21 emprises sur l'arc sont sous la lèvre, sous la ligne de vue."""
    r = Random(2617126)
    with (DOSSIER / "implantations.csv").open(encoding="utf-8-sig") as f:
        arc = []
        for t in csv.DictReader(f):
            if t["type"] != "arbre":
                continue
            x, z = local(float(t["x_est_m"]), float(t["y_sud_m"]))
            if 75 < x < 98 and 4138 < z < 4219:
                arc.append((x, z, float(t["largeur_m"])))
    assert len(arc) == 21
    for i, (x, z, largeur) in enumerate(arc):
        p = g.sol(x, z, -0.157)
        e = 0.126 * largeur
        g.poser("Bosquet" + str(i % 5), p, r.random() * tau, (e, e * 0.675, e))
        g.appuis.fut(p - Y * 1.83, p + Y * 1.05 * e, 0.23 * e, 0.167 * e, "ffffff", n=6)
    # La forêt de la V1 donne des positions candidates. Préserver la vue
    # sur l'ovale et la largeur de la rampe dans le flanc de la mesa.
    with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
        lignes = csv.reader(f)
        next(lignes)
        for ligne in lignes:
            x, z, rayon, s = map(float, ligne)
            x, z = local(x, z)
            if not (2599 <= z < 4492 and -320 < x < 959 and contient(x, z)):
                continue
            if (z > 3970 and -10 < x < 244) or g.carte.mesure(x, z, g.carte.v) < 6.74:
                continue
            humidite = (
                cos(0.019 * x + 0.031 * z) * 0.092 + sin(0.044 * x - 0.007 * z) * 0.081
            )
            if (s * 17.513) % 1 > 0.188 + humidite:
                continue
            p = g.sol(x, z, -0.167)
            if (
                abs(g.carte.mesure(x + 1.25, z) - p.y) > 0.75
                or abs(g.carte.mesure(x, z + 1.25) - p.y) > 0.75
            ):
                continue
            e = min(1.37, max(0.51, rayon * 0.265))
            g.poser("Bosquet" + str(int(s * 29) % 5), p, s * 0.291, e)
            g.appuis.fut(
                p - Y * 0.47, p + Y * 1.83 * e, 0.319 * e, 0.246 * e, "ffffff", n=6
            )


def _pierre(g, o, pts, ton, contact=True):
    o.face(pts, ton, ROC)
    if contact:
        g.appuis.face(pts)


def _dents(g):
    # Le repère V1 (670,3320) reste libre sur l'épaule. Deux séries de
    # bancs plongeants émergent du côté droit et conduisent au promontoire.
    r = Random(413203)
    o = g.lot("GresSud_Dents", "Pâtures")
    for x, z, h, l, b in [
        (643, 3301, 6, 6, 3),
        (655, 3305, 11, 7, 5),
        (667, 3307, 14, 7, 4),
        (677, 3308, 10, 5, 4),
        (683, 3314, 5, 5, 4),
        (673, 3341, 4, 8, 5),
        (690, 3348, 2.4, 6, 4),
        (704, 3346, 6, 8, 3),
        (717, 3342, 3, 7, 4),
    ]:
        p = g.sol(x, z)
        oblique = r.uniform(-0.63, 0.37)
        pli = r.uniform(0.35, 0.68)
        tour = [
            (i * tau / 10 + r.uniform(-0.135, 0.135), r.uniform(0.82, 1.16))
            for i in range(10)
        ]
        precedent = []
        for y, rayon, ton in [
            (-0.45, 1.23, "865431"),
            (0.24, 1.11, "945635"),
            (0.263, 1.13, "b17651"),
            (0.34, 0.964, "bd855b"),
            (0.632, 0.85, "a2613a"),
            (0.711, 0.921, "b87848"),
            (0.729, 0.856, "925e48"),
            (0.932, 0.666, "b5714a"),
            (1.0, 0.51, "d6a168"),
        ]:
            ligne = [
                p
                + V(
                    (
                        l
                        * (
                            cos(a) * v * rayon
                            - pli * y
                            + 0.074 * cos(3 * a + 1.031 * y)
                        ),
                        h * y
                        + (1.14 + 0.217 * h) * cos(a + 0.57) * oblique
                        + 0.421 * cos(4 * a + z)
                        + 0.11 * sin(8 * a + x),
                        b * sin(a) * v * rayon + 0.31 * cos(x + 3.46 * a - y),
                    )
                )
                for a, v in tour
            ]
            if precedent:
                for i in range(len(tour)):
                    _pierre(
                        g,
                        o,
                        [precedent[i], precedent[i - 1], ligne[i - 1], ligne[i]],
                        melange(ton, r.uniform(0.81, 1.12)),
                    )
            precedent = ligne
        _pierre(g, o, ligne[::-1], "d9a667")
    for i in range(260):
        x, z = r.uniform(628, 729), r.uniform(3290, 3357)
        if hypot(x - 670, z - 3320) < 4.0:
            continue
        g.poser(
            "GresEclats" + str(i % 3),
            g.sol(x, z, -0.09),
            r.random() * tau,
            r.uniform(0.56, 2.12),
        )


def _gorge(g):
    # Parements continus. Les inflexions suivent les tangentes communes
    # et se perdent à l'intérieur du relief à la crête et sous le talus.
    points = [V((x, y, z)) for x, z, y in g.carte.sillons["defile"][:324]]
    r = Random(276026)
    for s in (-1, 1):
        precedent = []
        o = g.lot("GresSud_Gorge" + str(s + 1), "Défilé")
        for i, p in enumerate(points):
            # La traverse part à l’ouest. Couper aussi les retours de crête
            # en amont et en aval du coude pour ne pas fermer cette voie.
            if s<0 and 150<=i<=160:
                precedent=[]
                continue
            if i%48==0:
                o=g.lot(f"GresSud_Gorge_{s+1}_{i//48}","Défilé")
            d = points[min(i + 1, len(points) - 1)] - points[max(0, i - 1)]
            n = (X * d.z - Z * d.x).normalized() * s
            recul = max(0.0, 1.0 - i / 7.0)
            largeur = (
                8.48
                + 5.24 * recul * recul
                + 1.04 * sin(i * 0.36 + s)
                + 0.24 * cos(i * 1.373 + s)
            )
            pied = p + n * largeur
            b = p + n * 23.4
            altitude = (
                sum(
                    g.carte.mesure(b.x + dx, b.z + dz)
                    for dx, dz in (
                        (0.0, 0.0),
                        (1.0, 0.0),
                        (-1.0, 0.0),
                        (0.0, 1.0),
                        (0.0, -1.0),
                    )
                )
                * 0.2
            )
            h = max(2.1, (altitude - p.y) * (0.83 + 0.054 * sin(0.413 * i + s))) * (
                1.0 - recul
            )
            h *= min(1.0, max(0.0, (321.-i)/17.0))
            # Les premières strates ont une épaisseur propre, décorrélée
            # de la hauteur totale de la paroi.
            base = min(h, 13.2 + 1.3 * sin(i * 0.36) + 1.85 * cos(0.29 * i + s))
            # Une bande plus pâle, deux zones de couleur et de fins joints de lit.
            ligne = []
            for j, (f, u, ton) in enumerate(
                [
                    (-0.43, -0.51, "8b5034"),
                    (0.037, -0.151, "ab7348"),
                    (0.084, 0.15, "c38e61"),
                    (0.265, 0.21, "b47956"),
                    (0.28, 0.116, "a76b4a"),
                    (0.294, 0.08, "c68e64"),
                    (0.522, 0.21, "c58455"),
                    (0.776, 0.44, "aa6a43"),
                    (0.793, 0.51, "d19768"),
                    (0.974, 0.82, "bd794c"),
                    (1.0, 1.4, "ddae78"),
                    (0.684, 16.8, "9f754d"),
                ]
            ):
                hauteur = (
                    base * f
                    if f <= 0.522
                    else 0.522 * base + (h - 0.522 * base) * (f - 0.522) / 0.478
                )
                ligne.append(
                    pied
                    + Y
                    * (
                        hauteur
                        + sin(0.294 * i + s) * 0.42
                        + 0.518 * cos(0.174 * i - 0.315 * s + f)
                    )
                    + n * (u + 0.74 * f + 0.146 * sin(i * 0.67 + 0.27 * j))
                )
                if precedent and j:
                    pts = [precedent[j - 1], ligne[j - 1], ligne[j], precedent[j]]
                    _pierre(
                        g,
                        o,
                        pts if s == 1 else pts[::-1],
                        melange(ton, 1.0 + 0.096 * cos(0.417 * i + s)),
                    )
            precedent = ligne
            for k in range(10):
                u = largeur - r.uniform(0.24, 4.7)
                q = p + n * u + (X * n.z - Z * n.x) * r.uniform(-2.51, 2.49)
                sol = g.sol(q.x, q.z, -0.069)
                if g.carte.mesure(q.x, q.z, g.carte.v) < 3.781:
                    continue
                if k < 5:
                    g.poser(
                        "GresEclats" + str(k % 3),
                        sol,
                        r.random() * tau,
                        r.uniform(0.67, 1.82),
                    )
                elif k < 9:
                    g.poser(
                        "HerbesFougeres" if k % 2 else "HerbesFolles",
                        sol,
                        r.random() * tau,
                        r.uniform(0.55, 1.32),
                    )
                else:
                    e = r.uniform(0.31, 1.27)
                    o.boule(sol, (0.71 * e, 0.64 * e, e), "ac7250", ROC, 8, 3, 0.145)
                    g.appuis.boule(
                        sol,
                        (0.71 * e, 0.64 * e, e),
                        "ffffff",
                        n=6,
                        etages=3,
                        nuance=0.0,
                    )


def _prairie(g):
    r = Random(284611)
    # La couleur tourne autour de l'ovale. De larges plages restent
    # libres entre les deux rubans de fleurs et la piste.
    for i in range(228):
        a = tau * i / 228.0
        if abs(cos(a)) < 0.331 or sin(9 * a) + cos(16 * a) < -0.43:
            continue
        famille = r.choice(
            ["HerbesLupin1", "Herbes5", "HerbesFougeres", "Chaume1", "HerbesFolles"]
        )
        for j in range(43):
            u = a + r.uniform(-0.041, 0.051)
            e = r.uniform(0.648, 1.076)
            x, z = 160.0 + 25.0 * cos(u) * e, 4220.0 + 100.0 * sin(u) * e
            if abs(x - 160.0) < 3.51:
                continue
            g.poser(
                famille if j % 3 else "HerbesFolles",
                g.sol(x, z, -0.038),
                r.random() * tau,
                r.uniform(0.36, 1.27),
            )
    for i, (x, z, _) in enumerate(g.plan["montee"]):
        if i > len(g.plan["montee"]) - 5:
            break
        for s in (-1, 1):
            for j in range(7):
                a = x + s * r.uniform(1.61, 4.228)
                b = z + r.uniform(-1.0, 1.0)
                if g.carte.mesure(a, b, g.carte.v) < 3.13:
                    continue
                g.poser(
                    r.choice(
                        ["GresEclats1", "HerbesFolles", "Herbes4", "HerbesFougeres"]
                    ),
                    g.sol(a, b, -0.053),
                    r.random() * tau,
                    r.uniform(0.48, 1.37),
                )


def _herbages(g):
    """Traces de pâturage. Les touffes poussent par langues dans le fil du vent."""
    r = Random(170041)
    for ox, oz, rayon in [
        (-80, 2650, 61),
        (-143, 2600, 37),
        (-8, 2740, 31),
        (227, 3049, 61),
        (656, 3322, 51),
        (706, 3341, 38),
        (668, 3290, 28),
        (174, 3255, 42),
        (-41, 3575, 31),
        (50, 3720, 69),
        (90, 3985, 45),
        (66, 4174, 15),
    ]:
        for i in range(126):
            # Un même épi de fleurs se prolonge sur une langue irrégulière.
            a = r.random() * tau
            ex, ez = ox + cos(a) * r.random() * rayon, oz + sin(a) * r.random() * rayon
            nom = r.choice(
                [
                    "HerbesFolles",
                    "Herbes5",
                    "Chaume0",
                    "Chaume2",
                    "HerbesFougeres",
                    "Herbes4",
                    "HerbesLupin1",
                ]
            )
            if rayon < 20:
                nom = r.choice(["HerbesFolles", "Herbes5", "HerbesFougeres"])
            for j in range(1, 10):
                u = r.gauss(0.0, 2.83)
                x = ex + 0.78 * u + r.gauss(0.0, 0.9)
                z = ez + 0.41 * u + r.gauss(0.0, 1.02)
                if z > 4123 and (
                    hypot(x - 66, z - 4179) < 3.54 or x > 70 or abs(x - 66) < 1.07
                ):
                    continue
                if g.carte.mesure(x, z, g.carte.v) < 3.3:
                    continue
                if not contient(x, z):
                    continue
                g.poser(
                    nom, g.sol(x, z, -0.038), r.random() * tau, r.uniform(0.46, 1.52)
                )
    o = g.lot("GresSud_Detachement", "Pâtures")
    for x, z, h, l, b in [
        (647, 3301, 6, 6, 3),
        (655, 3305, 11, 7, 5),
        (667, 3307, 14, 7, 4),
        (677, 3308, 10, 5, 4),
        (683, 3314, 5, 5, 4),
        (673, 3341, 4, 8, 5),
        (690, 3348, 2.4, 6, 4),
        (704, 3346, 6, 8, 3),
        (717, 3342, 3, 7, 4),
    ]:
        for j in range(6):
            a = r.random() * tau
            q = g.sol(x + l * cos(a), z + b * sin(a), -0.21)
            if hypot(q.x - 670, q.z - 3320) < 4.0:
                continue
            k = r.uniform(0.69, 2.05)
            ton = r.choice(["a16742", "c78451", "ac6942", "a96e46"])
            e = k * 0.679
            o.boule(q, (k, e, k * 0.83), ton, ROC, 7, 3, 0.287)
            g.appuis.boule(q, (k, e, k * 0.83), "ffffff", n=6, etages=3, nuance=0.0)
            for kk in range(11):
                u, v = r.gauss(0.0, 3.55), r.gauss(0.0, 1.586)
                if hypot(q.x + u - 670, q.z + v - 3320) < 3.14:
                    continue
                g.poser(
                    r.choice(["HerbesRonces", "HerbesFougeres", "GresEclats1"]),
                    g.sol(q.x + u, q.z + v, -0.07),
                    r.random() * tau,
                    r.uniform(0.66, 1.57),
                )


def installer(g):
    g.appuis = g.lot("AppuisCuvette", "Contacts")
    broussailles_mesa.installer(g)
    _arbres(g)
    _dents(g)
    _gorge(g)
    _prairie(g)
    _herbages(g)
