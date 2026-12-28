"""Lire la V2 sans la corriger. Une seule emprise sert au relief, aux appuis et au plan en jeu."""

from collections import defaultdict
from math import ceil, hypot, cos, sin
from pathlib import Path
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DONNEES = ROOT / "docs/cartes/001-v2/donnees/interieurs.json"
TRACES = {"grotte": ("Grotte", [17, 33]), "ruines": ("Medai", [49, 50]), "tour-01": ("Tour", [42])}
# Largeurs des diverticules du karst et des galeries de soutènement.
SECONDAIRES = {"Grotte": 3.55, "Medai": 4.65, "Tour": 4.5}
# Replats devant les fourches, les chambres et les issues. Reculs en mètres.
REPLATS = {"Grotte": [(1.0, 2.4)], "Medai": [(2.6, 0.65), (3.4, 3.4), (6.7, 0.4), (0.3, 2.5)]}


def rangs(a, b, pas):
    n = max(1, ceil((b - a) / pas))
    return [a + i * (b - a) / n for i in range(n)]


def coord(p):
    return [round(float(t), 4) for t in p]


class Plan:
    def __init__(self, cle, d):
        self.nom, self.reperes = TRACES[cle]
        self.cle = cle
        self.naturel = self.nom == "Grotte"
        self.tour = self.nom == "Tour"
        self.largeur = d["width"]
        self.secondaire = SECONDAIRES[self.nom]
        self.longueur = d["distance"]
        ox, oz = d["fit"][:2]
        self.centre = (ox + 2834, 0.0, oz - 218)
        self.titre = d["name"]

        def local(p):
            return (p[0] - ox, p[1] - oz)

        self.axe = [local(p) for p in d["spine"]]
        self.h = {local(p): p[2] for p in d["spine"]}
        self.pieces = [(*local(p), *p[2:]) for p in d["pieces"]]
        self.annexes = [[local(p) for p in chemin] for chemin in d["annexes"]]
        self.stations = [[s["name"], *local(s["point"]), s["txt"]] for s in d["stations"]]
        self.volees = []
        # Toutes les volées des plans retenus suivent le nord.
        for (i, j, marches), (avant, apres) in zip(d["stairs"], REPLATS.get(self.nom, []), strict=True):
            a, b = self.axe[i], self.axe[j]
            assert a[0] == b[0] and a[1] > b[1] + avant + apres
            self.volees.append(
                (a[0], a[1] - avant, b[1] + apres, self.h[a], self.h[b], marches, self.largeur)
            )
        if self.tour:
            x, z = self.axe[-1]
            self.volees = [(x, z + 5.12, z - 4.5, 0.0, d["height"], 26, 4.8)]
            self.palier = (x, z - 5.86)
        self.trajets = []
        for chemin, largeur in [(self.axe, self.largeur)] + [(c, self.secondaire) for c in self.annexes]:
            for a, b in zip(chemin, chemin[1:]):
                self.trajets.append((a, b, largeur / 2))
        self._altitudes(d["stations"], local)
        self.rectangles = []
        if not self.naturel:
            for a, b, r in self.trajets:
                assert a[0] == b[0] or a[1] == b[1]
                self.rectangles.append(
                    (min(a[0], b[0]) - r, min(a[1], b[1]) - r, max(a[0], b[0]) + r, max(a[1], b[1]) + r)
                )
            self.rectangles.extend(
                (x - w / 2, z - profondeur / 2, x + w / 2, z + profondeur / 2)
                for x, z, w, profondeur, _ in self.pieces
            )

    def _altitudes(self, stations, local):
        # Une jonction coupant un tronçon partage sa pente. Les branches
        # sans cote gardent le niveau du dernier appui connu.
        for s in stations:
            self.h.setdefault(local(s["point"]), s["point"][2])
        for chemin in self.annexes:
            a = chemin[0]
            if a not in self.h:
                self.h[a] = self.hauteur(*a)
            i = 0
            while i < len(chemin) - 1:
                j = next((k for k in range(i + 1, len(chemin)) if chemin[k] in self.h), len(chemin) - 1)
                h0 = self.h[chemin[i]]
                h1 = self.h.get(chemin[j], h0)
                ds = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(chemin[i:j], chemin[i + 1 : j + 1])]
                for k in range(i + 1, j + 1):
                    self.h[chemin[k]] = h0 + (h1 - h0) * sum(ds[: k - i]) / sum(ds)
                i = j
        assert all(a in self.h and b in self.h for a, b, _ in self.trajets)

    def hauteur(self, x, z):
        if self.tour:
            return 0.0
        for cx, debut, fin, h0, h1, _, w in self.volees:
            if abs(x - cx) <= w / 2 + 0.75 and fin <= z <= debut:
                return h0 + (h1 - h0) * (z - debut) / (fin - debut)
        # Interpolation locale entre les projections sur les galeries.
        # Les pentes des quatre escaliers sont isolées des pièces voisines.
        total = poids = 0.0
        for (u, v), (s, t), _ in self.trajets:
            if (s, t) not in self.h or (u, v) not in self.h:
                continue
            if x < min(u, s) - 16 or x > max(u, s) + 16 or z < min(v, t) - 16 or z > max(v, t) + 16:
                continue
            a, b = self.h[u, v], self.h[s, t]
            if abs(a - b) > 2.5:
                continue
            dx, dz = s - u, t - v
            f = min(1.0, max(0.0, ((x - u) * dx + (z - v) * dz) / (dx * dx + dz * dz)))
            d = (x - u - dx * f) ** 2 + (z - v - dz * f) ** 2
            w = 1.0 / (0.5 + d) ** 1.85
            total += w * (a + f * (b - a))
            poids += w
        for cx, debut, fin, h0, h1, _, w in self.volees:
            if abs(x - cx) < w / 2 + 1.5:
                if debut <= z < debut + 7:
                    return h0
                if fin - 7 < z <= fin:
                    return h1
        if not poids:
            return min((hypot(x - u, z - v), h) for (u, v), h in self.h.items())[1]
        return total / poids

    def plafond(self, x, z):
        if self.tour:
            px, pz = self.axe[-1]
            # Trémie de la rotonde, limitée au seul niveau témoin.
            return 8.92 if abs(x - px) <= 7.5 and abs(z - pz) <= 7.5 else 4.23
        base = 4.9 if self.naturel else 6.32
        h = base
        for u, v, w, profondeur, type_salle in self.pieces:
            if abs(x - u) > w or abs(z - v) > profondeur:
                continue
            k = min(1.0, max(0.0, 1.7 - 2 * max(abs(x - u) / w, abs(z - v) / profondeur)))
            h = max(
                h,
                base
                + k * k * (3.0 - 2.0 * k) * ({"nef": 9.2, "pile": 4.3, "atrium": 5.1}.get(type_salle, 3.6)),
            )
        if self.naturel:
            h += 0.43 * sin(0.46 * x + 0.3 * z) + 0.36 * cos(0.66 * z - 0.34 * x) + 0.22 * sin(x + z)
        return h

    def donnees(self):
        axe = self.axe + ([self.palier] if self.tour else [])
        return dict(
            nom=self.titre,
            centre=self.centre,
            reperes=self.reperes,
            longueur=self.longueur,
            axe=axe,
            cotes=[self.h[p] for p in self.axe],
            pieces=self.pieces,
            largeur=self.largeur,
            secondaire=self.secondaire,
            annexes=self.annexes,
            stations=self.stations,
            volees=self.volees,
            niveaux=[[round(self.h[a], 4) for a in c] for c in self.annexes],
        )


def plans():
    contenu = json.loads(DONNEES.read_text(encoding="utf-8"))["interiors"]
    return [Plan(c, contenu[c]) for c in TRACES]


def maçonnerie(p):
    """Union de rectangles. Les ruptures de pente tombent sur un rang entier."""
    axes = []
    for k in (0, 1):
        coupes = {r[k + j] for r in p.rectangles for j in (0, 2)}
        if not p.tour and k == 1:
            for _, debut, fin, *_ in p.volees:
                coupes.update((debut, fin))
        pts = sorted(coupes)
        axes.append(
            [x for a, b in zip(pts, pts[1:]) for x in rangs(a, b, 6.1 if p.tour else 3.25)] + pts[-1:]
        )
    xs, zs = axes
    dedans = np.zeros((len(xs) - 1, len(zs) - 1), dtype=bool)
    for x, z, u, v in p.rectangles:
        dedans[xs.index(x) : xs.index(u), zs.index(z) : zs.index(v)] = True
    for i, j in zip(*np.where(dedans)):
        yield ((xs[i], zs[j]), (xs[i + 1], zs[j]), (xs[i + 1], zs[j + 1]), (xs[i], zs[j + 1]))


def calcaire(p):
    """Isocontour d'une union de conduits. Conserver les îlots entre deux fourches."""
    xx = [x for x, z in p.h]
    zz = [z for x, z in p.h]
    pas = 1.16
    xs = np.arange(min(xx) - 18, max(xx) + 18, pas)
    zs = np.arange(min(zz) - 18, max(zz) + 18, pas)
    x, z = np.meshgrid(xs, zs, indexing="ij")
    d = np.full(x.shape, -100.0)
    for (a, b), (u, v), r in p.trajets:
        dx, dz = u - a, v - b
        f = np.clip(((x - a) * dx + (z - b) * dz) / (dx * dx + dz * dz), 0, 1)
        np.maximum(d, r - np.hypot(x - a - dx * f, z - b - dz * f), out=d)
    for u, v, w, profondeur, typ in p.pieces:
        n = 3.6 if typ == "nef" else 2.45
        r = (abs((x - u) * 2.0 / w) ** n + abs((z - v) * 2.0 / profondeur) ** n) ** (1.0 / n)
        np.maximum(d, min(w, profondeur) * 0.5 * (1.0 - r), out=d)
    d += (
        0.219 * np.sin(0.8 * x + 0.41 * z)
        + 0.162 * np.cos(1.7 * z - 0.63 * x)
        + 0.127 * np.sin(1.55 * x + 1.79 * z)
    )

    # Les intersections partagées ont exactement les mêmes coordonnées.
    def point(a):
        return (round(float(xs[a[0]]), 5), round(float(zs[a[1]]), 5))

    def coupe(a, b):
        if b < a:
            a, b = b, a
        f = d[a] / (d[a] - d[b])
        if f < 0.08:
            return point(a)
        if f > 0.92:
            return point(b)
        return tuple(round(float(u + (v - u) * f), 5) for u, v in zip(point(a), point(b)))

    t = d > 0.0
    for i, j in zip(*np.where(t[:-1, :-1] | t[1:, :-1] | t[:-1, 1:] | t[1:, 1:])):
        q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        if all(t[a] for a in q):
            yield tuple(map(point, q))
            continue
        for triangle in ((q[0], q[1], q[2]), (q[2], q[3], q[0])):
            dedans = {}
            for k, b in enumerate(triangle):
                a = triangle[k - 1]
                if t[a] != t[b]:
                    dedans[coupe(a, b)] = True
                if t[b]:
                    dedans[point(b)] = True
            if len(dedans) >= 3:
                yield tuple(dedans)


def enveloppe(p):
    faces = list(calcaire(p) if p.naturel else maçonnerie(p))
    rives = set()
    sommets = {}
    for polygone in faces:
        for i, b in enumerate(polygone):
            a = polygone[i - 1]
            if (b, a) in rives:
                rives.remove((b, a))
            else:
                rives.add((a, b))
            if b not in sommets:
                sommets[b] = p.hauteur(*b)
    # Sens intérieur de chaque pan, bissectrice aux raccords de deux pans.
    normales = defaultdict(complex)
    for (x, z), (u, v) in sorted(rives):
        n = complex(z - v, u - x) / hypot(z - v, u - x)
        normales[x, z] += n
        normales[u, v] += n
    return faces, sommets, sorted(rives), {a: n / max(abs(n), 0.001) for a, n in normales.items()}
