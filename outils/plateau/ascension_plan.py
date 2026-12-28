"""Lot vertical du 001. Conserver les tracés de la V2, y compris les impasses."""

from collections import defaultdict
from math import hypot, sin, cos, pi
import json

import numpy as np

from passages_plan import DONNEES

# Les titres et palettes sont des créations du projet. Les numéros restent
# ceux de la tour, distincts des noms et des identifiants des plateaux.
AMBIANCES = [
    ("Vestibule des astres", "758eb0", "b9dfff", "dca252", "Cadran"),
    ("Galerie des marées", "508389", "79e2ec", "d9bc79", "Vasque"),
    ("Chapelle des braises", "886964", "ffad64", "e49955", "Encens"),
    ("Jardin des racines", "678274", "a7dca7", "d1b56c", "Racine"),
    ("Salle des miroirs", "697990", "8bd7ff", "d3c3a7", "Prisme"),
    ("Observatoire du cuivre", "8b735c", "ffd87c", "6ed1d1", "Orbite"),
    ("Cloître des cloches", "637083", "ffce82", "d6a559", "Cloche"),
    ("Nef des améthystes", "806a94", "c6a4ff", "bfb2e8", "Cristal"),
    ("Citernes d’azur", "547685", "76d9ff", "efcf9c", "Cascade"),
    ("Galerie des bannières", "835c61", "ffac73", "f5cb6b", "Etendard"),
    ("Bibliothèque de schiste", "737b76", "ffce94", "bd8b52", "Livres"),
    ("Jardin d’ambre", "868053", "ede886", "d79238", "Fleur"),
    ("Rotonde du pendule", "647488", "adf2ec", "daaf65", "Pendule"),
    ("Réserve de porcelaine", "597b89", "89f5fc", "ddbca9", "Amphore"),
    ("Transept des épines", "795d77", "ed92b3", "e2ab72", "Epines"),
    ("Chapelle du givre", "748ba4", "a7e6ff", "c2e1ed", "Givre"),
    ("Oratoire des lampes", "826959", "ffd08c", "eda46c", "Lustre"),
    ("Nef du couchant", "866674", "f5b69d", "e5b45c", "Eventail"),
    ("Galerie de l’éclipse", "575b7f", "a3b6ff", "ce9979", "Eclipse"),
    ("Salle du trône", "5d5c80", "a6b0ff", "ce995f", "Trone"),
]
PORTEE = 5.86
RAYON = 3.17
MARCHES = 60


def sens(a, b):
    x, z = b[0] - a[0], b[1] - a[1]
    d = hypot(x, z)
    return (x / d, z / d)


def avancer(p, u, d):
    return [round(p[0] + u[0] * d, 4), round(p[1] + u[1] * d, 4)]


class Etage:
    def __init__(self, n, plans):
        self.n = n
        self.titre, self.pierre, self.lueur, self.metal, self.signe = AMBIANCES[n - 1]
        d = plans[f"tour-{n:02}"]
        avant = plans[f"tour-{n - 1:02}"]
        self.id = f"tour{n:02}"
        x, z = d["fit"][:2]
        assert [x, z] == [-83, -4283]
        self.h = d["spine"][0][2]
        assert abs(self.h - 4.6 * (n - 1)) < 0.001
        self.centre = [x + 2834, self.h, z - 218]

        def local(a):
            return [a[0] - x, a[1] - z]

        self.axe = [local(p) for p in d["spine"]]
        self.cotes = [round(p[2] - self.h, 4) for p in d["spine"]]
        self.annexes = [[local(p) for p in chemin] for chemin in d["annexes"]]
        self.pieces = [[*local(p), *p[2:]] for p in d["pieces"]]
        self.stations = [[s["name"], *local(s["point"]), s["txt"]] for s in d["stations"]]
        self.stations[1][0] = self.titre if n != 20 else "Repos avant les battants"
        self.largeur = d["width"]
        self.trajets = []
        self.rectangles = []
        for chemin, largeur in [(self.axe, self.largeur)] + [(c, 4.5) for c in self.annexes]:
            for a, b in zip(chemin, chemin[1:]):
                r = largeur / 2.0
                self.trajets.append((a, b, r))
                # Les deux obliques sont dans l'estrade du dernier volume.
                if a[0] != b[0] and a[1] != b[1]:
                    assert n == 20 and abs(a[0]) <= 3 and abs(b[0]) <= 3
                    continue
                self.rectangles.append(
                    (min(a[0], b[0]) - r, min(a[1], b[1]) - r, max(a[0], b[0]) + r, max(a[1], b[1]) + r)
                )
        self.rectangles.extend((a - w / 2, b - t / 2, a + w / 2, b + t / 2) for a, b, w, t, _ in self.pieces)
        assert avant["spine"][-1][:2] == d["spine"][0][:2]
        self.entree = sens(*avant["spine"][-2:])
        self.sortie = sens(*self.axe[-2:])
        self.bas = avancer(self.axe[0], self.entree, PORTEE)
        self.haut = avancer(self.axe[-1], self.sortie, PORTEE) if n < 20 else self.axe[-1]

    def plan(self):
        axe = [self.bas] + self.axe
        cotes = [0.0] + self.cotes
        if self.n != 20:
            axe = axe[:-1] + [avancer(self.axe[-1], self.sortie, t) for t in (-4.81, 0.0, 4.81, PORTEE)]
            cotes = cotes[:-1] + [0.0, 2.3, 4.6, 4.6]
            vol = [[*self.axe[-1], *self.sortie, 9.62, 3.98]]
        else:
            assert self.axe[-1] == [0, -70] and self.axe[-2] == [0, -57]
            # La dernière marche occupe le même aplomb que la porte extérieure.
            axe = axe[:-1]
            cotes = cotes[:-1]
            for i in range(MARCHES + 1):
                a = 4 * pi * i / MARCHES
                axe.append([round(RAYON * sin(a), 5), round(-70 + RAYON * cos(a), 5)])
                cotes.append(round(1.8 + i * 10.8 / MARCHES, 4))
            axe.append(self.haut)
            cotes.append(12.6)
            vol = [[0, -39.5, 0, -1, 5, 11.0]]
        assert len(axe) == len(cotes)
        longueur = sum(hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(axe, axe[1:]))
        return dict(
            nom=f"Tour {self.n:02} · {self.titre}",
            numero=self.n,
            axe=axe,
            cotes=cotes,
            centre=self.centre,
            annexes=self.annexes,
            pieces=self.pieces,
            largeur=self.largeur,
            secondaire=4.5,
            stations=self.stations,
            reperes=[42],
            longueur=round(longueur, 3),
            volees=[],
            escaliers=vol,
            lueur=self.lueur,
            pierre=self.pierre,
            bas=self.bas,
            haut=self.haut,
            lumieres=[],
            motifs=defaultdict(list),
            bassins=[],
        )

    def decouper(self):
        """Fusionner les bandes voisines sans changer les angles de la carte."""

        def axe(k):
            coupes = {r[k + t] for r in self.rectangles for t in (0, 2)}
            if self.n == 20:
                coupes.update((-10, 10) if not k else (-64.5, -57, 43, 56.5))
            else:
                coupes.update(self.axe[-1][k] + s * 7.5 for s in (-1, 1))
            return sorted(coupes)

        xs, zs = axe(0), axe(1)
        m = np.zeros((len(zs) - 1, len(xs) - 1), dtype=np.int8)
        for x, z, u, v in self.rectangles:
            m[zs.index(z) : zs.index(v), xs.index(x) : xs.index(u)] = 1
        if self.n == 20:
            m[zs.index(-57) : zs.index(43), xs.index(-10) : xs.index(10)] = 2
            # Dévoiler les deux vantaux avant le franchissement. Le volume
            # du dernier couloir rejoint la corniche, le tracé reste au sol.
            vestibule = m[zs.index(43) : zs.index(56.5), xs.index(-2.9) : xs.index(2.9)]
            vestibule[vestibule == 1] = 5
            # Maintenir la hauteur libre au-dessus du couloir déjà rehaussé de 1,80 m.
            troncon = m[zs.index(-64.5) : zs.index(-57)]
            troncon[troncon == 1] = 4
            x0, x1 = xs.index(-5.5), xs.index(5.5)
            m[zs.index(-75.5) : zs.index(-64.5), x0:x1] = 3
        else:
            x, z = self.axe[-1]
            m[zs.index(z - 7.5) : zs.index(z + 7.5), xs.index(x - 7.5) : xs.index(x + 7.5)] = 2
        hauteurs = [0, 4.23, 12.32 if self.n == 20 else 8.86, 16.3, 6.35, 7.72]
        # Chaque intervalle horizontal est prolongé dans les rangées identiques.
        sols = []
        ouverts = {}
        for j, z in enumerate(zs):
            suivants = {}
            if j < len(m):
                i = 0
                while i < len(xs) - 1:
                    k = i + 1
                    h = m[j, i]
                    while k < len(xs) - 1 and m[j, k] == h:
                        k += 1
                    if h:
                        suivants[i, k, h] = ouverts.pop((i, k, h), z)
                    i = k
            sols.extend((xs[i], b, xs[k], z, hauteurs[h]) for (i, k, h), b in ouverts.items())
            ouverts = suivants
        murs = []
        for tour, (a, b, grille) in enumerate([(xs, zs, m), (zs, xs, m.T)]):
            grille = np.pad(grille, ((1, 1), (0, 0)))
            for j, z in enumerate(b):
                i = 0
                while i < len(a) - 1:
                    h0, h1 = grille[j, i], grille[j + 1, i]
                    k = i + 1
                    while k < len(a) - 1 and (h0, h1) == (grille[j, k], grille[j + 1, k]):
                        k += 1
                    if h0 != h1:
                        u, v = ([a[i], z], [a[k], z]) if not tour else ([z, a[i]], [z, a[k]])
                        if bool(h0 > h1) != bool(tour):
                            u, v = v, u
                        murs.append((u, v, hauteurs[min(h0, h1)], hauteurs[max(h0, h1)]))
                    i = k
        return sols, murs


def niveaux():
    plans = json.loads(DONNEES.read_text(encoding="utf-8"))["interiors"]
    return [Etage(n, plans) for n in range(2, 21)]
