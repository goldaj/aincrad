from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier.plateau import Plateau, lire_json  # noqa: E402
from atelier.voies import voies, verifier, controles, obstacles  # noqa: E402


class Rues(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Plateau()
        cls.profil = lire_json(cls.p.racine / "fabrication" / "quartiers" / "horunka.json")
        cls.c = cls.p.cadrer(lieu="horunka")
        cls.objets = cls.p.extraire(cls.c)["objets"]
        cls.rues = voies(cls.p.plan, cls.profil, cls.c)

    def test_trois_sorties_et_cinq_chemins(self):
        self.assertEqual(len(self.rues), 8)
        directions = [(1, 125), (1, -125), (0, 125)]
        for rue, (axe, fin) in zip(self.rues[5:], directions):
            self.assertAlmostEqual(rue["points"][-1][axe], fin)
        mesures = verifier(self.rues, self.profil, self.c, self.objets)
        self.assertGreater(min(min(m["toit"][0], m["tronc"][0]) for m in mesures), 0.1)

    def test_ancienne_venelle(self):
        """Le dessin de 63c5ac1 ne laissait pas passer la voie près de l’auberge."""
        profil = deepcopy(self.profil)
        profil["chemins"][4]["points"] = [[-45, -52], [-30, -33], [-37, -11], [0, 0]]
        chemin = voies(self.p.plan, profil, self.c)[4]
        with self.assertRaisesRegex(ValueError, "auberge-h"):
            verifier([chemin], profil, self.c, self.objets)

    def test_perron_du_logement(self):
        profil = deepcopy(self.profil)
        q = next(m for m in profil["batis"] if m["id"] == "logement")
        q["retrait"] = 0.68
        m = controles([self.rues[3]], obstacles(profil), self.c, self.objets)[0]
        self.assertLess(m["toit"][0], 0)
        self.assertIn("logement", m["toit"][1])


if __name__ == "__main__":
    unittest.main()
