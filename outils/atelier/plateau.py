"""Lecteur indépendant de l'atlas HTML, basé sur les CSV et le relief R16."""

from __future__ import annotations

import csv
import gzip
import json
import sys
from array import array
from dataclasses import dataclass
from functools import cached_property
from math import ceil, floor, isfinite
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
CARTE = RACINE / "docs" / "cartes" / "001-v2"
ORIGINES = {"Œuvre officielle": "œuvre", "Proposition de fans": "fans", "Extrapolation": "projet", "Invention": "invention"}
DISQUES = {"arbre", "horloge", "moulin"}
TAILLES = (100, 250, 500)


def lire_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def ecrire_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def lignes(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f, strict=True)


def centieme(z):
    """Même convention qu'un arrondi en direction de +∞ en cas d'égalité."""
    if z is None:
        return None
    h = z * 100
    n = floor(h)
    return (n + (h - n >= 0.5)) / 100


def verifier_xy(x, y, rayon):
    if not (isfinite(x) and isfinite(y)) or x * x + y * y > rayon * rayon + 0.001:
        raise ValueError(f"Centre hors du disque de rayon {rayon} m")


@dataclass(frozen=True)
class Cadre:
    x: float
    y: float
    cote: int
    objet: str | None = None

    def contient(self, p):
        return max(abs(self.x - p["x"]), abs(self.y - p["y"])) <= self.cote / 2


class Relief:
    def __init__(self, path: Path, rayon: int, pas: int, zero_cm: int):
        if not (pas > 0 and rayon > 0 and rayon % pas == 0):
            raise ValueError("Grille non centrée ou pas de relief invalide")
        self.rayon, self.pas, self.zero = rayon, pas, zero_cm
        self.n = 2 * rayon // pas + 1
        self.sols = array("H")
        if self.sols.itemsize != 2:
            raise RuntimeError("Cette architecture ne prend pas en charge les entiers R16")
        with gzip.open(path, "rb") as f:
            raw = f.read(2 * self.n * self.n + 1)
        if len(raw) != 2 * self.n * self.n:
            raise ValueError(f"R16 attendu de {self.n} × {self.n} échantillons")
        self.sols.frombytes(raw)
        if sys.byteorder != "little":
            self.sols.byteswap()

    def altitude(self, x, y):
        """Interpolation bilinéaire en réaffectant le poids des nœuds sans sol."""
        if x * x + y * y > self.rayon**2 + 0.001:
            return None
        a, b = (x + self.rayon) / self.pas, (y + self.rayon) / self.pas
        i, j = min(floor(a), self.n - 2), min(floor(b), self.n - 2)
        u, v = a - i, b - j
        poids = total = 0.0
        for ligne, fy in ((j, 1 - v), (j + 1, v)):
            for colonne, fx in ((i, 1 - u), (i + 1, u)):
                h = self.sols[ligne * self.n + colonne]
                if h:
                    f = fx * fy
                    poids += f
                    total += h * f
        return (total / poids - self.zero) / 100 if poids else None

    def grille(self, c: Cadre):
        r, pas = c.cote / 2, self.pas
        x0, y0 = (pas * floor((coord - r) / pas) for coord in (c.x, c.y))
        nc, nl = (ceil((coord + r - orig) / pas) + 1 for coord, orig in ((c.x, x0), (c.y, y0)))
        z = [[centieme(self.altitude(x0 + i * pas, y0 + j * pas)) for i in range(nc)] for j in range(nl)]
        return dict(
            x0=x0,
            y0=y0,
            pas=pas,
            colonnes=nc,
            lignes=nl,
            ordre="nord vers sud, ouest vers est",
            hors_disque=None,
            z_m=z,
        )


class Plateau:
    def __init__(self, racine=CARTE):
        self.racine = Path(racine)
        self.donnees = self.racine / "donnees"
        self.cfg = lire_json(self.racine / "atelier.json")
        self.plan = lire_json(self.donnees / "traces.json")
        if self.cfg["format"] != "aincrad.plateau/1":
            raise ValueError("Édition incompatible avec cet atelier")
        p = self.plan
        if [p[k] for k in ("unite", "x", "y", "origine")] != ["m", "est", "sud", [0, 0]]:
            raise ValueError("Le repère attendu est en mètres, x est et y sud")
        self.rayon = p["rayon"]

    @cached_property
    def relief(self):
        return Relief(self.donnees / "hauteurs.r16.gz", self.rayon, **self.cfg["relief"])

    @cached_property
    def sites(self):
        sites = {}
        for r in lignes(self.donnees / "reperes.csv"):
            k = r["id"]
            x, y = float(r["x_est_m"]), float(r["y_sud_m"])
            verifier_xy(x, y, self.rayon)
            if not k or k in sites:
                raise ValueError(f"Repère absent ou répété · {k}")
            sites[k] = dict(
                id=k,
                titre=r["nom"],
                x=x,
                y=y,
                origine=ORIGINES[r["appui_principal"]],
                lectures=r["lectures"].split(),
                cotes=r["cotes"].split(),
                fans=r["propositions"].split(),
                interpretation=r["interpretation"],
                **(dict(pointDepart=r["point_depart"], extrapolation=r["extrapolation"],
                        invention=r["invention"]) if "invention" in r else {}),
            )
        return sites

    @cached_property
    def objets(self):
        objets = {}
        for i, r in enumerate(lignes(self.donnees / "implantations.csv"), 1):
            ident, motif = f"E{i:05d}", r["type"]
            x, y, w, h, angle = (
                float(r[k])
                for k in ("x_est_m", "y_sud_m", "largeur_m", "profondeur_m", "angle_horaire_deg")
            )
            verifier_xy(x, y, self.rayon)
            if not (w > 0 and h > 0 and motif and all(map(isfinite, (w, h, angle)))):
                raise ValueError(f"Emprise incorrecte · {ident}")
            objets[ident] = dict(
                id=ident,
                type=motif,
                x=x,
                y=y,
                largeur=w,
                profondeur=h,
                rotation=angle,
                forme="disque" if motif in self.cfg.get("disques", DISQUES) else "rectangle",
            )
        if len(objets) != self.plan["implantations"]:
            raise ValueError("Nombre d’emprises différent de traces.json")
        return objets

    def cadrer(self, *, lieu=None, objet=None, xy=None, cote=250):
        if sum(k is not None for k in (lieu, objet, xy)) != 1 or cote not in TAILLES:
            raise ValueError("Indiquer un centre et un côté de 100, 250 ou 500 m")
        if xy is None:
            table, k = (self.objets, objet.upper()) if objet else (self.sites, lieu)
            if k not in table:
                raise ValueError(f"Centre inconnu · {k}")
            xy = table[k]["x"], table[k]["y"]
        verifier_xy(*xy, self.rayon)
        return Cadre(*xy, cote, objet.upper() if objet else None)

    def extraire(self, c: Cadre):
        objets = []
        for obj in self.objets.values():
            if c.contient(obj):
                z = self.relief.altitude(obj["x"], obj["y"])
                if z is None:
                    raise ValueError(f"Objet sans sol · {obj['id']}")
                objets.append(dict(obj, sol=centieme(z)))
        reperes = [site for k, site in self.sites.items() if k != "plateau" and c.contient(site)]
        return dict(
            format="aincrad.zone/1",
            etage=self.cfg["etage"],
            edition=self.cfg["edition"],
            unite="m",
            statut=("Plan libre. Les positions, emprises et reliefs sont proposés. Les repères distinguent les indices, les extrapolations et les inventions."
                    if any("invention" in p for p in self.sites.values()) else
                    "Proposition de dessin. Les coordonnées, les dimensions des objets et la surface du terrain sont extrapolées."),
            repere=dict(
                origine="Centre du plateau",
                x="est",
                y="sud",
                z="haut",
                angle="degrés horaires depuis l’axe x",
                rayon=self.rayon,
            ),
            cadre=vars(c).copy(),
            terrain=self.relief.grille(c),
            objets=objets,
            reperes=reperes,
            registre=self.cfg["registre"],
        )

    def tuiles(self, c: Cadre, marge=0):
        """Feuilles touchées, y compris au contact d'une limite et seulement si elles existent."""
        if not isfinite(marge) or marge < 0:
            raise ValueError("Marge positive ou nulle requise")
        largeur = self.plan["emprise"]
        demi = c.cote / 2 + marge
        mosaique = self.cfg["mosaique"]
        for cle, prefixe in (("colonnes", ""), ("colonnes_details", "d")):
            n = mosaique[cle]
            pas = largeur / n
            disponibles = self.plan["details"] if prefixe else range(n * n)
            for i in sorted(disponibles):
                x = (i % n + 0.5) * pas - largeur / 2
                y = (i // n + 0.5) * pas - largeur / 2
                if max(abs(x - c.x), abs(y - c.y)) <= demi + pas / 2:
                    yield prefixe + str(i)
