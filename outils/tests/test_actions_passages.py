"""Les portes réemploient un seul aiguilleur. Chaque geste garde un identifiant unique."""
from collections import defaultdict
from pathlib import Path
import re
import unittest


DOSSIER = Path(__file__).resolve().parents[2] / "jeu/plateau"
GESTES = {"passages.gd": range(301, 500), "cristal_005.gd": range(301, 500),
          "galerie_urbus.gd": range(3101, 3200)}


def analyser(fichiers):
    numeros = defaultdict(list)
    for nom, texte in fichiers.items():
        for cle, valeur in re.findall(r"(?m)^const\s+(\w+)\s*:?=\s*(\d+)\s*(?:#.*)?$", texte):
            if cle != "COUCHE":
                numeros[int(valeur)].append((nom, cle))
    return numeros


class Gestes(unittest.TestCase):
    def test_aiguillage(self):
        actions = analyser({f: (DOSSIER / f).read_text(encoding="utf-8") for f in GESTES})
        for i, origines in actions.items():
            self.assertEqual(len(origines), 1, (i, origines))
            self.assertIn(i, GESTES[origines[0][0]], (i, origines))
        self.assertTrue(set(range(301, 313)).issubset(actions))
        self.assertTrue(set(range(3101, 3107)).issubset(actions))

    def test_recouvrement_de_deux_sites(self):
        actions = analyser({"pavillon": "const SORTIE=311",
                            "urbus": "const MAISON := 311 # seuil"})
        self.assertEqual(actions[311], [("pavillon", "SORTIE"), ("urbus", "MAISON")])


if __name__ == "__main__":
    unittest.main()
