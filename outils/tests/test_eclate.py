from copy import deepcopy
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier.eclate import assembler, autonome, valider  # noqa: E402
from atelier.plateau import Plateau  # noqa: E402


class Eclate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Plateau()
        cls.tour = assembler(cls.p, "tour")

    def test_paliers(self):
        plans = self.tour["niveaux"]
        self.assertEqual(len(plans), 20)
        self.assertEqual(self.tour["diametre"], 300)
        self.assertAlmostEqual(sum(q["height"] for q in plans), 100)
        self.assertEqual(plans[-1]["spine"][-1], [-83, -4353, 89.2])
        for a, b in zip(plans, plans[1:]):
            self.assertEqual(a["spine"][-1][:2], b["spine"][0][:2])
            self.assertAlmostEqual(a["h"] + a["height"], b["h"])

    def test_refus_rupture(self):
        for changement, motif in (
            ("x", "décalé en plan"),
            ("h", "vertical"),
            ("cle", "manquant"),
            ("axe", "Axe"),
            ("hors", "hors gabarit"),
        ):
            with self.subTest(cas=changement):
                plans = deepcopy(self.tour["niveaux"])
                if changement == "x":
                    plans[2]["spine"][0][0] += 1
                if changement == "h":
                    plans[2]["height"] += 0.1
                if changement == "cle":
                    plans[2]["prev"] = ""
                if changement == "axe":
                    plans[2]["fit"][0] += 1
                if changement == "hors":
                    plans[2]["pieces"][0][1] += 500
                with self.assertRaisesRegex(ValueError, motif):
                    valider(plans, self.tour["diametre"])
        with self.assertRaises(ValueError):
            assembler(self.p, "inconnue")

    def test_html_autonome(self):
        data = dict(self.tour, titre="A et B </script> é")
        with tempfile.TemporaryDirectory() as dossier:
            path = Path(dossier) / "figure.html"
            autonome("eclate", data, path)
            html = path.read_text(encoding="utf-8")
        contenu = re.search(r'<script type="application/json" id="donnees">(.*?)</script>', html, re.S)[1]
        self.assertEqual(json.loads(contenu)["titre"], data["titre"])
        self.assertNotIn("<script src=", html)
        self.assertNotIn("@STYLE@", html)
        self.assertNotIn("@LOGIQUE@", html)


if __name__ == "__main__":
    unittest.main()
