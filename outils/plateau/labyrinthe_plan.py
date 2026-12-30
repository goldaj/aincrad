"""Tour du 002, plans de marche dans le repère du fût.

La V1 reprend les vingt niveaux, l'arène, le tour de vis et la porte aux
racines (L012, L022 et L027). Emprises, tracés, titres, matières et couleurs
sont des choix du projet. Les axes V1 restent disponibles à côté du guide
de marche, y compris au pied de la vis et à son sommet de même aplomb.
"""

from collections import defaultdict
from itertools import pairwise
import json
from math import dist, fsum, isclose
from pathlib import Path

from ascension_plan import Etage, PORTEE, avancer, sens
from passages_plan import ROOT

DONNEES = ROOT / "docs/cartes/002-v1/donnees/interieurs.json"

# Du sous-bois humide au cuivre des portes. Les repères des salles de repos
# annoncent progressivement les courbes et les deux vasques du dernier plan.
# Titre, pierre, lumière, métal, motif.
AMBIANCES = (
    ("Vestibule des cornes", "575669", "ffd2a1", "cd9354", "Corne"),
    ("Coupes de brume", "477275", "aff3de", "c6a579", "Coupe"),
    ("Veilleuses du bois", "6e5147", "ffb378", "db8e50", "Veilleuse"),
    ("Berceau des lianes", "486757", "c9ebaa", "bba56c", "Liane"),
    ("Miroirs de pluie", "496074", "b2e8ff", "b1cbcb", "Reflet"),
    ("Anneaux de bronze", "526967", "f9d99d", "c68955", "Anneau"),
    ("Bronzes sonores", "6c5951", "ffd597", "dcb16e", "Cloche"),
    ("Cristaux de sève", "60594c", "ffdb8d", "c79b61", "Résine"),
    ("Fontaines de pierre", "456b79", "97eae8", "bea881", "Fontaine"),
    ("Tentures de garance", "734957", "ffc298", "ce9558", "Garance"),
    ("Feuillets de cuivre", "655745", "ffe3ac", "df985f", "Feuillet"),
    ("Floraison sous verre", "556966", "ffddbe", "c6c181", "Fleur"),
    ("Balancier de la voûte", "515a77", "d8e6ff", "dbc290", "Balancier"),
    ("Amphores d'ocre", "8b5944", "ffd598", "bf8058", "Amphore"),
    ("Couronne d'épines", "62554a", "ffa780", "d5a25e", "Épine"),
    ("Verre fumé", "555365", "c4d9f3", "c3ad92", "Verre"),
    ("Braises sous les arches", "754c44", "ff9963", "e4a157", "Braise"),
    ("Bannières des gradins", "76434c", "ffc18b", "e4bb70", "Bannière"),
    ("Cercle des deux feux", "54485c", "ffac6a", "e1b466", "Disque"),
    ("Arène et galerie des racines", "504956", "ffbb76", "d8a054", "Racines"),
)


def _verifier(condition, texte):
    if not condition:
        raise ValueError(f"Tour du 002 · {texte}")


class Etage002(Etage):
    """Coordonnées (x,z) centrées sur la tour. Y est relatif au plancher du niveau."""

    def __init__(self, n, plans):
        self.n = n
        self.id = f"lab{n:02}"
        self.titre, self.pierre, self.lueur, self.metal, self.signe = AMBIANCES[n - 1]
        d = plans[f"tour-{n:02}"]
        x, z = d["fit"][:2]
        self.h, self.hauteur = d["h"], d["height"]
        _verifier([x, z] == [1320, 4270] and d["level"] == n, f"origine du niveau {n}")
        self.centre = [x, self.h, z]
        self.largeur = d["width"]
        self.secondaire = 4.5
        self.longueur_v1 = d["distance"]

        def local(p):
            return [round(p[0] - x, 5), round(p[1] - z, 5)]

        self.axe = [local(p) for p in d["spine"]]
        self.cotes = [round(p[2] - self.h, 5) for p in d["spine"]]
        self.annexes = [[local(p) for p in chemin] for chemin in d["annexes"]]
        self.pieces = [[*local(p), *p[2:]] for p in d["pieces"]]
        self.stations = [
            [s["name"], *local(s["point"]), s["txt"]] for s in d["stations"]
        ]
        self.cotes_stations = [round(s["point"][2] - self.h, 5) for s in d["stations"]]
        self.repos = next(p[:2] for p in self.pieces if p[-1] == "repos")
        _verifier(
            isclose(self.h, 4.6 * (n - 1), abs_tol=1e-6) and self.cotes[0] == 0,
            f"altitude de départ du niveau {n}",
        )
        if n < 20:
            _verifier(
                self.hauteur == 4.6 and not any(self.cotes), f"plancher du niveau {n}"
            )
            self.stations[1][0] = self.titre

        self.raccord = []
        self.depart_spirale = None
        self.sortie = sens(*self.axe[-2:])
        if n == 1:
            self.entree = sens(*self.axe[:2])
            self.bas = avancer(self.axe[0], self.entree, 4)
            self.raccord = self._vestibule()
        else:
            avant = plans[d["prev"]]
            _verifier(
                avant["spine"][-1][:2] == d["spine"][0][:2]
                and isclose(avant["h"] + avant["height"], self.h, abs_tol=1e-6),
                f"raccord {n - 1} vers {n}",
            )
            self.entree = sens(*avant["spine"][-2:])
            self.bas = avancer(self.axe[0], self.entree, PORTEE)
        if n < 20:
            self.haut = avancer(self.axe[-1], self.sortie, PORTEE)
        else:
            self.haut = self.axe[-1]
            self.depart_spirale = 5
            _verifier(
                len(self.axe) == self.depart_spirale + 289
                and self.axe[self.depart_spirale] == self.haut == [0, -116]
                and self.cotes[self.depart_spirale] == 0
                and self.cotes[-1] == self.hauteur == 12.6
                and not d["next"],
                "profil de la galerie des racines",
            )

        self.trajets = []
        self.rectangles = []
        for chemin, largeur in [(self.axe, self.largeur)] + [
            (c, self.secondaire) for c in self.annexes
        ]:
            r = largeur / 2
            for a, b in pairwise(chemin):
                self.trajets.append((a, b, r))
                if n == 20 or (n == 1 and a == self.axe[0]):
                    continue
                _verifier(
                    a[0] == b[0] or a[1] == b[1], f"tronçon oblique au niveau {n}"
                )
                self.rectangles.append(
                    (
                        min(a[0], b[0]) - r,
                        min(a[1], b[1]) - r,
                        max(a[0], b[0]) + r,
                        max(a[1], b[1]) + r,
                    )
                )
        if n < 20:
            self.rectangles.extend(
                (a - w / 2, b - t / 2, a + w / 2, b + t / 2)
                for a, b, w, t, _ in self.pieces
            )

    def _vestibule(self):
        """Bord commun au sol oblique et au vestibule, d'ouest en est."""
        x, z, w, h, _ = next(p for p in self.pieces if p[-1] == "vest")
        _verifier(
            [x, z] == self.axe[1] and self.bas == [-72.6, -96.8], "entrée nord-ouest"
        )
        dx, dz = self.entree
        u, v = x - w / 2, z - h / 2
        # Coordonnée transversale dz*(X-x) - dx*(Z-z) = ±largeur/2.
        gauche = z + (dz * (u - x) + self.largeur / 2) / dx
        droite = x + (dx * (v - z) + self.largeur / 2) / dz
        _verifier(v < gauche < z and u < droite < x, "ouverture du vestibule")
        return [[u, gauche], [u, v], [droite, v]]

    def decouper(self):
        """Sols et murs hors bande oblique. L'arène et la vis ont leur propre géométrie."""
        if self.n == 20:
            raise ValueError(
                "Le niveau 20 demande la coque circulaire et ses deux appuis superposés"
            )
        sols, murs = super().decouper()
        if self.n == 1:
            ouest, coin, nord = self.raccord
            coupes = 0
            for a, b, bas, _ in murs:
                if bas == 0 and coin in (a, b):
                    p, autre = (a, b) if a == coin else (b, a)
                    p[:] = ouest if p[0] == autre[0] else nord
                    coupes += 1
            _verifier(coupes == 2, "jonction des deux murs nord-ouest")
        return sols, murs

    def plan(self):
        """Guide réversible pour la marche, avec les cotes locales de chaque point."""
        if self.n < 20:
            plan = super().plan()
            # Le palier bas est parfois déjà sur le premier segment sortant.
            # Éviter de revenir au centre avant de repasser sur le même seuil.
            if self.entree == sens(*self.axe[:2]):
                del plan["axe"][1]
                del plan["cotes"][1]
            if self.n == 1:
                plan["seuil"] = self.axe[0]
        else:
            # Au niveau 20, garder les 288 cordes de la V1. Le premier et le
            # dernier appui sont superposés en plan mais séparés de 12,60 m.
            plan = dict(
                axe=[self.bas, *self.axe],
                cotes=[0.0, *self.cotes],
                centre=self.centre,
                annexes=self.annexes,
                pieces=self.pieces,
                largeur=self.largeur,
                secondaire=self.secondaire,
                stations=self.stations,
                bas=self.bas,
                haut=self.haut,
                lueur=self.lueur,
                pierre=self.pierre,
                numero=self.n,
                escaliers=[],
                volees=[],
                lumieres=[],
                motifs=defaultdict(list),
                bassins=[],
                depart_spirale=self.depart_spirale + 1,
            )
        plan.update(
            nom=f"Tour du 002 · {self.n:02} · {self.titre}",
            reperes=[222],
            longueur=round(fsum(dist(a, b) for a, b in pairwise(plan["axe"])), 3),
        )
        return plan


def niveaux(source=DONNEES):
    """Lire les vingt tracés de l'édition 002 V1, dans l'ordre de la montée."""
    plans = json.loads(Path(source).read_text(encoding="utf-8-sig"))["interiors"]
    for n in range(1, 21):
        yield Etage002(n, plans)
