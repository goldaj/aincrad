"""Plantations liées par sujet. Toutes les pièces reprennent la pose du pied."""
from collections import Counter
from math import tau

import numpy as np


class Pepiniere:
    """Réutiliser les banques de silhouettes, détails, fruits et contacts."""

    def __init__(self, fiche, lots, hasard):
        self.banque = fiche["banque"]
        self.lots = lots
        self.rng = hasard
        self.sujets = fiche["sujets"]
        self.par_famille = {}
        self.compte = Counter()
        for nom, d in self.sujets.items():
            if len(d["modeles"]) != len(d["portees"]) or not d["modeles"] or d["modeles"][0] != nom:
                raise ValueError(f"Sujet ou portée incohérente pour {nom}")
            if d.get("contact") and d["contact"] != "Appuis"+nom:
                raise ValueError(f"Nom du contact de {nom}")
            self.par_famille.setdefault(nom.rstrip("0123456789"), []).append(nom)

    def placer(self, famille, x, y, z, *, echelle, degagement, angle=None, fruits=.33, ancrage=.09):
        noms = self.par_famille[famille]
        nom = noms[int(self.rng.integers(len(noms)))]
        d = self.sujets[nom]
        if degagement < d["rayon"]*echelle or not np.isfinite(y):
            return False
        if angle is None:
            angle = self.rng.uniform(0., tau)
        for modele, portee in zip(d["modeles"], d["portees"], strict=True):
            if modele == d.get("fruit_facultatif") and self.rng.random() >= fruits:
                continue
            self.lots.placer(self.banque, modele, x, y-ancrage*echelle, z, angle, echelle, portee)
        self.compte[famille] += 1
        return True
