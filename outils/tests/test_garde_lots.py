"""Noms en commun sur disque et dans le registre, sans dépendance de Blender."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"plateau"))
from garde_lots import verifier_sorties


class GardeDesLots(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.art = Path(dossier.name)
        (self.art/"halles.glb").write_bytes(b"mine")
        self.registre = {"Mine": {"lots": {}, "instances": {"halles": {}}}}

    def _verifier(self, scene, *lots):
        verifier_sorties(self.art, self.registre, scene, lots)

    def test_modele_declare_non_exporte(self):
        for lots in ([], ["corps"], ["corps", "Treilles"]):
            with self.subTest(lots=lots), self.assertRaisesRegex(ValueError, "treilles"):
                verifier_sorties(self.art, self.registre, "Bourg", lots, modeles={"treilles"})
        verifier_sorties(self.art, self.registre, "Bourg", ["treilles"], modeles={"treilles"})
        # Une scène qui ne fait que placer les modèles d'une autre est licite.
        verifier_sorties(self.art, self.registre, "Vergers", [])

    def test_maquette_de_la_mine(self):
        with self.assertRaisesRegex(ValueError, "halles"):
            self._verifier("Marché", "Halles")
        self.assertEqual((self.art/"halles.glb").read_bytes(), b"mine")
        self._verifier("Mine", "halles")

    def test_modele_emprunte(self):
        self.registre["Mine"]["exports"] = ["halles"]
        self.registre["Marché"] = {"lots": {}, "instances": {"halles": {}}}
        self._verifier("Marché", "toiles")
        self._verifier("Mine", "halles")
        with self.assertRaisesRegex(ValueError, "appartient"):
            self._verifier("Marché", "halles")

    def test_lot_non_encore_importe(self):
        self.registre["Mine"]["lots"]["sentier"] = [0, 0, 1, 1]
        with self.assertRaisesRegex(ValueError, "Mine"):
            self._verifier("Guet", "sentier")

    def test_dossier_isole(self):
        self._verifier("Marché", "portiques_toiles")
        with self.assertRaisesRegex(ValueError, "répétée"):
            self._verifier("Marché", "toiles", "Toiles")


if __name__ == "__main__":
    unittest.main()
